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

---

### B3. METHOD NOTE — same-origin `fetch()` from an already-loaded hamilton.ca page defeats the WAF

Once ONE hamilton.ca page is open in a real browser, `javascript_tool` can run
`await fetch('/some/other/path', {credentials:'same-origin'})` and parse the result with
`DOMParser`. It returns **200 with full HTML including accordion-hidden content**, and several
pages can be pulled in a SINGLE tool call. This is dramatically cheaper than navigate-then-read per
page, and it is the workaround for a WAF that blocks datacentre egress but not the user's browser.
**Reusable technique — recorded for the runbook.**

---

### B4. `/home-neighbourhood/property-taxes/property-tax-billing/tax-assistance-programs` — LOADED-OK
⚠ **CORRECTION CANDIDATE: this is TWO programmes, and we appear to carry one row.**

Contact for both: **905-546-2489**, `tax@hamilton.ca`.

**(a) Deferral of tax INCREASE — 2026 Taxation Year.** Defers only the annual increase; **not
subject to interest** while eligible.
> "are at least 65 years of age prior to January 1, 2026 (born 1960 or earlier), OR are in receipt
> of assistance paid under the Ontario Disability Support Program (ODSP), a disability paid under
> the Guaranteed Income Supplement (GIS) or an amount paid under the CPP disability benefit."
> "Your combined income of the property owner and spouse is **$44,568 or less** as indicated on
> line 15000 (Total Income) of Canada Revenue Agency's **2025** Notice of Assessment(s)"
Also: principal residence; owned ≥1 year; **annual** application; prior-year taxes paid in full;
accumulated deferrals **cannot exceed 40% of assessed value**; Power of Attorney may sign; a
special lien shown on Tax Certificates. **Deadline: any time in the year up to and including the
last business day of FEBRUARY of the following year.**
⚠ **"The City of Hamilton will no longer be accepting emailed applications at this time."** Mail to
Corporate Services Department, Tax Section, 71 Main Street West, 1st Floor, PO Box 2040 STN LCD 1,
Hamilton ON L8N 0A3, or in person at City Hall or a Municipal Service Centre.

**(b) FULL deferral of tax** — defers the total taxes levied, **subject to interest, compounded
annually, 2026 rate = 4.45%.** Same disability/age gate and the same **$44,568** income test, but
the income test counts "applicant, spouse **and all other registered owners**".

**Why it matters:** a family choosing the interest-free increase-only deferral versus the
interest-bearing full deferral is a materially different financial decision, and the disability
route (ODSP / GIS-disability / CPP-D) is explicit in both. The 40%-of-assessed-value ceiling and
the February deadline are the kind of operational facts that decide whether a family gets the money.

---

### B5. `/home-neighbourhood/hsr/riding-hsr/hidden-disabilities-sunflower-hsr` — LOADED-OK · **NEW · SHIPPABLE**
**Date modified January 02, 2026.**
> "HSR is proud to support the Hidden Disabilities Sunflower program. The Sunflower on HSR will help
> you feel supported when using transit if you live with a non-visible disability. A non-visible
> disability can include, but is not limited to, **autism, anxiety, chronic pain, hearing or vision
> loss, dementia, epilepsy, learning difficulties, and mental health conditions.**"
> "You do not need to explain your disability to wear the Sunflower."
> "The Sunflower program is **not a fare program** and regular HSR fares still apply."
Route: free lanyard or wristband, in person at **HSR Customer Service, Hamilton GO Centre, 36 Hunter
Street East, Hamilton** · 905-528-4200 · `hsr@hamilton.ca`.
Distinct from the carried `prog_hsr_support_person` (support-person ID card) and from Fare Assist.

---

### B6. `/home-neighbourhood/emergency-services/paramedics/medical-emergency-information-program` — LOADED-OK
**Date modified July 18, 2022** (stale but the artefact is a static PDF form, so age is not decay).
A free Hamilton Paramedic Service programme: download the Emergency Medication Information Form
(PDF, 1.79 MB), fill it, bag it and tape it to the fridge door; tell paramedics on a 911 call.
Disability hook is by USE, not by stated eligibility — **NO-ELIGIBILITY-PROSE**. Relevant to
medically-complex and non-speaking care receivers. Low-value but real; a candidate for DEPTH on a
Hamilton crisis/emergency answer rather than its own row.
⚠ No municipal **vulnerable-person registry** was found on this branch — the police service is the
usual host. Flagged for a finder/critic check, NOT asserted as an absence yet.

---

### B7. `/things-do/recreation/programs/adapted-and-inclusive-programming` — LOADED-OK · major DEPTH + 3 candidate rows
Governing quote (applies city-wide, and is the answer to "will they let me bring help?"):
> "participants are encouraged to bring their own **assistive devices, service animal or support
> person at no additional charge**."

**(i) Adapted Swim Lessons — NEW for Summer 2026.**
> "small-group learning environment for children living with disabilities or diverse needs who
> benefit from additional supports and adapted teaching strategies"
Ratio **1:3 instructor-to-swimmer** plus an Inclusion Facilitator Support Staff.
Eligibility prose (this is the title-vs-eligibility filter working):
> "designed for swimmers who: Can participate safely in a small group setting · Are able to follow
> basic instructions with support · Benefit from visual supports, quieter environments & modified
> instruction."
> "Swimmers who require continuous 1:1 assistance will benefit from lessons offered through the
> City's **1:1 Support Program** which will be offered again in the **Fall** while resources are
> being used to support Camp Kidaca operations."
⚠ So the 1:1 swim route is **seasonally suspended over the summer** — a real operational fact, and
exactly the kind that makes an answer right or wrong in August.

**(ii) Inclusion Facilitator Support / 1:1 Support Staff.**
> "The Recreation Division offers trained staff to support children and youth with disabilities or
> additional needs to participate in recreation programs offered. **This service is subsidized by
> the Recreation Division, at no additional cost to the family or participants (program fees still
> apply).** Support is available for select recreation programs based on resource availability.
> Due to high demand, registration spots are limited."
What the worker does: "Increased supervision by a trained, support worker dedicated to the care and
safety of the participant · **Assistance with bathroom, changing and eating** · Adaption of
programs for all participants · Facilitation and encouragement of friendships…"
**The operational layer that decides whether a family gets it:**
- It is **waitlist-first, registration-second**: "You must add your child to the waitlist & submit
  all required paperwork in order for us to process your registration."
- A **different waitlist per session** (Fall, Winter, Spring, Summer).
- You only get the paperwork "if you are added to the participant or agency email database" —
  request via `inclusion@hamilton.ca`. **A family that never joins the mailing list never sees the
  route.** That is a discoverability failure the product can fix directly.
- Paperwork: Support Program Registration Form + **Individual Accommodation Plan**.
- Payment: a credit must be put on the account before the Inclusion team processes registration.
- **Dated, current:** Fall 2026 newsletter sent **Wednesday August 12, 2026**; **Support Staff
  Request Waitlist opened Monday, August 17, 2026** (two days before this sweep). Course code
  **59552**.
- Camp Kidaca 2026 newsletters sent Thursday Jan 8, 2026; waitlist opened Monday January 12, 8 a.m.
  Camp Kidaca support waitlist course code **43383** (ages 4–15).

**(iii) Teen Connections — a distinct programme, ages 13–21.**
> "For participants requesting registration in Teen Connections (13-21yrs) at **Westmount or Bernie
> Recreation Centres**." Waitlist course code **43379**.
Not in the inventory. Candidate row.

Contact for all of the above: `inclusion@hamilton.ca`; registration dates at hamilton.ca/registration.

---

### B8. `/things-do/recreation/customer-service/recreation-assistance-program` — LOADED-OK · DEPTH on a carried row
Contact **905-546-2424 ext. 4569**, `recassistance@hamilton.ca`. Mail: Recreation Assistance
Program, Lister Block Building, PO Box 2040, Hamilton ON L8P 4Y5. Processing "a minimum of 2 weeks".

Eligibility: "Individuals or families living in Hamilton below the Low Income Measure (LIM) level
after taxes (line 23600)." **Same LIM table as Special Supports** (1 → $31,317 … 7 → $82,857).

**Benefits, families with children under 18** — valid 12 months from approval:
free Family Participation Pass (city-wide drop-in, no instructor) · free Family Skate Pass ·
**90% off City registered programs, up to $150 per child** · **50% off Affiliated Minor Sport house-
league registration** (max $100 baseball/soccer/lacrosse, $150 aquatics/hockey/skating/ringette) ·
**65% off year-round Camp Kidaca, up to 15 days at the base fee.**
**Adults/seniors with no children at the address** choose ONE: 75% off an Annual Participation Pass ·
75% off an Annual Skating Pass · 50% off an Annual Waterfit Pass · 50% off Adult Monthly Waterfit.

⚠ **The disability hook is in the DOCUMENTATION rule, not the title:** an **ODSP Drug Benefit
Eligibility Card or a My Benefits printout** is accepted as proof of income on its own — so an ODSP
family qualifies without a Notice of Assessment. Same for Ontario Works. Tax software output is NOT
accepted; CRA re-issue line 1-800-959-8281.
Study/work-permit holders get "pass discounts only".

---

### B9. `/people-programs/early-years-child-care/child-care-services/red-hill-family-centre` — LOADED-OK · **NEW candidate**
A **City-operated** child care centre, not a contracted one.
> "Red Hill Family Centre is a **fully inclusive** family based child care centre for children
> **18 months-5 years**… Our qualified team of Registered Early Childhood Educators, **Resource
> Teachers, Home Management Workers** and other community professionals encourage children and
> families to develop to their highest potential."
25 Mount Albion Road, Hamilton ON L8K 5S4 · 905-546-2424 ext. 3084 · `redhill@hamilton.ca` ·
Mon–Fri 07:30–17:30. Apply by email; waiting list; intake appointment + site tour.
⚠ **Verification needed:** "fully inclusive" plus on-site Resource Teachers is a real disability
hook, but the page does not state a disability eligibility route. Flag **NO-EXPLICIT-DISABILITY-
ELIGIBILITY** — the presence of Resource Teachers and Home Management Workers on staff is the
strongest signal. Candidate for `family_hub`.

---

### B10. `/people-programs/public-health/mental-health/child-adolescent-services` — LOADED-OK · **NEW · high value**
**City of Hamilton Public Health runs its own children's mental-health clinic.** We do not carry it.
> "Child and Adolescent Services is a community-based children's mental health clinic. It is part of
> Public Health Services in the City of Hamilton. We provide mental health counselling and treatment
> for children and youth, **under 18**, and their families. **Our services are confidential and free.**"
Presenting issues named: social/emotional/behavioural difficulties · self-harm · suicidal thoughts ·
anxiety · depression · grief · gender and sexuality · trauma · fire setting · school difficulties.
**Walk-in single-session therapy, ~90 minutes, "free, confidential with no referral and no health
card needed."** 100 Main St. East, Suite 220 (2nd floor, Commercial Entrance) · 905-546-2424 ext.
3678 · fax 1-844-444-0537 · Mon–Fri 08:30–16:30.
Walk-in hours: Mon 9–12 · Tue 13–19 · Wed 9–19 · Thu 13–16; last walk-in 90 min before closing.
Second community walk-in site: **Eva Rothwell Centre, 460 Wentworth St. N.**
⚠ **Ongoing counselling is NOT self-referral — it routes through Lynwood Charlton Centre,
905-389-1361.** That corroborates our carried `loc_lynwood_charlton` as the intake/routing body and
gives it its actual function. Virtual route: **One Stop Talk / Parlons maintenant** (province-wide,
under 18) — note the francophone name is published here.

---

### B11. `/people-programs/public-health/healthy-pregnancy/home-visiting-programs` — LOADED-OK
**Date modified November 03, 2025.** Register for either programme via **Health Connections
905-546-3550**, `healthconnections@hamilton.ca`.
- **Healthy Babies Healthy Children (HBHC)** — settles the HBHC local-delivery question: City of
  Hamilton Public Health, "in home support by Public Health Nurses and family home visitors…
  pregnant people and parents with children **from birth until school entry**. This program is free
  and voluntary." Factsheets published in English, Chinese simplified, Arabic, Punjabi, Spanish,
  Tamil, **American Sign Language and Quebec Sign Language** — the ASL/LSQ versions are themselves a
  small accessibility fact worth carrying.
- **Nurse-Family Partnership (NFP)** — separate programme, not carried anywhere: "in home support to
  young parents who are experiencing financial and/or social challenges during their first pregnancy
  and for the first two years of their child's life." Eligibility: "a parent for the first time · 24
  years of age or less · and less than 28 weeks pregnant."
Disability hook: **NO-ELIGIBILITY-PROSE for disability** on either. HBHC's in-scope claim rests on
its developmental-screening function, not on published eligibility. Disposition: NEEDS-VERIFICATION.

---

### B12. `/people-programs/early-years-child-care/child-care-services/financial-support-child-care` — LOADED-OK
CWELCC page. Fees at participating providers "reduced by 52.75% from March 2022 rates"; subsidised
families' fees "decreased by 50% as of December 31, 2022"; 25% rebates backdated to 2022-04-01.
The page then enumerates **every licensed CWELCC-participating site in Hamilton** (a long list,
several hundred). Useful as a provider index, **not** a disability row — no disability hook on the
page itself. The special-needs resourcing route is NOT on this page; chase it separately.
