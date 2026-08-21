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


---

# Q3 — Children's Services, County side

## 3a. Childcare Fee Subsidy Program
- **Who runs it** · County of Middlesex, Children's Services (CMSM). All eight municipalities.
- **What it does, VERBATIM** · *"The County of Middlesex offers a Fee Subsidy Program that is intended to help eligible families with the cost of their childcare expenses. The program helps families by paying a portion of the childcare cost directly to the childcare centre."*
- **Eligibility, VERBATIM** · *"You may be eligible for childcare fee subsidy if: - You have children aged 0-12 years - You are a resident of Middlesex County - You are working or attending school - You have a referral from a professional who is recommending childcare"*
  ⚠ **Read the fourth bullet, not the third.** *"You have a referral from a professional who is recommending childcare"* is an **alternative route that does not require the parent to be working or in school** — that is the door a disabled parent, or a parent of a disabled child under therapeutic recommendation, comes through. It is the only disability-adjacent hook published, and it is easy to miss because the list reads as conjunctive.
- **Ages** · 0–12 years.
- **Income test** · NOT published as a number. It is implemented in a calculator (below). The provincial income test (net income under $20,000 → full subsidy; then a graduated scale) is not restated on the page.
- **Cost/value** · Paid directly to the centre; parent pays a daily fee determined at an in-person meeting.
- **Childcare Subsidy Calculator** · https://www.middlesex.ca/childcare-subsidy-calculator — LOADED-OK. Live, JS-driven. Inputs: number of children by band (0–18 months infants · 18 months–2.5 years toddlers · 2.5–6 years preschoolers · 6+ school-age) and **"Enter line 236 from the income tax Notice of Assessment/Notice of Reassessment for each applicant"** (first and second applicant) OR family income from the Canada Child Tax Benefit statement.
  ⚠ **Two defects in the calculator, both quotable.** (i) It asks for **"236 Net Income"** — line 236 was renamed **line 23600** in the 2019 tax year, so the field is seven years stale and will confuse anyone holding a current NOA. (ii) Its own disclaimers, VERBATIM: *"*These calculation are based on before and afterschool cost and not full day*"* and *"*This is just an estimate, actual fees will be decided at an in person meeting*"* — so the calculator does **not** estimate full-day care, which is what a family of a young disabled child usually needs.
- **How to apply** · Online application at **https://cso.middlesex.ca/childrensservices/en-ca/services** (LOADED-OK) — a separate CSO portal, not middlesex.ca. Documents go to Middlesex Children's Services; *"Once reviewed and if eligible, families will be contacted by telephone for an appointment."*
- **Contact** · 519-434-7321 ext. 2289 · **childcare@middlesex.ca** (ROT13-decoded).
- **URLs** · .../childrens-services/childcare-fee-subsidy-program — LOADED-OK. ⚠ The Children's Services index page links this program at a **stale URL** `https://middlesex.ca/departments/social-services/child-care/childcare-fee-subsidy-program`.
- **Confidence** · high. **Already carried?** No Middlesex row.

## 3b. OneHSN — the shared London-and-Middlesex waitlist
- **What it is** · The single mandatory waitlist platform for every licensed child care space in Middlesex.
- **The compulsion sentence, VERBATIM** · *"All applications for licensed child care must take place within OneHSN (link). If you contact a program directly to be placed on their waitlist, you will be redirected to OneHSN."* and *"All licensed child care sites in the County of Middlesex have an active account with OneHSN."*
- **What you can see on it, VERBATIM** · *"you will find up-to-date information about the details of each program, availability of the programs including days of the week and hours, and whether programs are enrolled in the Canada Wide Early Learning and Child Care Agreement (CWELCC) and accept Fee Subsidy."*
- **The separation that trips families, VERBATIM** · *"Please note: Fee Subsidy applications do not take place through OneHSN. To apply for Fee Subsidy, visit (link coming soon)."*
  ⚠ **"(link coming soon)" is live on the page today** — an unfinished placeholder where the fee-subsidy link should be. Two doors, one of them unmarked.
- **URL** · https://london.onehsn.com/ux_2_0 — the platform is **shared with London** (note the `london.` subdomain). County page .../middlesex-and-london-child-care-waitlist-onehsn — LOADED-OK.
- **Support** · Support@OneHSN.com (ROT13-decoded from the County page).
- **Confidence** · high. **Already carried?** OneHSN = 0 hits in both CSVs.

## 3c. ⚠ SPECIAL NEEDS RESOURCING — CORROBORATED, and a clean publishing failure
**Answer: SNR for the eight Middlesex municipalities is delivered by ALL KIDS BELONG (AKB), a programme of MERRYMOUNT — the same single agency that serves the City of London. One agency, not four.**

**But you cannot learn this from any County web page.** I ran the accordion/HTML trap check on all eight Children's Services pages plus both MCSN pages plus `/departments/social-services/middlesex-childrens-services-network/background`, grepping the RAW HTML (not rendered text) for `Merrymount`, `All Kids Belong`, `AKB`, `resourcing`, `resource teacher`, `Childreach`, `TVCC`, `Thames Valley Children`, `special needs`, `inclusion`, `accordion`, `<details`:
- **Zero hits** for Merrymount / All Kids Belong / AKB / special needs / resourcing / resource teacher / TVCC on **every** page, in text AND in HTML.
- The only structural hits were `<details` ×10 on the Child Care Service Plan page and `<details` ×2 plus the word "inclusion" ×1 on the MCSN page — and opening those accordions yields no agency name.
- The **Child Care Services Brochure (January 2026)**, the County's own printed handout, likewise contains **no** mention of special needs, resourcing, inclusion, subsidy or AKB. (Its text is `/uniXXXX`-escaped — a broken ToUnicode map — and had to be decoded before it could be searched at all. A plain text scrape of that PDF silently returns garbage.)
- **So: no agency name found in HTML that is not in rendered text — because there is no agency name in either.** That is a different failure mode from the measured trap, and worth recording as such.

**Where it IS documented — the County's own planning PDF.** `London-Middlesex CCEY Service System Plan 2024-2028` (87 pp), reachable only through the opaque media endpoint https://www.middlesex.ca/media/1589/download (also linked as `/departments/human-services/childrens-services/child-care-service-plan`). VERBATIM:
> Special Needs Resourcing
> • All Kids Belong (AKB) is a program under the organization Merrymount that promotes the inclusion of all children with special needs into licensed child care settings
> • In 2023 the child care centres in Middlesex County utilized AKB for just over 6,000 hours, with an average of 190 hours per site
> • AKB reports high caseloads and need for more support hours
> • Some caregivers with children with special needs report not feeling fully included in their care arrangement

And in the data tables, VERBATIM: *"Special Needs Resourcing (AKB) refers to the average monthly number of children supported by funding offered by All Kids Belong (AKB)."* and, under the heading **"City of London - Inclusion"**, *"Number of Children Served through Special Needs Resourcing (All Kids Belong) London and Middlesex is increasing."* — the phrase **"London and Middlesex"** in one measure is the proof that one agency covers both.

**What the plan says families experience, VERBATIM (Middlesex-specific):**
> • Families reported a lack of programs for children with special needs and challenging behaviours
> • There is a limited number of sites with the capacity to support families with special needs
> • Immigrant, low-income, and special needs families encounter more barriers to accessing the system
> • Families with children who have special needs struggle with insufficient funding
And a school-board focus-group quote, VERBATIM: *"Have seen a 30% increase in enrollment compounded with post COVID issues leading to more children needing support with special needs and complex needs (independence skills – toileting, putting on a jacket, basic skills) – seeing 3x the number of children requiring additional adult support around personal care and safety"*

**Confidence** · high that AKB/Merrymount is the SNR deliverer for the eight (County's own document, dated 2024-2028 cycle, 2023 utilisation data). **high** that the County publishes no SNR route on any web page — that is a verified absence with grain (an agency name or referral route for SNR), method (raw-HTML grep of 9 pages + the printed brochure), and source (middlesex.ca, 2026-08-21).
**Already carried?** TVCC / Thames Valley Children = 0 hits in both CSVs; Merrymount not searched by the parent's list but no Middlesex row exists at all.

⚠ **TVCC Strathroy — I could not close it.** No County page I fetched (Children's Services ×8, MCSN ×2, the Community Supports directory, the Long-Term Care tree, Urgent & Immediate Assistance) names TVCC, Thames Valley Children's Centre, or 114 Albert St. The Community Supports directory — which is the County's own service inventory and *does* list agencies by address and catchment — **omits TVCC entirely**. That is a meaningful negative: the County's own directory does not route families to the children's treatment centre that has a site in its largest town. **Still open.**

## 3d. Middlesex Children's Services Network (MCSN)
- **What it is** · A planning table, **not a service**. VERBATIM: *"The Middlesex Children's Services Network was established to create a coordinated forum for children's services across Middlesex County. Its purpose is to bring service providers together to work collaboratively and in an integrated way to better support children and families."*
- **Membership, VERBATIM** · *"The Network will consist of any organization, agency or individual with a mandate and/or interest in the provision of service and/or the well-being of children and their families residing in Middlesex County."* — open to individuals, **including parents** (the sector list names *"Community at large (example: Parent)"*).
- **Sectors invited** · Youth · Public Library · Public Health · Municipal Social Services · Funding Organizations · Child Care · Early Years · First Nations · Primary Care · Mental Health · Research and Evaluation · School Boards (Public, Catholic) · Newcomer/Immigrant · LGBTQ+ · Community at large · *"Any other disproportionately impacted groups"*. **Disability / children's treatment is NOT among the sectors listed** — a notable structural gap in a children's services planning table.
- **Meets** · *"a minimum of four times a year, alternating with the Executive Committee, Bi-monthly meetings."* Members serve *"without personal remuneration."*
- **Contacts** · **Joe Winser**, Director of Human Services (the contacts page says *Acting* Director), 519-434-7321 ext. 2260, **jwinser@middlesex.ca** · **Nadine Devin**, Early Years Project Manager, 519-245-8237 ext. 4023, **ndevin@middlesex.ca** (both ROT13-decoded).
- **Currency** · Terms of Reference footer: **"Updated March 2026"** — good, dated.
- **URLs** · .../middlesex-childrens-services-network — LOADED-OK · .../mcsn-contacts — LOADED-OK · /departments/social-services/middlesex-childrens-services-network/background — LOADED-OK (thin).
- **Confidence** · high. Routing knowledge, not a benefit row.

## 3e. Licensed child care supply for the eight (from the Jan 2026 brochure)
Useful for a caregiver because it maps operators to towns. Source: **Child Care Services Brochure, January 2026**, https://www.middlesex.ca/sites/default/files/2026-01/Child%20Care%20Brochure%20-%20January%202026_0.pdf — LOADED-OK (2 pp; text required `/uniXXXX` decoding).
- **Before/after-school operators by school** · Whitehills Childcare 519-471-1640 (Centennial Central-Arva · East Williams-Ailsa Craig · Oxbow-Ilderton · Parkview-Komoka) · London Children's Connection 519-471-4300 (Caradoc-Mt. Brydges · St. David's-Dorchester · Delaware Central-Delaware) · Kilworth Childcare/School Age 519-473-9495, 1-100 Enterprise Drive Komoka, kilworthcc.ed@gmail.com · London Bridge Child Care Services 548-866-0220 (River Heights-Dorchester) · **YMCA of Southwestern Ontario 519-907-5500** (Caradoc North-Strathroy · Ekcoe Central-Glencoe · J.S. Buchanan-Strathroy · Mary Wright-Strathroy · North Meadows-Strathroy · Our Lady Immaculate-Strathroy · Our Lady of Lourdes-Delaware · Parkhill-West Williams · St. Patrick-Lucan · St. Vincent de Paul · Valleyview-Coldstream · West Nissouri-Thorndale · Wilberforce-Lucan).
- **Licensed centres** · Kids Ko Childcare 519-472-0002, 22568 Komoka Rd, Komoka (3 mo–6 yr) · Little Lambs Daycare 519-245-0459, 421 Albert St, Strathroy (3 mo–6 yr) · EYES Childcare 519-666-5437, 13339 Ilderton Rd, Ilderton (18 mo–6 yr) · ELM Children's Centre 519-287-2835, 301 Main St, Glencoe (3 mo–6 yr) · Arva's Little Schoolhouse 519-666-0590, 22405 Richmond St N, Arva (16 mo–6 yr) · Angels Childcare Thorndale 226-777-7088 · Angels Childcare Komoka 226-777-7060 · Angels Childcare Arva 226-777-7040 · YMCA-St. Vincent de Paul 519-245-4028, 286 McKellar St, Strathroy (16 mo–6 yr) · YMCA-Lucan 519-907-0042, 265 Main St, Lucan (0–6 yr).
- **Money sentence, VERBATIM** · *"Financial assistance may be available by contacting Middlesex County Children's Services: 519-434-7321 ext. 2289 childcare@middlesex.ca"*
- ⚠ **Newbury has no listed licensed child care of any kind.** Neither does Adelaide-Metcalfe.

---

# Q4 — Residential care / domiciliary-hostel class: VERIFIED ABSENCE at the County, with the delivery body identified

**Answer: the County of Middlesex does NOT run a per-diem residential-care subsidy. The CITY OF LONDON is the Service Manager for the whole area, and that class of programme sits with the Service Manager.**

## The proof sentence
From **"Homeless Prevention and Housing Plan Middlesex County 2019-2024"**, a report to Middlesex County's Committee of the Whole dated **November 26, 2019**, submitted by Cindy Howard, General Manager Finance and Community Services (44 pp) — VERBATIM:
> The City of London's Homeless Prevention and Housing Plan 2010 – 2024, completed in accordance with the Ontario Housing Services Act was approved November 18, 2013. **London is the Service Manager for both the City of London and County of Middlesex.** Responsibility for social housing access, eligibility, and waitlist management, the administration of social housing mortgage subsidies, supplements, and program compliance, and the administration of new affordable housing program responsibilities resides with the City. The public housing stock within the City and County is owned and delivered by the City of London.
>
> The responsibilities related to homelessness service management, historically addressed through social service legislation and funding arrangements with the Province (e.g., emergency shelters, **domiciliary hostels**, Consolidated Homelessness Prevention, etc.) are delivered in the County through contracted service agreements with Middlesex (along with other such social services such as Ontario Works).

And from the report's own background, VERBATIM: *"The City of London, as the Service Manager for housing, is currently undertaking a five-year update of the 'Homeless Prevention and Housing Plan' as required under the Housing Services Act. The City of London asked the County to prepare a 'Middlesex County Homeless Prevention and Housing Plan'…"*

**Reading:** the split is (a) housing access, waitlists, subsidies, public housing stock → **City**; (b) homelessness service *delivery* in the County (the historic domiciliary-hostel funding envelope among them) → **delivered in the County through contracted service agreements with Middlesex**. So the County is a *delivery contractor* inside a City-held envelope, not the programme owner. A family's application still goes to the City side.

## Method for the absence (grain · method · source)
**Grain:** a County of Middlesex per-diem subsidy for supervised/supportive residential settings, under ANY of its known local names.
**Method:** alias grep — not just "domiciliary hostel" but `domiciliary` · `residential care` · `housing with supports` · `housing with related supports` · `boarding home` · `rest home` · `per diem` / `per-diem` · `personal needs allowance` · `comfort allowance` · `Home(s) for Special Care` · `supportive living` · `informal residential` — run case-insensitively across (i) every Middlesex HTML page I fetched (Human Services tree, Housing tree, Children's Services tree, Long-Term Care tree, Community Supports directory, Community Navigator, property tax, agendas), and (ii) every County PDF I extracted (2026-2031 Housing Stability Action Plan, 2024-2028 CCEY Service System Plan, 2019 Homeless Prevention & Housing Plan, 2024 Budget Highlights, Strathmere Lodge Committee of Management ToR, homelessness fact sheets, LTC co-payment bulletins, Ontario Renovates package).
**Total hits: three, all false positives** — "per diem" in the Strathmere Lodge Committee ToR meaning *committee-member sitting fees* (*"there are no per diems associated with attendance at meetings of the Committee of Management"*); "residential care" describing **Teen Challenge**, a 12-month faith-based addiction facility in London; and the single historical "domiciliary hostels" in the 2019 plan quoted above.
**I also enumerated the County's entire opaque media store** (`/media/N/download`, N = 2…2999, 2,460 live files, 485 PDFs, read by `content-disposition` filename). **No file in the store is a residential-care, boarding-home, rest-home or domiciliary policy, rate schedule, or application.**
**Source:** middlesex.ca in full plus its complete media store, 2026-08-21.

**Confidence** · high that the County does not run one. **Open, and it belongs to the London agent:** the City of London's own instrument — its by-law language for these settings is reportedly **"Informal Residential Care Facilities"** — needs to be quoted from london.ca to close the loop for a Middlesex family. I did not fetch london.ca; that is outside my assignment.

## The one thing the County DOES have in this class
**Strathmere Lodge respite / short-stay beds** (see Q6) — the only County-run bed of any kind. Priced provincially at **$44.38/day** for a short-stay respite bed (2025-26).

---

# Q5 — Property-tax relief: THE INSTRUMENT IS SETTLED

## The answer
**It is a COUNTY by-law, and the County is legally REQUIRED to have one. All eight lower-tier municipalities are covered by it whether or not they publish it.** The right thing to tell a Strathroy-Caradoc, Lucan Biddulph, Newbury, North Middlesex, Southwest Middlesex or Thames Centre family is **"phone your municipal office and ask for the low-income seniors / low-income persons with disabilities tax relief"** — not "you don't have this."

## The statutory proof — Municipal Act, 2001, s. 319, VERBATIM
Source: https://www.ontario.ca/laws/statute/01m25 — LOADED-OK (1.59 MB), 2026-08-21.
> **Tax deferrals, relief of financial hardship**
> **319 (1)** For the purposes of relieving financial hardship, a municipality, **other than a lower-tier municipality**, may pass a by-law providing for deferrals or cancellation of, or other relief in respect of, all or part of a **tax increase** for 1998 and subsequent years on property in the residential property class for persons assessed as owners who are, or whose spouses are,
> (a) low-income seniors as defined in the by-law; or
> (b) low-income persons with disabilities as defined in the by-law.
>
> **Tax relief must be given**
> **(2)** A municipality, **other than a lower-tier municipality, shall pass a by-law under subsection (1).**
>
> **Application to lower-tiers**
> **(5)** A by-law of an upper-tier municipality providing for a deferral or cancellation of tax increases or other relief in respect of tax increases **also applies with respect to the tax increases for lower-tier and school purposes.**
>
> **(12)** The municipality that passed the by-law under subsection (1) **or, if the municipality is an upper-tier municipality, the lower-tier municipality**, (a) may waive interest and penalties…

**Three consequences to carry:**
1. **s.319(2) makes it mandatory for the County.** Middlesex County is an upper-tier municipality; it *shall* pass this by-law. Its existence is not in doubt even though I could not retrieve its number.
2. **s.319(5) makes it automatic for all eight**, and it reaches the lower-tier and school portions of the bill too, not just the County portion.
3. **s.319(12) puts administration at the lower tier.** That is exactly why Middlesex Centre and Adelaide-Metcalfe both say "contact the municipal office" — the eight administer a County instrument. It also explains why their published wording is near-identical: both are restating the same County by-law.
4. ⚠ **It relieves a TAX INCREASE, not the whole bill.** s.319(1) says "all or part of a **tax increase**". Anyone told "you may get property tax relief" should be told this, or they will expect a bill reduction and get a deferral of the year-over-year rise.
5. "low-income seniors" and "low-income persons with disabilities" are **"as defined in the by-law"** — which is why Middlesex Centre can publish a $150,000 assessment cap: that cap is the County by-law's definition, not a statutory one.

## Who publishes it: 2 of 8. Verbatim, both.

### Middlesex Centre — PUBLISHES (the fuller version)
URL: **https://www.middlesexcentre.ca/taxes** — LOADED-OK. (Note the domain: the municipality's site is `middlesexcentre.**ca**`, not `.on.ca`; `www.middlesexcentre.on.ca` redirects. `/property-taxes`, `/services/property-taxes`, `/town-hall/property-taxes`, `/living-here/property-taxes` all 404. The site has **no sitemap.xml** — 404.)
Under the collapsed heading **"Property Tax Assistance" → "Seniors and Disability Tax Assistance"**, VERBATIM:
> If your property is assessed at $150,000 or less and you receive either the Guaranteed Income Supplement for seniors or if you have a disability, and you receive support through the Ontario Disability Support Program, you may be eligible for property tax assistance. Please contact the municipal office for information.
Immediately below, VERBATIM:
> **Property Tax Rebate for Registered Charities** — If you operate a registered charity, you may be eligible for a rebate of 40 per cent of the property taxes paid if you meet the eligibility requirements. Please contact the municipal office for information.
- **Amount** · NOT published. **Deadline** · NOT published. **By-law number** · NOT cited.
- **Contact** · Property Tax general inquiries, Corporate Services, **(519) 666-0190**.
- **Disability hook** · ODSP receipt, with **no age condition** on the disability limb (the age condition sits only on the GIS limb). Assessment cap **$150,000 or less**.

### Adelaide-Metcalfe — PUBLISHES (a weaker version, and on a page its own sitemap omits)
URL: **https://www.adelaidemetcalfe.on.ca/services/taxes-and-assessments** — LOADED-OK, 57.7 KB.
⚠ **Confirmed: this URL is NOT in `https://www.adelaidemetcalfe.on.ca/sitemap.xml`** (202 URLs; I listed every non-`/articles/`, non-`/sites/` entry — the tax page is absent). I found it by pattern-matching the sibling municipalities' Drupal path shapes after `/taxes`, `/tax`, `/property-taxes`, `/property-tax`, `/taxes-assessments`, `/town-hall/taxes` and `/municipal-services/taxes-assessments` all 404'd, and after the site's own `/search?keys=property+tax` returned an empty results shell.
Under **"Property Tax Assistance" → "Seniors and Disability Tax Assistance"**, VERBATIM:
> If you receive either the Guaranteed Income Supplement for seniors or if you have a disability, and you receive support through the Ontario Disability Support Program, you may be eligible for property tax assistance. Please note that additional eligibility requirements apply beyond the basic criteria listed above.
> For full program details and to determine whether you qualify, please contact MPAC at 1-866-296-6722.
Also, VERBATIM: *"**Property Tax Rebate for Registered Charities** — If you operate a registered charity, you may be eligible for a rebate of 40 percent of the property taxes paid if you meet the eligibility requirements. Please contact the municipal office for information."*
- ⚠ **TWO DEFECTS, both worth carrying as corrections.**
  (i) **It sends the caller to MPAC.** MPAC assesses property; it does **not** administer s.319 relief — under s.319(12) the *lower-tier municipality* does. A resident who phones 1-866-296-6722 will be told MPAC has no such programme. The correct number is the Township office.
  (ii) **"beyond the basic criteria listed above" refers to criteria that are not listed above.** Adelaide-Metcalfe dropped Middlesex Centre's **$150,000 assessment cap** but kept the sentence that points back to it. The page is internally broken.
- **Amount / deadline / by-law number** · none published.
- **Township office** · 2340 Egremont Drive, Strathroy, ON N7G 3H6 (from the tax-certificate paragraph on the same page).

### The other six — DO NOT PUBLISH (each checked, each negative)
Method for each: fetch the tax page, `grep -ci 'Guaranteed Income'` and `grep -ioE 'relief|rebate|deferral|319|disabilit|Ontario Disability|tax assistance'` on the **raw HTML** (so collapsed accordions count).
| Municipality | Page fetched | Result |
|---|---|---|
| **Lucan Biddulph** | https://www.lucanbiddulph.on.ca/municipal-services/taxes-assessments — LOADED-OK, 72 KB | GIS **0**. Only s.357/358 refund content ("Fire/Demolition", "Renovations that prevent normal usage"), tax rate by-laws, 2026 billing dates Feb 27 / May 29 / Aug 31. No s.319. |
| **North Middlesex** | https://www.northmiddlesex.on.ca/tax-tax-information — LOADED-OK, 55.6 KB | GIS **0**, zero hits on any relief term. Page is mostly tax/zoning certificates ($50 / $75). Office: 229 Parkhill Main St, Parkhill N0M 2K0. |
| **Southwest Middlesex** | https://www.southwestmiddlesex.ca/services/taxes-and-assessments — LOADED-OK, 68 KB | GIS **0**; one "Rebate" hit, charity rebate only. Contacts published in the clear (this site uses `[at]` obfuscation, not ROT13): Denice Williamson, Treasurer/Manager of Finance, dwilliamson@southwestmiddlesex.ca, 519-287-2015 ext 8108 · Sara Donais, Deputy Treasurer, sdonais@southwestmiddlesex.ca, ext 8106. |
| **Strathroy-Caradoc** | https://www.strathroy-caradoc.ca/city-hall/property-taxes/ — LOADED-OK, 91 KB; also /business-building-and-development/taxes-utilities/ (77 KB) and /city-hall/departments/financial-services/ (92 KB) | GIS **0** on all three. |
| **Thames Centre** | https://www.thamescentre.on.ca/home-property-and-utilities/property-taxes/ — LOADED-OK, 86 KB | GIS **0**. (15 apparent "319" matches were a single CSS/tab GUID `838e1332-1319-421a-…`, not the statute — checked in context.) |
| **Newbury** | Wix site at **https://www.newbury.ca** (`villageofnewbury.com` does not resolve; `newbury.ca/sitemap.xml` 404s). /municipal-services (624 KB), /service-departments (634 KB), /middlesex-county (617 KB) — all LOADED-OK | GIS **0**, "tax assistance/relief/deferral" **0** on all three. Newbury publishes no property-tax content at all. Office email office@newbury.ca. |

**Verdict on Q5:** the split is a **publishing** split, not a programme split. Two of eight publish; the statute makes it universal across all eight. The County by-law's **number** I could not retrieve — see the HUNT log for the four routes I tried and why each failed.

---

# Q6 — Long-term care and adult day, County side

## 6a. Strathmere Lodge — County-owned long-term care home
- **What it is, VERBATIM** · *"Strathmere Lodge, a not-for-profit, long-term-care home is owned by the County of Middlesex. Rebuilt in 2006, this facility sits on a five-acre site on the outskirts of Strathroy. The home provides care to 160 residents in accordance with Ontario legislation and standards established and monitored by the Ministry of Long-Term Care."*
- **Who runs it** · County of Middlesex (upper tier) — the County is both CMSM and LTC operator. Governed by a **Strathmere Lodge Committee of Management** (Terms of Reference published; members are unpaid — *"there are no per diems associated with attendance at meetings"*).
- **Which municipalities** · Physically in Strathroy-Caradoc; admission is province-wide via the placement co-ordinator, so it is not restricted to the eight.
- **Address / phone** · 599 Albert Street, Box 5000, Strathroy, ON N7G 3J3 · Phone **519-245-2520** · Fax 519-245-5711.
- ⚠ **The page says the site is five acres in one sentence and three acres in another** (*"sits on a five-acre site"* vs, on the Accommodations page, *"Our 3-acre property offers beautiful landscaping"*). Cosmetic, but it is a live inconsistency.

### Admissions route — and a STALE BODY NAME to correct
- VERBATIM: *"All applications are handled through **Home and Community Care Support Services South West (HCCSS)** (please call **519-473-2222**). HCCSS will tell you the eligibility criteria, the types of information you need to give them, how the admission process works, how to get on the waiting list, the prospective-resident's rights, and the monthly co-payment rates."*
- ⚠ **HCCSS no longer exists under that name — it is now Ontario Health atHome.** The County page has not been updated. **Model the route as: Ontario Health atHome (South West), the successor to HCCSS South West**, and keep 519-473-2222 as the published number while flagging it for verification. This is exactly the kind of stale label that sends a caregiver looking for an organisation that no longer answers to that name.
- Subsidy sentence, VERBATIM: *"Subsidies from the Ministry of Health and Long-Term Care are available for those who cannot afford the full rate of basic accommodation."*

### Accommodation rates — and the Rate Reduction, quoted from the primary source
The County links the Ministry bulletins. The **2025-26 bulletin** (https://www.middlesex.ca/sites/default/files/2025-05/2025%20-2026%20Co-Payment%20LTCH%20BULLETIN%20EN.pdf — LOADED-OK, "SPRING 2025") gives, VERBATIM:
> On July 1, 2025, the maximum co-payment that residents pay for basic accommodation in Long-Term Care (LTC) homes will increase by $1.61 per day from $66.95 per day to **$68.56 per day**…
| Accommodation (long-stay) | Daily | Monthly |
|---|---|---|
| **Basic** | **$68.56** | **$2,085.37** |
| Semi-private, newer beds admitted on/after 2015-07-01 | $82.66 | $2,514.24 |
| Semi-private, older beds / newer beds before 2012-07-01 | $77.97 | $2,371.59 |
| Private, newer beds admitted on/after 2015-07-01 | $97.95 | $2,979.32 |
| Private, older beds / newer beds before 2012-07-01 | $89.70 | $2,728.38 |
| **Short-Stay Resident (Respite Bed)** | **$44.38** | N/A |
Formula, VERBATIM: *"July 2024 rate x (1 + CPI Rate up to a maximum of 2.5%) = 2025 co-payment rate. [i.e., $66.95 x (1+2.4%) = $68.56]"* and *"The monthly rate is determined by multiplying the daily rate by 30.4167."*

**⚠ RATE REDUCTION — YES, and it must be RE-APPLIED FOR EVERY YEAR.** VERBATIM:
> If you are currently paying less than $66.95 per day because you are receiving a reduction in the basic co-payment, known as a **"Rate Reduction,"** then you should reapply for a rate reduction as the current rate reduction term ends on June 30, 2025. **All residents receiving a rate reduction should re-apply** for a reduction in the basic co-payment rate for the 2025-26 cycle, beginning on July 1, 2025. **Staff at your LTC home will provide you with the application form and will help you to submit your application to the Ministry of Long-Term Care.**
> For more information on co-payment rates or the changes to the rate reduction application process, please speak with your home's Administrator. Should you have any additional questions, please contact: **LTC.RateReduction@ontario.ca**.
**Three operational facts a caregiver needs:** (i) it applies to **basic accommodation only** — there is no reduction on preferred/private premiums; (ii) it is an **annual re-application**, term ending each June 30; (iii) the **home's own staff supply and help submit the form** — you do not have to find it yourself.
- ⚠ **The 2026-27 rates PDF is published but UNREADABLE.** https://www.middlesex.ca/sites/default/files/2026-07/RatesJuly2026.pdf (LOADED-OK, 2 pp, last-modified 2026-07-06) contains **no extractable text at all** — it is an image-only scan. pypdf returns empty; `r.jina.ai` renders the header and then nothing. **Anyone using a screen reader cannot read the County's current long-term-care rates.** Real accessibility defect, and it means the current-year figures above are the 2025-26 ones.

### Named staff — the people a family actually needs (all emails ROT13-decoded from the raw HTML; the rendered page shows only `@email`)
| Role | Name | Ext. | Email |
|---|---|---|---|
| Lodge Administrator | Brent Kerwin | x 6222 | bkerwin@middlesex.ca |
| Director of Resident Care | Sonya Gillett | x 6234 | sgillett@middlesex.ca |
| Assistant Director of Resident Care | Rachel Dent | x 6371 | rdent@middlesex.ca |
| **Resident & Family Liaison** | **Kristie Ouellette** | **x 6223** | **kouellette@middlesex.ca** |
| **Nurse Practitioner** | **Courtney Wilson** | **x 6345** | **cwilson@middlesex.ca** |
| **Behavioural Supports Ontario** | **Sarah Muylaert and Jodi Viales** | **x 6322** | **smuylaert@middlesex.ca · jviales@middlesex.ca** |
| Nursing Coordinator | Kelly Timm | x 6235 | ktimm@middlesex.ca |
| Nursing Coordinator | Bernie Johnstone | x 6215 | bjohnstone@middlesex.ca |
| Infection Prevention & Control Lead | Sara Fox | x 6360 | sfox@middlesex.ca |
| Manager of Recreation & Physiotherapy | Marcy Welch | x 6226 | mwelch@middlesex.ca |
| Volunteer & Community Coordinator | Barb Thyssen | x 6300 | bthyssen@middlesex.ca |
| Food Services Manager | Brittany Hodgson | x 6242 | bhodgson@middlesex.ca |
| Environmental Services Manager | Jeff Turnbull | x 6244 | jturnbull@middlesex.ca |
| Office Supervisor | Augustine Caines | x 6246 | acaines@middlesex.ca |
**All three of the roles the brief asked for exist and are named: Resident & Family Liaison ✅ · Nurse Practitioner ✅ · Behavioural Supports Ontario ✅ (two staff).**
⚠ Two **typo'd domains on the live page**: `sclarke@mid**de**sex.ca` (Warden Sue Clarke) and `pshipway@mid**de**sex.ca` — both missing the second "l". Mail to those addresses will bounce.

### Respite / short-stay — YES
VERBATIM: *"Strathmere Lodge also offers relaxed visiting policy, whirlpool baths, **special care area for Dementia residents, respite care/ short stay**, modern exercise room, close to Strathroy hospital."* Priced at **$44.38/day** (short-stay respite bed, 2025-26). Bed count for respite not published.

### Medical and equipment detail worth carrying (Admissions & Care page, VERBATIM)
> Each resident will be assigned a physician; however, residents may continue with their own physician with their agreement.
Medical Director **Dr. Philip Vandewalle**; attending physicians Dr. Mohomad Mithoowani, Dr. Sara Puente, Dr. Jennifer Parr, Dr. Theo Karaouzas.
> Registered nursing staff (RN and RPN) are on duty 24 hours per day… Most medications are provided without charge under the Ontario Drug Benefit Plan.
> **Our staff will help arrange for custom wheelchairs and other mobility devices, dentures, glasses, and hearing aids.** Specialized foot care service is provided by a contracted registered practical nurse. **Dental care is not provided and is the responsibility of the resident. Our staff will assist with making dental appointments and provide transportation within Strathroy.**
⚠ That last clause is the one to surface: **dental is out-of-pocket, and transport is only within Strathroy.**
Accommodation: private or 2-bed basic rooms, **32-bed home areas on two floors** — Hickory Woods, Arbour Glen, Parkview Place, Bear Creek, Sydenham Meadows; each self-contained with spa, lounge, dining room, kitchenette, activity space, nursing desk. Rooms: *"Spacious wheelchair accessible bathroom"*, modern call bell, large windows.
**Residents' Council** exists, VERBATIM: *"The Council supports and promotes resident rights, autonomy and decision making."* A **Family Council brochure** is published (/sites/default/files/u152/Family council Brochure.pdf) as is a **Palliative Care Brochure** (…/palliative care brochure - strathmere Jan 2020.pdf).
- **URLs** · /departments/long-term-care · /accommodations · /admissions-care · /services · /recreation · /maps-brochures — **all six LOADED-OK**.
- **Currency** · Family newsletters published monthly through **August 2026**; CQI report 2025-2026. Strong.
- **Confidence** · high. **Already carried?** Strathmere = 0 hits in both CSVs; nothing for Strathroy either.

## 6b. ⚠ VON Accessible Transportation Program (Middlesex-Elgin) — the sleeper find of this sweep
This is buried as an unlabelled `/node/1435` link on the Long-Term Care page and again on /maps-brochures, and it is **the answer to rural Middlesex's transport problem**.
- **What it is** · Door-to-door accessible/volunteer-driver transportation, **prioritising medical appointments but not limited to them**.
- **Who runs it** · **Victorian Order of Nurses (VON) Canada — Middlesex-Elgin**, a charity (Charitable Registration # 13750 8057 RR0001). Not the County — the County merely publicises it.
- **Where** · **274 Head Street N., Strathroy, ON N7G 4L7** — inside the eight. Serves Middlesex and Elgin.
- **How to book, VERBATIM** · *"Call the VON office at (519) 245-3170 or Toll Free at 1-800-265-7058 and ask for Accessible Transportation."* *"All clients must be registered and provide 48 hours minimum (or two business days) to request a drive."* *"Requests for rides must be made with the VON office and not with the drivers."* Max **3 stops** per ride.
- **Cost, VERBATIM** · *"Under 10 kilometres round trip: **$6.30 flat rate**. Above 10 kilometres round trip: **$0.60 per kilometre**. Mileage starts at 274 Head St. N, Strathroy."* Waiting: *"there will be no charge for the first hour that a Driver is waiting but the fee will begin after the initial hour waited. The cost will be **$15.00 per hour or $7.50 per half hour**"*. Parking is the client's. **Billing, VERBATIM:** *"Invoices are sent by mail each month. There is no need to bring along money for payment on the day of the ride except for the cost of parking."* — **no money changes hands at the door**, which matters for a lot of people.
- **Long-appointment rule, VERBATIM** · *"if the duration of the appointment is greater than five (5) hours from the time of pick up to drop off, the client is billed for a four-way ride"*.
- **Cancellation, VERBATIM** · *"a minimum of 24 hours notice… If a ride is not cancelled and a VON driver arrives to provide the scheduled ride, the client will be billed for the mileage incurred."*
- ⚠ **THE ANAESTHETIC RULE — carry this one verbatim, it silently cancels rides** · *"If a client is attending an appointment where an anaesthetic is being used the client MUST have a caregiver present during the ride. A ride request will not be accepted unless this is confirmed. If VON is not notified of this and the ride does take place the driver will notify the office immediately and the client will be responsible to arrange their own transportation home."*
- **Priority, VERBATIM** · *"Do you place priority on medical appointments? Yes. However, we also accommodate ride requests for shopping, errands and social outings."*
- **Staff-lifting limit, VERBATIM** · *"Staff are instructed never to lift or move a client."*
- **Contact** · Liz Dupuis, Program Coordinator, 519-245-3170 / 1-800-265-7058 ext 248.
- **URL** · https://www.middlesex.ca/sites/default/files/2024-05/Accessible%20TRANS%20Middlesex%20Letter.pdf — LOADED-OK (2 pp) · reached via https://www.middlesex.ca/node/1435 (302 redirect).
- **Currency** · file path `2024-05`; still linked from a page updated August 2026. Medium currency — fees should be re-verified with VON.
- **Confidence** · high on the quoted terms. **Already carried?** No Middlesex/VON-Middlesex row.
- **Also published beside it** · a **Dental Hygiene Services** notice at https://www.middlesex.ca/sites/default/files/2024-05/RDH.pdf (LOADED-OK, 2 pp) — **image-only, zero extractable text**. Content unknown. Second accessibility defect of the same kind as the rates PDF.

## 6c. Adult day programme — VERIFIED ABSENCE
**Grain:** any County of Middlesex adult day programme / day away / seniors' day service.
**Method:** (i) grep of the full 1,568-URL sitemap for `adult-day`, `adult day`, `respite`, `seniors` → **zero**; (ii) `grep -lie 'adult day'` across every Middlesex HTML page fetched → **zero files**; (iii) the Long-Term Care tree (6 pages) read in full — Strathmere offers respite/short-stay *beds* but no day programme; (iv) the **Community Supports directory** (the County's own service inventory, /humanservices/communitysupports) read in full — its categories are Emergency Housing, Violence Prevention, Health & Wellness, Mental Health, Addictions, Financial Support — **no adult day, no seniors' day programme, no caregiver respite entry**; (v) the media store (2,460 files) filename-scanned — nothing.
**Source:** middlesex.ca in full, 2026-08-21.
**Verdict:** the County runs **no** adult day programme. Respite in this area = a Strathmere short-stay bed at $44.38/day, or nothing County-run.


---

# ADDITIONAL CANDIDATES FOUND (not asked for, but disability-relevant and County-published)

These all sit on **https://www.middlesex.ca/humanservices/communitysupports** — the County's own service inventory, "Community Supports". ⚠ **This page is NOT reachable from the Human Services sidebar tree** (whose five children are Children's Services, Discretionary Benefits, Employment Supports, Housing and Homelessness, Ontario Works). I found it only via a web search result. It is the single richest County page in this sweep and it is effectively unlinked. LOADED-OK, 131 KB.

## ⚠ CORRECTION TO Q2f — the County DOES publish COHB
My earlier absence finding was wrong at the six-housing-pages grain but right that the housing tree omits it. COHB appears on the Community Supports directory instead, VERBATIM:
> **Canada-Ontario Housing Benefit (COHB)** — Canada-Ontario Housing Benefit / [communitynavigator@middlesex.ca] / 519-930-1012
> The Canada-Ontario Housing Benefit (COHB) is a monthly portable housing benefit program that assists eligible households with their housing costs. **Please connect with us for more information.**
**Which body a Middlesex family deals with:** the County's own Community Navigator on **519-930-1012** is the published door — the County does not route to the City for COHB, unlike the Housing Access Centre. No amounts, no eligibility test published. **Already carried?** COHB is carried per-service-manager for Toronto/Peel/Hamilton; a London-Middlesex row would be a new instance.

## Middlesex County Connect — inter-community transit (HIGH VALUE for these eight)
- **Who runs it** · County of Middlesex, Economic Development. Operator is **Voyago**; booking app is **Blaise Transit**.
- **Routes (current, from /ct and /fares-passes)** · Route 1: Lucan, Ilderton, Arva, London (Mon–Fri) · Route 2: Woodstock, Ingersoll, Putnam, Dorchester, London (Mon–Fri) · Route 3: Dorchester, London, St. Thomas, Southwold (Mon–Sat) · **Route 4: London, Komoka, Mount Brydges, Strathroy, Sarnia (Mon–Sun)**.
  ⚠ The Community Supports directory lists only **three** routes and a flat $5 fare — it is stale. `/ct` and `/fares-passes` carry four routes and a distance fare on Route 4. **Use /fares-passes.**
- **Accessibility, VERBATIM (/ct)** · *"All our buses are wheelchair accessible with high floor ramp access, two (2) wheelchair spaces and equipped with a wheelchair lift."*
- **Accessibility guidelines, VERBATIM (/living-here/middlesex-county-connect/transit-guidelines)** ·
  > Our buses are equipped with an accessible lift on the passenger side of the bus to assist passengers. The lift can be used by passengers with limited mobility or who require a mobility aid which prevents them from boarding at the front of the bus. The lift can be deployed by the bus operator upon request, **however, you must be able to maneuver your mobility aid into the designated area on the bus. The final decision concerning if the mobility aid can be safely loaded onto the bus will be at the discretion of operator.**
  > **Service Animals** — We welcome people with disabilities and their service animals… It is the responsibility of the person with a disability to ensure that his or her service animal is kept in control at all time and clear of all aisles and exits.
  > **Support Persons** — A person with a disability who is accompanied by a support person will be permitted to have that person accompany them while using the transit service. **The service is free of charge to support persons accompanying a person with a disability.**
- **Fares, VERBATIM (/fares-passes)** · *"All trips on Routes 1–3 are $5.00 one-way. **Children aged five and under, veterans, and support persons ride free of charge.**"* · *"Fares on Route 4 are based on the distance between stops, ranging from $5 for short trips to $20 for longer trips. Children aged five and under, veterans, and support persons ride free of charge."* · *"Veterans and Support Persons must be able to provide proper identification if asked"* · *"Children aged 12 and under must be accompanied by an adult to ride the bus"*.
- **30-day pass, VERBATIM** · *"We are transitioning to a 30-day pass open to all riders, not just students. The 30-day pass will provide unlimited rides on Routes 1,2 and 3 for 30 days at a discounted rate of **$120**."* App-only, non-refundable, no overlap purchases; Route 4 not yet included.
- **Library Bus Pass Loan Program, VERBATIM** · *"Explore Middlesex County Connect for free with our individual and family library bus passes, available at the **Dorchester, Lucan, and Ilderton libraries**."* Family pass = 2 adults + up to 4 children under 18 in the same household; individual pass = one adult 18+. *"Ride Middlesex County Connect for free on Route 1, Route 2 and/or route 3 for 7 days."* 7-day non-renewable loan, borrower must be 18+, $1/day overdue, **$200 replacement cost**, max 3 borrows per family.
- **Payment** · Cash (exact change; drivers carry no change), or credit/debit/Apple Pay/Android Pay via Square on Routes 1–3; **Route 4 is CASH ONLY**. Pre-book and pre-pay in the free **Blaise Transit** app.
- **Contact** · Booking/routes/schedules **1-888-465-0783**, 7 days 9:00–17:00 (Voyago) · countyconnect@middlesex.ca · Demetri Makrakos, Community Transportation Project Manager, 519-434-7321 ext. 2231, dmakrakos@middlesex.ca · Cara A. Finn, Director of Economic Development, cfinn@middlesex.ca (all ROT13-decoded).
- **Funding, VERBATIM** · *"funded through the provincial Ontario Transit Investment Fund (OTIF) program and by Middlesex County along with its municipal partners, including the City of London, the City of St. Thomas, and the City of Sarnia."*
- ⚠ **Coverage gap that matters for this brief:** the four routes touch Lucan Biddulph (Lucan), Middlesex Centre (Ilderton, Arva, Komoka), Thames Centre (Dorchester, Putnam), Strathroy-Caradoc (Mount Brydges, Strathroy). **Adelaide-Metcalfe, Newbury, North Middlesex (Parkhill) and Southwest Middlesex (Glencoe) are not on any route.** For those four, VON accessible transportation (Q6b) is the only published option.
- **Confidence** · high. **Already carried?** County Connect / Voyago / Blaise = 0 hits in both CSVs.

## Community Navigator — free, no-eligibility navigation (County-run)
- **Who runs it** · County of Middlesex Human Services, delivered partly through the County library network.
- **The eligibility sentence, VERBATIM** · *"**If you are a resident of Middlesex County you qualify for assistance: there is no referral required, no eligibility requirements, and no cost.**"*
- **What they do, VERBATIM** · *"Community Navigators are experts on all the services and programs within Middlesex County, and is your first step in finding which service could be the best fit for you… They can help you every step of the way: from discovering which program may be best suited to your needs, from applying to, referrals and connections with that program, as well as compiling and completing required documentation."*
- **Named supports, VERBATIM** · *"Applying for housing and income related applications or documents; Applying for supports for utility and/or rental arrears; Supports with heating – propane, gas, wood, oil; Referrals to mental health, addiction, food, clothing, employment agencies; Temporary housing solutions; Outreach services (Navigator + CMHA worker may meet clients unsheltered)"*
  ⚠ **"Supports with heating – propane, gas, wood, oil"** is the rural-energy line and it appears nowhere else on the County site. In four of these eight municipalities that is the actual heating fuel.
- **Contact** · **communitynavigator@middlesex.ca**; **519-930-1012** (urgent housing) and **519-434-7321 ext 4030** (general) — the site gives both, and the Community Supports directory gives a third, **519-245-8237 ext 4030**. Address: 34B Frank St, Strathroy.
- **URLs** · https://www.middlesex.ca/community-navigator-0 — LOADED-OK · https://www.middlesex.ca/community-navigator — LOADED-OK.
- **Confidence** · high on the no-eligibility clause. **Already carried?** 0 hits.

## Humana Community Services — supported community living, Parkhill and London
VERBATIM from the County directory: *"Humana Community Services (Humana) is an inclusive and trusted social services agency connecting individuals and families to the right supports and services to help them live in community successfully. **Humana's programs focus on addressing child and youth mental health concerns and providing supported community living options for children, youth and adults with specialized needs across Huron, Kent and Middlesex counties.**"* · www.humanacs.org · info@humanacs.org · **(519) 433-0334** · 371 Princess Ave, London N6B 2A7 · *"Serves London & Middlesex"* · **Parkhill site named** (i.e. North Middlesex). **Directly disability-relevant; 0 hits in both CSVs.**

## INsite — free weekly walk-in counselling, five Middlesex towns
VERBATIM: *"INsite is a collaboration between six regional partners to address the gaps in mental health services and community resources across London and Middlesex. **Every Thursday, individuals of all ages and families can access FREE, immediate, confidential counselling and referrals** to additional supports and assistance."* Clinics, VERBATIM: *"Dorchester - Dorchester Community Church; Glencoe - Quest Centre; Lucan - Lucan Public Library; Parkhill - Parkhill Public Library; Strathroy - Next Wave Youth Centre"*. Run via Vanier — askvanier@vanier.com, intake **(519) 433-0334**, crisis (519) 433-0334 24h. **Covers Thames Centre, Southwest Middlesex, Lucan Biddulph, North Middlesex and Strathroy-Caradoc — five of the eight.**

## Other County-listed agencies serving the eight (routing knowledge)
- **CMHA Thames Valley Addiction and Mental Health Services** — 21 Richmond St, Strathroy N7G 1N1, **(519) 245-0120**, info@cmhamiddlesex.ca, cmhatv.ca. Serves Middlesex County.
- **Reach Out** — 24/7 mental health and addictions line for Elgin, Middlesex, Oxford and London, **(519) 433-2023 / 1-866-933-2023**, info@reachout247.ca, reachout247.ca.
- **Women's Rural Resource Centre (WRRC)** — 145 Beech St, Strathroy N7G 1K9, **(519) 246-1526**, info@wrrcsa.org, wrrcsa.org. *"Education, prevention and support services for women and families impacted by abuse."* Serves Middlesex County.
- **Neighbourhood Legal Services (London & Middlesex)** — 200-717 Richmond St, London N6A 1S2, **(519) 438-2890**, info@nlslm.com. VERBATIM: *"a non-profit community legal clinic funded by the government of Ontario… traditional poverty law services to low-income residents of London and Middlesex County."* **This is the ODSP-appeal clinic for these eight.** 0 hits in programs.csv, 1 in local_resources.csv (not Middlesex-scoped).
- **Youth Opportunities Unlimited — Next Wave Youth Centre**, 32 Front St W, Strathroy N7G 1X4, **(519) 432-1112 x503**, info@you.ca / mckinnleyb@you.ca, Mon–Fri 09:00–16:30. ⚠ The directory gives the address twice, once as **32** Front St W and once as **23** Front St W.
- **Indwell** — supportive-housing charity, 1-866-529-0454, info@indwell.ca. 1 hit each in programs.csv/local_resources.csv (Hamilton-scoped).
- **Victim Services Middlesex-London** — 601 Dundas St, London N6B 1X1, (519) 661-5636, staff@vsmiddlesex.org.
- **Anova** — 255 Horton St E 3rd Floor, London N6B 1L1, (519) 642-3003, janem@anovafuture.org.
- **ODSP local extension** · the County directory publishes **(519) 434-7321 x2236** for ODSP — a Middlesex-local extension into the 399 Ridout St N office, alongside socialservices@middlesex.ca. Useful: most sources give only the provincial 1-888 number.
- **CVITP free tax clinics, by town, with named volunteers** · Strathroy and area — Ray, 226-582-0919, raydeboer@hotmail.com · Parkhill — Jeannette, 519-296-5804, or Rich 403-966-2710, rich_kelly71@yahoo.ca · Lucan — John, (519) 225-2751 / (519) 227-4682, john.k.herb@gmail.com. Suggested income ceilings, VERBATIM: *"1 Person-$35,000.00, 2 Persons-$45,000.00, $2,500 for each additional person"*, and the eligible-income list explicitly includes *"benefits such as Canada Pension Plan, disability, employment insurance, social assistance"*. ⚠ The document checklist is stale — it asks for a **2022** Notice of Assessment and **2023** receipts.
- **Food Bank and Meal Calendar** · published as a County PDF, "Meal Calendar and Food Banks - Middlesex County (2025)" (https://www.middlesex.ca/media/1861/download).
- **Extreme weather** · County libraries act as informal warming/cooling centres, VERBATIM: *"If you, or someone you know, needs a warm up or cool down place to spend time, visit the library! Your local Middlesex County Library has comfortable seating, free Wi-Fi, public computers and device charging."* Formal warming/cooling centres are left to each of the eight: *"Local Municipalities within the County of Middlesex may identify warming and cooling centres available for the public. Visit your local municipal website."*

## Middlesex Centre — the one lower-tier municipality with a real signposting page
https://www.middlesexcentre.ca/services/residents/social-services — LOADED-OK, 67.7 KB. VERBATIM: *"Middlesex County delivers social services for residents of Middlesex Centre."* It signposts Children's Services, Ontario Works, Community Supports, Housing and Homelessness, **Discretionary Benefits**, Employment Supports; notes *"EarlyON programs are managed by the Middlesex County Library"*; has a **Caregiving Supports** section (*"Caregivers, those who look after a sick, frail or disabled relative, friend or neighbour, often need special supports…"*) routing to Information London / SouthWestHealthline; and lists the area's long-term care homes: **Strathmere Lodge** near Strathroy (County-owned) · **Country Terrace** in Komoka · **Middlesex Terrace** in Delaware · **Craigweil Gardens / Craigholme** in Ailsa Craig. It names **VON Elgin Middlesex** and the **Komoka 55+ Club** as local seniors' programme providers.
**Thames Centre** is the only other lower tier with a Human Services page (https://www.thamescentre.on.ca/home-property-and-utilities/human-services/ — LOADED-OK): VERBATIM *"Middlesex County is responsible for the administration a wide range of services in our community. Among them are: Burial Assistance; Childcare services; **Employment Services (an Employment Resource Centre is located at the Dorchester Library)**; Housing and Homelessness Prevention; and Ontario Works"*. The Dorchester Library employment resource centre is a County service point published nowhere on middlesex.ca.
The other six lower tiers publish nothing about County human services.

---

# HUNT LOG

## Tool-call count
Approximately **58 tool calls** (≈50 Bash, 2 WebSearch, 1 ToolSearch, plus file writes). Within Bash, several hundred individual HTTP requests, dominated by the 2,998-request media-store enumeration.

## Search budget
**I did NOT run out of search.** I used **2 WebSearch calls** out of the shared ~200-call budget, both scoped with "Ontario"/domain filters. Everything else was direct URL probing, sitemap enumeration, and the media-store scan — as instructed.

## Blocks encountered and how I got round them
| Block | How I got round it |
|---|---|
| `middlesex.ca` **200-with-"Page not found"-body** | Verified every fetch by `grep -ci 'page not found'` on the body AND by reading the content I came for. **No page in this sweep turned out to be a false 200** — the six known-real paths and everything I found by enumeration all carried real bodies. `/laws` returned a genuine 404 (nf=2) and `/by-laws` a 403. |
| `middlesex.ca` **ROT13-obfuscated emails** (`data-mail-to="orarsvgf/ng/zvqqyrfrk/qbg/pn"`, rendered as `@email`) | Wrote a decoder: `grep -oE 'data-mail-to="[^"]+"' \| tr 'A-Za-z' 'N-ZA-Mn-za-m' \| sed 's\|/at/\|@\|g;s\|/dot/\|.\|g'`. Recovered **~45 addresses** that a plain text scrape records as literal `@email`. Every email in this file is decoded. |
| **No PDFs anywhere in the 1,568-URL sitemap**, and no `.pdf` hrefs on any Human Services page | Discovered the opaque **`/media/<N>/download`** endpoint from a peer's tip, confirmed the shape, then **enumerated N = 2…2999 with parallel HEAD requests** and read the `content-disposition` filename from each. **2,460 live files, 485 PDFs**, fully indexed by filename. This is how the CCEY Service System Plan, the 2019 Homeless Prevention Plan and the Housing Stability Action Plan were found. Upper bound established by probe: 2500 → 200, 3000/4000/5000 → 404. |
| **Child Care Brochure PDF unreadable** — broken ToUnicode map, every glyph emitted as `/uni0046/uni0069…` | Decoded with `re.sub(r'/uni([0-9A-Fa-f]{4})', lambda m: chr(int(m.group(1),16)), t)`. A naive extraction of this file returns pure garbage and would have produced a false "no content" finding. |
| **Two County PDFs are image-only** — `RatesJuly2026.pdf` (current LTC rates) and `RDH.pdf` (Dental Hygiene Services) | Could not be read. pypdf → 0 chars; `r.jina.ai` → header only. **Recorded as accessibility defects rather than as absences.** Used the 2025-26 co-payment bulletin instead. |
| **Adelaide-Metcalfe's tax page missing from its own sitemap**; its `/search?keys=` returns an empty shell | Found it by transferring the Drupal path shape from the sibling municipalities: `/services/taxes-and-assessments` (the Southwest Middlesex shape) hit after `/taxes`, `/tax`, `/property-taxes`, `/property-tax`, `/taxes-assessments`, `/town-hall/taxes`, `/municipal-services/taxes-assessments` all 404'd. |
| **Middlesex Centre has no sitemap.xml (404)** and lives on `middlesexcentre.**ca**`, not `.on.ca` | Read the homepage nav for path shapes, then probed; `/taxes` hit. |
| **Newbury has no sitemap (404)** and `villageofnewbury.com` does not resolve at all | Used `newbury.ca` (a Wix site), read its nav, fetched the three plausible pages. |
| **eSCRIBE agenda portal has no reachable full-text search** — `/Search.aspx` and `/SearchResults.aspx` both 404 | Fell back to the media store (which holds 2020–2022 County Council agendas and minutes as PDFs) and to one domain-scoped WebSearch. Neither surfaced a discretionary-benefits report or the s.319 by-law. |
| **The County's by-law index is not published** — only 6 `/laws/<number>-<slug>` URLs exist in the entire sitemap, none tax-related; `/laws` 404s, `/by-laws` 403s; the Legislative Services page carries no by-law list | Settled the s.319 question from the **statute** instead (Municipal Act, 2001, s. 319(1), (2), (5), (12)), which proves the County must have the by-law and that it binds all eight. **The by-law's NUMBER remains unretrieved.** |

## Every URL I tried, including the empty ones
**middlesex.ca — LOADED-OK with real content:** /sitemap.xml (1,568 URLs) · /departments/human-services · /departments/human-services/discretionary-benefits · …/burial-assistance · …/reusable-hygiene-product-initiative · /departments/human-services/employment-supports · /socialservices/ontarioworks · /leap-learning-earning-and-parenting · /socialservices/housingandhomelessness · /housing-and-homelessness · /departments/human-services/housing-and-homelessness/{homelessness-prevention-program-hpp, ontario-renovates-program, housing-access-centre, urgent-and-immediate-assistance, home-ownership-assistance-program, education} · /departments/human-services/childrens-services · …/{childcare-fee-subsidy-program, middlesex-and-london-child-care-waitlist-onehsn, middlesex-childrens-services-network, middlesex-childrens-services-network/mcsn-contacts, child-care-service-plan, canada-wide-early-learning-and-child-care-agreement} · /departments/social-services/middlesex-childrens-services-network/background · /childcare-subsidy-calculator · /departments/long-term-care + /accommodations /admissions-care /services /recreation /maps-brochures · /departments/treasury/property-tax · /community-navigator · /community-navigator-0 · **/humanservices/communitysupports** (unlinked from the sidebar; found via WebSearch) · /government/agendas-minutes · /government/council-meetings-and-minutes/past-meetings-minutes · /government/legislative-services · /ct · /fares-passes · /living-here/middlesex-county-connect/transit-guidelines · /community-transportation · /departments/social-services/community-transportation-grant-program · /node/1434 /node/1435 /node/1846 /node/2330 (all 302 redirects to file paths).
**middlesex.ca — files:** /sites/default/files/2026-06/Homeowners%20Package_2026.pdf (10 pp) · /sites/default/files/2026-01/Child%20Care%20Brochure%20-%20January%202026_0.pdf (2 pp, uni-escaped) · /sites/default/files/2025-05/2025%20-2026%20Co-Payment%20LTCH%20BULLETIN%20EN.pdf (3 pp) · /sites/default/files/2024-05/Accessible%20TRANS%20Middlesex%20Letter.pdf (2 pp) · /sites/default/files/2026-07/RatesJuly2026.pdf (**image-only, 0 chars**) · /sites/default/files/2024-05/RDH.pdf (**image-only, 0 chars**) · /media/{2522, 1756, 1589, 1889, 581, 1021, 1463, 201, 1782, 2425, 1196, 1164}/download.
**middlesex.ca — EMPTY / NEGATIVE:** `/laws` **404** · `/by-laws` **403** · `/media/1/download` 404 · `/media/{3000,4000,5000}/download` 404 · `pub-middlesexcounty.escribemeetings.com/Search.aspx` **404** · `/SearchResults.aspx` **404**.
**Municipal sites — LOADED-OK:** adelaidemetcalfe.on.ca (home, sitemap 202 URLs, **/services/taxes-and-assessments**, /budget) · lucanbiddulph.on.ca (home, sitemap 336, /municipal-services/taxes-assessments) · middlesexcentre.ca (home, **/taxes**, /services/residents/social-services) · northmiddlesex.on.ca (home, sitemap 672, /tax-tax-information) · southwestmiddlesex.ca (home, sitemap 690, /services/taxes-and-assessments) · strathroy-caradoc.ca (home, sitemap 456, /city-hall/property-taxes/, /business-building-and-development/taxes-utilities/, /city-hall/departments/financial-services/) · thamescentre.on.ca (home, sitemap 311, /home-property-and-utilities/property-taxes/, **/home-property-and-utilities/human-services/**) · newbury.ca (home, /municipal-services, /service-departments, /middlesex-county).
**Municipal sites — EMPTY / NEGATIVE:** `villageofnewbury.com` **does not resolve (curl 000)** · `newbury.ca/sitemap.xml` **404** · `middlesexcentre.ca/sitemap.xml` **404** · middlesexcentre.ca `/property-taxes`, `/services/property-taxes`, `/town-hall/property-taxes`, `/living-here/property-taxes`, `/en/township-office/property-taxes.aspx` all **404** · adelaidemetcalfe.on.ca `/taxes`, `/tax`, `/property-taxes`, `/property-tax`, `/taxes-assessments` **404**, `/town-hall/taxes` **404**, `/search?keys=property+tax` **200 but empty results shell** · lucanbiddulph `/services/taxes-and-assessments`, `/taxes`, `/services/taxes`, `/tax-tax-information` **404** · northmiddlesex `/services/taxes-and-assessments`, `/municipal-services/taxes-assessments`, `/taxes` **404**, `/services/taxes` **403** · southwestmiddlesex `/municipal-services/taxes-assessments`, `/taxes`, `/services/taxes`, `/tax-tax-information` **404**.
**Other:** ontario.ca/laws/statute/01m25 (Municipal Act, 2001) — LOADED-OK, 1.59 MB.
**Queries:** 2 WebSearch calls (both with domain filters and/or "Ontario"); the first returned mostly New Jersey / Massachusetts / Virginia Middlesex results, confirming the namesake trap the brief warned about; the second, domain-scoped to middlesex.ca and the municipal sites, surfaced the two pages I had missed (**/humanservices/communitysupports** and middlesexcentre.ca/services/residents/social-services) but **did not** surface any s.319 by-law.

## Verified absences (grain · method · source)
1. **The County discretionary-benefit item list with maxima.** Grain: dental / vision / prosthetics / medical transportation / funerals / moving / ADP co-pay / diabetic & surgical supplies, with per-item amounts. Method: 3 discretionary pages read in full + zero `.pdf`/`.doc` hrefs on any Human Services page + zero `.pdf` URLs in the 1,568-URL sitemap + the County's own admission *"Middlesex Human Services Forms — More information coming soon"* + full filename scan of all 2,460 media-store files + agenda route exhausted. Source: middlesex.ca in full, 2026-08-21. **The County does not publish it. Phone 519-434-7321 ext 2 then ext 4.**
2. **A County medical-transportation benefit.** Same method. Not published anywhere. **Treat as a publishing gap, not a policy absence** — this is a mandatory ODSP / standard OW discretionary item, and the County's four transit-less municipalities are exactly where it bites. Confirm by phone.
3. **A County residential-care / domiciliary-hostel per-diem.** Grain and alias list as set out in Q4. Method: 12-alias case-insensitive grep across every Middlesex HTML page and every extracted County PDF, plus the full media-store filename scan. Three hits, all false positives. Source: middlesex.ca in full plus its media store, 2026-08-21. **The City of London holds this as Service Manager** — proven by two independent County documents dated 2019 and May 2026.
4. **A County adult day programme.** Method: sitemap grep (`adult-day`, `adult day`, `respite`, `seniors`) → zero; `grep -lie 'adult day'` across all fetched HTML → zero files; the LTC tree read in full; the Community Supports directory read in full (no adult-day, no seniors'-day, no caregiver-respite category); media store scanned. Source: middlesex.ca, 2026-08-21. **None exists.**
5. **Any SNR agency name on any County web page.** Method: raw-HTML grep of 9 Children's Services / MCSN pages plus the printed January 2026 brochure for `Merrymount`, `All Kids Belong`, `AKB`, `resourcing`, `resource teacher`, `special needs`, `inclusion`, `Childreach`, `TVCC`, `Thames Valley Children`, `accordion`, `<details`. Zero agency hits in text **and** zero in HTML. Source: middlesex.ca, 2026-08-21. The answer exists only inside a linked planning PDF.
6. **TVCC anywhere on middlesex.ca.** Method: as above, plus the Community Supports directory (which is the County's own agency inventory and lists ~25 organisations with addresses and catchments). Zero. **Still open** — I could not confirm what runs at TVCC's 114 Albert St, Strathroy site.
7. **s.319 tax relief published by 6 of the 8 lower tiers.** Method: raw-HTML grep of each municipality's tax page(s) for `Guaranteed Income`, `relief`, `rebate`, `deferral`, `disabilit`, `Ontario Disability`, `tax assistance`, `319`; one apparent hit (Thames Centre, 15×"319") checked in context and shown to be a CSS/tab GUID. Source: the eight municipal websites, 2026-08-21. **But the statute makes this a publishing absence, not a programme absence.**
8. **The County's s.319 by-law NUMBER.** Method: sitemap `/laws/` grep (6 by-laws, none tax) · `/laws` 404 · `/by-laws` 403 · Legislative Services page carries no index · media-store filename scan (only by-laws 5648, 5783, 5966, 5990, 6272, 6883, 7264, 7291 and the 2024 budget by-law) · eSCRIBE has no reachable search · one domain-scoped WebSearch. **Not publicly retrievable. Open.**

## Open items for whoever picks this up
1. **Phone 519-434-7321 ext 2 then ext 4 (benefits@middlesex.ca)** and ask for the discretionary-benefit schedule with maxima, and specifically whether medical transportation is covered for OW and ODSP recipients. This is the single highest-value unknown in the area.
2. **Ask the same team for the Discretionary Benefits allowable-asset limit** and the **Funeral Fee Schedule** — both are referenced by the burial page and neither is published.
3. **Confirm the County's s.319 by-law number and its definitions** via Legislative Services, or via any of the eight municipal treasurers (Southwest Middlesex's are published in the clear: dwilliamson@southwestmiddlesex.ca, 519-287-2015 ext 8108).
4. **Confirm HCCSS → Ontario Health atHome** for Strathmere Lodge admissions, and whether 519-473-2222 still routes.
5. **TVCC Strathroy (114 Albert St)** — still open; the County's own directory omits it.
6. **The City of London side** owns four things a Middlesex family needs: Ontario Renovates intake, the Housing Access Centre / social-housing waitlist, the Homeownership Down Payment programme, and the residential-care ("Informal Residential Care Facilities") per-diem. All four should be modelled from london.ca with a Middlesex catchment note.
7. **Re-verify VON Middlesex-Elgin's fares** ($6.30 / $0.60 per km / $15 per waiting hour) — the source file is dated 2024-05.

## Already-carried check (run against data/programs.csv and data/local_resources.csv)
| Candidate | programs.csv | local_resources.csv | Verdict |
|---|---|---|---|
| Middlesex (any) | **0** | **0** | Nothing for this area is carried at all |
| Strathmere | 0 | 0 | New |
| Strathroy | 0 | 0 | New |
| All Kids Belong / Merrymount | 0 | 0 | New |
| Community Navigator | 0 | 0 | New |
| OneHSN | 0 | 0 | New |
| County Connect / Voyago / Blaise | 0 | 0 | New |
| Humana | 0 | 0 | New |
| Youth Opportunities / Anova | 0 | 0 | New |
| Homeownership Down Payment | 0 | 0 | New |
| TVCC / Thames Valley Children | 0 | 0 | New |
| VON / Victorian Order | 6 / 5 | 3 / 1 | Carried — but **VON Hamilton only** (`prog_von_hamilton_transportation` etc.). VON Middlesex-Elgin is a new branch instance of a carried pattern |
| Ontario Renovates | 5 | 1 | Carried for other service managers; **no London/Middlesex instance** |
| Homelessness Prevention | 4 | 0 | Carried for other areas; Middlesex HPP is a new instance |
| Housing Access Centre | 1 | 0 | Carried elsewhere; London-Middlesex HAC not carried |
| Discretionary Benefits | 9 | 1 | Carried for other areas (incl. County of Simcoe); Middlesex not carried |
| LEAP | 2 | 0 | Carried; note the County directory also uses "LEAP" for the OEB **Low-Income Energy Assistance Program** — two different LEAPs on the same County site |
| Rate Reduction | 1 | 0 | Carried once (`prog_york_short_stay_respite`); Strathmere is a new instance |
| Indwell | 1 | 1 | Carried (Hamilton-scoped) |
| Neighbourhood Legal | 0 | 1 | Partially carried, not Middlesex-scoped |
| Reach Out | 1 | 3 | Carried |
