# W1 Durham — modality 01_municipal — Municipality of Clarington + City of Oshawa

FINDER output. Two lower-tier municipalities of the Regional Municipality of Durham, swept
separately. Every URL below was fetched first-party with `curl --compressed` and verified by
reading its BODY; PDFs were downloaded and extracted with `pypdf`. Duplicate check: `grep -i`
against `data/local_resources.csv` and `data/programs.csv` returns **0 hits for "clarington"
and 0 for "oshawa"** — nothing in this file is already carried. (`Access 2` is carried as
`prog_access2`; `CELA` as `loc_cela` — the municipal/library rows below are the *local* delivery,
not those national rows.)

---

# PART 1 — MUNICIPALITY OF CLARINGTON

### Fee Assistance Program (FAP) — Clarington Community Services
- **What it is:** A recreation fee credit of $300 (or $200) per person per year toward Clarington registered activities or memberships.
- **Who runs it:** Municipality of Clarington, Community Services Department — municipal.
- **Which municipality:** Municipality of Clarington only.
- **Catchment:** "Clarington families and individuals."
- **Disability hook:** eligibility list includes "Receive Ontario Disability Support Program income support" as a standalone qualifying route (alongside Ontario Works, LICO, and CUAET). ODSP monthly statement (with statement of deposit and address) is accepted proof; **must be from the current month.**
- **Ages:** not restricted — "families and individuals"; all household members must be listed on the application, with an opt-out box per person.
- **Cost / value:** "The Fee Assistance Program provides a **$300 credit per person** toward Community Services registered activities or memberships. Those **within 25 per cent of Low Income Cut-Off (LICO) rates receive $200 credit per person**." Credit valid one calendar year from approval date; non-transferable; does not carry over; does not cover materials/supplies costs.
- **Published LICO table (after-tax household income, current dollars):** 1 person $22,361 · 2 $27,214 · 3 $33,888 · 4 $42,278 · 5 $48,142 · 6 $53,390 · 7+ $58,639.
- **How to apply:** online application form + supporting docs (proof of income: GST/HST credit notice, CCB/OCB, OW statement, **ODSP statement**, or CUAET; proof of residency: ON driver's licence, utility bill, ON photo card, property tax bill, insurance policy, mortgage/lease). **"Applications must be submitted and approved BEFORE registering"** — "FAP cannot be applied retroactively, and refunds are not issued for registrations completed prior to approval." Allow **at least 15 business days**. Hardcopy on request at 905-623-3379.
- **URLs:** parent `https://www.clarington.net/parks-and-recreation/financial-assistance/` — **LOADED-OK** (200, 99KB, content read).
- **Contact:** 905-623-3379 (also ext. 2590 for financial assistance generally); **subsidy@clarington.net**; Municipal Administrative Centre, 40 Temperance Street, Bowmanville ON L1C 3A6; TTY 1-844-790-1599.
- **Currency evidence:** page renders the *current* LICO table and the live application link; site footer "© 2026 Municipality of Clarington"; sitemap lastmod for the site root 2026-08-12.
- **Confidence:** HIGH — read verbatim off the municipality's own page.
- **Modality + provenance:** 01_municipal; found via `clarington.net/sitemap.xml` enumeration (752 URLs), not search.
- **Already carried?** No — `grep -i clarington data/*.csv` = 0.

### Inclusion Membership Discount — Clarington
- **What it is:** A permanent reduced rate on Clarington fitness facility memberships for people with a disability.
- **Who runs it:** Municipality of Clarington, Community Services — municipal.
- **Which municipality:** Clarington only.
- **Catchment:** Clarington recreation facilities (Alan Strike Aquatic & Squash Centre, Courtice Community Complex, Diane Hamre Recreation Complex, Garnet B. Rickard Recreation Complex, South Courtice Arena).
- **Disability hook (quoted):** "The Inclusion Membership Discount aims to increase recreation opportunities for individuals with **permanent or temporary disabilities** by providing a reduced fee for fitness facility memberships." / "If you meet the age criteria for a fitness facility membership and have a permanent or temporary disability, you are eligible to apply."
- **Ages:** "**Adults (18+ years)** with a disability … at the 'senior rate'"; "**Youth (13 to 17 years)** and **seniors (55+ years)** with a disability … 20 per cent discount." Note this is a programme open to 18+ **and** 13–17 — squarely in the 0–65 population; the 55+ line is an additional tier, not a gate.
- **Cost / value:** adults 18+ pay the senior rate, "**currently 50 per cent off the adult rate**"; youth 13–17 and seniors 55+ get **20 per cent off**. Annual membership, any term.
- **Renewal:** "Approved applicants with a **permanent disability are eligible to access the discounts indefinitely. There is no re-application process.** Those with a **temporary disability need to apply annually.**"
- **How to apply:** "Inclusion Membership Discount Form (PDF)" linked from the page; submit to Community Services.
- **URLs:** `https://www.clarington.net/parks-and-recreation/accessible-recreation/inclusion-membership-discount/` — **LOADED-OK**; parent `https://www.clarington.net/parks-and-recreation/accessible-recreation/` — **LOADED-OK**; also cross-linked from `/parks-and-recreation/financial-assistance/`.
- **Contact:** 905-623-3379; inclusionservices@clarington.net (Inclusion Services); 40 Temperance St, Bowmanville.
- **Currency evidence:** live page in the 2026 sitemap; "currently 50 per cent off" phrasing is the municipality's own current framing.
- **Confidence:** HIGH.
- **Modality + provenance:** 01_municipal; sitemap enumeration.
- **Already carried?** No.

### Inclusion Services — Inclusion Support + Inclusion Programs (Clarington)
- **What it is:** Staffed support inside Clarington's registered programs and camps for participants with disabilities, plus separate disability-specific "Inclusion Programs."
- **Who runs it:** Municipality of Clarington, Community Services — municipal.
- **Which municipality:** Clarington only.
- **Catchment:** Clarington registered recreation programs, swimming lessons, fitness classes, and camps.
- **Disability hook (quoted):** "we try to accommodate individuals with various special needs, including **intellectual or physical disabilities, behavioural challenges, vision and hearing impairments or medical conditions** that prevent participation in a program or service without additional support."
- **Ages:** children through adult (registered programs and camps); camps are organised by school grade.
- **Cost / value:** **free.** "Participants with approved support requests will receive support from Inclusion Staff **at no extra cost**." External support workers also free of charge.
- **What Inclusion Staff DO provide:** adapting activities/instructions; redirection for safety; sensory/emotional/body breaks. "In programs **over three hours in length**, inclusion staff can also provide support with **some aspects of personal care and activities of daily living**." Certified in Standard First Aid + CPR C, AED, HIGH FIVE, Behaviour Management Systems.
- **What they DON'T:** "They are typically students and **do not provide the same level of support as behaviour therapists or educational assistants**. Inclusion staff do not provide **medical, therapeutic, or one-to-one behavioural support.**"
- **Not guaranteed:** "Support is offered on a **first-come, first-served basis** … By registering for Inclusion Support, you are **submitting a support request, and support is not guaranteed**." Camps use a **waitlist**; a shared-support model is common — "registration in an inclusion support program does not guarantee that your child will receive one-on-one support."
- **Drop-in:** "**We do not provide Inclusion Staff Support in our drop-in programs.** Participants who need support for these programs may attend with their own support person at no additional cost."
- **How to apply — the trap worth carrying:** you must **register for a separate "Inclusion Support" activity**, seasonally coded (e.g. "Inclusion Support - Spring 2026"), at `www.clarington.net/InclusionSupport`, **in addition to registering for the program itself**. For camps you register in the Inclusion Support activity for the camp, **not the camp itself**. **Inclusion Support activities for camps close two weeks before the program start date.** A reserved waitlist spot must be converted **in person at a recreation facility — not online or by phone**.
- **Disclosure warning (quoted):** "Families who **fail to disclose a participant's needs before registration may be required to withdraw** from the program. Clarington's refund policy will apply."
- **External Support Workers (separate, always available):** "Participants who require a personal support worker … can bring their own personal support worker **at no cost**." Must be **16+**; for children's programs longer than three hours must provide a **CPIC with vulnerable sector screening**; must complete the **External Support Worker Release Form** emailed to inclusionservices@clarington.net **before the program starts**; "Participants will not be allowed to enter without their support person."
- **URLs:** `https://www.clarington.net/parks-and-recreation/accessible-recreation/inclusion-services/` — **LOADED-OK**; `https://www.clarington.net/parks-and-recreation/accessible-recreation/` (External Support Workers section) — **LOADED-OK**; `https://www.clarington.net/parks-and-recreation/clarington-camps/` — **LOADED-OK**.
- **Contact:** **inclusionservices@clarington.net**; camp hotline 905-623-3379 ext. 2565; daycamps@clarington.net.
- **Currency evidence:** page names "**spring 2026**" and the 2026 Summer Camp Booklet — live for the current programme year.
- **Confidence:** HIGH.
- **Modality + provenance:** 01_municipal; sitemap enumeration.
- **Already carried?** No.

### Camp readiness gate — Clarington ("camp-ready" criteria)
- **What it is:** Published participation criteria that decide whether a child can attend Clarington camp at all, with or without support. Not a benefit — but it is the operational fact a caregiver needs.
- **Who runs it / where:** Municipality of Clarington — `https://www.clarington.net/parks-and-recreation/clarington-camps/` **LOADED-OK**.
- **Criteria (quoted, abridged):** camp-ready means able to "follow directions and instructions given to a large group"; "independently participate"; "**independently use public washroom facilities**"; "remain in an enclosed location and/or **respect a closed door**"; "reliably communicate their wants and needs"; participate safely.
- **Route if not met:** "If a participant requires assistance with one or more of the camp-ready criteria above, please see our Inclusion Services webpage … There is limited availability for support requests … **Support persons and external personal support workers are also welcome** in our registered programs, drop-in activities, and camps."
- **Confidence:** HIGH. **Already carried?** No.

### Access 2 card acceptance + free support-person admission — Clarington
- **What it is:** Clarington formally accepts the Easter Seals Access 2 card so a support person gets in free; and — critically — free support-person admission does **not** require the card.
- **Who runs it:** Municipality of Clarington — municipal. (Card itself is Easter Seals Canada, national.)
- **Which municipality:** Clarington only.
- **Catchment (quoted):** the card "can be used at **all Municipal recreational facilities and community buildings**."
- **Disability hook (quoted, both sentences):** "**Access 2 card holders can have a support person attend these activities with them, free of charge** — simply show your card to gain entry." AND "**People with disabilities who do not have an Access 2 card can still bring a support person with them, free of charge, however, those who have it will not have to disclose any additional information** when accessing the facilities."
- **Ages:** not restricted.
- **Cost / value:** free admission for the support person. The card itself is "$30 for the 5-year option."
- **How to apply:** show the card; or simply attend with a support person.
- **URLs:** `https://www.clarington.net/news/posts/clarington-is-now-accepting-access-2-cards/` — **LOADED-OK**, dated **Dec 02, 2024**, Community News.
- **⚠ Currency caveat:** the Access-2 wording lives in a **2024 news post**. The *current* `/parks-and-recreation/accessible-recreation/` page does **not** repeat the Access 2 sentence; it independently confirms the underlying entitlement ("can bring their own personal support worker **at no cost**"), and `/parks-and-recreation/swimming/adapted-swim/` says "**Caregivers and support workers who attend a swim to assist individuals with special needs will be permitted entry at no charge.**" So the *substance* is corroborated on live pages; the *Access 2 card* acceptance rests on the news post alone. Worth a phone confirm before it is stated as current policy.
- **Confidence:** MEDIUM-HIGH (substance HIGH; the card-specific mechanism MEDIUM on currency).
- **Already carried?** The national Access 2 card is carried as `prog_access2`. Clarington's municipal acceptance is NOT carried.

### Adapted Swim + accessible aquatics — Diane Hamre Recreation Complex (Clarington)
- **What it is:** Dedicated adapted swim times plus a pool with a transfer lift and a large private accessible change room.
- **Who runs it:** Municipality of Clarington — municipal.
- **Which municipality:** Clarington (Newcastle — Diane Hamre Recreation Complex, 1780 Rudell Road).
- **Disability hook (quoted):** "We offer recreational swimming that is **open to people with physical or developmental disabilities along with a caregiver**. We also offer **adapted swims at Diane Hamre Recreation Complex from September to June**."
- **Cost / value:** "**Caregivers and support workers who attend a swim to assist individuals with special needs will be permitted entry at no charge.**"
- **Facility detail (quoted):** "Diane Hamre Recreation Complex is equipped with a **large private, accessible change room, washroom and shower. A transfer lift is also available** at this location to help transfer swimmers into the pool safely."
- **How to find times:** "View the swim schedule to view adapted swim times or call the facility at 905-623-3379."
- **URLs:** `https://www.clarington.net/parks-and-recreation/swimming/adapted-swim/` — **LOADED-OK**.
- **Confidence:** HIGH. **Already carried?** No.

### Snow Clearing Program for Seniors and Persons with Disabilities — Clarington
- **What it is:** Paid municipal clearing of the sidewalk fronting your home plus the driveway windrow, for seniors 65+ or residents with a certified disability.
- **Who runs it:** Municipality of Clarington, Community Services (application) + Public Works (delivery) — municipal.
- **Which municipality:** Clarington only.
- **Catchment (quoted):** "single-family dwelling **in an urban residential area that fronts onto a municipal street**." Explicitly excludes businesses, farms, condominiums, vacant properties or vacant land.
- **Disability hook (quoted):** eligible are Clarington residents who "Have a **disability certified by a licensed medical doctor**, and have **no able-bodied people under the age of 65 living in their home**. A doctor's certificate must be provided **specifying the applicant cannot clear snow**. Applicants with a **temporary disability must provide a doctor's certificate each enrollment year**." (The 65+ route is the parallel arm — this is a "65+ **OR** disability" programme, so it is in scope.)
- **Ages:** no lower age bound stated for the disability arm; the household test is the binding one.
- **Cost / value:** "The program fee for the **2025-26 winter season is $105.99 (HST included)**."
- **Service trigger:** sidewalks — "initiated **within 24 hours** after the snow has stopped falling and only when there is **more than 7.5 centimetres**"; windrow — "after Clarington's plows have finished clearing municipal roads and only when there is **more than 15 centimetres**", cleared "up to **three feet of driveway apron** adjacent to the road", never "more than one metre (three feet) into the driveway apron."
- **⚠ No salt:** "The program does **not** provide any sand or salt application other than at the snow clearing time." (Contrast Oshawa, which salts.)
- **How to apply:** "The application period is open from **September 8 to October 31, 2025**." Returning customers can apply and pay online through an existing **Be Active** account — **"the online application process is not available to customers with a temporary disability."** New customers and **all** temporary-disability customers **must attend in person** at Alan Strike Aquatic and Squash Centre, Courtice Community Complex, Diane Hamre Recreation Complex, Garnet B. Rickard Recreation Complex, or South Courtice Arena. **"You cannot register at the Municipal Administrative Centre (Town Hall)."** Call 905-623-3379 first to confirm staff are on site.
- **URLs:** `https://www.clarington.net/community-and-people/roads-and-transportation/sidewalk-snow-removal/snow-clearing-program-for-seniors-and-persons-with-disabilities/` — **LOADED-OK**.
- **Contact:** application/eligibility **communityservices@clarington.net** or 905-623-3379; service questions **operations@clarington.net** or 905-623-3379 ext. 2661.
- **Currency evidence:** the live page still names the **2025-26** season and the Sept 8 – Oct 31 **2025** window. As of today (2026-08-21) the 2026-27 window and fee have **not yet been posted** — expect a refresh in early September 2026. Flag for the freshness pass.
- **Confidence:** HIGH on the 2025-26 facts; MEDIUM that the fee is unchanged for 2026-27.
- **Already carried?** No.

### Mobility device charging stations — Clarington (15 locations)
- **What it is:** Free public charging points for scooters, wheelchairs and other mobility devices.
- **Who runs it:** Municipality of Clarington — municipal.
- **Disability hook (quoted):** "Clarington has installed mobility charging stations at 15 locations across the community **to support people using scooters, wheelchairs and other mobility devices** to get around."
- **Cost:** free, no application.
- **Locations (published, verbatim list):** Outdoor — Port Darlington East Beach Park (54 East Beach Rd, Bowmanville) · Guildwood Park (180 Guildwood Dr, Bowmanville) · Clarington Fields (2375 Baseline Rd W, Bowmanville) · Bond Head Parkette gazebo (5 Boulton St, Newcastle) · Orono Park near the splash pad (61 Princess St, Orono) · Orono Town Hall (5315 Main St, Orono) · Harry Gay Neighbourhood Park (179 Harry Gay Dr, Courtice). Indoor — Courtice Community Complex (2950 Courtice Rd) · South Courtice Arena (1595 Prestonvale Rd) · Diane Hamre Recreation Complex (1780 Rudell Rd, Newcastle) · Bowmanville Older Adult Association (26 Beech Ave) · Clarington Public Library Bowmanville Branch (163 Church St) · Garnet B. Rickard Recreation Complex, west entrance on Pad A (2440 Durham Regional Hwy 2) · Newcastle Public Library (150 King Ave E) · Newcastle Memorial Arena (103 Caroline St W).
- **URLs:** `https://www.clarington.net/parks-and-recreation/accessible-recreation/` — **LOADED-OK**.
- **Confidence:** HIGH. **Modality:** 01_municipal, sitemap. **Already carried?** No. *(This is an unusually concrete, genuinely useful row — a powerchair user planning a day out.)*

### GoHere Washroom Access Program — Clarington municipal participation
- **What it is:** Clarington's public washrooms are listed in the Crohn's and Colitis Canada GoHere app so someone with urgent bowel needs can find a washroom.
- **Who runs it:** Municipality of Clarington in partnership with GoHere (charity programme, municipal participation).
- **Disability hook (quoted):** "The GoHere program focuses on helping individuals who face **incontinence challenges – including those with Crohn's and colitis** as well as others."
- **Cost:** "The app is free."
- **Participating Clarington sites (published):** Alan Strike Aquatic and Squash Centre · Courtice Community Complex · Diane Hamre Recreation Complex · Garnet B. Rickard Recreation Complex · South Courtice Arena · Municipal Administrative Centre (Town Hall) · Clarington Library, Museums and Archives (Bowmanville, Courtice, Newcastle, Orono branches) · Sarah Jane Williams Heritage Centre.
- **URLs:** `https://www.clarington.net/community-and-people/accessibility/` — **LOADED-OK**.
- **Confidence:** HIGH. **Already carried?** No.

### ASL + 240-language translation for municipal customer service — Clarington
- **What it is:** On-demand interpretation, including **American Sign Language**, for anyone dealing with the municipality in person or by phone.
- **Disability hook (quoted):** "Clarington has implemented a language translation system, **which supports American Sign Language (ASL)** … Staff can access this translation service using a toll-free number and a **video-on-demand app, which supports ASL translation, for in-person customer service**. Staff will also be able to use a conferencing feature during phone inquiries."
- **Cost:** free to the resident.
- **URLs:** `https://www.clarington.net/community-and-people/accessibility/` — **LOADED-OK**.
- **Also on that page:** alternate-format documents on request (accessibility@clarington.net, 905-623-3379 ext. 2131, TTY 1-844-790-1599); Multi-Year Accessibility Plan (PDF) with annual status reports 2014–2025; Accessibility Advisory Committee; a Service Animals guidance section; and a "Resources" block that itself routes out to **Durham Region Transit Access Pass and Transit Assistance Program**, **Hidden Disabilities Sunflower Program**, **Home and Vehicle Modification Program**, and the **Think Ahead Program**.
- **Confidence:** HIGH. **Already carried?** No.

### Treat Accessibly lawn-sign pickup — Clarington
- **What it is:** Free accessible-trick-or-treating lawn signs, distributed through Clarington library branches.
- **Disability hook:** the initiative exists so children with disabilities can trick-or-treat; guidance covers mobility, communication differences, non-edible treats, strobe/noise sensitivity, and older-looking trick-or-treaters.
- **Cost / route:** "residents can pick up a lawn sign … at **any Clarington Library branch from October 21 to October 31 while supplies last**."
- **URLs:** `https://www.clarington.net/community-and-people/accessibility/` — **LOADED-OK**.
- **Confidence:** HIGH (seasonal). **Already carried?** No. *(Low dollar value; include only if the pool wants seasonal community-inclusion rows.)*

### Community Improvement Plan — Accessibility Grant Program (Clarington) — ⚠ LIKELY OUT OF SCOPE
- **What it is:** A 50%-to-$10,000 grant for **accessibility improvements to commercial buildings** in downtown Bowmanville, Newcastle and Orono.
- **Who runs it:** Municipality of Clarington, Planning and Development — municipal.
- **Eligibility (quoted):** "Assisting **business and property owners** with the cost of providing accessibility improvements." Applicant must be "a business owner or property owner in one of Clarington's historic downtown cores."
- **Value:** "a subsidy equivalent to **50 per cent** of the amount to a **maximum of $10,000**", available in the **Bowmanville, Newcastle and Orono** CIPs (three separate streams). Courtice CIP is **under review — "Applications for the grant program are not being accepted at this time."**
- **Route:** online CIP application; two-to-four-week internal review; conditional approval letter; applicant pays in full then submits receipts; two-to-four-week final review + inspection.
- **URLs:** `https://www.clarington.net/planning-and-development/community-improvement-grants/` — **LOADED-OK**.
- **Contact:** ecdev@clarington.net; Laura Knox, Economic Development Coordinator; Sarah Allin, Principal Planner, sallin@clarington.net, 905-623-3379 ext. 2419 (Courtice).
- **Scope call:** **Recommend EXCLUDE as a Layer 1 row** — it is business-facing, not family-facing, and the brief excludes private businesses. **Record as routing knowledge**: a caregiver who runs a small business, or who wants a local shop made accessible, has a real lever here. There is **no residential ramp or home-accessibility renovation grant in Clarington** (see absences).
- **Confidence:** HIGH on the facts, HIGH on the scope call.
- **Already carried?** No.

### Clarington Library, Museums & Archives (CLMA / cplma.ca) — Good Neighbours home delivery
- **What it is:** The library selects and checks out materials for someone who physically cannot come to a branch; a volunteer the customer nominates does the actual delivery.
- **Who runs it:** Clarington Public Library / Clarington Library, Museums & Archives — municipal library board.
- **Which municipality:** Clarington.
- **Disability hook (quoted):** "If you or someone you know is **physically unable to visit the library**, the Good Neighbours program can help!" / "**Anyone with a legitimate physical reason for not being able to come to the library is eligible** to become a Good Neighbours member."
- **Ages:** none published.
- **Cost:** free (library service).
- **⚠ The important operational grain:** "**Home delivery must be arranged by the customer. Friends, neighbours and family members make excellent volunteer drivers!**" — i.e. **CLMA does NOT itself drive the books to you.** This is materially weaker than Oshawa's VLS. Do not describe it as "home delivery by the library."
- **Also:** "CLMA also conducts **regular visits to long-term care and retirement residences** and facilities throughout Clarington" — named: White Cliffe Terraces, Seasons Retirement Community, Bowmanville Creek Retirement Residence (list continues on the page).
- **How to apply:** call **Information Services 905-623-7322 ext. 2712**, or complete the registration form and bring it to any branch or email **hello@cplma.ca**. Staff then run a brief reading-preference interview.
- **URLs:** `https://www.cplma.ca/programs-services/good-neighbours/` — **LOADED-OK**. ⚠ **Domain change worth recording:** `https://clarington-library.on.ca/sitemap.xml` **301-redirects to `https://www.cplma.ca/sitemap.xml`**; `www.clarington-library.on.ca/sitemap_index.xml` returns **404**. The live host is **cplma.ca**.
- **Confidence:** HIGH.
- **Already carried?** No. (Sibling rows exist for other areas — e.g. `prog_hpl_home_library_service`, `prog_brampton_library_vls`.)

### CLMA — CELA accessible-format collection + DAISY
- **Disability hook (quoted):** "Clarington Library, Museums & Archives offers access to a collection of **over 500,000 books, magazines, newspapers in a choice of accessible formats for people with a print disability** through the Centre for Equitable Library Access (CELA)."
- **Formats/devices:** digital, audio, e-text, braille; DAISY readers; "New versions of DAISY offer **Direct to Player** … books can be sent directly to an internet-enabled device."
- **Delivery:** "You can choose to download your titles, or **receive home delivery by mail**."
- **Alternate formats for library documents:** on request — **Ted Paulsen, Manager, Business Operations & Fundraising, 905-623-7322 ext. 2701**.
- **URLs:** `https://www.cplma.ca/about-us/accessibility/` — **LOADED-OK**.
- **Confidence:** HIGH. **Already carried?** CELA nationally = `loc_cela`; the CLMA local registration point is NOT carried.

### CLMA — Sensory Support Kits (borrowable)
- **What it is:** Borrowable autism sensory kits developed by Autism Canada.
- **Disability hook (quoted):** "Developed by **Autism Canada**, these sensory kits contain an assortment of items … **Tactile and sensory items can be comforting to an autistic individual.** They support their efforts to self-regulate … Offering sensory supports to those on the Autism Spectrum when they are experiencing stress can help them **avoid a sensory meltdown or a shutdown**."
- **Cost / terms:** free with a library card; **1-week loans**; holds and renewals permitted if no hold list; "In the case of loss or damages, the member's account will be billed. Inventory lists are included with each kit."
- **Contents:** library information sheet, Autism Canada booklet, noise-reducing ear covers, soft squeeze ball, and more.
- **URLs:** `https://www.cplma.ca/catalogue-collections/library-of-things/sensory-support-kits/` — **LOADED-OK**.
- **Confidence:** HIGH. **Already carried?** No. *(Sibling: `loc_innisfil_idealab` sensory room, `loc_bwg_library` autism kit.)*

---

# PART 2 — CITY OF OSHAWA

### R.A.M.P. — Recreation Access Membership Program (City of Oshawa) ★ HIGHEST-VALUE MUNICIPAL FIND IN DURHAM
- **What it is:** A free annual City recreation membership plus a 35% discount on almost everything else, for an Oshawa resident with a permanent disability — and, via Family R.A.M.P., for their spouse and children too.
- **Who runs it:** City of Oshawa, Recreation & Culture Services — municipal. Governed by Council policy **SRV-14-01 Access to Recreation Policy** (effective April 7, 2014; revised April 23, 2019).
- **Which municipality:** City of Oshawa only.
- **Catchment (quoted):** "If you are an **Oshawa resident with a permanent disability**, you may be eligible."
- **Disability hook — automatic-enrolment routes (quoted verbatim):** "Oshawa residents may qualify for **automatic enrollment** in this program if they receive: **Ontario Disability Support Program (O.D.S.P.)** · **Canadian Pension Plan (C.P.P.) Disability Support**. Or if they have a: **Canadian National Institute for the Blind (C.N.I.B.) Card** · **Access 2 Entertainment Card** · **Disability Travel Card**."
- **Fallback route (quoted):** "If you do not have one of the above-mentioned verification methods, you can complete the R.A.M.P. application form providing **two professional references**. Professional references must confirm: you have a **permanent disability**; the disability **restricts you from performing activities within the range considered normal**; the disability **cannot be eliminated by the use of a technical aid**." ⚠ "it could take **up to two weeks** before you hear back … when determining eligibility via a professional reference check." (Automatic-route approvals are done on the spot — the policy says "The Oshawa Residents 65+ and RAMP memberships are **approved directly by Recreation Information Clerks with appropriate documentation**.")
- **Ages:** adult and youth streams; **Family R.A.M.P.** covers "any **spouse or child, 17 years of age and younger**, living at the same address." No upper age cap on the individual stream.
- **Cost / value — single adult or youth (quoted):** "A **free annual Level 1 Swim, Skate and Walk Membership**." · "A **35% discount on admission fees for fitness centres**." · "A **35% discount on a Level 2 Fitness Centre or All Inclusive Membership**." · "A **35% discount on program fees for recreation and culture programs**. Certain exceptions apply."
- **Cost / value — Family R.A.M.P. (quoted, and note the narrower trigger):** "If a primary caregiver for a family qualifies for the R.A.M.P. **through O.D.S.P** any spouse or child, 17 years of age and younger, living at the same address can access the same R.A.M.P. benefits." ⚠ **Family R.A.M.P. is gated on ODSP specifically**, not on the other four proofs — that asymmetry is easy to miss and matters to a family on CPP-D.
- **What a free Level 1 membership actually buys (from the memberships page, so the value is priceable):** all leisure swims · all leisure skates (excludes Shinny Hockey) · indoor tracks at Delpark Homes Centre and the Civic Dome · drop-in sports programs at various arenas and gymnasiums · the Rec Room at the Civic Recreation Complex and the Youth Room at South Oshawa Community Centre. **The equivalent paid 12-month rate is $245.98 adult / $162.04 child-youth-student / $357.03 family (2026 rates)** — so R.A.M.P. is worth roughly **$246–$357 a year in membership alone**, before the 35% program discount.
- **Covers drop-in vs registered:** both — Level 1 covers drop-in swim/skate/track/drop-in sports; the 35% applies to **registered** recreation and culture programs and to fitness-centre **admissions**.
- **Renewal:** the policy sets eligibility at one year for the *income-tested* programs; R.A.M.P. is a permanent-disability programme approved on documentation. **Not explicitly stated as annual on the web page** — treat renewal cadence as UNSETTLED (see "could not settle").
- **How to apply:** online — **`https://forms.oshawa.ca/Recreation/Recreation-Access-Membership-Form-RAMP`**; or paper — **`https://www.oshawa.ca/media/k5zbxf4e/ramp-application-adult-youth.pdf`** (Adult/Youth) and **`https://www.oshawa.ca/media/qgfdqfbe/assistance-and-support_ramp-application-family.pdf`** (Family). "Forms are also available at recreation facilities" and may be dropped off at one.
- **Support person (quoted, same page):** "If you are a **caregiver accompanying a participant for supportive purposes, you may do so at no extra cost**. Caregivers who wish to **take part fully** in a program or amenities in a facility **are required to pay** applicable program or admission fees."
- **URLs:** parent `https://www.oshawa.ca/explore-play/recreation/assistance-and-support/` — **LOADED-OK** (200, 135KB). Priceable-value child `https://www.oshawa.ca/explore-play/recreation/memberships-and-admissions/` — **LOADED-OK**. Governing policy page `https://www.oshawa.ca/media-manager/media-pages/policy-library/access-to-recreation-policy/` — **LOADED-OK**; the policy **PDF** `https://www.oshawa.ca/media/rpfnivwk/access-to-recreation-policy.pdf` — **LOADED-OK** (200, 156KB, 6 pages, extracted with pypdf).
- **Contact:** Service Oshawa 905-436-3311; recreation facilities — Civic Recreation Complex, Delpark Homes Centre, South Oshawa Community Centre. City Hall, 50 Centre St. S., Oshawa.
- **Currency evidence:** the memberships page is stamped "**Membership Fees as of Jan 1, 2026**" and "Membership fees 2026"; the sitemap lastmod for the site root is **2026-08-10**. Policy PDF revised 2019 but still the live governing document.
- **Confidence:** HIGH — corroborated on the web page **and** in the Council-approved policy PDF, which independently states: "**RAMP members receive a free Level 1 membership, 35% discount on a Level 2 membership and a 35% discount on registration for all instructional programs.**"
- **Modality + provenance:** 01_municipal; `oshawa.ca/sitemap.xml` enumeration → assistance-and-support page → policy-library media page → PDF.
- **Already carried?** No.

### Recreation Fee Assistance Program (R.F.A.P.) — City of Oshawa
- **What it is:** An income-tested 35–50% discount on Oshawa recreation programs and Level 1/Level 2 memberships.
- **Who runs it:** City of Oshawa, Recreation & Culture Services — municipal. Policy SRV-14-01.
- **Catchment:** "**Live in Oshawa.** Proof of residency is required at the time of application through a recent utility bill, lease agreement, or government-issued identification."
- **Disability hook:** **NONE directly** — this is a pure income test. It belongs in the pool as the *companion* to R.A.M.P. (a family under LICO who does not meet the permanent-disability bar lands here) and because **R.A.M.P. and R.F.A.P. cannot be stacked** — "Discounts applied through the Recreation Fee Assistance Program **cannot be combined with any other discount**." Per the brief's rule this is generic-low-income and would be routing knowledge, not a row, **except** that a caregiver comparing it against R.A.M.P. needs the numbers.
- **Ages:** "A family is a maximum of two adult parents/guardians and their children (**17 years of age and younger**) living at the same address."
- **Eligibility (quoted):** "Have an **annual gross family income not exceeding 25% above the Low-Income Cut-Offs Chart (L.I.C.O.) threshold**. Refer to **line 15,000 (total income)** on your Notice of Assessment(s)."
- **Published LICO table — before tax, communities 100,000–499,999 inhabitants, 2025** (LICO / 25% above): 1 person $27,478 / $34,348 · 2 $34,206 / $42,758 · 3 $42,053 / $52,566 · 4 $51,058 / $63,823 · 5 $57,908 / $72,385 · 6 $65,313 / $81,641 · 7+ $72,715 / $90,894.
- **Value (quoted):** "A **50% discount** … for applicants whose annual household income is **below the L.I.C.O. threshold**." "A **35% discount** … not greater than 25% above the L.I.C.O. threshold." **Cap:** "Discounts can be applied towards **one program or membership** with a **maximum value of $150 per individual per program session**."
- **Renewal (quoted):** "Applicants are required to submit the following **on an annual basis**." Policy: "Eligibility for subsidization is good for **one year** from the date of approval."
- **How to apply:** online **`https://forms.oshawa.ca/Recreation/Recreation-Fee-Assistance-Program`**; or emailed/faxed to a Supervisor, Recreational Programs; or dropped at a recreation facility. Paper forms at recreation facilities. **"it can take up to five business days"** for a decision.
- **⚠ Discretionary override worth carrying (policy PDF only, not on the web page):** "**In exceptional situations, the Director of Recreation & Culture Services may approve the waiving of the full fee.**" That sentence exists nowhere on the public site — it is the kind of thing a caregiver in crisis should be told to ask for.
- **URLs:** `https://www.oshawa.ca/explore-play/recreation/assistance-and-support/` — **LOADED-OK**; policy PDF `https://www.oshawa.ca/media/rpfnivwk/access-to-recreation-policy.pdf` — **LOADED-OK**.
- **Confidence:** HIGH. **Already carried?** No.

### Inclusion Services — City of Oshawa (1-to-1 support at camps and registered programs)
- **What it is:** 1-to-1 inclusion support staff inside Oshawa camps and registered programs, with a published, unusually explicit list of what they can and cannot do.
- **Who runs it:** City of Oshawa, Recreation Services — municipal.
- **Which municipality:** Oshawa only.
- **Disability hook (quoted):** "we provide support that addresses **communication, behaviour and self-regulation, environmental and sensory considerations, personal care and physical accessibility**."
- **Ages:** children and youth (camps and seasonal registered programs).
- **Cost:** no fee published for inclusion support itself (the camp/program fee still applies).
- **Readiness gate (quoted, abridged):** the child must be able to "Participate in the programming **50% of the time**"; remain in the program space; "**Respect a closed door and is not a flight risk**"; participate safely at a public park, pool or splash pad; "Perform **basic activities of daily living, such as feeding, dressing and toileting independently with verbal prompts**"; communicate needs in their preferred mode; follow a one-step instruction; engage safely.
- **Supports Oshawa DOES provide (this list is a genuine differentiator — quote-worthy):** break/communication cards; choice, communication and core boards; picture exchange communication; staff who know gestures, hand-leading and basic sign language; staff experienced with **AAC devices and apps such as Proloquo2Go (participants must bring their own device/app)**; first-then boards; individualized reward systems; transition warnings and timers; alternative seating; sensory tents and dedicated break areas; fidget items and sensory bins; **noise-cancellation headphones**; visual schedules; **weighted lap pads**; a portable trampoline; adaptive equipment and program modifications; **assistance with movement and navigation for participants who use a wheelchair**; **manual transfers at a two-staff-to-one-participant ratio**; assistance changing for swimming; verbal support for bathroom routines; support with meals, snacks and hydration; "**Monitoring and responding to seizures following approved municipal and personal protocols**"; "**Assistance with the administration of medication** — a **Medication Administration Request** form must be filled out." A **Consent to Care** form is required for any of the personal-care items.
- **Supports Oshawa CANNOT provide (quoted verbatim — this is the sharpest boundary list found in Durham):** "**Diapering or changing of briefs for participants older than age 6** · **Catheterization** · **Injections, blood sugar monitoring or other diabetic related care** · **Intimate personal care, including menstrual hygiene assistance** · **Tube feeding** · **Suctioning** · **Managing self-injurious or aggressive behaviours toward others**." If any of those are needed the family must supply an external support person.
- **Residency priority (quoted):** "Due to increased demand, **City of Oshawa residents are given priority for inclusion support (1 to 1)**. Residents and non-residents of Oshawa are welcome to provide qualified external support persons." "Support is **not guaranteed** as resources are limited."
- **External support worker requirements (quoted, abridged):** 16+; "**Criminal Reference Check, including a Vulnerable Sector Check, completed within the last six months**"; "**proof of valid Standard First Aid certification**"; employed by the parent/guardian, not the City; on-site "**for the full duration of the camp day (9 a.m. to 4:30 p.m.)**, including camp lunch and any registered extended supervision. **Participants cannot join the program until their support worker has arrived**"; must accompany on daily swims, ice skating, splash pad visits and park trips; "**City of Oshawa staff cannot relieve external support workers at any point during the day.**" An **External Support Form** must be completed.
- **⚠ Camp intake is a dated pipeline, and it is NOT camp registration day (quoted):** "Families requesting inclusion support are **not required to register on camp registration day**." Steps — "Access the **Inclusion Services Camp Registration and Profile Form** — **Available March 1, 2026**" → "**Complete the Inclusion Profile Form by April 1, 2026**" → "**Receive confirmation of camp weeks with inclusion support April 30, 2026**" → "Register for camp — a City of Oshawa clerk will contact families to register for approved weeks." Caregivers list preferred weeks in priority order; the number of supported weeks is not guaranteed.
- **Seasonal programs route:** register for the program of choice **plus the seasonal inclusion code** on activeOshawa Online, and complete the Inclusion Services Camp Registration and Profile Form; the **Inclusion Coordinator** confirms.
- **Re-evaluation clause (quoted):** "The City of Oshawa **reserves the right to re-evaluate a participant's registration** if: the participant's medical, physical, or behavioural needs change over time; the participant's needs are **different from what was shared on the Participant Information Form**; or a participant **causes injury to a staff member or another participant**."
- **URLs:** `https://www.oshawa.ca/explore-play/recreation/assistance-and-support/inclusion-services/` — **LOADED-OK**; camps `https://www.oshawa.ca/explore-play/recreation/camps/` — **LOADED-OK**.
- **Currency evidence:** the page carries **2026** intake dates (March 1 / April 1 / April 30, 2026) — unambiguously current.
- **Confidence:** HIGH.
- **Already carried?** No. *(Sibling: `prog_mississauga_adapted_programs`.)*

### Low-income seniors and persons with a disability property tax rebate — City of Oshawa (Municipal Act s.319)
- **What it is:** A **$535 annual property tax grant** for an Oshawa homeowner who receives ODSP (or a 65+ homeowner on GIS).
- **Who runs it:** City of Oshawa, Taxation Services — municipal. Council policy **FNCL-20-01 "Tax Rebates, Reductions and Refunds Policy"** (effective June 22, 2020; revised December 13, 2021). Amount set by Council through **FIN-17-94**.
- **Which municipality:** Oshawa only.
- **Disability hook (quoted, web page):** "You are a low-income homeowner with a disability if: **You own your home and receive support under the Ontario Disability Support Program.**" Policy §6.6.2: "Applicant must **receive Ontario Disability Support Program (O.D.S.P.) – proof must be attached to application**."
- **Ages:** the disability arm has **no age requirement at all** — only the 65+/GIS arm is age-gated (policy §6.6.1). Squarely in the 0–65 population.
- **Cost / value:** "**The rebate amount is currently $535** as determined by Council through FIN-17-94." **It is a rebate/grant, NOT a deferral** — "If approved, **the grant is applied to your property tax account and reduces the amount of property taxes owing (cheques are not issued). One grant per household.**"
- **Occupancy test:** "**All applicants must have been occupying the property for a minimum of one year immediately prior to December 31**"; policy adds "Applicant must **own** the property for a minimum of 1 year prior to December 31st."
- **Window:** "The application period **opens on January 1 and closes April 30 annually**." Policy: "The deadline to submit an application for this rebate is **April 30 of the year following the year of application**."
- **Limits:** "Only one applicant will be accepted per property; Only one application will be accepted per applicant per year."
- **How to apply:** **`https://forms.oshawa.ca/Finance-Services/Finance-Forms/Tax-Forms/Tax-Grant-Application`** online, or in person at Taxation Services, City Hall.
- **URLs:** `https://www.oshawa.ca/living-here/property-taxes/tax-rebates-and-reductions/` — **LOADED-OK**; forms index `https://www.oshawa.ca/living-here/property-taxes/applications-and-forms/` — **LOADED-OK**; policy media page `https://www.oshawa.ca/media-manager/media-pages/policy-library/tax-rebates-reductions-and-refunds-policy/` — **LOADED-OK**; policy **PDF** `https://www.oshawa.ca/media/zcjaggxw/tax-rebates-reductions-and-refunds-policy-fncl-20-01.pdf` — **LOADED-OK** (200, 244KB, 10 pages, extracted with pypdf).
- **Contact:** Taxation Services, City of Oshawa, 50 Centre St. S.; Service Oshawa 905-436-3311.
- **Currency evidence:** the by-law library carries **2026 interim and 2026 final property tax by-laws**; the site root lastmod is 2026-08-10; the policy PDF is the live linked document from the live page.
- **Confidence:** HIGH. **The $535 figure is confirmed for the CURRENT policy** — but note it is fixed by a 1994-numbered Council report (FIN-17-94) and the policy says "currently", so it is a Council-set flat amount, not indexed. Worth re-verifying each January.
- **Already carried?** No.

### Property Tax Deferral for Low Income Seniors / Low Income Persons with Disabilities — City of Oshawa (Municipal Act s.319)
- **What it is:** The **region-wide reassessment deferral**, administered locally by Oshawa. **This answers the brief's open question for Oshawa: yes, the City administers it, and it is a DEFERRAL, not a rebate.**
- **Who runs it:** City of Oshawa Taxation Services administering a **Regional** programme — the policy calls it "The **Regional** reassessment deferral program."
- **Disability hook (quoted, policy §6.6.8):** "This is for persons assessed as owners **who are, or whose spouses are** low income seniors as defined in the by-law; **or low income person with disabilities as defined in the by-law**. … It is also available to **low-income persons with a disability who are eligible for the Ontario Disability Support Program (ODSP)**."
- **What it defers (quoted):** "eligible residential homeowners may be able to **defer annual reassessment related tax increases, in excess of five percent or $100**, on their personal residence."
- **⚠ The repayment trap:** "**Under this program, full payment of the deferral will be due to the City upon ownership transfer.**" A family should be told the deferral becomes payable when the home is sold or transferred — it is a debt against the property, not forgiveness.
- **Scope:** "all or part of a tax increase for **1998 and subsequent years** on property in the **residential/farm class**."
- **URLs:** policy PDF §6.6.8, `https://www.oshawa.ca/media/zcjaggxw/tax-rebates-reductions-and-refunds-policy-fncl-20-01.pdf` — **LOADED-OK**.
- **⚠ Currency caveat:** this deferral is **not mentioned anywhere on Oshawa's public Tax Rebates and Reductions web page** — it exists only inside the Council policy PDF. Consistent with the prior phase's note that the regional deferral is currently **dormant** (it only bites when a reassessment cycle produces a >5%/$100 increase, and Ontario reassessment has been frozen). Carry it, but say plainly that it may not currently be producing any deferrable increase.
- **Confidence:** HIGH that the policy exists and Oshawa administers it. MEDIUM on whether it is presently operative.
- **Already carried?** No.

### Tax Relief Program — sickness or extreme poverty, Municipal Act s.357(1)(d.1) — City of Oshawa
- **What it is:** A cancellation/reduction of the **previous year's** property taxes on grounds of sickness or extreme poverty. **This answers the brief's other open question for Oshawa: the s.357(1)(d.1) route DOES exist and is a named programme.**
- **Who runs it:** City of Oshawa, Taxation Services — municipal.
- **Disability hook (quoted, web page):** "Property owners seeking consideration for the **Tax Relief program** must complete a **Municipal Act, Section 357 application form selecting the sickness or extreme poverty (S. 357 (1)(d.1)) reason for application check box**. Send this completed Municipal Act Section 357 form to Taxation Services to begin the Tax Relief Program process. **Tax relief program applications are for relief of the previous year's property taxes.**"
- **Companion power (policy §6.6.6):** "**Unduly burdensome Tax Relief – M.A. (S.365)** … tax relief to property owners in the residential and farm classes with claims that their property taxes are '**unduly burdensome**'. The program intention is to provide **temporary relief** to eligible applicants of **single family residential homes** within the program criteria determined Current Value Assessment cap … To be eligible for the **one-time tax relief** the property owner must satisfy the conditions described in the categories of the Tax Relief Program procedures."
- **Deadline (quoted):** "**All Municipal Act applications must be received by February 28 of the year following the year** in respect of which the application is being made. **Applications received past this date will not be accepted.**"
- **How to apply:** the Municipal Tax application PDF — **`https://www.oshawa.ca/media/xhxgyllk/tax_adjustment_application.pdf`** — submitted to Taxation Services by email or in person at City Hall.
- **URLs:** `https://www.oshawa.ca/living-here/property-taxes/tax-rebates-and-reductions/` — **LOADED-OK**; policy PDF §6.6.6 and §6.6.13 — **LOADED-OK**.
- **⚠ Not published:** the actual eligibility thresholds live in "the **established Tax Relief Procedures** as outlined in the Tax Relief Program" — an internal procedures document that is **not on the website**. See "could not settle."
- **Confidence:** HIGH that the route exists and how to trigger it; LOW on the dollar thresholds.
- **Already carried?** No.

### Snow Clearing Assistance Program — City of Oshawa ★ THE FEE QUESTION IS SETTLED: IT IS FREE
- **What it is:** City clearing **and salting** of the City sidewalk at your property plus the driveway windrow, for residents 65+ or with a disability.
- **Who runs it:** City of Oshawa, Community and Operations Services — municipal.
- **Which municipality:** Oshawa only.
- **Catchment (quoted):** "Community members must **live in the single family dwelling** associated with the application."
- **Disability hook (quoted):** "**There must be no community members without disabilities under the age of 65 living at the residence.** Community members must be **65 years of age (or older) or have a disability** – proof of eligibility must accompany each application." (A "65+ **OR** disability" programme — in scope.)
- **Proof of disability — the broadest list in the region (quoted verbatim):** "**Access 2 Entertainment card** · **Accessible Parking Permit issued by the Ontario Ministry of Transportation (M.T.O.)** · **Canada Pension Plan (C.P.P.) Disability benefit card** · **Canadian National Institute for the Blind (C.N.I.B.) client card** · **Disability travel card** · **Doctor's note or signature on application** · **Ontario Disability Support Program (O.D.S.P.) receipt**." Seven accepted proofs, including a plain doctor's signature on the form itself.
- **Ages:** the disability arm has no age floor.
- **⚠ COST — RESOLVED: THERE IS NO FEE.** The brief flagged this as unpriced and asked me to price it. **Three independent checks say the programme carries no participant fee:**
  1. The **live page** shows an eligibility list, forms, service standards and renewals — **and no fee line, no payment step, no "cost" heading.** Absence on a closed-window page proves nothing on its own, so —
  2. **Wayback captures taken DURING an open application window** — `20251002115120` (2 Oct 2025) and `20251109010636` (9 Nov 2025), both HTTP 200 with full bodies — show the application section rendered as "**Forms / Online Form / If you require this document in an alternate format, please contact Service Oshawa at 905-436-3311**" with **no fee, no price and no payment step anywhere in the body.** A full-text scan of both captures for `fee|cost|charge|$|free` returns only "Feedback", "Feed the Need Oshawa" and the toll-free number.
  3. The **Council-approved fee schedule** — **By-law 109-2024**, consolidated to April 2026 (amended by 155-2024, 26-2025, 104-2025, 139-2025, 3-2026), **Schedule B, Community and Operations Services Department, "Snow and Ice Clearing (Per metre)"** — contains **only cost-recovery/enforcement rates charged to property owners who fail to clear** (Salting 0–35 m $6.25→$6.40; 36–50 m $5.25→$5.40; >50 m $4.25→$4.35; Plowing 0–35 m $11.25→$11.50; 36–50 m $8.25→$8.50; >50 m $5.25→$5.40; **Administrative Charge – Snow and Ice Clearing N/A→$40**). A full-text grep of the 77-page by-law for `assistance|windrow|disab` returns **no Snow Clearing Assistance Program fee at all.** A council-approved fee schedule that establishes every other City charge and does not establish this one is strong evidence there is none.
  **Method:** live curl + Wayback CDX API + Wayback replay + fee by-law PDF extracted with pypdf. **Grain:** the City of Oshawa's own Snow Clearing Assistance Program, participant-facing fee. **Verdict: FREE.** Contrast Clarington, which charges $105.99.
- **Service standard (quoted):** "Service will begin following a snowfall of **more than 2.5 cm (about 1 in)**." Windrows "will only be cleared **if they are at least 20 cm (8 in) high**." Priority order — "first clearing primary roads, followed by residential roads and then moving on to City sidewalks and the Snow Clearing Assistance Program." "The program provides for **clearing and salting of City sidewalks only**" — ⚠ **Oshawa salts; Clarington explicitly does not.**
- **Exclusions:** does not clear vacant properties/land; does not clear private-property walkways leading to City sidewalks; windrow service clears only the windrow.
- **Caveat the City itself publishes (quoted):** "If you **frequently need to leave your home to attend appointments**, we urge you to make alternate arrangements … and **not rely solely on** the City Snow Clearing Assistance Program."
- **How to apply / window:** "**The online application opens September 1.**" As of today (2026-08-21) the page reads "**Application period currently closed.**" Renewal: "**Annual renewal is required.** Community members who received snow clearing assistance last year will receive a **renewal letter or email in October**." *(The 2025 capture said "renewal letter in September" — the live page now says "letter or email in October", i.e. the City moved it. Small but real drift.)*
- **Household duties (quoted):** house number "**well lit and visible from the roadway**" per the Building Numbering By-law "as this is a **24 hour operation**, and much of the work is performed after dark"; keep sidewalks clear of parked vehicles, garbage and recycling bins; Boulevard By-law setbacks 0.6 m from the sidewalk / 1.2 m from the roadside curb, or the owner bears repair costs. Report a miss to Service Oshawa **only if not done by midnight the day after the snowfall ends**.
- **URLs:** `https://www.oshawa.ca/getting-around/snow-clearing/snow-clearing-help/` — **LOADED-OK**; parent `https://www.oshawa.ca/getting-around/snow-clearing/` — **LOADED-OK**; fee by-law page `https://www.oshawa.ca/media-manager/media-pages/by-law-library/fees-and-charges/` — **LOADED-OK**; fee by-law PDF `https://www.oshawa.ca/media/b1nhqfof/109-2024-consolidated-fees-and-charges-by-law-with-schedules-april-2026.pdf` — **LOADED-OK** (200, 1.04 MB, 77 pages); Wayback `https://web.archive.org/web/20251002115120/https://www.oshawa.ca/getting-around/snow-clearing/snow-clearing-help/` — **LOADED-OK**.
- **Contact:** Service Oshawa, **905-436-3311**, City Hall, 50 Centre St. S.
- **Confidence:** HIGH on eligibility, proofs, service standard and window. HIGH on "no fee" (three independent methods).
- **Already carried?** No.

### Side Boulevard Grass Cutting Assistance — City of Oshawa ⚠ NOT IN THE BRIEF — NEW FIND
- **What it is:** The City cuts the **side** boulevard of a corner lot for a resident who is 65+ or has a disability.
- **Who runs it:** City of Oshawa, Parks — municipal.
- **Which municipality:** Oshawa only.
- **Catchment (quoted):** "You must live in a **single family dwelling on a corner lot, with the side boulevard facing a City road (not a Regional Road)**." ⚠ "**the front boulevard (in front of the house) is not included in this program**."
- **Disability hook (quoted):** "**There must be no resident without disabilities under the age of sixty five living at the residence.** You must be **sixty five years of age or older OR have a permanent, or a temporary disability** – proof of senior status or disability must accompany your application." **Temporary disability explicitly qualifies** — that is broader than Clarington's snow programme.
- **Proof of disability:** identical seven-item list to the snow programme (Access 2 card, MTO Accessible Parking Permit, CPP-D benefit card, CNIB client card, Disability Travel Card, doctor's note or signature on application, ODSP receipt).
- **Ages:** disability arm has no age floor.
- **Cost:** no fee published; nothing in the fee by-law. Treat as free (same evidentiary basis as the snow programme, minus a Wayback cross-check).
- **Frequency (quoted):** "begins the **first or second week of May and ends by October 15**"; "The side boulevard will be cut **up to thirteen times a year (normally, once every two weeks)**"; more often in spring and fall than a mid-summer dry spell; "**Cuts do not happen on a scheduled day.**"
- **How to apply / renew:** "complete the application and **deliver it to Service Oshawa**." "**Approved participants are required to contact the City before April 1st of each year to renew** their participation in the program and confirm eligibility." ⚠ A different renewal deadline from the snow programme's — a family in both must diarise **April 1** and **September 1**.
- **Also published:** "The City cannot spray dandelions due to the **Ontario Cosmetic Pesticide Ban**."
- **URLs:** `https://www.oshawa.ca/living-here/property-maintenance-and-standards/grass-cutting-assistance/` — **LOADED-OK**. Cross-listed from `https://www.oshawa.ca/city-hall/diversity-equity-and-reconciliation/accessibility/accessible-programs-and-services/` — **LOADED-OK**.
- **Contact:** Service Oshawa 905-436-3311, City Hall, 50 Centre St. S.
- **Currency evidence:** live in the 2026 sitemap; names the current April 1 renewal cycle.
- **Confidence:** HIGH. **Modality + provenance:** 01_municipal; sitemap enumeration, then corroborated on the City's own accessible-programs index.
- **Already carried?** No. **This programme was not named in the brief — it is a net-new municipal disability row.**

### Waste Assistance Programs — City of Oshawa ⚠ NOT IN THE BRIEF — NEW FIND, AND THERE ARE **TWO** OF THEM
- **What they are:** Two separate, explicitly disability-gated waste-collection programmes: **(a) Special Consideration for Garbage Bag Limits** — 50 free bag tags a year; and **(b) the Waste Collection Cart Program** — permission to leave waste on a wheeled cart so you never have to lift it to the curb.
- **Who runs them:** City of Oshawa, Waste Operations — municipal. (⚠ Note the grain: **Oshawa collects its own garbage**, unlike water, which is Regional. Green bin is the Region's programme; garbage and bag tags are the City's.)

**(a) Special consideration for garbage bag limits**
- **Disability hook — THREE qualifying routes, quoted verbatim:** "a community member with a **medical condition that generates excessive waste**" · "a community member with **three or more children under the age of three**" · "a community member with a **disability who cannot transport a full sized bag to the curb and needs to distribute their waste between smaller bags**."
- **Why this matters to a caregiver:** the first route is the one that is almost never modelled anywhere — a household producing extra waste from **incontinence supplies, ostomy or catheter supplies, feeding-tube consumables, wound care or peritoneal dialysis** meets it squarely. The third route is a *lifting* accommodation, not a volume one.
- **Value (quoted):** "If approved, this City will provide participants with an **annual allotment of bag tags (50)**. Participants can then go beyond the four bag limit … by affixing a bag tag to each additional bag." **At the published tag price of $2.50 each, that is $125 a year in value** (base bag limit is four bags per dwelling unit per bi-weekly collection; tags are otherwise "$2.50/tag (sold in sheets of five)").
- **Requirements (quoted):** "The community member must **live in a single family dwelling**." Medical route — "**Proof of medical condition that generates excessive waste is required**." Three-under-three route — names and birth dates. Disability route — "**Proof of disability that limits the ability to lift heavy bags is required** and **There must be no residents without disabilities living at the residence**." ⚠ Note the disability route's household test has **no age qualifier at all** ("no residents without disabilities"), unlike the snow, grass and cart programmes, which all say "without disabilities **under the age of 65**". Read literally that is the strictest household test of the four.
- **Proof of eligibility:** the same seven-item list (Access 2 card, MTO Accessible Parking Permit, CPP-D Benefit card, CNIB client card, Disability Travel card, doctor's note or signature on the application, ODSP receipt).

**(b) Waste Collection Cart Program**
- **What it is (quoted):** "This program allows a **resident with a disability to leave their garbage on an approved cart for collection**. The City will issue a **sticker** which must be placed on the cart to identify it as an approved cart to City collection staff."
- **Disability hook (quoted):** "Community members must have a **disability that prevents them from lifting waste from a cart for collection by City staff**"; "There must be **no community members without disabilities under the age of 65** living at the residence"; must live in a single family dwelling.
- **⚠ The City does not supply the cart (quoted):** "**The City does not purchase or supply carts to eligible participants.** Carts must not require waste collection staff to reach in to remove garbage." Suggested: "**Wagon or utility cart** … Be sure the wheels are heavy duty" or a "**Garbage can with wheels**: remove the lid for collection (**maximum 32 gal can**)." "the City is not responsible for lost or stolen carts – consider marking the cart with your address."
- **How to participate (quoted):** "Submit a completed **Application for Waste Collection Cart Program** to **Service Oshawa**. Waste Operations will **mail or drop off a program sticker** … Advise Service Oshawa **if any conditions of your application change**."
- **Proof of eligibility:** the same seven-item list.
- **Cost:** free (the sticker and the accommodation; the cart is on you).
- **⚠ THE CURRENCY FINDING — RESOLVED, and the resolution is good news:** in the consolidated fee by-law the "Effective through December 31, 2025" column shows **Large Item Collection $35** and the disability waiver as **3 additional collections per calendar year**; the "**Effective January 1, 2026**" column shows **both as "N/A"**. I chased it to the service page: `https://www.oshawa.ca/living-here/garbage-recycling-and-green-bin/large-item-collection/` — **LOADED-OK** — states plainly: "**There is no fee to book a Large Item Collection.**" **So the disability-specific waiver did not die — it was superseded by the City making large-item collection FREE FOR EVERYONE as of 2026-01-01.** The benefit was universalised, not withdrawn. **Model it as a universal service, not as a disability row** — and note that a universal service is not an absence.
- **Large item collection as it now stands (quoted):** available to "single-family dwellings, semi-detached, duplexes, or buildings with **8 or less dwelling units** that receive municipal waste collection services"; 9+ units must go through the property owner/manager; commercial/industrial/institutional not eligible. "request a pickup **at least two business days before** your regularly scheduled garbage collection day, subject to availability. **Please note spots are limited.**" Limits: **6 items** per collection (≤8 units) / 12 items (9+ units); max **3 m** length, **70 kg**; bundles ≤76×36×36 cm and <20 kg; "for safety **remove all doors from appliances**." Book online or via Service Oshawa **905-436-3311**.
- **The bag-limit waiver remains "Waived / Waived" in both fee-by-law columns and is therefore still live and still disability-gated** — that is the surviving disability row here.
- **URLs:** the programmes are written out in full on the **hub page** `https://www.oshawa.ca/living-here/garbage-recycling-and-green-bin/` — **LOADED-OK** (200, 124 KB) — under "Waste assistance programs"; bag-tag price and the four-bag base limit on `https://www.oshawa.ca/living-here/garbage-recycling-and-green-bin/garbage/` — **LOADED-OK**; the fee treatment in `https://www.oshawa.ca/media/b1nhqfof/109-2024-consolidated-fees-and-charges-by-law-with-schedules-april-2026.pdf` — **LOADED-OK**, Schedule B, Waste Management; `/large-item-collection/` — **LOADED-OK**. Cross-listed as "Waste collection assistance" on `https://www.oshawa.ca/city-hall/diversity-equity-and-reconciliation/accessibility/accessible-programs-and-services/` — **LOADED-OK**.
- **Contact:** **Service Oshawa 905-436-3311**, City Hall, 50 Centre St. S. (Bag tags also sold in person at Animal Services 919 Farewell St. S., Civic Recreation Complex 99 Thornton Rd. S., Delpark Homes Centre 1661 Harmony Rd. N., Donevan Recreation Complex 171 Harmony Rd. S., South Oshawa Community Centre 1455 Cedar St., Oshawa Centre Guest Services 419 King St. N. 905-686-6408.)
- **Confidence:** HIGH — both programmes read verbatim off the City's own hub page, with eligibility, proofs, value and route.
- **Modality + provenance:** 01_municipal. **Route worth recording: I found these in the Council fee by-law PDF FIRST** (two cryptic "Waste Assistance Program" fee lines), and only then traced them back to a hub page that the sitemap keyword filter had not surfaced as disability-related. **The by-law route paid off exactly as the brief predicted, and it found a programme the page-level sweep would have missed.**
- **Already carried?** No. **Neither programme was named in the brief — both are net-new municipal disability rows, and the "medical condition that generates excessive waste" route is the most under-modelled eligibility clause found in this sweep.**

### Think Ahead — home fire-safety program for families of children with special needs (Grandview Kids + Durham fire services, delivered by Oshawa Fire Services)
- **What it is:** A firefighter **home visit** to build a fire-escape plan around a child's specific disability, and to check smoke and CO alarms.
- **Who runs it:** Created by **Grandview Kids** (Grandview Children's Centre, the Durham children's treatment centre — charity/hospital), "made possible by **fire departments in Durham Region**"; **Oshawa Fire Services** is the local delivery agent inside Oshawa. Clarington's accessibility page also lists "Think Ahead Program" as a resource, so it is a Durham-wide programme with municipal fire-service delivery.
- **Which municipality:** Oshawa (Oshawa Fire Services) — and referenced by Clarington; the programme itself is regional.
- **Disability hook (quoted):** "the Think Ahead program provides home fire safety information and emergency planning for **community members caring for children or youth with special needs**."
- **Ages:** children and youth.
- **Cost:** free (a fire-service home visit).
- **What the visit covers (quoted):** "Home escape planning · Fire education and prevention · Fire safety and emergency planning · **Perform smoke and carbon monoxide alarm checks**." And: "During the visit, local firefighters **learn about the child's specific needs to plan for the most effective response** in the event of an emergency … participating firefighters will develop a better understanding of the individual needs of each family and **the importance of assistive devices in an emergency, such as mobility aids, prosthetics, communication devices and service dogs**."
- **How to apply:** "**Contact us to schedule a home visit with Oshawa firefighters to participate in the Think Ahead program**" — via Service Oshawa 905-436-3311.
- **URLs:** `https://www.oshawa.ca/living-here/fire-services/fire-prevention-and-safety/people-with-disabilities/` — **LOADED-OK**; Clarington reference at `https://www.clarington.net/community-and-people/accessibility/` — **LOADED-OK**.
- **Confidence:** HIGH.
- **⚠ Note for the pool:** the project's memory records that `https://grandviewkids.ca/contact-us/` **404s while rendering full site nav** — do not verify Grandview URLs by status code.
- **Already carried?** No. **This is a high-value caregiver row and it is the closest thing either municipality has to a vulnerable-person registry (see absences).**

### StopGap Ramp Pilot Project — City of Oshawa ⚠ BUSINESS-FACING — RECOMMEND ROUTING KNOWLEDGE, NOT A ROW
- **What it is:** The City buys custom StopGap ramps for **up to ten Oshawa businesses** with a single stepped entrance between 2" and 9" high.
- **Who runs it:** City of Oshawa (Council-approved pilot) with the **StopGap Foundation**, "a registered Canadian charity."
- **Disability hook (quoted):** "These ramps provide access to **customers using mobility devices, strollers and those with limited ability to manage a step**."
- **Who can apply:** **businesses only** — "If you are an **Oshawa business** with a single step entrance." Business must indemnify the City, carry a **$2 million Certificate of Insurance naming the City as additional insured, annually**, and bear maintenance/repair/replacement. Ramps may sit on the sidewalk during business hours with **no more than a 1.2 m encroachment**, sometimes under a licence agreement.
- **Route:** apply at StopGap.ca via the Ramps on Request Form noting the Oshawa pilot, then contact the **City of Oshawa Accessibility Advisor at clerks@oshawa.ca or 905-436-3311 ext. 2288**.
- **URLs:** `https://www.oshawa.ca/city-hall/diversity-equity-and-reconciliation/accessibility/stopgap-ramp-pilot-project/` — **LOADED-OK**.
- **Scope call:** exclude as a family-facing row (private businesses are OUT), but the **Accessibility Advisor contact — clerks@oshawa.ca, 905-436-3311 ext. 2288 — is a real named municipal accessibility contact worth carrying.**
- **Confidence:** HIGH. **Already carried?** No.

### Oshawa Public Libraries — Visiting Library Services (VLS)
- **What it is:** The library **delivers** materials to your home, long-term care centre or retirement residence.
- **Who runs it:** Oshawa Public Libraries — municipal library board.
- **Which municipality:** Oshawa.
- **Disability hook (quoted):** "Our Visiting Library Services team **delivers Library materials to customers in their homes or long-term care centres or retirement residences who have no other access to the Library**."
- **How it works (quoted):** "Let us know what you like to read or listen to, and we will put together **a different selection each month**. **You can designate family members or friends to pick up and return your books, too.**"
- **Cost:** free.
- **⚠ Eligibility is gated but unpublished:** "**Eligibility criteria do apply.**" The criteria themselves are not on the page — call to find out.
- **How to apply:** call **(905) 579-6111 ext. 5267**; or the online Visiting Library Services Application Form on the page; or a printable **VLS Form (PDF)** dropped at any branch or mailed to **Oshawa Public Libraries, Attn: Visiting Library Services, 65 Debwewin Miikan (formerly Bagot Street), Oshawa, ON L1H 1N2**.
- **URLs:** `https://oshawalibrary.ca/visiting-library-services/` — **LOADED-OK** (also reachable at `https://oshawalibrary.ca/vls`).
- **Contrast worth carrying:** **Oshawa's library drives; Clarington's does not** (CLMA Good Neighbours requires the customer to supply a volunteer driver). For a housebound family choosing where to live or which service to lean on, that is a material difference.
- **Confidence:** HIGH. **Already carried?** No. *(Siblings: `prog_brampton_library_vls`, `prog_barrie_visiting_library_service`.)*

### Oshawa Public Libraries — accessibility services, CELA, adaptive workstations, deposit collections
- **Disability hook (quoted):** "Oshawa Public Libraries strives at all times to provide its resources and services in a way that **respects the dignity and independence of people with disabilities**."
- **Collections:** CELA audiobooks; Large Print; Talking books; eBooks; eMagazines (CloudLibrary NewsStand, Flipster); eAudiobooks; **Deposit Collections**.
- **Deposit Collections (quoted):** "on-site collections at: **Retirement and long-term care residences** for community members living in these locations. These collections contain **large print books and audiobooks**. They are **rotated at least 2 (two) times a year**."
- **Services:** "**Extended book loans for customers with special needs**"; online renewals/requests; Visiting Library services; CELA.
- **Adaptive technology (quoted) — all at the McLaughlin Branch:** "Adaptive computer stations with specialized software … **Kurzweil 1000 · WindowEyes · JAWS · ZoomText Magnifier/Screen Reader**"; wireless internet; **Victor Readers**; "**Closed Circuit Television (CCTV) that provides magnification of hard copy material**."
- **Governance:** OPL Integrated Accessibility Standards Policy; **OPL Multi-Year Accessibility Plan (PDF)**, reviewed at least every five years; "**Oshawa Public Libraries' 2026 Accessibility Compliance Report is available for viewing**."
- **CELA registration:** `https://oshawalibrary.ca/accessibility/accessible-collections-cela/` plus a **CELA Declaration Form** page — **LOADED-OK**.
- **URLs:** `https://oshawalibrary.ca/accessibility/` — **LOADED-OK**.
- **Currency evidence:** the page names a **2026** Accessibility Compliance Report.
- **Confidence:** HIGH. **Already carried?** No.

### City of Oshawa — Accessible Programs and Services index page (the single best municipal routing surface in Durham)
- **What it is:** A City-maintained index that lists, in one place, every City assistance programme with a disability hook plus the community organisations the City routes to.
- **Why it matters:** it is the municipality's own cross-reference, and it **cross-confirms several rows above independently of their own pages** — Financial Assistance (property tax rebates and reductions; recreation subsidy programs); Recreation Assistance (accessible parks; **beach access mats**; **family and friends public swim**; inclusion support information); **Home Assistance (side boulevard grass cutting assistance; snow clearing assistance; waste collection assistance)**; Transportation Assistance (accessible parking; **accessible pedestrian signals**; **Durham Region transit – specialized service**).
- **Community Support Services it routes to (verbatim list — every one of these is a candidate for the 02/03 modality sweeps):** **Abilities Centre · Access 2 Entertainment Card · Autism Home Base Durham · Durham Deaf Services · Grandview Children's Centre · Kinark Child and Family Services · Oshawa Public Library · Participation House – Durham Region · Service Canada – Services for People with Disabilities · Service Ontario – Services for People with Disabilities.**
- **Also on the page:** Diversity and Inclusion Plan (five-to-ten-year framework, "over 90 strategies and actions"); Equity and Inclusion Lens and Handbook; Inclusive Language Manual (diversity@oshawa.ca).
- **URLs:** `https://www.oshawa.ca/city-hall/diversity-equity-and-reconciliation/accessibility/accessible-programs-and-services/` — **LOADED-OK**; parent `https://www.oshawa.ca/city-hall/diversity-equity-and-reconciliation/accessibility/` — **LOADED-OK**.
- **Confidence:** HIGH. **Already carried?** No (and none of the ten routed organisations returned a hit in `data/`).
- **⚠ Three items on this index I fetched but did not read line-by-line — flagged for the next pass:** **beach access mats**, **family and friends public swim**, **accessible pedestrian signals**. Each is plausibly its own small row.

### Durham Region Social Services routes delivered inside Oshawa and Clarington recreation
- **What it is:** Region-administered recreation subsidies that the **municipalities deliver at the counter**. These are Regional programmes with municipal delivery agents — record them as such, not as municipal rows.
- **Oshawa — Recreation Program Card (quoted):** "Oshawa residents who are recipients of **Ontario Works** can participate in recreation programs and services through this program. If you receive Ontario Works, **speak with your case worker to request a Recreation Program Card**. Visit the Durham Region Social Services website or contact **905-666-6239**."
- **Oshawa — the policy's fuller breakdown (PDF SRV-14-01, richer than any web page):** "**Services Rendered Voucher**: Residents of Oshawa who are on fixed/low incomes, or members of the working poor are eligible to receive a **75% subsidy** toward the purchase cost of any direct program … The subsidy breakdown is **50% (City of Oshawa), 25% (Durham Region Social Services)** with the remaining 25% being covered by the individual." And "**Recreation Services Certificate**: Residents of Oshawa (individuals and families) are able to register for **up to two group instructional programs per season, a youth room membership, or the choice of a youth/family 10-ticket leisure swim/skate admission pass** … During the summer program session, children are eligible to also register for **up to two weeks of camp**. … subsidy breakdown is **50% (City of Oshawa) and 50% (Durham Region Social Services)**."
- **Oshawa — Durham Region child care fee subsidy applied to City camps (quoted):** "The Region of Durham offers a **Child Care Fee Subsidy** that assists qualifying families with financial assistance towards program fees for **City of Oshawa Holiday Camps, March Break Camps and Summer Camps** … **may cover the entire camp cost or a portion** … Once approved, **your assigned caseworker will communicate directly with us** to complete your camp registration."
- **⚠ The disability hook inside the childcare subsidy (policy PDF, and this is the sentence that matters):** "Fee subsidy may be provided for children attending a recreation program who are **four years old and up to twelve years old (up to 18 years for children with diagnosed special needs)**." **The age ceiling extends from 12 to 18 for a child with diagnosed special needs.** That is a disability-specific eligibility extension and it is published nowhere on the web page — only in the Council policy PDF.
- **Clarington — Durham Region Social Services certificate (quoted):** "Durham Region Social Services offers Clarington residents in the **Ontario Works** program the opportunity to participate in recreation activities. To determine if you are eligible, contact the Region of Durham Social Services Department at **905-428-8982**."
- **URLs:** `https://www.oshawa.ca/explore-play/recreation/assistance-and-support/` — **LOADED-OK**; `https://www.clarington.net/parks-and-recreation/financial-assistance/` — **LOADED-OK**; policy PDF — **LOADED-OK**.
- **⚠ Two different Durham Social Services phone numbers appear** — Oshawa publishes **905-666-6239**, Clarington publishes **905-428-8982**. Both were read first-party from the respective municipal pages. Do not silently pick one.
- **Confidence:** HIGH on the quoted text; the underlying programmes are Regional and belong to the regional sweep.
- **Already carried?** No.

### Charity/partner fee-assistance routes carried by BOTH municipalities (regional/national, municipally surfaced)
- **Canadian Tire Jumpstart — Clarington (quoted):** "assists children **four to 18 years of age who live in Clarington** with the opportunity to participate in sports and active recreational activities. Complete the application online, or contact any of our recreation facilities." Oshawa's Access to Recreation Policy also names JumpStart as an administered route ("Residents interested in participating in **JumpStart** or the Recreation Fee Assistance Program are required to complete an application for subsidy"), approved by the **Supervisor, Recreation Programs**.
- **Their Opportunity — both (quoted, Oshawa):** "a **national children's charity** that provides fee assistance for local sport for development and community engagement programming." Clarington carries the same referral. Oshawa links a live subsidy application form.
- **Grade 5 Action Pass — Oshawa (quoted):** "provides **grade five students in Oshawa** with all the benefits of our **Level 1: Swim, Skate and Walk Membership at no cost** … valid for the length of the school year." Postcard PDF: `https://www.oshawa.ca/media/sb0es42n/grade-5-action-pass-post-card.pdf`. Universal by grade, **no disability hook** — routing knowledge only.
- **7-Day Free Family Level 1 Membership Pass — Oshawa:** one per family per calendar year, waitlisted, picked up in person at Service Oshawa with ID. No disability hook — routing knowledge only.
- **Confidence:** HIGH. **Already carried?** No.

---

# PART 3 — TRANSIT: THE PRIOR PHASE'S FINDING IS CONFIRMED, WITH NO STALE PAGE ON EITHER SITE

The brief asked me to check both sites for a municipal transit page that would contradict "transit is entirely Regional." **Neither site has one, and both actively point to Durham Region Transit.**

- **Clarington** — `https://www.clarington.net/community-and-people/roads-and-transportation/commuting-and-transit/` — **LOADED-OK**. Every transit option on the page is someone else's: "**Durham Region Transit (DRT)** offers seamless travel within Durham Region … **Durham Region Transit's Specialized Services provide accessible transit service for persons with disabilities. The Transit Assistance Program helps make transit affordable for Ontario Works and Ontario Disability Support Program clients.**" Plus GO Transit ("**bus service in Clarington and rail service starting in Oshawa**"), VIA Rail ("nearest station being in **Oshawa**"), and municipal **carpool lots** at Garnet B. Rickard Recreation Complex, Courtice Community Complex and South Courtice Arena. **No municipal transit operator, no municipal fare programme, no stale page.** A full sitemap grep of all 752 Clarington URLs for `transit|bus` returns only this page, two secondary-plan/development pages and one news post.
- **Clarington's accessibility page** independently routes to "**Durham Region Transit Access Pass and Transit Assistance Program**" — confirming the municipality treats accessible transit as a Regional product.
- **Oshawa** — a full sitemap grep of all 757 Oshawa URLs for `transit` returns exactly **one** page, `https://www.oshawa.ca/getting-around/transit/` — **LOADED-OK**, a pointer page, not an operator page. Oshawa's own accessible-programs index lists transportation assistance as "**Durham Region transit – specialized service**."
- **Verdict:** **CONFIRMED, first-party, both municipalities. No transit rows belong to either municipality.** The one municipal transportation-adjacent item that IS theirs: Oshawa's **accessible pedestrian signals** and **accessible parking** (see below), and Clarington's carpool lots.

---

# PART 4 — VERIFIED ABSENCES (grain + method + source, per the high absence bar)

**1. Clarington has NO local property tax rebate, grant, deferral or "sickness or extreme poverty" route for people with disabilities.**
- **Grain:** a *municipally administered* property tax relief measure with a disability eligibility route, in the Municipality of Clarington.
- **Method:** read the complete `Adjustments` and `Applications and Forms` sections of `https://www.clarington.net/homes-and-property/property-taxes-and-assessments/` (**LOADED-OK**, 200, 121KB — this page renders *all* its accordion content in the served HTML, so the collapsed-accordion failure mode does not apply here) plus `.../payment-options/` (**LOADED-OK**); plus a `grep -Ei 'tax|rebate|grant|assist'` over all **752 URLs** in `https://www.clarington.net/sitemap.xml`, which surfaces only four property-tax pages, all fetched.
- **What Clarington DOES publish under "Cancellation or reduction of taxes" (quoted, complete list):** "If a property **could not be used for its normal use because of repairs or renovations** for at least three months during the year. If the **use of the property has changed** since the return of the last revised assessment roll … If a property has '**exempt status**' … If there has been a **fire or demolition**. If there is a '**gross and manifest error**' in the assessment." Deadline: "the last day of February of the year following the year of the application."
- **The finding:** the *web page's* list is the s.357 grounds **minus (d.1)**, and it does not name the Regional low-income seniors/persons-with-disabilities **deferral** anywhere on the site. Its only other listed relief items are the **Ontario Senior Homeowners' Property Tax Grant** (provincial, filed with your income tax return, 65+-only — out of scope) and a **registered charity rebate** (out of scope).
- **Confidence:** HIGH — **no $535-style municipal rebate and no published municipal deferral in Clarington.** The web page understated its own s.357 grounds, though — see the next entry, which corrects it.

### ⚠ CORRECTION TO THE ABOVE — Clarington DOES have a s.357(1)(d.1) route, but it is delegated away
- **What it is:** Clarington accepts a "sickness or extreme poverty" tax appeal — but **hands the decision to the Assessment Review Board**, rather than running an in-house relief programme the way Oshawa does.
- **Method:** the municipality's **actual application form** — `https://webforms.clarington.net/Financial-Services/Request-Form-for-Municipal-Act-Appeal` — **LOADED-OK** (200, 124 KB, body read). The form is titled "Request Form for Municipal Appeal" / "Application for Cancellation/Reduction/Refund of Taxes" and is linked twice from the tax page. **This is the trap the brief warned about: the web page's prose list omits the ground; the form itself carries it.**
- **The eight "Reason for appeal" options, verbatim:** "Assessment class change · Property became vacant or excess land · Property became exempt · Razed by fire, demolition or otherwise rendered unusable · **Sickness or extreme poverty - Delegated authority to the Assessment Review Board** · Mobile unit was removed · Overcharge due to gross or manifest clerical error · Repairs/renovations prevented normal use of the lands for at least three months."
- **⚠ THE MATERIAL DIFFERENCE FOR A FAMILY — this is the most decision-relevant contrast in the whole municipal layer:** in **Oshawa**, a sickness/extreme-poverty application starts a **City-run Tax Relief Program** administered by Taxation Services under Council policy FNCL-20-01. In **Clarington**, the same ground is marked "**Delegated authority to the Assessment Review Board**" — a **provincial tribunal**, not the municipality. Same statutory ground; completely different process, decision-maker and likely outcome. A caregiver must be told which municipality they are in before being told what to expect.
- **Deadlines (quoted from the form):** "A **Section 357** Tax Appeal is filed due to a change of event that occurred during the current taxation year. The deadline for applying is **February 28 of the year following** the taxation year to which the application relates." Also available: "A **Section 358** Tax Appeal is to cancel, reduce or refund taxes for **one or both of the two years preceding** the year in which the application is made … for any overcharge caused by a **gross or manifest error** … clerical or factual in nature … **but not an error in judgment** in assessing the property. An application must be filed **between March 1 and December 31** of a year."
- **Evidence you can attach (quoted):** "photographs, permits, invoices, contractor agreements, Insurance Company Report, Fire Marshall Order, etc." Uploads accept pdf, doc, docx, xls, xlsx, jpg, jpeg, gif, png, tif.
- **Who may file (quoted):** "I am either the **owner, a party with a registered interest, a tenant or occupant, or the spouse of the owner** or an interested party." ⚠ **A tenant or occupant can file** — not only the owner.
- **Contact:** Clerk's Division, 905-623-3379.
- **Deferral — still absent:** a `grep -rli 'deferral|defer '` across **every Clarington page I fetched** (tax, payment options, understanding your tax bill, accessibility, and the s.357 form itself) returns **zero hits**. Clarington publishes no deferral programme and its Municipal Act form offers no deferral option. **Verified absence at the published grain, by form-level method — materially stronger than the web-page-only check.** It remains possible the Region's dormant deferral is administered silently; that would take an eScribe finance report or a call to settle.
- **Confidence:** HIGH on the (d.1) route existing and being ARB-delegated. HIGH that no municipal deferral is published.
- **Already carried?** No.

**2. Neither municipality runs a residential accessibility renovation / ramp / home-modification grant for a family home.**
- **Grain:** a municipal grant a *homeowner or tenant* can use to make their *dwelling* accessible.
- **Method:** read Clarington's full CIP grant catalogue (all four CIP areas, `https://www.clarington.net/planning-and-development/community-improvement-grants/` **LOADED-OK**) and Oshawa's accessibility section including the ramp pilot (**LOADED-OK**); sitemap greps for `grant|improvement|accessib|renovat` across both hosts.
- **Result:** every accessibility-capital instrument in both municipalities is **commercial/business-facing** — Clarington's CIP Accessibility Grant Program (business/property owners in Bowmanville, Newcastle, Orono; Courtice suspended) and Oshawa's StopGap pilot (businesses, $2M insurance required). **Verified absence for residential.**
- **Not an absence, a routing fact:** Clarington's own accessibility page routes residents to the **Home and Vehicle Modification Program** — the provincial programme — which is the correct answer for a family and is presumably already in Layer 1.

**3. Neither municipality bills water, and neither runs a water/sewer relief programme.**
- **Grain:** a municipal water or wastewater bill, and any relief on it.
- **Method:** sitemap greps for `water|sewer|utility` across both hosts; Clarington's `https://www.clarington.net/homes-and-property/buying-a-home/utilities/` is a new-resident hookup-routing page. Oshawa's water-related sitemap entries are stormwater engineering standards and a storm-sewer by-law, not billing.
- **The grain, stated plainly:** **in Durham, water and wastewater are a REGIONAL service** — the municipality does not bill water, so a municipal water-relief programme cannot exist. Corroborated in the negative by Oshawa's grass-cutting page, which distinguishes "a City road (**not a Regional Road**)", and by its snow page: "**The Region of Durham maintains all regional roads in Oshawa.**" **This is a "universal service delivered at another tier," not a gap.**

**4. Neither municipality runs an electricity utility, and I found no municipal LEAP / medical-device rate programme.**
- **Grain:** a municipally owned or municipally administered electricity low-income or medical-equipment rate programme.
- **Method:** sitemap greps for `hydro|electric|energy|elexicon|LEAP|utility` across both hosts — **no hits on either.** Clarington's only utilities page is a hookup-routing page.
- **Result:** **no municipal utility assistance programme is published by either municipality.** ⚠ **This absence is at the municipal grain only.** The brief asked who serves Oshawa — I did **not** settle that, and any LEAP/medical-device rate would sit with the **local distribution company**, not the City. See "could not settle."

**5. Neither municipality runs its own vulnerable-person / special-needs registry.**
- **Grain:** a municipal or municipal-fire-service registry where a family pre-registers a person with a disability so responders know they are there.
- **Method:** read Oshawa Fire Services' `people-with-disabilities` and `supra-key-box` pages (**LOADED-OK**), Clarington's `emergency-and-fire-services` sitemap subtree (all children enumerated: emergency plan, emergency preparedness, Farm 911 The Emily Project, fire safety, open-air burning, public education programs, **vulnerable-occupancies**), and Oshawa's `emergency-planning-and-accessibility` page; plus sitemap greps for `registry|register|vulnerable` on both hosts.
- **Result:** **no residential vulnerable-person registry on either site.** The near-misses are all something else: Clarington's "**vulnerable occupancies**" is the Ontario Fire Code regime for care and retirement *facilities*, not individuals; Oshawa's **Supra key box** is explicitly for **commercial buildings** ("**quick access to your building during a temporary absence of the building superintendent or when commercial buildings are closed outside of working hours**", **$140.99 plus H.S.T.**, purchased at Service Oshawa) — **not** a residential vulnerable-person service, do not mis-model it as one; Oshawa's **vacant building registry** is unrelated.
- **What exists instead:** **Think Ahead** (above) is the functional substitute — a firefighter home visit that builds the child's needs into the local response plan. Record it as the answer to "is there a registry?" for Durham.
- ⚠ **NOT SWEPT:** Durham Regional Police Service (DRPS) is a **regional** service and I did not sweep drps.ca — out of my two-municipality scope. Neither municipal site routes to a DRPS registry. **Hand to the regional finder.**

**5b. NEITHER municipality offers any accessible-parking benefit beyond the provincial permit.**
- **Grain:** a municipal free-parking, extended-parking, on-street exemption or fee waiver for accessible-permit holders.
- **Method:** read the full body of `https://www.clarington.net/town-hall/by-law-enforcement/parking/` (**LOADED-OK**) and `https://www.oshawa.ca/getting-around/parking/` (**LOADED-OK**), including both Accessible Parking sections.
- **Clarington (quoted, complete):** "Only vehicles with a valid accessible parking permit issued by **Service Ontario** can park in accessible parking spaces. The fine for illegally using a designated accessible parking space is **$500** with an early payment option of **$350**." The rest is a restatement of the **Highway Traffic Act, R.S.O. 1990** and **R.R.O. 1990, Reg. 581**. On-street parking permits are priced flat for everyone — **1 wk $11.30 · 2 $22.60 · 3 $33.90 · 4 $39.55 · 8 $79.10 · 12 $118.65** — with **no disability rate and no exemption**.
- **Oshawa (quoted, complete):** "**Accessible parking spaces** — Only those with a valid Accessible Parking Permit may occupy these spaces."
- **Result:** **verified absence in both.** The municipal role is enforcement only; the benefit is entirely the provincial MTO/ServiceOntario permit (which the project presumably already carries). ⚠ Note the permit **is** accepted as *proof of disability* by four separate Oshawa programmes (snow, grass, bag limits, cart) — that is its real municipal value here.

**6. Clarington's accessible-recreation surface contains no Access-2-specific page.**
- **Grain:** a *current, standing* Clarington web page stating the Access 2 card policy.
- **Method:** fetched every child of `/parks-and-recreation/accessible-recreation/` from the sitemap (`inclusion-membership-discount`, `inclusion-services`) plus the parent, plus `/parks-and-recreation/swimming/adapted-swim/`, plus `/community-and-people/accessibility/`; `grep -li 'Access 2'` across all Clarington page text returns **only the December 2024 news post**.
- **Result:** the policy is real and quotable but lives only in a news post. Flagged above under currency. **This is a documentation gap, not a programme gap** — the underlying free-support-person entitlement is confirmed on three live pages.

---

# PART 5 — WHAT I COULD NOT SETTLE

1. ~~Does Clarington have a s.357(1)(d.1) route?~~ **SETTLED — YES, and it is delegated to the Assessment Review Board.** Found on the application form, not the web page. See the correction entry in Part 4.
2. **Does Clarington administer the Regional low-income seniors / persons-with-disabilities property tax DEFERRAL?** **Still open, but the absence is now much better grounded:** a grep for `deferral|defer` across every Clarington page fetched — including the Municipal Act application form, which lists all eight appeal grounds — returns **zero hits**, and the form offers no deferral option. Oshawa's Council policy proves the deferral is a **Regional** programme administered by the lower tier, so Clarington could still administer it silently. **Remaining route:** Clarington eScribe council/finance reports, or a call to Taxation Services at 905-623-3379 ext. 2650.
3. **The dollar thresholds inside Oshawa's Tax Relief Program.** The policy defers to "the established **Tax Relief Procedures** as outlined in the Tax Relief Program" and a "**program criteria determined Current Value Assessment cap**" — an internal procedures document not on the website. Route: a Council finance report via eScribe, or a call to Taxation Services.
4. ~~Whether Oshawa's Waste Assistance large-item waiver still exists in 2026.~~ **SETTLED — the $35 fee was abolished and large-item collection is now free for everyone**, which is why the disability waiver reads "N/A" from 2026-01-01. Source: `https://www.oshawa.ca/living-here/garbage-recycling-and-green-bin/large-item-collection/` — "There is no fee to book a Large Item Collection." The **bag-limit waiver** remains live and disability-gated. *(I fetched `/garbage/` too, HTTP 200, 112 KB, but did not read it line-by-line — the bag-limit waiver's own eligibility criteria are probably there.)*
5. **Who distributes electricity in Oshawa, and whether that LDC runs a LEAP or medical-device rate.** Elexicon Energy serves Ajax/Pickering/Whitby/Clarington per the brief; Oshawa's distributor was not identified. Neither municipal site mentions it. This properly belongs to a utility sweep, not a municipal one.
6. **R.A.M.P. renewal cadence.** Neither the web page nor SRV-14-01 states whether a R.A.M.P. membership renews annually. The *income-tested* programmes are explicitly annual; R.A.M.P. is documentation-based and approved on the spot, which suggests it is not. **Do not assert either way.**
7. **Three Oshawa items named on the accessible-programs index that I fetched but did not read:** **beach access mats** (Lakeview Park), **family and friends public swim**, **accessible pedestrian signals**. Each is plausibly a small standalone row.
7b. ~~Oshawa accessible parking~~ **SETTLED — no municipal benefit beyond the provincial permit** (see absence 5b). ~~Oshawa's Waste Assistance eligibility~~ **SETTLED — both programmes fully modelled from the waste hub page.**

8. **Clarington's Accessibility Advisory Committee page and Multi-Year Accessibility Plan PDF** were fetched (**HTTP 200**) but the AAC body was truncated in my reading pass and the MYAP PDF was not downloaded. The brief flagged these as often carrying fee/admission policy not stated elsewhere. **Unswept.**
9. **Council agendas / eScribe** (`pub-<town>.escribemeetings.com`) — **I did not use this route at all.** It was the designated best path for the Oshawa snow fee, but the fee question resolved by three other methods, so I spent the remaining budget on breadth. eScribe remains the right tool for items 1, 2, 3 and 4 above.

---

**I did NOT run out of search.** WebSearch calls used: **0**. The entire sweep ran on sitemap enumeration, direct URL probing, `curl --compressed`, the Wayback CDX API, and PDF extraction. That leaves the agent-tree's ~200-call WebSearch ceiling intact for siblings.
