# York Region — Housing stack (CMSM layer) + `residential_care_subsidy`

FINDER 03 / SUB-AGENT B. Date: 2026-08-19. Working notes, W0 Part 2 York sweep.
STATUS: COMPLETE.

## Bottom line

| Ask | Verdict |
|---|---|
| `residential_care_subsidy` | **PROGRAM FOUND** — "Housing with Supports (formerly domiciliary hostels)", 24 licensed homes, explicit disability eligibility. **NEW ROW.** Per-diem rate not published (method for that negative given in §1b). |
| Accessible/modified unit route | **NEW ROW** — Request for Modified Accessible Unit (physician-completed), plus a parallel accessible building-selection catalogue, plus a separate HYI in-place **internal transfer on medical grounds**. |
| Waitlist priorities | SPP (domestic violence/trafficking) only on the public page — but **In-Situ Priority exists and has an explicit disability trigger + a "bridging benefit"**, and the Region's own FAQ wrongly denies it. |
| COHB | Referral-only, offered by the Region in wait-list order. **2.3-year average wait vs 9.6 years for a subsidized unit.** |
| Rent/utility assistance | **We carry only half of it** — Housing Stability Program is OW/ODSP-only; the **Homelessness Prevention Program** for everyone else is a MISSING ROW. |
| Supportive/emergency housing | Many new partner bodies; **Krasman Centre** (peer-run mental health) is the notable one. |
| Ontario Renovates / home repair | **`prog_york_home_repair_program` does not check out** — York's Ontario Renovates is a provider-side capital-repair loan that closed in 2020. Verify-or-remove. |

### Row actions
- **ADD** `prog_york_housing_with_supports` (residential_care_subsidy) — §1, §1b
- **ADD** `prog_york_homelessness_prevention_program` — §5b
- **ADD** modified/accessible unit access route — §2a/2b (and HYI internal transfer, §2c)
- **ADD** In-Situ Priority + bridging benefit — §3b
- **ADD** the three social-work programs, esp. Community Housing Family Support Worker — §2d
- **CORRECT** `prog_york_housing_stability` — OW/ODSP-only gate, 2-year lockout, own phone line — §5a
- **CORRECT** `prog_york_housing_subsidy` — $80K income / $75K asset limits, RDSP + disability-trust exemptions, additional-bedroom rule, one-offer rule — §3
- **VERIFY-OR-REMOVE** `prog_york_home_repair_program` — §7
- `prog_york_homemakers_services` — verified, genuinely thin at source — §5c

---

## HEADLINE: `residential_care_subsidy` — **YORK REGION RUNS ONE. CELL IS FILLED.**

**Program name: "Housing with Supports"** — york.ca states in its own words that this is the
successor to the domiciliary hostel program. Same local name Peel uses. Antonio does **NOT**
carry this row for York.

- **URL (LOADED-OK, HTTP 200, plain curl):** `https://www.york.ca/support/housing/housing-supports`
  (Drupal node/43751). Also summarised on `https://www.york.ca/support/housing` and inside the
  FAQ accordion on `https://www.york.ca/support/housing/applying-subsidized-housing`.
- Delivered by: The Regional Municipality of York, Community and Health Services —
  Housing Services Branch / Social Services (the Lodging Bylaw names the **General Manager of
  Social Services** as the licensing authority).

### Quoted definition + what the money covers

> "Housing with supports (formerly domiciliary hostels) offers housing and daily meals for people
> who need supervision of their daily living activities. These are permanent homes for most people
> who stay there."

> "York Region may be able to offer financial help to pay for housing at a home. This funding is
> for people who cannot pay the full cost on their own. Assistance covers:
> - The cost to stay at the home
> - A monthly allowance to cover personal needs expenses
> - The cost of special services offered at the home"

> "All homes undergo inspections conducted by authorized regulatory bodies to ensure compliance
> with applicable standards and safety requirements."

### Quoted eligibility (verbatim)

> "To qualify for assistance, individuals must:
> - Be at least 18 years of age
> - Require supervision in activities of daily living
> - Not be eligible for long-term care, and
> - Require financial help*
>
> They also must either:
> - Be the recipient of mental health services or have a mental health diagnosis
> - Have a physical and/or developmental disability verified by a medical doctor, hospital or
>   referral source, or
> - Be a frail, elderly person
>
> *This will be assessed by York Region staff."

**Note the disability hook is explicit and three-way** (mental health / physical or developmental
disability / frail elderly) — this is squarely a disability-relevant row under our inclusion rule.
Note also the **"Not be eligible for long-term care"** negative test — that is the operational
boundary against LTC and is the kind of detail that decides a real case.

### Quoted intake route (verbatim) — note it is OPERATOR-FIRST, not Region-first

> "Contact the home you are interested in and make an appointment to visit. The staff will help
> you decide if the home will meet your needs. They can also help you find out if financial help
> may be available.
>
> When you choose a home, the home staff will contact York Region and set up an appointment for
> you. You will meet with York Region staff to talk about your finances and find out if you
> qualify for help."

This is materially different from every other York housing intake (which runs through Access York
/ Housing Access). **You pick the home first; the home pulls the Region in.** A caregiver who
calls Access York first will be routed back out to the operators.

### Licensing: York Region licenses these homes under its own bylaw

- **Lodging Bylaw No. 2014-71 (Bill No. 74), "A bylaw to provide for the issuance of licences for
  lodging houses"** — PDF, 21 pages, LOADED-OK (`https://www.york.ca/media/107191/download?attachment`,
  linked as "Lodging Bylaw" from the Housing with Supports page).
- Definition quoted: *"'lodging house' means any house or other building or portion of it in which
  four (4) or more persons are lodged for hire, but does not include a hotel, hospital, long term
  care home, home for the young or institution if it is licensed, approved or supervised under an
  Act, other than the Municipal Act"*.
- Licensing authority = **General Manager of Social Services**; appeals go to a **Licence
  Committee** comprising the Commissioner of Community and Health Services, the Medical Officer of
  Health and the Regional Solicitor. Enforcement/inspection powers under Municipal Act ss. 11,
  151, 436, 444.
- So the answer to "does the Region license or fund rest homes" is **BOTH — it licenses them under
  Bylaw 2014-71 and it funds per-resident assistance through Housing with Supports.**

### 24 licensed homes named on the page (with municipality)

Aurora: Cobblestone Lodge Retirement Home (15029 Yonge St; "fully accessible home").
East Gwillimbury: Cedar Lane Residential Home; Country Living Retirement Home; MacDonald House
Seniors Inc.; The Newmarket Residence; Queenview Residential Home (all-female); Valley View Rest
Home; Westwood Manor.
Georgina: Fairpark Manor; **Halsey Lodge** ("a home for residents with mental health illnesses who
cannot function independently. It also provides short-term respite care"); Hilltop Manor
Retirement Residence; Pipe and Slipper Home (males); Sunnybrook Residential Care Home;
Victoria House.
Newmarket: Botsford Place (all-male); Brigitta's Residential Home (all-female); Brookside Lodge;
**Heritage Lodge York Region** ("a home for residents with mental health illnesses who cannot
function independently"); **Hillcrest Residential Home** (same mental-health wording); Parkview
Manor ("a fully-accessible home"); Prospect House.

> "All homes are supervised 24 hours a day, seven days a week."

Three homes are explicitly mental-health homes (Halsey Lodge, Heritage Lodge, Hillcrest); two are
explicitly fully accessible (Cobblestone Lodge, Parkview Manor); one offers **short-term respite
care** (Halsey Lodge) — a respite lead worth carrying.

**Geographic skew worth flagging to a caregiver:** every single home is in the north/central belt
(Aurora, East Gwillimbury, Georgina, Newmarket). **There is not one Housing with Supports home in
Markham, Vaughan, Richmond Hill, King or Whitchurch-Stouffville** — i.e. none in the three largest
and most populous municipalities in the Region. A family in Markham placing a relative is looking
at a 40–60 km move.

### METHOD (how the cell was established — per instruction)

1. Downloaded the full Drupal sitemap: `https://www.york.ca/sitemap.xml?page=1` and `?page=2`
   (both HTTP 200), 3,292 `<loc>` URLs extracted.
2. Grepped the sitemap for `residential|domicil|hostel|rest-home|board-and|per-diem|supportive|
   supported-living|shelter|homeless` — **the grid-cell vocabulary returned nothing usable**
   (only homelessness-plan and one unrelated `ohr-somayach-residential-centre` housing location).
   This is exactly the failure mode the brief warned about.
3. What actually found it: fetching the housing hub `https://www.york.ca/support/housing` and
   reading the **"Types of Housing Supports" accordion in the raw HTML**, where the last item is
   "Housing With Supports … (formerly domiciliary hostels)". The `href` in the DOM
   (`/support/housing/housing-supports`) is a page whose slug contains neither "residential" nor
   "care" nor "hostel" — grep-invisible. Confirmed by grepping the raw HTML for the anchor.
4. Cross-confirmed on two other pages (`/support/housing`, `/support/housing/applying-subsidized-housing`
   FAQ accordion) and against the licensing bylaw PDF.

**Lesson for the runbook:** the Peel cross-area lead ("Housing With Supports") was the right
search string but the *sitemap slug did not contain it either* — `housing-supports` is
indistinguishable from a generic "housing supports" landing page. The find came from reading the
hub page's accordion DOM, not from URL enumeration. Recommend the runbook add: *for the
residential-care cell, always read the service-manager housing hub's own taxonomy list, in raw
HTML, before concluding absence.*

---

## 2. Housing York Inc. + the accessible/modified unit route

### 2a. `Request for Modified Accessible Unit` form — **NEW DISABILITY-SPECIFIC ACCESS ROUTE, not carried**

- `https://www.york.ca/resource/request-modified-accessible-unit` → **302 → `/media/95781`**;
  PDF LOADED-OK (99,554 bytes, 3 pages), extracted with `pypdf`.
  Form number **22-2077**, "COMMUNITY AND HEALTH SERVICES / SUBSIDIZED HOUSING / Request for
  Modified Accessible Unit".

> "There are a number of subsidized housing units in York Region that have been modified to be
> accessible for people living with physical disabilities who use a mobility device such as a
> wheelchair. Availability of units is limited within York Region."

Modifications listed verbatim: *"Barrier-free unit · Roll-under cooktop · Lowered countertop ·
Hand rails or grab bars · Roll-in shower · Accessible toilet seat height · Roll under sinks ·
Widened doorways · Side-by-side fridge/freezer · Slanted wall mirrors"*, with the caveat
*"Modifications may vary between units. Modified accessible units may not include all
modifications listed above."*

**Eligibility, quoted — this is the load-bearing bit:**

> "To be eligible for a modified accessible unit:
> - An applicant must have an eligible application on York Region's subsidized housing wait list.
> - One or more household members requires accessibility modifications as a result of a condition
>   that requires the permanent or regular use of a wheelchair. **The use of a scooter or walker
>   does not necessarily qualify an applicant for a modified accessible unit.**
> - The household member requiring the modified accessible unit must be able to live independently
>   or has the necessary supports in place to be able to live independently.
>
> Community housing providers do not provide support services. If support services are required,
> they must be arranged by the applicant to be eligible for subsidized housing."

> "Applicants must notify Housing Access if your needs change or if any of your information changes
> within 30 days of the change."

**A physician must complete Section 4.** The physician is asked: does the patient require a
mobility device (wheelchair / scooter / walker / other); permanent or temporary (and if temporary,
expected duration); and *"Does your patient have a deteriorating medical condition that will
increase the need for unit modifications over time?"* — a forward-looking question that a family
should answer carefully, because a "yes" with a stated timeframe is what gets a progressive
condition matched to a unit that will still fit in five years.

Collected under the authority of the **Housing Services Act, 2011**; MFIPPA s.29(2) and PHIPA
s.18(1) notice on the form.

The public-facing wording of the same route, quoted from the subsidized-housing FAQ:

> "Some housing providers have wheelchair accessible units. Your doctor must complete our Request
> for Modified Unit form. Once we receive the form, we will assess your eligibility for this type
> of unit. … If you are approved for an accessible unit and become eligible to participate in the
> online offer process, you will be able to view and express interest in accessible units."

### 2b. The two building-selection forms — accessible vs non-accessible streams

- `https://www.york.ca/resource/applicant-accessible-building-selection-form` → 302 → `/media/95446`
  — PDF LOADED-OK, 367,884 bytes, **10 pages**, form **21-2013 "Accessible Building Selection"**.
- `https://www.york.ca/resource/applicant-non-accessible-building-selection-form` → 302 →
  `/media/95441` — PDF LOADED-OK, 434,956 bytes, **11 pages**, form 21-2013 "Non-Accessible
  Building Selection".

Both are mandatory: *"You must complete this section as part of your application."* York runs a
**parallel accessible building inventory** — an approved-accessible applicant selects from a
different (shorter) list of buildings than everyone else. That is the practical meaning of the
approval: it changes which catalogue you shop from.

Shared mechanics, quoted:

> "Note to Applicants: Beginning January 1, 2021, applicants on the subsidized housing wait list
> will receive ONE offer of housing. If you do not accept your first offer of housing, your
> application will be cancelled. We recommend you make your building selections carefully."

Geography is chosen in three bands: *"South – (Markham, Richmond Hill, Vaughan) · Central –
(Aurora, East Gwillimbury, King, Newmarket, Whitchurch-Stouffville) · North – (Georgina)"*.

Accessibility symbol, quoted: *"This symbol means the building has one or more wheelchair
accessible units. Visit our website at york.ca/housing to view our detailed inventory of
wheelchair accessible units."*

Seniors buildings: *"To be eligible for seniors housing, all members of the household must be 60
years of age or older."* Provider types: *"Co-op = Co-operative · NP = Non-profit · HYI = Housing
York Inc."*

Rent Supplement units, quoted — an addressless stream:

> "York Region negotiates agreements with various landlords and gives the landlord the difference
> between the subsidized amount you pay and the market rent for the unit. These locations change;
> therefore, we do not list the addresses where the buildings are located. You only need to select
> the municipality. You will be informed of the address only when you are being offered a vacant
> unit."

---

## 3. Subsidized housing waitlist / registry — priorities and eligibility

`https://www.york.ca/support/housing/applying-subsidized-housing` — LOADED-OK (HTTP 200; the FAQ
body is in the DOM inside collapsed accordions, recovered from raw HTML).

Scale, quoted: *"York Region manages a central housing wait list for approximately 5,000
subsidized rental housing units in the Region operated by Housing York Inc. and non-profit and
co-operative housing organizations."* Housing York Inc. itself: *"It owns and operates over 3124
subsidized and market rent housing units across York Region."*

### Financial eligibility (quoted) — carries three disability-relevant exemptions

> "Annual household income from all sources must be less than $80,000"
> "Total value of all assets owned by you and all members of your household who are over the age
> of 16 must be less than $75,000. … Some assets, including Registered Retirement Savings Plans,
> Registered Education Savings Plans and **Registered Disability Savings Plans are not counted
> toward the limit**, but you must still declare them."

Exempt-asset list, quoted, includes: *"Registered accounts/investments (Registered Disability
Savings Plan (RDSP), …)"*, *"Life insurance with a cash surrender value up to $100,000"*,
*"Business assets … up to $20,000"*, and — **materially for our users** — ***"Trust fund for a
person with disability, up to $100,000"***. That last one is a Henson-trust-adjacent exemption we
should be able to speak to.

### The independence test (quoted) — the gate that catches disabled applicants

> "You must be able to live independently, with or without supports"

> "An individual is considered to be able to live independently if they are able to perform the
> essential activities of day-to-day living, or can do so with the aid of support services and
> demonstrates that those support services will be provided when they are required. **Applicants
> are responsible for arranging their own support services, as they are not provided by community
> housing providers.**"

### Additional-bedroom rule (quoted) — disability-specific

> "An additional bedroom can be requested if:
> - Couples cannot share a bedroom because of a disability or medical condition
> - Additional space is needed to store medical equipment related to a disability or significant
>   medical condition
> - The member of the household has joint custody of a child
>
> If you need an additional bedroom due to a medical disability, have your doctor complete a
> Request for Additional Bedroom form and submit the form to Housing Access for review."

### Priority categories — and an internal contradiction on york.ca

**Special Priority Policy (SPP)** is the only category the public page admits to, and it is
domestic-violence/trafficking only, quoted:

> "Special priority is intended to support survivors of abuse or human trafficking permanently
> separate from their abuser by providing access to community housing. Special priority is for
> applicants whose safety is at risk from domestic abuse or trafficking and does not apply to
> applicants who want to separate because a relationship is not working or to applicants in a
> housing crisis."

> "Applicants approved for Special Priority are prioritized according to the date York Region
> receive their Special Priority Request Form and are ahead of all other households on the
> chronological wait list."

Four qualifying situations quoted: currently living with an abuser; stopped living with them
within the last three months (or ongoing abuse); *"You are a sponsored immigrant, and your sponsor
is abusing you"*; currently trafficked or trafficked within the last three months. Three-step
process; forms = Request for Special Priority Form + Proof of Joint Residency + Verification of
Abuse or Trafficking Form + Record of Abuse or Trafficking (last two by a qualified professional).
Submission: email, or **17150 Yonge Street, 5th Floor, Newmarket, Ontario L3Y 8V3, Attention:
Special Priority, Housing Access Unit**. Step 1 quoted: *"Applicants must be eligible on the
chronological subsidized wait list, prior to applying for Special Priority."*

Then the FAQ says flatly:

> "**Does York Region have any other priorities on the wait list?** There are no other priority
> categories in York Region. All applicants are listed on the waiting list by the date they
> applied for subsidized housing."

**That statement is contradicted by York's own published policy.** See §3b.

### 3b. **IN-SITU PRIORITY — a local priority category with an explicit DISABILITY trigger**

- `https://www.york.ca/resource/situ-priority-application-faq` → 302 → `/media/84776` — PDF
  LOADED-OK (134,592 bytes). Titled *"In-Situ Priority Application — Frequently Asked Questions,
  Community and Health Services Department, Housing Services Branch"*.

> "In-situ is a local priority category on the centralized waiting list for subsidized and
> affordable housing. Households in the in-situ category rank higher than most other applicants on
> the waiting list."

Who: *"Market rent households who are currently living in a non-profit or co-operative housing
community in York Region and meet all of the eligibility criteria."*

Quoted criteria: household in a social housing market rent unit; applicant over 16; all members
legal residents/refugee claimants; *"The household has experienced a loss that resulted in a
significant decrease in income (decrease of at least 20% or more)"*; *"The household can't pay rent
(over 50% of household's income goes toward paying for rent and utilities)"*; *"Total household
assets do not exceed $20,000"*; arrears repayment plan in place; *"The household does not receive
Housing Allowance"*; *"The loss was involuntary"*; *"The loss is expected to be permanent or
long-term (expected to be over two years)"*.

**The disability trigger, quoted from the eligible-circumstances table:**

> "Permanent or long-term disability (over 2 years) — Disability or chronic illness acquired by a
> household member or its dependent that restricts a household member from continuing to work"

The other eligible circumstance is *"Loss of a family member that was contributing to the
household's income — Passing away of a family member, or Admission of a family member to a
long-term care facility"*.

Explicitly ineligible, quoted: *"Loss of employment *Not including loss of employment due to
permanent or long-term disability"*, marital separation, incarceration, maternity leave, return to
school, voluntary retirement, guarantor breakdown, sponsorship breakdown.

**The bridging benefit** — a distinct piece of money we do not carry:

> "If a household is approved for in-situ priority it will be placed on its Housing Provider's
> priority waiting list for subsidized housing and will qualify to receive a bridging benefit
> while waiting for a housing subsidy."
> "The bridging benefit is a set amount of subsidy provided to households that were approved for
> in-situ priority and are waiting for subsidized housing. The bridging benefit is provided to the
> household after it was approved for in-situ. It is paid directly to the Housing Provider."
> "The amount of the bridging benefit is determined based on unit location, size, and the Canadian
> Mortgage and Housing Cooperation (CMHC) average market rents. The bridging benefit is calculated
> once, at the time the applicant qualifies for the benefit and is based on the most current CMHC
> data"

Route: *"submit the complete package to your Housing Provider"* — **not** to Housing Access. So
this is a provider-mediated priority, which is probably why the public FAQ denies it exists.

**So the honest answer to "is there a disability priority beyond SPP?" is: yes, one — in-situ —
but only if you already live in a market-rent unit in a non-profit or co-op, and it is applied for
through your housing provider, and the Region's own public FAQ wrongly says it does not exist.**

### 3c. Rent Assistance — a parallel benefit that REMOVES you from the wait list

- `https://www.york.ca/resource/rent-assistance-information-sheet` → 302 → `/media/129856` — PDF
  LOADED-OK, *"UNDERSTANDING YOUR RENT BENEFIT"*, Housing Services, 1-877-464-9675.

> "Rent Assistance provides a rent benefit to eligible households, reducing the amount of rent you
> have to pay. The rent benefit covers the difference between the rent you pay based on your income
> and the market rent for your unit. It is paid directly to your housing provider."

> "**Applicants who accept a Rent Assistance offer will be removed from York Region's subsidized
> housing wait list.**"

That is a genuine trap and exactly the kind of trade-off a caregiver needs told: taking the
portable-style benefit ends your place in the queue for a permanent RGI unit.

Calculation, quoted: *"For households not receiving Ontario Works (OW) or Ontario Disability
Support (ODSP) payments, your rent portion will be about 30% of your households' total net income
as shown on line 23600 of your Proof of Income Statement or Notice of Assessment"*; *"For
households receiving Ontario Works (OW) or Ontario Disability Support Program (ODSP) benefits,
your rent is based on the maximum shelter allowance for the applicable household size"*.

Student rule with a disability carve-out, quoted: *"Income earned by full-time students is not
included in your rent calculation. A full-time student is someone taking at least 60% of a full
course load, **or in the case of a student with a permanent disability, at least 40% of a full
course load**."*

Asset rule with an OW/ODSP carve-out, quoted: *"Your total household assets must be below $75,000
… **If all members of your household are part of an OW or ODSP benefit unit, the asset limit does
not apply to you**, as OW and ODSP have their own asset limits and reporting requirements. You are
not required to report assets or provide verification documents."*

30-day reporting duties quoted include *"A household member begins to receive OW or ODSP benefits"*
and *"Decrease in total household income of 20% or more"*.

Related forms in the sitemap (all `/resource/…`, all real): `regional-rent-assistance-guide`
(→ /media/84696, 705KB PDF, LOADED-OK), `regional-rent-assistance-benefit-calculation-form`,
`regional-rent-assistance-rent-benefit-request-form`, **`regional-rent-assistance-appeal-decision-form`**
(an appeal route), `guide-administering-rent-geared-income-rgi`, `rent-subsidy-review-form`,
`guide-understanding-your-rent-subsidy`.

### Offer process — one shot

> "Wait list applicants receive one offer of housing, in accordance with provincial rules. If you
> turn down the offer of housing, you will no longer be eligible for subsidized housing and you
> will be removed from the wait list."

No published wait-time figure was found on the applying page; see open items.

---

## 5. Rent / utility assistance — **TWO programs, and we only carry one**

`https://www.york.ca/support/housing/rent-and-utility-assistance` — LOADED-OK.

> "York Region residents may be eligible to receive financial assistance for rent, mortgage
> payments, utilities and other housing costs and/or arrears through **two programs**."

The split is by benefit status, and it is clean:

### 5a. Housing Stability Program = the row we already carry (`prog_york_housing_stability`) — **OW/ODSP ONLY**

> "People on Ontario Works or the Ontario Disability Support Program who are behind on rental,
> mortgage or utility payments can get support from the Housing Stability Program for:
> - Preventing a utility cut off
> - Preventing an eviction due to unpaid rent
> - Last month's rent deposit
> - Moving and storage costs
> - Utility deposits and reconnection costs
> - Household items"

> "To be eligible for the Housing Stability Program, you must:
> - Live in York Region
> - Be homeless or at risk of homelessness
> - Receive assistance from the Ontario Works or Ontario Disability Support Program
> - **Have not received benefits from this program within the last two years**"

Apply: **Toll Free 1-888-256-1112**, TTY dial 711. *"An appointment will be made with a Housing
Stability Worker to see if you are eligible for the program."* Follow-up: *"Follow up support will
be provided to you two weeks, one month, three months and six months after receiving benefits from
this program."*

**CORRECTION TO OUR ROW:** the two-year lockout and the ODSP-recipient gate are the two facts that
decide most real cases, and the intake number is a *different* number from Access York
(1-888-256-1112, not 1-877-464-9675). Check `prog_york_housing_stability` carries all three.

### 5b. **Homelessness Prevention Program (HPP) — MISSING ROW.** For people NOT on OW/ODSP

> "People who are behind on rental, mortgage or utility payments can get support from the
> Homelessness Prevention Program."

> "The Homelessness Prevention Program helps eligible York Region residents, who are homeless or
> at risk of homelessness **not receiving Ontario Works or Ontario Disability Program benefits**,
> to stabilize their housing."

Covers, quoted: *"First and last month's rent · Rental arrears · Utility arrears · Utility security
deposit · Utility reconnection fees · Moving costs · Assistance with mortgage payments or arrears ·
Landlord and tenant mediation"* — note it covers **first AND last month's rent** and **mortgage
arrears**, both broader than the Housing Stability Program's list.

Eligibility quoted:

> "- Be a resident of York Region
> - Not receive Ontario Works or Ontario Disability Support Program benefits
> - Be a Canadian citizen, permanent resident or refugee
> - Verify being under threat of losing housing, utility service disconnection, or are homeless or
>   living in a temporary shelter
> - Total housing costs must be sustainable when compared to monthly income
> - Have a household income equal to or less than below:"

| Family size | Income |
|---|---|
| 1 Person | $47,952 |
| 2 Persons | $67,814 |
| 3 Persons | $83,056 |
| 4 Persons | $95,904 |
| 5 Persons | $105,224 |
| 6 Persons | $117,458 |
| 7 or more Persons | $126,870 |

Apply: **Access York 1-877-464-9675**, or dial 711 TTY, Mon–Fri 8:30 a.m.–4:30 p.m. Same follow-up
schedule (2 weeks / 1 month / 3 months / 6 months). The page also lists an extensive
what-to-bring documentation table (ID, immigration status, employment/income, assets, living
expenses, financial, medical incl. *"Doctor's letter (for urgent medical needs)"*, and *"Eviction
notice / Landlord and Tenant Board hearing information"*).

**Why this matters for us specifically:** a disabled adult on **CPP-D only**, or a family caring
for someone whose ODSP application is still pending, is *excluded* from the Housing Stability
Program and *belongs* in HPP. Without this row Antonio will send that household to the wrong
number.

---

## 5c. Homemakers Services (`prog_york_homemakers_services`) — verified, thin at source

`https://www.york.ca/support/financial-assistance/homemakers-services` — LOADED-OK. Full text:

> "York Region can help cover the cost of an in-home homemaker for people who have a temporary or
> permanent illness or disability. Homemakers can help with laundry, meals and light housekeeping."
> "To be eligible for Homemakers Services you must: Be temporarily or permanently ill or disabled ·
> Meet financial need requirements"
> "To apply for in-home homemaker services, please contact Access York at 1-877-464-9675"

No dollar caps, no hours cap, no income test published. Our row cannot be deeper than the source;
this is a genuine thin-where-real. (Statutory backing is the *Homemakers and Nurses Services Act* —
not named by York.)

---

---

## 1b. Housing with Supports — the operating machinery, from the Region's own 10-Year Plan

Source: **"Housing Solutions: A place for everyone — YORK REGION 10-YEAR HOUSING PLAN, JUNE 2014"**,
`https://www.york.ca/media/75996/download` — PDF LOADED-OK, 8.78 MB, 32 pages, extracted with
`pypdf`. **This document is 2014** — treat the *numbers* as historical, but it is the only place
York publishes the program's internal structure, and the structure is corroborated by the live
page and the still-in-force 2014 bylaw.

> "The Region funds and administers a domiciliary hostel system that provides supported housing
> services for people with disabilities and mental health needs."

> "York Region provides support for residents who need supervision of their daily living activities
> in domiciliary hostels. Domiciliary hostels are an important part of a broad system of housing
> and supports services for people who are at risk of homelessness. The program includes:
> - **Licensing over 650 domiciliary hostel beds** through York Region's Lodging House By-law and
>   monitoring compliance with standards of care for residents
> - Administering agreements with domiciliary hostel operators to fund **financial support for
>   board and lodging and a monthly personal needs allowance for about 400 residents**
> - **Funding for Quality of Life Programs** for domiciliary hostel residents to enhance social
>   inclusion
> - Providing a **Regionally-funded clothing allowance** to ensure domiciliary hostel residents
>   have adequate and weather appropriate clothing
> - Providing financial and support services to domiciliary hostel residents and making referrals
>   to appropriate community resources to enable them to maintain their housing"

Scale of historical spend, quoted from the same document's 2002–2012 accomplishments list:
*"Providing more than $29 million in domiciliary hostel funding for people who need housing with
supports"*.

**Three components the live web page does not mention and we should carry as operational detail:**
the **Quality of Life Programs** funding, the **Regionally-funded clothing allowance**, and
**case-management/referral support** attached to residency. A family placing someone should know
the clothing allowance and personal needs allowance exist and are separate from the board-and-
lodging payment.

### On the per-diem rate specifically — NOT PUBLISHED; here is exactly what I checked

I could **not** find a published per-diem dollar figure. Method, so the absence is auditable:

1. Grepped all 3,292 sitemap URLs for `per-diem|perdiem|domicil|hostel|residential|rest-home`
   — nothing.
2. Read the live Housing with Supports page in full (raw HTML, accordions included) — it names
   the three things assistance covers but **no rate**.
3. Read the **Lodging Bylaw 2014-71** in full (21 pp.) — it is a *licensing* bylaw; the fee is a
   licence fee on the operator, not a per-diem to the operator. No per-diem.
4. Read the **2014 10-Year Housing Plan** (32 pp.) — gives programme structure and the $29M
   aggregate, no rate.
5. Read **Housing Solutions 2023 Progress Report** (Committee of the Whole, Community and Health
   Services, **June 13, 2024**, escribe DocumentId 44530, 15 pp., LOADED-OK) — grepped for
   `domiciliary`, `Housing with Supports`, `per diem`: **zero hits**. The Region's own annual
   Housing Services progress report to Council does not mention this program at all.
6. Read the **Implementing the Canada-Ontario Housing Benefit Program** report (Committee of the
   Whole, **March 12, 2020**, escribe DocumentId 10841, 11 pp.) — no per-diem.
7. Checked the **December 4, 2025 Housing and Homelessness Committee memo** (escribe DocumentId
   48455, 9 pp., LOADED-OK, from the Commissioner of Community and Health Services and the
   Commissioner of Finance) — no domiciliary/per-diem hits.
8. Two targeted web searches against `yorkpublishing.escribemeetings.com` for
   `"domiciliary hostel" / "Housing with Supports" per diem rate` returned only the pages above.

**Conclusion on the rate:** the per-diem is set administratively and is not a published figure.
Antonio should say the assistance exists and what it covers, and route to the operator/Region for
the amount — it should **not** guess a number. (Contrast: the *client-side* facts — what's covered,
who qualifies, how to apply — are all fully published and quotable, above.)

### Currency evidence for the Housing with Supports row

- The page is live and lists **24 named homes with current phone numbers**, several described as
  "newly renovated" — an inventory that is maintained, not an orphan page.
- The **Lodging Bylaw 2014-71 remains the linked, in-force instrument** on that page.
- The program's own name change ("formerly domiciliary hostels") reflects the province-wide
  post-2012 consolidation into the Community Homelessness Prevention Initiative and its successor
  the Homelessness Prevention Program — consistent with York's current HPP naming elsewhere on the
  site (see §5b). So the naming on the page is *current-era*, not 2012-era.
- Weakness to record honestly: **no Date Modified is exposed** on york.ca pages, and the program is
  absent from the 2023 Progress Report. Currency confidence: **good on content, medium on
  last-review-date.**

---

## 2c. Housing York Inc. — corporate facts and the accessibility posture

`https://www.york.ca/support/housing/housing-york-inc` — LOADED-OK.

> "As York Region's housing corporation, Housing York proudly manages a diverse portfolio of
> townhomes and apartment buildings, located across all nine cities and towns. Housing York is
> committed to inclusivity and accessibility, offering housing solutions for seniors, families,
> **individuals with diverse abilities** and multilingual residents within supportive communities."

By the numbers, quoted: *"Established in January 2003 · **38 community housing properties and seven
emergency and transitional housing properties** · Approximately 5,000 residents · 3,124 units"*.
Market rent: *"Subscribe to receive updates about available market rent units in **17 Housing York
communities**."*

Contact: **1-866-308-2226**, Mon–Fri 8:30–4:30, mailing office **17150 Yonge Street, 5th Floor,
Newmarket, ON L3Y 8V3**. Offices are *"open to the public, however, visits are strictly by
appointment only."*

**Is there disability-specific STOCK?** Not as a separate portfolio — HYI's answer is (a) the
region-wide **accessible-unit inventory** reached through the Request for Modified Accessible Unit
route (§2a/2b), and (b) **seniors buildings** (all members 60+). There is no HYI-only disability
priority.

Two accessibility commitments worth quoting:

> "Documents are available in an accessible format or with communication supports upon request.
> Contact: 1-866-308-2226"

and the **Resident Inclusion Plan**, listed on the resident-information page under "Inclusion".

### Resident-side forms that matter to a disabled tenant already housed

`https://www.york.ca/support/housing/housing-york-inc/housing-york-inc-resident-information`
— LOADED-OK. The document table lists, among others:

- **Internal Transfer Policy and Guidelines + Request for Internal Transfer Form + *Medical
  Verification Form*** — i.e. **an in-place tenant whose condition changes can transfer to an
  accessible unit on medical grounds without going back to the wait list.** This is a distinct
  route from the applicant-side Request for Modified Accessible Unit and we do not carry it.
- **Annual Subsidy Renewal Form**, Employment Income Verification Form, Guide to Understanding Your
  Rent Subsidy, **Request for Review Form – Tenant/Member** (the internal appeal).
- Smoke-Free Policy, Parking Policy, Tenant Insurance Policy, Overnight Guest Policy, Resident
  Handbook, Pre-Authorized Payment Program.
- Maintenance is portal-only: *"Please submit all maintenance requests electronically using the
  Resident Portal"*, with published *"Maintenance and repair service standards"*.

### 2d. Support Services for Seniors and Housing Residents — **THREE social-work programs, none carried**

`https://www.york.ca/health/seniors-services/support-services-seniors-and-housing-residents`
— LOADED-OK. *"To apply for any of these services, please fill out the intake form."*
Contact 1-877-464-9675.

1. **Housing York Inc. Social Work Program** — *"York Region offers social work supports for
   residents living in Housing York Inc. Communities."* Eligibility: *"available to individuals
   and households who live in Housing York Inc. communities and meet the eligibility criteria."*
2. **Client Intervention and Support Services** — *"a social work program that helps seniors live
   independently in their communities."* Services quoted: *"In-home assessment · Information and
   referrals to community programs and services · Supportive counselling · Advocating for client's
   needs and/or rights · Helping clients access appropriate services and resources"*. Areas of
   assistance quoted: *"Elder abuse · Finances · Bereavement · Managing family relationships/
   tensions · Age-related future planning · Other age-related concerns · **Support for family
   members/caregivers**"*. Eligibility: *"seniors 60 years of age or older who live in York Region"*.
3. **Community Housing Family Support Worker Program** — *"helps stabilize households facing
   financial challenges by providing **system navigation, financial education training, income
   benefits education and financial assessments** to individuals and families who live in community
   housing across York Region."* Eligibility: *"households who live in community housing in York
   Region."*

**#2 explicitly names caregiver support and #3 is literally a benefits-navigation service** — both
are directly on Antonio's beam. #2 is 60+ so it sits outside the V1 ≤65 core for the care
receiver, but is squarely relevant to a caregiver-of-a-senior and to the "support for family
members/caregivers" line. #3 has **no age bar** and no OW/ODSP bar — just "lives in community
housing".

---

## 4. COHB — how York refers, and the wait-time reality

York does **not** publish a client-facing COHB page; the mechanics live in Council reports.

**Source A — "Implementing the Canada-Ontario Housing Benefit Program", The Regional Municipality
of York, Committee of the Whole, Community and Health Services, March 12, 2020** (escribe
DocumentId 10841, 11 pp., LOADED-OK).

The division of labour, quoted:

> "The Canada-Ontario Housing Benefit will be delivered by the Ministry of Finance. The Ministry
> will determine eligibility, calculate how much financial support the household is entitled to
> receive based on their income, provide payments directly to households and manage an annual
> renewal process. Service Ontario will operate the program call center for enquiries and for
> households to report changes."

> "**The Region's role is to refer households that meet the minimum eligibility requirements and
> assist with application submissions to the Ministry.** The program permits Service Managers to
> claim up to 5% for administrative costs, and reimbursements for any rent assistance that might be
> provided to households to help them afford first and last months' rent."

Which list you get referred from, quoted:

> "The benefit is not required to be allocated through the subsidized housing wait list, **although
> households applying for the benefit must meet the Region's wait list eligibility criteria**"

> "The Province of Ontario has stated the program is intended to support households that are on, or
> eligible to be on, social housing wait lists and households that meet the definition of housing
> need who are living in community housing units and not currently receiving subsidy."

**Source B — "Housing Solutions 2023 Progress Report", Committee of the Whole, Community and Health
Services, June 13, 2024** (escribe DocumentId 44530, 15 pp., LOADED-OK) gives the referral order
and the wait-time reality:

> "**Staff have offered the benefit to all wait list households in order of priority status and
> application date.** Over time, as applicants with older application dates have refused COHB,
> staff have supported more recent applicants who need more immediate financial assistance to
> stabilize or find housing."

> "**COHB has had a significant impact in helping to house people faster and reducing average wait
> times. Applicants accepting COHB in 2023 waited on average 2.3 years, compared to 9.6 years for
> those who accepted a subsidized unit.**"

**This is the single most useful number in the whole sweep for a caregiver: 2.3 years vs 9.6
years.** It converts an abstract "take the benefit or wait for the unit" choice into a real one.

Other quoted facts from the same report:

> "976 households from the subsidized housing wait list accepted housing offers in 2023, including
> 527 households accepting the Canada-Ontario Housing Benefit. The Region has cumulatively housed
> 2,765 households from the wait list since 2019."

> "York Region has helped more than 1,200 households access COHB as an alternative to waiting for a
> subsidized unit, including people experiencing or at-risk of homelessness."

Wait-list size by year (Figure 2 of the report): **2019: 17,457 · 2020: 15,810 · 2021: 15,679 ·
2022: 14,867 · 2023: 15,716**. Housed in year: 245 / 584 / 329 / 629 / 976.

> "On average, between 2008 and 2023, over 400 applicants were housed annually, including through
> COHB, while the wait list grew by an average of 659 applicants each year."

The funding cliff, quoted: *"While COHB has increased housing options available through the wait
list, this program is currently funded only until March 2029, potentially putting those tenancies
at risk."* The 2024 report's first recommendation is that Council ask the senior governments to
*"Expand the Canada-Ontario Housing Benefit to add new households for the 2024-25 program year and
beyond"* — i.e. **as of mid-2024 York was not able to enrol new COHB households at will.** A
caregiver should be told the benefit is offer-driven and capped, not applied-for.

### COHB benefit calculation, quoted (2020 report — figures are 2019-vintage, mechanics are current)

> "For households receiving employment income and seniors receiving pensions, the benefit
> calculation is based on the difference between 30% of the client's monthly net income and 80% of
> average rent as reported by CMHC for the size of unit for which a household is eligible."

> "Social assistance recipients will have a separate benefit calculation that takes into account
> their Ontario Works or ODSP shelter allowance and actual rent paid. For example, **a single
> person receiving ODSP and paying $1,091 in rent would receive approximately $594 per month. The
> benefit amount is equal to the difference between the actual monthly rent for their units
> ($1,091) and their maximum monthly shelter allowance ($497).**"

The ODSP worked example is directly reusable (with a rate-refresh caveat) and is exactly the shape
of question our users ask.

**The documented risk, quoted — say this out loud to users:**

> "The program guidelines cap the benefit calculation at 80% of CMHC rent; however, actual market
> rents in the Region are significantly higher … Due to the artificially low rent cap, households
> participating in the program may be required to pay a significantly higher portion of their
> income towards rent."

> "The program is time limited; therefore, **households that accept a rent benefit will come off
> the subsidized housing wait list but may reapply to the wait list after accepting the benefit**
> and wait for a permanent RGI subsidy"

Note that last clause **materially qualifies** the Rent Assistance information sheet's flat "you
will be removed from the wait list" (§3c): you come off, but you may re-apply — losing your place,
not your eligibility. Both statements should be carried together or the answer will mislead.

Also quoted, tying COHB back to our two rent-arrears rows:

> "Eligible households may receive assistance with first and last months' rent, if needed, through
> two existing programs offered by the Community and Health Services Department: the Housing
> Stability Program, for people receiving Ontario Works or Ontario Disability Support Program
> (ODSP) benefits, and the Homelessness Prevention Program for people who are not receiving
> financial assistance from ODSP or Ontario Works."

Context quoted: *"York Region had the lowest proportion of rental housing in the Greater Toronto
Area with 14% of households renting"*; *"The Region has the lowest supply of social housing units
relative to its population of all municipalities participating in Municipal Benchmarking Network
Canada reporting … Durham has 29 units per 1,000 residents and York Region has 17."*

---

## 6. Emergency and transitional housing — partner bodies

`https://www.york.ca/support/housing/emergency-and-transitional-housing` — LOADED-OK.

**Front door, quoted:** *"York Region Emergency Housing Central Intake Line at: **1-877-464-9675
ext. 76140**. This phone line is answered 24 hours a day, seven days a week. TTY: Dial 711 with a
TTY device. People who are at risk of homelessness are also encouraged to contact the intake
line."*

Per the brief, LOFT and YSSN Streamlined Access are already settled. **NEW partner bodies York
names that were not on that list:**

Emergency/transitional operators: **360°kids** (The Youth Hub, Richmond Hill; and Richmond Hill
Youth Hub – Home Base drop-in, 13–26); **Salvation Army** (Sutton Youth Services, Georgina;
**Belinda's Place**, Newmarket — women; The Bridge, Georgina — families/couples); **Blue Door**
(Leeder Place, East Gwillimbury — families/couples; Passage House, Porter Place, East Gwillimbury —
men; Kevin's Place, Newmarket — men; and **Mosaic Interfaith Out of the Cold**); **Inn From the
Cold** (Newmarket — adults 16+, and the Newmarket and Georgina drop-ins).

Drop-ins: **Krasman Centre**, 145 Essex Avenue, Richmond Hill, 905-780-0491 / 1-888-780-0724,
krasmancentre.com — open 7 days. **Krasman is a consumer/survivor peer-run mental-health
organisation and is the one on this list most likely to matter to our users.**

VAW shelters named: **Sandgate Women's Shelter** (905-722-4043 / 1-800-661-8294 crisis) and
**Yellow Brick House** (905-727-1944 / 1-800-263-3247 crisis).

Outreach: **York Region Outreach Services** — *"Case Management and service navigation and
referrals · Supports to access social assistance programs, rent assistance, ID supports, and other
services"* — 1-877-464-9675, 17150 Yonge Street, Newmarket. And the **Street Outreach Van (LOFT
Crosslinks)**, **1-866-553-4053** or text **416-274-4972**, 7 days 2 p.m.–9 p.m.
(`https://www.york.ca/support/street-outreach`, LOADED-OK): staff include *"mental health workers ·
harm reduction and outreach workers · peer support workers · housing outreach workers"*.

Seasonal: **Heat Relief Strategy** (June–September, Cool Spaces Map) and **Cold Weather Response
Plan** (*"typically in effect October and April"*, Warm Spaces Map); Mosaic Interfaith Out of the
Cold runs *"5 p.m. until 7 a.m., seven nights a week, October 15 to June 15"* rotating through
Markham/Richmond Hill/Vaughan, plus fixed sites at Rouge Valley Mennonite Church (Markham) and
Victory Baptist Church (East Gwillimbury); eligibility *"People aged 16+ and are experiencing
homelessness"*. Twelve community meal programs are listed with day, time, address and phone.

**HYI's own community-partner list** (from the HYI page) adds further bodies we may not carry:
Bereaved Families Ontario – York Region, Canadian Centre for Housing Rights, **Canadian Hearing
Services**, **Carefirst**, Catholic Community Services York Region, **CHATS**, Children Youth and
Families Situation Tables, **Hong Fook**, LOFT Crosslinks Street Outreach, Play Forever,
**Vulnerable Seniors Network**, Women's Centre of York Region, York Region Alliance of African
Canadian Communities, York Region Paramedic Services, York Region Public Health, York Region
Transit, York Regional Police.

Also from the 2023 Progress Report: **York Region's Community Paramedicine Outreach Response
Team** — *"a partnership of physicians, Community Paramedics and Outreach Workers who deliver
mobile, accessible and low barrier primary care, mental health and addictions services to people at
risk of or experiencing homelessness. As of December 31, 2023 … has helped 891 people since
inception."*

---

## 7. Ontario Renovates / home modification — **`prog_york_home_repair_program` DOES NOT CHECK OUT**

**Answer to "is the York Region Home Repair Program the Ontario Renovates delivery vehicle?" — no,
and I could not find a current York Region home repair program for homeowners at all.**

What Ontario Renovates actually is in York:
`https://www.york.ca/media/77936/download` — PDF LOADED-OK, 10 pages, form **20-2048**,
**"ONTARIO PRIORITIES HOUSING INITIATIVE (OPHI) — ONTARIO RENOVATES (CAPITAL REPAIRS) — Application
Guide for *Housing Providers*"**.

> "The Ontario Priority Housing Initiative (OPHI) is a federally/provincially funded program
> designed to address local housing priorities. **York Region has allocated approximately $3.9
> million from 2020 to 2022 to support Housing Provider capital repair needs** under the OPHI
> Ontario Renovates stream. Ontario Renovates provides financial assistance to renovate and/or
> rehabilitate community housing units."

> "**A maximum of $50,000 per unit is available as a forgivable loan** for repairs and
> rehabilitation to bring a unit to an acceptable standard while improving energy efficiency. The
> loan is not repayable provided a Housing Provider meets a 10-year affordability commitment."

Eligible work includes *"Health and safety repairs (e.g. **accessibility renovations**)"* — so
accessibility work is fundable, **but the applicant is the housing provider, not the resident, and
the deadline has long passed**: *"Housing Providers interested in participating in the program must
submit a completed application form to York Region by 4:30 pm on Friday, February 28, 2020."*
Construction windows: April 2020–March 2021 and April 2021–March 2022. Contact was
housingproviderinfo@york.ca / Housing Strategy and Program Delivery, 17250 Yonge Street, 3rd Floor,
Newmarket.

**So York's Ontario Renovates is a landlord-side capital-repair loan, expired, with no
disability stream and no resident-facing route.** It cannot be what our row describes.

The only homeowner-facing trace anywhere is a **2014 commitment that was never built out on the
public site** — from the 2014 10-Year Housing Plan, in a "what we will do" action table:

> "In 2012, the federal Homeowner Residential Rehabilitation Assistance Program and the home repair
> funding component of the Ontario Disability Support Program ended. The discontinuation of these
> programs leaves low-income residents without resources to make necessary home repairs or
> accessibility modifications. The end of these programs also discourages aging at home … To
> address this gap, the Region will: **Deliver and evaluate a Home Repair and Renovation Pilot
> Program providing grants to low-income households who need assistance with accessibility
> modifications or critical repairs**"

That is a *planned pilot from 2014*, phrased as a future action.

### METHOD for this negative finding

1. Grepped all 3,292 sitemap URLs for `repair|renovat|ophi|loan|accessib|modif` — the only
   housing hits are the three accessible-unit forms; **no home-repair page exists.**
2. Direct URL probes: `york.ca/homerepair` **404**, `york.ca/HomeRepair` **404**,
   `york.ca/ontariorenovates` **404**, `york.ca/support/housing/home-repair-program` **404**,
   `york.ca/support/housing/york-region-home-repair-program` **404**.
3. york.ca's own site search (`/search?search_api_fulltext=home+repair`) returns HTTP 200 but is
   **JS-only** — the server-rendered page contains only *"Enter a search query and click Apply to
   see results"*. **Recorded as JS-only, not as an absence.**
4. Two web searches for a York Region home repair / Ontario Renovates homeowner program returned
   London, Hamilton, Ottawa, Thunder Bay, Brantford, Muskoka, HNHSS and Ontario Aboriginal Housing
   — **every Ontario service manager that runs one except York.**
5. Read the full OPHI Ontario Renovates guide (above) — provider-side only.
6. Grepped the 2024 Housing Solutions Progress Report for `Home Repair` / `Ontario Renovates` —
   **zero hits**; the only "repair" references are to repairing *existing community housing units*.

**Recommended action: flag `prog_york_home_repair_program` for verify-or-remove.** Either it was
sourced from the 2014 plan's *planned* pilot, or from the provider-side OPHI stream, or from
another region's Ontario Renovates. On the evidence above there is no live York Region homeowner
home-repair/accessibility-modification program to send a caregiver to. If the row survives, it must
be restated as *provider-side, expired* — and if it is removed, the honest replacement answer for
a York homeowner needing a ramp or a bathroom is: **not from the Region**, so route to HCCSS/Ontario
Health atHome, the March of Dimes Home and Vehicle Modification Program, and the federal Home
Accessibility Tax Credit / Multigenerational Home Renovation Tax Credit.

---

## Other York items surfaced in passing (leads, not settled)

- **Eviction Prevention Assistance program** — from the 2014 plan: *"Delivering the Eviction
  Prevention Assistance program for market tenants in social housing who are at risk of losing
  their housing. The program provides **up to two years of rent subsidy** to tenants and
  co-operative members to enable them to stabilize their housing situations."* This looks like the
  ancestor of today's in-situ priority + bridging benefit (§3b). Worth one check whether it still
  runs under that name.
- **Special needs housing directory** — 2014 plan: *"Maintaining a detailed special needs housing
  directory to assist applicants in finding housing that best meets their needs."* If this still
  exists it is a directly relevant artefact; I found no live URL for it.
- **Housing Locations directory** — `https://www.york.ca/support/housing/housing-locations`,
  LOADED-OK, **88 buildings**, with a facet filter set that includes an explicit **"Accessible
  Units"** filter under "Other Categories", plus Municipality, Types of Housing (Market Rent /
  Subsidized) and Priority Group (Individual and Family Housing / Seniors). Each of the 88 has its
  own page in the sitemap. The building-count-by-accessible-units data is rendered client-side; the
  authoritative static equivalent is the **Accessible Building Selection form** (§2b, 10 pp.).
- **Portable housing benefits** are named as a distinct wait-list product on the Housing
  Affordability page: *"York Region offers a number of housing programs through the centralized
  subsidized housing wait list, including: Subsidized units at community housing locations · Rent
  supplement units offered through participating private landlords · **Portable housing benefits to
  help applicants pay rent in their market rental unit**"*.
- **Community Housing Supply Grant Pilot Program** — new ongoing Regional funding for non-profits/
  co-ops to build, first funded in the 2023 budget (2024 Progress Report). Supply-side, not a
  benefit; noted for completeness.

---

## Fetch log

| URL | Result |
|---|---|
| `york.ca/sitemap.xml?page=1` / `?page=2` | 200 / 200 — 3,292 URLs |
| `york.ca/support/housing` | 200 LOADED-OK (accordions recovered from raw HTML) |
| `york.ca/support/housing/housing-supports` | 200 LOADED-OK — **the residential_care_subsidy page** |
| `york.ca/support/housing/applying-subsidized-housing` | 200 LOADED-OK (FAQ in DOM) |
| `york.ca/support/housing/subsidized-housing-resources` | 200 LOADED-OK |
| `york.ca/support/housing/rent-and-utility-assistance` | 200 LOADED-OK |
| `york.ca/support/housing/emergency-and-transitional-housing` | 200 LOADED-OK |
| `york.ca/support/housing/housing-york-inc` | 200 LOADED-OK |
| `york.ca/support/housing/housing-york-inc/housing-york-inc-resident-information` | 200 LOADED-OK |
| `york.ca/support/housing/housing-york-inc/market-rent-housing-york` | 200 LOADED-OK |
| `york.ca/support/housing/housing-locations` | 200 LOADED-OK (list is client-side faceted) |
| `york.ca/support/housing/housing-affordability` | 200 LOADED-OK |
| `york.ca/support/financial-assistance/homemakers-services` | 200 LOADED-OK |
| `york.ca/support/street-outreach` | 200 LOADED-OK |
| `york.ca/health/seniors-services/support-services-seniors-and-housing-residents` | 200 LOADED-OK |
| `york.ca/resource/request-modified-accessible-unit` | 302 → `/media/95781` — PDF-extracted, 3 pp. |
| `york.ca/resource/applicant-accessible-building-selection-form` | 302 → `/media/95446` — PDF-extracted, 10 pp. |
| `york.ca/resource/applicant-non-accessible-building-selection-form` | 302 → `/media/95441` — PDF-extracted, 11 pp. |
| `york.ca/resource/situ-priority-application-faq` | 302 → `/media/84776` — PDF-extracted |
| `york.ca/resource/rent-assistance-information-sheet` | 302 → `/media/129856` — PDF-extracted |
| `york.ca/resource/regional-rent-assistance-guide` | 302 → `/media/84696` — 200, 705 KB (not fully read) |
| `york.ca/media/107191/download` (Lodging Bylaw 2014-71) | 200 — PDF-extracted, 21 pp. |
| `york.ca/media/77936/download` (OPHI Ontario Renovates, providers) | 200 — PDF-extracted, 10 pp. |
| `york.ca/media/75996/download` (10-Year Housing Plan 2014) | 200 — PDF-extracted, 32 pp., 8.78 MB |
| escribe DocumentId 10841 (COHB implementation, 2020-03-12) | 200 — PDF-extracted, 11 pp. |
| escribe DocumentId 44530 / 43695 (Housing Solutions 2023 Progress Report, 2024-06-13) | 200 — PDF-extracted, 15 pp. (same doc, two ids) |
| escribe DocumentId 48455 (H&H Committee memo, 2025-12-04) | 200 — PDF-extracted, 9 pp. |
| escribe DocumentId 1630 (Eligibility Rules attachment) | 200 — PDF-extracted, 3 pp. |
| `york.ca/homerepair`, `/HomeRepair`, `/ontariorenovates`, `/support/housing/home-repair-program`, `/support/housing/york-region-home-repair-program` | **404 × 5** |
| `york.ca/search?search_api_fulltext=…` | 200 but **JS-only** — no server-rendered results; not usable as evidence |

No 403s and no Cloudflare challenges encountered; plain `curl` sufficed throughout, as the brief
predicted. No r.jina.ai was used.

