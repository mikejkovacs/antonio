# W0 Part 2 — Pool v2, Part E: SickKids + CAMH family-resource guide sweep

**Date: 2026-08-19** · Bounded sweep for BENEFIT/FUND rows we do not carry.
Scope: named benefits/grants/funds/subsidies/bursaries/equipment-supplies assistance a family can APPLY FOR.
Out of scope: service listings, clinics, support groups, helplines.

**Status: COMPLETE.** Yield: **1 BUILD-PROGRAM** (Ronald McDonald House Toronto), 1 borderline discount candidate, everything else already carried or out of scope.

---

## Surfaces actually swept (all statuses checked 2026-08-19)

| Surface | HTTP | Result |
|---|---|---|
| `https://www.sickkids.ca/en/patients-visitors/financial-legal-assistance/` | 200 | Full page text pulled. Money items = ACSD, SSAH, DSO, EI caregiving/maternity-parental; name-checks Wheel-Trans, Easter Seals, CRA accounts, child-care subsidy, OW, ODSP. **Zero SickKids-administered funds named.** |
| `https://www.sickkids.ca/en/patients-visitors/family-resources/` | 200 | Full link inventory pulled (~200 links). Only money-shaped items: parking, RMHC Family Rooms. |
| `https://www.sickkids.ca/en/patients-visitors/family-spaces/` | 200 | RMHC Toronto Family Rooms (Atrium 4th fl, Patient Support Centre 5th fl). |
| `https://www.sickkids.ca/en/patients-visitors/planning-visit/parking/` | 200 | Caregiver passes with published prices. |
| `https://n15.camh.ca/-/media/health-info-files/community-resource-sheets/neurodiversity-crs-pdf.pdf` | 200 | **Found — stamped "Updated May 2026."** Fully read. |
| `https://www.camh.ca/en/health-info/guides-and-publications/community-resource-sheets` | 200 | Index of all **58** CAMH community resource sheets enumerated. |
| `https://www.camh.ca/-/media/health-info-files/community-resource-sheets/family-supports-pdf.pdf` | 200 | "Family supports" sheet, stamped **Updated September 2025**. Fully read. |
| `https://www.camh.ca/en/patients-and-families/support-for-families` | 404 | Redirects to CAMH 404 page — that path no longer exists. |
| `https://wapps.sickkids.ca/...Resources-and-services-for-families.html` | DNS fail | Legacy host `wapps.sickkids.ca` no longer resolves. Dead surface, not bot-blocking. |
| SickKids downloadable family resource guide PDF | — | **Does not exist.** Searched; the only SickKids family booklet PDF is the *International Patient Information Booklet* (out of population). SickKids routes families through the Resource Navigation Service, not a published guide. |

---

## FIND 1 — BUILD-PROGRAM

**verdict: BUILD-PROGRAM**
**name:** Ronald McDonald House Toronto (the House — overnight accommodation for families of a hospitalized child)
**tier: Ontario-wide / national — NOT a Toronto row.** This matters and is easy to get wrong: eligibility *excludes* people who live within 55 km of the House, so a Toronto-resident family can never qualify. The beneficiary is an out-of-town Ontario family travelling into Toronto for care. Author it once at the province/national tier (RMHC Canada runs Houses in Toronto, Hamilton, London, Ottawa, Kingston, Windsor, Sudbury, Barrie…), with the Toronto House as a location, not as a Toronto-local program.
**administering organisation:** Ronald McDonald House Charities Toronto (charitable registration 11885 2631 RR0001). Explicitly **not** affiliated with SickKids — their own FAQ: "We are not formally affiliated with SickKids, but most of the families in the House have children being treated at SickKids, as well as a few other qualifying Toronto hospitals."
**caregiver-facing summary draft:** If your child is being treated at SickKids or another qualifying Toronto hospital and you live more than 55 km away, you can stay in a private family bedroom steps from the hospital for $15 a night. Your hospital social worker has to make the referral, so ask them early — rooms are wait-listed.
**catchment (quoted):** "Live a minimum distance of 55 km away from the House" · "receiving medical treatment for a life-threatening or serious illness at SickKids or another qualifying hospital" · "Have a referral from a hospital social worker in Toronto."
**quoted eligibility (verbatim, admission-requirements page):** "Families who stay at the House / Live a minimum distance of 55 km away from the House / Are parents/legal guardians of a child, 18 years of age or younger, receiving medical treatment for a life-threatening or serious illness at SickKids or another qualifying hospital / Have a referral from a hospital social worker in Toronto, and complete an application form."
→ **In-population:** yes. Age band is explicit and verbatim: child **18 or younger**. Sits inside our 0–65 care-receiver bound. No income test is published. The disability/illness hook is "life-threatening or serious illness."
**amount (quoted):** "While the actual cost to Ronald McDonald House Toronto to accommodate one family is $183 per night, donations mean families are asked to contribute just $15 a night. A family is defined as up to two adults and their children." (The admission-requirements page states the underlying cost as $288/night — the two RMHC pages disagree on the internal cost figure. **The family-facing number, $15 a night, is consistent across both pages** and is the only figure worth serving.) Also free: laundry machines + detergent, pantry/common-fridge food, business centre, on-site school.
**deadline / intake window:** No deadline. Rolling wait list — "Families are added to the wait list the day they require a room. We are happy to accept post-dated referrals and applications." No guarantee of a room on arrival; the admission page tells families to hold a backup hotel booking and ask for a "discounted hospital rate."
**how to apply:** Family cannot self-refer. (1) Call Family Services 416-977-0458 with qualifying questions. (2) Ask the Toronto hospital social worker to submit a referral. (3) RMHC emails links for a **criminal background check — required of all adult guests**. (4) Wait-list confirmation by email. If a surgery date moves, the social worker must resend the referral or call.
**contact:** 240 McCaul Street, Toronto ON M5T 1W5 · T 416-977-0458 · F 416-977-8807 · info@ronaldmcdonaldhousetoronto.ca
**URLs (all 200 on 2026-08-19; note the domain moved — `rmhctoronto.ca` 301s to `ronaldmcdonaldhousetoronto.ca`, and the old `/programs/ronald-mcdonald-house/` path is a 404):**
- parent `https://ronaldmcdonaldhousetoronto.ca/` — 200
- `https://ronaldmcdonaldhousetoronto.ca/our-house/admission-requirements/` — 200 (eligibility + application process)
- `https://ronaldmcdonaldhousetoronto.ca/staying-with-us/` — 200 ($15/night; 81 bedrooms)
- `https://ronaldmcdonaldhousetoronto.ca/faqs/` — 200 (background check; SickKids non-affiliation)
- `https://ronaldmcdonaldhousetoronto.ca/our-family-rooms/sick-kids/` — 200
- `https://ronaldmcdonaldhousetoronto.ca/annual-reports/` — 200
**currency evidence:** **2025 Annual Report** published on the annual-reports page (series runs 2015-16 → 2025, unbroken); site is running a **2026** Charity Golf Classic event page; the referenced-by SickKids family-spaces page is live today. This is an operating charity, not a lapsed fund.
**confidence: HIGH**
**lead provenance (honest note):** RMHC surfaced from the SickKids *family-spaces* page (Family Rooms), not from a financial-assistance guide. The House itself was then verified entirely from RMHC's own site, per the "hospital guide is a lead, not a source" rule.
**gap to close before shipping:** the phrase "another qualifying hospital" is never enumerated on the public site. The qualifying-hospital list is held by Family Services (416-977-0458). Worth one call if the row needs to state which hospitals qualify.

---

## FIND 2 — borderline, caller's call

**verdict: REJECT for a benefit row / optional `discount_access` candidate**
**name:** SickKids Caregiver Parking Passes (Caregiver One-Month Pass; "H Pass")
**tier: local-Toronto** (single facility)
**amounts (quoted):** Caregiver One-Month Pass **"$200"** — "Unlimited in-and-out access for 30 days." H Pass **"$10 per use"**, sold in "5, 10 or 30 uses", "valid for up to two years from the date of purchase", with "in/out privileges for each 24-hour period". Against a posted regular weekday rate of "$6 for every 30 minutes to a maximum of $24".
**eligibility:** caregiver identification at the Parking Office (Level P1) — "a SickKids Caregiver ID badge or appointment confirmation letter".
**why REJECT as a benefit:** it is a purchased commercial discount, not a fund — no application, no award, no means test, no money or goods granted. It fails the "money or goods attached" test. Flagging it only because the repo already has a `discount_access` enum and this is a real, published, dollar-quantified saving for a family with a frequently-admitted child.
**URL:** `https://www.sickkids.ca/en/patients-visitors/planning-visit/parking/` — 200 on 2026-08-19. **confidence: MEDIUM** (published rates verified today; no dated artifact establishing when the rate card was last set).

---

## Already carried — skipped, one line each

- **ACSD**, **SSAH**, **ODSP**, **OW**, **Wheel-Trans**, **Easter Seals**, **child-care subsidy**, **DTC**, **RDSP**, **CPP-D**, **RGI housing**, **Trillium Drug Program**, **ADP** — all already in `data/programs.csv`; not re-reported.
- **EI Family Caregiver Benefit for Children / for Adults, Compassionate Care, maternity-parental** — SickKids' financial page leads with these; confirmed already carried in `data/programs.csv` (both child and adult variants, with the "caregiver must currently be working" caveat already modelled). Skipped.
- **Jennifer Ashleigh Children's Charity**, **President's Choice Children's Charity**, **Sunshine Foundation** — the obvious next-tier charitable funds a hospital social worker refers to; checked and **already carried** (`data/programs.csv`, plus `data/program_requirement_evidence.csv` for Jennifer Ashleigh). Not re-derived.
- **SickKids Resource Navigation Service**, **SickKids Family Legal Health Program (PBLO)**, **CAMH Adult Neurodevelopmental Services** — already found in the earlier pass; met again, moved on.
- **Herbie Fund (SickKids)** — not carried, and correctly so: it funds surgery for children **from other countries** travelling to SickKids. Out of the V1 Ontario-resident population. REJECT, no further work.

---

## Rejected on scope (money-shaped but not a row)

- **RMHC Family Rooms at SickKids** (Atrium 4th floor, Patient Support Centre 5th floor) — free 24/7 daytime respite space with sleep pods for primary caregivers. No application, no award, no dollar value. Service, not a benefit. REJECT.
- **Disability Awards** (`disabilityawards.ca`, from the CAMH neurodiversity sheet) — a searchable *database* of post-secondary scholarships, not itself a fund with eligibility and an amount. REJECT as a row; it is routing knowledge at best.
- **CVITP free tax clinics** (CRA, from the CAMH neurodiversity sheet) — a free service, not money granted. Generic low-income, no disability hook. REJECT under the disability-relevance inclusion rule.
- **Hotel "discounted hospital rate"** (Courtyard Marriott / Eaton Chelsea / Staywell, named on the RMHC admission page as backups) — commercial rates from private hotels, no administering charity, no published amount. REJECT.

---

## Yield verdict per guide

**SickKids — MARGINAL yield: 1 indirect BUILD (RMHC Toronto) + 1 borderline discount. The financial-assistance page is a signpost, not a fund list.** SickKids does not administer any family-applicable fund it publishes. Its "money page" is a curated list of *government* programs we already carry in full, plus a navigator service that helps families apply to them. The single sentence that could still hide something is "we also assist with many other types of resources like; **charitable foundations**…" — unenumerated, and the only route to that list is the Resource Navigation Service itself (resource.navigation@sickkids.ca · 416-813-6787 / 416-813-8548 / 416-813-5021, Mon–Fri 9:00–16:30, Social Work Dept, 1st floor Burton Wing). **That phone call is the one remaining unexhausted thread on the SickKids surface.** Everything published is now swept.

**CAMH — ZERO yield. This surface is exhausted and the dossier's open question on it can be closed.** The May 2026 Neurodiversity sheet was located and read in full; its entire "FINANCIAL" section is CPP-D, DTC, ODSP, RDSP, RGI, CVITP and a scholarship database — every money item already carried or already rejected above. The September 2025 "Family supports" sheet contains **no fund, grant, subsidy or bursary at all** — the only money mentioned anywhere in it is Family Service Toronto's sliding scale and a $125/$175 *charge* for a caregiver course. The full 58-sheet index was enumerated: CAMH publishes exactly one benefits-shaped sheet, "Ontario Works and Ontario Disability Support Program," which is by definition already carried. CAMH's community resource sheets are a **service directory, not a money directory** — this is a structural property of the publication, so re-sweeping other CAMH sheets is not worth the cost.

**Structural read for the dossier:** Holland Bloorview yielded three funds because it is a rehab hospital whose families need *equipment and supplies* — that is where small charitable funds cluster. SickKids (acute) and CAMH (mental health) do not have that shape; SickKids' family-money problem is *travel and accommodation*, which is why the one real find here is a lodging program. Expect equipment-shaped charitable funds from rehab and children's treatment centres, not from acute or psychiatric hospitals.
