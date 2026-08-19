# York Region — Housing stack (CMSM layer) + `residential_care_subsidy`

FINDER 03 / SUB-AGENT B. Date: 2026-08-19. Working notes, W0 Part 2 York sweep.
STATUS: IN PROGRESS (re-saved incrementally).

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

## 7. Homemakers Services (`prog_york_homemakers_services`) — verified, thin at source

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

*(sections on Housing York Inc. resident info, emergency/transitional housing, home repair /
Ontario Renovates, COHB, and the per-diem rate follow — work in progress)*
