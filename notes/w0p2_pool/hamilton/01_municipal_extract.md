# Hamilton W0P2 — STRUCTURED EXTRACT of the 01-MUNICIPAL modality

Source files (all read in full, on disk, no web access):
- `notes/w0p2_pool/hamilton/01_municipal.md` — finder 01's candidate blocks
- `notes/w0p2_pool/hamilton/01_municipal_hunt.md` — finder 01's hunt record (sitemap enumeration + the User-Agent finding)
- `notes/w0p2_pool/hamilton/00_browser_orchestrator.md` — the ORCHESTRATOR's own browser pass over 34 hamilton.ca pages (§A, §B1–§B42, §C). **This is a municipal-modality source and its content is carried here, attributed as such.**
- `notes/w0p2_pool/hamilton/00_corrections.md` — C1–C12 plus the "flagged and not yet a correction" tail

`ALREADY_CARRIED` is judged against `notes/w0p2_pool/00_inventory_hamilton.md` and nothing else.

**No cross-family dedup was attempted.** Records here may also appear in the 02 / 03 / 04 extracts.
Where they do, that is independent rediscovery — a confidence signal, not a defect.

Two conventions used throughout, stated so a verifier can re-derive them:
1. **Corrections** (`KIND: correction`) carry `00_corrections.md`'s own confidence statement about
   whether the correction applies to **US** verbatim in `FINDER_CONFIDENCE`, and are dispositioned
   `DEPTH` because every one of them lands on a row the inventory already carries. The Toronto run
   measured that roughly 1 in 3 flagged corrections turned out not to apply, so `FINDER_CONFIDENCE`
   is the field to read before editing `data/`.
2. **`SHIP` is applied strictly.** Several records meet five of the six tests and fail only
   "dated evidence of operation" because the source recorded no Date modified and no year-stamped
   figure. Those are `NEEDS-VERIFICATION` with the missing test named in `RATIONALE`; one page
   re-read converts each of them.

---

### 1. Hidden Disabilities Sunflower on HSR
KIND: program
CATCHMENT: HSR service area — City of Hamilton. Items picked up at HSR Customer Service, Hamilton GO Centre, 36 Hunter Street East, Hamilton.
DISABILITY_HOOK: "The Sunflower on HSR will help you feel supported when using transit if you live with a non-visible disability. A non-visible disability can include, but is not limited to, autism, anxiety, chronic pain, hearing or vision loss, dementia, epilepsy, learning difficulties, and mental health conditions." / "If you have a non-visible disability and would benefit from extra support when travelling, get your Sunflower lanyard or wristband by visiting HSR Customer Service." / "You do not need to explain your disability to wear the Sunflower."
AGES: none published — no age limit stated.
COST: No fee stated for the lanyard or wristband. Explicit limit: "The Sunflower program is not a fare program and regular HSR fares still apply."
ROUTE: No application. Walk in to HSR Customer Service at Hamilton GO Centre, 36 Hunter Street East, and ask for a lanyard or wristband. No proof of disability required.
URLS: https://www.hamilton.ca/home-neighbourhood/hsr/riding-hsr/hidden-disabilities-sunflower-hsr — LOADED-OK (curl+Chrome UA, and independently in the browser) · https://www.hamilton.ca/home-neighbourhood/hsr/riding-hsr — LOADED-OK · https://hdsunflower.com/ — not fetched (cited by the City only)
CONTACT: 905-528-4200; hsr@hamilton.ca (email is Cloudflare-obfuscated in the raw HTML — the browser pass read it); 36 Hunter Street East, Hamilton.
CURRENCY_EVIDENCE: page "Date modified January 02, 2026"; described as live ("HSR is proud to support…") with a current pickup location.
FINDER_CONFIDENCE: high (finder 01: "high"; browser pass marked it "NEW · SHIPPABLE")
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: All six tests met. Distinct from the carried `prog_hsr_support_person` (support-person ID card) and from Fare Assist. Found independently by both sources.
SOURCE_SECTION: 01_municipal.md — "Hidden Disabilities Sunflower on HSR" · 00_browser_orchestrator.md — §B5

---

### 2. Property Tax Deferral — TWO separate programmes, not one
KIND: correction
CATCHMENT: Owners of residential property in the City of Hamilton; principal residence; owned ≥1 year before application.
DISABILITY_HOOK: identical on both deferrals — "are at least 65 years of age prior to January 1, 2026 (born 1960 or earlier), OR are in receipt of assistance paid under the Ontario Disability Support Program (ODSP), a disability paid under the Guaranteed Income Supplement (GIS) or an amount paid under the CPP disability benefit."
AGES: no age floor on the disability route (65+ is the alternative branch). In-scope for 0–65.
COST: **Deferral of tax INCREASE** — defers only the annual increase; "not subject to interest"; no application fee; annual application; special lien on Tax Certificates; cumulative deferrals capped at 40% of assessed value; prior-year taxes paid in full. **FULL deferral of tax** — defers the total levy; subject to interest compounded annually, **2026 rate 4.45%**; non-refundable application fee **$200 + HST**, annual renewal **$100 + HST**; income test counts "applicant, spouse and all other registered owners". Both: combined income **$44,568 or less**, line 15000 of the CRA **2025** Notice of Assessment (T1032 adjustment if pension income was split).
ROUTE: PDF form by mail to City of Hamilton, Corporate Services Department, Tax Section, 71 Main Street West, 1st Floor, PO Box 2040 STN LCD 1, Hamilton ON L8N 0A3 — or in person at City Hall or a Municipal Service Centre. "The City of Hamilton will no longer be accepting emailed applications at this time." A person with Power of Attorney may sign. **Deadlines differ: tax-increase deferral — up to and including the last business day of February of the following year; full deferral — up to and including the last day of September of the current year.**
URLS: https://www.hamilton.ca/home-neighbourhood/property-taxes/property-tax-billing/tax-assistance-programs — LOADED-OK (both sources) · https://www.hamilton.ca/sites/default/files/2026-06/taxes-deferral-of-tax-increase-application-2026.pdf — not fetched · https://www.hamilton.ca/sites/default/files/2026-03/propertytaxes-full-deferral-of-tax-application-2026.pdf — not fetched · https://www.hamilton.ca/city-council/contact-us/municipal-service-centres — LOADED-OK
CONTACT: 905-546-2489; tax@hamilton.ca; fax 905-546-2449.
CURRENCY_EVIDENCE: page "Date modified June 11, 2026"; 2026 figures throughout ($44,568 · 4.45% · $505,694); application PDFs in 2026-03 and 2026-06 upload directories.
FINDER_CONFIDENCE: C2 verbatim — "HIGH that the row needs the two-programme split, the $44,568 figure and the February deadline. MEDIUM that our row is currently wrong rather than merely thin — a build session should diff before editing." Finder 01: high.
ALREADY_CARRIED: yes — `prog_hamilton_property_tax_deferral` ("Property Tax Deferral for Low-Income Seniors and Persons with Disabilities")
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: One carried row conflates two programmes with materially different terms (free and interest-free vs $200 + 4.45% compounding) and **different deadlines**. Choosing between them is a real financial decision; the September vs February deadline split is the operational trap.
SOURCE_SECTION: 01_municipal.md — "Property tax relief — TWO SEPARATE DEFERRAL PROGRAMS" · 00_browser_orchestrator.md — §B4 · 00_corrections.md — C2

---

### 3. Seniors Tax Rebate ($241) + Seniors Utility Rebate ($175)
KIND: program
CATCHMENT: City of Hamilton residential property owners.
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — and the absence is the point. The source states eligibility is **65+ only**, with the same $44,568 income test and an assessed value at or below **$505,694**. Finder 01: "**No ODSP/CPP-D branch.**" Unlike the two deferrals, there is no disability route at all.
AGES: 65+ only.
COST: $241 tax rebate + $175 utility rebate.
ROUTE: Same tax-assistance application channel; deadline the last business day of February of the following year.
URLS: https://www.hamilton.ca/home-neighbourhood/property-taxes/property-tax-billing/tax-assistance-programs — LOADED-OK
CONTACT: 905-546-2489; tax@hamilton.ca
CURRENCY_EVIDENCE: page "Date modified June 11, 2026"; 2026 figures ($241 · $175 · $505,694).
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Kept, not dropped, because it sits on the same page as the two in-scope deferrals and a build session will meet it. 65+ with no disability branch puts it outside the V1 population (≤65). Its value here is negative knowledge: do not let it be read as a disability benefit.
SOURCE_SECTION: 01_municipal.md — "Property tax relief" block, third programme

---

### 4. Compassionate Appeal for extreme sickness (property tax reduction)
KIND: program
CATCHMENT: City of Hamilton property taxpayers.
DISABILITY_HOOK: "Compassionate appeals are for people who wish to receive a tax reduction due to extreme sickness or poverty." / "If your compassionate appeal is due to extreme sickness, have your doctor complete the Attending Physician's Statement and mail it with a Financial Statement." The physician-certified sickness route is the disability-relevant branch; **the page does not define "extreme sickness"** and does not name disability, ODSP or any disability benefit.
AGES: none published.
COST: No fee stated. Value = whatever reduction the Assessment Review Board grants; not quantified on the page.
ROUTE: Attending Physician's Statement (PDF) + Financial Statement (PDF) mailed to City of Hamilton, Corporate Services Department, Taxation Section, PRIVATE AND CONFIDENTIAL, Attention: Appeals Officer, 71 Main St West, 1st Floor, Hamilton ON L8P 4Y5. Deadline: last business day of February of the year following the year under appeal. The **Assessment Review Board** decides at a hearing; ARB mails a Notice of Hearing; hearings held once a year, usually April; you or a representative must attend and bring your current income tax return.
URLS: https://www.hamilton.ca/home-neighbourhood/property-taxes/property-tax-billing/tax-assistance-programs — LOADED-OK · https://www.hamilton.ca/sites/default/files/2023-01/taxes_compassionate-appeal-doctor-form-2022.pdf — linked, not fetched · https://www.hamilton.ca/sites/default/files/2023-01/taxes_compassionate-appeal-financial-statement-application-2022.pdf — linked, not fetched
CONTACT: 905-546-2489; fax 905-546-2449.
CURRENCY_EVIDENCE: described on a page "Date modified June 11, 2026"; **but both forms are the 2022 editions, uploaded 2023-01.**
FINDER_CONFIDENCE: medium-high — "Live on a current page, but it is a discretionary ARB outcome with no published value, and the forms are 4 years old."
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: The eligibility prose is quoted but names "extreme sickness", not disability — an undefined discretionary test decided by a third-party tribunal, with no published value and stale forms. Fails the quoted-in-population-eligibility test and the value is unquantifiable.
SOURCE_SECTION: 01_municipal.md — "Compassionate Appeal for extreme sickness"

---

### 5. HSR Affordable Transit Pass (OW) and Temporary Transit Fare Special Program (PMD / CNIB) — BOTH SUSPENDED 2026-01-01
KIND: absence
CATCHMENT: City of Hamilton.
DISABILITY_HOOK: the discontinuation prose itself, quoted verbatim from the live Fare Assist page — "The Fare Assist program will be permanent effective January 1, 2026, and two other programs will be suspended: the Affordable Transit Pass for Ontario Works recipients and the **Temporary Transit Fare Special Program for persons who use a personal mobility device (PMD), such as a wheelchair, scooter, walker, and CNIB cardholders**."
AGES: n/a
COST: Loss of entitlement, not a rename. The replacement (Fare Assist, 50% single-ride) is **income-tested**, so a wheelchair, scooter or walker user or CNIB cardholder **above** the Low-Income Measure who previously qualified on disability grounds alone now qualifies for nothing.
ROUTE: n/a — route people to Fare Assist (record 6).
URLS: https://www.hamilton.ca/home-neighbourhood/hsr/fares/hsr-fare-assist — LOADED-OK
CONTACT: Special Supports Program 905-546-2590; HSR 905-528-4200.
CURRENCY_EVIDENCE: stated on the current live Fare Assist page — "Effective January 1, 2026, save 50% on your transit fare with Fare Assist"; "permanent effective January 1, 2026".
FINDER_CONFIDENCE: "high that both programs are suspended (the City states it in its own words on the live page). Medium on whether 'suspended' ever becomes 'reinstated' — the word used is *suspended*, not *cancelled*."
ALREADY_CARRIED: no — neither suspended programme is in the inventory, so there is no stale row to delete
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: METHOD that established the absence — the City's own successor page states the suspension in its own words, on a live, currently-dated page (not an inference from a 404). This is load-bearing NEGATIVE knowledge: a caregiver, a 211 record or an older directory may still be pointing families at the PMD/CNIB fare programme, and the disability-only route to a fare discount is gone.
SOURCE_SECTION: 01_municipal.md — "⚠ TWO HSR DISABILITY/OW FARE PROGRAMS SUSPENDED effective 2026-01-01"

---

### 6. HSR Fare Assist — materially changed 2026-01-01
KIND: correction
CATCHMENT: "Hamilton residents."
DISABILITY_HOOK: "This includes individuals and families with employment income, as well as those receiving support payments such as Ontario Works (OW), the **Ontario Disability Support Program (ODSP), the Canada Pension Plan disability benefit (CPP Disability)**, Employment Insurance (EI), or the payments from Workplace Safety and Insurance Board (WSIB)." / "Hamilton residents who are recipients of Ontario Works, the Ontario Disability Support Program (ODSP) OR whose Total Household Net Income Amount is less than the amounts below, can apply for themselves and their family." Documentation shortcut: "OW/ODSP Applicants: No income documentation needed" on renewal; "OW/ODSP Applicants: Provide Member ID" on first application.
AGES: household-wide — "The discount applies to all eligible members of the household, including a spouse and children ages 13-17. Children 12-and-under ride free with PRESTO."
COST: **50% off single-ride PRESTO fares, permanent as of 2026-01-01.** Does **NOT** apply to monthly or annual passes. **Does apply to DARTS** — "The discount applies to both conventional and accessible transit. This means it also applies to trips taken on DARTS vehicles." Fare capping: "riders will not be charged an additional fare after 11 paid PRESTO trips in the same week (Monday 12:01 AM to Sunday 11:59 PM)." Approval lasts one year; re-apply annually. LIM thresholds (after-tax): 1 $30,255 · 2 $42,787 · 3 $52,403 · 4 $60,510 · 5 $67,652 · 6 $74,109 · 7 $80,047 · 8 $85,574 · 9 $90,765 · 10 $95,675 (the page prints "$74.109" for 6 — an obvious typo). Estimated reach "approximately 88,000 Hamiltonians."
ROUTE: Online through the **Hamilton Special Supports Program application portal** — create an account, "Submit a New Application", attach photo ID showing current address; OW/ODSP give a Member ID, everyone else attaches a current Notice of Assessment for every family member. Approval arrives as a **voucher code by email**, redeemed against a PRESTO card at prestocard.ca or in the PRESTO app. **Each approved family member needs their own PRESTO card.** Paper route: Fare Assist PDF application, or call 905-546-2590 to be mailed one.
URLS: https://www.hamilton.ca/home-neighbourhood/hsr/fares/hsr-fare-assist — LOADED-OK · Fare Assist PDF application — linked, not fetched · www.hamilton.ca/PRESTO and Hamilton.ca/HSRFares — vanity paths cited on the page, not fetched
CONTACT: Special Supports Program 905-546-2590; HSR 905-528-4200. The approval sender address must be safelisted (address Cloudflare-obfuscated in raw HTML).
CURRENCY_EVIDENCE: "Effective January 1, 2026"; "permanent effective January 1, 2026"; current LIM table.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes — `prog_hsr_fare_assist`
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: The carried row predates the 2026-01-01 change. The discount rate, the permanence, the single-ride-only limit, the DARTS applicability, the PRESTO-voucher mechanic and the Special Supports administration are all likely stale or absent. The DARTS stacking and the "not on passes" limit are the two facts most likely to change an answer.
SOURCE_SECTION: 01_municipal.md — "HSR Fare Assist — MATERIALLY CHANGED 2026-01-01"

---

### 7. Trans-Cab (shared-ride taxi extension of HSR into Glanbrook and Stoney Creek)
KIND: program
CATCHMENT: "This service is offered in parts of **Glanbrook and Stoney Creek** where buses do not currently provide service." The West Glanbrook Service Zone is defined by a published street-by-street table with address ranges; transfer points are Mountain Transit Centre (2200 Upper James Street) for Routes 20 A Line and 27 Upper James, and Garth Street at Rymal Road West (southeast corner) for Routes 35 College and 44 Rymal. "If your street name does not appear in the table below, you are not within the HSR West Glanbrook Trans-Cab Service Zone."
DISABILITY_HOOK: "**Trans-Cab service is fully accessible to customers who use wheelchairs, scooters or other mobility devices.** Tell the bus driver that you need a regular sedan taxi if you cannot climb into a minivan taxi. The bus driver will pass this message to the taxi operator. When you call Blue Line Taxi to request a Trans-Cab pick-up, tell them that you need wheelchair accessible taxi service. Call 24 hours before, if possible."
AGES: none published.
COST: Regular HSR fare (or PRESTO) **plus a 50¢ premium**. No separate registration.
ROUTE: No application. Outbound from the zone: call Blue Line Taxi 905-525-2583 and ask for a Trans-Cab pick-up, pay fare + 50¢, get a Trans-Cab coupon, insert it in the farebox on the bus. Inbound: tell the HSR Operator you need Trans-Cab, pay fare + 50¢, ask for a transfer, and a cab meets the bus at the transfer point. Hours: Mon–Fri 4:30 am–2 am (except statutory holidays); Sat 4:30 am–1 am; Sun/holidays 4:30 am–12 am.
URLS: https://www.hamilton.ca/home-neighbourhood/hsr/schedule-route-tools/trans-cab — LOADED-OK
CONTACT: Blue Line Taxi 905-525-2583; HSR 905-528-4200.
CURRENCY_EVIDENCE: no Date modified recorded. The source records current route numbers, named transfer points, a live street-zone table rendered in the page HTML, published service hours and a published fare premium.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Meets five of the six tests — verifiable entity, live URL, an unusually well-documented catchment, quoted in-population accessibility eligibility, and two verifiable phone numbers. Fails only "dated evidence of operation": no Date modified and no year-stamped figure was recorded. One page re-read for the Date modified converts this to SHIP. Substantively it answers the brief's "rural transit into Glanbrook" question directly.
SOURCE_SECTION: 01_municipal.md — "Trans-Cab"

---

### 8. HSR myRide On-Demand (Waterdown / Flamborough)
KIND: program
CATCHMENT: Waterdown, in the former Town of Flamborough, where there is no fixed route; connects to Route 18 Waterdown Mountaineer, which runs to Aldershot GO and Burlington Transit every 30 minutes, seven days a week.
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE. The only disability-adjacent text in the source is a phone-booking instruction: the caller must state "if any of the passengers will be travelling using a wheeled mobility device (wheelchair or scooter)". Finder 01: "It is a general-population service, not a disability program."
AGES: none published.
COST: Regular HSR fare (so Fare Assist's 50% applies).
ROUTE: No registration. Book in the HSR myRide On-Demand app, or call 905-546-2489; a customer care rep calls back within one business day, Mon–Fri 8 am–4 pm. Trips bookable in real time and up to 48 hours ahead, with a guaranteed 15-minute window. Hours: 5 am–1 am weekdays, 6 am–1 am Saturdays, 6 am–midnight Sundays.
URLS: https://www.hamilton.ca/home-neighbourhood/hsr/schedule-route-tools/hsr-myride-demand — LOADED-OK
CONTACT: 905-546-2489 (booking); 905-528-4200 option 2 (feedback); Transit Division, 2200 Upper James, Mount Hope ON L0R 1W0.
CURRENCY_EVIDENCE: a "Map effective until August 30, 2025 / New map effective August 31, 2025" notice and a current stop list — maintained, but the newest dated content is 2024–2025, not 2026.
FINDER_CONFIDENCE: "high that it runs; **low** that it belongs as a disability row."
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Kept, not dropped. Per the disability-relevance inclusion rule a general-population transit service with no disability gate is routing knowledge, not a row. It is recorded here because the brief asked specifically about rural transit into Flamborough and a future sweep would otherwise re-hunt it.
SOURCE_SECTION: 01_municipal.md — "HSR myRide On-Demand"

---

### 9. MTO Accessible Parking Permit — Hamilton municipal payment and time-limit exemptions
KIND: program
CATCHMENT: City of Hamilton operated municipal car parks and on-street paid parking.
DISABILITY_HOOK: "Only vehicles displaying a valid MTO Accessible Parking Permit are authorized to park in designated accessible parking spaces." Every exemption below is conditioned on "Vehicles displaying a valid MTO Accessible Parking Permit."
AGES: none published (tied to the provincial permit).
COST: **Municipal car parks:** "exempt from payment in City of Hamilton operated municipal car parks for up to the posted time limit or a maximum of 8 hours, whichever is less. This exemption does not apply to Municipal Car Park 37 (Summers Lane Parking Garage), located at 80 Main Street West." **On-street paid parking:** "exempt from payment at on street parking meters and payment machines up to a maximum of three hours." **On-street time-limit permit (1, 2 or 3 hour):** "exempt from the posted time limit up to a maximum of 12-hours." **The limit:** "Regardless of Accessible Permit status, all vehicles are subject to posted and unposted parking prohibitions in the City of Hamilton including at on-street parking meters where a rush hour restriction is in effect." Also: "Obstructing access aisles adjacent to accessible parking spaces is prohibited, even for vehicles with a valid MTO Accessible Parking Permit." Starting fine for misuse or aisle obstruction: **$350**.
ROUTE: No municipal application — the exemption follows the provincial MTO permit. To report misuse, call Parking Enforcement 905-540-6000.
URLS: https://www.hamilton.ca/home-neighbourhood/getting-around/parking/mto-accessible-parking-permit-exemptions-hamilton — LOADED-OK (both sources) · https://www.hamilton.ca/home-neighbourhood/getting-around/parking — LOADED-OK
CONTACT: Parking Enforcement 905-540-6000.
CURRENCY_EVIDENCE: page "Date modified December 16, 2025."
FINDER_CONFIDENCE: high (finder 01: "high"; browser pass: "NEW · SHIPPABLE · real money")
ALREADY_CARRIED: no — the carried `prog_hamilton_accessible_parking_permit` is a different programme (a reserved on-street space near a residence)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: All six tests met, found independently by both sources. This is quantified municipal money layered on a provincial permit — 8 hours free in city car parks, 3 hours free at meters, 12 hours on a time-limit permit — with a named exception (Car Park 37) that a family would otherwise be ticketed for.
SOURCE_SECTION: 01_municipal.md — "MTO Accessible Parking Permit — Hamilton municipal payment and time-limit exemptions" · 00_browser_orchestrator.md — §B31

---

### 10. Emergency Repair Program (ERP)
KIND: program
CATCHMENT: "You must own a home in Hamilton that is their sole and principal residence."
DISABILITY_HOOK: "The Emergency Repair Program (ERP) is open to Ontario Works (OW) and **Ontario Disability Support Program (ODSP) homeowners** to fund serious and urgent repairs…" and "You must be current recipients of Ontario Works (OW) or Ontario Disability Support Program (ODSP)." A hard ODSP-recipient gate, not an income test.
AGES: none published (adult homeowners).
COST: "provided in the form of a **grant up to the amount of $5,000**" — not a loan. "Funding for the program is limited and applications will be reviewed on a 'first come, first serve basis' until funding is exhausted." Other eligibility: MPAC assessment **at or below $330,000**; confirmed home insurance with all insurance and funding sources exhausted first; property registered in your name; mortgage, property taxes and utilities up to date. **THE TRAP:** eligible repairs include "accessibility (repairs to existing accessibility modifications only)" while ineligible repairs explicitly include "accessibility modifications". ERP will fix a broken ramp or lift but will not build a new one — a new modification routes to Person with Disabilities Ontario Renovates (record 11). Other ineligibles: energy-efficiency work, aesthetics, additions/secondary suites, preventative maintenance, new foundation, work done before approval, a new furnace unless the City agrees the existing one is unsafe, insulation materials, any cost over $5,000.
ROUTE: Application through Housing Services; two written quotes from licensed, unrelated contractors; all work by a City-licensed contractor; incomplete applications are not considered; do not start work before approval.
URLS: https://www.hamilton.ca/people-programs/housing-shelter/housing-supports/emergency-repair-program — LOADED-OK (both sources)
CONTACT: Housing Loans Officer **905-546-2424 ext. 2758**; Housing Services Division, 350 King Street East, Suite 110, Hamilton ON L8N 3Y3, ATTENTION: Loans Officer. (Finder 01 flagged the contact as Cloudflare-obfuscated and incomplete; **the browser pass resolved it** — this is the merge paying for itself.)
CURRENCY_EVIDENCE: no Date modified recorded. Live page under the current Housing Supports index alongside carried programmes; current dollar figures ($5,000 grant, $330,000 MPAC ceiling).
FINDER_CONFIDENCE: finder 01 "high on the program and its terms; medium on the contact block (obfuscated)" — the browser pass resolves the contact. C7: "HIGH. ERP is a new row."
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Meets five of six tests — entity, live URL, catchment, a hard quoted ODSP eligibility gate, and a verified phone plus mailing address. Fails only "dated evidence of operation": neither source recorded a Date modified. One page re-read converts to SHIP. The eligible-vs-ineligible accessibility split against Ontario Renovates is the single most answer-changing fact in the record.
SOURCE_SECTION: 01_municipal.md — "Emergency Repair Program (ERP)" · 00_browser_orchestrator.md — §B14 · 00_corrections.md — C7

---

### 11. Person with Disabilities Ontario Renovates
KIND: depth
CATCHMENT: Low-income households in Hamilton; applicant must own and occupy the home as sole and principal residence.
DISABILITY_HOOK: "The **Person with Disabilities Ontario Renovates** offers financial assistance to low income households occupied by **persons with disabilities who require special modifications to improve accessibility to their residence**."
AGES: none published.
COST: "Assistance is provided as a **10 year forgivable loan up to a maximum of $25,000**… If the homeowner remains in the home as their sole and principal residence for the 10 year forgivable loan period, and complies with all program requirements during the term, the loan is interest free and payment free and is completely forgiven after 10 years." If the homeowner stops occupying the home, **10% is forgiven per year and the pro-rated balance is repayable**; full repayment if false information was given or funds misused. Eligibility numbers: "maximum total household **gross** annual income at or below **$60,000**"; "the assessed value of the home must not exceed **$300,000**"; mortgage, property taxes and home insurance paid up with no arrears. Eligible accessibility work, named: "permanent installations of ramps, handrails, chair and bath lifts, height adjustments to countertops, cues for doorbells/fire alarms." Timing rules: "Any work started prior to the **registration of the Loan Agreement on title** is not eligible"; "Work must **begin within 45 days** of date the Loan Agreement is registered on title and be **completed within 120 days of commencement**."
ROUTE: Housing Loans Officer; approved applicants sign a Loan Agreement registered on title; legal and registration costs may be an eligible cost.
URLS: https://www.hamilton.ca/people-programs/housing-shelter/housing-supports/ontario-renovates-programs — LOADED-OK (both sources)
CONTACT: 905-546-2424 ext. 2758.
CURRENCY_EVIDENCE: NONE RECORDED — neither source captured a Date modified. Current dollar figures ($25,000 / $60,000 / $300,000) are published on the page.
FINDER_CONFIDENCE: high (finder 01: "high"; C7: "HIGH … the Ontario Renovates figures are DEPTH")
ALREADY_CARRIED: yes — `prog_hamilton_ontario_renovates_pwd`
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: The dollar caps, the income and assessment thresholds, the forgiveness mechanics and the 45/120-day construction clock are the depth most likely missing from the carried row. Note the two housing programmes use **different property-value ceilings** — Ontario Renovates $300,000 (assessed value) vs Emergency Repair $330,000 (MPAC) — same officer, same phone number.
SOURCE_SECTION: 01_municipal.md — "Person with Disabilities Ontario Renovates — DEPTH on a carried row" · 00_browser_orchestrator.md — §B19 · 00_corrections.md — C7

---

### 12. Homeowner Ontario Renovates (the second stream on the same page)
KIND: program
CATCHMENT: Low-income households in Hamilton who own and occupy substandard housing.
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE. The source says only — "The **Homeowner Ontario Renovates** offers financial assistance to low-income households who own and occupy substandard housing to enable them to repair their dwellings to a minimum level of health and safety." Repair categories are Structural, Electrical, Plumbing, Heating, Fire Safety. No disability route.
AGES: none published.
COST: Same 10-year forgivable-loan mechanics as record 11 (up to $25,000; income ≤ $60,000; assessed value ≤ $300,000).
ROUTE: Housing Loans Officer 905-546-2424 ext. 2758.
URLS: https://www.hamilton.ca/people-programs/housing-shelter/housing-supports/ontario-renovates-programs — LOADED-OK
CONTACT: 905-546-2424 ext. 2758.
CURRENCY_EVIDENCE: NONE RECORDED.
FINDER_CONFIDENCE: high that the stream exists (quoted from the page)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Generic low-income home repair with no disability hook — routing knowledge, not a row, under the disability-relevance inclusion rule. Recorded so a future sweep does not re-hunt it and so the build session does not confuse the two streams that share one page, one officer and one phone number.
SOURCE_SECTION: 00_browser_orchestrator.md — §B19

---

### 13. Child Care Services Referral — the special-needs route into subsidized child care
KIND: intake_routing
CATCHMENT: City of Hamilton (the CMSM's child care service system).
DISABILITY_HOOK: "A child care services referral is required if: **If child care is required due to the special needs of a child** or **If the parent/guardian is unable to care for the child due to illness or disability** or There is a high-risk family situation." And: "Referrals must be submitted for review by the **therapeutic coordinators** to determine eligibility **prior to an application for child care fee subsidy being completed**."
AGES: child care ages; not separately stated on the page.
COST: The referral is the gate to a fee subsidy; no separate fee.
ROUTE: The family does **not** self-refer — "The referral must be completed by one of these approved professionals", a list that includes Public Health, Shelters, **Resource Teachers**, **Support Facilitator**, Children's Aid Society workers and **Speech and Language Pathologist**. To request a referral package call 905-546-2424 ext. 7133 and give the name and fax number of the referring agent.
URLS: https://www.hamilton.ca/build-invest-grow/operating-business/child-care-licensees/child-care-fee-assistance — LOADED-OK (both sources)
CONTACT: 905-546-2424 ext. 7133 (referral packages); 905-546-4870 / childcaresubsidy@hamilton.ca (child care fee subsidy, from the browser pass).
CURRENCY_EVIDENCE: page "Date modified April 01, 2025."
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: All six tests met. It is also **a direct hit on the brief's title-vs-path trap**: this family-facing route lives at a `/build-invest-grow/operating-business/child-care-licensees/` URL — the "for businesses" tree — so a benefits-shaped or family-shaped crawl never reaches it, and it is NOT on the family-facing "Financial Support for Child Care" page. It is Hamilton's equivalent of the special-needs child-care access route.
SOURCE_SECTION: 01_municipal.md — "Child Care Services Referral" · 00_browser_orchestrator.md — §B40

---

### 14. Access to Housing waitlist — the six priority categories and the Terminal Illness stream
KIND: depth
CATCHMENT: Hamilton's centralized subsidized-housing (RGI) waiting list.
DISABILITY_HOOK: "**Terminal Illness** — For people who are terminally ill and the wait list may prevent someone from getting housing. **This is not meant for people who may be suffering from a serious chronic condition, illness or disease.**" The second sentence is the load-bearing exclusion: a chronic disabling condition does NOT qualify.
AGES: Youth Status = "a youth must be **16 or 17 years old** at time of housing application." Others: none published.
COST: Priority placement on the RGI waitlist. Published quotas: "One out of every **five** offers of housing will be made to applicants with Homeless status"; "one out of every **10**" for Newcomer; "one out of every **10**" for Youth.
ROUTE: Terminal Illness — "A physician must complete the Verification of Terminal Illness Form (PDF)" plus "A letter outlining the circumstances must be provided by a physician." Special Priority (abuse by a co-resident within the last six months) and Urgent (abuse by a non-co-resident, or a co-resident more than six months ago, legal interventions exhausted) each need a Verification Form plus a professional's letter; eligible professionals are enumerated — doctor, clergy, lawyer, guidance counsellor, registered social worker/SSW, teacher, victim services worker, shelter worker, settlement worker, law enforcement officer, community health care worker, a housing-provider manager. Homeless status qualifying routes include "about to be discharged from a care facility". Sixth category: Chronological.
URLS: https://www.hamilton.ca/people-programs/housing-shelter/housing-services/priority-applications — LOADED-OK (both sources) · Verification of Terminal Illness Form (PDF, 184.35 KB) — linked, not fetched
CONTACT: Access to Housing — 905-546-2424 ext. 3708, accesstohousing@hamilton.ca, First Place, 350 King St East Suite 110, Hamilton ON L8N 3Y3, fax 905-546-2809 (from §B36; the contact block on the priority page itself is Cloudflare-obfuscated).
CURRENCY_EVIDENCE: page "Date modified February 21, 2024" — **the oldest date on any housing page read in this sweep.** Flag for re-verification.
FINDER_CONFIDENCE: "medium-high. The categories and quotas are stated plainly, but the page is over two years stale."
ALREADY_CARRIED: yes (partly) — `prog_hamilton_access_to_housing` carries the registry; the priority categories, the offer ratios and the terminal-illness/chronic-condition distinction are not carried
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: The offer ratios (1 in 5, 1 in 10) let an honest answer say how much a priority is actually worth, and the terminal-illness exclusion is the title-vs-eligibility trap in its purest form. Pair with record 15.
SOURCE_SECTION: 01_municipal.md — "Housing waitlist — Terminal Illness priority category" · 00_browser_orchestrator.md — §B16 · 00_corrections.md — C9

---

### 15. VERIFIED ABSENCE — Hamilton's social housing waitlist has NO disability or medical priority category
KIND: absence
CATCHMENT: Hamilton's centralized subsidized-housing (RGI) waiting list.
DISABILITY_HOOK: the negative is established by quoted prose — the six categories are Special Priority (abuse) · Urgent (abuse) · Homeless · Newcomer · Youth (16–17) · Chronological, and the one health-based stream states "**This is not meant for people who may be suffering from a serious chronic condition, illness or disease.**"
AGES: n/a
COST: n/a
ROUTE: n/a
URLS: https://www.hamilton.ca/people-programs/housing-shelter/housing-services/priority-applications — LOADED-OK · https://www.hamilton.ca/people-programs/housing-shelter/housing-services/social-housing — LOADED-OK
CONTACT: Access to Housing 905-546-2424 ext. 3708; accesstohousing@hamilton.ca
CURRENCY_EVIDENCE: both pages "Date modified February 21, 2024" — dated, but over two years old.
FINDER_CONFIDENCE: C9 verbatim — "**Confidence: HIGH.** The 'no disability priority' fact is a NEGATIVE we should carry explicitly — families ask this constantly and the generic Ontario answer is misleadingly hopeful."
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: METHOD that established the absence — the City publishes a **closed, enumerated list** of its priority categories on its own page, read in a browser by the orchestrator and independently by finder 01; the absence is read off a complete published enumeration, not off a failed search or a 404. Combined with the "able to live independently" gate in record 16, the honest Hamilton answer to "does my son's disability move us up the list?" is **no** — materially less favourable than a generic Ontario answer.
SOURCE_SECTION: 00_browser_orchestrator.md — §B16 ("a shippable NEGATIVE fact") and §C tally item (2) · 01_municipal.md — closing note on the Terminal Illness block · 00_corrections.md — C9

---

### 16. Access to Housing / social housing eligibility — the capability gate and the asset rules
KIND: correction
CATCHMENT: City of Hamilton centralized RGI registry. "In Hamilton, there are 43 social housing providers who are responsible for 14,600 social housing units, most of which are rent-geared-to-income."
DISABILITY_HOOK: "To qualify for social housing in Hamilton, applicants must: **Be 16 years of age or older and be able to live independently**…" — an unquantified capability gate on the registry itself, and the nearest thing to a disability-eligibility statement the page contains. It gates our population rather than admitting it.
AGES: 16+
COST: "Subsidized housing is rent-geared-to-income or RGI housing which is based on **30% of a household's gross monthly income** or if the household is receiving assistance from Ontario Works or the Ontario Disability Support Program, a **social assistance rent scale** is applied."
ROUTE: Apply by mail, fax or in person to Access to Housing. "ATH is **not a landlord** and does not offer housing to applicants. They can not predict or guess when you will be housed. They do not provide emergency shelters or housing." Other criteria: every household member a Canadian Citizen, Landed Immigrant or Refugee Claimant · no deportation/departure/exclusion order · **no arrears for rent or damage to ANY social housing provider in Ontario** · if you own residential property you must **agree to sell within 180 days** after RGI starts. Provincial change carried on the page: "Effective **July 1, 2023**, a household's total net income **and or assets** must not be higher than the local limits… Our office will assess your income and assets during the annual review."
URLS: https://www.hamilton.ca/people-programs/housing-shelter/housing-services/social-housing — LOADED-OK
CONTACT: 905-546-2424 ext. 3708; accesstohousing@hamilton.ca; First Place, 350 King St East, Suite 110, Hamilton ON L8N 3Y3; fax 905-546-2809.
CURRENCY_EVIDENCE: page "Date modified February 21, 2024"; the July 1 2023 income-and-asset change is dated on the page.
FINDER_CONFIDENCE: C9 verbatim — "**Confidence: HIGH.**"
ALREADY_CARRIED: yes — `prog_hamilton_access_to_housing`
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: "Able to live independently" is a capability gate a family of an adult with a developmental disability will meet at intake and will not find in any generic Ontario answer; the 180-day property-sale rule and the province-wide arrears bar are the two other facts that decide an application.
SOURCE_SECTION: 00_browser_orchestrator.md — §B36 (and the 43-provider / 14,600-unit figure from §B26) · 00_corrections.md — C9

---

### 17. Gwen Lee Supportive Housing Community Program
KIND: program
CATCHMENT: Residents of **191 Main Street West, Hamilton** (a CityHousing Hamilton building).
DISABILITY_HOOK: "The Gwen Lee Supportive Housing Community Program, operated by St. Joseph's Healthcare, provides **24/7 support to seniors and individuals with disabilities** at 191 Main Street West." The "and individuals with disabilities" clause is not seniors-only, so it is in scope.
AGES: not published; the "individuals with disabilities" branch carries no age floor.
COST: not published.
ROUTE: **not published on this page.** Presumably via CityHousing Hamilton tenancy at that address plus a St. Joseph's referral — unresolved in the sources.
URLS: https://www.hamilton.ca/people-programs/cityhousing-hamilton/tenants/housing-support-programs — LOADED-OK
CONTACT: none given on this page.
CURRENCY_EVIDENCE: page "Date modified May 06, 2026."
FINDER_CONFIDENCE: "medium. The existence and the disability clause are firm on a current City page; the intake route, cost and ages are entirely unpublished."
ALREADY_CARRIED: no — St. Joseph's Healthcare Hamilton is carried, but only as `loc_stjoes_dual_diagnosis` (its Developmental Services / Dual Diagnosis Program)
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Quoted disability eligibility and a current dated page, but **no verifiable contact and no published intake route** — two of the six tests fail. The verification is a call to CityHousing Hamilton or St. Joseph's asking how a person gets into the programme.
SOURCE_SECTION: 01_municipal.md — "Gwen Lee Supportive Housing Community Program"

---

### 18. Red Hill Family Centre (City-operated child care centre)
KIND: program
CATCHMENT: "Serving the Hamilton area for over 40 years." City of Hamilton.
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE. What the source DOES say: "Red Hill Family Centre is a **fully inclusive** family based child care centre for children 18 months-5 years… Our qualified team of Registered Early Childhood Educators, **Resource Teachers**, **Home Management Workers** and other community professionals encourage children and families to develop to their highest potential." Inclusion is a philosophy statement plus a staffing fact; there is no stated special-needs admission stream and no disability eligibility route. The browser pass flagged it in the same terms: "**NO-EXPLICIT-DISABILITY-ELIGIBILITY** — the presence of Resource Teachers and Home Management Workers on staff is the strongest signal."
AGES: 18 months to 5 years (toddler 18–30 months at 5:1; preschool 30 months–5 years at 8:1).
COST: Licensed child care fees, CWELCC-reduced; fee subsidy applies.
ROUTE: Email the centre; intake appointment and site tour when space allows; there may be a waiting list.
URLS: https://www.hamilton.ca/people-programs/early-years-child-care/child-care-services/red-hill-family-centre — LOADED-OK (both sources)
CONTACT: 25 Mount Albion Road, Hamilton ON L8K 5S4; 905-546-2424 ext. 3084; redhill@hamilton.ca; Mon–Fri 7:30 am–5:30 pm.
CURRENCY_EVIDENCE: NONE RECORDED — no Date modified in either source. Current hours, current staffing and a live intake instruction are published.
FINDER_CONFIDENCE: "high that it exists and is City-run; **low-medium** that it is a disability row rather than a general child care centre."
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Carries the project's most-repeated failure shape in miniature — a title and a philosophy statement that imply our population while no eligibility prose admits it. Verification is a call to ext. 3084 asking whether there is a special-needs admission or resourcing stream. Browser pass proposed it as a candidate for the `family_hub` cell.
SOURCE_SECTION: 01_municipal.md — "Red Hill Family Centre" · 00_browser_orchestrator.md — §B9

---

### 19. Medical Emergency Information Program (Hamilton Paramedic Service)
KIND: program
CATCHMENT: City of Hamilton (paramedic service area).
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE. What the source DOES say, quoted in full — "The Medical Emergency Information program was introduced to help you provide paramedics and other emergency responders with quick access to your important medical information." Open to anyone; disability-*relevant* (a person who cannot speak for themselves in a crisis) but with no disability gate. The browser pass reached the same conclusion independently: "Disability hook is by USE, not by stated eligibility — **NO-ELIGIBILITY-PROSE**."
AGES: none.
COST: Free; self-serve PDF.
ROUTE: Download the Emergency Medication Information Form (PDF, 1.79 MB), print two copies, tape one in a clear plastic bag to the fridge door, tell paramedics on a 911 call that it is there.
URLS: https://www.hamilton.ca/home-neighbourhood/emergency-services/paramedics/medical-emergency-information-program — LOADED-OK (both sources)
CONTACT: none on the page.
CURRENCY_EVIDENCE: page "**Date modified July 18, 2022**" — four years stale, and the form is a 2022-era asset. Dated, but it evidences a last edit, not current operation. Browser pass note: "stale but the artefact is a static PDF form, so age is not decay."
FINDER_CONFIDENCE: "medium that it is live; high that this is the City's only self-serve emergency medical-information tool."
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: No eligibility prose and no contact — two failed tests. **This is NOT a Vulnerable Persons Registry** (see record 20b / the flagged tail): both sources say so explicitly, and conflating them would be a real error. Best home is DEPTH on a Hamilton crisis/emergency answer rather than its own row.
SOURCE_SECTION: 01_municipal.md — "Medical Emergency Information Program" · 00_browser_orchestrator.md — §B6

---

### 20. VERIFIED ABSENCE — the City of Hamilton has NO municipal "services for people with disabilities" index
KIND: absence
CATCHMENT: hamilton.ca, City-wide.
DISABILITY_HOOK: n/a — this is a structural absence, not a programme.
AGES: n/a
COST: n/a
ROUTE: n/a — the consequence is that in Hamilton the programmes are reachable ONLY through the silos they live in: Financial & Stability Supports, Housing & Shelter, HSR, Recreation, Public Health.
URLS: https://www.hamilton.ca/people-programs/inclusion-diversity-equity-accessibility/accessibility-services — LOADED-OK (browser) · /accessibility-services/accessibility (Guidelines & Policies), /multi-year (Multi-Year Accessibility Plan), /accessibility-0 (Feedback/Complaint form) — enumerated from the IA harvest, not individually fetched · https://www.hamilton.ca/search?q=… — **403** (site search blocked even from an in-page same-origin fetch)
CONTACT: n/a
CURRENCY_EVIDENCE: the accessibility-services page carries "**Date modified June 14, 2023**".
FINDER_CONFIDENCE: high — established by direct browser read of the page and its complete contents.
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: METHOD — the orchestrator opened the City's own accessibility index in a browser and enumerated its **entire** contents: Multi-Year Accessibility Plan · Accessibility Guidelines & Policies · Accessibility Feedback/Complaint Form · Barrier Free Guidelines · a related link to the Advisory Committee for Persons with Disabilities · a link to idpwd.org for Dec 3 · a 2022 ACPD Accessibility Fair. "**Not one service, benefit or program is listed on it.**" Hamilton's accessibility tree is corporate AODA compliance only. This is a **cross-area asymmetry the build must encode**: Toronto's equivalent page is a curated program index and its single most productive page; Hamilton's is useless to a caregiver. "Check your city's accessibility page" is good advice in Toronto and bad advice in Hamilton — and it means a disability-shaped crawl of hamilton.ca structurally under-recalls.
SOURCE_SECTION: 00_browser_orchestrator.md — §A2, §B1, §B42, and §C tally item (1)

---

### 21. Special Supports Program — THREE eligibility streams, not one
KIND: correction
CATCHMENT: "City residents living independently in the community" — City of Hamilton.
DISABILITY_HOOK: three streams, quoted. Programme statement: "The Special Supports Program provides a wide range of health related benefits to City residents living independently in the community to improve their quality of life, health, wellness, safety and self-sufficiency." **Stream 1 — OW or ODSP recipients:** "Discuss your needs with your case manager… A note from your doctor or registered health professional may be required." **Stream 2 — NON-recipients:** "Low income families, individuals or seniors who: Are 18 years of age and older · Are a City of Hamilton resident · **Do not receive Ontario Works (OW) or Ontario Disability Support Program (ODSP)** · Have a total family income below the current Statistics Canada Low-Income Measurement (LIM) for your family size." **Named exclusions:** "Sponsored immigrants · Those who have refugee status and covered under other programs · Those who are self-employed · Those who reside in homes for special care, hospital or in a chronic or long-term care facilities."
AGES: 18+ on the non-recipient stream; the OW/ODSP streams are not separately age-gated on the page.
COST: Free to the client. **LIM income table as published 2026-08-12:** 1 → $31,317 · 2 → $44,289 · 3 → $54,243 · 4 → $62,634 · 5 → $70,027 · 6 → $76,711 · 7 → $82,857 · 8 → $88,578 · 9 → $93,951 · 10 → $99,033. Standing rule: "Special Supports Program does not fund equipment, devices or services that have already been ordered or purchased. Do not order or purchase equipment prior to receiving funding approval."
ROUTE: **Two different application channels** — ODSP items are split between "contact your ODSP case worker" and "apply to Special Supports" (see record 22). Online: "Special Supports benefits online application" linked from the page.
URLS: https://www.hamilton.ca/people-programs/financial-stability-supports/support-programs/special-supports-program — LOADED-OK (browser)
CONTACT: 905-546-2590. Related hand-off surfaced on the page: Ontario Seniors Dental Care Program (65+) 905-546-2424 ext. 3789.
CURRENCY_EVIDENCE: page "**Date modified August 12, 2026**" — seven days before the sweep. LIM table published at that date.
FINDER_CONFIDENCE: C1 verbatim — "**Confidence it applies to us: HIGH** for the three-stream structure and the LIM table. The item lists are DEPTH, not a correction."
ALREADY_CARRIED: yes — `prog_hamilton_special_supports`
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: The carried row almost certainly presents ONE programme. It is three eligibility routes with three different item lists and two different application channels; sending a family to the wrong channel wastes weeks. **The non-recipient low-income stream at LIM is the most under-served route in the province and it is open in Hamilton** — the "income-based WITH a disability hook" case in its purest form, and a genuine Hamilton/Toronto asymmetry. ⚠ **Method finding attached:** this page's `article.innerText` is 2,199 characters against an `innerHTML` of 32,246 — three accordion panels holding the entire benefit menu are invisible to a plain text extraction. The collapsed-accordion trap, measured again on the most operationally important municipal row Hamilton has.
SOURCE_SECTION: 00_browser_orchestrator.md — §B2 (A and C) · 00_corrections.md — C1

---

### 22. Special Supports Program — the itemised benefit menus (three separate lists)
KIND: depth
CATCHMENT: City of Hamilton.
DISABILITY_HOOK: the item lists are themselves the eligibility, per stream. ODSP-specific quoted restrictions: "**dental services for ODSP Dependant Adults only (age 18 years and over)**" · "**eyeglasses for ODSP Dependant Adults only (18+)**" · hearing aids "**dependent adults only – not the primary**" · mobility aids — scooters / walkers / wheelchairs "**ADP top up only**" · prosthesis limb — "**ADP top up only**". Low-income stream: "Hamilton low income residents may be eligible to receive medical benefits under this program if their household income falls below the Statistics Canada Low Income Measure."
AGES: 18+ for the dependent-adult dental and eyeglass items; "Dental Services for persons under age 65. (Residents over age 65 and over can apply to the Ontario Seniors Dental Care Program at 905-546-2424 ext. 3789)".
COST: Free to the client where approved. **OW list:** Adult Day Program · **Air Conditioner (applications accepted June 01 – September 30 only)** · Assessment Fees (wheeled mobility devices; low vision) · Bath and Toilet Aids · Bed & Furniture Accessories · Breast Pumps · Compression Stockings · Dental ("available without application by presenting your OW Eligibility Card to your dentist") · Diabetic Supplies · Emergency Response System · Telephone Service for Victims of Domestic Violence · Eye Glasses and repairs · Glucometers · Hearing Aids · Hospital Beds and Mattresses + repairs · Incontinence Supplies · Infant/Child Care · Mastectomy Bras · Medical Devices (aero chamber, audio visual alert system, BIPAP apnea monitor repairs, blood pressure monitor, CPAP supplies and repairs, pulse oximeter, SAD lights, TENS, MedicAlert bracelet) · Medical Supplies · **Medical Travel (taxi to/from medical appointments · senior bus pass for medical travel · overnight medical travel)** · Mobility Aids (rentals, batteries, repairs) · Orthopaedic Custom Footwear · Orthotics · Prosthesis · Respiratory Supplies & Equipment Repairs · Wigs. **ODSP list, via the case worker:** AlertMaster · wheeled-mobility assessment fees · bath and toilet aids · ostomy supplies · dental for dependants · diabetic supplies · eyeglasses and repairs · prosthesis limbs and supplies. **ODSP list, via an application to Special Supports:** Adult Day Program · Air Conditioner · bed & furniture accessories · dentures and repairs · dental for Dependant Adults 18+ · Emergency Response System · eyeglasses for Dependant Adults 18+ · hearing aids (dependent adults only) · hospital beds and repairs · infant/child care · mastectomy bras · medical devices · mobility aids (ADP top up only) · orthopaedic custom footwear · orthotics · prosthesis · respiratory supplies and repairs · wigs. **Low-income (no OW/ODSP) list:** Adult Day Program · bath and toilet aids · bed & furniture accessories · compression stockings · Dentures and repairs · Dental Services under 65 · diabetic supplies · Emergency Response System · eyeglasses and repairs · incontinence supplies · mastectomy bras · medical devices · medical supplies · **Medical Travel (taxi, senior bus pass, overnight travel, AND medical travel meals)** · mobility aids · surgical supplies · prosthesis repair and supplies · wigs.
ROUTE: OW/ODSP items marked "case worker" go through the case worker; everything else through the Special Supports application (online or 905-546-2590). "A prescription or note from a doctor or medical professional will be required when you apply" (OW list).
URLS: https://www.hamilton.ca/people-programs/financial-stability-supports/support-programs/special-supports-program — LOADED-OK (browser; accordion bodies recovered)
CONTACT: 905-546-2590.
CURRENCY_EVIDENCE: page "Date modified August 12, 2026". **The air-conditioner intake window (June 1 – September 30) is OPEN as of the sweep date 2026-08-19.** Refresh triggers: 2026-10-01 and 2027-06-01.
FINDER_CONFIDENCE: high — transcribed verbatim from recovered accordion HTML. C1: "The item lists are DEPTH, not a correction."
ALREADY_CARRIED: yes — `prog_hamilton_special_supports`
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: The item menus are what a family actually needs and are invisible to every fetch-only agent. Two facts carry beyond the row: **"Adult Day Program" is a funded Special Supports item** — that touches the `respite_provider` and adult-day-programme surface directly — and the air-conditioner window is open right now, so a seasonal answer is live today and wrong on 2026-10-01.
SOURCE_SECTION: 00_browser_orchestrator.md — §B2 (B) · 00_corrections.md — C1

---

### 23. Adapted Swim Lessons (NEW for Summer 2026)
KIND: program
CATCHMENT: City of Hamilton recreation programmes.
DISABILITY_HOOK: "small-group learning environment for **children living with disabilities or diverse needs** who benefit from additional supports and adapted teaching strategies", and an explicit functional eligibility list — "designed for swimmers who: Can participate safely in a small group setting · Are able to follow basic instructions with support · Benefit from visual supports, quieter environments & modified instruction." ⚠ **Read the second clause as an exclusion:** "Swimmers who require continuous 1:1 assistance will benefit from lessons offered through the City's 1:1 Support Program which will be offered again in the **Fall** while resources are being used to support Camp Kidaca operations."
AGES: children (not further specified in the source).
COST: Regular programme fees; ratio **1:3 instructor-to-swimmer** plus an Inclusion Facilitator Support Staff.
ROUTE: City recreation registration; inclusion@hamilton.ca for the adapted/inclusion stream.
URLS: https://www.hamilton.ca/things-do/recreation/programs/adapted-and-inclusive-programming — LOADED-OK (browser)
CONTACT: inclusion@hamilton.ca; registration dates at hamilton.ca/registration.
CURRENCY_EVIDENCE: described as NEW for Summer 2026 on a page whose dated events are the Fall 2026 newsletter (2026-08-12) and the Fall Support Staff Request Waitlist opening (2026-08-17, two days before the sweep).
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no (the inventory carries `prog_hamilton_adapted_inclusive_rec` — this is a named stream inside it that the row is unlikely to name)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: All six tests met. It is also the title-vs-eligibility filter working in our favour for once: the quoted "can participate safely in a small group / follow basic instructions with support" prose tells a family whose child needs 1:1 that this is **not** their programme, and where to go instead. ⚠ **The 1:1 swim route is seasonally suspended over the summer** — a real operational fact that makes an August answer right or wrong.
SOURCE_SECTION: 00_browser_orchestrator.md — §B7 (i)

---

### 24. Inclusion Facilitator / 1:1 Support Staff Program
KIND: correction
CATCHMENT: City of Hamilton recreation programmes ("select recreation programs based on resource availability").
DISABILITY_HOOK: "The Recreation Division offers trained staff to support **children and youth with disabilities or additional needs** to participate in recreation programs offered. This service is subsidized by the Recreation Division, **at no additional cost to the family or participants (program fees still apply)**. Support is available for select recreation programs based on resource availability. Due to high demand, registration spots are limited." City-wide policy quote that applies beyond this programme: participants "are encouraged to bring their own **assistive devices, service animal or support person at no additional charge**."
AGES: children and youth (Camp Kidaca support waitlist course code 43383 is ages 4–15; Teen Connections 13–21 — record 25).
COST: Free support; programme fees still apply. What the worker does: "Increased supervision by a trained, support worker dedicated to the care and safety of the participant · **Assistance with bathroom, changing and eating** · Adaption of programs for all participants · Facilitation and encouragement of friendships…"
ROUTE: **The operational layer that decides whether a family gets it.** It is waitlist-first, registration-second: "**You must add your child to the waitlist & submit all required paperwork in order for us to process your registration.**" A **different waitlist per season** (Fall, Winter, Spring, Summer). The paperwork is only sent to people "added to the participant or agency email database" — join via inclusion@hamilton.ca. **A family that never joins the mailing list never sees the route.** Paperwork: Support Program Registration Form + **Individual Accommodation Plan**. A credit must be put on the account before the Inclusion team processes registration.
URLS: https://www.hamilton.ca/things-do/recreation/programs/adapted-and-inclusive-programming — LOADED-OK
CONTACT: inclusion@hamilton.ca
CURRENCY_EVIDENCE: Fall 2026 newsletter sent **Wednesday August 12, 2026**; Support Staff Request Waitlist opened **Monday August 17, 2026** (course code 59552); Camp Kidaca 2026 newsletters sent Thursday Jan 8 2026, waitlist opened Monday January 12 at 8 a.m. (course code 43383).
FINDER_CONFIDENCE: C11 verbatim — "**Confidence: HIGH.** All DEPTH, no contradiction of our row — but the January-waitlist-for-summer-camp sequencing is the fact most likely to change an outcome."
ALREADY_CARRIED: yes — `prog_hamilton_adapted_inclusive_rec`
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: The mailing-list gate is a discoverability failure the product can fix directly — it is the clearest example in this sweep of a real benefit that exists but is invisible unless you already know to ask. The per-season waitlist and the credit-before-registration rule are the other two facts that decide the outcome.
SOURCE_SECTION: 00_browser_orchestrator.md — §B7 (ii) · 00_corrections.md — C11

---

### 25. Teen Connections (ages 13–21)
KIND: program
CATCHMENT: **Westmount or Bernie Recreation Centres**, City of Hamilton.
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE. What the source DOES say: it is listed on the Adapted and Inclusive Programming page under the support-waitlist instructions — "For participants requesting registration in **Teen Connections (13-21yrs)** at Westmount or Bernie Recreation Centres", waitlist course code **43379**. The disability hook is positional (it sits inside the adapted/inclusive programme family) rather than stated.
AGES: 13–21.
COST: not published in the source.
ROUTE: Support waitlist course code 43379, via the same waitlist-first process as record 24; inclusion@hamilton.ca.
URLS: https://www.hamilton.ca/things-do/recreation/programs/adapted-and-inclusive-programming — LOADED-OK
CONTACT: inclusion@hamilton.ca
CURRENCY_EVIDENCE: the 2026 waitlist course codes (43379 alongside 43383) are published on a page whose most recent dated event is 2026-08-17.
FINDER_CONFIDENCE: medium — the programme is named and coded on a current page; nothing else about it is published there.
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: No eligibility prose and no published cost or description — exactly the shape the project has twice been burned by. A named, coded programme for 13–21-year-olds inside the inclusion family is a strong lead; verification is one email to inclusion@hamilton.ca asking what Teen Connections is and who qualifies. Note the age band runs to **21**, past the usual youth-programme cliff, which matters for the 18-transition surface.
SOURCE_SECTION: 00_browser_orchestrator.md — §B7 (iii) · 00_corrections.md — C11

---

### 26. Recreation Assistance Program (RAP)
KIND: correction
CATCHMENT: "Individuals or families living in Hamilton below the Low Income Measure (LIM) level after taxes (line 23600)."
DISABILITY_HOOK: ⚠ **the hook is in the DOCUMENTATION rule, not the title** — "An **ODSP or OW Drug Benefit Eligibility Card / My Benefits printout is accepted as proof of income on its own**", so an ODSP family qualifies without a Notice of Assessment. Tax-software output is NOT accepted (CRA re-issue line 1-800-959-8281). Study/work-permit holders get "pass discounts only".
AGES: two benefit tracks — families with children under 18, and adults/seniors with no children at the address.
COST: **Families with children under 18** (valid 12 months from approval): free Family Participation Pass · free Family Skate Pass · **90% off City registered programs, up to $150 per child** · **50% off Affiliated Minor Sport house-league registration** (max $100 baseball/soccer/lacrosse, $150 aquatics/hockey/skating/ringette) · **65% off year-round Camp Kidaca, up to 15 days at the base fee.** **Adults/seniors with no children** choose ONE: 75% off an Annual Participation Pass · 75% off an Annual Skating Pass · 50% off an Annual Waterfit Pass · 50% off Adult Monthly Waterfit. Eligibility LIM after tax (line 23600) — **the same LIM table as Special Supports** (1 → $31,317 … 7 → $82,857).
ROUTE: 905-546-2424 ext. 4569 · recassistance@hamilton.ca · Mail: Recreation Assistance Program, Lister Block Building, PO Box 2040, Hamilton ON L8P 4Y5. Processing "a minimum of 2 weeks".
URLS: https://www.hamilton.ca/things-do/recreation/customer-service/recreation-assistance-program — LOADED-OK
CONTACT: 905-546-2424 ext. 4569; recassistance@hamilton.ca
CURRENCY_EVIDENCE: NONE RECORDED — no Date modified captured. The LIM table matches the one published on the Special Supports page dated 2026-08-12, and the fee base it discounts is dated (record 27, effective July 1 2026).
FINDER_CONFIDENCE: C12 verbatim — "**Confidence: HIGH.** DEPTH, not a correction."
ALREADY_CARRIED: yes — `prog_hamilton_rap`
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: The benefit table turns "there is a subsidy" into "here is what you get and what it is worth", and the ODSP-card documentation shortcut removes the single biggest friction point in applying. The 65%-off-Camp-Kidaca line connects RAP to the camp-support waitlist sequencing in record 28.
SOURCE_SECTION: 00_browser_orchestrator.md — §B8 · 00_corrections.md — C12

---

### 27. Recreation admissions and memberships fee schedule (the base RAP discounts apply to)
KIND: depth
CATCHMENT: City of Hamilton recreation facilities.
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE. This is a fee schedule, not a programme; it carries no eligibility of any kind. Its value is that it prices what RAP's 90% / 75% / 65% discounts are actually worth.
AGES: fee bands by age — Youth 3–17 · Adult 18+ · Older Adult 55+ · Family (2 adults max + dependent children under 18) · infants under 36 months free · WaterFit 12+ · Shinny/Stick & Puck youth 3–7.
COST: Drop-in Swim & Gym: Youth $4.28 single / $31.19 10-visit clip / $17.11 monthly / $46.19 3-month / $59.37 yearly · Adult $6.40 / $47.97 / $25.56 / $69.01 / **$140.72** · Older Adult 55+ same as youth · Family $13.09 single / $218.49 yearly. WaterFit (instructor-led, 12+): single $7.11 · clip $53.26 · monthly $29.41 · 3-month $79.42 · yearly **$269.65** (55+ $110.28). Skating: Youth $4.28 / $54.04 yearly · Adult $6.40 / $79.44 · Family $13.09 / $121.37. Shinny/Stick & Puck: youth 3–7 $6.62 · adult $9.89 · 55+ $6.62. **Non-residents pay an extra $15.96 + tax on clip cards and passes.** Senior Centre membership (Ancaster Achievement Centre, Flamborough, Sackville Hill) resident $44.53/yr, non-resident $63.22.
ROUTE: n/a — schedule only.
URLS: https://www.hamilton.ca/things-do/recreation/customer-service/admissions-memberships — LOADED-OK
CONTACT: n/a (recreation customer service).
CURRENCY_EVIDENCE: fee schedule "**effective July 1, 2026**".
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no (it is the price base under carried rows `prog_hamilton_rap` and `prog_hamilton_adapted_inclusive_rec`)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Kept as DEPTH, not as a row. Without it, "75% off an annual pass" is an unquantified claim; with it, the answer can say a subsidised adult annual swim/gym pass costs about $35 instead of $140.72.
SOURCE_SECTION: 00_browser_orchestrator.md — §B34

---

### 28. Camp Kidaca — the registration and support-waitlist sequencing
KIND: depth
CATCHMENT: City of Hamilton. Locations: Ancaster Rotary Centre · Bennetto · Bernie Morelli · Huntington Park · Westmount · Sir Wilfrid Laurier · Valley Park · Winona.
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE on the camp page itself. What the source DOES say: the camp is a general recreation camp ("all locations Ontario Camps Association and HIGH FIVE® accredited") whose disability route is the separate 1:1 Support Program waitlist (record 24, course code 43383, ages 4–15). Streams named: Camp Kidaca · **Camp Kidaca Preschool** · **Camp Kidaca Lite** (some dates HWCDSB-only).
AGES: 4–15 for the support waitlist; camp streams otherwise unstated in the source.
COST: Camp fees; RAP gives 65% off up to 15 days at the base fee (record 26).
ROUTE: ⚠ **The sequencing is the whole point.** "Registration for 2026/2027 PA Days, Winter & March Break camps starts on **Wednesday, September 16 & Thursday September 17, 2026 at 8 am**. Programs will be available for review on **Tuesday, August 18, 2026**." But the **1:1 support waitlist for the following summer opens in JANUARY** — so a family that waits for camp registration has already missed the support waitlist.
URLS: https://www.hamilton.ca/things-do/recreation/programs/camp-kidaca — LOADED-OK
CONTACT: inclusion@hamilton.ca (support stream); hamilton.ca/registration.
CURRENCY_EVIDENCE: dated and imminent — programmes viewable **2026-08-18** (the day before the sweep); registration opens **2026-09-16 and 2026-09-17 at 8 am**.
FINDER_CONFIDENCE: high on the dates; the corrections tail records the open question — "Whether the carried 'Support Program' row already reflects the January support-waitlist sequencing is **unchecked**."
ALREADY_CARRIED: yes — `prog_hamilton_camp_kidaca_support`
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: The browser pass's own assessment stands: the January-waitlist-before-summer-camp sequencing is "**the single most useful thing to tell a Hamilton parent about Camp Kidaca**". The imminent September registration dates are a live, dated hook that expires — set a refresh trigger for 2026-09-18.
SOURCE_SECTION: 00_browser_orchestrator.md — §B33 (cross-referenced to §B7) · 00_corrections.md — "Flagged and NOT yet a correction", first item

---

### 29. Child and Adolescent Services (City of Hamilton Public Health children's mental health clinic)
KIND: program
CATCHMENT: City of Hamilton. Two sites: 100 Main St. East, Suite 220 (2nd floor, Commercial Entrance) and a second community walk-in at the **Eva Rothwell Centre, 460 Wentworth St. N.**
DISABILITY_HOOK: "Child and Adolescent Services is a community-based children's mental health clinic. It is part of Public Health Services in the City of Hamilton. We provide **mental health counselling and treatment for children and youth, under 18**, and their families. Our services are confidential and free." Presenting issues named: social/emotional/behavioural difficulties · self-harm · suicidal thoughts · anxiety · depression · grief · gender and sexuality · trauma · fire setting · school difficulties.
AGES: under 18.
COST: Free. "Walk-in single-session therapy, ~90 minutes, free, confidential with **no referral and no health card needed**."
ROUTE: Walk-in hours Mon 9–12 · Tue 13–19 · Wed 9–19 · Thu 13–16; last walk-in 90 minutes before closing. ⚠ **Ongoing counselling is NOT self-referral — it routes through Lynwood Charlton Centre, 905-389-1361.** Virtual route: **One Stop Talk / Parlons maintenant** (province-wide, under 18).
URLS: https://www.hamilton.ca/people-programs/public-health/mental-health/child-adolescent-services — LOADED-OK (browser)
CONTACT: 905-546-2424 ext. 3678; fax 1-844-444-0537; Mon–Fri 08:30–16:30.
CURRENCY_EVIDENCE: NONE RECORDED — no Date modified captured. Current published walk-in hours and two current site addresses.
FINDER_CONFIDENCE: high (browser pass marked it "NEW · high value")
ALREADY_CARRIED: no — but it **corroborates** the carried `loc_lynwood_charlton` and gives it its actual function (the ongoing-counselling intake body behind the City's walk-in clinic)
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Meets five of six tests — verifiable City-run entity, live URL, catchment, quoted in-population eligibility (children's mental health, under 18, free), verifiable phone. Fails only "dated evidence of operation"; one page re-read for the Date modified converts it to SHIP. Substantively this is one of the strongest new finds of the whole pass: a free, no-referral, no-health-card walk-in mental health clinic run by the municipality, which we do not carry at all.
SOURCE_SECTION: 00_browser_orchestrator.md — §B10 (also indexed at §B24)

---

### 30. Healthy Babies Healthy Children (HBHC) — Hamilton local delivery
KIND: program
CATCHMENT: City of Hamilton Public Health.
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE for disability. What the source DOES say: "in home support by Public Health Nurses and family home visitors… pregnant people and parents with children **from birth until school entry**. This program is free and voluntary." The browser pass's own judgement is recorded verbatim: "HBHC's in-scope claim rests on its **developmental-screening function**, not on published eligibility." Related: Early Years mental health routes through "**Healthy Babies Healthy Children public health nurses**" via Health Connections "for social/emotional development concerns from the time your baby is born until they start school", with a printable **Theraplay** brochure — i.e. this is the pre-school developmental-concern front door in Hamilton, and it is a public health line, not a children's mental health agency.
AGES: pregnancy to school entry.
COST: Free and voluntary.
ROUTE: Register via **Health Connections 905-546-3550**, healthconnections@hamilton.ca. Factsheets published in English, Chinese simplified, Arabic, Punjabi, Spanish, Tamil, **American Sign Language and Quebec Sign Language** — the ASL/LSQ versions are themselves a small accessibility fact worth carrying.
URLS: https://www.hamilton.ca/people-programs/public-health/healthy-pregnancy/home-visiting-programs — LOADED-OK
CONTACT: Health Connections 905-546-3550; healthconnections@hamilton.ca
CURRENCY_EVIDENCE: page "**Date modified November 03, 2025**."
FINDER_CONFIDENCE: browser pass disposition verbatim — "Disposition: NEEDS-VERIFICATION."
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: `NO-ELIGIBILITY-PROSE` caps this at NEEDS-VERIFICATION. HBHC is a provincial programme with a municipal delivery agent, and the in-scope claim rests on developmental screening rather than on any published disability route — verification is asking Health Connections what happens when a screen flags a developmental concern. The Health Connections number is the operationally useful artefact either way.
SOURCE_SECTION: 00_browser_orchestrator.md — §B11 and §B27 (Early Years mental health)

---

### 31. Nurse-Family Partnership (NFP)
KIND: program
CATCHMENT: City of Hamilton Public Health.
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE. What the source DOES say — "in home support to young parents who are experiencing financial and/or social challenges during their first pregnancy and for the first two years of their child's life", eligibility "a parent for the first time · **24 years of age or less** · and less than 28 weeks pregnant." The eligibility is age and parity, with no disability element.
AGES: parent 24 or younger; child birth to 2 years.
COST: Free (in-home nursing support).
ROUTE: Register via Health Connections 905-546-3550, healthconnections@hamilton.ca.
URLS: https://www.hamilton.ca/people-programs/public-health/healthy-pregnancy/home-visiting-programs — LOADED-OK
CONTACT: Health Connections 905-546-3550.
CURRENCY_EVIDENCE: page "Date modified November 03, 2025."
FINDER_CONFIDENCE: the browser pass recorded "Disposition: NEEDS-VERIFICATION" jointly for HBHC and NFP.
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Kept, not dropped, and marked OUT-OF-SCOPE rather than NEEDS-VERIFICATION — the disagreement with the source's own disposition is deliberate and flagged here. NFP's published eligibility is fully specified (first-time parent, ≤24, <28 weeks) and contains no disability hook, so under the disability-relevance inclusion rule it is routing knowledge, not a row. Recorded so it is not re-hunted.
SOURCE_SECTION: 00_browser_orchestrator.md — §B11

---

### 32. Financial Support for Child Care (CWELCC) and the licensed-site list
KIND: provider
CATCHMENT: City of Hamilton licensed child care.
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE. What the source DOES say: the page enumerates every licensed CWELCC-participating site in Hamilton (several hundred) and states fee reductions — "reduced by 52.75% from March 2022 rates"; subsidised families' fees "decreased by 50% as of December 31, 2022"; 25% rebates backdated to 2022-04-01. The browser pass's judgement: "Useful as a provider index, **not** a disability row — no disability hook on the page itself. The special-needs resourcing route is NOT on this page."
AGES: licensed child care ages.
COST: CWELCC-reduced fees; fee subsidy applies (record 13 is the special-needs gate into it).
ROUTE: Online Child Care Fee Subsidy Application via a "My Child Care" account; approval form issued to the operator; parental contribution can change mid-case; reconciled monthly through **OCCMS** Record of Attendance.
URLS: https://www.hamilton.ca/people-programs/early-years-child-care/child-care-services/financial-support-child-care — LOADED-OK · https://www.hamilton.ca/people-programs/early-years-child-care/child-care-services/child-care-subsidy-calculator — enumerated in the IA harvest, not fetched
CONTACT: 905-546-4870; childcaresubsidy@hamilton.ca
CURRENCY_EVIDENCE: NONE RECORDED — the figures on the page are anchored to 2022 dates, with no Date modified captured.
FINDER_CONFIDENCE: high that the index exists; the browser pass is explicit that it carries no disability hook.
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: A general child-care provider index with no disability hook. Kept because it is the page a family-shaped crawl would land on **instead of** record 13, which is the actual special-needs route — recording both together is what prevents that mistake.
SOURCE_SECTION: 00_browser_orchestrator.md — §B12 (and §B40)

---

### 33. Canada-Ontario Housing Benefit (COHB) — Hamilton local administration
KIND: intake_routing
CATCHMENT: City of Hamilton; applicants "must reside permanently in Ontario and be **on, or eligible to be on, the Access to Housing Centralized Waiting List** for Social Housing."
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE. There is no disability-specific stream. What the source DOES say, and it is an ODSP interaction rather than an eligibility route: "All payments under the COHB program are **exempt as income for the purposes of social assistance** and will not affect benefits from Ontario Works or Ontario Disability Support Program."
AGES: none published.
COST: Portable rent benefit. ⚠ **The trade-off, quoted:** "To receive the COHB, applicants must **agree to be removed from the Centralized Waiting List** for social housing. Households cannot receive COHB and Rent-Geared-to-Income (RGI) housing or any other form of housing benefit at the same time."
ROUTE: ⚠ **The door is not open.** "**In Hamilton, the application process is not open to the public.** Persons experiencing chronic homelessness, victims of abuse and households whose housing allowances are ending have been identified as a priority group to receive this benefit." Administered by the province (Ministry of Finance); eligibility assessed annually; **renewal applications issued each May and must be returned by September 1** — "Clients who do not return their annual renewal by the deadline will no longer be eligible… **Reinstatement into the program is not permitted.**"
URLS: https://www.hamilton.ca/people-programs/housing-shelter/housing-supports/canada-ontario-housing-benefit — LOADED-OK
CONTACT: not recorded in the source (the page is a City programme page; Housing Services 905-546-2424 ext. 3727 appears on the sibling eviction-prevention page).
CURRENCY_EVIDENCE: NONE RECORDED as a page date; the **September 1 renewal deadline** was live and ~2 weeks away at the sweep date (2026-08-19).
FINDER_CONFIDENCE: high on the facts; the browser pass proposed "SHIP as a local-administration fact + refresh trigger 1 Sep."
ALREADY_CARRIED: no — this **settles the undispositioned `cohb_local_admin` coverage cell**
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Downgraded from the source's own SHIP because it carries `NO-ELIGIBILITY-PROSE` for disability and no verifiable contact was recorded — the strict bar applies. The substance is nonetheless load-bearing and matches Toronto exactly: **a generic "apply for COHB" answer is wrong in Hamilton**, because the public cannot apply, and the RGI-waitlist trade-off means saying yes to COHB means leaving the social housing list. Set the 2026-09-01 refresh trigger regardless of disposition.
SOURCE_SECTION: 00_browser_orchestrator.md — §B13

---

### 34. Housing Allowances
KIND: program
CATCHMENT: City of Hamilton; must hold an active Access to Housing waitlist application; unit rent must not exceed **125% of Average Market Rent** (CMHC).
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE. What the source DOES say is an OW/ODSP interaction, not an eligibility route: "Allowances have been designed with the intention that there will be **no impact to social assistance benefits** (Ontario Works, Ontario Disability Support Program)." The gate is homelessness: "This benefit is **not available to the general public**. The Housing Allowance benefit is reserved for people experiencing chronic homelessness. Applications are identified by **Intensive Case Management teams** among residents currently experiencing homelessness."
AGES: none published.
COST: Monthly flat-rate subsidy paid **directly to the landlord**, "up to **eight years** of affordability". Amounts by household size: 1–2 adults, 0 dependents → room/bachelor/1-bed → **$350** · +1 dependent → 2-bed → **$400** · +2 → 3-bed → **$450** · +3–5 → 4-bed → **$500** · +6 → 5+ bed → **$550**. Ends when an RGI offer is made or the applicant leaves the waitlist; annual review.
ROUTE: No self-application — identified by Intensive Case Management teams.
URLS: https://www.hamilton.ca/people-programs/housing-shelter/housing-supports/housing-allowances — LOADED-OK
CONTACT: not recorded in the source.
CURRENCY_EVIDENCE: page "Date modified February 21, 2024".
FINDER_CONFIDENCE: browser pass verbatim — "Disposition: NEEDS-VERIFICATION, and the 'not open to the public' line is the load-bearing fact for an honest answer."
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: `NO-ELIGIBILITY-PROSE` plus no verifiable contact. In scope only through the homelessness and OW/ODSP overlap. Its value to an answer is negative knowledge: a family cannot apply, so telling them to is a wasted call.
SOURCE_SECTION: 00_browser_orchestrator.md — §B15

---

### 35. Rent Secure
KIND: program
CATCHMENT: City of Hamilton; portable while the household stays in Hamilton.
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE. What the source DOES say: "Rent Secure is **not available to the general public**. Instead, it is reserved for households experiencing chronic homelessness. Applications are identified by City funded Case Management teams… These programs take clients from **by-name data referrals that prioritize Indigenous clients, people living unsheltered, and people that are chronically homeless**."
AGES: none published.
COST: "a **time-limited (up to 2 years) portable benefit**… aligned with the requirements of the Canada/Ontario Housing Benefit (COHB). The program is designed to progress people from the temporary municipal benefit to the more permanent COHB within this time." Flexible rate modelled on COHB (percentages of AMR + utilities, adjusted household income); paid directly to the landlord; annual review; participants must pursue COHB if referred; must report income changes >20% and household/school-status changes.
ROUTE: No self-application — City-funded Case Management teams, from by-name list referrals. Other eligibility: Canadian citizen, permanent resident or refugee claimant · renter household · annual CRA tax return · not already receiving RGI or another housing benefit unless approved by the Service Manager · on or eligible for the Access to Housing waitlist · no arrears to any Ontario social housing provider.
URLS: https://www.hamilton.ca/people-programs/housing-shelter/housing-supports/rent-secure — LOADED-OK
CONTACT: rentsecure@hamilton.ca
CURRENCY_EVIDENCE: NONE RECORDED.
FINDER_CONFIDENCE: high on the facts; browser pass recorded "NO-DISABILITY-ELIGIBILITY-PROSE. In scope only through the homelessness/OW/ODSP overlap."
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: `NO-ELIGIBILITY-PROSE` and no dated evidence. Pairs with records 33 and 34 as the third of Hamilton's three closed-door housing benefits — the honest municipal housing-benefit answer in Hamilton is that all three are case-manager-gated, which is itself worth saying plainly.
SOURCE_SECTION: 00_browser_orchestrator.md — §B25
