# Verifier A — Peel municipal / council cluster (W0 Part 2)

**Verified live 2026-08-20.** Every URL below was loaded by me today; the status recorded is
today's status, not the sweep's. Where a fact moved, the move is stated, not smoothed over.
Channel is `curl` with a desktop UA unless noted; no host in this cluster required WebFetch or
r.jina.ai fallback.

Scope: 44 candidates, all proposed SHIP — MiWay/Brampton Transit/TransHelp fare and travel rules,
the three municipal property-tax and outdoor-maintenance programmes, municipal recreation and
inclusion, three library systems, three accessibility request lines, two absences, seven
corrections, and one index-sourced provider.

---

## Verdict summary

| verdict | n | items |
|---|---:|---|
| BUILD-PROGRAM | 22 | P001 · P004 · P005 · P006 · P007 · P010 · P011 · P012 · P013 · P015 · P016 · P019 · P033 · P043 · P047 · P048 · P049 · P059 · P060 · P062 · P063 · P069 |
| BUILD-PROVIDER | 4 | P050 Mississauga Library · P065 Brampton Library · P071 Caledon Library · P086 SNAPSO |
| DEPTH-EDIT | 11 | P017 · P051 · P055 · P058 · P066 · P068 · P072 · P073 · P075 · P179 · P224 |
| ABSENCE | 2 | P053 MiWay support-person card · P064 Brampton APP issuance |
| REJECT | 4 | P002 (dup of P059) · P014 (dup of P060+P063) · P044 (dup of P011) · P045 (dup of P010) |
| DOWNGRADE-TO-NEEDS-VERIFICATION | 1 | P070 Caledon Disabled Road Sign Program |

**Movement: 17 of 44 moved off "build a new row as proposed" (39%).**
Six hard moves (4 rejects, 1 downgrade, 1 kind-change) and eleven refinements from
new-row to edit-an-existing-row. Detail in the closing count.

**Nothing here ships at low confidence.** Eleven load-bearing unpublished facts are in the phone
ledger; only one of them (P070) blocks a row.

---

## The five findings that matter most

1. **P033 — the sweep's own caveat is refuted, and the row is now fully City-sourced.** The sweep
   said the automatic link was found only on `mississaugahaltonhealthline.ca` and that "the City's
   own page names the programme but does not say it is automatic." The City says it on **two** of
   its own pages today, and the Council policy adds 100%, condo proration, a $5 floor, a 3-month
   lag and backdating to January 1. No registry dependency remains.
2. **P016/P017 — Mississauga's rebate amount IS published; "unpublished" was wrong.** By-law
   0056-2010 and the current application form (Rev. 2026-04) both carry **$400.00 plus annual
   indexing to the Blended Tax Impact since 2018**. The dossier's re-grade ("Mississauga
   unpublished") is half-wrong: the base and the indexing mechanism are published, only the
   current-year dollar figure is not. That changes the answer from "we don't know" to "about $400,
   indexed — call for this year's figure."
3. **P007 — the exhaustible-fund mechanics as described are NOT published, and a mutual-exclusivity
   rule was missed entirely.** Caledon publishes "our funding is limited" and an oversubscription
   notice; it publishes **no** first-come rule, **no** fund balance and **no** mid-season cutoff.
   It does publish, and the sweep missed: *"This program is not eligible to be combined with the
   Windrow Removal Assistance Program."*
4. **Two duplicate pairs and a dead URL in the recreation records.** P010≡P045 and P011≡P044 are
   the same two programmes twice. Worse, P044's URL
   `/recreation-and-sports/camps/recreation-support-program/` now **302s to
   `/recreation-and-sports/home/adapted-programs/`** — the dedicated page is gone and all of its
   content was consolidated onto the adapted-programs page.
5. **P086 — SNAPSO's fee is published ($90/day) and there is a waitlist.** The sweep said "Fee is
   NOT PUBLISHED ANYWHERE — not on the site, not in search… Do not estimate." The own-site FAQ
   publishes the fee, a waitlist, a 30-participant daily cap, flexible 1–5 day attendance, and the
   funding route (Developmental Services Ontario). This is exactly what the own-site leg exists for.

Runner-up, and a trap worth logging: **P065's recorded URL returns HTTP 200 with a soft-404 body**
("The page you have requested does not exist"). The real path drops the `/programs-and-services`
prefix.

---

## URL load status — whole cluster, all loaded by me 2026-08-20

| URL | status |
|---|---|
| `mississauga.ca/miway-transit/travelling-with-us/accessible-services/` | **200 LOADED-OK** (161 KB) |
| `mississauga.ca/miway-transit/fares/fare-prices/` | **200 LOADED-OK** |
| `mississauga.ca/miway-transit/wp-sitemap-posts-page-1.xml` | **200 LOADED-OK**, 40 page URLs |
| `brampton.ca/EN/residents/transit/Accessible-Service/Pages/accessible-service.aspx` | **200 LOADED-OK** |
| `brampton.ca/EN/residents/transit/Accessible-Service/Pages/MagnusCards.aspx` | **200 LOADED-OK** |
| `brampton.ca/EN/residents/transit/Fares/Pages/TransitFares.aspx` | **200 LOADED-OK** (0 hits for "support person") |
| `pub-brampton.escribemeetings.com/filestream.ashx?DocumentId=157331` | **200 application/pdf**, Q1-2026 fee schedule |
| `…DocumentId=157339` | **200 application/pdf**, same table |
| `…DocumentId=22517` | **200 application/pdf**, 2021 amendment, identical line |
| `peelregion.ca/transhelp/eligibility-categories-application-guidelines/accessible-public-transit-peel` | **200 LOADED-OK** |
| `peelregion.ca/transhelp/eligibility-categories-application-guidelines/transhelp-eligibility-application-guidelines` | **200 LOADED-OK** |
| `peelregion.ca/transhelp/travelling/travelling-support-persons-companions-others` | **200 LOADED-OK** |
| `peelregion.ca/transhelp/fares-payments` | **200 LOADED-OK** |
| `peelregion.ca/transhelp/fares-payments/taxi-vouchers` | **200 LOADED-OK** |
| `peelregion.ca/sites/default/files/2026-06/transhelp-passenger-guide.pdf` | **200 application/pdf** (527 KB), running footer "2026", doc code TRA-0174 24/09 |
| `peelregion.ca/housing-social-support/financial-social-support/apply-rebate-your-property-taxes` | **200 LOADED-OK** |
| `pub-peelregion.escribemeetings.com/FileStream.ashx?DocumentId=41287` | **200 application/pdf**, Council 2025-09-25 item 8.2 |
| `caledon.ca/en/town-services/assistance-for-seniors-and-persons-with-disabilities.aspx` | **200 LOADED-OK** |
| `caledon.ca/en/town-services/tax-rebates.aspx` | **200 LOADED-OK** |
| `caledon.ca/en/town-services/snow-removal.aspx` | **200 LOADED-OK** — names neither OMAP nor Snow Removal Assistance |
| `caledon.ca/en/government/accessibility.aspx` | **200 LOADED-OK**, carries "National AccessAbility Week - May 31 - June 6, 2026" |
| `forms.caledon.ca/do.aspx?interviewID=E000019_…` | **200 LOADED-OK**, live wizard, oversubscription banner present |
| `caledon.ca/sitemap.xml` | **200 LOADED-OK** — 0 hits for "windrow", "outdoor maintenance", "road sign" |
| `caledon.ca/en/living-here/inclusive-recreation-services.aspx` | **200 LOADED-OK**, page titled **"Support and Inclusion"** |
| `caledon.ca/en/living-here/camps.aspx` | **200 LOADED-OK** |
| `caledon.ca/en/living-here/drop-in-activities.aspx` | **200 LOADED-OK**, Sept 1 2026 fee-increase table |
| `pub-caledon.escribemeetings.com/filestream.ashx?DocumentId=7916` | **200 application/pdf**, 2019 Schedule B form |
| `caledon.ca/…/2023-2027-Multi-Year-Accessibility-Plan.pdf` | **200 application/pdf** — road-sign passage sits in the **2018-2022 Accomplishments** section |
| `caledon.ca/…/Memorandum---Annual-Accessibility-Status-Report-for-2024.pdf` | **200 application/pdf** — **0 mentions** of the road sign program |
| `mississauga.ca/recreation-and-sports/home/adapted-programs/` | **200 LOADED-OK** |
| `mississauga.ca/recreation-and-sports/camps/recreation-support-program/` | **200 but REDIRECTS to `/home/adapted-programs/`** ⚠ |
| `mississauga.ca/recreation-and-sports/sports-and-activities/therapeutic/` | **200 LOADED-OK** |
| `…/therapeutic/next-step-to-active-living/` | **200 LOADED-OK** |
| `…/therapeutic/sauga-stroke-breakers/` | **200 LOADED-OK** |
| `mississauga.ca/services-and-programs/community-support-programs/outdoor-maintenance-subsidy-for-residents-with-low-income/` | **200 LOADED-OK** |
| `mississauga.ca/services-and-programs/property-taxes/apply-for-a-tax-rebate/tax-rebate-for-residents-with-low-income/` | **200 LOADED-OK** |
| `mississauga.ca/wp-content/uploads/2025/07/11123027/Tax-Rebate-By-law-0056-2010.pdf` | **200 application/pdf** |
| `mississauga.ca/wp-content/uploads/2018/11/29091509/Tax-Rebate-Application-Form-April-2026.pdf` | **200 application/pdf**, "Form 2536 Page 2 (Rev. 2026 04)" |
| `mississauga.ca/services-and-programs/home-and-yard/stormwater/stormwater-charge/` | **200 LOADED-OK** (the sweep's `…/property-taxes/stormwater-charge/stormwater-charge-subsidy/` is a **404**) |
| `mississauga.ca/wp-content/uploads/2020/03/21112727/04-14-02-Stormwater-Charge-Subsidy.pdf` | **200 application/pdf**, policy 04-14-02, effective 2021-06-16 |
| `mississauga.ca/services-and-programs/transportation-and-streets/parking/apply-for-a-city-issued-accessible-parking-permit/` | **200 LOADED-OK** |
| `mississauga.ca/library/using-the-library/accessibility/` | **200 LOADED-OK** |
| `mississauga.ca/library/using-the-library/accessibility/homebound-service/` | **200 LOADED-OK** |
| `mississauga.ca/home/accessibility/` · `…/our-organization/accessibility-at-the-city/` | **200 LOADED-OK** |
| `anc.ca.apm.activecommunities.com/activemississauga/rest/activities/list` | **200 JSON**, 24 records for keyword "Adapted" |
| `…/rest/activity/detail/162334` · `/164893` · `/139911` | **200 JSON**, live Fall 2026 sessions |
| `brampton.ca/EN/residents/Recreation/Active-Assist/Pages/Accessibility-Support-Discount.aspx` | **200 LOADED-OK** |
| `brampton.ca/EN/residents/Recreation/Programs-Activities/Pages/Inclusion-Integration.aspx` | **200 LOADED-OK**, live "register August 24" banner |
| `…/Pages/Inclusive-Registered-and-Drop-in-Programs.aspx` | **200 LOADED-OK** |
| `…/Pages/Camp-Information.aspx` | **200 LOADED-OK** — **no dollar figures anywhere on it** |
| `…/Pages/Camp-Programming-FAQ-.aspx` | **404** ⚠ (sweep recorded LOADED-OK) |
| `brampton.ca/EN/residents/Roads-and-Traffic/…/Snow-Removal-Financial-Assistance.aspx` | **200 LOADED-OK** |
| `brampton.ca/EN/residents/Taxes-Assessment/taxation/Pages/tax-adjustments-rebates.aspx` | **200 LOADED-OK** |
| `brampton.ca/EN/residents/Parking/Pages/Accessible-Parking-Permits.aspx` | **200 LOADED-OK** |
| `brampton.ca/EN/City-Hall/Accessibility/Pages/Alternate-Format-Request.aspx` | **200 LOADED-OK** |
| `…/Pages/Assistive-Listening-Devices.aspx` | **200 LOADED-OK** |
| `bramptonlibrary.ca/programs-and-services/services/accessibility` | **200 LOADED-OK** |
| `bramptonlibrary.ca/programs-and-services/services/accessibility/services-for-people-with-disabilities` | **200 SOFT-404** ⚠ body = "The page you have requested does not exist" |
| `bramptonlibrary.ca/services/accessibility/services-for-people-with-disabilities` | **200 LOADED-OK** — the real page |
| `bramptonlibrary.ca/books-and-more/accessible-collections` | **200 LOADED-OK** |
| `bramptonlibrary.ca/programs-and-services/services/accessibility/assistive-technology-and-equipment` | **200 LOADED-OK** |
| `bramptonlibrary.ca/memory-care-kits` | **200 LOADED-OK**, footer "©2026 Brampton Public Library" |
| `caledon.library.on.ca/visiting-library-service/` · `/accessibility-accommodation/` · `/dyslexia/` · `/borrow-download-stream/library-of-things/` | **200 LOADED-OK** |
| `211central.ca/record/69807103/` | **200 LOADED-OK**, "Last Updated On March 25, 2026" |
| `snapso.ca/` · `/about` · `/people-we-support` · `/contact-us` · `/frequently-asked-questions` | **200 LOADED-OK** (sweep's `/about-us` is a path guess; the real path is `/about`) |
| `mississaugahaltonhealthline.ca/displayService.aspx?id=225833` | **200 LOADED-OK**, "last completely updated on April 21, 2026" — **no longer relied on** |

---

# PRIORITY ITEMS

## P007. Outdoor Maintenance Assistance Program, Town of Caledon — **BUILD-PROGRAM**

**Six tests**

1. **Entity** — a real Town of Caledon grant programme, named on the Town's accessibility index and
   selectable as its own option in the Town's Financial Assistance Programs wizard. Not a listing
   artefact; not a duplicate (Mississauga's P015 and Brampton's P013 are separate programmes with
   different rules).
2. **URLs, loaded today** — the wizard
   `forms.caledon.ca/do.aspx?interviewID=E000019_TownofCaledonFinancialAssistanceProgramsApplicationForm&lang=en&AppName=…`
   **200 LOADED-OK**, full programme description in the served HTML (no JS needed today);
   `caledon.ca/en/government/accessibility.aspx` **200 LOADED-OK**, lists "Outdoor Maintenance
   Assistance Program" under Financial Assistance and Support Programs;
   `caledon.ca/en/town-services/snow-removal.aspx` **200 LOADED-OK**.
   **Negative disk claim, timestamped:** I pulled `caledon.ca/sitemap.xml` on **2026-08-20**;
   it contains **no** URL matching `snow-removal-assistance`, `outdoor-maintenance`, `windrow` or
   `road-sign`. The only Town web page for this programme is the form wizard.
3. **Catchment** — Town of Caledon only. Occupiers responsible for their own outdoor maintenance.
4. **In-population match, quoted eligibility** — three parallel routes, verbatim:
   > "Be 65 years of age or older by the date of the application and receiving the Guaranteed
   > Income Supplement (GIS); OR be a low-income person with a disability (under 65) and receiving
   > support from the Ontario Disability Support Program (ODSP), OR be 75 years or older by the
   > date of application (with proof of age and residency)."

   And the two exclusions, verbatim:
   > "You must be responsible for property maintenance, and the property cannot be a condominium,
   > apartment, or similar dwelling where outdoor maintenance is managed by a property management
   > company or condominium corporation."
   > "Confirm that no abled-bodied persons under the age of 65 capable of maintaining the property
   > reside at the address of the application"
   *("abled-bodied" is the Town's own typo — reproduced, not corrected.)*

   Amount, verbatim: *"Qualified residents will receive a maximum grant of $500 per calendar year
   (January to December)."*
   Annual re-documentation, verbatim: *"Please Note: that all new and returning applicants must
   provide all of the above documentation annually for their application to be considered."*
5. **Contact** — 311 inside Caledon / **905-584-2272 x. 7750** from outside / info@caledon.ca.
6. **Current operation** — the wizard is live and accepting; the "Please select the program"
   radio set offers OMAP-only, tax-assistance-only, or both. Banner present today.

### ⚠ THE FUND MECHANICS AS DESCRIBED ARE NOT PUBLISHED

The sweep's framing — *"exhaustible-fund mechanics (first-come, fund can run out mid-season)"* —
is **not on the Town's page**. Here is the Town's entire published statement on fund state,
verbatim, loaded 2026-08-20:

> "Thank you for your interest in the Town's Outdoor Maintenance Assistance Program. We have
> received an overwhelming response to the program and are in the process of reviewing the
> applications.
> We appreciate the enthusiasm for this program and encourage you to apply. While our funding is
> limited, we continue to remain committed to supporting older adults and persons with disabilities
> in our community. To stay connected, please sign up to receive our e-newsletter."

What that supports: the programme is **oversubscribed**, its **funding is limited**, applications
are **under review**, and the Town is **still encouraging applications**. What it does **not**
support: any first-come rule, any allocation order, any published fund balance, or any statement
that the fund can close mid-season. **The fund state is not published and must be phoned** — that
is the answer to the question the task posed. It is a phone-ledger item, not a ship blocker: the
family can be told truthfully today that funding is limited, the programme is oversubscribed, and
applications are still being taken.

### ⚠ A MUTUAL-EXCLUSIVITY RULE THE SWEEP MISSED ENTIRELY

Verbatim, on the same wizard, immediately after the annual-documentation note:

> "This program is not eligible to be combined with the Windrow Removal Assistance Program. Please
> only apply to the program that suits your needs best."

This is the single most consequential operational fact on the page and it is in no sweep record.
A Caledon household must **choose** between OMAP and the Windrow programme. That choice cannot be
made well, because — checked 2026-08-20 — `caledon.ca/sitemap.xml` has **zero** URLs matching
"windrow", `caledon.ca/en/town-services/windrow-removal-assistance-program.aspx` **404s**, and the
Town's own snow-removal page says only *"Windrows … are unavoidable. The homeowner is responsible
for clearing the windrow."* Whether the Windrow Removal Assistance Program still exists is a phone
question (ledger #2). Write the row so the exclusivity rule is carried even while the sibling
programme's status is open.

### ⚠ TWO FORMER NAMES ON ONE PAGE

The wizard uses both, in different paragraphs: *"formerly the Snow Removal **Financial** Assistance
Program"* (intro heading) and *"formerly the Snow Removal Assistance program"* (body). The sweep
recorded only the second. Carry both aliases, because stored references and the legacy PDF
(`SnowRemovalFinancialAssistanceProgramApplication.pdf`) use the first.

---

## P033. Stormwater Charge Subsidy, City of Mississauga — **BUILD-PROGRAM**

**Six tests**

1. **Entity** — a Council-approved City grant governed by Corporate Policy **04-14-02**, made under
   Stormwater Fees and Charges By-law 0295-2020. Independently verifiable, not a page section.
2. **URLs, loaded today** — `…/property-taxes/apply-for-a-tax-rebate/tax-rebate-for-residents-with-low-income/`
   **200 LOADED-OK**; `…/home-and-yard/stormwater/stormwater-charge/` **200 LOADED-OK**;
   `…/uploads/2020/03/21112727/04-14-02-Stormwater-Charge-Subsidy.pdf` **200 application/pdf**.
   The sweep's `…/property-taxes/stormwater-charge/stormwater-charge-subsidy/` path is a **404**;
   the live path is under `/home-and-yard/`.
3. **Catchment** — City of Mississauga. Single residential properties **and** condominium units.
4. **In-population match, quoted eligibility** — inherited from the rebate, and stated in its own
   right on the stormwater page:
   > "Low-income seniors and persons with disabilities may be eligible for a subsidy to help pay
   > their stormwater charge. If you qualify for tax assistance for residents, you'll automatically
   > qualify for a stormwater charge subsidy. A separate application is not necessary."

   Policy 04-14-02, verbatim: *"Enrollment in the Program for Single Residential Properties and
   Condominium Units is included as part of the application for a Property Tax Rebate. In
   accordance with the Tax Rebate By-Law 56-10, applicants in receipt of the Property Tax Rebate
   will automatically qualify for the Stormwater Charge Subsidy."*
5. **Contact** — 311 / 905-615-4311 · tax@mississauga.ca · stormwater@mississauga.ca ·
   300 City Centre Drive Floor 11, Mississauga L5B 3C1.
6. **Current operation** — live on two current City pages plus a Council policy last reviewed
   May 2021, effective 2021-06-16, still linked from the live stormwater page.

### ⚠ THE SWEEP'S OWN CAVEAT IS REFUTED

The sweep wrote: *"the City's own page names the programme but does not say it is automatic"* and
sourced the auto-link to `mississaugahaltonhealthline.ca`. **Both City pages say it is automatic
today.** The tax-rebate page, verbatim:

> "If you qualify for the property tax rebate, you automatically qualify for the stormwater charge
> subsidy."

The registry dependency is gone. This row is now entirely City-sourced, which matters because a
healthline record proves the *index* was updated, not that the *subsidy* runs.

### ⚠ FIVE OPERATIONAL FACTS THE SWEEP DID NOT HAVE

All verbatim from policy 04-14-02 and the tax-rebate page:

- **The 100% figure is real but conditional.** *"The Stormwater Charge Subsidy will provide 100% of
  the annual stormwater charge on the eligible portion of properties identified in this policy,
  **with the exception of Condominium Units**. For Condominium Units, the Stormwater Charge Subsidy
  will be equal to the total stormwater charge for the entire property divided by the number of
  individual Condominiums."*
- **A condo floor that can zero the benefit.** *"For Condominium Units, no subsidy will be provided
  where the amount is less than $5.00 annually."*
- **Two different delivery mechanisms.** *"If you own a single-family home, the subsidy amount will
  be credited to your Region of Peel water bill. If you own a condominium, the City will mail you a
  cheque."*
- **A lag.** *"There is a delay of up to three months between the approval of the Property Tax
  Rebate application and the Stormwater Charge Subsidy being applied to the Water Bill."*
- **It backdates.** *"If the application is approved for 2020, the subsidy will be backdated to
  January 1st 2020. The Stormwater Charge that has been paid in 2020 will be credited to the
  customer's account."*
- **It cancels automatically.** *"The Stormwater Charge Subsidy will be cancelled should there be…
  The owner of a Single Residential Property or Condominium Unit is no longer in receipt of the
  Property Tax Rebate."*

---

## P086. SNAPSO — **BUILD-PROVIDER**

**Six tests**

1. **Entity** — Special Needs Adult Program Services Organization, a registered charity,
   **BN 807647763 RR0001**, founded 2005, day programme opened 2009. Own website, own staff, own
   charitable registration. Not a listing artefact.
2. **URLs, loaded today** — own site `snapso.ca/` **200 LOADED-OK**, plus `/about`,
   `/people-we-support`, `/contact-us`, `/frequently-asked-questions` all **200 LOADED-OK**.
   The sweep's `/about-us` was a path guess; the real path is `/about`.
   Index `211central.ca/record/69807103/` **200 LOADED-OK**, "Last Updated On March 25, 2026".
3. **Catchment** — ⚠ **registry-asserted only.** The 211 record gives Service Area(s) "Brampton ·
   Caledon". SNAPSO's own site publishes **no catchment at all** (checked every page above,
   2026-08-20). Carry the catchment as index-sourced, or confirm on the intake call. The physical
   location is fixed: **c/o Ellen Mitchell Recreation Centre, 922 North Park Drive, Brampton
   L6S 3Y5** — a City of Brampton recreation centre, which matters for transit routing and is
   invisible from the index record. Own-site detail the index lacks: *"Entrance to SNAPSO is
   located at the back of Ellen Mitchell Recreation Centre."*
4. **In-population match, quoted eligibility** — own site, verbatim:
   > "SNAPSO is a community based organization dedicated to providing developmentally disabled
   > adults with supported opportunities to be active, visible and included in community life."

   Age gate, own-site FAQ verbatim: *"To participate in the program, participants must be 21 years
   of age and over."* Index concurs ("People 21 years and older").
5. **Contact** — **905-458-6217** · Carmen Baker, **Program Director** (the index says "Programs
   Director"), c.baker@snapso.ca · Erin Niarchos, Program Supervisor, e.niarchos@snapso.ca ·
   Kathy Bell, Executive Director. Hours Mon–Fri 8:30 a.m.–4:30 p.m.
6. **Current operation** — **strong.** The own site fronts the 2026 SNAPSO Charity Golf Classic,
   Monday 10 August 2026, marked **"SOLD OUT!"** — a dated 2026 event that had already transacted
   ten days before this check. Note the footer reads "© 2024 SNAPSO", so undated body facts carry
   some staleness risk (see ledger #10).

### ⚠ THE FEE IS PUBLISHED — the sweep's "not published anywhere" is refuted

The sweep wrote: *"Fee is NOT PUBLISHED ANYWHERE — not on the site, not in search. Obtain from the
Programs Director. Do not estimate."* The own-site FAQ, verbatim, loaded 2026-08-20:

> "How much does it cost to participate in the program? **The cost to attend the program is
> $90/day.**"

This is precisely what the own-site leg is for. An index record ("Day support program is fee-based;
Contact for information") was mistaken for the state of the world.

### ⚠ AND A WHOLE OPERATIONAL LAYER, all own-site verbatim

- **There is a waitlist.** *"Is there a wait list to attend the SNAPSO program? Unfortunately, we do
  have a wait list."* This is an allocated, capacity-bound service, not an open one — the sweep
  described it as "unambiguously live" without this.
- **Capacity.** *"We provide support to 30 participants on a daily basis."*
- **Attendance is flexible.** *"Participation in the program is flexible. Attending 1 day a week or
  5 days a week are both options."* — decisive on a Passport budget at $90/day.
- **Intake route.** *"Please call 905-458-6217 to make an appointment to come in with your family
  member to tour our facility and learn more about the SNAPSO program."* And: *"Can anyone make a
  referral? Yes, absolutely!"* — no professional referral gate.
- **Funding route.** *"Who do I contact regarding funding? You should contact Developmental Services
  Ontario."* This is the Passport hook and it is the answer to "how do I pay $90/day".
- **Receipts.** *"Receipts are distributed by email on the first of the month."* — matters for
  Passport claims.
- **Calendar.** *"Yes, we are open all year but close in December for a week during the holidays."*
  *"The program closes due to inclement weather when the Peel school board schools are closed."*
- **Weekly schedules emailed every Thursday.**

---

## P015 / P016 / P062 / P006 — the four municipal property-tax and outdoor-maintenance programmes

The dossier's re-grade holds on structure and on two of three amounts. **It is wrong that
Mississauga's amount is unpublished.**

| | Caledon (P006) | Brampton (P062) | Mississauga (P016) |
|---|---|---|---|
| amount, confirmed today | **$1,050** | **$590.00 (2026 tax year)** | **$400.00 base + annual indexing to the Blended Tax Impact since 2018** ⚠ CORRECTED |
| indexation | none published | Toronto CPI, annual, since 2023 | Blended Tax Impact, annual, since 2018 |
| deadline | Dec 31 (encouraged by Apr 30) | Dec 31 of the current taxation year | Dec 31, no retroactivity |
| disability gate | ODSP receipt | ODSP receipt | GIS or ODSP receipt |
| age floor on the disability route | none | none | none |
| own-home tenure | 1 year | 1 year | 1 year |

### P006. Older Adults (65+) or Persons with Disabilities Tax Assistance, Caledon — **BUILD-PROGRAM**

1. **Entity** — Town of Caledon Finance programme with its own page and its own wizard branch.
2. **URLs** — `caledon.ca/en/town-services/assistance-for-seniors-and-persons-with-disabilities.aspx`
   **200 LOADED-OK**; `…/tax-rebates.aspx` **200 LOADED-OK** (parent, links it);
   the wizard **200 LOADED-OK**.
3. **Catchment** — Town of Caledon homeowners.
4. **Quoted eligibility**, verbatim:
   > "For persons with disabilities to qualify, you must: Receive benefits under the Ontario
   > Disability Support Program Act; and Own and live in the home for at least a year prior to the
   > application date"

   Amount, verbatim: *"The Town of Caledon offers a **$1,050** property tax rebate to low-income
   older adults (65+) and low-income persons with disabilities."*
   Nature of the grant, verbatim: *"This residential property tax rebate, where allowed, will be an
   outright grant made by the Town and will not entail repayment of any kind."*
   Deadline, verbatim: *"You must apply each year by December 31 in the year being applied for.
   However, we encourage you to apply by April 30 each year to ensure the rebate is processed
   before the final property tax installment is due."*
5. **Contact** — 311 / 905-584-2272 x. 7750 / info@caledon.ca; Finance, 6311 Old Church Road.
6. **Current operation** — live wizard accepting applications today.

The title-vs-eligibility trap the sweep identified is real and confirmed: the page title, the URL
slug and the A–Z entry all lead with older adults, and the disability route carries no age gate at
either end. ⚠ Small drift: the live page now says *"You will receive a letter by mail from the Town
once your application has been reviewed"* while the wizard says *"You will contacted from the Town"*
(Town's own grammar error). Use the page's wording.

### P062. Property Tax Assistance Program, City of Brampton — **BUILD-PROGRAM**

1. **Entity** — City programme under By-law 057-2010 as amended by 254-2017 and 68-2022. ⚠ The
   page's current heading is *"Property Tax Assistance Program for **Eligible** Low Income Seniors
   and Disabled Taxpayers"* — the sweep's title drops "Eligible".
2. **URL** — `brampton.ca/EN/residents/Taxes-Assessment/taxation/Pages/tax-adjustments-rebates.aspx`
   **200 LOADED-OK**. All three by-laws linked.
3. **Catchment** — City of Brampton; Residential or Farm class; principal residence.
4. **Quoted eligibility**, verbatim:
   > "Low-income seniors or disabled taxpayers are eligible to apply if: they are 65 years of age
   > and in receipt of the Guaranteed Income Supplement (GIS) under Part II of the Old Age Security
   > Act, or the person is disabled and in receipt of benefits under the Ontario Disability Support
   > Program Act."

   Plus a property test the sweep under-stated, verbatim: *"Every owner of the property is either
   an eligible owner or the spouse of an eligible owner."* — Brampton's analogue of Mississauga's
   co-ownership bar, and it excludes the same family arrangement.
   Amount, verbatim: *"The amount of the rebate for the 2026 tax year is $590.00."*
   Indexation, verbatim: *"Effective 2023, the rebate amount includes an annual adjustment to the
   property tax rebate amount equal to the Toronto CPI level."*
5. **Contact** — Tax Services 905-874-2000 · 311. Form `…/Documents/eForms/eldapp.pdf`.
6. **Current operation** — a current-taxation-year figure ("for the 2026 tax year"), which is
   itself the currency evidence. Standing annual refresh trigger on the CPI adjustment.

### P016. Tax rebate for residents with low income, Mississauga — **BUILD-PROGRAM**

1. **Entity** — the City's Low-Income Seniors and Low-Income Persons with Disabilities Tax Rebate
   Program under Tax Rebate By-law 0056-2010, as amended.
2. **URLs** — the programme page **200 LOADED-OK**; By-law 0056-2010 PDF **200 application/pdf**;
   application form PDF **200 application/pdf**, footer **"Form 2536 Page 2 (Rev. 2026 04)"**.
3. **Catchment** — City of Mississauga homeowners.
4. **Quoted eligibility**, verbatim:
   > "You may be eligible for a property tax rebate if either you or your spouse meet the following
   > conditions: Are at least 65 years old, or have a disability; Qualify as having low income; Own
   > and live in your own home for at least one year; Receive benefits under income-tested federal
   > programs like the Guaranteed Income Supplement (GIS) program or Ontario Disability Support
   > Program (ODSP)"

   Co-ownership bar, verbatim: *"If you co-own a property with someone other than your spouse, both
   and/or all of you must be receiving GIS or ODSP benefits to qualify for the tax rebate."*
   Deadline, verbatim: *"You must submit an application every year. The deadline to apply is
   December 31 of each year. The City will not accept applications for previous years, as per the
   tax rebate by-law."*
5. **Contact** — 311 / 905-615-4311 · tax@mississauga.ca · 300 City Centre Drive Floor 11 · two
   Civic Centre drop boxes.
6. **Current operation** — application form revised **2026-04**; 2026 window open to 2026-12-31.

### ⚠ THE AMOUNT IS PUBLISHED. "NOT PUBLISHED → phone ledger" IS WRONG.

The sweep said: *"cost: amount NOT PUBLISHED → phone ledger."* By-law 0056-2010, verbatim:

> "the Treasurer is authorized and directed to provide eligible owner(s) of eligible property
> located within the geographic boundaries of the City of Mississauga a tax rebate of **four
> hundred dollars ($400.00) plus an annual indexing equal to the Blended Tax Impact commencing
> January 1st, 2018** in respect of real property taxes imposed by the City"

And the current application form, verbatim: *"This is an application for a tax rebate under City of
Mississauga By-law 0056-2010 as amended. Beginning in 2018, the rebate of $400.00 will be indexed
annually and provided to qualified applicants."*

What is genuinely unpublished is only the **current indexed dollar figure**. That is a much
narrower phone question (ledger #4) and a far better answer for a family than "unknown": a
Mississauga homeowner on ODSP is looking at roughly $400 indexed since 2018, against Brampton's
$590 and Caledon's $1,050.

### P015. Outdoor maintenance subsidy for residents with low income, Mississauga — **BUILD-PROGRAM**

1. **Entity** — a distinct City programme, administered by Mississauga Taxes, separate from the
   tax rebate and cross-linked from it.
2. **URLs** — programme page **200 LOADED-OK**; `…/community-support-programs/` **200 LOADED-OK**.
3. **Catchment** — City of Mississauga, primary residence, **owners and renters** — the only one of
   the three that admits renters.
4. **Quoted eligibility**, verbatim:
   > "You may be eligible to receive a subsidy for outdoor maintenance services you've paid for, if
   > you meet the following conditions: Are at least 65 years old, or have a disability; Qualify as
   > having low income; You own or rent the property, or you're married to the property owner; The
   > property you're claiming expenses for must be your primary residence; Receive benefits under
   > the Guaranteed Income Supplement (GIS) program or Ontario Disability Support Program (ODSP)
   > during the year you're claiming the subsidy; Have proof of payment or a receipt for maintenance
   > services you're claiming"

   Household bar, verbatim: *"Someone over the age of 16 lives at the property and can perform
   outdoor maintenance services at the property"* — harsher than Caledon's under-65 able-bodied
   test, as the sweep says.
   Scope, verbatim: *"yard work, tree and garden maintenance and snow removal"* — year-round.
   Deadline, verbatim: *"your deadline to apply is March 31 of the following year"*.
5. **Contact** — 311 / 905-615-4311 · tax@mississauga.ca.
6. **Current operation** — current deadline and payment-timing rules published; 2026 claim window
   open to 2027-03-31.

**The buried fact the sweep correctly led with, confirmed verbatim:**
> "If your application is approved, the City will mail you the subsidy cheque to the property
> location. The cheque will arrive after June 15 of the year following the subsidy claim year."

A family pays out of pocket and waits up to ~18 months. On an ODSP budget that decides whether the
programme is usable at all, and it is the last thing on the page. Also verbatim and worth carrying:
*"The City may audit payment receipts and contact service providers to confirm details of services
provided."* Amount remains genuinely unpublished — ledger #4.

---

## P017. `prog_peel_property_tax_rebate_pwd` — **DEPTH-EDIT** ⚠ MOVED off SHIP

**The correction does not hold as framed against the source.** The sweep says our regional row
*"names a body that does not take the application"* and calls it *"a dead-end error"*. The Region's
own page, loaded 2026-08-20, **routes correctly** and names all three municipalities with addresses
and phone numbers. Quoting both sides, as the rule requires:

**The sweep says:** *"apply to your lower-tier municipality, never to the Region"* and *"Our single
regional row therefore names a body a resident cannot apply to."*

**The Region's page says today**, verbatim:
> "You can apply by completing an application and returning it to the local municipality in which
> the property is located."
> "If you have questions about eligibility, contact your local municipality."
> "Once you have completed the form, return it to the local municipality where your property is
> located."
> "If you're approved, the rebate will be credited to your tax account by your local municipality
> property tax department."

So the routing fact the sweep discovered is correct, and the Region already publishes it. This is
therefore **not a new discovery and not a source error** — it is a **DEPTH-EDIT to the row we carry**:
add the three municipal amounts, the three intake routes, and the Dec 31 bar.

### The "replaces vs delivers" question — settled

**Brampton's page says**, verbatim:
> "The City of Brampton offers a tax rebate on annual property taxes for low income seniors and low
> income persons with disabilities who own and occupy their own home. The rebate is applied to your
> account to offset property taxes. **This program replaces the previous programs offered by the
> City and the Region of Peel.**"

**The Region's page says**, verbatim:
> "If you're eligible, the rebate would apply to the property taxes for your local municipality,
> for the Region and for your selected school board."
> "Each year, the amount of the rebate is set by Council."

**Settlement: it delivers, and "replaces" describes a consolidation, not a substitution.** There is
**one** application, made at the lower-tier municipality, producing **one** rebate that offsets the
municipal, regional and school-board portions of the bill. Brampton's sentence records that its
By-law 057-2010 folded two previously separate rebate streams (a City one and a Region one) into a
single City-administered rebate — which is why Brampton's $590 is a single consolidated figure, not
a City top-up sitting on a regional base. There is no second cheque anywhere in Peel and no
application a resident can make to the Region. Write the row as: one application, at your
municipality, one rebate, three amounts.

⚠ **Two further facts for the edit.** First, a payment-order rule that contradicts the "applied to
your account" framing families will assume, Region verbatim: *"You will receive your property tax
bill as usual, and the property taxes must be paid in full."* Second, a **phone-number conflict**:
the Region's page gives Brampton as **905-874-2200**; Brampton's own tax page and the sweep give
**905-874-2000**. Carry Brampton's own number and treat the Region's as unverified.

---

## P053. MiWay support-person single fare — and the ABSENCE of a card — **ABSENCE** (confirmed)

**The provision** (own-site leg, `…/miway-transit/travelling-with-us/accessible-services/`,
**200 LOADED-OK** 2026-08-20), verbatim:
> "A support person helps to provide assistance to a person with a disability, such as helping you
> board or exit the bus, or securing your mobility aid."
> "If you're a CNIB card holder or a person with a disability travelling with a support person, you
> only need to pay a single fare. Tell the operator when you board the bus if you're travelling
> with a support person."

Repeated on the fare page (`…/miway-transit/fares/fare-prices/`, **200 LOADED-OK**) under a
"Support person" heading, with a cross-reference: *"For information on a support person, please
visit our Accessible Services page."* Separately: *"People with vision loss can ride MiWay for free
by showing a valid CNIB card."*

**The absence, re-proved today with method and timestamp.**
Method, run **2026-08-20**: fetched `https://www.mississauga.ca/miway-transit/wp-sitemap-posts-page-1.xml`
(**200**, 5,545 bytes) and enumerated the complete MiWay subsite — **40 page URLs**. Grepped the
sitemap for `support-person`, `attendant`, `companion`: **0 matches.** The only accessibility page
in the whole subsite is `travelling-with-us/accessible-services/`. Then read that page and both
fare pages directly: the provision is stated; **no application, no card, no registration and no
eligibility assessment exists anywhere.**

Own-site leg satisfied — this absence rests on Mississauga's own sitemap and its own pages, not on
an index. The sweep's "medium-high on the absence of a card" is upgraded to **high**.

**The actionable fact:** there is nothing to apply for. A caregiver tells the operator at boarding.
That is a different and better answer than "there is a card you should get."

⚠ Note the disjunction the sweep flagged is confirmed and load-bearing: *"a CNIB card holder **or**
a person with a disability"* — CNIB membership is one route in, not the gate.

---

## P064. Accessible parking in Brampton — municipal privileges, no municipal issuance — **ABSENCE** (confirmed)

**The absence** (`brampton.ca/EN/residents/Parking/Pages/Accessible-Parking-Permits.aspx`,
**200 LOADED-OK** 2026-08-20), verbatim:
> "Accessible Parking Permits are issued free of charge to qualified individuals. The City of
> Brampton does not issue these permits, the Province of Ontario assumes this responsibility. For
> more information please visit Service Ontario."

Own-site leg satisfied — this is the City's own statement about its own scope, which is the
strongest form an issuance absence can take. Do not create a Brampton issuance row.

**What IS municipal**, verbatim:
> "With a valid and properly displayed Accessible Parking Permit, vehicles can park in a metered
> on-street parking space and do not have to pay for parking during regular hours."

and permit holders may park on the street *"between 2 am - 6 am, for a maximum of three hours; with
the driver side tires against the curb (facing oncoming traffic); and in 'no parking' zones however
are NOT permitted to park in other prohibited areas (e.g. fire routes, no stopping zones,
boulevards etc.)."*

### ⚠ A TENSION THE SWEEP SMOOTHED

The metered-parking sentence continues, verbatim: *"This does not apply when specific restrictions
are posted such as no parking during rush hour **and for overnight parking**."* The very next
bullet then grants a 2 a.m.–6 a.m. allowance. The two sit in tension on the same page. The sweep
presented the overnight concession as clean. Carry it with the caveat that posted restrictions
override, and that the allowance is capped at three hours — it is not a permission to leave a
vehicle overnight.

Enforcement, confirmed verbatim: Traffic By-Law 93-93, *"Maximum Fine of $5,000.00 and the
Enforcement phone number 905.458.3424."*

⚠ The contrast the sweep drew is correct and worth carrying: **Mississauga does issue its own City
permit** (P049) and Brampton does not.

---

# CORRECTION RECORDS — both sides quoted

## P055. Adapted swimming — preschool stream and multi-site delivery — **DEPTH-EDIT** (to the P010 adapted-programs row)

**Re-verified live via the ActiveNet REST API 2026-08-20**, keyword "Adapted": 24 records
returned across two pages, all Fall 2026 or Summer 2026.

**Confirmed:** the preschool stream exists and the City page does not name it.
- `rest/activity/detail/162334` — **Swim for Life Preschool A-B Adapted**, *"Age at least 3 yrs but
  less than 6 yrs"*, 2026 Fall, **Burnhamthorpe CC Therapeutic Pool**, 2026-09-29 → 2026-12-15,
  12 sessions, **3 openings remaining**.
- `rest/activity/detail/164893` — same programme, **Malton CC Therapeutic Pool**, 2026-09-28 →
  2026-12-14, 11 sessions, **4 openings remaining**.
- The City's adapted-programs page, read today, names Adapted Swim for Life only, with no preschool
  stream. The sweep's finding stands: a parent of a 3-year-old reading the City page concludes
  there is nothing.

**⚠ CATCHMENT CORRECTION.** The sweep says *"11 City of Mississauga community centres"* and then
lists nine. Neither number is right as stated. From today's catalogue the actual distribution is:
- **Adapted swim at 9 community centres** — Carmen Corbasson, Burnhamthorpe, River Grove, Huron
  Park, Malton, Mississauga Valley, Clarkson, Churchill Meadows, Frank McKechnie.
- **Adapted skating at 2 arenas** — Iceland Arena, Erin Mills Twin Arena (not community centres).
- **Adapted fine art at 1 venue** — Living Arts Centre.

**⚠ A HARD SUPPORT-PERSON CONDITION THE SWEEP DID NOT HAVE.** The preschool stream's catalogue
description ends, verbatim:
> "To provide the highest level of support and safety, a support person is required to accompany
> each participant in the water throughout the lesson."

That is a fourth hard "you must bring someone" condition in Mississauga recreation, and it applies
to three-year-olds. Also carry, verbatim: *"Children under the age of 10 years must be dropped off/
picked up from the designated program area by a parent/ guardian."*

**Fees remain unpublished** — the API's fee field is a "View fee details" link, not a value. The
payment term is published: **"Fall 50% now+50% Oct 5"**.

## P058. Fine Art Studio Fundamentals Adapted — age band — **DEPTH-EDIT** (to the P010 row)

**The City page says:** *"for participants from ages 13 to 18"* and *"To register, participants
must be 13 to 18 years old"* (read today).
**The live catalogue says:** activity 139911, *"Fine Art Studio Fundamentals Adapted **(13-17)**"*,
*"Age at least 13 yrs but less than 18 yrs"*.

Take the catalogue. Its slug is literally `fine-art-studio-fundamentals-adapted-13-17` and it is
the system a family registers in. **A 17-year-old turning 18 before the session is out.**

Live session confirmed 2026-08-20: 2026 Fall, **Living Arts Centre Studio - Kid Space**,
2026-09-28 → 2026-11-23, 8 sessions, **8 openings remaining**, term "Fall 50% now+50% Oct 5".

Caregiver condition, catalogue verbatim, and absent from the City page:
> "Caregiver participation may be required to assist within the program."

## P068. Caledon Recreation Support and Inclusion — **DEPTH-EDIT** (to `Caledon Recreation Support & Inclusion Services`)

All three of the sweep's load-bearing clauses confirmed verbatim today at
`caledon.ca/en/living-here/inclusive-recreation-services.aspx` (**200 LOADED-OK**; ⚠ the page is
titled **"Support and Inclusion"** — the URL slug is stale, as the sweep noted):

> "Our trained inclusion staff assist with general participation needs including verbal reminders,
> redirection, and basic guidance during activities. Inclusion staff do not provide medical,
> therapeutic, or one-to-one behavioural support. If our inclusion staff are unable to meet your
> participant's needs, an external support worker will be required."

> "We do not provide internal support for drop-in or single-day courses. Participants who need
> support for these programs must attend with their own external support worker."

> "Requests for support must be submitted at least two weeks before the program start date and are
> based on support and inclusion staff availability. If a participant needs ongoing support,
> inclusion support may be requested for one course per season (i.e., spring, summer, fall,
> winter), based on staff availability."

Group-ready gate confirmed verbatim. Two-step registration confirmed (register for the programme,
then separately book the matching "Support and Inclusion (Sports, Creative and Learning) / (Skating)
/ (Swimming)" barcode at the registered location).

The free-external-worker sentence is on a **third** page, `…/drop-in-activities.aspx`
(**200 LOADED-OK**), verbatim: *"External support workers assisting an individual in a drop-in
program are admitted at no charge but are required to register through Recreation Customer Service
to receive the applicable discount."* Currency on that page: a **"Single Visit Fee Increase
(effective September 1, 2026)"** table — a future-dated fact; write any fee so it is true both
before and after 2026-09-01.

## P073. Caledon Camps — Inclusion Support — **DEPTH-EDIT** (same carried row)

Ages confirmed verbatim, published here and nowhere else: *"We provide two models of support for
participants ages 4 to 21 needing assistance to integrate into camps."* (The camps themselves are
*"for ages 4 to 12."*) Four-item checklist confirmed verbatim, including *"Need assistance with
personal and medical care (ex. toileting, changing or medication administration)."*

Both contradictions the sweep flagged are confirmed live on the same page today:
- **16 vs 18.** *"Must be at least 16 years of age and know the participant."* against *"BCCL
  requires all external support workers to be 18 years of age"*.
- **Personal care.** The camps page: the external worker *"Can assist participants with personal
  and medical care (e.g., toileting needs or administration of medication) as arranged by the
  parent/guardian."* The inclusion page: internal staff *"do not provide medical, therapeutic, or
  one-to-one behavioural support."*

### ⚠ A THIRD CONTRADICTION, ON THE SAME PAGE, THAT THE SWEEP DID NOT CATCH

**The sweep says**, quoting the page: *"Participants are able to bring their own external support
worker to help assist in any camps and are admitted at no charge and are **not required to
register**."* — that sentence is still there, verbatim.

**But 10 lines later the same page says**, verbatim:
> "Note: If a participant will be attending a recreation program with an external support worker,
> you must register for the desired program and the Inclusion Support Request barcode and notify
> the Specialty Programs team at recreation.inclusion@caledon.ca as **there is an additional
> registration for the External Support Worker**."

Carry both. The family that reads only the first sentence turns up unregistered and is turned away.

## P179. TransHelp operational layer — **DEPTH-EDIT** (TransHelp is already carried)

Confirmed today from the Region's own pages and the 2026 Passenger Guide PDF.

- **Support person**, verbatim: *"A support person travels for free, so your account will not be
  charged."* · *"A maximum combination of 2 people can travel with you on TransHelp."* ·
  *"If you have a Mandatory Support Person designation on your file, you must always travel with a
  support person."* · *"If you are eligible to travel alone, you can request to remove the Mandatory
  Support Person designation on your file."*
- **Companions are charged**, verbatim: *"If you are able to travel on your own, your account will
  be charged for each friend or family member travelling with you as a companion, up to 2."*
- **Fares confirmed**: one-way $3.75 · return $7.50 · monthly $124 · account-opening prepayment
  $37.50.
- **Demerit ladder confirmed** from the Passenger Guide: late cancel (under 4 hours before the
  pick-up window) and no-show both add demerit points and deduct the full fare; *"If your account
  reaches 7 demerit points, we'll send you a notification letter… 14 demerit points… a second
  notification letter… 21 demerit points… your account has been suspended for 14 days."* Rolling
  window confirmed verbatim: *"any demerit points on your account on the first month of the 4-month
  window will be removed as you move into the fifth month."* Appeal: online or 905-791-1015.

### ⚠ THREE CORRECTIONS

1. **The lead eligibility "quote" is a paraphrase, and it omits the gate.** The sweep writes:
   *"Eligibility is determined case-by-case and does not depend on age, income, transit
   familiarity, or local transit availability."* That sentence is not on the page. The page's own
   words, verbatim, and it opens with the sentence the sweep dropped:
   > "Having a disability doesn't automatically qualify you for TransHelp.
   > We decide who's eligible for TransHelp on a case-by-case basis. This means we'll look at your
   > disability plus other factors to see if you qualify.
   > We do not base eligibility on: Your age. How much money you earn. How familiar you are with
   > conventional transit. The availability of public transit where you live."

   The first line is the most important sentence on the page for a caregiver's expectations and it
   was lost in the paraphrase.
2. **Children's fares, missing entirely.** Guide verbatim: *"All children aged 0 to 12 years must be
   accompanied by a parent, guardian or support person."* — the sweep has this. It does not have:
   *"Children 0 to 5 years of age ride free unless they are the registered passenger. The
   accompanying parent, guardian or support person must pay a fare."* and *"Both the child and the
   accompanying parent or guardian of a child 6 to 12 years of age must pay a fare."*
3. **Out-of-Peel visitors qualify, and that is not in the record.** Verbatim: *"If you normally live
   outside of Peel, TransHelp may be available to you if: You are a person with a disability. You
   are temporarily staying in Brampton, Caledon, or Mississauga for no longer than 3 weeks. Call
   905-791-1015 for more details and to prepay your trips."*

Also worth carrying, Guide verbatim, and a real trap: *"If you miss a trip, all trips booked for
that day will be automatically cancelled."*

## P224. TransHelp will not be transferred; a master plan is in progress — **DEPTH-EDIT**

Report `pub-peelregion.escribemeetings.com/FileStream.ashx?DocumentId=41287` **200 application/pdf**,
Regional Council **2025-09-25**, item 8.2, "TransHelp Service Delivery Review", from Kealy Dedman,
Commissioner of Public Works.

Confirmed verbatim: *"The study recommends that Peel Region continue delivering TransHelp
services."* · *"transferring services to local municipalities is anticipated to cost at least $6.5M
more annually."* · *"seniors (65+)… make up 72 percent of TransHelp riders"* · consultant Left Turn
Right Turn · Resolution 2025-237 of 2025-04-10.

### ⚠ TWO CORRECTIONS

1. **Users, not trips.** The sweep says *"25% of TransHelp trips are inter-municipal."* The report
   says, verbatim: *"Approximately **25 percent of all TransHelp users** take inter-municipal
   trips."* Different denominator; do not carry the sweep's version.
2. **Adoption is asserted, not verified.** The sweep says *"Recommendation adopted."* What I
   verified is the **staff report and its recommendation** ("That staff be directed to proceed with
   the proposed direction…"). I did **not** load a Council resolution adopting it. State it as a
   staff recommendation before Council on 2025-09-25 unless someone verifies the minutes.

**The future-date rule is satisfied by writing it as:** delivery stays regional; rules as published
today; an Accessible/Specialized Transit Master Plan is under way with no fare, eligibility or
service change adopted. New and worth carrying — the reason the split was costly: IASR alignment
with conventional fare policy would have made 65+ ride free, an estimated ~$1.9M revenue loss and a
14–22% ridership increase.

## P051 / P066 / P075 — the three accessibility request lines — **DEPTH-EDIT** ×3

All three confirmed verbatim today. All three are routing knowledge, not benefits: they belong
attached to the municipality's other rows, not as standalone programme rows. The sweep's own
rationales say as much ("Low value alone").

**P051 Mississauga** (`mississauga.ca/home/accessibility/` **200 LOADED-OK**), verbatim:
> "Contact us if you have trouble, questions or feedback about the accessibility of the goods,
> services and facilities at the City."
> "If you're requesting an alternate document format, include the name of the document and what
> format best works for you."

311 / 905-615-4311 · TTY 905-615-3411 · accessibility.info@mississauga.ca. The sweep's honest gap
holds: ASL and CART are a 2023–2028 plan commitment, not a published service. Do not claim them.

**P066 Brampton** (`…/Alternate-Format-Request.aspx` and `…/Assistive-Listening-Devices.aspx`, both
**200 LOADED-OK**), verbatim:
> "The City of Brampton is committed to providing accessible formats for all online and published
> content. If you have a disability and would like to receive this material in a format that is
> more accessible for you, please use the form below to submit a request."
> "If you require assistance or are unable to fill the form please contact us at
> accessibility@brampton.ca or 905.874.2101."

⚠ Wording drift on the hearing loops. **The sweep says:** *"hearing loops at some of its service
counters at facilities across the City."* **The page says today:** *"The City of Brampton recently
installed hearing loops at some of its service counters at **various facilities**."* Which counters
is still not enumerated anywhere — that stays a stated gap, not a hedge.

**P075 Caledon** (`caledon.ca/en/government/accessibility.aspx` **200 LOADED-OK**), verbatim:
> "You can request a document in an alternative format such as large print or with ASL
> interpretation. The Town also have assistive listening devices in the Council Chambers available
> for your use."
> *("The Town also have" is the Town's own grammar error — reproduced, not corrected.)*

legislative.services@caledon.ca · 311 · 905-584-2272. Currency: the page advertises **"National
AccessAbility Week - May 31 - June 6, 2026."** The sweep's point stands — Caledon's is the only one
of the three that names ASL interpretation and assistive listening devices in the same sentence as
the format request. The Advisory Committee itself is not a benefit; recruitment is closed.

## P072. Caledon Public Library — accessible formats, CELA, assistive tech — **DEPTH-EDIT** (fold into P071)

All quotes confirmed verbatim at `caledon.library.on.ca/accessibility-accommodation/`,
`/dyslexia/` and `/borrow-download-stream/library-of-things/`, all **200 LOADED-OK** today,
including the CELA Section 32.1 framing, the Video Relay Service description, the C-Pen 7-day loan,
and the sensory-kit line: *"Check them out for in-library use!"* — confirming the sweep's flag that
these are **not a take-home loan**. Currency confirmed: *"The Seed Library has been put away for the
season."*

**Why this moves.** The orchestrator's §7d rule — one row per library system with the services
enumerated — is the right call, and Mississauga (P050) and Brampton (P065) each arrived as a single
bundled record. Caledon arrived split across P071 and P072. Fold P072 into the P071 provider row so
all three systems are modelled the same way.

---

# THE REMAINING BUILDS

## P001. MiWay support-person single fare — **BUILD-PROGRAM**
1. **Entity** — a published MiWay fare rule, stated on two City pages. 2. **URLs** — accessible-services
and fare-prices both **200 LOADED-OK**. 3. **Catchment** — MiWay conventional service, City of
Mississauga; no residency test — it is a fare rule. 4. **Quoted eligibility** — see P053 above;
the "CNIB card holder **or** a person with a disability" disjunction is the row's whole point.
5. **Contact** — miwayhelps@mississauga.ca · 905-615-4636 (MiWay) · 311 / 905-615-4311.
6. **Current operation** — the page carries the Sunflower Program and links the
**2025 MiWay Annual Accessibility Report** PDF at a `/2026/05/` upload path.
No card, no application, no assessment, no medical proof. Ship with P053's absence attached.

## P004. Hidden Disabilities Sunflower Program, MiWay — **BUILD-PROGRAM**
1. **Entity** — a named programme MiWay has joined, with its own section and its own pickup point.
2. **URL** — accessible-services **200 LOADED-OK**. 3. **Catchment** — MiWay riders, Mississauga.
4. **Quoted eligibility**, verbatim: *"MiWay is joining the Sunflower Program to improve the customer
experience for individuals with hidden disabilities through the creation of an inclusive environment
that destigmatizes disabilities and ensures no individual feels overlooked."* · *"The Hidden
Disabilities Sunflower lets us know that you may need some additional support. It is a discreet sign
to indicate to people around you that you may need additional support, help or a little more time."*
· *"You or your carer can use your Sunflower to tell us about the additional help you may need"* —
the carer is named explicitly, which is rare. 5. **Route/contact**, verbatim: *"Lanyards are
available at the Information Booth inside the City Centre Transit Terminal, or via Customer Service
at miwayhelps@mississauga.ca."* 6. **Current operation** — live section on the current page.
Free, no diagnosis, physical pickup point. Reaches the invisible-disability population our transit
rows currently reach only through mobility framing.

## P005. MagnusCards® — Brampton Transit and TransHelp — **BUILD-PROGRAM**
1. **Entity** — a third-party app (Magnusmode) with agency-specific card decks published by two
Peel transit bodies. 2. **URLs** — `brampton.ca/…/MagnusCards.aspx` **200 LOADED-OK**;
`peelregion.ca/transhelp/…/accessible-public-transit-peel` **200 LOADED-OK**. 3. **Catchment** —
Brampton Transit riders; TransHelp passengers across Peel. ⚠ **MiWay is not a participant** — the
sweep has this right, and Mississauga's analogue is the Sunflower Program. 4. **Quoted eligibility**,
verbatim: *"a free mobile app designed for those with autism or other cognitive special needs. It
provides structured, step-by-step guidance with a game design to help teach a variety of life skills
through free downloadable card decks."* Peel's page: *"supports new transit riders and passengers
with autism and other cognitive special needs."* 5. **Contact** — Brampton Transit Customer Service
905-874-2999; TransHelp 905-791-1015. 6. **Current operation** — both deck lists live today.
Brampton's seven decks confirmed verbatim: Fares and PRESTO · Planning Your Trip · How to Ride the
Bus · How to Transfer Buses · Riding the Bus with Your Accessibility Device · Riding Safely ·
Staying Up To Date. TransHelp's six confirmed verbatim: Book a trip · Get ready on trip day · Ride
TransHelp · Make a payment · Travel beyond Peel's borders · **Buy and use taxi vouchers** — the last
matching the live P019 programme, which is good corroboration.
⚠ Worth carrying from the same Peel page: for conventional transit it routes Caledon residents to
**Caledon Community Services**, not to a Town service. Caledon has no municipal conventional transit.

## P010. Mississauga's seven adapted recreation programmes — **BUILD-PROGRAM**
1. **Entity** — a City programme family on one page. 2. **URL** — `…/home/adapted-programs/`
**200 LOADED-OK**; content is in the served HTML today (the sweep's `display:none` note no longer
blocks reading). 3. **Catchment** — City of Mississauga community centres, plus two arenas and the
Living Arts Centre (see P055). 4. **Quoted eligibility** — all seven confirmed verbatim today:
Adult multi-sport *"for adults with a learning, intellectual or physical disability"* ·
Adapted ice skating *"designed for individuals with disabilities"* · Adapted Swim for Life *"an
adapted swimming program for swimmers with disabilities"* · Adapted Fine Arts *"for participants
from ages 13 to 18 with a learning, intellectual or physical disability"* · Children in Motion *"an
adapted program for participants with a learning, intellectual or physical disability"* · Snoezelen
Pool *"perfect for individuals with disabilities, ASD, dementia, or acquired brain injuries — no
diagnosis required"* · Sensory Friendly Swim *"designed to support individuals with Autism Spectrum
Disorder, Sensory Processing Disorder, or medical needs. No diagnosis required."*
5. **Contact** — 905-615-3200 ext. 8147 · recreation.support@mississauga.ca.
6. **Current operation** — live registration deep-links; live Fall 2026 sessions confirmed via the
ActiveNet API (see P055/P058).

**The sweep's central finding is confirmed and is slightly understated.** Governing rule, verbatim:
*"Participants in all recreation programs may bring their own support person at no additional cost."*
Ratios confirmed: skating **1:6**, Swim for Life **1:3**. Of the seven, five put the support person
on the family — and there are **three hard conditions, not two**:
- Adapted ice skating: *"Each participant must bring their own support person who is able to skate
  and join the participant on the ice."*
- Adapted Swim for Life: *"Each participant must bring their own support person who is willing and
  able to go into the water with them."*
- **Snoezelen Pool** (the one the sweep missed): *"Swimmers must be accompanied in the water by a
  caregiver who is at least 14 years of age and comfortable supporting them in a water
  environment."*
The softer four: Adult multi-sport *"The City does not offer a one-to-one ratio in this program.
Caregiver support may be required."* · Fine Arts and Children in Motion *"…Participants may need to
bring their own support persons."* · Sensory Friendly Swim *"We encourage swimmers to be accompanied
in the water by a caregiver where appropriate."*
⚠ Age wording: Adult multi-sport is *"participants must be **older than** 18 years old"*, which is
narrower than the sweep's "18+".

## P011. Recreation Support Program, Mississauga — **BUILD-PROGRAM**
1. **Entity** — the City's one-to-one camp support programme. ⚠ **It no longer has its own page.**
2. **URL** — the content now lives on `…/home/adapted-programs/` (**200 LOADED-OK**); the sweep's
dedicated URL redirects there (see P044). 3. **Catchment**, verbatim: *"This program is only
available for participants registered in City of Mississauga camps."* 4. **Quoted eligibility**,
verbatim: *"Your child may need to attend camp with one-to-one support if they: Receive one-to-one
support at school, such as help from an Educational Assistant; Have a physical, visual, hearing,
development or intellectual disability; Have attention or behaviour challenges; Need support to
participate safely in a group setting; Need extra support at home for personal care, such as eating
or using the bathroom"* 5. **Contact** — recreation.support@mississauga.ca · 905-615-3200 ext. 8147.
6. **Current operation** — live fee, live registration route, current camp ratios.

**The contradiction the sweep identified is real, confirmed, and must ship with the row.** A child
qualifies partly because they *"Need extra support at home for personal care, such as eating or
using the bathroom"* — and the facilitators, verbatim:
> "Recreation support facilitators are often students with limited behaviour management train and
> they: Don't offer the same level of support as educational assistants or behaviour therapists;
> Can only provide verbal prompts for going to the washroom and changing; Can't assist in the
> operation of personal mobility devices, such as lifts, transfers and wheelchairs; Can't administer
> medications; Can't support personal care needs, such a feeding or toileting; Learn basic behaviour
> management, such as redirection techniques; Do not physically stop or restrain participants"
> *("train" and "such a" are the City's own truncations — reproduced.)*

Fee, verbatim: *"Although the Recreation Support Program is subsidized, the cost of registration is
approximately $350 per week. This amount does not include the cost of camp."*
Free alternative, verbatim: *"If your child requires support, you can have their support person
attend with them at no extra cost."* · *"The support person can be any individual over the age of
14, who is familiar with your child's needs and requirements."*

⚠ **Three expectation-setting facts the sweep did not have**, all verbatim: camp ratios *"Junior
Camps (4.5y-6y) – 1 staff for every 10 participants; Senior Camps (6y-14y) – approximately 1 staff
for every 12 participants"*; *"Camps may have groups ranging from 20-30 campers in one program
space"*; and *"the City of Mississauga is proud to offer first-time employment opportunities for
young people, hiring program staff starting at 15 years old. Many of our program staff are high
school students who may have limited experience and training in behaviour management and addressing
diverse needs."*

## P012. Accessibility Support Discount, City of Brampton — **BUILD-PROGRAM**
1. **Entity** — distinct from ActiveAssist despite sitting under its URL path and sharing its
mailbox. Governed by the City of Brampton User Fee By-law. 2. **URL** — **200 LOADED-OK**; the
documentation detail sits in a collapsed FAQ that is present in the served HTML. 3. **Catchment** —
Brampton residents. 4. **Quoted eligibility**, verbatim (City's own missing spaces reproduced):
> "Individuals with a permanent, temporary episodic disability or medical condition lasting 12
> months or longermay qualify for the City of BramptonAccessibility Support Discount. Those who have
> disabilities or medical conditions that are not fully corrected by technical/ assistive aids (e.g.
> glasses, hearing devices. etc.), and significantly affect daily activities (e.g. mobility,
> communication, learning, self-care, etc.) may be eligible for the discount."

Amount, verbatim: *"a Accessibility Support Discount (20% discount off the current rates) for an
annual City of Brampton Fitness or Swim/Skate Membership."*
Documentation, verbatim: *"Applicants with a permanent disability or medical condition must provide:
… one approved government-issued document (i.e. Disability Tax Credit certificate, Ontario
Disability Support Program (ODSP) documentation, or Passport Program documentation)"*
5. **Contact** — activeassist@brampton.ca. 6. **Current operation** — live form; *"Annual memberships
are valid for one year and must be renewed annually to maintain access and eligibility."*
**No income test is published.** The sweep's key point holds and is high-value: a DTC certificate,
ODSP letter or Passport paperwork is complete proof on its own — three documents our families
already hold, with no doctor's appointment on the permanent route. Whether it stacks with
ActiveAssist is unpublished — ledger #8.

## P013. Snow Removal Financial Assistance, City of Brampton — **BUILD-PROGRAM**
1. **Entity** — Council-authorised City programme. 2. **URL** — **200 LOADED-OK**. 3. **Catchment** —
City of Brampton property owners and primary renters, one application per municipal address.
4. **Quoted eligibility**, verbatim: *"Be 65 years of age or older at the date of application or be
an applicant with a **permanent physical disability**."* Amount, verbatim: *"Qualifying applicants can
receive a grant of up to $300 for non-corner lot properties or up to $400 for corner lot properties
with sidewalks on two sides of the property and where both sidewalks are not cleared by City
forces."* 5. **Contact** — srfap@brampton.ca · fax 905-874-2599 · Public Works, 1975 Williams
Parkway · Service Brampton kiosk, 2 Wellington St W. 6. **Current operation** — a dated seasonal
notice, confirmed verbatim today.

**The sweep's narrowing finding stands and is the row's point.** "Permanent **physical** disability"
excludes developmental disability, autism, mental-health disability and episodic conditions — while
Brampton's own Accessibility Support Discount (P012) explicitly accepts all of them. Two programmes
of the same City, opposite definitions of disability.

**Future-date handling, and one thing the sweep could not have known.** The page today says, verbatim:
*"Now Closed for 2025/2026! The deadline for new applications was April 30, 2026."* ·
*"Please note that we are still accepting Renewal and Reimbursement Forms for existing approved
applicants for the 2025/2026 winter season… must be submitted by July 31, 2026."* ·
*"Applications for the 2026/2027 winter season are expected to reopen in October 2026."*
⚠ **As of today (2026-08-20) the July 31 reimbursement window has also closed** — the page's
"still accepting" notice is stale by three weeks. Write the row so it is true today (everything
shut) and true after October 2026 (new applications open). Refresh trigger: October 2026.

## P019. TransHelp Taxi Voucher Program — **BUILD-PROGRAM**
1. **Entity** — a distinct Region of Peel subsidy attached to TransHelp. 2. **URL** — **200 LOADED-OK**.
3. **Catchment** — TransHelp passengers in Peel. ⚠ **Vendor coverage is Mississauga and Brampton
only**, confirmed by enumeration today: Mississauga — A Black Cab 905-822-4000, All Star Taxi
905-602-0000, Blue and White Taxi 905-274-4444; Brampton — A1 Taxi 905-453-6666, A Seven Eleven Taxi
905-454-9999, Bram City Taxi 905-455-1000, Brampton Bramalea Kwik Kab 905-450-1111. **No Caledon
vendor is listed** (checked 2026-08-20). Flag it; do not assert the programme is unusable in
Caledon. 4. **Quoted eligibility** — inherited: *"only TransHelp passengers can use taxi vouchers.
Your TransHelp account must be in good standing"*. 5. **Contact** — 905-791-1015; three in-person
counters confirmed. 6. **Current operation** — current vendor list with live numbers; a braille
version described as newly offered.
Economics confirmed verbatim: *"You purchase a $40 book of taxi vouchers for only $25."* ·
*"You may buy a maximum of 5 books per month."* — up to $200 of travel for $125/month.
Denominations $1/$2/$5, combinable with cash, **no change given** if paying in vouchers only.
ID confirmed: Taxi Voucher ID **plus** government photo ID every time, and the accepted list
includes an **OHIP card** — the one most of our population holds.
⚠ Sharp nuance for the row: *"Participating taxi vendors will take you out of Peel (Brampton,
Caledon, and Mississauga), but not all vendors offer return trips."* and *"You cannot use taxi
vouchers outside of Peel or with non-participating taxi vendors."* You can travel out; you pay cash
for it.

## P043. Next Step to Active Living (NSTAL) — **BUILD-PROGRAM**
1. **Entity** — a City of Mississauga therapeutic-recreation adult day programme with a named
coordinator. 2. **URL** — `…/therapeutic/next-step-to-active-living/` **200 LOADED-OK**.
3. **Catchment**, verbatim: *"A resident of Mississauga or Halton region"* — **cross-boundary**, which
matters for the geography crosswalk. Delivered at Huron Park Recreation Centre, 830 Paisley Blvd. W.
4. **Quoted eligibility**, verbatim: *"Next Step to Active Living (NSTAL) is an adult day program for
persons with an acquired physical disability."* · *"Age 21 or older with a primary diagnosis of an
acquired physical disability including but not limited to Parkinson's Disease, Multiple Sclerosis,
and stroke."* Exclusion, verbatim: *"This program is not suitable for individuals with a diagnosis of
Alzheimer's Disease or other dementias."* Referral gate, verbatim: *"Completion of the Referral for
participation which can be completed by a physician or allied health professional"*.
5. **Contact** — Dawn Pech, Program Coordinator, dawn.pech@mississauga.ca · **905-615-4820 ext.
2294**, weekdays 8:30–4:30. ⚠ The page prints the number twice and one instance is a typo
("905-6915-4820"); use 905-615-4820. Application via `centralregistry.ca`.
6. **Current operation** — named staff with a direct extension; *"The program runs year-round
organized into four annual sessions: winter, spring, summer, and fall"*, *"Sessions vary in length
from 8 to 12 weeks"*.
Fees, verbatim and still unpriced: *"Registration is required with fees calculated on a per activity
basis. Activity fees are calculated each session, which varies in length. Scheduled payments are
available and there is no drop-in."* Plus, new: *"Admission to the program can occur at any time
throughout a session with fees prorated based on the number of days remaining in the session"* —
a good fact for a family mid-year. Daily rate → ledger #5; does not block the row.
We carry no adult day programme for Peel at all. Pair with P060's A.D.A.P.T. (Brampton, 21+) and
P086 SNAPSO (Brampton/Caledon, 21+).

## P047. Therapeutic Recreation programmes — **BUILD-PROGRAM**
1. **Entity** — a City programme stream with its own landing page and its own drop-in schedule.
2. **URLs** — `…/therapeutic/` and its children **200 LOADED-OK**. 3. **Catchment** — City of
Mississauga community centres. 4. **Quoted eligibility**, verbatim: *"Our land and water therapeutic
programs are designed for anyone who requires gentle fitness, is living with chronic disease, or
recovering from an injury or surgery. They are helpful after completing required rehabilitation or
after being advised to be physically active by a doctor."* Named conditions, verbatim: *"Safe and
gentle classes help manage chronic pain and conditions. Programs build strength, stamina, and
stability for those living with arthritis, diabetes, heart conditions, and more."* Plus a named
"Warm Water Fibromyalgia" stream. 5. **Contact** — the recreation contact page.
6. **Current operation** — live drop-in schedule and registration catalogue.
Disability-relevance: this clears the bar on a chronic-condition hook rather than a disability
label — the population that falls between ODSP framing and generic fitness — and it is the parent
of two rows that are explicitly disability-gated (NSTAL, Sauga Stroke Breakers). Insurance note
worth carrying verbatim: *"Coverage varies depending on your insurance, you should check with your
provider."* ⚠ Carry once, cross-reference: Snoezelen and Sensory Friendly Swims appear on **both**
this page and the adapted-programs page.

## P048. Sauga Stroke Breakers — **BUILD-PROGRAM**
1. **Entity** — a named City programme with a named coordinator. 2. **URL** — **200 LOADED-OK**.
3. **Catchment** — Mississauga Valley Community Centre, 1275 Mississauga Valley Blvd.; residency not
published as a bar. 4. **Quoted eligibility**, verbatim: *"'Sauga Stroke Breakers (SSB) is a program
that gives stroke survivors the chance to work on improving their mobility and independence."*
Criteria, verbatim: *"18 years of age or older · Medically stable · Stroke survivor · Independent or
requires minimal assistance in personal care and decision-making."* 5. **Contact** —
terri.dale@mississauga.ca · 905-615-4670 ext. 8282. 6. **Current operation** — live intake process:
*"A meet and greet with an intake interview, facility tour, and opportunity to ask questions will be
scheduled with program staff."* Consent and physician/medical-professional referral forms required;
participants bring their own lunch and arrange their own transport.
Diagnosis-gated and squarely in the 0–65 population. Cost unpublished → ledger #6.

## P049. City-Issued Accessible Parking Permit, Mississauga — **BUILD-PROGRAM**
1. **Entity** — a genuinely distinct municipal permit, not the provincial APP. 2. **URL** —
**200 LOADED-OK**. 3. **Catchment** — Mississauga residential streets. 4. **Quoted eligibility**,
verbatim: *"If you have a provincial accessible parking permit and you're unable to access your home
due to driveway restrictions, you can apply for a City-issued accessible parking permit."* — the
provincial permit is a prerequisite, and the gate is a property condition, not a new medical test.
5. **Contact** — enforcement.parking@mississauga.ca · 311 / 905-615-4311 · Parking Enforcement,
950 Burnhamthorpe Road West, L5C 3B4. 6. **Current operation** — dated operational note, verbatim:
*"Effective April 6, we'll be located at our new location at 950 Burnhamthorpe Road West."*
The operational facts a caregiver needs, verbatim: *"Once we have received your application we'll
need to inspect your property before issuing the permit."* and *"Your permit lasts for one year. To
request an extension please call 311."* Cost not published (not flagged — permits of this class are
routinely free and the page states no fee; do not assert either way).

## P050. Mississauga Library — Accessible Services — **BUILD-PROVIDER**
1. **Entity** — Mississauga Library, a City service with its own subsite and sitemap.
2. **URLs** — `…/library/using-the-library/accessibility/` and `…/homebound-service/` both
**200 LOADED-OK**. The sweep's CELA child page was "NOT LOADED"; the CELA description is on the
parent and I quote it from there. 3. **Catchment** — Mississauga library card holders; homebound
delivery to homes and care facilities. 4. **Quoted eligibility**, verbatim:
Homebound — *"If you are unable to visit the library due to health, have accessibility concerns or
considerations, you can use our homebound services to receive a free monthly delivery."*
CELA — *"The Centre for Equitable Library Access (CELA) collection is designed for people who have
difficulty reading print due to a visual, physical or learning disability."*
Sensory kits — *"Individuals on the autism spectrum, as well as people with anxiety, can find
certain environments stressful. Providing items such as noise cancelling headphones, sunglasses to
reduce light sensitivity, and tactile items to self-soothe can help provide a more pleasant
experience. **Available at all locations (exception: South Common Library).**"*
5. **Contact** — Homebound.Library@mississauga.ca · 905-615-3500 · TTY 905-896-5151.
6. **Current operation** — the maintained per-branch exception (South Common) is exactly the kind
of detail boilerplate pages do not carry; delivery cadence published two ways (*"every four weeks"*
on the parent, *"free monthly delivery"* on the child — carry "every four weeks").
Also confirmed: Victor Reader Stratus DAISY players borrowable from Hazel McCallion Central Library
(Children, Youth & Popular Collections); accessibility-enhanced computers with large-print keyboard
and Magnifier software at **all** locations; Zoom text magnifier; handheld magnifiers at all
locations; sign language interpretation bookable. Eligibility is verified by staff, verbatim:
*"We'll verify your eligibility, ask you about your reading interests and make arrangements with you
about delivery."*

## P059. Support Person fare — Brampton Transit / Züm — **BUILD-PROGRAM**
1. **Entity** — a by-law fare rule, not a web-page claim. 2. **URLs** — customer page
**200 LOADED-OK**; fares page **200 LOADED-OK**; three Council fee-schedule PDFs
**200 application/pdf** (`DocumentId=157331`, `157339`, `22517`). ⚠ The sweep's
`brampton.ca/EN/residents/transit/Pages/Accessibility.aspx` remains a **404**.
3. **Catchment** — all conventional Brampton Transit service; no residency test.
4. **Quoted eligibility** — customer page verbatim: *"A support person accompanying a passenger with
a disability travels for free."* and, in the boarding procedure, *"Passengers are required to board
independently or have their Support Person assist them."* By-law schedule verbatim:
> "Support Person (with a fare paying passenger) Free Free As per Accessibility for Ontarians with
> Disabilities Act (AODA)"

5. **Contact** — Brampton Transit Customer Service 905-874-2999 · 311 / 905-874-2000.
6. **Current operation** — Q1 2026 fee schedule with the **February 9, 2026** increase; Support
Person = Free in both Current and Proposed columns; the identical line appears in the 2021
amendment. Adult cash **$4.50 → $4.75**, PRESTO e-purse **$3.40 → $3.55**, both confirmed in the
schedule. ⚠ The customer fares page publishes $4.75 cash but **not** the $3.55 PRESTO figure and
**never mentions support persons at all** (0 occurrences, checked 2026-08-20) — the by-law is the
only source for both.
The sweep's contrast is confirmed and is the finding: adjacent free-fare lines name their documents
(*"Person with Vision Loss (with CNIB Card)"*, *"Pre-Schooler (age 5 & under, with a fare paying
passenger)"*) and the support-person line names none. There is nothing to apply for, and the
omission is deliberate. Unsettled, verbatim: *"Riders may be asked to present identification at the
Operators discretion."*

## P060. Inclusion and Integration Programs, City of Brampton — **BUILD-PROGRAM**
1. **Entity** — the City's inclusion programme family. 2. **URLs** — `…/Inclusion-Integration.aspx`,
`…/Inclusive-Registered-and-Drop-in-Programs.aspx`, `…/Camp-Information.aspx` all **200 LOADED-OK**.
⚠ `…/Camp-Programming-FAQ-.aspx` is now a **404** (the sweep recorded LOADED-OK). 3. **Catchment** —
Brampton; *"A non-resident fee is applicable for residents that live outside of Brampton."*
4. **Quoted eligibility**, verbatim: *"Our integrated program encourages participants who have a
disability to take part in registered programs with additional support at a 2:1 ratio."*
Camps, verbatim: *"To request additional support for your child while they take part in a City of
Brampton registered camp program, you must register your child into a camp of their choice and then
register for Integration Support Request. Each week of camp has an Integration Support Request
registration option. One to one support is available in integration and inclusion camp settings for
additional fee."* No diagnosis list and no documentation requirement is published — self-declared
disability plus the Inclusion and Integration Participant Profile.
Ages confirmed today: A.D.A.P.T. **21+** · Early Learning, Parent and Child **4–6** · Life Skills
**14+** · Out and About **14+** · Swim and Explore **6–13** · Multi-Sensory Drop-In **6 months–4
years, 14+** · Inclusion Public Swim Drop-In, Inclusion Sensory Skate Drop-In, Inclusion Skating
Small Group, Inclusion Swimming Small Group (all four flagged **"NEW!"**) · Weekly Drop-In Dance
(teens and adults) · Inclusion camps **6–13, 14–20, 21+**, *"scheduled from 9 am to 4 pm."*
5. **Contact** — inclusionprograms@brampton.ca · 905-846-2370 · recreation@brampton.ca · 311.
Registration on PerfectMind. 6. **Current operation** — live banner today: *"Get Ready for Fall
Program Registration — Register for Fall Programs and Winter Camps on August 24. Swimming and
Skating lessons on September 9."*

### ⚠ THE FEE CLAIMS LOSE THEIR SOURCE — STRIP THEM

**The sweep says:** camps *"range from $145 to $425 per week"*, sourced to the Camp Information and
Camp Programming FAQ pages. **Today:** the Camp Programming FAQ page **404s**, and
`Camp-Information.aspx` contains **no dollar figures at all** (grepped 2026-08-20; zero `$` matches).
The range is unsourced. Do not carry it. What *is* published, verbatim, is that 2:1 integration
support carries no stated extra fee and *"One to one support is available in integration and
inclusion camp settings for additional fee"* — an unpublished fee. Both go to ledger #7.

The sweep's headline judgement stands: this is the largest single gap the sweep found. Brampton runs
both segregated inclusion programming **and** integration staffing into ordinary programmes across
the whole 0–65 span, and we carry none of it. Two rows to pair: **A.D.A.P.T. (21+) is a second
municipal adult day programme**, alongside NSTAL and SNAPSO; and **Early Learning, Parent and Child**
is explicitly for the newly diagnosed — verbatim: *"This program offers children that are newly
diagnosed with a disability a supportive space where they will have the opportunity to make
connections with other children, parents and instructors."* — which matches our dominant beta-user
pattern exactly.

## P063. Multi-Sensory Room, Paul Palleschi Recreation Centre — **BUILD-PROGRAM** ⚠ kind changed from `provider`
1. **Entity** — a bookable, rentable municipal sensory facility with its own contact route. It
behaves as its own service, not as an organisation, so it takes the same shape as Caledon's
Snoezelen Room (P069), which the sweep filed as a programme. That inconsistency is the move.
2. **URL** — `…/Inclusion-Integration.aspx` **200 LOADED-OK**. 3. **Catchment** — Brampton;
Paul Palleschi Recreation Centre. 4. **Quoted eligibility**, verbatim: *"Sensory needs are met with
calming light features, sounds, and objects in our new, comfortable, and relaxing sensory space."*
Programmed use, verbatim: *"Multi-Sensory Drop-In (6 months to 4 years, age 14+) — This therapeutic
space will provide individuals living with a disability a personalized sensory input experience."*
5. **Contact/route**, verbatim: *"For information about drop-ins and rentals email
inclusionprograms@brampton.ca."* 6. **Current operation** — described as *"our new… sensory space"*
on a page carrying the live August 24 Fall registration banner.
Neither drop-in nor rental rates are published → ledger #9.
The three-facility pattern is confirmed and is a genuinely useful answer: **Peel has three municipal
sensory facilities and we carry none** — this room, Mississauga's Snoezelen Pool Program, and
Caledon's Snoezelen Room at CCRW.

## P065. Brampton Library — VLS, CELA, assistive tech, Memory Care Kits — **BUILD-PROVIDER**
1. **Entity** — Brampton Public Library. 2. **URLs** — ⚠ **URL CORRECTION.** The sweep's
`bramptonlibrary.ca/programs-and-services/services/accessibility/services-for-people-with-disabilities`
returns **HTTP 200 with a soft-404 body** ("The page you have requested does not exist") — recorded
as LOADED-OK by the sweep, and exactly the failure mode the brief warns about. The live page is
**`bramptonlibrary.ca/services/accessibility/services-for-people-with-disabilities`** (no
`/programs-and-services` prefix), **200 LOADED-OK**, confirmed via `bramptonlibrary.ca/sitemap.xml`.
`…/programs-and-services/services/accessibility`, `…/books-and-more/accessible-collections`,
`…/programs-and-services/services/accessibility/assistive-technology-and-equipment` and
`bramptonlibrary.ca/memory-care-kits` are all genuinely **200 LOADED-OK**.
3. **Catchment** — *"homebound Brampton Residents"*; assistive equipment is branch-specific.
4. **Quoted eligibility**, verbatim, from the corrected URL:
> "The Visiting Library Service delivers library materials to homebound Brampton Residents through
> the help of volunteers. This free service is available to residents who cannot visit the library
> because of age, a physical or visual disability, or temporary immobilization due to illness or
> injury."

⚠ As published this does **not** name intellectual, developmental, psychiatric or hearing
disability. Quote it; do not broaden it.
CELA, verbatim: *"The CELA collection is available to library customers with a print disability. A
print disability is a learning, physical, or visual disability that prevents a person from reading
conventional print."* — this one **does** cover learning disability. Also: *"Brampton Library has a
deposit collection of DAISY audiobooks on CD available for exclusive use by customers with a print
disability."*
5. **Contact** — vls@bramptonlibrary.ca · 905-793-4636 ext. 74228 · TTY 1-866-959-9994. Paper
applications go *"to any Brampton Library branch to the attention of the Supervisor, Volunteer
Services."* 6. **Current operation** — footer **"©2026 Brampton Public Library"**; live application
button; per-branch equipment lists published and not uniform.
Soft absence confirmed: **Brampton Library has no sensory kits** — none appear on any of the four
accessibility pages (grepped 2026-08-20) — unlike Mississauga (all branches but South Common) and
Caledon (in-library use). Its Library of Things carries Memory Care Kits, Seasonal Activity Kits,
ROM Passes, GoPros, telescopes, radon detectors and board games.

## P069. Snoezelen Room at the Caledon Centre for Recreation and Wellness — **BUILD-PROGRAM**
1. **Entity** — separately priced, separately booked, with its own access rules and its own
orientation requirement. It is its own service. 2. **URL** — `…/inclusive-recreation-services.aspx`
§ "Snoezelen Room at CCRW" **200 LOADED-OK**. 3. **Catchment** — CCRW, Bolton; **no residency
restriction published**. 4. **Quoted eligibility**, verbatim: *"The room is often used by individuals
with disabilities, diverse sensory needs, or anyone who benefits from a low-stimulus, controlled
setting."* Access condition, verbatim: *"The room is not supervised by staff during use. Participants
must always be accompanied by a parent, guardian, or support person and may not be left alone in the
space. For the best experience, a one-to-one support ratio is recommended, although groups up to a
maximum of four individuals may attend, if appropriate."* Orientation, verbatim: *"Before the first
visit, support persons are required to complete a short orientation."*
5. **Contact/route**, verbatim: *"Reservation requests are made in person or by phone through
Recreation Customer Service."* — 905-584-2272 ext. 7327 · recreation.inclusion@caledon.ca.
6. **Current operation** — 2026 fee and current summer hours published; same page as the June 1 2026
camp cutoff.
Price, verbatim: *"The Snoezelen Room is available for $5.75 (HST included) per 30-minute time
blocks."* Hours confirmed: Mon–Fri 9:00–19:00, Sat–Sun 9:00–16:00; July/August Mon–Fri 9:00–10:00
and 16:00–19:00, Sat–Sun 9:00–16:00.
⚠ One caveat the sweep did not have, verbatim: *"Equipment availability may vary from time to time
due to maintenance, technical issues, or cleaning requirements. Not all sensory features may be
available during every visit."*

## P071. Caledon Public Library — Visiting Library Service — **BUILD-PROVIDER** (absorbing P072)
1. **Entity** — Caledon Public Library, seven branches. 2. **URLs** — `/visiting-library-service/`,
`/accessibility-accommodation/`, `/dyslexia/`, `/borrow-download-stream/library-of-things/`,
`/services/` all **200 LOADED-OK**. 3. **Catchment** — Town of Caledon residents with a Caledon
Public Library card. 4. **Quoted eligibility**, verbatim:
> "Our Visiting Library Service is designed to bring library materials to members of the community
> who have difficulty visiting a library branch. Our visiting library service has expanded to offer
> a contactless drop-off and pick-up service outside your home with the help of volunteers."

⚠ The hook is **functional**, not diagnostic and not age-gated — quote it, do not narrow it and do
not broaden it. It is, as published, the widest of the three Peel systems.
Cost, verbatim: *"The service is free to residents with your Caledon Public Library card."*
5. **Contact** — **905.857.1400** · **vls@caledon.library.on.ca** · CELA line 905-857-1400 x244 ·
reference@caledon.library.on.ca. 6. **Current operation** — live request form; the Library of Things
page carries a current-season note (*"The Seed Library has been put away for the season"*).
⚠ **The coverage caveat that limits the doorstep leg**, verbatim, on the same page:
> "At this time, we are only accepting volunteer applications to drop-off and pick-up library
> materials for the Caledon East area."

**All three Peel library systems run a home-delivery service and we carry none of the three**, and
the three write eligibility differently: Brampton's names age and physical/visual disability;
Mississauga's names health and accessibility considerations; Caledon's is purely functional. A
single "Peel libraries" answer would be wrong. Fold P072's inventory in: CELA (Section 32.1 print
disability, DAISY, braille, described video, Bookshare), sensory kits **in-library use only**,
Victor Reader Classic (21-day loan, held at Albion Bolton), C-Pen scanning pens (7-day loan),
decodable and dyslexia-friendly books, OpenDyslexic in Libby, Video Relay Service on all accessible
stations, wheelchairs at the Alton and Margaret Dunn Valleywood branches, elevators at Albion Bolton
and Caledon Village.

---

# THE MOVES

## P002. Brampton Transit support-person free travel — **REJECT (duplicate of P059)**
Same programme, same city, same two quoted sentences, same source page. P059 is the strictly
superior record: it carries the same customer-page quotes **plus** the User Fee By-law line and the
Q1-2026 fee schedule, which is what makes the "there is nothing to apply for" finding provable
rather than inferred. Ship P059; fold P002's currency note (the Accessible Service section carries
MagnusCards and Priority/Courtesy Seating) into it.

## P014. Brampton recreation inclusion layer — **REJECT (duplicate of P060 + P063)**
P014's three components are each already a candidate: "Integrated Support" at 2:1 and the
"Participant Profile" are P060's core, and the "Multi-Sensory Room" is P063. All three quotes come
from the same page (`Inclusion-Integration.aspx`) as P060 and P063. Nothing in P014 survives that is
not in one of the two. Fold the cross-city comparison (Brampton **staffs** inclusion at 2:1 where
Mississauga mostly asks the family to supply the support person) into P060 — it is a real
service-level difference between two neighbouring cities and the best line in the record.

## P044. Recreation Support Program (camp inclusion facilitator) — **REJECT (duplicate of P011; URL dead)**
Two failures. **Entity:** identical to P011 — same programme, same five eligibility bullets, same
$350/week, same free-alternative, same contacts. **URL:** the sweep's
`mississauga.ca/recreation-and-sports/camps/recreation-support-program/` now **302-redirects to
`…/recreation-and-sports/home/adapted-programs/`** (verified 2026-08-20; the redirected body is
byte-identical to the adapted-programs page). The dedicated page no longer exists and its entire
content — fee, facilitator limits, camper ratios, support-person rules — was consolidated onto
adapted-programs. Ship P011 against the surviving URL. Fold P044's one distinct claim (the sibling
page `…/camps/camp-information-and-forms/`) into P011 as a secondary link.

## P045. Adapted Programs (7 named City recreation programs) — **REJECT (duplicate of P010)**
Same page, same seven programmes, same seven hooks. P010 is the better record because its rationale
carries the support-person pattern, which is the operationally decisive finding. Fold P045's two
distinct contributions into P010: the index sentence, verbatim — *"Our adapted programs are designed
for people of all abilities. Each program is adapted to promote accessibility and enjoyment for
participants with varied abilities."* (⚠ the sweep's version, *"designed for people of all
abilities, including those with sensory, physical, developmental and intellectual needs"*, is **not
on the page today** — do not carry it) — and the ActiveAssist-credit note.

## P070. Disabled Road Sign Program, Town of Caledon — **DOWNGRADE-TO-NEEDS-VERIFICATION** ⚠ MOVED off SHIP

The programme's existence is well-evidenced. Its **current operation** and its **intake route** are
not, and the sweep's currency evidence does not say what the sweep says it says.

**Test 1 Entity — PASS.** A real Town policy, instituted 2019, with a named application form.
**Test 2 URLs — PASS on load.** `pub-caledon.escribemeetings.com/filestream.ashx?DocumentId=7916`
**200 application/pdf**, 2 pages, text-extracted. MYAP PDF **200 application/pdf**, 29,330 chars
extracted. `caledon.ca/en/government/accessibility.aspx` **200 LOADED-OK**.
**Test 3 Catchment — PASS.** Private residences on Town of Caledon roads.
**Test 4 Eligibility — PASS**, verbatim from the form: *"Disabled Road Signs are intended to warn
drivers they are approaching a private residence in the Town of Caledon where a person(s) with a
permanent disability resides."* Children explicitly in scope, verbatim: *"Sign is intended for: ☐
Applicant ☐ Child(ren) under the primary care of the applicant ☐ Other"* and *"The person(s) the
sign is intended for is a: ☐ Child ☐ Adult (18 years of age or older)."*
**Test 5 Contact — FAIL.** The form publishes **no intake route**: no email, no "submit to" address,
no department. The only address and phone printed on it belong to the **Municipal Freedom of
Information Coordinator** in the MFIPPA collection notice — not a programme intake. A family cannot
act on this today.
**Test 6 Current operation — FAIL.**

### ⚠ THE CURRENCY EVIDENCE IS MISREAD

**The sweep says:** *"carried forward in the **2023–2027** Multi-Year Accessibility Plan as a
standing Town policy — a plan period that includes 2026."*

**What the MYAP actually shows.** The Accessible Road Signs paragraph sits inside the section the
plan introduces, verbatim, as: *"the Town of Caledon worked to achieve the goals outlined in the
Barrier Removal Action Plan and Multi-Year Accessibility Plan (MYAP). The following section will
outline the Town's **accomplishments during this time**."* Its table-of-contents heading is
**"2018-2022 Accomplishments"**, and the entries immediately around it are *"National AccessAbility
Week took place from May 26 to June 1, **2019**"* and the **2019** Accessibility Award for Business.
It is a **retrospective list of things done in 2018–2022**, not a 2023–2027 commitment and not
evidence the programme is running.

**And the corroboration is not there either.** Checked **2026-08-20**:
- Caledon's **2024 Annual Accessibility Status Report** (200, application/pdf, 5,034 chars
  extracted): **0 occurrences** of "road sign" (case-insensitive), 0 of "sign" as a programme.
- `caledon.ca/sitemap.xml` (200, 53,056 bytes): **0 URLs** matching "road-sign" or "disabled-sign".
- The only live artefact is a **2019 staff-report attachment** (Schedule B to Staff Report 2019-0191).

Six years of a 2019 form, a retrospective mention, no web page, no status-report mention, and no
intake route. That is not a shippable row. The sweep's own confidence line said *"medium on the
CURRENT intake route"* — under the brief's rule, that never ships. Ledger #3.

⚠ Two facts to preserve for whoever re-verifies. First, a discretion clause the sweep missed,
verbatim: *"I acknowledge that submission of the Disabled Sign Application does not constitute any
approval or permission from the Town and further agree that nothing, including but not limited to,
the fabrication and placement of any signs, shall obligate the Town in any way to provide or
continue to provide approval for participation in the Disabled Road Signs Program."* Second, the
sweep's "Annual Review Date" claim is **correct** — the form's `IN OFFICE USE:` block carries Date
Received, Date Site Visit Conducted, Date Signage Installed, Signage authorized by, and Annual
Review Date.

---

# PHONE LEDGER

| # | who / number | ask for | the exact question | why it blocks |
|---:|---|---|---|---|
| 1 | Town of Caledon, **311** or **905-584-2272 x. 7750** | Financial Assistance Programs (Finance) | "For the Outdoor Maintenance Assistance Program — is the current year's fund still open, is it allocated first-come, and can it run out before the winter is over? If it is exhausted, are late applicants waitlisted for next year or refused?" | P007. Decides whether this is written as an allocated or a guaranteed benefit. **Non-blocking** — the row ships on the published "funding is limited / still apply" language. |
| 2 | Town of Caledon, **311** | Roads / Finance | "Does the Windrow Removal Assistance Program still exist, who is eligible, and how do I apply? OMAP says I can't have both — which is better for a household on ODSP?" | P007's exclusivity rule is published but its sibling programme is unreachable: 0 hits in the 2026-08-20 sitemap, 404 on the guessed path. **Non-blocking**, but the exclusivity clause cannot be advised on without it. |
| 3 | Town of Caledon, **905-584-2272** / legislative.services@caledon.ca | Accessibility / Roads | "Is the Disabled Road Sign Program still accepting applications in 2026? Where do I send the completed application, and is the 2019 Schedule B form still the current one?" | **P070 — BLOCKING.** No intake route is published anywhere and there is no evidence of current operation. |
| 4 | City of Mississauga, **311** / **905-615-4311** / tax@mississauga.ca | Mississauga Taxes | "(a) What is the indexed low-income tax rebate amount for the 2026 tax year, given the $400 base indexed to the Blended Tax Impact since 2018? (b) What is the outdoor maintenance subsidy amount, or how is it calculated?" | P016 and P015. (a) is now a narrow figure-check, not an unknown. (b) is genuinely unpublished. **Non-blocking** for both rows. |
| 5 | City of Mississauga, **905-615-4820 ext. 2294** | Dawn Pech, NSTAL Program Coordinator | "What is the daily/session rate for Next Step to Active Living, and what does transportation cost on top?" | P043. Fees are "calculated on a per activity basis" and never published. **Non-blocking.** |
| 6 | City of Mississauga, **905-615-4670 ext. 8282** | Terri Dale | "What does 'Sauga Stroke Breakers cost per session, and is there a wellness membership requirement?" | P048. Cost unpublished. **Non-blocking.** |
| 7 | City of Brampton, **905-846-2370** / inclusionprograms@brampton.ca | Inclusion Programs | "(a) What is the additional fee for 1:1 support in an integration or inclusion camp? (b) What is the current weekly fee range for inclusion camps?" | P060. The 1:1 fee is stated as existing but unpriced; the $145–$425 range lost its source when the Camp Programming FAQ page went 404. **Non-blocking** — strip the range, keep the row. |
| 8 | City of Brampton, activeassist@brampton.ca | ActiveAssist / Accessibility Support Discount | "Can the 20% Accessibility Support Discount be combined with an ActiveAssist subsidy on the same membership, or do I have to choose?" | P012. They share a mailbox and a URL path but are different programmes; stacking is unpublished. **Non-blocking.** |
| 9 | City of Brampton, inclusionprograms@brampton.ca | Inclusion Programs | "What are the drop-in and rental rates for the Multi-Sensory Room at Paul Palleschi Recreation Centre, and how far ahead do I book?" | P063. Neither rate published. **Non-blocking.** |
| 10 | **905-458-6217** | Carmen Baker, Program Director, SNAPSO | "Is $90/day still the 2026 rate? How long is the current waitlist, and does Passport funding pay it directly?" | P086. The fee is published but undated on a site whose footer reads © 2024, and the waitlist length is not published. **Non-blocking** — ship the published $90/day with the date caveat. |
| 11 | City of Mississauga, **905-615-3200 ext. 8147** | Recreation Support | "What do the adapted programs cost per session — skating, Swim for Life, Preschool Adapted, Fine Art Studio Fundamentals?" | P010 / P055 / P058. Fees are behind an authenticated catalogue view; the REST API returns a link, not a value. **Non-blocking.** |

No phone item blocks any row except **#3 (P070)**, which is why P070 is the cluster's only downgrade.

---

# MOVEMENT COUNT

**17 of 44 (39%) moved off "build a new row as proposed."**

**Six hard moves:**
| item | proposed | verdict | why |
|---|---|---|---|
| P002 | SHIP (program) | **REJECT** | duplicate of P059, which carries by-law evidence P002 lacks |
| P014 | SHIP (program) | **REJECT** | duplicate — its three parts are P060 and P063 |
| P044 | SHIP (program) | **REJECT** | duplicate of P011; and its URL now 302s to the adapted-programs page |
| P045 | SHIP (program) | **REJECT** | duplicate of P010; one of its quoted hooks is no longer on the page |
| P070 | SHIP (program) | **DOWNGRADE-TO-NEEDS-VERIFICATION** | currency evidence misread (2018-2022 accomplishments, not a 2023-2027 commitment); 0 mentions in the 2024 status report; 0 sitemap URLs; no published intake route |
| P063 | SHIP (provider) | **BUILD-PROGRAM** | it is a bookable, priced service, not an organisation — same shape as P069 |

**Eleven refinements, new-row → edit-an-existing-row:**
P017 · P051 · P055 · P058 · P066 · P068 · P072 · P073 · P075 · P179 · P224.
Seven of these arrived as `kind: correction` or `kind: administrator` and were always going to be
edits; P017 additionally had its premise refuted (the Region routes correctly), and P072 moves
because the one-row-per-library-system rule was applied inconsistently across the three systems.

**Facts corrected against the sweep, inside rows that still ship:** P007 (fund mechanics not
published; Windrow exclusivity missed), P010 (three hard support-person conditions, not two),
P011 (camper ratios, group sizes, 15-year-old staff), P013 (the July 31 reimbursement window has
also closed), P016 (amount is published: $400 + indexing), P019 (no Caledon vendor, confirmed by
enumeration), P033 (the City does say it is automatic; plus condo proration, $5 floor, 3-month lag,
backdating), P045→P010 (index sentence rewritten), P055 (site counts wrong; a hard support-person
requirement missed), P059 ($3.55 is by-law-only, not on the fares page), P060 (fee range lost its
source; FAQ page 404), P062 (title, and the every-owner-eligible property test), P064 (overnight-
parking tension), P065 (recorded URL is a soft-404 under 200), P066 ("various facilities", not
"across the City"), P073 (a third contradiction on the same page), P086 (fee published; waitlist,
capacity, DSO funding route, flexible attendance), P179 (the eligibility quote is a paraphrase that
drops the gate; children's fares; 3-week visitor rule), P224 (25% of *users*, not of *trips*;
adoption unverified).
