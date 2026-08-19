# Hamilton W0P2 — FINDER 01 MUNICIPAL — CANDIDATES
Status: IN PROGRESS (written early, re-saved as work proceeds)
Method note: hamilton.ca's WAF is USER-AGENT based only. `curl -A <Chrome UA> -L` returns
full server-rendered Drupal 10 HTML including accordion bodies. Every URL below was
fetched that way and the body text extracted locally. Sitemap: 5,024 URLs, 3 child sitemaps.

---

### Hidden Disabilities Sunflower on HSR
- **What it is:** A free lanyard or wristband a rider with a non-visible disability can wear so HSR operators and staff know they may need extra time or help, without having to explain their disability.
- **Who runs it:** City of Hamilton — Hamilton Street Railway (HSR), municipal transit (single-tier).
- **Catchment:** HSR service area — City of Hamilton. Items picked up at HSR Customer Service, Hamilton GO Centre, 36 Hunter Street East, Hamilton.
- **Disability hook:** QUOTED — "A non-visible disability can include, but is not limited to, autism, anxiety, chronic pain, hearing or vision loss, dementia, epilepsy, learning difficulties, and mental health conditions. These disabilities can affect how someone moves, communicates or travels." … "If you have a non-visible disability and would benefit from extra support when travelling, get your Sunflower lanyard or wristband by visiting HSR Customer Service." … "You do not need to explain your disability to wear the Sunflower."
- **Ages:** none published — no age limit stated.
- **Cost / value:** no fee stated for the item. Explicit limit: "The Sunflower program is not a fare program and regular HSR fares still apply."
- **How to apply:** No application. Walk in to HSR Customer Service at Hamilton GO Centre, 36 Hunter Street East, and ask for a lanyard or wristband. No proof of disability required.
- **URLs:** https://www.hamilton.ca/home-neighbourhood/hsr/riding-hsr/hidden-disabilities-sunflower-hsr — LOADED-OK (200, curl+Chrome UA) · parent https://www.hamilton.ca/home-neighbourhood/hsr/riding-hsr — LOADED-OK · https://hdsunflower.com/ — cited by the City, not independently loaded
- **Contact:** 905-528-4200; HSR customer service email is Cloudflare-obfuscated on the page (renders as an mailto behind `/cdn-cgi/l/email-protection`) — needs a browser to read; address 36 Hunter Street East, Hamilton. From the program page itself.
- **Currency evidence:** page "Date modified January 02, 2026". Program described as live ("HSR is proud to support…"), with a current pickup location.
- **Confidence:** high. Own-source City page, recently dated, concrete pickup route.
- **Modality + provenance:** 01 MUNICIPAL — sitemap enumeration of `home-neighbourhood/hsr/*`, then keyword scan for disability terms. Not reachable from any disability-tagged City index; it sits in the transit silo.
- **New?** NOT in the inventory. Inventory carries HSR Fare Assist and HSR Support Person ID Card but not this.

---

### Property tax relief — TWO SEPARATE DEFERRAL PROGRAMS + a seniors-only rebate (CORRECTION + DEPTH on a carried row)
- **What it is:** Hamilton runs *two distinct* property-tax deferrals open to people receiving ODSP / CPP-D / GIS-disability, with different terms — and a third program (the $241 Seniors Tax Rebate + $175 Seniors Utility Rebate) that is **65+ only and has no disability route**.
- **Who runs it:** City of Hamilton, Corporate Services Department, Taxation Section (single-tier).
- **Catchment:** owners of residential property in the City of Hamilton, principal residence, owned ≥1 year before application.
- **Disability hook:** QUOTED, identical on both deferrals — "are at least 65 years of age prior to January 1, 2026 (born 1960 or earlier), **OR are in receipt of assistance paid under the Ontario Disability Support Program (ODSP), a disability paid under the Guaranteed Income Supplement (GIS) or an amount paid under the CPP disability benefit.**"
- **Ages:** no age floor on the disability route (the 65 test is the alternative branch). In-scope for 0–65.
- **Cost / value (2026 taxation year):**
  - **Deferral of tax increase** — defers *only the annual increase*; **not subject to interest**; **no application fee**; annual application; special lien; cumulative deferrals capped at 40% of assessed value; prior-year taxes must be paid in full.
  - **Full deferral of tax** — defers the *full* levy; **subject to interest compounded annually, 2026 rate = 4.45%**; **non-refundable application fee $200 + HST, annual renewal $100 + HST**; partial deferrals permitted; other charges added to the tax roll are NOT deferred; 40%-of-assessed-value cap including interest.
  - Income test on both: combined income of owner + spouse **$44,568 or less**, CRA 2025 Notice of Assessment line 15000, adjusted for pension income splitting (form T1032 if elected).
  - **Seniors Tax Rebate $241 + Seniors Utility Rebate $175** — eligibility is 65+ only, same $44,568 income test, plus assessed value at or below **$505,694**. **No ODSP/CPP-D branch.**
- **Deadlines (different for each — this is the operational trap):** tax-increase deferral: apply any time up to and including **the last business day of February of the following year**. Full deferral: apply up to and including **the last day of September of the current year**. Seniors rebate: last business day of February of the following year.
- **How to apply:** PDF form by mail to City of Hamilton, Corporate Services Department, Tax Section, 71 Main Street West, 1st Floor, PO Box 2040 STN LCD 1, Hamilton ON L8N 0A3 — or in person at City Hall or a Municipal Service Centre. **"The City of Hamilton will no longer be accepting emailed applications at this time."** A person with Power of Attorney may sign for the owner.
- **URLs:** https://www.hamilton.ca/home-neighbourhood/property-taxes/property-tax-billing/tax-assistance-programs — LOADED-OK · https://www.hamilton.ca/sites/default/files/2026-06/taxes-deferral-of-tax-increase-application-2026.pdf — linked, not fetched · https://www.hamilton.ca/sites/default/files/2026-03/propertytaxes-full-deferral-of-tax-application-2026.pdf — linked, not fetched · https://www.hamilton.ca/city-council/contact-us/municipal-service-centres — LOADED-OK
- **Contact:** 905-546-2489 (tax assistance programs); fax 905-546-2449. From the program page.
- **Currency evidence:** page "Date modified June 11, 2026"; 2026 figures throughout ($44,568 · 4.45% · $241 · $175 · $505,694); form filenames dated 2026-03 and 2026-06.
- **Confidence:** high.
- **Modality + provenance:** 01 MUNICIPAL — sitemap `home-neighbourhood/property-taxes/*`. Not disability-tagged anywhere.
- **New?** The inventory carries ONE row, "Property Tax Deferral for Low-Income Seniors and Persons with Disabilities." That row conflates two programs with materially different terms (one free and interest-free, one $200 + 4.45%) and different deadlines. **CORRECTION / DEPTH.**

---

### Compassionate Appeal for extreme sickness (property tax reduction)
- **What it is:** A route by which the City files an appeal on your behalf to the Assessment Review Board asking for a property tax reduction because of extreme sickness (or extreme poverty).
- **Who runs it:** City of Hamilton Taxation Section files it; the **Assessment Review Board** decides at a hearing.
- **Catchment:** City of Hamilton property taxpayers.
- **Disability hook:** QUOTED — "Compassionate appeals are for people who wish to receive a tax reduction due to extreme sickness or poverty." … "If your compassionate appeal is due to extreme sickness, have your doctor complete the Attending Physician's Statement and mail it with a Financial Statement." The physician-certified sickness route is the disability-relevant branch; the page does not define "extreme sickness."
- **Ages:** none published.
- **Cost / value:** no fee stated; value = whatever reduction the ARB grants. Not quantified on the page.
- **How to apply:** Attending Physician's Statement (PDF) + Financial Statement (PDF) mailed to City of Hamilton, Corporate Services Department, Taxation Section, PRIVATE AND CONFIDENTIAL, Attention: Appeals Officer, 71 Main St West, 1st Floor, Hamilton ON L8P 4Y5. Deadline: **last business day of February of the year following the year under appeal**. ARB mails a Notice of Hearing; hearings are held once a year, usually in April; **you or a representative must attend** and bring your current income tax return.
- **URLs:** https://www.hamilton.ca/home-neighbourhood/property-taxes/property-tax-billing/tax-assistance-programs — LOADED-OK · https://www.hamilton.ca/sites/default/files/2023-01/taxes_compassionate-appeal-doctor-form-2022.pdf — linked, filename dated 2022 · https://www.hamilton.ca/sites/default/files/2023-01/taxes_compassionate-appeal-financial-statement-application-2022.pdf — linked, filename dated 2022
- **Contact:** 905-546-2489; fax 905-546-2449.
- **Currency evidence:** described on a page "Date modified June 11, 2026"; **but the two forms are the 2022 editions** (uploaded 2023-01). Confidence that the route is live is high; the forms are stale-dated.
- **Confidence:** medium-high. Live on a current page, but it is a discretionary ARB outcome with no published value, and the forms are 4 years old.
- **Modality + provenance:** 01 MUNICIPAL — same tax-assistance page, further down the accordion.
- **New?** NOT in the inventory.

---

### ⚠ TWO HSR DISABILITY/OW FARE PROGRAMS SUSPENDED effective 2026-01-01 (DISCONTINUATION — highest-value find)
- **What it is:** Hamilton ended two fare programs when Fare Assist was made permanent. One of them was **explicitly a disability program**.
- **Who runs it:** City of Hamilton — HSR, with the Special Supports Program as administrator.
- **Catchment:** City of Hamilton.
- **Disability hook / the discontinuation prose:** QUOTED verbatim from the HSR Fare Assist page — "The Fare Assist program will be **permanent effective January 1, 2026**, and **two other programs will be suspended: the Affordable Transit Pass for Ontario Works recipients and the Temporary Transit Fare Special Program for persons who use a personal mobility device (PMD), such as a wheelchair, scooter, walker, and CNIB cardholders**."
- **Ages:** n/a.
- **Cost / value:** the PMD/CNIB program and the OW Affordable Transit Pass are gone; the replacement is the 50% Fare Assist single-ride discount, which is **income-tested** — so a wheelchair/scooter/walker user or CNIB cardholder **above** the Low-Income Measure who previously qualified on disability grounds alone **now qualifies for nothing**. This is a real loss of entitlement, not a rename.
- **How to apply:** n/a — route people to Fare Assist instead (below).
- **URLs:** https://www.hamilton.ca/home-neighbourhood/hsr/fares/hsr-fare-assist — LOADED-OK
- **Contact:** Special Supports Program 905-546-2590; HSR 905-528-4200.
- **Currency evidence:** the suspension is stated on the current live Fare Assist page; "Effective January 1, 2026, save 50% on your transit fare with Fare Assist."
- **Confidence:** high that both programs are suspended (the City states it in its own words on the live page). Medium on whether "suspended" ever becomes "reinstated" — the word used is *suspended*, not *cancelled*.
- **Modality + provenance:** 01 MUNICIPAL — sitemap `home-neighbourhood/hsr/fares/*`.
- **New?** Neither suspended program is in the inventory (so no stale row to delete) — but this is load-bearing NEGATIVE knowledge: a caregiver or a 211 record may still be pointing families at the PMD/CNIB fare program.

---

### HSR Fare Assist — MATERIALLY CHANGED 2026-01-01 (CORRECTION to a carried row)
- **What it is:** A 50% discount on single-ride PRESTO fares for Hamilton residents at or below the Low-Income Measure, including everyone on ODSP or CPP-Disability.
- **Who runs it:** City of Hamilton HSR; applications processed by the **Special Supports Program**.
- **Catchment:** "Hamilton residents."
- **Disability hook:** QUOTED — "This includes individuals and families with employment income, as well as those receiving support payments such as Ontario Works (OW), the **Ontario Disability Support Program (ODSP), the Canada Pension Plan disability benefit (CPP Disability)**, Employment Insurance (EI), or the payments from Workplace Safety and Insurance Board (WSIB)." Also: "Hamilton residents who are recipients of Ontario Works, the Ontario Disability Support Program (ODSP) OR whose Total Household Net Income Amount is less than the amounts below, can apply for themselves and their family." **OW/ODSP recipients skip the income documentation entirely** — "OW/ODSP Applicants: No income documentation needed" on renewal; "OW/ODSP Applicants: Provide Member ID" on first application.
- **Ages:** household-wide. "The discount applies to all eligible members of the household, including a spouse and children ages 13-17. Children 12-and-under ride free with PRESTO."
- **Cost / value (current, effective 2026-01-01):**
  - **50%** off single-ride PRESTO fares (permanent as of 2026-01-01).
  - **Does NOT apply to monthly or annual passes** — single-ride only.
  - **Does apply to DARTS**: "The discount applies to both conventional and accessible transit. This means it also applies to trips taken on DARTS vehicles." (materially important — it stacks with specialized transit)
  - Fare capping: "riders will not be charged an additional fare after 11 paid PRESTO trips in the same week (Monday 12:01 AM to Sunday 11:59 PM)."
  - Approval lasts **one year**; re-apply annually.
  - LIM thresholds (after-tax): 1 person $30,255 · 2 $42,787 · 3 $52,403 · 4 $60,510 · 5 $67,652 · 6 $74,109 · 7 $80,047 · 8 $85,574 · 9 $90,765 · 10 $95,675. (NB the page prints "$74.109" for 6 persons — an obvious typo for $74,109.)
  - Estimated reach: "approximately 88,000 Hamiltonians."
- **How to apply:** Online through the **Hamilton Special Supports Program application portal** — create an account, "Submit a New Application," attach photo ID showing current address; OW/ODSP give a Member ID, everyone else attaches a current Notice of Assessment for every family member. Approval arrives as a **voucher code by email** that must be redeemed against a PRESTO card at prestocard.ca or in the PRESTO app. **Each approved family member needs their own PRESTO card.** Paper route: Fare Assist PDF application, or call 905-546-2590 to be mailed one.
- **URLs:** https://www.hamilton.ca/home-neighbourhood/hsr/fares/hsr-fare-assist — LOADED-OK · https://www.hamilton.ca/sites/default/files/…/Fare Assist PDF Application — linked, not fetched · www.hamilton.ca/PRESTO and Hamilton.ca/HSRFares — vanity paths cited on the page
- **Contact:** Special Supports Program 905-546-2590; HSR 905-528-4200. Sender address for approvals must be safelisted (address is Cloudflare-obfuscated on the page).
- **Currency evidence:** "Effective January 1, 2026"; "permanent effective January 1, 2026"; current LIM table.
- **Confidence:** high.
- **Modality + provenance:** 01 MUNICIPAL — sitemap.
- **New?** Carried as "HSR Fare Assist" — but the discount rate, the permanence, the single-ride-only limit, the DARTS applicability, the PRESTO-voucher mechanic and the Special Supports Program administration are all likely to be stale or absent. **CORRECTION / DEPTH.**

---

### Trans-Cab (shared-ride taxi extension of HSR into Glanbrook and Stoney Creek)
- **What it is:** A shared-ride taxi leg, run with Blue Line Taxi, that extends HSR bus routes into parts of Glanbrook and Stoney Creek where no bus runs — you ride the bus as far as it goes and transfer to a cab on the same fare.
- **Who runs it:** City of Hamilton HSR, operated with Blue Line Taxi.
- **Catchment:** QUOTED — "This service is offered in parts of **Glanbrook and Stoney Creek** where buses do not currently provide service." The West Glanbrook Service Zone is defined by a published street-by-street table with address ranges; two transfer points — Mountain Transit Centre (2200 Upper James Street) for Routes 20 A Line and 27 Upper James, and Garth Street at Rymal Road West (southeast corner) for Routes 35 College and 44 Rymal. "If your street name does not appear in the table below, you are not within the HSR West Glanbrook Trans-Cab Service Zone."
- **Disability hook:** QUOTED — "**Trans-Cab service is fully accessible to customers who use wheelchairs, scooters or other mobility devices.** Tell the bus driver that you need a regular sedan taxi if you cannot climb into a minivan taxi. The bus driver will pass this message to the taxi operator. When you call Blue Line Taxi to request a Trans-Cab pick-up, tell them that you need wheelchair accessible taxi service. **Call 24 hours before, if possible.**"
- **Ages:** none published.
- **Cost / value:** regular HSR fare (or PRESTO) **plus a 50¢ premium**. No separate registration.
- **How to apply:** No application. Outbound from the zone: call Blue Line Taxi **905-525-2583** and ask for a Trans-Cab pick-up, pay fare + 50¢, get a Trans-Cab coupon, insert it in the farebox on the bus. Inbound: tell the HSR Operator you need Trans-Cab, pay fare + 50¢, ask for a transfer, and a cab meets the bus at the transfer point.
- **Hours:** Mon–Fri 4:30 am–2 am (except statutory holidays); Sat 4:30 am–1 am; Sun/holidays 4:30 am–12 am.
- **URLs:** https://www.hamilton.ca/home-neighbourhood/hsr/schedule-route-tools/trans-cab — LOADED-OK
- **Contact:** Blue Line Taxi 905-525-2583; HSR 905-528-4200.
- **Currency evidence:** current route numbers and named transfer points; live street-zone table rendered in the page HTML.
- **Confidence:** high.
- **Modality + provenance:** 01 MUNICIPAL — sitemap `home-neighbourhood/hsr/schedule-route-tools/*`. Directly answers the brief's "rural transit into Flamborough and Glanbrook" question for Glanbrook.
- **New?** NOT in the inventory.

---

### HSR myRide On-Demand (Waterdown / Flamborough)
- **What it is:** App- or phone-booked on-demand stop-to-stop transit serving Waterdown, in the former Town of Flamborough, where there is no fixed route.
- **Who runs it:** City of Hamilton HSR.
- **Catchment:** Waterdown (former Flamborough); connects to Route 18 Waterdown Mountaineer, which runs to **Aldershot GO and Burlington Transit** every 30 minutes, seven days a week.
- **Disability hook:** **WEAK — no disability eligibility prose.** The only disability-adjacent text is in the phone-booking instructions: you must state "if any of the passengers will be travelling using a wheeled mobility device (wheelchair or scooter)." It is a general-population service, not a disability program.
- **Ages:** none published.
- **Cost / value:** regular HSR fare (so Fare Assist's 50% applies).
- **How to apply:** No registration. Book in the HSR myRide On-Demand app, or **call 905-546-2489**; a customer care rep calls back within one business day, Mon–Fri 8 am–4 pm. Trips bookable in real time and up to 48 hours ahead, with a guaranteed 15-minute window.
- **Hours:** 5 am–1 am weekdays, 6 am–1 am Saturdays, 6 am–midnight Sundays.
- **URLs:** https://www.hamilton.ca/home-neighbourhood/hsr/schedule-route-tools/hsr-myride-demand — LOADED-OK
- **Contact:** 905-546-2489 (booking); 905-528-4200 option 2 (feedback); Transit Division, 2200 Upper James, Mount Hope ON L0R 1W0.
- **Currency evidence:** page carries a "Map effective until August 30, 2025 / New map effective August 31, 2025" notice and a current stop list — i.e. maintained, but the newest dated content is 2024–2025, not 2026.
- **Confidence:** high that it runs; **low** that it belongs as a disability row.
- **Modality + provenance:** 01 MUNICIPAL — sitemap. Included because the brief asked specifically about rural transit into Flamborough.
- **New?** NOT in the inventory. Suggest as routing knowledge, not a row.

---

### MTO Accessible Parking Permit — Hamilton municipal payment and time-limit exemptions
- **What it is:** Holding a valid provincial Accessible Parking Permit buys you concrete, quantified free parking inside Hamilton — this is a municipal benefit layered on top of the provincial permit, and it is not the same thing as the reserved on-street space program.
- **Who runs it:** City of Hamilton — Parking Enforcement / Municipal Parking.
- **Catchment:** City of Hamilton municipal car parks and on-street paid parking.
- **Disability hook:** QUOTED — "Only vehicles displaying a valid MTO Accessible Parking Permit are authorized to park in designated accessible parking spaces." The exemptions below are all conditioned on "Vehicles displaying a valid MTO Accessible Parking Permit."
- **Ages:** none published (tied to the provincial permit).
- **Cost / value — the numbers:**
  - **Municipal car parks:** "exempt from payment in City of Hamilton operated municipal car parks for up to the posted time limit **or a maximum of 8 hours, whichever is less**. This exemption does **not** apply to **Municipal Car Park 37 (Summers Lane Parking Garage), located at 80 Main Street West.**"
  - **On-street paid parking:** "exempt from payment at on street parking meters and payment machines **up to a maximum of three hours**."
  - **On-street time-limit permit (1, 2 or 3 hour):** "exempt from the posted time limit **up to a maximum of 12-hours**."
  - **The limit:** "Regardless of Accessible Permit status, all vehicles are subject to posted and unposted parking prohibitions in the City of Hamilton including at on-street parking meters where a rush hour restriction is in effect."
  - Enforcement against others: "The starting fine amount for parking in an Accessible Parking Space without a valid permit or obstructing an access isle is **$350**."
- **How to apply:** No municipal application — the exemption follows the provincial MTO permit. To report misuse of an accessible space, call Parking Enforcement **905-540-6000**.
- **URLs:** https://www.hamilton.ca/home-neighbourhood/getting-around/parking/mto-accessible-parking-permit-exemptions-hamilton — LOADED-OK · parent https://www.hamilton.ca/home-neighbourhood/getting-around/parking — LOADED-OK
- **Contact:** Parking Enforcement 905-540-6000, from the page.
- **Currency evidence:** "Date modified December 16, 2025."
- **Confidence:** high.
- **Modality + provenance:** 01 MUNICIPAL — sitemap `home-neighbourhood/getting-around/parking/*`.
- **New?** NOT in the inventory. The inventory's "Reserved Accessible On-Street Parking Permit" is a different program (a designated space near a residence).

---

### Emergency Repair Program (ERP) — OW/ODSP homeowners
- **What it is:** A grant of up to $5,000 to an OW or ODSP homeowner for an urgent repair that threatens the household's health and safety.
- **Who runs it:** City of Hamilton — Housing Services.
- **Catchment:** "You must own a home in Hamilton that is their sole and principal residence."
- **Disability hook:** QUOTED — "The Emergency Repair Program (ERP) is open to Ontario Works (OW) and **Ontario Disability Support Program (ODSP)** homeowners to fund serious and urgent repairs…" and "**You must be current recipients of Ontario Works (OW) or Ontario Disability Support Program (ODSP)**." This is a hard ODSP-recipient gate, not an income test.
- **Ages:** none published.
- **Cost / value:** "provided in the form of a **grant up to the amount of $5,000**." Not a loan. "Funding for the program is limited and applications will be reviewed on a 'first come, first serve basis' until funding is exhausted."
- **Other eligibility:** MPAC tax assessment **at or below $330,000**; confirmed home insurance with all insurance and funding sources exhausted first; mortgage, property taxes and utilities up to date.
- **THE TRAP — read this carefully:** eligible repairs include "**accessibility (repairs to existing accessibility modifications only)**" while ineligible repairs explicitly include "**accessibility modifications**". So ERP will fix a broken ramp or lift but will not build a new one — a new modification routes to Person with Disabilities Ontario Renovates instead. A caregiver asking "can the City pay to make my house accessible?" gets the wrong answer if these two programs are conflated.
- **Other ineligibles:** energy-efficiency work, aesthetics, additions/secondary suites, preventative maintenance, new foundation, work done before approval, a new furnace unless the City agrees the existing one is unsafe, insulation materials, and any cost over $5,000.
- **How to apply:** application through Housing Services; incomplete applications are not considered; do not start work before approval.
- **URLs:** https://www.hamilton.ca/people-programs/housing-shelter/housing-supports/emergency-repair-program — LOADED-OK
- **Contact:** email address on the page is Cloudflare-obfuscated; a phone is present in the page's Contact block — needs a browser or a de-obfuscation pass to transcribe exactly. **Flagging as an incomplete field.**
- **Currency evidence:** live page under the current Housing Supports index alongside programs we already carry.
- **Confidence:** high on the program and its terms; medium on the contact block (obfuscated).
- **Modality + provenance:** 01 MUNICIPAL — sitemap `people-programs/housing-shelter/housing-supports/*`.
- **New?** NOT in the inventory. The inventory carries Person with Disabilities Ontario Renovates and the Hamilton Housing Emergency Fund but not ERP.

---

### Person with Disabilities Ontario Renovates — DEPTH on a carried row
- **Disability hook:** QUOTED — "The **Person with Disabilities Ontario Renovates** offers financial assistance to low income households occupied by **persons with disabilities who require special modifications to improve accessibility to their residence**."
- **Cost / value:** "Assistance is provided as a **10 year forgivable loan up to a maximum of $25,000**… If the homeowner remains in the home as their sole and principal residence for the 10 year forgivable loan period, and complies with all program requirements during the term, the loan is **interest free and payment free and is completely forgiven after 10 years**." If the homeowner stops occupying the home, **10% is forgiven per year and the pro-rated balance is repayable**. The full amount is repayable if false information was given or funds were misused.
- **Eligibility numbers:** "maximum total household **gross** annual income at or below **$60,000**"; "the assessed value of the home must not exceed **$300,000**"; applicant must own and occupy as sole and principal residence.
- **Eligible accessibility work, named:** "permanent installations of ramps, handrails, chair and bath lifts, height adjustments to countertops, cues for doorbells/fire alarms."
- **Timing rules (operational, easy to miss):** "Any work started prior to the **registration of the Loan Agreement on title** is not eligible." "Work must **begin within 45 days** of date the Loan Agreement is registered on title and be **completed within 120 days of commencement**."
- **URLs:** https://www.hamilton.ca/people-programs/housing-shelter/housing-supports/ontario-renovates-programs — LOADED-OK
- **Confidence:** high.
- **New?** Carried as "Person with Disabilities Ontario Renovates" — the dollar caps, the income and assessment thresholds, the forgiveness mechanics and the 45/120-day construction clock are the depth likely missing. **DEPTH.**

---

### Child Care Services Referral — the special-needs route into subsidized child care
- **What it is:** A referral pathway that must be completed *before* a child care fee subsidy application when child care is needed because of a child's special needs or a parent's illness or disability — assessed by the City's **therapeutic coordinators**, not by the ordinary subsidy process.
- **Who runs it:** City of Hamilton — Children's and Community Services (child care).
- **Catchment:** City of Hamilton (the CMSM's child care service system).
- **Disability hook:** QUOTED — "A child care services referral is required if: **If child care is required due to the special needs of a child** or **If the parent/guardian is unable to care for the child due to illness or disability** or There is a high-risk family situation." And: "Referrals must be submitted for review by the **therapeutic coordinators** to determine eligibility **prior to an application for child care fee subsidy being completed**."
- **Ages:** child care ages; not separately stated.
- **Cost / value:** the referral is the gate to a fee subsidy; no separate fee.
- **How to apply:** The family does **not** self-refer — "The referral must be completed by one of these approved professionals," a list that includes Public Health, Shelters, **Resource Teachers**, **Support Facilitator**, Children's Aid Society workers, and **Speech and Language Pathologist**. To request a referral package call **905-546-2424 ext. 7133** and give the name and fax number of the referring agent.
- **URLs:** https://www.hamilton.ca/build-invest-grow/operating-business/child-care-licensees/child-care-fee-assistance — LOADED-OK
- **Contact:** 905-546-2424 ext. 7133 (referral packages); 905-546-4870 (child care licensees general).
- **Currency evidence:** "Date modified April 01, 2025."
- **Confidence:** high.
- **Modality + provenance:** 01 MUNICIPAL — **a direct hit on the brief's title-vs-path trap.** This family-facing route lives at a `/build-invest-grow/operating-business/child-care-licensees/` URL — the "for businesses" tree. A benefits-shaped or family-shaped crawl never reaches it. It is not on the family-facing "Financial Support for Child Care" page.
- **New?** NOT in the inventory. It is Hamilton's equivalent of the special-needs child-care access route.

---

### Housing waitlist — Terminal Illness priority category
- **What it is:** One of six priority categories on Hamilton's centralized subsidized-housing waiting list, for people who are terminally ill.
- **Who runs it:** City of Hamilton — Access to Housing (the RGI registry we already carry).
- **Catchment:** Hamilton's centralized social housing waiting list.
- **Disability hook:** QUOTED — "**Terminal Illness** — For people who are terminally ill and the wait list may prevent someone from getting housing. **This is not meant for people who may be suffering from a serious chronic condition, illness or disease.**" The second sentence is the load-bearing exclusion: a chronic disabling condition does NOT qualify.
- **Ages:** none published.
- **Cost / value:** priority placement on the RGI waitlist.
- **How to apply:** "A physician must complete the Verification of Terminal Illness Form (PDF)" plus "A letter outlining the circumstances must be provided by a physician."
- **The other five categories, for completeness:** Special Priority (abuse by a co-resident within the last six months), Urgent (abuse by a non-co-resident or a co-resident more than six months ago, legal interventions exhausted), Homeless (**1 in every 5 offers**; qualifying routes include "about to be discharged from a care facility"), Newcomer (**1 in every 10 offers**), Youth (16 or 17 at time of application, **1 in every 10 offers**), and Chronological.
- **URLs:** https://www.hamilton.ca/people-programs/housing-shelter/housing-services/priority-applications — LOADED-OK · https://www.hamilton.ca/…/Verification of Terminal Illness Form (PDF, 184.35 KB) — linked, not fetched
- **Contact:** Access to Housing (contact block on the page is Cloudflare-obfuscated).
- **Currency evidence:** "Date modified February 21, 2024" — **the oldest date on any housing page I read.** Flag for re-verification.
- **Confidence:** medium-high. The categories and quotas are stated plainly, but the page is over two years stale.
- **Modality + provenance:** 01 MUNICIPAL — sitemap.
- **New?** The registry itself is carried ("Access to Housing (Subsidized Housing Registry)"); the priority categories, the offer ratios and the terminal-illness/chronic-condition distinction are not. **DEPTH.** Also note: **I found NO disability or accessibility priority category** — see the verified-absence note in the hunt record.

---

### Gwen Lee Supportive Housing Community Program
- **What it is:** 24/7 on-site support in a CityHousing Hamilton building.
- **Who runs it:** **St. Joseph's Healthcare**, in a CityHousing Hamilton building.
- **Catchment:** residents of **191 Main Street West, Hamilton**.
- **Disability hook:** QUOTED — "The Gwen Lee Supportive Housing Community Program, operated by St. Joseph's Healthcare, provides **24/7 support to seniors and individuals with disabilities** at 191 Main Street West." Note the "and individuals with disabilities" clause — it is not seniors-only, so it is in scope.
- **Ages:** not published; the "and individuals with disabilities" branch carries no age floor.
- **Cost / value:** not published.
- **How to apply:** not published on this page — presumably via CityHousing Hamilton tenancy at that address plus a St. Joseph's referral. **Unresolved.**
- **URLs:** https://www.hamilton.ca/people-programs/cityhousing-hamilton/tenants/housing-support-programs — LOADED-OK
- **Contact:** none given on this page.
- **Currency evidence:** "Date modified May 06, 2026."
- **Confidence:** medium. The existence and the disability clause are firm on a current City page; the intake route, cost and ages are entirely unpublished.
- **Modality + provenance:** 01 MUNICIPAL — CityHousing tenant page.
- **New?** NOT in the inventory. St. Joseph's Healthcare Hamilton is carried, but only as its Developmental Services / Dual Diagnosis Program.

---

### Red Hill Family Centre (City-operated inclusive child care)
- **What it is:** The City of Hamilton's own licensed child care centre, described as fully inclusive and staffed with Resource Teachers and Home Management Workers alongside RECEs.
- **Who runs it:** City of Hamilton directly.
- **Catchment:** "Serving the Hamilton area for over 40 years."
- **Disability hook:** SOFT — QUOTED — "Red Hill Family Centre is a **fully inclusive** family based child care centre for children 18 months-5 years… Our qualified team of Registered Early Childhood Educators, **Resource Teachers**, **Home Management Workers** and other community professionals encourage children and families to develop to their highest potential." There is **no disability eligibility prose** and no stated special-needs admission stream — inclusion is a philosophy statement plus a staffing fact.
- **Ages:** 18 months to 5 years (toddler 18–30 months at 5:1; preschool 30 months–5 years at 8:1).
- **Cost / value:** licensed child care fees, CWELCC-reduced; fee subsidy applies.
- **How to apply:** email the centre; intake appointment and site tour when space allows; there may be a waiting list.
- **URLs:** https://www.hamilton.ca/people-programs/early-years-child-care/child-care-services/red-hill-family-centre — LOADED-OK
- **Contact:** Red Hill Family Centre, 25 Mount Albion Road, Hamilton ON L8K 5S4; 905-546-2424 ext. 3084; Mon–Fri 7:30 am–5:30 pm. From the page.
- **Currency evidence:** current hours, current staffing, live intake instruction.
- **Confidence:** high that it exists and is City-run; **low-medium** that it is a disability row rather than a general child care centre.
- **Modality + provenance:** 01 MUNICIPAL — sitemap.
- **New?** NOT in the inventory.

---

### Medical Emergency Information Program (Hamilton Paramedic Service)
- **What it is:** A free printable form you complete with your medical information and medication list and tape to the outside of your fridge door so paramedics can find it.
- **Who runs it:** Hamilton Paramedic Service (City of Hamilton).
- **Catchment:** City of Hamilton (paramedic service area).
- **Disability hook:** **NO DISABILITY ELIGIBILITY PROSE.** QUOTED in full — "The Medical Emergency Information program was introduced to help you provide paramedics and other emergency responders with quick access to your important medical information." It is open to anyone; it is disability-*relevant* (a person who cannot speak for themselves in a crisis) but has no disability gate.
- **Ages:** none.
- **Cost / value:** free; self-serve PDF.
- **How to apply:** download the Emergency Medication Information Form (PDF, 1.79 MB), print two copies, tape one in a clear plastic bag to the fridge door, tell paramedics it is there.
- **URLs:** https://www.hamilton.ca/home-neighbourhood/emergency-services/paramedics/medical-emergency-information-program — LOADED-OK
- **Contact:** none on the page.
- **Currency evidence:** **"Date modified July 18, 2022"** — four years stale, and the form is a 2022-era asset. The page is live and the PDF is linked, but there is no dated evidence the program is actively run.
- **Confidence:** medium that it is live; high that this is the City's only self-serve emergency medical-information tool. **This is NOT a Vulnerable Persons Registry** — see the hunt record; I could not find a City-run vulnerable persons registry on hamilton.ca and that gap is unsettled.
- **Modality + provenance:** 01 MUNICIPAL — sitemap `home-neighbourhood/emergency-services/paramedics/*`.
- **New?** NOT in the inventory.
