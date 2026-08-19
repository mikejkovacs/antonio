# SUB-AGENT NORTH — County of Simcoe retro-completeness sweep
## NORTH SIMCOE: Midland, Penetanguishene, Tay, Tiny, Severn, Ramara, Oro-Medonte, Springwater

Status: COMPLETE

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


### Wheels 4 Wheels (Huronia Seniors' Volunteer Care Team)
- **What it is:** A volunteer-run wheelchair-accessible transportation service for North Simcoe, for medical and social trips.
- **Who runs it:** Huronia Seniors' Volunteer Care Team (HSVCT) — a volunteer-based registered charity.
- **Catchment:** "Wheelchair accessible transportation serving **North Simcoe**." That is Midland, Penetanguishene, Tay and Tiny — i.e. four of my eight towns.
- **Disability hook (VERBATIM):** "Wheelchair accessible transportation serving North Simcoe. **Clients must be wheelchair dependent.** For safety reasons, **clients must travel with responsible escorts who are physically able to assist them in case of emergencies.** Medical and social trips welcome."
- **Ages:** Not age-restricted in the directory entry despite the operator's "Seniors" name — the stated test is wheelchair dependence, not age. **This is a title-vs-prose case in our favour:** the organisation is called *Huronia Seniors' Volunteer Care Team*, but the published eligibility for this service is a disability test.
- **Cost / value:** Not published in the directory entry. HSVCT is "funded through donations and continuing fundraising projects, and charitable receipts are issued for tax purposes."
- **How to apply:** Phone dispatch to arrange trips.
- **URLs:**
  - `http://wheels4wheels.webs.com` and `https://wheels4wheels.webs.com` — **DEAD, curl exit 000 (no connection established), both schemes.** Webs.com as a host has been discontinued. **This is a stale link published on the Township of Tiny's live accessibility page** — see the correction note below.
  - Directory entry that carries the service description: `https://www.tay.ca/media/uo0js5fe/north-simcoe-seniors-directory-transportation.pdf` — **LOADED-OK 200, application/pdf, 195,904 bytes, 3 pages**, extracted with pypdf. Hosted by the Township of Tay.
  - Third-party listing: `https://www.yellowpages.ca/bus/Ontario/Midland/Wheels-4-Wheels/7742915.html` — surfaced via WebSearch (not loaded directly).
- **Contact:** **705-526-5566**; w4wdispatch@gmail.com and wheels4wheels@gmail.com; **658 King Street, Midland, ON**. All from the Tay-hosted directory PDF. A third source gives wheels4wheels.5566@gmail.com.
- **Currency evidence:** WEAK — this is the honest weak point. The directory PDF is undated, and the only web presence I could find is dead. The phone number is corroborated across three independent sources (Tiny's accessibility page, the Tay directory PDF, and a Yellow Pages listing), and the search result states the service has operated "since 2000," but **I have no dated artefact proving it is running today.**
- **Confidence:** MEDIUM. Entity and eligibility prose are well corroborated across three sources; currency is not established.
- **Modality + provenance:** Township of Tiny accessibility page → "Accessible Transportation Services: Wheels 4 Wheels" → WebSearch on the name + phone number → Tay-hosted North Simcoe seniors directory PDF.
- **New?** **YES — NEW.** The carried list has Community Reach, LINX PLUS+ and South Georgian Bay TransitPLUS, but not Wheels 4 Wheels or HSVCT. **Recommend: do NOT ship until a phone check or a dated source confirms current operation.** Flagging rather than asserting.

### Snow Angels Canada (promoted by Township of Tiny; named as used by Severn and Ramara)
- **What it is:** A volunteer-matching platform through which residents who cannot clear their own snow are connected with neighbourhood volunteers to clear driveways, sidewalks and windrows.
- **Who runs it:** Snow Angels Canada (a national volunteer platform, originated in London, Ontario in 2015). **Not owned or operated by any of these municipalities** — the townships promote it.
- **Catchment:** Per the Township of Tiny's page: "Local municipalities who utilize or promote the platform include the City of Barrie, Town of Wasaga Beach, Town of Collingwood, Town of Innisfil, **Severn Township**, Town of Aurora, York Region and **Ramara Township**" — plus the Township of Tiny itself, whose page this is.
- **Disability hook (VERBATIM):** "Snow Angels Canada is a volunteer-driven snow removal program to assist seniors and **persons with disabilities** who may be unable to clear the snow from their sidewalk, driveway, or windrow." And: "Snow Angel clients are typically older adults and **those with physical disabilities**."
- **Ages:** Not age-restricted. "Anyone in need of support can request this service."
- **Cost / value:** Free — volunteer-based.
- **How to apply:** "Sign up on the Snow Angels Canada website." Self-serve matching; no municipal intake.
- **URLs:**
  - `https://www.tiny.ca/recreation-community/volunteer-opportunities/snow-angels` — **LOADED-OK 200.** The primary municipal source.
  - `https://www.snowangelscanada.ca` — **LOADED-OK 200**, redirects to `https://snowangelscanada.ca/`. Platform is live.
  - `https://www.tiny.ca/services/accessibility` — **LOADED-OK 200.** Also lists Snow Angels under Accessibility Resources.
- **Contact:** Via the platform. Township of Tiny Clerk's Department 705-526-4204 / clerks@tiny.ca for municipal questions.
- **Currency evidence:** The platform domain resolves and serves a live site today. Tiny's page records a dated municipal decision chain: "at its **March 17, 2021** Committee of the Whole meeting, Council approved the Accessibility Advisory Committee's request to investigate the feasibility of the Snow Angels Program for the 2022 winter season. As a result, Council approved the promotion of a volunteer-driven snow removal program..."
- **Confidence:** HIGH that Tiny promotes it and that the platform is live. **MEDIUM on Severn and Ramara** — that claim comes from Tiny's page, not from Severn's or Ramara's own sites. I checked Ramara's winter-control page directly (`https://www.ramara.ca/living-here/roads/winter-control/` — **LOADED-OK 200**) and it does **not** mention Snow Angels; Severn's sitemap has no snow-angels page. So Tiny's list may be out of date for those two.
- **CAVEAT THAT MUST TRAVEL WITH THIS ROW:** this is a volunteer matching platform, not a guaranteed service. "Although the Township of Tiny does not own or operate the online platform, the township encourages residents to sign up." Whether anyone is actually matched depends on local volunteer supply. Do not present it to a caregiver as a service that will definitely arrive.
- **New?** **YES — NEW.** Settles `snow_or_yard_assistance` in the affirmative for Tiny (firmly) and probably Severn and Ramara.
- **Cross-area note for the lead:** the same page names **Barrie, Wasaga Beach, Collingwood and Innisfil** as promoting Snow Angels. Barrie is the lead's site; Wasaga Beach, Collingwood and Innisfil are outside my eight. Passing that on.

### Tay Township Accessibility and Functional Needs Registry (AFNR)
- **What it is:** A voluntary, confidential municipal registry that flags to police, fire and EMS that a person at a given address has a disability that could hinder evacuation, so responders can check on them and pre-contact them when an emergency is anticipated.
- **Who runs it:** Township of Tay Fire and Emergency Services (municipal).
- **Catchment:** Township of Tay residents. Form pick-up at "the Municipal Office located at 450 Park Street, Victoria Harbour."
- **Disability hook (VERBATIM):** "Do you or a loved one have medical, access, or functional needs that would place you at higher risk during an emergency event? ... **If you are on oxygen, have a physical disability that would make it difficult to evacuate or have other medical needs**, you are strongly encouraged to fill out the Tay Township Accessibility and Functional Needs Registry as part of your Emergency Preparedness Plan." And from the launch release: "The information gathered from the Accessibility and Functional Needs Registry will be used to alert public safety responders (police, fire, and EMS) that **an individual residing at a specific address has a disability that may hinder evacuation or transport.**"
- **Ages:** Not age-restricted. NB it is surfaced under Tay's "Seniors" page, but the eligibility prose is disability/functional-need based, not age based — **another case where the URL path would have misled and the prose did not.**
- **Cost / value:** Free.
- **How to apply:** Online form at `tay.ca/AFNR`, or paper pick-up at the Municipal Office, 450 Park Street, Victoria Harbour, Mon–Fri 8:30 a.m.–4:30 p.m.
- **URLs:**
  - `https://www.tay.ca/AFNR` — **301 REDIRECT → `https://forms.tay.ca/Fire-Department/FNR-Form`, LOADED-OK 200.** The lowercase `https://www.tay.ca/afnr` resolves identically.
  - `https://www.tay.ca/living-here/seniors/` — **LOADED-OK 200.** Carries the registry description.
  - `https://www.tay.ca/news/tay-township-fire-department-launches-accessibility-and-functional-needs-registry/` — **LOADED-OK 200.** The launch news release.
- **Contact:** **Jenny — jduffy@tay.ca, 705-534-7248 x262** ("If you require additional assistance with this form please reach out to Jenny"). Programme owner: Shawn Aymer, General Manager Protective and Development Services / Fire Chief / Community Emergency Management Coordinator — 705-534-7248 x253, saymer@tay.ca.
- **Currency evidence:** The live form endpoint `forms.tay.ca/Fire-Department/FNR-Form` returns 200 today; a dedicated launch news release exists; the hosting page is in the current sitemap and carries a current site alert dated August 27, 2026.
- **Confidence:** HIGH. Live form, named staff contact with direct extension, dedicated press release, verbatim disability eligibility.
- **Modality + provenance:** Sitemap enumeration of tay.ca → `/living-here/seniors/` (found via a keyword scan that deliberately included `/seniors/` paths precisely because the brief warns not to trust URL paths) → the registry → then the news release found by re-grepping the sitemap for "registry".
- **New?** **YES — NEW.** A genuinely distinct service type; nothing comparable in the carried Simcoe set.

### Red Cross Simcoe Muskoka — Rides & Transportation
- **What it is:** A transportation program helping eligible clients travel to adult programs, hospitals, doctors' appointments, shopping and other health-and-wellbeing activities.
- **Who runs it:** Canadian Red Cross, Simcoe Muskoka Branch (charity).
- **Catchment:** Simcoe Muskoka branch territory — covers all eight of my towns.
- **Disability hook (VERBATIM):** "Transportation program that offers eligible clients assistance in travel to adult programs, hospitals, doctors' appointments, shopping or other activities related to health and wellbeing. **Eligibility: Elderly or disabled.** Cost varies depending on destination."
- **Ages:** "Elderly **or** disabled" — the disjunction means disability qualifies independent of age, so in-population.
- **Cost / value:** "Cost varies depending on destination."
- **How to apply:** Phone **705-721-3313**.
- **URLs:** Listed in `https://www.tay.ca/media/uo0js5fe/north-simcoe-seniors-directory-transportation.pdf` — **LOADED-OK 200** (the directory gives `www.redcross.ca/in-your-community/ontario/nutrition-and-transportation/transportation/simcoe-muskoka-branch-transportation`). **I did not load the redcross.ca URL itself** — flagged as unverified.
- **Contact:** 705-721-3313.
- **Currency evidence:** WEAK — undated directory entry only.
- **Confidence:** LOW-MEDIUM. Clean disability eligibility prose, but single-source and the primary URL is unloaded.
- **New?** **YES — new**, but **not ready to ship.** Recommend a verification pass.

### CT Link
- **What it is:** A service that arranges transportation for Simcoe County residents to medical appointments inside and outside the county.
- **Who runs it:** CT Link.
- **Catchment:** "residents of Simcoe County" — covers all eight towns.
- **Disability hook:** **NO-ELIGIBILITY-PROSE.** The directory entry describes a medical-transport booking service with no disability test stated. Reported for completeness only.
- **Cost / value:** "Cost varies depending on destination."
- **How to apply:** "Individuals must request transportation on the website. **211 can be called to help book transportation.**"
- **URLs:** `www.ctlink.ca` per the directory; **NOT LOADED.** Source: the Tay-hosted directory PDF (LOADED-OK 200).
- **Confidence:** LOW. Single undated source, no disability hook, primary URL unverified.
- **New?** New, but **does not clear the scope bar as published.**

### Minor note — Midland fire-hydrant snow clearing assistance (NOT a driveway service)
Midland's winter page offers help clearing snow from fire hydrants for people who cannot do it themselves: "If you're **physically unable** to remove the snow or ice, please email service@midland.ca or call **705-526-4275 x2255** to request assistance from Water Services." Source: `https://www.midland.ca/getting-around/roads/winter-road-sidewalk-maintenance/` — **LOADED-OK 200**. **This is not driveway or windrow clearing** and should not be recorded as satisfying `snow_or_yard_assistance`. Noted so a later sweep does not mistake it for one.

### Minor note — Oro-Medonte: an accessible parking permit does NOT exempt you from the municipal resident permit
Oro-Medonte's parking FAQ answers this directly: "**If I have a valid accessible parking permit, do I require a digital resident parking permit? Yes**, you do require a digital resident parking permit to ensure you can park for free." Source: `https://www.oro-medonte.ca/living-here/municipal-law-enforcement/parking/` — **LOADED-OK 200, browser-verified via `document.body.textContent`**. This is a source-stated answer to the `accessible_parking_municipal` cell in the negative, and it is the kind of thing a caregiver would otherwise assume the other way.

---

## SECTION 2 — VERIFIED ABSENCES

**Methods used, named:**
- **(A) Full sitemap enumeration** — the complete `<loc>` set for the seven sitemap-bearing towns, filtered by keyword. An absence by this method means no page with a matching URL exists on the site at all.
- **(B) Source-HTML text extraction** — local Python fetch that strips only `<script>`/`<style>`, so CSS-collapsed accordion panels ARE captured. This is what defeats the collapsed-accordion trap.
- **(C) Browser `document.body.textContent`** — real Chrome via MCP, post-JS, per the brief's required method.
- **(D) Source statement** — the municipality states in its own words that it does not provide the service. Strongest form.
- **(E) Homepage nav-tree enumeration** — used for Tiny, whose sitemap soft-404s.

### recreation_fee_subsidy
| Town | Finding | Method | Source URL |
|---|---|---|---|
| Midland | **ABSENT.** No fee-assistance/subsidy page in the 594-URL sitemap; recreation landing and recreation-programs pages carry no subsidy content. | A + B + **C** (browser textContent on the recreation-programs page returned only footer "Accessibility" nav chrome, 9,734 chars) | `https://www.midland.ca/explore-play/recreation/recreation-programs/` |
| Penetanguishene | **PRESENT** — Access to Affordable Recreation (Section 1). Income-tested, no disability hook. | A + B + PDF | `https://www.penetanguishene.ca/recreation-and-culture/recreation-programs/access-to-affordable-recreation/` |
| Tay | **ABSENT.** No match in the 1,546-URL sitemap; rec-programs page carries no subsidy content. | A + **C** (browser textContent, 8,230 chars, nav chrome only) | `https://www.tay.ca/parks-recreation-and-culture/sports-and-recreation-programs/` |
| Tiny | **PRESENT** — Affordable Recreation Program (already carried; corrected in Section 1). | E + B | `https://www.tiny.ca/recreation-community/programs-and-registration/affordable-recreation-program` |
| Severn | **ABSENT.** No match in the 486-URL sitemap. The Grants and Funding page funds organisations and events, not individuals' rec fees, and explicitly excludes individuals: "grants will not be approved to sponsor an individual athlete or team for a competition or to subsidize participation in a sports event." | A + B + **C** (browser textContent, 13,226 chars) + **D** | `https://www.severn.ca/play-and-explore/recreation-programs/` and `https://www.severn.ca/our-government/grants-and-funding/` |
| Ramara | **ABSENT** as a named program. No match in the 448-URL sitemap. Day-camps page offers only ad-hoc payment arrangements, not a subsidy: "We do allow for payment arrangements... Speak to our Camp Office and we will work with you to consider multiple transactions or when subsidy payments are being assessed" — this refers to *external* subsidies being assessed, not a Ramara program. | A + B + **C** (browser textContent, 11,168 chars) | `https://www.ramara.ca/recreation-and-community/recreation-and-registration/programs-and-courses/` |
| Oro-Medonte | **PRESENT** — Recreation Fee Assistance (already carried; corrected in Section 1). | A + B | `https://www.oro-medonte.ca/playing-here/recreational-programs/recreation-fee-assistance-program/` |
| Springwater | **ABSENT — and terminated, by source statement with a date.** "Effective **March 5, 2025**, the Community Assistance Program has been officially concluded. This initiative previously supported residents, families, individuals, and non-profit charitable organizations within Springwater." The only surviving grant is the International Competition Grant for young athletes competing internationally — no disability hook, not a fee subsidy. | A + B + **D (dated)** | `https://www.springwater.ca/living-here/grants-and-assistance-programs/` |

### adapted_inclusive_recreation
| Town | Finding | Method | Source URL |
|---|---|---|---|
| Midland | **ABSENT.** No adapted/inclusive programming, no inclusion worker, no accessible-swim offering. Only generic prose ("a dynamic and inclusive recreational culture"), which is not a program. | A + B + **C** | `https://www.midland.ca/explore-play/recreation/` |
| Penetanguishene | **ABSENT at the Town level.** Camp is contracted to BGC North Simcoe; no inclusion-support provision published. Arena page browser-checked — no support-person or adapted provision. | A + B + **C** | `https://www.penetanguishene.ca/recreation-and-culture/recreation-facilities/penetanguishene-memorial-community-centre-arena/` |
| Tay | **ABSENT.** | A + **C** | `https://www.tay.ca/parks-recreation-and-culture/sports-and-recreation-programs/` |
| Tiny | **ABSENT.** The Sport Loaner Kit programme (disc golf, pickleball, tennis, bocce, sit-and-spin bike, soccer, horseshoes, volleyball, skates) is **generic sports equipment, not adaptive equipment** — I read every kit description and none is adapted. | E + B | `https://www.tiny.ca/recreation-community/programs-and-registration/affordable-recreation-program` |
| Severn | **ABSENT.** Day-camp page describes only generic staff "inclusion services" training with no participant-facing provision; camps require campers be "fully toilet-trained." | A + B + **C** | `https://www.severn.ca/play-and-explore/recreation-programs/children-and-youth-programs/day-camps/` |
| Ramara | **ABSENT as a program.** Staff receive "accessibility... and inclusion services" training, but no participant-facing adapted programming or inclusion worker is offered. | A + B | `https://www.ramara.ca/recreation-and-community/recreation-and-registration/day-camps/` |
| Oro-Medonte | **ABSENT.** | A + B | `https://www.oro-medonte.ca/playing-here/recreational-programs/` |
| Springwater | **PRESENT** — Inclusion Services (Section 1). Family-provided support worker admitted; Township does not supply one. | A + B (accordion captured from source HTML) | `https://www.springwater.ca/recreation-culture/camps/` |

### snow_or_yard_assistance
| Town | Finding | Method | Source URL |
|---|---|---|---|
| Midland | **ABSENT for windrows/driveways — by explicit source statement.** "**The Town does not clear windrows.** ... The Town has **no resources to support residents** in removing snow that has fallen onto their property." (Hydrant-clearing help exists but is a different thing — see Section 1 minor note.) | B + **D** | `https://www.midland.ca/getting-around/roads/winter-road-sidewalk-maintenance/` |
| Penetanguishene | **ABSENT.** Winter maintenance page describes only municipal road/sidewalk/parking-lot clearing; no resident-assistance program. NB a news item indicates council "endorsed looking into a volunteer program aimed at neighbourly snow removal" — i.e. under consideration, not operating. | A + B | `https://www.penetanguishene.ca/living-here/roads-and-infrastructure/winter-maintenance/` |
| Tay | **ABSENT — by explicit source statement.** "**It is the responsibility of the resident to remove the snow from the end of the driveway, as this is not a service the Township provides.**" | B + **D** | `https://www.tay.ca/living-here/roads-and-construction/winter-maintenance/` |
| Tiny | **PRESENT** — promotes Snow Angels Canada (Section 1). | E + B | `https://www.tiny.ca/recreation-community/volunteer-opportunities/snow-angels` |
| Severn | **UNSETTLED, leaning present.** Tiny's page names "Severn Township" as promoting Snow Angels, but Severn's own 486-URL sitemap has no snow-angels page and no winter-maintenance page (`/our-community/roads-and-parking/winter-maintenance/` → **404**). Third-party claim, not self-corroborated. | A + third-party statement | `https://www.tiny.ca/recreation-community/volunteer-opportunities/snow-angels` |
| Ramara | **UNSETTLED, leaning present.** Same third-party claim from Tiny. I loaded Ramara's own winter-control page directly and it contains **no** Snow Angels mention — only generic advice on where to pile snow. | A + B + third-party statement | `https://www.ramara.ca/living-here/roads/winter-control/` (**LOADED-OK 200**) |
| Oro-Medonte | **ABSENT.** No snow-assistance page in the 313-URL sitemap. | A | sitemap enumeration |
| Springwater | **ABSENT — by explicit source statement.** "Snow plowed onto your driveway from the road is called a windrow. **It is your responsibility to clear windrows on your property.**" | B + **D** | `https://www.springwater.ca/living-here/roads-and-sidewalks/winter-maintenance/` |

### accessible_parking_municipal
| Town | Finding | Method | Source URL |
|---|---|---|---|
| Midland | **NO MUNICIPAL BENEFIT.** Designated spaces only, quantified: "There are **11 Accessible Parking Permit spaces** located in the downtown core, **21 spaces** located throughout the municipal parking lots, and **6** located at the Town Dock." No fee exemption and no time-limit exemption for APP holders; downtown parking is free for everyone anyway, with a 2-hour limit. | A + B + **C** | `https://www.midland.ca/getting-around/parking/` |
| Penetanguishene | **ABSENT.** No accessible-parking benefit in the 1,740-URL sitemap. | A | sitemap enumeration |
| Tay | **ABSENT.** Parking and winter-parking pages carry no accessible-parking provision. | A + B | `https://www.tay.ca/living-here/parking/` |
| Tiny | **NO MUNICIPAL BENEFIT.** The by-law only enforces provincial APP rules — parking is prohibited "where signs regarding Disabled Parking have been erected and are on display, **unless they display a valid Accessible Parking Permit**." Beach Pay & Display is $3.13/hr with no APP exemption; the Resident Parking Permit ($0 first, $30 second) has no disability provision. | E + B | `https://www.tiny.ca/services/municipal-law-enforcement/parking-enforcement` |
| Severn | **NO MUNICIPAL BENEFIT.** Restates the provincial rule: to use an accessible space you must "properly display an accessible parking permit in your vehicle" and "be an individual with a disability or be transporting someone with a disability." That is the provincial APP, which we already carry. | A + B | `https://www.severn.ca/our-community/roads-and-parking/parking/` |
| Ramara | **ABSENT.** Parking page is generic; no accessible-parking provision. | A + B | `https://www.ramara.ca/recreation-and-community/parking-in-ramara/` |
| Oro-Medonte | **ABSENT — and explicitly ruled out by source statement.** "If I have a valid accessible parking permit, do I require a digital resident parking permit? **Yes**, you do require a digital resident parking permit to ensure you can park for free." | A + **C** + **D** | `https://www.oro-medonte.ca/living-here/municipal-law-enforcement/parking/` |
| Springwater | **ABSENT.** Parking page covers only the overnight winter ban (2–7 a.m., Nov 1–Mar 31); no accessible-parking provision. | A + B | `https://www.springwater.ca/living-here/roads-and-sidewalks/parking/` |

### camp_subsidy (municipal camp fee subsidy AND inclusion/1:1 support at municipal camps)
| Town | Finding | Method | Source URL |
|---|---|---|---|
| Midland | **NO MUNICIPAL CAMP FOUND, therefore no camp subsidy.** No camp page in the 594-URL sitemap. | A | sitemap enumeration |
| Penetanguishene | **SUBSIDY PRESENT (via operator), INCLUSION ABSENT.** Camp run by BGC North Simcoe, which offers a discretionary fee subsidy with no disability hook and no published value. No 1:1/inclusion support published. | A + B | `https://www.penetanguishene.ca/recreation-and-culture/summer-day-camp/` |
| Tay | **NO MUNICIPAL CAMP FOUND.** No camp page in the 1,546-URL sitemap. | A | sitemap enumeration |
| Tiny | **SUBSIDY PRESENT, INCLUSION ABSENT.** Camps are covered by the Affordable Recreation Program ($500/family/yr cap, tiered) — the day-camps page routes there. No inclusion or 1:1 support published. | E + B | `https://www.tiny.ca/recreation-community/programs-and-registration/day-camps` |
| Severn | **BOTH ABSENT.** Camps are $140/week (5-day) or $112 (4-day), extended care $25/week; no subsidy is offered and no inclusion support is described. Ratios are 1:8 and 1:10 — group ratios, not 1:1. Campers "must be fully toilet-trained." | A + B + **C** | `https://www.severn.ca/play-and-explore/recreation-programs/children-and-youth-programs/day-camps/` |
| Ramara | **BOTH ABSENT.** Only ad-hoc payment arrangements; staff inclusion *training* but no participant-facing support. | A + B | `https://www.ramara.ca/recreation-and-community/recreation-and-registration/day-camps/` |
| Oro-Medonte | **NO MUNICIPAL CAMP FOUND in the sitemap;** the Recreation Fee Assistance Program would presumably apply to any rec registration. | A | sitemap enumeration |
| Springwater | **SUBSIDY ABSENT** (Community Assistance Program concluded March 5, 2025 — see above); **INCLUSION PRESENT** (family-provided support worker admitted; Township does not supply one). | A + B + **D** | `https://www.springwater.ca/recreation-culture/camps/` |

### Additional cells settled
- **low_income_transit_fare (Midland / Penetanguishene):** **ABSENT.** I read the complete Mid-Pen Transit fare table — Adult $3.25, Senior (65+, Midland residents only) $1.75, Student $2.75, Child 6-and-under free; Smart Card 20-ride bundles at $47.25 / $35.00 / $42.00. **There is no low-income fare and no disability fare category.** The only disability provision is the free support person (Section 1). Method B, `https://www.midland.ca/getting-around/mid-pen-transit/mid-pen-transit-fares-rates/` — LOADED-OK 200.
- **Support-person free admission at rec facilities:** **ABSENT at Midland and Penetanguishene.** Browser-verified (method C) on `https://www.midland.ca/explore-play/recreation/arena-gym-rentals/` (12,162 chars, **zero** keyword matches for support person / attendant / companion / free admission / adapted / inclusive / disability) and `https://www.penetanguishene.ca/recreation-and-culture/recreation-facilities/penetanguishene-memorial-community-centre-arena/` (7,956 chars, matches were nav chrome and a "Fully Accessible" facility feature only). The support-person provision in North Simcoe exists on **transit**, not in rec facilities.
- **property_tax_relief_disability:** **PRESENT** — see the Midland s.319 program in Section 1, which is County-wide in design. Severn publishes a `tax-incentives-and-rebates` page (**LOADED-OK 200**) which returned **zero** disability keyword hits, so Severn does not document the disability limb on its own site even though the county program should apply there. Tay's page is `water-rebates` only. **Recommend the lead have this modelled once at County level rather than eight times.**
- **Adaptive equipment loan:** **ONE FOUND** (Tiny/Balm Beach Mobi-mat, below). Otherwise absent across Midland, Penetanguishene, Tay, Severn, Ramara, Oro-Medonte, Springwater — no beach wheelchairs, floating mats, pool lifts, adaptive bikes or all-terrain chairs appear in any sitemap or on any waterfront/beach page. Method A + B across all beach/waterfront pages. **This partially contradicts the brief's prior that these programmes exist throughout this county** — see Section 3.

### Accessibility advisory committee structure (a structural finding, not a program)
North Simcoe's AACs are **amalgamated**, which matters for anyone trying to route a caregiver to one:
- **Simcoe County Joint Accessibility Advisory Committee** covers **Midland, Springwater, Tay, Oro-Medonte and Adjala-Tosorontio**. "Meetings are held in person at the Administration Building in Midhurst (1110 Highway 26)." Source: `https://www.midland.ca/your-government/customer-service/accessibility/` (LOADED-OK 200), corroborated by `https://www.springwater.ca/accessibility/` and `https://www.oro-medonte.ca/our-government/accessibility/`.
- **Ramara + Severn Joint Accessibility Advisory Committee** — "The Townships of Ramara and Severn have established a Joint Accessibility Advisory Committee... The Committee meets a minimum of two times per year." Sources: `https://www.ramara.ca/municipal-office/accessibility/` and `https://www.severn.ca/our-government/committees-and-boards/joint-accessibility-advisory-committee/`.
- **Penetanguishene** runs its own **Wellbeing and Accessibility Committee**. Source: `https://www.penetanguishene.ca/townhall/accessibility/`.
- **Tiny** has its own AAC (referenced in the Snow Angels decision chain).
- Oro-Medonte contact for the joint committee: **Donna Hewitt, Director Corporate & Services, (705) 487-2171**.
- I reviewed all eight accessibility index pages first, as instructed. **None of the eight publishes a resource list of local disability programs** — they are AODA-compliance pages (policies, multi-year plans, status reports, feedback forms). **The single exception is Tiny**, whose page carries an "Accessibility Resources" block that yielded three of my best leads (Wheels 4 Wheels, Snow Angels, Quipit). That page was **not** in Tiny's homepage nav tree and was found only via WebSearch — see Section 3.

### Tiny / Balm Beach — Mobi-mat Accessible Beach (adaptive equipment; PARTIALLY VERIFIED)
- **What it is:** A roll-out mobility mat laid over the sand at Balm Beach, letting wheelchair and walker users reach the water.
- **Who runs it:** Township of Tiny (municipal).
- **Disability hook:** The record title itself is the evidence: **"Tiny, Township of, Balm Beach, Mobi-mat Accessible Beach."**
- **URLs:** `https://communityreach.cioc.ca/record/MID0193` — **302 REDIRECT → `https://centraleastontario.cioc.ca/record/MID0193`**, which loaded but returned an access wall: "The record you requested (**Tiny, Township of, Balm Beach, Mobi-mat Accessible Beach**) exists in the database, but access to it has been restricted from this area." So the record's **existence and exact title are confirmed**, but its detail fields are not readable from here.
- **Contact for the record:** record owner Community Connection — **705-444-0040 ext 161, bbyrne@communityconnection.ca**.
- **Currency evidence:** NONE OBTAINED. This is the weak point.
- **Confidence:** **LOW-MEDIUM, and I want to be plain about why.** The Township of Tiny's **own** site does not mention the Mobi-mat anywhere I could reach: it is not in the homepage nav tree, not on the parks-and-trails page, and Tiny's site search is JS-driven and returned only nav chrome for `mobi-mat`, `beach access` and `accessible beach` (a **blocked/JS-only search**, not evidence of absence). So the only confirmation is a third-party directory record whose body is walled off. **Do not ship on this evidence.** The right next step is the Community Connection contact above or a direct call to Tiny.
- **New?** Would be new. **Recommend follow-up rather than shipping.**

---

## SECTION 3 — HUNT RECORD

### Reachability and CMS probe (all 8 towns)
All eight homepages returned **HTTP 200**. `/wp-json/wp/v2/pages` returned **404 on all eight** — **no WordPress in North Simcoe**, so the brief's WordPress-REST route was unavailable. CMS detected: Penetanguishene and Tay = **eSolutionsGroup**; Midland = **Govstack**; Tiny = **Drupal 10**; Severn, Ramara, Oro-Medonte, Springwater = eSolutionsGroup-family (no generator tag).

### Sitemaps (the workhorse — zero WebSearch cost)
`/sitemap.xml` returned **200** for seven towns and was downloaded in full:
Midland 142,924 B / **594 locs** · Penetanguishene 596,116 B / **1,740** · Tay 519,519 B / **1,546** · Severn 114,588 B / **486** · Ramara 103,366 B / **448** · Oro-Medonte 77,073 B / **313** · Springwater 52,134 B / **231**. None was a sitemapindex. **Total 5,358 URLs enumerated.**
**Tiny: `/sitemap.xml` returned HTTP 200 but served the HTML homepage — a soft 404.** `?page=1/2/3` and `/sitemap_index.xml` → 404. `/jsonapi` → 404. `robots.txt` declared no sitemap. **Workaround:** enumerated Tiny from the full `href="/..."` set on its homepage, which exposes the complete main + section nav tree (~140 paths). **This workaround has a known hole and it cost me:** `https://www.tiny.ca/services/accessibility` is **not in the homepage nav tree** and I only found it via WebSearch — and it turned out to be the single most productive page in the entire sweep. Anyone re-running Tiny should not rely on the nav tree alone.

### Blocked / failed fetches and what I did about them
- **Tiny `/sitemap.xml`** — soft 404 (HTML body). Worked around via homepage nav enumeration (above). Partial success; see the hole noted.
- **Tiny site search** (`/search?search_api_fulltext=…`, four queries: `mobi-mat`, `mobi+mat`, `beach+access`, `accessible+beach`) — returned **navigation chrome only** on every query. Per the brief's rule this is a **blocked/JS-only fetch, not a thin result**, so I drew no absence conclusion from it.
- **`communityreach.cioc.ca/record/MID0193`** — **302** to `centraleastontario.cioc.ca/record/MID0193`; followed it; that page **loaded but access-walled** the record body. Recovered the exact record title from the wall message itself. Not fully worked around.
- **`wheels4wheels.webs.com`** — **curl exit 000, no connection**, on both http and https. Dead host (Webs.com discontinued). Worked around by finding the service in a Tay-hosted directory PDF and via WebSearch. **This is a stale link live on Tiny's accessibility page.**
- **`goquipit.com`** — **503**. Not pursued further; it is a national used-equipment classifieds site, not a local program.
- **My own fetch script was overwritten mid-run** by another process in the shared scratchpad root (it began erroring with `KeyError: 'SP'`). Diagnosed and worked around by moving all my tooling into a private subdirectory `scratchpad/north/`. Flagging it because it means **the shared scratchpad root is not safe for concurrent agents** on this run.

### Direct URL probes run (beyond sitemap enumeration)
`tay.ca/AFNR` → **301 → forms.tay.ca/Fire-Department/FNR-Form, 200**; `tay.ca/afnr` → same. `severn.ca/our-community/roads-and-parking/winter-maintenance/` → **404**. `ramara.ca/living-here/roads/winter-control/` → **200**. `ramara.ca/living-here/roads/` → **200**. `snowangelscanada.ca` → **200**.

### PDFs downloaded and text-extracted locally with pypdf
1. `low-income-seniors-and-persons-with-disabilities.pdf` (Midland, via Govstack CDN) — 200, 1,417,204 B, 3 pp. **Yielded the verbatim ODSP eligibility clause — the single highest-value artefact of the sweep.**
2. `access-to-affordable-recreation-application-fillable.pdf` (Penetanguishene) — 200, 114,895 B, 1 p. **Yielded the decisive negative:** the test is CRA Notice of Assessment vs the StatsCan Low Income Measure, with no disability route.
3. `north-simcoe-seniors-directory-transportation.pdf` (hosted by Tay) — 200, 195,904 B, 3 pp. **Yielded Wheels 4 Wheels' full record, Red Cross Simcoe Muskoka's "Eligibility: Elderly or disabled", and CT Link.**

### Bulk keyword scans (concurrent, source-HTML level — method B)
- **Batch 1, 22 URLs:** recreation landings, camp pages, beach/waterfront pages across all 8 towns. Productive hits: Springwater camps (inclusion), Penetanguishene summer camp (BGC subsidy), Oro-Medonte + Tiny (fee assistance). **Zero hits on every beach/waterfront page** — Tiny parks-and-trails, Tay waterfront ×2, Severn parks-beaches, Ramara beaches, Penetanguishene beaches, Midland beaches. All returned either no keyword hits or dog-leash by-law text.
- **Batch 2, 24 URLs:** winter maintenance ×5, parking ×6, tax/grants ×2, transit ×2, seniors ×3, accessibility index ×4. Productive hits: Midland windrow refusal (D), Tay windrow refusal (D), Springwater windrow refusal (D), Tay AFNR, Midland accessible-parking counts, Severn/Ramara joint AAC, Springwater LINX+ reference.

### Real-browser verification (Chrome MCP, `document.body.textContent`, post-JS — method C)
Created my own tab (1011710446), ran two batches, closed it. Pages verified: Midland recreation-programs (9,734 chars), Tay sports-and-recreation (8,230), Severn recreation-programs (13,226), Ramara programs-and-courses (11,168), Oro-Medonte parking (18,393), Penetanguishene arena (7,956), Midland arena-gym-rentals (12,162). **All four recreation-programs pages returned nav/footer chrome only for every subsidy, inclusion, adapted and disability term** — this is what converts those four `recreation_fee_subsidy` and `adapted_inclusive_recreation` absences from fetch-only guesses into verified absences. **Note:** I first suspected Midland's recreation-programs page was JS-gated because my curl extraction returned only 744 chars; I checked the raw HTML for iframes (none — only Flickity, jQuery-cookie, Google CSE and analytics) and then browser-verified it at 9,734 chars. It is genuinely a thin page, not a hidden one.

### WebSearch calls — **6 total** (budget was ~25 max; I stayed well under by leading with sitemaps and REST-style probing)
1. `beach wheelchair mobility mat accessible beach Tiny Tay Penetanguishene Simcoe Ontario` — no hits for my eight; surfaced Wasaga Beach (Mobi-Mat RecPath, all-terrain and floating wheelchairs at the Park Office) — **outside my eight, passing to the lead**.
2. `"Township of Tiny" Ontario beach accessibility mat wheelchair accessible beach access` — **produced two of the sweep's best leads**: the CIOC Balm Beach Mobi-mat record AND `tiny.ca/services/accessibility`.
3. `Midland Ontario "recreation" fee assistance subsidy low income Bourgeois Community Centre` — **empty for the target**; corroborates the Midland absence.
4. `"Snow Angels" volunteer snow removal Midland Penetanguishene Tiny Tay Ontario seniors disabilities` — **found `tiny.ca/.../snow-angels`**; also surfaced a Penetanguishene council item ("endorsed looking into a volunteer program").
5. `"Wheels 4 Wheels" wheelchair accessible transit North Simcoe Midland Ontario 705-526-5566` — **identified the operator (Huronia Seniors' Volunteer Care Team)** and surfaced the Tay transportation directory PDF.
6. (implicit in 2) — accessibility page discovery.
Every query included "Ontario" per the brief.

### Approximate tool-call count
**~40** (24 Bash, 6 WebSearch, 2 WebFetch, 5 Chrome MCP, 3 ToolSearch).

### Cells I could NOT settle
1. **Tiny/Balm Beach Mobi-mat** — existence confirmed by a third-party record title; detail access-walled; absent from Tiny's own reachable pages. Needs Community Connection (705-444-0040 ext 161) or a call to Tiny.
2. **Wheels 4 Wheels current operation** — three sources agree on the entity and phone; website dead; no dated artefact. Needs a phone check.
3. **Snow Angels at Severn and Ramara** — claimed by Tiny's page, not corroborated on either town's own site.
4. **We Are The Villagers** — the actual intake body for two *already-carried* programs, never verified against its own site. This is the most consequential open item, because two live rows route caregivers through it.
5. **Red Cross Simcoe Muskoka Rides** — clean disability eligibility prose, single undated source, primary URL unloaded.
6. **Penetanguishene rec subsidy scope call** — evidence is complete; the *policy* question (does a rec fee subsidy with no disability hook belong in Layer 1?) is the lead's to answer, and it implicates three carried rows.

### On the brief's prior about waterfront adaptive equipment
The brief stated: "TINY, TAY, SEVERN, RAMARA, PENETANGUISHENE ALL HAVE WATERFRONT — these programmes exist in this county. Hunt them hard." I hunted them hard: every beach and waterfront page on all eight sites, every sitemap grepped for wheelchair/mat/beach/equipment/loan terms, plus two dedicated WebSearches. **I found exactly one, and could not fully verify it.** The honest read is that the prior is right about the county (Wasaga Beach clearly has a Mobi-Mat RecPath plus all-terrain and floating wheelchairs) but **wrong about these eight towns** — Wasaga Beach is a different municipality, and the North Simcoe townships do not appear to publish equivalent programmes. I am reporting the disconfirmation rather than padding the cell.

ran out of search: no
