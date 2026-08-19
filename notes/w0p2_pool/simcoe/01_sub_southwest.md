# SUB-AGENT SOUTH/WEST — County of Simcoe retro-completeness sweep
**Status: IN PROGRESS** (written early, re-saved as work proceeds)
Sites: Bradford West Gwillimbury · Innisfil · New Tecumseth · Adjala-Tosorontio · Essa · Clearview · Collingwood · Wasaga Beach
Barrie / Orillia / Springwater NOT swept (other agents).

**Method note used throughout:** For these server-rendered municipal CMSs (Drupal `simple_sitemap`, eSolutions, WordPress), the page HTML delivered by curl CONTAINS the bodies of collapsed accordions — verified on Innisfil's accessibility page, where the "Open all" accordion bodies (Accessible customer service, Accessibility standards, Supporting the 2SLGBTQ+ community…) were all present in the fetched HTML. I strip tags to produce a full-text equivalent of `document.body.textContent`, so collapsed-accordion content is captured. Where a page proved JS-gated or blocked, I say so and escalate.

---

## SECTION 1 — CANDIDATES

### **CORRECTION** — Fee Assistance in Recreation (F.A.I.R.), Town of Innisfil
- **What it is:** Innisfil's municipal recreation fee subsidy — we already carry it; the published dollar mechanics have specific figures that should be checked against our row.
- **Who runs it:** Town of Innisfil, Recreation (municipal, lower-tier)
- **Catchment:** "Applicants must be a resident of Innisfil to apply for the F.A.I.R. program."
- **Correction detail (verbatim, as of the page fetched 2026-08-19):** "Successful applicants may receive a discount of **up to 25% toward Town program registration fees, with a total of $200 per year, per participant**." Also: "We strive to make our recreation programs accessible to all, and we do not turn down any applicants due to an inability to pay." Deadline: "at least two weeks before the beginning of your activity or program." Response time: "within approximately 10 business days."
- **Disability hook:** NO-ELIGIBILITY-PROSE for disability per se. The nearest hook is in the accepted proofs of financial eligibility: "Letter from a supporting agency, such as a **respite worker**, social services, etc." That is a respite-worker letter route, not a disability eligibility clause.
- **Ages:** not stated (per-participant)
- **Cost / value:** 25% discount, $200/yr/participant cap
- **How to apply:** Fee Assistance in Recreation Application Form + proof of Innisfil residency + one proof of financial eligibility + Recreation Program Registration Form & Disclaimer; email activeInnisfil@innisfil.ca, in person at Town Hall, or by mail marked CONFIDENTIAL
- **URLs:** parent https://www.innisfil.ca/community-recreation/recreation-wellness-programs/registered-programs — LOADED-OK (via sitemap); child https://www.innisfil.ca/community-recreation/recreation-wellness-programs/registered-programs/fee-assistance-program — LOADED-OK 200
- **Contact:** activeInnisfil@innisfil.ca; Town of Innisfil, 2101 Innisfil Beach Rd., Innisfil ON L9S 1A1; 705-436-3710 / 1-888-436-3710 — from the F.A.I.R. page + site footer
- **Currency evidence:** Page is live in the 2026 site build (footer "© Town of Innisfil 2026"); URL is present in the Drupal sitemap generated 2026-08.
- **Confidence:** high
- **Modality + provenance:** sitemap.xml enumeration of innisfil.ca (482 locs) → keyword grep → direct fetch
- **New?** NO — already carried. Filed as a CORRECTION / figure check.

### Accessible Inclusive Recreation (A.I.R.) — Inclusion Support at Town of Innisfil Camps and Programs
- **What it is:** The Town of Innisfil provides inclusion counsellors / 1:1 support staff so a child who needs assistance can take part in municipal summer camps, and issues an "Accessible Inclusive Recreation (AIR) Information Package" to families.
- **Who runs it:** Town of Innisfil, Recreation (municipal, lower-tier)
- **Catchment:** Town of Innisfil municipal camps (Outdoor Adventure Camp, Camp Innisfil, Discovery Camp, Cookstown Camp, LIT, CIT)
- **Disability hook (VERBATIM):** "Town of Innisfil camps provide an integrated and inclusive space for all participants. **If your child requires assistance, we have inclusion counsellors available to offer support.** Please make sure to register early, as we have limited space. **In the event that there is not an Inclusion Facilitator available to support a camper, then the camper does have the option to provide their own qualified mediator or support worker.**" And: "Please contact us at activeinnisfil@innisfil.ca and we will send you a copy of our **Accessible Inclusive Recreation (AIR) Information Packages** and add you to our mailing list. If you attended camp in the past, you will receive the AIR Information Package in the mail."
- **Ages:** camps served are ages 4–5 (Discovery), 6–12 (Adventure / Camp Innisfil / Cookstown), 13–15 (Leader in Training), 14–17 (Counsellor in Training) — i.e. squarely in the 0–65 population
- **Cost / value:** inclusion support itself not separately priced on the page; camp fees apply
- **How to apply:** "Submit an inclusion support request"; contact activeinnisfil@innisfil.ca to receive the AIR Information Package
- **URLs:** parent https://www.innisfil.ca/community-recreation/recreation-wellness-programs — LOADED-OK (sitemap); child https://www.innisfil.ca/community-recreation/recreation-wellness-programs/camps — LOADED-OK 200
- **Contact:** activeinnisfil@innisfil.ca; 705-436-3710 — from the Camps page
- **Currency evidence:** Page explicitly says "Explore our **2026** summer camp options" and lists dated partner camp sessions ("July 27, 2026 to July 30, 2026").
- **Confidence:** high (verbatim eligibility prose; dated 2026 content)
- **Modality + provenance:** sitemap.xml enumeration → grep for "camp" → direct fetch of the camps page. NOT reachable from the Town's own /accessibility-inclusion index page, which is policy-only — this is exactly the trap the brief warns about.
- **New?** YES — not in the already-carried list. Settles the **adapted_inclusive_recreation** and **camp inclusion support** cells for Innisfil.

### Empower Simcoe "Summer Adventures" Youth Program — delivered at Town of Innisfil (Morgan Russell Memorial Arena & Community Centre)
- **What it is:** An inclusive summer camp week for high-school-aged youth run by Empower Simcoe, hosted as a Town of Innisfil partner camp.
- **Who runs it:** Empower Simcoe (charity / developmental-services agency) in partnership with the Town of Innisfil
- **Catchment:** delivered in Innisfil ("Empower Simcoe's Summer Adventures Youth Program is coming to Innisfil!")
- **Disability hook (VERBATIM from the Town page):** "This **inclusive program** provides high school-aged youth with the opportunity to expand their **social, recreational, and independent living skills** while having fun and creating memories." — NOTE: this is inclusion language plus an independent-living-skills purpose; the definitive disability eligibility would sit on Empower Simcoe's own registration page, which I did NOT load. Treat the hook as PARTIAL.
- **Ages:** "high school-aged youth"
- **Cost / value:** "$385", camp hours 9:30 a.m.–4 p.m., July 27–30, 2026
- **How to apply:** "Register for Summer Adventures" via Empower Simcoe's website / Youth Engagement contact
- **URLs:** https://www.innisfil.ca/community-recreation/recreation-wellness-programs/camps — LOADED-OK 200 (host page). Empower Simcoe registration page NOT LOADED.
- **Contact:** via Town: activeinnisfil@innisfil.ca / 705-436-3710
- **Currency evidence:** dated 2026 session (July 27–30, 2026) with a 2026 price
- **Confidence:** medium — Empower Simcoe is ALREADY CARRIED as an organisation, so this is a program-level detail under a carried org, and the disability eligibility prose is on a page I did not load.
- **Modality + provenance:** Innisfil camps page, "Partner camps" accordion
- **New?** Organisation already carried (Empower Simcoe). The *program* row is new. Low priority.

### Innisfil Transit — Personal Support Worker rides free (support-person provision)
- **What it is:** A PSW accompanying a rider on Innisfil Transit is not charged as an additional passenger.
- **Who runs it:** Town of Innisfil (municipal), delivered through Uber
- **Catchment:** "trips anywhere within Innisfil's geographic borders and trips between an Innisfil location … and Barrie South GO Station or Bradford GO Station"
- **Disability hook (VERBATIM):** "**Riding with a Personal Support Worker** — Personal Support Workers (PSW) are not counted as additional passengers while working. If you require a PSW to accompany you, please contact our Customer Service department at 705-436-3710 or inquiry@innisfil.ca to ensure your Innisfil Transit fare is being charged accordingly."
- **Ages:** not restricted
- **Cost / value:** PSW travels without triggering the multi-passenger fare (single-passenger flat fee $3.25 rather than the UberX $6.50 multi-passenger fee), Town subsidy up to $10/trip, up to 50 subsidized trips/month
- **How to apply:** phone/email Customer Service 705-436-3710 / inquiry@innisfil.ca
- **URLs:** parent https://www.innisfil.ca/resident-services/transportation-parking — LOADED-OK (sitemap); child https://www.innisfil.ca/resident-services/transportation-parking/transit — LOADED-OK 200
- **Contact:** 705-436-3710, inquiry@innisfil.ca — from the Transit page
- **Currency evidence:** page documents the fare change that took effect **July 1, 2026** (distance-based pricing, trip cap raised 30→50) and a Teen Transit Pilot "until December 31, 2026" — unambiguously current
- **Confidence:** high
- **Modality + provenance:** sitemap grep → direct fetch; the provision sits inside an "Accessibility and fare support / Open all" accordion — captured because accordion bodies are server-rendered
- **New?** YES. We carry a Barrie Transit Attendant Card and a Simcoe County LINX Support Person Card, but nothing for Innisfil Transit.

### Innisfil Transit — Wheelchair Accessible Vehicle service (via Barrie-Innisfil Taxi)
- **What it is:** Riders needing a wheelchair-accessible vehicle book through Barrie-Innisfil Taxi and receive Innisfil Transit's subsidized service and fares.
- **Who runs it:** Town of Innisfil (municipal) contracting Barrie-Innisfil Taxi
- **Catchment:** same Innisfil Transit service area
- **Disability hook (VERBATIM):** "**Wheelchair accessible vehicles** — If you need a wheelchair accessible vehicle, you can call Barrie-Innisfil Taxi at 705-721-7777 or use the Barrie-Innisfil taxi mobile app. Please give a minimum of 24 hours of notice—additional notice if possible—and **indicate you are booking for 'Innisfil Transit' to get the same Innisfil Transit services and fares**."
- **Ages:** not restricted
- **Cost / value:** same as Innisfil Transit fares ($3.25 minimum flat fee, Town covers up to $10)
- **How to apply:** call Barrie-Innisfil Taxi 705-721-7777, 24 hours notice, say "Innisfil Transit"
- **URLs:** https://www.innisfil.ca/resident-services/transportation-parking/transit — LOADED-OK 200
- **Contact:** Barrie-Innisfil Taxi 705-721-7777; Town 705-436-3710 / inquiry@innisfil.ca — from the Transit page
- **Currency evidence:** same page, documenting the July 1, 2026 fare restructure
- **Confidence:** high
- **Modality + provenance:** sitemap grep → direct fetch, "Accessibility and fare support" accordion
- **New?** YES. Not LINX PLUS+ and not TransitPLUS — this is Innisfil's own accessible-vehicle provision, which the brief specifically asked about.

### Innisfil Fair Transit Program (low-income transit fare)
- **What it is:** A discount on all Innisfil Transit rides for low-income residents, plus two free return trips per month to the Innisfil Food Bank.
- **Who runs it:** Town of Innisfil (municipal)
- **Catchment:** Innisfil Transit service area / Innisfil residents
- **Disability hook (VERBATIM from the page):** "**Fare assistance** — If the cost of Innisfil Transit is a financial barrier, you may be eligible for our Fair Transit Program. This program supports **low-income residents** with access to transit by providing a discount on all rides to eligible passengers. You can find the eligibility requirements within the Fair Transit Program Application." → **NO-ELIGIBILITY-PROSE for disability on the web page itself.** Whether ODSP receipt auto-qualifies is stated only inside the linked Application PDF, which I flag as the open question (see Section 3).
- **Ages:** not stated
- **Cost / value:** "a discount on all rides"; plus "two free return trips to the Innisfil Food Bank each month"
- **How to apply:** "Apply for the Fair Transit Program" — Fair Transit Program Application
- **URLs:** https://www.innisfil.ca/resident-services/transportation-parking/transit — LOADED-OK 200. Application PDF NOT LOADED (link target not resolved from the stripped text).
- **Contact:** 705-436-3710 / inquiry@innisfil.ca
- **Currency evidence:** described on the same page that documents the July 1, 2026 fare restructure
- **Confidence:** medium — the program plainly exists and is current, but the disability hook is UNVERIFIED. Ship only if the Application confirms an ODSP/disability stream; otherwise this is a generic low-income program and OUT of scope per the inclusion rule.
- **Modality + provenance:** sitemap grep → direct fetch
- **New?** YES (candidate). Partly settles the **low_income_transit_fare** open cell for Innisfil.

### Free Accessible Parking with an Accessible Parking Permit — Town of Innisfil
- **What it is:** Holders of an Ontario Accessible Parking Permit park free in all Town-owned lots, including the paid beach/waterfront lots.
- **Who runs it:** Town of Innisfil, By-law Enforcement (municipal)
- **Catchment:** "Town-owned lots"; named lots include Innisfil Beach Park, Shore Acres Lot, Guest Road Lot
- **Disability hook (VERBATIM):** "**Parking is free in Town-owned lots with a valid accessible parking permit.**" And, under Innisfil Beach Park: "**Accessible parking spots are free if you have an Accessible Parking Permit**" — repeated verbatim under Shore Acres and Guest Road.
- **Ages:** not restricted
- **Cost / value:** REAL dollar value — Innisfil Beach Park otherwise charges "$10.60 per hour up to a maximum of $53.10" for cars/boat trailers; Shore Acres and Guest Road otherwise charge "$6.20 per hour up to a maximum of $39.80"
- **How to apply:** hold a valid Ontario MTO Accessible Parking Permit and display it; "You can request or renew an accessible parking permit from Ontario's Ministry of Transportation for free if you meet eligibility criteria."
- **URLs:** parent https://www.innisfil.ca/resident-services/transportation-parking — LOADED-OK (sitemap); child https://www.innisfil.ca/resident-services/transportation-parking/parking — LOADED-OK 200
- **Contact:** By-law Enforcement, 705-436-3710 ext. 5, inquiry@innisfil.ca — "Related contact(s)" block on the Parking page
- **Currency evidence:** page carries 2026 fee-schedule figures ($10.60/hr, $53.10 max, $310 accessible-space penalty) and the 2026 site footer
- **Confidence:** high
- **Modality + provenance:** sitemap grep → direct fetch; content sits inside "On this page" / "Open all" accordions
- **New?** YES. Settles **accessible_parking_municipal** for Innisfil with a quantified benefit.

---

## SECTION 2 — VERIFIED ABSENCES
(in progress — Innisfil and Essa complete)

### Town of Innisfil
- **snow_or_yard_assistance — VERIFIED ABSENT (source statement).** Method: source states the absence, in its own words. "**We don't provide windrow-clearing services at this time due to cost and impact on the property tax rate.** … **If you are physically unable to clear snow from your property, consider asking neighbours who may have a snowblower to help or searching for volunteer services.**" That is an explicit statement that the Town runs no snow assistance for people unable to clear snow. URL: https://www.innisfil.ca/resident-services/roads-sidewalks/snow-clearing — LOADED-OK 200.
- **property_tax_relief_disability — NOT SETTLED.** The Innisfil property-taxes page was enumerated in the sitemap but not fetched; see Section 3.

### Township of Essa
- **recreation_fee_subsidy — VERIFIED ABSENT.** Method: full sitemap enumeration (205 locs, sitemap.xml) + full-text fetch of the recreation tree. No fee-assistance / subsidy / affordable-recreation page exists in the sitemap; the recreation pages (/play-explore/recreation-programs-events/, /registered-programs/, /drop-in-programs/, /camp-programs/, /recreation-guide/) contain no subsidy language. URLs: https://essatownship.on.ca/sitemap.xml — LOADED-OK 200; https://essatownship.on.ca/play-explore/recreation-programs-events/camp-programs/ — LOADED-OK 200.
- **adapted_inclusive_recreation — VERIFIED ABSENT.** Method: full-text fetch of the camp/recreation pages and the accessibility index. The camps page describes staff certification ("First Aid & CPR, AODA, and HIGH FIVE®") and a 1:10 ratio but offers **no** inclusion worker, integration support, adapted programming or support-person provision. The Township's own accessibility index (/council-administration/accessibility/) is entirely AODA policy — Statement of Commitment, Multi Year Accessibility Plan 2025-2030, compliance reports — with no programs. URLs: https://essatownship.on.ca/council-administration/accessibility/ — LOADED-OK 200; https://essatownship.on.ca/play-explore/recreation-programs-events/camp-programs/ — LOADED-OK 200.
- **camp_subsidy — VERIFIED ABSENT.** Method: full-text fetch of /play-explore/recreation-programs-events/camp-programs/ — LOADED-OK 200. Camps listed (Sports Camp Jr/Sr, Basketball Camp Jr/Sr, Yoga & Arts Camp) with no subsidy, no inclusion support, no 1:1 provision.
- **snow_or_yard_assistance — VERIFIED ABSENT.** Method: full-text fetch of the snow page including its complete FAQ (13 Q&A captured). The FAQ covers responsibilities, priorities, mailboxes, sod damage, bins — and contains **no** assistance, windrow-removal or disability provision. URL: https://essatownship.on.ca/living-in-essa/roads-and-sidewalks/snow-removal/ — LOADED-OK 200.
- **accessible_parking_municipal — VERIFIED ABSENT.** Method: full-text fetch of the parking page. The page covers the overnight ban (Nov 1–May 1, 2–8 a.m.), general rules, and large-vehicle restrictions. **No** accessible-permit exemption, no free accessible parking, no time-limit exemption for APP holders. Essa has no paid municipal parking. URL: https://essatownship.on.ca/living-in-essa/parking/ — LOADED-OK 200.
- **low_income_transit_fare / specialized transit — VERIFIED ABSENT (Essa runs no transit of its own).** Method: full-text fetch. "County of Simcoe Linx Transit Route 2 (Wasaga Beach to Barrie) — The County of Simcoe provides transit services… The cost from Angus to Barrie is $2.00. Riders who use LINX Smartcards are offered a discount (10% per adult; 15% per Senior/Student)." The Township's transit page is a pointer to LINX only — LINX and the LINX Support Person Card are ALREADY CARRIED. No Essa community ride exists. URL: https://essatownship.on.ca/living-in-essa/transit/ — LOADED-OK 200.

---

## SECTION 3 — HUNT RECORD
### WordPress REST probe (`/wp-json/wp/v2/pages?per_page=1`), 8 domains
- townofbwg.com **404** · innisfil.ca **403** · newtecumseth.ca **200 (IS WordPress)** · adjtos.ca **200 (IS WordPress)** · essatownship.on.ca **404** · clearview.ca **404** · collingwood.ca **404** · wasagabeach.com **404**

### Sitemap probe (sitemap.xml / sitemap_index.xml / page-sitemap.xml / sitemap-index.xml)
- townofbwg.com — all four **404** (no sitemap; needs another route)
- innisfil.ca — sitemap.xml **200**, 482 locs (Drupal simple_sitemap)
- essatownship.on.ca — sitemap.xml **200**, 205 locs
- clearview.ca — sitemap.xml **200**, 702 locs (Drupal simple_sitemap)
- collingwood.ca — sitemap.xml **200**, 1207 locs (Drupal simple_sitemap)
- wasagabeach.com — sitemap.xml **200**, 388 locs
- **2984 URLs enumerated with zero WebSearch spend.**

### Pages fetched full-text (all HTTP 200 unless noted)
1. https://www.innisfil.ca/community-recreation/accessibility-inclusion — 200 — policy index only, NO programs
2. https://www.innisfil.ca/community-recreation/recreation-wellness-programs/registered-programs/fee-assistance-program — 200 — F.A.I.R., figures captured
3. https://www.innisfil.ca/resident-services/transportation-parking/transit — 200 — PSW free, WAV, Fair Transit
4. https://www.innisfil.ca/community-recreation/recreation-wellness-programs/camps — 200 — A.I.R. inclusion counsellors
5. https://www.innisfil.ca/resident-services/roads-sidewalks/snow-clearing — 200 — explicit absence
6. https://www.innisfil.ca/resident-services/transportation-parking/parking — 200 — free APP parking
7. https://essatownship.on.ca/council-administration/accessibility/ — 200 — policy only
8. https://essatownship.on.ca/living-in-essa/transit/ — 200 — LINX pointer only
9. https://essatownship.on.ca/play-explore/recreation-programs-events/camp-programs/ — 200 — no inclusion, no subsidy
10. https://essatownship.on.ca/living-in-essa/roads-and-sidewalks/snow-removal/ — 200 — no assistance
11. https://essatownship.on.ca/living-in-essa/parking/ — 200 — no APP provision
12. https://www.clearview.ca/accessibility — 200 (read pending)
13. https://www.clearview.ca/government-committees/accessibility — 200 (read pending)
14. https://www.clearview.ca/municipal-services/public-transit — 200 (read pending)
15. https://www.clearview.ca/parks-culture-recreation/recreation-leisure — 200 (read pending)

### Open threads
- Innisfil **Fair Transit Program Application** PDF not loaded — the disability hook (ODSP auto-qualification?) is unverified.
- Innisfil property-taxes page not yet fetched.
- townofbwg.com has no sitemap and no WP REST — needs a different route.

ran out of search: no

---
## SECTION 1 (continued) — CANDIDATES, batch 2

### Breaking Down Barriers — Independent Living Resource Centre (Collingwood)  ★ BEST FIND
- **What it is:** An accredited Independent Living Resource Centre and registered charity in Collingwood running independent-living skills, peer support, resource/referral and the **Direct Funding self-managed attendant services** intake for Simcoe, Grey and Bruce Counties.
- **Who runs it:** Breaking Down Barriers (charity; accredited member of Independent Living Canada). Charitable Registration # 11881 7246 RR 0001.
- **Catchment (source's words, from its own site):** "Located in Collingwood, ON, we are an accredited member of Independent Living Canada and provide a wide range of independent living skills programs, peer support activities, services and supports, resources and referrals **across Simcoe, Grey and Bruce Counties**." And, in the Town of Wasaga Beach's words: "We are located in Collingwood but serve **South Georgian Bay including Wasaga Beach, Clearview and the Town of the Blue Mountains** and Simcoe, Bruce and Grey Counties."
- **Disability hook (VERBATIM):** "Breaking Down Barriers is a registered charity and **inclusive agency serving individuals with visible and invisible disabilities. These diverse disabilities include physical, sensory, emotional and intellectual.**" Direct Funding: "This innovative government program enables **adults with physical disabilities** to become employers of their own attendants, assisting with routine activities of living such as dressing, grooming and bathing. **BDB supports the Direct Funding Program for Simcoe, Grey and Bruce Counties.** We work with individuals through the qualifying process and help them manage their care and elevate their independence under the program."
- **Ages:** disability programs not age-capped (the separate "Connecting with Seniors" stream is "geared to people aged 55 to 105" — that one stream skews 65+, the core IL/peer/Direct Funding programs do not)
- **Cost / value:** membership-based, free to participate; Direct Funding is the provincial self-managed attendant funding
- **How to apply:** Become a Member / contact the office; for Direct Funding, BDB "work[s] with individuals through the qualifying process"
- **Programs enumerated on the site:** Independent Living Skills · Peer Support · Direct Funding (Self-Managed Attendant Services) · Diabetes Information Group (with South Georgian Bay Community Health Centre) · Connecting With Seniors · Resources & Supports · a published **Disability Resource Guide**
- **URLs (all LOADED-OK 200):** parent https://breakingdownbarriers.ca/ · https://breakingdownbarriers.ca/programs-and-services/ · https://breakingdownbarriers.ca/programs-and-services/direct-funding/ · https://breakingdownbarriers.ca/programs-and-services/independent-living-skills/ · https://breakingdownbarriers.ca/programs-and-services/resources-and-supports/
- **Contact:** 234 Ste. Marie St., Collingwood, ON L9Y 3K5 · phone (705) 445-1543 ext 301 · fax (705) 445-1656 · toll free 1-800-843-6943 — from the site footer, and independently corroborated on the Town of Wasaga Beach accessibility page ("Phone: 705.445.1543 x 301 / Fax: 705.445.1656 / Toll free: 1.800.843.6943")
- **Currency evidence:** site advertises a **2026-2031 Strategic Plan** and a **2025-2026 Annual General Report**; the calendar shows dated upcoming events (Aug 25, Aug 26, Aug 28 2026); the Diabetes Information Group notes "In **2025**, we proudly expanded the program through a partnership with the South Georgian Bay Community Health Centre"; latest news dated Mar 10, 2026
- **Confidence:** HIGH — meets all six evidence tests. Entity verified on a source that is not itself (Town of Wasaga Beach's own accessibility page describes it and gives matching phone numbers); catchment stated by both sources; disability eligibility stated verbatim; contact verified twice; currency dated.
- **Modality + provenance:** Found via the Town of Wasaga Beach's curated `/our-organization/accessibility/` page, in its "Accessibility and Assistance Programs" block → then its own site → then WordPress REST enumeration of breakingdownbarriers.ca (`/wp-json/wp/v2/pages?per_page=100`) to list all 32 pages, zero WebSearch spend.
- **New?** **YES — not in the already-carried list.** This is the South Georgian Bay independent-living hub AND the local Direct Funding delivery agent for Simcoe/Grey/Bruce, which the scope explicitly names as a candidate ("only a LOCAL DELIVERY AGENT is a candidate" for provincial programs).

### Beachfront Mobi-Mats, Mobi-Decks and Mobi-Chairs — Town of Wasaga Beach
- **What it is:** The Town has purchased and installs beach-access matting and **beach wheelchairs ("Mobi-chairs")** at named beach areas on the world's longest freshwater beach.
- **Who runs it:** Town of Wasaga Beach (municipal), in collaboration with Ontario Parks; driven by the Town's Accessibility Advisory Committee
- **Catchment:** Town of Wasaga Beach beach areas; Beach Area 2, Beach Area 4 and Beach Area 5 are each named on the Beaches page as having an accessible Mobi-Mat
- **Disability hook (VERBATIM):** From the Beaches page — Beach Area 2: "a favourite family spot with great swimming, a picnic area, plenty of parking, washrooms, **an accessible mobi-mat**, a playground…"; Beach Area 4: "You'll also find washrooms, parking, a playground, picnic areas, and **an accessible Mobi-Mat** for a comfortable family day by the water."; Beach Area 5: "fully equipped with parking, picnic areas, a playground, washrooms, and **an accessible mobi-mat**." From the Accessibility page, listed under "Accessibility Accomplishments": "**Beachfront Mobi-Mats & Mobi-Chairs**". And: "Select beach areas include mobi-mats, accessible washrooms, and nearby parking to make it easier to experience the sand, water, and scenic views of Georgian Bay."
- **Ages:** not restricted
- **Cost / value:** free to use; the Town's investment is quantified — "**Since 2015, the Town, in collaboration with Ontario Parks, has purchased and installed 14 Mobi-mats, two Mobi-decks and four Mobi-chairs.** In 2024, the Town's Accessibility Committee received Council approval to invest **$7500** to purchase two Mobi-Wings and two Mobi-Decks… In 2025, the Town's Accessibility Committee received Council approval to invest **$10,000** in an additional 25-foot Mobi-Mat and six additional Mobi-Decks."
- **How to apply:** NOT PUBLISHED — the pages do not state a borrowing/booking route for the four Mobi-chairs. This is the single weakness. The 2025 news release notes "funds have also been set aside to improve signage and communications at Ontario Parks, to better inform and educate people on how to access the Town's Mobi-mats."
- **URLs:** parent https://www.wasagabeach.com/our-organization/accessibility/ — LOADED-OK 200; child https://www.wasagabeach.com/programs-services/beaches/ — LOADED-OK 200; news https://www.wasagabeach.com/news/posts/town-of-wasaga-beach-rallies-to-make-the-worldslongestfreshwaterbeach-more-accessible/ — LOADED-OK 200
- **Contact:** Town of Wasaga Beach, 30 Lewis Street, Wasaga Beach ON L9Z 1A1, 705.429.3844 (site footer); Accessibility Advisory Committee chair named as Fred Heyduk in the news release
- **Currency evidence:** news release **dated Feb 27, 2025** with 2024 and 2025 Council funding approvals; the Beaches page carries the 2026 site build and live beach-water-testing status
- **Confidence:** medium-high on existence (dated, quantified, Council-approved, named on three separate Town pages); **low on the operational layer** — no published route to borrow a Mobi-chair, so this is an amenity we can tell a caregiver exists but cannot yet tell them how to book.
- **Modality + provenance:** wasagabeach.com sitemap.xml (388 locs) → path grep for `mobi|accessib` → Town accessibility page → its "Accessibility Accomplishments" list → news release
- **New?** YES. Settles the **adaptive equipment / beach wheelchair** cell for Wasaga Beach — which the brief flagged as "a very likely beach-wheelchair site". It is.
