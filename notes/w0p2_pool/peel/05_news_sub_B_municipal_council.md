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

### A6. **Mississauga Stormwater Charge Subsidy for residents with low income — NEW, not on the already-found list**
- **What it is:** A subsidy that cancels the City's stormwater charge (billed on the Region of Peel water bill) for residents who qualify for Mississauga's low-income property tax rebate. **Granted automatically — there is no second application.**
- **Who runs it + tier:** City of Mississauga (lower-tier), Revenue & Taxation. Delivered as a credit on the water bill (or a mailed cheque for condominium owners).
- **Catchment (source's words):** City of Mississauga property owners/occupants; the applicant must "Own and live in your own home for at least one year."
- **Disability hook (QUOTED eligibility prose, live City page — the tax rebate test, which the subsidy inherits):** you may qualify if you or your spouse "**Are at least 65 years old, or have a disability**" AND "**Receive benefits under income-tested federal programs like the Guaranteed Income Supplement (GIS) program or Ontario Disability Support Program (ODSP)**". Staff Report "Update on Tax Relief for Seniors" states it more precisely: "the income criteria for persons with disabilities is receiving benefits under the **Ontario Disability Support Program (ODSP)**."
- **The automatic-grant rule (QUOTED):** "If you qualify for the property tax rebate, you **automatically qualify for the stormwater charge subsidy**." / "Residents who qualify for the Property Tax Rebate Program automatically qualify for the Stormwater Charge Subsidy." (Staff Report 0083-2026, 2026-01-30.)
- **Ages:** the disability stream carries **no age floor** — the "65 or older, **or** have a disability" test is disjunctive. ODSP itself is 18–64 → squarely in the 0–65 population.
- **Cost/value:** "An additional subsidy helps pay for **100 percent of the stormwater charge**" for recipients of the tax rebate program. Delivery: "For single-family homes, it credits to your water bill; for condominiums, the City mails a cheque."
- **How to apply:** **Do not apply separately.** Apply once for the Tax Rebate (Form 2536) and the subsidy follows. "You must submit an application every year. The deadline to apply is **December 31** of each year."
- **URLs:**
  - `https://www.mississauga.ca/services-and-programs/property-taxes/apply-for-a-tax-rebate/tax-rebate-for-residents-with-low-income/` — **LOADED-OK** (this is where the stormwater subsidy rule is actually stated)
  - `https://www.mississauga.ca/services-and-programs/property-taxes/rebates-reduction-assistance/tax-assistance-for-residents/` — **LOADED-OK** (index page only; carries no detail)
  - `https://www.mississauga.ca/services-and-programs/water-and-stormwater/stormwater-charge/stormwater-charge-subsidy-for-residents-with-low-income/` — **404** (guessed path; do not cite)
  - Staff Report 0083-2026 PDF: `https://pub-mississauga.escribemeetings.com/FileStream.ashx?DocumentId=84230` — **LOADED-OK**
- **Contact + source page:** "Call **311** (**905-615-4311** from outside City limits) or email **tax@mississauga.ca**"; mail to Mississauga Taxes, 300 City Centre Drive, Floor 11, Mississauga ON L5B 3C1 — published on the tax-rebate page above.
- **Currency evidence:** named as a current City program in Staff Report "Update on Tax Relief for Seniors" (report date **2026-01-30**, General Committee meeting date **2026-03-25**), and live on the City page.
- **Confidence: HIGH.** A 2026 staff report and the live City page agree, and the report is a Treasurer's report enumerating the City's own assistance stack.
- **How found:** eScribe attachment index → `pub-mississauga` General Committee, attachment "Update on Tax Relief for Seniors - 0083-2026.pdf", **DocumentId 84230**.
- **Already-found list:** **NO — this is new.** (The list carries the Mississauga tax rebate and the outdoor maintenance subsidy, but not the stormwater subsidy.)

### A7. **SNAPSO — Special Needs Adult Program Services Organization (Brampton/Caledon adult day program) — NEW provider, not on the already-found list**
- **What it is:** A registered charity running an **adult day program for developmentally disabled adults**, housed inside a City of Brampton recreation centre. Own description: "Community based organization dedicated to providing developmentally disabled adults with supported opportunities to be active, visible and included in community life."
- **Who runs it + tier:** SNAPSO, an independent registered charity — **not** a City program. The **City of Brampton is its landlord and is actively expanding its space** (see currency below).
- **Catchment (source's words):** mandate "to establish, maintain and/or support adult day programs for developmentally disabled adults in the **Brampton and Caledon area**." (Note: that catchment spans two of my three municipalities.)
- **Disability hook (QUOTED):** "**developmentally disabled adults**" — the City's own staff report describes it as "A community-based organization dedicated to providing developmentally disabled adults with supported opportunities to be active, visible, and included in community life."
- **Ages:** "The program is for people **21 years and older**" → in-population band **21–65**. Relevant to the 18-transition / adult-day-program gap.
- **Cost/value:** "the day support program is **fee-based**" — the specific fee is **not published**; see §(d).
- **How to apply:** contact the organization directly; no online intake form found.
- **URLs:**
  - `https://www.snapso.ca/` — **LOADED-OK** (carries the mission statement and an upcoming "2026 Charity Golf Classic scheduled for August 10, 2026"; footer reads "© 2024 SNAPSO")
  - `https://www.facebook.com/snapsoatellenmitchell/` — not fetched
  - AAC presentation PDF: `https://pub-brampton.escribemeetings.com/FileStream.ashx?DocumentId=153975` — **LOADED-OK**
  - Brampton 2025 Accessibility Annual Report: `.../FileStream.ashx?DocumentId=171905` — **LOADED-OK**
  - Supported Employment staff report: `.../FileStream.ashx?DocumentId=109191` — **LOADED-OK**
- **Contact + source page:** **922 North Park Drive, Brampton, ON, L6S 3Y5** (c/o Ellen Mitchell Recreation Centre) · **905-458-6217** · **info@snapso.ca** · hours Monday–Friday 8:30 am–4:30 pm. Address independently confirmed by the City's own architectural presentation, which states "Location • 922 N Park Dr, Brampton, ON • SNAPSO • Special Needs Adult Program Services Organization."
- **Currency evidence — strong and dated:** the City of Brampton listed "**Ellen Mitchell Recreation Centre – Special Needs Adult Program Services Organization (SNAPSO) space renovation**" among the eight capital projects its Accessibility Office reviewed in 2025 (2025 Accessibility Annual Report, report date 2026-05-04, DocumentId 171905). The architect presented the renovation to Brampton's **Accessibility Advisory Committee on 2025-09-23** (DocumentId 153975), stating: "**SNAPSO has outgrown its current space within Ellen Mitchell Recreation Centre. Additional space is required to support the Day Program.** Multi-Purpose Rooms area (Existing racquetball area) to be remodelled for SNAPSO use." A municipality does not remodel racquetball courts for a defunct tenant — this is unusually strong proof of current, growing operation.
- **Confidence: HIGH** on existence, catchment, address, age floor and current operation. **MEDIUM** on fee level and intake process (not published).
- **How found:** Brampton staff report "Enhancing Accessibility and Inclusion Initiative — Supported Employment Program", Committee of Council **2024-03-20** (report date 2024-02-22), **DocumentId 109191**, which tabulates SNAPSO among Brampton-area disability organizations; then corroborated via the 2025 Annual Report and the 2025-09-23 AAC presentation.
- **Already-found list:** **NO — this is new.**

### A8. Brampton disability-organization roster named by City staff after formal consultation — provider LEADS
Brampton's Human Resources + Equity Office consulted these organizations and tabulated each one's nature and whether it runs a formal employment program (staff report **Legislative/Corporate Support Services-2024-208**, Committee of Council **2024-03-20**, DocumentId **109191** — LOADED-OK). This is a *municipally vetted* list, which is why it is worth carrying as leads rather than as rows:

| Organization | City's own one-line description (quoted/condensed) | Formal employment program? |
|---|---|---|
| **Concord in the City** | "Charitable Organization for job, education and housing solutions for people with **intellectual disabilities** in **Etobicoke and Brampton**" | No formal program |
| **SNAPSO** | "developmentally disabled adults ... active, visible, and included in community life" | No formal program |
| **Hope Endoors** | "day program ... created to provide support and community services to families with loved ones **transitioning out of youth services/high school to adult services and programs**" | No formal program |
| **Jake's House** | "provides practical help and lasting hope to families living with **autism** ... Employment Mentoring supports the integration of young adults into the workforce" | **Yes** |
| **Ready Willing and Able (RWA)** | national partnership of Inclusion Canada + Autism Alliance of Canada; "increase the labour force participation of people with an **intellectual disability or on the autism spectrum**" | **Yes** |
| **March of Dimes Canada** | "supporting people at home, work, and in their communities" | **Yes** |
| **Easter Seals Ontario** | "empowers **children and youth with physical disabilities**" | No formal program |
| **South Asian Autism Centre (SAAC)** | autism centre — **the City notes it is located in Toronto**, not Brampton | No formal employment program |

**Highest-value uncarried leads here: Hope Endoors** (an 18-transition day program — directly on the JTBD we care most about) and **Concord in the City** (intellectual disability, explicitly Brampton catchment). Both need their own verification pass — see §(d).
Also dated in the same report: "The City has hosted **Easter Seals Annual Celebrity Hockey Classic** Tournament for the past several years. The rental agreement fees (ice/room) for this event have been **waived by council every year** ... an in-kind donation fluctuating from seven thousand and nine thousand dollars." That is a City-to-charity in-kind subsidy, **not** a resident-facing benefit — no row.

### A9. Caledon Public Library — accessible services layer (the already-found list flags CPL as NOT yet swept)
- **What it is:** the standard public-library accessibility stack, confirmed present at Caledon Public Library.
- **Who runs it + tier:** Caledon Public Library (Town of Caledon library board), **seven branches**.
- **Catchment:** Town of Caledon (library cardholders).
- **Services, with the disability hook quoted where the source gives one:**
  - **Visiting Library Service** — home delivery "Available for patrons **unable to visit in person**."
  - **CELA (Centre for Equitable Library Access)** — "French and English fiction and non-fiction materials for all ages, as well as DAISY titles, newspapers, braille and described video". **Eligibility (QUOTED): must have "a print disability _(as defined in Section 32.1 of the Canadian Copyright Act)_" and a valid library card.**
  - **Assistive technology:** "Low vision friendly keyboards", "Trackball mice", "Envoy Connect 2 Players", and "**Video Relay Service (VRS) installed on all accessible stations**" for deaf/hard-of-hearing patrons.
  - Large Print books; DAISY readers to borrow; eBooks/eAudiobooks with adjustable text sizing.
  - Built environment: "All seven branches wheelchair accessible", accessible workstations at all locations, elevators at two-story branches, wheelchairs at select locations.
- **Ages:** all ages ("materials for all ages") — in population.
- **Cost:** free with a library card.
- **How to apply / request:** CELA registration via "905-857-1400 x244, reference@caledon.library.on.ca, or register online with CELA".
- **URLs:** `https://caledon.library.on.ca/accessibility` — **LOADED-OK**.
- **Contact + source page:** **905-857-1400 x244**, **reference@caledon.library.on.ca** — both published on that page.
- **Currency evidence:** live page naming current holdings and the current CELA partnership.
- **Confidence: HIGH** on the service list; **MEDIUM** on whether the CPL board has changed anything recently, because the eScribe library-board agendas are content-free (see §(c) blocks).
- **Already-found list:** **NO** for Caledon (the list carries only the Mississauga/Brampton library layer and explicitly marks CPL unswept).

### A10. Caledon "Municipal Accessibility Fund" motion — ADVOCACY ONLY, not a program (explicit non-finding)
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
