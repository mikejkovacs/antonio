# W1 · NIAGARA · batch 4 — verifier verdicts

Verified 2026-08-21/22. 44 rows. Method: bulk `curl` with a full browser header set (61 typed URLs
in one pass, then a retry pass for the brotli/HTTP-2 zero-byte failures), local grep over the saved
bodies, `wp-json` / sitemap enumeration where the raw HTML was JS-only, `pypdf` text extraction for
PDFs, and `grep -i` over `data/local_resources.csv` + `data/programs.csv` for the five
Hamilton-shared systems before accepting any Niagara-local door.

**Municipality reach of this batch** is stated per row. The twelve are: Fort Erie · Grimsby ·
Lincoln · Niagara Falls · Niagara-on-the-Lake · Pelham · Port Colborne · St. Catharines · Thorold ·
Wainfleet · Welland · West Lincoln.

---

### N014 Sidewalk and Windrow Snow Clearing Assistance Pilot Program (City of Niagara Falls)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of Niagara Falls, a municipal corporation; the page cites its own Council
     report (MW-2025-27) and By-law. Governmental by definition. PASS.
  2. *URLs* — parent `/roads-parking-and-transportation/snow-clearing-and-winter-resources/`
     **200, 107,052 B**; child `…/sidewalk-and-windrow-assistance-program/` **200, 98,805 B**.
     Both read in full. PASS. (The `niagarafalls.civicweb.net/document/102161/` Council-report link
     was not needed for any shipped fact.)
  3. *Catchment* — the source's own words: *"Reside in the City of Niagara Falls."* **One
     municipality of twelve.** PASS.
  4. *Population match* — *"A person with a disability and in receipt of the Ontario Disability
     Support Program (ODSP)"* is a **standalone branch with no age floor**. In-population. PASS.
  5. *Contact* — 905-356-7521 / service@niagarafalls.ca. ⚠ **Read the label:** this is the
     site-wide "At Your Service Niagara Falls" footer contact, **not a programme line**. The finder
     said so and I confirm it. PASS-with-caveat.
  6. *Current operation* — first-party and 2026-dated on its face: "2026–2027 winter season",
     "Beginning in April 2026", by-law in force "October 1, 2026", footer "© 2026". PASS.
- **What moved:**
  - **Added, and it is the operational core the register row omitted:** *"Service is typically
    triggered after a snowfall of **8 cm or more**"*; *"Clearing will begin **after City snow
    operations are completed**"*; *"Service may take **up to 48 hours** to fully complete after
    activation, but contractors are required to **begin within 24 hours**."* A family planning a
    morning dialysis run needs the 48-hour figure, not the promise.
  - **Added:** the pilot covers **two** distinct things — the driveway windrow **and** sidewalk
    clearing *"for properties subject to the City's new Sidewalk Snow Clearing By-law"*.
  - **Added:** *"The City will manage applications and contract the service, with results reported
    back to Council after the pilot for evaluation"* — i.e. it is explicitly time-limited pending
    evaluation. A row must not promise it beyond the pilot.
  - Confirmed unchanged: the owner-occupier test and the high-rise/condo/mixed-use exclusion, the
    GIS-or-ODSP branch, the document list, the closed window, and the absence of any published fee.
- **Catchment, per municipality:** Niagara Falls **only** (1/12). Explicitly excludes every other
  municipality by the "Reside in the City of Niagara Falls" clause. A Wainfleet or Pelham family
  gets nothing here — route them to Snow Buddies (N205), with that row's own caveat.
- **Dated facts (each phrased to read true in both windows):**
  - *"Applications for the 2026-2027 winter season **closed before 22 August 2026** and the City has
    published no reopening date; updates come through the City website and its social channels."*
    (NOT "the programme has ended" — the programme runs this coming winter.)
  - *"The pilot delivers service **from April 2026 onward** for the 2026-27 season."*
  - *"Under the Sidewalk Snow Clearing By-law adopted 4 February 2025, **from 1 October 2026**
    Niagara Falls residents must clear the sidewalk adjacent to their property within 24 hours of
    the substantial end of snowfall — that obligation has not started yet as of 22 August 2026."*

---

### N015 $102 water account rebate (City of Niagara Falls)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of Niagara Falls. Governmental. PASS.
  2. *URLs* — the register row said only "same page as above", which is not a URL. **Resolved:**
     `https://niagarafalls.ca/property-home-and-environment/property-tax-and-assessment/water-and-property-tax-relief-programs/`
     — **200, 136,132 B**, read in full. PASS after correction.
  3. *Catchment* — City of Niagara Falls water/wastewater account holders. **1/12.** PASS.
  4. *Population match* — *"You receive the Federal Guaranteed Income Supplement (GIS) **or**
     Ontario Disability Support Program (ODSP)."* ODSP branch, no age floor. PASS.
  5. *Contact* — service@niagarafalls.ca / 905-356-7521 (At Your Service). The page also carries a
     **named programme line for the deferral sibling**: *"Taxation and Assessment Officer at
     905-356-7521 ext. 4214"*, and taxes@niagarafalls.ca. PASS.
  6. *Current operation* — the page states the year explicitly ("Apply between August 1 and
     October 31, **2026**"; "2026 Form T4A-OAS"; "2026 T5007"). Strongest currency in the batch. PASS.
- **What moved:**
  - **URL supplied** (see test 2) — the register row shipped with no resolvable address.
  - Every quoted fact **confirmed verbatim**: "$102", "One rebate per household. GIS and ODSP
    rebates cannot be combined", *"available **only** to residents who receive GIS or ODSP and **do
    not own** the property where they live"*, *"You live at the property as a registered water
    account holder"*, the T4A-OAS / T5007 document list, and *"Your rebate will appear as a credit
    on your water account by the end of 2026, under the 'adjustment' line on your bill."*
  - **Added — the row is incomplete without its owner-side twin.** The same page carries a *City*
    **Senior and ODSP property-tax deferral**, and the page's own instruction is that a **homeowner**
    is sent there instead: *"If you own your residence, please complete the application for the new
    deferral of property taxes-City of Niagara Falls program."* The two are a mutually exclusive
    pair and the page says so: *"Choose one program when you apply because **you cannot apply to
    both in the same tax year**."*
  - **Added — the deferral's terms, which are debt, not relief:** $500/yr, **max 10 years**,
    accumulated cap **$5,000**, taxes must be paid in full at application and stay current or *"the
    deferral will be added back to the tax account and become due immediately"*, the deferral is
    **registered against the property** and falls due on sale or transfer, participants **must**
    enrol in a monthly pre-authorized debit plan, and there is a **one-time $150 administration fee
    at discharge**. This is exactly the Waterloo tax-deferral shape and it must be said out loud.
- **Catchment, per municipality:** Niagara Falls **only** (1/12).
- **Dated facts:** *"The 2026 application window **runs 1 August – 31 October 2026 and is open
  today (22 August 2026)**; it closes 31 October 2026, and the credit lands on the water bill by
  the end of 2026."* The City deferral's own window is the same 1 Aug – 31 Oct, **annually**.

---

### N016 Accessible parking — municipal meter/lot exemption (City of Niagara Falls)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of Niagara Falls Parking Services; the exemption rests on the City's own
     Accessible Parking By-law, linked from the page. PASS.
  2. *URLs* — `/roads-parking-and-transportation/parking/accessible-parking-permits/` — **200,
     105,916 B**, read in full. PASS.
  3. *Catchment* — City of Niagara Falls streets and municipal lots. **1/12** — and the page
     itself says the rule does not travel (below). PASS.
  4. *Population match* — holder of a valid MTO Accessible Parking Permit; permanent or temporary
     mobility disability, any age. In-population. PASS.
  5. *Contact* — ⚠ the register row carried **no contact at all**. The page's own footer publishes
     **City of Niagara Falls Parking Services, MacBain Community Centre, 7150 Montrose Road,
     Niagara Falls ON L2H 3N3 · 905-356-7521 ext. 4700 · enforcement@niagarafalls.ca**, plus
     **ServiceOntario, 6788 Thorold Stone Road, 905-358-5021** for the permit itself. PASS after
     completion.
  6. *Current operation* — live City page, © 2026 footer, links to the current By-law directory
     and Fines and Penalties page. PASS.
- **What moved:**
  - **Contact added** (ext. 4700, enforcement@niagarafalls.ca, Parking Services at the MacBain
    Community Centre) — the register row had none.
  - **Added:** the MTO permit itself is **free** — *"there is **no cost** to get, renew or replace
    your permit through them."* Families routinely assume there is a fee.
  - **Added, and it is the most-asked question:** *"Can I stay in the car in an accessible parking
    space while my family or friends go inside for me?"* → **"No, not even when your permit is
    visible… you must exit the vehicle."* And *"Only you, the permit holder, can use it"* —
    a caregiver cannot use the permit to run an errand for the person. This is a live enforcement
    risk for exactly our families and it is buried in a collapsed FAQ accordion.
  - Confirmed verbatim: the 2-hour/meter-maximum free rule, free municipal-lot parking for the
    maximum posted time, the Veterans-plate parity, and the full "where you still cannot park"
    list including *"At any location between 2:00 am and 6:00 am."*
  - Confirmed the finder's most useful line, verbatim on the page: *"Every city sets its own rules
    for how accessible parking permits can be used, except for one: you can always use your permit
    in a designated accessible parking space."*
- **Catchment, per municipality:** Niagara Falls **only** (1/12), and the page states in its own
  words that the exemption does not transfer to the other eleven. **Do not write this row as a
  Niagara benefit.** (Measured contrast in the same finder file: St. Catharines gives **three**
  hours, not two, and sells a $59.60/$62.95 monthly work permit Niagara Falls does not have.)
- **Dated facts:** none. The permit-expiry warning is standing, not dated.

---

### N025 Payment Extension Program — water/wastewater (City of St. Catharines)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of St. Catharines, Financial Management Services / Citizens First. The
     programme rests on a **Council policy**, quoted on the form. PASS.
  2. *URLs* — page `/community-services-and-supports/disability-assistance-programs/payment-extension-program/`
     **200, 107,101 B**; form PDF on `media-003-ca.cdn.govstack.com` **200, 99,496 B,
     application/pdf**, text extracted with `pypdf` and read in full. Parent and child both live. PASS.
  3. *Catchment* — holders of a **City of St. Catharines** water/wastewater account, primary
     residence. **1/12.** PASS.
  4. *Population match* — *"If you receive Ontario Disability Support Program benefits…"* ODSP is
     the eligibility. In-population. PASS.
  5. *Contact* — ⚠ **the two artifacts publish different numbers and the labels differ.** The web
     page's Contact Us block: **CitizensFirst@stcatharines.ca · 905.688.5600 · TTY: type 711**. The
     **form** closes: *"If you have any questions or concerns, please contact **905-688-5601 ext
     1418** or email **water@stcatharines.ca**."* Both confirmed first-party; ship the form's
     water-billing line for programme questions and the City line for everything else. PASS.
  6. *Current operation* — ⚠ **weakest currency in the batch.** Neither artifact is dated. What
     supports it: the programme has its own live page inside a maintained "Disability Assistance
     Programs" section with three live siblings, and the form is served from the City's current CDN.
     PASS-thin.
- **What moved:**
  - **Confirmed, both sides quoted, the finder's headline claim** — the page and the form genuinely
    disagree in scope. Page: *"Receive funding through the Ontario Disability Support Program."*
    Form: *"City Council has established a policy by which people receiving **a disability pension**
    may register… To qualify you must be receiving **a Disability Pension**… providing
    documentation/proof of receipt of **a disability pension**."* The form's wording is broader and
    it is the instrument you actually submit. **Tell a family on CPP-D, an LTD pension or a
    veteran's disability pension to ask rather than self-screen out** — but do not assert that they
    qualify; the counter decides.
  - **Added — the form captures more than the finder recorded:** address, name, telephone,
    signature, *"Proof Provided"* and the **Water Account Number**. Bring the water bill.
  - **Added — this row has three siblings and shipping it alone under-serves the family.** The
    City's own "Disability Assistance Programs" menu carries **four** disability-keyed programmes:
    Boulevard Grass Cutting Service · Payment Extension Program · **Property Tax Deferrals for
    Homeowners** · **Snow Removal Program**. (A parallel "Senior Assistance Programs" menu adds a
    **Water and Wastewater Senior Credit Program**.) Recommend the merge author the sibling row
    stubs or at minimum route to the section, not the leaf.
  - Confirmed verbatim: the benefit itself (*"extend the payment… to the **last working day of the
    month** that the payment is due"*), the account-must-be-current test, and the **in-person-only**
    route at *"Citizen's First located on the **second floor** at St. Catharines City Hall, 50 Church
    St. Business hours are Monday to Friday, from 8:30 a.m. to 4:30 p.m."*
  - **Flag kept:** in-person-only registration for a disability-keyed benefit is itself a barrier.
    No mail, email or online route is published on either artifact. Say so.
- **Catchment, per municipality:** St. Catharines **only** (1/12).
- **Dated facts:** none published. Registration is **one-time and then standing** — *"Anyone
  receiving a disability pension, **once registered**, is permitted to pay water accounts on their
  primary residence without penalty"* — so no annual renewal is stated. Phrase as "no renewal is
  published; confirm at Citizens First", not as "no renewal is required".

---

### N042 West Lincoln property tax relief
- **VERDICT:** SHIP-WITH-CORRECTION — **and one of the finder's two claims is REFUTED**
- **Six tests:**
  1. *Entity* — Township of West Lincoln (municipal) as the counter; **Niagara Region** as the
     programme owner. Both governmental. PASS.
  2. *URLs* — `westlincoln.ca/living-here/property-taxes/property-tax-relief-programs/` **200,
     85,480 B** (the item sits in a collapsed accordion, `collapse_daeee9ad-…_7`, recovered from raw
     HTML — the finder's accordion note is confirmed). Its outbound link
     `niagararegion.ca/government/budget-taxes/default.aspx` **200, 23,539 B**. PASS.
  3. *Catchment* — see below; **this is the correction that matters.**
  4. *Population match* — Region's words: *"**Disabled and in receipt of on-going benefits under
     the Ontario Disability Support Program**."* No age floor on that branch. PASS.
  5. *Contact* — Township Treasury, treasury@westlincoln.ca, **905-957-3346** (confirmed on the
     Township page, which also publishes fax 905-957-3219), 318 Canborough St., Smithville. The
     Region's own instruction: *"To determine your eligibility to receive a property tax deferral,
     **contact the tax office of your local city / town**."* PASS.
  6. *Current operation* — both pages live today; the Region's page carries the current application
     form link. No explicit date stamp on the West Lincoln accordion. PASS-thin.
- **What moved:**
  - ⚠ **REFUTED — the finder's sharpest claim is wrong.** The finder wrote that West Lincoln's link
    goes to *"the Region's generic budget-and-taxes landing page, **not** the relief page. A family
    clicking it **lands nowhere useful**."* I loaded that exact URL. It **is** the relief page: it
    opens *"**Tax relief programs** — Niagara Region and other levels of government offer the
    following tax rebates and deferral programs"* and carries the full eligibility list, the
    contact instruction and the application form link. The pointer is correct and the family lands
    exactly where they need to. **Do not ship the "lands nowhere useful" line.**
  - ⚠ **CATCHMENT CORRECTION — this is not a West Lincoln programme.** Region's words: *"you must
    own and occupy the property, **within Niagara**, as their principal residence."* It is a
    **Niagara-Region-wide deferral administered at each local treasurer's counter**, and it is
    confirmed independently from the *Niagara Falls* end of the region, whose own page documents
    the same Region programme (*"The Region of Niagara has a Senior or Persons with Disabilities
    property tax deferral program"*). Writing this as "West Lincoln property tax relief" would tell
    eleven other municipalities' families it is not theirs. **Reaches 12/12.**
  - **Added — the operational detail the finder called "low", now first-party and quotable.** From
    the Region's page: applicant must be 65+ on GIS **or** on ongoing ODSP; must have **owned a home
    in Niagara for at least one year**; *"Tax deferral applies to **current taxes only** and not tax
    arrears"*; taxes must stay up to date; **eligibility must be re-established every taxation
    year**; *"A tax reduction from a successful assessment appeal may alter the amount"*. And, the
    single most load-bearing fact, from Niagara Falls' rendering of the Region rule: **the deferral
    is only of the year-over-year property tax increase that exceeds $200** — not of the tax bill.
    A family told "you may qualify for a delay of a portion of your property taxes" will otherwise
    expect a far larger number.
  - **Added — deadline.** *"Submit your application by **February 28 of the following year**."*
    Note this differs from the *City of Niagara Falls'* own separate deferral (1 Aug – 31 Oct); do
    not merge the two windows.
  - **Added — you cannot have both.** *"Choose one program when you apply because you cannot apply
    to both in the same tax year"* (where a local municipality runs its own deferral as well).
  - **Adjacent find worth a row, on the same Region page, 0 hits in `data/`:** a provincial
    **property tax exemption for homes built or altered for people with disabilities** —
    *"Ten per cent of the assessed value of new homes built to accommodate seniors or persons with
    disabilities will also be exempt from property taxation"*, on top of the existing exemption for
    alterations and additions to an existing home. Directly relevant to any family doing an
    accessibility renovation. Flagged, not authored — out of this row's scope.
- **Catchment, per municipality:** **all twelve.** Niagara Region owns the programme; every local
  treasurer is a counter. Confirmed at two ends of the region independently (West Lincoln page and
  Niagara Falls page, plus the Region's own page). West Lincoln is notable only as the one of six
  west-Niagara municipalities the finder checked that publishes it — that is a fact about municipal
  websites, not about eligibility.
- **Dated facts:** *"Applications are annual and are due **28 February of the year following the
  tax year**; eligibility must be re-established each taxation year."* The deferral itself is a
  standing debt: it becomes payable when the property is sold or ownership transfers.

---

### N050 NOTL day-camp financial assistance (Town of Niagara-on-the-Lake)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Town of Niagara-on-the-Lake, Recreation Programs. Municipal. PASS.
  2. *URLs* — `https://www.notl.com/day-camps` — **200, 26,330 B** (the finder's 174,728 B was the
     un-gzipped raw with inline assets; same page, read in full). PASS.
  3. *Catchment* — *"For **Niagara-on-the-Lake residents**…"*; non-residents may register at a
     higher rate but the assistance is resident-only. **1/12.** PASS.
  4. *Population match* — ⚠ **FAIL on a disability hook.** There is **not one word** about
     disability, special needs, 1:1 support, inclusion support or accommodation anywhere on this
     page (I grepped `accessib|special need|1:1|one-on-one|inclusi|disabilit|support worker|adapt`
     — the only hits are the site-chrome "Accessibility" nav link, three times). It is a pure
     affordability route. Ships only under the income-with-a-hook carve-out, and the hook is
     supplied by the child, not the page.
  5. *Contact* — programs@notl.com and 905-468-4FUN (4386) confirmed verbatim. ⚠ **Added:** the
     page also publishes **905-468-3266 ext. 401 or 402** for Town recreation staff (registration
     and the multi-child discount) — the register row had neither. PASS after completion.
  6. *Current operation* — 2026 camp dates, 2026 fees, and a live site-wide alert (*"We're
     continuing to support residents as our community recovers from the **recent flooding**"*).
     Live. PASS.
- **What moved:**
  - ⚠ **The most useful correction: the Town's vague offer is not the real route.** The same page
    publishes a **second, concrete, named** subsidy the register row does not mention:
    *"**Subsidy & Funding:** Financial assistance is available through the **Niagara Region** to
    approved applicants, covering **all or part of your child care costs**. For additional details
    about the **Child Care Subsidy Program** available in the Niagara Region visit: Apply for Child
    Care Assistance – Niagara Region."* That is the CMSM's child-care fee subsidy, it is
    region-wide, and it is the answer a family should be given first. The Town's *"the Town **may**
    offer support"* is the fallback, not the headline.
  - ⚠ **The "(2025 rates)" staleness is narrower than the register says.** The label attaches only
    to PD Day ($44.00 / $49.25), March Break ($165.00 / $183.75) and Winter Break ($44.00 /
    $49.25). **Summer Day Camp 2026 carries current, unlabelled 2026 rates: Resident $197.75 /
    Non-Resident $225.25 per week, extended care $6.50 per use.** Do not tell a family the summer
    number is stale.
  - **Added:** Summer Day Camp is **ages 6–12**, **full-week registration only**, 8:45 a.m. –
    4:30 p.m., ten weeks, at Centennial Sports Park and Arena, 1565 Four Mile Creek Road, Virgil.
    The register row said only "camp ages as published per programme".
  - **Added:** a **15% multi-child discount** for three or more children in the same camp week,
    applied to the third child onward, arranged through staff at ext. 401/402 (or refunded after
    an online registration). For a family with siblings this is worth more than the unpublished
    Town assistance.
  - **Added, and it is an access barrier:** resident registration for Summer Day Camp opened
    **16 March 2026** and non-resident **23 March 2026** — five months before a family reading
    this in August. Camp is full-week-only with a fixed opening date, so "contact programs@notl.com
    to inquire" in August is very likely too late for the current season.
  - Confirmed verbatim, unchanged: the financial-assistance sentence, programs@notl.com,
    905-468-4FUN, ActiveNet as the registration platform, and the before/after-care rule
    (*"not offered during single-day registrations"*).
- **Catchment, per municipality:** Niagara-on-the-Lake **only** (1/12) for the Town assistance.
  The Niagara Region Child Care Subsidy it points at is **12/12**.
- **Dated facts:** *"The 2026 summer camp season ran from late June to late August 2026;
  registration opened 16 March 2026 (residents) and 23 March 2026 (non-residents) and those dates
  have passed."* PD/Winter/March Break camp dates for the 2026–27 school year are not yet
  published. Fees labelled "(2025 rates)" apply to those three camps only.

---

### N136 NOTL StopGap Ramp Program
- **VERDICT:** SHIP-THIN — **and it must be written as an environment fact, not as a benefit**
- **Six tests:**
  1. *Entity* — Town of Niagara-on-the-Lake + the **StopGap Foundation** (a national registered
     charity; the Town's page links its site and the ramp agreement is signed with the Foundation).
     Two independent bodies, one municipal. PASS.
  2. *URLs* — `https://www.notl.com/accessibility` — **200, 27,885 B**, read in full. PASS.
  3. *Catchment* — *"Be located within the Town of Niagara-on-the-Lake"*, with the page's own
     emphasis on the **downtown core**. **1/12.** PASS.
  4. *Population match* — ⚠ **the applicant is a BUSINESS, not a family.** The beneficiary is
     *"residents and visitors with mobility challenges… individuals using mobility devices, pushing
     strollers, or facing other access challenges."* The finder's headline —
     *"a real municipal ramp programme, **but it is BUSINESS-facing**"* — is **confirmed exactly**.
     A caregiver cannot apply for a ramp for their own home through this. FAIL as a benefit row;
     PASS as an environment/context row.
  5. *Contact* — communications@notl.com for the photo requirements (confirmed); general Town line
     905-468-3266. PASS.
  6. *Current operation* — a published 2026 application window and a Report to Council. PASS.
- **What moved:**
  - **Verdict shape changed.** The register row sits in a candidate pile of family-facing benefits.
    Under the project's disability-relevance rule this is **routing/environment knowledge**: it tells
    a wheelchair user which NOTL storefronts they can now enter, and it tells a family who owns a
    small business that they can get a free ramp. It should not be presented to a caregiver as
    something they apply for.
  - **⚠ TWO MUCH MORE CONSEQUENTIAL THINGS SIT ON THE SAME PAGE AND ARE IN NO BATCH ROW.**
    1. **NOTL Snow Shovelling Assistance** — verbatim: *"If you or someone you know could use a
       helping hand with snow removal, the Town is here to connect you with local volunteers…
       Fill out our Snow Shovelling Assistance Request Form online **or give us a call at
       905-468-3266 ext. 0**, and Staff will complete the form for you… A willing volunteer will
       contact you directly… **While Town Staff will do their best to match requests with willing
       volunteers, please note that assistance cannot be guaranteed.**"* Form at
       `https://www.notl.com/webform/shoveling_assistance`. **No income test, no age test, no
       disability test is published** — it is open to anyone who needs it. This is the *only*
       snow answer for a NOTL family and this batch's other three snow rows are all Niagara Falls,
       St. Catharines or region-wide. **Strongly recommend authoring it.**
    2. **The Joint Accessibility Advisory Committee (JAAC)** — the shared accessibility body for
       the small municipalities that have no committee of their own. ⚠ **The page contradicts
       itself about who is in it.** One paragraph: *"a partnership between **seven** communities in
       Niagara: Thorold, Pelham, Niagara-on-the-Lake, Lincoln, West Lincoln, Grimsby **and Port
       Colborne**."* Another, further down the same page: *"a partnership between **6** communities
       in Niagara: Thorold, Pelham, Niagara-on-the-Lake, Lincoln, West Lincoln, and Grimsby."*
       Port Colborne is in one list and not the other. **Do not ship a membership count from this
       page** — cite it as six named plus Port Colborne unresolved, or verify against a second
       municipality's page.
  - Confirmed verbatim and unchanged: the free-of-charge/limited-number/first-come basis, the
    2–7 inch single-step test, the landlord-consent clause, the photo-and-measurement requirement,
    the storage-and-maintenance undertaking, and the **$2 million liability insurance** requirement.
  - **Added:** one heritage-approved colour for all ramps; **no business branding, decals or logos**;
    ramp length is **six times the step height** and a user needs **42″** of turning space beyond it
    — the last figure is the one that tells a wheelchair user whether a given ramp will actually work.
- **Catchment, per municipality:** Niagara-on-the-Lake **only** (1/12), downtown-core weighted.
  JAAC (above) reaches **six or seven** of the twelve — Thorold, Pelham, NOTL, Lincoln, West
  Lincoln, Grimsby, and possibly Port Colborne.
- **Dated facts:** *"The 2026 ramp application window **ran 27 March – 15 May 2026 and has
  closed**; the Town describes the programme as recurring (*'once again accepting applications'*)
  but has published no 2027 window."* The page's present-tense "is now accepting applications" is
  stale as of 22 August 2026 and must not be reproduced.

---

### N008 Seniors Utility Relief Fund (SURF) — Town of Fort Erie
- **VERDICT:** REJECT (out of population) — **but keep the finding as a verified Fort Erie absence**
- **Six tests:**
  1. *Entity* — Town of Fort Erie. Governmental. PASS.
  2. *URLs* — programme page `/living-in-fort-erie/water-wastewater-stormwater/seniors-utility-relief-fund/`
     **200, 92,373 B**; live application form `https://forms.forterie.ca/Application-for-Credit-Seniors-Water-Sewer`
     **200, 126,466 B**. Both loaded and read. PASS.
  3. *Catchment* — Town of Fort Erie property owners who are Town water customers. 1/12. PASS.
  4. *Population match* — ⚠ **FAIL, and it is not close.** Four ANDed criteria, quoted in full from
     the page: *"Be **65 years of age or older** on December 31, 2025 · Receive a **Guaranteed
     Income Supplement** under the Old Age Security Act · Be a Town of Fort Erie **property owner
     and live at the property** · Be a Town of Fort Erie **water customer**."* The live application
     form repeats them: *"1. The applicant must be **65 years of age or older**… 3. The applicant
     must be in receipt of benefits from the **Guaranteed Income Supplement (GIS)** program."*
     **There is no ODSP branch and no disability branch anywhere on either artifact.** GIS requires
     OAS, so this is a 65+-only benefit and 65+ is deferred scope for V1.
  5. *Contact* — Town of Fort Erie, 1 Municipal Centre Drive, L2A 2S6, 905-871-1600. PASS.
  6. *Current operation* — © 2026 footer, a live 2026 tax alert on the same template, and a working
     2026 online form. Operating. PASS.
- **What moved:**
  - **REJECT, on the population test, not on existence.** Everything the finder recorded is true —
    the $140.00 amount, the November credit, the non-transferable/no-cash-refund terms, the
    1 May – 31 October window — and the finder's own header already says *"seniors-only"*. The
    register row nonetheless placed the seniors eligibility text in the **`disability_hook`**
    field, where a merge would read it as the hook. It is the opposite: it is the exclusion.
  - **Staleness flag CONFIRMED and it is a live defect, not cosmetic.** The page's age test still
    reads *"65 years of age or older on **December 31, 2025**"* while the **2026** application
    window (1 May – 31 October) is open right now. A resident who turned 65 during 2026 cannot tell
    from the page whether they qualify.
  - **⭐ The real, shippable finding here is an ABSENCE, and it is directly actionable.** Fort Erie
    is the one municipality in this batch whose water-relief programme has **no disability route**,
    where two neighbours do: Niagara Falls gives an ODSP recipient a **$102 water rebate** (N015)
    and St. Catharines gives an ODSP recipient a **standing penalty-free payment extension**
    (N025). **Method and grain:** own-site read of the Town of Fort Erie's complete
    `/living-in-fort-erie/water-wastewater-stormwater/` section menu (Basement Flooding · Bulk
    Water Stations · Drinking Water Quality Management · Drinking Water Quality Reports · Locates ·
    Paying a Water Bill · **Seniors Utility Relief Fund** · Watermain Flushing) plus the live
    application form, both loaded in a browser-headered fetch on 2026-08-22. **Grain: the Town of
    Fort Erie's water/wastewater programme set.** Finding: *no municipal water or utility relief
    keyed to disability or to ODSP exists in Fort Erie; the only relief is age-65-and-GIS.*
    This is a "no programme keyed to disability", **not** "no help available" — a Fort Erie family
    still has the Region's discretionary benefits (N122) and the Region-wide tax deferral (N042).
- **Catchment, per municipality:** Fort Erie only (1/12). The absence finding is at the same grain.
- **Dated facts:** *"The application window runs **1 May – 31 October each year** and is open today
  (22 August 2026); the credit is applied to the water account **in November**."* The page's
  *"65 … on December 31, **2025**"* is a stale reference year on a live 2026 window — quote it as
  the page's text, never as the rule.

---

### N027 Wellness for All (City of Welland)
- **VERDICT:** SHIP-WITH-CORRECTION — thin, and correctly labelled by its finder
- **Six tests:**
  1. *Entity* — City of Welland, Recreation, Sport and Culture division. Municipal. PASS.
  2. *URLs* — `/community-and-recreation/welland-community-centre/wellness-for-all/` **200,
     17,428 B** (gzipped; same page the finder read at 89,987 B raw). Parent
     `/community-and-recreation/welland-community-centre/` present in the section menu. PASS.
  3. *Catchment* — *"applicants must be a **resident of Welland**."* **1/12.** PASS.
  4. *Population match* — ⚠ the finder's own words: *"**NONE.** Not one word about disability
     anywhere on the page."* **CONFIRMED** — I grepped the full body; the criteria are residency,
     demonstrated financial limitation, age-bracket funding availability and an interview. Ships
     only as an affordability route, and the row must say so in its own text so a family is not
     sent expecting a disability programme.
  5. *Contact* — **CONFIRMED verbatim**: *"Recreation, Sport and Culture, Welland Community Centre,
     145 Lincoln St., Welland, ON L3B 6E1, **905-735-1700 x4000**, **recreation@welland.ca**"*, plus
     the Facebook/Instagram handles. PASS.
  6. *Current operation* — ⚠ **weak, as the finder said.** No date, no amount, no form, no policy
     number on the page. What supports it: the page is a live leaf in a maintained section menu on
     a site the City has just relaunched (banner: *"Welcome to our refreshed website!"*). PASS-thin.
- **What moved:**
  - ✅ **The finder's flagged mis-attribution is CONFIRMED, and it points the way the finder said.**
    The exclusion *"Grants cannot be awarded in conjunction with other subsidy programs"* sits under
    the **Jumpstart** bullet in the "Available community funding" list — it is **Jumpstart's** rule,
    not Wellness for All's. Anyone folding this row must not attach it to the City programme.
  - **Added — the two partner funders' own contacts, which the register row does not carry:**
    **KidSport (18 years and under)** — 905-708-7364 · shari@kidsportniagara.ca · kidsportniagara.ca;
    **Jumpstart (4 to 18 years)** — 905-788-0744, **and that number is The Hope Centre**, i.e. the
    Welland door to Jumpstart is a community agency, not Canadian Tire. Both are hard age gates:
    **neither reaches an adult**, which matters because Wellness for All itself publishes no age gate.
  - **Added — the capacity caveat, in the City's own words:** *"funding must be available in the
    applicant's **age bracket**"*, and the programme *"relies on **donations** from community groups,
    local businesses, and individuals… All donations are **matched dollar for dollar** by the City."*
    It is a donation pool with age buckets that can run dry, not an entitlement. Say that.
  - **Added — the access burden:** *"completion of an application form and **follow-up interviews**
    are required"*, and **no form is linked on the page**. The route is a phone call to the division.
  - **Added — accessibility contact:** the City publishes a **Toll-free TTY 1-866-273-5094** and a
    general line 905-735-1700 (Civic Square, 60 East Main St.).
  - **Freshness flag:** welland.ca has just been rebuilt ("refreshed website"); this URL should be
    re-checked at the next freshness pass rather than trusted for the full 6-month window.
- **Catchment, per municipality:** Welland **only** (1/12). KidSport Niagara and Jumpstart are
  region-wide bodies reached through this page, but the City programme is Welland-resident-only.
- **Dated facts:** none published — no deadline, no intake window, no amount. That absence is
  itself the fact to record.

---

### N028 Welland Summer Day Camp (City of Welland)
- **VERDICT:** SHIP-WITH-CORRECTION — **the finder was right on every checked fact; the REGISTER
  ROW is the thing that is broken**
- **Six tests:**
  1. *Entity* — City of Welland, Recreation, Sport & Culture Division. Municipal. PASS.
  2. *URLs* — camp page `/community-and-recreation/learn-and-play/welland-summer-day-camp/`
     **200, 20,597 B**; subsidy form `/media/cy0j3vch/subsidy-request-form.pdf` **200, 220,833 B,
     application/pdf**, 1 page, text extracted with `pypdf` and read in full. Parent and child both
     live. PASS.
  3. *Catchment* — *"Applicants must be **residents of Welland**"* for the subsidy; non-residents
     may attend at the higher rate. **1/12.** PASS.
  4. *Population match* — ⚠ **this row's value is that it answers the disability question with a
     NO plus a workaround**, which is rarer and more useful than silence. Verified verbatim on the
     live page: *"The recreation, sport, and culture division's programs are fully inclusive and
     welcome all children. If your child requires any extra support, please complete the personal
     information form and indicate this to a customer service clerk. If parents with children
     requiring additional support are already connected to **Community Living Welland Pelham**,
     they should contact their **family support coordinator**. **The City does not provide
     one-to-one support. Campers may bring their own support worker at no additional cost, and they
     will be included as a camper.**"* PASS.
  5. *Contact* — the PDF's own letterhead: **City of Welland, Recreation, Sport & Culture Division,
     145 Lincoln Street, Welland ON L3B 6E1 · Phone 905-735-1700 Ext 4000 · Fax 905-732-6187 ·
     recreation@welland.ca.** Matches the register row exactly. PASS.
  6. *Current operation* — the strongest in the batch: page and forms all explicitly 2026-dated,
     nine weeks 6 July – 4 September 2026, week-by-week themes and locations published. PASS.
- **What moved:**
  - ⚠ **THE BIGGEST SINGLE DEFECT I FOUND: the register row is gutted.** `batch_4.csv` carries only
    `currency_evidence` and `rationale` for N028 — **`catchment`, `disability_hook`, `ages`, `cost`
    and `route` are all EMPTY**, and the whole inclusion paragraph, the subsidy form's guidelines,
    the fee table and the refund policy are absent. The finder's block in
    `01_municipal_sub_east.md` has all of it. This is the wave brief's lossy-ingest pattern, and
    the fix is to re-fold the finder block, not to re-verify. **I re-verified the finder block
    line-by-line against the live page and PDF and every quoted fact is correct.**
  - Verified verbatim from the live page: ages **4 to 12**; **full week resident $172 / non-resident
    $207**; four-day week (Aug 4–7) **$136.60 / $165.60**; **Leaders in Training ages 13–15,
    two-week sessions, $232 / $256**; late pick-up **$10 per child**; nine weeks **6 July –
    4 September 2026**; **weeks 1–8 at Diamond Trail School, 315 Southworth Street**; refund
    tiers **$10 / $78 / no refund** at >30, 15–30 and <15 days; *"A notification by email or phone
    will not constitute a proper withdrawal request."*
  - Verified verbatim from the PDF: *"Each approved child will receive **one week** of camp
    subsidized, subject to availability"*; *"Applicants must be residents of Welland"*;
    *"**Specific income thresholds apply; details available upon request**"* (i.e. unpublished);
    *"available for children aged **4-12**"*; *"Children receiving financial assistance must attend
    the **full week**… **Unexplained absences may affect eligibility for future subsidy support**"*;
    first-come-first-served with no guarantee; a required **follow-up survey**; a
    **"Referral Agency & Contact Name"** field; and the internal **"Sponsorship Fund"** box.
  - **Added — a hard rule the finder did not state:** *"**Transferring weeks is not permitted.**"*
    Combined with the $78 fee at 15–30 days, a family whose child has a bad first week is stuck.
  - **Added:** subsidy decisions are communicated *"by a Customer Service Clerk **OR** Recreation
    Coordinator"*; all staff are certified in First Aid, CPR and High Five®.
- **Catchment, per municipality:** Welland **only** (1/12) for the subsidy; the camp itself takes
  non-residents at a higher fee, so a **Pelham** family can attend but cannot be subsidised — and
  Pelham has no camp of its own in this batch. Community Living **Welland Pelham** (see N198) is the
  named support route and *does* cover both.
- **Dated facts:** *"The 2026 camp runs **6 July – 4 September 2026** — it is **still running
  today, 22 August 2026**, and has not ended."* Leaders in Training **Session 4 (24 August –
  4 September 2026) has not started yet**. Refund tiers are measured in days before the registered
  week, so they read the same in any window.

---

### N057 Young Caregivers Association
- **VERDICT:** SHIP-WITH-CORRECTION — **the published phone number is wrong**
- **Six tests:**
  1. *Entity* — Young Caregivers Association®, a registered charity established 2003, with an
     org-owned domain (`youngcaregivers.ca`), a board of directors, a published 2023–2026 strategic
     plan and a 2023-24 annual report; independently listed on **hnhbhealthline.ca**
     (`displayService.aspx?id=182598`, an Ontario Health atHome platform). Two witnesses, two
     backends. PASS.
  2. *URLs* — `https://youngcaregivers.ca/` **200, 56,634 B**; `/contact-us/` **200, 61,837 B**;
     `/what-we-do/powerhouse/` **200, 54,748 B** (note the register's `/powerhouse/` redirects to
     `/what-we-do/powerhouse/` — repoint). PASS.
  3. *Catchment* — see below; the register's "Niagara Region" is right but incomplete.
  4. *Population match* — ⚠ **the in-scope hook is the CARE RECEIVER's disability, not the
     client's.** The client is the child or young person doing the caring. Ages, now first-party:
     **5 to 25**. This is one of very few young-carer services in Ontario and it reaches the
     sibling population Layer 1 barely touches. PASS.
  5. *Contact* — ⚠ **REJECTED AS CARRIED.** The register says *"905-397-4201 · **Alicia Pinelli,
     Family Navigator**"*. On the organisation's own contact page, **905-397-4201 does not appear
     anywhere**, and Alicia Pinelli's published direct line is **905-708-4351**. Her published
     title is also different: **"Young Caregiver & Family Counsellor (Niagara & Virtual)"**, not
     "Family Navigator". PASS only after correction.
  6. *Current operation* — ⚠ **mixed.** The healthline record was updated **6 April 2026**
     (registry: strong for existence, weak for currency). The org's own site carries a **"©2025"**
     footer, a **2023-24** annual report as its latest, and an **"Interim** Executive Director" —
     all signs of a body in transition. PASS-thin; recommend a phone confirmation before shipping
     any named staff line.
- **What moved:**
  - **The phone number.** See test 5. This is the batch's clearest instance of the brief's
    label-reading failure: a live-looking number attached to a real named person who publishes a
    different one.
  - **Added — four named Niagara staff lines, split by the child's age**, which is how a family
    actually needs to route: **Hannah Melone, Program Coordinator Ages 5-12 (Niagara), 905-932-4708,
    hannahm@youngcaregivers.ca** · **Lyndzey Follington, Program Coordinator Ages 12-25 (Niagara &
    Virtual), 289-241-2701, lyndzeyf@youngcaregivers.ca** · **Alicia Pinelli, Young Caregiver &
    Family Counsellor (Niagara & Virtual), 905-708-4351, aliciap@youngcaregivers.ca** ·
    **Chrissy Sadowski, Interim Executive Director, 905 708 4367**. Head office fax **289-362-2342**.
  - **Added — ages 5 to 25**; the register's `ages` field was empty.
  - **Added — what Powerhouse™ actually is**, in the org's words: *"summer camp · weekly respite ·
    life skills · counselling (group and individual) · teen programs · young adult programs"*, plus
    **Powerhouse™ in Schools**, delivered *"since 2014… in partnership with school boards in
    Niagara and Haldimand Norfolk Regions."* **"Weekly respite" for a young carer is a distinct
    and unusual offer** and it is the reason to carry this row.
  - **Added — a SECOND office, outside Niagara:** *"Haldimand-Norfolk HAMILTON BRANT Centre, c/o
    Haldimand Abilities Centre, 42 Main St. South, Hagersville, ON N0A 1H0"*, with a counsellor
    covering **"HN, Hamilton, Brant & Virtual"** (Jenna Miller, 905-932-0799). **This body also
    serves Hamilton, a covered area, and we carry nothing for it there.** Flag for the Hamilton
    catchment, not for a duplicate Niagara row.
  - **Scope correction:** the org now presents itself as *"**Canada's** leading charity dedicated
    to service, awareness, and empowerment for Young Caregivers and their families **nationwide**."*
    Its **direct service delivery is still Niagara + Haldimand-Norfolk + Hamilton/Brant**, per the
    staff list and the Powerhouse page. Do not write "national service" and do not write
    "Niagara-only".
  - Confirmed: address **318 Ontario St, Unit 7A, St. Catharines L2R 5L8**; the service is
    **free**; the route is the information-request/registration form on the contact page (with a
    separate *"Refer a Young Caregiver"* path).
- **Catchment, per municipality:** delivered **from one office in St. Catharines, plus virtual**.
  The org states "Niagara Region" and two of the three Niagara roles are explicitly **"(Niagara &
  Virtual)"**. So: **nominally 12/12, in practice St. Catharines in person and virtual everywhere
  else.** For **Wainfleet, West Lincoln, Pelham, Lincoln and Niagara-on-the-Lake** the honest answer
  is *"virtual, or a drive to St. Catharines"* — the in-person 5-12 coordinator is not marked
  virtual. **Do not write this row as though a Wainfleet child can attend weekly respite locally.**
- **Dated facts:** none programme-side. Site-side: ©2025 footer and a 2023-24 annual report as of
  22 August 2026 — record as *"the organisation's own site has not refreshed its copyright or
  annual report into 2026; the healthline record was refreshed 6 April 2026"*, not as "defunct".

---

### N058 Contact Niagara for Children's and Developmental Services
- **VERDICT:** SHIP-WITH-CORRECTION — **and it is NOT a duplicate of Contact Hamilton**
- **Six tests:**
  1. *Entity* — ⚠ **checked against the Hamilton-shared-systems rule and it PASSES the check.**
     `grep -i 'Contact Niagara' data/local_resources.csv data/programs.csv` → **0 hits**; we carry
     **`loc_contact_hamilton`** with `serves_municipalities = Hamilton` only. **Developmental
     Services Ontario's own provincial funded-services page** lists, under *"Children's Services:
     If you are looking for information or services for a child/youth under the age of 18, please
     contact your local children's access centre"*, four separate bodies: **Contact Brant ·
     Haldimand-Norfolk REACH · Contact Hamilton · Contact Niagara.** They are peers, not one body
     with two doors. **Author the Niagara row; do not extend Contact Hamilton's catchment.**
     (By contrast I confirmed `loc_dsohnr` and `loc_passport_hn` **already carry
     `serves_municipalities = Hamilton|Niagara|Haldimand|Norfolk|Brant`** — those two need nothing.)
     Corroboration: org domain + a governmental listing (dsontario.ca) + hnhbhealthline.ca
     (`id=183246`). **Two backends plus a government page.** PASS.
  2. *URLs* — `https://www.contactniagara.org/` **200, 20,342 B**, read in full. PASS.
  3. *Catchment* — "Niagara Region", all twelve, as the province's single children's access
     centre for the area. PASS.
  4. *Population match* — children and youth **under 18** with developmental, emotional or
     behavioural concerns, plus a **Transitional Aged Youth** stream that bridges to adult
     services. Squarely in-population. PASS.
  5. *Contact* — see below; the register carried one of five published numbers and one of two
     offices.
  6. *Current operation* — a live "NEW!" banner for a Niagara Community Foundation–funded
     **1-2-3 Magic** parenting programme, membership in the **Niagara Ontario Health Team**, and a
     healthline record refreshed **17 February 2026**. PASS.
- **What moved:**
  - **⭐ The single most valuable routing fact in this batch, and it belongs in the row:**
    Contact Niagara is the published intake front door for **nine** Niagara children's and
    developmental bodies — its own partner list names **Bethesda Children's Services · Community
    Living St. Catharines · Community Living Fort Erie · Community Living Welland/Pelham ·
    Community Living Grimsby, Lincoln, West Lincoln · Community Living Port Colborne/Wainfleet ·
    Niagara Support Services · Niagara Training & Employment Agency · Niagara Children's Centre**,
    plus regional resources CPRI, McMaster Child and Youth Mental Health and Lynwood Charlton Centre.
    **Six of those nine are other rows in this very batch** (N074, N079, N080, N152, N189, N198).
    One number reaches all of them.
  - **The age rule, and it is the area's routing spine:** *"Call **Contact Niagara at 905-684-3407**
    for children's services · call **Developmental Services Ontario Hamilton-Niagara Region at
    1-877-376-4674** for adult services."* **Under 18 → Contact Niagara. 18+ → DSOHNR.** The DSO's
    own site corroborates the split by listing Contact Niagara only under Children's Services.
  - **Added — four contacts the register does not carry:** **Toll-free 1 800 933 3617** ·
    **TTY 905 684 6289** · fax 905 684 2728 · **info@contactniagara.org**.
  - **Added — a SECOND office, in a second municipality:** **Youth Wellness Hub Niagara,
    225 East Main St., Welland ON L3B 3W7, 905 229 9946.** The register had St. Catharines only.
    This is the Waterloo "two offices where the register had one" pattern.
  - **Added — the named service streams**, each its own door: Youth Wellness Hubs Ontario (YWHO)
    Niagara · Developmental Services · **Transitional Aged Youth** · **Autism Services** · Youth
    Justice (Extrajudicial Measures) · **Fetal Alcohol Spectrum Disorder (FASD) Program** ·
    **Coordinated Service Planning** · Niagara Child & Youth Mental Health Services · **1-2-3 Magic**
    parenting. **Coordinated Service Planning** is the named provincial service for a child with
    multiple complex special needs and it is the one a caregiver most often cannot find.
  - **Added — the four published "GET STARTED" routes**, which differ by who is asking:
    Individuals and Families · Professionals · Physicians (web form and PDF) · TAY Referrals
    (web form and PDF).
  - Confirmed: **23 Hannover Drive, Unit 8, St. Catharines ON L2W 1A3**, **905 684 3407**.
- **Catchment, per municipality:** **12/12** as the access agency — every one of the twelve routes
  a child through this number. In-person service is at **St. Catharines** and **Welland**; the other
  ten municipalities reach it by phone. That is genuinely fine for an intake body and should be
  said plainly rather than left implied.
- **Dated facts:** none in the programme. The 1-2-3 Magic banner is undated — phrase as *"as of
  August 2026 the agency advertises a new Niagara Community Foundation-funded 1-2-3 Magic parenting
  programme"*, not as a permanent offering.

---

### N061 Niagara Regional Housing — Niagara Renovates (homeowner stream)
- **VERDICT:** SHIP-WITH-CORRECTION — **the programme is CLOSED for 2026 and the register does not say so**
- **Six tests:**
  1. *Entity* — ⚠ **name correction required, per the structural addendum.** The register's entity
     is *"Niagara Regional Housing"*. NRH has been **absorbed into Niagara Region**; the programme
     now lives under **Niagara Region Housing Services** at `niagararegion.ca`, and `nrh.ca`
     redirects. The row must be authored as **Niagara Region (Housing Services)**, with "Niagara
     Regional Housing" carried only as a legacy alias. PASS after renaming.
  2. *URLs* — ⚠ **the register's URL is a truncated fragment** (`niagararegion.ca/government/
     incentive-programs...`). **Resolved and verified:** parent
     `/housing-homelessness/housing/homeowners/default.aspx` **200, 12,680 B**; child
     `/government/incentive-programs/affordable-housing/renovations.aspx` **200, 18,495 B**, read
     in full. Note the finder's structural observation is right — the child sits under
     `/government/incentive-programs/`, not under `/housing-homelessness/`. PASS after correction.
  3. *Catchment* — **12/12, and it is genuinely per-municipality** (see below).
  4. *Population match* — *"Permanent modifications to increase accessibility for the occupant"*,
     with named eligible works: *"Ramps · Handrails and chair / bath lifts · Height adjustment to
     counter tops · **Cues for doorbells / fire alarms**."* Income-based with an explicit
     disability hook, so in scope. PASS.
  5. *Contact* — **905-980-6000 ext. 3954** and an "Email Niagara Renovates Program" form,
     confirmed on both the homeowner and the landlord page. The finder's observation that the same
     extension and mailbox serve both streams is **confirmed**. PASS.
  6. *Current operation* — ⚠ **this is the finding.** See below. PASS on existence, and the
     currency verdict is "open in 2027, closed now".
- **What moved:**
  - **⚠⚠ THE HEADLINE, and no index would ever have caught it.** The Region's own page opens with
    **"This program is closed for 2026. Applications will reopen in 2027."** The register row was
    built from a **healthline record refreshed 28 July 2026 — three weeks before the sweep — that
    shows the programme as available.** This is the brief's registry rule measured live: *strong
    for existence and catchment, weak for currency.* A family sent to apply today is sent to a
    closed door. **This must be in the row.**
  - **⭐ Added — a twelve-number, genuinely per-municipality eligibility test, published in full.**
    The home's value must be **below the average MLS resale price for the applicant's own
    municipality**: **Fort Erie $569,358 · Grimsby $856,692 · Lincoln $766,788 ·
    Niagara-on-the-Lake $1,239,504 · Niagara Falls $679,086 · Pelham $922,185 · Port Colborne
    $597,898 · St. Catharines $639,258 · Thorold $689,935 · Wainfleet $597,898 · Welland $568,461 ·
    West Lincoln $826,500.** This is exactly the per-municipality grain this area needs and it is
    the strongest single artifact I found: a NOTL family and a Welland family face ceilings that
    differ by more than $670,000.
  - **Added — the income and asset tests, which the register omits entirely:** total household
    income at or below **1 bedroom $56,000 · 2 bedrooms $65,500 · 3 bedrooms $71,000 · 4 or more
    bedrooms $83,500**; **assets not over $40,000**; no liens or charges except a first mortgage.
  - **Added — it is a LOAN registered on title, not a grant, and that is the fact a family must
    hear first.** *"Funding is provided as a fully forgivable loan, which is written off at an equal
    rate over a **10 year** period… The loan is **registered on title in second position** for a
    period of 10 years."* Default — full balance repayable — if *"The home is sold · The homeowner
    stops living in the unit as their primary residence · The funding is used for other purposes ·
    The homeowner has misrepresented information."* **The accessibility portion is the exception:**
    *"The maximum loan amount includes a portion for accessibility repairs, if required, of **up to
    $5,000 that does not need to be repaid**."*
  - **Added — one shot, ever:** *"Households are allowed **one application** under the Niagara
    Renovates Program"*, and prior recipients of the Homeownership Program, CMHC funding or
    Niagara Renovates are excluded until their 10-year forgivable period ends.
  - **Added — hard procedural gates:** work must **start within 30 days** of final approval;
    *"Work that started **before** written approval by Housing Services is **not eligible**"*;
    contractors must supply **WSIB and insurance** copies; Housing Services conducts a **title
    search** and **inspections before, during and after**, over and above building-permit
    inspections; legal and title costs are added to the approved amount.
  - **Added — the exclusions, verbatim, one of which is ambiguous and must be quoted not
    paraphrased:** *"Landscaping · Routine maintenance · Cosmetic renovations and repairs ·
    **Repairs on any detached dwellings**."* That last clause reads oddly in a homeowner
    programme; **quote it and tell the family to ask**, do not interpret it.
  - **Note an asymmetry worth recording:** the homeowner page publishes **no maximum loan amount**
    at all, while the landlord page (N139) publishes a complete table. Do not invent a homeowner cap.
- **Catchment, per municipality:** **all twelve**, with a **different property-value ceiling in
  each** (list above). Delivered centrally by Niagara Region Housing Services, 1815 Sir Isaac Brock
  Way, Thorold — no municipal counter, so the small municipalities are not disadvantaged on access.
- **Dated facts:** *"The programme is **closed for 2026**; Niagara Region states applications will
  **reopen in 2027** and publishes no opening date."* The forgivable period is **10 years from the
  loan**, and the loan is due immediately on sale or on ceasing to occupy — both read the same in
  any window.

---

### N139 Niagara Renovates Program for MULTI-UNIT LANDLORDS
- **VERDICT:** SHIP-WITH-CORRECTION — same closure, and it is **not a family-facing row**
- **Six tests:**
  1. *Entity* — Niagara Region, Housing Services. Same body as N061. Governmental. PASS.
  2. *URLs* — parent `/housing-homelessness/housing/homeowners/default.aspx` **200, 12,680 B**;
     child `/government/incentive-programs/affordable-housing/multi-unit-landlord-renovations.aspx`
     **200, 20,088 B** (register said 19,623 B — same page). Both read in full. PASS.
  3. *Catchment* — rental properties in Niagara. 12/12 in principle. PASS.
  4. *Population match* — ⚠ **the applicant is a LANDLORD.** *"Need permanent modifications to
     increase accessibility for the **occupant's disability**."* A tenant with a disability cannot
     apply; they must persuade their landlord to. **That is the row's actual value and it should be
     written that way** — it is the answer to "my apartment has a step and my landlord says there
     is no money."
  5. *Contact* — **905-980-6000 ext. 3954**, same mailbox as the homeowner stream. Confirmed. PASS.
  6. *Current operation* — same banner: **"This program is closed for 2026. Applications will
     reopen in 2027."** PASS on existence.
- **What moved:**
  - **⚠ The 2026 closure, as with N061** — absent from the register row and decisive.
  - **Added — the complete funding table**, which the register does not carry:
    **2–6 units: $10,000/unit, $25,000/building · 7–15: $10,000/unit, $40,000/building ·
    16–25: $10,000/unit, $55,000/building · 26–35: $10,000/unit, $70,000/building ·
    more than 35: $10,000/unit, $90,000/building.** Plus *"a grant portion for accessibility
    repairs **up to $5,000 per application**, if needed. This does not need to be repaid."*
  - **Added — a 15-year, not 10-year, forgivable period**, and a rent covenant that runs with it:
    *"Have rents at or below the approved average market rents **for the full 15 year forgivable
    period**"*, with default (full repayment) if *"Rents are above the approved average market
    rents during the 15 year forgivable period."* **This is the tenant-protective clause and it is
    the reason a disabled tenant should push their landlord to apply** — the modification comes with
    fifteen years of rent restraint on the building.
  - **Added — eligibility gates:** building must contain **two or more self-contained residential
    units**; no liens except a first mortgage; total existing financing plus the estimated loan must
    not exceed **100% of MPAC assessed value**; **one application for one building per owner ever**,
    and *"Applications for other rental properties owned by the same landlord — whole or in
    partnership — are not eligible"*; prior Niagara Renovates recipients excluded; *"Program funds
    cannot be used for deposits to contractors."*
  - **Added — exclusions:** landscaping, routine maintenance, cosmetic work, and
    **"Conversion of non-residential space to residential space"** (note this differs from the
    homeowner stream's list — do not copy one onto the other).
  - Confirmed the finder's structural point: the child page lives under
    `/government/incentive-programs/`, i.e. a housing benefit filed under economic-development
    incentives, and a sweep of the housing tree alone misses **both** Renovates streams.
- **Catchment, per municipality:** **12/12** in principle. ⚠ In practice it is bounded by where
  multi-unit rental stock exists: **Wainfleet, West Lincoln and Pelham have very little**, so the
  reach in those three is thin even though the rule admits them. The page publishes no
  municipality-level data for this stream (unlike N061's MLS table), so I cannot quantify it —
  recorded as an unsettled limit, not asserted.
- **Dated facts:** *"Closed for 2026; the Region states applications reopen in 2027."* The
  forgivable period is **15 years**, with the rent covenant running for the whole of it.

---

### N068 Canada-Ontario Housing Benefit — Niagara local administration
- **VERDICT:** SHIP-WITH-CORRECTION — as a **new per-CMSM row**, matching the repo's existing pattern
- **Six tests:**
  1. *Entity* — Niagara Region Housing Services administering a provincial benefit. Governmental.
     ⚠ **Carried-check:** `grep` returns 5 hits in `programs.csv`, but they are the **other areas'
     local rows** — `prog_toronto_cohb`, `prog_peel_cohb`, `prog_hamilton_cohb`. The repo's
     established pattern is **one row per Service Manager**, so Niagara needs its own
     (`prog_niagara_cohb`); this is **not** a duplicate and **not** an edit to a generic row.
     Niagara is its own CMSM, so the Hamilton-shared-systems rule does not apply here. PASS.
  2. *URLs* — `/housing-homelessness/affordable-housing/cohb.aspx` **200, 12,124 B**, read in full.
     PASS.
  3. *Catchment* — Niagara Region as Service Manager: **12/12**. ⚠ And the benefit is **portable**:
     *"The benefit is portable and can move with a household to **any community in Ontario**."* PASS.
  4. *Population match* — **"People with disabilities"** is one of six named priority groups.
     Income-based with an explicit disability hook. PASS.
  5. *Contact* — *"households receiving or applying for the Canada-Ontario Housing Benefit can
     contact the **information centre at 1-888-544-5101 or 1-800-263-7776**"*, confirmed verbatim.
     ⚠ **Read the labels:** 1-800-263-7776 is a provincial line and 1-800-263-7215 is the Region's
     own toll-free (in the page footer) — they are different numbers and must not be merged. After
     approval the ongoing contact is **ServiceOntario**, and the **Ministry of Finance** issues the
     payments. PASS.
  6. *Current operation* — a live, maintained Region page describing an active provincial
     programme. PASS.
- **What moved:**
  - ✅ **The finder's "counter-intuitive rule" is CONFIRMED verbatim and it is the row:**
    *"**There is no direct application process for the Canada-Ontario Housing Benefit in Niagara.**
    Eligible households will be contacted by Niagara Region Housing Services or a partnering
    agency."* You cannot apply. This is Waterloo's *"by invitation only"* pattern, in Niagara.
  - **⚠⚠ Added — the trade-off, and it is the most consequential omission in the register row:**
    to receive it you must *"**Consent to be removed from the Niagara Region Housing Services wait
    list if approved for this benefit.**"* A household accepting COHB **gives up its
    rent-geared-to-income wait-list position** — after years of waiting. **A row that omits this
    causes real harm.**
  - **Added — the entry gate:** you must *"Be on **or be eligible to be on** the wait list for
    rent-geared-to-income housing managed by Niagara Region Housing Services"*, and must not
    already receive RGI, another COHB, or any other government-funded housing benefit (social
    assistance shelter payments excepted).
  - **Added — the six priority groups, in the Region's order:** survivors of domestic violence or
    human trafficking · homeless or at risk of homelessness · Indigenous persons · seniors ·
    **people with disabilities** · young adults.
  - **Added — how the amount is set:** *"the difference between **30 per cent of a household's
    income** and the **average market rent** in the area. For those on social assistance, it helps
    cover the difference between the **shelter allowance** and the cost of rent and utilities, up to
    the average market rent."* Paid monthly by the **Ministry of Finance**, to the household **or to
    the landlord if they choose**.
  - **Added — the annual condition that quietly ends benefits:** *"Each year, households must
    complete an **annual review**… **All household members over 17 must file a federal income tax
    return** for the most recent year to remain eligible."* For a family with a young adult who has
    never filed, this is a live risk.
- **Catchment, per municipality:** **12/12** — administered centrally by the Region, no municipal
  counter, and portable across Ontario once granted. No small-municipality disadvantage.
- **Dated facts:** none dated. The annual review is a **recurring yearly** condition — phrase as
  *"a review every year, with tax filings required from every household member over 17"*, not as a
  one-time step.

---

### N197 Victim/Witness Assistance Program (V/WAP) — St. Catharines and Welland courthouses
- **VERDICT:** SHIP-WITH-CORRECTION — **the disability hook is an eligibility clause, not a description**
- **Six tests:**
  1. *Entity* — **Ministry of the Attorney General**, Ontario. Governmental, first-party. PASS.
  2. *URLs* — ⚠ **the register carried no URL at all** (only "healthline node 10464"). **Resolved:**
     `https://www.ontario.ca/page/victimwitness-assistance-program` — **200, 29,220 B**, read in
     full. Three plausible guesses **404ed with 27,495–27,517-byte bodies** —
     `/page/victim-witness-assistance-program`, `/page/help-victims-crime`,
     `/page/services-victims-crime` — another instance of the large-body-404 trap; the live slug
     has **no hyphen between "victim" and "witness"**. ⚠ Also recorded for the tree: the legacy
     ministry host **`attorneygeneral.jus.gov.on.ca` now fails TLS with an EXPIRED CERTIFICATE** —
     do not link it. PASS after correction.
  3. *Catchment* — the Ministry runs V/WAP *"in all **54 court districts**"*; the Niagara doors are
     the **St. Catharines** and **Welland** courthouses. See below. PASS.
  4. *Population match* — ⚠ **this is the correction that changes the row.** V/WAP is **not** open
     to all victims. *"Services are provided to victims and their families and witnesses involved
     in the following types of cases: homicide · human trafficking · intimate partner violence or
     domestic violence · child abuse · sexual assault · elder abuse · hate crimes · motor vehicle
     fatality cases resulting in criminal charges · **other violent crimes involving a victim with
     a disability**."* **The last clause is a named, standalone eligibility route keyed to
     disability** — a person with a disability who is the victim of any violent crime qualifies,
     where an otherwise identical victim without a disability might not. That is a far stronger row
     than "court support exists". PASS.
  5. *Contact* — **Victim Support Line 416-314-2447 · toll-free 1-888-579-2888** (the register had
     only the 416 number), plus the **Victim Support Directory** to find the nearest office. Niagara
     addresses as carried: **St. Catharines, 59 Church St, L2R 7N8, 905-685-2671** and **Welland,
     102 East Main St, L3B 3W6** — both are the correct courthouse addresses. ⚠ I could **not**
     confirm the label on **905-685-2671** from a first-party ministry source; it is a courthouse
     number and may be a general line. **Send it to `notes/phone_ledger.md` for a call before it
     ships as the V/WAP intake number.** PASS-thin on this item.
  6. *Current operation* — the page carries **"Updated: August 22, 2025 · Published: March 10,
     2022"** — a dated first-party government artifact. PASS.
- **What moved:**
  - **The eligibility list** (test 4) — the register row described a service; the source gates it.
  - **Added — the service is time-bounded at both ends:** *"The services **start once police have
    laid charges** and will continue until the court case is over."* Before charges, V/WAP is not
    the door. *"Services are **free** and your participation with the program is **voluntary**."*
  - **Added — accessibility accommodation is a named V/WAP duty**, which is why this row belongs in
    Layer 1 at all: the worker will *"arrange for language interpreters and **make sure
    accessibility accommodations are met throughout your involvement with the program and while at
    court**."*
  - **Added — the Vulnerable Victims and Family Fund**, a named fund the worker will *"assess
    whether you qualify for… to help you take part in the court process."* **0 hits in `data/`.**
    Nothing in the register mentions it and it is money.
  - **Added — how you get in:** *"your information **may be shared directly with the program by
    police or a Crown attorney**"* — usually not self-referral — *"If you are a victim of violent
    crime and wish to speak with someone about accessing services, you can **also call the
    program**."* So self-referral is possible but is the secondary path.
  - **Added — the concrete deliverables:** copies of court orders including **bail conditions and
    probation orders**; help completing a **Victim Impact Statement** and a **Statement on
    Restitution**; referral to community agencies including Indigenous and culturally specific ones.
  - **Added — a sibling programme:** the **Child Victim/Witness Program**, with V/WAP providing
    equivalent services where it does not operate.
- **Catchment, per municipality:** ⚠ **two doors for twelve municipalities, and the finder's point
  stands: the northwest has neither.** Courthouses are in **St. Catharines** and **Welland** only.
  **Grimsby, Lincoln and West Lincoln** — the three municipalities that are also invisible to a
  `region=Niagara` healthline sweep — have no court and travel to St. Catharines. Wainfleet and
  Pelham travel to Welland. Say the travel out loud; a victim with a disability attending court is
  precisely the person for whom a 40-minute drive is the barrier.
- **Dated facts:** the ministry page is **"Updated: August 22, 2025"** — phrase as *"last updated by
  the Ministry on 22 August 2025 and still the live page as of 22 August 2026"*, not as current-year
  verification.

---

### N215 Universal Support Person Pass (Niagara Transit)
- **VERDICT:** SHIP-WITH-CORRECTION — the register row had **no URL and no contact**; both supplied
- **Six tests:**
  1. *Entity* — **Niagara Transit Commission** (the page also renders as "Niagara Region Transit"
     and "Niagara Transit"; the mailing address uses **Niagara Transit Commission**). A municipal
     transit commission. The pass is grounded in provincial regulation (below), which is the second,
     governmental witness. PASS.
  2. *URLs* — `https://www.nrtransit.ca/rider-information/accessibility/` **200, 11,532 B** and the
     application `https://forms.nrtransit.ca/Support-Person-Application` **200, 24,292 B**. Both
     loaded and read in full. The finder's recovery of the form href from raw HTML is confirmed.
     PASS.
  3. *Catchment* — *"across the **Niagara region**"*, on **conventional and specialized** transit.
     **12/12** by rule. PASS.
  4. *Population match* — *"You may be eligible… if you are **unable to travel independently and
     require assistance** on conventional transit"*, verified by a health or medical professional.
     ⚠ And the guideline is explicitly **functional, not diagnostic**: *"An applicant's eligibility
     … is **directly dependent on their inability to use conventional, accessible transit
     independently**. It does **not** necessarily depend on medical problems such as cardiovascular
     disease, pulmonary disease or old age, but they may be taken into consideration as additional
     factors."* PASS.
  5. *Contact* — **1-833-NTC-LINE (1-833-678-5463)**; for an urgent application, *"**press option
     2, and then option 1**"*. Mail or drop off: **Niagara Transit Commission, 2012 First Street
     Louth, St. Catharines, ON L2S 3V9**. PASS after completion — the register had none of this.
  6. *Current operation* — **© 2026 Niagara Transit** footer and a live application form with a
     current processing-delay notice. PASS.
- **What moved:**
  - **URL and contact supplied** — the register row's `urls` and `contact` fields were both empty.
  - **Added — it is free, and the fare rule is precise:** *"There is **no fee** for the Universal
    Support Person Pass"*; *"The pass holder **must pay a fare**, but is entitled to be accompanied
    by **one** support person **free of charge** when they present their Universal Support Person
    Pass at the time of boarding."* Families routinely assume the pass covers the rider's own fare.
  - **Added — the statutory basis, quoted on the form:** Integrated Accessibility Standards
    Regulation, **O. Reg. 191/11, s. 38(1)–(2)** — no provider may charge a support person's fare,
    and *"It is the responsibility of a person with a disability to **demonstrate** … their need for
    a support person."* This makes the pass a **right with a proof burden**, not a favour.
  - **Added — the process, which is two-part and slow:** the applicant completes Part A; **an
    authorized health care professional must complete Part B: Medical Information**; a health
    professional may submit on the applicant's behalf. ⚠ **"Please be advised that we are
    experiencing delays in processing applications. Applications will take 10-15 business days to
    be completed."** That notice is on the live form and belongs in the row.
  - **Added — it is not permanent:** *"I am aware that my **continued eligibility may be
    re-assessed** by Niagara Region Transit or their agents."*
  - **Added — a consent clause worth flagging:** the applicant consents to Niagara Region Transit
    *"shar[ing] the information contained within this application with **other transit service
    providers** for the purpose of providing this service"* — which is how the pass travels across
    the municipal systems Niagara Transit absorbed. Useful, and a privacy fact a family should know.
  - **Added — an adjacent right on the same page that is worth more than the pass to a
    small-municipality rider:** if a stop is inaccessible, *"operators **must** allow passengers
    with disabilities to board or deboard at the **closest safe location** along the same route,
    even if it is not an official stop"*, taking the *"passenger's preferences"* into account, and
    must **promptly report** temporary barriers. In Wainfleet, West Lincoln and Pelham, where stops
    are least improved, that is the operative rule.
  - **Added:** all conventional buses are low-floor, kneeling, ramp-equipped, with priority seating,
    stabilizer belts in the wheelchair position and interior audio announcements; alternative
    formats (large print, braille, audio) on request at 1-833-678-5463.
- **Catchment, per municipality:** **12/12** by the pass's own words. ⚠ **But the pass is only worth
  what the route map is worth.** The site's own route index lists conventional service for
  **Niagara Falls · St. Catharines and Thorold · Welland · Fort Erie** plus Regional routes and
  microtransit. **Grimsby, Lincoln, West Lincoln, Wainfleet, Pelham, Port Colborne and
  Niagara-on-the-Lake have no city system of their own listed** — so for those seven the pass
  applies to regional routes, microtransit and specialized service only. **Do not write "free
  travel for a support person anywhere in Niagara" without that qualifier.**
- **Dated facts:** *"As of 22 August 2026 the transit commission publishes a processing delay of
  **10–15 business days**"* — a current-state fact, so date-stamp it rather than carrying it as
  permanent. Eligibility is subject to re-assessment at the Commission's discretion, with no
  published cycle.

---

### N109 Text with 9-1-1 (T9-1-1) — Niagara 9-1-1 / Emergency Services of Niagara
- **VERDICT:** SHIP-WITH-CORRECTION — **the register row would tell a Deaf person to do something that does not work**
- **Six tests:**
  1. *Entity* — Niagara 9-1-1 / the Emergency Services of Niagara, published by the **Niagara
     Regional Police Service**. Governmental. ⚠ **Carried-check against the shared-systems rule:**
     `grep -i "T9-1-1" data/programs.csv` → one row, **`prog_hamilton_t911`**, jurisdiction
     `local_on / Hamilton / single_tier`, provider "Hamilton Police Service". **9-1-1 is not one of
     the five Hamilton-shared systems** — Niagara runs its own PSAP consortium and names its own
     responders — so **authoring a Niagara row is correct, not duplicate authoring.** PASS.
  2. *URLs* — `/who-we-are/accessibility/accessibility-for-people-with-hearing-loss/` — **200,
     64,183 B**, read in full; parent `/who-we-are/accessibility/` present in the sitemap. PASS.
  3. *Catchment* — *"the delivery of Text with 9-1-1 (T9-1-1) service **in the Niagara Region**"*,
     usable *"whenever a Police, Fire Department, **Niagara EMS** or **Niagara Parks Police**
     response is required."* **12/12 plus the Parks corridor.** PASS.
  4. *Population match* — *"members of the **Deaf/HoH or non-verbal** community."* In-population,
     all ages. PASS.
  5. *Contact* — NRPS HQ, 5700 Valley Way, Niagara Falls ON L2E 1X8; non-emergency 905-688-4111.
     **Plus the three Bell Relay numbers, below.** PASS.
  6. *Current operation* — the sibling page `/what-we-do/communications-unit/next-generation-9-1-1/`
     states the NRPS transition and confirms *"For the deaf and hard of hearing community, text with
     9-1-1 services are available."* Site sitemap `lastmod` 2026-08-21. PASS.
- **What moved:**
  - **⚠⚠ THE MOST CONSEQUENTIAL CORRECTION IN THIS BATCH. You cannot text 9-1-1.** Verbatim:
    *"In order to use the T9-1-1 service, registered users **must place a conventional voice call to
    9-1-1**. The call from a registered cell phone is flagged to the emergency operator, prompting
    them to initiate a text chat with the registered device. **Note that NO cell phone can initiate
    a text messaging session with a 9-1-1 centre. Unsolicited text messages sent to the number
    9-1-1 are not delivered.**"* The register row's route says only *"contact your own wireless
    carrier and ask to be registered"* — a Deaf reader would conclude they can text 911 in an
    emergency. **They cannot, and the message would silently not arrive.** This must be the first
    sentence of the shipped row.
  - **Added:** *"The open call alongside a T9-1-1 messaging session enables the emergency operator
    to hear background sounds, and to immediately transition to a voice conversation."* And
    *"T9-1-1 registered callers are asked to be prepared to **identify their ability to speak or
    hear**."*
  - **Added — a published reliability disclaimer we must not soften:** *"T9-1-1 messaging, unlike
    conventional 9-1-1 calls, is **reliant upon commercial public networks** and the technological
    constraints thereof; Niagara 9-1-1 has **no control over the delivery success/timelines** of
    text messaging content."*
  - **Added — registration is with the carrier, under a specific label:** *"Registered for T9-1-1
    with the **DHHSI** subscriber's cell phone company in advance"* (DHHSI = Deaf, Hard of Hearing,
    Speech Impaired). Ask the carrier for that, by name.
  - **Added — the NON-emergency route, which is a different service entirely and is the one used
    ninety-nine times out of a hundred: the Bell Relay Service.** *"1 800 855-0511 (Voice to TTY) ·
    **711 (TTY to Voice)** · 1 800 855-1155 (TTY to TTY)… Bell Relay operators are available
    **24 hours a day, 7 days a week**."*
  - **Cross-area edit raised:** `prog_hamilton_t911` carries **no Bell Relay numbers** either. Bell
    Relay is national; that row should get the same three numbers.
- **Catchment, per municipality:** **12/12** — the only genuinely uniform row in this batch. Niagara
  9-1-1 is a single consortium PSAP; there is no municipality where this differs. It also covers the
  Niagara Parks corridor, which matters for a family visiting the Falls from Wainfleet or Grimsby.
- **Dated facts:** *"NRPS stated it planned to transition to Next Generation 9-1-1 on **4 March
  2026**; that date has passed and the service pages describe T9-1-1 as available."* Do not write
  "will transition".

---

### N074 All Hands In / "Well Preserved" — Inclusion West Niagara
- **VERDICT:** SHIP-WITH-CORRECTION — and **the agency's legal name is not the one we would search for**
- **Six tests:**
  1. *Entity* — ⚠ **a naming crosswalk the register does not have.** Developmental Services
     Ontario's own provincial funded-services page lists, under **Niagara**, *"**Community Living
     Grimsby, Lincoln, West Lincoln**"* — **not** "Inclusion West Niagara". *Inclusion West Niagara*
     is the operating name; **CLGLWL is the name on the government list, on Contact Niagara's
     partner list and in the healthline**. A family or a caseworker searching either name must land
     on the same body. **Carry both.** (Same shape as N204's CSSN → "Happy in my Home".)
     Corroboration: org domain + a governmental listing (dsontario.ca) + Contact Niagara's
     first-party partner page. PASS.
  2. *URLs* — parent `/services-supports/` **200, 48,713 B**; child `/services-supports/all-hands-in/`
     **200, 50,601 B**. ⚠ **The finder's JS-only diagnosis did not reproduce**: with a full browser
     header set and proper decompression both pages return complete rendered bodies, and the
     `wp-json` detour was not needed. Record that for the trap catalogue — *the "JS-only shell" was
     a compression artifact, not a rendering one.* PASS.
  3. *Catchment* — **Grimsby · Lincoln · West Lincoln**, corroborated by name in the DSO listing
     itself. **3/12, and all three are small municipalities.** PASS.
  4. *Population match* — *"creates meaningful employment opportunities for **people with
     developmental disabilities**."* PASS.
  5. *Contact* — ⚠ **read the label.** 905-563-4115 **ext. 274** and wellpreserved@inclusionwestniagara.ca
     are published for *"**product information or custom orders**"* — they are the **shop** line,
     not an intake line. Admin office **191 South Service Road (corner of Kerman Avenue & South
     Service Road), Grimsby ON L3M 4H6**, 905-563-4115, info@inclusionwestniagara.ca. PASS after
     the label correction.
  6. *Current operation* — © 2026 footer and a published **Strategic Plan 2026-2030**; the finder's
     wp-json `modified` of 2026-04-03 is consistent. PASS.
- **What moved:**
  - **The entity name** (test 1) and **the label on the phone number** (test 5).
  - ⚠ **The finder's route claim is an inference, not a quote, and I could not confirm it.** The
    finder wrote *"work placements route through the agency's employment service (Skills to
    Success)."* The All Hands In page publishes **no route to become a worker at all** — only the
    orders line. Ship the row saying that plainly: *"the page describes the jobs but publishes no
    way to apply for one; ask the agency's Skills to Success employment service."*
  - **Confirmed verbatim:** *"Our condiments and jellies are available in 250 ml jars. **$9.00
    each.**"*, the thirteen flavours, and *"**Well Preserved** products are available in select
    Niagara retail locations and through custom orders for events, conferences, and corporate
    gifts."*
  - **⭐ Added — and this is worth far more to a west-Niagara family than the jam.** The parent page
    enumerates the agency's whole service set, none of which is in this batch:
    **Adults** — Supported Group Living (SGL) · Supported Independent Living (SIL) · **Homeshare**;
    **Children** — 24-Hour Group Living Supports · **Children's Respite Services** · **Family
    Support** · **Special Services at Home**;
    **Community Participation Services** — Adult Day Services · social engagement · life skills
    development · community involvement supports · **Adult Case Management**;
    **Skills to Success Employment Services** — career coaching, job readiness, résumé and interview
    preparation, workplace support.
    **Inclusion West Niagara is the DD agency for Grimsby, Lincoln and West Lincoln, and shipping
    only its jam enterprise materially under-serves those three municipalities.** Strongly recommend
    a provider row for the agency itself, with these arms.
  - **Note for the merge:** the agency lists **Special Services at Home** as one of its services.
    SSAH is a provincial programme; this is a *delivery agency* fact, not a second SSAH door. Do not
    author an SSAH row from it.
- **Catchment, per municipality:** **Grimsby, Lincoln, West Lincoln (3/12).** Production and orders
  run out of the Grimsby admin office / Beamsville centre. The other nine municipalities are served
  by their own CL agencies (Fort Erie; Port Colborne–Wainfleet; St. Catharines; Welland Pelham) or,
  for Niagara Falls and Thorold, by region-wide agencies.
- **Dated facts:** none programme-side. The Strategic Plan runs **2026–2030**.

---

### N079 Without Borders Day Services — Community Living Port Colborne-Wainfleet
- **VERDICT:** SHIP-THIN — real, contactable, and the page says almost nothing about it
- **Six tests:**
  1. *Entity* — **Community Living Port Colborne – Wainfleet**, named on Developmental Services
     Ontario's Niagara funded-agency list and on Contact Niagara's partner list. Two governmental /
     access-agency witnesses plus the org domain. PASS.
  2. *URLs* — `/news-events/without-borders-activities/` **200, 13,348 B**, read in full. PASS.
  3. *Catchment* — **Port Colborne and Wainfleet**, per the DSO's own agency name and the
     healthline record. ⚠ The Without Borders page itself states no catchment. **2/12 — and
     Wainfleet is one of the five municipalities this batch is asked to press on.** PASS.
  4. *Population match* — the agency's own words on the same page: *"Community Living Port
     Colborne-Wainfleet provides supports and services to people who have been identified as having
     an **intellectual/developmental disability**."* PASS.
  5. *Contact* — ⚠ **the register carried NO contact.** The page publishes two, with clear labels:
     **registration — withoutborders@clpcw.com or 905-835-8941 ext 786**; **more information —
     Bobbie Broughton, Manager, 905 835-8941 x 116**. Agency: **100 McRae Ave., Port Colborne ON
     L3K 2A8 · (905) 835-8941 · fax (905) 835-5515 · info@clpcw.com**. PASS after completion.
  6. *Current operation* — ⚠ **weak.** The page carries no year anywhere. Its only temporal marker
     is an **undated** *"Starting Oct. 21st"*. PASS-thin, on the strength of the agency's
     government listing rather than the page.
- **What moved:**
  - **Both contacts supplied**, with their labels (test 5).
  - **⚠ A dated fact with no year — do not ship it as 2026.** Verbatim: *"All Without Borders Day
    Services are **9am-3pm** (**Note: Starting Oct. 21st, Without Borders will be Mon-Sun
    9am-3pm**)."* There is **no year** on the page. That notice could be from 2023, 2024 or 2025.
    Ship the current hours as **9am–3pm** and record the seven-day expansion as *"the agency has
    published a plan to move to Monday–Sunday 9am–3pm from 21 October, year not stated — confirm by
    phone"*. This is precisely the both-windows rule and the page defeats it.
  - **⚠ What the page does NOT say, and the row must therefore not say:** what Without Borders
    actually does, who is eligible, what it costs, where it runs, or whether there is a waitlist.
    "Day Services" is the whole description. **SHIP-THIN with those five gaps tracked.**
  - **Note for the merge:** the agency's own nav carries a **"Passport"** page. Passport HN is
    already carried (`loc_passport_hn`, serves Niagara). CLPCW is a Passport *service provider*, not
    a second Passport door — **do not author one**, per the structural rule.
- **Catchment, per municipality:** **Port Colborne and Wainfleet (2/12).** ⭐ **Wainfleet is served**,
  which matters: Wainfleet has no public transport of any kind, and a day service its own agency
  runs is one of the very few things a Wainfleet family can reach.
- **Dated facts:** the undated "Oct. 21st" notice, handled above. Nothing else.

---

### N080 Community Living St. Catharines
- **VERDICT:** SHIP-WITH-CORRECTION — the register row had no contact at all
- **Six tests:**
  1. *Entity* — **Community Living St. Catharines**, on the DSO Niagara funded-agency list and on
     Contact Niagara's partner list. Org domain + two independent listings. PASS.
  2. *URLs* — `/contact` **200, 10,128 B**; `/sitemap.xml` **200, 3,514 B, 36 URLs** — the finder's
     count is exact. ⚠ **Their HubSpot false-200 finding is confirmed as a real trap** on
     `sitemap_index.xml`; `/sitemap.xml` is the working path. PASS.
  3. *Catchment* — "St Catharines and area" per the healthline record. ⚠ **"and area" is not a
     catchment** and the agency's own site does not define it. Unsettled — see below. PASS-thin.
  4. *Population match* — adults and children with developmental disabilities; the site's three
     service arms are **Children's Services · Adult Accomodations [sic, their spelling] · Community
     Participation**. PASS.
  5. *Contact* — ⚠ **the register carried NONE.** Published: **Administrative Offices, 79 Welland
     Avenue, St. Catharines ON L2R 2M8 · Phone (905) 688-5222 Ext 231 · Fax (905) 688-9926.**
     Named officers: **Susan Fielding-York, Chief Executive Officer**; William Bye, Financial
     Controller. PASS after completion.
  6. *Current operation* — a live news item, *"**70 years** of Community Living St. Catharines — a
     look at our history and impact"*, plus current recruitment postings and an active events
     calendar (Valentine's Dance, Niagara River Lions scrimmage, Welland Jackfish fundraiser,
     Community Living Month prize draws). PASS.
- **What moved:**
  - **Address, phone, extension, fax and the CEO's name supplied** — the register's `contact` field
    was empty and the finder's own heading promised *"the address and phone nobody has recorded"*
    without the register carrying them.
  - **Added — the intake route is not this agency.** Contact Niagara's own partner page names
    Community Living St. Catharines as one of the nine bodies it takes referrals for, and the
    Niagara-wide rule applies: **under 18 → Contact Niagara 905-684-3407; 18+ → DSOHNR
    1-877-376-4674.** A family calling 905-688-5222 for intake will be redirected. Say so.
  - **Added — a first-party advocacy signal worth carrying as context:** the agency publishes a news
    item at `/news/end-the-wait-for-supports-services`. **The agency itself says there is a wait.**
    Any row implying prompt service is wrong.
  - **Unsettled, and I am recording it rather than smoothing it:** the healthline gives the catchment
    as *"St Catharines **and area**"* and the agency's own 36-page site never defines "and area".
    The finder's own per-municipality map shows **Niagara Falls and Thorold have no
    municipality-specific CL agency**, so "and area" may or may not reach them. **Do not write a
    municipality list for this row without a phone confirmation** — logged to the phone ledger.
- **Catchment, per municipality:** **St. Catharines confirmed (1/12).** Thorold, Niagara Falls and
  Niagara-on-the-Lake are the plausible "and area" and are unconfirmed. The other eight
  municipalities have their own named CL agency and are not in scope for this one.
- **Dated facts:** none. "70 years" is an anniversary, not a dated commitment.

---

### N152 NTEC Regional Respite Program
- **VERDICT:** SHIP-WITH-CORRECTION — **the published contact email has a typo in it**
- **Six tests:**
  1. *Entity* — **Niagara Training & Employment Agency (NTEC) / Niagara Support Services**, listed
     by that exact double name on **Developmental Services Ontario's Niagara funded-agency page**,
     and on Contact Niagara's partner list. Org domain + government listing. PASS.
  2. *URLs* — parent `https://ntec-nss.com/` **200, 37,377 B**; child `/ntec/children/` **200,
     50,981 B**; `wp-json/wp/v2/pages?per_page=100` **200, 72,903 B**. All three loaded and read.
     PASS.
  3. *Catchment* — **CONFIRMED VERBATIM, six of twelve**: *"Resides in **Fort Erie, Niagara Falls,
     Pelham, Port Colborne, Thorold, or Welland**."* PASS.
  4. *Population match* — *"Ages **5–17.5** with a **diagnosis from a medical professional**"*, and
     *"Staff are trained to support **highly complex needs**."* PASS.
  5. *Contact* — ⚠ **see below; the email as published does not work.** PASS only after correction.
  6. *Current operation* — the finder's evidence holds: wp-json `modified` 2026-06-12, "Copyright ©
     2026" site-wide, and all 28 pages stamped June 2026. PASS.
- **What moved:**
  - **⚠⚠ The programme email published on NTEC's own page is `dcope@**ntect**-nss.com` — with an
    extra "t" — while the agency's domain is `ntec-nss.com`.** A family emailing what the page
    prints will get a bounce or nothing. **Ship the phone, flag the email as published-but-suspect,
    and send it to `notes/phone_ledger.md` to confirm.** The named contact is **Dessaree Cope,
    Supervisor of Children's Services, 905-384-3125**.
  - **⚠ Route correction — you do not apply to NTEC.** Verbatim: *"**All referrals are processed
    through our partnership with Contact Niagara**"* — info@contactniagara.org, **905-684-3407**.
    The register's `route` field has this; the `contact` field leads with NTEC's own number, which
    is the wrong door for a family. Lead with Contact Niagara.
  - **Both exclusions CONFIRMED verbatim**, and both are decisive: the **six-municipality residency
    rule** (excluding **Grimsby · Lincoln · West Lincoln · Niagara-on-the-Lake · St. Catharines ·
    Wainfleet**) and *"**No other respite supports are being utilized**"* — a family already using
    Passport-funded respite, Bethesda respite or a Community Living respite service **does not
    qualify**.
  - **Costs CONFIRMED verbatim:** *"Friday – Sunday **$100.00** · Saturday day support – **$50.00**
    · Summer camp – **$50.00/day**."*
  - **Added — the schedule, which is what a family plans around:** *"**Friday to Sunday overnight
    respite & Saturday day support is available throughout the year**"* and *"**Monday to Friday
    summer camp day support is available in July & August**."*
  - **Added — the facility, which is the reason to choose it:** located in Niagara Falls;
    **wheelchair accessible**, **sensory room**, movie/relaxation room, **large indoor gymnasium
    with swings, trampolines and obstacle courses**, outdoor playground with bikes, basketball nets
    and swings, community outings.
  - **Added — a published complaints route** (NTEC Children's Policy — Concerns and Complaints,
    with a brochure and complaint form), which is a trust signal worth carrying.
  - Head office confirmed: **120 Canby Street, P.O. Box 190, Port Robinson ON L0S 1K0, 905-384-1172**.
- **Catchment, per municipality:** **6/12 — Fort Erie, Niagara Falls, Pelham, Port Colborne,
  Thorold, Welland.** ⚠ **Pelham is in; Wainfleet, West Lincoln, Lincoln, Grimsby and
  Niagara-on-the-Lake are out**, i.e. four of the five small municipalities this batch is told to
  press on are **excluded by name**, and so is St. Catharines, the region's largest. **A row written
  as "Niagara" would be wrong for more than half the region's population.** This is the single
  clearest per-municipality fact in the batch and it must survive the merge intact.
- **Dated facts:** none. The Fri–Sun / Sat / July–August pattern is a standing schedule, not a
  season. Costs carry no effective date — quote them as "published as of 22 August 2026".

---

### N177 Meals on Wheels Port Colborne Inc.
- **VERDICT:** SHIP-WITH-CORRECTION — **one finder claim REFUTED, and the affordability answer is a NO**
- **Six tests:**
  1. *Entity* — Meals on Wheels Port Colborne Inc. Own domain, plus **two independent
     corroborations**: it is a member of / links **OCSA (Ontario Community Support Association)** and
     **United Way Niagara**, and — separately — **Community Support Services of Niagara publishes its
     number on its own Meals on Wheels partner list** (*"Port Colborne/Wainfleet: 905-835-1581"*).
     Two backends. PASS.
  2. *URLs* — `http://www.mealsonwheelspc.ca` → `https://www.mealsonwheelspc.ca/` **200, 21,498 B**;
     `/meal-programs/` **200, 21,803 B**; `/faqs/` **200, 21,948 B**. ⚠ **`/costs` 404s with an
     89,844-byte body** — another big-body 404 for the catalogue. PASS after the URL correction below.
  3. *Catchment* — **CONFIRMED VERBATIM in the FAQ:** *"What is the service area for Meals on Wheels
     Port Colborne? — **We deliver hot and frozen meals to your door in Port Colborne and
     Wainfleet.**"* **2/12.** PASS.
  4. *Population match* — the FAQ's eligibility list, verbatim: *"65 years or older (even if you just
     don't feel like cooking) · anyone convalescing from a recent illness or surgery · **anyone
     living with a chronic condition or disability** · **a caregiver in need of support**."* ⭐ The
     caregiver-eligibility clause is real and is quoted here from a second page. PASS.
  5. *Contact* — **953 Elm St, Port Colborne ON L3K 4R8 · +1 905 835 1581 · info@mealsonwheelspc.ca**.
     ⚠ **A defect on their own home page: the email link's href is `mailto:mailto:info@mealsonwheelspc.ca`
     — the scheme is doubled**, so the click-to-email is broken. Publish the address as text. PASS.
  6. *Current operation* — © 2026 footer, live Instagram feed with an office-closure notice and
     weekly posts, *"over 50 years."* PASS.
- **What moved:**
  - **⚠ REFUTED — the finder's nav claim.** The finder wrote: *"this operator has a dedicated
    `Costs` page in its own nav (also `FAQs`, `Terms & Conditions`, `Make A Payment`, `Order`)…
    I enumerated the Costs page from the nav but did not load it."* **There is no Costs page**
    (`/costs` 404s), and there is **no Terms & Conditions, no Make A Payment and no Order page**
    either. The complete nav is: about-us · meal-programs · volunteers · contact · donate · faqs ·
    **frozen-orders** · history · news-events. Costs are an in-page section of `/meal-programs/` and
    an FAQ answer. **The finder's flag was right to hedge; the enumeration itself was wrong.**
  - **⭐ The prices, which nobody had:** *"Cost is currently **$11.00 per meal** (soup, entrée +
    dessert)"* for hot; frozen *"**$8.50 for the entrée**. Soups can be ordered at **$3.50** and
    desserts at **$3.00**."* And: *"**No, there is no tax on the meals.** The prices you see quoted
    are what you pay"*, and *"Unfortunately in Ontario, our meals are **not tax deductible**."*
  - **⚠⚠ The affordability answer, and it is a flat NO:** *"Is there any funding available for those
    who are not able to afford meals? — **Unfortunately, we are unable to provide meal subsidies.**"*
    For a family on ODSP in Port Colborne or Wainfleet, $11 a day is $330 a month. **This sentence
    must be in the row**; without it we send a low-income family to a service they cannot afford.
  - **Added — delivery mechanics, which is what makes it usable:** hot meals arrive **during the
    noon hour — be ready between 11:30 a.m. and 1:00 p.m.**, delivery time varies with route
    position; **frozen delivery Thursday, generally 10 a.m.–noon, order by Wednesday** for the
    following Thursday.
  - **⭐ Added — dietary accommodation, which is decisive for our population:** *"We are able to
    accommodate many needs such as **diabetic, pureed, minced, low sodium**, etc."* **Pureed and
    minced textures** are exactly what a family managing dysphagia needs and almost no meal service
    publishes it. Also: the hot menu is a **set menu rotating every 4 weeks** with **an alternate
    meal available each day**; frozen meals are individually chosen.
  - **Added — no lock-in:** *"There is **no obligation** and you may cancel your meals at anytime
    with proper notice."* Billing is monthly in arrears by cheque, cash, e-transfer or credit card;
    **invoices can be mailed or emailed to a family member responsible for payment** — a real
    caregiver affordance.
  - **Added — the meals are not made here:** *"Both Hot and Frozen Meals are provided by **Niagara
    Ina Grafton Gage Village**."* Relevant if a family needs to ask about preparation or allergens.
- **Catchment, per municipality:** **Port Colborne and Wainfleet (2/12), stated by the operator in
  its own FAQ.** ⭐ Wainfleet has no public transport at all, so a door-delivered meal is
  structural there — and this row plus N204's routing table together cover Wainfleet twice, which
  is more than any other small municipality gets in this batch.
- **Dated facts:** *"Prices are published as 'currently' $11.00 / $8.50 / $3.50 / $3.00 and carry no
  effective date — quote them as the published price on 22 August 2026 and expect them to move."*

---

### N189 Infant & Child Development Program (ICDP) — Niagara Children's Centre
- **VERDICT:** SHIP-WITH-CORRECTION — **the best small-municipality answer in the batch**
- **Six tests:**
  1. *Entity* — Niagara Children's Centre, funded by **MCCSS**, and *"a member of the **Ontario
     Association for Infant and Child Development (OAICD)**"*. Government funder + federation
     membership + org domain. It is also named on **Contact Niagara's** partner list. PASS.
  2. *URLs* — `/infant-child-development` **200, 28,679 B**; `/early-years` **200, 28,696 B**. Both
     read in full. PASS.
  3. *Catchment* — *"supports children who live in the **Niagara Region** from birth to school
     entry."* **12/12.** PASS.
  4. *Population match* — *"children who either **have a developmental disability** or are **at risk
     for developmental delays**"*, with a five-item eligibility list. Squarely in-population. PASS.
  5. *Contact* — ⚠ **the register had one number; the page publishes five.** Intake Coordinators
     **905-688-1890 x110** ✓ as carried, **plus** Reception **905-688-3550**, **Toll-Free
     1-800-896-5496**, General Fax 905-688-1055, **Referrals (Intake) Fax 905-688-9181**,
     info@niagarachildrenscentre.com. ⚠ **Two different main numbers (905-688-1890 and
     905-688-3550) appear on one page** — carry both with their labels; do not merge them. Location
     **567 Glenridge Avenue, St. Catharines ON L2T 4C2**. **Hours Monday–Thursday 8 a.m.–8 p.m.,
     Friday 8 a.m.–5 p.m.** PASS after completion.
  6. *Current operation* — ⚠ mixed. The page is live and complete, but its banner still reads
     **"Starting April 1, 2025!"** sixteen months later. PASS, with the banner treated as stale copy
     rather than as a date.
- **What moved:**
  - **⭐⭐ The fact that makes this row matter for this area, and the register does not lead with it:
    *"ICDP is primarily a HOME VISITING program."*** An infant development consultant comes to the
    family's home. **That is the only service in this entire batch that reaches a Wainfleet, West
    Lincoln or Pelham family without them travelling**, and it should be the row's first line.
  - **Provenance correction on the cost claim.** The register attributes *"a voluntary, free program
    funded by the Province of Ontario"* to the ICDP page. **It is not there** — the ICDP page says
    only that the programme is *"funded by the Ontario Ministry of Children, Community and Social
    Services (MCCSS) and is administered by the Niagara Children's Centre."* The
    "**voluntary, free program**" wording is on the **sibling `/early-years` page**. Both URLs are
    typed in the register, so the fact stands — but cite it to the right page.
  - **Four contacts and the hours added** (test 5). The **evening hours to 8 p.m. Monday–Thursday**
    are a genuine affordance for a working carer and were not recorded.
  - **Added — what a consultant actually does**, verbatim: developmental screening and assessment
    across *"movement, communication, thinking abilities, social-emotional development and self-help
    skills"*; an **individual Family Service Plan** built on the family's own goals; ongoing
    monitoring with *"everyday suggestions… during daily routines"*; educational resources;
    *"**Assist you in accessing other services and supports**"* and *"Work together with other
    services and professionals involved with your family"* — i.e. it is partly a navigation service,
    which is directly on-product for us.
  - **Self-referral CONFIRMED and it is unusually open:** *"Referrals can be made online by
    **parents or legal guardians**, health care professionals, or other community partners"* — no
    physician gate.
  - **Added — the named external resources the programme points families to:** Pathways (developmental
    checklists), Zero to Three, **The Hanen Centre**, and a tummy-time video.
  - ⚠ **Flagged, not settled:** the finder asked who ran Niagara's ICDP before 1 April 2025. I did
    not establish the predecessor either. Any pre-2025 source naming a different Niagara ICDP
    operator should be treated as stale.
- **Catchment, per municipality:** **12/12, and genuinely so** — home visiting removes the travel
  barrier that limits almost every other row in this batch. The Centre's own site is at 567
  Glenridge Ave, St. Catharines, but the programme comes to the child.
- **Dated facts:** *"The Niagara Children's Centre has administered ICDP **since 1 April 2025**; the
  page still carries a 'Starting April 1, 2025!' launch banner, which is stale copy, not a future
  event."*

---

### N198 Community Mental Wellness Clinic (Specializing in Sexuality) — Community Living Welland Pelham
- **VERDICT:** SHIP-WITH-CORRECTION — and it **must not** get a Niagara-local DSO door
- **Six tests:**
  1. *Entity* — **Community Living Welland Pelham**, on the DSO Niagara funded-agency list and
     Contact Niagara's partner list. The clinic itself has a named clinician with a **McMaster
     University** appointment (below) — a third, academic witness. PASS.
  2. *URLs* — `/services/for-adults/` **200, 26,510 B**; `/contact/` **200, 29,956 B**. ⚠ Confirmed:
     `http://www.cl-wellandpelham.ca/` **301s to `https://clwp.ca/`**; both live, `clwp.ca`
     canonical. PASS.
  3. *Catchment* — see below; **the register hedged in the right direction but for the wrong reason.**
  4. *Population match* — CONFIRMED VERBATIM: *"The community clinic is a specialized service that
     supports **individuals with intellectual/developmental disabilities who have experienced
     challenges related to sexuality, sometimes resulting in intersections with the criminal justice
     system.** Assessment and treatment is based on a **Biological, Psychological and
     Socio-environmental Model of Care.**"* PASS.
  5. *Contact* — the clinic publishes **no direct line**: *"Access to Clinic please contact –
     Developmental Services Ontario (DSO) - **1-877-376-4674**."* Agency head office **535
     Sutherland Avenue, Welland ON L3B 5A4 · 905-735-0081 · fax 905-735-9431 ·
     communityliving@cl-wellandpelham.ca** ✓ as carried. PASS.
  6. *Current operation* — *"© Copyright 2026 Community Living Welland Pelham"*, a current named
     management team and a live employment-services page. PASS.
- **What moved:**
  - **⚠ STRUCTURAL — do NOT author a Niagara DSO door.** The clinic's only published access route
    is DSO. I checked: **`loc_dsohnr` already carries `serves_municipalities =
    Hamilton|Niagara|Haldimand|Norfolk|Brant`**, phone 1-877-376-4674, `last_verified_date`
    2026-08-20. The clinic row's `route` should **point at that existing row**, not create a second
    one. Same for `loc_passport_hn`, which also already carries Niagara.
  - **Added — the clinician is named, with an institutional affiliation:** *"**Deborah Richards,
    M.A., RP** — Consultant & Assistant Professor (Adjunct), **Department of Psychiatry &
    Behavioural Neurosciences, McMaster University, Michael G. DeGroote School of Medicine**;
    **Pelham Psychotherapy & Associates, Fonthill, ON**."* The register said only "the clinical
    consultant's practice is in Fonthill, Pelham."
  - **The two-stage gate CONFIRMED verbatim:** *"Requirements for clinical services: **Referral from
    Developmental Services Ontario** · **Referral from family physician and/or psychiatrist (once
    admission into the clinic has been confirmed)**"*, plus the blanket *"Please note there is a
    referral process for **all** of the listed services."*
  - **Catchment — corrected in both directions.** The **agency's** mandate is stated plainly:
    *"Community Living provides supports and services to people with Intellectual Disabilities,
    their families and the community of **Welland and Pelham**."* But **the clinic's own gate is
    DSO Hamilton-Niagara**, which spans five areas, and the clinic page states **no geographic
    limit of its own**. The register guessed "likely wider" — I can now say why: **it is wider
    because the gatekeeper is wider, but the agency has not published a clinic catchment.**
    Write it as: *agency = Welland and Pelham; clinic = ask DSOHNR, no published limit.*
  - **⚠⚠ THE BIGGEST STRUCTURAL FIND OF MY BATCH, and it is on this page.** CLWP's own For Adults
    page states: *"Employment Services, **in partnership FedCap Program for the Hamilton/Niagara
    Region**."* That is **first-party confirmation of the fifth Hamilton-shared system** named in the
    structural addendum. I checked `data/`: the **only** Fedcap row we carry is
    **`loc_fedcap_halton`** (`serves_municipalities = Oakville|Burlington|Milton|Halton Hills`).
    **There is no Hamilton-Niagara Fedcap row at all** — so the Employment Ontario Service System
    Manager is missing for **both** Niagara **and Hamilton, a covered area.** Recommend authoring
    `loc_fedcap_hamilton_niagara`. See the final summary.
  - **Added — a de facto employment threshold worth flagging:** *"Employment Services has proven
    expertise in matching potential employees to employer who [are] looking for **20 or more hours
    per week**."* Someone who can work six hours a week may not be served, and the page does not say
    so outright. **Ayvri Lawrence, Coordinator of Employment Services, 905-732-1023, fax
    905-732-0528, alawrence@clwp.ca**, Seaway Mall, 800 Niagara Street Suite RR1, Welland L3C 5Z4
    ✓ as carried, plus the fax and the name.
  - **Added — residential supports and the named person to call:** Shared Living, **Support Home
    Living** (*"An individual or family who welcomes a person into their home… a contractual
    arrangement"*), and Supported Independent Living, with *"Supports var[y] from a few hours each
    week to **24-hour supports**"*; **Tiffany Beverly, Supervisor of Adult Services, (905)
    735-0081** for anyone offering a support home.
  - **Added — management team, all at 905-735-0081:** Leslie Monger (Executive Director,
    lmonger@clwp.ca, fax 905-735-2256) · Amy Norman (Director of Adult Services, anorman@clwp.ca) ·
    **Kerry Thomas (Manager of Family Support and Children's Services, kthomas@clwp.ca)** ·
    Nico Gadea (Finance). ⚠ Minor: the contact page's HTML breaks Amy Norman's address as
    `anorman@clwp.c` + `a` — it renders correctly but copies wrongly.
- **Catchment, per municipality:** **Agency: Welland and Pelham (2/12)** — ⭐ **Pelham is one of the
  five small municipalities and this is its DD agency.** **Clinic: not published; gated by DSOHNR,
  which spans Hamilton, Niagara, Brant, Haldimand and Norfolk.** State both; assert neither as the
  clinic's catchment.
- **Dated facts:** none. © 2026 is the only year on the site.

---

### N204 Meals on Wheels Niagara-wide routing table — Community Support Services of Niagara / Happy in my Home
- **VERDICT:** SHIP-WITH-CORRECTION — **this row genuinely reaches all twelve, and it is the only one that does by name**
- **Six tests:**
  1. *Entity* — ⚠ **a corporate-name / trading-name crosswalk, confirmed.** *Community Support
     Services of Niagara* is the corporate name; **`happyinmyhome.ca` is the live site and the
     trading name**, and the email is still `cssn@cssn.ca`. The finder's measurement holds:
     `cssniagara.ca` and `communitysupportservicesofniagara.ca` both fail to resolve. **A family
     searching the corporate name finds nothing.** Second witness: the agency states *"We are a
     Proud **United Way Niagara** Partner."* PASS with the alias recorded.
  2. *URLs* — `wp-json/wp/v2/pages?per_page=100` **200, 92,409 B, 25 pages with `modified` stamps**;
     `/services/meals-on-wheels/` content read in full from it. PASS.
  3. *Catchment* — **the complete twelve-municipality table, first-party. See below.** PASS.
  4. *Population match* — CONFIRMED VERBATIM: *"Are you an older adult (65+), **or an adult living
     with a disability**, that requires nutritiously balanced meals?"* — a first-class, separately
     stated disability route, not a seniors-only service. PASS.
  5. *Contact* — main **905-682-3800**, toll-free **1-866-283-1931**, fax **905-682-2957**,
     cssn@cssn.ca; **Head Office 3-320 Vansickle Rd, St. Catharines ON L2S 0B4**; Beamsville
     **5046 Valleyview Rd.**; Welland **800 Niagara St. (Seaway Mall)**. ⚠ **The toll-free and the
     fax are new** — the register had neither. PASS after completion.
  6. *Current operation* — wp-json `modified` **2026-07-15** for the Meals on Wheels page and
     **2026-07-14** for the home page. Five weeks old. PASS.
- **What moved:**
  - **⚠ Count correction: five operators, not six.** The register's provenance line says *"six
    operators mapped to all twelve municipalities."* CSSN's page names **itself plus four
    partners** — five bodies in total. The twelve municipalities are covered, but by five operators.
  - **⭐ The complete routing table, verbatim, which is the row:**
    · **CSSN itself — "Our Meals on Wheels program services the Welland/Pelham and Grimsby/Lincoln
    and West Lincoln areas"**, on **905-682-3800 ext. 752 (Lincoln/West Lincoln/Grimsby)** and
    **ext. 771 (Welland/Pelham)**;
    · *"For Meals on Wheels in other areas within the Niagara Region, please contact our Meals on
    Wheels partners: **Fort Erie & Greater Fort Erie area: 905-871-9366** · **Niagara Falls/Niagara
    on the Lake: 905-356-7548** · **St. Catharines/Thorold: 905-682-0333** · **Port
    Colborne/Wainfleet: 905-835-1581**."*
    That is **Welland · Pelham · Grimsby · Lincoln · West Lincoln · Fort Erie · Niagara Falls ·
    Niagara-on-the-Lake · St. Catharines · Thorold · Port Colborne · Wainfleet — all twelve, each
    named, each with a number.**
  - **⭐ Cross-corroboration:** the Port Colborne/Wainfleet number **905-835-1581** is
    **Meals on Wheels Port Colborne Inc. (N177)**, independently confirmed on that organisation's
    own site. Two first-party sources, two backends, one number.
  - **Added — operational constraints the register partly has and that must survive:** *"**must be
    home to receive your meal**"*; the programme can be paused *"for planned and unplanned
    absences"*; delivery **Monday through Friday during the lunch hour (11 a.m. to 1 p.m.)**;
    *"invoices are sent monthly and billed via **Direct Debit**; other payment plans may be
    available, please inquire"*; *"a member of our team will contact you in **2-3 business days**."*
  - **⚠ Cost is genuinely unpublished** — *"at a **nominal fee**"* and nothing more, on CSSN's side.
    **N177 publishes real prices ($11.00 hot) for the Port Colborne/Wainfleet leg.** Do not
    generalise N177's price to the other legs; do say the fee is unpublished for CSSN's own area.
  - **Added — the sibling services on the same platform**, each with the same 65+-or-disability
    gate, because a family calling about meals should be told what else is there: **Friendly
    Visiting · Grocery Delivery · Home Maintenance & Repair · Homemaking · Lunch Out · Safety at
    Home · Snow Buddies (N205) · Transportation (N129) · Wellness · Supportive Living**. One Client
    Interest Form covers all of them.
  - ⚠ **Note the finder's own healthline caution and honour it:** the Beamsville office appears only
    under `region=NiagaraNorthWest`, not `region=Niagara`. That is a property of the index, and the
    agency's own site carries both. Prefer the agency's site.
- **Catchment, per municipality:** **12/12 by name — the only row in this batch that maps every one
  of the twelve to a specific phone number.** CSSN delivers directly in **Welland, Pelham, Grimsby,
  Lincoln, West Lincoln** (five, including three small ones); the other seven route to four
  partners. ⭐ **This makes it the single most valuable row in the batch for the small
  municipalities**, and it should be authored as a routing table, not as one provider.
- **Dated facts:** none. Extensions and partner numbers carry no effective date; stamp them
  "published 22 August 2026".

---

### N205 Snow Buddies — Community Support Services of Niagara / Happy in my Home
- **VERDICT:** SHIP-WITH-CORRECTION — **the URL in the register 404s, and the seasonal notice is stale**
- **Six tests:**
  1. *Entity* — same body as N204; United Way Niagara partner; trading name `happyinmyhome.ca`. PASS.
  2. *URLs* — ⚠ **the register's `https://happyinmyhome.ca/leaf-snow-buddies/` returns HTTP 404
     with a 17,562-byte body.** The live page is
     **`https://happyinmyhome.ca/services/leaf-snow-buddies/`** — recovered from the site's own
     `wp-json` page index, `modified` **2026-01-22**. **Repoint before shipping.** PASS after
     correction.
  3. *Catchment* — *"within the **Niagara Region**"* — nominally 12/12, **but conditional**; see below.
  4. *Population match* — CONFIRMED VERBATIM: *"Are you an older adult (65+) **or an adult living
     with a disability** within the Niagara Region that requires support with snow removal?"* PASS.
  5. *Contact* — **905-682-3800 ext. 706 · cssn@cssn.ca** ✓ as carried, plus the Client Interest
     Form on the page. PASS.
  6. *Current operation* — `modified` 2026-01-22, on a site whose sibling pages were touched in
     July 2026. Live, but this page has not been touched since January. PASS-thin.
- **What moved:**
  - **The URL** (test 2) — as carried it is a dead link.
  - **⚠⚠ The dated fact, and it fails the both-windows rule as the register writes it.** The page
    says, verbatim: *"**Client registration for the 2025/26 winter season is now closed. Enrollment
    will re-open in July 2026.** We welcome you to reach out at that time for more information."*
    **Today is 22 August 2026 — July 2026 has already passed, and the page has not been updated
    since 22 January 2026.** So the honest phrasing is neither "closed" nor "open": *"The agency's
    page, last updated 22 January 2026, says registration for the 2025/26 season closed and would
    reopen in July 2026. That month has passed and the page has not been refreshed — **call
    905-682-3800 ext. 706 to find out whether 2026/27 enrolment is open.**"* The finder flagged this
    correctly and the register must carry the flag, not the sentence.
  - **⚠ Catchment correction — "region-wide" is a promise the service does not make.** The full
    sentence is *"please fill out the Client Interest Form below to see if you qualify **and if a
    Snow Buddie is available in your neighbourhood**."* The volunteers are *"mostly comprised of
    **high school students** looking to earn their volunteer hours"*, recruited through *"high
    schools within the Niagara Region."* **Coverage therefore follows secondary-school catchments,
    not municipal boundaries — and Wainfleet, West Lincoln and Pelham have the fewest.** Any row
    (including **N014's**, which names Snow Buddies as the Niagara Falls fallback) must carry
    "subject to a volunteer being available in your neighbourhood."
  - **Added — what it actually clears:** *"the removal of snow from our client's **porch, stairs,
    walkway and driveway**, allowing our clients to safely exit and enter their home"*, framed as
    *"a **fall prevention** measure associated with our **Safety at Home** program."* The
    fall-prevention framing is the reason it is a disability service and not a courtesy.
  - **Cost:** no fee is stated. Note the contrast the finder drew and which I confirm from the same
    site: Homemaking, Grocery Delivery, Home Maintenance and Transportation are all explicitly
    fee-based, while Snow Buddies and Safety at Home are not. **Absence of a stated fee is not a
    stated absence of fee** — ask.
- **Catchment, per municipality:** **nominally 12/12, actually wherever a student volunteer lives.**
  Highest confidence in St. Catharines, Welland, Niagara Falls and Beamsville/Lincoln, where CSSN has
  offices and large secondary schools. **Lowest in Wainfleet, West Lincoln and Pelham.** Do not
  write this as a guarantee anywhere.
- **Dated facts:** handled above — the January-2026 notice about a July-2026 reopening, read on
  22 August 2026, resolves to *"unknown; phone to confirm"*, not to "closed".

---

### N129 Community Support Services of Niagara (CSSN) — volunteer driver transportation, as published by Grimsby
- **VERDICT:** SHIP-WITH-CORRECTION — **and it is the same organisation as N204 and N205; do not author three providers**
- **Six tests:**
  1. *Entity* — CSSN / Happy in my Home again. ⚠ **N129, N204 and N205 are three rows on ONE body.**
     Author one provider (`Community Support Services of Niagara`, trading as *Happy in my Home*)
     with three services hanging off it, or the register will carry a measured duplicate-authoring
     defect. PASS with that instruction.
  2. *URLs* — the register's only URL is the **Town of Grimsby's** page,
     `https://www.grimsby.ca/living-in/transportation/` **200, 99,684 B**. I added the **first-party**
     leg the finder asked for: `happyinmyhome.ca/services/transportation/`, read via `wp-json`,
     `modified` **2026-07-15**. PASS after completion.
  3. *Catchment* — see below; **the two sources disagree and Grimsby is the disputed one.**
  4. *Population match* — Grimsby's wording: *"transportation services to **seniors 60 years of age
     or older, or adults with disabilities** who wish to remain in their homes."* CSSN's own
     wording: *"**older adults (65+) or adults living with a disability** living within the Niagara
     Region."* PASS on the disability branch either way.
  5. *Contact* — ⚠ **the two sources publish completely different numbers.** Grimsby: *"Office Phone:
     **905-563-9501 ext. 24** · Toll Free Phone: **1-877-563-8523**."* **Neither number appears
     anywhere on CSSN's own site**, which routes transportation by area on **905-682-3800**. PASS
     only with both sets carried and labelled.
  6. *Current operation* — ⚠ **the Grimsby page is not a trustworthy currency source and I can now
     prove it.** See below. CSSN's own transportation page is `modified` 2026-07-15. PASS on the
     first-party leg only.
- **What moved:**
  - **⚠ AGE CORRECTION, both sides quoted.** Grimsby says **"seniors 60 years of age or older"**;
    CSSN's own current page says **"older adult (65+)"**. Five years apart. **Ship CSSN's number and
    note Grimsby's**, because the agency decides, not the town.
  - **⚠⚠ CATCHMENT CONTRADICTION, and Grimsby is the town in question.** CSSN's own transportation
    page routes by extension: *"**ext. 709** St.Catharines/Thorold/Niagara Falls/NOTL/Fort Erie ·
    **ext. 753** Lincoln/West Lincoln · **ext. 773** Welland/Pelham/Port Colborne."* **Grimsby is not
    in that list, and neither is Wainfleet** — yet the Town of Grimsby publishes CSSN transportation
    as a Grimsby option, and CSSN's *Meals on Wheels* extension list **does** include Grimsby
    ("ext. 752 Lincoln/West Lincoln/**Grimsby**"). **So CSSN's own site includes Grimsby for meals
    and omits it for rides.** I cannot resolve which is right from the page. **Log to the phone
    ledger; do not assert Grimsby coverage for transportation.**
  - **⚠ The finder's distrust of the Grimsby page is vindicated — two provably stale facts on it.**
    (a) It describes the Red Cross programme as *"provided through a partnership between the
    Canadian Red Cross, Town of Grimsby and the **Hamilton Niagara Haldimand Brant LHIN**"* — **LHINs
    were dissolved in 2021**; the successor is Ontario Health atHome. (b) It advertises a
    *"**Red Cross Grimsby Accessible Transportation Program**"*, which I could not corroborate
    anywhere first-party. **Do not carry the Red Cross item from this page.**
  - **Added — the first-party service terms, which the Town does not publish:** *"Transportation to
    medical or non-medical appointments are **not guaranteed; priority will be given to medical
    appointments**"*; it runs *"based on availability of **volunteer drivers** during our regular
    business hours"*; *"**Transportation fees vary based on distance**; please contact us for
    details"*; *"**you are responsible for any parking fees or tolls**"*; billed monthly by Direct
    Debit. The Town's *"flat rate fee… rates outside local area based on actual mileage"* and
    *"five days' notice"* are **not** on CSSN's own page — carry them as Grimsby's claim, not as
    CSSN's terms.
  - **Added — non-medical rides are in scope:** *"rides to non-medical appointments such as
    **shopping, banking**, etc."* — for an isolated adult that is the point of the service.
  - **Added — a funder note that bears on capacity:** *"Thank you to **Niagara Community Foundation**
    for their generous support through a **$7500 grant**."* A $7,500 grant is the scale of this
    programme; it is not a large service.
- **Catchment, per municipality:** **CSSN's own page names nine: St. Catharines, Thorold, Niagara
  Falls, Niagara-on-the-Lake, Fort Erie, Lincoln, West Lincoln, Welland, Pelham, Port Colborne**
  (ten, counting Port Colborne). **Grimsby and Wainfleet are absent from the transportation
  extension list** and Grimsby is claimed by the Town. **Unresolved for those two.**
- **Dated facts:** none dated. The stale LHIN reference on the Grimsby page is a currency signal
  about that page, not a programme fact.

---

### N131 Community Care of West Niagara
- **VERDICT:** SHIP-THIN — **as routing knowledge only; it has no disability hook**
- **Six tests:**
  1. *Entity* — Community Care of West Niagara. ⭐ **CRA Charitable Registration Number
     119019891RR0001**, published on its own home page — a registry witness, plus the **Town of
     Lincoln's** municipal page listing it. Two witnesses, one governmental. PASS.
  2. *URLs* — Town of Lincoln `/services/social-supports-and-services` **200, 23,076 B,
     `Last-Modified: Fri, 21 Aug 2026`**; agency `https://www.communitycarewn.ca/site/home` **200,
     6,751 B**. ⚠ The guessed `/site/services` **404s** — use the home page's own nav. PASS.
  3. *Catchment* — "West Niagara"; two locations, **Beamsville (4309 Central Avenue)** and
     **Vineland (3831 Victoria Avenue)**, both in the **Town of Lincoln**. The agency's own event
     names ("Miracle in Lincoln") are Lincoln-centred. **Lincoln confirmed; Grimsby and West Lincoln
     implied by "West Niagara" but not stated.** PASS-thin.
  4. *Population match* — ⚠ **FAILS as a disability programme.** The agency's own tagline is
     *"Growing our Community Beyond Hunger"* and its entire published programme set is **Food
     Program** and **Housing Assistance**. **No disability hook anywhere**, exactly as the finder
     said. Under the project's disability-relevance rule this is **routing knowledge, not a benefit
     row.**
  5. *Contact* — **(905) 563-5822** · mailing **PO Box 171, Beamsville ON L0R 1B0** · Beamsville
     4309 Central Ave · Vineland 3831 Victoria Ave. ⚠ The register had the phone and the two street
     addresses but **not the mailing address or the charity number** — both added. PASS.
  6. *Current operation* — strong: a published events list running to **19 September 2026,
     5 December 2026, 11 December 2026 and 12 December 2026**, plus a 2026 sponsor page. PASS.
- **What moved:**
  - **Charity number and mailing address added**; `/site/services` refuted as a path.
  - **Verdict shape changed to routing-only.** A caregiver in Lincoln can get food and help with
    housing here, and that is worth knowing — but the row must not be presented as a disability
    service, and it must not be counted toward disability coverage in Lincoln.
  - **Added — what the Town of Lincoln actually routes to**, which is the more useful fact: the same
    municipal page sends residents to **Niagara Region toll-free 1-800-263-7215** for social service
    programmes, emergency shelters and homelessness prevention, and names the **Niagara Assertive
    Street Outreach** team. Those are the Region's doors and they cover all twelve.
  - **Unsettled:** whether "West Niagara" here means Lincoln only or Lincoln + Grimsby + West
    Lincoln. **West Lincoln has its own separate agency (N133, WLCC)** and Grimsby is not named on
    CCWN's home page. **Do not write a three-municipality catchment without checking.**
- **Catchment, per municipality:** **Lincoln confirmed (1/12)**, with two sites both inside Lincoln.
  Grimsby and West Lincoln unconfirmed; West Lincoln is separately served by WLCC.
- **Dated facts:** none programme-side. Its events run to December 2026, which is currency evidence,
  not a commitment.

---

### N133 West Lincoln Community Care (WLCC)
- **VERDICT:** SHIP-WITH-CORRECTION — **the Township's description of this agency is wrong, and its link is broken**
- **Six tests:**
  1. *Entity* — West Lincoln Community Care, *"a registered Charity with the Canadian Government
     (CRA) since 1986"*, **BN 852257278RR0001** (CanadaHelps charity page), listed on the Township of
     West Lincoln's own social-services page and on **hnhbhealthline.ca** (`id=182128`, a 6-digit
     healthline record — a different backend from 211's 8-digit ids). Three witnesses, at least two
     backends, one registry. PASS.
  2. *URLs* — ⚠ **the register's route field said "the Township links only to the WLCC website" and
     called it unresolved. Two findings.** (a) **The Township's link is BROKEN**: the anchor labelled
     *"West Lincoln Community Care website"* has **`href="/"`** — it returns the family to
     westlincoln.ca's own home page. (b) **The real site is `westlincolncc.com`** — `/` **200,
     40,441 B**, `/programs/` **200, 36,635 B**, `/emergency-assistance/` **200, 36,109 B**,
     `/medical-dental-assistance/` **200, 35,887 B**, `/care-for-a-ride/` **200, 36,467 B**,
     `/mental-health-counselling/` **200, 35,772 B**, all read in full. ⚠ **And a domain trap for the
     catalogue: `wlcc.ca` resolves at HTTP 200 to `lubbersconstruction.com`**, an unrelated
     construction company — the `viamonde.ca` shape, measured again. PASS after correction.
  3. *Catchment* — *"residents of **West Lincoln**"* — **1/12, and it is one of the five small
     municipalities.** PASS.
  4. *Population match* — see below; **three of its programmes are disability-relevant and none of
     them are in the register row.** PASS after completion.
  5. *Contact* — ⚠ **the register had NONE and the Township publishes none.** WLCC's own:
     **2660 Industrial Park Rd, Smithville ON L0R 2A0 · (905) 957-5882 · clientservices@westlincolncc.com.**
     ⚠ **Note: 2660 Industrial Park Rd is NOT 318 Canborough St** — the latter is the Township office,
     which some sources conflate with the agency. PASS after completion.
  6. *Current operation* — a live site with a calendar, news, annual reports and a client portal;
     a recently refreshed photo set credited on the home page. PASS.
- **What moved:**
  - **⚠⚠ REFUTED — the Township's "rent subsidy" claim.** The Township of West Lincoln writes:
    *"At West Lincoln Community Care we provide emergency assistance and **housing assistance (rent
    subsidy)** etc. to residents of West Lincoln."* **WLCC's own programme list contains no housing
    assistance and no rent subsidy at all.** Its **Emergency Assistance** is explicitly *"**Utility
    Subsidy Assistance** with Low-Income-Energy-Assistance-Program, Ontario Energy Support Program
    and **Niagara Emergency Energy Fund**"* — utilities, not rent, and *"If clients find themselves
    in arrears and facing disconnection of utilities or eviction, they may be eligible."* **A West
    Lincoln family sent there for rent help will be turned away.** Rent-geared-to-income and housing
    benefits are Niagara Region's (N061/N068), not WLCC's.
  - **⭐⭐ Added — three genuinely disability-relevant programmes the register does not know exist.**
    1. **Medical & Dental Assistance** — *"Helping with costs associated with **vision care, foot
       care, dental care and medications**… Many individuals in our community struggle with the
       costs associated with… Clients experiencing difficulties related to health are encouraged to
       speak to us about how we or one of our community partners may help."* Discretionary, no
       published amount — but for an uninsured or ODSP household in West Lincoln this is a real door,
       and it sits alongside the Region's Discretionary Health Benefits (N122).
    2. **Care For A Ride** — *"transportation to **medical appointments** for seniors and/or
       low-income residents of West Lincoln, ensuring that transportation barriers do not limit
       access to care. **Applications must be submitted at least one week in advance.**"* ⚠⚠ **And
       the exclusion is published plainly and is decisive: *"Individuals who use a wheelchair are
       welcome; however, at this time, our vehicle is **not equipped with a ramp**, so riders must
       be able to **load and unload independently**."*** ⚠ Note also that eligibility is *"seniors
       (65+) **and/or low-income**"* — **there is no disability route named**, so a working-age
       person with a disability who is not low-income may not qualify. Contact **905-957-5882,
       clientservices@westlincolncc.com**; Passenger Registration form on the page.
    3. **Mental Health Counselling** — *"West Lincoln Community Care has partnered with a Mental
       Health Counsellor, offering **free sessions to economically disadvantaged individuals**.
       Conveniently located at West Lincoln Community Care, sessions take place in a private office
       space."* Book through the Food Bank number.
  - **Added — the rest of the programme set:** Food Assistance (food bank, registration required) ·
    Holiday Hampers (Christmas, Easter, Thanksgiving; gifts and clothing at Christmas) · **Step Up**
    (*"assistance to qualified families for **children's recreational activities**"* — the West
    Lincoln equivalent of Welland's Wellness for All and NOTL's camp assistance) · Backpack Program ·
    Birthday Program · Financial Counselling and free income-tax filing by trained volunteers ·
    Winter Coat Drive · Thrift Store.
  - **Added — a low access barrier, stated by the agency:** *"You may call to make an appointment,
    but **one is not required**."*
- **Catchment, per municipality:** **West Lincoln only (1/12).** ⭐ This is one of the very few
  services in this batch that exists *inside* one of the five small municipalities rather than being
  offered to it from St. Catharines. Its own building is in Smithville.
- **Dated facts:** none published. The CRA registration dates to **1986** — longevity, not a deadline.

---

### N083 Autism Ontario Niagara Region Summer Camp
- **VERDICT:** SHIP-WITH-CORRECTION — **the camp page is a full season stale and publishes none of the facts the register attributes to it**
- **Six tests:**
  1. *Entity* — Autism Ontario, **Charitable # 119248789RR0001**, printed in the footer of every
     page I loaded. Registry witness + org domain. PASS.
  2. *URLs* — `/south-region-niagara-brant-haldimand-norfolk/niagara-region-summer-camp` **200,
     10,716 B raw (JS shell)**, rendered and read; `/news/celebrating-25-years-impact-...` **200,
     11,429 B, real body**; `/news/niagara-summer-camp-faqs-parents` **200, 10,845 B, real body**;
     `/sitemap.xml` **200, 22,841 B**; `aoniagara.campbrainregistration.com` **200, 740 B — a
     JavaScript SPA shell**, nothing enumerable. ⚠ Confirmed: `/chapter/niagara-region` **404s with
     ~55 KB of chrome**. PASS.
  3. *Catchment* — *"designed exclusively for autistic individuals **in the Niagara Region**"*;
     the programme space is in **Niagara Falls**. **Nominally 12/12; physically one site.** PASS.
  4. *Population match* — *"autistic individuals **aged 4 and up**"*, with *"20 to 30 support
     staff… **1:1 or 2:1 support**."* PASS.
  5. *Contact* — **Autism Ontario Program Space, MacBain Community Centre, 7150 Montrose Road,
     Niagara Falls ON**; **south@autismontario.com**; **Jen Guglielmi, jen.guglielmi@autismontario.com**
     (from the FAQ page). ⚠ **No phone number is published anywhere.** PASS-thin.
  6. *Current operation* — ⚠ **this is the finding; see below.** PASS on the organisation, FAIL on
     the camp page.
- **What moved:**
  - **⚠⚠ PROVENANCE CORRECTION — the camp page publishes almost nothing.** I loaded it rendered and
    it contains, in total: *"**Registration is now closed for the 2025 summer season.**"* and *"We
    look forward to welcoming campers back in the summer of 2026."* **No ages, no fees, no address,
    no contact, no eligibility, no support ratio, no municipalities.** Every operational fact in the
    register row comes from the **25th-anniversary news release of 18 August 2025** and the FAQ page
    — not from the camp page. The row must attribute them correctly, because the camp page is where
    a family will land.
  - **⚠⚠ The currency failure is worse than "a year stale".** On **22 August 2026** the page still
    announces the **2025** season's closure and looks forward to **summer 2026** — which has now
    happened. **The page has missed an entire season.** I could not confirm from any first-party
    Autism Ontario page that the 2026 camp ran. The finder's counter-evidence stands (the South
    Region page lists events dated August 2026 and the registration portal resolves), so the
    *region* is live — **the camp is unconfirmed for 2026 and must be shipped that way**:
    *"Autism Ontario has run a seven-week Niagara summer camp for 25 years; its own camp page was
    last updated for the 2025 season and does not confirm 2026 or 2027. Email
    south@autismontario.com before planning around it."*
  - **⚠ The information package is also 2025:** the FAQ page's download is
    **`camp_2025_information_package.pdf`**, described as *"Download the **Summer Camp 2025**
    Information Package"*. Do not send a family to it as current.
  - Confirmed verbatim from the anniversary release: *"For 25 years, our **7-week-long** summer camp
    has been a vital support system for autistic individuals **aged 4 and up**, offering
    recreational, social, and life skills programming… Each season, we hire **20 to 30 support
    staff** to ensure we can provide the **1:1 or 2:1 support** many campers require."*
  - Confirmed the finder's most useful new fact: **a physical Autism Ontario presence in Niagara
    Falls** — the Program Space at the MacBain Community Centre — where `loc_autism_ontario` is
    carried province-wide with no address.
  - **Cost remains genuinely unpublished.** The only funding statement is *"**Funded entirely through
    the generosity of our community**"*, which is a revenue statement, not a fee statement. **Do not
    infer that camp is free.**
- **Catchment, per municipality:** **one site, Niagara Falls (MacBain Community Centre).** The camp
  is named for the Region, so all twelve may register — but a **Wainfleet** family drives ~45
  minutes each way daily for seven weeks, and **Grimsby / West Lincoln** roughly the same. There is
  no transport offer published. **Write it as "Niagara Falls, open region-wide, no transport
  provided", not as "Niagara".**
- **Dated facts:** *"The camp page, as of 22 August 2026, still refers to the 2025 season as the
  most recent and to summer 2026 in the future tense; the linked information package is the 2025
  edition. Neither the 2026 nor a 2027 season is confirmed on any first-party page."*

---

### N084 F.A.S.T. Club · STARS · Play Pals (Autism Ontario South Region)
- **VERDICT:** SHIP-WITH-CORRECTION — **one sentence changes what these programmes are**
- **Six tests:**
  1. *Entity* — Autism Ontario, Charitable # 119248789RR0001. PASS.
  2. *URLs* — `/south-region-niagara-brant-haldimand-norfolk/children-and-youth-programs` **200,
     12,083 B raw**, rendered and read in full; `aoniagara.campbrainregistration.com` **200, 740 B
     SPA shell** — sessions and fees not enumerable, as the finder said. PASS.
  3. *Catchment* — ⚠ the page is headed **"South Region (Niagara, Brant, Haldimand, Norfolk)"** and
     **publishes no location for any of the three programmes.** The registration portal is
     `aoniagara`, which points at Niagara delivery, but nothing states where they run. **Unsettled.**
     PASS-thin.
  4. *Population match* — all three are *"open to individuals of **all abilities**, with
     **one-to-one support available as needed**"* — a real 1:1 offer, and the counterpoint to
     Welland's published "no" (N028). PASS.
  5. *Contact* — **south@autismontario.com** only. No phone, no address. PASS-thin.
  6. *Current operation* — a live registration portal that resolves, on a maintained regional site.
     ⚠ No dates, no sessions, no year anywhere on the page. PASS-thin.
- **What moved:**
  - **⚠⚠ THE SENTENCE THAT CHANGES THE ROW, and the register does not have it:** *"These programs
    **are not transfer of care** and **caregivers are required to remain on-site for the duration of
    the program**."* **These are not respite.** A caregiver hoping for two hours of relief gets
    none, and must stay in the building. Any row presenting them as a break for the carer would be
    actively wrong. This must lead.
  - **The three age bands, verbatim, which the register did not carry separately:**
    · **Play Pals — children ages 5-7**: circle time, fine and gross motor activities, sensory play,
      group activities; *"Turn-taking, sharing and social interaction will be encouraged."*
    · **F.A.S.T. (Fun, Active, Social Team!) Club — children ages 8-12**: *"Each week participants
      will work on a **different social goal** through play-based activities."*
    · **STARS (Social Training & Recreation Skills) — teens and adults aged 13 and up**, no upper
      bound: *"visual arts, fitness, quiet activities and group activities"* through the evening.
      ⭐ **STARS is one of very few programmes in this batch open to an autistic adult.**
  - **⚠ Name correction:** the register's expansion of F.A.S.T. is not given; the page spells it
    **"F.A.S.T (Fun, Active, Social Team!) Club"**. STARS = **Social Training & Recreation Skills**.
  - **⚠ Do not write "year-round".** The finder's heading calls these *"year-round Niagara social/rec
    programmes"*. The page says only *"each week"* and gives no season, no dates and no calendar.
    Nothing supports "year-round".
  - **Cost is unpublished** and not recoverable — the CampBrain registration portal is a JavaScript
    SPA that serves a 740-byte shell to any non-browser client. Recorded as a gap, not smoothed.
- **Catchment, per municipality:** **unsettled — no location is published for any of the three.**
  The regional scope is Niagara + Brant + Haldimand + Norfolk. Given the `aoniagara` portal and the
  Niagara Falls Program Space (N083), Niagara Falls is the likely venue, but **I will not assert
  it.** For the five small municipalities the practical answer is "email south@autismontario.com and
  ask where it runs" — which is itself worth shipping.
- **Dated facts:** none published — no session dates, no registration windows, no year. That absence
  is the fact to record.

---

### N095 High Risk Suicidal and High Risk Violence (Pathstone Mental Health)
- **VERDICT:** SHIP-WITH-CORRECTION — **the referral claim is softer than the register states, and the row has no contact**
- **Six tests:**
  1. *Entity* — Pathstone Mental Health, Niagara's **child and youth mental health Lead Agency**
     (the designation appears in the site's own footer navigation). PASS.
  2. *URLs* — `https://pathstonementalhealth.ca/service/high-risk/` **200, 47,230 B**, read in full.
     ⚠ For the trap catalogue: `/contact-us/` **404s with a 44,208-byte body**, and
     `/walk-in-clinic/` **redirects to `/walk-in-clinics/`** (plural). PASS.
  3. *Catchment* — ⚠ **the programme page states none.** Recovered from Pathstone's own walk-in
     page instead; see below. PASS-thin.
  4. *Population match* — *"The High Risk program serves **children and youth** identified at an
     elevated risk of **suicide and/or harm to others**… these youth receive **intensive,
     individualized services** aimed at reducing imminent risks and addressing other mental health
     treatment goals."* PASS.
  5. *Contact* — ⚠ **the register carried NONE, and the programme page publishes none.** Recovered
     first-party: **905.688.6850, ext. 9** (Pathstone's published prebooking and enquiry line).
     PASS after completion.
  6. *Current operation* — the finder's `modified` 2026-10-14 stamp; the page is live and sits in a
     maintained service tree. PASS.
- **What moved:**
  - **⚠ The finder's headline is an overstatement.** Their heading reads *"REFERRAL IS NOT
    SELF-REFERRAL."* The page actually says *"**Typically** referred by community partners including
    hospitals, schools, police, or child welfare."* **"Typically" is not "only"**, and the page does
    not bar self-referral. **And Pathstone runs an open walk-in service with no referral at all**
    (below), which is the general front door. Correct the row to: *"usually reached through a
    hospital, school, police or child-welfare referral; if you are a family in crisis, Pathstone's
    walk-in clinics take you with no referral and can route you."*
  - **⭐⭐ Added — the per-municipality walk-in map, first-party, and it is the access answer for this
    whole agency.** *"There is **no cost, no referral, and no health card needed** to access Walk-In
    Clinics services"*, first come first served, or prebook on **905.688.6850 ext. 9**:
    · **St. Catharines — The Pen Centre (Starbucks entrance)**, Mon–Thu 10:00–20:00, Fri 10:00–18:00;
      **The Branscombe Centre**, Mon–Thu 8:30–18:00, Fri 8:30–16:30
    · **Welland — Seaway Mall (near the Cineplex Odeon entrance), MONDAY only**, 10:00–18:00
    · **Pelham / Fonthill — Meridian Community Centre, WEDNESDAY only**, 10:00–18:00
    · **Niagara Falls — MacBain Community Centre, THURSDAY only**, 10:00–18:00
    · **Fort Erie — no in-person clinic**; *"connect with our offices at 905.688.6850 ext 9 to
      arrange a **virtual** session OR connect through One Stop Talk"*
    · **Grimsby — no in-person clinic**, virtual only, same instruction
    · **Beamsville / Lincoln — no in-person clinic**, virtual only, same instruction
    · **Not named at all: Thorold · Port Colborne · Wainfleet · West Lincoln · Niagara-on-the-Lake**
  - **Added — the virtual and after-hours ladder:** virtual walk-in through **One Stop Talk**
    (`onestoptalk.ca`) **Mon–Fri 12:00–20:00 and Sat 12:00–16:00**; outside those hours **Kids Help
    Phone** and **9-8-8** (`988.ca`); emergency → 9-1-1 or the nearest emergency department.
  - ⚠ **Ignore the fee sentence at the top of the High Risk page.** *"Please note that payments for
    workshops are accepted in cash or by cheque only"* is site chrome about Pathstone's paid
    workshops, **not about this programme.** A careless merge would attach a fee to a crisis service.
- **Catchment, per municipality:** **in-person walk-in in 4 of 12** (St. Catharines ×2, Welland,
  Pelham, Niagara Falls — five sites in four municipalities); **virtual-only in 3** (Fort Erie,
  Grimsby, Beamsville/Lincoln); **five municipalities not mentioned at all** (Thorold, Port
  Colborne, Wainfleet, West Lincoln, Niagara-on-the-Lake). Three of the four in-person towns get
  **one day a week each**. That is the honest picture and it should be shipped as the picture.
- **Dated facts:** none. The one-day-a-week clinic days are a standing schedule; stamp them
  "published 22 August 2026" because single-day schedules move.

---

### N099 NEDOP — Niagara Eating Disorder Outpatient Program (Niagara Health)
- **VERDICT:** SHIP-WITH-CORRECTION — **the register's central quote is from the wrong organisation**
- **Six tests:**
  1. *Entity* — **Niagara Health**, a public hospital corporation. Governmental. PASS.
  2. *URLs* — ⚠ the register carried it only as *"present in the Niagara Health sitemap… page body
     not separately fetched."* **Now fetched:**
     `https://www.niagarahealth.on.ca/site/eating-disorder-program` **200, 8,405 B**, read in full.
     PASS after completion.
  3. *Catchment* — Niagara Health serves the whole region; the programme page names no municipality
     limit. Based at the St. Catharines site (1200 Fourth Ave). **12/12 by rule, one location in
     practice.** PASS.
  4. *Population match* — *"provides outpatient services for clients **16 years and older** with
     Eating Disorders."* ⚠ **The register had no age band; 16+ is the gate.** PASS.
  5. *Contact* — **(905) 378-4647 ext. 32532 · fax (905) 834-7761 · nedop@niagarahealth.on.ca** ✓
     as carried. PASS.
  6. *Current operation* — a live page in Niagara Health's maintained service tree with a current
     referral form. PASS.
- **What moved:**
  - **⚠⚠ REFUTED — the register's quoted description is not NEDOP's.** The register quotes:
    *"The National Eating Disorder Information Centre (NEDIC) provides information, referrals and
    support…"* **NEDIC is a Toronto-based provincial information service and is a different
    organisation.** The actual first sentence of the NEDOP page is: *"The Niagara Eating Disorder
    Outpatient Program (NEDOP) provides outpatient services for clients 16 years and older with
    Eating Disorders."* The finder flagged that they had not fetched the body; this is the cost of
    that. **Replace the description.**
  - **⭐⭐ Added — the wait, which is the fact a family plans around:** *"At Niagara Health, we strive
    to see clients as quickly as possible. **The average length of time from receipt of completed
    referral to assessment is 10 to 12 weeks.** Please note, this timing can change."*
  - **⭐ Added — the referral is a substantial workup, not a form.** *"We ask that referrals include
    demographic information, a brief history of symptoms, **past and current height and weight,
    postural vital signs, laboratory work and an ECG**."* A family must get their GP to order blood
    work and an ECG before the referral is even complete — which is a large part of the ten-to-twelve
    weeks. **And the referral must be completed by a primary care provider** ✓ as the finder said.
  - **⭐ Added — the safety instruction, verbatim, and it must not be paraphrased:** *"We advise that
    clients see their family physician or primary care provider to ensure **medical stability while
    waiting** for assessment. **Individuals that are medically unstable should come to the Emergency
    Department for evaluation.**"*
  - **Added — what treatment is:** a medical and psychosocial evaluation plus inventories; a
    **program Dietitian** offering nutritional assessment and a treatment/management plan;
    evidence-based **group programming (psycho-education, CBT, interpersonal psychotherapy)**;
    individual therapy; outpatient management; *"we work in partnership with our client's additional
    care providers."*
  - **Added — the escalation route, which crosses into a covered area:** *"Clients that require more
    intensive treatment options will need to be referred to alternate **inpatient** programs"*, and
    for children and teenagers, *"the **Eating Disorder Programs at McMaster Children's Hospital**"*
    — i.e. Hamilton. Worth an interaction row.
  - **Confirmed the finder's routing insight:** this is the counterpart to West Niagara Mental Health
    Team's *"we do not provide… primary eating disorders treatment"*; together they are the complete
    Niagara answer.
- **Catchment, per municipality:** **12/12 by rule**, delivered from **one St. Catharines site
  (1200 Fourth Ave)**. For Wainfleet, Fort Erie or West Lincoln that is a 40–60 minute drive to each
  appointment in an outpatient programme that runs over months. Say the travel out loud.
- **Dated facts:** *"The published average wait from a completed referral to assessment is **10 to
  12 weeks**, and Niagara Health states the timing can change"* — a standing figure, so phrase it as
  published rather than as a promise.

---

### N101 Oak Centre — Welland clubhouse and the Port Colborne satellite
- **VERDICT:** SHIP-WITH-CORRECTION — an **extension** of a body earlier passes reported, not a new one
- **Six tests:**
  1. *Entity* — Oak Centre (Oak Centre Alternative Community Support), published on **Niagara
     Health's** Mental Health and Addiction Community Partners page — a hospital corporation listing
     it — plus the earlier healthline record for the Lake House. Two backends, one governmental.
     PASS.
  2. *URLs* — ⚠ the register carried **no URL**. Verified on
     `https://www.niagarahealth.on.ca/site/mental-health-community-partners` **200, 11,181 B**, read
     in full. PASS after completion.
  3. *Catchment* — ⚠ **not stated by the source.** It is a clubhouse: you attend in person. See below.
  4. *Population match* — *"a **psychosocial rehabilitation program following the clubhouse
     approach** for people with **serious and ongoing mental health issues**. Offering comprehensive
     support including **employment, education, housing, crisis**, etc… Services are available for
     individuals **16 years of age and older**."* PASS.
  5. *Contact* — **24 Dorothy St., Welland ON L3B 3V7 · 905-788-3010**; satellite **the Lake House,
     168 Catharine Street, Port Colborne ON L3K 4K6 · 905-834-4300**. PASS.
  6. *Current operation* — listed on a live hospital partner page alongside currently-operating
     crisis services. PASS.
- **What moved:**
  - **The finder's framing is right and I confirm it: this is an EXTENSION.** Earlier passes
    (`02_211index.md`, `01_municipal.md`) carried only **the Lake House in Port Colborne**. The
    **main clubhouse is in Welland**, and the Welland address, the 16+ gate and the hours are the
    access facts. **Do not author two bodies.**
  - **⭐ Added — the hours, and the two unusual ones are the point:** *"Monday, Tuesday, Thursday,
    Friday 8:30 a.m. to 4 p.m.; **Wednesday 8:30 a.m. to 8 p.m.**; **3rd Saturday of the month
    11 a.m. to 3 p.m.**"* Evening and weekend access at a clubhouse is rare and is exactly what
    someone whose isolation peaks at weekends needs.
  - **Added — the 16+ gate**, which the register did not carry, and which matches the region's other
    adult mental-health doors (COAST 16+, CMHA Safe Beds 16+, the Access Line 16+). **16 is the
    consistent adult threshold across Niagara mental health** — a useful cross-row fact.
  - **Added — context from the same page that a family needs alongside it**, all first-party:
    the **Mental Health and Addictions Access Line, 1-866-550-5205 press 2** — *"First point of
    access… **available for anyone 16 and older** looking for services for themselves or a loved
    one… in partnership with **16 mental health and addictions local service providers**… The Access
    line **follows up with agencies after each transfer** to ensure connection to service"*; and
    **COAST Niagara, 1-866-550-5205**, 24/7, *"services to individuals, **16 and over, who live in
    the Niagara Region**."* Either is the right first call before Oak Centre.
- **Catchment, per municipality:** **the source states none.** In practice a clubhouse is where its
  door is: **Welland (24 Dorothy St)** and **Port Colborne (168 Catharine St)** — **2/12**, both in
  south Niagara, both walkable only to people who live there. **A Grimsby or West Lincoln member
  would have to travel about an hour each way, daily, which is not how a clubhouse works.** Write it
  as a Welland/Port Colborne service, not a Niagara one.
- **Dated facts:** none. The third-Saturday pattern is standing.

---

### N108 Community Outreach Support Services (COSS) and Recreation / Leisure — BICR Niagara
- **VERDICT:** SHIP-WITH-CORRECTION — **the register had no URL and no contact, and the programme has moved address**
- **Six tests:**
  1. *Entity* — **Brain Injury Community Re-entry (Niagara) Inc.**, an incorporated non-profit with
     published annual reports, a board, a privacy policy and a client rights statement. Corroborated
     by the earlier `02_211index.md` healthline leg. PASS.
  2. *URLs* — ⚠ **the register carried none.** Resolved and verified:
     `https://bicr.org/services/community-outreach.shtml` **200, 5,428 B**;
     `https://bicr.org/services/recreation-leisure.shtml` **200, 7,339 B**; home `https://bicr.org/`
     **200, 10,108 B**. ⚠ For the catalogue: `bicr.org` has **no sitemap.xml and no wp-json** — it
     is a flat `.shtml` site and must be link-scanned; `/services/recreation.shtml` and
     `/contact.shtml` both **404 with ~600-byte bodies** (a rare *small*-body 404 on this site,
     unlike the big-body 404s elsewhere in this batch). PASS after completion.
  3. *Catchment* — *"individuals, families and caregivers **throughout Niagara**"*; the agency's
     eligibility page states *"**You must reside in Niagara Region**."* **12/12 by rule; two Thorold
     addresses in practice.** PASS.
  4. *Population match* — **acquired brain injury**, ages **18+** with *"consideration… [for]
     individuals 16 to 18"*. Disability-specific. PASS.
  5. *Contact* — ⚠⚠ **and this is the correction that matters most on this row: THE PROGRAMME HAS A
     DIFFERENT ADDRESS AND A DIFFERENT PHONE FROM THE AGENCY.** The home page announces:
     *"**NEW PROGRAM LOCATIONS!!** Our **PET, REC, and VOC** programs have new addresses. **PET and
     REC: 3300 Merrittville Hwy, Unit 1B, Thorold ON, 905-682-2678.** VOC: 3340 Schmon Parkway,
     Unit 2, Thorold ON, 905-687-6788."* **N108 is the REC programme** — so THE HUB is at
     **3300 Merrittville Hwy Unit 1B on 905-682-2678**, not at the main office. Main office:
     **3340 Schmon Parkway, Unit 2, Thorold ON · 905-687-6788 · toll free 1-800-996-8796.**
     PASS after completion.
  6. *Current operation* — ⭐ the strongest currency artifact in the batch, confirmed: the home page
     links a **"Summer 2026 Brainwaves Newsletter"** and a **"Summer 2026 Learning and Leisure
     Guide"**, described as the agency's **quarterly** publication. PASS.
- **What moved:**
  - **URLs and both contacts supplied**, with the PET/REC relocation (test 5).
  - Both programme descriptions **confirmed verbatim**, including the full activity list (art,
    cooking, pre-employment classes with volunteering, Model Railway Club, casino games, **music
    therapy**, music trivia, café group, fitness, pub games, education classes on understanding the
    brain, **pet therapy**, themed dances, movie-making and **laughter yoga**) and **WRAP (Work,
    Rest and Play)** *"in partnership with the **Niagara Parks Commission**"*, weekly greenhouse and
    garden volunteering.
  - **Added — the benefits list the agency publishes for the leisure programme**, which is what makes
    it a rehabilitation service rather than a social club: *"Improve memory, attention and problem
    solving skills · Enhance emotional and psychological well being · Encourage social connection and
    communication · Promote physical health and motor skills · **Help to regain practical skills for
    everyday life** · **Provide some structure** to participant."*
  - **Added — the day-trip programme**, which is real and is not obvious: sporting events (Blue Jays,
    Tiger-Cats, Toronto Rock), the Royal Ontario Museum, the Ontario Science Centre, performing arts,
    plus *"**vacation opportunities** throughout the year"*, and men's and women's social and support
    groups.
  - **Added — the eligibility exclusions, from the agency's own eligibility page**, because they cut
    deep and no index carries them: *"Significant psychiatric challenges **should be managed** and
    should not preclude the individual from being able to participate"*; *"**Specialized nursing
    needs are addressed by other professional agencies**"*; *"BICR recognizes that **none of its
    existing supports are long term in nature**"*; and *"There are times when… **a waiting list
    exists**."*
  - **Added — a funder note that explains an unusual benefit:** *"Funds received from Delta Gaming
    are used to purchase goods and services for BICR participants including **dental, health care &
    assistive devices**, as well as some therapeutic recreation activities."* **A brain-injury agency
    that can help with dental and assistive-device costs is not something a family would guess.**
  - ⚠ **Minor currency inconsistency to note, not to hide:** alongside the Summer 2026 publications
    the events block still shows a **"2025 Bowling Tournament"** and a golf tournament marked
    *"PLEASE CHECK BACK FOR UPDATES"*.
- **Catchment, per municipality:** **12/12 by the agency's own eligibility rule** (*"You must reside
  in Niagara Region"*), delivered from **two Thorold addresses**. ⚠ **But BICR itself says the region
  is not uniform** — its **Rural Services** arm exists precisely because *"smaller outlying
  communities [have] limited programming, services and transportation systems"*, and it runs
  **Mondays and Tuesdays only, along the Lake Erie shore from Fort Erie to Wainfleet**, with the
  **Brain Injury Association of Fort Erie**. So THE HUB in Thorold is the region-wide offer, and
  **Fort Erie, Port Colborne and Wainfleet get a two-day-a-week local alternative.** The five
  west-Niagara and lakeshore-west municipalities get neither.
- **Dated facts:** none. "Summer 2026" is a publication edition, not a deadline.

---

### N118 McNally House Hospice
- **VERDICT:** SHIP-WITH-CORRECTION — the register carried **no contact and no address**
- **Six tests:**
  1. *Entity* — McNally House Hospice. ⭐ **Charitable Registration No. 82883 4077 RR0001**, printed
     in its own footer — a registry witness — plus the org domain. PASS.
  2. *URLs* — ⚠ **the finder's domain finding is CONFIRMED and it is the important part.**
     `https://mcnallyhousehospice.com/` → **301 → `https://www.mcnallyhousehospice.com/`, 200,
     64,492 B**, read in full. `mcnallyhouse.ca`, `www.mcnallyhouse.ca`, `mcnallyhouse.com` and
     `mcnallyhouse.org` have **no DNS record at all**. ⚠ Also confirmed for the catalogue:
     `mcnallyhousehospice.com/sitemap.xml` returns **HTTP 200 with a ZERO-BYTE body** — the
     zero-byte false-200. PASS.
  3. *Catchment* — **CONFIRMED VERBATIM: *"Since 2008, McNally House Hospice has served the
     communities of **Grimsby, Lincoln and West Lincoln**."*** **3/12 — and all three are small
     municipalities with almost nothing else in this batch.** PASS.
  4. *Population match* — *"people living with a **life-limiting illness**, as well as **those in
     their life circle**"* — the second clause is the caregiver/family eligibility, and it is
     explicit. Palliative rather than developmental, but squarely in-population for a family in the
     end-of-life phase. PASS.
  5. *Contact* — ⚠ **the register carried NONE.** Published: **148 Central Avenue, Grimsby ON L3M
     4Z3 · 905-309-4013 · info@mcnallyhousehospice.com.** (⚠ their own footer misspells the town as
     *"Grimbsy"* — use Grimsby.) PASS after completion.
  6. *Current operation* — ⚠ **the finder's warning is right and I confirm the mechanism.** The home
     page's own wp-json `modified` is **2022-07-11** while the page renders three **current**
     campaigns — *"Charity Golf Classic"*, *"Life in Every Moment Campaign"*, *"Catch the Ace
     Grimsby"* — and child pages carry `modified` dates through **2026-04-28**. **Use the child
     pages' dates; a stale page-modified stamp on a live page is not evidence of a dead
     organisation.** PASS.
- **What moved:**
  - **Address, phone, email and charity number supplied.**
  - **⭐ Added — the residence, which is the concrete offer:** *"The hospice residence has **6 private
    rooms** attended to by nursing and personal support staff **24 hours a day, 7 days a week**."*
    Six beds for three municipalities is the capacity fact a family needs.
  - **Confirmed and it must lead: it is free.** *"We provide specialized palliative care **from time
    of diagnosis to bereavement, free of charge**."* ⚠ Note the scope — **"from time of diagnosis"**,
    not "from admission". The community programmes start long before a bed is needed.
  - **⭐ Added — the community programmes, which reach far more families than six beds:**
    *"In addition to our hospice residence program, we offer community based **bereavement, art
    therapy and psycho-spiritual services**. Our **Compassionate Community Program** aims to
    facilitate conversation around death, dying, loss and grief."*
  - **⚠ The children's programme flagged by the finder — treat as unconfirmed.** The page
    `/how-we-help-you/childrens-story-and-craft-time/` exists in the enumeration with a `modified`
    date of **2020-12-02**, nearly six years old. **Do not ship it as running.** Ask on 905-309-4013.
  - **⚠ A coverage gap in another row's source, worth recording:** the **Niagara Ontario Health Team
    Resource Navigator (N166) does not list McNally House anywhere** — including on its
    palliative-care category page. A family in Grimsby using NOHT's directory would not find their
    own local hospice. That is a fact about the directory, and it belongs in N166's row, not this one.
- **Catchment, per municipality:** **Grimsby, Lincoln and West Lincoln (3/12).** ⭐ This is the
  **only residential service in the batch located in west Niagara**, and it is one of very few
  things that answers "what is there in Grimsby / Lincoln / West Lincoln" with a building rather
  than a phone number. Everywhere else in the region is served by Hospice Niagara.
- **Dated facts:** *"Serving Grimsby, Lincoln and West Lincoln **since 2008**."* No expiring facts.
  The children's programme page dates to **December 2020** and should be phrased as *"a children's
  story-and-craft programme is listed but its page has not been updated since 2020 — confirm it
  still runs."*

---

### N122 Niagara Region Discretionary Health Benefits
- **VERDICT:** SHIP-WITH-CORRECTION — **one of the two strongest new rows in the batch**
- **Six tests:**
  1. *Entity* — Niagara Region as **CMSM**, delivering OW/ODSP discretionary benefits. Governmental,
     first-party. Not one of the five Hamilton-shared systems — Niagara is its own service manager —
     so authoring a Niagara row is correct. PASS.
  2. *URLs* — `/social-services/discretionary-benefits/health.aspx` **200, 14,221 B**, read in full.
     PASS.
  3. *Catchment* — *"**Niagara residents** receiving Ontario Works or Ontario Disability Support
     Program benefits."* **12/12.** PASS.
  4. *Population match* — **ODSP receipt is the eligibility.** Squarely in-population, no age limit
     published. PASS.
  5. *Contact* — **905-641-9960 ext. 6072 · fax 905-984-8760 · Ontario Works Discretionary Benefit
     Team, 234 Bunting Rd., St. Catharines L2R 6Z4** — all three confirmed verbatim on this page.
     ⚠ The finder's flagged fax discrepancy (**905-984-6759** on the Transit Benefit Pass page for
     the same team) stands; **this page says 905-984-8760**, so match the fax to the benefit and do
     not merge them. PASS.
  6. *Current operation* — a live Region page with a working online portal. PASS.
- **What moved:**
  - **⚠⚠ THE RULE THAT COSTS FAMILIES MONEY, and the register does not have it:** *"**Applications
    for financial assistance must be approved by Niagara Region BEFORE purchasing an item or
    service.**"* Buy the grab bars first and you get nothing. This must be the row's first
    instruction.
  - **⚠⚠ ADP FIRST, and the wording is asymmetric — quote it, do not resolve it:** *"The **Assistive
    Devices Program must be used first for all eligible items**. **If you're receiving Ontario
    Works**, you may qualify to receive the remaining balance."* Eligibility names **OW and ODSP**,
    but the balance sentence names **only OW**. **Do not silently extend it to ODSP; tell the family
    to ask.** ADP: **1-800-268-6021**.
  - **Added — what you must bring:** *"**One estimate** outlining the cost for each item or service
    requested"* and *"**Medical verification (letter)** to support requests for medical
    necessities."* Then *"a staff member will contact you to review your application."*
  - **⭐ Added — the complete published item list, which is the row's real value.** Verbatim:
    AeroChambers · **air conditioners for severe asthma, chronic obstructive pulmonary disease or
    emphysema** · beds due to a move · blood pressure monitors · breast pumps · **cleaning costs to
    prevent eviction due to hoarding** · contact lenses for adults · **CPAP supplies** · cribs ·
    **electric hospital beds for persons confined to a bed to prevent bedsores** · **electrical
    muscle stimulation devices** · fridges · **glasses for adults** · **hearing aids** · **home
    safety items, such as grab bars, bath transfer benches, toilet and shower commodes** · **medical
    marijuana vaporizer** · **orthotics** · **pressure relief mattresses** · **prosthetic
    appliances** · replacement of household items and personal effects in emergency situations due
    to fire or flood · stoves · **TENS machine** · utility disconnections.
    Several of these — hearing aids, adult glasses, grab bars, pressure-relief mattresses,
    air conditioning for COPD — are things families are routinely told are not covered anywhere.
  - **Added — the portal's real advantages:** register with a valid email, then *"Track the status of
    all your current and past applications · Upload documents · Get automatic email updates · See
    details about **missing information or eligibility decisions** · **Apply for multiple items in
    one application**."*
  - ⚠ **A defect on the Region's own page — do not reproduce it.** The health page describes the
    portal as *"a fast, easy and secure way to apply online for **funeral benefits**"* — copy pasted
    from the funeral-benefits page. The portal does handle health benefits (there is a separate
    "Apply for health benefits" link), but our row must not repeat the sentence.
  - ⚠ **Could not confirm on this URL:** the finder quotes *"If you're receiving Ontario Works
    benefits, contact your casemanager directly to request health benefits."* That sentence is **not
    on this page** as served today. It may sit on a sibling page. Ship the portal/phone/fax/mail
    routes, which are all on-page; treat the case-manager route as plausible but unverified.
- **Catchment, per municipality:** **12/12** — a Region-administered benefit with a central team at
  234 Bunting Rd, St. Catharines and an online portal. **No municipal counter, so a Wainfleet or
  West Lincoln family is not disadvantaged on access** — which makes this one of the few rows here
  that is genuinely uniform across the twelve.
- **Dated facts:** none. The before-you-buy rule is standing and applies in every window.

---

### N162 Distress Centre Niagara
- **VERDICT:** SHIP-WITH-CORRECTION — **the finder's headline claim about the org's own site is REFUTED**
- **Six tests:**
  1. *Entity* — Distress Centre Niagara. Own domain plus a listing on **Niagara Health's** Mental
     Health and Addiction Community Partners page, plus **CASON's April-2026 Community Resources
     PDF**. Three witnesses. PASS.
  2. *URLs* — `https://www.niagarahealth.on.ca/site/mental-health-community-partners` **200,
     11,181 B**; `https://www.distresscentreniagara.com/` **200, 14,542 B**. ⚠ **Note the fetch
     trap:** my first request for the org site returned a **zero-byte 200**; it yielded only on a
     retry with clean `--compressed` negotiation. That is almost certainly what happened to the
     finder too — see below. PASS.
  3. *Catchment* — four lines keyed to named municipalities, and **five municipalities are named by
     nobody.** See below. PASS-with-gap.
  4. *Population match* — *"24/7 free, confidential telephone crisis support and intervention for
     **anyone in the Niagara Region**"* — no diagnosis gate, no age gate published. A universal
     service, in scope as the crisis door for our families. PASS.
  5. *Contact* — the four lines, plus text and chat. See below. PASS.
  6. *Current operation* — 24/7/365 stated on the front page; the CASON directory carrying the same
     numbers is dated **April 2026**; the Niagara Health page is live. PASS.
- **What moved:**
  - **⚠⚠ REFUTED — and this is my most consequential single correction to a finder claim.** The
    finder wrote: *"own site… **it surfaces only the St. Catharines number 905.688.3711 in its
    header**, which is itself the point: **the org's own front page does not publish the other three
    lines**."* **It does.** `distresscentreniagara.com` publishes **all four numbers, with their
    municipality labels, in the site header**:
    · **St.Catharines — 905.688.3711**
    · **Port Colborne + Wainfleet — 905.734.1212**
    · **Fort Erie + Area — 905.382.0689**
    · **Grimsby + West Lincoln — 905.563.6674**
    The finder's read was almost certainly a truncated/zero-byte fetch. **Delete the "does not
    publish" line from the row** — it is a false criticism of an organisation that is doing the
    right thing.
  - **⚠ The Welland puzzle has THREE first-party labellings, not two, and the org's own is the
    narrowest.** Niagara Health: 905-688-3711 = *"St. Catharines, Niagara Falls **and Area**"* and
    905-734-1212 = *"Port Colborne, Wainfleet and Area"*. CASON (April 2026): 905-688-3711 =
    *"Niagara Falls, St. Catharines"* and 905-734-1212 = *"**Welland**, Port Colborne, Wainfleet"*.
    **Distress Centre Niagara itself: 905.688.3711 = "St.Catharines" alone** — it does not even
    claim Niagara Falls. **The three sources cannot be reconciled and I am not going to pretend
    otherwise.** Ship all four numbers with the municipalities each source names, and tell a family
    in an unnamed town to call the nearest.
  - **⚠ FIVE municipalities are named by no source, not four.** The finder listed Thorold, Lincoln,
    Pelham and Niagara-on-the-Lake. **Welland must join them**, because its assignment is disputed
    between two first-party sources. **Thorold · Lincoln · Pelham · Niagara-on-the-Lake · Welland**
    all fall into somebody's unnamed *"and Area"*.
  - **⭐⭐ Added — TEXT and CHAT, which the register has none of and which is the access route for
    exactly our population.** The front page carries *"**TEXT NOW 24/7**"* and *"**CHAT NOW
    24/7**"* alongside *"CALL NOW 24/7"*. **For a Deaf, hard-of-hearing, non-verbal or autistic
    person in crisis, a text line is the difference between reachable and not** — and it pairs
    directly with N109 (T9-1-1), where texting 9-1-1 is *not* possible. ⚠ **One internal
    inconsistency to record rather than resolve:** the same page's Help Seeker blurb says
    *"**24/7 telephone lines and 12/7 online services**"* while the buttons say the text and chat
    services are 24/7. **Ship "text and chat are offered; the site says 24/7 in one place and 12/7
    in another — call to confirm hours."**
  - **Added:** *"Highly skilled **volunteer** responders answer calls, providing emotional support,
    suicide and crisis prevention and intervention"*; the centre also delivers **Suicide Awareness
    Training**; it publishes an *"Approximate Cost Per Call: **$12**"* impact figure.
- **Catchment, per municipality:** **explicitly named: St. Catharines · Port Colborne · Wainfleet ·
  Fort Erie · Grimsby · West Lincoln** (6, plus Niagara Falls per Niagara Health and Welland per
  CASON = 8). **Unnamed by every source: Thorold, Lincoln, Pelham, Niagara-on-the-Lake** — and
  Welland is contested. ⭐ Note that **Grimsby and West Lincoln get their own dedicated line**
  (905.563.6674), which is unusual and good — those two are otherwise the least-served in this batch.
- **Dated facts:** none. 24/7/365 is a standing commitment. The CASON directory's **April 2026**
  date is currency evidence for the numbers, not an expiry.

---

### N166 Niagara Ontario Health Team (NOHT-ÉSON) and its Resource Navigator
- **VERDICT:** SHIP-THIN — **as a routing index, with an explicit staleness warning; the register's currency framing is wrong**
- **Six tests:**
  1. *Entity* — Niagara Ontario Health Team / Équipe Santé Ontario Niagara, a **provincially
     designated Ontario Health Team**. Governmental designation; published strategic plan and annual
     reports. PASS.
  2. *URLs* — `/resourcenavigator/` **200, 55,296 B**; `/wp-json/wp/v2/pages?per_page=100` **200,
     355,787 B, `x-wp-total: 83`**; the **French mirror** `/fr/explorateur-de-ressources/proches-aidants/`
     **200, 47,653 B**. All read. PASS.
  3. *Catchment* — Niagara Region, 12/12, as the region's OHT. PASS.
  4. *Population match* — ⚠ **it is a directory, not a service.** It has no eligibility and serves no
     one directly. In scope only as **routing knowledge**. PASS-as-index.
  5. *Contact* — ⚠ **none for a family.** The Resource Navigator's only feedback route is *"visit the
     **Contact Us** section of the NOHT-ÉSON website and include Resource Navigator in the subject
     line."* There is no help line. PASS-thin.
  6. *Current operation* — ⚠ **see the correction; this is where the register is wrong.** PASS on
     existence.
- **What moved:**
  - **⚠ Count correction: 22 category pages, not 24.** The register says *"**24 of the 83** are
    Resource Navigator category pages."* I count **23 URLs under `/resourcenavigator/`, of which one
    is the index** — so **22 categories**.
  - **⚠⚠ CURRENCY CORRECTION, and it inverts the register's framing.** The register presents the
    `modified` dates as evidence of freshness. The actual distribution is the opposite:
    **only five of the 22 categories were touched in 2026** — `caregivers` **2026-08-18**,
    `older-adult-care` **2026-08-18**, `palliative-care-end-of-life-care` **2026-08-18**,
    `chronic-diseases-care-management` **2026-08-18** and `doctornurse` **2026-02-11** (plus the
    index itself, 2026-02-10). **The other seventeen were last modified in 2023 or 2024** —
    `pain-management` **2023-02-24**, `hospital-services` **2023-03-01**, and fourteen more sitting
    at September–October 2024, including `mental-health-addictions`, `home-community`,
    `urgent-crisis`, `transportation`, `mobility`, `children-youth`, `basic-needs-and-social-supports`,
    `2slgbtq`, `french-health-and-community-services`, `indigenous-health-and-community-services`,
    `dental-health`, `healthy-living`, `newcomers`, `parenting-families-support` and
    `rehabilitation_pain`. **The Resource Navigator is a small recently-maintained core with a large
    two-to-three-year-old tail, and it must not be used as a currency witness for anything outside
    those five categories.**
  - **⚠ A demonstrated coverage gap, from my own batch:** NOHT's directory **does not list McNally
    House Hospice (N118)** anywhere, including under palliative care — so a Grimsby family using it
    would not find their own local hospice. **The directory is incomplete as well as partly stale.**
  - **Confirmed and worth keeping:** the French mirror is real and live, which matters because
    **Welland and Port Colborne are the two O. Reg. 272/25–designated French-language areas in
    Niagara**; a bilingual regional directory is consistent with that.
  - **Added — the front-door ladder the page itself publishes**, which is genuinely useful routing:
    family doctor or nurse practitioner first; **Health811 — call 8-1-1**, 24/7; **pharmacist
    prescribing for 13 conditions**; **Niagara Virtual Urgent Care** for non-life-threatening urgent
    issues; **Talk Suicide Canada 1-833-456-4566**, 24/7; 9-1-1 or the nearest emergency department
    for emergencies.
  - **Added — the "I'm looking for…" categories a family actually clicks**, which is the shape to
    carry: Urgent and/or Crisis Support · 2SLGBTQ+ Services · Family Doctor or Nurse Practitioner ·
    **French Language Health and Community Services** · Home Health and Community Support ·
    Hospital Services (and the rest of the 22).
- **Catchment, per municipality:** **12/12** as a web directory — but that is a property of websites,
  not of services. It gives a Wainfleet family exactly what it gives a St. Catharines family, which
  is a list. **Do not count it toward coverage in any municipality.**
- **Dated facts:** the per-category `modified` dates above are the fact. Phrase as *"NOHT's Resource
  Navigator refreshed its caregiver, older-adult, palliative and chronic-disease categories on
  18 August 2026; most other categories have not been updated since 2024, and two since 2023."*

---

### N172 Bethesda — Sex Therapy and Socio-Sexual Education and Consultation
- **VERDICT:** EDIT `loc_bethesda` — **the catchment is already right; the row is thin and needs the detail**
- **Six tests:**
  1. *Entity* — ⚠ **carried-check first, per the structural rule.** `grep -i 'Bethesda' data/` →
     **`loc_bethesda`, already carrying `serves_municipalities = Hamilton|Niagara|Brant|Haldimand|Norfolk`**,
     `service_system_region = Niagara/Hamilton region`, `confidence = medium`,
     `last_verified_date = 2026-06-02`, **`address` empty, `phone` empty**, and only the parent
     domain as a URL. **So this is an EDIT, not a new row — the catchment needs no extension, the
     content does.** Bethesda is also named twice on the DSO's own funded-services page (under
     **Niagara** and again under **Hamilton-Niagara Region**). PASS.
  2. *URLs* — `/en/adult/clinical-services` **200, 36,145 B** (the finder's 213,669 B was the
     un-gzipped raw); `/en/adult/behaviour-support-services` and `/sitemap.xml` also confirmed live.
     Read in full. PASS.
  3. *Catchment* — CONFIRMED VERBATIM: *"**In Hamilton, Niagara, Brant, Haldimand and Norfolk
     Regions**, Bethesda's Adult Clinical Services provides comprehensive person-centred assessments,
     treatments, consults, and educational and training opportunities."* PASS.
  4. *Population match* — *"adults with **developmental needs**"*; the psychology arm exists partly
     *"to determine developmental or intellectual disability."* PASS.
  5. *Contact* — ⚠ **`loc_bethesda` carries neither address nor phone.** Published:
     **Bethesda, 3280 Schmon Parkway, Thorold ON L2V 4Y6** and **Niagara Family Centre, 3310 Schmon
     Parkway, Thorold ON L2V 4Y6** — **two different buildings on the same street**, which resolves
     the apparent conflict between the register's "3280" and the healthline's "3310". Phone
     **905.684.6918**, info@bethesdaservices.com. PASS after completion.
  6. *Current operation* — a maintained multilingual site with a 280-URL sitemap and current service
     pages. PASS.
- **What moved:**
  - **Verdict shape: EDIT, not new.** The Niagara catchment is already carried and correct. What is
    missing is everything else.
  - **⚠ STRUCTURAL — access is through DSO, which is already carried.** *"You can access these
    services through **Developmental Services Ontario (DSO)**."* `loc_dsohnr` covers Niagara.
    **Do not author a Niagara DSO door for Bethesda.**
  - **⭐⭐ Added — an urgent drop-in that exists in Niagara and nowhere else in the agency:**
    *"**Urgent Mental Health and Wellness Support — Every Tuesday between 9:00am-5:00pm (currently
    Niagara only)**."* A weekly urgent clinical slot for adults with developmental disabilities,
    Niagara-exclusive. **Not in the register at all**, and it is the single most useful thing on the
    page.
  - **The finder's headline CONFIRMED:** **Sex Therapy** and **Socio-Sexual Education and
    Consultation** are both named services under Mental Health and Wellness. ⚠ Note the pairing with
    N198 — **Niagara has two socio-sexuality services for people with developmental disabilities
    (Bethesda's and Community Living Welland Pelham's), both DSO-gated.** That is a genuine and
    unusual local strength and the rows should cross-reference.
  - **⚠ Added — an access exception that will trip a family:** *"**Occupational Therapy — * Not
    accessed through DSO. We provide an **internal referral from another clinician**.**"* You cannot
    get Bethesda OT unless you are already inside Bethesda.
  - **⚠ Added — a mandatory first step for speech:** *"**All SLP services begin with the
    Introduction to Services - SLP Orientation Workshop.**"*
  - **Added — the full clinical menu**, none of which is carried: Mental Health
    Counselling/Psychotherapy · **ACT** · **CBT** · **DBT** · Health Counselling · Wellness through
    art and/or play · Sex Therapy · **Trauma Treatment and Counselling** · **EMDR** · Socio-Sexual
    Education and Consultation · Individual Counselling/Consultation · Educational Workshops ·
    **Bereavement Support (Let's Talk Group, workshops, individual support, grief counselling)**;
    therapy groups **MAP (Mapping My Body and Emotions)**, **Wonder of Me**, Anxiety and Depression,
    Wellness Through Art and **Caregiver Support Groups**; **Behaviour Support Services** including
    complex behaviour support plans, **Intensive Behaviour Supports** *"for individuals with complex
    needs requiring intensive programming within-group living settings"*, Behaviour Support Revision
    Clinics and Skill Building Groups; **Psychology**, including assessment to determine
    developmental or intellectual disability; **SLP with Caregiver Training**.
  - **⭐ Added — Caregiver Support Groups and SLP Caregiver Training are named services.** Directly
    on-product and absent from the carried row.
  - **Added — the team and the partnerships:** Psychometrists, Occupational Therapists,
    Speech & Language Pathologists, Social Workers and Behaviour Consultants; *"We are working
    towards becoming a **Trauma-Informed Agency**"*; *"Partnerships: **Safe Bed program at CMHA
    Niagara**; supports **Niagara Health**."*
  - **Recommend raising `loc_bethesda` from `confidence = medium` to `high`** and setting
    `last_verified_date = 2026-08-22`, with the two addresses and the phone filled in.
- **Catchment, per municipality:** **12/12 in Niagara** (plus Hamilton, Brant, Haldimand, Norfolk),
  delivered from **two Thorold buildings** and gated by DSOHNR. The Tuesday urgent clinic is
  Niagara-only. No per-municipality variation is published inside Niagara.
- **Dated facts:** none. The Tuesday urgent slot is a standing weekly schedule and the *"currently
  Niagara only"* qualifier is the agency's own hedge — carry the word "currently".

---

### N186 Programme luttant contre la violence faite aux femmes et les agressions à caractère sexuel (CSCHN)
- **VERDICT:** SHIP-WITH-CORRECTION — **it is not a Welland programme, it is a Hamilton–Niagara one, and we carry the Hamilton half already**
- **Six tests:**
  1. *Entity* — **Centre de santé communautaire Hamilton/Niagara (CSCHN)**, funded by the Government
     of Ontario (*"Ce programme bénéficie du soutien financier du Gouvernement de l'Ontario"*).
     ⚠ **Carried-check:** `grep -i cschn data/` → **`loc_cschn_hamilton`, "Centre de santé
     communautaire Hamilton/Niagara — **Hamilton**", `serves_municipalities = Hamilton`**, and
     `prog_cschn_ergotherapie` also `serves = Hamilton`. **We carry the body but only its Hamilton
     half.** PASS.
  2. *URLs* — `/programme-luttant-contre-la-violence-faite-aux-femmes-et-les-agressions-a-caractere-sexuel/`
     **200, 178,543 B**, read in full. PASS.
  3. *Catchment* — **two sites, both published on the page**: Hamilton and Welland. See below. PASS.
  4. *Population match* — ⚠ **this is a correction the row needs and it points the cautious way.**
     Verbatim: *"offert à **toute femme francophone âgée de 16 ans et plus**… est de promouvoir son
     bien-être **sans égard à** sa race, son origine, sa culture, sa religion, son orientation
     sexuelle, son âge, son statut socio-économique **ou ses limitations fonctionnelles**."*
     **The disability reference is a NON-DISCRIMINATION clause, not a targeting clause.** This is a
     universal service for francophone women 16+ that says it will not exclude disability. It ships
     as **routing knowledge for a francophone woman with a disability**, not as a disability
     programme, and the row must say which it is. PASS as routing.
  5. *Contact* — **Welland: 810 rue East Main, Welland ON L3B 3Y4 · tél 905-734-1141 · sans frais
     1-866-885-5947 · fax confidentiel 905-734-1017.** **Hamilton: 1320 rue Barton Est, Hamilton ON
     L8H 2W1 · tél 905-528-0163 · sans frais 1-866-437-7606 · fax confidentiel 905-528-9001.**
     ⭐ **The "fax confidentiel" at each site is a real access affordance** for someone who cannot
     safely make a phone call, and it is not in the register. PASS after completion.
  6. *Current operation* — the page is live and undated; ⚠ the site's own menu shows **"AGA 2024"**
     as the most recent annual general meeting. PASS-thin on currency.
- **What moved:**
  - **⚠ Catchment correction, and it raises an EDIT against a carried row.** The programme is the
    **Centre de santé communautaire Hamilton/Niagara's**, delivered at **both** its sites. The
    register frames it as "CSCHN Welland". **`loc_cschn_hamilton` carries `serves_municipalities =
    Hamilton` and is even named "— Hamilton".** The Welland site is a full second site with its own
    phone, toll-free and fax. **Recommend either extending that row or authoring a sibling
    `loc_cschn_welland`**, and — separately — checking whether **`prog_cschn_ergotherapie`
    (francophone occupational therapy, currently `serves = Hamilton`)** is also offered at Welland.
    The site's service menu lists **Services d'ergothérapie** and **Services de diététique et
    nutrition** without saying which site. **Do not extend the OT row without checking.**
  - **⚠ Do NOT ship the uniqueness claim.** The register's provenance line calls this *"the ONLY
    French-language sexual-violence service in [Niagara]"*. **Nothing on the page supports "only"**,
    and I did not establish it. Drop the word.
  - **✅ Consistent with the FLSA rule, which is a positive check:** **O. Reg. 272/25 designates
    Port Colborne and Welland only** in Niagara, and this francophone service's Niagara site is in
    **Welland**. That is the designation working as expected. **Do not extend it to any other
    Niagara municipality on designation grounds.**
  - **Added — the access route:** *"**Tous nos services individuels sont sur rendez-vous**"* — all
    individual services are by appointment; there is a *"Prendre un rendez-vous"* route and a
    *"Devenir client.e"* intake path.
  - **Added — group and prevention work, which the register does not have:** *"Activités et groupes
    de soutien pour femmes"*, and workshops *"**Pour les élèves · Auprès des parents · Auprès du
    personnel enseignant et des personnes-ressources**"*.
  - **Added — the named resources it routes to**, including **Fem'aide** (the register has this),
    *Action ontarienne*, *Femmes ontariennes et droit de la famille*, a **Carnet de ressources**,
    a **Guide de services**, an anti-human-trafficking booklet, and separate anonymous-reporting
    routes for **Hamilton** and for **Niagara**.
- **Catchment, per municipality:** **Welland (1/12) for the Niagara site**, plus Hamilton. Francophone
  women elsewhere in Niagara travel to Welland or use **Fem'aide 1-877-336-2433** (provincial, 24/7).
  ⚠ For **Grimsby, Lincoln and West Lincoln** the Hamilton site at 1320 Barton St E is closer than
  Welland — worth saying, and it is only visible because the page publishes both.
- **Dated facts:** none on the programme. The site's latest AGM is **2024**, which is a currency
  signal on the site, not on the service.

---

### N209 Lions Foundation of Canada Dog Guides
- **VERDICT:** SHIP-WITH-CORRECTION — real, free, and **it does not fill the psychiatric-dog hole**
- **Six tests:**
  1. *Entity* — Lions Foundation of Canada Dog Guides. ⭐ **Registered charity number 13024 5129
     RR0001**, published in its own footer — registry witness — plus the healthline listing that
     files it as *"located outside of Niagara, but provide service to Niagara"* under both region
     parameters. Two backends. PASS.
  2. *URLs* — `/get-a-dog-guide/` **200, 44,431 B**; `/contact/` **200, 41,790 B**;
     `/applicant-and-client-appeals/` **200, 44,596 B** — ⚠ the finder enumerated this one but did
     not read it; **I did**, and it yielded a real fact (below). Home `/` **200, 41,651 B**. PASS.
  3. *Catchment* — Canada-wide; every programme description says *"Canadians"*. Serves all twelve
     Niagara municipalities from **Oakville**. PASS.
  4. *Population match* — seven programmes, each with its own disability and age gate. PASS.
  5. *Contact* — **152 Wilson Street, Oakville ON L6K 0G6 · (905) 842-2891 · TTY (905) 842-1585 ·
     Fax (905) 842-3373** — confirmed identically on the contact page and in the site footer, which
     settles the finder's address-consistency question. PASS.
  6. *Current operation* — **© 2026** footer, a live gift shop, day-school programme and events
     calendar, and a working appeals form. PASS.
- **What moved:**
  - **The "no cost" claim CONFIRMED, but sourced correctly.** It is **not** on `/get-a-dog-guide/`
    or `/contact/`. It is on the **home page**: *"Your support will empower a Canadian living with
    a disability with a Dog Guide **at no cost to them**."* ⚠ Note it is **donor-facing copy**, not a
    programme fee statement — it is unambiguous, but cite the home page.
  - **⚠⚠ THE CORRECTION THAT MATTERS: the register overstates what this fills.** Its
    `already_carried` note says the carried COPE row *"does not place guide, hearing, seizure-alert,
    diabetic-alert, autism **or psychiatric** dogs — i.e. the carried row covers **none of the six
    programs above**."* **Lions Foundation does not place psychiatric or PTSD service dogs either.**
    Its seven programmes are Canine Vision, Hearing, Service, Seizure Response, Autism Assistance,
    Diabetes Alert and Facility Support. **The psychiatric/PTSD service-dog hole remains open after
    this row ships** and the row must not imply otherwise.
  - **The seven programmes with their exact gates, verbatim — and two carry diagnostic gates the
    register does not state:**
    · **Canine Vision** — *"Canadians (**14+ years**) who are **blind or visually impaired**"*
    · **Hearing** — *"Canadians (**16+ years**) who are **deaf or hard of hearing** and are unable
      to detect important sounds"*
    · **Service** — *"Canadians (**14+ years**) who have a **physical or medical disability**"*;
      retrieve objects, open and close doors and appliances, get help by barking or activating an
      alert system
    · **Seizure Response** — *"Canadians (**14 years or older**) diagnosed with **intractable
      epilepsy**"* ⚠ **"intractable" is a hard diagnostic gate**, not "epilepsy"
    · **Autism Assistance** — *"**children (ages 3-12)** on the autism spectrum"* ⚠ **upper bound
      12** — a 13-year-old cannot apply to this stream
    · **Diabetes Alert** — *"Canadians (**14+ years**) who have **type 1 diabetes"* ⚠ **type 1
      only**; type 2 is excluded
    · **Facility Support** — *"for **professional agencies**"*, not individuals. **Not a family route.**
  - **⭐ Added — a real appeals right, with a deadline, from the page the finder did not read:**
    *"Clients may appeal a decision related to **service withdrawal or a denial of an application**
    within **60 days** of that decision being communicated to them. Clients will be asked to
    complete the Appeal Application form here, or to contact us directly at **(905) 842-2891**."*
    **A 60-day appeal window on a denial is exactly the kind of fact this project exists to
    surface**, and it was one click away.
  - **Added:** a French mirror at `/fr/`, a published Donor Bill of Rights, Ethical Code, Complaints
    and Refund policies, and a **Dog Guides Scholarship**.
- **Catchment, per municipality:** **12/12 — genuinely uniform**, because the service is national and
  the training happens in Oakville. Every Niagara family has the same access. ⚠ The practical
  constraint is not geography but the residential training requirement at Oakville, which the
  programme pages describe per-stream; that is a travel-and-time cost the row should mention.
- **Dated facts:** the **60-day appeal window** is the only one, and it is relative to the decision
  date, so it reads true in any window.

---

### N226 The AAC Clinic is an ADP expanded-level designated clinic (Hotel Dieu Shaver)
- **VERDICT:** SHIP-WITH-CORRECTION — **the register row had no URL and no contact, and one exclusion is missing**
- **Six tests:**
  1. *Entity* — **Hotel Dieu Shaver Health and Rehabilitation Centre**, a public specialty hospital,
     and — the second witness — **the Ministry of Health's Assistive Devices Program**, which
     designates it: *"We are designated as an **expanded level clinic by the Assistive Devices
     Program (ADP)**."* Governmental designation. PASS.
  2. *URLs* — ⚠ **the register carried NO URL.** Resolved and verified:
     `https://www.hoteldieushaver.org/site/outpatient-aac-clinic` **200, 12,178 B**, read in full.
     (The finder's 68,118 B was an un-gzipped raw read of the same page — all quoted content is
     present and verbatim.) PASS after completion.
  3. *Catchment* — the hospital describes itself as serving *"thousands of patients **across the
     Niagara Region**"*; the clinic page states no municipality limit. **12/12 by rule, one site in
     practice.** PASS.
  4. *Population match* — CONFIRMED VERBATIM: *"Adults whose **verbal communication is unreliable,
     insufficient, or not well understood** by others · Adults with **physical difficulties that
     impede functional writing and/or computer use** · Adults whose speech or written communication
     is **anticipated to decline with progression of illness**."* Admission: *"Valid Ontario Health
     Card · **18 years or older** · Speech and/or handwriting does not currently meet daily
     communication needs (or there is an anticipated decline in function)."* PASS.
  5. *Contact* — ⚠ **the register carried none.** Published, and **the label matters**:
     *"Contact our **AAC department** at **(905) 685-1381 x85210**"* — the extension is the clinic,
     the bare number is the hospital switchboard. Hospital: **541 Glenridge Avenue, St. Catharines
     ON L2T 4C2 · (905) 685-1381.** PASS after completion.
  6. *Current operation* — a live page inside a maintained outpatient service tree, alongside seven
     sibling clinics. ⚠ **No dated artifact on the page** — the only year is *"The AAC Clinic at
     Hotel Dieu Shaver **opened in 2014**."* PASS-thin on currency.
- **What moved:**
  - **URL and the extension-bearing contact supplied.**
  - **⚠ Added — an exclusion the register does not have and that will send families to the wrong
    door:** *"Please note that **this clinic does not provide traditional speech therapy or
    occupational therapy**."* Hotel Dieu Shaver has a **separate Speech-Language Pathology**
    outpatient service; a family whose relative needs ordinary speech therapy after a stroke must go
    there, not here.
  - **Added — an urgency instruction that is genuinely load-bearing for a progressive illness:**
    *"**Early referrals are recommended** to optimize communication options and ensure timely access
    to services."* For ALS especially, voice banking must happen while speech remains.
  - **Every quoted fact CONFIRMED verbatim**, including *"**There is no fee** for the services
    provided by the AAC Clinic"*, the ADP expanded-level designation, the ODSP / extended-benefits /
    **Ontario Federation of Cerebral Palsy** / **ALS Canada** funding routes, the physician-or-nurse-
    practitioner referral requirement with the Outpatient Rehab Referral Form, the team (SLP, OT,
    Communication Disorders Assistant, **Equipment Coordinator**), and the service list — including
    **head control and eye control**, **mounting to a wheelchair**, **voice banking and message
    banking** *"(available for qualifying clients only)"*, **family/caregiver training**, and
    **in-person and/or remote appointments**.
  - **Added:** the clinic publishes a downloadable **AAC Clinic brochure**, and the page states the
    clinic *"highly respects client goals and preferences"* with an explicit now-and-future framing.
  - **Confirmed the finder's cross-age point:** together with **Niagara Children's Centre's** AAC
    service (0–18), Hotel Dieu Shaver's 18+ clinic completes the region's AAC pathway. Worth an
    interaction row; and note **N189** puts Niagara Children's Centre at the same 567 Glenridge Ave
    address block as this hospital's neighbour.
- **Catchment, per municipality:** **12/12 by rule, one site at 541 Glenridge Avenue, St.
  Catharines.** ⭐ Mitigated by *"**in-person and/or remote appointments available**"*, which is the
  right answer for a Wainfleet or West Lincoln family — but the **assessment and equipment fitting**
  realistically require attendance, and mounting a device to a wheelchair certainly does. Say both.
- **Dated facts:** none. *"Opened in 2014"* is history. The ADP designation carries no published
  expiry — phrase as *"designated as an ADP expanded-level clinic as of 22 August 2026"*.

---

## Batch 4 — summary for the orchestrator

**Counts (44 rows):** SHIP-WITH-CORRECTION **38** · SHIP-THIN **4** (N079, N131, N136, N166) ·
EDIT **1** (N172 → `loc_bethesda`) · REJECT **1** (N008) · SHIP **0**.

**Moved: 44 / 44 = 100%.** Split: **CORRECTION/COMPLETION 43 (97.7%)**, **REJECTION 1 (2.3%)**.
Zero rows were refuted as non-existent. Not one row was right as written.

**Municipality reach.** Of the twelve, my 44 rows reach: Fort Erie 8 · Grimsby 9 · Lincoln 9 ·
Niagara Falls 12 · Niagara-on-the-Lake 9 · Pelham 10 · Port Colborne 11 · St. Catharines 12 ·
Thorold 9 · **Wainfleet 9** · Welland 12 · **West Lincoln 10** — counting only rows whose *source*
names or admits the municipality. **All twelve are reached.** Rows that genuinely reach the five
small municipalities *inside* them, rather than offering service from St. Catharines: **N133**
(WLCC, in Smithville) · **N118** (McNally House, in Grimsby, serving Lincoln and West Lincoln) ·
**N079** (Without Borders, Port Colborne–Wainfleet) · **N177** (Meals on Wheels, Port
Colborne/Wainfleet) · **N189** (ICDP, home visiting, all twelve) · **N204** (five operators mapped
to all twelve by name) · **N198**/**N074** (the DD agencies for Pelham and for Grimsby/Lincoln/West
Lincoln). Rows that **exclude** small municipalities by name: **N152** (six of twelve; excludes
Wainfleet, West Lincoln, Lincoln, Grimsby, NOTL and St. Catharines) and **N095** (in-person walk-in
in four; five municipalities not mentioned at all).

**Corroboration that collapsed to one backend: 4 rows.** N079 (the Without Borders page alone; the
agency's existence rests on the DSO listing, the programme's does not) · N084 (autismontario.com
only; the CampBrain SPA yields nothing) · N136 (notl.com only) · N101 (Niagara Health's partner page
carries the whole record; the earlier healthline note covers only the Port Colborne satellite).
Two further rows were *rescued* from single-backend by a second first-party source found during
verification: **N177**'s phone is independently published by CSSN (N204), and **N058**/**N152**/
**N074**/**N079**/**N080**/**N198** all gained a governmental witness from Developmental Services
Ontario's funded-services page in a single fetch.

**Three most consequential changes**
1. **N109 (T9-1-1) — you cannot text 9-1-1.** *"Registered users **must place a conventional voice
   call to 9-1-1**… **NO cell phone can initiate a text messaging session** with a 9-1-1 centre.
   Unsolicited text messages sent to the number 9-1-1 are **not delivered**."* The register's route
   would have told a Deaf person to text in an emergency. Added with it the Bell Relay numbers for
   non-emergency police contact (**711**, 1-800-855-0511, 1-800-855-1155).
2. **N061 / N139 (Niagara Renovates) — closed for 2026.** The Region's own pages open with *"This
   program is closed for 2026. Applications will reopen in 2027,"* while the healthline record the
   candidate was built from was refreshed **28 July 2026** showing it available. Registry strong for
   existence, weak for currency, measured live. Recovered with it the **twelve per-municipality MLS
   property-value ceilings**, the income and asset tests, and the fact that it is a **loan
   registered on title**.
3. **N133 (WLCC) — the Township describes the agency wrongly and its link is broken.** West Lincoln
   publishes that WLCC gives *"housing assistance (**rent subsidy**)"*; WLCC's own site has **no
   housing programme at all** — its Emergency Assistance is **utility** subsidy. The Township's
   "WLCC website" link is `href="/"`, returning the family to the Township home page, and the
   plausible domain `wlcc.ca` resolves at HTTP 200 to an unrelated **construction company**. The
   real site (`westlincolncc.com`) yielded three disability-relevant programmes nobody had:
   **Medical & Dental Assistance**, **free on-site Mental Health Counselling**, and **Care For A
   Ride** — whose published exclusion is decisive: *"our vehicle is **not equipped with a ramp**, so
   riders must be able to load and unload independently."*

**Structural findings that are NOT rows in this batch and need a decision**
- **⚠ The Fedcap Hamilton-Niagara gap is real and it also affects a covered area.** Community Living
  Welland Pelham's own page names *"**FedCap Program for the Hamilton/Niagara Region**."* The only
  Fedcap row in `data/` is **`loc_fedcap_halton`**. There is **no Employment Ontario Service System
  Manager row for Hamilton or for Niagara.** Recommend authoring `loc_fedcap_hamilton_niagara`.
- **`loc_cschn_hamilton` carries `serves_municipalities = Hamilton`** but CSCHN has a **full Welland
  site** (810 rue East Main, 905-734-1141, sans frais 1-866-885-5947). Extend, or author a sibling.
  Do **not** extend `prog_cschn_ergotherapie` without a per-site check.
- **`prog_hamilton_t911` carries no Bell Relay numbers.** Bell Relay is national; that row should get
  the same three.
- **Confirmed as needing nothing:** `loc_dsohnr` and `loc_passport_hn` **already carry Niagara**
  (`Hamilton|Niagara|Haldimand|Norfolk|Brant`), and `loc_bethesda` already carries the right
  five-area catchment. **No Niagara-local door was authored for any of the five shared systems.**
  **`loc_contact_hamilton` is Hamilton-only and Contact Niagara is a genuine peer**, confirmed on
  DSO's own children's-access-centre list — so N058 is a new row, not a duplicate.
- **Two whole services found on pages I loaded and not in any batch row:** **NOTL Snow Shovelling
  Assistance** (volunteer matching, no income/age/disability test, 905-468-3266 ext. 0) and the
  **Joint Accessibility Advisory Committee** shared by six or seven small municipalities — whose
  membership the same page states two different ways.

**What I could not settle**
- **Community Living St. Catharines' "and area"** — 36-page own-site read never defines it; Thorold,
  Niagara Falls and NOTL are plausible. Phone ledger.
- **Whether CSSN provides transportation in Grimsby** — the Town of Grimsby says yes on a page that
  also cites the dissolved **HNHB LHIN**; CSSN's own extension list omits Grimsby for rides while
  including it for meals. Phone ledger.
- **Whether Autism Ontario's Niagara summer camp ran in 2026** — the camp page still announces the
  **2025** season's closure on 22 August 2026 and links a **2025** information package.
- **Where F.A.S.T. Club, STARS and Play Pals physically run** — no location is published and the
  CampBrain portal is a 740-byte SPA shell.
- **Distress Centre Niagara's assignment of Welland** — three first-party sources, three different
  municipality labellings, irreconcilable. Five municipalities are named by nobody.
- **Whether N122's discretionary ADP top-up reaches ODSP recipients or only OW** — eligibility names
  both; the balance sentence names only OW.
- **N197's `905-685-2671`** — a St. Catharines courthouse number I could not label from a
  first-party ministry source. Phone ledger before it ships as the V/WAP intake line.
- **NTEC's published programme email `dcope@ntect-nss.com`** — an extra "t" against their own domain.
  Phone ledger.

**Tooling notes worth propagating**
- **Two fetch passes beat one.** Nine hosts returned **zero-byte HTTP 200s** on a first pass that
  set `Accept-Encoding: gzip, deflate, br` explicitly alongside `--compressed`; every one of them
  returned a full body on a retry that let curl negotiate. **This almost certainly produced the
  false "org's own page does not publish the other three numbers" finding on N162 and the false
  "JS-only" diagnosis on N074.** Recommend the two-pass fetch be the standard method.
- **Big-body 404s, five more measured:** `/costs` on mealsonwheelspc.ca **89,844 B**; three
  ontario.ca guesses at **27,495–27,517 B**; `pathstonementalhealth.ca/contact-us/` **44,208 B**.
  And a *small*-body 404 on bicr.org (**596–608 B**), which is the opposite failure mode on a flat
  `.shtml` site.
- **Domain-guess trap, measured again:** **`wlcc.ca` → `lubbersconstruction.com`, HTTP 200.**
- **Zero-byte false-200 on a sitemap:** `mcnallyhousehospice.com/sitemap.xml`.
- **Expired TLS on a Government of Ontario host:** `attorneygeneral.jus.gov.on.ca` fails
  certificate verification. Do not link it.
- **One government page corroborated six rows in one fetch:** `dsontario.ca/funded-services` names
  Bethesda, CL St. Catharines, **Community Living Grimsby, Lincoln, West Lincoln** (= Inclusion West
  Niagara), CL Fort Erie, CL Port Colborne–Wainfleet, CL Welland Pelham, and **Niagara Training and
  Employment Agency / Niagara Support Services**, plus **Contact Niagara** as the children's access
  centre. Cheapest corroboration in the pass.
