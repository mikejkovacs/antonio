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

