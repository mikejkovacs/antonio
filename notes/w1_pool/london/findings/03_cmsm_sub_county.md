# County of Middlesex — CMSM / sub-county sweep (8 lower-tier municipalities)

Area: Adelaide-Metcalfe · Lucan Biddulph · Middlesex Centre · Newbury · North Middlesex · Southwest Middlesex · Strathroy-Caradoc · Thames Centre.
City of London excluded (separate CMSM-partner body — but see repeated finding below that London delivers several of these programmes FOR Middlesex).

Sweep date: 2026-08-21. Model: Opus. All quotes read from bodies I fetched, not from status codes.

## HEADLINE FINDINGS (read these first)
1. **Ontario Renovates "forgivable" defect: CONFIRMED.** The County page never uses the word — `grep -ci forgiv` on its raw HTML = **0**. The PDF it links uses it 7 times. A Middlesex family reading the County page sees a $25,000 *debt*.
2. **The County page and its own linked 2026 form DISAGREE on the money AND on the asset test.** Page: "a one-time 10-year loan up to $25,000 for home repairs" + separate "$5,000 grant". Form: "A one-time 10-year **forgivable** loan of up to $25,000 for home repairs **and/or accessibility modifications**", of which "the first $5,000 is a one-time non-repayable grant". Page asset test = "Total household assets"; form = "Total household **liquid** assets".
3. **The Middlesex OW/ODSP discretionary-benefit menu is NOT PUBLISHED ANYWHERE.** Verified absence, grain = the itemised benefit list (dental/vision/prosthetics/medical transportation/moving/ADP co-pay/diabetic+surgical supplies). See Q1 for method.
4. **Nothing about Middlesex is currently in Layer 1.** `grep -ic Middlesex data/programs.csv data/local_resources.csv` = **0 / 0**. Same for Strathmere, Strathroy, OneHSN, Community Navigator, TVCC.

---

# Q1 — Ontario Works discretionary / mandatory benefits, County-delivered

## 1a. Discretionary Benefits (umbrella)
- **What it is** · County-run fund for "eligible health-related and emergency needs that are not covered through other programs."
- **Who runs it** · County of Middlesex, Human Services Department — the CMSM (upper tier) for the 8 lower-tier municipalities.
- **Which municipalities** · All eight. Explicitly NOT London.
- **Catchment, in the source's words** · VERBATIM: *"Support may be available to: Ontario Works recipients; Ontario Disability Support Program (ODSP) recipients; and Low-income residents of Middlesex County."* and *"Please note that residents of the City of London are not eligible for Middlesex County Discretionary Benefits."*
- **Disability hook** · ODSP recipients named as a distinct eligible class, alongside a **non-social-assistance low-income stream**. No age condition anywhere on the page.
- **Cost/value** · NOT PUBLISHED. The page carries no amounts and no item list.
- **How to apply** · *"For more information about available benefits, eligibility, or how to apply, please contact the Middlesex County Benefits Team: Phone: 519-434-7321, select extension 2, then extension 4"*
- **Contact** · Phone 519-434-7321 ext 2 then ext 4 · Email **benefits@middlesex.ca** (ROT13-decoded from `data-mail-to="orarsvgf/ng/zvqqyrfrk/qbg/pn"`; the rendered text says only `@email`).
- **URLs** · https://www.middlesex.ca/departments/human-services/discretionary-benefits — LOADED-OK
- **Currency** · No date on page. Its child page cites "Starting February 2023".
- **Confidence** · high that the programme exists and covers ODSP; **high that its item list is unpublished**.
- **Already carried?** · No Middlesex row (grep = 0). "Discretionary Benefits" appears 9× in programs.csv but for other areas.

### ⚠ THE ENUMERATION DOES NOT EXIST IN PUBLIC — verified absence
**Grain:** the itemised discretionary-benefit menu with per-item maxima (dental, vision/eyeglasses, prosthetics & orthotics, **medical transportation**, funerals, moving costs, ADP co-payment, diabetic & surgical supplies).
**Method (five independent routes, all negative):**
1. The discretionary-benefits page + both children — read in full. Only two items named anywhere: burial, and the reusable hygiene reimbursement.
2. `grep -ohE 'href="[^"]*\.(pdf|docx?|xlsx?)[^"]*"'` across every Human Services page fetched → **zero PDF/doc links** on any of them (the only Middlesex PDF found in this whole sweep is the London-authored Ontario Renovates package).
3. The Ontario Works page itself says, verbatim: *"Middlesex Human Services Forms — More information coming soon"*. **The County openly states its forms are not yet online.**
4. `https://www.middlesex.ca/sitemap.xml` (1,568 URLs) contains **no `.pdf` URLs at all** — the Drupal sitemap indexes nodes only, so no policy/budget PDF is reachable by enumeration.
5. Council agendas/minutes route — see the HUNT log; the agenda portal is off-site (eSCRIBE) and did not yield a discretionary-benefits report.
**Source of the absence:** middlesex.ca in full, 2026-08-21.
**What the County DOES tell a caregiver:** the OW page's only benefit sentence is VERBATIM *"There also may be eligibility for other benefits such as dental care, vision care and prescription coverage."* — three items, no amounts, no ODSP scope, no transportation.
**Practical consequence:** for any Middlesex OW/ODSP recipient the honest answer is *phone the Benefits Team on 519-434-7321 (ext 2, ext 4) or email benefits@middlesex.ca and ask what the current maxima are* — not "the County doesn't pay for that."

### ⚠ MEDICAL TRANSPORTATION — the highest-value item, and it is unpublished
No County page names a medical-transportation benefit. This is a **fetch-and-enumerate absence, not a policy absence**: medical transportation is a *mandatory* benefit for ODSP recipients under provincial regulation and a standard OW discretionary item, so its non-appearance is almost certainly a publishing gap. Middlesex is exactly the geography where it matters — see Q1e on County Connect transit. **Flag: phone-to-confirm, do not model as absent.**

## 1b. Burial Assistance (a discretionary benefit, published in full)
- **What it is** · Payment of basic funeral/cremation/burial costs for a deceased County resident whose estate cannot cover them.
- **Who runs it** · County of Middlesex Human Services (Discretionary Benefits), upper tier.
- **Which municipalities** · All eight; the deceased must be *"a resident of the County of Middlesex."*
- **Disability hook** · VERBATIM: *"County of Middlesex residents receiving Ontario Works or Ontario Disability Support Program benefits may be eligible for this financial assistance. Low-income, non-social assistance recipients may be eligible for services."*
- **Ages** · VERBATIM: *"If the deceased is a minor (17 years of age or younger), the application for funeral assistance will be based on the parent or legal guardian's eligibility."* No upper age limit.
- **Cost/value** · Amount NOT published; page says only *"the County will agree to pay the funeral costs up to a prescribed maximum"* and *"The County of Middlesex provides a basic, respectful service according to the County of Middlesex's Fee Schedule. Only items and services provided for in the Fee Schedule will be approved."* **The Fee Schedule itself is not linked or published.**
- **Criteria, VERBATIM** · *"The deceased has no valid life insurance policy or prepaid funeral services."* · *"Funds in the deceased's estate (bank accounts, RRSPs, CPP Death Benefit, or other available asset) are less than the maximum assets allowable for Discretionary Benefits financial assistance."* (the allowable-asset figure is likewise unpublished) · *"There are no other funding sources available…"* with named alternates: motor-vehicle-accident deaths, "The last Post Fund for ex-service members", Victims of Crime, work-related deaths.
- **THE TRAP CLAUSE — high operational value** · VERBATIM: *"Social Services must authorize services before a contract is signed with a funeral home or cemetery. We are unable to reimburse the cost of a funeral, cremation, and/or burial after a contract is signed, as we are not in a position to interfere with a legally binding contract."* (repeated 3× on the page). Also: *"applications from funeral homes or third parties are not accepted"* — **only the Next of Kin / designate / executor may apply.**
- **Service standard** · VERBATIM: *"All calls are returned within one business day."*
- **Recovery** · VERBATIM: *"The County of Middlesex will complete recoveries for the cost of funeral, burial and cremation services from the estate of the deceased, including any income or assets eligible for recovery, such as cash in bank accounts and CPP Death Benefits."*
- **Death certificates** · County holds the originals during recovery and issues certified copies on request; originals returned when the file closes.
- **How to apply** · Phone 519-434-7321 or email **benefits@middlesex.ca**. Document list published in full (deceased's photo ID, SIN, health card, birth certificate, immigration documents; applicant's photo ID; proof of Middlesex address; 60 days banking on all accounts; most recent CRA Notice of Assessment for deceased and spouse; 2 recent pay stubs; asset verification incl. vehicle ownership, life insurance, pre-paid funeral, will). VERBATIM reassurance: *"Please continue with the application even if you do not have access to all of the above information."*
- **URLs** · https://www.middlesex.ca/departments/human-services/discretionary-benefits/burial-assistance — LOADED-OK
- **Confidence** · high. **Already carried?** No Middlesex row.

## 1c. Reusable Hygiene Product Initiative
- **What it is** · Reimbursement for reusable menstrual products.
- **Who runs it** · County of Middlesex Human Services, upper tier. All eight municipalities.
- **Eligibility, VERBATIM** · *"Starting February 2023, for Ontario Works and ODSP clients, we are offering a benefit of a reimbursement of up to $50 per eligible person in your household (you, a spouse, and any dependents who experience a period/menstruation) if you purchase a reusable period product, such as washable pads, panty-liners, or menstrual cups."*
- **Disability hook** · ODSP clients explicitly in scope. No age condition.
- **Value** · **up to $50 per eligible household member**. Re-apply lockout, VERBATIM: *"If your application is successful, you will not be able to apply again for 12 months."* Receipt required: *"Please keep your receipt, the County will ask you for a copy."*
- **How to apply** · Online form https://www.middlesex.ca/form/application-for-the-reusable-hyg (LOADED-OK, linked from the page).
- **URL** · .../discretionary-benefits/reusable-hygiene-product-initiative — LOADED-OK
- **Currency** · "Starting February 2023" — still live on the page 2026-08-21.
- **Confidence** · high. **Already carried?** No.

## 1d. Ontario Works (County-delivered) — the routing facts that matter
- **Delivery body** · County of Middlesex. VERBATIM: *"To qualify for financial assistance from Middlesex County, you must be a resident of Middlesex County."*
- **Benefit sentence, VERBATIM** · *"There also may be eligibility for other benefits such as dental care, vision care and prescription coverage."*
- **Application route** · Two-step: telephone pre-screen then in-person. VERBATIM: *"Apply for Ontario Works online anytime, anywhere on your device. Visit Ontario.ca/socialassistance to get started."* and *"Once the pre-screening has been completed you will be booked for an in-person interview at one of our offices in **Strathroy, London, Parkhill or Glencoe**"*. Provincial intake line **1-888-999-1142** (Mon–Fri 8:30am–5:00pm).
- **⚠ RURAL-ACCESS DETAIL WORTH CARRYING — the drop-box network.** The County publishes **8 physical drop-off points** for Human Services documents, which for a non-driving rural client is the difference between applying and not:
  - Mailboxes: Strathroy — Administration Building (behind Strathroy Library), 34-B Frank Street, Strathroy N7H 2R4 · Glencoe — Glencoe Library, 123 McKeller Street, Glencoe N0L 1M0 · London — Middlesex Administration Building, 399 Ridout Street, London N6A 2P1.
  - Library locations: Strathroy (34-B Frank St) · Parkhill (229 Main Street, Parkhill N0M 2K0) · Glencoe (123 McKeller St) · **Dorchester (2123 Dorchester Road, Dorchester N0L 1G2)** · **Lucan (270 Main Street, Lucan N0M 2J0)**.
  - Municipal mapping: Strathroy→Strathroy-Caradoc · Glencoe→Southwest Middlesex · Parkhill→North Middlesex · Dorchester→Thames Centre · Lucan→Lucan Biddulph. **Adelaide-Metcalfe, Middlesex Centre and Newbury have no local drop point.**
- **Internal review** · VERBATIM: *"If you are not eligible, you will receive a letter explaining why and given the option to request an internal review of that decision."*
- **URL** · https://www.middlesex.ca/socialservices/ontarioworks — LOADED-OK
- **Confidence** · high. **Already carried?** No Middlesex row.

## 1e. LEAP (Learning, Earning and Parenting)
- Linked from the OW page as `/leap-learning-earning-and-parenting` — this URL is real (present in the sitemap) but is **NOT** in the Human Services sidebar tree. Content captured below in the second write-up pass.

## 1f. Employment Supports
- **Who runs it** · County of Middlesex Human Services. All eight municipalities.
- **What it covers, VERBATIM** · *"Employment Services assists clients with the following supports in order to secure and retain employment: Job Search Support Services; Basic Education; Employment Placement; Job Specific Skills Training; Support to Self Employment"*
- **Money clause, VERBATIM** · *"Funds may be provided to assist with employment-related participation expenses."* — an unquantified discretionary employment-expense benefit. Amount not published.
- **Contact** · 519-434-7321, email **socialservices@middlesex.ca** (ROT13-decoded; rendered text shows `@email`).
- **URL** · https://www.middlesex.ca/departments/human-services/employment-supports — LOADED-OK
- **Confidence** · medium (no eligibility clause published; no disability hook stated).

---

# Q2 — Housing, County side

## 2a. ⚠ ONTARIO RENOVATES — THE DEFECT IS CONFIRMED
**Which body a Middlesex family actually deals with: the CITY OF LONDON, not the County.** Proof sentence, VERBATIM from the County page: *"Administered by the City of London Municipal Housing, the program extends support to homeowners in the City of London and Middlesex County"*. And again: *"This program is administered by the City of London, Municipal Housing, and provides limited funding to homeowner(s)."* The 2026 form repeats it: *"The City of London reviews applications within thirty (30) business days…"* Every contact on both page and form is a London one.

### The money sentence — VERBATIM, character-for-character, from the COUNTY page
> Financial assistance available: a one-time 10-year loan up to $25,000 for home repairs
> a one-time grant up to $5,000 for home accessibility modifications

(rendered as two bullets under the heading "Program Information for Homeowner Applications".)

### Does "forgivable" appear anywhere on the County page? **NO.**
`grep -ci 'forgiv' departments_human-services_housing-and-homelessness_ontario-renovates-program.html` → **0**. Zero occurrences in the entire raw HTML, including nav, meta and scripts.

### The same County page's own linked form says the opposite
`grep -ci forgiv orp2026.txt` → **7**. VERBATIM from **2026 Ontario Renovates Program Homeowner Package** (Revised April 2026):
> • A one-time 10-year forgivable loan of up to $25,000 for home repairs and/or accessibility modifications.
> • If approved for accessibility modifications, the first $5,000 is a one-time non-repayable grant, provided the homeowner occupies the dwelling for at least six (6) months after receiving payment.
> • If the loan is approved, it will be forgiven on a prorated basis over a ten (10) year period, provided the homeowner complies with all terms of the loan agreement, including maintaining the property as their sole and principal residence.

And in the Terms: *"By signing the Loan Agreement, the homeowner agrees to a ten (10) year forgiveness period starting from the date of the final loan advance, with the loan forgiven at a rate of ten percent (10%) per year."*

**Two distinct defects, not one:**
- (i) the word "forgivable" is dropped → reads as a $25,000 debt;
- (ii) the County page **splits the envelope** ("$25,000 loan for repairs" + "$5,000 grant for accessibility"), while the form describes **one $25,000 forgivable loan covering repairs and/or accessibility**, whose *first $5,000* is the non-repayable grant. On the County's reading a family might think accessibility work is capped at $5,000; on the form's reading accessibility work can draw the full $25,000.
**Model the FORM. Cite the form.**

### Asset test — the page and the form differ
- County page, VERBATIM: *"Total household assets at or below $30,000 (including TFSAs, GICs, bonds, mutual funds, savings accounts)."*  ← says **assets**
- Form, VERBATIM: *"Total household liquid assets at or below $30,000 (including TFSA's, GIC's, bonds, mutual funds, savings accounts) for household members 18 or older."*  ← says **liquid assets**
- Form's Terms clause 10, VERBATIM: *"Total household assets (excluding RRSP's, RDSP's, RRIF's, and RESP's, vehicles, and furniture) cannot exceed $30,000."*
- Form's worksheet instruction, VERBATIM: *"Exclude RRSP's, RDSP's, RRIF's, RESP's, vehicles, and furniture from this list."*
**Disability-critical: an RDSP is EXPLICITLY EXCLUDED from the asset test.** That is a big deal and it is only findable in the PDF.

### Full eligibility, VERBATIM (form, the authoritative version)
> • Seniors aged 60 or older and/or individuals with disabilities.
> • Annual gross household income at or below $95,000 (based on the previous year's Notice of Assessment, Line 15000) for household members 18 or older.
> • Total household liquid assets at or below $30,000 …
> • The property must be the sole and principal residence and located within London or Middlesex County.
> • Property Tax Value at or below $320,000 (not fair market/resale value).
> • Mortgage payments and property taxes must be up to date.
> • The home must have Insurance coverage for its full value.

**Ages** · "60 or older **and/or** individuals with disabilities" — the disability route has **no age floor**. Read the clause, not the "seniors" label.
**Disability proof** · VERBATIM: *"All requested accessibility modifications must be directly related to a household member's physical disability. Additional medical documentation may be required to support your request."* Note **"physical disability"** — a narrowing that does not appear on the County page.

### ⚠ THE MINISTRY EXCLUSION — exact sentence and exact scope
Heading, VERBATIM: **"Projects Ineligible for Ontario Renovates Program Funding"**. Bullet, VERBATIM:
> • Projects receiving funding from the Ministry of Health, Ministry of Community and Social Services, or other capital support programs.

**It bites on the PROJECT, via its FUNDING SOURCE — not on the applicant.** The heading is "Projects Ineligible", the subject of the sentence is "Projects", and the test is whether *that project* is receiving ministry capital funding. The applicant's own status is nowhere in it.
**Collision with HVMP (Home and Vehicle Modification Program):** HVMP is funded by MCCSS (the ministry named here under its former title, "Ministry of Community and Social Services"). So:
- **Same project, both funders → blocked.** A ramp part-funded by HVMP cannot also draw ORP.
- **Different projects, same applicant → NOT blocked by this clause.** An HVMP vehicle modification, or an HVMP-funded bathroom done in an earlier year, does not on this wording disqualify a *separate* ORP roof or furnace project.
- Caveat: a **different** bullet does bite on the applicant — VERBATIM *"Applicants who had previously received Ontario Renovates Program funding."* and *"Households that received prior funding from the Affordable Housing Program or Off-Reserve Aboriginal Housing (Trust) Program."* Those are once-only / cross-programme applicant bars. HVMP is not among them.
**The exclusion appears ONLY in the form. The County page carries NO exclusion list at all** — another page-vs-form gap.

### Full ineligible-projects list, VERBATIM (form only)
> • Work started or completed before program approval.
> • Construction without necessary municipal building permits.
> • Cosmetic renovations and repairs (i.e., driveway paving, painting, and flooring).
> • Landscaping, maintenance, or solar panels installation.
> • Central air conditioning.
> • Accessibility modifications to commercial or non-residential properties.
> • Supportive care, nursing care or therapeutic equipment.
> • Projects receiving funding from the Ministry of Health, Ministry of Community and Social Services, or other capital support programs.
> • Community or Social Housing as defined under the Housing Services Act 2011.
> • Applicants who had previously received Ontario Renovates Program funding.
> • Households that received prior funding from the Affordable Housing Program or Off-Reserve Aboriginal Housing (Trust) Program.

Plus, from the accessibility section, VERBATIM: *"Please note that therapeutic care, supportive care, and portable assistive equipment are not eligible."* — i.e. **ADP-type portable equipment is out; fixed modifications are in.**

### Eligible work, as published (page and form agree)
Repairs: heating system · chimneys · doors and windows · foundations · roofs · walls · floors · vents/louvers · electrical systems · plumbing · septic system.
Accessibility: ramps · fire alarms · chair and bath lifts · handrails · grab bars · raised toilets · levered handles · accessible shower stalls · height adjustment to countertops. **The County page additionally lists "personal emergency response system"; the form does NOT.** (Another page/form divergence — treat as page-only.)

### Process and deadlines, VERBATIM (form)
> The City of London reviews applications within thirty (30) business days…
> Repairs must start within 60 days of the date of the Letter, and modifications must start within 30 days.
> All repairs and accessibility modifications must be completed by the end of the calendar year.
> Payments are issued within 15 business days after receiving required documents. Payments go directly to homeowners, not contractors. Any costs exceeding the approved funding are the homeowner's responsibility.
Three contractor estimates required (form checklist adds *"with HST numbers"*).
Tax interaction, VERBATIM: *"I/We hereby acknowledge that if my/our funding application is accepted, I/we cannot claim the repairs for any Provincial tax rebate programs."*
Rationing, VERBATIM (County page): *"Applications are processed on a first-come, first-served basis until funds are depleted."* and *"Limited funding - Apply Early!"*

### Contacts and currency
- Email **housingprograms@london.ca** (ROT13-decoded from the County page; the page's visible text is `@email`). The page also carries **housing@london.ca** in its HTML.
- Phone **519-661-2489 x 7831** (page and form). Form's privacy notice gives **Ext. 7381** for the Manager of Municipal Housing and Industrial Development — note the transposed digits between the two extensions; both appear in the same PDF.
- Currency: County page banner *"Now accepting applications for 2026!"*; form footer *"Revised April 2026"* on every page. **Strong, dated currency evidence.**
- Help-to-apply, VERBATIM (form): *"If you are having difficulty completing this application, please contact us for a referral to an agency that can assist you."*
- **URLs** · County page https://www.middlesex.ca/departments/human-services/housing-and-homelessness/ontario-renovates-program — LOADED-OK · Form https://www.middlesex.ca/sites/default/files/2026-06/Homeowners%20Package_2026.pdf — LOADED-OK (10 pages, 337 KB, extracted with pypdf)
- **Confidence** · high on every quoted item.
- **Already carried?** "Ontario Renovates" = 5 hits in programs.csv, 1 in local_resources.csv — but **0 hits for Middlesex**, so the London/Middlesex instance is not carried.

## 2b. Homelessness Prevention Program (HPP)
- **What it is** · Provincially funded, **County-administered** help with arrears/eviction and hydro bills.
- **Who runs it, VERBATIM** · *"This program is sponsored by the Government of Ontario and administered by the County of Middlesex"* — **this one really is the County.** All eight municipalities.
- **Disability hook, VERBATIM** · *"HPP may be available to OW and ODSP recipients as well as low-income residents of Middlesex County"*
- **Trigger, VERBATIM** · *"Problems with hydro bills? Do you have an eviction notice? You may be eligible for some help through the Homelessness Prevention Program (HPP)"*
- **Value / deadlines** · NOT PUBLISHED. No amounts, no caps, no arrears limits, no application window.
- **How to apply, VERBATIM** · *"To see if you qualify for help through HPP, contact Middlesex County Human Services, at 519-930-1012 or email [outreach@middlesex.ca]"* and *"If you are already on OW or ODSP, please contact your caseworker."* — **two different doors depending on whether you already have a caseworker.**
- **Contact** · 519-930-1012 · **outreach@middlesex.ca** (ROT13-decoded).
- **URL** · .../housing-and-homelessness/homelessness-prevention-program-hpp — LOADED-OK
- **Confidence** · high on eligibility/routing, none on amount (unpublished).
- **Already carried?** "Homelessness Prevention" = 4 hits in programs.csv, none Middlesex.

## 2c. Urgent and Immediate Assistance (a routing page, not a benefit)
- **Who runs it** · County of Middlesex Human Services. All eight municipalities.
- **Urgent housing door, VERBATIM** · *"If you are in need of urgent housing, please contact Email: [communitynavigator@middlesex.ca] Phone number: 519-930-1012"*
- **Non-urgent door, VERBATIM** · *"Please connect with the Community Navigator (the first step in finding which service(s) could best fit those in need and can help every step of the way.) … Email: [communitynavigator@middlesex.ca] Phone number: 519-434-7321 ext 4030"*
  ⚠ **The SAME service is given TWO different phone numbers on the same page** — 519-930-1012 for urgent housing, 519-434-7321 ext 4030 for non-urgent supports.
- **Referral partners named on the page (all with contacts):**
  - **Reach Out** (mental health / addictions, 24/7) — 519-433-2023 or 1-866-933-2023, call/text/web chat, https://reachout247.ca/get-info/
  - **Strathroy Middlesex General Hospital** — 24/7 emergency, 519-245-1550, 395 Carrie Street, Strathroy N7G 3J4. **The only hospital emergency department inside the eight municipalities.**
  - CMHA Thames Valley Addiction and Mental Health Services — Crisis Centre, 648 Huron Street, London
  - **Youth Opportunities Unlimited** — 519-432-1112, **info@you.ca** (ROT13-decoded). Page renders the name as "Youth Opportunities Limited"; the email domain `you.ca` shows the org is Youth Opportunities **Unlimited**.
  - 211 Ontario — https://211ontario.ca/contact/
  - LHSC / St. Joseph's / virtual urgent care (all London)
- **Defect on the page, worth noting** · one link's text is literally *"please view our community supports page : link website page"* — an unfinished placeholder.
- **URL** · .../housing-and-homelessness/urgent-and-immediate-assistance — LOADED-OK
- **Confidence** · high.

## 2d. Housing Access Centre (HAC) — social housing waitlist
- **Which body an eight-municipality family actually deals with: the CITY OF LONDON.** Proof sentence, VERBATIM: *"The County of Middlesex works in partnership with the City of London to provide alternative housing options. To apply, visit the City of London's Homeless Prevention and Housing webpage and complete an application. Refer to the Community Housing Application Checklist to ensure you have included the necessary information. A City of London staff member will help by reviewing your application and explaining the different housing options available. Once you have selected where you would like to live the Housing Access Centre will put your name on the appropriate housing provider's waiting lists."*
- **What it covers, VERBATIM** · *"Social Housing Providers are located throughout London & Middlesex. Each program offers different housing alternatives: Non profit housing program; Co-operative housing; Rent supplement; Public housing"*
- **County fallback, VERBATIM** · *"If you need further assistance, please contact our Community Navigator at 519-930-1012 or email at [communitynavigator@middlesex.ca]"*
- **Disability hook** · NONE published on the County page (no SPP/special-priority mention, no modified-unit mention). Gap.
- **URL** · .../housing-and-homelessness/housing-access-centre — LOADED-OK
- **Confidence** · high on routing, low on detail.
- **Already carried?** "Housing Access Centre" = 1 hit in programs.csv, not Middlesex.

## 2e. Homeownership Down Payment Assistance Program
- **Which body: the CITY OF LONDON.** VERBATIM: *"Administered by the City of London Municipal Housing, the program will assist moderate-income rental households in purchasing affordable homes in London or Middlesex County by providing eligible home buyers an interest-free forgivable loan over 20 years, covering up to 5% of the home's purchase price, to a maximum of $25,000."*
  ⚠ Note the contrast with 2a: **this** County page DOES say "forgivable". So the Ontario Renovates omission is a page-specific defect, not a house style.
- **Eligibility, VERBATIM (selected)** · *"Applicant must be at least 18 years old"* · *"Total household liquid assets cannot exceed $100,000"* · *"Maximum house price is $500,000"* · *"Maximum income limits are $95,000 for a single person and $115,000 for a family"* · *"Applicant must be a renter in London or Middlesex County"* · *"All homes must have a home inspection"*
- **Disability hook** · **NONE.** No disability or accessibility provision published. Include only as routing knowledge, not as a disability row.
- **Loan terms, VERBATIM** · *"If the applicant decides to sell the home or if in default, the principal and 5% capital gains (if applicable) must be repaid."* · *"On the 20th anniversary, the loan is automatically forgiven if no event of default has taken place."*
- **Apply** · Email **housingprograms@london.ca**; or drop off at City of London City Hall, 300 Dufferin Avenue, Path2Approval counter, 2nd floor, Mon–Fri 8:30–16:30 (VERBATIM caveat: *"Path2Approval counter staff at City Hall are only accepting completed application packages and are unable to assist with program inquiries"*); or mail City of London, PO Box 5035, London ON N6A 4L9, Attn: Homeownership Down Payment Assistance Program. Phone 519-661-2489 x 7831.
- **Funding** · VERBATIM: *"Program is a partnership between the Government of Canada, the Province of Ontario and the City of London through the Ontario Priorities Housing Initiative."*
- **URL** · .../housing-and-homelessness/home-ownership-assistance-program — LOADED-OK
- **Confidence** · high.

## 2f. Canada-Ontario Housing Benefit (COHB)
- **Not mentioned on any County of Middlesex page fetched in this sweep.** Verified absence at the grain of "the County publishes a COHB route" — method: full read of all six housing pages plus both housing landing pages, plus a `grep -il 'COHB\|Canada-Ontario Housing' ` across every Middlesex HTML file captured. Source: middlesex.ca, 2026-08-21. Since COHB is applied for through the service manager, the real route for a Middlesex family is almost certainly the City of London Housing Access Centre (per 2d) — **but the County does not say so.**

