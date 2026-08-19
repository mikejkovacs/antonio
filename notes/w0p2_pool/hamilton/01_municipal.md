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
