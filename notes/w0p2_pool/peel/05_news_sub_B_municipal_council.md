# FINDER 05 / SUB-AGENT B — Peel lower-tier municipal council & staff reports

Scope: **City of Mississauga, City of Brampton, Town of Caledon** only. (Region of Peel council/budgets/TransHelp worked separately by the parent finder — excluded here.)
Date of sweep: 2026-08-19.

Method headline: the eScribe JSON enumeration API was used to enumerate **344 meetings** across 3 tenants × 18 committee-types × 3 years (2024/2025/2026), all 344 HTML agendas/minutes were pulled (200 OK on every one), and a **9,182-row attachment index** (DocumentId → attachment title) was built from them and keyword-filtered. Named staff-report PDFs were then pulled by DocumentId. Full record in §(c).

---

## (a) FINDINGS

### A1. Caledon Outdoor Maintenance Assistance Program (OMAP) — MAJOR CORRECTION to the carried row
*(This is on the already-found list as "Caledon Outdoor Maintenance Assistance Program ($500)". Everything below is NEW dated detail, and the capacity/closure mechanics are the material change. See also §(b) B1.)*

- **What it is:** An annual cash grant to eligible residents to buy outdoor-maintenance services — "services such as snow removal, lawn care, leaf raking, and basic garden upkeep." Launched 2025 as the successor to the **Snow Removal Financial Assistance Program** (introduced Fall 2022).
- **Who runs it + tier:** Town of Caledon (lower-tier), Community Services — Age-Friendly Coordinator (Katie Sawyers). Intake/first point of contact is **Service Caledon**.
- **Catchment (source's words):** Town of Caledon residents. "Property cannot be a condominium or apartment where maintenance is managed by others." Report notes uptake concentration: "Most applicants are from Bolton, based on postal code data, followed by rural community hamlets such as Caledon East and Caledon Village."
- **Disability hook (QUOTED eligibility prose, live page):** applicants must
  - "Be 65 years of age or older by the date of the application _and_ receiving the Guaranteed Income Supplement (GIS)"
  - "**OR be under 65 years of age and receiving support from the Ontario Disability Support Program (ODSP)**"
  - "OR be 75 years or older by the date of application (with proof of age and residency)."
  - plus: "No able-bodied individuals under the age of 65 capable of maintaining the property should reside" [on the property].
  Staff Report 2026-0098 states the same rule as: "Persons with disabilities receiving Ontario Disability Support Program (ODSP)."
- **Ages:** The ODSP stream is expressly **under 65** — squarely in the 0–65 population (ODSP itself is 18–64). The other two streams are 65+/75+ and out of population.
- **Cost/value:** "Qualified residents will receive a maximum grant of **$500 per calendar year**." (Was $350/applicant 2022 → Oct 2023 Council raised it to $500.)
- **Rationing rule — the operationally important bit:** "Funding is available on a **first-come, first-served basis until the annual funding allocation has been fully committed**." The programme genuinely runs out and closes: it hit its cap within ~2 months in 2025 and within ~6 weeks in 2026 (see §(b) B1 for the dated ledger).
- **How to apply:** Single combined application form shared with the Tax Assistance programme (they were merged in Fall 2024 to cut duplication). Online form: `https://forms.caledon.ca/do.aspx?interviewID=E000019_TownofCaledonFinancialAssistanceProgramsApplicationForm&lang=en&AppName=E000019_TownofCaledonFinancialAssistanceProgramsApplicationForm` — **LOADED-OK** (link published on the Town page). A printable PDF form exists as Schedule A to Memorandum 2025-0039.
- **URLs:**
  - `https://www.caledon.ca/adult55` → 302 → `https://www.caledon.ca/en/town-services/age-friendly-caledon.aspx` — **LOADED-OK** (this is the live programme page; it carries OMAP, the Tax Assistance programme and Windrow together)
  - `https://www.caledon.ca/en/living-here/outdoor-maintenance-assistance-program.aspx` — **404** (do NOT cite; guessed path, never existed)
  - Staff Report 2026-0098 PDF: `https://pub-caledon.escribemeetings.com/FileStream.ashx?DocumentId=55340` — **LOADED-OK**
  - Memo 2025-0346 PDF: `.../FileStream.ashx?DocumentId=50106` — **LOADED-OK**
  - Memo 2025-0039 PDF: `.../FileStream.ashx?DocumentId=45479` — **LOADED-OK**
- **Contact + source page:** 311 or **905-584-2272**, **info@caledon.ca** — published on `https://www.caledon.ca/en/town-services/age-friendly-caledon.aspx`.
- **Currency evidence:** live page states "**The 2026 OMAP program has re-opened as of March 31 with additional funding.**" Corroborated by Staff Report 2026-0098 (General Committee, 2026-03-03) and its adoption (below).
- **Confidence: HIGH.** Three independent dated municipal documents plus the live Town page agree on eligibility, dollar value and rationing rule.
- **How found:** eScribe attachment index → `pub-caledon` General Committee Meeting 2026-03-03, Revised Agenda (DocumentId **55340**, "Staff Report 2026-0098"); Sept 2025 update (DocumentId **50106**); Age-Friendly Advisory Committee 2025-01-29 memo (DocumentId **45479**); Council 2025-02-25 Notice of Motion (DocumentId **46419**); disposition in March 3 2026 GC Minutes (DocumentId **55922**).
- **Already-found list:** YES (carried) — but the detail here is new; treat as a correction.

### A2. Caledon Windrow Removal Assistance Program — RESOLVED: it IS published, and it is **65+ only with NO disability hook** (scope-out)
*(The already-found list records this as "named in an exclusion clause, published nowhere". That is now settled.)*

- **What it is:** A subsidised windrow-clearing service. "A windrow is the pile of snow at the end of the driveway created by the snowplows when they clear the road."
- **Who runs it + tier:** Town of Caledon (lower-tier). Described in Council motion material as "The Pilot Windrow Removal Program, a subsidized windrow removal service for qualified applicants."
- **Catchment (source's words):** "Program is eligible for driveways on **Town local, urban roads only**."
- **Disability hook — NONE. Exclusionary on age (QUOTED):** "**All occupants of the residence must be 65+ years of age.**" There is no disability stream, and no ODSP/DTC alternative.
- **Ages:** 65+ only → **entirely outside the V1 population (0–65)**.
- **Cost/value:** "The payment to be made to the Town of Caledon shall be an annual non-refundable fee of **$200.00**." Capacity "200 older adult (65+) residents who require assistance", "Applications to be reviewed and approved on a first-come, first-serve basis up to 200 residences."
- **Intake window (dated):** "Applications for this program will be accepted from **September 3, to November 22, 2026**." Service runs "from **December 2, 2026 to March 31, 2027**" after "an accumulation of 8cm at the end of the driveway within 24 hours after the roads being cleared per snow event."
- **The exclusion clause, in the Town's own words:** "Please note: The Outdoor Maintenance Assistance Program and the Windrow Removal Assistance Pilot Program are **not eligible to be combined**. Please only apply to the program that suits your needs best."
- **URLs:** published on `https://www.caledon.ca/en/town-services/age-friendly-caledon.aspx` — **LOADED-OK**; apply at `https://forms.caledon.ca/do.aspx?interviewID=E000019_WindrowRemovalAssistanceProgram&lang=en`.
- **Contact:** 311 / 905-584-2272 / info@caledon.ca (same page).
- **Currency evidence:** carries live 2026–27 season dates.
- **Confidence: HIGH.**
- **How found:** live Town page reached from the `caledon.ca/adult55` redirect named inside Caledon Memorandum 2025-0039 (DocumentId 45479); cross-checked against the Jan 7 2025 Council motion (DocumentId **44980**) which lists it in Caledon's older-adult stack.
- **Recommendation:** do NOT create a Layer 1 row for the V1 population. Carry it only as routing knowledge ("the windrow programme exists but is 65+-only; the disability route is OMAP").

### A3. Caledon — accessible taxi service: a VERIFIED ABSENCE (dated)
- **Finding:** "Current Situation: Accessible taxi service in Caledon was provided by one operator (2014–2016) with very limited usage (28 trips). **No accessible taxis are currently licenced in Caledon.**"
- **Who/where:** Town of Caledon staff presentation "Accessible Taxi in Caledon", **Accessibility Advisory Committee, 2025-09-29**, DocumentId **51160** — **LOADED-OK** (`https://pub-caledon.escribemeetings.com/FileStream.ashx?DocumentId=51160`).
- **Routing consequence stated by the Town itself:** "Town residents already have access to transportation through **TransHelp** and **Caledon Community Services**."
- **Why it matters:** this is a dated, authoritative negative. A Caledon family asking about accessible taxi should be routed to TransHelp / Caledon Community Services, not told to look for a licensed accessible cab.
- **Confidence: HIGH** (municipal licensing authority speaking about its own licence register, 2025-09-29).
- **Already-found list:** NO.

### A4. Caledon sledge hockey / adaptive recreation — IN DEVELOPMENT, not yet a resident-facing program
- **Status (dated):** Memorandum "Sledge Recreation Program", **AAC 2024-11-04**, DocumentId **43532** — **LOADED-OK**. Staff benchmarked Ajax, King, Bradford, Orillia, Richmond Hill, Burlington, Cambridge, East Gwillimbury; identified "Procurement of Sleds ... for multiple town locations ... allow us to offer sleds for use during public access times, providing an inclusive option for participants to engage in recreational skating activities"; conditional on a federal Enabling Accessibility Fund application. "Subject to available funding, we will explore the potential for a **pilot** sledge hockey program."
- **Follow-through (dated):** the EAF application **was partially funded but for a different scope** — Memorandum "Enabling Accessibility Grant Project - Update", Age-Friendly Advisory Committee **2025-09-24**, DocumentId **50736** — **LOADED-OK**: requested $73,474 for a "Recreational Accessibility Upgrade"; "In July 2025, the Town was informed that the application was successful in securing **partial** funding. The awarded amount of **$50,532**, will support the installation of **hearing loop systems**". The sled/adaptive-equipment component is not named in the funded scope.
- **Assessment:** **no applyable program exists yet.** Do NOT create a row. Flagged as a watch item.
- **Confidence: HIGH** on the status; the absence of a launched sledge program is inferred from the funded scope, so **MEDIUM** on "still not launched" — see §(d).

### A5. Caledon hearing loop / assistive listening at named Town facilities — marginal, informational only
- Federally funded ($50,532 ESDC Enabling Accessibility Fund + $25,000 Town, total $75,532 in the 2026 Budget) installation of hearing loop / AuraCast systems at: "**all Town customer service desks, the banquet hall at the Caledon East Community Complex, the auditorium at the Albion Bolton Community Centre, and the Council Chambers at Town Hall**." "The approved project began in July 2025 and is scheduled for completion by **July 2027**"; phased implementation "expected to begin implementation in early 2026".
- Source: DocumentId **50736**, Age-Friendly Advisory Committee 2025-09-24 — **LOADED-OK**.
- **Assessment:** this is a built-environment amenity, not a program a family applies to → **scope-out per the brief**. Recorded because it is a dated, concrete assistive-listening capability at named Caledon addresses that a hard-of-hearing resident could ask about, and because it will not appear on any public page until the 2026–27 rollout.
- **Confidence: HIGH** on the facts, **scope-out** on the row decision.

### A6. Caledon "Municipal Accessibility Fund" motion — ADVOCACY ONLY, not a program (explicit non-finding)
- Caledon Council resolution **2024-102, 2024-05-21** (DocumentId **40199** — LOADED-OK) supported the Municipality of Wawa's motion (DocumentId **40056** — LOADED-OK) urging the **Province** to "create a 'Municipal Accessibility Fund' for municipalities to develop, implement and enforce AODA standards."
- **This creates no resident-facing benefit** — it is municipal-to-provincial advocacy, and the money (if it ever existed) would flow to municipalities, not families. Recorded so a later sweep does not mistake the phrase "Accessibility Fund" in Caledon minutes for a grant residents can apply to.

---

## (b) CHANGES & ENDINGS

### B1. Caledon OMAP — the funding/closure ledger (each entry dated, with its source)
This programme repeatedly **runs out of money and closes mid-year**, then reopens by Council motion. Any Layer 1 row that presents it as continuously open is wrong. Ledger reconstructed verbatim from Staff Report **2026-0098** (GC 2026-03-03, DocumentId 55340) and Memo **2025-0346** (GC 2025-09-09, DocumentId 50106):

| Date | Event | Source |
|---|---|---|
| Fall 2022 | Snow Removal Financial Assistance Program launched; 93 applications at **$350** = $32,550 | 2026-0098 |
| Jan–Mar 2023 | 59 applications at $350 = $20,650 | 2026-0098 |
| Oct 2023 | **Council raised the grant $350 → $500** per applicant per year | 2026-0098 / 2025-0346 |
| Nov–Dec 2023 | **Council expanded eligibility to all residents aged 75+**; 104 applications = $52,000 | 2025-0346 |
| **2024-07-09** | Council approved **transition to a year-round model**, applications Jan–Dec instead of Oct–Mar | 2026-0098 |
| **Fall 2024** | **Program temporarily PAUSED** "to support review and administrative streamlining"; OMAP **merged its application form with the Older Adult (65+) and Persons with Disabilities Tax Subsidy Program** | 2026-0098 |
| 2025-01-06 | Relaunched as OMAP; budget raised **$75,000 → $150,000/yr**; cap 300 applicants | 2025-0039 / 2025-0346 |
| **Feb 2025** | **Hit its cap of 300 applications within the first two months.** | 2025-0346 |
| **2025-02-25** | Council approved **+$50,000 from the Tax Funded Operating Contingency Reserve**, "up to March 21, 2025", and directed a program review → 2025 budget $200,000, 400 applicants | Notice of Motion, Mayor A. Groves, DocumentId **46419**; Council 2025-02-25 |
| **June 2025** | The increased **$200,000 budget was fully expended**. | 2025-0346 |
| 2025-09-09 | 425 residents had accessed the program; "**The program remains open currently, pending Council direction** regarding either the allocation of additional funding or formal closure" | 2025-0346 |
| Sept 2025 | Council approved a **further $50,000** for the remainder of 2025 → $250,000 | 2026-0098 |
| Dec 2025 | 564 applicants received, **476 approved**, $238,000 of $250,000 used | 2026-0098 |
| **2026-01-05** | Reopened with a budget of **$200,000** (400 applicants) — i.e. **the 2026 base budget was set BELOW 2025 actual spend** | 2026-0098 |
| **2026-02-17** | 343 approved + 50 conditionally approved = **98.25% of the $200,000 budget committed in ~6 weeks** | 2026-0098 |
| **2026-03-03** | General Committee adopted, **on the consent agenda**, "That Council direct staff to proceed with Option 2 – Increase 2026 Program Funding" → **2026 budget raised to a minimum of $250,000** (+$50,000 from the Tax Funded Contingency Reserve), "then close at cap" | March 3 2026 GC **Minutes**, DocumentId **55922**, items 11.4 / consent |
| **2026-03-31** | **Program RE-OPENED**: "The 2026 OMAP program has re-opened as of March 31 with additional funding." | live Town page, LOADED-OK |

Forward-looking, stated by staff: "**staff will recommend increasing the base funding amount of $200,000 during the 2027 budget planning process**" (2026-0098). And on structural undersupply: "the number of residents aged 75+ alone represents a significantly larger population than current program capacity ... **demand for OMAP is expected to remain consistently higher than available funding**."

**Practical guidance this yields for a Caledon family on ODSP:** apply as early in the calendar year as possible — in both 2025 and 2026 the money was ~fully committed inside the first two months.

### B2. Caledon Older Adult (65+) or Persons with Disabilities Tax Assistance — deadline + eligibility confirmed
Already-found list carries "$1,050". Confirmed live and adds the **deadline** and the disability prose:
- Value: "The Town of Caledon offers a **$1,050 property tax rebate** to low-income older adults (65+) and low-income persons with disabilities."
- **Deadline (QUOTED): "You must apply each year by December 31 in the year being applied for."**
- **Disability stream eligibility (QUOTED):** "Receive benefits under the **Ontario Disability Support Program Act**" AND "Own and live in the home for at least a year prior to the application date." (Note: **no age floor on the disability stream** — the 65+/GIS test applies only to the older-adult stream.)
- Same combined application form as OMAP since Fall 2024 (see B1).
- Source: `https://www.caledon.ca/en/town-services/age-friendly-caledon.aspx` — **LOADED-OK**; corroborated as "$1050 ... applied to property taxes" in Council motion DocumentId **44980** (2025-01-07).

### B3. Caledon — the two financial-assistance applications were MERGED (Fall 2024)
"staff integrated OMAP with the Older Adult (65+) and Persons with Disabilities Tax Subsidy Program, which has improved administrative efficiency and client service" and "Paper and online application forms for both OMAP and the Older Adult (65+) and Persons with a Disability Tax Subsidy Program were **combined and simplified**" (Memo 2025-0346, DocumentId 50106). Both carried rows should point at the **same single form** and at **Service Caledon** as "the primary point of contact for all inquiries and application processing".

### B4. Caledon Accessibility Advisory Committee terms of reference changed (2024-09)
Notice of Motion, Councillor M. Russo, considered **2024-09-10**, DocumentId **42037** — LOADED-OK: AAC Terms of Reference amended so "applicants must be a resident of Caledon at the time of appointment" and composition set to "a minimum of five (5) Committee members provided that a majority of members have a disability." Administrative, no resident-facing benefit — recorded for completeness.

---

## (c) HUNT RECORD
_(completed at end of run — see below)_

## (d) BROWSER-NEEDED
_(completed at end of run — see below)_
