# CORRECTIONS — FINDER 03 (CMSM layer, Region of Peel)

Evidence-backed corrections to the 6 carried Peel-Region programs. I did NOT edit `data/`.
Expect roughly a third of these not to apply — each is stated with what the source actually says.

---

## C1. Peel Renovates — Homeowner Renovation Assistance · **SEVERE — probably not a live program**
**Carried as:** a live local program row.
**What I found:**
- `peelregion.ca/peelrenovates` → **HTTP 404**. `/services/peel-renovates` → **404**. `/housing-social-support/peel-renovates` → **404**.
- **It is not one of the 3,349 URLs in Peel's complete live sitemap** (generated 2026-08-19T10:30). Case-insensitive grep for `renovat` across all 3,349 URLs returns exactly one hit: `/waste/sorter/crc/building-renovation-waste-materials`.
- It is **not in Peel's current A–Z services index** either (I pulled the full index; there is no R-section entry for it).
- The only documents that describe it are Peel's own printed brochures, hosted on OTHER municipalities' servers, and both are old:
  - Mississauga's copy, form stamp **`HUM-0510 17/12`** (December 2017): "The Region of Peel is offering seniors, persons with disabilities, low to moderate income individuals and families; the opportunity to apply for homeowner funding to address safety and accessibility concerns." Eligibility: household income ≤$60,000 gross; Canadian citizen or landed immigrant; own and live in the home in Peel ≥3 years with maximum home value Brampton $487,165 / Caledon $685,189 / Mississauga $546,203; renovation needed in "accessibility, safety, structural, electrical, plumbing or heating". "Funding is provided to eligible homeowners on a first-come, first-served basis. Applications will not be accepted after the funding has run out." Apply at `peelregion.ca/peelrenovates` — **the exact URL that now 404s.** Help line 905-793-9200.
  - Brampton's copy is a DIFFERENT product — **Peel Renovates: Second Units Renovation Assistance Program**, form stamp `HUM-0537 16/11`, income ≤$87,800, Brampton only, for renovating an existing second unit "to improve health and safety, increase accessibility and obtain a Second Unit Registration", contact 905-791-7800 ext. 8032.
- The successor page `https://peelregion.ca/services/second-unit-renovations` exists but returns **403 Forbidden** to curl, to WebFetch, AND through the `r.jina.ai` proxy (the proxy returned Peel's own "Access denied" page, so this is a real server-side block, not a client fingerprint issue). **It is also absent from both the sitemap and the A–Z index** — consistent with a deliberately unpublished/retired page.
**Caveat honoured:** the brief's rule is that after a relaunch a 404 means "moved", not "ended". But this is not a bare 404 — it is a 404 PLUS absence from a complete 3,349-URL sitemap PLUS absence from the A–Z index PLUS the only live descriptive material being 2017-dated and hosted off-site. The comparator is real: Toronto Renovates was discontinued for want of provincial funding.
**Disposition:** do NOT silently keep this row as-is. **PHONE / BROWSER-NEEDED** — 905-793-9200 or 905-791-7800 to ask "is Peel Renovates still accepting applications in 2026, and under what name". Until then the row should not assert a live application route, and it must not point at `peelregion.ca/peelrenovates`.

## C2. Peel Housing Stability · **route is stale; the name has changed**
**Carried as:** "Peel Housing Stability".
**What I found:** zero URLs containing `stability` in the 3,349-URL sitemap, and no such entry in the A–Z index. The live equivalent is **"Keep housing and avoid eviction"** (`/housing-social-support/financial-social-support/keep-housing-avoid-eviction`) reached from the A–Z entry **"Help with housing"**: "one-time financial help if you're behind in your bills or facing eviction", covering rent arrears and utility arrears (electricity and heating), plus "Ongoing non-financial supports … through our Housing Support Workers who will develop case plans". "Eligibility is determined based on need." No published dollar cap.
**The break worth fixing:** `/housing-social-support/help-housing` now states **"The housing screening tool is no longer available"** and points to an updated application process — while `/services/disability-additional-benefits` STILL instructs ODSP recipients to "complete the housing support screening tool" for moving expenses, first/last month's rent and overdue rent. **Peel's own two pages contradict each other.** Anyone we send down the screening-tool path hits a dead end. The live route is the housing application at `/housing-social-support/apply-housing-services` via `https://peelregion.my.site.com/resident/s/`, phone 905-453-1300.
**Disposition:** rename/re-point the row and drop the screening-tool instruction.

## C3. Peel Disability Additional Benefits · **the menu is much narrower than Toronto's — CONFIRMED, not corrected**
**Carried as:** one row.
**What I found (page `/services/disability-additional-benefits`, plus the linked form):**
- Eligibility, quoted: **"Available to Peel residents currently receiving Ontario Disability Support Program benefits"** — ODSP recipients only, not OW.
- The ODSP Discretionary Benefit Request Form (`/sites/default/files/2025-10/ODS-Discretionary-Benefit-Request-Form_0.pdf`, HTTP 200, 466,959 bytes, **form stamp `V-10-700 2025/10`**) lists exactly FOUR request lines:
  1. **Medical Equipment** — "Please attach occupational therapist/doctor's referral"
  2. **Dentures** — "Estimates not required at this time"
  3. **Vision Care** — **"(For ODSP dependent adults)"** ← a real restriction we should carry
  4. **Other** — "Please attach verification documents and specify request"
- The page additionally names, via case-manager discussion: grab bars, tub seats, commodes, transfer benches, hearing aids, patient lifts and slings, protective helmets.
- Hard rules: "your request will not be processed without relevant verification/estimates attached" and **"Items already paid for will not be reimbursed."**
- Route: email the form to **zzg-odspdiscretionary@peelregion.ca**. Phones 905-793-9200 (Brampton/Mississauga), 1-800-327-5379 (Caledon); form says 905-791-7800.
**Important negative finding:** Peel publishes **no item-by-item discretionary menu with dollar caps** of the kind Toronto does. There is no published guide-dog benefit, special diet, medical transportation, air conditioner, or funeral line inside this program, and **no dollar amounts are published anywhere on the page or the form.** Toronto's ~12-item menu does NOT have a Peel counterpart on the public web. So the standing expectation ("expect confirmation, not correction" of 2018-era figures) resolves here as: **there are no Peel figures to confirm or correct.** The OW-side dental/denture/emergency eye care is not in this program at all — it runs through **Accerta**.
**Disposition:** keep as one row, but add the ODSP-only eligibility, the four-item form menu, the "ODSP dependent adults" vision restriction, the no-reimbursement rule, and the email route. Note explicitly that caps are unpublished.

## C4. Housing Subsidy (Centralized Waiting List) · **one row over FIVE subsidy types; 2026 figures now available**
**Carried as:** one row.
**What `/housing-social-support/housing-subsidy/types-housing-subsidies` actually says:** there are five distinct types — (1) Community Housing – Housing Services Act, (2) Community Housing – Peel Region, (3) Private Housing – Housing Services Act, (4) Private Housing – Peel Region, (5) **Portable subsidies** ("This subsidy type is attached to the individual, not the unit" and moves with the recipient within Peel).
- **2026 income limits** (all types): Bachelor $60,000 · 1-bdrm $70,000 · 2-bdrm $79,000 · 3-bdrm $84,000 · 4+ bdrm $83,000.
- Asset limits: $50,000 single / $75,000 family. Peel-Region-funded types additionally require agreeing to sell an owned property within 6 months of accepting an offer.
- **"Peel Region has the discretion to consider households with income up to 10% above the allowable limit for their household."**
- Disability-relevant eligibility prose, quoted: **"You can live independently with or without support services"**, age 16+.
- Directly relevant to our population: **"If you are receiving assistance from Ontario Works or the Ontario Disability Support Program, the maximum allowances will be used when calculating the subsidy amount."**
- Route: "Peel residents cannot specifically apply for housing subsidies" — you file one housing services application instead. **"Some housing applications may take up to 10 months to review."** No cost to apply.
**Negative finding:** I looked specifically for a **modified-unit / accessible-unit / special-priority disability stream and the page names none.** Prioritisation is via the By-Name List or core housing need. (Special Priority for survivors of abuse is provincially mandated but is not described on this page.)
**Disposition:** enrich the row with the five types, the 2026 limits, the 10% discretion, the OW/ODSP maximum-allowance calculation rule, and the 10-month review time.

## C5. Peel Property Tax Rebate for Persons with Disabilities · **the applicant does NOT apply to the Region**
**Carried as:** a Region of Peel program.
**What `/housing-social-support/financial-social-support/apply-rebate-your-property-taxes` says:**
- Disability eligibility, quoted: **"You are receiving an allowance, benefits or income support as a person with a disability under the Ontario Disability Support Program (ODSP)"** — plus you or your spouse must have owned the home as your primary residence for at least one full year. (The alternative senior stream is 65+ receiving GIS.)
- **"Apply before December 31 of the current tax year"** and you must **reapply annually** — the rebate applies only to the current tax year.
- **Correction:** you submit the form **to your local municipality, not to the Region** — City of Brampton 905-874-2200, 2 Wellington St. West, Brampton L6Y 4R2 · City of Mississauga 905-615-4311, 300 City Centre Drive, Mississauga L5B 3C1 · Town of Caledon 905-584-2272, 6311 Old Church Rd., Caledon L7C 1J6.
- **The rebate amount is not published** — "determined annually by Council".
**Disposition:** fix the application route to the three lower-tier municipalities, add the annual-reapplication rule and the Dec 31 deadline, and do not assert a dollar amount.

## C6. Affordable Transit Program · **current terms, and a disability accommodation worth carrying**
**What `/services/bus-fare-discounts` says:** "50% discount on bus fare for 12 months" for residents of Brampton, Caledon or Mississauga. Age: at least 20; youth 13–19 apply with the household; 16–19 living independently may apply with supporting documentation. Household income thresholds run from $30,255 (one person) to $95,675 (ten persons), described as based on 2023 data. International students and foreign workers are ineligible. Processing up to 20 business days.
- **Disability accommodation, quoted:** applicants with disabilities preventing online applications can **"call and request a phone application"** at 905-793-9200.
- **GO Transit:** eligible applicants get "50% of your GO Transit adult fare" reimbursed when using PRESTO within 30 days of travel.
- Fares stated **as of April 1, 2026**: MiWay adult monthly $72.50 / single $1.75, youth single $1.45; Brampton Transit adult monthly $74.25 / single $1.78, youth single $1.48, Caledon seniors $0.93.
- Apply: `https://peelregion.my.site.com/resident/s/affordable-transit` · affordabletransitprogram@peelregion.ca · 905-793-9200.
**Disposition:** refresh the row with the April 1 2026 fares, the phone-application accommodation, and the GO reimbursement.

## C7. TransHelp · **large depth gap, no factual error found**
No error in the carried row surfaced. See `03_cmsm.md` for the full operational layer now available: the free-support-person rule and Mandatory Support Person designation, the three eligibility categories in Peel's own words, the healthcare-professional 90-day rule and one-hour assessment, mobility-aid inspection, current fares ($3.75 / $7.50 / $124 MPASS / $37.50 prepayment), the taxi voucher program, and the demerit-point ladder ending in a 14-day suspension at 21 points.

## C8. Peel's own broken link (report upstream, low priority)
`/transhelp/eligibility-categories-application-guidelines/transhelp-eligibility-application-guidelines` links appeals to `https://www.peelregion.ca/services/transhelp/appeal-transhelp-decision/`. That path is **not in the current sitemap**; the live page is `/services/transhelp-decision-appeals`. If we carry an appeals URL for TransHelp, use the latter.
