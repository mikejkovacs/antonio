# SUB-AGENT NORTH — County of Simcoe retro-completeness sweep
## NORTH SIMCOE: Midland, Penetanguishene, Tay, Tiny, Severn, Ramara, Oro-Medonte, Springwater

Status: IN PROGRESS (written early + re-saved per brief)

**Method note up front.** All 8 town sites returned HTTP 200. None are WordPress (no `/wp-json`). Seven expose a
full `sitemap.xml` (Midland 594 locs, Penetanguishene 1740, Tay 1546, Severn 486, Ramara 448, Oro-Medonte 313,
Springwater 231) — these were downloaded and enumerated in full, which is a complete URL census of those seven
sites at zero WebSearch cost. Tiny runs Drupal 10 and its `/sitemap.xml` soft-404s (returns the HTML homepage);
Tiny was enumerated instead from the full `href="/..."` link set of its homepage, which exposes its complete
main + section navigation tree.

Page text was extracted with a local Python fetcher that strips `<script>/<style>` but **keeps** markup that is
merely visually hidden — so eSolutionsGroup / Govstack accordion panels (which are present in the served HTML
and only collapsed by CSS) ARE captured. This is the failure mode the brief warns about; it is addressed at the
source-HTML level rather than by innerText. Where a claim rests on an accordion, that is stated.

---

## SECTION 1 — CANDIDATES

### Property Tax Relief for Low-Income Seniors and Low-Income Disabled Persons (Town of Midland)
- **What it is:** A municipal property-tax reduction of up to $250 applied against a year-over-year increase in property taxes, for low-income homeowners who are seniors on GIS/OW *or* persons with disabilities on ODSP.
- **Who runs it:** Town of Midland (municipal, lower-tier), under a County of Simcoe-wide framework — the program text says "Low-income homeowners in the County of Simcoe."
- **Catchment:** In the source's words: "Low-income homeowners in the County of Simcoe who meet certain criteria, and whose property taxes have increased over the previous year, may apply for a tax reduction of up to $250 against an eligible increase." Applications are handled by the Town of Midland office for Midland properties.
- **Disability hook (VERBATIM):** "This program has been established under Section 319 of the Municipal Act, 2001 and is open to residential property owners who are, or whose spouse is: 65 years of age or older and eligible for support under the Federal Guaranteed Income Supplement (GIS) program or Ontario Works; or **A disabled person of any age who is eligible for benefits under the Ontario Disability Support Program (ODSP).**"
- **Ages:** "A disabled person of **any age**" — explicitly not age-gated. Fully in the 0–65 population.
- **Cost / value:** Free to apply. Relief = the year-over-year tax increase, to a maximum of $250. The PDF gives a worked example: increase $200 → eligible $200; increase $600 → eligible $250; decrease → $0.
- **How to apply:** Paper application (2-page form, Parts 1–3) available at the Town of Midland Municipal Office, 575 Dominion Ave. Applicant declares status as "A. Low-Income Senior / B. Low-Income Disabled Person / C. Spouse of A or B". Must be the applicant's principal residence — "No relief can be granted for properties used on a seasonal or occasional basis, that are tenanted or are otherwise used for a purpose other than the owner's primary residence."
- **Deadline:** "Applications may be made once final tax bills have been issued and must be received by December 31st of the year for which relief is being requested."
- **URLs:**
  - Parent: `https://www.midland.ca/living-here/your-property/property-taxes/tax-relief-rebate-programs/` — **LOADED-OK 200**. Carries the "Relief for Low-Income Seniors & Persons with Disabilities" section.
  - Child (page): `https://www.midland.ca/media-manager/media-pages/forms-applications/tax-relief-application-for-low-income-seniors-persons-with-disabilities/` — **LOADED-OK 200**.
  - Child (the actual form, where all the eligibility prose lives): `https://media-003-ca.cdn.govstack.com/midland-ca/media/rffp04md/low-income-seniors-and-persons-with-disabilities.pdf` — **LOADED-OK 200, application/pdf, 1,417,204 bytes, 3 pages**, extracted locally with pypdf.
- **Contact:** Town of Midland, 575 Dominion Ave, Midland ON L4R 1R2. **705-526-4275 ext. 2226** — this extension is given in the PDF specifically for application help ("If you require assistance completing your application, please contact the Town office at 705-526-4275 ext. 2226 and staff will be happy help you through the application process."). General: service@midland.ca, 705-526-4275 ext. 2255 (site footer).
- **Currency evidence:** The form header carries a live "Taxation Year:" field and a December 31 deadline tied to "the year for which relief is being requested"; the hosting page is in the current sitemap and the site footer reads "© 2026 Town of Midland". The Municipal Act s.319 authority is current law.
- **Confidence:** HIGH. Verbatim ODSP eligibility, live PDF, named application-support phone extension, stated deadline.
- **Modality + provenance:** Sitemap enumeration of midland.ca surfaced the form URL by filename; the parent tax page was reached from the sitemap's `/property-taxes/tax-relief-rebate-programs/`; the PDF href was pulled by grepping the form page's raw HTML.
- **New?** **YES — NEW.** Nothing in the already-carried Simcoe list covers municipal property tax relief. The nearest carried item is "Ontario Renovates — Accessibility Modifications (County of Simcoe)", which is a different instrument.
- **IMPORTANT SCOPE NOTE FOR THE LEAD:** Section 319 relief is **mandatory** for upper/single-tier municipalities under the Municipal Act, and the County of Simcoe operates it county-wide with the *lower-tier* municipality taking the applications. So this program almost certainly exists in **all** of Midland, Penetanguishene, Tay, Tiny, Severn, Ramara, Oro-Medonte and Springwater, and across the rest of Simcoe. Midland is simply the town that publishes the eligibility prose most fully. I confirmed a second publication point at Severn (see below). **Recommend this be modelled as one County of Simcoe row with the lower-tier offices as intake points, not as eight municipal rows.**

### Mid-Pen Transit — Support Person Travels Free
- **What it is:** A support person accompanying a rider with a disability travels free on Midland/Penetanguishene conventional transit.
- **Who runs it:** Mid-Pen Transit, operated jointly by the Town of Midland and the Town of Penetanguishene (municipal). Governed by the Midland–Penetanguishene Transit Committee (listed on Penetanguishene's committees nav).
- **Catchment:** The Mid-Pen Transit conventional route network serving Midland and Penetanguishene.
- **Disability hook (VERBATIM):** "One support person can travel free on Mid-Pen Transit and must be able to assist with boarding and exiting, as well as manage the client's medical, behavioral, and personal needs." And, listed under "When is a support person required?": "If the passenger is prone to seizures or other medical conditions that require support · If the passenger needs physical assistance with mobility · If the passenger cannot travel alone · If the passenger poses a flight risk when left alone on the transit system · If the passenger displays unsafe or unacceptable behaviour that threatens safety."
- **Ages:** Not age-restricted. (Contrast: the separate Senior fare is 65+ Midland residents only, and Child 6-and-under is free.)
- **Cost / value:** Free for the support person. The accompanied rider pays the normal fare — Adult cash $3.25, Student $2.75.
- **How to apply:** No card or registration is described on the page — unlike Barrie Transit's Attendant Card or the LINX Support Person Card (both already carried), this appears to be an at-the-farebox policy. **This is a genuine gap in the published detail, not an omission in my reading** — I could find no application route published.
- **URLs:**
  - Parent: `https://www.midland.ca/getting-around/mid-pen-transit/` — in sitemap.
  - Child: `https://www.midland.ca/getting-around/mid-pen-transit/accessible-transit/` — **LOADED-OK 200**. This is where the support-person prose sits.
  - Child: `https://www.midland.ca/getting-around/mid-pen-transit/mid-pen-transit-fares-rates/` — **LOADED-OK 200**. Full fare table; confirms no low-income and no disability fare category exists.
- **Contact:** Town of Midland, 575 Dominion Avenue, service@midland.ca, 705-526-4275 ext. 2255 (from the Accessible Transit page footer). Smart Card / in-person service also at Penetanguishene Municipal Office, 10 Robert Street West.
- **Currency evidence:** The fares page cites current 2026 rates against "the Town of Midland's Composite Fee Schedule" and the Fees By-law (Transit Schedule); the same page describes the currently-live `midland.usetransit.com` Smart Card portal. Site footer "© 2026".
- **Confidence:** HIGH for the policy's existence and wording; MEDIUM on operational detail (no published application/card process).
- **Modality + provenance:** Sitemap enumeration of midland.ca → `/mid-pen-transit/accessible-transit/`.
- **New?** **YES — NEW.** The carried list has "Barrie Transit Attendant Card" and "Simcoe County LINX Support Person Card" but nothing for Mid-Pen Transit, which is the conventional transit system for the two largest North Simcoe towns.

### Township of Springwater — Camp & Recreation Inclusion Services
- **What it is:** The Township's published policy for supporting children and youth with disabilities in municipal camps and recreation programs — chiefly by admitting a family-provided inclusion support worker into the program.
- **Who runs it:** Township of Springwater, Recreation Department (municipal).
- **Catchment:** Township of Springwater municipal camps and recreation programs, run "in Elmvale, Minesing and Midhurst."
- **Disability hook (VERBATIM):** Under "How do I know if my child requires additional support? Additional support is required, if: Extra support is required at school · **A disability exists that could affect the safety of the participant or other participants in the camp** · Extra support is required at home for basic care · **Participant is associated with a support agency and/or program** · Participant has a safety plan with their educational institution · There are behaviours to be managed i.e.: biting, scratching, pinching, eloping etc."
  And: "Yes, you may provide your own support worker. We require that they provide us with a Vulnerable Sector Screening and sign a release of liability prior to attending a program with a participant... This type of support may be required if the individual requires frequent individual instruction/assistance/redirection and may require breaks from the program."
- **Ages:** Camps are for children and youth; minimum age is per-camp (generally turning 5 by September 4). LIT program for older youth. In-population (0–65).
- **Cost / value:** No fee is charged for the inclusion accommodation itself. **The Township does NOT supply a 1:1 worker** — the family supplies one: "A family member, friend, trained support person or social worker, at least 16 years of age, or older, can provide support."
- **How to apply:** "If you are interested in providing your own support person for an individual in a recreation program, please contact the Recreation Supervisor."
- **URLs:** `https://www.springwater.ca/recreation-culture/camps/` — **LOADED-OK 200**, the Inclusion Services block is an accordion on this page and was captured from source HTML. Parent `https://www.springwater.ca/recreation-culture/` — in sitemap.
- **Contact:** Supervisor of Recreation, Township of Springwater — 705-728-4784 x2053 (registration/transfers), 705-728-4784 x2380 (camp safe-arrival line), recreation@springwater.ca. All from this page.
- **Currency evidence:** Page states "Camps will run from Monday to Friday through July and August" and gives a 2026-dated age rule ("turning the minimum age by September 4, 2026"); it also carries a live "Spring & Summer Recreation Guide" and a Medication and Allergy Form. NB the registration sub-block still reads "Registration is now open for **2025** Springwater Summer Camps" — a stale line beside 2026-dated content.
- **Confidence:** MEDIUM-HIGH. The eligibility prose is explicit and verbatim; but this is an accommodation *policy*, not a funded support — and the caveat below is material.
- **CAVEAT THAT MUST TRAVEL WITH THIS ROW:** Springwater also publishes hard exclusions on the same page: campers "be fully potty trained and washroom independent (no pull-ups)... Campers who are unable to be fully independent may result in the camper's removal from the program," and "The Township of Springwater reserves the right to re-evaluate a participant's registration if: The participant's needs cannot be safely met · The participant poses a danger to themselves or others · Staff are unable to meet the care level necessary." This is exactly the title-vs-prose trap in the brief: the section is called "Inclusion Services" but the operative terms are conditional and place the support burden on the family.
- **Modality + provenance:** Sitemap enumeration → bulk keyword scan of 22 recreation/camp/waterfront pages → this page returned the `inclusion support worker` and `A disability exists` hits.
- **New?** **YES — NEW.** Settles the `adapted_inclusive_recreation` open cell for Springwater in the affirmative.

### **CORRECTION** — Recreation Fee Assistance Program (Oro-Medonte) [ALREADY CARRIED]
- **What changed:** The program is **still live**, but it is no longer administered by the Township directly. It is now delivered in partnership with a charity, **We Are The Villagers**, which "will manage and distribute the recreation fee assistance funds on behalf of the Township." Applications are made **on the We Are The Villagers website, not the Township's**. If our row shows the Township as the intake point, that route is wrong.
- **Verbatim:** "The Township of Oro-Medonte, in partnership with **We Are The Villagers**, is committed to making recreation accessible to all residents. Through the Recreation Fee Assistance Program, eligible residents can receive financial assistance to help reduce the cost of participating in recreational activities. **Program Overview: We Are The Villagers will manage and distribute the recreation fee assistance funds on behalf of the Township.** ... **How to Apply — Residents can apply directly through the We Are The Villagers website.**"
- **Requirements as published:** "Proof of residency in Oro-Medonte · Identification for each household member applying · Documentation of household income or financial need."
- **Disability hook:** **NO-ELIGIBILITY-PROSE.** The published criteria are residency + identification + income/financial need. No disability stream, no ODSP auto-qualification, no support-person provision. Included here only because it is already carried.
- **Cost / value:** **No dollar figure is published on the Township page.** If our row carries a dollar amount, it is not currently corroborated by this source.
- **URLs:** `https://www.oro-medonte.ca/playing-here/recreational-programs/recreation-fee-assistance-program/` — **LOADED-OK 200**. Parent `https://www.oro-medonte.ca/playing-here/recreational-programs/` — **LOADED-OK 200**, carries the same summary.
- **Confidence:** HIGH on the delivery-agent change (stated twice, verbatim, on the Township's own page).
- **New?** Correction to a carried row.

### **CORRECTION** — Affordable Recreation Program (Township of Tiny) [ALREADY CARRIED]
- **What changed:** Still live, and now considerably more specified than a generic fee subsidy. Three concrete mechanics that a caregiver needs and that our row may not carry:
  1. **A fee-deferral limb, separate from the subsidy:** "Through the Affordable Recreation Program, you can delay payment of registration fees until three weeks before your program starts." This lets a family hold a spot before money is available — operationally distinct from a discount.
  2. **A hard cap and a tiered allocation:** "There is a maximum funding allocation of **$500 per family per year**." Funding is distributed 100% of registration fee for 1 activity for 1 registrant; 75% for a second registrant; 50% for a third; 25% for a fourth. "Each registrant may receive funding for a maximum of one activity. Funding will be allocated first to the program with the highest value." Distribution is "first-come, first-served."
  3. **Same third-party administrator as Oro-Medonte:** "The township partners with **We Are The Villagers** to determine funding eligibility." Applicants must "be prepared to provide detailed financial, budget, and tax information for We Are The Villagers." Registration runs through a **Play Portal** account; approval lands as "a credit on your Play Portal account" and "the credit must be used before December 31 of the current year."
  4. **Deadline:** "Apply for funding at least 2 weeks before your program's start date to be eligible."
  5. **Alternate funders named by the Township:** "submit your receipt and apply for financial assistance through one of the following organizations: We Are The Villagers, **Jumpstart**, or **Youth Reach**."
- **Disability hook:** **NO-ELIGIBILITY-PROSE.** Purely income/financial-need tested. Flagged for the lead — see the precedent question at the end of this section.
- **URLs:** `https://www.tiny.ca/recreation-community/programs-and-registration/affordable-recreation-program` — **LOADED-OK 200** (Drupal; content captured from source HTML). Short URL `tiny.ca/affordable-rec` is advertised on Tiny's day-camps page. Parent `https://www.tiny.ca/recreation-community/programs-and-registration` — reachable from homepage nav.
- **Currency evidence:** Page cross-references live 2026 day-camp registration and a currently-operating Play Portal; the day-camps page (LOADED-OK 200) points to it for the current season.
- **Confidence:** HIGH.
- **New?** Correction/enrichment to a carried row.

### We Are The Villagers — recreation fee-assistance administrator for two North Simcoe townships
- **What it is:** A charity that assesses eligibility for, and distributes, municipal recreation fee-assistance funds on behalf of Ontario municipalities — in this county for **both** the Township of Tiny and the Township of Oro-Medonte.
- **Who runs it:** We Are The Villagers (charity / third-party administrator).
- **Catchment:** For our purposes: residents of the Township of Tiny and the Township of Oro-Medonte, per each township's own page.
- **Disability hook:** **NO-ELIGIBILITY-PROSE** found on the municipal pages that name it. I did not independently load the We Are The Villagers site (see Section 3 — flagged as an unclosed item).
- **How to apply:** Via the We Are The Villagers website, linked from both townships.
- **URLs:** Named and linked verbatim from `https://www.oro-medonte.ca/playing-here/recreational-programs/recreation-fee-assistance-program/` (LOADED-OK 200) and `https://www.tiny.ca/recreation-community/programs-and-registration/affordable-recreation-program` (LOADED-OK 200).
- **Confidence:** HIGH that it is the operative intake body for two carried programs; LOW on its own program detail — **not verified against a non-municipal source, so it does not yet clear evidence test 1.**
- **New?** **YES — NEW as an organisation.** It is not in the carried organisation list, yet it is the actual application route for two carried programs. **Recommend the lead assign a follow-up to model it properly.**

### BGC North Simcoe — operator of Penetanguishene's municipal summer day camp, with a fee subsidy
- **What it is:** The Boys & Girls Club that runs the Town of Penetanguishene's summer day camp, and offers its own fee subsidy for it.
- **Who runs it:** BGC North Simcoe (charity), delivering a municipal camp.
- **Catchment:** Town of Penetanguishene summer day camp registrants.
- **Disability hook:** **NO-ELIGIBILITY-PROSE** for the subsidy — the published prose is financial only: "At BGC North Simcoe, we understand that program fees can be a challenge... Financial assistance may be available through our subsidy program." And "We at BGC North Simcoe never want program fees to be a barrier in accessing our programs. If you are in need of financial support, please reach out." The only inclusion-adjacent language is a camper conduct value: "Be inclusive and accepting of one another and our differences." That is not eligibility prose.
- **Cost / value:** Not published; "request an application form."
- **How to apply:** "Contact us at club@bgcnorthsimcoe.com for more information and to request an application form."
- **URLs:** `https://www.penetanguishene.ca/recreation-and-culture/summer-day-camp/` — **LOADED-OK 200** (25,852 chars of extracted text). Also referenced from Penetanguishene's Access to Affordable Recreation page as a covered cost.
- **Contact:** club@bgcnorthsimcoe.com (from the Town's page).
- **Currency evidence:** The page carries the current camp week-by-week programme.
- **Confidence:** MEDIUM. Existence and contact are solid; there is no disability hook, so **as published this does not clear the scope bar** — it is a generic low-income subsidy. Reported for completeness because it is the operator of a municipal camp.
- **New?** New as an organisation, but **I do not recommend shipping it** on this evidence.

### Access to Affordable Recreation Subsidy Program (Town of Penetanguishene) — REPORTED BUT DOES NOT CLEAR THE SCOPE BAR
- **What it is:** A municipal recreation fee subsidy covering rec programs, 55+ Centre and Museum memberships, BGC day camp, and approved third-party programs.
- **Who runs it:** Town of Penetanguishene, Recreation & Community Services (municipal).
- **Catchment:** "The Access to Affordable Recreation Policy, extends to residents of Penetanguishene, regardless of age." / "Anyone who resides within the Town of Penetanguishene can apply."
- **Disability hook:** **NO-ELIGIBILITY-PROSE.** I pulled the actual application PDF and the test is purely income: "Household income will be determined using the Notice of Assessment document from the CRA. A Notice of Assessment must be provided by all adults and household members with income... The Notice of Assessment(s) will be compared to **Statistics Canada Low Income Measure** to confirm eligibility." No ODSP route, no disability stream, no support-person provision.
- **Ages:** "regardless of age" — explicitly all ages.
- **Cost / value:** Covers: "Recreation programs directly delivered by the Recreation & Community Services Department · Annual Membership Fee for the Penetanguishene 55+ Centre · Annual Membership Fee for the Penetanguishene Centennial Museum · Registration in a Day Camp hosted by BGC North Simcoe · Registration in recreation programs offered by third-party organizations as approved by the town." No percentage or dollar cap published.
- **How to apply:** "Complete an application form, in person at Townhall or by emailing recreation@penetanguishene.ca."
- **URLs:**
  - `https://www.penetanguishene.ca/recreation-and-culture/recreation-programs/access-to-affordable-recreation/` — **LOADED-OK 200**.
  - Application PDF: `https://www.penetanguishene.ca/media/cofc3ehp/access-to-affordable-recreation-application-fillable.pdf` — **LOADED-OK 200, application/pdf, 114,895 bytes, 1 page**, extracted with pypdf.
- **Contact:** Danielle Torrie, Recreation & Community Services Admin, 705-549-7453 ext. 231, dtorrie@penetanguishene.ca (from the web page); the PDF gives dbrown@penetanguishene.ca and 705-549-7453 ext. 231 — **the two sources disagree on the mailbox**, worth a note. Town of Penetanguishene, 10 Robert Street West, Penetanguishene ON L9M 2G2.
- **Currency evidence:** Live fillable application PDF; page is in the current sitemap; contact named to a specific staff member.
- **Confidence:** HIGH on the facts; the scope call is the issue, not the evidence.
- **New?** **YES — new, and it fills the `recreation_fee_subsidy` cell for Penetanguishene.** But it has no disability hook.
- **PRECEDENT QUESTION FOR THE LEAD — please adjudicate, do not let me decide it:** the brief's scope rule excludes "generic low-income programs with no disability hook." Penetanguishene's program has none. **But we already carry three programs of exactly this shape** — Collingwood Affordable Recreation, Township of Tiny Affordable Recreation, and Oro-Medonte Recreation Fee Assistance — and I confirmed above that Tiny's and Oro-Medonte's published criteria are *also* purely income-tested with no disability hook. So the carried set is already inconsistent with a strict reading of the rule. Either (a) rec fee subsidies are carried as a category regardless of hook, in which case Penetanguishene and any others found should ship, or (b) the rule holds, in which case three carried rows are candidates for removal. **I flag it rather than resolve it.**

---

## SECTION 2 — VERIFIED ABSENCES
(in progress — see below)

## SECTION 3 — HUNT RECORD
(in progress — see below)

ran out of search: no
