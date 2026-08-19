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

(appended below as they are done)
