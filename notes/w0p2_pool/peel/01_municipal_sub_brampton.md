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

