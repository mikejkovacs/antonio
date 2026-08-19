# Hamilton — the ORCHESTRATOR's own browser passes (hamilton.ca WAF + JS-only pages)

Method: in-app Browser pane, own tab, `navigate` + `javascript_tool` + `get_page_text`.
hamilton.ca returns a real page in a browser; fetch-only agents are WAF-blocked.
Started 2026-08-19.

---

## A. STRUCTURAL FINDING — the City's mega-menu is a complete, machine-readable IA

`document.querySelectorAll('a')` on `https://hamilton.ca/` (home page) yields **1,487 unique
in-site paths** — the entire published information architecture, rendered client-side into the
mega-menu. This is Hamilton's analogue of Toronto's benefits picker, and it is **strictly better**:
it is not a curated "benefits" list with a disability tag, it is the whole site.

**Consequence for the method:** on a Drupal-style municipal site with a full mega-menu, one browser
call enumerates the URL space more completely than a sitemap crawl or any number of searches.
Recorded as a reusable technique.

A keyword filter over those 1,487 paths returned **345 potentially relevant paths**. The
disability/benefit-bearing subset, deduplicated against the carried inventory, is below.

### A1. Top-level sections
`/people-programs` · `/home-neighbourhood` · `/things-do` · `/build-invest-grow` · `/city-council`

### A2. The City's OWN accessibility index (runbook v1.13 first step) — FOUND
It hangs off **People & Programs → Inclusion, Diversity, Equity & Accessibility**, NOT off a
social-services or recreation tree:
- `/people-programs/inclusion-diversity-equity-accessibility/accessibility-services`
- `/people-programs/inclusion-diversity-equity-accessibility/accessibility-services/accessibility` (Guidelines & Policies)
- `/people-programs/inclusion-diversity-equity-accessibility/accessibility-services/multi-year` (Multi-Year Accessibility Plan)
- `/people-programs/inclusion-diversity-equity-accessibility/accessibility-services/accessibility-0` (Feedback/Complaint form)
- `/city-council/awards-tributes/accessibility-awards`
- `/build-invest-grow/planning-development/planning-policies-guidelines/barrier-free-guidelines`
- `/build-invest-grow/planning-development/planning-policies-guidelines/transit-bus-stop-accessibility`
- `/things-do/venues-facilities-bookings/event-planning-information/event-accessibility`
- `/city-council/municipal-election/election-resources/election-accessibility-plan`

⚠ Note the Toronto lesson applies: this index is an ACCESSIBILITY/AODA tree (corporate compliance),
not a benefits list. It will NOT contain Special Supports, Taxi Scrip or Fare Assist. Do not use it
as a scope filter.

### A3. Candidate-bearing paths NOT in the carried inventory (from the IA harvest)

**Financial & Stability Supports → Support Programs** (`/people-programs/financial-stability-supports/support-programs/…`)
- `learning-earning-and-parenting` — LEAP
- `dental-denture-services` — OW/ODSP dental & dentures (distinct from the carried Public Health adult dental clinic)
- `free-menstrual-products`
- `funerals-burials-cremations`
- `holiday-registry`
- (carried: `home-management-program`, `special-supports-program`, `snow-clearing-subsidy`)

**Housing & Shelter → Housing Supports** (`/people-programs/housing-shelter/housing-supports/…`)
- `canada-ontario-housing-benefit` — settles `cohb_local_admin`
- `emergency-repair-program`
- `eviction-prevention`
- `housing-allowances`
- `rent-secure`
- `veteran-homelessness-program`
- (carried: `housing-emergency-fund`, `ontario-renovates-programs`, `residential-care-facilities-subsidy-program`)
- `/people-programs/housing-shelter/housing-services/priority-applications` — Special Priority / RGI priority streams
- `/people-programs/housing-shelter/tenant-landlord-resources/tenant-support-program`
- `/people-programs/housing-shelter/tenant-landlord-resources/tenant-defence-fund-pilot-program`
- `/people-programs/cityhousing-hamilton/tenants/housing-support-programs`

**Early Years & Child Care**
- `/people-programs/early-years-child-care/child-care-services/financial-support-child-care`
- `/people-programs/early-years-child-care/child-care-services/child-care-subsidy-calculator`
- `/people-programs/early-years-child-care/child-care-services/red-hill-family-centre` — candidate for `family_hub`
- `/people-programs/early-years-child-care/early-years-services/earlyon-child-and-family-centres`
- `/people-programs/early-years-child-care/early-years-services/early-years-programs-services`
- `/build-invest-grow/operating-business/child-care-licensees/child-care-fee-assistance`
- `/build-invest-grow/operating-business/earlyon-child-and-family-centre-service-providers` (+ 5 children) — the EarlyON PROVIDER list, i.e. the named agencies

**Transit / HSR**
- `/home-neighbourhood/hsr/riding-hsr/hidden-disabilities-sunflower-hsr` — **NEW, disability-specific**
- `/home-neighbourhood/hsr/accessible-transit` (+ `ats-eligibility-registration`, `accessible-low-floor-buses`, `darts`, `taxi-scrip-program`)
- `/home-neighbourhood/hsr/fares/fares-photo-ids` · `hsr-fare-assist` · `presto-cards`
- `/home-neighbourhood/getting-around/walking-pedestrians/accessible-pedestrian-signals`
- `/home-neighbourhood/getting-around/parking/mto-accessible-parking-permit-exemptions-hamilton`
- `/build-invest-grow/starting-small-business/business-licences/accessible-taxicab-owner-licence` (+ feedback form)
- `/home-neighbourhood/getting-around/driving-traffic/taxi-services-hamilton`

**Property tax / home**
- `/home-neighbourhood/property-taxes/property-tax-billing/tax-assistance-programs` — the PARENT of the carried deferral row; check for a separate rebate/grant
- `/home-neighbourhood/getting-around/streets-sidewalks/sidewalk-snow-clearing` + `snow-clearing`

**Public Health** (`/people-programs/public-health/…`)
- `healthy-pregnancy/home-visiting-programs` — the HBHC delivery page
- `mental-health/child-adolescent-services`
- `mental-health-services/mental-health-street-outreach-program`
- `dental-health/emergency-dental-services` · `childrens-dental-health` · `adult-seniors-dental-health`
- `visual-health` · `healthy-schools/public-health-services-schools/visual-health`
- `parenting/car-seat-support` · `parenting/childrens-mental-health` · `parenting/parenting-groups-hamilton`
- `healthy-schools/public-health-services-schools/public-health-nurses`

**Emergency services**
- `/home-neighbourhood/emergency-services/paramedics/medical-emergency-information-program` — a vulnerable-person/medical-registry analogue

**Recreation / youth**
- `/things-do/recreation/programs/adapted-and-inclusive-programming` (carried — DEPTH)
- `/things-do/recreation/customer-service/recreation-assistance-program` (carried — DEPTH)
- `/things-do/recreation/customer-service/admissions-memberships` · `how-register` · `swimming-policies-guidelines`
- `/things-do/recreation/programs/centre-youth-recreation` — "The Centre"
- `/people-programs/youth-services`
- `/city-council/plans-strategies/strategies/youth-strategy/xperience-annex-youth-support-hamilton`
- `/city-council/plans-strategies/strategies/community-safety-and-well-being-plan/hamiltons-child-and` — Child & Youth Network

**Grants (program index, not a funder sweep)**
- `/people-programs/community-funding-grant-programs/city-enrichment-fund/cef-community-services` — the CEF Community Services recipient list names local disability agencies

---

## B. Page reads

### B1. `/people-programs/inclusion-diversity-equity-accessibility/accessibility-services` — LOADED-OK (browser)
**Date modified June 14, 2023.**

⚠ **VERIFIED ABSENCE, browser method: the City of Hamilton has NO municipal "services for people
with disabilities" index.** Hamilton's accessibility tree is corporate AODA compliance only. Its
entire contents: Multi-Year Accessibility Plan · Accessibility Guidelines & Policies · Accessibility
Feedback/Complaint Form · Barrier Free Guidelines · a related link to the Advisory Committee for
Persons with Disabilities · a link to `idpwd.org` for Dec 3 · a 2022 ACPD Accessibility Fair.
**Not one service, benefit or program is listed on it.**

**Structural consequence — this is a cross-area ASYMMETRY the build must encode.** Toronto's
equivalent page is a curated program index (its single most productive page). Hamilton's is a
compliance page a caregiver gains nothing from. So in Hamilton the programs are reachable ONLY
through the silos they live in — Financial & Stability Supports, Housing & Shelter, HSR,
Recreation, Public Health. **"Check your city's accessibility page" is good advice in Toronto and
useless advice in Hamilton.** It also means a disability-shaped crawl of hamilton.ca structurally
under-recalls, and the runbook v1.13 "find the City's own accessibility index first" step returns
a real but EMPTY answer here — which is itself the finding, not a failed search.

---

### B2. `/people-programs/financial-stability-supports/support-programs/special-supports-program` — LOADED-OK (browser)
**Date modified August 12, 2026** (7 days before this sweep).

⚠ **This page's `article.innerText` is 2,199 characters; its `innerHTML` is 32,246. Three
accordion panels holding the entire benefit menu are invisible to every fetch-only agent.**
This is the collapsed-accordion trap, measured again, on the single most operationally important
municipal row Hamilton has.

**A. The eligibility prose (quoted).** Three streams, not one:

> "The Special Supports Program provides a wide range of health related benefits to City residents
> living independently in the community to improve their quality of life, health, wellness, safety
> and self-sufficiency."

> "Please note Special Supports Program does not fund equipment, devices or services that have
> already been ordered or purchased. Do not order or purchase equipment prior to receiving funding
> approval."

Stream 1 — "Ontario Works (OW) or Ontario Disability Support Program (ODSP) recipients":
> "Discuss your needs with your case manager. if you have any questions about the type of benefits
> that may be covered. A note from your doctor or registered health professional may be required."

Stream 2 — ⚠ **the one we are most likely missing: NON-recipients.**
> "Low income families, individuals or seniors who: Are 18 years of age and older · Are a City of
> Hamilton resident · Do not receive Ontario Works (OW) or Ontario Disability Support Program
> (ODSP) · Have a total family income below the current Statistics Canada Low-Income Measurement
> (LIM) for your family size"

**LIM income table AS PUBLISHED 2026-08-12** (family size → income):
1 → $31,317 · 2 → $44,289 · 3 → $54,243 · 4 → $62,634 · 5 → $70,027 · 6 → $76,711 ·
7 → $82,857 · 8 → $88,578 · 9 → $93,951 · 10 → $99,033

**Named exclusions (quoted):**
> "The following individuals are not eligible for Special Supports Funding: Sponsored immigrants ·
> Those who have refugee status and covered under other programs · Those who are self-employed ·
> Those who reside in homes for special care, hospital or in a chronic or long-term care facilities"

**B. The itemised menu — three separate lists, all accordion-hidden.**

**Ontario Works clients** ("A prescription or note from a doctor or medical professional will be
required when you apply"): Adult Day Program · **Air Conditioner (applications accepted June 01 –
September 30 only)** · Assessment Fees (wheeled mobility devices; low vision) · Bath and Toilet
Aids (bath/shower chairs, transfer bench, transfer board, handheld shower kit, grab bars, commodes,
raised toilet seats, superpole, versa frame) · Bed & Furniture Accessories (allergy covers, bed
rails, furniture risers, seat lumbar supports, mattress overlays, superpole, orthopaedic pillows) ·
Breast Pumps · Compression Stockings · **Dental — "available without application by presenting your
OW Eligibility Card to your dentist"** · Diabetic Supplies · Emergency Response System · Telephone
Service for Victims of Domestic Violence · Eye Glasses and repairs · Glucometers · Hearing Aids
(aids, batteries, repairs) · Hospital Beds and Mattresses + repairs · Incontinence Supplies ·
Infant/Child Care (car seats and boosters, crib/mattress; "Layettes and Baby Supplies are available
but do not require an application") · Mastectomy Bras · Medical Devices (aero chamber, audio visual
alert system, BIPAP apnea monitor repairs, blood pressure monitor, CPAP supplies and repairs, pulse
oximeter, SAD lights, TENS machine and supplies, MedicAlert bracelet) · Medical Supplies (braces,
splints, supports; colostomy, ileostomy, urostomy supplies) · **Medical Travel (taxi to/from
medical appointments · senior bus pass for medical travel · overnight medical travel)** · Mobility
Aids (canes, crutches, standard walkers no-wheels only, wheelchair & wheeled-walker RENTALS,
batteries, repairs) · Orthopaedic Custom Footwear ("for person with severe foot deformity") ·
Orthotics · Prosthesis (artificial eyes, mastectomy bras, **prosthesis limb — "ADP top up only"**,
supplies, repairs) · Respiratory Supplies & Equipment Repairs (supplies, CPAP repairs, apnea
monitor repairs, vaporizers — "not cannabis vaporizers") · Wigs

**ODSP clients** — split into two sub-lists, and the split is the operational point:
*Via the ODSP case worker directly*: AlertMaster (visual alert for hearing impaired) · assessment
fees for wheeled mobility device · bath and toilet aids · ostomy supplies · dental for dependants
("ODSP clients can use their health card to get dental service from their dentist") · diabetic
supplies · eyeglasses and repairs · prosthesis limbs and supplies.
*Via an application to Special Supports*: Adult Day Program · Air Conditioner · bed & furniture
accessories · **dentures and repairs/additions** · **dental services for ODSP Dependant Adults only
(age 18 years and over)** · Emergency Response System · **eyeglasses for ODSP Dependant Adults only
(18+)** · **hearing aids "dependent adults only – not the primary"** · hospital beds and repairs ·
infant/child care (breast pumps, car seats and boosters, crib/mattress, layettes) · mastectomy bras ·
medical devices (aero chamber, BIPAP repairs, pulse oximeter, SAD lights) · **mobility aids —
scooters / walkers / wheelchairs "ADP top up only"** · orthopaedic custom footwear · orthotics ·
prosthesis (breast prosthesis, mastectomy bras, limb repairs) · respiratory supplies and repairs ·
wigs.

**Low income residents (no OW/ODSP)**:
> "Hamilton low income residents may be eligible to receive medical benefits under this program if
> their household income falls below the Statistics Canada Low Income Measure."

Adult Day Program · bath and toilet aids · bed & furniture accessories · compression stockings ·
**Dentures and denture repairs/additions** · **"Dental Services for persons under age 65. (Residents
over age 65 and over can apply to the Ontario Seniors Dental Care Program at 905-546-2424 ext.
3789)"** · diabetic supplies · Emergency Response System · eyeglasses and repairs · incontinence
supplies · mastectomy bras · medical devices (aero chamber, audio visual alert system, blood
pressure monitor, pulse oximeter, SAD lights, TENS) · medical supplies (braces/splints/supports,
catheters, condoms, drainage bags, dressings) · **Medical Travel (taxi, senior bus pass, overnight
travel, AND medical travel meals)** · mobility aids (canes, crutches, standard walker, temporary
wheelchair/wheeled-walker rental, repairs) · surgical supplies · prosthesis repair and supplies ·
wigs.

**C. Why this matters to the build**
1. Our Hamilton row for `prog_hamilton_special_supports` almost certainly presents ONE program.
   It is three eligibility routes with three different item lists and two different application
   channels (ODSP case worker vs. Special Supports application). Getting a family to the wrong
   channel wastes weeks.
2. **The non-recipient low-income stream is the most under-served route in the province and it is
   open in Hamilton at LIM.** This is the "income-based WITH a disability hook" case in its purest
   form and it is a genuine Hamilton/Toronto asymmetry.
3. **The air-conditioner window is OPEN as of this sweep** (June 1 – September 30; today is
   2026-08-19). Toronto's equivalent (May 1 – July 31) is closed. A refresh trigger belongs on
   2026-10-01 and 2027-06-01.
4. **`Adult Day Program` is a funded Special Supports item** — that touches the `respite_provider`
   and adult-day-program surface directly.
5. Contact surfaced for the seniors' route: **905-546-2424 ext. 3789** (Ontario Seniors Dental Care
   Program, 65+ — out of population but a correct hand-off).
6. Online route: "Special Supports benefits online application" (link on the page).
