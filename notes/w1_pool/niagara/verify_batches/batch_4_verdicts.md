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
