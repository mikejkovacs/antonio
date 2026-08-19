# City of Brampton — municipal sub-sweep (W0 Part 2, Peel)

STATUS: IN PROGRESS (started 2026-08-19)

Scope: CITY OF BRAMPTON only (www.brampton.ca, Brampton Transit, Brampton Library). Not Mississauga/Caledon/Region of Peel.
Method note: brampton.ca served fine to `curl -sL` with a normal browser UA. SharePoint accordions ("What do I need to apply?" etc.) ARE server-rendered — their inner text came down in the HTML, so accordion content is captured, not missed.

---

## CANDIDATES

### Accessibility Support Discount (City of Brampton Recreation)
- **What it is**: A 20% discount off the current rate of an annual City of Brampton Fitness Membership or annual Swim/Skate Membership, for people with a disability or long-term medical condition. Distinct from ActiveAssist (which is income-tested) — this one is disability-tested, not income-tested.
- **Who runs it**: City of Brampton, Recreation (administered by the same `activeassist@brampton.ca` inbox as ActiveAssist).
- **Catchment**: Brampton residents. Source requires "Proof of Brampton residency."
- **Disability hook (VERBATIM)**:
  > "Individuals with a permanent, temporary episodic disability or medical condition lasting 12 months or longer may qualify for the City of Brampton Accessibility Support Discount. Those who have disabilities or medical conditions that are not fully corrected by technical/ assistive aids (e.g. glasses, hearing devices. etc.), and significantly affect daily activities (e.g. mobility, communication, learning, self-care, etc.) may be eligible for the discount."
  and, in the "Who is eligible for this discount?" accordion:
  > "You may qualify for the discount if you have a permanent, temporary, or episodic disability or medical condition that is expected to last 12 months or longer. The disability or medical condition must not be fully corrected through technical aids, such as glasses or hearing devices, and must significantly affect daily activities such as mobility, communication, learning, or self-care."
- **Ages**: No age limit published on the page. (Membership products themselves are age-tiered.)
- **Cost/value (VERBATIM)**: "Eligible applicants can obtain a Accessibility Support Discount (20% discount off the current rates) for an annual City of Brampton Fitness or Swim/Skate Membership. Discounts are applied in accordance with the City of Brampton User Fee By-law, as amended from time to time."
- **What it covers (VERBATIM)**: "This discount is available for City of Brampton Annual Fitness Memberships and Annual Swim/Skate Memberships." Renewal: "Standard membership renewal processes apply. Annual memberships are valid for one year and must be renewed annually to maintain access and eligibility."
- **How to apply (VERBATIM)**: "To apply for the discount, you must submit a completed Eligibility for Accessibility Support Discount Declaration Form along with all required supporting documentation. Completed applications can be submitted by email to activeassist@brampton.ca."
  Documentation, permanent: "Proof of identity / Proof of Brampton residency / one approved government-issued document (i.e. Disability Tax Credit certificate, Ontario Disability Support Program (ODSP) documentation, or Passport Program documentation)"
  Documentation, temporary: "Proof of identity / Proof of Brampton residency / A completed Eligibility for Accessibility Support Discount Declaration Form / Physician's Reference Form completed by a qualified healthcare professional"
  >> NOTE FOR ROW-BUILD: DTC certificate, ODSP documentation, or Passport documentation are each accepted as sole proof. This is a good "already-have-this-document" cross-reference from programs we already carry.
- **URLs**:
  - Parent: https://www.brampton.ca/EN/residents/Recreation/Active-Assist/ — LOADED-OK (200)
  - Child: https://www.brampton.ca/EN/residents/Recreation/Active-Assist/Pages/Accessibility-Support-Discount.aspx — LOADED-OK (200)
  - Form PDF: https://www.brampton.ca/EN/residents/Recreation/Active-Assist/Documents/Accessibility-Support-Discount-Form.pdf — status checked below in hunt log
- **Contact**: activeassist@brampton.ca (from the page itself)
- **Confidence**: high
- **How found**: Recreation > Programs & Activities > Inclusive & Integration Programs page, "Accessibility Support Discount" tile.
- **New?**: YES — NOT in the carried list. We carry ActiveAssist; this is a separate, disability-gated discount.

### Inclusion and Integration Programs (City of Brampton Recreation) — program family
- **What it is**: The City's disability-specific recreation stream. Two distinct mechanisms, which the City itself distinguishes:
  1. **Inclusion programs** — segregated/adapted programs designed for people living with a disability.
  2. **Integration Support** — staffing support that lets a person with a disability take part in an *ordinary* City registered program or camp.
- **Who runs it**: City of Brampton, Community Services Department, Inclusive Programs team.
- **Catchment**: Brampton (non-residents may register at a non-resident fee — "A non-resident fee is applicable for residents that live outside of Brampton").
- **Disability hook (VERBATIM)**:
  > "The City of Brampton is committed to providing recreational experiences to all individuals with various abilities. Our integrated program encourages participants who have a disability to take part in registered programs with additional support at a 2:1 ratio."
  and on camps:
  > "Our integrated program encourages participants who are living with a disability to take part in city run registered camp programs with additional support on a 2:1 ratio. To request additional support for your child while they take part in a City of Brampton registered camp program, you must register your child into a camp of their choice and then register for Integration Support Request. Each week of camp has an Integration Support Request registration option. One to one support is available in integration and inclusion camp settings for an additional fee."
  NOTE: no diagnosis list, no documentation requirement is published for Integration Support — the filter is self-declared disability plus an "Inclusion and Integration Participant Profile" form.
- **Named registered programs, with published ages (VERBATIM descriptions)**:
  - **Adults Developing and Participating Together (A.D.A.P.T.) (Age 21+)** — "This adult day program features a wide variety of recreational activities surrounding the areas of games, music, literacy, fitness, crafts, swimming and much more."
  - **Early Learning, Parent and Child (4 to 6 years)** — "This program offers children that are newly diagnosed with a disability a supportive space where they will have the opportunity to make connections with other children, parents and instructors." (NB: explicitly aimed at the newly-diagnosed — directly relevant to our dominant beta-user pattern.)
  - **Inclusion Public Swim Drop-In** (marked NEW) — "An adapted public swim environment with reduced capacities and noise. Open to participants of all ages and swimming abilities. Support workers are required and enter for free."
  - **Inclusion Sensory Skate Drop-In** (marked NEW) — "An adapted public skating environment with reduced lighting, decreased number of participants on the ice, and increased access to quiet change rooms. Mobility devices are welcome on the ice. Support workers enter for free."
  - **Inclusion Skating Small Group** (marked NEW) — "designed for individuals living with disabilities… Lessons are equipped with inclusion support staff, request for additional support for this program is not required."
  - **Inclusion Swimming Small Group** (marked NEW) — same structure, from the Splash Swimming Program.
  - **Life Skills (Age 14+)** — "Teens and adults living with a disability will have the opportunity to learn essential life skills to help them navigate through daily living with support of specialized professionals."
  - **Out and About (Age 14+)** — "provides teens and adults living with a disability the chance to attend planned community outings and special events… best suited for individuals requiring minimal assistance and/or support. This program runs during the Fall, Winter and Spring Seasons."
  - **Swim and Explore (6 to 13 years)** — "for children living with disabilities who need minimal assistance and/or supervision… one hour of swim time, plus a variety of weekly activities."
- **Named drop-in programs**:
  - **Weekly Drop-In Dance** — "Every Wednesday evening… drop-in dance program for teens and adults living with a disability. Dances are professionally dj'd with a snack bar."
  - **Multi-Sensory Drop-In (6 months to 4 years, age 14+)** — "This therapeutic space will provide individuals living with a disability a personalized sensory input experience."
- **Inclusion Camps (VERBATIM)**: "Camps are designed for individuals of all abilities. Inclusion camps are scheduled from 9 am to 4 pm with options available for participants ages 6 to 13, 14 to 20 and 21+."
- **Ages overall**: 6 months through adult. Squarely inside our 0–65 scope.
- **Cost**: Program-by-program; camp fees published as "Weekly camps range from $145 to $425 per week." Integration Support at 2:1 appears to carry no extra fee; **1:1 support carries an extra fee** ("One to one support is available in integration and inclusion camp settings for an additional fee") — dollar amount NOT published on the site.
- **How to apply**: Register online at the City's PerfectMind portal (https://cityofbrampton.perfectmind.com/Menu/MemberRegistration/MemberSignIn), or call 311 (905-874-2000 from outside Brampton). For integration support, register into the camp/program first, then separately register for the "Integration Support Request" barcode for that week. Complete the **Inclusion and Integration Participant Profile** form: https://www.brampton.ca/EN/residents/Recreation/Programs-Activities/Documents/Inclusion_Integration_Participant_Profile.pdf
- **URLs**:
  - Parent: https://www.brampton.ca/EN/residents/Recreation/Programs-Activities/Pages/Inclusion-Integration.aspx — LOADED-OK (200)
  - Child: https://www.brampton.ca/EN/residents/Recreation/Programs-Activities/Pages/Inclusive-Registered-and-Drop-in-Programs.aspx — LOADED-OK (200)
  - Camps: https://www.brampton.ca/EN/residents/Recreation/Programs-Activities/Pages/Camp-Information.aspx — LOADED-OK (200)
  - Camps FAQ: https://www.brampton.ca/EN/residents/Recreation/Customer-Care/Pages/Camp-Programming-FAQ-.aspx — LOADED-OK (200)
  - !! On the Inclusive-Registered page and the Camp-Information page the live schedule/fee widget is a JS/API embed that failed server-side: "We are having a difficulty to load your requested events, please come back at a later time." **Actual session dates, locations and per-program fees are JS-only.** See BROWSER-NEEDED.
- **Contact (from the pages)**: inclusionprograms@brampton.ca; **905-846-2370** (Inclusive Programs staff, quoted on the Program Guidelines page); recreation@brampton.ca; 311 / 905-874-2000.
- **Currency evidence**: Page carries a live banner "Get Ready for Fall Program Registration — Register for Fall Programs and Winter Camps on August 24. Swimming and Skating lessons on September 9." (fetched 2026-08-19) and four programs flagged "NEW!". Program actively running.
- **Confidence**: high (program existence + eligibility prose + ages); medium on fees/schedule (JS-blocked).
- **How found**: brampton.ca Recreation index → Programs & Activities → Inclusive & Integration Programs.
- **New?**: YES — no City-of-Brampton recreation inclusion program in the carried list.

### Support Person free admission — City of Brampton recreation facilities
- **What it is**: A policy waiving the admission fee for a support person accompanying a person with a disability at City recreation programs/services. This is the *recreation* support-person waiver (the transit question is answered separately below).
- **Who runs it**: City of Brampton, Community Services Department.
- **Catchment**: City of Brampton recreation facilities and programs.
- **Disability hook / policy text (VERBATIM, from "Program Guidelines and Admission Standard")**:
  > "Inclusive Programs — The Community Services Department encourages and welcomes participants with disabilities. Admission fees may be waived for Support Persons accompanying a person with a disability, as long as the support person is not participating in the program/service (some restrictions may apply). Opportunities may exist for the individual to be registered in non-specific programming (please contact Inclusive Programs staff at 905.846.2370 or inclusionprograms@brampton.ca for more information)."
  Reinforced program-specifically on the Inclusive programs page: "Support workers are required and enter for free" (Inclusion Public Swim Drop-In) and "Support workers enter for free" (Inclusion Sensory Skate Drop-In).
  >> CAVEAT for the row: the corporate wording is **"may be waived"** with "(some restrictions may apply)" — discretionary, not a guaranteed entitlement, and it does not name a card or ID. Do not overstate it. The program-level wording for the two inclusion drop-ins IS unconditional ("enter for free").
- **Ages**: not age-limited.
- **Cost/value**: support person's admission fee waived (value = the drop-in admission price).
- **How to apply**: no application or card published; contact Inclusive Programs staff at 905-846-2370 / inclusionprograms@brampton.ca.
- **Service animals (VERBATIM, same page)**: "Only service animals are permitted inside City of Brampton facilities. They must be clearly identified; for example, a guide dog wearing a harness and/or vest."
- **URLs**:
  - https://www.brampton.ca/EN/residents/Recreation/Customer-Care/Pages/Program-Guidelines-and-Admission-Standard.aspx — LOADED-OK (200)
  - https://www.brampton.ca/EN/residents/Recreation/Programs-Activities/Pages/Inclusive-Registered-and-Drop-in-Programs.aspx — LOADED-OK (200)
- **Contact**: 905-846-2370, inclusionprograms@brampton.ca
- **Currency evidence**: page carries the 2026 admission standard incl. recently-added e-scooter and swimwear clauses; fetched 2026-08-19.
- **Confidence**: high that the policy text exists as quoted; medium on how it is operated in practice (discretionary language).
- **New?**: YES.

### Multi-Sensory Room, Paul Palleschi Recreation Centre
- **What it is (VERBATIM)**: "Sensory needs are met with calming light features, sounds, and objects in our new, comfortable, and relaxing sensory space. For information about drop-ins and rentals email inclusionprograms@brampton.ca."
  Related programmed use: "Multi-Sensory Drop-In (6 months to 4 years, age 14+) — This therapeutic space will provide individuals living with a disability a personalized sensory input experience."
- **Who runs it**: City of Brampton Recreation.
- **Catchment**: Brampton; located at Paul Palleschi Recreation Centre.
- **Disability hook**: the drop-in is explicitly "for individuals living with a disability"; the room itself is described as a sensory space, open to drop-in and rental.
- **Ages**: drop-in published as "6 months to 4 years, age 14+".
- **Cost**: not published (drop-in rates and rental rates not on the page).
- **How to apply**: email inclusionprograms@brampton.ca.
- **URLs**: https://www.brampton.ca/EN/residents/Recreation/Programs-Activities/Pages/Inclusion-Integration.aspx — LOADED-OK (200); centre page https://www.brampton.ca/EN/residents/Recreation/Community-Centres/Pages/Paul-Palleschi.aspx — see hunt log.
- **Currency evidence**: described as "our new… sensory space" on a page refreshed for Fall 2026 registration.
- **Confidence**: medium-high (exists and is disability-targeted; fees/hours unpublished).
- **New?**: YES.

---

## REQUIRED DELIVERABLE — BRAMPTON TRANSIT SUPPORT-PERSON FARE

**ANSWER: YES. Brampton Transit carries a free Support Person fare on CONVENTIONAL (non-specialized) transit. It is a named line in the City's User Fee By-law fare schedule. There is NO application, no card, and no registration published — it is a fare category, not a permit program.**

### Support Person fare — Brampton Transit (conventional bus / Züm)
- **Exact name**: "Support Person (with a fare paying passenger)" — this is the fare category name as it appears in the City of Brampton User Fee By-law, Transit Division Fees & Charges schedule.
- **What it is**: The support person accompanying a fare-paying passenger with a disability rides free on all conventional Brampton Transit service (regular bus and Züm). Not TransHelp — TransHelp is Peel's specialized service and is a separate, carried row.
- **Who runs it**: City of Brampton, Brampton Transit.
- **Catchment**: All Brampton Transit conventional service. No residency requirement published — it is a fare rule, so it applies to any rider.
- **Eligibility prose QUOTED VERBATIM**:
  - From the customer-facing Accessible Service page:
    > "Passengers are responsible for the safe manoeuvring of their mobility device. A support person accompanying a passenger with a disability travels for free."
    and, in the boarding steps on the same page:
    > "Proceed up the ramp, facing the Operator. Passengers are required to board independently or have their Support Person assist them."
  - From the authoritative fee schedule (Transit Division Fees & Charges, "Current / Proposed Q1, 2026"), the fare line reads exactly:
    > "Support Person (with a fare paying passenger)   Free   Free   As per Accessibility for Ontarians with Disabilities Act (AODA)"
- **Does the attendant ride free?** YES — fare is "Free", both current and proposed for Q1 2026. The condition attached is only "(with a fare paying passenger)", i.e. the person with the disability must pay their own fare.
- **How you apply**: **No application exists.** There is no support-person card, no ID card, no registration form and no eligibility assessment published anywhere on brampton.ca. The rider simply boards with their support person. The by-law defers the qualification to the AODA rather than defining a Brampton-specific test.
  >> DELIBERATE CONTRAST for the row: the neighbouring free-fare categories DO require documents — "Person with Vision Loss (with CNIB Card) — Free" and "Brampton Senior Resident (with Brampton Senior ID)". The Support Person line conspicuously names no document. Read alongside the recreation policy, which likewise names no card, Brampton's support-person access is document-free.
  >> UNSETTLED: whether an operator may in practice ask for proof. The fare page says only "Riders may be asked to present identification at the Operators discretion." Nothing published resolves this for support persons.
- **Ages**: none published; not age-gated.
- **Cost/value**: $0 for the support person. Value = the avoided adult fare, currently **$4.75 cash / $3.55 PRESTO e-purse per ride** (effective February 9, 2026).
- **URLs**:
  - https://www.brampton.ca/EN/residents/transit/Accessible-Service/Pages/welcome.aspx — LOADED-OK (200)
  - https://www.brampton.ca/EN/residents/transit/Accessible-Service/Pages/accessible-service.aspx — LOADED-OK (200) — this is the page carrying the free-travel sentence
  - https://www.brampton.ca/EN/residents/transit/Fares/Pages/TransitFares.aspx — LOADED-OK (200) — **the fares page does NOT mention support persons.** Its "Fare Category Details" lists only Adult 20–64, Senior 65+, Senior Resident, Youth 13–19, Child 6–12, Preschool 5-and-under, plus a separate "Person with Vision Loss — FREE - Must have CNIB Card". A researcher who checked only the fares page would wrongly conclude no support-person fare exists.
  - https://www.brampton.ca/EN/residents/transit/Fares/Pages/Welcome.aspx — LOADED-OK (200) — index only, no support-person entry
  - https://www.brampton.ca/EN/residents/transit/Pages/Accessibility.aspx — **404** (no such page; the section is /transit/Accessible-Service/)
  - https://www.brampton.ca/EN/residents/transit/Fares/Lists/FaresNew and .../Lists/Fares — 200 but render "We are Sorry / The content you are looking for is not available." (dead SharePoint list links on the live fares page)
  - Authoritative fee schedule PDFs (Council/committee documents, pub-brampton.escribemeetings.com) — LOADED-OK (200, application/pdf):
    - Appendix 6, Transit Division Fees & Charges, Current / Proposed Q1 2026: https://pub-brampton.escribemeetings.com/filestream.ashx?DocumentId=157331
    - Schedule F, Transit Division Fees & Charges, Current / Proposed Q1 2026: https://pub-brampton.escribemeetings.com/filestream.ashx?DocumentId=157339
    - Historic corroboration, Appendix A DRAFT User Fee By-law 380-2003 Amendment (2021): https://pub-brampton.escribemeetings.com/filestream.ashx?DocumentId=22517 — the same "Support Person (with a fare paying passenger) Free Free Free As per Accessibility for Ontarians with Disabilities Act (AODA)" line, so the category has stood since at least 2021.
    - Appendix B 2023 Proposed Fare Change: https://pub-brampton.escribemeetings.com/filestream.ashx?DocumentId=79132
- **Contact**: Brampton Transit Customer Service — https://www.brampton.ca/EN/residents/transit/Contact-Us/Pages/Customer-Service.aspx; 905-874-2999 (Brampton Transit, per City sources); or 311 / 905-874-2000.
- **Currency evidence**: The Q1 2026 fee schedule carries the fare increase that took effect **February 9, 2026** (matching the live fares page: "Effective February 9, 2026 / Cash Fare: $4.75"). The Support Person line is "Free" in both the Current and the Proposed Q1 2026 columns. Confirmed current as of 2026-08-19.
- **Confidence**: **high**.
- **How found**: Transit section index → Accessible Service → accessible-service.aspx for the customer-facing sentence; then the Council fee-schedule PDFs on pub-brampton.escribemeetings.com for the by-law-level fare category and its dated status.
- **New?**: YES.

### Related transit finds

**Person with Vision Loss — free fare (Brampton Transit)**
- Fare category, VERBATIM from the fares page: "Person with Vision Loss — FREE - Must have CNIB Card". Confirmed in the Q1 2026 fee schedule: "Person with Vision Loss (with CNIB Card) Free Free".
- Disability hook: requires a CNIB card. Rides free, unlimited, on conventional Brampton Transit.
- No age limit; cost $0; apply by obtaining a CNIB card (CNIB is the issuer, not the City).
- URL: https://www.brampton.ca/EN/residents/transit/Fares/Pages/TransitFares.aspx — LOADED-OK (200). Confidence: high. New?: YES.

**Special Purpose Tickets for special education students (Brampton Transit × Peel DSB / Dufferin-Peel CDSB)**
- Fare line, VERBATIM from the Q1 2026 fee schedule: "Dufferin-Peel Catholic District School Board and Peel District School Board / Special Purpose Tickets for special education students as per program guidelines   Free   Free".
- Disability hook: explicitly restricted to **special education students**. Free tickets, both current and proposed 2026. Note the same schedule prices Special Purpose Tickets at $27.00→$28.50 per strip of 10 for everyone else — so the special-education allocation is a genuine waiver, not a discount.
- Ages: school-age (in scope).
- **The "program guidelines" referenced are NOT published on brampton.ca** — I could not locate them. Route to the school board's special education department or Brampton Transit. This is a real gap; see BROWSER-NEEDED / open questions.
- URLs: https://pub-brampton.escribemeetings.com/filestream.ashx?DocumentId=157331 — LOADED-OK (200 PDF). Confidence: medium-high on existence, low on mechanics. New?: YES.

**MagnusCards — Brampton Transit travel-training card decks**
- VERBATIM: "MagnusCards® – developed by Magnusmode – is a free mobile app designed for those with autism or other cognitive special needs. It provides structured, step-by-step guidance with a game design to help teach a variety of life skills through free downloadable card decks."
- Brampton Transit publishes seven of its own card decks: "Fares and PRESTO / Planning Your Trip / How to Ride the Bus / How to Transfer Buses / Riding the Bus with Your Accessibility Device / Riding Safely / Staying Up To Date."
- Who runs it: app by Magnusmode; the Brampton Transit decks are authored by the City. Cost: "Yes – it is free to download. There are no in-app purchases, either." Works offline once decks are downloaded.
- Eligibility: none — "Anyone! MagnusCards is designed for people with cognitive special needs; however, anyone who needs help with learning how to ride Brampton Transit is encouraged to use it."
- Currency evidence: page cites "As part of our 2019 Customer Charter" — **origin is 2019 and the page carries no recent date.** Treat currency as medium; the decks are still linked from the live Accessible Service index.
- URL: https://www.brampton.ca/EN/residents/transit/Accessible-Service/Pages/MagnusCards.aspx — LOADED-OK (200). Confidence: medium-high. New?: YES. This is a travel-training aid, not a benefit — flag for the row-build as low-value-if-we-only-carry-money-programs, but it is a genuine local disability service.

**Affordable Transit Program — CORRECTION CHECK (we already carry this as a Region of Peel row)**
- Brampton Transit's own page adds Brampton-specific detail our carried row may not have, and the program **changed on April 1, 2026**. VERBATIM:
  > "The Affordable Transit Program provides you with 50% discount on bus fare for 12 months if you are a resident of Brampton, Caledon or Mississauga. Brampton Transit: Adults living in Brampton or Caledon have a choice to apply for 50% discount on a monthly pass or a single fare. Youth 13 to 19 years can apply for a 50% discount on a single fare. Seniors living in Caledon can apply for a 50% discount on a single fare."
  > "Any individual, over the age of 20, currently living in Brampton and earning an income below the Low Income Measure (LIM) thresholds are eligible for the program. Applicants must be a Canadian citizen, a landed immigrant, or have applied for permanent residency, sponsorship, or refugee protection in Canada."
  > "The new program updates to include Caledon and discount on single fares will be available on April 1, 2026."
  > "The discount is valid for 12 months from the date you receive approval confirmation… To continue to receive the subsidy, you will have to reapply."
  > "Once you have completed your application and have submitted all the necessary Notice of Assessments, you will receive an approval email (or denial if not eligible) from the Peel Region within 20 business days."
- **Disability hook**: none directly — this is income-tested. BUT the accepted income documents explicitly include: "Statement showing support from Ontario Works, Ontario Disability Support Program (ODSP) or a federal/private sponsor" — an ODSP statement is accepted proof. That is the disability route in.
- GO Transit tie-in, VERBATIM: "Affordable Transit Program members from Peel Region that purchase an adult monthly pass will automatically be included as part of the GO Transit Affordability Pilot Program. GO Transit will reimburse 50% of a GO Transit adult fare… The reimbursement will apply to any trip on a GO train or bus and will not have to begin, end or include travel within Brampton."
- Apply: https://peelregion.ca/services/financial-help/bus-pass-discount/ ; by phone 905-793-9200, "ask to speak to the Affordable Transit Coordinator". Registered PRESTO card required first — "Brampton Transit is not able to apply the discount to unregistered cards."
- Terminals to load the discount: Bramalea Terminal (160 Central Park Drive); Downtown Brampton Terminal (8 Nelson Street); Brampton Gateway Terminal (501 Main Street South); Clark Transit Facility (185 Clark Boulevard); Sandalwood Transit Facility (130 Sandalwood Parkway West).
- URL: https://www.brampton.ca/EN/residents/transit/Fares/Pages/AffordableTransitProgram.aspx — LOADED-OK (200).
- **>> CORRECTION FLAGS for the carried row**: (a) the April 1 2026 expansion to single fares and to Caledon; (b) the adult age floor of **20**, with youth 13–19 on a separate single-fare discount; (c) the automatic GO Transit Affordability Pilot enrolment; (d) the 20-business-day decision SLA; (e) 12-month term with mandatory reapplication.

**VERIFIED ABSENCE — no support-person CARD or permit on Brampton Transit.**
- Method: loaded the transit Fares index (Welcome.aspx), the full fare table (TransitFares.aspx, incl. its "Fare Category Details" block), the PRESTO page (PRESTO.aspx), the Accessible Service index and its four children (accessible-service, Priority-Seating, Safety-and-the-law, MagnusCards), plus the authoritative Q1-2026 Transit Division Fees & Charges schedules. Every free-fare category that requires a document names it ("with CNIB Card", "with Brampton Senior ID"); the Support Person line names none. No page on brampton.ca describes a support-person application, form, card, or eligibility assessment.
- Conclusion: the benefit EXISTS and is free, but there is **no card to apply for**. That is the finding — not an absence of the benefit.
- Note this is unlike the TTC, which does issue a "Support Person Assistance Card". Brampton does not.

---

## CITY HALL / CORPORATE ACCESSIBILITY

### Snow Removal Financial Assistance Program (City of Brampton)
- **What it is**: A City grant reimbursing the cost of hiring someone to clear snow from your own sidewalk and driveway. Reimbursement model — you pay a provider, then claim.
- **Who runs it**: City of Brampton, Public Works and Engineering, authorized by City Council.
- **Catchment**: Brampton properties. "Only one application per municipal address may be approved."
- **Disability hook — eligibility QUOTED VERBATIM** (read this carefully, it is narrow):
  > "City Council has authorized a Financial Assistance Program to help senior citizens and people with disabilities with costs incurred from hiring a service provider to remove snow from their sidewalks and driveways."
  > "To qualify for the program, the applicant must meet the following criteria:
  > • Be 65 years of age or older at the date of application **or be an applicant with a permanent physical disability**.
  > • The owner or primary renter must occupy the property on which the application is made.
  > • Not have claimed a credit on any other property for the same winter season.
  > • Not live in a condominium dwelling whereby all snow removal is the direct responsibility of the condominium corporation.
  > • Only one application per municipal address may be approved."
  >> **CRITICAL FILTER — this is exactly the trap the brief warned about.** The marketing sentence says "people with disabilities", but the binding criterion says **"a permanent physical disability."** A person with an intellectual, developmental, psychiatric, sensory or episodic disability does NOT plainly qualify on the published text. Do NOT model this as an open disability program. Under-65 applicants qualify only via the permanent-physical-disability route — which keeps it in scope for our 0–65 population, but only for that subset.
  > Also note it is **not** income-tested — no income criterion is published at all.
- **Ages**: no lower age bound published; the applicant must be the property owner or primary renter. Effectively adults.
- **Cost/value QUOTED VERBATIM**: "Qualifying applicants can receive a grant of up to $300 for non-corner lot properties or up to $400 for corner lot properties with sidewalks on two sides of the property and where both sidewalks are not cleared by City forces."
- **How to apply**: Application + a **Reimbursement Form** with receipts. VERBATIM: "Must be signed, dated, and submitted with all receipts. If receipts are not available, record each snow clearing service with the date, cost, and service provider's signature. This form is required for all applications, including online. Reimbursement cannot be processed without it."
  - Online portal: https://cwportal.brampton.ca/SRFAP
  - By mail/drop-off: City of Brampton, Public Works, 1975 Williams Parkway, Brampton ON L6S 6E5; or Service Brampton — City Hall Kiosk, 2 Wellington Street West, Brampton ON L6Y 4R2
  - Fax 905-874-2599; email srfap@brampton.ca
  - Optional direct deposit via an EFT form to accountspayable@brampton.ca
- **DEADLINES / CURRENT STATUS (VERBATIM, this is the dated currency evidence)**:
  > "Now Closed for 2025/2026! The deadline for new applications was April 30, 2026. Please note that we are still accepting Renewal and Reimbursement Forms for existing approved applicants for the 2025/2026 winter season. Completed forms can be submitted here and must be submitted by July 31, 2026. Applications for the 2026/2027 winter season are expected to reopen in October 2026. Please check back at that time for updated program information and application forms."
  >> As of today (2026-08-19) **new applications are CLOSED and reimbursement submissions have also passed (July 31, 2026). Next intake expected October 2026.** This is a seasonal, deadline-driven program — a strong candidate for a proactive "the window opens in October" nudge.
- **URLs**:
  - Parent: https://www.brampton.ca/EN/City-Hall/Accessibility/Pages/Resources.aspx — LOADED-OK (200) (this is where it is indexed under "Accessible Services, Programs & Facilities")
  - Child: https://www.brampton.ca/EN/residents/Roads-and-Traffic/Maintenance-Programs/Snow-Clearing-Operations/Pages/Snow-Removal-Financial-Assistance.aspx — LOADED-OK (200)
  - FAQs: https://www.brampton.ca/EN/residents/Roads-and-Traffic/Maintenance-Programs/Snow-Clearing-Operations/Pages/Snow-Removal-Financial-Assistance-FAQs.aspx — see hunt log
  - Portal: https://cwportal.brampton.ca/SRFAP
- **Contact**: srfap@brampton.ca; roads@brampton.ca; Public Works and Engineering, Williams Parkway Operations Centre, 1975 Williams Parkway, Brampton ON L6S 6E5; 311 / 905-874-2000.
- **Currency evidence**: page carries live 2025/2026-season deadlines and an explicit "expected to reopen in October 2026" — refreshed within the current program year.
- **Confidence**: **high**.
- **How found**: City Hall > Accessibility > Resources page, "Accessible Services, Programs & Facilities" list. NOT discoverable from the Recreation tree — this is why the corporate accessibility index had to be crawled separately.
- **New?**: YES.

### Accessible parking — municipal privileges in Brampton (and a VERIFIED ABSENCE on issuance)
- **VERIFIED ABSENCE — the City of Brampton does NOT issue accessible parking permits.** VERBATIM: "Accessible Parking Permits are issued free of charge to qualified individuals. **The City of Brampton does not issue these permits, the Province of Ontario assumes this responsibility.** For more information please visit Service Ontario."
  - Method: loaded https://www.brampton.ca/EN/residents/Parking/Pages/Accessible-Parking-Permits.aspx (LOADED-OK 200) in full; the page's own "Who Issues Accessible Parking Permits?" heading answers the question directly. The corporate accessibility Resources page likewise links out to ontario.ca ("Get An Accessible Parking Permit") rather than to any City form. Per the brief, ServiceOntario's APP is provincial and already carried — do not create a Brampton row for issuance.
- **What IS municipal and worth carrying**: Brampton grants extra on-street parking privileges to a valid provincial permit holder. VERBATIM:
  > "With a valid and properly displayed Accessible Parking Permit, vehicles can park in a metered on-street parking space and do not have to pay for parking during regular hours. This does not apply when specific restrictions are posted such as no parking during rush hour and for overnight parking."
  > "Vehicles with drivers or passengers who have a valid accessible parking permit clearly displayed may also park on the street: between 2 am - 6 am, for a maximum of three hours; with the driver side tires against the curb (facing oncoming traffic); and in 'no parking' zones however are NOT permitted to park in other prohibited areas (e.g. fire routes, no stopping zones, boulevards etc.)."
  Note Brampton otherwise bans overnight on-street parking, so the 2am–6am allowance is a real, Brampton-specific concession.
- **Enforcement**: Traffic By-Law 93-93; maximum fine $5,000; enforcement line **905-458-3424**; "Parking enforcement is available 24 hours a day 7 days a week."
- **Ages / cost**: n/a; the privilege is free and rides on the provincial permit.
- **URLs**: https://www.brampton.ca/EN/residents/Parking/Pages/Accessible-Parking-Permits.aspx — LOADED-OK (200); Accessible Parking Manual PDF https://www.brampton.ca/EN/City-Hall/Accessibility/Documents/COB%20Accessible%20Parking%20Manual.pdf — LOADED-OK (200, application/pdf, 1.78 MB; a design/technical standards manual for parking facility layout, not a benefit).
- **Confidence**: high. **New?**: the privileges are new; issuance is correctly already covered provincially.

### Alternate Format Request (City of Brampton Accessibility Office)
- **What it is**: On request, the City will re-issue any of its published or online content in an accessible format.
- **Disability hook (VERBATIM)**: "The City of Brampton is committed to providing accessible formats for all online and published content. **If you have a disability and would like to receive this material in a format that is more accessible for you**, please use the form below to submit a request."
- **Cost**: free (no fee published). **Ages**: none.
- **How to apply**: online form (name, phone, email, document name, document URL, desired format, optional attachment) — note the form is CAPTCHA-gated and posts via ASP.NET `__doPostBack`. Or: "If you require assistance or are unable to fill the form please contact us at accessibility@brampton.ca or 905.874.2101."
- **URL**: https://www.brampton.ca/EN/City-Hall/Accessibility/Pages/Alternate-Format-Request.aspx — LOADED-OK (200)
- **Contact**: Accessibility Office, City Clerk's Office, 2 Wellington Street West, Brampton ON; Tel 905-874-2101 | TTY 905-874-2101; accessibility@brampton.ca
- **Confidence**: high. **New?**: YES (a service, not a money benefit — low row-value but a real accommodation route).

### Assistive Listening Devices — hearing loops at City service counters
- **VERBATIM**: "The City of Brampton recently installed hearing loops at some of its service counters at facilities across the City. If you used a hearing loop at one of the City's facilities we'd like to hear from you and learn about your experience by taking part in a survey."
- Free; no application. **Which counters have loops is not enumerated on the index page** — see hunt log for the detail page.
- URL: https://www.brampton.ca/EN/City-Hall/Accessibility/Pages/Assistive-Listening-Devices.aspx — LOADED-OK (200)
- Confidence: medium-high. **New?**: YES (service, not a benefit).

### Multi-Year Accessibility Plan + Accessibility Advisory Committee
- **2022-2026 Multi-Year Accessibility Plan** — https://www.brampton.ca/EN/City-Hall/Accessibility/Documents/2022-2026%20Multi-Year%20Accessibility%20Plan.pdf — **LOADED-OK (200, PDF, 17 pages, read in full).**
  >> **FINDING: the MYAP does NOT enumerate benefit programs.** It is an AODA compliance workplan — barrier removal, staff training, procurement, snowplow pilots, bus shelter/pad programs, AAC governance, signage, EV charging design. The only benefit-adjacent line items are: "Recreation Inclusive Programming — Offering a variety of accessible and inclusive recreation programs for all ages. Ongoing (Q1-Q4 2023)"; "Accessible Recreation Week — Partner with the Recreation division and participate in Accessible Recreation Week"; and "Health, Wellness and Accessibility Fair — Partner with the Recreation division… Q4 2023". Nothing in the plan surfaced a program I had not already found from the website. Reading it was worth doing to close the question, but it yielded no new rows.
  - Named community partners the City points residents to (third-party, out of our scope but useful routing knowledge): Treat Accessibly (https://www.treataccessibly.com/), AccessNow (https://accessnow.com/), StopGap (https://stopgap.ca/).
- **A NEW PLAN IS IN CONSULTATION**: a banner across brampton.ca reads "Help Shape the City of Brampton's **2027–2031 Multi-Year Accessibility Plan** — Provide your feedback by completing a survey or meeting with Accessibility staff. The survey is open until June 30." The linked page https://www.brampton.ca/EN/City-Hall/Accessibility/Pages/Multi-Year-Accessibility-Plan.aspx returns **404** — the banner links to a dead page. The 2027–2031 plan is a **freshness trigger**: re-check this area when it is published.
- **Other corporate reports (all linked from the Resources page, worth a refresh pass)**: "2025 Compliance Report" (/EN/City-Hall/Accessibility/Documents/Compliance Report.pdf); "2024 Accessibility Annual Report" (/EN/City-Hall/Accessibility/Documents/2024 Accessibility Annual Report.pdf); Accessibility Policy ANI-100; five Accessibility SOPs (Customer Service, Design of Public Spaces, Employment, General Matters, Information and Communication, Transportation).
- **Accessibility Advisory Committee** — https://www.brampton.ca/EN/City-Hall/Council-Committees/Pages/Accessibility-Advisory-Committee.aspx — **LOADED-OK (200) but the page body is essentially EMPTY over curl**: it renders only the City Clerk's Office contact block (2 Wellington Street West, 311 / 905-874-2000, TTY 905-874-2130, cityclerksoffice@brampton.ca). Membership, meeting schedule, agendas and minutes did not appear in the served HTML. **JS-only — see BROWSER-NEEDED.** The MYAP confirms the committee is real and active ("Review membership of the AAC to ensure that there are a minimum number of members who have lived experience with a disability"). Agendas/minutes are on pub-brampton.escribemeetings.com.
- **Accessibility Office contact (canonical)**: City Clerk's Office, 2 Wellington Street West, Brampton, ON L6Y 4R2; Tel 905-874-2101 | TTY 905-874-2101; accessibility@brampton.ca. Feedback form: https://forms.office.com/r/VrC2DGaYQE

---

## BRAMPTON LIBRARY (Brampton Public Library)

Note on URLs: the library site is on a different platform (Sandbox Software) at www.bramptonlibrary.ca. Its paths are inconsistent — `/programs-and-services/services/accessibility` and `/services/accessibility/services-for-people-with-disabilities` both resolve, but guessed variants (`/your-library/accessibility`, `/sitemap`) return 404. Crawl the nav, do not guess.

### Visiting Library Service (VLS) — Brampton Library home delivery
- **What it is**: Free home delivery of library materials to homebound Brampton residents, by volunteers.
- **Who runs it**: Brampton Library, Volunteer Services.
- **Catchment**: "homebound Brampton Residents".
- **Disability hook — eligibility QUOTED VERBATIM**:
  > "If you want to borrow library materials but are unable to visit a branch, our Visiting Library Service may be able to help. The Visiting Library Service delivers library materials to homebound Brampton Residents through the help of volunteers. **This free service is available to residents who cannot visit the library because of age, a physical or visual disability, or temporary immobilization due to illness or injury.** Library staff select materials based on your preferences and requests, including large print and standard print books, audiobook discs, movies, and materials from our multicultural collections."
  >> FILTER NOTE: the qualifying grounds are **age, physical disability, visual disability, or temporary immobilization from illness/injury**. As published this does NOT name intellectual, developmental, psychiatric or hearing disability. Same shape of narrowing as the snow-removal program — quote it, don't broaden it.
- **Ages**: none published; open to anyone meeting a ground above (age is one route, not a requirement).
- **Cost**: free — "This free service is available to…"
- **How to apply**: online "Apply for Visiting Library Service" application, or a paper form — "Print copies are available at your nearest neighbourhood library branch. To submit a paper application, email a pdf copy to vls@bramptonlibrary.ca or drop it off at any Brampton Library branch to the attention of the Supervisor, Volunteer Services."
- **URLs**:
  - Parent: https://www.bramptonlibrary.ca/programs-and-services/services/accessibility — LOADED-OK (200)
  - Child: https://www.bramptonlibrary.ca/services/accessibility/services-for-people-with-disabilities — LOADED-OK (200)
- **Contact**: 905-793-4636 ext. 74228; TTY 1-866-959-9994; vls@bramptonlibrary.ca
- **Currency evidence**: site footer "©2026 Brampton Public Library"; page live and application link active as of 2026-08-19.
- **Confidence**: **high**. **New?**: YES.

### CELA accessible collection via Brampton Library (print disability)
- **What it is**: Access to the Centre for Equitable Library Access collection through a Brampton Library membership. "More than 1 million titles in accessible formats, including DAISY audio, DAISY text, Braille, PrintBraille, eBraille, ePub, Word, and HTML" — with "Materials available for download (online) **or home delivery by mail**."
- **Disability hook — eligibility QUOTED VERBATIM**:
  > "The CELA collection is available to library customers with a print disability. A print disability is a learning, physical, or visual disability that prevents a person from reading conventional print. Print disabilities include, but are not limited to: **Learning disability**: An impairment relating to comprehension. **Physical disability**: The inability to hold or manipulate a book. **Visual disability**: Severe or total impairment of sight or the inability to focus or move one's eyes."
  > "The CELA collection is also available to educators and professionals who work with people with print disabilities."
  >> Note this one DOES cover learning disability — broader than VLS. A dyslexia diagnosis qualifies.
- **Ages**: none; collection includes "favourites for kids and teens".
- **Cost**: free with a library card.
- **How to apply (VERBATIM)**: "Self-register on the CELA website. If you have any further questions about CELA services, email them directly at help@celalibrary.ca or call 1-855-655-2273 for support. Alternatively, you can contact Brampton Library staff." Educators/professionals: CELA Educator Access Program (https://celalibrary.ca/educators) or Client Access Support Program (https://celalibrary.ca/client-access-support-program).
- **URL**: https://www.bramptonlibrary.ca/books-and-more/accessible-collections — LOADED-OK (200). Note https://www.bramptonlibrary.ca/index.php/library-services/accessibility (the URL the City's own accessibility Resources page links to) **redirects** here — the City's link text is stale but the destination is live.
- **Confidence**: high. **New?**: YES (CELA itself is national; the Brampton Library route into it is the local delivery agent, which is what the brief asks us to capture).

### Brampton Library accessible collections and reading aids (in-branch, no application)
All free with a library card; no eligibility test published except where noted. From https://www.bramptonlibrary.ca/books-and-more/accessible-collections — LOADED-OK (200):
- **DAISY audiobooks on CD** — "Brampton Library has a deposit collection of DAISY audiobooks on CD available **for exclusive use by customers with a print disability**." (the one collection with a stated disability gate)
- **Victor Reader Stratus DAISY reader** — "Two different models… are available to borrow from Brampton Library."
- **C-Pen ReaderPen** — "a portable, text-to-speech scanning tool… designed to assist those with a learning disability such as dyslexia or dyspraxia, and can aid individuals with low vision."
- **Envoy Connect** — "a simple, easy-to-use audio player designed for people with print disabilities… compatible with DAISY-format audiobooks and magazines from CELA."
- **Children's Braille books** (search "Junior Braille"); **Large Print Books** ("at least 13-point font… available at all Library branches"); **Decodable Books** ("phonics-based approach to help new or struggling readers"); **VOX Books** (picture books with attached audio readers); **Closed-captioned Films**; **Described Videos**; **Audiobooks on CD**.
- **Deposit Collections** — "Brampton Library provides recreational reading and listening collections to retirement homes and other long-term care facilities for use by residents. The collections are changed up to four times per year." Contact 905-793-4636 ext. 74228 / TTY 1-866-959-9994. (Institutional; mostly 65+ but not exclusively.)
- Confidence: high. New?: YES.

### Assistive technology and equipment in Brampton Library branches
From https://www.bramptonlibrary.ca/programs-and-services/services/accessibility/assistive-technology-and-equipment — LOADED-OK (200). Free, in-branch, no application. Branch availability is published per item — useful, because it is NOT uniform:
- **Adjustable Workstations** — Chinguacousy, Four Corners, South Fletcher's.
- **Large Trackball Mouse** ("requires less fine motor control") — Chinguacousy, Cyril Clark, Four Corners, Gore Meadows, Mount Pleasant Village, South Fletcher's, Springdale.
- **Large Print Keyboards** — "Available at all Brampton Library branch locations."
- **Magnifying Sheet Lens** — Chinguacousy, Cyril Clark, Four Corners, Gore Meadows, Mount Pleasant Village, Springdale.
- **Walkers** — "A walker is a tool designed for persons with disabilities or older adults who need support to maintain balance or stability while walking." Available at Chinguacousy, Cyril Clark, Four Corners, Gore Meadows, Mount Pleasant Village, South Fletcher's.
- **ZoomText** (magnification/screen reading) — all branches. **BrowseAloud Plus** (text-to-speech) — on branch computers.
- **TTY**: "Brampton Library provides better communication for customers with a hearing or speech disability by enabling them to use their own TTY devices from home to contact the library directly. Talk to the Brampton Library using TTY and call **1-866-959-9994**."
- Confidence: high. New?: YES.

### Memory Care Kits — Brampton Library
- **What it is (VERBATIM)**: "Memory care kits are now available in our catalogue for those experiencing dementia and memory loss to enjoy with loved ones and caregivers. Each kit contains a variety of items that exercise the brain and encourage social connection, including puzzles, games, conversation cards, books, sensory activities, and more. There are kits for early, mid, and late stage memory loss, as indicated on each title."
- **Disability hook**: dementia/memory loss. Explicitly framed for the person AND their caregivers — directly relevant to our caregiver user.
- **Ages**: none published. NB dementia skews 65+, but the kits are not age-gated and young-onset dementia is in scope.
- **Cost**: free with a library card. **Loan terms (VERBATIM)**: "Each Brampton Library cardholder may borrow five (5) kits for up to 21 days… Returns must be made in person to a Library staff member during open hours… please do not attempt to return a kit through a book return/dropbox." Available at all branches, first-come first-served, holds via the catalogue.
- **How to apply**: no application — place a hold with a library card.
- **URL**: https://www.bramptonlibrary.ca/memory-care-kits — LOADED-OK (200). (Guessed path /books-and-more/library-of-things/memory-care-kits → 404; the real path is the short one.)
- **Contact**: 905-793-4636.
- **Confidence**: high. **New?**: YES.
- Also on this page, the library's own referral list (third-party, routing knowledge only): Alzheimer Society of Peel, Alzheimer Society of Canada, Forward with Dementia, Schlegel-UW Research Institute for Aging, Canadian Dementia Learning and Resource Network, Dementia Friendly Canada, City of Brampton Adult 55+ Community Groups, Age Friendly Brampton.

### Brampton Library — accessibility governance
- Statement (VERBATIM): "Brampton Library is committed to making its resources and facilities accessible to everyone: **people with disabilities, their families, and/or caregivers**. We provide equitable library services to all Brampton residents."
- "Brampton Library is a dedicated member of the City of Brampton's Accessibility Advisory Committee."
- Library has its **own** Multi-Year Accessibility Plan (its second) plus 2020 and 2023 Accessibility Compliance Reports, all published as PDFs from the accessibility page.
- Feedback routes: in person; comment cards at all branch desks; **905-793-4636 ext. 74311** or **TTY 1-866-959-9994**; chieflib@bramptonlibrary.ca; by mail to Chief Librarian, Brampton Library, Corporate Services, 65 Queen Street East, Brampton, ON L6W 3L6.
- **Sensory kits / sensory space at the library**: NOT FOUND as a distinct library service. The library's "Library of Things" carries Memory Care Kits, Seasonal Activity Kits, ROM Passes, GoPro kits, telescopes, radon detectors and board games — no sensory kit. The only sensory space found in Brampton is the City's Multi-Sensory Room at Paul Palleschi Recreation Centre (above), not a library one. The library's accessibility page links out to the third-party "Autism Resource Hub: list of sensory-friendly venues and businesses" (https://autismresourcehub.org/places) rather than offering its own. Treat as a soft absence — see hunt log.

---

## CORRECTION CHECK — ActiveAssist (already carried; current figures captured verbatim)

### ActiveAssist (City of Brampton) — CURRENT amounts and eligibility, verbatim
- **What it is (VERBATIM)**: "ActiveAssist is a fee subsidy program offered by the City of Brampton, designed to help low-income families and individuals in Brampton participate in Recreation programs. Confidentiality is always maintained. This assistance is given in the form of a credit to your account."
- **What the credit buys (VERBATIM)**: "Subsidy credits can be used towards: Most registered programs / Drop-in programs / Memberships / *some exclusions apply"
- **DOLLAR AMOUNT — CURRENT, VERBATIM**:
  > "Once your application is received and approved, your account will be activated. Staff will apply the subsidy amount to the primary account holder as a single lump sum payment in the amount of **$275 for each eligible member of the family** (e.g. An approved family of four (4) would receive **$1,100.00**)."
  > "Once approved, you qualify for the program for **2 years**."
  > "Please Note: Expired ActiveAssist subsidy allocation will not be automatically renewed for you. If your ActiveAssist subsidy has expired and you would like to renew, please re-apply…"
- **INCOME THRESHOLDS — CURRENT, VERBATIM** (from the "Confirm if you Qualify" page; "Note: This chart is based on Statistics Canada's Low Income Cut-Offs (LICO)"):
  | Family Size | Maximum Income |
  |---|---|
  | 1 Person | $25,909 |
  | 2 Persons | $31,533 |
  | 3 Persons | $39,265 |
  | 4 Persons | $48,986 |
  | 5 Persons | $55,781 |
  | 6 Persons | $61,862 |
  | 7 Persons or more | $67,944 |
- **Other eligibility (VERBATIM)**: "1. Resident of Brampton. 2. Dependents over the age of 18 enrolled in full-time school and living in the same household as the applicant, must include proof of Full Time Enrollment with the application (e.g. transcript, timetable or letter from education institution). A dependent over the age of 18 who is working and living in the same household as the applicant, must apply on their own and provide a copy of their own Notice of Assessment."
- **DISABILITY ROUTE IN (VERBATIM)**: under "Proof of Income → Net Family Income", the accepted documents include "**Ontario Works and Ontario Disability Program Drug Benefit Eligibility Card**". So an ODSP drug benefit card alone proves income — no Notice of Assessment needed. Also accepted: Canada Child Tax Benefit Notice; GST/HST Credit Notice; (individual) CRA Notice of Assessment (T451), GST/HST Credit Notice, Trillium Benefit Notice.
- **Newcomers (VERBATIM)**: "Newcomers/refugees who have landed within the last 12 months, MUST provide BOTH of the following documents: Government of Canada Confirmation of Permanent Residence; OR Refugee Protection Claimant Document; and Proof of Residency."
- **Credit rules (VERBATIM)**: "Please note: The credit has no real cash value. Any refunds from cancelled or withdrawn programs will be returned to your account as a credit. Any unused credits remaining at the end of your enrolment period cannot be carried over, transferred to another individual family member, or redeemed for cash."
- **How to apply (VERBATIM)**: "There are three easy ways to apply for ActiveAssist: Online (must attach required documentation with application) / Pick up or drop off an application form at any Brampton Recreation Centre / By mail to: ActiveAssist Brampton, 2 Wellington St. W., Brampton, ON L6Y 4R2"
  - Online form: https://workflow.brampton.ca/appbuilder/forms?code=8109000D3AF35E5711EEC9C441BF4CB1&Process=ActiveAssist
  - Fillable PDF: https://www.brampton.ca/EN/residents/Recreation/Connections/Documents/ActiveAssist%20-Program-Application-Form.pdf
- **LIVE SERVICE NOTICE (VERBATIM) — dated currency evidence and an operationally useful caveat**:
  > "Please note that we are experiencing an influx of Active Assist applications resulting in longer wait times for approvals. Staff are working diligently to process applications as quickly as possible. We appreciate your patience during this time. Please email recreation@brampton.ca should you have any questions."
  Present on the page as of 2026-08-19. Worth surfacing to a caregiver — apply early, expect a delay.
- **URLs**: https://www.brampton.ca/EN/residents/Recreation/Active-Assist/Pages/welcome.aspx — LOADED-OK (200); https://www.brampton.ca/EN/Residents/Recreation/Active-Assist/Pages/Confirm-If-You-Qualify.aspx — LOADED-OK (200); FAQ https://www.brampton.ca/EN/residents/Recreation/Customer-Care/Pages/Active-Assist-FAQs.aspx
- **Contact**: recreation@brampton.ca; activeassist@brampton.ca; 311 / 905-874-2000.
- **Confidence**: high.
- **>> CORRECTION FLAGS**: check the carried row against (a) **$275 per eligible family member**, lump sum; (b) **2-year** approval term with NO auto-renewal; (c) the **LICO table above**; (d) the ODSP drug benefit card as sufficient income proof; (e) credits are non-transferable, non-cashable, non-carry-over; (f) the current application backlog notice.
- **NOT a disability program**: ActiveAssist is purely income-tested — no disability hook in its own eligibility. Its disability relevance is (i) the ODSP-card proof route and (ii) that it **stacks conceptually with** the separate Accessibility Support Discount. The site does not say whether the two can be combined — **UNSETTLED, worth a call to activeassist@brampton.ca.**

---

## PROPERTY TAX

### Property Tax Assistance Program for Eligible Low Income Seniors and Disabled Taxpayers (City of Brampton)
- **What it is (VERBATIM)**: "The City of Brampton offers a tax rebate on annual property taxes for low income seniors and low income persons with disabilities who own and occupy their own home. The rebate is applied to your account to offset property taxes. **This program replaces the previous programs offered by the City and the Region of Peel.**"
  >> **CORRECTION FLAG — READ THIS.** We carry "Peel Property Tax Rebate for Persons with Disabilities" as a Region of Peel row. The City of Brampton's own tax page states the Region's program has been **replaced** by this City-administered one. For a Brampton resident, the correct program to route to is the CITY's, applied for through the City Tax Office — not the Region. Our carried Peel row needs verifying and probably re-scoping (it may still be right for Mississauga/Caledon — out of my scope, flag to those agents).
- **Who runs it**: City of Brampton, Tax Services / Treasurer.
- **Catchment**: Brampton — "The taxpayer has been assessed as an owner of the residential property located in the municipality for at least one year."
- **Disability hook — eligibility QUOTED VERBATIM**:
  > "Eligibility requirements are a combination of both taxpayer and property status. For the taxpayer to be eligible: Low-income seniors or disabled taxpayers are eligible to apply if: they are 65 years of age and in receipt of the Guaranteed Income Supplement (GIS) under Part II of the Old Age Security Act, **or the person is disabled and in receipt of benefits under the Ontario Disability Support Program Act**. The taxpayer has been assessed as an owner of the residential property located in the municipality for at least one year."
  > "For a property to be eligible: It must be in either Residential or Farm Class / It is the principal residence of the owner or the spouse of the owner / Every owner of the property is either an eligible owner or the spouse of an eligible owner."
  >> The disability route is a **hard ODSP gate** — "in receipt of benefits under the Ontario Disability Support Program Act". Not DTC, not a doctor's note. ODSP receipt or nothing. There is no separate income test on the disability route: being on ODSP IS the test. **This makes it a clean, high-value cross-reference from a program we already carry** — any Brampton homeowner on ODSP should be told about this.
  >> The 65+/GIS route is out of our population scope; the ODSP route is squarely in it (under-65 ODSP homeowners).
- **Ages**: no age requirement on the ODSP route.
- **Cost/value QUOTED VERBATIM**: "Effective 2023, the rebate amount includes an annual adjustment to the property tax rebate amount equal to the Toronto CPI level. **The amount of the rebate for the 2026 tax year is $590.00.**"
  >> Note the amount is CPI-indexed annually — a standing freshness trigger. Capture 2026 = $590.00 and re-verify each tax year.
- **How to apply (VERBATIM)**: "Eligible seniors or disabled taxpayers must **apply annually**. Applications must be made by **December 31st of the current taxation year**."
  > "How to get an Application: Download a copy of the Property Tax Assistance Program Application / Call the Tax Office at 905.874.2000"
  - Application PDF: https://www.brampton.ca/EN/residents/Taxes-Assessment/Documents/eForms/eldapp.pdf
  >> ANNUAL re-application with a **December 31 deadline** — a strong proactive-reminder candidate. Missing the date forfeits the year.
- **Authorising by-laws (all linked from the page)**: By-law 057-2010 (https://www.brampton.ca/EN/City-Hall/Bylaws/Archive/057-2010.pdf), as amended by By-Law 254-2017 (.../254-2017.pdf) and By-Law 68-2022 (.../068-2022.pdf).
- **URLs**:
  - Parent: https://www.brampton.ca/EN/residents/Taxes-Assessment/Pages/Welcome.aspx — LOADED-OK (200)
  - Child: https://www.brampton.ca/EN/residents/Taxes-Assessment/taxation/Pages/tax-adjustments-rebates.aspx — LOADED-OK (200)
- **Contact**: Tax Services, 905-874-2000, or 311 within city limits.
- **Currency evidence**: page states the rebate amount **for the 2026 tax year** — current-year figure, refreshed for the live taxation year.
- **Confidence**: **high**.
- **How found**: Taxes & Assessment index → "Tax Adjustments, Appeals & Rebates". NOT linked from the accessibility section — a second reason the corporate tree had to be crawled independently of the accessibility tree.
- **New?**: YES as a City of Brampton row; and it **supersedes/corrects** the carried Peel row for Brampton residents.

### Not disability-relevant (checked and excluded, same page)
- **Charities Rebate Program** — Municipal Act s.361, 40% rebate, for "eligible registered charities occupying commercial or industrial property". Organisation-facing, no disability hook. Out of scope per the brief.
- **Section 357/358 tax appeals and adjustments** — general assessment-error relief, $30 per application per year, no disability hook. Out of scope.
- **No property tax DEFERRAL program** for people with disabilities was found on the City's tax pages — only the rebate above.

---

## FRANCOPHONE SERVICES — largely a NEGATIVE finding

**Summary: the City of Brampton publishes NO French-language recreation or community programming, and no designated French-language service commitment. What exists is translated news releases and a multilingual phone line. Do not build a Brampton francophone-services row on this.**

- **Translated Media (news only)** — https://www.brampton.ca/EN/City-Hall/News/Pages/French.aspx — LOADED-OK (200). The City republishes news releases and Service Information Updates in eleven languages: "Français (French), ਪੰਜਾਬੀ (Punjabi), ગુજરાતી (Gujarati), اردو (Urdu), हिंदी (Hindi), தமிழ் (Tamil), Español (Spanish), Tagalog (Filipino), Português (Portuguese), Tiếng Việt (Vietnamese), Italiano (Italian)", archived by year 2018–2026. French is one of eleven, with no special status — this is translation of press material, not service delivery.
  >> NB the year and news-type selectors on this page are `href="#"` JS toggles; the actual release lists did not render over curl. **JS-only — see BROWSER-NEEDED**, though the content behind them is press releases, not programs.
- **311 multilingual line (VERBATIM)**: "311 provides residents, businesses and visitors with easy access to non-emergency City services, programs and information 24 hours a day, seven days a week. You can speak with an agent between 7 am to 12 am, **with support available in more than 150 languages**." — https://www.brampton.ca/en/online-services/pages/311-brampton.aspx — LOADED-OK (200). Interpretation, not a French service per se, but it IS the practical route for a francophone caregiver. Also note the City is mid-change here: "Modernizing 311 and Brampton Transit Call Centre Services."
- **No French site**: https://www.brampton.ca/FR/residents/Pages/Welcome.aspx — **404**. There is no `/FR/` site tree; brampton.ca is English-only with per-item translations.
- **Legal position**: Brampton sits inside a French Language Services Act designated area (Peel), but the FLSA binds **provincial** government services, not municipalities. Nothing on brampton.ca claims a municipal French-language service obligation. Consistent with the City publishing none.
- **Library**: Brampton Library does carry French collections — "French Books and Movies" and "French eResources" appear in its Books-and-More nav, and Mango Languages offers French instruction. These are collections, not disability services, and not francophone *service delivery*. (Guessed URL /books-and-more/world-languages/french-books-and-movies → 404; the working path is under /books-and-more/books/french-language.)
- **Third-party lead, NOT a City program**: search surfaced "Centre culturel de ressources francophone (CEREFRAC)" as a francophone cultural resource associated with Brampton, and Peel Region was reported to run an online French Services Directory. **Neither is a City of Brampton service — both are outside my scope.** Flag the Peel French Services Directory to the Region-of-Peel agent; flag CEREFRAC as an unverified community-org lead (I did not load or verify it, and it does not meet the evidence bar).
- **Confidence**: high that the City publishes no French-language programming; medium that nothing exists behind the JS-only site search (see BROWSER-NEEDED).

---

## OTHER ITEMS CHECKED

### Free recreation programs (City of Brampton) — no disability hook, but useful context
https://www.brampton.ca/EN/residents/Recreation/Connections/Pages/Free-Programs.aspx — LOADED-OK (200). Free programming with no fee and no eligibility test: Ontario Afterschool Program (grant-funded, "Registration for this program is for specific schools only"); **Canadian Tire Jumpstart** Community Development Grant programs ("This grant will go a long way towards helping us offer free, accessible programs for our community! Registration is open." — note the City links Jumpstart from within its Active-Assist section); Alectra Sponsored Sport Sessions; Capital Power Skates (holiday); Tim's Swims (summer); youth basketball drop-in; plus free seasonal events (Buzz into Spring, Fright Night, Movies Under the Stars, International Yoga Day — "All ages and abilities are welcome"). Also live on the recreation home page: "Splash into Summer for FREE — Cool off this summer and enjoy FREE public swim drop-ins for all ages from June 29 to September 6 at select recreation centres!" (https://www.brampton.ca/freeswims).
**None of these has a disability eligibility hook** — per the brief's exclusion of generic low-income/no-hook programs, they are routing knowledge, not rows. Jumpstart itself is a national charity with a disability-inclusive remit; the City is only a delivery site.

### Accessible Recreation Amenities / Accessible Playgrounds
- https://www.brampton.ca/EN/residents/Recreation/Customer-Care/Pages/Recreation-Centre-Amenities.aspx — LOADED-OK (200) — "View accessible fitness equipment and amenities at select Recreation Centres."
- https://www.brampton.ca/en/residents/parks/pages/parks-playgrounds.aspx — accessible playgrounds, linked from the City's accessibility Resources page.
- Facility information, not benefits. No eligibility, no cost, no application. Not rows.

### Water / utility rebates — VERIFIED ABSENCE at the City level
- **Water and wastewater in Brampton are billed by Peel Region, not the City.** The City's own Home-and-Property tree covers Building Permits, Enforcement and By-law, Garbage and Recycling, New Subdivisions, Planning and Development, Renting, Storm Water, Tax and Assessment — with no water utility and no water-bill rebate. Method: read the full site navigation tree served on every brampton.ca page (captured from the Recreation and Inclusion pages) plus the Taxes & Assessment index and its "Tax Adjustments, Appeals & Rebates" child in full; the only City rebates published are the Property Tax Assistance Program (above) and the Charities Rebate.
- Conclusion: **no City of Brampton water or utility rebate with a disability route exists.** Any Peel water/wastewater assistance belongs to the Region-of-Peel agent, not to me.

### Youth supports
https://www.brampton.ca/EN/residents/youth/Pages/Welcome.aspx — LOADED-OK (200). General youth hub; no disability-specific program beyond the inclusion stream already captured.

### Snow Removal Financial Assistance — additional operational detail (from the FAQ page)
https://www.brampton.ca/EN/residents/Roads-and-Traffic/Maintenance-Programs/Snow-Clearing-Operations/Pages/Snow-Removal-Financial-Assistance-FAQs.aspx — LOADED-OK (200). VERBATIM:
- "Qualifying homeowners or primary renters who are senior citizens and/or **people with physical disabilities** can apply…" — the FAQ independently confirms the physical-disability restriction. Two separate City pages say the same thing, so this is not a drafting slip.
- **The City funds the cost, it does not do the work**: "The City of Brampton only provides the financial assistance for clearing snow from sidewalk(s) and driveways, not the service. Residents are responsible for finding their own service provider." (Important — a caregiver expecting a City crew will be disappointed.)
- Proof of service: "A cash receipt for each occurrence of service is preferred; however, the City will accept a cash receipt for a one-time seasonal fee. If your snow-clearing service provider does not provide receipts, ensure that each occurrence of service is recorded on the reimbursement form including the date of service, the cost incurred and the service provider's signature."
- Cash-flow note: "If you hired a snow-clearing service provider and you need to pay for the service in advance, you may submit your reimbursement form immediately; however, **the City will not process the reimbursement forms until January**."
- Hard cutoff: "The City of Brampton will not process reimbursement forms received after July 31, 2026."
- Inquiries: 311 Brampton, "TTY for hearing impaired 905.874.2130".
- **No medical documentation requirement is published anywhere** for the disability route — neither the main page nor the FAQ names a physician form or proof. Only the application PDF would settle it. UNSETTLED.

---

# HUNT LOG

## Method
brampton.ca is SharePoint. Per the brief I led with **direct URL probing plus crawling the site's own navigation**, not search. `curl -sL` with a normal desktop browser User-Agent worked on the first try — **no 403s, no bot-blocking, no need for r.jina.ai at any point**. Extracted content by cutting each page at its `Page Content` marker (SharePoint's content-start token) to strip the ~200-line global nav that otherwise swamps every page.

**Important positive finding about the JS risk the brief warned of**: brampton.ca's collapsible accordions (`[#]` toggles on the Accessibility Support Discount, camp FAQ, snow FAQ, PRESTO FAQ pages) are **server-rendered** — the answer text is in the served HTML even though the UI shows it collapsed. So the "collapsed accordion hid a program" failure mode did NOT recur here. Where content genuinely did not render, I have listed it under BROWSER-NEEDED rather than calling it an absence.

## Every URL loaded (status as marked)
City of Brampton — recreation:
- /EN/residents/Recreation/Pages/Welcome.aspx — 200
- /EN/residents/Recreation/Programs-Activities/Pages/Inclusion-Integration.aspx — 200
- /EN/residents/Recreation/Programs-Activities/Pages/Inclusive-Registered-and-Drop-in-Programs.aspx — 200 (live event/fee widget failed: "We are having a difficulty to load your requested events")
- /EN/residents/Recreation/Active-Assist/ — 200
- /EN/residents/Recreation/Active-Assist/Pages/welcome.aspx — 200
- /EN/residents/Recreation/Active-Assist/Pages/Accessibility-Support-Discount.aspx — 200
- /EN/Residents/Recreation/Active-Assist/Pages/Confirm-If-You-Qualify.aspx — 200
- /EN/residents/Recreation/Customer-Care/Pages/Program-Guidelines-and-Admission-Standard.aspx — 200
- /EN/residents/Recreation/Customer-Care/Pages/Recreation-Centre-Amenities.aspx — 200
- /EN/residents/Recreation/Programs-Activities/Pages/Camps.aspx — 200
- /EN/residents/Recreation/Programs-Activities/Pages/Camp-Information.aspx — 200 (event widget failed)
- /EN/residents/Recreation/Customer-Care/Pages/Camp-Programming-FAQ-.aspx — 200
- /EN/residents/Recreation/Connections/Pages/Free-Programs.aspx — 200
- /EN/residents/Recreation/Programs-Activities/Swimming/Pages/Swimming-Lessons.aspx — 200 (no disability content; adapted swimming lives on the Inclusion pages instead)
- /EN/residents/youth/Pages/Welcome.aspx — 200

City of Brampton — city hall / accessibility:
- /EN/City-Hall/Accessibility/Pages/Welcome.aspx — 200
- /EN/City-Hall/accessibility/ — 200
- /EN/City-Hall/Accessibility/Pages/Resources.aspx — 200 ← **the single most valuable index page; it is the City's real list of "Accessible Services, Programs & Facilities" and it links out of the accessibility silo into Roads, Parking, Parks, Library and Transit**
- /EN/City-Hall/Accessibility/Pages/Alternate-Format-Request.aspx — 200
- /EN/City-Hall/Accessibility/Pages/Assistive-Listening-Devices.aspx — 200
- /EN/City-Hall/Council-Committees/Pages/Accessibility-Advisory-Committee.aspx — 200 but body empty (JS-only)
- /EN/City-Hall/Accessibility/Documents/2022-2026 Multi-Year Accessibility Plan.pdf — 200, PDF, 17pp, READ IN FULL
- /EN/City-Hall/Accessibility/Documents/COB Accessible Parking Manual.pdf — 200, PDF, 1.78 MB (technical design manual)
- /EN/City-Hall/Accessibility/Pages/Multi-Year-Accessibility-Plan.aspx — **404** (dead link from the site-wide 2027–2031 consultation banner)
- /EN/City-Hall/News/Pages/French.aspx — 200 (year/type selectors are JS)
- /EN/residents/Accessibility/Pages/Welcome.aspx — **404** (guessed; accessibility lives under /EN/City-Hall/, not /EN/residents/)

City of Brampton — transit:
- /EN/residents/transit/Pages/Welcome.aspx — 200
- /EN/residents/transit/Accessible-Service/Pages/welcome.aspx — 200
- /EN/residents/transit/Accessible-Service/Pages/accessible-service.aspx — 200 ← carries the support-person sentence
- /EN/residents/transit/Accessible-Service/Pages/MagnusCards.aspx — 200
- /EN/residents/transit/Fares/Pages/Welcome.aspx — 200
- /EN/residents/transit/Fares/Pages/TransitFares.aspx — 200
- /EN/residents/transit/Fares/Pages/PRESTO.aspx — 200
- /EN/residents/transit/Fares/Pages/AffordableTransitProgram.aspx — 200
- /EN/residents/transit/riding-with-us/Pages/The-Transit-Code.aspx — 200 (no support-person content)
- /EN/residents/transit/Fares/Lists/FaresNew — 200 but renders "We are Sorry / The content you are looking for is not available." (**broken link on the live fares page**)
- /EN/residents/transit/Fares/Lists/Fares — 200, same broken-list page
- /EN/residents/transit/Pages/Accessibility.aspx — **404** (guessed)

City of Brampton — tax, parking, roads, 311:
- /EN/residents/Taxes-Assessment/Pages/Welcome.aspx — 200
- /EN/residents/Taxes-Assessment/taxation/Pages/tax-adjustments-rebates.aspx — 200
- /EN/residents/Parking/Pages/Accessible-Parking-Permits.aspx — 200
- /EN/residents/Roads-and-Traffic/Maintenance-Programs/Snow-Clearing-Operations/Pages/Snow-Removal-Financial-Assistance.aspx — 200
- /EN/residents/Roads-and-Traffic/.../Snow-Removal-Financial-Assistance-FAQs.aspx — 200
- /en/online-services/pages/311-brampton.aspx — 200
- /EN/residents/Pages/Welcome.aspx — 200 (thin/redirect shell)
- /EN/City-Hall/Pages/A-Z-Services.aspx — **404** (no A-Z index exists at that path; I used the site-wide nav tree instead, which is fully server-rendered on every page and enumerates the whole IA)
- /EN/Search/Pages/results.aspx?k=francophone — 200 but **results are JS-only** (SharePoint search client controls); same for k=french+language
- /EN/City-Hall/Corporate-Initiatives/Equity-Office/Pages/Welcome.aspx — **404** (guessed)
- /FR/residents/Pages/Welcome.aspx — **404** (no French site tree)

Council / by-law documents (pub-brampton.escribemeetings.com) — all 200, application/pdf, text extracted:
- filestream.ashx?DocumentId=157331 — Appendix 6, Transit Division Fees & Charges, Current/Proposed Q1 2026
- filestream.ashx?DocumentId=157339 — Schedule F, Transit Division Fees & Charges, Current/Proposed Q1 2026
- filestream.ashx?DocumentId=79132 — Appendix B, 2023 Proposed Fare Change
- filestream.ashx?DocumentId=22517 — Appendix A, DRAFT User Fee By-law 380-2003 Amendment (2021)

Brampton Library (www.bramptonlibrary.ca):
- / — 200
- /index.php/library-services/accessibility — 200, **redirects** to /books-and-more/accessible-collections (the City's accessibility Resources page still links the old path; the redirect works)
- /books-and-more/accessible-collections — 200
- /programs-and-services/services/accessibility — 200
- /programs-and-services/services/accessibility/assistive-technology-and-equipment — 200
- /services/accessibility/services-for-people-with-disabilities — 200 ← Visiting Library Service
- /memory-care-kits — 200
- /your-library/accessibility — **404** (guessed)
- /books-and-more/library-of-things/memory-care-kits — **404** (guessed; the real path is the short /memory-care-kits)
- /sitemap — **404** (guessed; the footer "Sitemap" link is not at that path)
- /books-and-more/world-languages/french-books-and-movies — **404** (guessed)

## Searches run (all with "Ontario" appended, per the brief)
1. `Brampton Transit "support person" travels free disability card Ontario` — useful; surfaced the escribe fee-schedule PDFs and confirmed TTC/Metrolinx contrast.
2. `"Brampton Transit" accessibility support person free fare PRESTO Ontario` — useful; surfaced DocumentId=79132 and 22517.
3. `Brampton Transit fare change 2026 "Support Person" user fee by-law schedule Ontario` — **the decisive one**; surfaced the Q1 2026 schedules (157331, 157339).
4. `"City of Brampton" francophone French language services francophone affairs Ontario municipal` — largely empty for City services; confirmed the FLSA-binds-provincial-not-municipal position.
5. `brampton.ca French language services Brampton municipal francophone community Ontario` (domain-restricted to brampton.ca + bramptonlibrary.ca) — surfaced only the translated-news page and library French collections. Effectively an empty result for programming.
6. `Brampton Ontario city services French "en français" recreation programs francophone residents` — mostly private language schools; no City programming. Empty for our purposes.

The "append Ontario" rule mattered: without it, "Brampton" collapses onto Brampton, Cumbria/UK namesakes. No UK contamination appeared in any of the six searches.

## Blocks hit, and how I got round them
- **brampton.ca robots.txt declares no sitemap** (per the brief) — worked around by crawling the site-wide navigation tree, which SharePoint renders server-side into EVERY page. One page fetch yields the complete information architecture. This is the reliable index on this site.
- **No A-Z services index exists** (/EN/City-Hall/Pages/A-Z-Services.aspx → 404) — same workaround.
- **SharePoint site search is JS-only** — could not query the site directly. Worked around with domain-restricted external search plus exhaustive nav crawling.
- **Accessibility is NOT under /EN/residents/** — it is under /EN/City-Hall/Accessibility/. The first guess 404'd. Found the real path from a link on the Recreation page.
- **The recreation tree and the corporate accessibility tree do not cross-link symmetrically.** Snow Removal Financial Assistance and the accessible-parking privileges are reachable ONLY from /EN/City-Hall/Accessibility/Pages/Resources.aspx; the Property Tax Assistance Program is reachable from NEITHER and only from the Taxes tree. **Three separate trees had to be crawled.** This is the main lesson for the next municipal sweep.
- **PDF text extraction** — used pypdf; all four escribe PDFs and the MYAP extracted cleanly, no OCR needed.

## VERIFIED ABSENCES (with method)
1. **No support-person CARD/permit on Brampton Transit.** Method: loaded the fares index, the full fare table incl. its "Fare Category Details" block, the PRESTO page, the Accessible Service index and all four children, and the authoritative Q1-2026 fee schedules. Every documented free-fare category names its document ("with CNIB Card", "with Brampton Senior ID"); the Support Person line names none, and no application/form/card page exists. **The BENEFIT exists and is free — there is simply nothing to apply for.**
2. **The City of Brampton does not issue accessible parking permits.** Method: the City's own page answers it under the heading "Who Issues Accessible Parking Permits?" — "The City of Brampton does not issue these permits, the Province of Ontario assumes this responsibility." Corroborated by the accessibility Resources page linking out to ontario.ca. Provincial APP already carried.
3. **No City of Brampton water/utility rebate with a disability route.** Method: full read of the Taxes & Assessment index and its rebates child (the only City rebates published are the Property Tax Assistance Program and the Charities Rebate), plus the complete Home-and-Property nav tree, which contains no water utility — water/wastewater is billed by Peel Region, not the City.
4. **No City of Brampton French-language recreation or community programming, and no municipal French-language service commitment.** Method: /FR/ tree 404s; the only French content is translated news releases (one of eleven languages) plus a 150-language 311 interpretation line; three searches (two domain-restricted) returned no City programming. Caveat: the JS-only site search could not be queried directly, so this is a strong but not airtight absence.
5. **No library sensory kit or sensory space.** Method: read the library's full Library-of-Things nav (ROM Passes, GoPro kits, telescopes, radon detectors, Memory Care Kits, Seasonal Activity Kits, board games) and its accessibility + accessible-collections pages. The library links out to a third-party sensory-friendly-venues list instead of offering its own. The only sensory space in Brampton is the City's Multi-Sensory Room at Paul Palleschi Recreation Centre.
6. **No property tax DEFERRAL for people with disabilities** — only the rebate. Method: full read of the tax adjustments/rebates page, which enumerates every City tax relief measure.

## BROWSER-NEEDED (exact URL + exact question)
1. https://www.brampton.ca/EN/residents/Recreation/Programs-Activities/Pages/Inclusive-Registered-and-Drop-in-Programs.aspx — the live program widget failed server-side ("We are having a difficulty to load your requested events"). **Q: What are the current session dates, locations and per-program FEES for A.D.A.P.T., Life Skills, Out and About, Swim and Explore, the Inclusion swim/skate drop-ins and small groups, Weekly Drop-In Dance, and the Multi-Sensory Drop-In?**
2. https://www.brampton.ca/EN/residents/Recreation/Programs-Activities/Pages/Camp-Information.aspx — same widget failure. **Q: What does the "Integration Support Request" registration item cost (is 2:1 support free?), and what is the published fee for 1:1 support at camp?** The page says only "for an additional fee".
3. https://cityofbrampton.perfectmind.com/Menu/MemberRegistration/MemberSignIn — the PerfectMind registration portal. **Q: Confirm the fees above and whether ActiveAssist credit can be applied to the Accessibility Support Discount membership price (i.e. do the two stack?).**
4. https://www.brampton.ca/EN/City-Hall/Council-Committees/Pages/Accessibility-Advisory-Committee.aspx — body renders empty over curl. **Q: AAC membership, meeting schedule, and links to its published plans/reports.** (Agendas/minutes are on pub-brampton.escribemeetings.com as a fallback.)
5. https://www.brampton.ca/EN/Search/Pages/results.aspx?k=francophone (and `k=french`, `k=disability`, `k=inclusion`) — SharePoint search is JS-only. **Q: Does the site search surface any City page I did not reach by nav crawling — particularly any French-language service?** This is the one gap that keeps absence #4 from being airtight.
6. https://www.brampton.ca/EN/City-Hall/Accessibility/Pages/Assistive-Listening-Devices.aspx — **Q: WHICH service counters actually have hearing loops?** The page describes the installation but the index text does not enumerate locations.
7. https://www.brampton.ca/EN/City-Hall/News/Pages/French.aspx — year and news-type selectors are `href="#"` JS toggles. **Q: low priority — press releases only, no programs expected.**
8. https://www.brampton.ca/EN/residents/Recreation/Active-Assist/Documents/Accessibility-Support-Discount-Form.pdf and .../eForms/eldapp.pdf (Property Tax Assistance application) and the Snow Removal application — **Q: what documentation does each form actually demand?** In particular, the snow-removal program publishes NO medical-proof requirement anywhere in its web pages despite requiring a "permanent physical disability"; only the form will say.

## OPEN QUESTIONS / UNSETTLED
- Do ActiveAssist and the Accessibility Support Discount **stack**? Nothing published says. Worth one email to activeassist@brampton.ca.
- The **"Special Purpose Tickets for special education students"** free-transit line references "program guidelines" that are not published anywhere on brampton.ca. Real benefit, unknown mechanics — likely administered through the school boards.
- Whether a Brampton Transit operator may in practice **ask a support person for proof**. Published text says only "Riders may be asked to present identification at the Operators discretion."
- Whether the snow-removal program requires **medical documentation** for the permanent-physical-disability route.
- The **2027–2031 Multi-Year Accessibility Plan** is in consultation and its page 404s. Standing freshness trigger — re-sweep Brampton when it publishes.
- The **Property Tax Assistance rebate is CPI-indexed annually** ($590.00 for 2026) — standing freshness trigger each tax year.

## Approximate tool-call count
~55 tool calls (≈40 Bash fetch/extract batches covering ~60 distinct URLs, 6 web searches, ~9 file writes). No sub-agents were spawned.
