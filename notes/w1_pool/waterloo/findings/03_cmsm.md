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

