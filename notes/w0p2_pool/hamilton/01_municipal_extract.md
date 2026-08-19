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

---

### 36. Eviction Prevention (provider toolkit) — and the 43-provider / 14,600-unit figure
KIND: depth
CATCHMENT: City of Hamilton.
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE. What the source DOES say: the page is "**Not a family-facing benefit** — it is a provider toolkit." The one structural number worth carrying: "In Hamilton, there are **43 social housing providers who are responsible for 14,600 social housing units**, most of which are rent-geared-to-income."
AGES: n/a
COST: n/a
ROUTE: The related links the City itself gives a tenant: **Hamilton Community Legal Clinic** (carried as `loc_hamilton_legal_clinic`), Landlord and Tenant Board, and a **Housing Help Centre** (see record 48 — not carried).
URLS: https://www.hamilton.ca/people-programs/housing-shelter/housing-supports/eviction-prevention — LOADED-OK
CONTACT: 905-546-2424 ext. 3727; housingservices@hamilton.ca
CURRENCY_EVIDENCE: page "Date modified February 21, 2024".
FINDER_CONFIDENCE: high; browser pass recorded it explicitly so "nobody re-hunts it".
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Kept as an explicit negative so a future sweep does not re-open it: the page is written for housing providers, not tenants. The 43-provider / 14,600-unit figure is useful scale context for an RGI answer, and the page independently surfaces the Housing Help Centre as an uncarried body.
SOURCE_SECTION: 00_browser_orchestrator.md — §B26

---

### 37. Dental and Denture Services (OW / ODSP / ACSD) — three routes, and the dependent-adult trap
KIND: intake_routing
CATCHMENT: City of Hamilton social assistance recipients.
DISABILITY_HOOK: "Mandatory and discretionary dental services are available to those receiving Ontario Works, **Ontario Disability Support Program (ODSP), Assistance for Children with Severe Disabilities (ACSD)**." ⚠ **And the trap, quoted:** "For ODSP Dependent Adults 18 years of age and older: ODSP dependent adults are **not covered under the 'ODSP dental card'**. ODSP dependent adults are to call Special Supports at **905-546-2590**."
AGES: three bands — ODSP adults and spouses 18+ · children 17 and under · ODSP dependent adults 18+.
COST: Free at the City/provincial schedules.
ROUTE: **ODSP adults and spouses 18+** → "Call the ODSP office at **905-521-7280**" (health card at the dentist). **Children 17 and under on ODSP, ACSD or Ontario Works** → automatically enrolled in **Healthy Smiles Ontario**, card mailed; questions to Hamilton Public Health **905-546-2424 ext. 4725**; ServiceOntario INFO line 1-844-296-6306 (TTY 1-800-387-5559). **ODSP Dependent Adults 18+** → Special Supports **905-546-2590**.
URLS: https://www.hamilton.ca/people-programs/financial-stability-supports/support-programs/dental-denture-services — LOADED-OK (browser)
CONTACT: 905-546-2590 (Special Supports) · 905-521-7280 (ODSP office) · 905-546-2424 ext. 4725 (Public Health, Healthy Smiles).
CURRENCY_EVIDENCE: NONE RECORDED in this modality's sources — no Date modified was captured.
FINDER_CONFIDENCE: high — three routes quoted verbatim from the City's own page.
ALREADY_CARRIED: no (the inventory carries `prog_hamilton_adult_dental_clinic`, which is the Public Health clinic — a different service; see record 43)
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Meets five of six tests — entity, live URL, catchment, a quoted ODSP/ACSD eligibility statement, three verifiable phone numbers. Fails only "dated evidence of operation" in **these** sources. Substantively this is one of the highest-value records in the pass: **"you're covered by the ODSP dental card" is the wrong answer for an adult child with a disability living at home on a parent's ODSP** — precisely our population — and the correct route is a different phone number.
SOURCE_SECTION: 00_browser_orchestrator.md — §B17 (indexed at §A3)

---

### 38. Funerals, Burials and Cremations assistance
KIND: program
CATCHMENT: "deceased Hamilton residents".
DISABILITY_HOOK: the ODSP hook is in the application rule, quoted — "**No application is required for people in receipt of OW or ODSP at time of death** — however, eligibility must be reviewed." Programme statement: "The City of Hamilton provides financial assistance on behalf of deceased Hamilton residents who do not have sufficient funds in their estate to fully cover the cost of a basic funeral, burial and/or cremation."
AGES: none published (a minor child's eligibility is assessed on the parent/guardian's).
COST: Cost of a basic funeral, burial and/or cremation. Eligibility is tested on the deceased's assets, life insurance and property (the family unit's assets if not single).
ROUTE: ⚠ **The two traps, both quoted:** "City of Hamilton, Special Supports **must authorize services before a contract is signed**… Special Supports **will not reimburse** the cost of a funeral, burial or cremation **after a contract is signed**." And: "Special Supports will **not** accept an application to pre-approve arrangements for a person which is not deceased." The applicant may be next of kin, any relative, or a "bona fide friend who has assumed responsibility"; where there is no family or friend, a professional (nursing-home administrator, hospital representative). Unclaimed bodies: the Regional Supervising Coroner issues a written order to Special Supports **under the Anatomy Act**.
URLS: https://www.hamilton.ca/people-programs/financial-stability-supports/support-programs/funerals-burials-cremations — LOADED-OK
CONTACT: Special Supports **905-546-2590**, Mon–Fri 08:30–16:30.
CURRENCY_EVIDENCE: NONE RECORDED.
FINDER_CONFIDENCE: high on the facts (quoted verbatim); the browser pass flags it as "a straight symmetry gap" because Halton ships the equivalent.
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Fails only the dated-evidence test. The authorize-before-you-sign rule is the kind of fact that costs a family thousands of dollars at the worst possible moment, and the no-pre-approval rule closes the obvious workaround. A symmetry gap against Halton makes this a strong candidate for the build.
SOURCE_SECTION: 00_browser_orchestrator.md — §B18 (indexed at §A3)

---

### 39. Accessible Transportation Services (ATS) — eligibility and registration
KIND: correction
CATCHMENT: City of Hamilton. Door-to-door, shared ride, accessible entrance to accessible entrance; drivers assist in and out of the vehicle and between the vehicle and the exterior accessible doors; at non-private addresses also to/from a lobby or designated waiting area; at some private properties (e.g. malls) service is to designated entrances only.
DISABILITY_HOOK: ⚠ **the single most-misstated fact about specialized transit, stated plainly by the source** — "ATS is available to people with **physical or functional limitations or health conditions that are unable to use the regular HSR bus**. **Eligibility for ATS is considered on a case-by-case basis. It is not based on a particular disability or income level.**"
AGES: none published (a separate application form exists for residents of long-term care).
COST: no application fee stated; regular HSR fares apply (and Fare Assist's 50% applies to DARTS trips — record 6).
ROUTE: **ATS (the City) determines eligibility and registers passengers; DARTS is the contractor, not the eligibility body.** ATS office hours 08:30–16:30 Mon–Fri. **Up to fourteen (14) calendar days** to determine eligibility. **Two different forms** — "ATS Application Form - General" (PDF 711.56 KB) and "ATS Application Form - **Residents of Long-Term Care**" (PDF 621.5 KB); "Please ensure the most up-to-date form is being used. Outdated forms may not be accepted." Part 1A–1G by the applicant; **Part 2A–2B must be completed by one of: Physician, Nurse Practitioner, Registered Nurse (RN), Chiropractor, Physiotherapist, Occupational Therapist, or regulated/licensed MSW** — a notably wide list, which matters when a family cannot get a doctor's appointment. Part 3 optional (reciprocity with other transit properties). "You may have to go for a **third party functional assessment**." **Categories: Unconditional · Conditional ("able to use HSR buses under certain conditions") · Seasonal**, with a published appeals route ("How to Appeal your Eligibility"). Applications by mail to Accessible Transportation Services, c/o 71 Main St. West, Hamilton ON L8P 4Y5.
URLS: https://www.hamilton.ca/home-neighbourhood/hsr/accessible-transit/ats-eligibility-registration — LOADED-OK · https://www.hamilton.ca/home-neighbourhood/hsr/accessible-transit — enumerated in the IA harvest, not separately read
CONTACT: HSR 905-528-4200; ATS c/o 71 Main St. West, Hamilton ON L8P 4Y5.
CURRENCY_EVIDENCE: NONE RECORDED — no Date modified captured; current form file sizes and a current process description.
FINDER_CONFIDENCE: C8 verbatim — "**Confidence: HIGH** on the facts. If our row implies a diagnosis-based or income-based test for DARTS, that is a correction."
ALREADY_CARRIED: yes — `prog_hamilton_ats_darts`
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Two corrections in one: the eligibility test is **functional, not diagnostic and not income-based**, and **the City, not DARTS, decides**. The wide list of professionals who can complete Part 2 removes the most common practical blocker, and the 14-day clock plus the three eligibility categories are what a family needs to plan around.
SOURCE_SECTION: 00_browser_orchestrator.md — §B20 · 00_corrections.md — C8

---

### 40. Taxi Scrip Program
KIND: depth
CATCHMENT: "eligible City of Hamilton residents".
DISABILITY_HOOK: "Eligibility for Taxi Scrip is determined using the **same eligibility criteria as DARTS**, and is offered in conjunction with DARTS service… providing subsidized taxi fares to eligible City of Hamilton residents." So the hook is record 39's functional test, by reference; same 14-day determination and same ATS application form.
AGES: none published.
COST: **Coupon books cost $24 and contain $40 of coupons** (a 40% subsidy); **maximum three books per month**; each book mixes $1, $2 and $5 coupons and **the holes punched in a coupon give its value — 1 hole $1, 2 holes $2, 3 holes $5**; write your ATS passenger number on the back of every coupon. An **ATS Photo ID card is mandatory** to buy or spend scrip; replacement costs **$16.67 + HST = $18.84**.
ROUTE: Sold at **HSR Customer Service Centre, 36 Hunter Street E** and at **Municipal Service Centres**; mail order via the form inside the back cover of each book. Friends or family buying on your behalf must carry your ATS Photo ID or an image of it — "the City is not responsible for purchases you have not authorized." Applications by mail to Accessible Transportation Services, c/o 71 Main St. West, Hamilton ON L8P 4Y5.
URLS: https://www.hamilton.ca/home-neighbourhood/hsr/accessible-transit/taxi-scrip-program — LOADED-OK
CONTACT: HSR Customer Service 905-528-4200; 36 Hunter Street East.
CURRENCY_EVIDENCE: current published prices ($24 for $40; $18.84 replacement card) — no Date modified captured.
FINDER_CONFIDENCE: C8 — "**Confidence: HIGH** on the facts."
ALREADY_CARRIED: yes — `prog_hamilton_taxi_scrip`
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: The mechanics are the answer: what a book costs, what it is worth, the three-book monthly cap, the punched-hole denomination system, the mandatory photo ID and its replacement fee, and where to physically buy it. None of that is derivable from a programme name.
SOURCE_SECTION: 00_browser_orchestrator.md — §B21 · 00_corrections.md — C8

---

### 41. Snow Clearing Subsidy — the under-65 route is explicitly "a physical disability"
KIND: correction
CATCHMENT: City of Hamilton homeowners. Purpose is by-law compliance: it "assists Hamilton seniors and disabled residents… to help them meet the requirements of the City of Hamilton **Sidewalk Snow Clearing By-law**… to clear the sidewalk and to provide safe walking access to the front door and **through the snow-plow windrow**. This subsidy is **not** to be used for whole driveway snow clearing."
DISABILITY_HOOK: "Applicants must meet **ALL** of the following criteria: Be a resident of Hamilton · **Own your home AND must live in the home during the winter season** · Be **unable to remove your own snow and have no other adult living in the home who is physically able to remove snow** · Be 65 years of age or older **and/or have a physical disability** · Have a total household income below the current Statistics Canada Low-Income Measurement for your family size." Proof of disability if under 65: **CPP Disability benefit statement, CRA Disability Tax Credit, or ODSP recipient.**
AGES: 65+ **or** under-65 with a physical disability.
COST: **Two installments of $225, total $450.** The second requires a completed **City of Hamilton Snow Removal Expense log** proving the first was spent on snow removal. Same LIM table as Special Supports and RAP.
ROUTE: Special Supports. **Intake window: November 1 – March 31 each snow season, "or until program capacity is reached."**
URLS: https://www.hamilton.ca/people-programs/financial-stability-supports/support-programs/snow-clearing-subsidy — LOADED-OK
CONTACT: Special Supports **905-546-2590**.
CURRENCY_EVIDENCE: the **dated intake window** (November 1 – March 31) — closed at the sweep date, reopens 2026-11-01 (refresh trigger). Current amounts ($225 × 2).
FINDER_CONFIDENCE: C5 verbatim — "**Confidence: HIGH** on the facts; **MEDIUM** that our row misstates them."
ALREADY_CARRIED: yes — `prog_hamilton_snow_clearing_subsidy`
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Two scope-narrowing facts that are not in the title and that a generic answer gets wrong: the under-65 route is explicitly **physical**, so a developmental or psychiatric disability alone is not obviously covered; and the "no other adult living in the home who is physically able" clause **excludes most two-adult households**. Both change the answer. The two-instalment structure with an expense log is the other missing operational detail.
SOURCE_SECTION: 00_browser_orchestrator.md — §B22 · 00_corrections.md — C5

---

### 42. Home Management Program — a teaching programme, not homemaking
KIND: correction
CATCHMENT: City of Hamilton.
DISABILITY_HOOK: ⚠ **a capability gate that excludes much of our population, quoted** — "It is a **short-term life skills program that works with people who have the capacity and ability to perform the tasks independently**." There is no disability eligibility route; the gate runs the other way.
AGES: not published.
COST: Free. ⚠ **Uses a DIFFERENT and much lower income table than every other City programme** — after-tax, not the LIM used by Special Supports / RAP / Snow Clearing: 1 → $24,600 · 2 → $30,625 · 3 → $37,650 · 4 → $45,712 · 5 → $51,846 · 6 → $58,473 · 7+ → $65,101.
ROUTE: Referrals accepted from community agencies **or individuals**; complete the Home Management Referral Form (PDF 173.71 KB), download it and email it as an attachment; or call ext. 4804 to have the application taken over the phone. Content: budgeting and bill planning · routines and schedules to maintain household function · accessing information and resources · **navigating systems and connecting to services** · time management, problem solving, goal setting, stress management.
URLS: https://www.hamilton.ca/people-programs/financial-stability-supports/support-programs/home-management-program — LOADED-OK
CONTACT: homemanagement@hamilton.ca · **905-546-2424 ext. 4804**.
CURRENCY_EVIDENCE: page "**Date modified March 18, 2026**".
FINDER_CONFIDENCE: C4 verbatim — "**Confidence: HIGH** on the facts. **MEDIUM-HIGH** that this is a correction to us: if our row (or the coverage grid) treats Home Management as Hamilton's homemaking-support answer, that is wrong, and the `homemaking_support` cell may be an absence. **Needs a check against the row before edit.**"
ALREADY_CARRIED: yes — `prog_hamilton_home_management`
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Home Management is **teaching, not doing** — it does not do housework or personal care. If the row or the coverage grid slots it as `homemaking_support`, that cell is mis-filled and may in fact be an absence for Hamilton. The distinct, much lower income table is the second correction: a family screened against the Special Supports LIM would be told the wrong answer about eligibility.
SOURCE_SECTION: 00_browser_orchestrator.md — §B23 · 00_corrections.md — C4

---

### 43. Adult and Seniors Dental Health — TWO clinic sites, eligibility defined by exclusion
KIND: correction
CATCHMENT: City of Hamilton low-income adults.
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE for disability — and the exclusion is the operative fact. Quoted: "**For low-income adults who do not receive coverage through Special Supports and who do not have dental insurance**, the Public Health Services Dental Clinics provide free dental services such as dental exams, x-rays, fillings, extractions or removal of teeth, and cleanings. Services are available by appointment only." So an ODSP recipient covered through Special Supports is routed **away** from this clinic.
AGES: adults; 65+ routed to the Ontario Seniors Dental Care Program (single net income <$25,000 or couple <$41,500).
COST: Free. Interactions the page states: **Canadian Dental Care Plan "available for those with an annual income under $90,000"**.
ROUTE: Complete the Public Health Services Dental Clinic Application Form (PDF 95.87 KB); fax **905-546-2649**, mail or drop off to Robert Thomson Building, Dental Clinic, 110 King Street West, 3rd Floor, Hamilton ON L8P 3S6. The clinic calls you after approval to book. ⚠ **Two sites, not one:** **Mountain Dental Clinic, Unit 106 A-891 Upper James Street** and **Downtown Dental Clinic, 3rd Floor Jackson Square, 110 King Street West.** "Note: The locations are **fragrance / scent free environments**" — a real accessibility fact for chemical sensitivity and asthma.
URLS: https://www.hamilton.ca/people-programs/public-health/dental-health/adult-seniors-dental-health — LOADED-OK
CONTACT: booking and information **905-546-2424 ext. 3789**; fax 905-546-2649.
CURRENCY_EVIDENCE: page "**Date modified April 23, 2026**" (recorded in C6 for the paired dental pages).
FINDER_CONFIDENCE: C6 verbatim — "**Confidence: HIGH** on the facts; **MEDIUM-HIGH** that our single-clinic row is incomplete."
ALREADY_CARRIED: yes — `prog_hamilton_adult_dental_clinic`
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Two sites rather than one, plus an eligibility defined **by exclusion from Special Supports** — which means our ODSP population's dental answer is record 37, not this clinic. The scent-free environments line is a genuine accessibility fact worth carrying.
SOURCE_SECTION: 00_browser_orchestrator.md — §B28 · 00_corrections.md — C6

---

### 44. Emergency Dental Services (walk-in, same-day)
KIND: program
CATCHMENT: "low-income residents of the city of Hamilton with no other form of dental insurance or dental program coverage."
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE. What the source DOES say — all four criteria are: City of Hamilton resident · considered low-income · no dental insurance · no dental care program coverage. The browser pass's own note: "NO explicit disability eligibility — in scope as a low-income health benefit that our population uses heavily and that the Special Supports dental route does NOT cover for same-day emergencies."
AGES: not stated on this page.
COST: Free.
ROUTE: "Appointments are offered as **walk-in same day** Emergency Dental Service visits." **Arrive at 8:30 am**; "Visit times will be given to people with the most severe dental emergencies"; "You may not be given a visit time that day if our visit times are filled." **Mountain Dental Clinic — Mondays and Tuesdays ONLY** · **Downtown Dental Clinic — Wednesdays, Thursdays and Fridays ONLY** · **Seniors Bus at Dominic Agostino Riverdale Community Centre, 150 Violet Drive — the last Wednesday of each month**, but "Bus Out of service July 31. Visit our Downtown Dental Clinic."
URLS: https://www.hamilton.ca/people-programs/public-health/dental-health/emergency-dental-services — LOADED-OK
CONTACT: 905-546-2424 ext. 3789.
CURRENCY_EVIDENCE: page "**Date modified April 23, 2026**"; a dated service interruption ("Bus Out of service July 31").
FINDER_CONFIDENCE: high on the facts; browser pass marked it NEW.
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: `NO-ELIGIBILITY-PROSE` caps it at NEEDS-VERIFICATION. It is nonetheless the answer to a real question our population asks — where to go with a dental emergency today when Special Supports requires an application and approval first — and the day-of-week split between the two clinics is the operational detail.
SOURCE_SECTION: 00_browser_orchestrator.md — §B29

---

### 45. Mental Health Street Outreach Program (two teams: street outreach + intensive case management)
KIND: program
CATCHMENT: City of Hamilton Public Health.
DISABILITY_HOOK: "**Intensive case management** — **Public health nurses** work with people **age 16 and older with a serious mental health concern** and currently living in a home with a fixed address. Help to increase independence and participation in their community, as well as address health concerns. The team visits people in their home and in the community." (**Street outreach** — "For people **age 16 and older** who are homeless, staying in shelters or living on the street. Help to connect to income sources, health care, housing and support services.") Limit, quoted: "**We do not provide emergency or crisis services.**"
AGES: 16 and older, both teams.
COST: Free (City Public Health programme).
ROUTE: ⚠ **You cannot self-refer to the City programme directly** — "Contact **IntAC (Intensive Case Management Access Coordination)** Monday to Friday from 9am to 5pm for a referral… Call **905-528-0683 (direct private line)** · hpfs.on.ca". IntAC is hosted at Hamilton Program for Schizophrenia. Hours: street outreach Mon–Fri 08:30–21:00; intensive case management Mon–Fri 08:30–16:30.
URLS: https://www.hamilton.ca/people-programs/public-health/mental-health-services/mental-health-street-outreach-program — LOADED-OK
CONTACT: IntAC **905-528-0683**.
CURRENCY_EVIDENCE: page "**Date modified July 25, 2022**" — dated, but four years old; it evidences a last edit, not current operation.
FINDER_CONFIDENCE: high on the facts as published; browser pass: "Disability hook: 'a serious mental health concern' — which is exactly the functional-severity test our own `dx_severe_mental_illness` uses. In scope."
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Quoted in-population eligibility and a verifiable phone line, but the page is four years stale, so "dated evidence of operation" is not genuinely met. Verification is one call to IntAC on 905-528-0683 confirming both teams still run — which also confirms the referral gate, the fact most likely to waste a family's time.
SOURCE_SECTION: 00_browser_orchestrator.md — §B30

---

### 46. COAST, Barrett Centre for Crisis Support, ConnexOntario — named by the City, not carried
KIND: provider
CATCHMENT: Hamilton (COAST and Barrett Centre); province-wide (ConnexOntario).
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE. What the source DOES say: these three are named on the City's Mental Health Street Outreach page as the related bodies, in a context where the City states its own programme "does not provide emergency or crisis services" — i.e. these are the crisis route. No eligibility text for any of the three was captured.
AGES: not recorded.
COST: not recorded.
ROUTE: not recorded — only the names.
URLS: https://www.hamilton.ca/people-programs/public-health/mental-health-services/mental-health-street-outreach-program — LOADED-OK (the page naming them). No URL for any of the three bodies was fetched.
CONTACT: none recorded.
CURRENCY_EVIDENCE: NONE RECORDED (the naming page is dated 2022-07-25).
FINDER_CONFIDENCE: the browser pass recorded only "None carried — chase all three."
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Leads, not records — carried here so the names are not lost. **Crisis Outreach and Support Team (COAST)** is Hamilton's mobile crisis service and the **Barrett Centre for Crisis Support** is its crisis-bed/short-stay counterpart; both are named by the City itself as where its own programme stops. A crisis answer for Hamilton is incomplete without them, and neither is in the inventory.
SOURCE_SECTION: 00_browser_orchestrator.md — §B30 (closing paragraph)

---

### 47. Housing Emergency Fund — THREE doors, and the ODSP door is not the City
KIND: correction
CATCHMENT: "within the geographic boundaries of the City of Hamilton"; establishing a first residence or remaining in current housing.
DISABILITY_HOOK: "The Housing Emergency Fund (HEF) helps **Ontario Support Disability (ODSP) recipients**, Ontario Works (OW) recipients and people with low income maintain their existing housing or establish a new permanent residence." Benefit split by stream: "ODSP and OW recipients can receive help with **last month's rent, rent arrears, utility arrears**. People with low income can receive help with **utility and rent arrears**" — i.e. no last month's rent for the non-social-assistance stream.
AGES: none published.
COST: Maximum per household in a **24-month period**: Single **$3,000** · Couple **$4,000** · Family of 3 **$5,000** · Family of 4 **$6,000** · Family of 5+ **$7,000**. "Accommodation costs do not exceed **95% of your household income**." ⚠ "**The Housing Emergency Fund cannot reimburse funds to participants, friends, family or landlords. The funds can only be issued direct to the third party where they are owing.**"
ROUTE: ⚠ **THE ROUTING FACT — three different doors by who you are.** Ontario Works recipients → Housing Services Division, 350 King St East, Suite 110, Hamilton ON L8N 3Y3 · **905-546-4800** · housing@hamilton.ca. **Low-income and ODSP recipients → Hamilton Housing Help Centre, 119 Main St. East, Hamilton · 905-526-8100 · housinghelpcentre.ca.** **Indigenous community members → Hamilton Regional Indian Centre, 34 Ottawa St. N., Hamilton · 905-548-9593 · hric.ca.**
URLS: https://www.hamilton.ca/people-programs/housing-shelter/housing-supports/housing-emergency-fund — LOADED-OK (browser)
CONTACT: three, as above — 905-546-4800 (OW) · 905-526-8100 (ODSP/low-income) · 905-548-9593 (Indigenous).
CURRENCY_EVIDENCE: NONE RECORDED as a page date. ⚠ The page labels its low-income threshold table "**2022**" in one line and "**2023**" in the next — "do not publish a year we cannot pin."
FINDER_CONFIDENCE: C3 verbatim — "**Confidence: HIGH.** This is the single most consequential correction found so far: our whole population is ODSP, and the ODSP door is a different organisation."
ALREADY_CARRIED: yes — `prog_hamilton_housing_emergency_fund`
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Two corrections. First, the programme replaced two others — "**The Housing Emergency Fund has replaced the Housing Stability Benefit and Rent Ready programs**" — so any row naming those as live is wrong. Second and larger: **telling a Hamilton ODSP family to phone the City about this fund sends them to the wrong organisation.** The correct door is a community agency we do not carry (record 48). This settles the `housing_stability_fund` cell and independently confirms the Indigenous axis as a formal municipal delivery channel (record 49).
SOURCE_SECTION: 00_browser_orchestrator.md — §B35 · 00_corrections.md — C3

---

### 48. Hamilton Housing Help Centre
KIND: intake_routing
CATCHMENT: City of Hamilton; 119 Main St. East, Hamilton.
DISABILITY_HOOK: the hook is its published role, quoted from the City's own routing table — "**Low-income and ODSP recipients** → Hamilton Housing Help Centre, 119 Main St. East, 905-526-8100". It is the City's designated intake door for ODSP recipients seeking the Housing Emergency Fund. No eligibility prose from the Centre's own materials was captured (its site was not fetched).
AGES: none published.
COST: not published in the source.
ROUTE: 905-526-8100; walk-in address published by the City.
URLS: housinghelpcentre.ca — cited by the City, **not fetched** · https://www.hamilton.ca/people-programs/housing-shelter/housing-supports/housing-emergency-fund — LOADED-OK (the page that names it) · https://www.hamilton.ca/people-programs/housing-shelter/housing-supports/eviction-prevention — LOADED-OK (names a Housing Help Centre as a tenant resource)
CONTACT: **905-526-8100**; 119 Main St. East, Hamilton.
CURRENCY_EVIDENCE: NONE RECORDED.
FINDER_CONFIDENCE: C3 — "**Neither the Hamilton Housing Help Centre nor the Hamilton Regional Indian Centre is in the inventory** — both are new rows, not just a correction." HIGH that the City publishes it as the ODSP door.
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: A named organisation with a verified address and phone, published by the City as the intake channel our entire population must use for the Housing Emergency Fund — but its own site was never fetched, so there is no dated evidence and no first-party eligibility prose. Verification is one fetch of housinghelpcentre.ca. Independently surfaced twice in the browser pass (§B35 and §B26), which is a confidence signal.
SOURCE_SECTION: 00_browser_orchestrator.md — §B35 (b) and §B26 · 00_corrections.md — C3

---

### 49. Hamilton Regional Indian Centre (HRIC)
KIND: intake_routing
CATCHMENT: City of Hamilton; 34 Ottawa St. N., Hamilton.
DISABILITY_HOOK: the hook is its published role, quoted from the City's routing table — "**Indigenous community members** → Hamilton Regional Indian Centre, 34 Ottawa St. N., 905-548-9593". No eligibility prose from HRIC's own materials was captured (hric.ca was not fetched).
AGES: none published.
COST: not published in the source.
ROUTE: 905-548-9593; walk-in address published by the City.
URLS: hric.ca — cited by the City, **not fetched** · https://www.hamilton.ca/people-programs/housing-shelter/housing-supports/housing-emergency-fund — LOADED-OK (the page that names it)
CONTACT: **905-548-9593**; 34 Ottawa St. N., Hamilton.
CURRENCY_EVIDENCE: NONE RECORDED.
FINDER_CONFIDENCE: C3 — HIGH that the City publishes HRIC as the Indigenous delivery channel for the fund.
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Confirms the Indigenous axis as **a formal municipal delivery channel rather than a parallel community service** — the City routes its own housing fund through HRIC. Same gap as record 48: no first-party fetch, no dated evidence. Note the standing lesson the browser pass drew alongside it (record 62): the City's own "Indigenous Hub" page does not carry this; the services are on the programme pages.
SOURCE_SECTION: 00_browser_orchestrator.md — §B35 (b), cross-referenced §B38 · 00_corrections.md — C3

---

### 50. Residential Care Facilities Subsidy Program — the order of operations
KIND: correction
CATCHMENT: City of Hamilton. "There are **over 70 Residential Care Facilities in the City of Hamilton and over 40** Residential Care Facilities are part of the subsidy program."
DISABILITY_HOOK: "RCF's are buildings where people live and received 24-hour care services. RCF's can include **psychiatric care homes, homes for residents with developmental disabilities**, and/or geriatric care homes." Eligibility, quoted: "Eligibility for admission to a Residential Care Facility (RCF) is based on **functional assessments, not specific diagnoses**. This approach keeps the focus on meeting housing needs first." / "To reside in an RCF, an individual must meet the following criteria: **Be 18 years or older · Be able to maintain personal mobility at the time of admission · Require help with activities such as meals, medication, or personal care (as assessed by a healthcare professional)**". Limit: "The program **does not cover specialized health or therapy services**. These are provided separately through provincial programs such as: Health care · Mental health services · **Developmental services**."
AGES: 18+.
COST: Subsidy toward residential care fees (amount not published in the source). Admission needs a **Schedule 20 assessment** by a healthcare professional. Forms published: Schedule 20 Assessment Form · Release of Information Form · Transfer Sheet · Report of Assault, Injury or Death.
ROUTE: ⚠ **the order is the opposite of what families assume** — 1. Connect with an RCF that is part of the Subsidy Program and ask about vacancies. 2. Tour the home and discuss suitability with the Operator. 3. Have a Schedule 20 assessment completed and return it to the Operator. 4. Once approved and admitted, **the Operator** makes the referral to the RCF Subsidy Program. 5. City case workers schedule an intake appointment to review income and assets. **The family finds and secures the bed first; the subsidy is applied afterwards, by the operator, not by the family.**
URLS: https://www.hamilton.ca/people-programs/housing-shelter/housing-supports/residential-care-facilities-subsidy-program — LOADED-OK (browser)
CONTACT: rcfsubsidy@hamilton.ca. Facility complaints (cleanliness, food, fire safety, health and safety, infestation, maintenance): **905-546-2026**, Mon–Fri 08:30–16:30, rcflicensing@hamilton.ca.
CURRENCY_EVIDENCE: NONE RECORDED as a page date; the published 44-facility directory with current operator phone numbers (record 51) is the strongest currency signal.
FINDER_CONFIDENCE: C10 verbatim — "**Confidence: HIGH.** Mostly DEPTH; the 'mobility at admission' exclusion is the correction."
ALREADY_CARRIED: yes — `prog_hamilton_rcf_subsidy`
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Getting the order of operations wrong wastes the entire process, and no directory carries it. "**Be able to maintain personal mobility at the time of admission**" is an exclusion that will surprise families of non-ambulatory adults and is not in the programme's title — the project's signature failure mode, caught here before it reached a row. The "functional assessments, not specific diagnoses" line is unusually good eligibility prose and worth quoting to families directly.
SOURCE_SECTION: 00_browser_orchestrator.md — §B37 (a)(b)(c) · 00_corrections.md — C10

---

### 51. The 44 subsidised Residential Care Facilities — the City's own accessibility rating per home
KIND: depth
CATCHMENT: City of Hamilton, by ward.
DISABILITY_HOOK: the directory itself is the disability data — the City publishes an **Accessibility** column and a **Demographic** column for every subsidised home, alongside ward, facility, address, operator name and phone/email.
AGES: several homes are restricted to 55+ (Residence on Catherine, Residence on Aikman, Residence on Main, St. Thomas Mill); others are sex-restricted (Male or Female only).
COST: n/a — this is the facility directory behind record 50.
ROUTE: contact the operator directly (phone/email published per facility); admission precedes subsidy (record 50).
URLS: https://www.hamilton.ca/people-programs/housing-shelter/housing-supports/residential-care-facilities-subsidy-program — LOADED-OK (browser)
CONTACT: rcfsubsidy@hamilton.ca; licensing/complaints 905-546-2026.
CURRENCY_EVIDENCE: the directory publishes current operator names, phone numbers and emails for all 44 homes — no page date captured.
FINDER_CONFIDENCE: high — transcribed from the City's own published table.
ALREADY_CARRIED: no — the subsidy programme is carried (`prog_hamilton_rcf_subsidy`); the facility directory and its accessibility ratings are not
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: ⚠ **Read the accessibility column as a whole and it is a finding in its own right: of 44 subsidised Residential Care Facilities, exactly ONE is rated "Fully" accessible (Residence on Aikman — and it is 55+), about a dozen are "Limited", and the rest are "Not Accessible."** Hamilton's subsidised supportive-housing stock is effectively closed to wheelchair users under 55. That is a verified-by-the-City fact, published by the City, and no directory states it. Two structural notes: **Kelly's Residence operates 8 of the 44**, and **Indwell Community Homes** appears in the list (record 52). Ratings as published, compressed (ward | facility | accessibility | demographic): 1 Pat's Lodging Home Not Accessible F/M · 1 Queen's Lodge Not accessible Male · 1 West Valley Suites Not Accessible F/M · 2 Bold Street Residence Not Accessible F/M · 2 Evergreen Manor Limited F/M · 2 Faith Hope Manor Not Accessible F/M · 2 Gradatim Retirement Home Limited F/M · 2 Kelly's Residence-Robinson Not Accessible Male · 2 Kelly's Residence-West Not Accessible F/M · 2 Maxwell's Retirement Home Limited F/M · 2 Residence on Catherine Limited F/M (55+) · 2 Sampaguita Lodging Home Not Accessible F/M · 2 St. Andrew's Lodge Not Accessible F/M · 2 Sunrise Lodge Not Accessible F/M · 2 Verolen's Rest Home Not Accessible F/M · 2 Wellington Lodge Not Accessible F/M · 2 YWCA-West Place Limited Female · 3 Adelaide's Residence Limited F/M · 3 East Avenue Place Limited F/M · 3 Gage Park Lodge Not Accessible F/M · 3 Indwell Community Homes Limited (elevator) F/M · 3 J&M Rest Home Not Accessible Male · 3 Jerelday Lodge Not Accessible F/M · 3 Kelly's Residence-Main Limited F/M · 3 Kelly's Residence-Proctor/Rutherford/Sherman/Stinson/Victoria all Not Accessible F/M · 3 Mabuhay Lodge Not Accessible F/M · 3 Main East Rest Home Not Accessible F/M · 3 Maple Crest Manor Not Accessible F/M · **3 Residence on Aikman Fully (elevator) F/M (55+)** · 3 Residence on Victoria I Limited F/M · 3 Residence on Victoria II Limited F/M · 3 St. Clair Lodge Not Accessible Female · 3 St. Patrick's Lodge Not Accessible Male · 4 Residence on Main Limited F/M (55+) · 5 Sunnyside Lodge Not Accessible F/M · 8 CLS Retirement Home Not Accessible F/M · 13 Elm Villa Retirement Home Limited F/M · 13 Governor's Manor Not Accessible Male · 14 Olga Stella Manor Not Accessible Male · 15 St. Thomas Mill Retirement Residence Limited (elevator) F/M (55+).
SOURCE_SECTION: 00_browser_orchestrator.md — §B37 (d) · 00_corrections.md — C10

---

### 52. Indwell Community Homes
KIND: provider
CATCHMENT: Hamilton, ward 3 (as listed in the RCF subsidy directory).
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE. What the source DOES say: Indwell appears as one of the 44 subsidised Residential Care Facilities, rated "Limited (elevator)" accessibility, demographic F/M — and RCFs are defined by the City as including "psychiatric care homes, homes for residents with developmental disabilities". No Indwell first-party material was fetched.
AGES: not recorded.
COST: RCF subsidy applies (record 50).
ROUTE: via the RCF admission route — contact the operator directly.
URLS: https://www.hamilton.ca/people-programs/housing-shelter/housing-supports/residential-care-facilities-subsidy-program — LOADED-OK (the page listing it). No Indwell URL was fetched.
CONTACT: operator phone/email published in the City's directory (not transcribed into the source).
CURRENCY_EVIDENCE: NONE RECORDED.
FINDER_CONFIDENCE: browser pass — "**Indwell Community Homes** — a significant supportive-housing provider — appears here and is **not in our inventory**."
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: A supportive-housing provider surfaced only as a row in a City table, with no first-party fetch and no eligibility prose. Worth a proper look because supportive housing for adults with mental health and developmental disabilities is a thin part of the Hamilton picture, and record 51 shows how thin the accessible stock is.
SOURCE_SECTION: 00_browser_orchestrator.md — §B37 (d)

---

### 53. Xperience Annex Youth Navigator
KIND: program
CATCHMENT: Hamilton Central Library, 55 York Blvd, 4th Floor (at Circuit 4.0), Hamilton ON L8R 3K1.
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE on the programme page. What the sources DO say, and **they disagree with each other**: the Xperience Annex page itself lists only "Goal setting · Problem-solving · Time management · **Stress management** · Self-esteem building", while `/people-programs/youth-services` says the same navigator "Supports youth ages 14-29 in the areas of employment, housing, education, training, **mental health, addictions**, leadership, and community engagement." Neither states a disability eligibility route.
AGES: ⚠ **the City's own pages contradict each other — 14–29 on the Youth Services index, 16–29 on the Xperience Annex page** ("Are you between the ages of 16 and 29?").
COST: Free.
ROUTE: In-person Tuesdays and Thursdays 09:00–17:00; virtual Monday, Wednesday, Friday 09:00–17:00. "our **Youth Navigator** is available to connect with you… a safe, confidential space where you can seek guidance."
URLS: https://www.hamilton.ca/city-council/plans-strategies/strategies/youth-strategy/xperience-annex-youth-support-hamilton — LOADED-OK · https://www.hamilton.ca/people-programs/youth-services — LOADED-OK
CONTACT: **Erin Goetz, Youth Navigator, 905-973-5636**, xperienceannex@hamilton.ca
CURRENCY_EVIDENCE: page "Date modified September 25, 2024".
FINDER_CONFIDENCE: browser pass — "Disposition NEEDS-VERIFICATION; a phone call settles both." Corrections tail — "One call to 905-973-5636 settles it. → phone ledger."
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: PHONE
RATIONALE: Two questions, one call to 905-973-5636: (1) which age band is right, 14–29 or 16–29; (2) whether the navigator does in fact cover mental health and addictions as the index claims but the programme page does not. Until then the record has no disability eligibility prose and cannot ship. The 14/16–29 band matters because it spans the 18-transition cliff.
SOURCE_SECTION: 00_browser_orchestrator.md — §B32 and §B24 · 00_corrections.md — "Flagged and NOT yet a correction", second item

---

### 54. The Centre: Youth Recreation — accessibility ratings per youth space
KIND: program
CATCHMENT: City of Hamilton dedicated youth spaces: **Ancaster Rotary Centre** (385 Jerseyville Rd West) · **Bernie Morelli Recreation Centre** (876 Cannon St. East) · **Huntington Park Recreation Centre** (87 Brentwood Dr) · **Winona Community Centre** (255 Winona Rd).
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE. What the source DOES say is an accessibility rating per site — a scheme the City "does not use anywhere else in recreation": Ancaster Rotary Centre "Accessibility: **Medium** (limited to no barriers)" · Bernie Morelli "Accessibility: **High** (limited to no barriers and **adapted equipment**)" · Huntington Park "Accessibility: **High** (limited to no barrier and adapted equipment)". The City holds a **Platinum "Youth Friendly Community" designation through Playworks / Parks and Recreation Ontario**.
AGES: 12–17 for drop-in and registered programmes.
COST: Drop-in free; "Youth Rec Week is now all Summer long… free events for young people 12-17… NEW – Summer Day Trips… supervised and include transportation. Registration Required. Fees Apply. Limited Spaces."
ROUTE: youth@hamilton.ca; all sites 905-546-3747.
URLS: https://www.hamilton.ca/things-do/recreation/programs/centre-youth-recreation — LOADED-OK
CONTACT: youth@hamilton.ca; 905-546-3747.
CURRENCY_EVIDENCE: NONE RECORDED as a page date; a current seasonal notice ("Youth Rec Week is now all Summer long", NEW Summer Day Trips).
FINDER_CONFIDENCE: high on the facts; no disability eligibility on the page.
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: `NO-ELIGIBILITY-PROSE` — it is a general youth recreation brand. Its value to us is the **per-site accessibility rating with "adapted equipment" named at two sites**, which is exactly the fact a parent of a physically disabled teenager needs and which nothing else in the sweep provides. Verify whether the 1:1 Support Program (record 24) extends to The Centre's drop-in programming.
SOURCE_SECTION: 00_browser_orchestrator.md — §B39 (indexed at §B24)

---

### 55. Hamilton youth-services index — YSAN, the Child and Youth Network, and the other named bodies
KIND: provider
CATCHMENT: City of Hamilton; the City Youth Strategy covers **ages 14–29**.
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE. The browser pass is explicit: "**None carries disability eligibility prose on this index page** — NO-ELIGIBILITY-PROSE, all NEEDS-VERIFICATION, but YSAN and the Child and Youth Network are high-value snowball seeds."
AGES: 14–29 (Youth Strategy).
COST: not published on the index.
ROUTE: index page only.
URLS: https://www.hamilton.ca/people-programs/youth-services — LOADED-OK · https://www.hamilton.ca/city-council/plans-strategies/strategies/community-safety-and-well-being-plan/hamiltons-child-and — enumerated in the IA harvest, not fetched
CONTACT: none recorded for the bodies named.
CURRENCY_EVIDENCE: NONE RECORDED.
FINDER_CONFIDENCE: high that the bodies are named by the City; nothing verified about any of them.
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Carried so the names are not lost. Named on the index and not in the inventory: **Youth Serving Agencies Network (YSAN)** (an agency index — a snowball seed), **Hamilton's Child and Youth Network** (a collaborative of community organisations), **Hamilton Public Library Teen Services**, Advanced Leadership Programs, Public Health Services in Schools (Health Action Teams, **dental and vision screening**, immunizations), and **LEAP** (Learning, Earning and Parenting — also enumerated in the IA harvest at `/people-programs/financial-stability-supports/support-programs/learning-earning-and-parenting`, never read). Plus records 29, 53 and 54, which are indexed here and modelled separately.
SOURCE_SECTION: 00_browser_orchestrator.md — §B24 (and §A3)

---

### 56. EarlyON "Ask A Professional" — the specialized developmental stream
KIND: program
CATCHMENT: "**monthly at select EarlyONs**" across Hamilton.
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — the session is open to any family, with no disability gate. What the source DOES say is eligibility-by-function, quoted: "a **Speech-Language Pathologist, Resource Consultant, Mental Health Counsellor, Home Management Worker, Subsidy Eligibility Worker, and Newcomer Vaccine Ambassador** are available monthly at select EarlyONs to answer questions about child development and well-being." Per professional: **Speech-Language Pathologist** — "Do you wonder if your child should be using more words or talking more clearly at this point in their preschool development? … Would you like more information about the **Early Words Preschool Speech/Language Program**?" · **Resource Consultant** — "Do you have questions about your child's development? … Are you looking for strategies to address behaviour? Do you need tips on preparing your child for school?" · **Mental Health Counsellor** — "Do you have questions about your child's social, emotional and/or behavioural concerns? … Are you looking for a **referral to community services for assessment and treatment options**?"
AGES: "Bring your child (**ages 0 to 6**)".
COST: "**for free. No pre-registration required.**"
ROUTE: Walk in to a hosting EarlyON on a session date. ⚠ **The published session schedule is stale** — sessions listed are dated Thursday June 18 / June 25 against a page modified 2026-06-10. The *programme* is current; the *calendar* is two months old. Phone the host EarlyON rather than trusting the table. Note `Queen St. EarlyON … PROGRAM CANCELLED` appears in the schedule while the locations page says Queen Street is "Now open Monday to Friday" — the cancellation is of the Ask-a-Professional session, not the centre.
URLS: https://www.hamilton.ca/people-programs/early-years-child-care/early-years-services/early-years-programs-services — LOADED-OK · https://www.hamilton.ca/people-programs/early-years-child-care/early-years-services/earlyon-child-and-family-centres — LOADED-OK
CONTACT: per-site phone and email published on the locations page (see record 58); KEyON sign-in at keyon.ca.
CURRENCY_EVIDENCE: page "**Date modified June 10, 2026**" — but the session calendar on it is stale (June dates).
FINDER_CONFIDENCE: high that the programme runs; low on the published calendar.
ALREADY_CARRIED: no — this **settles the assigned axis (c) "EarlyON specialized developmental streams"**
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: `NO-ELIGIBILITY-PROSE` caps it, and the schedule is demonstrably stale. But substantively this is the closest thing Hamilton publishes to a free, no-referral developmental-concern front door for 0–6: a parent worried about speech or behaviour can talk to an SLP or a Resource Consultant without a referral, a diagnosis or a wait. Verification is a call to a host EarlyON for the current session calendar.
SOURCE_SECTION: 00_browser_orchestrator.md — §B27 (i)

---

### 57. Early Words Preschool Speech and Language Program
KIND: program
CATCHMENT: Hamilton (named as the local Preschool Speech and Language programme).
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE. What the source DOES say is a single mention inside the SLP's Ask-a-Professional blurb: "Would you like more information about the **Early Words Preschool Speech/Language Program**?" The browser pass's instruction: "**Early Words is named as Hamilton's Preschool Speech and Language programme. Chase it as a separate entity.**"
AGES: preschool (implied by the programme type; not stated).
COST: not published in the source.
ROUTE: not published in the source.
URLS: no Early Words URL was fetched. Named on https://www.hamilton.ca/people-programs/early-years-child-care/early-years-services/early-years-programs-services — LOADED-OK
CONTACT: none recorded.
CURRENCY_EVIDENCE: NONE RECORDED (the naming page is dated 2026-06-10).
FINDER_CONFIDENCE: high that the programme exists and is Hamilton's PSL programme; nothing else verified.
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: A named lead only — but Preschool Speech and Language is a standard Ontario programme family and its Hamilton delivery agent is a real gap in the inventory. One fetch of the Early Words site would model it properly. Recorded so the name is not lost.
SOURCE_SECTION: 00_browser_orchestrator.md — §B27 (i)

---

### 58. EarlyON sites — per-site physical accessibility descriptions and current closures
KIND: depth
CATCHMENT: ~35 EarlyON sites across Hamilton, each with address, phone, email and a written access note.
DISABILITY_HOOK: the access notes are the disability data, quoted from the locations page: `N2N Athens Street EarlyON, 28 Athens St., 289-775-7971 — "Second Floor, Lending Library Hallway, Main Room 1, **not fully accessible**"` · Bernie Morelli "second floor… staircase on the left or the **elevator** beside the reception desk, Room #213" · Binbrook, St. David, St. Patrick, St. Thomas and Holy Name of Jesus each stated "**Fully accessible**" · Queen Street "accessible ramp to right of stairs" · Niwasa "**fully accessible ramp entrance … around back of the building, far side of playground**" · Dundas Lions "second floor… accessible with elevator access".
AGES: EarlyON serves 0–6.
COST: Free.
ROUTE: Sign-in is via **KEyON** (keyon.ca); all virtual programming is listed under "City of Hamilton → Virtual Programming"; all adults attending must have a KEyON account (since 2022-05-02).
URLS: https://www.hamilton.ca/people-programs/early-years-child-care/early-years-services/earlyon-child-and-family-centres — LOADED-OK (35.6 KB page)
CONTACT: per-site phone and email published on the page.
CURRENCY_EVIDENCE: current dated closures published on the page — Churchill Park EarlyON "Temporarily Closed — families can attend the nearby 1900 Main West site"; Valley Park "Temporarily closed after June 24 for the summer. Families can visit St. James school at 29 John Murray St. for EarlyON programming starting **July 2**"; ON y va de Notre-Dame Hamilton "**TEMPORARILY CLOSED**".
FINDER_CONFIDENCE: high — transcribed from the City's own locations page.
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: A parent pushing a wheelchair or a stroller needs to know which EarlyON is on a second floor without an elevator before they travel there — and the City publishes exactly that, site by site, in prose no directory carries. Best used as depth attached to an EarlyON answer rather than 35 rows.
SOURCE_SECTION: 00_browser_orchestrator.md — §B27 (ii)

---

### 59. Niwasa Kendaaswin Teg EarlyON and Kanétskare EarlyON (Indigenous-led sites)
KIND: provider
CATCHMENT: Hamilton. `Niwasa EarlyON, 24 Smith Ave., Hamilton, 905-549-4884 ext. 0` and `Kanétskare EarlyON, 251 Duke Street, 905-574-9344 ext. 1162`.
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE. What the source DOES say: Niwasa "also hosts Ask-a-Professional with an **SLP and Resource Consultant**" (record 56), and its access note reads "**fully accessible ramp entrance … around back of the building, far side of playground**". These are Indigenous-led EarlyON hosts, not disability programmes.
AGES: 0–6 (EarlyON).
COST: Free.
ROUTE: Walk-in EarlyON programming; KEyON account required.
URLS: https://www.hamilton.ca/people-programs/early-years-child-care/early-years-services/earlyon-child-and-family-centres — LOADED-OK (the page listing them). No first-party Niwasa or Kanétskare URL was fetched.
CONTACT: Niwasa 905-549-4884 ext. 0; Kanétskare 905-574-9344 ext. 1162.
CURRENCY_EVIDENCE: NONE RECORDED beyond the page's currency (record 58).
FINDER_CONFIDENCE: high that the sites exist and host the developmental stream; no first-party verification.
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Contributes to the assigned Indigenous axis (a). Niwasa is doubly relevant — an Indigenous-led host that also runs the SLP/Resource Consultant sessions and publishes an accessible entrance. Verification is a first-party fetch of Niwasa Kendaaswin Teg's own site to see what else it runs.
SOURCE_SECTION: 00_browser_orchestrator.md — §B27 (ii), axis (a)

---

### 60. "ON y va" francophone EarlyON network — Centre de Santé Communautaire Hamilton/Niagara
KIND: provider
CATCHMENT: Hamilton, francophone. `ON y va du CSCHN rue Barton Est, 1320 Barton Street East, 905-528-0163 x3228 or x3297` · `ON y va Gage Park, 1000 Main Street East, 905-528-0163` · `ON y va de Notre-Dame Hamilton — **TEMPORARILY CLOSED**, Notre Dame Catholic Elementary School, 400 Cumberland Avenue, 905-549-3383`.
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE. What the source DOES say: these are the francophone EarlyON sites, run from the **Centre de Santé Communautaire Hamilton/Niagara**. No disability programme or eligibility is recorded.
AGES: 0–6 (EarlyON).
COST: Free.
ROUTE: Walk-in EarlyON programming.
URLS: https://www.hamilton.ca/people-programs/early-years-child-care/early-years-services/earlyon-child-and-family-centres — LOADED-OK. No CSCHN first-party URL was fetched.
CONTACT: 905-528-0163 (x3228 / x3297); 905-549-3383 (Notre-Dame site, currently closed).
CURRENCY_EVIDENCE: the published closure of the Notre-Dame site is a current, if undated, operational fact.
FINDER_CONFIDENCE: high that the sites exist; no first-party verification.
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Contributes to the assigned francophone axis (b). The **Centre de Santé Communautaire Hamilton/Niagara** is the body worth chasing — a francophone community health centre is likely to run more than EarlyON sites, and nothing francophone is in the Hamilton inventory except the two school boards.
SOURCE_SECTION: 00_browser_orchestrator.md — §B27 (ii), axis (b)

---

### 61. BGC Hamilton-Halton (EarlyON operator)
KIND: provider
CATCHMENT: Hamilton. Ellis site, 45 Ellis Ave, 905-549-2814 ext. 230; Sanford site, 735 King St E, ext. 303.
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE. What the source DOES say: BGC Hamilton-Halton is named as an EarlyON operator running two sites, listed among "**Operators worth carrying as providers**".
AGES: 0–6 at the EarlyON sites.
COST: Free (EarlyON).
ROUTE: per-site phone.
URLS: https://www.hamilton.ca/people-programs/early-years-child-care/early-years-services/earlyon-child-and-family-centres — LOADED-OK. No BGC first-party URL was fetched.
CONTACT: 905-549-2814 ext. 230 (Ellis); ext. 303 (Sanford).
CURRENCY_EVIDENCE: NONE RECORDED.
FINDER_CONFIDENCE: the browser pass listed it as an operator worth carrying; nothing verified beyond the listing.
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: A named multi-site community operator with no eligibility prose and no first-party fetch. Recorded so the name is not lost; a first-party check would show whether it runs anything disability-specific.
SOURCE_SECTION: 00_browser_orchestrator.md — §B27 (ii), "Operators worth carrying as providers"

---

### 62. VERIFIED ABSENCE — the City's "Indigenous Hub" carries no services
KIND: absence
CATCHMENT: hamilton.ca.
DISABILITY_HOOK: n/a — a structural absence.
AGES: n/a
COST: n/a
ROUTE: n/a. The City's Indigenous-services routes found in this sweep are elsewhere: **Hamilton Regional Indian Centre** as a named delivery channel on the Housing Emergency Fund page (record 49), and **Niwasa** and **Kanétskare** as EarlyON host sites (record 59).
URLS: https://www.hamilton.ca/people-programs/inclusion-diversity-equity-accessibility/indigenous-relations/indigenous-hub — LOADED-OK (browser)
CONTACT: indigenousrelations@hamilton.ca (the Urban Indigenous Strategy contact — the only contact on the page).
CURRENCY_EVIDENCE: NONE RECORDED.
FINDER_CONFIDENCE: high — established by a direct browser read of the whole page.
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: METHOD — the orchestrator opened the page named for the population and read its complete contents: "Despite the name, the 'Indigenous Hub' is a **reading list** — books, films, HPL collections, #IndigenousReads. **No services, no agencies, no contacts.**" This is a second instance of the standing lesson that records 20 and 62 jointly establish for Hamilton: **the page named for a population is not where that population's services are.** For a crawl strategy that matters more than the page does.
SOURCE_SECTION: 00_browser_orchestrator.md — §B38

---

### 63. Special-needs resourcing in licensed child care — NOT FOUND on hamilton.ca (flagged, NOT asserted as an absence)
KIND: absence
CATCHMENT: City of Hamilton licensed child care.
DISABILITY_HOOK: n/a — this is a search result, not a programme. In Toronto the equivalent is a named programme ("Every Child Belongs") with five contracted agencies.
AGES: n/a
COST: n/a
ROUTE: The only trace found is the **Resource Consultant** who appears at EarlyON "Ask a Professional" sessions (record 56), and the **Resource Teachers** named on the Child Care Services Referral (record 13) and on Red Hill Family Centre's staff list (record 18).
URLS: https://www.hamilton.ca/people-programs/early-years-child-care/child-care-services/financial-support-child-care — LOADED-OK · https://www.hamilton.ca/build-invest-grow/operating-business/child-care-licensees/child-care-fee-assistance — LOADED-OK · CWELCC page — LOADED-OK. **All three of the City's child-care pages were read and none publishes a special-needs resourcing programme.**
CONTACT: n/a
CURRENCY_EVIDENCE: NONE RECORDED.
FINDER_CONFIDENCE: the browser pass is explicit — "This is a real gap in the City's own publishing and a named question for the finders/critic, **NOT yet an absence**."
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: **Deliberately NOT dispositioned ABSENCE**, per the runbook v1.9 rule that a not-found is not a verified absence. The method so far is a browser read of all three City child-care pages plus the IA harvest — good coverage of hamilton.ca, but the programme may exist under a contracted agency's name (as in Toronto) rather than the City's. Resolving it needs a call to child care fee subsidy (905-546-4870) or a check of the Hamilton EarlyON/child-care agency set. Record 13 is the closest thing found and is a different mechanism (a referral gate into subsidy, not resource consultation).
SOURCE_SECTION: 00_browser_orchestrator.md — §B40 and §C tally item (3)

---

### 64. Municipal vulnerable-person registry — NOT FOUND on hamilton.ca (flagged, NOT asserted as an absence)
KIND: absence
CATCHMENT: City of Hamilton.
DISABILITY_HOOK: n/a — a search result.
AGES: n/a
COST: n/a
ROUTE: n/a. The nearest City artefact is the Medical Emergency Information Program (record 19), which **is not a vulnerable persons registry** — both sources say so explicitly.
URLS: https://www.hamilton.ca/home-neighbourhood/emergency-services/paramedics/medical-emergency-information-program — LOADED-OK. Hamilton Police was **not swept** by either source.
CONTACT: n/a
CURRENCY_EVIDENCE: NONE RECORDED.
FINDER_CONFIDENCE: both sources agree and both decline to assert. Browser pass: "No municipal vulnerable-person registry was found on this branch — the police service is the usual host. Flagged for a finder/critic check, **NOT asserted as an absence yet**." Corrections tail: "the usual host is the police service (Hamilton Police), which was not swept by the browser pass. **Not asserted as an absence.**"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: **Deliberately NOT dispositioned ABSENCE.** The likely host — Hamilton Police Service — was never swept, so the search space was not covered; calling this an absence would be exactly the fetch-only "not found" that runbook v1.9 stopped counting as a verified absence. One sweep of hamiltonpolice.on.ca settles it. Independently flagged by both sources, which is why it is here rather than buried.
SOURCE_SECTION: 00_browser_orchestrator.md — §B6 and §C "Not swept" · 00_corrections.md — "Flagged and NOT yet a correction", third item

---

### 65. City Enrichment Fund — Community Services stream
KIND: depth
CATCHMENT: City of Hamilton community organisations (a grant programme, not a family benefit).
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE for individuals — this funds organisations, not people. What the source DOES say: the programme funds under streams including "No one is hungry or without shelter" and an **IDEA (Inclusion, Diversity, Equity and Accessibility)** framework, plus a NEW Community Services Organizational Capacity Building Stream.
AGES: n/a
COST: n/a to a family.
ROUTE: **2026 CEF intake is CLOSED.** Interactive web maps publish 2024 requests and total funding by ward, programme area and funding stream.
URLS: https://www.hamilton.ca/people-programs/community-funding-grant-programs/city-enrichment-fund/cef-community-services — LOADED-OK
CONTACT: Grants Coordinator **289-260-8119**, cef@hamilton.ca
CURRENCY_EVIDENCE: "2026 CEF intake is CLOSED"; funding maps dated 2024.
FINDER_CONFIDENCE: high on the facts; the browser pass recorded it as a lead only.
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Out of scope as a row — the standing facts bar a funder sweep, and the province-wide funder register is already built. Kept because **the grantee list is reachable through the published maps**, which makes it a programme index for local disability agencies — a lead for the snowball finder, not a benefit. Recorded so nobody re-hunts it as a funder.
SOURCE_SECTION: 00_browser_orchestrator.md — §B41 (and the standing facts in 00_inventory_hamilton.md)

---

## APPENDIX A — named in the sources but NOT turned into records, and why

**Method findings (not candidates).** These belong in the runbook, not in a candidate pool:
- **hamilton.ca's block is USER-AGENT based, not a WAF.** `curl -A "<Chrome UA>" -L` returns 200 with full server-rendered Drupal 10 HTML, accordion bodies included. Established independently by finders 01 and 03 within the hour. Generalisable rule: **before assigning a browser, spend one probe on a normal User-Agent.** (01_municipal_hunt.md; 00_browser_orchestrator.md §A correction block)
- **Sitemap vs mega-menu.** `https://www.hamilton.ca/sitemap.xml` → a `simple_sitemap` index of 3 child sitemaps holding **5,024 URLs**; the home-page mega-menu yields **1,487 unique in-site paths** (3.4× fewer). Both were used; they answer different questions — the sitemap is the enumeration, the mega-menu is what a person can reach by clicking. Top-level split: city-council 3680 · home-neighbourhood 377 · people-programs 345 · build-invest-grow 298 · things-do 224 · environmental-assessments 47 · alert 17. (01_municipal_hunt.md; §A)
- **Same-origin `fetch()` from an already-loaded page defeats a WAF** — several pages per tool call, with accordion content. (§B3)
- **Site search is blocked** — `GET /search?q=…` returns **403** even from an in-page same-origin fetch. (§B42)
- **The collapsed-accordion trap, measured:** Special Supports `article.innerText` 2,199 chars vs `innerHTML` 32,246. (§B2 — carried into record 21)
- **Cost accounting:** the orchestrator's browser pass cost ~50 tool calls to obtain content a UA header would have served. (§A, §C)

**Paths enumerated in the IA harvest (§A3) but never fetched** — no fields exist for any of them, so a record would be a name and nothing else:
`support-programs/learning-earning-and-parenting` (LEAP) · `support-programs/free-menstrual-products` · `support-programs/holiday-registry` · `housing-supports/veteran-homelessness-program` · `tenant-landlord-resources/tenant-support-program` · `tenant-landlord-resources/tenant-defence-fund-pilot-program` · `child-care-services/child-care-subsidy-calculator` · `operating-business/earlyon-child-and-family-centre-service-providers` (+5 children) · `public-health/visual-health` and `healthy-schools/…/visual-health` · `public-health/parenting/car-seat-support` · `parenting/childrens-mental-health` · `parenting/parenting-groups-hamilton` · `healthy-schools/…/public-health-nurses` · `getting-around/walking-pedestrians/accessible-pedestrian-signals` · `business-licences/accessible-taxicab-owner-licence` (+ feedback form) · `driving-traffic/taxi-services-hamilton` · `hsr/fares/fares-photo-ids` · `hsr/fares/presto-cards` · `hsr/accessible-transit/accessible-low-floor-buses` · `hsr/accessible-transit/darts` · `streets-sidewalks/sidewalk-snow-clearing` · `recreation/customer-service/how-register` · `recreation/customer-service/swimming-policies-guidelines` · the accessibility-tree pages under `inclusion-diversity-equity-accessibility/accessibility-services` (covered structurally by record 20).

**Explicitly not swept by either source** (recorded in §C so a later pass knows the boundary): **Hamilton Police** (the likely vulnerable-person registry host — record 64), **Hamilton Public Library accessibility services**, the **RCF FAQ accordions** (Resident Rights and Responsibilities · How long can I live in an RCF · What can I expect · Eviction / notice to vacate · What rules guide all RCFs · Public Health Inspections · Is a municipal business licence required — all present in the HTML and browser-readable), the **CEF grantee maps**, and the **~1,450 IA paths outside the keyword filter**.
