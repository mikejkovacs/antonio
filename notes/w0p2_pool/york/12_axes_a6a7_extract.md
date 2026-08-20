# York W0P2 — STRUCTURED EXTRACT of the FINDER 12 file family (axes A6 + A7)
Source files: `york/12_axes_a6a7.md` · `york/12_axes_a6a7_hunt.md` · `york/12_sub_a_markham_aurora_king.md`
Judged ALREADY_CARRIED against `00_inventory_york.md` **and** against `york_pool.csv` (Y062/Y064/Y077/Y200),
because the pool already held fragments of the snow class — novelty is scoped accordingly per record.
Shape copied from `notes/w0p2_pool/01_municipal_extract.md`. No cross-family dedup beyond that.

**24 records.** 11 SHIP · 2 SHIP-DEPTH · 1 DEPTH · 9 ABSENCE · 1 NEEDS-VERIFICATION.

---

### 1. Medical Waste Exemption Program — City of Vaughan
KIND: program
CATCHMENT: City of Vaughan curbside households (page sits in the City's own residential waste tree)
DISABILITY_HOOK: "Does someone in your household have a **medical condition that results in additional waste that cannot be recycled**? The City of Vaughan's Medical Exemption program is designed to assist those who regularly need to dispose of extra garbage due to medical reasons."
AGES: none published — age-open, household-based
COST: free; "The program provides garbage tags for 20 additional bags/bins per year at no cost." Dignity provision: "To protect your privacy, all tags provided are standard City of Vaughan garbage tags." Excludes PPE.
ROUTE: download the Medical Waste Exemption Application (PDF) → "must be signed by a medical professional" → return to the City → "If approved, two sheets of City of Vaughan garbage tags will be mailed to the address provided." NO DEADLINE: "Applications are accepted throughout the year and can be renewed annually" on the anniversary of approval, via a separate renewal form.
URLS: https://www.vaughan.ca/residential/garbage-and-recycling/medical-waste-exemption-program — 403 DIRECT / **LOADED-OK via r.jina.ai (200, 197,691 B)** · https://www.vaughan.ca/residential/garbage-and-recycling — 403 DIRECT / LOADED-OK via r.jina.ai (200, 90,958 B) · https://www.vaughan.ca/sites/default/files/Waste%20Program%20Application%20Form.pdf — linked, not fetched · .../Waste%20Program%20Application%20Form%20(Renewal).pdf — linked, not fetched · https://www.vaughan.ca/sites/default/files/135-2017.pdf (Waste Collection Bylaw 135-2017) — linked, not fetched
CONTACT: Service Vaughan 905-832-2281; service@vaughan.ca; Vaughan City Hall, 2141 Major Mackenzie Dr., Vaughan ON L6A 1T1
CURRENCY_EVIDENCE: page footer "© Copyright 2026 City of Vaughan"; live application and renewal PDFs; waste by-law cited by number
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no — and in no finder file
SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: A concrete, no-deadline, physician-gated cash-equivalent benefit (20 free tags/yr) for the highest-waste-volume families we serve, in York's largest municipality. Also the only class-1b program in York with no application window. ⚠ METHOD NOTE FOR THE RUNBOOK: found only because **r.jina.ai defeats vaughan.ca's Akamai 403**, reversing the pool's standing "Vaughan is browser-lane-only" rule.
SOURCE_SECTION: 12_axes_a6a7.md — "Medical Waste Exemption Program — City of Vaughan"

### 2. Snow Removal Financial Assistance Program — Town of East Gwillimbury
KIND: program
CATCHMENT: East Gwillimbury addresses; "The owner or primary renter must occupy the property on which the application is made"; "Only one application per municipal address will be approved."
DISABILITY_HOOK: "Be 65 years of age or older at the date of application **or be an applicant with a permanent physical disability**." Under-65 route named explicitly in the documentation list: "**Proof of disability (for residents 64 years and younger)** such as a provincial disability permit or a note from a doctor (on doctor letterhead)." ⚠ Gate is **permanent PHYSICAL disability** — do NOT phrase the row as "for people with disabilities" unqualified.
AGES: 65+, or under-65 with a permanent physical disability
COST: free to apply; **$150 grant**; "Only 75 grants are available for the 2025/2026 winter season."
ROUTE: **in person only** — Civic Centre (19000 Leslie St), Sports Complex (1914B Mount Albert Rd) or Health and Active Living Plaza (160 Jim Mortson Dr). **Reimbursement model**: "Once residents have hired and paid for a snow-clearing service provider, they may submit their application with proof immediately." Bring the printed form, proof of age OR disability, proof of payment to the provider, proof of residence. Cheque "within four to six weeks". Printed forms available at both library branches.
URLS: https://www.eastgwillimbury.ca/en/municipal-services/snow-removal-financial-assistance-program.aspx — LOADED-OK (200, 90,248 B) · https://www.eastgwillimbury.ca/en/municipal-services/snow-clearing.aspx — LOADED-OK (200, 95,956 B)
CONTACT: Customer Service 905-478-4282; Civic Centre, 19000 Leslie Street, Sharon ON L0G 1V0
CURRENCY_EVIDENCE: names the 2025/2026 winter season and its grant cap; parent page carries the promo banner today
FINDER_CONFIDENCE: high for 2025/26; **medium for 2026/27 — the parent page calls it a "Pilot program"**
ALREADY_CARRIED: no in `data/`. ⚠ **Partially in the pool** (Y077/Y200 carried the "$150 grant" and the quoted disability limb). NEW HERE: the reimbursement structure, in-person-only route, exclusions, the four-to-six-week payment, and **the corrected cap**.
SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: Fills `snow_or_yard_assistance` for East Gwillimbury and is a **distinct fourth shape** — the Town does not clear driveways at all ("The Town does not clear driveways"), it subsidises the family's own contractor. ⚠ **CORRECTION TO THE POOL: finder 02's 211 record says "150 grants will be available"; the Town's own page says 75.** Take 75.
SOURCE_SECTION: 12_axes_a6a7.md — "Snow Removal Financial Assistance Program"

### 3. Windrow Snow Clearing Program — Town of Georgina
KIND: program
CATCHMENT: "available to residents of Georgina who require assistance in clearing their snow windrow and who meet the requirements below"
DISABILITY_HOOK: "**Households are eligible if each person over the age of 12 meets one of the following requirements:** 65 years of age or older, **or** Under 65 years of age and have a formal doctor's note or **Functional Abilities Form (FAF)** identifying they are unable to shovel snow. Applicants must reapply every year to receive the service." ⚠ WHOLE-HOUSEHOLD test — a disabled parent living with a healthy 13-year-old is INELIGIBLE. Under-65 door is **functional**, not diagnostic — no ODSP, no DTC.
AGES: whole household; every member over 12 must qualify; under-65 route explicit
COST: none published (no fee named anywhere on the page). **No household cap published** — unlike Newmarket (100) or East Gwillimbury (75).
ROUTE: "contact Service Georgina to apply at 905-476-4301, ext. 3001 or info@georgina.ca". Season "typically Nov. 15 - March 15"; service "After a minimum 7.5-centimetre (three-inch) snowfall event", "Within 24 hours after the snow plowing of roads and sidewalks are completed". Excludes "the private walkways to a residence, the driveway or the snow windrow left by the sidewalk plow". ⏰ STATUS 2026-08-19: "The application for the 2025/2026 windrow program is closed for the season… check back in the fall."
URLS: https://www.georgina.ca/living-here/roads-and-sidewalks/winter-maintenance-and-snow-removal — LOADED-OK (200, 88,670 B) · https://georgina.ca/snow#FAQ — same page anchor · https://www.georgina.ca/sites/default/files/2023-12/Winter%20Control%20Guide%202023%20-%20accessible.pdf — linked, not loaded
CONTACT: Service Georgina 905-476-4301 ext. 3001 / 705-437-2210; info@georgina.ca; 26557 Civic Centre Rd, Keswick ON L4P 3G1
CURRENCY_EVIDENCE: names the 2025/2026 season; live seasonal status message
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no in `data/`. ⚠ Pool Y200 carried the FAF fragment only.
SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: Fills `snow_or_yard_assistance` for Georgina with the full eligibility structure. ⚠ **COLLAPSED-ACCORDION FIND** — invisible to any extractor reading the first ~9,000 chars; surfaced only by regexing the whole rendered text for `windrow` (12 hits). Two finders and the orchestrator missed it. The whole-household clause is the single most important operational fact in this class.
SOURCE_SECTION: 12_axes_a6a7.md — "Windrow Snow Clearing Program — Town of Georgina"

### 4. Windrow Clearing Service — Town of Whitchurch-Stouffville
KIND: program
CATCHMENT: Town of Whitchurch-Stouffville residential driveways
DISABILITY_HOOK: "The Town provides a windrow snow clearing service to **seniors and physically challenged residents where there is no able-bodied person living in the household** at no cost." ⚠ Two gates in one sentence: a **physical**-disability gate AND the whole-household "no able-bodied person" test. NO-ELIGIBILITY-PROSE on *how* "physically challenged" is proved — no form, doctor's note or documentation requirement is published.
AGES: not stated; the "physically challenged" limb is age-open (in-population)
COST: **"at no cost"** — free. No cap published.
ROUTE: annual application. ⏰ STATUS 2026-08-19 (quoted twice): "The application deadline for the Windrow Program for the 2025–2026 season has now closed. We encourage you to check back in the fall to apply for the next program year." Service: "up to 12 hours after the road snow clearing ends"; "The center portion (one car width) of the windrow will be cleared". Conditions: obstructions on Town property removed; "The house number must be visible and illuminated."
URLS: https://www.townofws.ca/live/roads-parking-and-traffic/winter-roads/windrow-clearing/ — LOADED-OK (200, 101,389 B) · https://www.townofws.ca/live/roads-parking-and-traffic/ — LOADED-OK · https://www.townofws.ca/living-here/roads-and-sidewalks/snow-removal/ — **404 (guessed path; live tree is /live/roads-parking-and-traffic/winter-roads/)**
CONTACT: customer.service@townofws.ca; (905) 640-1900; Town Hall, 111 Sandiford Drive, Stouffville ON L4A 0Z8
CURRENCY_EVIDENCE: names the 2025–2026 season with a live seasonal status
FINDER_CONFIDENCE: high on the offer; medium on application mechanics (unpublished out of season)
ALREADY_CARRIED: no in `data/`. ⚠ Pool Y200 carried the "seniors and physically challenged" phrase only.
SUGGESTED_DISPOSITION: **SHIP** (+ PHONE for the evidence test)
RATIONALE: Fills `snow_or_yard_assistance` for Whitchurch-Stouffville, free. The household clause matches Georgina's and Markham's — strong evidence this is a York-wide design pattern that must be stated in any regional answer.
SOURCE_SECTION: 12_axes_a6a7.md — "Windrow Clearing Service — Town of Whitchurch-Stouffville"

### 5. Property Tax Deferral — Whitchurch-Stouffville delivery (incl. an UNCARRIED 55–64 stream)
KIND: program
CATCHMENT: "if you own a principal residence **in York Region**" (the Town restates the regional catchment)
DISABILITY_HOOK: "To be eligible for a **full** deferral of the tax increase, you must be either: A senior over 65 years old; **or Disabled, as defined by the Ontario Disability Support Program Act, 1997, receiving benefits under the Ontario Disability Support Program, (ODSP) or the Guaranteed Annual Income System for the disabled (GAINS) and be eligible to claim a disability amount as defined in the Income Tax Act**." ⭐ UNCARRIED STREAM: "To be eligible for a **partial** deferral, you must: **Be 55 to 64 years old and receiving a property tax increase of more than $100 in a reassessment year**; Have an annual gross household income of $23,000 or less if single, or $40,000 or less in the case of a family of two or more persons; Be the owner of the property on January 1 of the taxation year."
AGES: 65+ / disability (any age) / **55–64 partial** — all three in or adjacent to the V1 population
COST: free to apply; value = the deferred tax increase; "All deferred taxes must be repaid in full upon the sale or transfer of title… Repayment is not required if the transfer of the property is being made to a spouse."
ROUTE: "complete and submit the **Property Tax Deferral Application Form for Seniors and Low-Income Persons with Disabilities** to us at **revenue@townofws.ca**." DEADLINE: "We must receive your application **no later than September 30**."
URLS: https://www.townofws.ca/live/property-taxes/tax-appeals-rebates-and-grants/ — LOADED-OK (200, 108,377 B) · https://www.townofws.ca/live/property-taxes/ — LOADED-OK (200, 110,689 B)
CONTACT: "905-640-1900 ext 2462 or 2240", tax@townofws.ca; applications to revenue@townofws.ca
CURRENCY_EVIDENCE: parent page publishes a live instalment due date of September 18, 2026
FINDER_CONFIDENCE: high
ALREADY_CARRIED: ENRICHMENT of `prog_york_property_tax_deferral_pwd`; **the 55–64 stream is NOT carried at all**
SUGGESTED_DISPOSITION: **SHIP-DEPTH** (see `00_corrections_12_axes.md` C-12-2)
RATIONALE: The fullest published eligibility of any York town, and it surfaces a whole in-population stream (55–64 low-income partial deferral) our row has no trace of. Also the strictest formulation — ODSP/GAINS receipt **AND** DTC eligibility — where two other towns require only receipt.
SOURCE_SECTION: 12_axes_a6a7.md — "Property Tax Deferral — Whitchurch-Stouffville delivery"

### 6. Property Tax Deferral — East Gwillimbury delivery (+ a separate WATER deferral)
KIND: program
CATCHMENT: "Property must be located in York Region and be owned by the applicant or spouse of applicant as of January 1 of the taxation year"; "Property must be applicant's principal residence."
DISABILITY_HOOK: "Applicant or spouse of applicant must be **in receipt of benefits** under one of the following programs: **Ontario Disability Support Program (ODSP)**; **Social Assistance Reform Act disability amounts**; **Guaranteed Annual Income Supplement for the Disabled (GAIN)**. AND Applicant must provide a copy of their most recent income tax assessment notice." ⚠ A **receipt-of-benefit** test, NOT the DTC-eligibility test our row carries.
AGES: no floor on the disability stream
COST: free to apply. "Only the property tax increase can be deferred"; "does not incur any penalty or interest"; "cannot exceed **75% of the assessed value** of the property"; "may be registered as a **lien** against the owner's property"; repaid on disposition/transfer except to a spouse.
ROUTE: the Town's **"Seniors Tax Deferral Application"** — ⚠ the disability stream shares the SENIORS form, a real findability trap for an under-65 family. DEADLINE: "Seniors and Disabled Persons must apply **annually for the tax deferral by September 30** of each taxation year." ⭐ LEGAL ANCHOR: "Tax Deferral Program Persuant to Regional Municipality of York **By-Law No. A-0399-2004-026** and its amendments." [sic] ⭐ SECOND DEFERRAL: "The Town also has a similar deferral option for water/wastewater" — `forms.eastgwillimbury.ca/Taxes_Water_Sewer/Seniors-Low-Income-Deferral-Water-Application`.
URLS: https://www.eastgwillimbury.ca/en/municipal-services/tax-rebate-and-incentive-programs.aspx — LOADED-OK (200, 95,940 B) · https://www.eastgwillimbury.ca/en/municipal-services/seniors-low-income-deferral-water-application.aspx — enumerated from sitemap, not loaded · forms.eastgwillimbury.ca/Taxes_Water_Sewer/Seniors-Low-Income-Deferral-Water-Application — enumerated, not loaded
CONTACT: Customer Service 905-478-4282; Civic Centre, 19000 Leslie Street, Sharon ON L0G 1V0
CURRENCY_EVIDENCE: live page with current-cycle instructions and live linked application forms
FINDER_CONFIDENCE: high
ALREADY_CARRIED: ENRICHMENT of `prog_york_property_tax_deferral_pwd`; **the water/wastewater deferral is entirely new**
SUGGESTED_DISPOSITION: **SHIP-DEPTH**
RATIONALE: Supplies the by-law citation that settles the region-wide deadline question (see corrections C-12-1), and surfaces a **second deferral on the water bill** that no other York town has published and that we carry nowhere.
SOURCE_SECTION: 12_axes_a6a7.md — "Property Tax Deferral — Town of East Gwillimbury delivery"

### 7. Property Tax Deferral — Town of Georgina delivery (⚠ NO DEADLINE PUBLISHED)
KIND: program
CATCHMENT: York Region property, applicant's principal residence (per the form)
DISABILITY_HOOK: from the application form itself — "I qualify as a 'low-income disabled person' and have attached the following documentation: **Ontario Disability Support Program (ODSP); or Social Assistance Reform act; or Guaranteed Annual Income Supplement (GAIN); or Most recent income tax assessment notice and documentation verifying one of the above**", plus "For a single person – income tax assessment notice showing income of **$23,000 or less**; or For a family of two or more – income tax assessment notice showing income of **$40,000 or less**."
AGES: no floor on the disability stream
COST: free to apply
ROUTE: "Application for property tax deferral seniors or low-income disabled persons" (fillable PDF) → mail to Town of Georgina, 26557 Civic Centre Rd, Keswick ON L4P 3G1, or email **revenue@georgina.ca**. ⚠ **DEADLINE: NOT PUBLISHED** — neither the Tax Rebate and Incentive Programs page nor the form states one, unlike the eight other municipalities.
URLS: https://www.georgina.ca/municipal-government/taxes/tax-rebate-and-incentive-programs — LOADED-OK (200, 50,235 B) · https://www.georgina.ca/sites/default/files/2026-07/seniors-and-low-income-disabled-persons-tax-deferral-program_fillable.pdf — LOADED-OK (200, 187,205 B, text extracted with pypdf)
CONTACT: revenue@georgina.ca; 905-476-4301 / 705-437-2210; info@georgina.ca
CURRENCY_EVIDENCE: the form's own path is dated **2026-07** — republished last month
FINDER_CONFIDENCE: high on the criteria; high that no deadline is published
ALREADY_CARRIED: ENRICHMENT of `prog_york_property_tax_deferral_pwd`
SUGGESTED_DISPOSITION: **SHIP-DEPTH** + **PHONE** (deadline)
RATIONALE: **This is the divergence the task was sent to find.** Eight York towns publish Sept 30; Georgina publishes none. Asserting Sept 30 to a Georgina family would be the same failure mode as the original Richmond Hill error, inverted.
SOURCE_SECTION: 12_axes_a6a7.md — "Property Tax Deferral — Town of Georgina delivery"

### 8. Property Tax Deferral — Town of Newmarket delivery
KIND: program
CATCHMENT: York Region principal residence
DISABILITY_HOOK: "To be eligible a tax deferral, the property owner must be a senior citizen who is at least 65 years of age **or a low-income disabled person** (as determined below)." [sic]
AGES: no floor on the disability stream
COST: free to apply; "The cumulative amount of the deferred and outstanding taxes cannot exceed **75% of the assessed value** of the property"; repayable on disposition/transfer except to a spouse
ROUTE: "Complete the **Application for Property Tax Deferral**, email it to **taxes@newmarket.ca** or **fax it to 905-953-5150**." DEADLINE: "Seniors and disabled persons must apply annually for the tax deferral by **September 30**." ⭐ SEPARATE HARDSHIP ROUTE on the same page: s.357/358 — "**Persons experiencing sickness and or extreme poverty** (should be e-filed with the Assessment Review Board (ARB) and a copy submitted to the Town… **Medical and/or financial information must be disclosed** to the Town and to the ARB)", deadline "no later then the last day of February of the year following".
URLS: https://www.newmarket.ca/resident-services/property-taxes/property-tax-rebates — LOADED-OK (200, 151,593 B; found via newmarket.ca/sitemap.xml, 200, 237,756 B). ⚠ Content is inside collapsed "Open all" accordions.
CONTACT: 905-953-5300 ext. 2140 / 905-895-5193; taxes@newmarket.ca; fax 905-953-5150
CURRENCY_EVIDENCE: live page, live linked application PDFs, current-cycle s.357 deadlines
FINDER_CONFIDENCE: high
ALREADY_CARRIED: ENRICHMENT of `prog_york_property_tax_deferral_pwd`
SUGGESTED_DISPOSITION: **SHIP-DEPTH**
RATIONALE: Closes the last open lower-tier deferral cell (9 of 9) and surfaces a **sickness-triggered tax-cancellation route with an ARB hearing** that no other York town spells out — a genuinely different remedy from the deferral, useful to a family in a medical crisis.
SOURCE_SECTION: 12_axes_a6a7.md — "Property Tax Deferral — Town of Newmarket delivery"

### 9. Accessible Parking Exemption — Town of East Gwillimbury (Parking Pilot, from 2026-05-01)
KIND: program
CATCHMENT: "**Residents or visitors** with a valid Accessible Parking Permit" — explicitly NOT resident-gated
DISABILITY_HOOK: "Residents or visitors with a valid Accessible Parking Permit **may park in some no-parking areas**." (Keyed to the provincial APP under the Highway Traffic Act; the Town issues no permit of its own.)
AGES: none
COST: none for the exemption
ROUTE: no municipal application — display a valid provincial APP. ⚠ LIMITS, quoted in full: "Your vehicle does not obstruct traffic; You do not block intersections, fire hydrants or park in fire routes; Your vehicle is parked facing the correct direction; **You do not leave your parked vehicle on the road between 2 and 6 a.m., unless you have an on-street overnight parking permit**; Your Accessible Parking Permit is visible." Separately: "Parking permits are not valid during snow events or winter maintenance operations."
URLS: https://www.eastgwillimbury.ca/en/government/parking-and-idling-control.aspx — LOADED-OK (200, 154,943 B)
CONTACT: By-law Department (email link on page); Customer Service 905-478-4282, Civic Centre 19000 Leslie Street
CURRENCY_EVIDENCE: sits inside a **one-year parking pilot beginning May 1, 2026**, taken to the **March 10, 2026 Committee of the Whole** with a published report and presentation
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no; in no finder file
SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: One of only three municipal accessible-parking privileges in York (with Richmond Hill and Newmarket) — six towns grant none. ⚠ Carry the **2–6 a.m. carve-out**: an APP does not beat EG's overnight ban. ⚠ Set a refresh trigger for **~May 2027**, when the one-year pilot is reviewed.
SOURCE_SECTION: 12_axes_a6a7.md — "Accessible Parking Exemption — Town of East Gwillimbury"

### 10. Home Library Service + CELA registration — East Gwillimbury Public Library
KIND: program
CATCHMENT: "available to anyone who **lives in East Gwillimbury** and has registered for a Library Card"
DISABILITY_HOOK: TWO DIFFERENT GATES ON TWO PAGES. Home delivery (deliberately broad, no disability gate): "Do you struggle to get to the library due to **any sort of limitation**? … a convenient solution for busy families, shift workers, or anyone who may have difficulty making a trip to the Library." CELA (explicit print-disability gate): "Print alternatives through **Centre for Equitable Library Access (CELA)**… **Anyone who has a visual, physical, or learning disability that affects their ability to read print can sign up for this service.** CELA collections use a 'Daisy Reader' device."
AGES: none published — age-open
COST: free with a library card; items "given a slightly longer loaning period"
ROUTE: "To register, **call our Holland Landing Branch at 905 836-6492**, or complete the online registration form." Monthly delivery. CELA has its own sign-up link.
URLS: https://www.egpl.ca/services/home-library-service — LOADED-OK (200, 125,676 B) · https://www.egpl.ca/services/accessibility — LOADED-OK (200, 127,958 B) · https://www.egpl.ca/services/home-library-service/home-library-service-application — enumerated from sitemap, not loaded · https://www.egpl.ca/services/outreach-services — enumerated, not loaded
CONTACT: Holland Landing Branch 905-836-6492; two branches (Holland Landing, Mount Albert), both single-floor and wheelchair accessible
CURRENCY_EVIDENCE: live registration form; the Town's snow-grant page independently names "both library branches" as a current form-pickup point
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: Fills the library-home-delivery cell for East Gwillimbury with quoted eligibility on both limbs. Note the broad "any sort of limitation" gate is unusually inclusive — a caregiver does not need a diagnosis.
SOURCE_SECTION: 12_axes_a6a7.md — "Home Library Service + CELA registration"

### 11. Visiting Library Service (VLS) + CELA — Georgina Public Library
KIND: program
CATCHMENT: "Library materials are made available to **Georgina residents** who are unable to access our locations."
DISABILITY_HOOK: "Georgina Public Library offers a visiting library service (VLS) to members of our local community who are **unable to visit the library in person for an extended period due to disability, illness, or surgery**." Age-open, NOT seniors-gated. CELA: "(for **visual, physical, or comprehension disabilities**)."
AGES: none published
COST: free; "There are **no fines charged** for books, audio books, or music CDs"; "Volunteers and VLS patrons will **not be held responsible for lost materials**."
ROUTE: "please **call any of our branches** or **email us**." Delivery "bi-monthly (every 2-4 weeks)"; staff-selected materials stretch it to 3–4 weeks. ⚠ NAMED LIMITS: "VLS volunteers are **not authorized to transport VLS patrons** to our branches"; "we are **unable to lend magazines to VLS patrons living in nursing homes**"; "**Items with a one-week borrowing period cannot be borrowed**". CELA self-registration steps: "Type in the name of your community: **Keswick, Sutton or Pefferlaw**… (will be shown as **Georgina Public Libraries**)… Type in your 14-digit library card number." Also published: magnifying sheets, carry baskets, large print, talking books on CD, accessible computer workstations and **walkers** at Keswick, Discovery and Peter Gzowski (Sutton).
URLS: https://www.georginalibrary.ca/services/library-services/visiting-library-service/ — LOADED-OK (200, 68,948 B) · https://www.georginalibrary.ca/services/library-services/accessibility/ — LOADED-OK (200, 66,153 B) · .../accessibility/accessible-computers/ — enumerated from sitemap, not loaded
CONTACT: Georgina Public Library, 90 Wexford Drive, Keswick ON L4P 3P7; 905-476-5762; eServices@georgina.ca
CURRENCY_EVIDENCE: live volunteer-recruitment terms (VSC through York Regional Police, AODA training, one-year commitment) — an operating, staffed service
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: Fills the cell for Georgina with the clearest disability prose of any York library. The CELA community-name step ("Keswick, Sutton or Pefferlaw", not "Georgina") is exactly the kind of concrete instruction a family fails at unaided.
SOURCE_SECTION: 12_axes_a6a7.md — "Visiting Library Service (VLS) + CELA"

### 12. CELA and assistive technology — Whitchurch-Stouffville Public Library
KIND: program
CATCHMENT: WSPL members (Town of Whitchurch-Stouffville)
DISABILITY_HOOK: "Through a variety of innovative technology, the Library's collection of books and resources are accessible for Library members who are **visually impaired, or struggle with reading or language**."
AGES: none
COST: free
ROUTE: published holdings — "**CELA audiobooks (from the Centre for Equitable Library Access)**, Large Print books, **Braille books**, eBooks, eMagazines, eAudiobooks"; **ZoomText** ("enlarges everything on the computer screen up to 36 times its normal size"), **JAWS**, **Kurzweil 1000 and 3000** ("scan the text… and the software will convert it into speech and read it aloud"), UserWay. Alternate formats: "committed to providing accessible formats and communication supports for **all Library-created documents upon request**… Email: explore@wsplibrary.ca Phone: 905-642-7323… within a reasonable timeframe." Service animals: "Guide dogs and other service animals are welcome at Stouffville Library except where excluded by law."
URLS: https://wsplibrary.ca/accessibility/ — LOADED-OK (200, 303,995 B) · https://wsplibrary.ca/sitemap.xml + 29 child sitemaps — LOADED-OK
CONTACT: explore@wsplibrary.ca; 905-642-7323
CURRENCY_EVIDENCE: current named software versions; links a live Service Animals Policy and Accessible Customer Service Policy; the Town's 2023 MYAP status report
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no (`loc_cela` carries CELA nationally; the local delivery point is not carried)
SUGGESTED_DISPOSITION: **SHIP** (paired with record 20, the delivery absence)
RATIONALE: Completes the library cell for Whitchurch-Stouffville — but the row must say **CELA yes, home delivery no**, which is the SPLIT shape. Enriches the orchestrator's §B11 note (which listed the Library's assistive devices from the *Town's* page, not the Library's own).
SOURCE_SECTION: 12_axes_a6a7.md — "CELA and assistive technology — Whitchurch-Stouffville Public Library"

---
## FROM SUB-AGENT A (Markham · Aurora · King) — full detail in `12_sub_a_markham_aurora_king.md`

### 13. Snow Windrow Removal Assistance Program — City of Markham
KIND: program
CATCHMENT: "all roads" maintained by the City of Markham. Excluded: "Residential homes with rear lanes do not qualify… Residential homes located on private roadways inclusive of condominiums do not qualify."
DISABILITY_HOOK: "designed to help **disabled and older adults (60 years or older)** maintain road access from their driveways during the winter season." And: "all individual(s) residing in the household must be 60 years or older (proof of age is required). **If any members of the household are between the ages of 12 years and 60 years, a current and valid doctor's certificate confirming they are physically unable to clear snow must be provided.**"
AGES: 60+, or 12–60 with a doctor's certificate — in-population
COST: no fee published anywhere on the page — free
ROUTE: "Snow Windrow Removal Assistance Form for New Applicant(s) (PDF)" → mail to City of Markham, 101 Town Centre Blvd, Markham ON L3R 9W3, **Attention: Contact Centre – Snow**; or phone. Renewal: permanent medical conditions "are automatically renewed every Winter season"; temporary conditions require annual medical documentation. Excludes "the windrow left from the sidewalk plow".
URLS: https://www.markham.ca/neighbourhood-services/roads-sidewalks/winter-road-services — LOADED-OK (200) · https://www.markham.ca/sites/default/files/2026-01/Windrow-Removal-Application.pdf — link present in page HTML, path dated 2026-01, not separately fetched
CONTACT: 905.477.5530 (Mon–Fri 8 AM–5 PM); customerservice@markham.ca
CURRENCY_EVIDENCE: form path `/2026-01/`; page carries the current-season 4-hour clearance standard
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no in `data/`; pool Y077 had the 211 record id only
SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: Free, and the **auto-renewal for permanent conditions** is a materially better deal than any other York town's annual re-application. Third instance of the whole-household gate.
SOURCE_SECTION: 12_sub_a_markham_aurora_king.md §2

### 14. Windrow Removal Pilot Program — Town of Aurora
KIND: program
CATCHMENT: Aurora residential driveways. Excluded: "driveways on regional roads, commercial, industrial, institutional, high-rise properties, private roads, roads undergoing development and rear lanes."
DISABILITY_HOOK: "**If you are under 65 years of age and all occupants of the address over the age of 16 are unable to remove snow. The applicant must provide a provincial disability permit or a note from a doctor (on doctors letterhead).**" Proof accepted: "a Health assessment form signed by a Canadian regulation health practitioner **or Accessible Parking Permit**."
AGES: 65+ (all occupants, no able-bodied occupant), OR under 65 with the above proof
COST: "**$200 non-refundable fee per household**" for 2025/26. **Full fee exemption** with proof of: Resettlement Assistance Program (RAP); Guaranteed Income Supplement (GIS); "**Ontario Disabilities Support Program monthly statement, or Drug Benefit Eligibility Card (ODSP)**"; Ontario Works Drug/Dental card; Ontario Sales Tax Credit / Ontario Trillium Benefit Form.
ROUTE: **in person only**, with payment, at Aurora Family Leisure Complex / Aurora Recreation Complex / Aurora Town Square, plus 2 pop-ups at the Aurora Seniors Centre. **Window Oct 2 – Nov 1, 2025**; season Dec 1 2025 – Apr 1 2026. Currently: "Applications for the 2025/26 windrow program are now closed."
URLS: https://www.aurora.ca/town-services/roads-and-traffic/winter-maintenance/windrow-removal-pilot-program/ — LOADED-OK (200) · parent /winter-maintenance/ — LOADED-OK
CONTACT: windrows@aurora.ca; 905-727-3123; Town of Aurora, 100 John West Way, Aurora ON L4G 6J1
CURRENCY_EVIDENCE: 2025/26 season dates; the 2025 fee-increase rationale ("cost-neutral basis"); current-cycle closure notice
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no in `data/`; pool Y077/Y200 carried the $200 and the ODSP exemption
SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: The ODSP/GIS **full fee exemption** is the in-population route and it turns a $200 program free. ⚠ Trap to carry: in-person-only + a hard Nov 1 deadline + a $200 up-front fee — miss the four-week October window and there is no service all winter. ⚠ Pool Y077 also records Aurora's own uptake data (276 households, 100 fee-exempt) and a satisfaction problem; keep it.
SOURCE_SECTION: 12_sub_a_markham_aurora_king.md §2

### 15. Senior Snow Removal Assistance Program — Township of King
KIND: program
CATCHMENT: Township-maintained roads (not Regional roads, private roads or unassumed subdivisions)
DISABILITY_HOOK: "The Township of King can assist by providing services to **senior citizens and persons with disabilities**." ⚠ **NO-ELIGIBILITY-PROSE for the disability test itself** — the page never states what evidence is required, only "To verify your eligibility, you must provide valid photo identification."
AGES: no numeric threshold published
COST: no fee published
ROUTE: Form **FORM-PW-100 Senior Snow Removal Assistance** at forms.king.ca. Returning applicants re-enrol by phone/email without re-submitting ID. **Window: "Applications were accepted from Monday, August 25 to Friday, October 24"**. Service "within 24 hours after the completion of snow plowing… only when a minimum of **10 centimetres** of snow has fallen", weekdays only.
URLS: http://www.king.ca/snowremoval — LOADED-OK (200; JS-heavy, content only via `.layout-content` textContent) · https://forms.king.ca/Forms/FORM-PW-100-Senior-Snow-Removal-Assistance — link present · 2025 Snow Removal Flyer PDF — link present
CONTACT: ServiceKING 905-833-5321; serviceking@king.ca
CURRENCY_EVIDENCE: 2025–2026 window with stated closure; 2025 flyer
FINDER_CONFIDENCE: high on existence and route; **medium on the disability test**
ALREADY_CARRIED: no in `data/`
SUGGESTED_DISPOSITION: **SHIP** + **PHONE** (evidence test)
RATIONALE: Free, and **the only York window open as of 2026-08-19 is King's (Aug 25 – Oct 24)** — the most time-critical single fact in this batch. ⚠ CONTRADICTION TO CARRY: the same page's FAQ says "**The Township does not have a windrow clearing program.**" A caregiver reading top-down concludes no help exists. The row must lead with the program.
SOURCE_SECTION: 12_sub_a_markham_aurora_king.md §2

### 16. Assisted Recycling and Garbage Application — Town of Aurora (classes 1a AND 1b)
KIND: program
CATCHMENT: "This form is to be completed by the **Aurora resident(s)** residing at the address stated below, the residents' physician and returned to the Town of Aurora."
DISABILITY_HOOK: "If you are **unable to place your recycling or garbage material at the curb**, or **require additional collection for dialysis waste** you may qualify for the Town of Aurora's assisted collection service." Applicant certification: "**My/our medical condition is such that I/we am/are unable to carry recycling or garbage material to the curb for collection. No other person resides at the above address who is capable to place out the material. No other person (a friend, a relative or a contractor) is available to place out the material.**" Form fields include "Nature of the Disability" and "Permanent Disability Yes/No".
AGES: none
COST: free. Two options: "Assisted recycling and garbage pick up (designated collection point)" and "**Additional collection of four (4) extra bags for dialysis waste**" (certified "strictly for dialysis waste"). Worth ≈$24 per collection cycle against Aurora's 3-free-bags + $6/tag baseline.
ROUTE: online webform; **Physician's Certification upload required**; "subject to an **annual review**"
URLS: https://www.aurora.ca/town-services/accessibility/ — LOADED-OK (200; the section is a **collapsed accordion**) · https://webforms.aurora.ca/Accessibility/Assisted-Recycling-and-Garbage-Application — LOADED-OK (200, browser-driven)
CONTACT: Access Aurora 905-727-1375 / 905-727-3123; Town of Aurora, 100 John West Way
CURRENCY_EVIDENCE: live webform accepting submissions on 2026-08-19
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: The only **dialysis-specific** waste provision found anywhere in York, plus door-side collection. ⚠ DISCOVERABILITY FAILURE WORTH CARRYING: it lives on the **Accessibility** page — none of Aurora's three waste pages mentions it (all three fetched and grepped, zero hits). A caregiver searching the waste section will not find it. ⚠ Note the household clause here too: "No other person resides at the above address who is capable to place out the material."
SOURCE_SECTION: 12_sub_a_markham_aurora_king.md §2

### 17. Homebound Delivery + CELA — Markham Public Library
KIND: program
CATCHMENT: Markham Public Library cardholders; delivered per branch — "Please reach out to your **preferred branch**"
DISABILITY_HOOK: Homebound — "**Customers who are homebound can get library items delivered to their homes.**" CELA — "It offers collections for people who have trouble reading print because of a **vision, physical, or learning disability**… Access is offered by direct download or **delivery to your home by mail**."
AGES: none published
COST: free
ROUTE: Homebound — contact your branch (no central form published). CELA — "You can sign up for CELA with your Markham Public Library card. If you need help registering please ask staff or email AskMPL@markhamlibrary.ca" (⚠ the page renders the address as "AskMPL@markhamlibraryca" — a typo in the source).
URLS: https://markhampubliclibrary.ca/accessible-library-services/ — LOADED-OK (200) · https://markhampubliclibrary.ca/cela/ — LOADED-OK (200)
CONTACT: AskMPL@markhamlibrary.ca; per-branch otherwise
CURRENCY_EVIDENCE: current assistive holdings listed (Victor Reader Stratus, DAISY players, Dementia Care Kits); live Accessibility Plan/Policy/Report set
FINDER_CONFIDENCE: high on existence; **medium on the operational layer**
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: **NEEDS-VERIFICATION**
RATIONALE: The service exists and is quotable, but there is **no eligibility definition of "homebound", no form, no phone number and no service frequency published** — thin for a Layer 1 row and the weakest of the seven library records. → phone a branch before shipping operational detail.
SOURCE_SECTION: 12_sub_a_markham_aurora_king.md §2

### 18. Visiting Library Service (VLS) + CELA — Aurora Public Library
KIND: program
CATCHMENT: "Customers must have an **Aurora Public Library card and reside in Aurora** to qualify for the service."
DISABILITY_HOOK: "The Visiting Library Service (VLS) selects and delivers library materials to Aurora residents who are **homebound and have no alternative means of obtaining library materials**." CELA: "A print disability can be a **learning disability, a physical disability or a visual disability**. **If you self-identify as requiring this service, then you are eligible for CELA registration.**"
AGES: none
COST: free; CELA returns free by Canada Post
ROUTE: "complete and submit an **application** or call the library at **905-727-9494**." Offered "on a **permanent, seasonal, and short-term** basis"; "subject to a **qualifying interview** and the **availability of volunteers**." CELA: 905-727-9494 x275 or the CELA self-registration form.
URLS: https://aurorapl.ca/accessibility/ — LOADED-OK (200) · https://www.aurorapl.ca/ — LOADED-OK (200)
CONTACT: 905-727-9494 (x275 for CELA)
CURRENCY_EVIDENCE: page describes the current Aurora Town Square building in operational detail, incl. the height-adjustable universal changing table
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: Fills the cell for Aurora. ⚠ RATIONING NOTE TO CARRY: explicitly capacity-limited — "subject to… the availability of volunteers" — and gated by a qualifying interview. Not a guaranteed benefit; the row should not imply entitlement.
SOURCE_SECTION: 12_sub_a_markham_aurora_king.md §2

### 19. CELA registration — King Township Public Library
KIND: program
CATCHMENT: "Registrants require a **King Township Public Library card**, followed by CELA registration." Four branches — King City, Nobleton, Schomberg, Ansnorveldt.
DISABILITY_HOOK: "…alternate format collections to library users with **print disabilities**. A print disability can be a **learning disability, a physical disability or a visual disability**. **If you self-identify as requiring this service, then you are eligible for CELA registration.**"
AGES: none
COST: free; "return them via a Canada Post mailbox free-of-charge"
ROUTE: "contact us by email at **info@kinglibrary.ca** or by calling **King City branch 905-833-5101** to register for this collection."
URLS: https://www.kinglibrary.ca/accessibility — LOADED-OK (200) · https://www.kinglibrary.ca/ — LOADED-OK (200) · https://www.kinglibrary.ca/sitemap.xml — **200 but contains only the homepage — a decoy**; the real map is the JS-only `/sitemap` HTML page
CONTACT: info@kinglibrary.ca; 905-833-5101
CURRENCY_EVIDENCE: live branch-by-branch adaptive-hardware inventory (Kurzweil 3000, ReachDeck, height-adjustable desk at King City)
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: **SHIP** (paired with record 21, the delivery absence)
RATIONALE: SPLIT shape — CELA yes, home delivery no. Incidental but useful: King library branches **sell King Township garbage bag tags** (King City / Nobleton / Schomberg), a practical access point for a housebound-adjacent family who must buy tags because King has no medical exemption (record 24).
SOURCE_SECTION: 12_sub_a_markham_aurora_king.md §2

### 20. Special Accommodation Recycling Service — Circular Materials (province-wide; established in King, likely York-wide)
KIND: program (external / provincial-EPR tier)
CATCHMENT: "…so that residents with temporary or permanent physical disabilities can participate fully and confidently in the recycling system **across Ontario**."
DISABILITY_HOOK: "If you are experiencing a **temporary or permanent physical disability that prevents you from setting out your recycling bin or cart at the curb**, you may qualify for assisted collection service."
AGES: none
COST: free (the "additional cost" FAQ sits in an unexpanded accordion)
ROUTE: online form; "Please have your **physician's note** ready as this is required to complete your application." Fallback customerservice@circularmaterials.ca / **1-877-667-2626**.
URLS: https://www.circularmaterials.ca/special-accommodation-recycling-service-application/ — LOADED-OK (200, browser-driven) · https://www.king.ca/recycling — LOADED-OK (200, JS; accordion via `.layout-content` textContent) · https://www.circularmaterials.ca/resident-communities/king/ — LOADED-OK (200) **but does NOT itself mention the accommodation service**
CONTACT: customerservice@circularmaterials.ca; 1-877-667-2626. GFL for King: 1-833-779-4351 / N6Recycling@gflenv.com
CURRENCY_EVIDENCE: page footer "©2026 Circular Materials"; King's cart transition dated Dec 31 2025 / Feb 27 2026
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: **SHIP** (as a provincial row with York delivery notes)
RATIONALE: ⚠ **SCOPE LIMIT THAT MATTERS: recycling ONLY.** It does not touch garbage or organics — in King a resident who cannot carry material to the curb gets the blue cart handled and **nothing** for garbage or green bin. ⚠ **LIKELY WIDER THAN KING**: Markham's, Aurora's and Vaughan's blue boxes have all moved to Circular Materials/GFL, and East Gwillimbury's recycling is Circular Materials too (1-877-667-2626, confirmed independently on EG's own page). **Highest-value open follow-up in this batch** — the CM FAQ has an unexpanded question "What if I have existing recycling accessibility accommodations through my municipality?" that should be read.
SOURCE_SECTION: 12_sub_a_markham_aurora_king.md §2

### 21. "No bag limit" — City of Markham (class 1b, UNIVERSAL)
KIND: fact / universal service
CATCHMENT: all Markham curbside households
DISABILITY_HOOK: n/a — universal. "Clear bags only… Use regular size clear garbage bag, keep under 18 kilograms. **There is no bag limit.**" Dignity provision: "**Small privacy bags for personal garbage items, 4 bags per collection.** Place inside your clear garbage bag or garbage can."
AGES / COST: n/a; free
URLS: https://www.markham.ca/neighbourhood-services/recycling-garbage/clear-bag-garbage — LOADED-OK (200) · https://www.markham.ca/about-city-markham/city-hall/bylaw/waste-collection — LOADED-OK (200)
CURRENCY_EVIDENCE: current clear-bag/energy-recovery framing and current 3-bulky-item rule
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: **SHIP** (as the "you need no program" answer)
RATIONALE: ⚠ **The single most important framing correction in this batch.** A row saying "Markham has no medical-waste exemption" would be actively misleading. The correct answer to a Markham caregiver asking about incontinence or dialysis volume is: **there is no limit to be exempted from, and opaque privacy bags are permitted inside the mandatory clear bag** — which matters for dignity as much as for volume.
SOURCE_SECTION: 12_sub_a_markham_aurora_king.md §2

---
## ABSENCES (each with the method named — see the hunt record's absence table)

### 22. Municipal accessible-parking privileges — ABSENT in SIX of nine York municipalities
KIND: absence
CATCHMENT: Markham · Aurora · King · Whitchurch-Stouffville · Georgina · Vaughan (Vaughan from finder 01)
DISABILITY_HOOK: n/a — the absence IS the finding. Present only in Richmond Hill, Newmarket (both finder 01) and East Gwillimbury (record 9).
METHOD: **by-law text, not web pages, for three of them.** Markham — full consolidated **Parking By-law 2005-188** PDF (121 pp, 305,650 chars) extracted and grepped: every "accessib" hit is the definition, the prohibition on parking in a designated space, or the fee-parity rule; **no time-limit, metered, no-parking-zone or winter-ban exemption exists for APP holders**; corroborated by the City's own winter page ("**all existing parking permits and overnight exemptions are suspended during snow-clearing**", no disability carve-out). Aurora — **By-law 4574-04.T** (100 pp, 133,226 chars): "disab" 22 hits, "**accessib" 0**, "handicap" 0; every hit is the Municipal Act recital or an obligation on parking-lot operators. King — **By-law 2005-36** (46 pp, 64,113 chars): **PART 25 EXEMPT VEHICLES** lists fire, police, ambulance, works and utility vehicles — **APP holders are not on it**. Whitchurch-Stouffville — full read of `/parking/parking-permits/` (111,044 B): the entire offer is 12 general on-street permits a year. Georgina — full read of `/living-here/parking` (59,472 B): enforcement only ("The fine for this parking infraction is $300").
URLS: markham.ca/sites/default/files/2005-188-Consolidated%20-%20Updated%20Dec%204,%202024.pdf — LOADED-OK (200, 2.59 MB) · records.aurora.ca/WebLink/edoc/15461/…457404T.pdf — LOADED-OK (200, 2.23 MB) · king.ca/sites/default/files/docs/township-services/2005-36%20-%20Parking%20By-law%20(Office%20Consolidation).pdf — LOADED-OK (200, 605 KB) · townofws.ca/live/roads-parking-and-traffic/parking/parking-permits/ — LOADED-OK · georgina.ca/living-here/parking — LOADED-OK
CURRENCY_EVIDENCE: Markham by-law consolidated to Dec 4 2024; the other two are office consolidations; all corroborating web pages live 2026-08-19
FINDER_CONFIDENCE: high
SUGGESTED_DISPOSITION: **ABSENCE**
RATIONALE: A useful negative, and one that **cannot be given regionally**: three York towns grant a real municipal privilege and six grant none. ⚠ Also carry the binding positives: Georgina bans street parking 2 a.m.–7 a.m. Nov 15–Apr 15 and an APP does not lift it; Aurora and King run similar overnight bans with no disability exemption; Aurora's Toys-for-Tickets amnesty **excludes** accessible-space offences.
SOURCE_SECTION: 12_axes_a6a7.md + 12_sub_a_markham_aurora_king.md §3 A/B/C

### 23. Assisted waste collection — ABSENT in Richmond Hill, Whitchurch-Stouffville, East Gwillimbury, Georgina and Vaughan
KIND: absence
CATCHMENT: those five municipalities (present in Markham, Newmarket, Aurora; King has recycling-only via Circular Materials)
METHOD: sitemap/tree enumeration **plus** full-text read in every case — never a fetch-only null. Richmond Hill: sitemap 105,044 B, 12-page waste tree, both relevant pages read (162,186 B + 138,724 B), zero relevant hits. Whitchurch-Stouffville: mega-nav harvest + section-index walk, 11 waste pages, bag-limit page read in full. East Gwillimbury: sitemap 44,025 B, waste tree = 3 pages, collection page read in full (118,083 B). Georgina: HTML sitemap 140,150 B, waste tree = 4 pages, two pages read in full. Vaughan: full 29-page residential waste tree enumerated off the r.jina.ai-rendered mega-nav.
CURRENCY_EVIDENCE: all pages live 2026-08-19; EG's names a Dec 31 2025 collection change, Richmond Hill's the 2026 Double-Up dates
FINDER_CONFIDENCE: high (as **published-offer** absences)
SUGGESTED_DISPOSITION: **ABSENCE** + **PHONE**
RATIONALE: Establishes the class for 9 of 9. ⚠ Also carry the **three-owner problem**: East Gwillimbury's curbside collection is GFL (1-833-779-4351), bulky items GFL (1-866-421-5625) and blue box **Circular Materials** (1-877-667-2626) — an accessibility accommodation has a different owner per stream, and the recycling one is not the Town's to give.
SOURCE_SECTION: 12_axes_a6a7.md verified-absence blocks; hunt record absence table #1,2,4,7,8

### 24. Medical / incontinence waste exemption — ABSENT in Richmond Hill, Whitchurch-Stouffville, East Gwillimbury, Georgina and King
KIND: absence
CATCHMENT: those five (PROGRAM in Vaughan and Newmarket; dialysis-only in Aurora; UNIVERSAL/moot in Markham)
METHOD: as record 23, plus the published caps read verbatim. **The caps are the caregiver-facing fact:** Whitchurch-Stouffville "a maximum of **three** garbage bags… There is a limit of **six (6)** bags per collection", tags **$3.00**; East Gwillimbury "up to two bags/items and up to five additional bags with collection tags, for a total of seven", **$11.50 per sheet of five** (=$2.30/bag); Aurora 3 free + 3 paid at **$6 each**; King **two-bag limit** every two weeks + up to 3 tagged. Georgina and Richmond Hill publish only **universal** relief — Georgina's "**Bag Tag Exemption Week** from May 19 to May 22" and Richmond Hill's "**2026 Spring Double-Up Days**… **Fall Double-Up Days**" — neither disability-related.
PARTIAL MITIGATION (sourced): York Region's Bindicator routes **Adult Incontinence Products → Green Bin** (york.ca/environment/garbage-and-recycling/bindicator/adult-incontinence-products — LOADED-OK), and green bin is weekly and unlimited in King, EG and elsewhere. **So incontinence volume does not consume the garbage limit — but non-compostable medical waste (e.g. dialysis) has no route outside Aurora and Vaughan.**
FINDER_CONFIDENCE: high
SUGGESTED_DISPOSITION: **ABSENCE** + **PHONE**
RATIONALE: ⚠ **The answer must name the green-bin workaround explicitly** — it is the difference between "you're capped at six bags" and "incontinence products go in the unlimited green bin, and only non-compostable medical waste counts against your cap." That single sentence is the most useful thing in this class.
SOURCE_SECTION: 12_axes_a6a7.md; 12_sub_a_markham_aurora_king.md §3 E/F/G/H

### 25. Library home / homebound delivery — ABSENT at King Township PL and Whitchurch-Stouffville PL
KIND: absence
CATCHMENT: Township of King; Town of Whitchurch-Stouffville (present in the other seven systems)
METHOD: **full site enumeration in both cases.** WSPL — Yoast sitemap index + **all 29 child sitemaps walked = 97 page URLs**, grepped `home|deliver|bound|outreach|visit|senior|shut|door|mobile|book`; only unrelated hits. KTPL — `/sitemap.xml` is a **decoy (200, homepage only)**; the real `/sitemap` is JS-only and returned an empty string to curl → **re-driven in Chrome and all 210 links enumerated**; the full service nav contains no homebound, visiting, outreach or delivery service, and `/accessibility` lists collections, buildings and adaptive tech but no delivery.
FINDER_CONFIDENCE: high
SUGGESTED_DISPOSITION: **ABSENCE**
RATIONALE: SPLIT shape for both towns — **CELA yes, delivery no**. CELA does mail to the home, so the *print-disability* case is covered; **a mobility-only case with no print disability is not**. That distinction is the row.
SOURCE_SECTION: 12_axes_a6a7.md; 12_sub_a_markham_aurora_king.md §3 D

### 26. AXIS A7 — no CICE-type inclusive post-secondary program at Seneca, or anywhere in York Region
KIND: absence
CATCHMENT: York Region (Seneca King Campus is in King Township — "Located on 282 hectares of woods, lake and fields **in York Region**")
DISABILITY_HOOK: n/a — the question was whether an inclusive post-secondary program for students with developmental disabilities exists locally.
METHOD (three legs): (1) **Seneca's own AEM sitemap** (found via robots.txt) — `senecapolytechnic.ca/aem.sitemap.xml`, LOADED-OK **200, 512,212 B, 3,645 URLs** — grepped `cice|community-integration|integration|disab|accessib|inclusive`: **ZERO hits for `cice` or `community-integration`**; the only matches are policy pages and one unrelated news release. (2) **The King Campus program list read directly** — `senecapolytechnic.ca/programs/bycampus/king.html`, LOADED-OK (200, 33,987 B, server-rendered): **all 28 programs enumerated**, none an inclusive-education program. (3) **Ontario-wide CICE enumeration** by WebSearch: Confederation · Georgian (Barrie/Owen Sound) · Sault · St. Lawrence · Mohawk · Durham · Humber · St. Clair — **every deliverer outside York Region**. Seneca is the only college with campuses in York (King Township; the Markham site is the "Seneca International Academy").
URLS: senecapolytechnic.ca/robots.txt — LOADED-OK · aem.sitemap.xml — LOADED-OK · programs/bycampus/king.html — LOADED-OK · **senecapolytechnic.ca/programs.html — 200 but JS-only, 604 KB of chrome with no program names (a trap)** · **search.html?q=CICE — 200 but an identical 29,052 B JS shell, no results (a trap)** · **humber.ca/explore-programs/…/cice — 403 CloudFront to WebFetch AND to r.jina.ai (an r.jina.ai 200 carrying the 403 body = BLOCKED, not thin); Humber's eligibility prose is NOT transcribed and is not asserted**
CURRENCY_EVIDENCE: Seneca site footer "© 2026 All rights reserved"; the campus program list is the current admissions list
FINDER_CONFIDENCE: **high** on the Seneca absence; **medium-high** on "none anywhere in York" (established from the college-list side, not by walking every Ontario college's campus roster)
ALREADY_CARRIED: no — and the critic left this UNRESOLVED
SUGGESTED_DISPOSITION: **ABSENCE** (a real answer, worth carrying as routing knowledge)
RATIONALE: **Settles the critic's one open question either way, as asked.** The routing value is high precisely because it is negative: **Seneca sits inside King Township and a York family will reasonably assume it is the local door — it is not.** The nearest CICE programs are Humber (Toronto/Etobicoke), Centennial and George Brown (Toronto), Durham (Oshawa) and Georgian (Barrie); a York family must travel out of region.
SOURCE_SECTION: 12_axes_a6a7.md — "AXIS A7 — CICE AT SENECA: SETTLED AS A VERIFIED ABSENCE"
