# Niagara W1 — Modality 01_municipal — WEST/RURAL SUB-SWEEP
**Scope:** Grimsby · Lincoln · West Lincoln · Wainfleet · Pelham · Niagara-on-the-Lake
**Agent:** FINDER sub-agent (Opus). Started 2026-08-21. STATUS: IN PROGRESS.

> This file is written incrementally. If it ends mid-sweep, the sweep was cut short.

## 1. Grimsby

**Site shape:** Umbraco / GovStack (`www.grimsby.ca`), path form `/section/page/`. Sitemap at `https://www.grimsby.ca/sitemap-xml/` (LOADED-OK, 165,242 bytes, 717 URLs, root `<lastmod>2026-08-17`). Enumerated + keyword-grepped. No server-side site search.

### Grimsby recreation programme fee assistance (discretionary, unnamed)
- **What it is:** Grimsby will review fee-assistance options for a recreation programme if you ask before you register — but it is a discretionary staff review, not a named or published programme.
- **Who runs it:** Town of Grimsby, Community Services (recreation) — municipal.
- **Which municipality:** Town of Grimsby.
- **Catchment:** Grimsby recreation registrants (residents get the earlier registration window; the assistance sentence is not restricted by residency in its own words).
- **Disability hook:** NONE. There is no disability eligibility prose. This is a general-hardship route, in-scope only as routing knowledge for a family that cannot afford a programme fee.
- **Ages:** not stated. (Separately, a **universal 15% age-based price reduction** applies to children/youth 0–18 and older adults 55+ — see the caution below.)
- **Cost / value:** not published. "assistance options" is not quantified.
- **How to apply:** contact Community Services **before registering** — 905-945-1288 (registration/recreation line), or in person at the Major Refrigeration Peach King Centre.
- **URLs:**
  - Parent: `https://www.grimsby.ca/parks-recreation-and-culture/leisure-guide/` — LOADED-OK (HTTP 301→200, 72,024 bytes)
  - Child (**where the text actually lives**): `https://canva.link/f05djkg7gulo2hu` → resolves to `https://www.canva.com/design/DAHQNq4XYEY/B5QtsVunvG_p0Uc-IpWmKA/view` — LOADED-OK, 320,231 bytes of HTML; JS flipbook, but the text nodes are in the bootstrap JSON in the DOM and were extracted.
- **Contact:** 905-945-1288 (recreation registration, per the Leisure Guide and the Winter 2026 guide news post).
- **Currency evidence:** the guide is titled **"Fall 2026 Leisure Guide"**; its body carries Fall-2026 session dates (Sept 3, Oct 12–19, Nov, Dec 28–31) and "Applications for 2027 seasonal positions will begin being accepted in December". The linking page states "Recreation Programs open for Grimsby residents August 19 at 9:00 a.m." — i.e. two days before this sweep.
- **Confidence:** **high** that the sentence exists and is current; **low** on what it actually delivers (no amount, no test, no form).
- **Already carried?** grep of `data/local_resources.csv` + `data/programs.csv` for Grimsby/CSSN/Red Cross Niagara/GBF: **no match. New.**
- **VERBATIM (this is the whole programme):**
  > "If you require financial assistance for program fees, please contact us and we will review assistance options prior to registration."

> ⚠ **THIS REFUTES PHASE A FOR GRIMSBY.** Phase A recorded "no recreation fee assistance" for all six. Grimsby has a live, discretionary one — and it is published **only inside a Canva-hosted flipbook guide**, on no HTML page of grimsby.ca. This is exactly the collapsed/JS-embedded trap the brief warned about, in a new form (Canva rather than an accordion). A fetch-only sweep of grimsby.ca pages returns a clean, confident, WRONG absence.

> ⚠ **TRAP FOR THE ANSWER LAYER — "subsidy" means two different things in Grimsby.** The 2026 fee by-law's Schedule Q says: *"D. A 15% subsidy applies to children/youth (0–18) and older adult (55+) programs."* That is a **universal age-based price reduction baked into the fee-setting model**, not income-tested help. Do not let a family read "Grimsby subsidises programs" as "Grimsby will means-test my fee." Source: `https://media-001-ca.cdn.govstack.com/grimsbylibrary-005-ca/media/svwbkrw5/schedule-q-community-services-program-fees-methodology.pdf` — LOADED-OK, 203,324 bytes, 1 page, PDF modDate `D:20251205133501-05'00'`.

### Niagara Transit Plus (NT+) microtransit — Grimsby's in-town answer
- **What it is:** an on-demand shared-ride public transit service that **does** let a Grimsby resident travel **within** Grimsby — unlike specialized transit, which does not.
- **Who runs it:** Niagara Region Transit / Niagara Transit Commission — regional. Described here on the Town of Grimsby's own page.
- **Which municipality:** Grimsby (and, per this page, Lincoln, Pelham, Wainfleet, West Lincoln).
- **Catchment (source's words):** "This service allows residents to travel anywhere within Grimsby, Lincoln, Pelham, Wainfleet, and West Lincoln, and to connect to conventional transit at the St. Catharines Bus Terminal, Welland Bus Terminal, and Port Colborne City Hall."
- **Disability hook:** none in the eligibility — it is general public transit. Its relevance is as the **remedy for the specialized-transit in-town exclusion**, and the Town flags an accessibility route: "For accessibility assistance please contact Town Hall at (905) 945-9634."
- **Ages:** not stated.
- **Cost / value:** "All rides are harmonized at $3.50 for both inter- and intra-municipal trips."
- **How to apply:** no application. Book in the NT+ app (Google Play / Apple App Store) or call 1-833-678-5463. "Rides can be booked up to seven days in advance." Hours "Monday to Saturday, 7 a.m. to 11 p.m."
- **URLs:** `https://www.grimsby.ca/living-in/transportation/` — LOADED-OK, 99,684 bytes.
- **Contact:** 1-833-678-5463; Town Hall accessibility line 905-945-9634.
- **Currency evidence:** page links "2025 Transit Statistics" and a "2025 Micro Dashboard"; the $3.50 harmonized fare matches the current NT+ fare structure. No `Last-Modified` header served.
- **Confidence:** high (first-party municipal page, internally consistent, fare stated).
- **Already carried?** No match. New.

### Niagara Specialized Transit — the in-town exclusion IN GRIMSBY'S OWN WORDS
- **Verbatim, on grimsby.ca:** > "Please note that Specialized Transit **cannot travel within Grimsby**, but can transit to and from the other 11 municipalities. Visit the Niagara Specialized Transit webpage for more information on the program, including eligibility criteria and the application process, or call 1-833-678-5463."
- Also verbatim: "Specialized Transit service is an application-based shared-ride service designed to cater to the needs of residents in Niagara who have disabilities and cannot use conventional bus services. Niagara Specialized Transit operates year-round. Monday to Saturday: 7 a.m. - 11 p.m. Sunday: Closed."
- **Significance:** Grimsby is one of the six towns that reproduces the exclusion first-party. It is also the **only one of my six that pairs the exclusion with the NT+ microtransit remedy on the same page** — i.e. Grimsby's page is the good model. Confidence: high.

### Community Support Services of Niagara (CSSN) — volunteer driver transportation
- **What it is:** volunteer drivers give paid rides to medical appointments, banking and grocery shopping.
- **Who runs it:** Community Support Services of Niagara (CSSN) — charity / non-profit. Listed on the Town of Grimsby transportation page.
- **Which municipality:** Grimsby (CSSN's own catchment is west Niagara; the Town publishes it as a Grimsby option).
- **Catchment:** as published by Grimsby, residents "who wish to remain in their homes."
- **Disability hook (QUOTED):** > "Community Support Services of Niagara (CSSN) is a non-profit agency that provides transportation services to **seniors 60 years of age or older, or adults with disabilities** who wish to remain in their homes."
- **Ages:** 60+, **or** adults with disabilities (no age floor stated for the disability stream).
- **Cost / value:** "A flat rate fee is charged for local rides. Rates for rides outside local area are based on actual mileage." Amount not published by the Town.
- **How to apply:** "CSSN requires five days' notice to arrange for rides." Office 905-563-9501 ext. 24; toll-free 1-877-563-8523.
- **URLs:** `https://www.grimsby.ca/living-in/transportation/` — LOADED-OK, 99,684 bytes.
- **Contact:** 905-563-9501 ext. 24 / 1-877-563-8523 (from the Grimsby page).
- **Currency evidence:** none dated on the Grimsby page. **Needs first-party confirmation at CSSN itself** — the same page carries two provably dead facts (below), so its currency is not trustworthy on its own.
- **Confidence:** **medium.** The org and the disability eligibility are almost certainly real, but the fare, the 5-day notice and the extension should be re-verified at CSSN before being carried.
- **Already carried?** No match. New (an adult-with-disabilities volunteer-driver service in west Niagara is a genuine gap-filler).

### Canadian Red Cross Grimsby Accessible Transportation Program — ⚠ CARRIES A DEAD REFERENCE
- **What it is:** as published, Red Cross transportation for people who cannot use public transit or private means.
- **Who runs it:** Canadian Red Cross, in a partnership the Town names — charity.
- **Which municipality:** Grimsby.
- **Disability hook (QUOTED):** > "The Canadian Red Cross provides transportation for the frail, elderly and disabled in the community. The service is for those unable to use public transportation or private means, provided through a partnership between the Canadian Red Cross, Town of Grimsby and the **Hamilton Niagara Haldimand Brant LHIN**."
- **How to apply:** "Applications available at: 905-680-4099 ext.7249"
- **URLs:** `https://www.grimsby.ca/living-in/transportation/` — LOADED-OK, 99,684 bytes.
- **Currency evidence:** **NEGATIVE.** The named funder, the HNHB **LHIN**, no longer exists — LHINs were wound into Ontario Health / Ontario Health atHome. A live page naming a dissolved funder is a strong staleness signal.
- **Confidence:** **low.** Do NOT carry as live without confirming with the Red Cross directly. Flag as a lead, not a row.
- **Already carried?** `loc_red_cross_transport_burlington` exists for Burlington — a **different** branch/geography. The Grimsby one is not carried.

### Joint Accessibility Advisory Committee (JAAC) — a five-of-six shared body
- **What it is:** the AODA-mandated accessibility advisory committee, run jointly by six Niagara municipalities instead of one each.
- **Who runs it:** the six member towns — municipal.
- **Catchment (QUOTED):** > "The Joint Accessibility Advisory Committee is comprised of representatives from six partner municipalities in Niagara: **Grimsby, Lincoln, Niagara-on-the-Lake, Pelham, Thorold, and West Lincoln.** The committee's mandate is to promote equal opportunity and accessibility by identifying and removing barriers for people with disabilities."
- **How to apply:** not an application — it is the route for raising an accessibility barrier. "For information about the JAAC, contact the Office of the Clerk at 905-945-9634."
- **URLs:** `https://www.grimsby.ca/town-hall/accessibility/` — LOADED-OK, 106,001 bytes.
- **Note for the other municipality sections:** this covers **five of my six** (all but **Wainfleet**). Wainfleet is not a JAAC member.
- **Confidence:** high. **Already carried?** No match. New.
- Also on that page: accessible-format request route — "Should you require a document in an accessible format please complete the following online accessibility request." 2025 Progress Report and 2025 Accessibility Compliance Report published.

### Grimsby property tax office — the municipal counter (no relief advertised)
- **Tax office:** Finance Department – Property Taxes. **Phone 905-945-9634. Email taxes@grimsby.ca.**
- **Page:** `https://www.grimsby.ca/living-in/property-taxes/` — LOADED-OK, 98,066 bytes; children `/paying-your-property-taxes/`, `/property-tax-due-dates-and-penalties/`, `/tax-rates/`, `/property-assessment/`, `/finance-forms/`, `/tax-sale/`, `/water-calculator/` all present in the sitemap.
- **What is NOT there:** no mention anywhere in the property-tax section of the **Niagara Region low-income seniors / persons-with-disabilities tax relief (ODSP-linked, Feb 28 deadline)**, no rebate form, no deferral, no Municipal Act s.357/358 route. Grimsby publishes a "2026 Tax Bill Flyer" and a tax-sale page but no relief page.
- **Additional town-specific relief found:** none.
- **Confidence:** high on the contact; high on the absence at the sitemap+page grain.

### VERIFIED ABSENCES — Grimsby

**A1. No municipal snow-clearing assistance for people with medical conditions or disabilities — EXPLICIT FIRST-PARTY REFUSAL.**
- **Grain:** the Town's own Snow Removal page, which is the Town's complete public statement on winter maintenance (it is a single page with an exhaustive FAQ accordion, and the accordion contents WERE in the DOM and were read).
- **Method:** `curl --compressed` of the page + full-DOM text extraction of the collapsed FAQ panels; plus sitemap enumeration of `/living-in/roads-and-sidewalks/*` confirming Snow Removal is the only winter page.
- **Source:** `https://www.grimsby.ca/living-in/roads-and-sidewalks/snow-removal/` — LOADED-OK, HTTP/2 200, 121,966 bytes. No `Last-Modified` header served (GovStack CDN); currency is inferred from the page's live enforcement references.
- **VERBATIM refusal #1 (driveway windrow):**
  > "Road snow pushed by the plow into your driveway cannot be avoided. **The Town will not clean off snow from your driveway entrance. If you have a medical condition, please contact family, neighbours, or contractors that are able to assist with snow removal.**"
- **VERBATIM refusal #2 (medical access):**
  > "Getting to the airport, doctor's appointment, or have medical conditions are **non-emergency situations. Town plow operators cannot respond to these requests** as they work within their designated areas to clear snow. Contact relatives or neighbours to maintain your property access or taxi service for transportation to your appointments."
- **"No programme" vs "no help":** this is the strongest form — **no programme AND an explicit statement that no help will be given**, with the Town naming family/neighbours/contractors/taxi as the substitute. There is no charity referral, no waiver clause, no discretionary route. A family asking Grimsby for windrow help gets "no."

**A2. Sidewalk clearing is UNIVERSAL in Grimsby — this is NOT an absence, and it materially changes the answer.**
- **VERBATIM:** > "The Town of Grimsby, Operations Centre is the main snowplow operations for municipal roadways and **all sidewalks** and town-owned parking lots."
- Confirmed by the fleet description: "The Town's plow trucks **and sidewalk plows** are equipped with GPS devices…"; and by the scale figure on the transportation page: "93 kilometres of sidewalk."
- **The resident's own obligation, verbatim:** > "The Town does not clear residents' sidewalks that branch off from the Town's sidewalks onto private property. **Property owners are responsible for clearing the snow from these sidewalks.**" Also: "Please ensure snow is cleared away from fire hydrants if located at your property."
- **Net for a family:** in Grimsby a person with a disability does **not** need help clearing the public sidewalk (the Town does it) — the unmet need is the **driveway windrow and the private walkway**, and for those the Town has refused. Grain: the Snow Removal page + the Transportation page. Method: curl + DOM text.

**A3. No municipal property-tax relief programme and no mention of the regional one.**
- **Grain:** the whole `/living-in/property-taxes/` branch of grimsby.ca (7 child pages, all enumerated from the sitemap).
- **Method:** sitemap enumeration + keyword grep of the URL list (`relief|rebate|defer|assist|senior|disab|low-income|357|358`) → zero hits; plus loading the section landing page and reading it in full.
- **Source:** `https://www.grimsby.ca/living-in/property-taxes/` (LOADED-OK 98,066 bytes) and the sitemap (165,242 bytes).
- **"No programme" vs "no help":** the help EXISTS (it is regional and applied for at the town counter), but **Grimsby does not tell anyone it exists**. This is a proactivity finding: the family must already know to phone `taxes@grimsby.ca` / 905-945-9634. Absence is of *advertising*, not of *entitlement*.

**A4. No adapted/inclusive recreation programming, no inclusion support worker, and no camp 1:1 support — at the Leisure Guide grain.**
- **Grain:** the complete text of the **Fall 2026 Leisure Guide** (2,281 extracted text nodes — the entire published programme catalogue) plus the `/parks-recreation-and-culture/*` sitemap branch (~50 URLs).
- **Method:** Canva bootstrap-JSON text extraction (the guide is a JS flipbook; text nodes recovered from the DOM), grepped for `inclusi|adapt|special need|1:1|one-on-one|disab|accommodat|support worker|accessib`.
- **Result:** the only hits are a HIGH FIVE® staff-certification blurb ("support inclusion"), a 55+ club mission statement ("welcoming, inclusive"), and a cardiac-programme waiver. **There is no adapted swim, no inclusion support worker, no 1:1 camp support offer, and no accommodation-request line anywhere in the guide.**
- Winter Break Camps (Camp Mikinawk, ages 4–6.5 and 6.5–12, $50/day, Dec 28–31) are published with **no** inclusion-support or accommodation language and **no** subsidy line.
- **"No programme" vs "no help":** unsettled and worth a phone call. The general fee-assistance sentence exists (above) and 905-945-1288 is the live human route, but Grimsby publishes **nothing** about supporting a disabled child in a Town programme. **This is the single most likely place a Grimsby family is being under-served, and it cannot be closed from the web.**

**A5. No accessible-parking benefit beyond the provincial permit.**
- **Grain:** the parking page + Parking By-law 16-82 / By-law 25-53 Schedule B as described on it.
- **Method:** curl + read; sitemap grep for `parking` (only `/town-hall/municipal-law-enforcement/parking/` and lot pages).
- **Source:** `https://www.grimsby.ca/town-hall/municipal-law-enforcement/parking/` — LOADED-OK, 101,600 bytes. The accessibility page mentions only "Enforcement of increased fines for misuse of Disabled Person Parking permits and designated parking spaces" — i.e. enforcement, not a benefit.
- **No programme, and no evidence of informal help either.** No free/extended parking for permit holders, no on-street designated-space request route published.

**A6. No municipal vulnerable-person / special-needs registry.**
- **Grain:** every `/living-in/emergency-services-and-safety/*` page in the sitemap (11 URLs incl. Fire Department and its 6 children, Emergency Management, Emergency Preparedness).
- **Method:** sitemap enumeration + keyword grep (`registry|vulnerab|special need|register`) → the only `registry` hit in the whole 717-URL sitemap is `/town-hall/mayor-and-council/conflict-of-interest-registry/`.
- **Source:** the Grimsby sitemap (165,242 bytes) + `.../emergency-support-and-services-in-grimsby-niagara/` (LOADED-OK, 96,822 bytes).
- **"No programme" vs "no help":** the Town instead publishes a **referral list**: 2-1-1 / 211.ca (Niagara Assertive Street Outreach, housing/homelessness), **GBF Community Services, 40 Elm Street, Grimsby, 905-309-5664** ("Social Service Programs, Hostels/Homelessness Prevention & Emergency Assistance"), Niagara Region 1-800-263-7215, and a link to apply for provincial **Emergency Assistance**. So: no registry, but a real referral spine. Confidence high.

**A7. No water/utility arrears, leak-forgiveness or low-income credit programme.**
- **Grain:** the `/living-in/water-services/*` branch (8 URLs: billing, payment options, finance forms, conservation and leak detection, backflow, wastewater, quality, meter replacement) + `/living-in/property-taxes/water-calculator/`.
- **Method:** sitemap enumeration + keyword grep (`relief|arrear|forgive|credit|assist|low-income|hardship`) → zero.
- **Note:** a "water conservation and leak detection" page exists but is advice, not forgiveness. Not read line-by-line — grain is the URL set, not the page bodies. Confidence medium-high.

**A8. No home-accessibility / ramp grant and no building-permit fee waiver for accessibility work.**
- **Grain:** the `/build-and-invest/building-division/*` branch (12 URLs) + `/town-hall/rates-and-fees/` + Schedule C (Building) of the 2026 fee by-law.
- **Method:** sitemap enumeration + keyword grep (`ramp|accessib|grant|waive|exempt|hardship`) → the only `ramp` hit is a news post about skateboard ramps on road allowances. The Town's grant pages are **Community Development Grant Program** and **Community Project Grant Program** — both organisation-facing community grants, not household accessibility grants.
- **"No programme" vs "no help":** no evidence of either. Not settled whether a permit fee can be waived on request — the fees by-law schedules were not read line-by-line for a discretion clause. Confidence medium.

**A9. Two provably stale facts on Grimsby's Transportation Options page.**
- `https://www.grimsby.ca/living-in/transportation/transportation-options-in-grimsby/` — LOADED-OK, 95,945 bytes — still lists **"Greyhound Canada Transportation provides daily bus service"**. Greyhound Canada ended all Canadian operations in May 2021. Same page carries a typo ("transportaiton") suggesting it has not been edited in a long time.
- The Leisure Guide page still carries a legacy Issuu link whose own title attribute reads "Fall 2020 Recreation Guide" (`https://issuu.com/townofgrimsby/docs/recreation_guide`; Issuu reader3 metadata: `originalPublishDate 2020-11-26`, 9 pages). The *current* guide link beside it is correct.
- **Why it matters:** a family reading grimsby.ca's transportation page is told to consider an intercity carrier that has not run in five years, on the same page where the real answers (NT+, CSSN, Red Cross) sit. Method: curl + DOM text + Issuu reader3 JSON.

---

## 2. Lincoln
_pending_

## 3. West Lincoln (Township of West Lincoln, Smithville)

**Site shape:** Umbraco / GovStack (`www.westlincoln.ca`), path form `/section/page/`. Sitemap `https://www.westlincoln.ca/sitemap-xml/` — LOADED-OK, 128,923 bytes, 535 URLs, root `<lastmod>2026-08-21` (today). Enumerated + keyword-grepped. Site was recently relaunched — a live banner reads "Welcome to our new website!"
**Township office:** 318 Canborough St., Box 400, Smithville, ON L0R 2A0 · **905-957-3346** · Infrastructure ext. 5139 · Community Services (recreation/camps) ext. 4682 · Treasury **treasury@westlincoln.ca** · parking appeals `ampappeals@westlincoln.ca`.

### YMCA Helping Hands — 1:1 inclusion support at day camp ⭐ HIGHEST-VALUE FIND IN THIS SUB-SWEEP
- **What it is:** a 1:1 program support counsellor assigned to a child with a disability so they can attend YMCA day camp alongside their peers.
- **Who runs it:** YMCA of Niagara — **charity**. Reached first-party from the Township of West Lincoln's own Day Camps page (the Township and the YMCA are running the West Lincoln March Break camp together).
- **Which municipality:** the YMCA link is published by **West Lincoln**; the programme itself is YMCA-of-Niagara-wide, so it reaches all twelve Niagara municipalities. Carry it as regional, surfaced via West Lincoln.
- **Catchment:** YMCA of Niagara day-camp locations across Niagara; the West Lincoln Community Centre (177 West Street, Smithville) is one of them for March Break 2026.
- **Disability hook (QUOTED):**
  > "Our Helping Hands program offers **1:1 support for children with physical and/or, developmental disabilities, mental health or behavioural considerations** so they can enjoy a positive and supportive camp experience alongside their peers."
  > "The 1:1 Helping Hands program may be a good fit for your child if: Extra support is required at school · Extra support is required at home for basic care such as dressing and toileting · **A disability exists that may affect their safety in our program** · They require frequent breaks from group settings to support their self-regulation · **They are unable to remain in a group setting in a 1:12 ratio independently**"
- **Ages:** 5–12 years.
- **Cost / value (QUOTED):** > "Through the support of our Stronger Together Campaign and other philanthropic efforts, the YMCA is able to offer the Helping Hands program to participants at a fee **less than the true cost** of a one to one support program. The weekly fee for the campers in the Helping Hands program will be **$360/week**, prorated for shorter weeks impacted by holidays."
- **How to apply — THE ORDER MATTERS AND IS PUBLISHED:**
  1. > "Families who are applying for subsidy from the Niagara Region should **first complete the subsidy process for Helping Hands prior to contacting the YMCA**."
  2. Register for **"Helping Hands Intake" online** when camp registration opens — this is a **waitlist, not a place**: "This does not guarantee you a spot in the program but puts you on the waitlist."
  3. Email the YMCA Integration Team to discuss.
- **The honest caveat, QUOTED (this is the bit a family must hear):**
  > "Please note, while we do our best to support all children, **we recognize that we may not be able to meet the needs of every child. Limited spaces overall and a limited number of weeks are available, and are subject to securing appropriate staff.**"
- **The fallback when the Y cannot staff it (QUOTED):**
  > "If the YMCA is unable to support a camper in the Helping Hands program due to availability or the child's unique needs, some families may be eligible to **provide their own 1:1 independent personal support worker** for their child. Independent Personal Support Workers are arranged for and paid directly by the families and are subject to meeting specific YMCA requirements. **Arrangements for Independent Personal Support Workers must be finalized and approved by the YMCA by June 1, 2026** in order for us to complete all necessary screening and training requirements."
  → **This is a Passport / SSAH / respite-funding hook.** A family with Passport or SSAH money can pay a PSW to accompany the child, but the deadline is a hard June 1.
- **URLs:**
  - Parent (municipal, LOADED-OK 81,531 bytes): `https://www.westlincoln.ca/recreation-and-leisure/day-camps/`
  - Child: `https://ymcaofniagara.org/programs/day-camp/helping-hands/` — LOADED-OK, **1,413,325 bytes**, `Last-Modified: Fri, 21 Aug 2026 16:41:35 GMT`
  - Registration: `https://ymcaniagarawl.campbrainregistration.com` (West Lincoln March Break location)
- **Contact:** YMCA Integration Team (email address is obfuscated on the page); Day Camp office **(905) 934-9755 ext. 280**.
- **Currency evidence:** page content stamp `2026-04-01T09:16:59-04:00`; live `Last-Modified` of today; the PSW deadline reads "June 1, **2026**"; the West Lincoln March Break dates are "March 16 – 20, **2026**".
- **Confidence:** **high.**
- **Already carried?** grep of `local_resources.csv` + `programs.csv` for "Helping Hands" returns only `prog_helping_hands_orillia_meals` (Meals on Wheels, Orillia — unrelated). **New.**

### YMCA of Niagara — Subsidy and Financial Assistance for day camp (three stacked routes)
- **What it is:** three separate ways to cut or cover YMCA day camp fees.
- **Who runs it:** YMCA of Niagara (charity) + Niagara Region (regional fee subsidy) + Canadian Tire Jumpstart (charity).
- **Catchment (QUOTED):** > "**No one is denied access to a YMCA program or service due to an inability to pay.**"
- **Disability hook:** the assistance itself is income-tested, not disability-tested — but it is the **gateway to Helping Hands**, and the page says so: > "**If your child requires additional support in camp, approval must be received from the Niagara Region.** For more information about Helping Hands please visit this webpage."
- **How to apply:** (a) **Niagara Region fee subsidy** — new families apply through the Region; existing recipients contact their caseworker directly. Then register at `ymcadaycamp.ca` and email the camp office naming your campers. Notably: "Day Camp payments can be set up on a **delayed system** to support families applying for subsidies… your payments will not be charged until the set payment date, giving you time to get your subsidy form in." (b) **Canadian Tire Jumpstart** — "select **Sports Camp** as your Activity, and the **YMCA of Niagara (3-300 Bunting Road)** as the Organization Payee." (c) **YMCA Stronger Together Campaign** — contact the Day Camp office.
- **URLs:** `https://ymcaofniagara.org/programs/day-camp/financial-assistance/` — LOADED-OK, 1,420,450 bytes, `Last-Modified: Fri, 21 Aug 2026 16:41:37 GMT`; content stamp `2026-04-01T08:54:42-04:00`. Reached from `https://www.westlincoln.ca/recreation-and-leisure/day-camps/`.
- **Contact:** (905) 934-9755 ext. 280.
- **Confidence:** high. **Already carried?** No match. New.
> ⚠ **SCOPE TRAP:** this assistance attaches to the **YMCA** March Break camp at the West Lincoln Community Centre. The **Township's own Summer Day Camp** (ages 4–12, June 29 – Aug 21, $185/week) publishes **no** subsidy route and **no** inclusion support. Do not let one imply the other.

### West Lincoln property tax relief — low-income seniors and low-income disabled persons ⚠ IN A COLLAPSED ACCORDION
- **What it is:** the Township's published pointer to the tax-deferral relief for people who are 65+ or disabled.
- **Who runs it:** the rules are **Niagara Region's**; West Lincoln is the counter. Municipal + regional.
- **Which municipality:** Township of West Lincoln.
- **Disability hook (QUOTED, in full — this is the entire published text):**
  > "**Low income seniors and low income disabled persons** — If you are over the age of 65 **or are disabled**, you may qualify for a **delay of a portion of your property taxes**."
- **Ages:** "over the age of 65 **or** are disabled" — the disability stream has no age floor stated.
- **Cost / value:** not published by the Township. A *deferral*, not a rebate, in these words.
- **How to apply:** the Township does **not** publish a form or a deadline for this one. Its only link is "Learn more about property tax relief for a disabled person" → `https://www.niagararegion.ca/government/budget-taxes/default.aspx` — the Region's generic budget-and-taxes landing page, **not** the relief page. A family clicking it lands nowhere useful.
- **URLs:** `https://www.westlincoln.ca/living-here/property-taxes/property-tax-relief-programs/` — LOADED-OK, 85,480 bytes.
- **Contact (the actual counter):** Treasury, **treasury@westlincoln.ca**, 905-957-3346; 318 Canborough St., Smithville.
- **Currency evidence:** none dated on the page. The link target is generic, which is itself a mild staleness signal.
- **Confidence:** **high** that West Lincoln publishes it (it is the **only one of my six that does**); **low** on the operational detail, which the Township does not carry.
- **Already carried?** No match. New.
> ⚠ **THE TRAP, MEASURED HERE:** this text sits inside `<div class="collapse">` with `aria-expanded="false"` — a **collapsed JavaScript accordion**. It is in the DOM (recovered by `curl --compressed` + full-DOM text extraction), but it is invisible to a reader who does not click, and invisible to any tool that renders only visible text. This is the exact failure mode the brief flagged, found live.

### West Lincoln s.357/358 tax cancellation — "Cancellation or Refund of Taxes"
- **What it is:** the Municipal Act route to have taxes cancelled, refunded or reduced when the property's status changes.
- **Disability hook:** **NONE as published.** West Lincoln lists only "damage, fire or demolition" as triggers — it does **not** publish the sickness/extreme-poverty ground that s.357(1)(d.1) provides and that Lincoln does publish (see the Lincoln section).
- **How to apply (QUOTED):** > "please complete an Application for Tax Adjustment, including reason for application, effective dates, dated and signed by the applicant and **email to treasury@westlincoln.ca**. **Applications must be received by the last day of February of the year following the change.**"
- **URL:** same page, LOADED-OK 85,480 bytes. **Confidence:** high. **Already carried?** No match.
- Also published on the same page: Ontario Senior Homeowners' Property Tax Grant (up to $500, 1-866-668-8297), Farm Property Tax Class (Agricorp 1-888-247-4999), Managed Forest, Conservation Land, registered-charity rebate.

### Niagara Transit — Extreme Weather Relief (free rides to warming locations)
- **What it is:** free transit rides during an extreme-weather advisory, to a named warming location only.
- **Who runs it:** Niagara Transit — regional; published first-party by West Lincoln Fire Services.
- **Which municipality:** West Lincoln (destinations are West Lincoln facilities).
- **Catchment / eligibility (QUOTED):** > "Niagara Transit - Extreme Weather Relief will provide **free transportation to anyone** heading to the West Lincoln Community Centre or West Lincoln Public Library Branches to seek relief from the cold **during extreme weather advisories**."
- **Disability hook:** none in eligibility — but the page names who is at risk: "infants and children, seniors, people living in poverty or without shelter, and people who work or exercise outdoors."
- **Caveat (QUOTED):** > "this free service **only applies during extreme weather advisories**, is only for travel to these approved locations…, **is subject to availability** and provided you are travelling within preapproved travel rules."
- **How to apply:** book through Niagara Region Transit booking agents — **905-685-4228 ext. 1 (1-833-678-5463)** or the Niagara Transit Plus App.
- **Warming locations published:** West Lincoln Community Centre, 177 West Street, Smithville — **open daily 9 a.m. to 9 p.m.**; Smithville Library (177 West Street), Caistorville Library (9549 York Street), Wellandport Library (5042 Canborough Road). Explicit limit: "These are **not** emergency shelters with social services. Anyone seeking overnight shelter should call **2-1-1**."
- **URLs:** `https://www.westlincoln.ca/living-here/fire-services/emergency-planning/cold-weather-relief/` — LOADED-OK, 87,854 bytes. (Sibling: `/hot-weather-relief/`.)
- **Confidence:** high. **Already carried?** No match. New.

### West Lincoln Community Care (WLCC)
- **What it is:** local emergency assistance and rent subsidy for West Lincoln residents.
- **Who runs it:** West Lincoln Community Care — charity. Named by the Township.
- **Catchment (QUOTED):** > "At West Lincoln Community Care we provide **emergency assistance and housing assistance (rent subsidy)** etc. to **residents of West Lincoln**."
- **Disability hook:** none published by the Township. Routing knowledge.
- **How to apply:** the Township links only to the WLCC website; it publishes no phone or address. **Unresolved — needs a first-party WLCC leg.**
- **URLs:** `https://www.westlincoln.ca/living-here/social-services-and-housing/` — LOADED-OK, 76,867 bytes.
- **Confidence:** medium (org exists and is named first-party; operational detail not obtained). **Already carried?** No match. New.

### VERIFIED ABSENCES — West Lincoln

**B1. No municipal snow-clearing assistance — EXPLICIT FIRST-PARTY REFUSAL (this is the West Lincoln equivalent the brief asked for).**
- **Grain:** the Township's Winter Maintenance page — the whole of the `/living-here/roads-and-sidewalks/` branch is 5 URLs and this is the only winter one.
- **Method:** `curl --compressed` + full-DOM text extraction (the snow content is in accordions and **was** recovered); plus sitemap enumeration.
- **Source:** `https://www.westlincoln.ca/living-here/roads-and-sidewalks/winter-maintenance/` — LOADED-OK, HTTP/2 200, **87,474 bytes**. No `Last-Modified` header served (GovStack). Currency: the page describes the current Significant Weather Event regime and the site itself was relaunched recently (`<lastmod>2026-08-21`).
- **VERBATIM refusal:**
  > "Road snow pushed by the plow into your driveway cannot be avoided. **The Township will not remove snow from your driveway. If you have a medical condition, please contact family, neighbours or contractors that can help with snow removal.**"
- **Note:** this is *near-verbatim identical* to Grimsby's. The two towns are running the same boilerplate. That is worth knowing — it means the refusal is a shared west-Niagara position, not a local quirk, and it is likely to reappear elsewhere.
- **"No programme" vs "no help":** no programme, no waiver, no charity referral for snow, and an explicit statement that the Township will not do it. A West Lincoln family gets "no."

**B2. Sidewalks are cleared by the Township for everyone — NOT an absence.**
- **VERBATIM:** > "The Township's Infrastructure Department is responsible for the maintenance of **all municipal roadways, parking lots, and sidewalks**."
- Resident's own obligation: **on-street parking is prohibited during a snow event** ("any accumulation of snow that sticks to the roadway") until local roads are cleared; **fine $75**; plus a blanket **2 a.m.–6 a.m. on-street parking ban on all roads year-round**. Method: curl of `/living-here/roads-and-sidewalks/parking/` (LOADED-OK, 81,977 bytes).
- **Net:** as in Grimsby, the public sidewalk is done for you; the driveway windrow is yours and there is no help.

**B3. No municipal recreation fee-assistance programme for the Township's OWN programmes.**
- **Grain:** the whole `/recreation-and-leisure/*` branch (32 URLs enumerated from the sitemap) + the full text of the Day Camps, Children and Youth Programs pages.
- **Method:** sitemap enumeration + keyword grep (`fee|subsid|assist|afford|financ|waive|bursar|scholar|discount|help`) → the **only** hit in the entire recreation branch is the YMCA March-Break link pair above; plus full-DOM reads of the two programme pages (accordion contents recovered).
- **"No programme" vs "no help":** there IS help, but only through the **YMCA/Region/Jumpstart** stack attached to the YMCA camp, and only for that camp. For the Township's own $185/week Summer Day Camp and its Sportball/fitness/older-adult programmes, nothing is published. **Phase A's charity referral (West Lincoln → YMCA Helping Hands) is CONFIRMED first-party, but it is narrower than it sounds.**

**B4. West Lincoln's day-camp behaviour clause is published with NO accommodation offer beside it — a probable exclusion risk.**
- **VERBATIM:** > "Your child must: **be able to take instruction and follow direction from camp staff** · not behave in a manner that negatively affects another camper's experience · understand that they may not physically or verbally hurt others… **Guidelines are for the protection and benefit of all; violations can result in immediate removal from camp. If your child is asked to leave camp, you will not receive a refund.**"
- **Why this is a finding, not a quibble:** for a child with a developmental, behavioural or self-regulation disability, this reads as a bar. There is **no** adjacent line offering accommodation, an intake conversation, or a support option for the Township's own camp — the 1:1 support the YMCA offers is on a *different* camp. Source: `https://www.westlincoln.ca/recreation-and-leisure/day-camps/`, LOADED-OK 81,531 bytes. Confidence high (quoted verbatim).

**B5. No accessible-parking benefit beyond the provincial permit.**
- **Grain:** the parking page + the by-laws it names. **Method:** curl + read; the page lists "accessible parking" only as a **signed prohibition** you can be ticketed under.
- **Additional finding:** the **full Parking By-law is not published online.** VERBATIM: > "Some of the Township's consolidated parking by-laws can be found on our By-laws and Policies page, however, **to review our full Parking By-Law, please visit the Township Office between 9:00 a.m. and 4:30 p.m., Monday to Friday.**" So a waiver/exemption clause, if one exists, is **not verifiable from the web** — this absence is bounded by that. Source: LOADED-OK, 81,977 bytes.

**B6. No municipal vulnerable-person / special-needs registry — checked the FIRE SERVICE specifically.**
- **Grain:** all 15 `/living-here/fire-services/*` URLs (Emergency Planning + Cold/Hot Weather Relief + Flood, Fire Safety + CO/escape/inspections/smoke alarms, Station Tours, Recruitment, Fireworks, Fleet, Open Air Burning, Police Services) — the branch the brief said to check.
- **Method:** sitemap enumeration + grep (`registry|vulnerab|special need|register`) → the only `registry` in the 535-URL sitemap is `/township-office/mayor-and-council/conflict-of-interest-registry/`. Plus a full read of Cold Weather Relief.
- **"No programme" vs "no help":** no registry; the substitute is 2-1-1 → Niagara Assertive Outreach Team, the Region's Cold Weather Response Plan, and the four named daytime warming locations. Confidence high.

**B7. No home-accessibility/ramp grant and no accessibility permit-fee waiver.**
- **Grain:** `/build-and-invest/grants-and-incentives/*` — exactly three pages: the branch landing, **Commercial Building Facade Grant**, and **Community Grants**. Both are business/organisation-facing.
- **Method:** sitemap enumeration + grep (`ramp|accessib|grant|waive|hardship`). The Township *does* run an **Affordable Housing Community Improvement Plan** with a "municipal fee grant" (news posts: "Applications open for municipal fee grant to support affordable housing in West Lincoln"; "West Lincoln Council adopts Affordable Housing Community Improvement Plan") — but that is a **developer-facing** CIP incentive, not a household accessibility grant. Do not carry it as one. Confidence medium-high.

**B8. No water/utility arrears, leak-forgiveness or low-income credit.**
- **Grain:** the `/living-here/water-billing-and-rates/*` (7 URLs) and `/water-and-wastewater-maintenance/*` (9 URLs) branches. **Method:** sitemap grep (`relief|arrear|forgive|credit|assist|low-income|hardship`) → zero. Confidence medium-high (URL-set grain, page bodies not all read).
- Note: the Township *has* waived fees on a hardship basis once — a news post reads "West Lincoln enhancing waste collection, **waiving tipping fees** for flood-affected residents" — i.e. **discretionary, event-triggered fee waivers do happen here**, they are just not a standing programme. That is a real "no programme but sometimes help" signal.

**B9. The Township's accessibility documents are stale.**
- Published: "Multi-Year Accessibility Plan **2022-2026**", "**2022** Annual Progress Report", "JAAC Work Plan **2021**", "**2021** Accessibility Compliance Report". No 2023/2024/2025 progress report or compliance report is published, where Grimsby publishes both for 2025. Source: `https://www.westlincoln.ca/township-office/accessibility/` — LOADED-OK, 81,951 bytes. Method: curl + read.
- The page does publish a useful, non-obvious route: **Bell Relay — 1-800-855-0511 (voice to) or 711 (to voice)**, 24/7, for deaf, deafened, hard-of-hearing or speech-disabled callers. And it confirms JAAC membership (Grimsby, Lincoln, NOTL, Pelham, Thorold, West Lincoln), contact **905-957-3346**, Legal and Legislative Services.

**B10. ⚠⚠ WEST LINCOLN'S TRANSIT PAGE DIRECTLY CONTRADICTS GRIMSBY'S ON THE SINGLE MOST IMPORTANT FACT — AND I COULD NOT SETTLE IT.**
- **West Lincoln says, VERBATIM:** > "Niagara Region Transit can transport riders in West Lincoln to: a designated service area located across Niagara; or, a designated transit hub located in Port Colborne, St. Catharines or Welland. **Niagara Region Transit does not provide local transportation within West Lincoln.**"
- **Grimsby says, VERBATIM, of the same service:** > "This service allows residents to travel anywhere **within** Grimsby, Lincoln, Pelham, Wainfleet, and West Lincoln…"
- **Which is likelier right:** Grimsby's. West Lincoln's page is anchored to "as of **July 2, 2024**, a new single contract that unifies **NRT OnDemand**, Niagara Specialized Transit and FAST services was launched under the streamlined name 'Niagara Region Transit' (NRT)" — 2024-era branding. The current regional site is **nrtransit.ca**, brands the product **Microtransit** under **Niagara Transit Plus**, and quotes the same **$3.50** fare Grimsby quotes. West Lincoln also still calls it "NRT OnDemand".
- **How I tried to settle it:** fetched `https://nrtransit.ca/microtransit/` (LOADED-OK, 60,597 bytes) — the intra-zone answer lives in an **interactive JS zone map** ("Select your zone on the map to see how microtransit works where you are") whose data is not in the served HTML. The page's worked examples are all cross-zone ("A rider in Pelham books a trip to a medical appointment in Grimsby"). **Not settled from the web.**
- **Confirmed separately:** `https://nrtransit.ca/specialized-transit/` (LOADED-OK, **122,940 bytes**) does carry the exclusion sentences verbatim — "**You cannot travel within Grimsby.**", "**You cannot travel within Lincoln.**", "**You cannot travel within Niagara-on-the-Lake.**" — and lists Grimsby, Lincoln, NOTL, Pelham, Wainfleet, West Lincoln as Direct Service Zones you can travel *between*. It also states the eligibility test verbatim: > "**A doctor's diagnosis doesn't determine eligibility. Instead, we assess the practical challenges you encounter with public transit. Factors like age, income, or the availability of regular transit services in your area do not affect this evaluation.**"
- **Why this matters more than it looks:** a West Lincoln resident with a disability is told by the Region that specialized transit **cannot** take them within their own town, and told by **their own Township** that regular transit **also** doesn't run within their own town. If Grimsby is right, that second statement is false and the family has been talked out of the one service that would have worked. **This needs one phone call to 1-833-678-5463 to close.**

---

## 4. Wainfleet
_pending_

## 5. Pelham (Town of Pelham — Fonthill, Fenwick, Ridgeville, North Pelham)

**Site shape:** Umbraco / GovStack (`www.pelham.ca`). Sitemap `https://www.pelham.ca/sitemap-xml/` — LOADED-OK, 104,006 bytes, 439 URLs, root `<lastmod>2026-08-14`. Enumerated + keyword-grepped.
**Town office:** 20 Pelham Town Square, P.O. Box 400, Fonthill ON L0S 1E0 · **905-892-2607** / 1-866-271-0391 · Recreation office: 100 Meridian Way, Fonthill (Meridian Community Centre) · Public Works ext. 332 · Tax **taxes@pelham.ca** · Clerk **hwillford@pelham.ca** ext. 315.

### Pelham Cares — Youth Sport & Recreation Subsidy ⭐ (this is Pelham's rec fee assistance, and it is NOT municipal)
- **What it is:** money for a low-income Pelham family to cover a child's sport, music, dance or tutoring fees.
- **Who runs it:** **Pelham Cares Inc.** — registered charity (CRA **886385004RR0001**). Named on the Town's own Community Guide page as a Pelham community organisation.
- **Which municipality:** Town of Pelham only.
- **Catchment (QUOTED):** > "families must **live in Pelham** and must provide current financial information."
- **Disability hook:** **NONE.** Eligibility is income, not disability. In scope as routing knowledge for affordability, and because a disabled child's therapeutic-recreation costs land here.
- **Ages:** > "for **children under the age of 18**."
- **Cost / value (QUOTED):** > "Pelham Cares offers financial help to local low-income families to cover the cost of activities like **sports, music, dance, tutoring, and more**." Amount and cap not published.
- **How to apply:** Registered Clients email **info@pelhamcares.org**; new clients complete the online registration form first (`https://pelhamcares.org/registration-form/`).
- **URLs:** parent `https://pelhamcares.org/get-help/` — LOADED-OK, **229,969 bytes**, `Last-Modified: Fri, 10 Jul 2026 14:44:08 GMT`. Reached first-party from `https://www.pelham.ca/living-in-pelham/community-guide/` (LOADED-OK, 105,836 bytes), which links `http://www.pelhamcares.org/`.
- **Contact:** 191 Hwy 20 East, P.O. Box 1173, Fonthill ON L0S 1E0 · **(905) 892-5300** · info@pelhamcares.org · **open weekdays 8:30 am–12:00 pm, Tuesdays until 4:30 pm, closed weekends** (a narrow window worth telling a family).
- **Currency evidence:** WordPress REST (`?rest_route=/wp/v2/pages`) gives `modified` for free: Get Help `2026-03-25T14:20:25`, Home `2026-05-14T11:50:09`, Registration Form `2025-12-03T13:33:35`, About Us `2026-07-10T09:59:15`. Live `Last-Modified` 2026-07-10. Footer "© 2026".
- **Confidence:** **high.** **Already carried?** grep: no match. **New.**
> **Phase A's "Pelham → Pelham Cares" is CONFIRMED first-party, and the charity's own intake route is captured above.**

### Pelham Cares — Medical Drive Program ⚠ EXCLUDES WHEELCHAIR USERS (Pelham's in-town transport answer, with a hard limit)
- **What it is:** free volunteer-driver rides to and from medical appointments for Pelham residents with no other way to get there.
- **Who runs it:** Pelham Cares Inc. — charity.
- **Which municipality:** Town of Pelham only.
- **Catchment / eligibility (QUOTED IN FULL — the second bullet is the finding):**
  > "To be eligible for this service, you must: **Be a resident of Pelham** · **Be able to walk and get in and out of a vehicle with minimal assistance (walkers are permitted; unfortunately, we are unable to accommodate wheelchairs)**"
- **Disability hook:** inverted — it is a mobility-based **exclusion**. A Pelham resident who uses a wheelchair **cannot** use the one local ride service, and Pelham's Town site publishes **no transit information at all** (see absence D4). That combination is the sharpest unmet need I found in this sub-sweep.
- **Ages:** none stated.
- **Cost / value (QUOTED):** > "**There is no fee for this service**, however, clients are responsible for any out-of-pocket expenses, such as parking fees."
- **How to apply (QUOTED):** > "call us at **905-892-5300**… At least **4 days' notice** for local appointments · At least **8 days' notice** for out-of-town appointments… **Drives are not guaranteed**, and the number of drives you can request per month may be limited based on availability of volunteer drivers. **Transportation is provided to and from the appointment only and does not include any other stops.**"
- **Driver screening (published):** Police Record Check from Niagara Regional Police Service + a Driver's Abstract.
- **URLs:** `https://pelhamcares.org/get-help/` — LOADED-OK, 229,969 bytes, `Last-Modified: Fri, 10 Jul 2026 14:44:08 GMT`.
- **Confidence:** high. **Already carried?** No match. New.

### Pelham Cares — Utility Support Program (OEB Registered Intake Agency)
- **What it is:** help applying for the provincial low-income energy subsidies; Pelham Cares is an authorised intake point.
- **Who runs it:** Pelham Cares Inc. (charity) as a **Registered Intake Agency** for the Ontario Energy Board's low-income programmes.
- **Catchment:** Pelham residents (registered clients).
- **Disability hook:** none in eligibility; income-based. Relevant because a household on ODSP is squarely the target population for OESP/LEAP.
- **Cost / value (QUOTED):** > "The Ontario Energy Board, offers financial assistance to low-income households to manage utility bills. Pelham Cares, **a Registered Intake Agency**, can help you apply for available subsidies or connect you with the right resources."
- **How to apply:** email **info@pelhamcares.org**; register first if new.
- **URLs:** `https://pelhamcares.org/get-help/` — LOADED-OK, 229,969 bytes. **Confidence:** high. **Already carried?** No match. New.
- **Also at Pelham Cares (same page, same evidence):** Food & Hygiene Bank (Pelham address + ID required, once per 30 days; Tue 1:00–3:30 pm, Wed 9:00–11:30 am, Thu 9:00 am–12:00 pm); Emergency Support (call 905-892-5300); Information & Referrals ("legal support, housing assistance"); **Budget Counselling**; **reduced-cost Income Tax Filing**; Back-to-School supplies; Birthday Program; Thanksgiving and Christmas Hampers; Christmas Toys (Angel Tree at the Meridian Community Centre); Warm Winter Coats (mid-October to January).

### Pelham camp support — the Town says "inclusive," its POLICY says "bring your own support person" ⭐ TOP FINDING
- **What it is:** the Town of Pelham's actual, published rule on supporting a child who needs 1:1 help in a Town youth program or camp.
- **Who runs it:** Town of Pelham, Office of Recreation, Culture and Wellness — municipal.
- **Which municipality:** Town of Pelham.
- **Catchment:** all Town Youth Programs — day camp **and swimming lessons**.
- **THE CONTRADICTION, both sides quoted.**
  - The **website** (inside a collapsed FAQ accordion on the Camps page):
    > "**My Child may require additional support to attend camp, can they attend?** — The Town of Pelham camp experience is **inclusive for all campers**. Families are encouraged to review the Town of Pelham Youth Program Policies and Code of Conduct for more information on accessing camp programming."
  - The **policy PDF it points to**:
    > "1. **The Town does not provide one to one staff support or supervision** for participants in Town Youth Programs."
    > "4. If staff determine that a participant requires one to one support to fully or successfully participate in a Town Youth Program, **the participant's parent(s) or guardian(s) may be asked to provide a support person.**"
    > "5. Situations in which a support person may be required include, but are not limited to, where a participant **requires assistance with eating or toileting, has complex medical needs and/or requires individual support for self-regulation or behaviour management.**"
    > "6. **If the participant's parent(s) or guardian(s) decline or refuse to provide a support person, the participant will not be permitted to attend any Town Youth Program until a support person is provided.**"
    > "7. **A support person must provide a valid vulnerable sector police check** to the Town prior to attending a Town Youth Program with a participant."
- **Disability hook:** clauses 4–6 are the disability eligibility prose, written as a condition of entry rather than as a support.
- **Ages:** Town Day Camp Junior 4–7, Senior 8–12; Leader-in-Training separately.
- **Cost / value (2026, published):** Weekly Camp $204 per child (**15% discount for the 3rd child and each child after**); Specialty Camp $210–$320/week; Leader-in-Training $117.80/week; Extended Care (7:30 am–5:30 pm) $39/week; optional Friday hot lunch $10. Refund: 2 weeks' notice for a full refund; $10 fee inside that; **no refund under 2 business days**. Ratio **1 staff : 7 campers**. **No daily registration — weekly only, and no fee adjustment for days missed.**
- **How to apply:** register online (Town registration portal); 2026 Summer Camp opened to Pelham residents 9 am Feb 24, non-residents 9 am Mar 10.
- **URLs:**
  - Parent: `https://www.pelham.ca/arts-events-recreation/camps-youth-programs/` — LOADED-OK, **127,487 bytes** (the support Q&A is in a collapsed accordion; recovered from the DOM).
  - Child (PDF): `https://media-001-ca.cdn.govstack.com/pelham-007-ca/media/ayrc1fdi/2023-01-30-youth-program-policies-and-code-of-conduct.pdf` — LOADED-OK, **156,808 bytes**, 5 pages, PDF modDate `D:20230213130817-05'00'`.
- **Contact:** Office of Recreation, Culture and Wellness, 100 Meridian Way, PO Box 400, Fonthill ON L0S 1E0; Town 905-892-2607.
- **Currency evidence:** the policy PDF is dated **2023-01-30** in its own filename and `D:2023-02-13` in metadata — **it is 3½ years old and is still the live linked policy on the 2026 camps page.**
- **Confidence:** **high** — both texts quoted verbatim from documents I loaded.
- **Already carried?** No match. New.
> **Why this matters:** a Pelham parent reading the website is told camp is "inclusive for all campers." The binding policy says the Town provides no 1:1 support, that the family must supply a support person, that the support person needs a **vulnerable sector police check**, and that **refusing means the child cannot attend any Town Youth Program**. This is (a) a **Passport / SSAH funding hook** — that money can pay the support person — and (b) a **deadline hazard**, because a police check takes weeks and camp registration opens in February. Neither the website nor the policy tells the family that.
> **Also note the policy's "three-strike" behaviour model** with removal for violent behaviour and **no refund** ("Program fees will not be refunded in whole or in part"). Same exposure as West Lincoln's clause.

### Joint Accessibility Advisory Committee — Pelham's membership list DISAGREES with Grimsby's and West Lincoln's
- **Pelham says (QUOTED):** > "The Town of Pelham is a member of the Joint Accessibility Advisory Committee (JAAC), a partnership between **seven** communities in Niagara: Thorold, Pelham, Niagara-on-the-Lake, Lincoln, West Lincoln, Grimsby **and Port Colborne**."
- **Grimsby and West Lincoln both say SIX** — the same list minus Port Colborne.
- **Which is likelier current:** Pelham's. Its page leads with "the recipients of the **2026** Accessibility Matters Here Awards" and it publishes a **JAAC Annual Report 2025**; Grimsby's and West Lincoln's JAAC prose is older. Not settled; flag as a low-stakes data discrepancy.
- **Pelham accessibility route (real and usable):** > "Should you require accommodations for a disability to make a delegation to Council or speak at a public meeting, please contact Town Clerk **Holly Willford at 905-892-2607 x315 or hwillford@pelham.ca**." Alternate formats on request. Feedback acknowledged **within five (5) business days**. Documents published: JAAC Annual Report 2025, Multi-Year Accessibility Plan 2022-2026, an **Accommodation Policy**.
- **URL:** `https://www.pelham.ca/pelham-government/accessibility/` — LOADED-OK, 74,160 bytes. Confidence high.

### VERIFIED ABSENCES — Pelham

**D1. No MUNICIPAL recreation fee-assistance programme — Phase A is CORRECT for Pelham (the help is the charity's).**
- **Grain:** the whole `/arts-events-recreation/*` branch (~30 URLs incl. Meridian Community Centre, 55+ Programs, Adult Programs, Camps & Youth Programs, Arena/Skating, Pool & Splash Pads) plus the full text of the Camps page and the Youth Program Policies PDF.
- **Method:** sitemap enumeration + keyword grep (`fee|subsid|assist|afford|financ|waive|bursar|scholar|discount|help`) → the only in-branch hits are the **3rd-child 15% sibling discount** and the fee schedule. Plus full-DOM reads (accordions recovered) and one PDF.
- **"No programme" vs "no help":** **there IS help, and it is Pelham Cares' Youth Sport & Recreation Subsidy** (above) — under-18, income-tested, charity-funded, no municipal involvement. The Town's own municipal grants page offers a **"Facility Waived Fees Application"** and an **"In Kind Assistance Application"** — but the policy is explicit that these are for "**not-for-profit organizations, recognized volunteer groups and charitable organizations**" (up to $20,000/yr), **not individuals or families**. Do not mistake that for household fee relief. Source: `https://www.pelham.ca/pelham-government/municipal-grants/` — LOADED-OK, 77,113 bytes.

**D2. No municipal snow-clearing assistance — a RESOURCE refusal, not a disability-aware one (distinguish from Grimsby/West Lincoln).**
- **Grain:** the Winter Operations page — the only winter page in the 5-URL `/living-in-pelham/roads-parking/` branch, and it carries the Town's full FAQ.
- **Method:** `curl --compressed` + full-DOM text (FAQ accordions recovered); sitemap enumeration.
- **Source:** `https://www.pelham.ca/living-in-pelham/roads-parking/winter-operations/` — LOADED-OK, HTTP/2 200, **86,695 bytes**. No `Last-Modified` served.
- **VERBATIM:**
  > "Town crew's priority is to clear the travelled portion of the road. The only place to move the snow is onto the boulevard, which includes driveways. As a result, snow left at the bottom of driveways is unavoidable. **Owners and/or occupants of residential and business properties are responsible for keeping driveways clear of snow down to the street.** … **Unfortunately, the Town does not have the resources to come back to remove snow left by its plows at the end of driveways or adjacent to sidewalks.**"
- **The distinction that matters:** Grimsby and West Lincoln both say *"If you have a medical condition, contact family, neighbours or contractors"* — they have **considered** disability and refused. **Pelham's page never mentions a medical condition, disability or age at all.** It is a capacity refusal with no exception clause and no referral. So: no programme, and **no evidence either way** on whether a discretionary exception exists — unlike Grimsby/West Lincoln, where the answer is a documented no.

**D3. Sidewalks are cleared for everyone in Pelham — by a CONTRACTOR, and only to a snow-packed condition. NOT an absence, but qualified.**
- **VERBATIM:** > "The Town of Pelham is responsible for sanding and clearing the roads, sidewalks, and paved trails… over 572 lane kilometres of roadway, **64 kilometres of sidewalks** and 2.1 Kilometers of Paved Walking Trails."
  > "The Town provides a sidewalk snow removal service **using a local contractor. Sidewalks are cleared to a snow packed condition but the equipment does not allow for clearing down to bare pavement.** … Property owners are **encouraged** to apply snow and ice melt to sidewalks when they become icy. **The Town's contracted service provided is not able to apply ice melt to all municipal sidewalks.**"
- **Two published carve-outs a family needs:** (a) sidewalks are cleared only after 5 cm has stopped falling, and **"it may take up to 24 hours"**, with fill-in addressed "normally **24-72 hours** after a snow event"; (b) > "**The Town does not provide sidewalk plowing in subdivisions that have not been assumed by the Town of Pelham** or areas where the sidewalk is not continuous."
- **Net for a wheelchair or walker user:** a snow-packed, un-salted sidewalk up to 24–72 hours after a storm is, in practice, not passable. This is a genuine accessibility gap that is *published* but never framed as one.
- **Resident's own obligations:** winter parking ban during snow events (By-law **89-2000 & 69-2023**); do not push driveway snow onto the road (Highway Traffic Act offence); keep fire hydrants and catch basins clear. Overnight paid parking available at the Meridian Community Centre.

**D4. ⚠ PELHAM PUBLISHES NOTHING WHATSOEVER ABOUT TRANSIT — this is the strongest proactivity finding in my six.**
- **Claim:** the Town of Pelham's website contains **no transit page, no specialized-transit page, and no mention of Niagara Transit, NT+, microtransit or the in-town exclusion.**
- **Grain:** the **entire pelham.ca sitemap** — all 439 URLs.
- **Method:** `curl --compressed` of `https://www.pelham.ca/sitemap-xml/` (LOADED-OK, 104,006 bytes) then `grep -ci 'transit'` over the extracted `<loc>` list → **0 (zero) matches.** Cross-checked by loading the two pages where it would live if anywhere — `/living-in-pelham/healthcare-social-services/` (LOADED-OK, 65,167 bytes; it says only "Niagara Region provides health and social services to Pelham residents" and links the Region's health page and niagaradocs.ca) and `/living-in-pelham/resident-resources/` (LOADED-OK, 68,907 bytes; building permits, property taxes, change of address, NRPS crime prevention — nothing on transport).
- **"No programme" vs "no help":** the help **exists** — the Region's own `nrtransit.ca/specialized-transit/` (LOADED-OK, 122,940 bytes) lists **Pelham** as a Direct Service Zone and, per the regional pattern, a Pelham resident cannot travel *within* Pelham on specialized transit. NT+ microtransit is described by **Grimsby's** site as serving within Pelham. **Pelham itself tells its residents none of this.** A Pelham family with a disabled member gets zero transport guidance from their own municipality — and the one local alternative, Pelham Cares' Medical Drive, **excludes wheelchair users**. Confidence: high (whole-sitemap grain, zero-match method).

**D5. No municipal property-tax relief and no mention of the regional low-income seniors/disabled relief — Phase A CORRECT.**
- **Grain:** the Property Taxes page in full (it is a single page with all tax content in accordions; all recovered) + a sitemap grep of `/living-in-pelham/property-taxes*`.
- **Method:** curl + full-DOM text + grep (`relief|rebate|defer|cancel|reduc|ODSP|disab|low.income|charit|357|358|assist|hardship|sickness|poverty|senior`).
- **Source:** `https://www.pelham.ca/living-in-pelham/property-taxes/` — LOADED-OK, **85,516 bytes**.
- **What Pelham DOES publish, verbatim:** > "**Tax adjustments** — During the year, **buildings burn down or are demolished**. Upon application by the owner to the Council of the Town of Pelham, an adjustment of taxes for the current year may be made. **Application forms are available in the Finance Department and the last date for filing applications for any given year is February 28th of the following year.**" Also the arrears/tax-sale route under **s.373(1) of the Municipal Act, 2001**.
- **What is absent:** any mention of the low-income seniors / low-income persons-with-disabilities deferral, any ODSP reference, any disability ground for a s.357 adjustment.
- **The municipal counter (this is what a family needs):** Tax Department, **905-892-2607**, **taxes@pelham.ca**, fax 866-638-7898, drop box at Town Hall, 20 Pelham Town Square, PO Box 400, Fonthill ON L0S 1E0. Interim bill 1st due date is "normally the last working day of February." Late penalty 1.25%/month; NSF/returned payment $35.
- **"No programme" vs "no help":** entitlement exists at the Region; Pelham advertises none of it. Proactivity finding.

**D6. No municipal vulnerable-person / special-needs registry — Fire Services checked.**
- **Grain:** `/living-in-pelham/fire-services/` and `/living-in-pelham/emergency-preparedness/` plus a whole-sitemap grep for `registry|vulnerab|special.need`.
- **Method:** sitemap enumeration + grep → zero. Confidence medium-high (the fire page body was not read line-by-line; the grain is the URL set plus the whole-sitemap keyword sweep).
- The Town does publish an emergency-alert app (**Alertable**, `www.pelham.ca/alertable`) — general-population, not a registry.

**D7. No accessible-parking benefit beyond the provincial permit; no water/utility relief; no home-accessibility or ramp grant.**
- **Grain / method:** whole-sitemap keyword grep (`parking|accessib|ramp|grant|waive|arrear|forgive|credit|hardship|low-income`) over 439 URLs plus reads of `/pelham-government/municipal-grants/` and `/living-in-pelham/property-taxes/`.
- **Municipal grants are organisation-facing only** (see D1). Utility relief for a Pelham household exists but is **charity-brokered** through Pelham Cares' OEB intake role, not municipal. Confidence medium-high.

**D8. The live camp policy is 3½ years old.** `2023-01-30-youth-program-policies-and-code-of-conduct.pdf`, PDF metadata `D:20230213130817`, still the linked policy on the 2026 camps page. Method: PDF download + `fitz` metadata read. This is the document that governs whether a disabled child can attend, so its age matters.

---

## 6. Niagara-on-the-Lake
_pending_

## HUNT RECORD
_pending_
