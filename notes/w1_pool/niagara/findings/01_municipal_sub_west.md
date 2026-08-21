# Niagara W1 — Modality 01_municipal — WEST/RURAL SUB-SWEEP
**Scope:** Grimsby · Lincoln · West Lincoln · Wainfleet · Pelham · Niagara-on-the-Lake
**Agent:** FINDER sub-agent (Opus). 2026-08-21. **STATUS: COMPLETE — all six municipalities swept, hunt record written.**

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

## 2. Lincoln (Town of Lincoln — Beamsville, Vineland, Jordan, Campden)

**Site shape:** **Drupal** (`www.lincoln.ca`), path form `/section/sub/page` plus short vanity aliases (`/PropertyTaxRelief`, `/seniors`, `/Parking`). `robots.txt` is the Drupal default. Sitemap is a **sitemap index**: `https://www.lincoln.ca/sitemap.xml` → LOADED-OK 300 bytes → children `?page=1` (LOADED-OK, 40,041 bytes) and `?page=2` (LOADED-OK, 14,193 bytes) = **2,613 URLs**, of which 318 are non-event pages. Index `<lastmod>2026-08-21T12:30:01-04:00`. Drupal serves a real `Last-Modified` per page — used throughout below.
**Town office:** 4800 South Service Road, Beamsville, ON L3J 1L3 · **info@lincoln.ca** · **905-563-2799** · after-hours urgent infrastructure 905-641-0971 · Mon–Fri 8:30 am–4:30 pm. Public Works: 4800 South Service Rd, **publicworks@lincoln.ca**. Recreation: **recreation@lincoln.ca**, 905-563-2799 ext. 441.
> ⚠ **LIVE CONTEXT (as of this sweep):** every lincoln.ca page carries a site-wide alert — *"Updated: August 11, 2026 - 8:37am · Alert level: Medium · **The Town remains in a State of Emergency due to recent flooding.**"* Expect flood-related discretionary relief (expanded waste collection is named) that is not in any standing programme.

### Compassionate Relief Due to Sickness or Extreme Poverty ⭐ (the brief's question — ANSWERED)
- **What it is:** cancellation or reduction of property taxes for an owner who cannot pay because of sickness or extreme poverty.
- **Who runs it:** **NOT the Town.** The application goes **directly to the Assessment Review Board (ARB)**, a provincial tribunal. Lincoln publishes it and provides an information sheet. Municipal (publisher) + provincial (decider).
- **Which municipality:** published by the Town of Lincoln; the ARB route itself is province-wide.
- **Catchment:** property owners.
- **Disability hook (QUOTED):** > "Property owners who are **unable to pay property taxes due to sickness or extreme poverty** can apply for a cancellation or reduction of property taxes."
- **THE MECHANISM — this is the brief's open question, settled:** it is **NOT** the s.357/358 municipal route. Lincoln keeps them as two separate items on the same page. Verbatim: > "Applications for this relief must be submitted by the property owner **directly to the Assessment Review Board (ARB)**." The s.357/358 item is separate and is for "damage, fire or demolition," submitted by email to the Tax Clerk.
- **Deadline (QUOTED):** > "The deadline to file an application to the ARB for relief due to sickness or extreme poverty is **February 28 of the year after the year for which the application is being made. For example, applications for relief for 2026 property taxes must be filed with the ARB by February 28, 2027.**"
- **How to apply (QUOTED, all three filing methods):** > "Applications on the ARB application form may be submitted using one of the following filing methods: **e-filed at tribunalsontario.ca/arb/e-file-an-appeal** · **emailed to arb.registrar@ontario.ca** · **mailed to: Assessment Review Board, 15 Grosvenor Street, Ground Floor, Toronto, Ontario M7A 2G6**"
- **URLs:**
  - Parent: `https://www.lincoln.ca/PropertyTaxRelief` — LOADED-OK (301→200), **204,659 bytes**, `Last-Modified: Fri, 21 Aug 2026 15:37:38 GMT`
  - Child (Town's own info sheet): `https://www.lincoln.ca/sites/default/files/2025-12/Town%20of%20Lincoln%20-%20info%20sheet%20-%20Property%20Tax%20Relief_0.pdf` — **the path itself carries the date `2025-12`**
  - Child (ARB's own sheet): `https://tribunalsontario.ca/documents/arb/EN_Info-Sheet-Sickness-or-Extreme-Poverty.pdf`
  - Child (s.357 form): `https://www.lincoln.ca/sites/default/files/2022-11/Sec.%20357%20Form%20-%20blank.pdf`
- **Contact:** Tax Clerk / Finance team, Town of Lincoln, 905-563-2799, info@lincoln.ca.
- **Currency evidence:** the Town's own info sheet is filed under **2025-12**; the worked example on the page uses **2026 / February 28, 2027**; live `Last-Modified` 2026-08-21.
- **Confidence:** **high.**
- **Already carried?** No match. New.

### Tax Deferral for Low-Income Seniors and Low-Income People with Disability — Lincoln publishes the FULL eligibility test, and it is the only one of my six that does
- **What it is:** an annual deferral of all or part of your **property tax increases**.
- **Who runs it:** Niagara Region (rules) — the Town of Lincoln is the counter and the eligibility contact. Regional + municipal.
- **Catchment (QUOTED IN FULL):** > "If you are **65 years of age or older and in receipt of the Guaranteed Income Supplement** **or** **a person with disability and in receipt of ongoing benefits under the Ontario Disability Support Program** and **own your principal residence in Niagara**, you may be eligible for an **annual deferral of either all or part of your property tax increases**."
- **Disability hook:** the ODSP clause above — **ongoing ODSP benefits + own your principal residence in Niagara**. There is no age floor on the disability stream.
- **Cost / value:** a deferral of tax **increases**, not the whole bill and not a rebate. Amount not published.
- **How to apply (QUOTED):** > "To determine your eligibility to receive a property tax deferral, **contact the Tax Clerk at the Town of Lincoln**." The Region's page is linked with a precise navigation instruction: > "Visit the Region of Niagara's website, and **under Tax relief programs, click 'Low-income seniors and low-income disabled persons'**."
- **URLs:** `https://www.lincoln.ca/PropertyTaxRelief` — LOADED-OK, 204,659 bytes, `Last-Modified: 2026-08-21`. Region: `https://niagararegion.ca/government/budget-taxes/default.aspx`.
- **Contact:** Tax Clerk, Town of Lincoln, 905-563-2799, info@lincoln.ca, 4800 South Service Road, Beamsville L3J 1L3.
- **Confidence:** **high. This page is the single best municipal tax-relief page in my six and should be the model.** It also carries the Ontario Senior Homeowners' Property Tax Grant (up to $500/yr, income-tested, claimed on the tax return "even if you don't have income to report"), the charity rebate, and the Farm Property Tax Program.
- **Already carried?** No match. New.

### Lincoln Pre-Authorized Payment Plans — written FOR fixed-income households
- **What it is:** interest-free spreading of the property tax bill, including a 12-month option added specifically for fixed-income residents.
- **Who runs it:** Town of Lincoln — municipal.
- **Disability hook:** none in eligibility, but the Town states the intent verbatim: > "**New for 2024: A 12-month plan** where payments are withdrawn monthly from January to December. This plan allows taxpayers to make monthly payments more evenly throughout the year, interest-free. **It's just one way we are making it more manageable for families or individuals on a fixed income**, looking to plan more easily for regular expenses and manage their household budgets."
- **Also published:** a 10-month plan (Jan–Oct); an instalment plan (Feb, Apr, Jul, Sep); **and a pre-authorized plan for accounts already in arrears** (with interest; arrangements via the Tax Clerk). Requires the property not be in arrears for the interest-free plans.
- **How to apply:** application forms on the Town's website, submitted by email with a void cheque.
- **URLs:** `https://www.lincoln.ca/PropertyTaxRelief` — LOADED-OK, 204,659 bytes. **Confidence:** high. **Already carried?** No match. New.

### Lincoln summer camp — a REAL inclusion route, on the registration form ⭐ (best of my six)
- **What it is:** Lincoln asks about disability at registration and gives a named phone extension for extra support.
- **Who runs it:** Town of Lincoln, Recreation — municipal.
- **Ages:** camps for ages **4–16** (summer, winter break, March break, PA days). Ratios published: **1:6 for ages 4–6, 1:10 for ages 7–12**.
- **Disability hook (QUOTED IN FULL from the 2026 Summer Camp Parent Handbook):**
  > "All programs and services offered by the Town of Lincoln strive to be fully accessible and inclusive to all members of our community. **If your child has any type of special consideration** or if there is any information that might help us plan a more inclusive program, be sure to let us know by **filling out the section online or in person during registration**. For our purposes **'special needs and considerations' include intellectual and physical disabilities, attention and behaviour concerns, allergies and medication use.** All information requested will remain confidential and is requested only so that we can provide the best support for your child."
  > "**If your campers requires extra support to participate in the program please call 905-563-2799 ext. 283.**"
- **Cost / value:** not published on the page (registration is through PlayLincoln). Off-site trips: "There is **no additional cost** for off site trips."
- **How to apply:** register on **PlayLincoln**. 2026 residents opened **March 30, 2026** (6 p.m. ages 4–6; 7 p.m. ages 7+); non-residents **April 13, 2026**. Waitlists are used and additional spots may be added: > "If there are enough waitlisted participants, additional camp spots may be added."
- **Medication route (published, and it matters for a medically complex child):** > "You complete a **medication administration form** · The label on the medication bears the camper's name · You send enough medication for the whole day… All medication is **supervised by the Head Leader**."
- **Behaviour policy (published, and softer than Pelham's or West Lincoln's):** > "In the case of unacceptable behaviour, **one-to-one discussions, verbal warning/redirection and 'time outs' will be the primary method** of behavioural management… **Continued defiance** of behaviour expectations by a camper **may result in the removal** of… **Behavioural concerns will be treated with confidentiality.**"
- **URLs:**
  - Parent: `https://www.lincoln.ca/parks-forestry-recreation-culture/program-registration/camp` — LOADED-OK, **191,400 bytes**, `Last-Modified: Fri, 21 Aug 2026 15:28:14 GMT`
  - Child (PDF): `https://www.lincoln.ca/sites/default/files/2026-05/2026%20Summer%20Camp%20Parent%20Handbook.pdf` — LOADED-OK, **2,391,282 bytes**, 6 pages, PDF metadata `D:20260508190701+00'00'`
- **Contact:** **recreation@lincoln.ca**; extra-support line **905-563-2799 ext. 283**; general recreation ext. 441.
- **Currency evidence:** handbook created **2026-05-08**; the file path itself is `2026-05`; 2026 registration dates on the page.
- **Confidence:** **high.**
- **Already carried?** No match. New.
> **Compare across my six:** Lincoln **asks and offers** (registration field + ext. 283). Pelham **requires the family to supply a support person** or the child is barred. West Lincoln publishes a **behaviour bar with no offer at all**. Same region, three completely different postures.

### Lincoln "Affordable Access" — three named charity routes, ONE OF WHICH IS DEAD ⚠
- **What it is:** the Town's own page listing outside funders that will pay a child's sport/recreation/culture fees.
- **Who runs it:** page is the Town's (municipal); the programmes are charity/regional.
- **URL:** `https://www.lincoln.ca/events-our-community/grant-opportunities/affordable-access` — LOADED-OK, **186,462 bytes**, `Last-Modified: Fri, 21 Aug 2026 15:33:14 GMT`. Sits under **Events & Our Community → Grant Opportunities**, i.e. **nowhere near recreation or camp** — a family looking for camp help will not find it.
- **Two entries are LIVE:**
  - **Canadian Tire Jumpstart** — as published: "Financial assistance is available for **children ages 4-18 years** to participate in organized sports and recreation programs." → `https://jumpstart.canadiantire.ca`
  - **KidSport Ontario** — as published: "grants to **children 18 years or younger** from families facing financial barriers… **grants of up to $250 per eligible child, per year (January 1st – December 31st)** towards sport registration fees." → `kidsportcanada.ca/ontario/provincial-fund/`
  - **Phase A's "Lincoln → Jumpstart/KidSport" is CONFIRMED first-party.**
- **⚠ One entry is DEAD, and I have the dated first-party artifact.**
  - Lincoln still publishes: > "**ProKids** — Niagara's ProKids program supports the participation of eligible children and youth 0 to 17 in the sport, recreational or cultural activity of their choice… It is delivered through a partnership between the Niagara Region and the **YMCA of Niagara**. For information visit `https://ymcaofniagara.org/programs/community-initiatives/prokids/`"
  - **That URL now 301-redirects to a PDF** — LOADED-OK, 481,608 bytes, `Last-Modified: Fri, 21 Apr 2023 20:55:05 GMT`: `https://ymcaofniagara.org/wp-content/uploads/2023/04/S.03_17_Letter-to-Community-Partners_April-2023.r2.pdf`. It is a **Niagara Region letter on Region letterhead, dated April 21, 2023**, and it says, verbatim:
    > "Niagara Region is launching the **Niagara Kids Benefit, a rebrand of the ProKids program formerly administered through the YMCA of Niagara**. This benefit continues to support youth up to age 17 who reside in Niagara to participate in sports, recreation and arts programs of their choice. **Eligibility for the Niagara Kids Benefit is specific to Ontario Works recipients** and is part of broader social investments provided by Niagara Region."
    > "The YMCA will continue to process and serve applicants that applied to ProKids **up until April 21, 2023**."
    > "**Effective May 1, 2023**, families who are interested in applying for the Niagara Kids Benefit will need to apply by: Completing an application **on-line through the Discretionary Benefits Portal** located at Ontario Works Discretionary Health Benefits (`https://www.niagararegion.ca/social-services/ontario-works/discretionary-benefits.aspx`). **If the portal is not accessible, apply directly through the Ontario Works Discretionary Team by calling 905-641-9960 ext. 6072.**"
  - **THE ELIGIBILITY TRAP — this is the part that matters most for a disability audience:** ProKids served "low-income families" broadly. **The Niagara Kids Benefit is Ontario Works–specific.** A household on **ODSP but not OW** may no longer qualify. A family that reads Lincoln's page, applies to a dead YMCA programme, and is then told the successor is OW-only has lost a season.
  - **Successor programme (carry this instead):** **Niagara Kids Benefit**, Niagara Region Community Services / Social Assistance and Employment Opportunities, 1815 Sir Isaac Brock Way, PO Box 344, Thorold ON L2V 3Z3, **905-980-6000 / 1-800-263-7215**; Discretionary Team **905-641-9960 ext. 6072**; apply via the Discretionary Benefits Portal.
  - **Currency evidence:** the letter's PDF metadata is `D:20230421165408-04'00'`; the redirect target's `Last-Modified` is 2023-04-21. **The stale text has been live on lincoln.ca for over three years.**
  - **Confidence:** **high** that ProKids-as-published is dead and that the successor is OW-specific — I have the Region's own dated letter.
  - **Already carried?** No match for ProKids, Niagara Kids Benefit, KidSport or Jumpstart-Niagara. New.

### Lincoln Winter Sidewalk Maintenance — a Town programme that REPLACED the resident-clearing by-law ⭐
- **What it is:** the Town clears all Town-owned sidewalks, and **residents are explicitly not required to** and **will not be ticketed** — the 1970s by-law is no longer the operative rule.
- **Who runs it:** Town of Lincoln Public Works, via contractors — municipal.
- **Catchment:** all Town-owned sidewalks — "28+ km" of Primary (Class 1) and "53.7+ km" of Secondary (Class 2).
- **Disability hook:** the programme's stated origin is disability/mobility. Verbatim: > "Many municipalities across Ontario have been struggling to meet the needs of **residents that don't rely on the road network for mobility. These residents require more frequent use and clearing of the sidewalks** during the winter months." And: > "the Town has developed a winter maintenance program that will **ensure all community members have access to the transportation network year-round**."
- **The resident's obligation — QUOTED, and this is the line a family needs:**
  > "The Town-owned sidewalk in front of your house will be cleared as required under the Ontario Regulations and **our Pilot Program response. Residents can clear their sidewalks in advance of the Town's response, but this is not required. Properties with accumulated snow on the Town-owned sidewalks will not be ticketed.**"
- **The honest limits — QUOTED:** Primary: "start service when accumulation exceeds 5cm, but service may not start until accumulation exceeds 8cm… **completed within 48hrs of the end of snowfall**." Secondary: "**cleared within 48hrs** after an event's end and meets or exceeds 8cm." Both: "**Significant Winter Events will result in longer response times.**" And: > "**While we are addressing the entire Town, response times may take longer than residents are used to.**"
- **URLs:** `https://www.lincoln.ca/services/roads-transportation/snow-ice-removal/winter-sidewalk-maintenance` — LOADED-OK, **198,876 bytes**, `Last-Modified: Fri, 21 Aug 2026 16:50:03 GMT`. Parent `…/snow-ice-removal` — LOADED-OK, 187,085 bytes. Siblings `/keep-it-clear`, `/declaring-significant-weather-event`.
- **Currency evidence:** seven service-area maps all labelled **2025** (Beamsville North B1/B2, Beamsville South, Campden, Jordan, Vineland V1/V2); supporting documents are a **2021** staff report and presentation. Live `Last-Modified` today.
- **Confidence:** **high** on the content. **Medium on permanence** — the Town's own words call it a "**Pilot Program**" while the narrative calls it "a winter maintenance program," and the only council artifacts are from 2021. Whether it has been made permanent is **not settled from the web**.
- **Already carried?** No match. New.

### Community Care of West Niagara
- **What it is:** local social service, homelessness prevention and emergency assistance for west Niagara.
- **Who runs it:** Community Care of West Niagara — charity. Named first-party by the Town.
- **Catchment:** Lincoln/west Niagara. **Two locations published:** **4309 Central Avenue, Beamsville** and **3831 Victoria Avenue, Vineland**.
- **Disability hook:** none published by the Town. Routing knowledge.
- **How to apply:** **905-563-5822**.
- **URLs:** `https://www.lincoln.ca/services/social-supports-and-services` — LOADED-OK, **186,716 bytes**, `Last-Modified: Fri, 21 Aug 2026 15:24:27 GMT`. Child page `/housing-and-homelessness`.
- **Confidence:** medium-high (named + addressed + phoned first-party; the charity's own site not swept). **Already carried?** No match. New.
- Same page also routes: **2-1-1 / 211.ca** (Niagara Assertive Street Outreach; housing and homelessness; unsheltered-in-cold-weather concerns) and **Niagara Region 1-800-263-7215**. Note this page is **near-identical in structure to Grimsby's** emergency-support page — the west-Niagara towns share a template, with the local charity swapped (GBF Community Services in Grimsby, Community Care of West Niagara in Lincoln, Pelham Cares in Pelham, West Lincoln Community Care in West Lincoln).

### Lincoln Seniors' Club
- **What it is:** a 55+ social and recreation club at the Lincoln Community Centre.
- **Who runs it:** Town of Lincoln — municipal.
- **Ages:** "Older adults **55+** and up."
- **Cost / value:** > "The **annual $20 membership fee** provides opportunities to participate in daily activities."
- **How to apply:** buy membership at the Lincoln Community Centre, **4361 Central Avenue**, Mon–Fri 8:30 a.m.–4:30 p.m.; **905-563-2799 ext. 441** or recreation@lincoln.ca.
- **Accessibility (published):** the Lincoln Community Centre is listed as "**Wheelchair accessible**", fully air conditioned, auditorium with raised stage, kitchen facilities.
- **URLs:** `https://www.lincoln.ca/seniors` — LOADED-OK, **188,945 bytes**, `Last-Modified: Fri, 21 Aug 2026 16:33:18 GMT`. **Confidence:** high. **Already carried?** No match. New.

### Lincoln accessibility — a NAMED external accessibility consultant (unique in my six)
- **JAAC membership as Lincoln states it:** > "a partnership between **6** communities in Niagara: Thorold, Pelham, Niagara-on-the-Lake, Lincoln, West Lincoln, and Grimsby." (Pelham says seven, adding Port Colborne — see the Pelham section.)
- **Named contact, published with direct phone and email:** > "**Donna Herrington, Accessibility Consultant, donna@theherringtongroup.ca, 905-380-4782**" — for the "Accessibility Matters Here" campaign. Also `facebook.com/JAACNiagara`.
- **Committee composition, published:** > "Having an active Joint Accessibility Advisory Committee, wherein **the majority of the members have a disability**, and who offer diverse perspectives."
- **Elections commitment, published:** > "Committing to help improve access to municipal elections by considering more accessible voting locations, as well as **directly going to electors when necessary, to enable them to vote**."
- **URL:** `https://www.lincoln.ca/accessibility` — LOADED-OK, **187,553 bytes**, `Last-Modified: Fri, 21 Aug 2026 15:24:42 GMT`. Confidence high. **Already carried?** No match.

### VERIFIED ABSENCES — Lincoln

**C1. ⚠⚠ LINCOLN'S TRANSIT PAGE IS STALE ON EVERY OPERATIONAL FACT — Phase A CONFIRMED VERBATIM.**
- **Claim:** the Town of Lincoln's live Transit page publishes a discontinued brand, a discontinued operator's contact details, and **wrong fares**.
- **Grain:** the single page `/services/roads-transportation/transit` — Lincoln's entire published transit content.
- **Method:** `curl --compressed` + full-DOM text; cross-checked against `https://nrtransit.ca/microtransit/` (LOADED-OK, 60,597 bytes) and against Grimsby's own transportation page (LOADED-OK, 99,684 bytes).
- **Source:** `https://www.lincoln.ca/services/roads-transportation/transit` — LOADED-OK, **190,342 bytes**, `Last-Modified: Fri, 21 Aug 2026 15:27:14 GMT`. **⚠ Note the trap: the `Last-Modified` header says TODAY. It is a Drupal render timestamp, not a content-edit date. The header is worthless as a freshness signal here — only the content betrays the staleness.**
- **The stale facts, verbatim:**
  > "**NRT OnDemand** — **uLinc has been discontinued in Lincoln** and replaced with Niagara Region Transit OnDemand… NRT OnDemand is a **ridesharing pilot project** for communities in West Niagara."
  > "**$3 for trips within Lincoln** · **$6 for trips to other communities** (available to residents of Grimsby, Lincoln, Pelham, Wainfleet and West Lincoln)"
  > "Customer Service — Call **289-302-2172** — Email **support-niagara@ridewithvia.com**"
  > "NRT OnDemand operates year-round. **Monday to Saturday: 7 a.m. - 10 p.m.** Sunday: Closed"
- **What is actually true now (per nrtransit.ca and Grimsby's page):** the brand is **Niagara Transit Plus / Microtransit**; the fare is a **single harmonized $3.50** for both intra- and inter-municipal trips; hours are **7 a.m. – 11 p.m.**; the customer line is **1-833-678-5463**.
- **Cost to a family:** a Lincoln resident budgets $6 for a trip to a Grimsby medical appointment and $3 locally; the real fare is $3.50 either way. They are also given a **third-party operator's phone number and email** that the Region no longer routes through, and told service ends at 10 p.m. when it runs to 11.
- **The one useful thing on the stale page:** it independently corroborates that microtransit **does** serve trips *within* a west-Niagara town ("$3 for trips **within Lincoln**"), which is evidence **against** West Lincoln's claim that there is no local service (see absence B10).
- **Also absent:** Lincoln's transit page **never mentions the specialized-transit in-town exclusion at all.** It says only that riders "will not experience any changes to bus routes and schedules as well as OnDemand and **specialized transit services**." A Lincoln resident with a disability is not told, anywhere on lincoln.ca, that specialized transit **cannot** carry them within Lincoln. Confidence: high.

**C2. No windrow / driveway snow-clearing programme, and I could NOT date a discontinuation — the brief's Lincoln windrow lead is UNCONFIRMED.**
- **Claim as I can support it:** there is **no windrow programme on lincoln.ca today**, and **no page mentions windrows at all**.
- **Grain:** the full `/services/roads-transportation/snow-ice-removal` branch (parent + Keep It Clear + Winter Sidewalk Maintenance + Declaring a Significant Weather Event) plus the 318 non-event URLs.
- **Method:** loaded the snow parent and the sidewalk child in full; `grep -ci windrow` over the raw HTML of all three loaded Lincoln winter/transit pages → **0, 0, 0**; keyword-grepped the 318-URL non-event list for `windrow|driveway|snow` → only the four snow pages above.
- **Source:** `https://www.lincoln.ca/services/roads-transportation/snow-ice-removal` — LOADED-OK, **187,085 bytes**, `Last-Modified: Fri, 21 Aug 2026 15:27:14 GMT`.
- **"No programme" vs "no help" — and the important distinction from Grimsby/West Lincoln:** Lincoln's snow page **never mentions driveways at all.** It is a **SILENCE**, not a refusal. Grimsby and West Lincoln both wrote "the Town will not remove snow from your driveway; if you have a medical condition contact family, neighbours or contractors." Lincoln wrote nothing. So a Lincoln family has no published answer either way, and there is no evidence of a discretionary route.
- **What I could NOT settle, stated plainly:** I found **no first-party dated artifact** — no council minute, no staff report, no news post — establishing that Lincoln ever ran a windrow pilot or that it was discontinued. The Town's escribe/agenda archive was not searched (it is JS-driven and outside what direct URL probing reaches). **The discontinuation date is unknown. Do not carry the claim.** The only "pilot" language I found on Lincoln's winter pages attaches to the **sidewalk** programme, not to windrows — it is plausible Phase A conflated the two, but I cannot show that either.

**C3. No MUNICIPAL recreation fee-assistance programme — the help is entirely third-party and one third of it is dead.**
- **Grain:** the `/parks-forestry-recreation-culture/*` branch plus the Affordable Access page plus the 318 non-event URLs.
- **Method:** URL-list grep (`fee|subsid|assist|afford|financ|waive|bursar|scholar|discount`) → `/events-our-community/grant-opportunities/affordable-access`, `/build-invest/building-and-renovating/building-fees-charges`, `/council-administration/budget-finance/fees-and-charges`, `/Sanitary-Backwater-Valve-Pilot-Subsidy-Program`, `/services/waterwastewater-billing/refund-requests-or-transfer-payment`; plus full reads of the camp page and handbook.
- **"No programme" vs "no help":** the Town funds nothing itself. It **points** at Jumpstart (live), KidSport (live, up to $250/child/yr) and ProKids (**dead since 2023**). And it files that page under *Grant Opportunities*, not under Recreation — so the family most likely to need it is least likely to find it.

**C4. No municipal vulnerable-person / special-needs registry — Fire and Emergency Management checked.**
- **Grain:** the `/services/fire-emergency-services/*` branch (Fire Department, Fire Prevention, Fire Station Locations, Fire Incident Reports, Fire Department Fees & Charges, Non-Emergency Contact, Firefighter Recruitment, Emergency Management + Make a Plan / Build a Kit / Stay Informed, Niagara West Fire shared-services pilot) plus `/EmergencyManagement`, `/EmergencyPreparedness`, `/emergency-updates`, `/EmergencyManagement/cooling-spacesextreme-heat`.
- **Method:** URL-list grep over 318 non-event URLs for `registry|vulnerab|special.need|register` → no registry page. Confidence medium-high (the fire pages' bodies were not all read; the grain is the URL set).

**C5. No accessible-parking benefit beyond the provincial permit.**
- **Grain / method:** URL-list grep (`parking`) → `/Parking`, `/paid-parking`, `/services/municipal-law-enforcement/…parking-and-tow-related`. The accessibility page mentions permits only as enforcement: "**Enforcing new penalties for counterfeiting and misuse of Disabled Person Parking Permits.**" No exemption, no free/extended parking, no on-street designated-space request route found. Confidence medium (the two parking pages' bodies were not read line-by-line).

**C6. No standing water/utility hardship relief; no home-accessibility or ramp grant.**
- **Grain / method:** URL-list grep over 318 URLs. What exists: `/waterrates/*` (rates, billing cycles, bulk water), `/services/water-and-wastewater-services/water/high-consumption`, `/water-leak-prevention`, `/services/waterwastewater-billing/refund-requests-or-transfer-payment`, and a **`/Sanitary-Backwater-Valve-Pilot-Subsidy-Program`** — a **flood-protection plumbing subsidy**, not an accessibility or affordability programme (though a real household subsidy worth noting, and topical given the State of Emergency). Grant pages are `/Events/grant-opportunities/grow-prosper-belong-fund` and `/whipple-trust-fund` — both community/organisation grants. Confidence medium-high.

---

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

## 4. Wainfleet (Township of Wainfleet)

**Site shape:** **Drupal / "CiviKit"** (`www.wainfleet.ca`). Sitemap `https://www.wainfleet.ca/sitemap.xml` — LOADED-OK, **6,626 bytes, 344 URLs** (a flat urlset, no index). Enumerated + keyword-grepped. Roughly a third of the sitemap is the community calendar and another third is road-closure notices; the substantive page count is small. Drupal serves a real `Last-Modified` but, as with Lincoln, it is a **render** timestamp (everything reads as today) and is useless as a freshness signal — content dates only.
**Township office:** **31940 Highway #3, PO Box 40, Wainfleet, ON L0S 1V0** · **905-899-3463** · fax 905-899-2340 · Mon–Fri 8:30 a.m.–4:30 p.m., closed holidays. **Tax: taxdept@wainfleet.ca, 905-899-3463 ext. 222** (also `cperri@wainfleet.ca` on the tax page).
**Structural note that governs everything below:** Wainfleet is the **only one of my six that is not a JAAC member** (Grimsby, Lincoln, NOTL, Pelham, West Lincoln + Thorold, and per Pelham also Port Colborne). It runs an **Age-Friendly Advisory Committee** instead — an age lens, not a disability lens.

### Wainfleet Age-Friendly Advisory Committee — a curated referral list that is the best thing on the site ⭐
- **What it is:** a Council advisory committee whose page publishes a short, curated list of the outside programmes a Wainfleet older adult or disabled resident actually needs.
- **Who runs it:** Township of Wainfleet — municipal. "The committee collaborates with the Wainfleet Seniors and **Age-Friendly Niagara**."
- **Which municipality:** Township of Wainfleet.
- **Disability hook:** indirect — the committee's mandate is age, but its published resource list is squarely disability/home-support.
- **The resources it names, with the URLs it publishes (this is the value):**
  - **Niagara Renovates Program** → `https://www.niagararegion.ca/government/incentive-programs/affordable-housing/renovations.aspx` — **the regional home-repair/accessibility-modification programme.** This is the *only* first-party municipal pointer to a home-accessibility grant I found anywhere in my six.
  - **Happy In My Home (Community Support Services of Niagara)** → `https://happyinmyhome.ca/`
  - **Ontario Health atHome** → `https://ontariohealthathome.ca/`
  - **Niagara Seniors Services** → `https://www.niagararegion.ca/living/seniors/`
  - Also: Hamilton Niagara Haldimand Brant Health Services, McMaster Optimal Aging Portal, Ministry for Seniors and Accessibility, "A Guide to Programs and Services for Seniors", Ontario Tax Talk Webinars.
- **Members published by name:** Councillor Van Vliet; Allison Stapleton (Chair); Lynn Gibson (Vice-Chair); Deanna Flagg; Maureen Grace; Katharina Krause.
- **How to engage:** committee meetings are open to the public; 2026 schedule and agenda packages in the Council and Committee Calendar. A live survey: "Are you a senior living in Wainfleet? We want to hear from you!"
- **Also on this page:** **2026 Wainfleet Senior of the Year Award** — nominations Feb 1 – Mar 31, 2026 (now closed), partnered by the Township, the Age-Friendly Advisory Committee and the Wainfleet Senior Centre.
- **URLs:** `https://www.wainfleet.ca/town-hall/committees/age-friendly-advisory-committee` — LOADED-OK, **163,136 bytes**.
- **Contact:** Township, 905-899-3463.
- **Currency evidence:** 2026 committee term, 2026 meeting schedule, 2026 Senior of the Year dates. **Fresh.**
- **Confidence:** high. **Already carried?** grep: no match for Niagara Renovates, Happy In My Home, CSSN, Age-Friendly Niagara. **All new.**
> **Lead for another modality:** *Niagara Renovates* deserves a full deep-dive — it is a regional forgivable-loan/grant for repairs and **accessibility modifications** and it is the answer to "how do I pay for a ramp" across all twelve municipalities. This finder surfaced it but did not sweep it (regional, out of my municipal scope).

### Wainfleet property tax — the Township DOES point at the disability relief (unlike Grimsby, Pelham and NOTL) ⚠ but in a collapsed accordion
- **What it is:** the Township's pointer to the regional and provincial tax rebate/deferral programmes.
- **Who runs it:** Niagara Region and other levels of government (rules); Wainfleet is the counter.
- **Disability hook (QUOTED IN FULL — this is the whole published text):**
  > "**Tax Relief Programs** — Niagara Region and other levels of government offer tax rebates and deferral programs for **seniors, low-income, people with disabilities**, registered charities, heritage properties and farmlands. Please visit the Niagara Region site for further information and how to apply."
- **Cost / value / deadline:** none published. The only link is `https://www.niagararegion.ca/government/budget-taxes/default.aspx?topnav=1` — the Region's generic budget-and-taxes landing page (**same weak target as West Lincoln's**).
- **How to apply:** not published by the Township.
- **The municipal counter (what a family actually needs):** **taxdept@wainfleet.ca**, **905-899-3463 ext. 222**, 31940 Highway #3, PO Box 40, Wainfleet ON L0S 1V0.
- **Related published facts:** interim bill mailed first week of February, instalments due last business day of February and April; final bill mailed first week of July, instalments last business day of July and September. Penalty/interest **1.25% monthly**. MPAC **Request for Reconsideration** is free with a **February 28** deadline; a further **ARB appeal costs money** and must be filed **within 90 days of the RFR decision mailing date**. E-billing "upcoming launch."
- **URLs:** `https://www.wainfleet.ca/taxes` — LOADED-OK, **182,865 bytes**.
- **Confidence:** high on the text; low on operational usefulness.
- **Already carried?** No match. New.
> ⚠ **TRAP, THIRD INSTANCE:** this text is inside `aria-expanded="false"` / `aria-hidden="true"` accordion markup. Recovered from the DOM by `curl --compressed` + full-DOM extraction. Invisible without a click. (Same pattern found on West Lincoln's tax-relief page and Pelham's camps page.)

### Wainfleet Seniors Drop-in Centre — free, no membership
- **What it is:** a free twice-weekly drop-in with exercise, euchre and dominoes.
- **Who runs it:** the Wainfleet Seniors group, at a Township facility. Published on the Township site; the contact is a private individual, so treat as community-run.
- **Which municipality:** Township of Wainfleet.
- **Catchment / location (QUOTED):** > "The Wainfleet Seniors Drop-in Centre is located in the **Friendship Room at the Wainfleet Arena**. The center is open **Mondays and Wednesdays from 12:00 - 4:00 p.m.**"
- **Disability hook:** none; age-oriented.
- **Cost / value (QUOTED):** > "**refreshments are provided at no charge and no membership is required.**"
- **How to apply:** just attend. > "For more information contact **Kathy Emery at 905-414-8176** or by email @ **akemery2000@gmail.com**"
- **URLs:** `https://www.wainfleet.ca/living-here/seniors` — LOADED-OK, **148,844 bytes**.
- **Confidence:** medium-high (published first-party; the contact is a personal mobile/gmail, which suggests a volunteer group and a real risk of drift). **Already carried?** No match. New.
- **Also visible in the community calendar (free programming, worth knowing):** *Free Skate — Seniors*, *Free Skate — Tots*, *PA Day Free Skate*, *Public Skating*, *Healthy, Safe, Strong exercise program for seniors (Moore Room)*, *55+ Seniors Information Fair*, *Calling All Seniors*.

### VERIFIED ABSENCES — Wainfleet

**E1. Wainfleet runs NO municipal recreation programmes at all — so there is no fee assistance, and the absence is STRUCTURAL not administrative.**
- **Grain:** the whole `/recreation-and-culture/*` branch — and it is small: Recreation, Facility Rentals, Parks and Trails, Festivals and Events, Airport, History, Heritage Register, Photo Gallery, Community Flag Raisings, Visiting Wainfleet.
- **Method:** sitemap enumeration (344 URLs) + keyword grep (`fee|subsid|assist|afford|financ|waive|bursar|scholar|discount|camp|program`) + a full read of the Recreation page.
- **Source:** `https://www.wainfleet.ca/recreation-and-culture/recreation` — LOADED-OK, **155,615 bytes**.
- **What the Recreation page actually contains:** the airport commission, NPCA campgrounds, cycling links, fishing and hunting, two golf courses, skydiving, and a list of **volunteer sports groups** — Wainfleet Minor Hockey, Wainfleet Minor Softball, Wainfleet Skating Club, Wainfleet Youth Soccer. **The Township does not run registered programmes or day camps.**
- **"No programme" vs "no help":** Phase A is correct that Wainfleet has no recreation fee assistance, but the reason matters: **there is nothing to subsidise.** A Wainfleet family's affordability route is the independent sports clubs (each with its own policy), plus **Jumpstart / KidSport / the Niagara Kids Benefit** — none of which Wainfleet publishes. The Township provides free skating instead, which is a real, if narrow, affordability answer. Confidence high.

**E2. ⚠ WAINFLEET'S TRANSIT PAGE IS A THREE-YEAR-OLD PRESS RELEASE AND NOTHING ELSE — Phase A CONFIRMED.**
- **Claim:** Wainfleet's entire published transit content is the Niagara Transit Commission consolidation announcement. There is **no fare, no service description, no booking route, no microtransit information, and no mention of the specialized-transit in-town exclusion.**
- **Grain:** the single page `/living-here/transit` — Wainfleet's complete transit content (sitemap grep for `transit` returns this page plus one news notice, "Seeking applications — Niagara Transit Commission Public Advisory").
- **Method:** `curl --compressed` + full-DOM text extraction; sitemap enumeration; cross-checked against `https://nrtransit.ca/specialized-transit/` (LOADED-OK, 122,940 bytes).
- **Source:** `https://www.wainfleet.ca/living-here/transit` — LOADED-OK, **148,333 bytes**.
- **The ENTIRE page body, verbatim — this is all of it:**
  > "**Consolidated Transit System in Niagara** — Niagara Transit Commission has launched a new consolidated transit system called Niagara Region Transit. Niagara Region Transit will connect all of Niagara through a single transit system by combining the existing Niagara Region Transit, Niagara Falls Transit, St. Catharines Transit, Welland Transit and Fort Erie Transit systems into one transit operator. Although riders will not experience any changes to bus routes and schedules as well as OnDemand and specialized transit services, they might see a change in fare prices and technology helping to align transit fares and services across Niagara. Visit the Niagara Region Transit website for more information or call 1-833-NRT-LINE (1-833-678-5463)."
- **Dating it:** the consolidation launched in **January 2023**; the text is written in the future/just-happened tense ("has launched", "will connect", "might see a change in fare prices"). **Lincoln's page carries the identical three sentences** — the two towns published the same 2023 Region hand-out and neither has touched it since.
- **"No programme" vs "no help":** the service exists — `nrtransit.ca/specialized-transit/` lists **Wainfleet** as a Direct Service Zone, and Grimsby's page says NT+ microtransit serves within Wainfleet at $3.50. **Wainfleet tells its own residents none of it.** The only usable fact on the page is the phone number. Confidence: high.

**E3. No municipal snow-clearing assistance — SILENCE, not a refusal, and there are essentially no sidewalks.**
- **Grain:** the "Winter Control" section of `/living-here/roads` — the Township's only winter-maintenance content (sitemap grep for `snow|winter|sidewalk` returns nothing else).
- **Method:** `curl --compressed` + full-DOM text (the Winter Control section is inside an "Open all" accordion and **was** recovered); sitemap enumeration.
- **Source:** `https://www.wainfleet.ca/living-here/roads` — LOADED-OK, **162,003 bytes**.
- **The entire Winter Control text, verbatim:**
  > "The Township of Wainfleet is committed to ensuring safe passage for residents, visitors and businesses and ensuring roadways are passable for emergency response vehicles. Please monitor local weather forecasts and **remove all vehicles from Township roads** in order to allow for proper snow clearing and removal operations during storm events. Both the Ontario Highway Traffic Act and the **Wainfleet Parking By-law** include provisions prohibiting vehicles from interfering with snow clearing and removal operations. **When clearing your driveway, please refrain from depositing snow and other debris on any roads, road allowances or in ditches.** This will help keep the view of intersections clear and prevent drifting, damage to small vehicles and blockages that may later cause flooding."
- **The context that decides the answer:** Wainfleet maintains "approximately **260 centre line kilometres of roadway (37% loose-topped or gravel)**, 400 kilometres of roadside drainage ditches, 220 streetlights" — and its roads are classed **4, 5 and 6** under O. Reg. 239/02, the lowest service classes. **Sidewalks are not mentioned anywhere.** This is a rural township with ditches, not sidewalks.
- **"No programme" vs "no help":** no programme; **and unlike Grimsby and West Lincoln, no refusal either** — Wainfleet has simply never addressed it in writing. The phrase "When clearing your driveway" assumes the resident does it. There is no exception clause, no medical mention, no charity referral. **Settled as: unpublished silence.** Confidence high (the grain is the Township's complete winter content).

**E4. No sidewalk-clearing obligation or service published — because there is effectively no sidewalk network.**
- Same grain/method/source as E3. The by-law obligation on a Wainfleet resident is about **not putting driveway snow on the road or in the ditch** and **not parking on the road during a storm** (Wainfleet Parking By-law + Highway Traffic Act). Nothing about clearing a public walk. Confidence medium-high.

**E5. No municipal vulnerable-person / special-needs registry — Fire Services checked page by page.**
- **Grain:** the whole `/living-here/emergency-services/*` branch, which I enumerated in full from the sitemap: Emergency Services (landing), Calling 911 Tips, Emergency Medical Services, Emergency Preparedness, Police, and Fire Services' six children (Education and Awareness, Fire and Carbon Monoxide Hazards, Fire Safety Equipment, Inspections and Enforcement, Life Safety, Open Air Burning) plus `/fire`, `/fire/about-our-fire-department`, `/fire/volunteer-firefighter-recruitment`.
- **Method:** sitemap enumeration + keyword grep (`registry|vulnerab|special.need|register`) over all 344 URLs → no registry page.
- **What exists instead:** the Township's accessibility page links an **"Emergency Preparedness Guide for People with Disabilities and Special Needs"** — a provincial guide, i.e. self-help literature, not a registry. Confidence medium-high (branch bodies not all read; grain is the URL set plus the whole-sitemap grep).

**E6. Wainfleet's accessibility page is the FRESHEST of my six, but publishes no local programme.**
- It names a **"Township of Wainfleet Multi-Year Accessibility Plan & Report 2026-2031"** — **more current than Grimsby's (2025 reports), Pelham's (2022-2026 plan) or West Lincoln's (2022-2026 plan with a 2022 progress report)**. The sitemap also shows two dated "Public consultation — Wainfleet Multi-Year Accessibility Plan" calendar entries, i.e. the plan was genuinely consulted on.
- What it offers is process, not programme: a Statement of Commitment, an Accessibility Policy, alternate formats on request, and a feedback route ("in person, by telephone, in writing or by delivering an electronic text by email"). It links AccessOntario, Niagara Facility Accessibility Design Standards, Ontario Accessibility Laws, Planning Accessible Events.
- **No named accessibility contact person** (contrast Pelham's Clerk with a direct extension, and Lincoln's named consultant). The only route is the general Township line.
- **Source:** `https://www.wainfleet.ca/accessibility` — LOADED-OK, **153,541 bytes**. Confidence high.

**E7. No accessible-parking benefit, no water/utility hardship relief, no home-accessibility or ramp grant of the Township's own.**
- **Grain / method:** whole-sitemap keyword grep over 344 URLs (`parking|accessib|ramp|grant|waive|arrear|forgive|credit|hardship|relief|low-income`) plus reads of the tax, accessibility and roads pages.
- What the grep surfaces: `/parking`, `/living-here/water-services`, `/living-here/user-fees-and-charges`, `/2025fees`, `/2026fees`, and one news notice — **"Restoration and water well decommissioning grant programs"** (an environmental/well grant, not accessibility or hardship). The Township's own fee by-law schedules were not read line-by-line for a discretionary waiver clause, so **that specific question is not settled**.
- **The one home-accessibility answer for a Wainfleet resident is the regional Niagara Renovates programme**, which the Township publishes on its Age-Friendly Committee page — not on its accessibility page and not on its taxes page. Confidence medium-high.

---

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

## 6. Niagara-on-the-Lake (Town of Niagara-on-the-Lake — Virgil, Old Town, St. Davids, Queenston, Glendale)

**Site shape:** **Drupal** (`www.notl.com`), flat-ish paths plus vanity aliases (`/snow`, `/day-camps`, `/accessibility`, `/alarm-assistance-program`).
> ⚠ **NOTL HAS NO SITEMAP AND NO SITE SEARCH ENDPOINT — and it serves TRUE HTTP 404s carrying ~22 KB of full site chrome.** Probed and confirmed 404-with-chrome on: `/sitemap.xml` (22,034 B), `/sitemap_index.xml` (22,046 B), `/sitemap.xml?page=1` (22,074 B), `/sitemap-xml/` (22,046 B), `/sitemap` (22,034 B), `/jsonapi` (22,035 B), `/jsonapi/node/page` , `/sites/default/files/sitemap.xml` (22,055 B), `/search/node?keys=snow` (22,323 B). Every one is a genuine 404 body — **any length heuristic would score these as "content found."** This is the measured trap from the brief, hit nine times on one host.
> **Method substituted:** exhaustive link extraction from the homepage DOM (LOADED-OK, 110,237 bytes) → **137 unique internal URLs** recovered, which is NOTL's full primary + secondary navigation. That enumeration is the grain for every NOTL absence below. It is a **weaker grain than a sitemap** — orphan pages not linked from the home nav would be missed — and that limit is stated where it matters.
**Town office:** **Town Administration Building, 1593 Four Mile Creek Road, P.O. Box 100, Virgil, ON L0S 1T0** · **905-468-3266 ext. 0** · after hours **905-682-2704** · Mon–Fri 8:30 a.m.–4:30 p.m. · **info@notl.com**. Recreation Programs: **programs@notl.com**, **905-468-4FUN (4386)** / 905-468-3266 ext. 402. Fire: **firedepartment@notl.com**. Communications: Marah Minor, communications@notl.com.
> ⚠ **LIVE CONTEXT:** two site-wide alerts — *Flood Recovery Updates, "Updated: Fri, 08/07/2026 - 20:07, Alert level: High"* and *Flooding Update, "Updated: Fri, 07/31/2026 - 15:22, Alert level: Medium"*. As in Lincoln, expect flood-related discretionary relief outside any standing programme (news items name "expanded flood-related waste collection").

### NOTL Volunteer Talent Bank — Snow Shovelling Assistance ⭐⭐ THE ONLY SNOW HELP IN ALL SIX MUNICIPALITIES
- **What it is:** the Town matches a resident who needs snow cleared with a registered local volunteer who will do it.
- **Who runs it:** Town of Niagara-on-the-Lake — **municipal**, run through the Customer Experience team.
- **Which municipality:** Town of Niagara-on-the-Lake.
- **Catchment (source's words):** > "**If you or someone you know** could use a helping hand with snow removal, we're here to connect you with local volunteers."
- **Disability hook — AND THE FINDING IS THAT THERE ISN'T ONE:** the brief asked whether there is a disability or age test. **There is none.** The published text imposes no eligibility criterion at all, and **I loaded the actual request form and read its fields**: `https://www.notl.com/webform/shoveling_assistance` — LOADED-OK (301→200), **150,541 bytes**. Its complete field set is **First Name, Last Name, Address, Phone Number, Email Address**. No disability question, no age question, no income question, no medical attestation. **It is open to anyone who asks.** That is a genuinely unusual and genuinely useful fact.
- **Ages:** none stated.
- **Cost / value:** free (volunteer-provided; no fee mentioned anywhere).
- **How to apply (QUOTED IN FULL):**
  > "**How it works:** Fill out our **Snow Shovelling Assistance Request Form** online **or give us a call at 905-468-3266 ext. 0**, and our friendly Customer Experience Representatives will help you complete the form. **Once your request is submitted, we'll reach out to our registered volunteers. A willing volunteer will contact you directly to arrange assistance.**"
  → note the phone path: staff will fill the form out **for** you, which matters for someone who cannot use a web form.
- **THE EXACT CAVEAT WORDING the brief asked for, verbatim:**
  > "**Please note: while Town Staff will do their best to match requests with willing volunteers, assistance cannot be guaranteed. Additionally, the Town of Niagara-on-the-Lake is not liable for any actions, omissions, or outcomes related to the volunteer snow shovelling program.**"
- **What the volunteers actually do (from the volunteer-side copy, which defines the scope):** > "Whether it's **clearing driveways or walkways** during or after a snowfall, your support can make a big impact!" — i.e. **driveways are in scope**, which is precisely what Grimsby and West Lincoln refuse.
- **How volunteers are recruited (relevant to whether supply exists):** > "Those interested in volunteering to shovel can check the box '**Shovelling Volunteers**' in the form below, and we'll notify you when a resident submits a snow shovelling request." Volunteer sign-up: `https://www.notl.com/form/volunteer-request-form`.
- **URLs:**
  - Parent: `https://www.notl.com/recreation-events/volunteer-talent-bank` — LOADED-OK, **163,769 bytes**
  - Child (the form): `https://www.notl.com/webform/shoveling_assistance` — LOADED-OK, **150,541 bytes**
  - Also linked prominently from `https://www.notl.com/snow` (LOADED-OK, 187,893 bytes) and from `https://www.notl.com/accessibility` (LOADED-OK, 177,255 bytes) — three separate entry points, which is good information architecture.
- **Contact:** **905-468-3266 ext. 0**; info@notl.com; Town Administration Building, 1593 Four Mile Creek Road, Virgil.
- **Currency evidence:** the programme is surfaced as a live feature on the current `/snow` page and on the accessibility page; the request webform is live and accepting submissions (Drupal webform with antibot, POSTing to `/form/shoveling-assistance`). **No dated artifact** — this is the weak point.
- **Confidence:** **high** that it exists and that the process and caveat are as quoted; **medium** on whether volunteer supply is real in any given winter (the Town says so itself: "assistance cannot be guaranteed").
- **Already carried?** No match. **New.**
> **Phase A CONFIRMED and extended.** Phase A had the phone number and the "cannot be guaranteed" phrase. Added here: the actual form URL, its **complete field list** (proving no eligibility test), the phone-assisted intake path, the driveways-and-walkways scope, the liability disclaimer, and the volunteer-recruitment mechanism.
> **Cross-municipal significance:** this is the **only** programme in my six that answers "I have a disability and cannot clear my snow." Grimsby and West Lincoln refuse in writing, Pelham refuses on resource grounds, Wainfleet is silent, Lincoln is silent on driveways. **NOTL is the outlier and should be named as the model.**

### NOTL Alarm Assistance Program (AAP) — free fire-service home visit, explicit disability eligibility ⭐
- **What it is:** a firefighter from the Community Risk Reduction Division comes to your home, free, and makes sure your smoke and CO alarms are installed correctly and working.
- **Who runs it:** **Niagara-on-the-Lake Fire & Emergency Services, Community Risk Reduction Division** — municipal. (The brief said to check the fire service specifically. This is what was there.)
- **Which municipality:** Town of Niagara-on-the-Lake.
- **Catchment / disability hook (QUOTED):**
  > "The Alarm Assistance Program (AAP) is a **free program** intended to assist Niagara-on-the-Lake **homeowners aged 65 and over and anyone with a disability or limited mobility**."
  > "If you are a senior and own your home **or have a physical disability** and need assistance confirming your home is compliant with the laws surrounding smoke and carbon monoxide alarms, please contact the Niagara-on-the-Lake Fire & Emergency Services Department…"
  → note the slight inconsistency in the Town's own wording: the headline says "**anyone** with a disability or limited mobility", the how-it-works paragraph narrows to "a **physical** disability". Worth surfacing as-published rather than resolving.
- **Ages:** 65+, **or** any age with a disability/limited mobility. **Homeowners** — renters are not addressed.
- **Cost / value:** the **visit and labour are free**. Explicit carve-outs, quoted: > "Please note that there will be a **cost recovery fee for alarms that are supplied and installed by Staff**." and > "Any homes that require new smoke or carbon monoxide alarms to be installed **may be subject to a fee**. For details regarding smoke and carbon monoxide alarm pricing, please call 905-468-3266." Batteries: > "**Please have the necessary batteries ready for our staff to use.**"
- **What staff will do (published list):** test the alarms; confirm correct locations; **replace batteries including backup batteries in hardwired alarms**; install/replace/relocate **battery-operated** alarms; provide life-safety information.
- **Hard limit, quoted:** > "if your home contains **hardwired alarms, they must be serviced, replaced or installed by a licensed electrician. CRR staff are not able to replace any defective or expired hardwired smoke or carbon monoxide alarms.**" And hardwired must be replaced with hardwired, not battery.
- **How to apply:** phone **905-468-3266**, email **firedepartment@notl.com**, or the online **Alarm Assistance Form**. Appointments Mon–Fri 8:30 a.m.–4:30 p.m. > "You will be contacted by Staff **within 2-3 business days**."
- **It is a STANDING relationship, not one visit (quoted):** > "The Alarm Assistance Program is intended as a **continual program with registered participants receiving an annual phone call** regarding any required assistance to test, check or replace smoke alarms, carbon monoxide alarms, or batteries. **Participants can opt-out or request no further follow-up at any point.**"
- **URLs:** `https://www.notl.com/alarm-assistance-program` — LOADED-OK, **161,171 bytes**.
- **Contact:** 905-468-3266; firedepartment@notl.com.
- **Currency evidence:** live linked from the primary navigation under Fire & Emergency Services; content is operational and internally consistent. No dated artifact.
- **Confidence:** **high.**
- **Already carried?** No match. **New.**
> **This is the closest thing to a "vulnerable person registry" found in any of my six** — participants are *registered* and receive an *annual* call. It is not an emergency-response registry, but for a disabled homeowner it is a recurring, free, in-home safety touchpoint from the fire service.

### NOTL day-camp financial assistance — MUNICIPAL, and it refutes Phase A a second time
- **What it is:** the Town may cover or reduce camp fees for a NOTL resident who cannot afford them.
- **Who runs it:** Town of Niagara-on-the-Lake, Recreation Programs — **municipal**.
- **Catchment (QUOTED IN FULL — this is the whole programme as published):**
  > "**For Niagara-on-the-Lake residents who may require financial assistance for camp participation, the Town may offer support for those who meet eligibility requirements. Please contact programs@notl.com to inquire.**"
- **Disability hook:** none. Income/affordability, and the "eligibility requirements" are not published.
- **Ages:** camp ages as published per programme.
- **Cost / value:** unpublished. What it offsets is published: **PD Day Camp** resident $44.00 / non-resident $49.25; **March Break Camp (Mar 16–20, 2026)** resident $165.00 / non-resident $183.75; **Winter Break Camp** resident $44.00 / non-resident $49.25 per day — all marked "(2025 rates)". Before Care 7:00–8:45 a.m. and After Care 4:30–6:00 p.m. extra on multi-day camps; **not offered on single-day registrations**.
- **How to apply:** email **programs@notl.com**. Registration is through **ActiveNet**.
- **URLs:** `https://www.notl.com/day-camps` — LOADED-OK, **174,728 bytes**.
- **Contact:** programs@notl.com; **905-468-4FUN (4386)**.
- **Currency evidence:** 2026 camp dates published (Jan 16 and Feb 13, 2026 PD days; Mar 16–20, 2026 March Break; Dec 22 2025 – Jan 2 2026 Winter Break). **But the fees are labelled "(2025 rates)"** — a small, self-declared staleness.
- **Confidence:** **high** that the offer exists; **low** on what it delivers (no amount, no test, no form — same shape as Grimsby's).
- **Already carried?** No match. New.
> ⚠ **SECOND REFUTATION OF PHASE A.** Phase A recorded no recreation fee assistance in any of the six. **Grimsby has one (in a Canva guide) and NOTL has one (on its Day Camps page).** Both are discretionary contact-us routes rather than named programmes — which is exactly why a keyword sweep for "subsidy"/"fee assistance program" misses them. **The pattern to carry forward: in small Ontario municipalities the fee help is usually an unnamed sentence, not a programme.**

### NOTL Transit Services — the CLEAREST transit page in all six, and it settles the regional contradiction ⭐
- **What it is:** NOTL's own explanation of both microtransit and specialized transit, including the in-town exclusion.
- **Who runs it:** Niagara Transit — regional; page is the Town's.
- **The in-town exclusion IN NOTL'S OWN WORDS (QUOTED):**
  > "**Important for Niagara-on-the-Lake residents:** Specialized Transit trips can currently be booked **into or out of** Niagara-on-the-Lake **only**. **Specialized Transit trips within Niagara-on-the-Lake are not available currently.** Service levels and hours vary across the Niagara Region."
- **AND THE REMEDY, on the same page (QUOTED) — this is what the other five towns fail to do:**
  > "**Microtransit** is an on-demand, shared-ride transit service operated by Niagara Transit. It provides flexible transportation to and from locations **within the Niagara-on-the-Lake community**, helping connect residents to areas not served by fixed bus routes. Microtransit offers **curb-to-curb service within Niagara-on-the-Lake**, meaning riders are picked up and dropped off close to their requested locations."
- **⚠⚠ THIS SETTLES ABSENCE B10.** West Lincoln's site says "Niagara Region Transit does not provide local transportation within West Lincoln." NOTL's site says microtransit gives **curb-to-curb service within** the town; Grimsby's says riders may "travel anywhere within Grimsby, Lincoln, Pelham, Wainfleet, and West Lincoln"; even Lincoln's stale page prices "$3 for trips **within Lincoln**." **Three first-party municipal sources against one. West Lincoln's statement is almost certainly wrong and is actively steering disabled residents away from the only service that would work for them.** Confidence: high.
- **Specialized transit eligibility (QUOTED):** > "Specialized Transit is an application-based, shared-ride service for people with **mental or physical disabilities** that significantly impact their ability to use regular transit services. Trained operators provide enhanced support, including **assistance from your door to the vehicle and help with mobility devices**." And: > "Eligibility is determined based on the **practical challenges** a person faces using conventional transit, **not solely on medical diagnosis**. Factors such as **age, income, or the availability of regular transit services do not affect eligibility**."
- **How to apply for specialized transit (QUOTED — the operational detail nobody else publishes):**
  > "Applying requires completion of a **two-part application form**: **Part One: Personal information** · **Part Two: Must be completed by a medical professional**. Applications can be: Completed online · Downloaded from the Niagara Transit website · **Picked up at a transit terminal** · **Requested by mail**. **Application processing time is approximately two weeks.**"
- **SUPPORT PERSON — a high-value, easily-missed entitlement (QUOTED):**
  > "**Approved riders who require a support person may travel with them at no additional cost, provided this need is indicated by a medical professional on the application. Support persons must use a valid support person pass.**"
  → the "indicated by a medical professional **on the application**" clause means this must be captured at application time. A family that does not ask their doctor to write it in loses a free companion fare.
- **Microtransit booking (QUOTED):** NTPlus App · online at **book.niagaratransitplus.rideco.com** · **by phone 1-833-678-5463 (Option 1)**. "Trips can be **pre-booked up to 7 days in advance**." Service hours: **Monday–Saturday 7:00 a.m.–11:00 p.m.; Sundays and Holidays: Closed.** Booking step 2, quoted: > "Select the number of riders and **note any accessibility needs (e.g., seniors, youth, mobility devices)**."
- **Fares (QUOTED):** > "Microtransit and Specialized Transit in Niagara-on-the-Lake use the **same fares as Niagara Transit bus service**." (No dollar figure on the Town's page — arguably the right choice, since that is what went stale on Lincoln's.)
- **URLs:** `https://www.notl.com/town-services/roads-infrastructure/transit-services` — LOADED-OK, **165,211 bytes**.
- **⚠ ONE STALE ELEMENT ON AN OTHERWISE CURRENT PAGE:** the page's sidebar still reads **"Related Links: NRT OnDemand Home Page · Contact: NRT OnDemand Customer Service, support-niagara@ridewithvia.com, 289-302-2172"** — the same discontinued brand and third-party operator contacts that make Lincoln's whole page wrong. **The body is current (Niagara Transit Plus, 1-833-678-5463, 7 a.m.–11 p.m.); the sidebar is not.** A reader who uses the sidebar contact gets the old operator.
- **Confidence:** high. **Already carried?** No match. New.

### NOTL StopGap Ramp Program — a real municipal ramp programme, but it is BUSINESS-facing
- **What it is:** free lightweight portable ramps for single-step storefront entrances.
- **Who runs it:** Town of Niagara-on-the-Lake with the **StopGap Foundation** — municipal + charity.
- **Which municipality:** Town of Niagara-on-the-Lake ("downtown core" emphasis).
- **⚠ Who it is NOT for:** **households.** Verbatim: > "**Eligible Niagara-on-the-Lake businesses** are encouraged to apply." Do not surface this to a family looking for a ramp at home — for that, the answer is the regional **Niagara Renovates** programme (surfaced in the Wainfleet section).
- **Disability hook (QUOTED):** > "These ramps help remove obstacles for **residents and visitors with mobility challenges**… They provide an immediate improvement for **individuals using mobility devices, pushing strollers, or facing other access challenges.**"
- **Cost / value:** free to the business; "The Town has established funding to support a **limited number** of ramps to eligible businesses free of charge, on a **first-come, first-served** basis."
- **Deadline (published and precise):** > "**Applications will open on March 27, 2026, and will close on May 15, 2026.**"
- **Business eligibility, quoted:** located in NOTL · "**Have a single-step entrance between two and seven inches** at the primary public access point" · sufficient clearance · landlord must not object if leasing · submit photos and measurements · sign a StopGap Foundation agreement accepting liability, agreeing to store the ramp when not in use and **maintain it (e.g., snow/ice removal)** · **"Provision of proof of $2 million liability insurance."**
- **Design constraint worth noting:** the Municipal Heritage Committee required "**one heritage-approved colour**… for all ramps"; no business branding or logos permitted; dimensions customised per location.
- **How to apply:** online StopGap Ramp Program Application. Help with the photo requirements: **communications@notl.com**.
- **URLs:** `https://www.notl.com/accessibility` — LOADED-OK, **177,255 bytes**. Also links "StopGap Ramp Accessibility Initiative Information Report to Council" and the StopGap Foundation site.
- **Currency evidence:** **2026 application window published (Mar 27 – May 15, 2026)**; a report to Council exists. Fresh.
- **Confidence:** high. **Already carried?** No match for StopGap. New.

### NOTL accessibility page — groups the right things together
- Groups three items under one heading, which is unusually good practice: **Joint Accessibility Advisory Committee · StopGap Ramp Program · Snow Shovelling Assistance**.
- Publishes: a Statement of Commitment to Accessibility; alternate formats on request; a **Multi-Year Accessibility Plan 2022-2026**; and older documents including "NOTL Annual Report 2019 of the MYAP 2018-2021" and an **"Emergency Preparedness Guide for People with Disabilities/Special Needs"**.
- Feedback process, quoted: > "Feedback may be provided by a person with a disability **in the manner deemed most convenient to them**, such as in person, by telephone, in writing, or by delivering an electronic text by email or otherwise."
- **Staleness note:** the most recent MYAP annual report published is **2019**; the current plan (2022-2026) expires this year with no successor posted. Same pattern as West Lincoln and Pelham.
- **URL:** `https://www.notl.com/accessibility` — LOADED-OK, 177,255 bytes. Confidence high.

### NOTL youth drop-in Season Passes — an affordability structure worth knowing
- **What it is:** unlimited-visit season passes for youth drop-in programmes, a cheaper route than per-visit.
- **Ages / cost (published):** Children's Play Pass (2–7), Junior Youth Rec Pass (8–12), Senior Youth Rec Pass (13–17) — **Resident $75.00 / Non-Resident $110.00**. Single visit **Resident $8.00 / Non-Resident $10.00** (cash or debit, plus signing the **Youth Program Code of Conduct**).
- **Relevant supervision facts for a disabled child:** "Parents must stay in the room for all children's pass programs." *Creative Mode* and *Sport Jam* (8–12) are "dropped off and **supervised by Town Program Leaders**"; *Open Court* (13–17 and Family 8+) is "**This program is unsupervised.**"
- **Sensory-adjacent programming (as published, not labelled as accessible):** *Mind & Movement* — > "Designed for calm, creative, and collaborative play, this program invites children to explore at their own pace in a welcoming environment. Participants can enjoy soft climbing blocks, ball pits, balance bikes, **sensory toys**, and building stations…" — a parent of an autistic or sensory-seeking child would want to know this exists, but NOTL never frames it that way.
- **Family Open Court:** > "Family members (18+) may participate **at no cost**." — i.e. a support person or parent accompanies free.
- **URL:** `https://www.notl.com/programs-youth-family` — LOADED-OK, **176,101 bytes**. Contact programs@notl.com, 905-468-3266 ext. 402. Confidence high.

### VERIFIED ABSENCES — Niagara-on-the-Lake

**F1. No municipal property-tax relief and NO mention of the regional low-income seniors / persons-with-disabilities relief — Phase A CORRECT.**
- **Grain:** the full Property Taxes page (NOTL's tax content is a single long page).
- **Method:** `curl --compressed` + full-DOM text extraction, then read in full; plus keyword grep of the 137-URL home-nav enumeration for `tax|relief|rebate|defer`.
- **Source:** `https://www.notl.com/council-government/property-taxes` — LOADED-OK, **178,815 bytes**.
- **The only rebate NOTL publishes is "Tax Rebates for Charitable Organizations."** There is **no** low-income seniors / ODSP deferral, no s.357/358 route, no sickness-or-extreme-poverty pointer, no ARB reference for relief (the page mentions the ARB only in the MPAC/Request-for-Reconsideration context).
- **The municipal counter (this is the thing a family needs, and NOTL publishes it well):** **Donna Lake, Revenue Coordinator, donna.lake@notl.com, 905-468-3061 ext. 230.** A named person with a direct extension — better than any other of my six.
- **Dates published:** Interim due **Friday, February 27, 2026** and **Wednesday, May 20, 2026**; Final due **Friday, July 31, 2026** and **Friday, September 25, 2026**. eSend available for e-billing. Tax certificate $75.00 / rushed $105.00; tax information $55.00 / rushed $80.00 (effective January 1, 2026).
- **"No programme" vs "no help":** the entitlement exists at the Region; NOTL does not tell anyone. **Proactivity finding.** Confidence high.

**F2. No windrow/driveway snow clearing as a Town SERVICE — but this is the one town where "no help" is FALSE.**
- **Grain:** the `/snow` page (NOTL's complete winter-control content, including its FAQ accordions).
- **Method:** `curl --compressed` + full-DOM text (accordion contents recovered); keyword grep of the raw HTML for `windrow|driveway|medical|responsib` .
- **Source:** `https://www.notl.com/snow` — LOADED-OK, **187,893 bytes**.
- **What is published:** advice, not a refusal — > "**Pile all snow from your driveway and walkways on your property, not on the road. When clearing your driveway pile snow on the right side of your driveway** (if you are facing the street). This will help reduce the amount of snow pushed back into your driveway by a plow." Plus "Keep fire hydrants clear and accessible."
- **⚠ Unlike Grimsby, West Lincoln and Pelham, NOTL never says "we will not help."** It says the opposite, on the same page: the Snow Shovelling Assistance programme is featured at the top of `/snow`. **So: no plow-based windrow service, but a real, free, no-eligibility-test human alternative.** This is the correct answer for a NOTL family and the wrong answer everywhere else in the west end.

**F3. Sidewalks are cleared for everyone in NOTL — but only after a 75 mm threshold AND after all roads.**
- **VERBATIM:** > "**Step 4: Sidewalks** — **Once all roads have been plowed, and a minimum of 75 mm (3 inches) of snow has fallen at one time**, Staff begins clearing **all sidewalks** in a priority sequence."
- **Why this matters and why it is an accessibility finding:** a 60 mm snowfall triggers **no sidewalk clearing at all** in NOTL, and even above the threshold sidewalks come **after every road**. For a wheelchair or walker user this is a longer, harder wait than Pelham's (5 cm, up to 24 hrs) or Lincoln's (5–8 cm, 48 hrs). The Town publishes the threshold honestly; nobody frames it as an access barrier.
- **The resident's own obligations, published:** do not park on a public roadway during/after a storm — **Parking and Traffic By-Law 4308-09** plus the Repair and Storage Liens Act R.S.O. 1990 c. R25; tickets and towing for interfering with snow removal, parking over 12 hours, No Parking zones, within 10 m of an intersection, within 3 m of a hydrant. Private lots/plazas are the owner's responsibility and dumping their snow on a Town street can attract a fine (Highway Traffic Act s.181).
- **Useful adjacent tool:** an interactive **Snow Plow Tracker** (DiCan), "updated approximately every 15 minutes," showing roads serviced in the past 48 hours; a **Winter Control Infographic (PDF)**; after-hours winter-control emergencies **905-682-2704**. Confidence high.

**F4. No adapted or inclusive recreation programming, no inclusion support worker, and no camp 1:1 support offer.**
- **Grain:** the recreation branch as reachable from the home nav — `/day-camps`, `/programs-youth-family`, `/aquatics-programs`, `/arena-programming`, `/recreation-events/programs-activities`, `/recreational-programs-adult-senior-55`, `/recreation-events/facilities`, `/community-guide`.
- **Method:** loaded and read the camps, youth/family, aquatics and 55+ pages in full; then grepped **every NOTL HTML file I downloaded** for `adapted swim|inclusion support|support worker|1:1 support|sensory-friendly|special needs` → **exactly one hit across all of them**, and it is on the accessibility page, in the title of a provincial document ("Emergency Preparedness Guide for People with Disabilities/Special Needs").
- **Result:** the aquatics page says "a welcoming and **inclusive** environment" as marketing, and sets a physical prerequisite for some swims ("Demonstrate the ability to jump into shallow water comfortably and swim **unassisted** two widths of the pool"). Day camp publishes **no** accommodation question and **no** support offer. The 55+ programmes page yielded **zero** hits on any accessibility term.
- **"No programme" vs "no help":** unsettled and worth a phone call to **programs@notl.com / 905-468-4FUN**. The financial-assistance sentence proves the Town will discuss individual circumstances; it publishes nothing about disability accommodation. **Grain caveat: this rests on home-nav enumeration, not a sitemap — an orphaned "inclusive recreation" page would have been missed.** Confidence medium-high.

**F5. No accessible-parking benefit beyond the provincial permit.**
- **Grain / method:** the three parking pages in the home-nav enumeration — `/town-services/parking`, `/town-services/parking/permits-penalties`, `/town-services/parking/where-park-how-pay`, plus `/paying-or-disputing-parking-ticket` — keyword-grepped, not all read in full. Parking and Traffic By-Law **4308-09** is named on the snow page. No free/extended parking for permit holders and no on-street designated-space request route surfaced. Confidence **medium** (page bodies not read; the by-law text itself was not retrieved).

**F6. No emergency vulnerable-person registry — but the Alarm Assistance Program is the closest substitute in my six.**
- **Grain:** the `/town-services/fire-emergency-services/*` branch from the home nav (Fire Department, Emergency Management, Emergency Medical Services, Police, Fireworks, Open Air Burns, Fire Dept AMPS) plus `/alarm-assistance-program`.
- **Method:** home-nav enumeration + keyword grep (`registry|vulnerab|register`) + a full read of the AAP page.
- **Result:** no emergency-response registry. But **AAP registers participants and calls them annually** — a standing, disability-eligible relationship with the fire service. If the project wants to answer "does my town know I'm here", NOTL's answer is "sort of, through AAP." Confidence medium-high.

**F7. No municipal water/utility hardship relief; no HOUSEHOLD accessibility renovation grant.**
- **Grain / method:** home-nav enumeration (137 URLs) + keyword grep. The `/town-services/water-wastewater/*` branch (Drinking Water, Water Reports, Irrigation & Drainage, Protecting our Hydrants, Wastewater, Grinder Pumps) shows no arrears, leak-forgiveness or low-income credit.
- **What exists and must NOT be mistaken for relief:** a **`/service-line-warranty-program`** — an opt-in third-party warranty product, i.e. something residents **pay for**, not assistance. And the **StopGap Ramp Program** is business-facing (above).
- **The household answer is regional (Niagara Renovates), and NOTL does not publish it.** Confidence medium-high.


### ⚠ CORRECTION TO F5 — NOTL DOES have an accessible-parking benefit beyond the provincial permit
Found only after loading the **2026 Spring/Summer Community Guide PDF**, which is not reachable by URL guessing (`/community-guide` → `https://www.notl.com/media/7973`, a numeric media node). **LOADED-OK, application/pdf, 29,328,045 bytes, 48 pages**, `content-disposition: filename="2026 Spring-Summer Community Guide.pdf"`, PDF metadata `D:20260623095932-04'00'` (created 23 June 2026).
- **VERBATIM, p.28:** > "**ACCESSIBLE PARKING** — Accessible parking spaces are located throughout Town on the street and in municipal parking lots. All vehicles parking in an accessible space must display a valid Accessible Parking Permit on their dashboard **and are not required to pay for parking**. The fine for parking in an accessible space without a valid permit displayed is **$400.00**."
- **Why it matters:** NOTL has **paid parking in the Heritage District** ("parking is free at Town facilities and most areas outside the Heritage District, paid parking is in effect within the Heritage District"). A permit holder parking in an accessible space in the paid zone **pays nothing**. That is a real, quantifiable municipal benefit keyed to disability — **the only one found in my six** — and it is published **only in a 29 MB PDF**, not on any HTML page.
- **Confidence:** high (quoted from the loaded PDF). **Already carried?** No match. New.
- **Method lesson for the modality:** three of my highest-value finds (Grimsby's fee assistance, Pelham's support-person rule, NOTL's free accessible parking) live in a **guide document, not a web page**. A page-only sweep of any of these six towns returns a confident, wrong absence.

### NOTL Community Palliative Care Service — free, and it lends mobility equipment
- **What it is:** free community palliative care with volunteer companionship, caregiver relief, counselling, **mobility equipment lending** and **transportation**.
- **Who runs it:** Niagara-on-the-Lake Community Palliative Care Service — **charity/non-profit**. Published in the Town's Community Guide.
- **Which municipality:** Town of Niagara-on-the-Lake. **Where:** 1882 Niagara Stone Road, NOTL.
- **Disability hook (QUOTED):** > "Their service has Palliative Care volunteers available for **companionship and caregiver relief**, as well as professional Psychosocial Spiritual Counsellors available for end-of-life and bereavement support. They also provide peer-to-peer support for all clients. **Their service includes mobility equipment lending, transportation and caregiver support.**"
- **Cost / value (QUOTED):** > "**All services are free of charge.**"
- **How to apply:** **905-468-4433**, notlpc@bellnet.ca, www.notlpc.com.
- **URLs:** `https://www.notl.com/media/7973` (2026 Spring/Summer Community Guide, p.20) — LOADED-OK, 29,328,045 bytes; also listed at p.7 as "NOTL Palliative Care Services - 905-468-4433".
- **Currency evidence:** PDF created 2026-06-23.
- **Confidence:** high (first-party municipal publication, dated, with phone/email/web/address). **Already carried?** No match. **New.**
> **Mobility equipment lending + free transportation, in a town whose specialized transit cannot travel within it.** This is a direct answer to NOTL's in-town gap for a palliative-stream client.

### Niagara Region Adult Day Program — runs INSIDE the NOTL Community Centre
- **What it is:** planned three-hour daytime programming for adults 60+, explicitly framed as caregiver respite.
- **Who runs it:** Niagara Region — regional; hosted at a municipal facility.
- **Which municipality:** delivered at **NOTL Community Centre, 14 Anderson Lane, NOTL**.
- **Catchment / disability hook (QUOTED):** > "The Adult Day Program offers planned programming in three-hour sessions every weekday, helping **adults 60+ stay physically active, cognitively stimulated and socially connected**. The program offers a safe atmosphere where seniors can socialize and engage in meaningful programming. **Caregivers can benefit from valuable respite and peace of mind.**"
- **Ages:** 60+.
- **Cost / value (QUOTED):** > "**$16.20 per half-day session.**"
- **When:** "Monday - Friday, 9:00 a.m. - 12:00 p.m. and 1:00 - 4:00 p.m."
- **How to apply:** **905-984-2621**; `www.niagararegion.ca/living/seniors/community-programs.aspx`.
- **URLs:** `https://www.notl.com/media/7973` (Community Guide p.20) — LOADED-OK, 29,328,045 bytes.
- **Currency evidence:** PDF created 2026-06-23; the fee is given to the cent, which suggests a current schedule.
- **Confidence:** high. **Already carried?** grep of `programs.csv` shows `prog_simcoe_adult_day_program` (County of Simcoe) — a **different geography**. The Niagara one is **not carried. New.**

### Other NOTL-published contacts worth carrying (all from the 2026 Community Guide, LOADED-OK 29,328,045 bytes)
- **Newark Neighbours — 905-468-3519** (NOTL's local food bank / emergency assistance charity; named in the Town's community contacts, p.7).
- **Community Support Services — 905-682-3800** (p.7; this is the CSSN family of services that also appears on Grimsby's transportation page under a different number).
- **Meals on Wheels Niagara — 905-356-7548**, mealsonwheels.nf@outlook.com, www.mealsonwheelsniagara.ca (p.20; a second number, 905-356-9194, appears on p.7 — **the Guide publishes two different Meals on Wheels numbers**; flag both, verify before use).
- **HNHB Healthline — 1-800-810-0000**, hnhbhealthline.ca, "8:30 a.m. and 8:30 p.m., 7 days a week, 365 days a year" (p.20).
- **Niagara Long Term Care Residence**, 120 Wellington Street, 905-468-2111 ext. 210. **Radiant Care Pleasant Manor**, 15 Elden Street, 905-468-1111 (long-term care, apartments, wellness suites, life lease).
- **NOTL Community Centre — 905-468-4386 (= 905-468-4FUN), 14 Anderson Lane.** **NOTL Public Library — 10 Anderson Lane, 905-468-2023.**

**F8. NOTL is a JAAC member (per Grimsby, Lincoln, West Lincoln and Pelham) and its own accessibility page confirms the committee, but its most recent MYAP annual report is 2019.**

---

## HUNT RECORD

### Budget lines (mandatory)
- **WebSearch calls: 0 (ZERO).** I did not use the WebSearch tool at any point. The entire sweep was direct URL probing, sitemap/nav enumeration, DOM extraction and PDF extraction over `curl --compressed`. **The ~200-call shared agent-tree WebSearch ceiling is untouched by me — my siblings have the whole budget.**
- **"I ran out of search":** **NOT APPLICABLE.** I did not run out of search because I did not use any.
- **Total tool calls: 63** (Bash 59, ToolSearch 1, plus 3 file-write Bash calls counted in the 59). No sub-agents spawned (I was instructed not to, and did not).
- **Sub-agents spawned: 0.**

### Method actually used, in order
1. `robots.txt` on all six hosts (one batched call) → split the six into two CMS families:
   - **Umbraco / GovStack** — Grimsby, West Lincoln, Pelham. `Sitemap: https://www.<host>/sitemap-xml/`, paths `/section/page/`.
   - **Drupal** — Lincoln, Wainfleet, NOTL. Default Drupal robots.txt.
   (The brief predicted eSolutionsGroup `/en/<section>/<page>.aspx` for Grimsby/Pelham/Wainfleet. **That prediction was wrong.** None of the six uses `.aspx` paths. Grimsby/Pelham/West Lincoln are Umbraco on the GovStack platform with trailing-slash paths; Wainfleet is Drupal on "CiviKit"; Lincoln and NOTL are Drupal built by Upanup.)
2. Sitemap enumeration + `<loc>` extraction + keyword grep of the URL list (fee|subsid|assist|afford|access|inclusi|financ|waive|bursar|scholar|discount|help|snow|tax|transit|parking|camp|water|grant|registry|relief|senior|disab|recreation|volunteer|ramp|hardship|povert|charit|by-law|winter|road|social|older).
3. Full-page load with `curl -sL --compressed` + a Python HTML→text extractor that **strips `<script>/<style>` but keeps every `<div>` including `class="collapse"` / `aria-hidden="true"` accordion panels** — this is what caught three hidden findings.
4. PDF extraction with PyMuPDF (`fitz`), including PDF metadata dates as currency evidence. (`pdftotext`, `mutool`, `qpdf` are all absent on this machine; `pypdf` and `fitz` are present — noted for the next finder.)
5. Two API shortcuts that cost nothing: **WordPress REST** on `pelhamcares.org` (`?rest_route=/wp/v2/pages&per_page=100&_fields=link,title,modified`) for free `modified` dates, and **Issuu reader3 JSON** (`reader3.isu.pub/<org>/<doc>/reader3_4.json`) to date a Grimsby flipbook.
6. `grep -i` of `data/local_resources.csv` and `data/programs.csv` for every organisation before flagging it new (one batched call, as required).

### URL LEDGER — every URL I loaded, including the empty ones

**Sitemaps and robots (7 + 6)**
| URL | Result |
|---|---|
| `grimsby.ca/robots.txt` · `lincoln.ca` · `westlincoln.ca` · `wainfleet.ca` · `pelham.ca` · `notl.com` | all LOADED-OK |
| `https://www.grimsby.ca/sitemap-xml/` | LOADED-OK 165,242 B, 717 URLs |
| `https://www.westlincoln.ca/sitemap-xml/` | LOADED-OK 128,923 B, 535 URLs |
| `https://www.pelham.ca/sitemap-xml/` | LOADED-OK 104,006 B, 439 URLs |
| `https://www.lincoln.ca/sitemap.xml` | LOADED-OK 300 B (index) |
| `https://www.lincoln.ca/sitemap.xml?page=1` | LOADED-OK 40,041 B, 2,000 URLs |
| `https://www.lincoln.ca/sitemap.xml?page=2` | LOADED-OK 14,193 B, 613 URLs |
| `https://www.wainfleet.ca/sitemap.xml` | LOADED-OK 6,626 B, 344 URLs |
| `https://www.notl.com/sitemap.xml` | **404** (22,034 B of site chrome) |

**Grimsby (10)** — `/living-in/roads-and-sidewalks/snow-removal/` 200 121,966 B · `/living-in/transportation/` 200 99,684 B · `/living-in/transportation/transportation-options-in-grimsby/` 200 95,945 B · `/town-hall/accessibility/` 200 106,001 B · `/living-in/emergency-services-and-safety/emergency-support-and-services-in-grimsby-niagara/` 200 96,822 B · `/town-hall/rates-and-fees/` 200 108,166 B · `/parks-recreation-and-culture/classes-workshops-and-programs/` 200 103,595 B · `/parks-recreation-and-culture/recreation-programs-sports/` 200 74,717 B · `/parks-recreation-and-culture/leisure-guide/` **301→200** 72,024 B · `/living-in/property-taxes/` 200 98,066 B · `/town-hall/municipal-law-enforcement/parking/` 200 101,600 B · `/news/post/the-town-of-grimsby-winter-2026-leisure-guide-is-here/` 200 74,222 B.
**Grimsby documents:** `media/svwbkrw5/schedule-q-community-services-program-fees-methodology.pdf` 200 203,324 B (1 p) · `media/i4emtlas/schedule-m.pdf` 200 198,454 B (2 pp, **no relevant hits**) · `issuu.com/townofgrimsby/docs/recreation_guide` 200 35,948 B (**SPA shell, useless**) · `reader3.isu.pub/townofgrimsby/recreation_guide/reader3_4.json` 200 401 B (**useful — dated the doc 2020-11-26, 9 pages**) · `canva.link/f05djkg7gulo2hu` → `canva.com/design/DAHQNq4XYEY/…/view` 200 **320,231 B** (**the jackpot**).

**West Lincoln (7)** — `/living-here/property-taxes/property-tax-relief-programs/` 200 85,480 B · `/living-here/roads-and-sidewalks/winter-maintenance/` 200 87,474 B · `/living-here/transit/` 200 78,468 B · `/living-here/social-services-and-housing/` 200 76,867 B · `/recreation-and-leisure/day-camps/` 200 81,531 B · `/recreation-and-leisure/children-and-youth-programs/` 200 73,459 B · `/township-office/accessibility/` 200 81,951 B · `/living-here/fire-services/emergency-planning/cold-weather-relief/` 200 87,854 B · `/living-here/roads-and-sidewalks/parking/` 200 81,977 B.
**Third-party reached from West Lincoln:** `ymcaofniagara.org/programs/day-camp/helping-hands/` 200 **1,413,325 B** (Last-Modified 2026-08-21) · `ymcaofniagara.org/programs/day-camp/financial-assistance/` 200 **1,420,450 B** (Last-Modified 2026-08-21).

**Lincoln (10)** — `/PropertyTaxRelief` 301→200 204,659 B · `/services/roads-transportation/transit` 200 190,342 B · `/services/roads-transportation/snow-ice-removal` 200 187,085 B · `/services/roads-transportation/snow-ice-removal/winter-sidewalk-maintenance` 200 198,876 B · `/events-our-community/grant-opportunities/affordable-access` 200 186,462 B · `/parks-forestry-recreation-culture/program-registration/camp` 200 191,400 B · `/services/social-supports-and-services` 200 186,716 B · `/accessibility` 200 187,553 B · `/seniors` 200 188,945 B.
**Lincoln documents:** `/sites/default/files/2026-05/2026 Summer Camp Parent Handbook.pdf` 200 **2,391,282 B** (6 pp, created 2026-05-08) · `ymcaofniagara.org/programs/community-initiatives/prokids/` **301 → a PDF** · `ymcaofniagara.org/wp-content/uploads/2023/04/S.03_17_Letter-to-Community-Partners_April-2023.r2.pdf` 200 481,608 B (1 p, **the dated ProKids-is-dead artifact**).

**Wainfleet (7)** — `/living-here/transit` 200 148,333 B · `/living-here/roads` 200 162,003 B · `/taxes` 200 182,865 B · `/accessibility` 200 153,541 B · `/living-here/seniors` 200 148,844 B · `/recreation-and-culture/recreation` 200 155,615 B · `/town-hall/committees/age-friendly-advisory-committee` 200 163,136 B.

**Pelham (9)** — `/living-in-pelham/roads-parking/winter-operations/` 200 86,695 B · `/living-in-pelham/healthcare-social-services/` 200 65,167 B · `/living-in-pelham/community-guide/` 200 105,836 B · `/arts-events-recreation/camps-youth-programs/` 200 127,487 B · `/living-in-pelham/property-taxes/` 200 85,516 B · `/pelham-government/accessibility/` 200 74,160 B · `/pelham-government/municipal-grants/` 200 77,113 B · `/living-in-pelham/resident-resources/` 200 68,907 B.
**Pelham documents / third-party:** `media/ayrc1fdi/2023-01-30-youth-program-policies-and-code-of-conduct.pdf` 200 156,808 B (5 pp, `D:20230213130817`) · `pelhamcares.org/` 301→200 410,323 B · `pelhamcares.org/get-help/` 200 229,969 B · `pelhamcares.org/wp-json/wp/v2/pages?per_page=100&_fields=link,title,modified` 200 948 B (**free modified dates**).

**NOTL (12)** — `/` 200 110,237 B · `/recreation-events/volunteer-talent-bank` 200 163,769 B · `/webform/shoveling_assistance` 301→200 150,541 B · `/snow` 200 187,893 B · `/town-services/roads-infrastructure/transit-services` 200 165,211 B · `/alarm-assistance-program` 200 161,171 B · `/council-government/property-taxes` 200 178,815 B · `/accessibility` 200 177,255 B · `/day-camps` 200 174,728 B · `/programs-youth-family` 200 176,101 B · `/aquatics-programs` 200 196,789 B · `/recreation-events/programs-activities/recreational-programs-adult-senior-55` 200 166,702 B · `/community-guide` 200 168,609 B · **`/media/7973` 200 29,328,045 B `application/pdf` (48 pp, created 2026-06-23)**.

**Regional cross-checks (4)** — `niagararegion.ca/transit/niagara-transit-plus/default.aspx` **301 → `nrtransit.ca`** 57,064 B · `niagararegion.ca/transit/` 301 → same · `nrtransit.ca/microtransit/` 200 60,597 B · `nrtransit.ca/specialized-transit/` 200 **122,940 B**.

### EMPTY / FAILED PROBES — every one, and how I handled it
| Probe | Result | What I did |
|---|---|---|
| `notl.com/sitemap.xml` | **TRUE 404, 22,034 B of full site chrome** | fell back to homepage DOM link extraction |
| `notl.com/sitemap_index.xml` | 404, 22,046 B | same |
| `notl.com/sitemap.xml?page=1` | 404, 22,074 B | same |
| `notl.com/sitemap-xml/` | 404, 22,046 B | same |
| `notl.com/sitemap` | 404, 22,034 B | same |
| `notl.com/jsonapi` | 404, 22,035 B | Drupal JSON:API is disabled |
| `notl.com/jsonapi/node/page?page[limit]=50` | 404 (chrome body) | same |
| `notl.com/sites/default/files/sitemap.xml` | 404, 22,055 B | same |
| `notl.com/search/node?keys=snow` | 404, 22,323 B | no Drupal core search route |
| `grimsby.ca/parks-recreation-and-culture/leisure-guide/` PDF hunt | **no PDF exists** — the guide is a Canva flipbook | followed `canva.link` → extracted text nodes from the bootstrap JSON in the DOM |
| `issuu.com/townofgrimsby/docs/recreation_guide` | 200 but **SPA shell, zero content keywords** — a textbook false 200 | used `reader3.isu.pub/.../reader3_4.json` to date it (2020) and abandoned it as legacy |
| `ymcaofniagara.org/.../prokids/` | 200 **but the body is a PDF** (silent 301 to a 2023 letter) | read the PDF — it turned out to be the single most valuable currency artifact of the sweep |
| Grimsby Schedule M (`schedule-m.pdf`) | loaded, **0 hits** on subsidy/assist/waive/inclusion | recorded as an empty leg supporting absence A4 |
| Wainfleet `/recreation-and-culture/recreation` | loaded, **0 municipal programmes** | that emptiness IS the finding (absence E1) |
| Pelham whole-sitemap grep for `transit` | **0 matches in 439 URLs** | that zero IS the finding (absence D4) |
| NOTL 55+ programmes page | loaded, **0 accessibility-term hits** | recorded as an empty leg supporting absence F4 |
| `nrtransit.ca/microtransit/` zone map | loaded, but the service-area data is in an **interactive JS map** not present in the served HTML | could not settle from the region site; settled instead by triangulating three municipal pages |

### BLOCKS ENCOUNTERED — and there were fewer than expected
- **No 403s. No bot-blocking. No Cloudflare interstitials. `r.jina.ai` was never needed and was never called.** All six municipal hosts, both YMCA pages, Pelham Cares, `nrtransit.ca` and the Canva/Issuu endpoints served plain content to `curl --compressed` with a desktop UA.
- **`--compressed` mattered.** It was used on every request from the first call; no raw-gzip binary garbage was ever seen.
- **The real obstacles were structural, not defensive:** no sitemap on notl.com, no site search anywhere, content hidden in collapsed accordions, and content published only inside flipbooks/PDFs.
- **Missing local tooling worth recording:** `pdftotext`, `mutool` and `qpdf` are **not installed**; `pypdf` and **`fitz` (PyMuPDF)** are. Python is 3.9.6.

### THE TRAP, MEASURED — collapsed accordions and non-HTML publication
The brief warned that a fetch-only agent had previously written "this town has no recreation fee-assistance program" while the programme sat in a collapsed JavaScript accordion. **That failure mode is live in this area and I hit it five times.** In every case the content WAS in the served DOM and was recovered by keeping `<div>` contents during text extraction:
1. **West Lincoln** — the "Low income seniors and low income disabled persons" tax deferral, inside `<div class="collapse">` with `aria-expanded="false"`.
2. **Pelham** — "My Child may require additional support to attend camp, can they attend?", inside a collapsed camps FAQ.
3. **Wainfleet** — "Tax Relief Programs… seniors, low-income, people with disabilities", inside `aria-hidden="true"` accordion markup.
4. **Grimsby** — the entire snow-removal FAQ, including both explicit refusals, inside collapsed panels.
5. **Pelham / NOTL** — winter-operations and snow FAQs likewise.
**And a sixth variant the brief did not anticipate:** three of my best findings are not on any HTML page at all —
- **Grimsby's recreation fee assistance** exists only in a **Canva flipbook** (`canva.link/f05djkg7gulo2hu`);
- **Pelham's support-person requirement** exists only in a **2023 PDF policy**;
- **NOTL's free accessible parking for permit holders** exists only in a **29 MB Community Guide PDF**.
**Recommendation for the modality: a municipal sweep is not complete until the town's recreation/community GUIDE has been opened, whatever format it is in.**

### PHASE A: WHAT HELD AND WHAT DID NOT
| Phase A claim | Verdict | Evidence |
|---|---|---|
| None of the six has recreation fee assistance | **REFUTED for 2 of 6** | **Grimsby** ("If you require financial assistance for program fees, please contact us…", Fall 2026 Leisure Guide) and **NOTL** ("the Town may offer support for those who meet eligibility requirements… programs@notl.com", /day-camps) |
| Grimsby publishes an explicit snow refusal | **CONFIRMED verbatim** | "The Town will not clean off snow from your driveway entrance. If you have a medical condition, please contact family, neighbours, or contractors…" |
| West Lincoln publishes an equivalent refusal | **CONFIRMED verbatim, and it is near-identical boilerplate** | "The Township will not remove snow from your driveway. If you have a medical condition, please contact family, neighbours or contractors…" |
| NOTL Volunteer Talent Bank snow shovelling, 905-468-3266 ext. 0, "assistance cannot be guaranteed" | **CONFIRMED verbatim + extended** | form URL, complete field list (**no disability or age test**), phone-assisted intake, driveways-and-walkways scope, liability disclaimer |
| Lincoln → Jumpstart / KidSport | **CONFIRMED first-party** | `/events-our-community/grant-opportunities/affordable-access` |
| Pelham → Pelham Cares | **CONFIRMED first-party, with full charity intake** | Town Community Guide → pelhamcares.org/get-help/ |
| West Lincoln → YMCA Helping Hands | **CONFIRMED first-party, and it is much bigger than a referral** | 1:1 support, $360/week, waitlist, PSW fallback with a June 1 deadline |
| Lincoln's "Affordable Access" still lists ProKids as live when it is not | **CONFIRMED, and DATED** | Niagara Region letter, **April 21, 2023**: ProKids → **Niagara Kids Benefit**, moved to the Region, **OW-recipient-specific** from May 1, 2023 |
| Lincoln transit page stale: NRT OnDemand, uLinc discontinued, ridewithvia, 2022-era $3/$6 fares | **CONFIRMED verbatim, every element** | plus hours wrong (7–10 p.m. vs 7–11 p.m.) |
| Wainfleet transit page reproduces the Jan-2023 launch announcement verbatim | **CONFIRMED — and it is the WHOLE page** | no fare, no booking route, no exclusion mention |
| NOTL and Pelham do not advertise the regional tax relief | **CONFIRMED for both** | NOTL publishes only a charity rebate; Pelham publishes only fire/demolition adjustments |
| Lincoln had a windrow pilot that was DISCONTINUED | **NOT CONFIRMED — could not date it, could not find it at all** | see absence C2. "windrow" appears **0 times** on Lincoln's snow, sidewalk and transit pages. The only "Pilot Program" language attaches to **sidewalk** clearing. **Do not carry the windrow claim.** |

### CROSS-MUNICIPAL CONTRADICTIONS FOUND (all first-party against first-party)
1. **In-town microtransit — SETTLED 3-to-1 against West Lincoln.** West Lincoln: "Niagara Region Transit **does not provide local transportation within West Lincoln**." NOTL: microtransit "offers **curb-to-curb service within Niagara-on-the-Lake**." Grimsby: "travel anywhere **within** Grimsby, Lincoln, Pelham, Wainfleet, and West Lincoln." Lincoln (stale but corroborating): "$3 for trips **within Lincoln**." → **West Lincoln's page is almost certainly wrong and is steering disabled residents away from the one service that works.** One phone call to 1-833-678-5463 closes it.
2. **JAAC membership — six or seven?** Grimsby, Lincoln and West Lincoln all say **six** (Grimsby, Lincoln, NOTL, Pelham, Thorold, West Lincoln). Pelham says **seven**, adding **Port Colborne**, and its page is the freshest (2026 awards, JAAC Annual Report 2025). Unresolved; low stakes.
3. **Meals on Wheels has two different phone numbers on two pages of the same NOTL Community Guide** (905-356-9194 on p.7; 905-356-7548 on p.20).
4. **NOTL's own transit page contradicts itself:** current body (Niagara Transit Plus, 1-833-678-5463, 7 a.m.–11 p.m.) vs a stale sidebar (NRT OnDemand, support-niagara@ridewithvia.com, 289-302-2172).

### WHAT I COULD NOT SETTLE — stated plainly
1. **Lincoln's windrow-pilot discontinuation.** No first-party dated artifact found. The escribe/council-minutes archives (Grimsby's `pub-grimsby.escribemeetings.com` and the equivalents) are JS-driven and were **not** searched by any of my six sweeps — that is the obvious next leg for anyone who needs the date.
2. **Whether Lincoln's Winter Sidewalk Maintenance "Pilot Program" has been made permanent.** The page uses both "pilot" and "program"; maps are 2025, reports are 2021.
3. **Whether any of the six will waive a recreation or building-permit fee on request.** I read the fee-schedule *pages* but did **not** read every fee by-law schedule line-by-line for a discretion clause. **West Lincoln's full Parking By-law is not published online at all** ("please visit the Township Office…"), so a waiver clause there is unverifiable from the web by design.
4. **Whether any of the six will support a disabled child in its own day camp.** Lincoln alone publishes a route (registration field + 905-563-2799 ext. 283). Grimsby, Wainfleet and NOTL publish nothing; Pelham publishes the opposite. **This needs four phone calls, not more web work.**
5. **Whether the Grimsby Red Cross Accessible Transportation Program still runs.** Its page names the dissolved HNHB **LHIN** as funder. Flagged as a lead, not a row.
6. **CSSN's own operational detail** (fare, notice, extension). Taken from Grimsby's page, which carries two provably dead facts elsewhere; not verified at CSSN itself.
7. **Whether NOTL has orphan pages** not linked from its home nav. NOTL is the only one of my six with no sitemap, so its absences rest on a **137-URL home-nav enumeration**, a weaker grain than the other five.

### RANKED CALL LIST FOR THE OWNER (highest value per minute)
1. **Niagara Transit 1-833-678-5463** — "Can a West Lincoln resident book a microtransit trip *within* West Lincoln?" Settles contradiction #1 and unblocks the biggest in-town gap question in the area.
2. **Pelham Recreation 905-892-2607 (Office of Recreation, Culture and Wellness)** — "My child needs 1:1 support at camp. Do I have to supply the support person, and does Passport/SSAH funding count?" Tests whether the 2023 policy is enforced as written.
3. **YMCA of Niagara Day Camp office 905-934-9755 ext. 280** — Helping Hands availability and the **June 1** independent-PSW deadline.
4. **Grimsby Community Services 905-945-1288** — "What are the 'assistance options' for program fees, and is there anything for a child who needs extra support?" (One call answers both Grimsby unknowns.)
5. **Lincoln Recreation 905-563-2799 ext. 283** — the published extra-support line; confirm what it actually delivers.
6. **NOTL Recreation programs@notl.com / 905-468-4386** — camp financial assistance eligibility, and whether any accommodation is offered.
7. **Niagara Region Ontario Works Discretionary Team 905-641-9960 ext. 6072** — is the **Niagara Kids Benefit** genuinely OW-only, or can an ODSP household qualify? This determines whether Lincoln's stale ProKids text has cost families anything.
8. **CSSN 905-563-9501 ext. 24** — confirm the volunteer-driver service, its fare and its disability stream.

