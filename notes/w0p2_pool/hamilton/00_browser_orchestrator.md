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
call enumerates the *navigable* URL space in a single round-trip.

> ⚠ **CORRECTED IN-RUN, and the correction matters more than the finding.** Finders 01 and 03 both
> established independently, within the hour, that **hamilton.ca's block is USER-AGENT based, not a
> real WAF**: `curl -A "<a normal desktop Chrome UA>" https://www.hamilton.ca/…` returns 200 with
> full server-rendered Drupal 10 HTML, **accordion bodies included**. And `https://www.hamilton.ca/sitemap.xml`
> resolves to a `simple_sitemap` index of three pages holding **5,024 URLs** — 3.4× what the
> mega-menu exposes. So:
> 1. **This modality did not need a browser at all.** The task's premise ("hamilton.ca WAF-blocks
>    fetch-only agents; this is the browser-assigned modality") was true of a bare fetch and false of
>    a fetch with a UA header. The generalisable rule is the one already in the runbook —
>    *a 403 on a gov host is usually bot-blocking, not death* — extended one step: **before assigning
>    a browser, spend one probe on a normal User-Agent.**
> 2. **The mega-menu is NOT the complete enumeration I claimed.** 1,487 navigable paths against 5,024
>    published URLs. It remains the fastest route to the *citizen-facing* IA and it is what a person
>    can actually reach by clicking — but the sitemap is the enumeration, and the two answer different
>    questions. Corrected rather than deleted, because the error is the instructive part.
>
> The browser pass below is still the record of what those pages SAY, and several of its findings
> (the Special Supports accordions, the 44-facility RCF accessibility table, the Housing Emergency
> Fund's three doors) stand on their own. But it cost ~50 orchestrator tool calls to obtain content
> a UA header would have served, and that is the honest accounting.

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

---

### B13. `/people-programs/housing-shelter/housing-supports/canada-ontario-housing-benefit` — LOADED-OK · **settles `cohb_local_admin`** · ⚠ CORRECTION-SHAPED
**The door is not open, and a generic answer would be wrong in Hamilton exactly as it was in Toronto.**
> "**In Hamilton, the application process is not open to the public.** Persons experiencing chronic
> homelessness, victims of abuse and households whose housing allowances are ending have been
> identified as a priority group to receive this benefit."
> "COHB applicants must reside permanently in Ontario and be **on, or eligible to be on, the Access
> to Housing Centralized Waiting List** for Social Housing."
> "To receive the COHB, applicants must **agree to be removed from the Centralized Waiting List** for
> social housing. Households cannot receive COHB and Rent-Geared-to-Income (RGI) housing or any
> other form of housing benefit at the same time."
Operational: administered by the province (Ministry of Finance); eligibility assessed annually;
**renewal applications issued each May, must be returned by September 1** — "Clients who do not
return their annual renewal by the deadline will no longer be eligible… **Reinstatement into the
program is not permitted.**" (⚠ that deadline is ~2 weeks from this sweep.)
> "All payments under the COHB program are **exempt as income for the purposes of social assistance**
> and will not affect benefits from Ontario Works or Ontario Disability Support Program."
No disability-specific stream — the disability hook is the OW/ODSP income-exemption clause and the
RGI/ATH waitlist interaction. Disposition: SHIP as a local-administration fact + refresh trigger 1 Sep.

---

### B14. `/people-programs/housing-shelter/housing-supports/emergency-repair-program` — LOADED-OK · **NEW**
Housing Loans Officer **905-546-2424 ext. 2758**; Housing Services Division, 350 King Street East,
Suite 110, Hamilton ON L8N 3Y3, ATTENTION: Loans Officer.
> "The Emergency Repair Program (ERP) is open to **Ontario Works (OW) and Ontario Disability Support
> Program (ODSP) homeowners** to fund serious and urgent repairs… provided in the form of a **grant
> up to the amount of $5,000**. Funding for the program is limited and applications will be reviewed
> on a 'first come, first serve basis' until funding is exhausted."
Eligibility: current OW or ODSP recipient · own a Hamilton home as sole and principal residence with
**MPAC assessment at or below $330,000** · confirmed home insurance and proof all insurance and
funding sources are exhausted · property registered in your name · mortgage, taxes and utilities
up to date. Two written quotes from licensed, unrelated contractors; all work by a City-licensed
contractor.
⚠ **The accessibility line is the whole point and it cuts both ways** — eligible repairs include
"**accessibility (repairs to existing accessibility modifications only)**", while ineligible repairs
explicitly include "**accessibility modifications**". So ERP fixes a ramp or lift you already have
and will not build you one; new modifications are Person with Disabilities Ontario Renovates. Two
programmes, two officers' worth of confusion, one phone number. This distinction is worth a row.

---

### B15. `/people-programs/housing-shelter/housing-supports/housing-allowances` — LOADED-OK · **NEW** (mod 2024-02-21)
> "This benefit is **not available to the general public**. The Housing Allowance benefit is
> reserved for people experiencing chronic homelessness. Applications are identified by **Intensive
> Case Management teams** among residents currently experiencing homelessness."
Monthly flat-rate subsidy, "up to **eight years** of affordability", paid **directly to the
landlord**, unit rent must not exceed **125% of Average Market Rent** (CMHC). Must hold an active
Access to Housing waitlist application; ends when an RGI offer is made or the applicant leaves the
waitlist; annual review.
Amounts by household size: 1–2 adults 0 dependents → room/bach/1-bed → **$350** · +1 dependent →
2-bed → **$400** · +2 → 3-bed → **$450** · +3–5 → 4-bed → **$500** · +6 → 5+ bed → **$550**.
> "Allowances have been designed with the intention that there will be no impact to social
> assistance benefits (Ontario Works, Ontario Disability Support Program)."
NO-DISABILITY-ELIGIBILITY-PROSE — in scope only via the OW/ODSP interaction and the homelessness
overlap. Disposition: NEEDS-VERIFICATION, and the "not open to the public" line is the load-bearing
fact for an honest answer.

---

### B16. `/people-programs/housing-shelter/housing-services/priority-applications` — LOADED-OK · ⚠ **a shippable NEGATIVE fact** (mod 2024-02-21)
Hamilton's Access to Housing centralized waiting list has **six priority categories**: Special
Priority Status · Urgent Status · Homeless Status · Newcomer Status · Youth Status · Chronological
(plus a Terminal Illness stream described inside the same page).

⚠ **There is NO disability or medical-need priority category.** And the one health-based route says
so in terms that directly exclude our population:
> "**Terminal Illness** — For people who are terminally ill and the wait list may prevent someone
> from getting housing. **This is not meant for people who may be suffering from a serious chronic
> condition, illness or disease.**"
That is the title-vs-eligibility trap in its purest form and it is the answer to a question families
actually ask ("does my son's disability move us up the list?"). In Hamilton: **no.**

Quotas as published: "One out of every **five** offers of housing will be made to applicants with
Homeless status"; "one out of every **10**" for Newcomer; "one out of every **10**" for Youth.
Youth Status = "a youth must be **16 or 17 years old** at time of housing application."
Special Priority (abuse, co-resident within six months) and Urgent (abuse, never co-resident or >6
months ago and legal interventions exhausted) each need a Verification Form plus a professional's
letter; the eligible professionals are enumerated (doctor, clergy, lawyer, guidance counsellor,
registered social worker/SSW, teacher, victim services worker, shelter worker, settlement worker,
law enforcement officer, community health care worker, a housing-provider manager).

---

### B17. `/people-programs/financial-stability-supports/support-programs/dental-denture-services` — LOADED-OK · **NEW**
Three named routes, and the third is the one families fall through:
- **ODSP adults and spouses 18+** → "Call the ODSP office at **905-521-7280**" (health card at the dentist).
- **Children 17 and under on ODSP, ACSD or Ontario Works** → automatically enrolled in **Healthy
  Smiles Ontario**, card mailed. Questions: **Hamilton Public Health 905-546-2424 ext. 4725**.
  ServiceOntario INFO line 1-844-296-6306 (TTY 1-800-387-5559).
- ⚠ **"For ODSP Dependent Adults 18 years of age and older: ODSP dependent adults are **not covered
  under the 'ODSP dental card'**. ODSP dependent adults are to call Special Supports at
  **905-546-2590**."**
  That is precisely our population — an adult child with a disability living in the family home, on
  the parent's ODSP as a dependent adult — and the default answer ("you're covered by ODSP dental")
  is **wrong** for them.
Governing line: "Mandatory and discretionary dental services are available to those receiving
Ontario Works, Ontario Disability Support Program (ODSP), **Assistance for Children with Severe
Disabilities (ACSD)**."

---

### B18. `/people-programs/financial-stability-supports/support-programs/funerals-burials-cremations` — LOADED-OK · **NEW** (Halton ships the equivalent — a straight symmetry gap)
Administered by **Special Supports**, Mon–Fri 08:30–16:30, **905-546-2590**.
> "The City of Hamilton provides financial assistance on behalf of deceased Hamilton residents who
> do not have sufficient funds in their estate to fully cover the cost of a basic funeral, burial
> and/or cremation."
⚠ **The two traps, both quoted:**
> "City of Hamilton, Special Supports **must authorize services before a contract is signed**… Special
> Supports **will not reimburse** the cost of a funeral, burial or cremation **after a contract is
> signed**."
> "Special Supports will **not** accept an application to pre-approve arrangements for a person which
> is not deceased."
Applicant may be next of kin, any relative, or a "bona fide friend who has assumed responsibility";
if no family or friends, a professional (nursing-home administrator, hospital representative).
Unclaimed bodies: the Regional Supervising Coroner issues a written order to Special Supports
**under the Anatomy Act**. Eligibility is on the deceased's assets/life insurance/property (family
unit's assets if not single; parent/guardian's eligibility if a minor child). **No application is
required for people in receipt of OW or ODSP at time of death** — "however, eligibility must be
reviewed."

---

### B19. `/people-programs/housing-shelter/housing-supports/ontario-renovates-programs` — LOADED-OK · DEPTH on `prog_hamilton_ontario_renovates_pwd`
Contact **905-546-2424 ext. 2758**. Two streams on one page:
> "The **Person with Disabilities Ontario Renovates** offers financial assistance to low income
> households occupied by persons with disabilities who require special modifications to improve
> accessibility to their residence."
> "The **Homeowner Ontario Renovates** offers financial assistance to low-income households who own
> and occupy substandard housing to enable them to repair their dwellings to a minimum level of
> health and safety."
Mechanics: a **10-year forgivable loan up to $25,000**, interest-free and payment-free, fully
forgiven after 10 years if the home stays the sole and principal residence and all requirements are
met. **If the homeowner ceases to occupy, 10% is forgiven per year and the pro-rated balance is
repayable.** Full repayment if false information was given or funds misused.
Eligibility: **maximum total household gross annual income at or below $60,000** · **assessed value
of the home must not exceed $300,000** · mortgage, property taxes and home insurance paid up with no
arrears · repair categories Structural, Electrical, Plumbing, Heating, Fire Safety. Approved
applicants sign a Loan Agreement **registered on title**; legal and registration costs may be an
eligible cost.
⚠ Note the two housing programmes use **different property-value ceilings** — Ontario Renovates
**$300,000** (assessed value) vs Emergency Repair **$330,000** (MPAC). Same officer, same phone.

---

### B20. `/home-neighbourhood/hsr/accessible-transit/ats-eligibility-registration` — LOADED-OK · major DEPTH on `prog_hamilton_ats_darts`
⚠ **The single most-misstated fact about specialized transit, stated plainly by the source:**
> "ATS is available to people with physical or functional limitations or health conditions that are
> unable to use the regular HSR bus. **Eligibility for ATS is considered on a case-by-case basis. It
> is not based on a particular disability or income level.**"
ATS determines eligibility and registers passengers; **DARTS is the contractor**, not the eligibility
body. ATS office hours 08:30–16:30 Mon–Fri.
Process: **up to fourteen (14) calendar days** to determine eligibility. **Two different forms** —
"ATS Application Form - General" (PDF 711.56 KB) and "ATS Application Form - **Residents of
Long-Term Care**" (PDF 621.5 KB); "Please ensure the most up-to-date form is being used. Outdated
forms may not be accepted."
Part 1A–1G by the applicant; **Part 2A–2B must be completed by one of: Physician, Nurse Practitioner,
Registered Nurse (RN), Chiropractor, Physiotherapist, Occupational Therapist, or regulated/licensed
MSW (Master of Social Work)** — a notably wide list, which matters when a family cannot get a
doctor's appointment. Part 3 optional (reciprocity with other transit properties).
> "You may have to go for a **third party functional assessment** to determine eligibility."
**Categories of eligibility: Unconditional · Conditional ("able to use HSR buses under certain
conditions") · Seasonal.** There is a published **appeals** route ("How to Appeal your Eligibility").
Service model: door-to-door, shared ride, accessible entrance to accessible entrance; drivers assist
in and out of the vehicle and between the vehicle and the exterior accessible doors; at non-private
addresses also to/from a lobby or designated waiting area; at some private properties (e.g. malls)
service is to designated entrances only.

---

### B21. `/home-neighbourhood/hsr/accessible-transit/taxi-scrip-program` — LOADED-OK · DEPTH on `prog_hamilton_taxi_scrip`
> "Eligibility for Taxi Scrip is determined using the **same eligibility criteria as DARTS**, and is
> offered in conjunction with DARTS service… providing subsidized taxi fares to eligible City of
> Hamilton residents." Same 14-day determination; same ATS application form.
**The mechanics families need:** coupon books cost **$24 and contain $40 of coupons** (a 40%
subsidy); **maximum three books per month**; each book mixes $1, $2 and $5 coupons and **the holes
punched in a coupon give its value — 1 hole $1, 2 holes $2, 3 holes $5**; write your ATS passenger
number on the back of every coupon.
An **ATS Photo ID card is mandatory** to buy or spend scrip; a replacement costs **$16.67 + HST =
$18.84** from HSR Customer Service. Friends or family buying on your behalf must carry your ATS
Photo ID or an image of it — "the City is not responsible for purchases you have not authorized."
Sold at **HSR Customer Service Centre, 36 Hunter Street E** and at **Municipal Service Centres**;
mail order via the form inside the back cover of each book.
Applications by mail to **Accessible Transportation Services, c/o 71 Main St. West, Hamilton ON L8P 4Y5**.

---

### B22. `/people-programs/financial-stability-supports/support-programs/snow-clearing-subsidy` — LOADED-OK · DEPTH + a scope correction
Contact Special Supports **905-546-2590**.
> "Applicants must meet **ALL** of the following criteria: Be a resident of Hamilton · **Own your
> home AND must live in the home during the winter season** · Be **unable to remove your own snow
> and have no other adult living in the home who is physically able to remove snow** · Be 65 years
> of age or older **and/or have a physical disability** · Have a total household income below the
> current Statistics Canada Low-Income Measurement for your family size."
⚠ **"a physical disability"** — the under-65 route is explicitly physical. A developmental or
psychiatric disability alone does not obviously qualify; and the "no other adult physically able"
clause knocks out most two-parent households. Both are answer-changing and neither is in the title.
**Amount: two installments of $225, total $450.** The second requires a completed **City of Hamilton
Snow Removal Expense log** proving the first was spent on snow removal.
**Intake window: November 1 – March 31 each snow season, "or until program capacity is reached."**
(Closed today; reopens 2026-11-01 — refresh trigger.)
Purpose is by-law compliance: it "assists Hamilton seniors and disabled residents… to help them meet
the requirements of the City of Hamilton **Sidewalk Snow Clearing By-law**… to clear the sidewalk and
to provide safe walking access to the front door and **through the snow-plow windrow**. This subsidy
is **not** to be used for whole driveway snow clearing."
Proof of disability if under 65: **CPP Disability benefit statement, CRA Disability Tax Credit, or
ODSP recipient.** Same LIM table as Special Supports and RAP.

---

### B23. `/people-programs/financial-stability-supports/support-programs/home-management-program` — LOADED-OK · ⚠ DEPTH + a likely CORRECTION (mod 2026-03-18)
`homemanagement@hamilton.ca` · **905-546-2424 ext. 4804**.
⚠ **This programme uses a DIFFERENT and much lower income table than every other City programme** —
after-tax, not the LIM used by Special Supports / RAP / Snow Clearing:
1 → $24,600 · 2 → $30,625 · 3 → $37,650 · 4 → $45,712 · 5 → $51,846 · 6 → $58,473 · 7+ → $65,101.
⚠ **And the eligibility contains a capability gate that is easy to miss and excludes much of our
population:**
> "It is a **short-term life skills program that works with people who have the capacity and ability
> to perform the tasks independently**."
So Home Management is **teaching**, not doing — it is not homemaking or personal support. If our row
presents it as `homemaking_support`, that is wrong: the homemaking cell for Hamilton is not filled by
this programme. (Toronto's Homemakers and Nurses Services is a genuinely different thing.)
Content: budgeting and bill planning · routines and schedules to maintain household function ·
accessing information and resources · **navigating systems and connecting to services** · time
management, problem solving, goal setting, stress management.
Route: referrals accepted from community agencies **or individuals**; complete the Home Management
Referral Form (PDF 173.71 KB), download it and email it as an attachment; or call ext. 4804 to have
the application taken over the phone.

---

### B24. `/people-programs/youth-services` — LOADED-OK · an index worth mining
City Youth Strategy covers **ages 14–29**. Named on this page and not in the inventory:
- **Xperience Annex Youth Navigator** — "Supports youth ages 14-29 in the areas of employment,
  housing, education, training, **mental health, addictions**, leadership, and community engagement."
- **The Centre: Youth Recreation**
- **Child & Adolescent Services** (see B10)
- **Hamilton's Child and Youth Network** — a collaborative of community organisations
- **Youth Serving Agencies Network (YSAN)** — an agency index, i.e. a snowball seed
- **Hamilton Public Library Teen Services**
- Advanced Leadership Programs · Public Health Services in Schools (Health Action Teams, **dental and
  vision screening**, immunizations) · LEAP (young parents)
None carries disability eligibility prose on this index page — **NO-ELIGIBILITY-PROSE**, all
NEEDS-VERIFICATION, but YSAN and the Child and Youth Network are high-value snowball seeds.

---

### B25. `/people-programs/housing-shelter/housing-supports/rent-secure` — LOADED-OK · **NEW**
`rentsecure@hamilton.ca`.
> "Rent Secure provides a **time-limited (up to 2 years) portable benefit**… aligned with the
> requirements of the Canada/Ontario Housing Benefit (COHB). The program is designed to progress
> people from the temporary municipal benefit to the more permanent COHB within this time."
> "Rent Secure is **not available to the general public**. Instead, it is reserved for households
> experiencing chronic homelessness. Applications are identified by City funded Case Management
> teams… These programs take clients from **by-name data referrals that prioritize Indigenous
> clients, people living unsheltered, and people that are chronically homeless**."
Benefit is tied to the household, not the unit — portable while the household stays in Hamilton;
paid directly to the landlord; flexible rate modelled on COHB (percentages of AMR + utilities,
adjusted household income); annual review; participants must pursue COHB if referred; must report
income changes >20% and household/school-status changes.
Eligibility: Canadian citizen, permanent resident or refugee claimant · renter household · annual
CRA tax return · not already receiving RGI or another housing benefit unless approved by the Service
Manager · on or eligible for the Access to Housing waitlist · no arrears to any Ontario social
housing provider.
NO-DISABILITY-ELIGIBILITY-PROSE. In scope only through the homelessness/OW/ODSP overlap.

---

### B26. `/people-programs/housing-shelter/housing-supports/eviction-prevention` — LOADED-OK (mod 2024-02-21)
**Not a family-facing benefit** — it is a provider toolkit. Recorded so nobody re-hunts it.
Contact 905-546-2424 ext. 3727, `housingservices@hamilton.ca`. Related links the City itself gives a
tenant: **Hamilton Community Legal Clinic** (we carry it), Landlord and Tenant Board, Housing Help
Centre (we do NOT carry a Hamilton Housing Help Centre — candidate).
One structural number worth carrying: **"In Hamilton, there are 43 social housing providers who are
responsible for 14,600 social housing units, most of which are rent-geared-to-income."**
Disposition: OUT-OF-SCOPE as a row; the 43-provider / 14,600-unit figure is useful context.

---

### B27. EarlyON — `/people-programs/early-years-child-care/early-years-services/early-years-programs-services` and `/…/earlyon-child-and-family-centres` — LOADED-OK
**This settles the assigned axis (c) "EarlyON specialized developmental streams" AND contributes to
axes (a) Indigenous and (b) francophone.** (Page mod **June 10, 2026**.)

#### (i) "Ask A Professional" — the specialized developmental stream, and it is free and walk-in
> "As part of the new initiative to provide additional community supports to families, a
> **Speech-Language Pathologist, Resource Consultant, Mental Health Counsellor, Home Management
> Worker, Subsidy Eligibility Worker, and Newcomer Vaccine Ambassador** are available **monthly at
> select EarlyONs** to answer questions about child development and well-being."
> "Bring your child (**ages 0 to 6**) to an Ask a Professional session and talk to a
> Speech-Language Pathologist, Resource Consultant, Mental Health Counsellor… **for free. No
> pre-registration required.**"
What each professional covers, in the City's own words — this is the eligibility-by-function prose
that makes it in-scope:
- **Speech-Language Pathologist:** "Do you wonder if your child should be using more words or
  talking more clearly at this point in their preschool development? … Do you have questions about
  your child's play skills or social development? Would you like more information about the **Early
  Words Preschool Speech/Language Program**?" → **Early Words is named as Hamilton's Preschool
  Speech and Language programme. Chase it as a separate entity.**
- **Resource Consultant:** "Do you have questions about your child's development? … Are you looking
  for strategies to address behaviour? Do you need tips on preparing your child for school?"
- **Mental Health Counsellor:** "Do you have questions about your child's social, emotional and/or
  behavioural concerns? … Are you looking for a **referral to community services for assessment and
  treatment options**?"
- **Home Management Worker / Subsidy Eligibility Worker / Newcomer Vaccine Ambassador** as described.
⚠ **The published session schedule is stale** — the sessions listed are dated Thursday June 18 /
June 25 against a page modified 2026-06-10. The *programme* is current; the *calendar* is two months
old. Phone the host EarlyON rather than trusting the table. Also note `Queen St. EarlyON … PROGRAM
CANCELLED` appears in the schedule while the locations page says Queen Street is "Now open Monday to
Friday" — the cancellation is of the Ask-a-Professional session, not the centre.

Also on the same page: **Early Years mental health** routes through **Healthy Babies Healthy
Children public health nurses — Health Connections 905-546-3550** for social/emotional development
concerns "from the time your baby is born until they start school", with a printable **Theraplay**
brochure. That is the pre-school developmental-concern front door in Hamilton and it is a public
health line, not a children's-mental-health agency.

#### (ii) ~35 EarlyON sites, each with a written physical-accessibility description
The locations page (35.6 KB) gives every site an address, phone, email and an access note — several
of which are genuine accessibility facts, e.g. `N2N Athens Street EarlyON, 28 Athens St., 289-775-7971
— "Second Floor, Lending Library Hallway, Main Room 1, **not fully accessible**"`; Bernie Morelli
"second floor… staircase on the left or the **elevator** beside the reception desk, Room #213";
Binbrook, St. David, St. Patrick, St. Thomas, Holy Name of Jesus each stated "**Fully accessible**";
Queen Street "accessible ramp to right of stairs"; Niwasa "**fully accessible ramp entrance … around
back of the building, far side of playground**"; Dundas Lions "second floor… accessible with
elevator access".

**Axis (a) — Indigenous:** `Niwasa EarlyON, 24 Smith Ave., Hamilton, 905-549-4884 ext. 0` (Niwasa
Kendaaswin Teg, which also hosts Ask-a-Professional with an SLP and Resource Consultant) and
`Kanétskare EarlyON, 251 Duke Street, 905-574-9344 ext. 1162`.
**Axis (b) — francophone:** the "ON y va" network, run from the **Centre de Santé Communautaire
Hamilton/Niagara**: `ON y va du CSCHN rue Barton Est, 1320 Barton Street East, 905-528-0163 x3228 or
x3297` · `ON y va Gage Park, 1000 Main Street East, 905-528-0163` · `ON y va de Notre-Dame Hamilton
— **TEMPORARILY CLOSED**, Notre Dame Catholic Elementary School, 400 Cumberland Avenue, 905-549-3383`.
**Operators worth carrying as providers:** BGC Hamilton-Halton (Ellis 45 Ellis Ave 905-549-2814
ext. 230; Sanford 735 King St E ext. 303), Niwasa, CSCHN.
**Currency/closure facts:** Churchill Park EarlyON "Temporarily Closed — families can attend the
nearby 1900 Main West site"; Valley Park "Temporarily closed after June 24 for the summer. Families
can visit St. James school at 29 John Murray St. for EarlyON programming starting July 2."
Sign-in is via **KEyON** (`keyon.ca`), where all virtual programming is listed under "City of
Hamilton → Virtual Programming"; all adults attending must have a KEyON account (since 2022-05-02).

---

### B28. `/people-programs/public-health/dental-health/adult-seniors-dental-health` — LOADED-OK · CORRECTION-shaped DEPTH on `prog_hamilton_adult_dental_clinic`
⚠ **There are TWO clinic sites, not one**, and the eligibility is defined by exclusion from Special
Supports:
> "**For low-income adults who do not receive coverage through Special Supports and who do not have
> dental insurance**, the Public Health Services Dental Clinics provide free dental services such as
> dental exams, x-rays, fillings, extractions or removal of teeth, and cleanings. Services are
> available by appointment only."
- **Mountain Dental Clinic — Unit 106 A-891 Upper James Street, Hamilton**
- **Downtown Dental Clinic — 3rd Floor, Jackson Square, 110 King Street West, Hamilton**
Route: complete the Public Health Services Dental Clinic Application Form (PDF 95.87 KB); fax
**905-546-2649**, mail or drop off to Robert Thomson Building, Dental Clinic, 110 King Street West,
3rd Floor, Hamilton ON L8P 3S6. The clinic calls you after approval to book. Info/booking
**905-546-2424 ext. 3789**.
> "Note: The locations are **fragrance / scent free environments**" — a real accessibility fact for
> chemical-sensitivity and asthma.
Interactions the page states: **Canadian Dental Care Plan "available for those with an annual income
under $90,000"**; Ontario Seniors Dental Care Program 65+ (single net income <$25,000 or couple
<$41,500) — out of population but the correct hand-off.

### B29. `/people-programs/public-health/dental-health/emergency-dental-services` — LOADED-OK · **NEW** (mod 2026-04-23)
> "Public Health Services Dental Health Program is continuing to provide Emergency Dental Services
> to low-income residents of the city of Hamilton with no other form of dental insurance or dental
> program coverage. Appointments are offered as **walk-in same day** Emergency Dental Service visits."
Eligibility (all four): City of Hamilton resident · considered low-income · no dental insurance ·
no dental care program coverage.
Process: **arrive at 8:30 am**; "Visit times will be given to people with the most severe dental
emergencies"; "You may not be given a visit time that day if our visit times are filled."
Where and when: **Mountain Dental Clinic — Mondays and Tuesdays ONLY** · **Downtown Dental Clinic —
Wednesdays, Thursdays and Fridays ONLY** · **Seniors Bus at Dominic Agostino Riverdale Community
Centre, 150 Violet Drive — the last Wednesday of each month, but "Bus Out of service July 31. Visit
our Downtown Dental Clinic."** 905-546-2424 ext. 3789.
NO explicit disability eligibility — in scope as a low-income health benefit that our population
uses heavily and that the Special Supports dental route does NOT cover for same-day emergencies.

### B30. `/people-programs/public-health/mental-health-services/mental-health-street-outreach-program` — LOADED-OK · **NEW** (mod 2022-07-25)
A City of Hamilton Public Health programme with **two teams**, accessed through one coordinator:
> "Contact **IntAC (Intensive Case Management Access Coordination)** Monday to Friday from 9am to 5pm
> for a referral… Call **905-528-0683 (direct private line)** · hpfs.on.ca"
- **Street outreach** — "For people **age 16 and older** who are homeless, staying in shelters or
  living on the street. Help to connect to income sources, health care, housing and support
  services." Mon–Fri 08:30–21:00.
- **Intensive case management** — "**Public health nurses** work with people **age 16 and older with
  a serious mental health concern** and currently living in a home with a fixed address. Help to
  increase independence and participation in their community, as well as address health concerns.
  The team visits people in their home and in the community." Mon–Fri 08:30–16:30.
> "**We do not provide emergency or crisis services.**"
Disability hook: "a **serious mental health concern**" — which is exactly the functional-severity
test our own `dx_severe_mental_illness` uses. In scope. The referral route being a third-party
access line (**IntAC**, hosted at Hamilton Program for Schizophrenia / hpfs.on.ca) is the operational
fact — you cannot self-refer to the City programme directly.
Related bodies the City itself names: **Crisis Outreach and Support Team (COAST)**, **Barrett Centre
for Crisis Support**, ConnexOntario. None carried — chase all three.

---

### B31. `/home-neighbourhood/getting-around/parking/mto-accessible-parking-permit-exemptions-hamilton` — LOADED-OK · **NEW · SHIPPABLE · real money**
Distinct from the carried `prog_hamilton_accessible_parking_permit` (the reserved on-street space).
This is what an MTO permit is worth in Hamilton, in the City's words:
> "**Municipal Car Parks:** Vehicles displaying a valid MTO Accessible Parking Permit are **exempt
> from payment** in City of Hamilton operated municipal car parks **for up to the posted time limit
> or a maximum of 8 hours, whichever is less. This exemption does not apply to Municipal Car Park 37
> (Summers Lane Parking Garage), located at 80 Main Street West.**"
> "**On-Street Paid Parking:** … exempt from payment at on street parking meters and payment machines
> **up to a maximum of three hours**."
> "**On-Street Time Limit Permit (1, 2 or 3 Hour):** … exempt from the posted time limit **up to a
> maximum of 12-hours**."
> "**No Parking & No Stopping:** Regardless of Accessible Permit status, all vehicles are subject to
> posted and unposted parking prohibitions… including at on-street parking meters where a rush hour
> restriction is in effect."
Also: "Obstructing access aisles adjacent to accessible parking spaces is prohibited, **even for
vehicles with a valid MTO Accessible Parking Permit**." Starting fine for misuse or aisle
obstruction: **$350**. Report misuse: Parking Enforcement **905-540-6000**.

### B32. `/city-council/plans-strategies/strategies/youth-strategy/xperience-annex-youth-support-hamilton` — LOADED-OK · NEW, needs verification (mod 2024-09-25)
> "Are you between the ages of **16 and 29**? … our **Youth Navigator** is available to connect with
> you… a safe, confidential space where you can seek guidance on a wide range of issues, including:
> Goal setting · Problem-solving · Time management · **Stress management** · Self-esteem building."
Contact: **Erin Goetz, Youth Navigator, 905-973-5636**, `xperienceannex@hamilton.ca`. Location:
Hamilton Central Library, 55 York Blvd, 4th Floor (at Circuit 4.0), Hamilton ON L8R 3K1.
In-person Tuesdays and Thursdays 09:00–17:00; virtual Monday, Wednesday, Friday 09:00–17:00.
⚠ **NO-ELIGIBILITY-PROSE for disability.** The `/people-programs/youth-services` index says the same
navigator covers "mental health, addictions" — the Xperience Annex page itself does not. Also note
the **age band contradicts across the City's own pages: 14–29 on the Youth Services index, 16–29
here.** Disposition NEEDS-VERIFICATION; a phone call settles both.

### B33. `/things-do/recreation/programs/camp-kidaca` — LOADED-OK · DEPTH on `prog_hamilton_camp_kidaca_support`
Year-round: PA Day, Winter Break, March Break and Summer camps; **all locations Ontario Camps
Association and HIGH FIVE® accredited**. Streams named: Camp Kidaca · **Camp Kidaca Preschool** ·
**Camp Kidaca Lite** (some dates HWCDSB-only). Locations: Ancaster Rotary Centre · Bennetto ·
Bernie Morelli · Huntington Park · Westmount · Sir Wilfrid Laurier · Valley Park · Winona.
**Dated and imminent:** "Registration for 2026/2027 PA Days, Winter & March Break camps starts on
**Wednesday, September 16 & Thursday September 17, 2026 at 8 am**. Programs will be available for
review on **Tuesday, August 18, 2026**" (yesterday). Cross-reference: the 1:1 support waitlist for
Camp Kidaca opens in JANUARY for the following summer (B7) — a family that waits for camp
registration has already missed the support waitlist. **That sequencing is the single most useful
thing to tell a Hamilton parent about Camp Kidaca.**

### B34. `/things-do/recreation/customer-service/admissions-memberships` — LOADED-OK · DEPTH (fee base for RAP)
Fee schedule **effective July 1, 2026**, needed to price what RAP's 90% / 75% discounts are worth.
Drop-in Swim & Gym: Youth 3–17 single $4.28 / 10-visit clip $31.19 / monthly $17.11 / 3-month $46.19
/ yearly $59.37 · Adult 18+ $6.40 / $47.97 / $25.56 / $69.01 / **$140.72** · Older Adult 55+ same as
youth · Family (2 adults max + dependent children under 18) $13.09 single / $218.49 yearly ·
**infants under 36 months free**.
WaterFit (instructor-led) 12+: single $7.11 · 3-month $79.42 · clip $53.26 · monthly $29.41 ·
yearly **$269.65** (55+ $110.28).
Skating: Youth $4.28 / yearly $54.04 · Adult $6.40 / $79.44 · Family $13.09 / $121.37. Shinny/Stick
& Puck: youth 3–7 $6.62, adult $9.89, 55+ $6.62. **Non-residents pay an extra $15.96 + tax on clip
cards and passes.** Senior Centre membership (Ancaster Achievement Centre, Flamborough, Sackville
Hill) resident $44.53/yr, non-resident $63.22.

---

### B35. `/people-programs/housing-shelter/housing-supports/housing-emergency-fund` — LOADED-OK · ⚠ **CORRECTION + settles `housing_stability_fund` + finds two uncarried bodies**

**(a) The correction.** Quoted:
> "**The Housing Emergency Fund has replaced the Housing Stability Benefit and Rent Ready programs.**"
If any row still names the Housing Stability Benefit or Rent Ready as live in Hamilton, it is wrong.

**(b) THE ROUTING FACT — three different doors by who you are, and the ODSP door is not the City.**
The page publishes three separate intake channels for the same fund:
| you are | you go to |
|---|---|
| **Ontario Works recipients** | Housing Services Division, 350 King St East, Suite 110, Hamilton ON L8N 3Y3 · **905-546-4800** · `housing@hamilton.ca` |
| **Low-income and ODSP recipients** | **Hamilton Housing Help Centre**, 119 Main St. East, Hamilton · **905-526-8100** · housinghelpcentre.ca |
| **Indigenous community members** | **Hamilton Regional Indian Centre**, 34 Ottawa St. N., Hamilton · **905-548-9593** · hric.ca |

⚠ **Neither the Hamilton Housing Help Centre nor the Hamilton Regional Indian Centre is in our
inventory** — and the ODSP door is the one our whole population uses. Telling a Hamilton ODSP family
to phone the City about the Housing Emergency Fund sends them to the wrong organisation. **This is
the highest-value single correction of the browser pass**, and it independently confirms the assigned
Indigenous axis (a) as a formal municipal delivery channel rather than a parallel community service.

**(c) Mechanics.**
> "The Housing Emergency Fund (HEF) helps Ontario Support Disability (ODSP) recipients, Ontario Works
> (OW) recipients and people with low income maintain their existing housing or establish a new
> permanent residence."
> "ODSP and OW recipients can receive help with **last month's rent, rent arrears, utility arrears**.
> People with low income can receive help with **utility and rent arrears**." (i.e. no last-month's
> rent for the non-social-assistance stream — a real asymmetry.)
Maximum per household in a **24-month period**: Single **$3,000** · Couple **$4,000** · Family of 3
**$5,000** · Family of 4 **$6,000** · Family of 5+ **$7,000**.
Other criteria: "Accommodation costs do not exceed **95% of your household income**" · establishing a
first residence or remaining in current housing, **within the geographic boundaries of the City of
Hamilton** · circumstances must match a situation on the application (being evicted, utility
disconnection notice, moving to first-time or more affordable housing).
> "**The Housing Emergency Fund cannot reimburse funds to participants, friends, family or landlords.
> The funds can only be issued direct to the third party where they are owing.**"
Non-social-assistance income threshold is stated against the **2022/2023 Statistics Canada LIM** —
note the page's own heading says "2022" in one line and "2023" in the next. Flag as a small internal
inconsistency for the build; do not publish a year we cannot pin.

---

### B36. `/people-programs/housing-shelter/housing-services/social-housing` — LOADED-OK · DEPTH on `prog_hamilton_access_to_housing`
**Access to Housing (ATH)** · **905-546-2424 ext. 3708** · `accesstohousing@hamilton.ca` ·
First Place, 350 King St East, Suite 110, Hamilton ON L8N 3Y3 · fax **905-546-2809**. Apply by mail,
fax or in person.
> "Subsidized housing is rent-geared-to-income or RGI housing which is based on **30% of a household's
> gross monthly income** or if the household is receiving assistance from Ontario Works or the
> Ontario Disability Support Program, a **social assistance rent scale** is applied."
> "ATH is **not a landlord** and does not offer housing to applicants. They can not predict or guess
> when you will be housed. They do not provide emergency shelters or housing."
⚠ **The eligibility line that matters to our population, quoted:**
> "To qualify for social housing in Hamilton, applicants must: **Be 16 years of age or older and be
> able to live independently**…"
"Able to live independently" is an unquantified capability gate on the RGI registry itself. Combined
with B16 (no disability priority category, and terminal-illness priority explicitly excluding chronic
conditions), the honest Hamilton answer on subsidised housing for a disabled adult is materially less
favourable than a generic Ontario answer.
Other criteria: every household member a Canadian Citizen, Landed Immigrant or Refugee Claimant · no
deportation/departure/exclusion order · **no arrears for rent or damage to ANY social housing provider
in Ontario** · if you own residential property you must **agree to sell within 180 days** after RGI
starts.
**Provincial change carried on the page:** "Effective **July 1, 2023**, a household's total net income
**and or assets** must not be higher than the local limits… No Action is Needed Now… Our office will
assess your income and assets during the annual review."

---

### B37. `/people-programs/housing-shelter/housing-supports/residential-care-facilities-subsidy-program` — LOADED-OK · **the richest single artefact of the browser pass**
Contact `rcfsubsidy@hamilton.ca`. Facility complaints (cleanliness, food, fire safety, health and
safety, infestation, maintenance): **905-546-2026**, Mon–Fri 08:30–16:30, `rcflicensing@hamilton.ca`.

**(a) What an RCF is, in the City's words** — and it is squarely our population:
> "RCF's are buildings where people live and received 24-hour care services. RCF's can include
> **psychiatric care homes, homes for residents with developmental disabilities**, and/or geriatric
> care homes (also known as retirement homes)."
> "There are **over 70 Residential Care Facilities in the City of Hamilton and over 40** Residential
> Care Facilities are part of the subsidy program."

**(b) Eligibility — quoted, and the phrasing is unusually good:**
> "Eligibility for admission to a Residential Care Facility (RCF) is based on **functional
> assessments, not specific diagnoses**. This approach keeps the focus on meeting housing needs first."
> "To reside in an RCF, an individual must meet the following criteria: **Be 18 years or older · Be
> able to maintain personal mobility at the time of admission · Require help with activities such as
> meals, medication, or personal care (as assessed by a healthcare professional)**"
⚠ **"Be able to maintain personal mobility at the time of admission" is an exclusion** that will
surprise families of non-ambulatory adults, and it is not in the programme's title.
> "The program **does not cover specialized health or therapy services**. These are provided
> separately through provincial programs such as: Health care · Mental health services ·
> **Developmental services**"

**(c) The route, in order** (this is the part no directory carries):
1. Connect with an RCF that is part of the Subsidy Program and ask about vacancies.
2. Tour the home and discuss suitability with the Operator.
3. Have a **Schedule 20 assessment** completed by a healthcare professional and return it to the
   Operator. (Forms published: Schedule 20 Assessment Form · Release of Information Form · Transfer
   Sheet · Report of Assault, Injury or Death.)
4. Once approved and admitted, **the Operator** makes the referral to the RCF Subsidy Program.
5. City case workers schedule an intake appointment to review income and assets.
**So the family finds and secures the bed first and the subsidy is applied afterwards, by the
operator, not by the family.** Getting that order wrong wastes the whole process.

**(d) ⚠ The City publishes a full directory of the 44 subsidised facilities — with an ACCESSIBILITY
rating per home.** Columns: Ward · facility · address · operator name and phone/email · Accessibility
· Demographic. Compressed (ward | facility | accessibility | demographic):

1 | Pat's Lodging Home | Not Accessible | F/M · 1 | Queen's Lodge | Not accessible | Male ·
1 | West Valley Suites (single rooms) | Not Accessible | F/M · 2 | Bold Street Residence | Not Accessible | F/M ·
2 | Evergreen Manor (one floor) | Limited | F/M · 2 | Faith Hope Manor | Not Accessible | F/M ·
2 | Gradatim Retirement Home | Limited | F/M · 2 | Kelly's Residence - Robinson | Not Accessible | Male ·
2 | Kelly's Residence - West | Not Accessible | F/M · 2 | Maxwell's Retirement Home | Limited | F/M ·
2 | Residence on Catherine | Limited | F/M (55+) · 2 | Sampaguita Lodging Home | Not Accessible | F/M ·
2 | St. Andrew's Lodge | Not Accessible | F/M · 2 | Sunrise Lodge | Not Accessible | F/M ·
2 | Verolen's Rest Home | Not Accessible | F/M · 2 | Wellington Lodge | Not Accessible | F/M ·
2 | **YWCA - West Place** | Limited | Female · 3 | Adelaide's Residence | Limited | F/M ·
3 | East Avenue Place | Limited | F/M · 3 | Gage Park Lodge | Not Accessible | F/M ·
3 | **Indwell Community Homes** | Limited (elevator) | F/M · 3 | J&M Rest Home | Not Accessible | Male ·
3 | Jerelday Lodge | Not Accessible | F/M · 3 | Kelly's Residence - Main | Limited | F/M ·
3 | Kelly's Residence - Proctor / Rutherford / Sherman / Stinson / Victoria | all Not Accessible | F/M ·
3 | Mabuhay Lodge | Not Accessible | F/M · 3 | Main East Rest Home | Not Accessible | F/M ·
3 | Maple Crest Manor | Not Accessible | F/M · 3 | **Residence on Aikman | Fully (elevator) | F/M (55+)** ·
3 | Residence on Victoria I | Limited | F/M · 3 | Residence on Victoria II | Limited | F/M ·
3 | St. Clair Lodge | Not Accessible | Female · 3 | St. Patrick's Lodge | Not Accessible | Male ·
4 | Residence on Main | Limited | F/M (55+) · 5 | Sunnyside Lodge | Not Accessible | F/M ·
8 | CLS Retirement Home | Not Accessible | F/M · 13 | Elm Villa Retirement Home | Limited | F/M ·
13 | Governor's Manor | Not Accessible | Male · 14 | Olga Stella Manor | Not Accessible | Male ·
15 | St. Thomas Mill Retirement Residence | Limited (elevator) | F/M (55+)

⚠ **Read the accessibility column as a whole and it is a finding in its own right: of 44 subsidised
Residential Care Facilities, exactly ONE is rated "Fully" accessible (Residence on Aikman, and it is
55+), about a dozen are "Limited", and the rest are "Not Accessible."** Hamilton's subsidised
supportive-housing stock is effectively closed to wheelchair users under 55. That is a
verified-by-the-City fact, published by the City, and no directory states it.
Note also the concentration: **Kelly's Residence operates 8 of the 44**; four ward-1/2 operators run
several homes each. And **Indwell Community Homes** — a significant supportive-housing provider —
appears here and is **not in our inventory**.

**(e) FAQ headings still unread** (accordions, all present in the HTML): Resident Rights and
Responsibilities · How long can I live in an RCF · What can I expect when living in an RCF · What if
I am being evicted / have received a notice to vacate · What rules guide all RCFs · Public Health
Inspections · Is a municipal business licence required. Left for the build session; the page is the
source and it is browser-readable.

---

### B38. `/people-programs/inclusion-diversity-equity-accessibility/indigenous-relations/indigenous-hub` — LOADED-OK · **negative result, recorded**
Despite the name, the "Indigenous Hub" is a **reading list** — books, films, HPL collections,
#IndigenousReads. No services, no agencies, no contacts. The Urban Indigenous Strategy contact is
`indigenousrelations@hamilton.ca`. **The City's Indigenous-services route is NOT on this page** — it
is on the Housing Emergency Fund page (B35), where Hamilton Regional Indian Centre is a named
delivery channel, and in the EarlyON list (B27), where Niwasa and Kanétskare are host sites. Another
instance of the standing lesson: **the page named for a population is not where that population's
services are.**

---

### B39. `/things-do/recreation/programs/centre-youth-recreation` — LOADED-OK · accessibility ratings per youth space
"The Centre" is the City's youth recreation brand, **ages 12–17** for drop-in and registered
programs. `youth@hamilton.ca`, all sites 905-546-3747. The City holds a **Platinum "Youth Friendly
Community" designation through Playworks / Parks and Recreation Ontario**.
Dedicated youth spaces, with the City's own accessibility rating — a rating scheme it does not use
anywhere else in recreation:
- **Ancaster Rotary Centre**, 385 Jerseyville Rd West — "Accessibility: **Medium** (limited to no barriers)"
- **Bernie Morelli Recreation Centre**, 876 Cannon St. East — "Accessibility: **High** (limited to no barriers and **adapted equipment**)"
- **Huntington Park Recreation Centre**, 87 Brentwood Dr — "Accessibility: **High** (limited to no barrier and adapted equipment)"
- **Winona Community Centre**, 255 Winona Rd
Current: "Youth Rec Week is now all Summer long… free events for young people 12-17… NEW – Summer
Day Trips… supervised and include transportation. Registration Required. Fees Apply. Limited Spaces."

### B40. `/build-invest-grow/operating-business/child-care-licensees/child-care-fee-assistance` — LOADED-OK
Operator-facing. Fee-subsidy contact **905-546-4870**, `childcaresubsidy@hamilton.ca`; families apply
via the Online Child Care Fee Subsidy Application and a "My Child Care" account. Hours of approved
care "based on the parent's situation"; approval form issued to the operator; parental contribution
can change mid-case; reconciled monthly through **OCCMS** Record of Attendance.
⚠ **The special-needs resourcing / resource-consultation route is NOT published on any of the City's
three child-care pages** (Financial Support for Child Care, Child Care Fee Assistance, CWELCC). In
Toronto the equivalent is a named programme ("Every Child Belongs") with five contracted agencies.
**Hamilton's equivalent is not findable on hamilton.ca** — the only trace is the **Resource
Consultant** who appears at EarlyON "Ask a Professional" sessions (B27). This is a real gap in the
City's own publishing and a named question for the finders/critic, NOT yet an absence.

### B41. `/people-programs/community-funding-grant-programs/city-enrichment-fund/cef-community-services` — LOADED-OK
**2026 CEF intake is CLOSED.** Grants Coordinator **289-260-8119**, `cef@hamilton.ca`. The programme
funds under streams including "No one is hungry or without shelter" and an IDEA (Inclusion,
Diversity, Equity and Accessibility) framework, plus a **NEW Community Services Organizational
Capacity Building Stream**. Interactive web maps publish **2024 requests and total funding by ward,
program area and funding stream** — i.e. the grantee list is reachable, which makes it a programme
index for local agencies. Not swept here (funder sweep is out of scope per the standing facts); the
maps are recorded as a lead for the snowball finder.

### B42. Site search is blocked
`GET /search?q=…` returns **403** even from an in-page same-origin fetch. So the mega-menu harvest
(§A) is not merely convenient, it is the only complete enumeration route available on this host.

---

## C. Orchestrator browser pass — tally
**Tool calls: ~50.** Pages read: 34 distinct hamilton.ca URLs, all LOADED-OK, several with
accordion-hidden content recovered that a fetch-only agent cannot see.
**Verified absences established by browser method:** (1) the City has no services-for-people-with-
disabilities index — its accessibility tree is AODA compliance only; (2) Access to Housing has no
disability/medical priority category; (3) no special-needs-resourcing programme is published on any
City child-care page (flagged, not yet asserted).
**Not swept by the browser pass:** Hamilton Police (vulnerable person registry), Hamilton Public
Library accessibility services, the RCF FAQ accordions, the CEF grantee maps, LEAP,
`/people-programs/public-health/visual-health`, and the ~1,450 IA paths outside the keyword filter.
