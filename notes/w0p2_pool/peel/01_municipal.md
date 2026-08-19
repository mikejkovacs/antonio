# FINDER 01 — MUNICIPAL (Peel) — CANDIDATES
Modality: mississauga.ca + brampton.ca + caledon.ca, each swept separately.
Status: IN PROGRESS — written early per v1.13, re-saved as work proceeds.

---

# REQUIRED DELIVERABLE — grid cell `support_person_transit_card`

## MiWay (City of Mississauga) — SETTLED: provision exists, **NO CARD**
- **What it is:** MiWay lets a person with a disability travel with a support person for **one fare between the two of them**. There is **no card, no application and no registration** — the rider declares it to the operator.
- **Exact name as published:** MiWay does not name it. It appears as an unnamed bullet under "Support person" on the fare-prices page and under accessible services.
- **Eligibility prose (quoted, accessible-services page):** "If you're a CNIB card holder or a person with a disability travelling with a support person, you only pay a single fare." · "A support person helps to provide assistance to a person with a disability, such as helping you board or exit the bus, or securing your mobility aid." · "Tell the operator when you board the bus if you're travelling with a support person."
- **Eligibility prose (quoted, fare-prices page):** "Support person" — "you only need to pay a single fare."
- **How to apply:** No application. Tell the operator on boarding.
- **Does the attendant ride free?** Effectively yes — one fare covers both. Not framed as "attendant rides free"; framed as "you only pay a single fare."
- **Separate, related provision:** "People with vision loss can ride MiWay for free" with a valid CNIB card — i.e. the CNIB holder themselves rides free, distinct from the support-person provision.
- **URLs:** https://www.mississauga.ca/miway-transit/travelling-with-us/accessible-services/ — LOADED-OK · https://www.mississauga.ca/miway-transit/fares/fare-prices/ — LOADED-OK
- **Contact:** miwayhelps@mississauga.ca (accessible-services page)
- **Currency evidence:** the accessible-services page links the **2025 MiWay Annual Accessibility Report** (PDF uploaded 2026-05: `/wp-content/uploads/sites/6/2026/05/07145952/2025-MiWay-Annual-Accessibility-Report-Final_accessible.pdf`).
- **Confidence:** high for the provision; **medium** for the negative claim that no card exists — see BROWSER-NEEDED in the hunt file.
- **New?** Yes. Not in the carried inventory.

## Brampton Transit — SETTLED: **free** support-person fare, **NO CARD** (sub-agent, verified in the User Fee By-law)
- **What it is:** The support person accompanying a fare-paying passenger with a disability rides **free** on all conventional Brampton Transit service (regular bus and Züm). Not TransHelp — that is Peel's specialized service and a separate carried row.
- **Exact name as published:** **"Support Person (with a fare paying passenger)"** — a named fare category in the City of Brampton User Fee By-law, Transit Division Fees & Charges schedule.
- **Eligibility prose (quoted, by-law fee schedule):** "Support Person (with a fare paying passenger)   Free   Free   As per Accessibility for Ontarians with Disabilities Act (AODA)"
- **Eligibility prose (quoted, customer-facing Accessible Service page):** "Passengers are responsible for the safe manoeuvring of their mobility device. **A support person accompanying a passenger with a disability travels for free.**" · "Passengers are required to board independently or have their Support Person assist them."
- **How to apply:** **No application, no card, no registration, no eligibility assessment** anywhere on brampton.ca. The by-law defers qualification to the AODA rather than defining a Brampton test.
  - **The deliberate contrast that makes this a finding rather than a gap:** the neighbouring free-fare categories DO name a document — "Person with Vision Loss (with CNIB Card)" and "Brampton Senior Resident (with Brampton Senior ID)". The Support Person line names none.
  - **Unsettled:** whether an operator may ask for proof in practice. The fares page says only "Riders may be asked to present identification at the Operators discretion."
- **Does the attendant ride free?** **Yes — $0**, in both the Current and the Proposed Q1 2026 columns. The only condition is "(with a fare paying passenger)" — the person with the disability pays their own fare.
- **Value:** the avoided adult fare, **$4.75 cash / $3.55 PRESTO** (effective February 9, 2026).
- **URLs:** https://www.brampton.ca/EN/residents/transit/Accessible-Service/Pages/accessible-service.aspx — LOADED-OK · https://www.brampton.ca/EN/residents/transit/Fares/Pages/TransitFares.aspx — LOADED-OK (**and note: the fares page does NOT mention support persons at all** — anyone checking only the fare table would wrongly conclude no such fare exists) · Q1-2026 Transit Division Fees & Charges: https://pub-brampton.escribemeetings.com/filestream.ashx?DocumentId=157331 and ...DocumentId=157339 — both LOADED-OK (PDF) · 2021 by-law amendment carrying the same line: ...DocumentId=22517 — LOADED-OK
- **Contact:** Brampton Transit Customer Service 905-874-2999 · 311 / 905-874-2000
- **Currency evidence:** the Q1 2026 fee schedule carries the fare increase effective **February 9, 2026**, matching the live fares page; the Support Person line reads Free in both columns. The same line appears in the 2021 by-law amendment, so the category has stood since at least 2021.
- **Confidence:** **high** — this is by-law-level evidence, not a web page.
- **New?** Yes.

### Also on Brampton Transit (same sweep)
- **Person with Vision Loss — free fare.** Quoted: "Person with Vision Loss — FREE - Must have CNIB Card." Unlimited free conventional travel; the CNIB card is the gate and CNIB is the issuer, not the City.
- **Special Purpose Tickets for special education students — FREE.** Quoted from the Q1 2026 fee schedule: "Dufferin-Peel Catholic District School Board and Peel District School Board / Special Purpose Tickets for special education students as per program guidelines   Free   Free." The same schedule prices Special Purpose Tickets at $27.00→$28.50 per strip of 10 for everyone else, so this is a genuine waiver, not a discount. **The referenced "program guidelines" are not published on brampton.ca** — route via the school board's special education department. Medium-high on existence, low on mechanics.
- **MagnusCards travel training** — a free app with seven Brampton Transit card decks ("Fares and PRESTO / Planning Your Trip / How to Ride the Bus / How to Transfer Buses / Riding the Bus with Your Accessibility Device / Riding Safely / Staying Up To Date"), "designed for those with autism or other cognitive special needs." Origin is the 2019 Customer Charter and the page carries no recent date — currency medium.

## The grid cell `support_person_transit_card` — CLOSED for Peel
| Operator | Support-person benefit? | Card / application? | Evidence |
|---|---|---|---|
| **MiWay** (Mississauga) | Yes — rider + support person travel on **one fare** | **No card.** Tell the operator on boarding | accessible-services + fare-prices pages; full 40-URL subsite sitemap enumeration |
| **Brampton Transit** | Yes — support person is **free** | **No card.** Named fare category, AODA-deferred | User Fee By-law Transit fee schedule, Q1 2026, plus the customer-facing page |
| **Caledon** | No conventional transit of its own | n/a | see `01_municipal_sub_caledon.md` |
**The answer for Peel is that the benefit exists on both conventional systems and there is nothing to apply for.** That is the actionable fact — and it is the opposite of the TTC, which does issue a Support Person Assistance Card. Neither Peel operator does.

## Caledon — no conventional transit of its own; delegated to sub-agent (see `01_municipal_sub_caledon.md`)

---

# MISSISSAUGA (swept by me directly)

### Recreation Support Program (City of Mississauga)
- **What it is:** One-to-one City staff support ("inclusion facilitator") so a child who needs support can attend a City of Mississauga camp.
- **Who runs it:** City of Mississauga, Recreation and Sports (municipal).
- **Catchment:** "only available for participants registered in City of Mississauga camps."
- **Disability hook (quoted):** support may be needed if the participant: "Receive one-to-one support at school, such as help from an Educational Assistant" · "Have a physical, visual, hearing, development or intellectual disability" · "Have attention or behaviour challenges" · "Need support to participate safely in a group setting" · "Need extra support at home for personal care, such as eating or using the bathroom"
- **Ages:** camp-aged children (camps page); not stated as a numeric range on the program page.
- **Cost / value:** "Although the Recreation Support Program is subsidized, the cost of registration is approximately $350 per week. This amount does not include the cost of camp."
- **Important limits (quoted):** facilitators "Don't offer the same level of support as educational assistants or behaviour therapists"; cannot administer medications, assist with mobility devices, or provide personal care; "Do not physically stop or restrain participants."
- **Alternative at NO cost (quoted, camp-information page):** a family's own support worker may attend — "their support worker can attend camp with them at no extra cost."
- **How to apply:** "Email recreation.support@mississauga.ca or call 905-615-3200 ext. 8147 to discuss support needs, options and the registration process. Register for the Recreation Support Program through activemississauga.ca"
- **URLs:** https://www.mississauga.ca/recreation-and-sports/camps/recreation-support-program/ — LOADED-OK · https://www.mississauga.ca/recreation-and-sports/camps/camp-information-and-forms/ — LOADED-OK
- **Contact:** recreation.support@mississauga.ca · 905-615-3200 ext. 8147 (both from the program page)
- **Currency evidence:** current published fee ($350/week) and a live registration route via activemississauga.ca.
- **Confidence:** high
- **Modality + provenance:** subsite sitemap `recreation-and-sports/wp-sitemap-posts-page-1.xml` → adapted-programs page → linked from camp-information-and-forms. **NOTE: this page is NOT in the sitemap** — found only by following the link off camp-information-and-forms.
- **New?** Yes. Peel carries ActiveAssist and Caledon's inclusion service but nothing for Mississauga inclusion/camp support.

### Adapted Programs (City of Mississauga)
- **What it is:** A named set of City recreation programs designed for people with disabilities, each with its own eligibility, ratio and support-person rule.
- **Who runs it:** City of Mississauga, Recreation and Sports (municipal).
- **Catchment:** City of Mississauga community centres.
- **Disability hook (quoted, index):** "designed for people of all abilities, including those with sensory, physical, developmental and intellectual needs"
- **The programs, with their OWN eligibility prose quoted (the title is not the filter):**
  - **Adult Multi-Sport Program** — "adults with a learning, intellectual or physical disability"; **18+**; "Caregiver support may be required"; no 1:1 ratio offered.
  - **Adapted Ice Skating** — "individuals with disabilities"; ratio 1:6; "Each participant must bring their own support person who is able to skate."
  - **Adapted Swim for Life** — "swimmers with disabilities"; ratio 1:3; participant "must bring their own support person who is willing and able to go into the water."
  - **Adapted Fine Arts Studio Fundamentals** — "learning, intellectual or physical disability"; **ages 13–18**; no 1:1 ratio; "may need to bring their own support persons."
  - **Children in Motion** — "learning, intellectual or physical disability"; **ages 6–13**; no 1:1 ratio.
  - **Snoezelen Pool Program** — "disabilities, ASD, dementia, or acquired brain injuries — **no diagnosis required**"; must be "accompanied in the water by a caregiver who is at least 14 years of age."
  - **Sensory Friendly Swims** — "Autism Spectrum Disorder, Sensory Processing Disorder, or medical needs — **no diagnosis required**"; caregiver accompaniment "encouraged … where appropriate."
- **Cost:** published per-session on activemississauga.ca (not on the City page). ActiveAssist credit is usable against these.
- **How to apply:** register at activemississauga.ca (the page gives a pre-filtered search URL per program); support questions to recreation.support@mississauga.ca / 905-615-3200 ext. 8147.
- **URLs:** https://www.mississauga.ca/recreation-and-sports/home/adapted-programs/ — LOADED-OK · per-program deep links into `anc.ca.apm.activecommunities.com/activemississauga/...` — NOT LOADED (JS-only registration system; see BROWSER-NEEDED)
- **Contact:** recreation.support@mississauga.ca · 905-615-3200 ext. 8147
- **Currency evidence:** live registration deep-links into the current ActiveNet catalogue; linked from the City's own accessibility index.
- **Confidence:** high
- **Modality + provenance:** recreation subsite sitemap; also linked from `/our-organization/accessibility-at-the-city/`.
- **New?** Yes — fills `adapted_inclusive_recreation` for Mississauga.

### Therapeutic Recreation programs (City of Mississauga)
- **What it is:** A separate stream of ~24 land and water classes for people living with chronic disease, injury or surgical recovery, plus 5 referral-based programs.
- **Who runs it:** City of Mississauga, Recreation and Sports (municipal).
- **Catchment:** City of Mississauga community centres.
- **Disability hook (quoted):** "Anyone who requires gentle fitness, is living with chronic disease, or recovering from an injury or surgery." Page names arthritis, diabetes, heart conditions and fibromyalgia. **NOTE the title-vs-eligibility trap in reverse: this is chronic-illness/rehab framed, NOT disability framed** — it is in scope on the chronic-condition hook, and it overlaps the adapted stream (Snoezelen and Sensory Friendly Swims appear on BOTH pages).
- **Named classes (land):** Keep Moving · Chairercise · Zumba Therapeutic · Therapeutic Body Movement · Drumming Fit Therapeutic · Osteoporosis · Stronger and Steadier · Moving On · Balance and Functional Movement · Yoga Therapeutic · Tai Chi · Stretch and Tone Therapeutic
- **Named classes (water):** Oh My Aching Body · Aqua Cycle Therapeutic · Better Backs H2O · Shoulder, Posture and Core · Instructed Therapeutic Time · Warm Water Fibromyalgia · Stronger and Steadier H2O · Snoezelen · Sensory friendly swims · Hip and Knee · Ai Chi · Yoga Therapeutic H2O
- **Referral programs:** Sweet Success · Moving On · Strong & Steady · **Next Step to Active Living** · **Sauga Stroke Breakers**
- **Ages:** not published as a range on the index page.
- **Cost:** per activemississauga.ca; a "Wellness Membership" is recommended.
- **How to apply:** registered programs + a drop-in schedule via activemississauga.ca.
- **URLs:** https://www.mississauga.ca/recreation-and-sports/sports-and-activities/therapeutic/ — LOADED-OK · .../therapeutic/next-step-to-active-living/ — in sitemap, NOT individually loaded · .../therapeutic/sauga-stroke-breakers/ — in sitemap, NOT individually loaded · .../therapeutic/attending-therapeutic-programs/ — NOT loaded
- **Contact:** https://www.mississauga.ca/recreation-and-sports/contact-recreation-and-sports/
- **Currency evidence:** live drop-in schedule + registration catalogue.
- **Confidence:** high for existence; **medium** on the referral programs (Next Step to Active Living, Sauga Stroke Breakers) — I did not load their pages; a verifier should.
- **Modality + provenance:** recreation subsite sitemap.
- **New?** Yes.

### Outdoor Maintenance Subsidy for Residents with Low Income (City of Mississauga)
- **What it is:** A City rebate of paid yard work, tree/garden maintenance and **snow removal** for a homeowner or tenant who is 65+ **or has a disability** and is on ODSP or GIS.
- **Who runs it:** City of Mississauga, Taxes (municipal). **Note the silo trap:** the same program lives under BOTH `/community-support-programs/` and `/property-taxes/rebates-reduction-assistance/subsidy-for-outdoor-maintenance/`.
- **Catchment:** the property "must be your primary residence" in Mississauga.
- **Disability hook (quoted):** "Are at least 65 years old, **or have a disability**" AND "Qualify as having low income" AND "Receive benefits under … the Guaranteed Income Supplement (GIS) program **or Ontario Disability Support Program (ODSP)** during the year you're claiming the subsidy."
  - **This is a title-vs-eligibility trap in our favour:** the page is titled "for Residents with Low Income" and the path says low-income, but the eligibility carries an explicit ODSP/disability route. It is NOT a 65+-only program.
- **Ages:** no upper or lower age bar for the disability route (the 65+ figure is the alternative route).
- **Cost / value:** **amount not published on the page** — a rebate of documented paid expenses. Needs the application form to state the cap. → NEEDS-VERIFICATION.
- **Exclusions (quoted):** disqualified if someone over 16 at the property is capable of performing the maintenance; disqualified in apartments/condos where management handles outdoor maintenance. Must have "proof of payment or a receipt for maintenance services." Applicant must "own or rent the property, or you're married to the property owner."
- **How to apply:** application form + supporting documents by email tax@mississauga.ca, mail to Mississauga Taxes, 300 City Centre Drive, Floor 11, Mississauga ON L5B 3C1, or Civic Centre drop boxes.
- **Deadline (quoted):** "March 31 of the following year for services you paid for between January and December."
- **URLs:** https://www.mississauga.ca/services-and-programs/community-support-programs/outdoor-maintenance-subsidy-for-residents-with-low-income/ — LOADED-OK · https://www.mississauga.ca/services-and-programs/property-taxes/rebates-reduction-assistance/subsidy-for-outdoor-maintenance/ — in sitemap, NOT loaded (older duplicate path)
- **Contact:** 311 (905-615-4311 from outside the city) · tax@mississauga.ca
- **Currency evidence:** live application route + a stated annual deadline cycle.
- **Confidence:** high on existence and eligibility; medium on value (not published).
- **Modality + provenance:** root `wp-sitemap-posts-page-1.xml` keyword scan — this page is NOT surfaced from the City's accessibility index.
- **New?** Yes — fills `snow_or_yard_assistance` for Mississauga.

### Tax Rebate for Residents with Low Income (City of Mississauga)
- **What it is:** An annual property-tax rebate for a homeowner who is 65+ **or has a disability** and receives GIS or ODSP.
- **Who runs it:** **City of Mississauga administers it** ("City of Mississauga administers the program"), under the Region of Peel's enabling policy. **This is the local administration route for the row we already carry as "Peel Property Tax Rebate for Persons with Disabilities."**
- **Catchment:** Mississauga homeowners.
- **Disability hook (quoted):** "Are at least 65 years old, **or have a disability**" AND "Qualify as having low income" AND "Own and live in your own home for at least one year" AND "Receive benefits under income-tested federal programs" such as GIS **or ODSP**. For non-spousal co-owners: "both and/or all of you must be receiving GIS or ODSP benefits to qualify."
- **Ages:** no age bar on the disability route.
- **Cost / value:** **amount not published on the page.** → NEEDS-VERIFICATION.
- **How to apply:** tax rebate application form + documents to tax@mississauga.ca / Mississauga Taxes, 300 City Centre Drive, Floor 11 / Civic Centre drop boxes. GIS recipients must attach the previous year's T4A(OAS).
- **Deadline (quoted):** "You must submit an application every year. The deadline to apply is December 31 of each year."
- **URLs:** https://www.mississauga.ca/services-and-programs/property-taxes/apply-for-a-tax-rebate/tax-rebate-for-residents-with-low-income/ — LOADED-OK · older duplicate path https://www.mississauga.ca/services-and-programs/property-taxes/rebates-reduction-assistance/tax-assistance-for-residents/ — in sitemap, NOT loaded
- **Contact:** 311 (905-615-4311 from outside) · tax@mississauga.ca
- **Currency evidence:** live form + a stated annual Dec 31 deadline.
- **Confidence:** high
- **New?** Partly — the Peel-level row is carried, but **the Mississauga delivery route, deadline and contact are not.** Filed as a DEPTH/correction item too.

### City-Issued Accessible Parking Permit (City of Mississauga)
- **What it is:** A City permit letting a resident who already holds a **provincial** accessible parking permit park on the street in front of their own home when the driveway cannot be used.
- **Who runs it:** City of Mississauga, Parking Enforcement (municipal).
- **Catchment:** Mississauga residential streets.
- **Disability hook (quoted):** "If you have a provincial accessible parking permit and you're unable to access your home due to driveway restrictions, you can apply for a City-issued accessible parking permit."
- **Ages:** none published.
- **Cost:** not published on the page → NEEDS-VERIFICATION.
- **How to apply:** complete the application form and mail it with a photocopy of the provincial permit to Parking Enforcement, 950 Burnhamthorpe Road West, Mississauga ON L5C 3B4, or email enforcement.parking@mississauga.ca. "Once we have received your application we'll need to inspect your property before issuing the permit."
- **Duration (quoted):** "Your permit lasts for one year. To request an extension please call 311."
- **URLs:** https://www.mississauga.ca/services-and-programs/transportation-and-streets/parking/apply-for-a-city-issued-accessible-parking-permit/ — LOADED-OK
- **Contact:** enforcement.parking@mississauga.ca · 311 / 905-615-4311
- **Currency evidence:** the page carries a dated operational note — "Parking Enforcement relocated effective April 6" to the Burnhamthorpe address.
- **Confidence:** high
- **New?** Yes — fills `accessible_parking_municipal` for Mississauga. This is a **distinct** benefit from the provincial APP, not a duplicate of it.

### Mississauga Library — Accessible Services (bundle)
- **What it is:** The library's disability service set: home delivery, accessible-format collections, assistive tech, sensory kits, TTY and interpretation.
- **Who runs it:** Mississauga Library (municipal).
- **Catchment:** Mississauga library card holders; homebound delivery to "homes or care facilities."
- **Components, with eligibility prose quoted:**
  - **Homebound Service** — "If you are unable to visit the library due to health, have accessibility concerns or considerations, you can use our homebound services to receive a **free** monthly delivery." Materials: hardcover/paperback, large print, magazines, CDs, DVDs, audiobooks, DAISY talking books. (The index page says "every four weeks"; the service page says "monthly" — same thing.)
  - **CELA (Centre for Equitable Library Access)** — "designed for people who have difficulty reading print due to a **visual, physical or learning disability**."
  - **DAISY players** — "Victor Reader Stratus DAISY players are available to borrow from the Hazel McCallion Central Library from the Children, Youth & Popular Collections department."
  - **Assistive technology** — "All library locations have accessibility enhanced computers which include a large print keyboard and a Magnifier software that enlarges, enhances, and reads aloud everything on your computer screen."
  - **Sensory kits** — "Individuals on the autism spectrum, as well as people with anxiety, can find certain environments stressful… noise cancelling headphones, sunglasses to reduce light sensitivity, and tactile items to self-soothe." "Available at all locations (exception: South Common Library)."
  - **TTY** — "Call 905-896-5151 using your TTY device to contact the library."
  - **Sign language interpretation** — "You can have an interpreter booked for library programs and meetings."
- **Ages:** none published; all ages.
- **Cost:** free.
- **How to apply:** homebound — email, phone or in person; the library "will verify eligibility, discuss your reading preferences, and arrange delivery logistics."
- **URLs:** https://www.mississauga.ca/library/using-the-library/accessibility/ — LOADED-OK · .../accessibility/homebound-service/ — LOADED-OK · .../accessibility/centre-for-equitable-library-access-cela/ — NOT loaded
- **Contact:** Homebound.Library@mississauga.ca · 905-615-3500 · TTY 905-896-5151
- **Currency evidence:** live per-location sensory-kit exception (South Common) — a maintained operational detail, not boilerplate.
- **Confidence:** high
- **New?** Yes — no library row exists for any Peel municipality.

### Jerry Love Children's Fund (City of Mississauga) — BORDERLINE
- **What it is:** A City-administered charitable fund covering recreation and leadership program costs for children from low-income families, by caseworker referral.
- **Who runs it:** City of Mississauga Recreation and Sports, funded by "individuals, local businesses, community groups, and other organizations."
- **Catchment:** Mississauga.
- **Disability hook (quoted):** **NONE stated.** Eligibility is "A social worker from your child's school or a community agency needs to assess if your child qualifies." Purely income + professional referral.
- **Ages:** not specified.
- **Cost / value:** "The maximum amount of funding available per child is $160 per year."
- **How to apply:** caseworker completes a referral form, family completes a Registration Application form, caseworker submits both to the Recreation and Sport Customer Service Centre.
- **URLs:** https://www.mississauga.ca/recreation-and-sports/sports-and-activities/assistance-programs/jerry-love-childrens-fund/ — LOADED-OK
- **Currency evidence:** "Since its start in 1985, the Jerry Love Children's Fund has helped more than 15,000 children."
- **Confidence:** high on facts; **the scope call is the question.**
- **Disposition rationale:** by the disability-relevance rule this is a generic low-income program with no disability hook → likely OUT. **But** the route matters: a school social worker referring a child who has an IEP/EA is the exact caregiver path, it is a real named City fund, and it **stacks on top of ActiveAssist** rather than duplicating it. Flagged for the verifier to call, not decided here.
- **New?** Yes.

### OUT OF SCOPE — tripped over, recorded in one line each
- **Child Care Fee Subsidy** (rec assistance index, "for children 6 to 12 years of age") — this is the Region of Peel subsidy surfaced on a City page; regional, and no disability hook stated on the City page. Belongs to the CMSM finder.
- **Support for the Unhoused** (rec assistance index) — homelessness routing, no disability hook.
- **Membership Loyalty Benefit and Older Adult Discount / Mississauga Seniors Centre Membership / Stay Home Stay Active for Older Adults** — 65+-framed, no disability route published.
- **Compassionate Flood Relief Grant, Flood Resilience Rebate, Basement Flooding Prevention Rebate** — no disability hook.
- **Diversity and Inclusion Advisory Committee, One Mississauga, workforce EDI** — corporate policy, not a family-facing program.

---

# FRANCOPHONE AXIS (municipal layer) — delegated to sub-agent, see `01_municipal_sub_caledon.md`
Confirmed from the Mississauga root sitemap that the City publishes at least one French service page:
`https://www.mississauga.ca/services-and-programs/tickets-fines-and-penalties/dispute-a-provincial-offence-ticket/assister-a-des-procedures-judiciaires-a-distance/` — French, in the root sitemap, not loaded by me.

---

# MISSISSAUGA — SECOND PASS (highest-value finds)

### Next Step to Active Living (NSTAL) — Adult Day Program, City of Mississauga  ★ BEST FIND
- **What it is:** A **municipally-run adult day program for people with an acquired physical disability**, partially funded by Ontario Health. Therapeutic recreation aimed at building the skills to participate independently in community recreation.
- **Who runs it:** **City of Mississauga, Recreation and Sports** (municipal) — an unusual tier for an adult day program, which is normally a health-agency or charity service.
- **Catchment (source's words):** "Must be a Mississauga **or Halton region** resident." **This is a cross-boundary body: it serves Halton as well as Peel, so it is also a Halton candidate.**
- **Disability hook (quoted):** "An adult day program for persons with an acquired physical disability." · "Age 21 or older with a primary diagnosis of an acquired physical disability including but not limited to Parkinson's Disease, Multiple Sclerosis, and stroke" · "Ability to participate independently" and "manage personal care."
  - **Exclusion, quoted:** "Not suitable for those with Alzheimer's or other dementias."
  - **This is the title-vs-eligibility trap exactly:** the name "Next Step to Active Living" and its home under `/therapeutic/` give no hint that it is a diagnosis-gated adult day program.
- **Ages:** 21+. (Upper bound not stated — in scope to 65 per our population rule; the program itself does not cap at 65.)
- **Cost / value:** "Registration is required with fees calculated on a per activity basis" with "Scheduled payments available." Independent sources add: "partially funded through Ontario Health, there is a daily rate to attend, and transportation costs are an additional fee." **The daily rate is not published** → NEEDS-VERIFICATION (phone).
- **Schedule:** Year-round, four sessions (winter/spring/summer/fall), "Sessions vary in length from 8 to 12 weeks." Tuesday–Friday, 9:00 a.m.–3:30 p.m.
- **How to apply:** "Completion of the Referral for participation which can be completed by a physician or allied health professional", then submit the Adult Day Program application through **www.centralregistry.ca**, then book a tour with the Program Coordinator. Central Registry: 905-281-4443. A Caredove booking route also exists.
- **URLs:** https://www.mississauga.ca/recreation-and-sports/sports-and-activities/therapeutic/next-step-to-active-living/ — LOADED-OK · https://www.centralregistry.ca/huron-park-recreation-centre — not loaded · https://www.caredove.com/cityofmississauga/service/detail/sid/8 — not loaded
- **Contact:** Dawn Pech, Program Coordinator — dawn.pech@mississauga.ca · 905-615-4820 ext. 2294 (weekdays 8:30–4:30). Location: **Huron Park Recreation Centre, 830 Paisley Blvd. W., Mississauga**.
- **Currency evidence:** live per-session calendar; a named staff coordinator with a direct extension; a live Caredove booking endpoint; and **independent listings** at 211 Central record 69806694, halton.cioc.ca record **PEL0572**, mississaugahaltonhealthline service id 163444, and Central Registry's Adult Day Programs index. (Satisfies the "verifiable on a source that is not itself" test.)
- **Confidence:** high
- **Modality + provenance:** recreation subsite sitemap → `/therapeutic/` index → child page; corroborated by a targeted web search.
- **New?** Yes. We carry NO adult day program for Peel at all.

### Sauga Stroke Breakers (City of Mississauga)
- **What it is:** A City therapeutic-recreation program for stroke survivors, land or water streams, working on mobility and independence.
- **Who runs it:** City of Mississauga, Recreation and Sports (municipal). "run by City of Mississauga Recreation and Sports" — no partner org named.
- **Catchment:** Mississauga Valley Community Centre; residency not stated as a bar.
- **Disability hook (quoted):** "18 years of age or older" · "Medically stable" · "**Stroke survivor**" · "Independent or requires minimal assistance in personal care and decision-making."
- **Ages:** 18+.
- **Cost:** not published → NEEDS-VERIFICATION.
- **How to apply:** "Meet and greet with intake interview scheduled first", plus Participant Consent and **Physician/Medical Professional Referral** forms; then register at activemississauga.ca or in person. Participants "Provide own lunch and arrange own transportation."
- **URLs:** https://www.mississauga.ca/recreation-and-sports/sports-and-activities/therapeutic/sauga-stroke-breakers/ — LOADED-OK
- **Contact:** terri.dale@mississauga.ca · 905-615-4670 ext. 8282. Mississauga Valley Community Centre, 1275 Mississauga Valley Blvd., Mississauga ON L5A 3R8.
- **Currency evidence:** named staff contact with a direct extension; live intake process.
- **Confidence:** high
- **New?** Yes.

### Support-person free admission to City recreation programs (City of Mississauga)  ★ THE RECREATION-SIDE ANSWER
- **What it is:** A City policy that a support person attends recreation programs **free** when the participant needs assistance to take part safely. This is the recreation analogue of the transit support-person question and it is a **distinct, separately-published policy**.
- **Who runs it:** City of Mississauga, Recreation and Sports (municipal).
- **Catchment:** City of Mississauga recreation programs and facilities.
- **Disability hook (quoted):** "**A support person can attend recreation programs for free if an individual requires assistance to safely participate.**"
- **Conditions (quoted/paraphrased from the same page):** support persons must be **at least 14 for pool access and 18 for fitness centres**; must remain "within arm's reach"; and "cannot perform their own exercises."
- **Ages:** the participant — any; the support person — 14+ (pool) / 18+ (fitness).
- **Cost:** free for the support person.
- **How to apply:** no application published; the policy is applied at admission.
- **URLs:** https://www.mississauga.ca/recreation-and-sports/sports-and-activities/therapeutic/attending-therapeutic-programs/ — LOADED-OK. **Provenance note:** this policy is buried on the "Attending therapeutic programs" page — it is NOT on the accessibility index, NOT on the adapted-programs page, and NOT on any page titled for support persons. A finder driving the disability tag or the accessibility index alone would miss it entirely.
- **Contact:** local community centre — https://www.mississauga.ca/recreation-and-sports/locations/?location-type=community-centres
- **Currency evidence:** live page carrying current membership names (Wellness, Fit, All-in) and a current insurance-claim note.
- **Confidence:** high on the quoted policy; **medium** on whether it applies City-wide or only to therapeutic programs — the sentence is unqualified but sits on a therapeutic-programs page. → NEEDS-VERIFICATION.
- **New?** Yes.

### Accessible formats and communication supports request line (City of Mississauga)
- **What it is:** The City's single route to request a document in an alternate format or raise an accessibility barrier.
- **Who runs it:** City of Mississauga (municipal), under AODA Customer Service Standards.
- **Disability hook (quoted):** "Contact us if you have trouble, questions or feedback about the accessibility of the goods, services and facilities at the City." · "If you're requesting an alternate document format, include the name of the document and what format best works for you."
- **Cost:** free (statutory).
- **URLs:** https://www.mississauga.ca/home/accessibility/ — LOADED-OK · https://www.mississauga.ca/our-organization/accessibility-at-the-city/ — LOADED-OK
- **Contact:** **accessibility.info@mississauga.ca** · 311 (905-615-4311 from outside the city) · **TTY 905-615-3411**
- **Currency evidence:** page footer "© City of Mississauga 2019 - 2026"; and the 2023–2028 Multi-Year Accessibility Plan commits to "Research and develop a streamlined process for City employees to access American Sign Language (ASL), Communication Access Real-Time Translation (CART) and other accessibility services and supports."
- **Confidence:** high on the contact route; **note the gap** — no timeline is published, and ASL/CART is a plan commitment, not a published service.
- **New?** Yes (low value on its own, but it is the accommodation route for every other City program).

### City of Mississauga Accessibility Advisory Committee
- **What it is:** The statutory resident volunteer committee advising the City on accessibility.
- **Quoted:** "Our resident volunteer committee provides advice on City initiatives and promotes awareness about accessibility and inclusion."
- **URLs:** https://www.mississauga.ca/council/committees/accessibility-advisory-committee/ — in root sitemap, NOT individually loaded
- **Published plans (all LOADED as links from the plans page):** Multi-Year Accessibility Plan **2023–2028** (`/wp-content/uploads/2023/05/Multi-Year-Accessibility-Plan-2023-2028.pdf` — downloaded, 11 pp, 17,697 chars extracted) · Annual Accessibility Status Updates 2019–**2024** (2024 at `/wp-content/uploads/2026/01/06152121/Appendix-2-2024-Accessibility-Annual-Status-Update.pdf`) · Provincial Accessibility Compliance Reports 2019/2021/2023.
- **Currency evidence:** the 2024 status update was uploaded in **January 2026** — the reporting cycle is current.
- **What the plan actually contains:** strategic commitments, not a program enumeration. It DOES independently corroborate two of my finds — "Providing inclusive and adapted recreation programs" and "**Continue to expand therapeutic programs across City community centres**."
- **Confidence:** high
- **New?** Yes (as a governance/plan reference, low family-facing value).
- **⚠ The 2024 Annual Accessibility Status Update PDF is a SCANNED IMAGE** — 10.2 MB, 21 pages, and `pypdf` extracted only 770 characters of junk. It needs OCR or a browser read. Listed in BROWSER-NEEDED.

---

# MISSISSAUGA — LIVE CATALOGUE EVIDENCE (ActiveNet REST API, read directly)

The registration catalogue `anc.ca.apm.activecommunities.com/activemississauga` is a JavaScript app that WebFetch cannot read, **but its REST API answers unauthenticated `curl` POSTs**. I queried it for `Adapted`, `Snoezelen`, `Sensory`, `Children in Motion`, `Multi-Sport` and `Therapeutic` and de-duplicated **71 live session records**. This is dated, first-party currency evidence for the Adapted and Therapeutic records — not a page that merely exists.

**Endpoint that works:** `POST https://anc.ca.apm.activecommunities.com/activemississauga/rest/activities/list?locale=en-US` with header `page_info: {"order_by":"","page_number":N,"total_records_per_page":20}` and body `{"activity_search_pattern":{"activity_select_param":2,"activity_keyword":"<kw>"},"activity_transfer_pattern":{}}`.

**What the live catalogue shows (Fall 2026 season, seasons labelled "2026 Fall" / "2026 Summer"):**
- **Swim For Life 1-3 Adapted** — "At least 4y 9m but less than 18", running at **11 community centres** (Carmen Corbasson, Huron Park, Malton, Mississauga Valley, Clarkson, Churchill Meadows, Burnhamthorpe, Frank McKechnie, River Grove), Sept 26 – Dec 15 2026, capacity 5 per session.
- **Swim For Life 4-8 Adapted** — same age band, Carmen Corbasson.
- **Swim for Life Preschool A-B Adapted** — "At least 3 but less than 6", Burnhamthorpe and Malton, Sept 28 – Dec 15 2026, capacity 4. **The City page did not mention a preschool adapted stream at all.**
- **Ice Skating Adapted (6-12)** and **Ice Skating Adapted (13 +)** — Erin Mills Twin Arena, Sept 26 – Dec 12 2026. Description confirms the support-person rule: "This program is designed for individuals with disabilities that require accommodations… Each participant is required to provide their own support person to be on the ice with them. The support person must wear skates and be a strong en[ough skater]…"
- **Fine Art Studio Fundamentals Adapted (13-17)** — Living Arts Centre, Mon 5:00–6:30 PM, **Sept 28 – Nov 23 2026**, 8 spots open. Note: the catalogue says **13–17**, the City page says 13–18. Description: "…perhaps you enjoy the sensory aspect of drawing, painting, sculpting and mixed media… Caregiver participation may be required to assist within the program."
- **Snoezelen Pool Program** and **Drop In Snoezelen Pool Program** — Malton Community Centre, ages "1 and up", Sun, Sept 13 – Dec 20 2026.
- **Sensory Friendly Swim** — ages "Any", at Churchill Meadows, Frank McKechnie and Mississauga Valley, Sept 14 – Dec 31 2026, capacities 25–74.
- **Therapeutic Time** (and Drop In) — ages "6 and up" or "Any", at Carmen Corbasson, Mississauga Valley, Huron Park and Malton.
- **Aqua Cycle-Therapeutic** (and Drop In) — ages "15 and up", at Clarkson, Meadowvale and Mississauga Valley, Sept 28 – Dec 18 2026.
- **Drop In Stretch & Tone Therapeutic** — "14 and up", Malton, to Dec 31 2026.
- **Drop In Yoga Therapeutic H2O** — "15 and up", Burnhamthorpe, Sept 24 – Dec 17 2026.
- **Fun Swim For Women and Girls – Therapeutic Pool** — "6 and up", Carmen Corbasson, Sept 6 2026 – Jan 3 2027, capacity 100. **Not named on any City page I loaded** — a women-and-girls-only session in the therapeutic pool.
- **Next Step to Active Living – Zumba® Therapeutic (CR)** and **(I)** — ages **21 and up**, Wed 2:30–3:30 PM. Two parallel streams; the `(CR)` / `(I)` suffixes are unexplained in the catalogue and are worth one question — they read as a care-receiver-with-support stream versus an independent stream.

**What the API does NOT give:** prices. The list response returns fees only as a "View fee details" link, and the detail endpoint (`rest/activity/detail/<id>`) carries season and payment-term fields ("Fall 50% now+50% Oct 5") but no dollar figure. **No Adapted or Therapeutic price appears anywhere in my output.** Fees remain BROWSER-NEEDED.

**Two small corrections this produced:**
- Fine Art Studio Fundamentals Adapted is **13–17** in the live catalogue, not 13–18 as the City page states.
- Adapted swimming has a **preschool (3–6) stream** the City's adapted-programs page omits, and runs at far more sites than the page implies.
