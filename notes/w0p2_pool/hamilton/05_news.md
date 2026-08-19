# Hamilton — FINDER 05 (local news + council/staff reports) — findings

STATUS: IN PROGRESS (2026-08-19). Re-saved as I go.

Ordering: the ENDED / CHANGED items first (this modality's reason to exist), then new
candidates, then softer leads.

---

## ⚠ ENDED / CHANGED — programmes that are not what a live-looking page implies

### CORRECTION — HSR Fare Assist: the discount is 50%, not 30%, and it is no longer a pilot
- **What we appear to carry:** `prog_hsr_fare_assist`. Any figure sourced before
  2025-12-11 will say **30%**, and any note on its status will say **pilot**.
- **What the source says:** two independent, dated sources agree.
  1. **Staff memo PW25020**, Accessibility Committee for Persons with Disabilities,
     **2025-04-08**: "The Fare Assist Program is a **Council-approved 36-month pilot program
     for the period of January 1, 2024 to June 30, 2026**. The program offers a **30% Fare
     Assist discount on single-ride PRESTO fares** for individuals and their family."
  2. **City media release, published 2025-12-11**, "Hamilton makes Fare Assist program
     permanent": "the City of Hamilton is making the HSR's Fare Assist program **permanent
     effective January 1, 2026**, providing a **50% discount** on transit fares for residents
     at or below the Low-Income Measure (LIM)." Confirmed on the live programme page today.
- **How confident I am that it applies to US: HIGH.** The pilot's stated end date
  (2026-06-30) is in the past as of today, so a stored "pilot to June 2026" is now
  actively misleading in the other direction too. Phrasing that is true in both windows:
  *the pilot ran to 2026-06-30 and was made permanent effective 2026-01-01, with the
  discount raised from 30% to 50%.*
- **Operational facts worth carrying** (all quoted from the live page):
  - "**The discount applies to both conventional and accessible transit. This means it also
    applies to trips taken on DARTS vehicles.**" ← load-bearing for our population; it links
    `prog_hsr_fare_assist` to `prog_hamilton_ats_darts`.
  - "The discount does **not** apply to monthly or annual passes."
  - "**Eligibility is based on Total Household Income, regardless of income source.**"
    PW25020 exists specifically to correct a public misstatement that CPP/WSIB/CNIB
    recipients were excluded — they are not.
  - One year per approval; "Applicants can re-apply each year."
  - Fare capping: "riders will not be charged an additional fare after **11 paid PRESTO trips
    in the same week** (Monday 12:01 AM to Sunday 11:59 PM)."
  - Household coverage: "spouse and children ages 13-17. Children 12-and-under ride free."
  - Uptake, from the release: "More than **14,000 residents** have been approved"; "almost
    1 million transit trips"; 89% satisfaction; "approximately **88,000 Hamiltonians**"
    estimated eligible.
  - Funding: "the Provincial Gas Tax Reserve in 2026."
- **URLs:** `https://www.hamilton.ca/home-neighbourhood/hsr/fares/hsr-fare-assist` LOADED-OK ·
  `https://www.hamilton.ca/city-council/news-notices/news-releases/hamilton-makes-fare-assist-program-permanent`
  LOADED-OK (date modified 2025-12-11) · PW25020 PDF
  `https://pub-hamilton.escribemeetings.com/filestream.ashx?DocumentId=443647` LOADED-OK.
- **Contact:** 905-528-4200 · HSR Customer Service (from the Fare Assist page).
- **Modality + provenance:** hamilton.ca sitemap enumeration surfaced the news-release URL
  slug `hamilton-makes-fare-assist-program-permanent`; the memo came from the eScribe
  attachment index.

### ENDED — Temporary Transit Fare Special Program (personal mobility device / CNIB cardholders)
- **What it was:** an HSR fare programme **specifically for disabled riders** — "persons who
  use a **personal mobility device (PMD)**, such as a wheelchair, scooter, walker, and **CNIB
  cardholders**."
- **Status:** **suspended effective 2026-01-01**, absorbed into Fare Assist. Verbatim from the
  live Fare Assist page: "The Fare Assist program will be permanent effective January 1, 2026,
  and **two other programs will be suspended**: the Affordable Transit Pass for Ontario Works
  recipients and the **Temporary Transit Fare Special Program for persons who use a personal
  mobility device (PMD), such as a wheelchair, scooter, walker, and CNIB cardholders**."
  The media release words it as "replaces".
- **Why it matters:** this was a **disability-status** door (no income test on its face); the
  replacement is an **income-tested** door. A disabled Hamilton rider above the LIM who used
  to ride discounted has, as of 2026-01-01, **no** fare programme. That is a real loss a
  family will hit, and it is the kind of thing that never reaches a benefits list.
- **Confidence:** HIGH — stated by the City on the programme's own current page and in the
  media release.
- **New?** Not in the inventory. Correct disposition is an **ABSENCE-with-history**, not a row.

### ENDED — Affordable Transit Pass (Ontario Works recipients)
- Same source and same date: suspended **2026-01-01**, replaced by Fare Assist. Income-tested
  either way, so the loss is smaller than the PMD programme's, but a stored reference to an
  "Affordable Transit Pass" for OW recipients is now wrong. **Confidence: HIGH.**

### ENDED — Hamilton Public Health **Dental Health Bus** (adult emergency dental), and the live alert page that still implies otherwise
- **What it was:** a 100% municipally-levy-funded mobile clinic providing "emergency dental
  services for residents of Hamilton who have no other form of dental insurance and cannot
  afford dental care in the community." It parked at five named community sites weekly:
  Norman Pinky Lewis (192 Wentworth St N) · Neighbour to Neighbour Centre (28 Athens St) ·
  Kiwanis Boys and Girls Club (45 Ellis Ave) · Dominic Agostino Riverdale Community Centre
  (150 Violet Ave) · Central Memorial (93 West Ave S). 2024 budget **$428,126**, 2.8 FTE.
- **What ended it:** "In August 2023, earlier than anticipated, Fleet Services determined that
  the Dental Health Bus was **no longer fit to drive due to structural deficiencies**."
  Report **BOH24020**, Public Health Committee **2024-07-10**, recommended "(a) That staff be
  directed to work with Public Works, Fleet Services to **dispose of the levy funded Dental
  Health Bus** and to transfer any net revenue from sale to the Hamilton Public Health,
  Dental Health Bus Program". Replacement: **one new dental operatory** at the downtown clinic
  (capital up to **$188,600**), plus two unused operatory days at the "newly renovated Upper
  James clinic", plus the **Seniors** Dental Health Bus one day per month at Dominic Agostino
  Riverdale.
- **⚠ THE LIVE-LOOKING PAGE:** `https://www.hamilton.ca/alert/dental-health-bus-closed-due-ongoing-mechanical-issues`
  is **still published on hamilton.ca today** (LOADED-OK), dated **2023-04-14**, and reads:
  "The Dental Health Bus is **closed due to ongoing mechanical issues** … Please call the
  Dental Clinic at 905-546-2489". It says *closed*, implying *temporarily*. The vehicle was
  approved for **disposal** fifteen months later. Anyone reading only that alert would wait
  for a bus that no longer exists.
- **Confidence:** HIGH on the disposal decision (a Council-directed recommendation in a
  numbered staff report). MEDIUM that no successor mobile service exists — I could not find a
  later report reversing it, and my method for that absence is named in the hunt record.
- **How it bears on `prog_hamilton_adult_dental_clinic`:** the Adult Dental programme itself
  **survives** — but the report is explicit that it was under review: "the program will report
  back through the **2025 and possibly 2026 budget process to determine the future of the levy
  dental programs**." No such report appears in Public Health Committee / Board of Health
  2025–2026. Treat the Adult Dental row as live, and treat the Dominic Agostino monthly bus
  (which correction C6 attaches to the adult row) as the **Seniors** Oral Health Bus — a
  different vehicle, seniors-scoped.
- **Also load-bearing:** BOH24020 names the eligibility basis as the "**2022 Low Income
  Measure** (adjusted after tax dollars and household size)" — which corroborates the year
  ambiguity flagged in correction C3/C6 rather than resolving it.
- **URLs:** report PDF `https://pub-hamilton.escribemeetings.com/filestream.ashx?DocumentId=413570`
  LOADED-OK (10pp) · Appendix A "City of Hamilton Dental Support Programs" DocumentId=413571
  LOADED-OK (3pp) · alert page LOADED-OK.

### COLLAPSING — Accessible Taxi Financial Incentive Program (City of Hamilton)
- **What it is:** a City financial-incentive programme that underwrote wheelchair-accessible
  taxicabs. It is the supply side of the on-demand accessible-ride market that
  `prog_hamilton_taxi_scrip` coupons are spent in.
- **What the source says** — ACPD motion 9.4 and its Appendix "A" letter to the Mayor and
  Council, **Accessibility Committee for Persons with Disabilities, 2025-12-09**:
  - "On Demand Accessible Taxis are in a **desperate crisis** and **the program is likely to
    fail completely within the next year**."
  - "At the height of the program before the Pandemic, availability of accessible taxis had
    reached its peak of approximately **45 on the road** with over a hundred drivers."
  - "When ACPD's Transportation Working Group last spoke with the Taxi Brokers in **September
    2025**, we were informed they each had 7 operable accessible taxis making the total **14**.
    Since that time, it has been reported they have lost an additional 2 taxis potentially
    leaving the total at **12**."
  - "**By 2027, all accessible taxis currently on the road will have aged out of service.**"
  - "Having the licenses held by the **operators** and not the Taxi Brokers means there is
    **no way to mandate their operation**."
  - Ride-share: "Personal Transportation Providers (PTP) are allowed to **not** provide
    accessible transit with an **in-lieu fee of .06 cents per fare**" — described as
    "woefully inadequate".
  - Cost to operate one: "upwards of **$100,000 per vehicle**."
  - Pending City action: Licensing and Bylaw staff "assured us that they are taking all
    possible options into consideration for a **report back with the full City Licensing Code,
    Schedule 25 review in Q2 2026**."
- **⚠ Phrased true in both windows:** as at 2025-12-09 the committee reported ~12 operable
  accessible taxis and a promised Schedule 25 review in Q2 2026; **I found no Schedule 25
  report in any 2026 agenda I pulled** (method in the hunt record), so as of today the review
  is either outstanding or was handled somewhere I did not reach.
- **Confidence in the facts: HIGH** (a formally-moved committee communication with counts and
  dates). **Confidence that the programme is already dead: LOW — do not say it has ended.**
  The defensible statement is that its supply has fallen from ~45 vehicles to ~12 and the
  City's own advisory committee has told Council it is close to failing.
- **How it bears on us:** this is a **caveat on `prog_hamilton_taxi_scrip`**, not a new row —
  scrip is only as useful as the accessible vehicles it can be spent on, and there are ~12.
- **URLs:** motion DocumentId=478153 LOADED-OK · letter/Appendix A DocumentId=478154 LOADED-OK.

### RENAMED — Advisory Committee for Persons with Disabilities → **Accessibility** Committee for Persons with Disabilities (ACPD)
- The acronym ACPD is unchanged, which is exactly why this is easy to miss.
- **Evidence:** an agenda item titled "**Changing the Name of the Advisory Committee for
  Persons with Disabilities (ACPD) to Accessibility Committee for Persons with Disabilities
  (ACPD)**"; and the eScribe API's own meeting counts, which are a clean before/after:
  *Advisory* Committee — **1** meeting in 2024 (**2024-01-09**), 0 in 2025, 0 in 2026;
  *Accessibility* Committee — 11 in 2024 (first **2024-02-13**), 12 in 2025, 8 in 2026.
- **Confidence: HIGH.** Both names still appear in the City's meeting-portal dropdown, so a
  future finder will keep tripping over the pair. **Current body = Accessibility Committee
  for Persons with Disabilities.**

### RENAMED — Public Health Committee → **Board of Health (Hamilton)**
- Same method: *Public Health Committee* — 12 meetings in 2024, 0 in 2025, 0 in 2026;
  *Board of Health (Hamilton)* — 0 in 2024, 6 in 2025, 7 in 2026. The bare name "Board of
  Health" is a third dropdown entry with **0 meetings in all three years**.
- Corroborating agenda items: "Invitation to Dr. Richardson to Discuss **Board of Health
  Changes** and the Needs of Persons with Disabilities in Hamilton"; "Board of Health
  Governance and the Needs of Persons with Disabilities in Hamilton".
- **Confidence: HIGH** for the change-over; **MEDIUM** on its legal character (a renaming vs a
  governance restructure) — I did not read the governance report itself.
- **Why it matters to us:** it is the routing fact for anyone chasing a Hamilton public-health
  decision — BOH-numbered reports before 2025 sit under *Public Health Committee*.

---

*(more to follow — file re-saved as findings land)*
