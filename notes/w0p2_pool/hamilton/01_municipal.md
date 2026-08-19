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
