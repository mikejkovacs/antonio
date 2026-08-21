# Waterloo — modality `03_cmsm` — FINDINGS
Agent model: **Opus**. Area: Region of Waterloo (CMSM for Cambridge, Kitchener, North Dumfries,
Waterloo, Wellesley, Wilmot, Woolwich). Date: 2026-08-21.
Modality: the Service System Manager's own site, walked silo by silo.

Sub-agent files (declared at the bottom of the hunt record):
- `03_cmsm_subA_tax.md` — the seven property-tax-deferral front doors (Opus)
- `03_cmsm_subB_children.md` — Children's Services / Special Needs Resourcing (Opus)

---

## SILO 2 — HOUSING

### Ontario Renovates Program (Region of Waterloo)
- **What it is:** A forgivable loan of up to $25,000 for home repairs **and a further up to
  $25,000 for accessibility modifications for a person with a disability** — so up to ~$50,000
  on one dwelling — delivered by the Region to low-to-moderate-income homeowners.
- **Who runs it:** Regional Municipality of Waterloo, Housing Division (regional tier). Funded
  federally and provincially through the **Ontario Priorities Housing Initiative (OPHI)**.
- **Which municipalities:** all seven — the criterion is "Own a home **in Waterloo Region** as
  your sole and principal residence".
- **Catchment (source's words):** "Own a home in Waterloo Region as your sole and principal
  residence (cannot own other property; including a cottage or have partial ownership of a
  property) with a maximum value of $600,000".
- **Disability hook (verbatim, fact sheet p1):** "The program has limited funding available to
  assist qualified low to moderate-income households by providing funds to do home repairs and
  **home modifications for persons with disabilities**." And the income test carries an explicit
  social-assistance bypass: "The total gross income of all household members (including those
  with disabilities) must be at or below the following amounts based on family size, **or the
  household receives Ontario Works or Ontario Disability Support Program financial support as the
  households' sole source of income**." Plus (p2): "If applicable, for households with disabled
  members, they can deduct the applicable Canada Revenue Agency (C.R.A.) tax credit for Persons
  with Disabilities, for the previous year (line 316 or 318)."
- **Ages:** none stated. No age floor or ceiling anywhere in the fact sheet — this is a
  homeowner test, not an age test.
- **Cost / value:**
  - **$25,000 max per dwelling for repairs**, fully forgivable loan.
  - **and/or up to $25,000 for eligible accessibility modifications for persons with
    disabilities** (verbatim: "a maximum of $25,000 per dwelling for homeowner repairs as a fully
    forgivable loan **and/or up to $25,000 for eligible accessibility modifications for persons
    with disabilities**").
  - **Within the accessibility maximum there is a grant portion of up to $5,000 that does not
    require repayment at all**: "The maximum loan amount for accessibility modifications, if
    required, includes a grant portion up to $5,000 that does not require repayment."
  - Forgivable period **10 years**; nothing repayable if the owner stays and does not default.
  - ≤$25,000 secured by promissory note; >$25,000 requires a **mortgage registered on title**.
  - **2026 income maximums (gross, all household members):** 1 person **$41,210** · 2 **$51,204** ·
    3 **$63,072** · 4 **$76,577** · 5 **$86,853** · 6 **$97,956** · 7+ **$109,060**.
    "All income maximums updated annually."
  - **Prior RRAP/O.R. loans in the last 10 years are deducted** from the current maximum.
  - **Default (loan becomes repayable) on:** transfer, lease or sale; misrepresentation; using the
    loan for another purpose; **and "The death of the homeowner(s) registered on title."**
- **Eligible accessibility work (verbatim):** "Ramps · Handrails · Chair and bath lifts · Height
  adjustments to counter tops · Cues for doorbells/fire alarms · Bathroom modifications".
  Repairs: roofs/walls/foundations, doors and windows, plumbing, fire safety, electrical, heating,
  **mold remediation**.
- **⚠ The exclusion a caregiver will hit:** "Supportive care such as **nursing care and special
  equipment required for therapeutic purposes, whether permanently fixed or not**" is INELIGIBLE,
  as is "Work not directly related to the occupant's disability or necessary to ensure safe
  occupancy and accessibility of the unit." Also ineligible: community/social housing units, and
  units that got a loan under the Region's Affordable Home Ownership Program.
- **Other eligibility conditions:** property taxes and mortgage up to date; full-value insurance
  in place; not in/ applying for bankruptcy.
- **How to apply:** print the application from regionofwaterloo.ca, or call **519-575-4821** or
  email **OntarioRenovates@regionofwaterloo.ca** to have a package emailed/faxed/mailed. Return it
  to **Region of Waterloo, Housing Division, Attn: Affordable Home Ownership Program, 99 Regina
  Street South, 4th Floor, Waterloo, ON N2J 4V6**, fax **519-575-4026**. The web page instead
  offers three drop-off offices: 20 Weber St. E. Kitchener N2H 1C3 · 150 Main St. Cambridge
  N1R 6R1 · 99 Regina St. S. Waterloo N2J 4V3. A home inspection is set up if you qualify.
  Repairs must start within 120 days of approval.
- **⚠ DEADLINE CONTRADICTION — three different dates across two first-party sources, one of them
  inside a single PDF.** Do not ship a single deadline without confirming by phone.
  - Web page: "To receive a loan this year you will need to apply **before December 1**."
  - Fact sheet **page 1**: "Households must apply **before November 15, 2026** and have a signed
    agreement by December 15, 2026 to participate in the 2026 O.R. program".
  - Fact sheet **page 2**: "Please Note: Deadline to submit application is **December 1, 2026**."
  Also from p1: "funding for 2026 will be available starting **after April 1, 2026** once
  confirmed by the province", and placement is "**first come first serve**" on the O.R. List.
- **⚠ Address discrepancy:** the web page gives the Cambridge drop-off as 150 Main St., Cambridge
  **N1R 6R1**; Phase A recorded the Cambridge Welcome Space at 150 Main St. **N1R 6P9**. Same
  street address, two postal codes across two Region pages. Flagged, not resolved.
- **URLs:**
  - Parent `https://www.regionofwaterloo.ca/programs-and-services/employment-and-financial-supports/financial-support-for-renters-and-homeowners/` — **LOADED-OK** (200)
  - Child `…/funding-for-home-repairs/` — **LOADED-OK** (200)
  - Fact sheet `https://www.regionofwaterloo.ca/media/z4lmvbaj/docs_admin-4195350-v3-or_ontario_renovates_-_fact_sheet.pdf` — **LOADED-OK** (200, 293,142 bytes, 7 pages, extracted with pypdf)
  - Application form `https://www.regionofwaterloo.ca/media/5ipavyaj/docs_admin-4195364-v2-or_ontario_renovates_application_form_.pdf` — **LOADED-OK** (200, 361,070 bytes)
  - `…/employment-and-financial-supports/housing-assistance/` — **LOADED-OK** (200) but is a
    duplicate/alias of the "Financial Support for Renters and Homeowners" landing page. **It is
    NOT in the Region's sitemap** — found only by enumerating nav `href`s out of raw HTML.
- **Contact:** 519-575-4821 (Ontario Renovates direct, from the fact sheet) · 519-575-4400
  (general, from the web page) · OntarioRenovates@regionofwaterloo.ca · fax 519-575-4026 ·
  99 Regina St. S., 4th Floor, Waterloo ON N2J 4V6.
- **Currency evidence:** the fact sheet's own header — "**Document Number: 4195350 Version: 3 /
  2026-05-22**" — plus a 2026 income table and 2026 programme dates. Strong.
- **Confidence:** **HIGH.**
- **Modality + provenance:** Region sitemap → `financial-support-for-renters-and-homeowners`
  section → PDF fact sheet linked off the service page. The dollar amounts, the ODSP/OW income
  bypass, the $5,000 non-repayable grant portion and the death-of-owner default clause appear
  **only in the PDF**, not on the web page.
- **Already carried?** grep pending / recorded in the hunt file.

---

## SILO 1 — ONTARIO WORKS / SOCIAL SERVICES DISCRETIONARY LAYER

### Region of Waterloo — discretionary dental benefits for OW **and ODSP** recipients (and for people on NEITHER)
- **What it is:** Region-funded dental coverage layered on top of the provincial/federal plans —
  including **an emergency dental benefit for people who are NOT on social assistance at all**.
- **Who runs it:** Region of Waterloo — jointly Public Health (Dental) and Community Services.
  Regional tier, funded as an Ontario Works **discretionary benefit**.
- **Which municipalities:** all seven ("If you live in the **Waterloo Region**…").
- **⚠ WHERE IT WAS HIDING — this is the accordion trap, confirmed:** all of the content below sits
  in **collapsed accordions 7 and 8 of 8** on the Access Dental Care page. The visible page is a
  generic "how to find a dentist" page. Rendered-text extraction of the top of the page finds none
  of it. It is present in the raw HTML.
- **Disability hook / the three benefits, quoted verbatim:**
  1. **ODSP recipients get a Region-funded top-up the province does not give them:** "Ontario
     Disability Support Program (ODSP) recipients and their spouse 18 years of age or older are
     eligible for dental coverage, managed by the province of Ontario. **In Waterloo Region, ODSP
     recipients may also be eligible for discretionary benefits including dentures and root canals
     (with pre-approvals).**"
  2. **Dependent ADULT children of an ODSP recipient — the group that usually falls through:**
     "Dependent children under the age of 18 will be automatically enrolled in the Healthy Smiles
     Ontario Program. **Dependent adult children may be eligible for temporary emergency dental
     coverage through Ontario Works** (call 519-575-4400 ext. 5010 to verify eligibility)."
  3. **A discretionary benefit for people on NO assistance at all:** "**If you are not eligible for
     assistance and are experiencing a dental emergency, you may be eligible for temporary
     emergency dental coverage through discretionary benefits**; to determine your eligibility,
     please call Community Services at **519-883-2100 (option 1)**." (This sentence appears twice —
     once in the OW accordion, once in the ODSP accordion.)
- **OW emergency dental scope, as published:** "If you're 18 or older and not registered for the
  CDCP, you can still get emergency dental care through OW… Services may include: A dental exam ·
  A few x-rays · **Up to 3 fillings or 4 tooth removals** · Some extra services like dentures or
  root canals may be covered if you get pre-approval."
- **Stacking rule (a fact families will not know):** "If you live in the Waterloo Region and are
  signed up for CDCP, **you can use both CDCP and OW dental benefits together. This means most of
  your dental care could be fully covered.**" Practical steps published: find a CDCP dentist, tell
  the office you have both, bring the CDCP card **and** proof of OW (paper OW dental card or
  MyBenefits).
- **Ages:** OW emergency dental "18 or older"; HSO auto-enrolment under 18; ODSP recipient +
  spouse 18+; dependent adult children (no ceiling stated).
- **Cost / value:** free to the recipient; dollar amounts not published on the page.
- **How to apply:**
  - Existing OW client, dental question → **519-575-4400 ext. 5010**
  - Existing ODSP client, denture/root-canal question → **519-575-4400 ext. 5010**
  - Existing ODSP client, general dental coverage → **Accerta 1-800-505-7430** (ODSP, option 1)
  - Not on assistance, dental emergency → **Community Services 519-883-2100 (option 1)**
  - Child with toothache/infection not yet on HSO → 519-575-4400 ext. 5010 for a free screening
    with a Registered Dental Hygienist at a screening site
- **URLs:** `https://www.regionofwaterloo.ca/programs-and-services/public-health/dental-health/access-dental-care/` — **LOADED-OK** (200, 239,604 bytes; content in accordions 7–8). Parent `…/public-health/dental-health/` — **LOADED-OK** (200).
- **Contact:** as above; TTY 519-575-4608.
- **Currency evidence:** the page discusses the **Canadian Dental Care Plan** including the
  under-18 expansion and the OW↔CDCP stacking rule — CDCP is a 2024–25 rollout, so this text has
  been maintained recently. Booking link is a live CognisantMD Ocean intake.
- **Confidence:** **HIGH** for the existence and the routing; **MEDIUM** for the exact scope of the
  ODSP discretionary top-up (no amounts or frequency published).
- **Modality + provenance:** Region sitemap → Public Health → Dental Health → Access Dental Care;
  the substance found by grepping raw HTML for collapsed accordion content.
- **Already carried?** `grep -ic "Ontario Renovates\|discretionary benefit\|Waterloo"` on
  `data/programs.csv` + `data/local_resources.csv` — no Waterloo discretionary-benefit row exists.
  Carried discretionary-benefit rows are Simcoe's (`prog_simcoe_discretionary_benefits`) and
  Hamilton's. **New.**

### Ontario Works health and other benefits (Region of Waterloo, as the Region itself lists them)
- **What it is:** the Region's own published list of the benefits an OW recipient may get beyond
  the monthly cheque.
- **Verbatim list** (from "After Applying for Ontario Works"): "Starting a job or training · Items
  you need for work (safety boots, for example) · **Drugs and medical supplies** · **Travel to
  medical appointments** · **Eye care** · **Diabetic supplies, surgical supplies and dressings** ·
  **A special diet** · **Mobility or hearing aids**".
- **Why it matters:** this is first-party confirmation that Waterloo funds **medical
  transportation**, **diabetic and surgical supplies** and **mobility/hearing aids** — four of the
  highest-value discretionary items — even though the Region publishes **no amounts and no
  schedule** anywhere on its website. See "Unsettled" for what I could and could not get.
- **How to apply:** through your caseworker / MyBenefits. Intake **519-883-2100 option 1**.
- **URL:** `…/employment-and-financial-supports/ontario-works/after-applying-for-ontario-works/` — **LOADED-OK** (200).
- **Also on that page (currency evidence, and a real operational fact):** overpayment repayment
  rules changed — "This is a **new requirement for files that are closed anytime after May 2025**",
  after which outstanding overpayments transfer to MCCSS for collection. Repayment payee name for
  online banking is "**Waterloo Region Social Services**", using the SAMS ID as account number.
- **Confidence:** **HIGH** for the list; the amounts are **not** published.
- **Already carried?** No Waterloo OW-benefit row. **New.**

### Curbside Waste Support — Assisted Waste Collection Service **and** Medical Exemption Program
- **What it is:** two Region programs — staff bring your carts to the curb if a disability stops
  you doing it, and 30 free garbage bag tags a year if a medical condition creates extra garbage.
- **Who runs it:** Region of Waterloo, Waste Management (regional tier).
- **Which municipalities:** "available to eligible households that **receive municipal curbside
  waste collection**" — Region-wide, but this phrasing is the limit, so rural properties on private
  collection are outside it.
- **Disability hook (verbatim):** "The Region of Waterloo's **Assisted Waste Collection Service is
  for residents living with a disability or physical limitation** who need assistance placing the
  Region-issued black garbage and green organics carts to the curb for collection **and do not have
  someone available to help them**." And: "The Region of Waterloo's **Medical Exemption Program is
  for residents who have medical needs that create extra garbage (such as packaging, incontinence
  products, or unrecyclable medical waste)**."
- **⚠ The "and do not have someone available to help them" clause is a real eligibility filter** —
  a disabled person living with an able-bodied family member does not qualify on the face of it.
- **Ages:** none stated — no age condition at all.
- **Cost / value:** free. Medical Exemption = **30 garbage bag tags per year at no charge**;
  extra bags must be tagged and placed beside the cart.
- **What is explicitly NOT included:** "does not include emptying indoor containers into carts,
  moving carts from anywhere other than the agreed upon set-out location, or collecting waste
  outside your regular schedule. **Collection staff will not enter homes or garages.**" Not
  collected: recycling (that is **Circular Materials**, a different body), yard waste, bulky/large
  metal items.
- **How to apply:** (1) get a **Medical Professional Confirmation** form signed; (2) submit the
  online application, or call the Service First Contact Centre **519-575-4400**.
  **Who may sign the confirmation is unusually wide and worth carrying verbatim:** "a physician,
  surgeon, osteopath, registered nurse, licensed practical nurse, **home care aide**, midwife,
  **occupational therapist**, pharmacist, physiotherapist, chiropractor, acupuncturist,
  optometrist/ophthalmologist or **social worker**."
  Review "typically within 5 business days"; site visit for Assisted Waste Collection to agree a
  set-out location; tags mailed for Medical Exemption.
  **Annual renewal required — but "No Medical Professional Confirmation is required for renewals."**
  Winter service continues, but the path from the set-out location to the curb must be kept clear
  of snow and ice by the household.
- **URLs:**
  - `https://www.regionofwaterloo.ca/programs-and-services/garbage-and-organics/garbage/curbside-waste-support/` — **LOADED-OK** (200, 241,097 bytes)
  - The nav link `…/garbage-and-recycling/garbage/medical-waste-disposal/` **301-redirects** to it
    (`curl -L` followed; the un-followed body would have been the redirect page).
  - Application form host: `https://forms.regionofwaterloo.ca/Waste-Management/Assisted-Waste-and-Medical-Exemption` — a **separate forms host not in the sitemap**.
  - Medical Professional Confirmation PDFs: `/media/5b0jjjno/both-medical-services.pdf` (both
    programs) · `/media/mjymwws1/medical-professional-confirmation-form-medical-exemption.pdf` ·
    `/media/vmnj543x/_assisted_waste_collection.pdf`
- **Contact:** wastesupport@regionofwaterloo.ca · Service First Contact Centre 519-575-4400.
- **Currency evidence:** the page links a **"NEW-2026"** resource path
  (`/en/living-here/resources/Waste-Management/NEW-2026/Curbside-Waste-Support-Programs--Medical_Exemption__Assisted_Waste_Collection.pdf`)
  and references Circular Materials, which took over Ontario residential recycling in 2023–25.
- **Confidence:** **HIGH.**
- **Modality + provenance:** found only via the **nav `href` list**, not the sitemap — the sitemap
  carries no `curbside-waste-support` URL. Linked from `/programs-and-services/accessibility-supports/`.
- **Already carried?** No Waterloo waste-support row. **New.**

### Community Housing Access Centre (CHAC) — the RGI / community-housing registry for Waterloo Region
- **What it is:** the Region's single centralized wait list for all subsidized rental housing and
  co-operatives in Waterloo Region — one application, one list, ~5,600 units.
- **Who runs it:** Region of Waterloo, Housing Services (regional tier), under the **Housing
  Services Act, 2011**.
- **Which municipalities:** all seven, **but the income limits are NOT uniform across them** — see
  below. This is the single most important housing fact for the four townships.
- **Catchment (source's words):** "It is the Region of Waterloo's role to administer and fund
  subsidized housing **throughout Waterloo Region** for individuals, families and seniors with
  low-to moderate-incomes." And the honest caveat, in the Region's own words: "The number of
  people in need of subsidized housing exceeds the number of units available, meaning that
  **wait times for an applicant to receive housing are significant**."
- **⚠ Annual Household Income Limits, effective January 1 2026 — SPLIT BY MUNICIPALITY:**

  | Unit type | **Wellesley, Wilmot Township** | **Kitchener, Waterloo, Cambridge, North Dumfries, Woolwich Township** |
  |---|---|---|
  | Bachelor | $34,500 | $41,500 |
  | 1 Bedroom | $44,000 | $56,000 |
  | 2 Bedrooms | $56,000 | $65,500 |
  | 3 Bedrooms | **$42,000** | $71,000 |
  | 4+ Bedrooms | $50,000 | $83,500 |

  **⚠ Published anomaly, left as found:** in the Wellesley/Wilmot column the **3-bedroom limit
  ($42,000) is LOWER than the 2-bedroom limit ($56,000)**. Transcribed verbatim from the live
  page. It may be a genuine provincial HIL artifact or a typo on the Region's page; **do not
  silently "fix" it** — flag it for a verifier to confirm by phone.
  Asset limits, effective July 1 2023: **single $75,000 · more than one person $100,000**.
- **Disability hooks (each quoted):**
  1. **Accessible units need a separate medical form:** "If you need a **wheelchair accessible
     unit**, also fill out the **Medical Form** and submit it with your application."
     (`/media/umvf1lu5/rowcas-form-f014-medical-form.pdf`)
  2. **Terminally ill special priority:** "If you or someone you live with has been **medically
     diagnosed with a terminal illness and have a life expectancy of two years or less**, you can
     apply for terminally ill status" — requires the affordable housing application, the
     **Request for Terminally Ill Priority** form and the **Medical Form**.
  3. **Homeless status covers hospital / treatment-facility discharge** — the clause a family
     arranging a discharge will need: "Are **waiting to get out of hospital or another treatment
     facility**, cannot return to your previous residence, and will not be released until you find
     suitable housing." (Request for Homeless Status form, `rowcas-form-f009`.)
  4. **Request for Additional Bedroom Form** (`rowcas-form-f027`) exists as a standing form — the
     usual route for a bedroom for medical equipment or an overnight attendant. **I did not open
     this PDF; its eligibility prose is unverified.**
  Other special priorities (not disability-hooked, noted for completeness): victims of domestic
  violence, victims of human trafficking, over-housed households, Escaping Violence local status,
  Separated Families local status (children in the care of Family and Children's Services of
  Waterloo Region).
- **Ages:** "At least one person living with you is **16 years of age or older and can live on
  their own**." No upper limit.
- **Other eligibility:** citizen / PR claim / refugee claimant; no removal order; no arrears to a
  housing provider (or an approved repayment agreement); no housing-assistance-fraud conviction;
  do not already own a year-round home.
- **How to apply — three routes:**
  1. **Community Housing Applicant Portal** — `https://waterloo.arcori-istcl.com/waitlist`
     (a third-party host, not a regionofwaterloo.ca URL). Needs a valid email and internet.
  2. **In person at a Welcome Space** (Cambridge / Kitchener / Waterloo only — see silo 7).
  3. **Paper**: print the Affordable Housing Application
     (`/media/zwcex41w/rowcas-form-f001-affordable-housing-application-form.pdf`) and email
     housingapplication@regionofwaterloo.ca or drop it at a Welcome Space.
  **The paper route matters disproportionately here** — Phase A established that Woolwich and
  Wellesley contain a substantial Old Order Mennonite population where "apply online" is not a
  neutral instruction, and there is no Welcome Space in any township.
- **URLs (all LOADED-OK, 200):** `…/housing-and-shelter/apply-for-community-housing/` (286,911
  bytes) · `…/apply-for-community-housing/living-in-community-housing/` · `…/housing-and-shelter/`
  · `…/help-to-find-and-keep-a-home/` · catalogue `https://housingcatalogue.regionofwaterloo.ca/`
  · portal `https://waterloo.arcori-istcl.com/waitlist` · forms host
  `https://forms.regionofwaterloo.ca/External/Community-Services/Housing/Housing-Services-Contact-Form`
- **Contact:** **519-575-4400** · housingapplication@regionofwaterloo.ca · in person at a
  Welcome Space.
- **Currency evidence:** income limits stamped "**effective January 1, 2026**"; asset limits
  "effective July 1, 2023"; Building Selection Form **Version 12** (non-senior) / **Version 10**
  (senior); a portal user guide at document version v4.
- **Confidence:** **HIGH.**
- **Modality + provenance:** Region sitemap → Housing and Shelter. The special-priority and
  rent-assistance detail is inside **collapsed accordions** and is not in the visible page flow.
- **Already carried?** No Waterloo housing rows in `data/`. **New.**


### Request for Additional Bedroom (community housing) — the disability route to a bigger unit
**Found by opening the PDF, not the web page — the criteria appear nowhere on the site.**
`/media/oe1no1kg/rowcas-form-f027-request-for-additional-bedroom-form.pdf` — **LOADED-OK**
(200, 218,010 bytes; **Document Number 4391298, Version 2**).
It is addressed to the **clinician**, not the applicant ("Your patient has applied…"), and it
publishes three exhaustive grounds, verbatim:

1. "The applicant or their spouse requires a separate bedroom because of a **significant
   disability or diagnosed chronic (long-term) and serious medical condition, with symptoms that
   do not go away - no periodic relapse or remission**. (**This does not include conditions like
   sleep apnea, snoring, restless leg syndrome, insomnia or frequent urination**)"
2. "An additional bedroom is required to **store life sustaining assistive devices or medical
   equipment** required due to a significant disability or a diagnosed chronic … condition.
   (**This does not include exercise equipment or mobility aids, such as scooters used outside
   the unit.**)"
3. "To accommodate a **caregiver, who will reside with the household full time** for the purpose of
   providing required daily and/or overnight support services to a member of the household with a
   significant disability or a diagnosed chronic … condition. (**Note: The caregiver cannot be a
   relative and will not be included on the lease/occupancy agreement.**)"

⚠ **Three eligibility facts a family would otherwise learn only on refusal:**
- the condition must be **non-remitting** — a relapsing-remitting condition (MS, many mental-health
  and autoimmune diagnoses) is excluded on the face of the form;
- **mobility aids used outside the unit — scooters — are explicitly excluded** from the
  equipment-storage ground, which is the ground most families would assume covers them;
- **the live-in caregiver cannot be a relative.** A family member providing overnight care does
  not qualify the household for the extra bedroom.
The form also asks whether the extra bedroom is "such an absolute necessity that the lack of the
additional bedroom would result in **extreme hardship**" — the standard applied.
Collected under the **Housing Services Act, 2011**.
**Contact on the form:** Community Housing Access Centre, **519-575-4400**, TTY **519-575-4608**,
housingapplication@regionofwaterloo.ca, **20 Weber St E, Kitchener N2H 1C3**, and the short URL
**www.regionofwaterloo.ca/chac**.
**Confidence: HIGH.** **Already carried?** New.

### Canada-Ontario Housing Benefit (COHB) — Region of Waterloo local administration
- **What it is:** a **portable** monthly rent benefit usable anywhere in Ontario, provincially
  administered but with the Region processing applications for Waterloo Region residents.
- **The disability hook, verbatim** — the Region publishes the priority-group list and disability
  is a named group: "**Persons with disabilities requiring modified units**" (alongside persons
  experiencing homelessness, persons at risk of homelessness, survivors of domestic violence and
  human trafficking, seniors, Indigenous persons, young adults, newcomers).
- **Which municipalities:** all seven. "The Region of Waterloo will process applications for those
  applicants living in the Region."
- **⚠ Closed process — this is the fact that changes the advice:** "This is a **closed application
  process and is offered through invitation**." You cannot apply directly; you must already be on
  the CHAC centralized waiting list and be contacted by Region staff or an eligible Community
  Partner. **So the actionable advice for a Waterloo family is: get onto the CHAC list, because
  the CHAC list is the only door to COHB.**
- **Value / formula, as published:** "Monthly Portable Housing Benefit = (greater of AMR x 80% or
  shelter costs, up to 100% of AMR) – (AFNI x 30%) / 12". AMR = CMHC average market rent for
  Kitchener-Cambridge-Waterloo (Rental Market Report table 1.1.2).
  **AFNI excludes net RDSP payments and net monthly OW or ODSP payments** — a materially
  favourable rule for a disabled applicant, quoted: "It also excludes net **Registered Disability
  Savings Plan (RDSP)** payments and net monthly Ontario Works (OW) or Ontario Disability Support
  Program (ODSP) payments."
- **⚠ The trade-off a family must be told about:** "applicants must agree to be **removed from the
  Centralized Waiting List**"; "Households **cannot** receive COHB and Rent-Geared-to-Income (RGI)
  housing or any other form of housing benefit at the same time." Taking COHB closes the RGI
  application permanently.
- **⚠ Sunset date:** "**The COHB program ends on March 31, 2029.** Two years before COHB ends,
  households will be contacted to consider its options."
- **⚠ Renewal deadlines — hard, and irreversible:** renewal mailed by the Province **every year in
  May**, "due back by **June 30th** to prevent a disruption in payments", final deadline
  **September 1**; all household members over 17 must file a federal income tax return.
  "Households who do not return their annual renewal application or file their federal income tax
  return by the September 1st deadline will **no longer be eligible** for the COHB program.
  **Reinstatement into the program is not permitted**, as per Provincial program guidelines."
- **Review trigger:** "If your income decreases by more than 20 percent during the year, you may
  **request a review from the Ministry of Finance**."
- **Contact after approval:** Province's Information Centre **1-888-544-5101**, TTY
  **1-800-263-7776**. Approval letters come from the **Ontario Ministry of Finance**, not the Region.
- **URLs:** the COHB content is in **accordion 1 of the "Other affordable housing rental
  assistance" block** on `…/apply-for-community-housing/` — **LOADED-OK**. Legislative reference
  the Region cites: `https://www.ontario.ca/laws/regulation/r22242`.
- **Currency evidence:** names the 2029 sunset and the current renewal cycle.
- **Confidence:** **HIGH.**
- **Already carried?** No Waterloo COHB row. (COHB itself may be carried as a provincial program —
  what is new here is **the Waterloo local administration, the invitation-only mechanic and the
  CHAC-list precondition**.) Flagged for the verifier to check against any carried COHB row.

### Building Better Futures Program (BBFP) rent assistance — noted, NOT disability-hooked
Region-run portable rent assistance for **200 households**, portable within Waterloo Region,
explicitly targeted at **racialized families** ("This is why the Region created a new Rent
Assistance Program to make housing more affordable for racialized families"). Closed/referral
process through local agencies and the CHAC waitlist. **No disability hook** — recording it as
routing knowledge, not as a row, per the scope rule. Same removal-from-RGI-list trade-off as COHB.

### Emergency rent assistance / eviction prevention — the actual route
- **The Region's published route** (from "Help Paying Rent"): OW/ODSP recipients "should contact
  their caseworker … to see if any additional funding is available through Social Assistance
  programs"; everyone else "may be eligible for **emergency funding administered by Ontario
  Works**" — call **Ontario Works Intake 519-883-2100, Option 1**, and **"ask to be assessed for
  emergency rent assistance"** (the page says to use that phrase), or apply online for provincial
  Emergency Assistance.
- **Eligibility, verbatim:** "You have low income and are at-risk of eviction or homelessness; You
  are **16 years of age or older**; You live in Waterloo Region; and Your rent is sustainable for
  you over the long term." **No disability hook** in the eligibility itself — but the caseworker
  route is ODSP-specific, so it is the operative path for a disabled tenant.
- **The delivery partner:** **Starling Community Services** (Housing) — 35 Dickson Street,
  Cambridge and 41 Weber Street West, Kitchener · **519-749-2450** ·
  `https://starlingcs.ca/housing`. The Region names it as the body a household is referred to
  "once Ontario Works eligibility is determined."
  **Already carried?** `grep -ic "Starling"` and `"Lutherwood"` on both CSVs → **0 and 0. New.**
  (Starling is the former Lutherwood; the repo carries neither name.)
- **URL:** `…/financial-support-for-renters-and-homeowners/help-paying-rent/` — **LOADED-OK**.
- **Confidence:** HIGH for the routing.

### Waterloo Region Energy Assistance Program (WREAP) — Region-funded utility arrears grant
- **What it is:** a one-time grant for households behind on electricity bills, funded through
  **Ontario Works** and by local utilities through LEAP.
- **Who runs it:** Region of Waterloo (Ontario Works) with **Enova Power Corp.** and
  **GrandBridge Energy** (regional tier + local utilities).
- **Income eligibility, verbatim after-tax household income:** "Less than **$38,000** · **$38,001
  to $54,000** if two or more people live in the household · **$54,001 to $65,000** if three or
  more people live in the household · **$65,001 to $71,000** if five or more people live in the
  household."
- **Disability hook:** none in WREAP's own test — it is income-based. **In scope only as routing
  knowledge**, EXCEPT that the same page carries the ODSP/OW-specific route into the **Ontario
  Electricity Support Program**: "Speak to your **Ontario Works or Ontario Disability Support
  Program caseworker** to apply for the Ontario Electricity Support Program."
- **Precondition:** "Before applying for WREAP, you will need to **talk to your utility provider
  about a payment plan** for your bill."
- **How to apply:** **519-883-2100 option 1**, or drop in to a Welcome Space. Bring SIN, health
  card number, banking info, assets/income info, rent or mortgage amount. If you have neither a
  health card nor a SIN the page routes you to **Healthcaring KW Outreach Services**
  (`https://healthcaringkw.org/outreach-services`).
- **Kitchener Utilities customers are handled differently:** for the gas/heating LEAP grant,
  Union/Enbridge customers call 1-855-487-5327, but "**If you are a Kitchener Utilities customer,
  please call 519-883-2100**" — a municipality-specific fork.
- **URL:** `…/financial-support-for-renters-and-homeowners/utility-bill-help/` — **LOADED-OK**.
- **Confidence:** HIGH. **Already carried?** grep "WREAP" / "Energy Assistance" → **0 / 0. New.**

---

## SILO 4 — THE RESIDENTIAL-CARE / DOMICILIARY-HOSTEL CLASS

### VERDICT: Waterloo does **not** publish a domiciliary-hostel / residential-care per-diem programme under that name. The class exists here as the Region's **Supportive Housing** stream — and it is gated on **homelessness history, not disability.**

### Supportive Housing (onsite support) — Region of Waterloo
- **What it is:** affordable housing with onsite support staff, including **"private and
  semi-private bedrooms in residential homes or retirement homes"** — i.e. the supervised
  residential setting that the domiciliary-hostel class describes, run under a different name.
- **Who runs it:** "Funded through the **Ministry of Municipal Affairs and Housing** and
  administered by the **Region of Waterloo**." Delivered by contracted providers.
- **What the settings actually are, verbatim:** "Providers offer a mix of bachelor, one-bedroom,
  two-bedroom, and three-bedroom units in apartment buildings, or **private and semi-private
  bedrooms in residential homes or retirement homes**. The program serves a broad range of people
  including individuals, couples, youth, and families with some buildings serving men only, women
  only, and older adults."
- **Supports offered, verbatim:** "In addition to housing support coordination, all providers offer
  social and recreational activities. Providers may also offer additional supports such as
  **independent living skills, medication management, food support, peer support, and retirement
  setting supports**."
- **⚠ The honest caveat the Region publishes about staffing:** "Buildings are typically
  **single-staffed and staff may not always be present onsite** (e.g., out at appointments,
  meeting with other tenants, on-call)." This is NOT 24-hour supervised care and a family should
  not be told it is.
- **⚠ The eligibility is the finding — there is NO disability hook:** "To be eligible for housing
  support, you must have: **Currently living without permanent housing** · **Lived in Waterloo
  Region for at least one year** (now or in the past) · A need for support to help you stay housed
  (determined using an assessment tool) · Given consent to be added to the wait list."
  **A disabled person who is housed does not qualify**, however great their support need. The
  Region also states the boundary explicitly: "This support is **not** specialized mental health
  support, crisis support, therapeutic counselling, or medical support."
- **Ages:** none stated. Serves "individuals, couples, **youth**, and families".
- **How to apply:** through **PATHS — Prioritized Access to Housing Support**, the Region's
  coordinated-access process. "Applicants on the PATHS list are organized based on priority;
  people who have the **highest support needs and the longest experience of homelessness** are
  first to be offered housing support." And the Region's own warning: "**Immediate access to
  supportive housing is not available through PATHS. There is more need for these supports than
  resources available.**" Front door in practice: a **Starling Housing Services Resource Centre**
  in Kitchener or Cambridge.
- **The sibling programme — Portable Home-Based Support (mobile):** housing support coordination
  in the private rental market, "**a ratio of approximately 10 people to each support worker**",
  "**Support is not available 24/7**", "shorter-term support of **three to six months** or
  longer-term support of **12 to 18 months**". Explicit **Housing First** principles: "Immediate
  access to housing with no readiness conditions; Consumer choice and self-determination; Recovery
  orientation; Individualized and person-driven supports; Social community Integration."
- **URLs:** `…/housing-and-shelter/help-to-find-and-keep-a-home/housing-support-programs/` —
  **LOADED-OK** (200) · `…/help-to-find-and-keep-a-home/` — **LOADED-OK** (200).
- **Confidence:** **HIGH** for the description; **HIGH** for the absence of a disability hook.
- **⚠ Unsettled:** the Region publishes **no list of Supportive Housing providers or buildings**.
  A verifier will need to ask for it. Same for whether an OW/ODSP **personal-needs allowance** is
  paid to residents of these settings (the CHPI mechanism) — nothing on the Region's site.
- **Already carried?** No Waterloo supportive-housing row. **New.**

### The Region's own signposts for disability-specific supportive housing (its "Other options" list)
The housing-support page routes people with a disability **off** the Region's own programmes and
out to five named bodies. All five checked; **none is carried in `data/`.**

| Body | Region's label | Domain probe |
|---|---|---|
| **Independent Living Waterloo Region** | "Physical disability" | ⚠ Region links `http://www.ilcwr.org/` — that **301-redirects to `https://ilwr.ca/`**, title "Independent Living Waterloo Region \| Living life. Your way." **The organisation has rebranded and moved domain; the Region's live page still carries the old one.** (200, 17,803 bytes.) |
| **Traverse Independence** | "Physical disability … (acquired brain injury)" | `https://www.traverseindependence.ca/` — **200**, 84,238 bytes, title "Home \| Traverse Independence" |
| **DeafBlind Ontario** | "Physical disability" | listed; provincial body, catchment includes Waterloo |
| **DSO Central West** | "Developmental disability" | already carried as `loc_dsocwr` |
| **Here 24/7** | "Mental health and addictions" | `https://here247.ca/` — **200**, title carries the number **1-844-437-3247 (HERE247)**. This is the region's single mental-health/addictions central access line. |
| **Sunnyside Supportive Housing / Ontario Health atHome** | "Older adults/retirement" | see silo 6 |

**Already carried?** `grep -ih` on both CSVs: Independent Living Centre of Waterloo **0** ·
ilcwr **0** · Traverse Independence **0** · DeafBlind Ontario **0** · Here 24/7 **0** ·
here247 **0**. **All new.**

---

## SILO 6 — LONG-TERM CARE AND COMMUNITY SUPPORT

### Homemaking Support Services Program (HSSP) — Region of Waterloo
### ⚠ THE URL-PATH TRAP, LIVE: this sits under `/seniors-and-long-term-care/` and has **NO AGE CONDITION AT ALL**.
- **What it is:** the Region funds agencies to send workers into the home for light housekeeping,
  meal planning and preparation, and laundry, so a person can keep living independently.
- **Who runs it:** Region of Waterloo (regional tier), delivered by funded agencies.
  "This program is **fully funded through the Ministry of Health and the Region of Waterloo**."
- **Which municipalities:** all seven — "Live in Waterloo Region".
- **Disability hook — the whole eligibility list, verbatim, with no age term in it:**
  "You may qualify for this program if you: **Live in Waterloo Region** · **Meet the financial
  criteria (low income/social support)** · **Have significant functional impairments that affect
  your ability to complete homemaking tasks** · **Need help at home due to illness, recovery from
  injury, aging, or disability**."
  A second Region page states it slightly differently: "Need help in your home because you are
  ill, recovering from an illness or injury, are elderly **or have a disability**." Either way,
  **disability is a named qualifying route and age is not a gate.**
- **Ages:** **none published.** In scope for the project's 0–65 population despite the seniors URL.
- **Cost:** free (fully funded), but "Once you reach the top of the waitlist, **full disclosure of
  financial and health information is required to confirm eligibility**."
- **⚠ THE WAIT LIST — and two Region pages give DIFFERENT numbers:**
  - `…/community-programs-for-older-adults/homemaking-support/`: "The waitlist is currently
    **approximately 2–3 years**, except under special circumstances."
  - `…/housing-and-shelter/help-to-find-and-keep-a-home/`: "this program has a wait list of about
    **three to four years**, with the exception of special circumstances."
  Both live, both first-party, both Region of Waterloo. **Do not ship a single number.** Also the
  service lists differ: the second page adds **"Grocery shopping"**, which the first omits.
- **Crisis Cleans — a separate, faster stream most families will never hear of:** "Crisis cleans
  may be considered when there is a **serious and immediate threat to a household's safety and/or
  housing stability (e.g., severe unsanitary conditions, infestation, or hoarding)**." This is the
  route that bypasses the multi-year homemaking waitlist in an emergency.
- **How to apply:** via **Caredove** online booking, or call the **Homemaking Coordinator at
  519-893-8494 extension 6342** (a coordinator visits the home to assess needs, income and
  expenses including spouse and dependants).
  - Homemaking: `https://www.caredove.com/regionofwaterloocommunityservices/service/detail/sid/4224`
  - **Crisis clean: a DIFFERENT Caredove org —**
    `https://www.caredove.com/wwcss/service/detail/sid/29749`
  - ⚠ Both Caredove links are published on the Region's page carrying a
    **`?utm_source=chatgpt.com` query parameter**. Recorded as found; strip the parameter before
    shipping a URL. (It suggests the links were pasted from an LLM answer into the Region's CMS —
    worth a verifier's eye on whether the destinations are the intended ones.)
- **URLs:** `…/seniors-and-long-term-care/community-programs-for-older-adults/homemaking-support/`
  — **LOADED-OK** (200). Note the site ALSO serves this at
  `/programs-and-services/long-term-care/community-programs-for-older-adults/homemaking-support/`
  (the nav's path) — **a second live path for the same page, not in the sitemap.**
- **Currency evidence:** live Caredove booking endpoints; the page states current waitlist length.
- **Confidence:** **HIGH** for existence and eligibility; **LOW** for the waitlist number, because
  the Region contradicts itself.
- **Already carried?** grep "Caredove" → 1 hit, an Orillia meals row. No Waterloo row. **New.**

### Sunnyside Home — the Region's municipal long-term care home
- **What it is:** "a fully accredited long-term care home **owned and operated by the Region of
  Waterloo**" — **263 residents**, 247 Franklin St North, Kitchener (Stanley Park), on a transit
  route near Hwy 7/8.
- **Which municipalities:** the Region operates **exactly one** LTC home, in Kitchener. There is no
  Region-run LTC bed in Cambridge or in any township.
- **Included in the rate:** nursing and personal care · medical services · recreation programming ·
  **physio and occupational therapy** · dietetics and food services · laundry · **support from
  registered Social Workers** · spiritual and religious care · housekeeping · banking and
  administrative services.
- **⚠ Charged EXTRA (the list a family budgets wrongly):** haircuts and styling · phone, cable TV
  and internet · **foot care** · registered massage therapy · community outings · **transportation
  to appointments**.
- **Room types:** private (one resident, private washroom) and basic (two residents, shared
  washroom). **Rates are set by the Province**, not the Region.
- **How to apply:** through **Ontario Health atHome** — the Region's page still calls it "Home and
  Community Care Support Services", the former name. Tours: 519-893-8494 ext. 6360.
  General/outbreak line: 519-893-8494 ext. 6868. Email sunnyside@regionofwaterloo.ca.
- **Ages:** none published. Ontario LTC is not age-gated, so an adult under 65 is not excluded —
  but this is an inference, not published.
- **URL:** `…/seniors-and-long-term-care/sunnyside-home-long-term-care/` — **LOADED-OK** (200).
- **Currency evidence:** live outbreak-status banner ("There are currently no active outbreaks at
  Sunnyside Home"), a sample menu PDF, a Medical Director's report page dated 2025.
- **Confidence:** **HIGH.**
- **Already carried?** grep "Sunnyside" → **0 in both CSVs. New.**

### Sunnyside Supported Living — 30 units, and a mental-health age exception
- **What it is:** a 30-unit one- and two-bedroom apartment building on the Sunnyside campus in
  Stanley Park, Kitchener, for people who need some assistance to live independently, with
  **24-hour on-site support available**.
- **⚠ The age rule is the finding:** "Are at least **60 years old, or 55 if you are receiving
  services for mental health**." So the 55–65 band **is in scope** for this project, but only on
  the mental-health route.
- **Other eligibility, verbatim:** valid health card · qualify for rent subsidy · "Need help with
  **personal care, laundry, meal preparation, medication reminders, housekeeping** or need
  **24-hour on-site support** to be available" · "Qualify for a rent geared to income housing
  through Waterloo Regional Housing."
- **Cost:** rent-subsidised — "the rent you pay would be **up to 30 percent of what you earn per
  month**. Services such as cable, telephone and the **emergency pendant system are extra**."
- **⚠ Two-door application:** you must apply BOTH to **Ontario Health @Home, 519-310-2222** (who
  determine whether you are eligible for the supports) AND to **Waterloo Region Housing** through
  the CHAC community-housing process (for the rent subsidy). Missing either door fails.
  Service questions: 519-893-8494 ext. 6057.
- **URL:** `…/community-programs-for-older-adults/sunnyside-supportive-living/` — **LOADED-OK**.
- **Confidence:** **HIGH.** **Already carried?** **New.**

### Also in the silo, recorded briefly
- **Sunnyside Wellness Centre** and **Dementia Programs and Services** — Region-run, on the
  Sunnyside campus. Pages loaded 200; not written up in full here (dementia programming skews 65+;
  a verifier should read the dementia page for any young-onset stream).
- **BridgeCare, 160 Hespeler Road, Cambridge** — 20-bed emergency shelter, and the only one with a
  medical filter: "Serves: All genders who are both experiencing homelessness and **have limited
  medical needs that cannot be supported in traditional shelter**". Wheelchair accessible, elevator,
  grab bars, fully accessible washroom. This is Waterloo's medical-respite shelter bed.
  Shelter intake lines: **adults 18+ First Connect 519-624-9133 (24/7)** · **families 519-749-2450
  (Mon–Fri 8:30–4:30) / 519-501-7947 after hours** · **youth 16–25: 519-749-1450 (24/7)**.
  The Region publishes an accessibility line for every funded shelter — a genuinely useful,
  rarely-published data set.

---

## SILO 7 — THE THREE WELCOME SPACES ARE ALL IN THE CITIES. WHAT DOES A TOWNSHIP RESIDENT DO?

### VERIFIED ABSENCE — and it is a strong one, established two ways
**Grain:** the Region of Waterloo's own website — the complete published sitemap
(`https://www.regionofwaterloo.ca/sitemap.xml`, 200, **1,245 URLs**) plus every Community Services
page I loaded (28 pages).
**Method:** (1) full sitemap enumeration, grepped for every township and township-settlement name;
(2) a raw-HTML grep for those names across all 28 fetched pages.

1. **Sitemap:** 26 of 1,245 URLs contain a township or township-settlement name. **Every single
   one** is water/wastewater (groundwater monitoring for Ayr, New Hamburg, Wellesley, Wilmot
   Centre; the Wellesley and Elmira master plans), road/bridge construction notices (Erb's Road,
   Hartman Bridge, Scheifele Bridge, West Montrose covered bridge, Shantz Station, Walker Road,
   Fountain Street), a library-branch consultation, or land development. **Not one is a Community
   Services, housing, child-care, Ontario Works or accessibility page.**
2. **Raw-HTML grep across all 28 fetched Region pages:** every page returns exactly **16** hits for
   township names — that is the **site-wide footer**, which lists all seven municipalities. The
   single exception is the community-housing page at **20**, and the four extra hits are the
   **Household Income Limits table**, where "Wellesley, Wilmot Township" is one column heading and
   the other five municipalities are the other. **In the Region's entire Community Services
   content, a township is named exactly once outside the footer, and it is to give it a LOWER
   income limit.**
3. A sitemap grep for `rural`, `mobile`, `outreach`, `township`, `satellite` returns nothing
   service-related — only two 2021 COVID mobile-vaccination news items and the same construction
   and library notices.

**So: the Region publishes no township outreach, no satellite office, no mobile Community Services
clinic and no township access point.** Three Welcome Spaces (150 Main St Cambridge N1R 6P9 ·
20 Weber St E Kitchener N2H 1C3 · 99 Regina St S Waterloo N2J 4V3), all Mon–Fri 9:00 a.m.–4:30 p.m.,
first floor, main entrance. They are the only in-person door for Ontario Works, **Child Care
Subsidy**, Employment Support and **Housing Services**.

### What a township resident actually does instead — assembled from what the Region itself publishes
1. **Phone 519-883-2100** (Community Services / OW Intake; option 1 for emergency assistance,
   WREAP and discretionary benefits). **TTY 519-575-4608.**
   ⚠ **The phone line is open a NARROWER window than the offices: "Monday to Friday from 9:00 a.m.
   to 3:00 p.m."** — 6 hours, against the city resident's 7.5 hours of walk-in. The remote option
   is the *shorter* one.
2. **Apply for Ontario Works online**, `https://www.sada.mcss.gov.on.ca/`, "available 24/7…
   It takes 20 to 30 minutes." The Region names this as "often the fastest way".
   **BUT** the Region also lists groups who **must** apply "at a local office by phone or in
   person" — and one of them is squarely relevant: "**Applying for discretionary benefits,
   including funeral applications**", plus under 18, temporary care of a child, and emergencies
   (homeless or eviction within seven days, health-related crisis, abuse, disaster).
   **⚠ So the highest-value benefits in this modality — the discretionary layer — are exactly the
   ones a township resident cannot get through the online door.** They must phone or travel.
3. **Community Housing Applicant Portal**, `https://waterloo.arcori-istcl.com/waitlist` — needs
   a valid email and internet.
4. **Paper / mail / fax / email** for Ontario Renovates (fax 519-575-4026; mail 99 Regina St S,
   4th Floor, Waterloo N2J 4V6) and for the affordable-housing application
   (housingapplication@regionofwaterloo.ca).
5. **Region of Waterloo Library branches exist in every township** — Phase A enumerated Ayr,
   Baden, New Hamburg, New Dundee, St. Clements, Wellesley, Linwood, Elmira, St. Jacobs, Breslau,
   Bloomingdale. The Welcome Spaces page links `https://www.rwlibrary.ca/` under "Helpful links".
   **But the Region does NOT designate any library branch as a Community Services access point** —
   no page says a branch can take an application or assess eligibility. Treat the branches as
   internet-and-printing access, not as a substitute front door. **This is the honest answer.**
6. **1-844-437-3247 (Here 24/7)** for mental health and addictions — a 24/7 phone door that is
   genuinely geography-neutral.

### ⚠ Why this compounds, for Phase B row-writing
Phase A established that (a) **Wellesley has no GRT fixed route at all** and **North Dumfries has
no GRT route to Ayr**, (b) Wilmot has one weekday-only route, and (c) Woolwich and Wellesley
contain a substantial Old Order Mennonite population where "apply online", "we'll email you the
form" and "call to book" are not neutral instructions. Add the Region's own structure and the
picture is: **the four townships have no local Community Services door, a shorter phone window
than the in-person window, no bus (or one weekday bus) to the nearest Welcome Space, and the
discretionary-benefit layer is phone-or-in-person only.** Do not write a township row that says
"visit a Welcome Space" without saying where the nearest one is and how you would get there.

**Confidence: HIGH** on the absence (two independent enumerations at a named grain, first-party
source). **What would refute it:** a phone call to 519-883-2100 establishing an unpublished rural
outreach schedule. I could not test that and did not phone.

---

## THE MCCSS DEVELOPMENTAL-SERVICES REGISTER FOR WATERLOO (per the coordinator's mid-task direction)

`https://www.dsontario.ca/funded-services` — **LOADED-OK** (200, 18,340 bytes). The county-by-county
agency lists ARE published on this single page, inside collapsed accordions, one block per DSO
region. Under **"DSO Central West Region" → "Waterloo Region:"** the register names **11 agencies**.
I probed every domain and greped every name against `data/`.

| # | Agency (register's own name) | Register's URL | Probe result | Already carried? |
|---|---|---|---|---|
| 1 | **Aldaview Services** | `tcmhomes.com/index.php` | **200** → `https://tcmhomes.com/`, title "**Tri-County Mennonite Homes** – Making Every Day Matter". ⚠ The register's label and the operator's brand differ — Aldaview is a TCM Homes service. TCM is based in **New Hamburg (Wilmot)** — the only one of the 11 headquartered in a township. | grep "Aldaview" **0** · "TCM Homes" **0** · "Tri-County Mennonite" **0**. **NEW** |
| 2 | Bob Rumball Canadian Centre of Excellence for the Deaf | `bobrumball.org` | provincial | **CARRIED** (`loc_bob_rumball_milton`, `loc_bob_rumball_toronto`) — ⚠ neither row's catchment names Waterloo. **Edit, not a new row.** |
| 3 | **Central West Specialized Developmental Services (CWSDS)** | `cwsds.ca` | — | **CARRIED** as `loc_cwsds_passport`. Phase A already flagged that its stored service area omits Waterloo. **Edit, not a new row.** |
| 4 | **Community Living Cambridge** | `communitylivingcambridge.ca` | **200**, 8,049 bytes, "Community Living Cambridge (CLC) \| Together We Will" | grep **0**. **NEW** |
| 5 | **Sunbeam Developmental Resource Centre** | `sdrc.ca` | **200**, 39,699 bytes, "Sunbeam Developmental Resource Centre - Home" | grep **0**. **NEW** |
| 6 | **Extend-A-Family (Waterloo Region)** | `eafwr.on.ca` | **200**, 406,847 bytes, "Extend-A-Family Waterloo Region" | ⚠ grep "Extend-A-Family" hits `loc_extend_a_family` (**Hamilton & District**) and `loc_extend_a_family_toronto`. **EAFWR is a distinct corporation — a NEW row, and a live duplicate risk.** Phase A separately flagged EAFWR as a Passport broker here. |
| 7 | **Elmira District Community Living** | `elmiradcl.com` | **200**, 12,306 bytes, "Elmira District Community Living" | grep **0**. **NEW** — and it is a **Woolwich-based** agency, one of only two on the list outside the cities. |
| 8 | Karis Disability Services | `karis.org` | provincial | **CARRIED** (`loc_karis`) — check its catchment names Waterloo. ⚠ The register's own link for Waterloo is the malformed `http://wwhttps//karis.org/home/`. |
| 9 | **K-W Habilitation Services** | `kwhab.ca` | ⚠ **apex `https://kwhab.ca/` returns Cloudflare 522 "Connection timed out"**; **`https://www.kwhab.ca/` returns 200**, 18,944 bytes, "KW Habilitation \| A community where everyone belongs and participates". Wayback CDX confirms 200s at 2026-03-13, 04-21, 05-08, **2026-06-06**. **The agency is LIVE — the failure is the apex host, not the organisation.** | grep "Habilitation" → only Hamilton/Toronto hospital rows. **NEW** |
| 10 | **Parents for Community Living** | `pclkw.org` | **200**, 205,088 bytes, "Disability Supports in KW - Parents for Community Living" | grep **0**. **NEW** |
| 11 | **Sunbeam Community and Developmental Services** | `sunbeamcentre.com` | **200** → **redirects to `https://sunbeamcommunity.ca/`**, "Home - Sunbeam Community & Developmental Services". ⚠ The register's URL is stale. | Named only as `parent_org` on `loc_dsocwr`. **NEW as a service agency.** |

**Net: 7 genuinely new bodies (1, 4, 5, 6, 7, 9, 11), 3 carried-but-catchment-incomplete (2, 3, 8),
1 partially present (11 as a parent_org string only).**

**Register caveats, stated plainly:**
- This is a **provider register**, so per the finder brief it is **STRONG for existence and
  catchment, WEAK for currency** — two of eleven URLs are already stale (`sunbeamcentre.com`
  redirects; `karis.org` is malformed), which is itself evidence the list is not freshly
  maintained. I verified currency independently by probing every domain and, for the one failure,
  by Wayback CDX.
- **The register does NOT list a Waterloo children's access centre.** The DSO Hamilton-Niagara
  block carries a "Children's Services" sub-list (Contact Brant, Contact Hamilton, Contact
  Niagara, Haldimand-Norfolk REACH); **the Central West block has no equivalent.** So this
  register does not answer "who is the under-18 access point in Waterloo" — an open question I
  am handing on rather than guessing at.
- I have **not** written per-agency candidate blocks for the seven new bodies: enumerating them was
  the coordinator's directive, and the agency-level modality is not mine. Each needs its own
  catchment, eligibility prose and contact pulled from its own site before it becomes a row.

---

## SILO 1 (completion) — THE DISCRETIONARY BENEFITS SCHEDULE ITSELF

### The Region publishes NO discretionary-benefits schedule on its website. I found the item list in two council/consultant documents instead. Amounts remain unpublished.

**What the Region's own website says:** nothing. There is no discretionary-benefits page. Site
search is JavaScript-only (`/search/?q=` returns 17,769 bytes of chrome and a municipality link
list, no results in the body). The word appears on exactly two live pages — Access Dental Care and
the Ontario Works page ("Applying for **discretionary benefits**, including funeral applications"
is listed as a reason you must apply in person rather than online).

### Source 1 — KPMG, *Region of Waterloo Service Review Final Report*, Appendix A Service Profiles (**2019**)
`https://www.regionofwaterloo.ca/media/qjlb5azi/region_of_waterloo_final_report_appendix_a_-_service_profiles.pdf`
— **LOADED-OK** (200, 2,104,514 bytes, **191 pages**, extracted with pypdf).
Two overlapping item lists appear on the "Financial Assistance" profile:

> **Service description:** "Discretionary Benefits includes such items as: **assistive devices,
> mobility aids, medical supplies, eviction prevention, specialized footwear, hospital beds,
> medical transportation, glasses, dental services, funerals, food hampers**."

> **Notes column:** "Discretionary Benefits: **Dental for adults, dentures, food hampers, eviction
> prevention, utility reconnections, interpreter services, mobility aids and orthotics, hearing
> aids, funerals, vision care for adults**."

> **Who it covers, verbatim:** "Provide discretionary health and non-health related benefits to
> **Ontario Works, Ontario Disability Support Program and Low Income individuals residing
> independently in the Region**."

> **Mechanics, verbatim:** "Discretionary Benefits funding is provided with staff input and
> community consultation on key benefits and amounts. **Some areas capped, deductible applies.
> Direct payments to vendor/landlord can also be made.** Council approved funding above Provincial
> allocation." · "they are **not legislatively required**, however demand exceeds provincial
> funding and **various limits have been established to contain expenditures**." · "RoW provides
> **$1.8 million** funding in excess of that required by the Provincial funding formula."
> Budget shown: total **$4,783K**, of which **$1,808K property tax** (the Region's own money).

**Against the task brief's target list, this settles:**
- **medical transportation — CONFIRMED** ("medical transportation")
- **prosthetics and orthotics — PARTIAL**: "mobility aids and **orthotics**" is named; **prosthetics
  is NOT named anywhere.** Do not assert it.
- **dental — CONFIRMED** (adults, dentures) · **vision — CONFIRMED** (glasses, vision care for adults)
- **funerals — CONFIRMED** (and the provincial share alone was $445,000 in 2016)
- **hearing aids, specialized footwear, hospital beds, assistive devices, medical supplies —
  CONFIRMED**
- **ADP co-payment top-ups — NOT CONFIRMED under that name.** "Assistive devices" and "mobility
  aids" are the closest published wording. **Do not write an ADP-co-payment row for Waterloo on
  this evidence.**
- **moving costs — NOT FOUND** in either list, in the 2017 report, or on any live page. **Not a
  verified absence** (no source says Waterloo does not fund it) — an unfound item.
- **diabetic and surgical supplies — found on the LIVE Ontario Works page** ("Diabetic supplies,
  surgical supplies and dressings"), but as an **OW benefit**, not identified as discretionary.
  These are mandatory/provincial in Ontario, so the Region page is probably describing the
  provincial benefit. Flagged, not resolved.
- ⚠ **"residing independently in the Region"** is a real qualifier — on its face it would exclude a
  person in a supervised residential setting. Worth a verifier's question.

### Source 2 — Community Services Committee agenda, 2017-09-12, report CSD-EIS-17-12 (2017-2018 Ontario Works Service Plan)
`https://calendar.regionofwaterloo.ca/Council/Detail/2017-09-12-Community-Services-Committee/SA2017-0912.pdf`
— **LOADED-OK** (200, 8,659,371 bytes, **309 pages**, extracted with pypdf).
This is the **structural** evidence, and it is the strongest statement anywhere that Waterloo's
discretionary layer reaches beyond OW:

> "Additional financial support is provided through the discretionary benefits program for such
> items as vision, dental and medical services for **Ontario Works and Ontario Disability Support
> Program participants and persons with low income**." (p. 1 of 44)

> "Available supports include: emergency assistance; assistance with utility arrears/disconnection
> (Waterloo Region Energy Assistance Program); **discretionary benefits for Ontario Disability
> Support Program participants**; and/or ongoing Ontario Works assistance as well as
> **discretionary benefits for non-Social Assistance recipients**."

> "In response to the capping of provincial funding, the Region contributes an additional
> **$2 million above the provincial funding cap** for discretionary benefits. The total
> Discretionary Benefit expenditure for 2016 was **$4,660,735.54**. (The province contributed
> $2,234,100.00 and the Region $2,426,635.54.) The Provincial portion … covered **Dental costs
> ($1,800,000) and Funerals costs ($445,000)** and a few other items paid through SAMS (adult eye
> glasses). **All the other items were covered by the Region.**"

Also from the same report, operationally useful and not on any web page:
- **WREAP is funded from four pots**: "Low-income Energy Assistance Program (LEAP), Community
  Homelessness Prevention Initiative (CHPI), emergency assistance, and discretionary benefits …
  For the discretionary benefits portion of the energy assistance program, the Region contributes
  **100 per cent regional funding** over and above the funding provided by the Province."
- **The Food Bank of Waterloo Region is "part of the Discretionary Benefits program"** (grants
  appendix) — i.e. food-hamper access is funded through this envelope.
- **Social Services After Hours Emergency Service** — on-call support outside business hours; and
  a **First Response Protocol** with the **Red Cross** for people who lose housing to a catastrophe.
  Neither is on the live website.
- Interpreters are supplied through an agreement with the **KW Multicultural Centre**.
- The **Service First Call Centre is a 24/7 contact point** (19,496 EIS inquiries in 2016).

### ⚠ CURRENCY — state this plainly wherever these lists are used
The **item lists are 2019 (KPMG) and the finances are 2016–17.** They are the best published
sources I could find, and the 2019 list is corroborated in substance by the **live** Ontario Works
page and the **live** Access Dental Care accordions. But **no amount, cap, deductible or frequency
in this section is current-dated**, and the 2017 report itself notes "A report is going to Council
in August with proposed strategies to **reduce spending** of the Discretionary Benefits" — so
limits have very likely been tightened since. **Ship the ITEM LIST with a "call to confirm"
framing and the phone number; do NOT ship dollar amounts.** The number to give a family is
**519-883-2100, option 1**.

- **Confidence:** **HIGH** that the discretionary programme exists, covers OW **and** ODSP **and**
  low-income non-recipients, and includes medical transportation, mobility aids/orthotics, hearing
  aids, dental, vision, funerals, specialized footwear, hospital beds and food hampers.
  **LOW** on any amount, cap or deductible.
- **Already carried?** No Waterloo discretionary-benefits row. **New.**

