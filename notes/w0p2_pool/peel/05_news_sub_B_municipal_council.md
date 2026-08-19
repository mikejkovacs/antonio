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

### B5. Brampton Snow Removal Financial Assistance Program — dollar caps, uptake, contact and a SECOND deadline
The already-found list has this row as "permanent PHYSICAL disability only; new applications closed 2026-04-30, expected to reopen ~October 2026". All of that holds. Adding, from a dated staff report plus the live page:
- **Dollar caps (from the staff report, then confirmed live):** "Eligible applicants can receive up to **$300 for non-corner lot** properties or up to **$400 for corner lots** with sidewalks on two sides, where neither sidewalk is cleared by City services."
- **Uptake and cost (dated 2024-11-04):** "Currently, **3,251 residents are enrolled** in the program at an annual estimated cost of **$1.08 million**." — Staff Report **Public Works & Engineering-2024-872**, Committee of Council 2024-11-13, DocumentId **130776** (LOADED-OK).
- **Full eligibility, QUOTED live:** applicants must "**Be 65 years of age or older at the date of application or be an applicant with a permanent physical disability**"; "The **owner or primary renter** must occupy the property"; "Not have claimed a credit on any other property for the same winter season"; "Not live in a condominium dwelling whereby all snow removal is the direct responsibility of the condominium corporation"; one application per address.
- **RENTERS QUALIFY** — worth flagging, since most municipal home-maintenance subsidies are owner-only (Caledon OMAP and both Mississauga programs are owner/occupier-based).
- **⚠ SECOND DEADLINE the carried row is missing:** new applications closed 2026-04-30, **but** "**Renewal and Reimbursement forms for existing approved applicants: Due by July 31, 2026**". An already-approved family that has not yet claimed still has a live deadline. Next season "Applications for 2026/2027 expected to open in **October 2026**."
- **Contact (published, not previously carried):** **srfap@brampton.ca** · City of Brampton, Public Works, **1975 Williams Parkway, Brampton ON L6S 6E5** · fax 905-874-2599 · drop-off at Public Works or Service Brampton — City Hall Kiosk, 2 Wellington Street West · 311.
- **URLs:**
  - `https://www.brampton.ca/EN/residents/Roads-and-Traffic/Maintenance-Programs/Snow-Clearing-Operations/Pages/Snow-Removal-Financial-Assistance.aspx` — **LOADED-OK** (this is the real path)
  - `https://www.brampton.ca/EN/residents/Roads/snow-removal/Pages/Financial-Assistance.aspx` — **404** (guessed; do not cite)
  - `https://www.brampton.ca/EN/residents/Snow-Removal/Pages/Snow-Removal-Financial-Assistance.aspx` — **404** (guessed; do not cite)
  - short link `brampton.ca/snowgrant`; application portal `https://cwportal.brampton.ca/SRFAP` (not fetched)
- **Confidence: HIGH.**

### B6. Brampton did NOT adopt citywide windrow clearing — and the reason matters for the disability row
Two dated staff reports (Committee of Council **2024-11-13**, DocumentId **130776**; and **2025-05-21** "Spring 2025 Update", Public Works & Engineering-2025-407, DocumentId **142561** — both LOADED-OK) put citywide residential driveway windrow clearing to public engagement. Results: minority support (Tele Town Hall 863 responses, **33% in favour**; text survey 423 responses, **39% in favour**), against "an estimated annual cost of **$19.6 million**". Both reports were **received for information only** — no recommendation to implement. Staff explicitly noted the interaction with the disability program: "**Adding services will not reduce this cost, as applicants may continue to apply for assistance.**"
**Consequence:** Brampton has **no** universal windrow-clearing service. For a Brampton family, the Snow Removal Financial Assistance Program is the only route. Do not let a future sweep report Brampton windrow clearing as an available service.

### B7. Mississauga Tax Rebate for Residents with Low Income — dollar value, budget, uptake and deadline
Carried row exists; adding hard numbers from Staff Report "**Update on Tax Relief for Seniors**" (**0083-2026**, report date **2026-01-30**, General Committee **2026-03-25**, DocumentId **84230** — LOADED-OK):
- **Value: the 2025 rate was $571.** It is **not a fixed amount** — "indexed annually by the blended tax rate impact ... this is the tax impact for both the City and Region of Peel's budget increases." "**The amount for 2026 will be set once the 2026 tax rates are finalized.**" ⚠ Any Layer 1 row must not hard-code a dollar figure without a year label.
- **Uptake / budget:** "For the 2025 tax year, the City received **2,383 eligible applications** for a total expenditure of **$1,360,693** (City $499,504; Region $659,822; Education $201,367)." "The **2026 budget** for the Property Tax Rebate Program is **$400,000**."
- **Disability eligibility (QUOTED, staff report):** "If either the applicant or their spouse is **at least 65 years of age or has a disability**"; "in receipt of ... an allowance, benefits or income support under the **Ontario Disability Support Program (ODSP)**"; "Currently own and live in their residence and have **owned it for at least one year** and the property is assessed in the residential or farm class."
- **Deadline: December 31 of each year**, and "You must submit an application **every year**."
- **Legal basis:** "Section 365 of the Municipal Act, 2001" — Council may pass a by-law for tax relief "considered to be unduly burdensome". Eligibility "is established through the City's by-law and can be amended".
- **Peer context the report itself supplies** (useful for cross-municipality answers, 2025 rebate rates): **Caledon $1,050** (215 recipients) · **Pickering $600** · **Brampton $580** (1,800) · **Burlington $575** · **Mississauga $571** (2,383) · Oshawa $535 · Halton Hills/Oakville $500 · Richmond Hill/Sudbury $445 · Vaughan $406 · Thunder Bay $400 · Newmarket $370 · Hamilton $236 · Kingston $100. "The annual rebates vary from a low of $100 to as much as $1,050 with an average of $487."
- **Contact:** 311 / 905-615-4311 / **tax@mississauga.ca**.

### B8. Mississauga Outdoor Maintenance Subsidy — cap, budget, a DIFFERENT deadline, and a household-composition exclusion
Carried row exists ("Mississauga Outdoor Maintenance Subsidy for Residents with Low Income"). Corrections:
- **Cap: "provides support up to $400 based on receipts submitted"** — it is a **receipts-based reimbursement**, not a flat grant (Staff Report 0083-2026, DocumentId 84230).
- **Budget and uptake (dated):** "The **2026 budget** for the Outdoor Maintenance Subsidy is **$45,000**. For 2025, the City received **90 eligible applications** for a total expenditure of **$33,004**." (Note how small this is versus Caledon's 476 approved applicants — Mississauga's version is very lightly used.)
- **Covered services (QUOTED):** "Outdoor maintenance means garden work, including the care of lawns, plants and trees, yard clean-up and **snow removal**." Live page: "yard work, tree and garden maintenance and snow removal".
- **⚠ DEADLINE IS DIFFERENT FROM THE TAX REBATE — this is the correction most likely to matter.** The Tax Rebate deadline is **December 31**. The Outdoor Maintenance Subsidy deadline is **March 31 of the FOLLOWING year**: "The subsidy covers the entire year, from January 1 to December 31" with a deadline of "**March 31 of the following year** for services you paid for between January and December." The two programs share an income test and a contact but **not** a deadline.
- **⚠ HOUSEHOLD-COMPOSITION EXCLUSION (QUOTED):** you are ineligible if "**Someone over the age of 16 lives at the property and can perform outdoor maintenance services**." This will disqualify many of our target households (a disabled parent with a teenager at home). It must be carried on the row.
- **Also excluded:** you cannot apply if you "live in an apartment building or condominium where outdoor maintenance is handled by building management."
- **Disability hook (QUOTED, live page):** "**Are at least 65 years old, or have a disability**" and "Receive benefits under the Guaranteed Income Supplement (GIS) program or **Ontario Disability Support Program (ODSP)** during the year you're claiming the subsidy."
- **URL:** `https://www.mississauga.ca/services-and-programs/community-support-programs/outdoor-maintenance-subsidy-for-residents-with-low-income/` — **LOADED-OK**. Two other paths (`/services-and-programs/home-and-yard/...` and `/property-taxes/apply-for-a-tax-rebate/...`) returned **404** — do not cite. A third path `https://www.mississauga.ca/services-and-programs/property-taxes/rebates-reduction-assistance/subsidy-for-outdoor-maintenance/` appears in the site's own sitemap and is likely a redirect — untested.
- **Contact:** 311 / 905-615-4311 / **tax@mississauga.ca** / Mississauga Taxes, 300 City Centre Drive, Floor 11.

### B9. Mississauga tax DEFERRAL and the old City Tax Credit Program — **ENDED, replaced** (dated)
From Staff Report 0083-2026 (DocumentId 84230): Section 319 of the *Municipal Act, 2001* allows tax deferrals "for low-income seniors and low-income persons with disabilities", and Bill PR37, the *City of Mississauga Act, 1995*, allowed an annual tax credit for low-income owners. **Both are gone:** "The **Regional Tax Deferral Program and the City's Tax Credit Program were reviewed in 2010 and replaced** by the current local tax rebate programs offered in the Region of Peel." Staff also note deferrals "create a lien on title which deters property owners from applying."
**Consequence:** if a Mississauga family is told about a "tax deferral for people with disabilities", that is stale. The live instrument is the Property Tax Rebate (B7).

### B10. Mississauga MiWay Hidden Disabilities Sunflower Program — dated scale + a stated expansion
Carried row exists. Adding, from the **2025 Accessibility Annual Status Update** (Appendix 2 to "Multi-Year Accessibility Plan — 2025 Accessibility Annual Status Update", General Committee, DocumentId **88281** — LOADED-OK): the City "Distributed approximately **4,000 Hidden Disabilities Sunflower lanyards** to customers" in 2025, and lists "**Expanding MiWay's participation in the Hidden Disabilities Sunflower Program**" as a forward action. Mississauga's governing plan remains the **Multi-Year Accessibility Plan 2023–2028** (Appendix 1, DocumentId 88280).

### B11. Brampton's Multi-Year Accessibility Plan 2022–2026 **EXPIRES at the end of 2026**; 2027–2031 consultation is live now
Staff Report **Legislative Services-2026-187**, "2027-2031 Multi-Year Accessibility Plan Development", report date **2026-02-09**, Accessibility Advisory Committee **2026-02-24**, DocumentId **171900** — **LOADED-OK**. Verbatim: "the City's current Multi-Year Accessibility Plan 2022-2026 **expires at the end of this year**."
- **Consultation mechanics (this is the material the brief asked me to find):** "Proposed public consultation initiatives include: Survey · Community consultation · Accessibility Advisory Committee consultation." "A public survey will seek feedback on information and communications, employment at the City, transportation (including parking and transit), the built environment (design of public spaces), and customer service. The survey will be available on **brampton.ca/accessibility** and **alternate formats will be made available upon request, including hard copies at service/information desks at various City facilities**."
- **Timeline:** "Staff will conclude the public consultations by **Q2 2026**" with an update "at the **May** AAC meeting"; the plan "will be presented at a future meeting of the AAC for members to review and endorse."
- **Governing principle quoted:** "Public engagement will be guided by the approach '**nothing about us without us**'."
- **Assessment:** consistent with the other finder's result — **the consultation material contains no new resident-facing program.** It is a process report. Recorded so nobody re-reads it.
- **Status check as of this sweep:** consultation should now be closed (Q2 2026 has passed) and the 2027–2031 plan not yet published. **This is a freshness trigger: Brampton's accessibility plan changes on 2027-01-01.**

### B12. Brampton 2025 accessibility delivery — one resident-facing item worth carrying, and one compliance failure
From the **2025 Accessibility Annual Report** (Legislative Services-2026-452, report date **2026-05-04**, AAC **2026-05-26**, DocumentId **171905** — LOADED-OK):
- **Hearing loops, now live and citywide-ish:** "The City was successful in receiving funding from the Province of Ontario's **Inclusive Community Grant Program (ICG)**, which allowed staff to install **29 hearing loops at service desks/counters at 26 locations across the City**. Training was provided to frontline staff ... and the hearing loops were promoted through a communications campaign and a **new webpage on brampton.ca/accessibility with frequently asked questions**." This is a real, delivered, resident-facing accommodation at 26 named-by-the-City service counters — worth carrying as an attribute of Brampton service counters even though it is not an applyable program. (Contrast Caledon, where the equivalent build is only starting — §A5.)
- **Compliance gap, stated by the City about itself:** "The City filed **non-compliance in Information and Communications Standards** due to ongoing improvements related to **PDF documents on brampton.ca**." Useful context for why Brampton program information is often hard to read with a screen reader.
- 2025 was an AODA reporting year; the City filed compliance in Employment, Transportation, Design of Public Spaces and Customer Service standards.

### B13. Brampton Accessibility Awards — a civic recognition program (not a benefit), still running into 2026
"The Accessibility Awards is a **civic recognition program** that identifies individuals, businesses, programs and organizations in Brampton that demonstrate a commitment to accessibility and inclusion of people with disabilities" (DocumentId 171905). Recipients presented at the **2025-12-10 City Council Meeting**; a "**Accessibility Awards Program 2026 Update**" (DocumentId 171899) is on the 2026 AAC agenda. **No money to residents — do not create a benefit row.** Recorded because "Accessibility Awards" reads like a grant in a search result and is not one.

### B14. Watch item — a possible SECOND Brampton sensory room (Howden), not yet committed
Brampton AAC minutes for **2024-12-10** (DocumentId 136579) and **2026-05-26** (DocumentId 171892) both record, in the discussion of the **150 Howden Blvd — Howden Recreation Centre and Library** redevelopment, the line "**Consideration of a sensory room within the facility**." It is committee *discussion*, not an approved feature. The already-found list carries the "Brampton Multi-Sensory Room at Paul Palleschi Recreation Centre" as the existing one. **Do not add a Howden sensory room row** — but re-check when Howden opens.

---

## (c) HUNT RECORD

### C1. Access findings (what worked, what was blocked)
- **eScribe tenants — all three CONFIRMED LIVE** with a desktop User-Agent via `curl`:
  - `pub-mississauga.escribemeetings.com` → **200** (guess in the brief was correct)
  - `pub-brampton.escribemeetings.com` → **200** (**Brampton uses eScribe too — the brief's "may use a different vendor" is resolved: it does not**)
  - `pub-caledon.escribemeetings.com` → **200**
  - Bare `mississauga|brampton|caledon.escribemeetings.com` all → 302 (redirects; use the `pub-` prefix).
- **Meeting-type discovery, cheaper than the brief's method:** the tenant root page embeds every meeting type as `<option>` elements. `curl` the root and grep `<option ...>Name</option>` — no need to parse `MeetingType=` attributes (that pattern yields nothing usable). Mississauga root = 1.33 MB, Brampton 618 KB, Caledon 250 KB.
- **The `PastMeetings` JSON API works exactly as documented**, with one correction: **meetings carry no `StartDate` field.** The date lives inside `MeetingLinks[i].MeetingName` (e.g. `"Accessibility Advisory Committee 12/1/2025 2:00:00 PM"`). Any script keying on `StartDate` will `KeyError`.
- **The biggest efficiency win, and the thing worth reusing:** the HTML agenda pages embed **every attachment's DocumentId together with its human title** in the pattern `DocumentId=(\d+)"...data-original-title='<Title>'`. Regexing that across all fetched agendas produced a **9,182-row title↔DocumentId index** in seconds, which made staff-report targeting exact instead of speculative. **This is the single highest-leverage trick from this run — recommend it be written into the onboarding runbook.**
- **Blocked / degraded:**
  - `mississauga.ca` PDF assets under `/wp-content/uploads/...` → **403** to WebFetch (the "Senior-Financial-Assistance-Digital-Flyer.pdf" could not be read). HTML pages on the same host serve fine.
  - `mississauga.ca` site search (`/?s=...`) returns **200** but renders results client-side — WebFetch sees navigation chrome only. **JS-only.** Worked around via a `mississauga.ca` URL list already present in the shared scratchpad.
  - Several **scanned/image-only PDFs** yielded ~0 characters from `pypdf`: Mississauga DocumentId **86680** ("City of Mississauga Letter Accessible Taxi Concern", 1.75 MB → 4 chars extracted) and **88287** (1.24 MB → 1,599 chars). Needs OCR or a browser — see §(d).
  - **Caledon Public Library Board agendas are content-free in eScribe.** All 15 pulled PDFs are ~2.4–3.1 KB skeleton agendas that say, verbatim: "The full agenda including all open session reports can be found on the **Library's website**." Keyword hits across all 15: **zero** for accessibility/disability terms (one incidental hit on the word "Inclusion" in a 2025 agenda item title about including Library Board minutes on Town agendas). **This vein is exhausted via eScribe** — the library's own site is the only route, which is how §A9 was obtained.
  - **Caledon publishes no PostMinutes for 2026 meetings** in eScribe (agendas/addenda/merged only). The disposition of a 2026 Caledon report must be recovered from the *next* Council meeting's agenda, which attaches the prior General Committee's minutes as a PDF. That is how the OMAP disposition was confirmed (March 30 2026 Council agenda → attachment "March 3, 2026 General Committee Meeting Minutes.pdf" = **DocumentId 55922**).
  - `r.jina.ai` was **not needed** — not used once.

### C2. Every meeting type × year enumerated, INCLUDING EMPTIES
Format: tenant | meeting type | year | TotalCount returned by the API.

**pub-mississauga**
| Type | 2026 | 2025 | 2024 |
|---|---|---|---|
| Accessibility Advisory Committee | 2 | 5 | 4 |
| **Accessible Transportation Subcommittee** | **0** | **0** | **0** ← EMPTY: the type exists in the dropdown but has no meetings in any of the three years. Treat as **defunct**. |
| Facility Accessibility Design Subcommittee | 4 | 5 | 6 |
| General Committee | 12 | 19 | 19 |
| Budget Committee | 5 | 2 | 5 |
| General Committee - Corporate Grants | 1 | 1 | 1 |
| Council | 13 | 20 | 20 |

**pub-brampton**
| Type | 2026 | 2025 | 2024 |
|---|---|---|---|
| Accessibility Advisory Committee | 2 | 4 | 4 |
| Committee of Council | 10 | 16 | 16 |
| City Council | 12 | 17 | 18 |
| **Budget Committee** | **0** | **0** | **0** ← EMPTY. Brampton's budget business runs through **Committee of Council**, not a standalone Budget Committee. |
| **Brampton Transit Advisory Committee** | **0** | **0** | **0** ← EMPTY (type listed, no meetings). Transit accessibility is reported into the **AAC** instead (recurring "Brampton Transit Update" items, e.g. DocumentIds 104723, 115763, 115764, 153970). |
| **Age-Friendly Brampton Advisory Committee** | **0** | **0** | **0** ← EMPTY. |

**pub-caledon**
| Type | 2026 | 2025 | 2024 |
|---|---|---|---|
| Accessibility Advisory Committee | 4 | 6 | 5 |
| General Committee Meeting | 7 | 10 | 33 |
| Council Meeting | 7 | 10 | 12 |
| **General Committee - Budget** | **0** | 3 | 4 ← empty in 2026 only |
| Caledon Public Library Board | 5 | 10 | 10 (all content-free — see C1) |
| Age-Friendly Advisory Committee | 4 | 5 | 3 |

**Totals: 18 type×tenant combinations across 3 years = 54 enumerations; 344 meetings with a usable HTML document; 344/344 fetched at HTTP 200; 0 fetch failures.**

### C3. Documents actually pulled and read (all HTTP 200 unless noted)
**Caledon** (`pub-caledon.escribemeetings.com/FileStream.ashx?DocumentId=`): 55340 (Staff Report 2026-0098 OMAP) · 55922 (March 3 2026 GC Minutes — the disposition) · 50106 (Memo 2025-0346 OMAP Update) · 45479 (Memo 2025-0039 OMAP launch) · 46419 (Notice of Motion, Mayor Groves, +$50K) · 40199 (Motion — Creation of Accessibility Fund) · 40056 (Wawa correspondence) · 42037 (AAC Terms of Reference amendment) · 40357 (Beautification Plan — **empty for my purposes**, a false positive on the word "Fund") · 43532 (Memo — Sledge Recreation Program) · 44980 (Motion — Waiving of Recreation Fees for Seniors Month) · 51160 (Accessible Taxi presentation) · 51159 (Motion — Dedicated Accessibility Coordinator) · 42525/42526/42527 (Accessibility Grant Application Updates 2024-0494 + schedules) · 50736 (Enabling Accessibility Grant Project Update) · plus **15 Caledon Public Library Board agendas**: 58426, 57796, 56300, 55525, 54082, 53521, 52422, 51579, 50193, 49777, 48822, 47945, 47395, 46713, 45137 — **all empty of disability content**.
**Brampton** (`pub-brampton...`): 109191 (Supported Employment / Enhancing Accessibility & Inclusion) · 171900 (2027-2031 MYAP Development) · 171905 (2025 Accessibility Annual Report) · 143567 (2024 Accessibility Annual Report) · 130776 (Snow Survey Results, PW&E-2024-872) · 142561 + 142562 (Spring 2025 Snow Survey Update, PW&E-2025-407) · 159986 (AAC 2025-09-23 Post-Meeting Minutes) · 153975 (Ellen Mitchell / SNAPSO renovation presentation).
**Mississauga** (`pub-mississauga...`): 84230 (Update on Tax Relief for Seniors, 0083-2026) · 88281 (2025 Accessibility Annual Status Update) · 88287 (**image-only, ~0 text**) · 86680 (**image-only, 4 chars**) · 61804 (Appendix 4 — Grants and Subsidies: **EMPTY — zero disability/accessibility keyword hits; it is a general corporate-grants appendix, not a disability instrument**) · 88428 (ScootClear: **NOT a City program** — a Technovation Girls 2026 project by a Grade 11 student presented as a delegation; explicitly excluded).

### C4. Keyword triage results across the 344 agendas (including the zero-yield terms)
Files containing each term (of 344): `windrow` **15** · `snow removal` **13** · `Sunflower` **15** · `autism` **11** · `subsidy` **11** · `financial assistance` **10** · `outdoor maintenance` **9** · `tax rebate` **6** · `sensory` **4** · `tax assistance` **1** · `inclusion services` **1** · `respite` **1**.
**Zero-hit terms — these are verified absences in three years of Mississauga/Brampton/Caledon council and committee agendas:** `ActiveAssist` **0** · `recreation support` **0** · `accessible parking permit` **0** · `support person` **0** · `MagnusCards` **0** · `adapted` **0** · `fee assistance` **0**.
**What that zero-block means, and it is a useful finding in itself:** the carried recreation-side rows (ActiveAssist in both cities, Mississauga's Recreation Support Program and seven adapted programs, Brampton's Inclusion and Integration Programs, support-person free admission, MagnusCards, the accessible parking permit) are **administratively delegated and never surface at council**. They will not appear in any agenda sweep. **Council/staff-report mining is the right instrument for tax, snow/yard and budget-line programs, and the wrong instrument for recreation-desk programs** — those must be swept from the recreation registration system and program guides instead. I recommend that be recorded as a method finding for the runbook.

### C5. Queries run
**WebSearch — 4 calls total** (all with "Ontario" appended per the mandate):
1. `SNAPSO Special Needs Adult Program Services Organization Brampton Ontario Ellen Mitchell Recreation Centre` → productive (address, phone, email, age floor, catchment).
2. `Mississauga stormwater charge subsidy low income seniors persons with disabilities ODSP Ontario` → productive (100% subsidy, automatic qualification, Dec 31 deadline, and the correct live URL).
3. `Brampton snow removal financial assistance program disability $300 corner lot application Ontario` → productive (confirmed caps still live, surfaced the July 31 2026 reimbursement deadline and the correct page path).
4. *(the SNAPSO query above doubled as the provider verification)* — one further search was budgeted but not needed.
**WebFetch — 11 calls:** caledon.ca age-friendly page (LOADED-OK, highest-yield single fetch of the run) · caledon.ca/en/living-here/outdoor-maintenance-assistance-program.aspx (404) · snapso.ca (LOADED-OK) · brampton.ca snow removal, correct path (LOADED-OK) · brampton.ca snow removal, two guessed paths (404, 404) · mississauga.ca tax-assistance index (LOADED-OK, no detail) · mississauga.ca tax-rebate-for-residents-with-low-income (LOADED-OK) · mississauga.ca outdoor-maintenance, guessed path (404) · mississauga.ca outdoor-maintenance, correct path (LOADED-OK) · mississauga.ca site search (JS-only) · mississauga.ca flyer PDF (403) · caledon.library.on.ca/accessibility (LOADED-OK).
**curl probes:** 6 eScribe host probes · 54 API enumerations · 344 agenda fetches · ~55 PDF fetches · 3 caledon.ca and 3 mississauga.ca URL-status probes.

**I ran out of search: no**

### C6. Verified absences, with method
1. **No accessible taxis are licensed in Caledon** — method: the Town's own licensing staff said so in a presentation to its Accessibility Advisory Committee on 2025-09-29 (DocumentId 51160). Not an inference.
2. **Brampton has no citywide windrow clearing** — method: two staff reports (2024-11-13, 2025-05-21) put it to public consultation, found minority support against a $19.6M/yr cost, and were received for information with no implementing recommendation.
3. **Mississauga's tax deferral and City tax credit programs no longer exist** — method: stated as replaced in 2010 in a 2026 Treasurer's report (DocumentId 84230).
4. **Mississauga's Accessible Transportation Subcommittee held no meetings 2024–2026** — method: API returned TotalCount=0 for all three years while the type remains listed. (Not the same as "abolished" — see §(d).)
5. **Brampton has no standalone Budget Committee, Transit Advisory Committee or Age-Friendly Advisory Committee activity 2024–2026** — method: API TotalCount=0 across all three years for each.
6. **Caledon's eScribe library-board record contains no disability-service content** — method: all 15 board agendas 2024–2026 pulled and keyword-scanned; zero hits; the agendas themselves state the substantive reports live on the Library's website.
7. **The recreation-desk program family never appears in council records** — method: the zero-hit keyword block in §C4 across all 344 documents.

### C7. Method note / correction to the brief
The brief instructed "APPEND 'Ontario' TO EVERY SINGLE WEB SEARCH" — complied with on all 4 searches. Worth noting that the namesake risk was real and did surface: the Brampton snow-removal search returned a Crested Butte, Colorado snow-removal assistance program and an Edmonton pilot in the same result set, either of which would have been a plausible-looking false positive without the Ontario anchor.

---

## (d) BROWSER-NEEDED

1. **URL:** `https://pub-mississauga.escribemeetings.com/FileStream.ashx?DocumentId=86680`
   **Question:** This is "City of Mississauga Letter Accessible Taxi Concern (1).pdf", tabled at the Mississauga Accessibility Advisory Committee in 2026. It is a scanned image (1.75 MB, ~0 extractable characters). **What does the letter say about accessible taxi availability in Mississauga — is it reporting a shortage, a service withdrawal, or a licensing change?** Caledon's parallel document (§A3) proved that no accessible taxis are licensed there at all; if Mississauga is reporting a similar problem, that is a significant routing fact for a large city.

2. **URL:** `https://pub-mississauga.escribemeetings.com/FileStream.ashx?DocumentId=88287`
   **Question:** Mississauga's "2025 Accessibility Annual Status Update" — the standalone copy is image-based (1.24 MB, 1,599 chars extracted). **Does it name any resident-facing program, subsidy or service that is new, changed or ending in 2025–2026?** (I read the Appendix-2 version, DocumentId 88281, which extracted cleanly and yielded only the Sunflower expansion — this is a completeness double-check, low expected yield.)

3. **URL:** `https://www.mississauga.ca/wp-content/uploads/2026/04/01105259/Senior-Financial-Assistance-Digital-Flyer.pdf`
   **Question:** WebFetch gets **403** on mississauga.ca `/wp-content/uploads/` assets. The document is titled "FINANCIAL ASSISTANCE FOR OLDER ADULTS **As of August 2025**". **Which programs does this flyer enumerate, and does any of them carry a disability stream that is not on our list?** It is a City-published, dated, one-page enumeration of Mississauga's whole assistance stack — the single most efficient completeness check available for that municipality.

4. **URL:** `https://www.snapso.ca/` (and its Programs / Registration pages, plus `https://www.facebook.com/snapsoatellenmitchell/`)
   **Question:** SNAPSO's day program is described as "fee-based" but **no fee is published anywhere I could reach. What does the adult day program cost, what are the intake steps, is there a waitlist, and is Passport funding accepted as payment?** The Passport question is the decisive one — it determines whether this is reachable for a family, and SNAPSO is exactly the kind of provider Passport money is meant to buy.

5. **URL:** `https://hopeendoors.ca/` and `https://www.concordinthecity.ca/` (exact domains unverified — find them)
   **Question:** Both were named by City of Brampton staff after a formal consultation (DocumentId 109191) — **Hope Endoors** as a "day program ... for families with loved ones transitioning out of youth services/high school to adult services", and **Concord in the City** as serving "people with intellectual disabilities in Etobicoke and Brampton". **For each: exact catchment, age range, eligibility wording, cost, intake process, and published contact.** Hope Endoors sits precisely on the 18-transition job-to-be-done and neither appears in our carried list.

6. **URL:** `https://pub-mississauga.escribemeetings.com/` → Accessibility Advisory Committee / **Accessible Transportation Subcommittee**
   **Question:** The Accessible Transportation Subcommittee is still listed as a meeting type but returned **TotalCount=0 for 2024, 2025 and 2026**. **Was it formally dissolved, merged into the AAC, or is it simply dormant?** Worth 5 minutes because if it was dissolved, accessible-transit consultation in Mississauga now runs through a different body and any contact we carry for it is dead. Check pre-2024 years and the AAC's terms of reference.

7. **URL:** `https://www.caledon.ca/en/town-services/age-friendly-caledon.aspx` (re-check, seasonally)
   **Question:** **Is the 2026 OMAP intake still open, or has it closed at the raised $250,000 cap?** Per §B1 the program committed 98% of its original budget in six weeks and reopened 2026-03-31 with $50,000 more; staff expect to seek a higher base in the 2027 budget. **This page needs re-checking every quarter and every January** — it is the most volatile fact in this whole report.

8. **URL:** Brampton `brampton.ca/accessibility`
   **Question:** **Has the 2027–2031 Multi-Year Accessibility Plan been published yet, and does the consultation that closed in Q2 2026 appear to have produced any new resident-facing commitment?** The 2022–2026 plan expires 2026-12-31, so this is a hard-dated freshness trigger for every Brampton accessibility row we carry.

