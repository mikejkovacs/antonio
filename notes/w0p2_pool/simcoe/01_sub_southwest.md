# SUB-AGENT SOUTH/WEST — County of Simcoe retro-completeness sweep
**Status: COMPLETE.** 8 towns swept: Bradford West Gwillimbury · Innisfil · New Tecumseth · Adjala-Tosorontio · Essa · Clearview · Collingwood · Wasaga Beach.
Barrie / Orillia / Springwater NOT swept (other agents). No sub-agents spawned.

## METHOD NOTE (read this before trusting any absence below)
For these server-rendered municipal CMSs (Drupal `simple_sitemap`, eSolutions/Upanup, Govstack, WordPress), the HTML delivered by curl **contains the bodies of collapsed accordions**. Verified empirically on Innisfil's accessibility page, where every "Open all" accordion body (Accessible customer service, Accessibility standards, Supporting the 2SLGBTQ+ community, Community resources) was present in the fetched HTML; and again on Innisfil's Transit page, where the support-person provision sits inside a collapsed "Accessibility and fare support" accordion and was captured. I strip tags to produce a full-text equivalent of `document.body.textContent`, so collapsed-accordion content is NOT lost. **Where a page proved genuinely JS-gated I said so and escalated to a real browser** — this happened for exactly two Adjala-Tosorontio pages, and I drove Chrome MCP `document.body.textContent` on both.

---
# SECTION 1 — CANDIDATES

## A. BRADFORD WEST GWILLIMBURY (richest town in this sweep)

### BWG Leisure Centre — Inclusion and Support Services (1:1 camp and program support)
- **What it is:** The Town employs Inclusion Support Facilitators to give one-to-one support so a child with a disability can take part in municipal camps and recreation programs, coordinated by a named Inclusion Coordinator.
- **Who runs it:** Town of Bradford West Gwillimbury, Department of Community Services (municipal, lower-tier)
- **Catchment:** Town of Bradford West Gwillimbury programs and camps at the BWG Leisure Centre
- **Disability hook (VERBATIM):** "The Town of Bradford West Gwillimbury promotes and encourages participants with **any exceptionalities and/or disabilities** to participate in a wide variety of activities offered by the Community Services Department. The objective is to facilitate meaningful participation for all. **Do You or Your Child Need Support to Participate** — Extra support is required in the classroom. **A physical, medical, developmental, and/or learning disability exists** that could affect the safety of the participant or that of other participants. Extra support is needed at home for basic care such as dressing and toileting. The participant is currently associated with a support agency or program. The participant has a safety plan with their education institution."
- **The catch — QUOTE IT, this is a real gate:** "To be program ready, participants must: Be able to take direction and instruction from a staff member (with or without additional support). Interact and participate within the program environment based on the participants abilities and needs; However, it is asked that participants **show the ability to participate in 50% of the programs**. … If school-Aged: Attend school successfully (with or without additional support)." And: "Should behaviour occur that presents potential harm to self, others, or property, **the participant may be denied access to the program.**"
- **Ages:** children/youth (school-aged framing); camps
- **Cost / value:** "The Town of Bradford West Gwillimbury employs staff for the Winter Break, March Break, and Summer to work specifically as one-to-one inclusion support for children who have special needs, exceptionalities, and/or disabilities. The inclusion one-to-one support is a **limited resource and is available on a first come, first served basis**" — and on the sibling page, "**available for a maximum of one week per child**"
- **Limit stated:** "Town of Bradford West Gwillimbury staff **do not provide any ongoing medical interventions or support therapies** (i.e. injections, g-tube feeding, administering medication etc.)."
- **How to apply:** contact the Inclusion Coordinator
- **URLs:** parent https://www.townofbwg.com/recreation-culture/bwg-leisure-centre/accessibility-inclusion-and-adapted-programs/ — LOADED-OK 200; child https://www.townofbwg.com/recreation-culture/bwg-leisure-centre/recreation-programs-and-camps/inclusion-and-support-services/ — LOADED-OK 200
- **Contact:** **Natalie Coutts, Inclusion Coordinator, 905-775-7529 ext. 8307** — named on the Inclusion and Support Services page
- **Currency evidence:** the site's by-law page references "Administrative Penalty By-law **2026-047**", so the site build is current; the inclusion page describes the active Winter Break / March Break / Summer cycle with a named serving coordinator
- **Confidence:** HIGH
- **Modality + provenance:** townofbwg.com has NO sitemap.xml and NO WordPress REST (both 404). Recovered via the **HTML site index at `/sitemap`** (200) → 365 paths extracted → path grep. This is the route that unlocked BWG.
- **New?** YES

### BWG Leisure Centre — Support Person Pass (free admission for a support person)
- **What it is:** A support person accompanying someone with a disability is admitted free to BWG Leisure Centre drop-in programs, with a reusable free pass for regulars.
- **Who runs it:** Town of Bradford West Gwillimbury, Community Services (municipal)
- **Catchment:** BWG Leisure Centre drop-in programs
- **Disability hook (VERBATIM):** "**Support Person Pass** — Individuals in need of support to participate in a drop in program may attend with a support person to assist him/her. **If the support person's sole purpose for attending is to support and integrate an individual with special needs, access for the support person is free.** For regular customers attending with a support person, a **support person pass can be obtained free of charge**. Present the card upon arrival and the support person will enter at no charge. Forms are available at the customer service desk."
- **Ages:** not restricted
- **Cost / value:** free admission for the support person (avoids a second drop-in admission)
- **How to apply:** forms at the BWG Leisure Centre customer service desk
- **URLs:** https://www.townofbwg.com/recreation-culture/bwg-leisure-centre/accessibility-inclusion-and-adapted-programs/ — LOADED-OK 200
- **Contact:** BWG Leisure Centre, 905-775-7529 ext 8100
- **Currency evidence:** live on the current (2026-build) Town site
- **Confidence:** HIGH
- **Modality + provenance:** `/sitemap` HTML index → adapted-programs page
- **New?** YES. Settles the **support-person free-admission** cell for BWG.

### BWG — Adapted / Special Needs Swimming Lessons (Bradford Lions Aquatic Centre)
- **What it is:** Specialized one-to-one-goal swim instruction for people with identified special needs, plus a fully adapted aquatic plant.
- **Who runs it:** Town of Bradford West Gwillimbury, Aquatics (municipal)
- **Catchment:** Bradford Lions Aquatic Centre, BWG Leisure Centre
- **Disability hook (VERBATIM):** "**Swimming Adapted Programs** — Specialized instructional programs are available in Aquatics that promote the dignity, independence and potential of **persons with disabilities**. The **special needs swim lessons** strive to meet the swimming goals of individuals with identified special needs. All participants are required to complete a **Participants with Special Needs form** prior to his/her first lesson."
- **Supporting adapted infrastructure (VERBATIM):** "The leisure pool is heated to approximately 86°F and the relaxation pool to approximately 90°F, which can **accommodate those with muscular, circulatory or neurological impairment** who require warmer temperatures. The aquatic centre also includes **ramp entry** into the leisure pool and **chair lift entry** to both the lap pool and the relaxation pool. A **water wheelchair** is available for clients to use between the change room and the pool itself. The family change room also includes a **Hoyer lift and an adult change table** to assist persons requiring transfer." Fitness Centre: "Certain pieces of equipment are modifiable to be appropriately aligned for clients who use a wheelchair **or who have a support worker providing assistance**."
- **Ages:** not restricted
- **Cost / value:** lesson fees apply (Fee Assistance may apply — see next entry)
- **How to apply:** email the Aquatic Programmer; complete the Participants with Special Needs form
- **URLs:** https://www.townofbwg.com/recreation-culture/bwg-leisure-centre/accessibility-inclusion-and-adapted-programs/ — LOADED-OK 200
- **Contact:** BWG Leisure Centre 905-775-7529 ext 8100
- **Currency evidence:** current site build
- **Confidence:** HIGH
- **New?** YES. Settles **adapted_inclusive_recreation** for BWG with the strongest adapted-aquatics evidence in the sweep.

### BWG Leisure Centre — Fee Assistance Program
- **What it is:** Fee assistance toward BWG Leisure Centre memberships and programming for low-income residents.
- **Who runs it:** Town of Bradford West Gwillimbury (municipal)
- **Catchment:** "Bradford West Gwillimbury residents"
- **Disability hook:** **NO-ELIGIBILITY-PROSE.** Verbatim: "Bradford West Gwillimbury residents **experiencing financial difficulty due to low income** may request fee assistance for membership to the BWG Leisure Centre. An application for assistance must be submitted. **Criteria for eligibility is determined by annual income based on Statistics Canada Low Income Cut Off (LICO).**" Pure income test, no disability stream, no ODSP auto-qualification.
- **Judgement:** Per the disability-relevance inclusion rule this is a **generic low-income program with no disability hook** and is therefore OUT of scope as a row — BUT note it sits on the same page as, and is presented as a component of, the Town's "Accessibility, Inclusion and Adapted Programs" service bundle ("This will be achieved through the provision of: Accessible Equipment/Facilities · Inclusion Services · Adapted Programs · **Fee Assistance Program**"). That framing is the only disability adjacency.
- **Ages:** not stated
- **Cost / value:** covers "memberships, swimming lessons, leadership and registered programs"
- **How to apply:** email or call 905-775-7529 ext 8100
- **URLs:** https://www.townofbwg.com/recreation-culture/bwg-leisure-centre/accessibility-inclusion-and-adapted-programs/ — LOADED-OK 200
- **Confidence:** high on existence, **fails the disability-hook test**
- **New?** YES but likely NOT shippable as a disability row. Recorded so the recreation_fee_subsidy cell for BWG is settled as "exists, income-only".

### BWG Transit — Support Person Pass (support persons travel free)
- **What it is:** A rider who needs a support person on BWG Transit applies for a pass; the support person then rides free.
- **Who runs it:** Town of Bradford West Gwillimbury, BWG Transit, operated through Argo (municipal on-demand transit)
- **Catchment:** BWG Transit service area
- **Disability hook (VERBATIM):** "**Support Person Program** — If you require a support person to accompany you on BWG Transit, complete a Support Person Pass application. **Support Persons travel for free to assist you throughout your journey.**" And: "Argo buses include both a **Priority Seating area for people with disabilities** and a Courtesy Seating area for passengers who may benefit from a seat but do not have a disability, such as support persons, expectant mothers, or people with small children in strollers."
- **Accessibility features (VERBATIM):** "Every BWG Transit bus includes the following accessibility features: ramps with audible and visual warning indicators · forward-facing wheelchair/mobility aid space · easily reachable stop request buttons in the Priority Seating area · space to safely stow mobility aid devices"
- **Ages:** not restricted
- **Cost / value:** support person rides free
- **How to apply:** "Support Person Pass Application … The document is a **fillable PDF**, so you can print the document and then write in your information, or fill it out online and then either print it or select the e-mail option in your browser window. The address and e-mail to return it to are included on the form."
- **Also published:** an "Accessible Transit Services Handbook" and a "BWG Transit – Emergency Preparedness and Response Procedure" written to IASR O. Reg. 191/11 s.37
- **URLs:** parent https://www.townofbwg.com/living-in-bwg/roads-and-transit/transit/ (in `/sitemap`); child https://www.townofbwg.com/living-in-bwg/roads-and-transit/transit/accessibility/ — LOADED-OK 200
- **Contact:** Town of Bradford West Gwillimbury; the return address/email is on the fillable PDF (PDF itself NOT loaded)
- **Currency evidence:** the page describes the current Argo on-demand operator and cites O. Reg. 191/11 s.37 obligations; site build current (2026 by-law numbering)
- **Confidence:** HIGH
- **New?** YES. Settles the BWG half of the **low_income_transit_fare / support-person transit** cell. Note this is a support-person provision, NOT a low-income fare.

## B. INNISFIL

### **CORRECTION** — Fee Assistance in Recreation (F.A.I.R.), Town of Innisfil
- **Why a correction:** we already carry F.A.I.R.; these are the published mechanics as of this sweep and should be diffed against our row.
- **Verbatim:** "Successful applicants may receive a discount of **up to 25% toward Town program registration fees, with a total of $200 per year, per participant**." · "**Applicants must be a resident of Innisfil** to apply for the F.A.I.R. program. We strive to make our recreation programs accessible to all, and **we do not turn down any applicants due to an inability to pay**." · Deadline: "at least **two weeks** before the beginning of your activity or program." · Response: "within approximately **10 business days**."
- **Disability hook:** **NO-ELIGIBILITY-PROSE.** The nearest adjacency is in the accepted proofs of financial eligibility: "Letter from a supporting agency, such as a **respite worker**, social services, etc."
- **How to apply:** Fee Assistance in Recreation Application Form + one proof of Innisfil residency + one proof of financial eligibility + Recreation Program Registration Form & Disclaimer; to activeInnisfil@innisfil.ca, in person at Town Hall, or by mail marked CONFIDENTIAL
- **URLs:** parent https://www.innisfil.ca/community-recreation/recreation-wellness-programs/registered-programs (sitemap) · child https://www.innisfil.ca/community-recreation/recreation-wellness-programs/registered-programs/fee-assistance-program — LOADED-OK 200
- **Contact:** activeInnisfil@innisfil.ca · 2101 Innisfil Beach Rd., Innisfil ON L9S 1A1 · 705-436-3710 / 1-888-436-3710
- **Currency evidence:** live in the 2026 site build; URL present in the 2026-08 Drupal sitemap
- **Confidence:** high · **New?** NO — already carried; **CONFIRMED STILL LIVE**.

### Accessible Inclusive Recreation (A.I.R.) — Inclusion Counsellors at Town of Innisfil Camps
- **What it is:** Inclusion counsellors / facilitators so a child needing assistance can attend municipal summer camps, plus an "Accessible Inclusive Recreation (AIR) Information Package" mailed to families.
- **Who runs it:** Town of Innisfil, Recreation (municipal)
- **Catchment:** Town of Innisfil municipal camps
- **Disability hook (VERBATIM):** "Town of Innisfil camps provide an integrated and inclusive space for all participants. **If your child requires assistance, we have inclusion counsellors available to offer support.** Please make sure to register early, as we have limited space. **In the event that there is not an Inclusion Facilitator available to support a camper, then the camper does have the option to provide their own qualified mediator or support worker.**" · "Please contact us at activeinnisfil@innisfil.ca and we will send you a copy of our **Accessible Inclusive Recreation (AIR) Information Packages** and add you to our mailing list. If you attended camp in the past, you will receive the AIR Information Package in the mail."
- **Ages:** camps served span 4–5 (Discovery), 6–12 (Adventure / Camp Innisfil / Cookstown), 13–15 (LIT), 14–17 (CIT)
- **Cost / value:** inclusion support not separately priced; camp fees apply
- **How to apply:** "Submit an inclusion support request"; activeinnisfil@innisfil.ca
- **URLs:** parent https://www.innisfil.ca/community-recreation/recreation-wellness-programs (sitemap) · child https://www.innisfil.ca/community-recreation/recreation-wellness-programs/camps — LOADED-OK 200
- **Contact:** activeinnisfil@innisfil.ca · 705-436-3710
- **Currency evidence:** "Explore our **2026** summer camp options"; dated partner sessions "**July 27, 2026 to July 30, 2026**"
- **Confidence:** HIGH
- **Modality + provenance:** sitemap.xml (482 locs) → grep "camp". **NOT linked from the Town's own /accessibility-inclusion index page, which is policy-only** — exactly the trap the brief warns about.
- **New?** YES. Settles **adapted_inclusive_recreation** + **camp inclusion support** for Innisfil.

### Innisfil Transit — Personal Support Worker rides free
- **Disability hook (VERBATIM):** "**Riding with a Personal Support Worker** — Personal Support Workers (PSW) **are not counted as additional passengers while working**. If you require a PSW to accompany you, please contact our Customer Service department at 705-436-3710 or inquiry@innisfil.ca to ensure your Innisfil Transit fare is being charged accordingly."
- **Who runs it:** Town of Innisfil (municipal), delivered through Uber
- **Catchment:** "trips anywhere within Innisfil's geographic borders and trips between an Innisfil location … and Barrie South GO Station or Bradford GO Station"
- **Cost / value:** the PSW does not trigger the multi-passenger fare — single-passenger flat fee **$3.25** rather than the UberX multi-passenger **$6.50**; Town subsidy up to **$10/trip**, up to **50 subsidized trips/month**
- **How to apply:** phone/email Customer Service 705-436-3710 / inquiry@innisfil.ca
- **URLs:** parent https://www.innisfil.ca/resident-services/transportation-parking (sitemap) · child https://www.innisfil.ca/resident-services/transportation-parking/transit — LOADED-OK 200
- **Currency evidence:** the page documents the fare change effective **July 1, 2026** (distance-based pricing; monthly trip cap raised 30→50) and a Teen Transit Pilot running "until December 31, 2026"
- **Confidence:** HIGH · **New?** YES (we carry a Barrie Transit Attendant Card and a LINX Support Person Card, nothing for Innisfil Transit)

### Innisfil Transit — Wheelchair Accessible Vehicle service (Barrie-Innisfil Taxi)
- **Disability hook (VERBATIM):** "**Wheelchair accessible vehicles** — If you need a wheelchair accessible vehicle, you can call Barrie-Innisfil Taxi at 705-721-7777 or use the Barrie-Innisfil taxi mobile app. Please give a **minimum of 24 hours of notice**—additional notice if possible—and **indicate you are booking for 'Innisfil Transit' to get the same Innisfil Transit services and fares**."
- **Who runs it:** Town of Innisfil contracting Barrie-Innisfil Taxi
- **Cost / value:** same Innisfil Transit fares ($3.25 minimum flat fee, Town covers up to $10)
- **URLs:** https://www.innisfil.ca/resident-services/transportation-parking/transit — LOADED-OK 200
- **Contact:** Barrie-Innisfil Taxi 705-721-7777; Town 705-436-3710 / inquiry@innisfil.ca
- **Confidence:** HIGH · **New?** YES. Not LINX PLUS+, not TransitPLUS — Innisfil's own accessible-vehicle provision, which the brief specifically asked for.

### Innisfil Fair Transit Program (low-income transit fare) — HOOK UNVERIFIED
- **Verbatim:** "**Fare assistance** — If the cost of Innisfil Transit is a financial barrier, you may be eligible for our Fair Transit Program. This program supports **low-income residents** with access to transit by providing a discount on all rides to eligible passengers. You can find the eligibility requirements within the Fair Transit Program Application." · "Once you're enrolled in the program, you'll also get **two free return trips to the Innisfil Food Bank each month**."
- **Disability hook:** **NO-ELIGIBILITY-PROSE on the web page.** Whether ODSP receipt auto-qualifies is stated only inside the linked Application, which I did NOT load (the link target did not survive tag-stripping).
- **URLs:** https://www.innisfil.ca/resident-services/transportation-parking/transit — LOADED-OK 200; Application NOT LOADED
- **Confidence:** MEDIUM — the program plainly exists and is current, but **ship only if the Application confirms a disability/ODSP stream**; otherwise it is a generic low-income program and OUT of scope.
- **New?** YES (candidate). Partly settles **low_income_transit_fare** for Innisfil.

### Free parking with an Accessible Parking Permit — Town of Innisfil
- **Disability hook (VERBATIM):** "**Parking is free in Town-owned lots with a valid accessible parking permit.**" Repeated under each paid lot: "**Accessible parking spots are free if you have an Accessible Parking Permit.**"
- **Catchment:** "Town-owned lots"; named — Innisfil Beach Park, Shore Acres Lot, Guest Road Lot
- **Cost / value — quantified:** Innisfil Beach Park otherwise charges "**$10.60 per hour up to a maximum of $53.10**"; Shore Acres and Guest Road otherwise charge "**$6.20 per hour up to a maximum of $39.80**". Penalty for parking in an accessible space without a permit: **$310**.
- **How to apply:** hold and display a valid Ontario MTO Accessible Parking Permit ("You can request or renew an accessible parking permit from Ontario's Ministry of Transportation **for free** if you meet eligibility criteria")
- **URLs:** parent https://www.innisfil.ca/resident-services/transportation-parking (sitemap) · child https://www.innisfil.ca/resident-services/transportation-parking/parking — LOADED-OK 200
- **Contact:** By-law Enforcement, **705-436-3710 ext. 5**, inquiry@innisfil.ca — "Related contact(s)" block on the Parking page
- **Currency evidence:** 2026 fee-schedule figures on the page
- **Confidence:** HIGH · **New?** YES. Settles **accessible_parking_municipal** for Innisfil with a real dollar value.

### Empower Simcoe "Summer Adventures" Youth Program — hosted at Town of Innisfil
- **What it is:** An inclusive summer camp week for high-school-aged youth, run by Empower Simcoe as a Town of Innisfil partner camp at the Morgan Russell Memorial Arena & Community Centre.
- **Disability hook (from the Town page):** "This **inclusive program** provides high school-aged youth with the opportunity to expand their **social, recreational, and independent living skills**…" — **PARTIAL**; the definitive eligibility sits on Empower Simcoe's own registration page, which I did NOT load.
- **Ages:** "high school-aged youth" · **Cost:** **$385**, 9:30 a.m.–4 p.m., **July 27–30, 2026**
- **URLs:** https://www.innisfil.ca/community-recreation/recreation-wellness-programs/camps — LOADED-OK 200 (host page). Empower Simcoe registration page NOT LOADED.
- **Confidence:** MEDIUM · **New?** Empower Simcoe is already carried as an ORG; the program row is new. Low priority.

## C. COLLINGWOOD

### Colltrans — Support Person free fare
- **Disability hook (VERBATIM):** "**A support person will not be charged while assisting a rider\***" … "**\*A support person is defined as a person who assists the rider with communication, mobility or medical needs.**"
- **Who runs it:** Town of Collingwood, Colltrans (municipal)
- **Catchment:** "Within Collingwood, three transit routes operate, including a connection to the Town of The Blue Mountains." Terminal at 28 Second Street.
- **Cost / value:** conventional single fares Adults **$2.25**, Seniors (60+)/Students **$1.75**, Children 5 & under free; support person free on top. Monthly passes Adult $41.00, Seniors $31.00, Students $15.00, BLINK $41.00. New/replacement transit card $5.00.
- **URLs:** parent https://www.collingwood.ca/community-access-mobility (sitemap) · child https://www.collingwood.ca/community-access-mobility/public-transit — LOADED-OK 200
- **Contact:** Service Collingwood 705-445-1030 · service@collingwood.ca · P.O. Box 157, 97 Hurontario Street, Collingwood ON L9Y 3Z5
- **Currency evidence:** the page documents TransitPLUS **replacing** the Red Cross specialized service and the Town-subsidized accessible taxi — an active transition, with current fares
- **Confidence:** HIGH · **New?** YES. Settles the **support-person transit** cell for Collingwood.

### **CORRECTION / ENRICHMENT** — South Georgian Bay TransitPLUS (already carried)
- **Why a correction:** we carry the program; these operational facts are on the Collingwood and Wasaga pages and should be diffed into our row.
- **Verbatim (Collingwood):** "TransitPLUS is a specialized, door-to-door transit service for **individuals who are unable to use conventional transit due to medical, physical, or cognitive disabilities**. This service will replace: **The existing Red Cross specialized transit service** · **The accessible taxi service currently subsidized by the Town of Collingwood**." · "**TransitPLUS operates 7 days a week from 7:00 a.m. to 9:00 p.m.** Fares Adults: **$2.25** Seniors (60 and over)/Students: **$1.75**. Please note: **Companions and Service Animals ride free with registered clients.**" · "TransitPlus fares are currently **cash only** and exact change is required." · "Active **Red Cross clients** who are currently using accessible services within Collingwood **will not be required to reapply** for TransitPLUS."
- **Verbatim (Wasaga Beach, same service):** "**A support person can travel for free with confirmed eligibility.** Complete the application form and follow the submission instructions." — BUT NOTE THE DIFFERENCE: "**Companion(s)** may come with you provided there is enough space available at the time of booking… **All companions must each pay the same one way fare as the customer.**" So on the Wasaga page a *companion* pays and only a *confirmed support person* is free, whereas the Collingwood page says "Companions and Service Animals ride free". **These two Town pages conflict on companion fares — flag it.**
- **Verbatim (Clearview, same service):** "TransitPLUS is a door-to-door service **available by application**, serving residents of our accessible communities who have a disability that prevents them, on a regular basis, [from using conventional transit] … in the South Georgian Bay Area **in partnership with the Town of Collingwood and the Town of Wasaga Beach**."
- **How to apply:** "you must complete section A and have a **health care professional complete section B**"; "Completed submissions will be accepted via email (**reserve.st@landmarkbus.com**), by Mail, or in person at Landmark's Office"; out-of-area trips **705-721-3313**; TransitPLUS fax **705-443-4077**
- **URLs (all LOADED-OK 200):** https://www.collingwood.ca/community-access-mobility/public-transit · https://www.wasagabeach.com/programs-services/transit/ · https://www.clearview.ca/municipal-services/public-transit
- **Confidence:** HIGH · **New?** NO — enrichment + a flagged contradiction between two Town pages.

### Free parking with an Accessible Parking Permit — Town of Collingwood (incl. waterfront)
- **Disability hook (VERBATIM):** "**Am I permitted to park for free if I have an Accessible Parking Permit?** — Individuals displaying a valid Accessible Parking Permit are **permitted to park for free in all municipal paid parking locations** but are **required to abide by any time limits or restrictions** that may apply to that location."
- **Catchment:** "all municipal paid parking locations" — the page is the waterfront-parking page, so it covers the paid waterfront lots the brief asked about
- **Cost / value:** free in all municipal paid lots; the exemption is from PAYMENT, **not from time limits** — that nuance matters and is stated
- **URLs:** parent https://www.collingwood.ca/parking (sitemap) · child https://www.collingwood.ca/parking/waterfront-parking — LOADED-OK 200
- **Contact:** Service Collingwood 705-445-1030 · service@collingwood.ca
- **Currency evidence:** "This … permit is valid for the current calendar year only (**May to October**) when paid parking is in effect" — a live seasonal schedule
- **Confidence:** HIGH · **New?** YES. Settles **accessible_parking_municipal** for Collingwood.

### Centennial Aquatic Centre — accessible/adapted aquatics, low-sensory swims, lesson accommodations
- **Disability hook (VERBATIM):** "**Accessible Collingwood** — The Town of Collingwood provides accessible and inclusive aquatic facilities. Features include accessible change rooms, showers, pool access supports such as ramp entry and lift equipment, and **low sensory swim times when possible**. **Lesson accommodations are available upon request to support participation for all.**"
- **Adapted infrastructure (VERBATIM):** "Main pool includes a '**lift chair**' to assist transfer patrons transfer from the de[c]k to the pool and from the pool to the deck · **Accessible warm-water pool with ramp access** · Facility entry, exit and access to changeroom area accessible with power doors · **Aquatic waterproof chair available to transfer patrons from changerooms to the pool area** · **Universal changeroom with hydraulic adult bench** as well as accessible cubicles with seating and shower area · Handrails in areas where required by AODA standards · Accessible front counter · Accessible parking and drop-off area … · Covered bus shelter and stop located on 2nd Street approximately 15 m from the front building entrance · **Identified service animals are welcome in the facility**"
- **Support-person provision (VERBATIM):** "**Family/Accessible Change Room** - Intended for the following uses: Children aged 4+ accompanied by opposite gender guardian. Families wishing to change together. **Individuals with special needs accompanied by an opposite gender support worker.**"
- **Pool specs:** Main pool 81°F, **warm water pool 91°F**; 6-lane 25m
- **How to apply:** "If you have a question about an accessibility option please call **705-445-1030 ext. 3382** or email **prc@collingwood.ca** in advance of your visit to make any additional arrangements."
- **URLs:** parent https://www.collingwood.ca/recreation (sitemap) · child https://www.collingwood.ca/recreation/aquatics — LOADED-OK 200
- **Currency evidence:** page carries the **2026 Swim Admission Prices** schedule (Resident Adult single $5.50; Child 3-17 $4.00; Senior 55+ $4.52; Toddlers under 3 free)
- **Confidence:** HIGH on the facility/accommodation layer; MEDIUM on "low sensory swim times" because the page hedges with "**when possible**" and publishes no schedule.
- **New?** YES. Settles **adapted_inclusive_recreation** for Collingwood.

### **CORRECTION** — Affordable Recreation Program (Collingwood) — CONFIRMED STILL LIVE
- **Confirmed live at a NEW URL:** https://www.collingwood.ca/recreation — LOADED-OK 200. (If our row points at an older path, repoint it. A 404 on the old path would be a relaunch move, not a program ending.)
- **Verbatim eligibility:** "The affordable recreation program is directed at **individuals and households who face financial barriers** to participating in sport and recreation programming providing fee assistance to **Collingwood residents**. **Eligible households can access financial credit** which may be directed at subsidizing programs delivered by the Parks, Recreation & Culture Department **including swim or public skate passes, swimming lessons, and Museum day-camps as well as community recreation or minor sports delivered in Collingwood recreation facilities.**"
- **Disability hook:** **NO-ELIGIBILITY-PROSE** in the web text. Two linked PDFs hold the detail and were NOT loaded: "Affordable Recreation Policy Overview [PDF/131KB]" and "Affordable Recreation Application Form [PDF/136KB]".
- **Contact:** Service Collingwood 705-445-1030
- **Confidence:** high on currency · **New?** NO — already carried; confirmed live, scope of eligible uses captured, disability hook still unverified in the PDFs.

## D. NEW TECUMSETH

### New Tecumseth — Inclusion Support Services (1:1 / 1:2 Inclusion Facilitators)
- **What it is:** A named Inclusion Coordinator and dedicated 1:1 or 1:2 Inclusion Facilitators so residents needing support can take part in municipal recreation programs and summer day camps, plus consultation and accommodation planning.
- **Who runs it:** Town of New Tecumseth, Recreation (municipal)
- **Catchment:** Town of New Tecumseth recreation programs and day camps; the 1:1/1:2 camp facilitator is for "**residents**"
- **Disability hook (VERBATIM):** "**Inclusion Support Services provides: 1:1 and 1:2 Inclusion Facilitator's in our Summer Day Camps, consultation, planning, accommodation strategies, community development and outreach, and support for participants attending with their own support person.** Participants are also welcome to attend our programs with their own **Support Person(s)**, provided they meet the Town's requirements for program entry and participation." · "**During the summer months, the Town provides residents who require Inclusion Support with a dedicated 1:1 or 1:2 Inclusion Facilitator for a maximum of two weeks. This service fills quickly.**" · "**External Support Persons – Camps and Registered Programs** — When an Inclusion Facilitator cannot be provided, families may choose to bring their own dedicated External Support Person." · From the Camps page: "**Inclusion/1:1 Camper Support** — Campers of all abilities and/or **special needs** are welcome to participate in our summer camp programs. We are committed to providing positive accessible and inclusive experiences and recognize that **some individuals require additional support in order to successfully participate.**"
- **The Town's own framing:** "We support individuals across a wide spectrum of identities **including disability**, race, culture, gender identity, sexual orientation, age, socioeconomic background, family structure, language, and more." · "Guided by the **Accessibility for Ontarians with Disabilities Act (AODA)** and the **Ontario Human Rights Code (OHRC)**"
- **Ages:** the "Inclusion Intake – Interest List" is published as **4-17yrs**
- **Cost / value:** camp fees apply; the facilitator is capped at **a maximum of two weeks** per resident per summer
- **How to apply:** "Resident families requiring 1:1 or 1:2 support are encouraged to express their interest through the '**Inclusion Camp Care – 1:1 Support Request**' form, which opens alongside camp registration." Also: "**Inclusion Intake – Interest List**". Or contact the Inclusion Coordinator.
- **URLs:** parent https://www.newtecumseth.ca/live-here/recreation/registered-programs (WP REST) · child https://www.newtecumseth.ca/live-here/recreation/registered-programs/inclusion-services/ — LOADED-OK 200 · also https://www.newtecumseth.ca/live-here/recreation/registered-programs/camps/ — LOADED-OK 200
- **Contact:** **inclusionsupportservices@newtecumseth.ca** (Inclusion Coordinator) · recreation@newtecumseth.ca · Town Administration Centre, 24 Tupper St. W., Alliston ON L9R 1H2 · 705-435-3900 / 905-729-0057
- **Currency evidence:** the Camps page publishes dated 2026 registration windows — "Take a Sneak Peek on **February 3 at 7AM** or Register **March 3 at 7AM**" / "Take a Sneak Peek on **February 16 at 7AM**"; "**Inclusion Facilitators** – work directly with a camper who may need additional support" is listed as a current camp staff role
- **Confidence:** HIGH
- **Modality + provenance:** WordPress REST `/wp-json/wp/v2/pages?per_page=100` on newtecumseth.ca (96 pages enumerated, zero WebSearch spend) → the page is titled "Inclusion Services" and sits under `/registered-programs/`, i.e. it would be missed by anyone browsing the Town's `/about/accessibility/` page, which is AODA policy only.
- **New?** YES. Settles **adapted_inclusive_recreation** + **camp inclusion support** for New Tecumseth.

## E. WASAGA BEACH

### Beachfront Mobi-Mats, Mobi-Decks and Mobi-Chairs — Town of Wasaga Beach
- **What it is:** Town-purchased beach-access matting and **beach wheelchairs ("Mobi-chairs")** on the world's longest freshwater beach.
- **Who runs it:** Town of Wasaga Beach (municipal), in collaboration with Ontario Parks; driven by the Town's Accessibility Advisory Committee
- **Catchment:** Town of Wasaga Beach beach areas — **Beach Area 2, Beach Area 4 and Beach Area 5** are each named as having an accessible Mobi-Mat
- **Disability hook (VERBATIM):** Beach Area 2: "a favourite family spot with great swimming, a picnic area, plenty of parking, washrooms, **an accessible mobi-mat**, a playground…" · Beach Area 4: "You'll also find washrooms, parking, a playground, picnic areas, and **an accessible Mobi-Mat** for a comfortable family day by the water." · Beach Area 5: "fully equipped with parking, picnic areas, a playground, washrooms, and **an accessible mobi-mat**." · Accessibility page, under "Accessibility Accomplishments": "**Beachfront Mobi-Mats & Mobi-Chairs**" · "Select beach areas include mobi-mats, accessible washrooms, and nearby parking to make it easier to experience the sand, water, and scenic views of Georgian Bay."
- **Cost / value — quantified:** "**Since 2015, the Town, in collaboration with Ontario Parks, has purchased and installed 14 Mobi-mats, two Mobi-decks and four Mobi-chairs.** In **2024**, the Town's Accessibility Committee received Council approval to invest **$7500** to purchase two Mobi-Wings and two Mobi-Decks, which can connect to existing Mobi-Mats. This will give visitors and residents the ability to **maneuver mobility devices off Mobi-Mats and onto Mobi-Decks, to allow for extended periods of stay.** In **2025**, the Town's Accessibility Committee received Council approval to invest **$10,000** in an additional 25-foot Mobi-Mat and six additional Mobi-Decks."
- **How to apply / borrow:** **NOT PUBLISHED.** No borrowing or booking route for the four Mobi-chairs appears anywhere on the site. The Town itself acknowledges the gap: "In 2025, **funds have also been set aside to improve signage and communications at Ontario Parks, to better inform and educate people on how to access the Town's Mobi-mats** during their visits."
- **URLs:** parent https://www.wasagabeach.com/our-organization/accessibility/ — LOADED-OK 200 · child https://www.wasagabeach.com/programs-services/beaches/ — LOADED-OK 200 · news https://www.wasagabeach.com/news/posts/town-of-wasaga-beach-rallies-to-make-the-worldslongestfreshwaterbeach-more-accessible/ — LOADED-OK 200
- **Contact:** Town of Wasaga Beach, 30 Lewis Street, Wasaga Beach ON L9Z 1A1, **705.429.3844**; Accessibility Advisory Committee chair named as **Fred Heyduk**; media contact Sandra Watts, Director of Strategic Communications
- **Currency evidence:** news release **dated Feb 27, 2025**, with 2024 and 2025 Council funding approvals; the Beaches page carries live beach-water-testing status and the 2026 site build
- **Confidence:** MEDIUM-HIGH on existence (dated, quantified, Council-approved, corroborated across three separate Town pages); **LOW on the operational layer** — we can tell a caregiver these exist but not how to book one.
- **New?** YES. Settles **adaptive equipment / beach wheelchair** for Wasaga Beach. The brief called it "a very likely beach-wheelchair site" — it is.

## F. CROSS-TOWN (South Georgian Bay)

### Breaking Down Barriers — Independent Living Resource Centre (Collingwood) ★ BEST FIND
- **What it is:** An accredited Independent Living Resource Centre and registered charity in Collingwood running independent-living skills, peer support, resource/referral, and the **Direct Funding self-managed attendant services** intake for Simcoe, Grey and Bruce Counties.
- **Who runs it:** Breaking Down Barriers (charity; **accredited member of Independent Living Canada**). **Charitable Registration # 11881 7246 RR 0001.**
- **Catchment (its own words):** "Located in Collingwood, ON, we are an accredited member of Independent Living Canada and provide a wide range of independent living skills programs, peer support activities, services and supports, resources and referrals **across Simcoe, Grey and Bruce Counties**." **(Town of Wasaga Beach's independent words:)** "We are located in Collingwood but serve **South Georgian Bay including Wasaga Beach, Clearview and the Town of the Blue Mountains** and Simcoe, Bruce and Grey Counties."
- **Disability hook (VERBATIM):** "Breaking Down Barriers is a registered charity and **inclusive agency serving individuals with visible and invisible disabilities. These diverse disabilities include physical, sensory, emotional and intellectual.**" · Direct Funding: "This innovative government program enables **adults with physical disabilities** to become employers of their own attendants, **assisting with routine activities of living such as dressing, grooming and bathing**. **BDB supports the Direct Funding Program for Simcoe, Grey and Bruce Counties.** We work with individuals **through the qualifying process** and help them manage their care and elevate their independence under the program."
- **Ages:** the core IL / peer / Direct Funding programs are not age-capped (Direct Funding is adults). The separate "Connecting with Seniors" stream is "geared to people aged **55 to 105**" and skews out of our 0–65 population; the rest do not.
- **Cost / value:** membership-based, free to participate; Direct Funding is the provincial self-managed attendant funding
- **Programs enumerated on the site:** Independent Living Skills · Peer Support · Direct Funding (Self-Managed Attendant Services) · Diabetes Information Group (with South Georgian Bay Community Health Centre) · Connecting With Seniors · Resources & Supports · a published **Disability Resource Guide**
- **Independent Living Skills detail (VERBATIM):** "Our IL Skills Coordinator works in a **mentoring relationship** with each Member to build on their capabilities and decision making. From **self-care and household tasks to safety, health and wellness, scheduling and budget management**, we offer tools to help individuals navigate their daily lives." · "we also assist with **access to housing, transportation, health and wellness services, employment, education and training**."
- **How to apply:** Become a Member / contact the office; for Direct Funding, BDB "work[s] with individuals through the qualifying process"
- **URLs (all LOADED-OK 200):** https://breakingdownbarriers.ca/ · /programs-and-services/ · /programs-and-services/direct-funding/ · /programs-and-services/independent-living-skills/ · /programs-and-services/resources-and-supports/
- **Contact:** **234 Ste. Marie St., Collingwood, ON L9Y 3K5** · phone **(705) 445-1543 ext 301** · fax (705) 445-1656 · toll free **1-800-843-6943** — from its footer, and **independently corroborated on the Town of Wasaga Beach accessibility page** with matching numbers ("Phone: 705.445.1543 x 301 / Fax: 705.445.1656 / Toll free: 1.800.843.6943")
- **Currency evidence:** advertises a **2026-2031 Strategic Plan** and a **2025-2026 Annual General Report**; live calendar with dated events (Aug 25, Aug 26, Aug 28 2026); "In **2025**, we proudly expanded [the Diabetes Information Group] through a partnership with the South Georgian Bay Community Health Centre"; latest news dated **Mar 10, 2026**
- **Confidence:** **HIGH — meets all six evidence tests.** (1) Verified on a source that is not itself: the Town of Wasaga Beach's own accessibility page. (2) Parent and child URLs all loaded 200. (3) Catchment in both sources' words. (4) Disability eligibility stated, not inferred. (5) Contact verified twice, from two independent pages. (6) Multiple dated 2025/2026 artefacts.
- **Modality + provenance:** Found via the Town of Wasaga Beach's curated `/our-organization/accessibility/` page in its "Accessibility and Assistance Programs" block → its own site → **WordPress REST enumeration** (`/wp-json/wp/v2/pages?per_page=100`) listing all 32 pages. Zero WebSearch spend.
- **New?** **YES — absent from the already-carried list.** This is the South Georgian Bay independent-living hub AND the **local delivery agent for Ontario's Direct Funding programme across Simcoe/Grey/Bruce**, which the scope explicitly names as a candidate ("only a LOCAL DELIVERY AGENT is a candidate" for provincial programs). It also covers Clearview and Wasaga Beach, two towns that otherwise came back almost entirely empty.

---
# SECTION 2 — VERIFIED ABSENCES

**Method key:** `BROWSER` = Chrome MCP `document.body.textContent`. `FULLTEXT` = curl HTML → tag-strip → full text including server-rendered collapsed accordions (validated as accordion-safe; see METHOD NOTE). `SITEMAP` = complete URL enumeration. `WPREST` = WordPress REST page enumeration. `SOURCE-STATEMENT` = the source itself states the absence.

## Bradford West Gwillimbury
- **recreation_fee_subsidy — PRESENT but income-only.** Fee Assistance Program exists; eligibility is LICO income, no disability hook. Method: FULLTEXT. URL: https://www.townofbwg.com/recreation-culture/bwg-leisure-centre/accessibility-inclusion-and-adapted-programs/ — LOADED-OK 200.
- **adapted_inclusive_recreation — PRESENT** (see Section 1: adapted swim lessons, inclusion services).
- **camp_subsidy — PRESENT as inclusion support, ABSENT as a fee subsidy.** 1:1 inclusion support exists (max one week per child); no camp-specific *fee* subsidy separate from the LICO Fee Assistance Program. Method: FULLTEXT of both the camps page and the inclusion page. URLs: .../recreation-programs-and-camps/camps/ — LOADED-OK 200; .../inclusion-and-support-services/ — LOADED-OK 200.
- **snow_or_yard_assistance — EFFECTIVELY ABSENT.** BWG publishes a "Snow Angels" page, but it is a **recognition scheme with no service delivery**: "BWG's Snow Angels program encourages community memb​ers to volunteer their time shoveling snow for neighbours who have difficulty shoveling. **There is no formal registration process** but you can thank a Snow Angel…" and "Their actions are voluntary and **there is no formal registratio​n or organization process**." There is no way for a person with a disability to REQUEST help — only to nominate a helper for a thank-you package. The Town also explicitly disclaims the national scheme: "There is an unrelated national program called **Snow Angels Canada** … **The Town of BWG is not affiliated with this program**." Method: FULLTEXT. URL: https://www.townofbwg.com/living-in-bwg/roads-and-transit/snow-clearing/snow-angels/ — LOADED-OK 200. **Do not ship this as a service; it would mislead a caregiver.**
- **accessible_parking_municipal — VERIFIED ABSENT (no free/exempt parking).** The page is enforcement-only: "Accessible Parking Spaces are only for individuals with valid permits. **Non-permit holders: The set fine for parking in an Accessible Parking space without a valid permit displayed is $350.**" No fee exemption, no time-limit exemption, no municipal permit help beyond a link to the provincial permit. Method: FULLTEXT. URL: https://www.townofbwg.com/living-in-bwg/parking/accessible-parking/ — LOADED-OK 200.
- **low_income_transit_fare — VERIFIED ABSENT** (a support-person pass exists instead; no low-income or ODSP fare). Method: FULLTEXT + SITEMAP enumeration of the whole `/living-in-bwg/roads-and-transit/transit/` subtree (2031-transit-plan, accessibility, fares-and-easypass, FAQ, holiday-closures, shared-ride-shuttle-programs). URLs: .../transit/accessibility/ — LOADED-OK 200; .../transit/fares-and-easypass/ — LOADED-OK 200.

## Innisfil
- **snow_or_yard_assistance — VERIFIED ABSENT (SOURCE-STATEMENT).** "**We don't provide windrow-clearing services at this time due to cost and impact on the property tax rate.** … **If you are physically unable to clear snow from your property, consider asking neighbours who may have a snowblower to help or searching for volunteer services.**" That is an explicit statement that the Town runs nothing for people unable to clear snow. URL: https://www.innisfil.ca/resident-services/roads-sidewalks/snow-clearing — LOADED-OK 200.
- **recreation_fee_subsidy — PRESENT** (F.A.I.R., already carried, confirmed live).
- **adapted_inclusive_recreation / camp inclusion — PRESENT** (A.I.R., new).
- **accessible_parking_municipal — PRESENT** (free in Town lots, new).
- **property_tax_relief_disability — NOT SETTLED.** The Innisfil property-taxes pages were enumerated in the sitemap (/resident-services/property-taxes, /property-assessments, /tax-sales) but not fetched. Lower-tier town in a two-tier county; the County levies. Flagged as an open thread.

## New Tecumseth
- **snow_or_yard_assistance — VERIFIED ABSENT (SOURCE-STATEMENT, and unusually explicit).** "**What if I am unable to clear the snow from my property because of age or disability? Snow removal services for seniors and individuals with disabilities are not available from municipal crews.** You may be able to get assistance from a family member, a friend or a neighbour. There are also a number of private snow clearing firms who also provide this service." Also: "**The Town does not offer a driveway snow removal program.**" Method: FULLTEXT. URL: https://www.newtecumseth.ca/live-here/roads/ — LOADED-OK 200 (37,509 chars of extracted text).
- **recreation_fee_subsidy — VERIFIED ABSENT.** Method: WPREST enumeration of all 96 newtecumseth.ca pages — there is no fee-assistance, subsidy, affordable-recreation or financial-assistance page in the entire site tree; plus FULLTEXT of /live-here/recreation/membership-and-passes/ and /registered-programs/, neither of which mentions any subsidy. NOTE: New Tecumseth is on the *charging* side — Adjala's policy records that "New Tecumseth increased the non-residential recreation surcharge from 20% to 30% for 2025 and beyond." URLs: https://www.newtecumseth.ca/live-here/recreation/membership-and-passes/ — LOADED-OK 200; https://www.newtecumseth.ca/live-here/recreation/registered-programs/camps/ — LOADED-OK 200.
- **adapted_inclusive_recreation — PRESENT** (Inclusion Support Services, new).
- **camp_subsidy — PRESENT as 1:1 inclusion support (max two weeks), ABSENT as a fee subsidy.** Method: FULLTEXT of the camps page. URL: .../registered-programs/camps/ — LOADED-OK 200.
- **accessible_parking_municipal — VERIFIED ABSENT.** The roads/parking page covers downtown time-limited on-street parking, municipal lots in Alliston/Tottenham/Beeton, winter parking, special-occasion permits and tickets. **No** accessible-permit exemption, no free accessible parking, no time-limit exemption for APP holders. Method: FULLTEXT. URL: https://www.newtecumseth.ca/live-here/roads/ — LOADED-OK 200.
- **specialized transit — PRESENT and ALREADY CARRIED** (New Tecumseth Community Transportation Program; page https://www.newtecumseth.ca/live-here/services/community-transportation-program/ — LOADED-OK 200).
- **Town accessibility page is policy-only.** "The Town of New Tecumseth delivers accessible municipal services in accordance with the Accessibility for Ontarians with Disabilities Act" → Accessibility Laws, Policies & Resources, Transportation Accessibility, Accessible Formats. No programs. URL: https://www.newtecumseth.ca/about/accessibility/ — LOADED-OK 200. **The programs are under /recreation/, not here.**

## Adjala-Tosorontio
- **recreation_fee_subsidy — VERIFIED ABSENT (a reimbursement scheme exists but is NOT a fee subsidy and has NO disability hook).** The Township runs a **Recreation Reimbursement Policy** that refunds only the *non-resident surcharge* residents pay at neighbouring municipalities. Method: WPREST search → the Council staff report PDF, extracted locally with pypdf. Verbatim from **FIN 2025-008, dated August 13, 2025**: "Council adopted Council Resolution 19-85 on February 11, 2019 to **reimburse residents the non-residential recreational surcharge, of up to 20%** paid by residents of Adjala-Tosorontio for the use of recreational facilities in bordering municipalities." · "This updated Recreation Reimbursement policy will allow for the reimbursement of the **non-residential fee up to a maximum of 30%**… The policy establishes a deadline to submit a receipt for reimbursement of **one-year from the completion date of the program**." · Bordering municipalities covered: "**Town of New Tecumseth, Township of Essa, Township of Mulmur, Town of Mono, Township of Clearview, Town of Caledon, CFB Borden**… **Town of Bradford West Gwillimbury and Town of Orangeville**." · Budget: "For **2025 the budget is $2,500**." **No income test and no disability provision anywhere in the policy.** URLs: https://adjtos.ca/recreation-reimbursement-form/ — LOADED-OK 200; https://adjtos.ca/wp-content/uploads/2025/08/FIN-2025-008_-Recreation-Reimbursement-Policy.pdf — LOADED-OK 200 (793 KB, 4 pages, text extracted).
- **adapted_inclusive_recreation — VERIFIED ABSENT (BROWSER).** The Township's "Activity and Recreation Programs" page returned only 3,040 chars by fetch but **31,800 chars in a real browser** — i.e. genuinely JS-rendered, so a fetch-only conclusion would have been unsafe. Driven in Chrome MCP: `document.body.textContent` yielded **zero content headings and zero content paragraphs** (the only h1–h4 present are "Subscribe To Our Newsletter", "Contact Form Popup", "Last Chance to Register"; the only >40-char paragraphs are the contact-form boilerplate, the Township address block, and an election notice). The 31,800 chars are repeated navigation menus. The page is an **empty stub**. URL: https://adjtos.ca/recreation-and-culture/activity-and-recreation-programs/ — LOADED-OK 200 (BROWSER).
- **Community Service and Support — VERIFIED EMPTY (BROWSER).** Same treatment: 39,596 chars of `document.body.textContent`, all navigation/chrome; zero content headings, zero content paragraphs. The Township publishes **no** community-services or disability-resource listing. URL: https://adjtos.ca/community/community-service-and-support/ — LOADED-OK 200 (BROWSER).
- **snow_or_yard_assistance — VERIFIED ABSENT.** The Winter Controls page gives the full MMS service levels (Class 3/4/5/6 deployment thresholds and clearance windows), mailbox rules, icy-road treatment, sanding and road patrol. **No** assistance program, no windrow removal, no disability or age provision. Method: FULLTEXT. URL: https://adjtos.ca/community/winter-controls/ — LOADED-OK 200.
- **accessible_parking_municipal — VERIFIED ABSENT.** The page covers the winter parking ban ("our Parking By-Law prohibits parking on all municipal roads and parking lots from **December 1 to April 15**"), road occupancy permits, wide-load permits and ticket payment. **No** accessible-permit provision of any kind. Adjala has no paid municipal parking. Method: FULLTEXT. URL: https://adjtos.ca/community/parking-roads-and-sidewalks/ — LOADED-OK 200.
- **camp_subsidy — VERIFIED ABSENT.** Method: WPREST enumeration of all 91 adjtos.ca pages — the Township runs **no municipal camps at all** (no camp page exists in the site tree). The reimbursement policy is the Township's entire recreation instrument.
- **Accessibility page is policy-only.** "The Township of Adjala-Tosorontio supports the vision of a more inclusive municipality which endorses independence and opportunity for all persons… **2024-2028 Multi-Year Accessibility Plan**." No programs. URL: https://adjtos.ca/municipal-government/accessibility/ — LOADED-OK 200.

## Essa
- **recreation_fee_subsidy — VERIFIED ABSENT.** Method: SITEMAP (205 locs) + FULLTEXT of the whole recreation tree. No fee-assistance/subsidy/affordable-recreation page exists in the sitemap; /play-explore/recreation-programs-events/ and its children contain no subsidy language. URLs: https://essatownship.on.ca/sitemap.xml — LOADED-OK 200; https://essatownship.on.ca/play-explore/recreation-programs-events/camp-programs/ — LOADED-OK 200.
- **adapted_inclusive_recreation — VERIFIED ABSENT.** The camps page describes staff certification ("All staff are certified in **First Aid & CPR, AODA, and HIGH FIVE®** … our ratios are **1:10** (leader to children)") but offers **no** inclusion worker, integration support, adapted programming or support-person provision. The Township's accessibility index is entirely AODA policy — Statement of Commitment, Multi Year Accessibility Plan 2025-2030, compliance reports 2017/2019/2021/2023/2025 — with no programs. Method: FULLTEXT. URLs: https://essatownship.on.ca/council-administration/accessibility/ — LOADED-OK 200; .../camp-programs/ — LOADED-OK 200.
- **camp_subsidy — VERIFIED ABSENT.** Camps listed (Sports Camp Jr 6-8 / Sr 9-12, Basketball Camp Jr / Sr, Yoga & Arts Camp 6-11) with no subsidy, no inclusion support, no 1:1 provision. Method: FULLTEXT. URL: .../camp-programs/ — LOADED-OK 200.
- **snow_or_yard_assistance — VERIFIED ABSENT.** FULLTEXT captured the complete 13-item Winter Snow Clearing FAQ (responsibilities, priorities, timings, mailboxes, sod damage, bins, winter parking, children's safety). **No** assistance, windrow-removal or disability provision anywhere in it. URL: https://essatownship.on.ca/living-in-essa/roads-and-sidewalks/snow-removal/ — LOADED-OK 200.
- **accessible_parking_municipal — VERIFIED ABSENT.** The page covers the overnight ban (Nov 1–May 1, 2–8 a.m.), general rules and large-vehicle restrictions. **No** accessible-permit exemption, no free accessible parking, no time-limit exemption. Essa has no paid municipal parking. Method: FULLTEXT. URL: https://essatownship.on.ca/living-in-essa/parking/ — LOADED-OK 200.
- **transit — VERIFIED ABSENT (Essa runs none of its own).** "County of Simcoe Linx Transit Route 2 (Wasaga Beach to Barrie) — The County of Simcoe provides transit services… **The cost from Angus to Barrie is $2.00.** Riders who use **LINX Smartcards are offered a discount (10% per adult; 15% per Senior/Student)**." The page is a pointer to LINX only — LINX and the LINX Support Person Card are ALREADY CARRIED. Method: FULLTEXT. URL: https://essatownship.on.ca/living-in-essa/transit/ — LOADED-OK 200.
- **Note:** Essa has a "Community Assistance Grants" page — grants to community *groups*, not individuals. Out of scope.

## Clearview
- **recreation_fee_subsidy — VERIFIED ABSENT.** Method: SITEMAP (702 locs) + FULLTEXT. No fee-assistance/subsidy page anywhere in the sitemap. URLs: https://www.clearview.ca/sitemap.xml — LOADED-OK 200; https://www.clearview.ca/parks-culture-recreation/recreation-leisure — LOADED-OK 200; https://www.clearview.ca/municipal-services/parks-recreation-culture — LOADED-OK 200.
- **adapted_inclusive_recreation — VERIFIED ABSENT.** The recreation index offers only "Recreation Programs · Accessible Sport, Health & Leisure and Youth Programs · Culture & Sports Hall of Fame" as nav labels with no adapted or inclusion programming behind them. The Township's accessibility pages are pure AODA policy (Corporate Accessibility Policy, Accessible Buildings and Outdoor Spaces, Multi-Year Accessibility Plan, 2025 Accessibility Compliance Report, BrowseAloud, Accessibility Advisory Committee). Method: SITEMAP + FULLTEXT. URLs: https://www.clearview.ca/accessibility — LOADED-OK 200; https://www.clearview.ca/government-committees/accessibility — LOADED-OK 200.
- **camp_subsidy — VERIFIED ABSENT.** Method: SITEMAP enumeration of all 702 URLs — Clearview runs no municipal camp programme (no camp page exists). The Clearview Youth Centre appears only in news releases.
- **snow_or_yard_assistance — VERIFIED ABSENT.** Method: SITEMAP enumeration — the only snow/winter URLs in the entire 702-URL sitemap are news notices about winter parking restrictions and playground swing removal. No snow-assistance page exists.
- **accessible_parking_municipal — VERIFIED ABSENT.** Method: SITEMAP enumeration — no parking page of any kind exists in the sitemap; Clearview has no paid municipal parking.
- **low_income_transit_fare / support-person fare — VERIFIED ABSENT on conventional Clearview Transit.** Full published fare table: "**Rider Fares Students, Adults & Seniors $2.00 · Children (Under 4) Free**"; "**Fares one way are $2.00 for Adults and $1.50 for Students & Seniors**"; "**30 Day Pass Adult & Senior $40 · Student & Youth $30**". **No** support-person, attendant, companion, ODSP or low-income fare on the conventional bus. Method: FULLTEXT. URL: https://www.clearview.ca/municipal-services/public-transit — LOADED-OK 200. (TransitPLUS, already carried, is the disability service and is referenced from this same page.)
- **Currency note for Clearview Transit:** "Clearview is reviewing its transit service with **Left Turn Right Turn (LTRT)**… At the **December 8, 2025** Clearview Council Meeting … Council directed staff to **make the recommended route changes in the Spring of 2026**, and supports Staff working with transit partners to implement supporting recommendations, **except for the route to Creemore at this time**." **Clearview's routes changed in Spring 2026 — worth a freshness flag on anything we carry that references Clearview transit geography.**

## Collingwood
- **recreation_fee_subsidy — PRESENT and ALREADY CARRIED** (Affordable Recreation; confirmed live at https://www.collingwood.ca/recreation).
- **adapted_inclusive_recreation — PRESENT** (Centennial Aquatic Centre accommodations, low-sensory swims; new).
- **accessible_parking_municipal — PRESENT** (free in all municipal paid lots; new).
- **snow_or_yard_assistance — NOT SETTLED.** The Collingwood sitemap (1207 locs) contains no snow-clearing page under `/community-access-mobility/roads-active-transportation/` that I fetched. Flagged as an open thread; the sitemap grep surfaced no snow-assistance URL.
- **camp_subsidy — PARTIALLY SETTLED.** The Affordable Recreation Program explicitly covers "**Museum day-camps**" — so a camp subsidy route exists inside the carried program. No separate camp inclusion-support page was found in the 1207-URL sitemap. Method: SITEMAP + FULLTEXT.
- **Town accessibility page is facilities-and-policy only** — a detailed per-building accessibility-feature inventory (Town Hall, Business Development Centre, Curling Club, Eddie Bush Memorial Arena, Central Park Arena, The Station, Public Library) plus plans and the Accessibility Advisory Committee. Two items worth noting even though they are amenities, not programs: Town Hall — "**A manual wheelchair and a transfer chair are available**"; Eddie Bush Memorial Arena — "**Companion seating available**". Also: "A few of the universal activities offered in Collingwood include **sledge hockey**, curling, golfing, swimming, trail use and special events" — sledge hockey is named but no delivering organisation or intake is given. URL: https://www.collingwood.ca/community-access-mobility/accessibility — LOADED-OK 200.

## Wasaga Beach
- **recreation_fee_subsidy — VERIFIED ABSENT.** The Recreation page offers only generic language: "Explore recreation programs for all ages and abilities… **Designed to be inclusive and affordable**" with four children (Registered Programs, Drop-in Programs, Passive Recreation, Youth Centre) and a Seniors Active Living Centre — **no** fee assistance, subsidy or financial-assistance instrument. Method: SITEMAP (388 locs) + FULLTEXT. URL: https://www.wasagabeach.com/programs-services/recreation/ — LOADED-OK 200.
- **adapted_inclusive_recreation — VERIFIED ABSENT as programming; PRESENT as beach infrastructure.** The recreation pages use only "all ages and abilities" boilerplate; there is no inclusion worker, adapted programme or support-person provision at Wasaga rec facilities. The real accessibility investment is the beach Mobi-Mats/Mobi-Chairs (Section 1). Method: FULLTEXT + SITEMAP.
- **camp_subsidy — VERIFIED ABSENT.** Method: SITEMAP enumeration of all 388 URLs — Wasaga Beach publishes no municipal camp page at all.
- **snow_or_yard_assistance — VERIFIED ABSENT (SOURCE-STATEMENT).** "**The town does not have a driveway windrow removal program and will not return to clear the snow from your driveway.**" The Town's only answer for people who cannot shovel is informal: "**Be a good neighbour. Help those who may not be able to shovel their driveways and walkways. Become a Snow Angel.**" — again a volunteer encouragement, not a requestable service. Method: FULLTEXT. URL: https://www.wasagabeach.com/programs-services/roads/ — LOADED-OK 200.
- **accessible_parking_municipal — VERIFIED ABSENT (no free/exempt beach parking for APP holders).** This is a notable negative given the brief specifically asked. The full published fee schedule — "**Beach Area Parking Lots $6.00 per hour (2-hour minimum) … $35.00 daily maximum** (includes Municipal Picnic Area, Dunkerron Lot, Nancy Street Lot, and Fourth Street Lot) · **Premium Beach Area Parking Lots** … **$40.00 daily maximum** (includes Playland, First Street Lot, Third Street Lot, and Spruce Lot) · Main Street Lot $6.00/hr, $30.00 daily max · Town Hall Lot $10.00/day · On Street Pay & Display $2.00 first 30 min · **Annual Parking Passes FREE for residents, $150.00 for non-residents**" — contains **no** accessible-permit exemption. The only accessible-parking mention in the entire by-law fine table is punitive: "**Section 3.4 Park in designated accessible parking space $385.00**". Method: FULLTEXT. URL: https://www.wasagabeach.com/programs-services/parking/ — LOADED-OK 200. **Contrast this with Innisfil and Collingwood, which both do exempt APP holders — a genuine cross-town difference worth surfacing to caregivers.**
- **grants/rebates — VERIFIED ABSENT of anything disability-related.** The Grants & Rebates page carries only a **Facade Improvement Program** for commercial property owners and reduced-rate facility rentals. Method: FULLTEXT. URL: https://www.wasagabeach.com/programs-services/grants-rebates/ — LOADED-OK 200.
- **The Wasaga accessibility page's "Accessibility and Assistance Programs" block lists only programs we already carry, plus one we did not:** Home & Vehicle Modification Program (March of Dimes Canada, **1.877.369.4867**, hvmp@marchofdimes.ca) · Senior Homeowners Property Tax Grant ($500/yr, 65+, out of population) · federal EnAbling Accessibility Fund · CRA Income Tax Act s.20(1)(qq) business deduction · **Breaking Down Barriers** ← the new one. URL: https://www.wasagabeach.com/our-organization/accessibility/ — LOADED-OK 200.

---
# SECTION 3 — HUNT RECORD

## Discovery infrastructure (the cheap layer — zero WebSearch spend)
### WordPress REST probe `/wp-json/wp/v2/pages?per_page=1`, all 8 domains
townofbwg.com **404** · innisfil.ca **403** · newtecumseth.ca **200 (IS WordPress)** · adjtos.ca **200 (IS WordPress)** · essatownship.on.ca **404** · clearview.ca **404** · collingwood.ca **404** · wasagabeach.com **404**

### Sitemap probe (sitemap.xml / sitemap_index.xml / page-sitemap.xml / sitemap-index.xml)
- townofbwg.com — **all four 404** → recovered via the HTML index at **`/sitemap` (200)**, 365 paths. *This was the single most valuable recovery in the sweep; BWG turned out to be the richest town.*
- innisfil.ca — sitemap.xml **200**, **482 locs** (Drupal simple_sitemap)
- essatownship.on.ca — sitemap.xml **200**, **205 locs**
- clearview.ca — sitemap.xml **200**, **702 locs** (Drupal simple_sitemap)
- collingwood.ca — sitemap.xml **200**, **1207 locs** (Drupal simple_sitemap)
- wasagabeach.com — sitemap.xml **200**, **388 locs** (Govstack)
- Also 404 on townofbwg.com: sitemaps.xml, sitemap.aspx, sitemap.txt, Sitemap.xml, wp-sitemap.xml, en/sitemap.xml, site-map

### WordPress REST page enumeration (full page lists, no search budget)
- newtecumseth.ca — **96 pages** enumerated → surfaced `/live-here/recreation/registered-programs/inclusion-services/`
- adjtos.ca — **91 pages** enumerated → surfaced `/recreation-reimbursement-form/`
- breakingdownbarriers.ca — **32 pages** enumerated → full programme list
- adjtos.ca `/wp-json/wp/v2/search?search=reimburse` and `/wp-json/wp/v2/media?search=recreation` → located the Council policy PDFs

**Total URLs enumerated across all sites: ~2,984 (sitemaps) + 365 (BWG HTML index) + 219 (WP REST) = ~3,568 — all at zero WebSearch cost.**

## Every page fetched (HTTP status recorded)
**Innisfil (all 200):** /community-recreation/accessibility-inclusion (policy only, NO programs) · /community-recreation/recreation-wellness-programs/registered-programs/fee-assistance-program (F.A.I.R. figures) · /resident-services/transportation-parking/transit (PSW free, WAV, Fair Transit) · /community-recreation/recreation-wellness-programs/camps (A.I.R.) · /resident-services/roads-sidewalks/snow-clearing (explicit absence) · /resident-services/transportation-parking/parking (free APP parking)
**Essa (all 200):** /council-administration/accessibility/ (policy only) · /living-in-essa/transit/ (LINX pointer) · /play-explore/recreation-programs-events/camp-programs/ (nothing) · /living-in-essa/roads-and-sidewalks/snow-removal/ (nothing) · /living-in-essa/parking/ (nothing)
**Clearview (all 200):** /accessibility · /government-committees/accessibility · /municipal-services/public-transit (fares, TransitPLUS, LTRT transit study) · /parks-culture-recreation/recreation-leisure · /municipal-services/parks-recreation-culture
**Collingwood (all 200):** /community-access-mobility/accessibility · /community-access-mobility/public-transit (support person free) · /recreation (Affordable Recreation live) · /recreation/aquatics (adapted aquatics) · /parking/waterfront-parking (free APP parking) · /health-well-being/well-being-inclusion · /health-well-being/well-being-inclusion/community-health-programs
**Wasaga Beach (all 200):** /our-organization/accessibility/ (**the productive page — led to Breaking Down Barriers AND Mobi-Chairs**) · /programs-services/beaches/ (Mobi-Mats by beach area) · /programs-services/recreation/ (nothing) · /programs-services/transit/ (support person free w/ eligibility; companions pay) · /programs-services/parking/ (no APP exemption) · /programs-services/grants-rebates/ (nothing) · /programs-services/roads/ (explicit snow absence) · /our-organization/boards-committees/accessibility-advisory-committee/ · /news/posts/town-of-wasaga-beach-rallies-to-make-the-worldslongestfreshwaterbeach-more-accessible/ (**dated Feb 27, 2025 — the Mobi-Chair counts**)
**New Tecumseth (all 200):** /live-here/recreation/registered-programs/inclusion-services/ · /about/accessibility/ (policy only) · /live-here/services/community-transportation-program/ (already carried) · /live-here/recreation/registered-programs/camps/ · /live-here/recreation/membership-and-passes/ · /live-here/community-services/ · /live-here/roads/ (**explicit disability snow absence**)
**Adjala-Tosorontio (all 200):** /recreation-reimbursement-form/ · /municipal-government/accessibility/ (policy only) · /community/community-service-and-support/ (empty stub) · /recreation-and-culture/activity-and-recreation-programs/ (empty stub) · /community/winter-controls/ · /community/parking-roads-and-sidewalks/ · **PDF** /wp-content/uploads/2025/08/FIN-2025-008_-Recreation-Reimbursement-Policy.pdf (793 KB, 4 pages, extracted locally with pypdf)
**BWG (all 200):** /sitemap (HTML index) · /recreation-culture/bwg-leisure-centre/accessibility-inclusion-and-adapted-programs/ · /recreation-culture/bwg-leisure-centre/recreation-programs-and-camps/inclusion-and-support-services/ · /living-in-bwg/roads-and-transit/snow-clearing/snow-angels/ · /living-in-bwg/parking/accessible-parking/ · /living-in-bwg/roads-and-transit/transit/accessibility/ · /living-in-bwg/roads-and-transit/transit/fares-and-easypass/ · /town-hall/accessibility/inclusion-and-accessible-services/ · /town-hall/accessibility/accessible-resources/ · /living-in-bwg/property-taxes/tax-incentives-and-rebate-programs/ · /recreation-culture/bwg-leisure-centre/fitness/time-together-in-movement-and-exercise/ · /recreation-culture/bwg-leisure-centre/recreation-programs-and-camps/camps/ · /recreation-culture/bwg-leisure-centre/swimming/admission-policy/
**Breaking Down Barriers (all 200):** / · /programs-and-services/ · /programs-and-services/direct-funding/ · /programs-and-services/independent-living-skills/ · /programs-and-services/resources-and-supports/ · WP REST page list · domain probe (breakingdownbarriers.ca **200**; bdbarriers.ca **000 / does not resolve**)

## Blocks encountered and how I got round them
1. **innisfil.ca WordPress REST → 403.** Worked around with sitemap.xml (200, 482 locs). No loss.
2. **townofbwg.com → no sitemap.xml, no WP REST, and `/robots.txt` returns an HTML 404 page titled "Page Not Found | City of Sandbox".** Worked around with the HTML site index at `/sitemap` (200), extracting 365 hrefs. **This unlocked the richest town in the sweep** — a fetch-only agent that stopped at the 404s would have reported BWG as thin.
3. **Adjala-Tosorontio `/recreation-and-culture/activity-and-recreation-programs/` and `/community/community-service-and-support/` → curl returned ~3,040 chars of nav only.** Per the brief's rule I treated this as a possible block, not a thin page, and escalated to **Chrome MCP**. Browser `document.body.textContent` returned **31,800** and **39,596** chars respectively — confirming the pages ARE JS-rendered and my fetch was incomplete. Structured extraction of headings/paragraphs then showed both are genuinely **empty stubs** (only newsletter/contact-form/election chrome). **The absence is therefore browser-verified, not fetch-assumed.**
4. **Chrome `javascript_tool` raw text dumps were intercepted by a "[BLOCKED: Cookie/query string data]" safety filter.** Worked around by extracting *structured* DOM data instead (heading lists, paragraph arrays, element counts), which passed cleanly and gave a sounder answer than a raw dump would have.
5. **Adjala reimbursement policy lived only in a Council-report PDF.** Located via WP REST `/search` and `/media`, downloaded, and extracted locally with **pypdf** (4 pages).
6. **Innisfil "Fair Transit Program Application" and Collingwood "Affordable Recreation Policy Overview / Application Form" PDFs — NOT loaded.** The link targets did not survive tag-stripping. These are the two places where a disability hook could still be hiding. **This is the top follow-up.**

## Open threads (honest gaps)
- **Innisfil Fair Transit Program Application PDF** — does it carry an ODSP/disability stream? Determines whether the Fair Transit row is shippable.
- **Collingwood Affordable Recreation Policy Overview PDF + Application Form PDF** — same question for a program we already carry.
- **Innisfil property_tax_relief_disability** — the property-taxes pages were enumerated but not fetched.
- **Collingwood snow_or_yard_assistance** — no snow page located in the 1207-URL sitemap; not positively settled.
- **Wasaga Mobi-chair booking route** — exists (4 chairs) but no published way to borrow one. Worth a phone call to 705.429.3844 before shipping.
- **TransitPLUS companion-fare contradiction** — Collingwood says "Companions and Service Animals ride free"; Wasaga Beach says "All companions must each pay the same one way fare as the customer" and only a confirmed support person is free. One of the two Town pages is wrong.
- **Clearview transit routes changed Spring 2026** per the LTRT study and the Dec 8, 2025 Council direction — freshness flag on anything referencing Clearview transit geography.
- **BWG pages fetched but not yet mined:** /town-hall/accessibility/inclusion-and-accessible-services/, /town-hall/accessibility/accessible-resources/, /living-in-bwg/property-taxes/tax-incentives-and-rebate-programs/, /recreation-culture/bwg-leisure-centre/fitness/time-together-in-movement-and-exercise/ (TIME looks like a clinical/adapted exercise programme — likely a further find), /recreation-culture/bwg-leisure-centre/fitness/rehabilitation-programs/, /recreation-culture/bwg-leisure-centre/fitness/fitness-for-breath/, /recreation-culture/bwg-leisure-centre/swimming/admission-policy/.

## Budget
- **Approximate tool calls: 40.**
- **WebSearch calls used: 0.** The entire sweep ran on direct URL probing, sitemaps, WordPress REST, one HTML site index, one PDF extraction and one browser escalation.
- `ran out of search: no`
