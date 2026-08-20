# Verifier V2 — York Region municipal layer (the 9 lower-tier municipalities), W0 Part 2

**Verified live 2026-08-20.** Every URL status below was taken by me today; the status recorded is
today's status, not the sweep's. `data/programs.csv` was read at **2026-08-20 08:57 EDT** and every
carried field quoted below was re-derived from that read — no disk-state claim is inherited.
**Nothing under `data/` was edited.**

Scope: 23 candidates — Y014 Y016 Y017 Y018 Y019 Y021 Y022 Y077 Y191 Y192 Y193 Y198 Y200 Y319 Y320
Y321 Y322 Y330 Y344 Y345 Y346 Y347 Y348 — plus the four named correction specs (tax deferral · home
repair · YRT fares · PLAY).

---

## Verdict summary

| verdict | n | items |
|---|---:|---|
| BUILD-PROGRAM | 14 | Y014 W-S assistive devices · Y016 Georgina B.A.S.E. Camp · Y017 Georgina inclusion supports · Y018 King Inclusion Membership · Y019 King adaptive equipment · Y021 Aurora Mediator Passes · Y022 Aurora Inclusion Services · Y320 Vaughan Medical Waste Exemption · Y321 Aurora Assisted Recycling & Garbage · Y330 EG Accessible Parking Exemption · Y344 Aurora VLS+CELA · Y345 King Library CELA · Y346 EG Home Library · Y347 Georgina VLS |
| BUILD-PROGRAM ×9 | 1 | **Y077 — nine municipal snow/windrow rows, not one.** Four different service shapes; one row would be wrong in seven of nine towns |
| BUILD-PROGRAM (+ absence leg) | 1 | Y348 W-S Library CELA + assistive tech (home delivery = verified absence) |
| BUILD-PROGRAM (new row) | 1 | **C-12-4 East Gwillimbury water/wastewater deferral** — we carry nothing |
| DEPTH-EDIT | 5 | Y191 → `prog_york_mobility_on_request` **and** `prog_york_tap` · Y192 → `prog_york_property_tax_deferral_pwd` · Y193 → `prog_york_play` · Y198 → `prog_king_cap` · PLAY spec → `prog_york_play` |
| DEPTH-EDIT (URL emptying) | 1 | **home-repair spec → `prog_york_home_repair_program`** — empty three URLs, fix the dollar figure |
| REJECT | 2 | Y200 (subsumed by Y077 — same finding, not a second row) · Y322 (not a program: no application, no gate — **must-carry prose, not a row**) |
| Structural | 1 | Y319 — the 6×9 table ships **as corrected below**; its headline claim is wrong today |
| PHONE | 6 | see the phone ledger at the end |

**Movement: 8 of 23 items moved materially (35%)** — above the 25% expectation. The moves are
itemised in "What moved" below. **Two of the moves contradict instructions in my own brief**, and
both are called out loudly.

---

## ⚠️ What moved — read this before the detail

1. **⛔ THE BRIEF'S BY-LAW NUMBER IS WRONG.** My brief instructed me to carry
   *"By-Law No. A-0399-2004-026"* as the legal anchor, quoted from East Gwillimbury. **Two other
   towns' own forms say `A-0339`, not `A-0399`** — Richmond Hill's form (**Rev. 2026-01-07**) and
   King's form, the latter twice and with the amending by-law named. East Gwillimbury is 1 of 3 and
   its sentence also misspells "Pursuant". **Carrying A-0399 would ship a wrong statutory citation.**
2. **Newmarket is a FOURTH conjunctive-test town** and the sweep never classified it as one. It also
   publishes the $23,000/$40,000 thresholds the sweep attributed to only three towns.
3. **Aurora's *page* publishes no eligibility test at all** — the conjunctive test the sweep credits
   to Aurora is on its **form** only. Page-vs-form is a real distinction for a caregiver.
4. **The 55–64 partial stream is regional, not Whitchurch-Stouffville's** — it is on King's regional
   form and Markham publishes "full or partial". The sweep left this "OPEN whether region-wide".
   **But it is a low-income-SENIOR band with no disability test** — that is why it matters.
5. **Two towns publish a LIEN and two publish an ARREARS BAR.** Our row carries neither.
6. **Y319's most actionable claim is wrong today:** "as of 2026-08-19 only King's window is open".
   King's page today says the 2025–2026 period **is now closed**. **Zero of nine windows are open on
   2026-08-20.**
7. **`prog_king_cap`'s `typical_annual_value_high` = 600 is unsupported** — King publishes $300/12
   months and nothing else.
8. **`prog_york_play` under-states overnight-camp eligibility** — the page's criteria are **OR**, our
   row says "restricted to" Housing York residents.

**Method note that reverses a standing sweep rule:** the brief says *"`r.jina.ai` works on
vaughan.ca"*. **It does not, as of today.** `r.jina.ai` now returns a **Cloudflare managed-challenge
interstitial of its own** (`cZone: 'r.jina.ai'`, HTTP 403, ~5.8 KB, *"Just a moment…"*). Vaughan was
403 on **all three** non-browser lanes today — curl/Akamai, r.jina.ai/Cloudflare, and WebFetch.
**Vaughan is browser-lane-only again.** Everything I report for Vaughan was taken in Chrome.

---

# A. ⭐ THE TAX-DEFERRAL CORRECTION SPEC — `prog_york_property_tax_deferral_pwd`

**Verdict: DEPTH-EDIT (`prog_york_property_tax_deferral_pwd`) + BUILD-PROGRAM (new water-deferral row).**

I loaded all nine municipalities myself today. This is the most-corrected row in the cluster and the
corrections are larger than the sweep found.

### Six tests
1. **Entity** — a **York Region by-law** delivered by the nine lower-tier tax offices. Independently
   verifiable: three towns cite it by by-law number on their own forms; every town frames it as
   acting *"in conjunction with the Regional Municipality of York"* (East Gwillimbury, Aurora) or
   *"The Regional Municipality of York administers a Tax Deferral Program"* (King).
2. **URLs, loaded today** — see the table below. All nine reached; eight give real eligibility or
   deadline prose; Georgina's page gives neither.
3. **Catchment** — quoted, East Gwillimbury: *"Property must be located in York Region and be owned
   by the applicant or spouse of applicant as of January 1 of the taxation year."* Markham states it
   the same way: *"The property must be located in the York Region."* Note the shape — **the property
   must be in York Region, but you apply to the town it sits in.**
4. **In-population match** — the disability limb has **no age floor**. Quoted eligibility prose is
   below for all nine. Passes.
5. **Contact** — nine separate tax offices; per-town routes below.
6. **Currency** — **first-party dated: Richmond Hill's application form is stamped `Rev. 2026-01-07`
   and `Tax Year: 2026`.** Markham's page is keyed to *"January 1, 2026"*. Georgina's form sits at a
   `2026-07` path. Passes on first-party dated artifacts, not registry dates.

### URL load status — tax deferral, all checked 2026-08-20
| municipality | URL | status today |
|---|---|---|
| East Gwillimbury | `eastgwillimbury.ca/en/municipal-services/tax-rebate-and-incentive-programs.aspx` | **200 LOADED-OK** (95,951 B) — full eligibility prose |
| Georgina | `georgina.ca/municipal-government/taxes/tax-rebate-and-incentive-programs` | **200 LOADED-OK** (50,236 B) — **one sentence, no test, no deadline** |
| Georgina form | `georgina.ca/sites/default/files/2026-07/seniors-and-low-income-disabled-persons-tax-deferral-program_fillable.pdf` | **200 application/pdf** (187,205 B) — **no deadline anywhere in it** |
| Markham | `markham.ca/permits-licences-taxes/property-taxes/tax-relief-and-rebates` | **200 LOADED-OK** (186,580 B) — ⚠ **deferral body is in a collapsed accordion; recovered from raw HTML** |
| Newmarket | `newmarket.ca/resident-services/property-taxes/property-tax-rebates` | **200 LOADED-OK** (151,595 B) — full prose |
| Whitchurch-Stouffville | `townofws.ca/live/property-taxes/tax-appeals-rebates-and-grants/` | **200 LOADED-OK** (108,385 B) — fullest published test in York |
| Aurora | `aurora.ca/town-services/apply-register-and-pay/property-taxes/` | **200 LOADED-OK** (123,205 B) — **label only, no test, no deadline** |
| Aurora form | `media-002-ca.cdn.govstack.com/aurora-010-ca/media/guqdm1vh/property-tax-deferral-program-form-for-seniors-2025.pdf` | **200 application/pdf** (115,215 B) — ⚠ filename says **2025** and **"for-seniors"** |
| King | `king.ca/propertytaxes` | **200 LOADED-OK** (232,824 B) — label + Sept 30 |
| King form | `king.ca/sites/default/files/images/development-growth/PROPERTY TAX DEFERRAL - Updated 2024.pdf` | **200 application/pdf** (235,675 B) |
| Richmond Hill | `richmondhill.ca/en/online-services/Tax-Assistance-Programs.aspx` | **200 LOADED-OK** (121,438 B) |
| Richmond Hill form | `richmondhill.ca/en/shared-content/resources/documents/Tax-Deferral-Application.pdf` | **200 application/pdf** (79,738 B) — **Rev. 2026-01-07** |
| Vaughan | `vaughan.ca/residential/property-tax-assessment/tax-payments-and-assistance` | **200 in Chrome only** — 403 to curl, r.jina.ai and WebFetch |
| *(the row's current URL)* | `york.ca/york-region/regional-property-taxes` | not the application route — see A5 |

## A1. ⛔ THE BY-LAW NUMBER — my brief's instruction is wrong, and this is the loudest correction I have

**My brief instructed:** *"the legal anchor, quoted from East Gwillimbury's own page, is `By-Law
No. A-0399-2004-026`… [sic — reproduce the typo]."* The brief flagged *"Persuant"* as the typo.
**There is a second error in that sentence and the brief reproduces it as fact.**

- **East Gwillimbury**, page, loaded by me 2026-08-20:
  > "Tax Deferral Program Persuant to Regional Municipality of York By-Law No. **A-0399**-2004-026 and its amendments."
- **Richmond Hill**, application form, `Rev. 2026-01-07`, loaded by me 2026-08-20:
  > "Tax Deferral Program Pursuant to Regional Municipality of York By-Law No. **A-0339**-2004-026 and amending By-Laws."
- **King**, application form, loaded by me 2026-08-20, **stated twice**:
  > "Tax Deferral Program Pursuant to Regional Municipality of York By-law No. **A-0339**-2004-026, as amended by Regional Municipality of York By-law No. **2008-17**"

**Two towns against one, both on controlled application forms rather than a web page, one of them
revised seven months ago, and one naming the amending instrument.** East Gwillimbury's is the
outlier and its sentence already contains a spelling error.

**Ruling: carry `A-0339-2004-026, as amended by By-law No. 2008-17`. Do NOT carry A-0399.**
Flag East Gwillimbury's page as carrying a transposed digit — do not propagate it, and do not
"correct" the towns' quotes when reproducing them.
*(This is the same failure shape as the Vaughan healthline address in §B: a first-party page can be
verbatim-quotable and still wrong, and quoting it faithfully is not the same as it being true.)*

## A2. ⭐ The three eligibility formulations — and the map is different from the sweep's

**CARRIED FIELD, `diagnosis_gate_notes`, quoted verbatim from `data/programs.csv` read 2026-08-20 08:57 EDT:**
> "Eligibility = a person with a disability eligible to claim the disability amount under the Income
> Tax Act (DTC-eligible); ODSP payment slip accepted as proof. Not gated to a diagnosis category.
> Seniors-65+ branch out of V1 scope; PWD stream has no under-65 bar."

**CARRIED `notes`:** *"…disability = DTC-eligible."*
**CARRIED `program_mechanics`:** *"Eligibility: DTC-eligible person with a disability + household income ≤ $23,000 (single) / ≤ $40,000 (2+)."*

**Our row makes DTC-eligibility THE GATE and ODSP receipt merely PROOF. In every one of the nine
towns that publishes a test, that is backwards or incomplete.** Not one town publishes DTC alone.

**CONJUNCTIVE — receipt *AND* DTC (STRICTER than our row) — four towns:**

- **Whitchurch-Stouffville**, page, loaded by me today:
  > "Disabled, as defined by the Ontario Disability Support Program Act, 1997, receiving benefits
  > under the Ontario Disability Support Program, (ODSP) or the Guaranteed Annual Income System for
  > the disabled (GAINS) **and be eligible to claim a disability amount as defined in the Income Tax Act**"
- **Newmarket**, page, loaded by me today — ⭐ **the sweep never classified Newmarket as conjunctive:**
  > "Low-Income Disabled Persons must provide documentation to verify that they are in receipt of
  > benefits under one of the following programs: Ontario Disability Support Program (ODSP) or in
  > receipt of disability amounts under the Social Assistance Reform Act; or Guaranteed Annual Income
  > System (GAINS) for the Disabled **and be eligible to claim a disability amount as defined under
  > the Income Tax Act (Canada)**"
  > "For a single person, income tax assessment notice showing income of $23,000 or less or For a
  > family of two or more persons, income tax assessment notice showing income of $40,000 or less"
- **Markham**, page (accordion body, recovered from raw HTML), loaded by me today:
  > "Low-income person with a disability, you will need to show documents that you: Receive benefits
  > from the **Ontario Disability Support Program** (ODSP) or receive disability amounts under the
  > Social Assistance Reform Act; or Receive benefits from the Guaranteed Annual Income System
  > (GAINS) for the Disabled **and are eligible to claim a disability amount as defined under the
  > Income Tax Act (Canada)**"
- **Aurora — on its FORM ONLY, not its page**, loaded by me today:
  > "Low-income disabled persons must provide documentation to verify that they are in receipt of
  > benefits under one of the following programs: o ODSP (Ontario Disability Support Program)
  > o GAINS (Guaranteed Annual Income Systems) for the Disabled **and be eligible to claim a
  > disability amount defined under the Income Tax Act** • Meet the following income criteria:
  > o Single: $23,000 or less o Family: $40,000 or less"

**RECEIPT-ONLY — no DTC mentioned — four towns:**

- **East Gwillimbury**, page, loaded by me today:
  > "Applicant or spouse of applicant must be in receipt of benefits under one of the following
  > programs: Ontario Disability Support Program (ODSP) Social Assistance Reform Act disability
  > amounts Guaranteed Annual Income Supplement for the Disabled (GAIN) **AND** Applicant must
  > provide a copy of their most recent income tax assessment notice"
  > *(the conjunct here is an income document, not DTC — and **EG publishes no dollar threshold at all**)*
- **Georgina**, 2026-07 fillable form, loaded by me today — and it is drafted **more loosely still**:
  > "I qualify as a 'low-income disabled person' and have attached the following documentation:
  > Ontario Disability Support Program (ODSP); **or** Social Assistance Reform act; **or** Guaranteed
  > Annual Income Supplement (GAIN); **or** Most recent income tax assessment notice and documentation
  > verifying one of the above"
- **Richmond Hill**, page and form, loaded by me today:
  > page: "You must be receiving benefits from the Ontario Disability Support Program (ODSP) or the
  > Social Assistance Reform Act and have a single family income of less than $23,000 or a family
  > income of less than $40,000"
  > form: "Ontario Disability Support Program (ODSP) **payment slip** OR Social Assistance Reform Act
  > disability payment slip AND Most recent income tax assessment notice"
- **King**, form, loaded by me today:
  > "I qualify for a 'Low-Income Disabled Person' and I have attached the following documentation:
  > Ontario Disability Support Program (ODSP) OR Social Assistance Reform Act disability amounts OR
  > Guaranteed Annual Income Supplement for the Disabled (GAINS) OR Most recent income tax assessment
  > notice and documentation verifying receipt of one of the above"

**CATEGORY LABEL ONLY — no test published on the page — three towns (Aurora, King, Vaughan):**
- **Aurora**, page: *"The Regional Municipality of York has made a Tax Deferral Program for seniors 65
  or older or low-income disabled persons. This program makes it possible to defer some increased
  taxes until the ownership of the property changes."* — that is the whole of it.
- **King**, page: *"Tax Deferral is available for Seniors, Low-Income Seniors and Low-Income Disabled Persons."*
- **Vaughan**, page (Chrome, today): *"To be eligible for a tax deferral, the property owner must be
  an older adult who is at least 65 years of age, or a low-income person with a disability."*

**⭐ THE PROVENANCE OF OUR OWN ERROR, and it is worth recording.** Our row says *"ODSP payment slip
accepted as proof"*. **That exact phrase is Richmond Hill's form's checkbox** — the only town in York
that uses the words "payment slip". Our row took one town's proof mechanism, bolted it to a DTC gate
that no town states alone, and published the result as the region-wide rule.

**FIX WORDING (correct in all nine):**
> *The disability test is **receipt of ODSP, Social Assistance Reform Act disability amounts, or
> GAINS-for-the-Disabled** — plus, in Whitchurch-Stouffville, Newmarket, Markham and Aurora, you must
> **also** be eligible to claim the disability amount under the Income Tax Act (the DTC). Income must
> be ≤ $23,000 single / ≤ $40,000 for two or more. The wording varies by town — check your own town's
> page or form before assuming you qualify or don't.*

**⚠ A family DTC-eligible but NOT receiving ODSP/SARA/GAINS is told by our row that it qualifies, and
will be refused in all nine towns.** That is the live harm and it is the inverse of the direction the
sweep emphasised.

## A3. The 55–64 partial-deferral stream — regional, and NOT a disability stream

The sweep found it on Whitchurch-Stouffville and left region-wide status open. **I established it is
in the regional form.**

- **Whitchurch-Stouffville**, page, loaded by me today:
  > "To be eligible for a **partial** deferral, you must: Be 55 to 64 years old and receiving a
  > property tax increase of more than $100 in a reassessment year; Have an annual gross household
  > income of $23,000 or less if single, or $40,000 or less in the case of a family of two or more
  > persons; Be the owner of the property on January 1 of the taxation year for which the deferral has
  > been requested."
- **King's form**, loaded by me today — the same band, on the *regional* application:
  > "(Note: for age group 55-64, only tax increases resulting from reassessment in excess of $100 are
  > eligible for deferral)" · "For Seniors in age group 55-64 only: I qualify as a 'Low-Income Senior'"
  > · "To be eligible for either a **total or partial** tax deferral, the property owner must be a
  > senior citizen who is at least 65 years of age, **or a low-income senior between the ages of
  > 55-64**, or a low-income disabled person"
- **Markham**, page: *"**You may qualify for a full or partial property tax deferral.**"*

**⚠ THE PRECISION THAT MAKES IT USEFUL:** the 55–64 stream is labelled **"Low-Income Senior"** and
has **no disability test at all** — age 55–64 + income only. So it is **the fallback for exactly the
family our row currently mis-advises**: an in-population homeowner aged 55–64 with a disability who
cannot produce an ODSP/GAINS slip still has a route, and it is a route no one has told them about.
It is inside V1's 0–65 population and it is not a seniors carve-out.
**Carry it. Do not model it as a disability stream.**

## A4. Sept 30 — by-law anchored, eight of nine, Georgina the exception — **CONFIRMED 9/9 by me today**

⛔ The consolidated register's old instruction to *"scope the date… or **drop the date**"* is
**SUPERSEDED**; dropping it would be a second error. Confirmed today, town by town:

| town | Sept 30 published? | source I loaded today |
|---|---|---|
| Vaughan | **YES** — *"This program must be applied for annually by Sept. 30."* | page (Chrome) |
| Richmond Hill | **YES** — *"SENIORS AND DISABLED PERSONS MUST APPLY ANNUALLY FOR THE TAX DEFERRAL BY SEPTEMBER 30th"* | form, Rev. 2026-01-07 |
| Newmarket | **YES** — *"Seniors and disabled persons must apply annually for the tax deferral by September 30 of each taxation year"* | page |
| East Gwillimbury | **YES** — *"Seniors and Disabled Persons must apply annually for the tax deferral by September 30 of each taxation year"* | page |
| Whitchurch-Stouffville | **YES** — *"We must receive your application no later than September 30 of the taxation year"* | page |
| Markham | **YES** — *"The application due date is September 30 of the current year."* | page (accordion, raw HTML) |
| Aurora | **YES** — *"Applications must be received annually for any of the deferral programs and by September 30"* | **form only** — page silent |
| King | **YES** — *"Applications must be received no later than September 30th of the taxation year"* | page |
| **Georgina** | **NO — nothing on the page AND nothing on the 2026-07 form** | page + fillable PDF, both by me |

**⭐ Georgina's silence is deliberate-looking, not an oversight:** the very next programme on the same
Georgina page (*Seniors Property Tax Rebate*) **does** say *"This program must be applied for
annually."* The Town knows how to publish a cadence and did not publish one here.

**FIX WORDING (use verbatim):**
> *"September 30 in eight of York's nine municipalities, under York Region By-Law A-0339-2004-026
> (as amended by By-law 2008-17) — confirm with Georgina (revenue@georgina.ca, 905-476-4301), which
> publishes no deadline on its page or on its form."*

**⏰ Live timing note for the build:** today is **2026-08-20**. The Sept 30 deadline is **41 days
away** and this is an **annual re-application** — every existing recipient must re-apply too. This is
the single most diarisable fact in my cluster.

## A5. The URLs point at the wrong body — **C-12-5 CONFIRMED, and it is the same defect as home repair**

**CARRIED, quoted:** `overview_url`, `eligibility_url` and `apply_url` are **all**
`https://www.york.ca/york-region/regional-property-taxes`.
**The row's own `notes` say:** *"Administered by the LOWER-TIER municipality (apply at your city/town
tax office); annual deadline Sept 30."*
**And its own `plain_language_summary` says:** *"You apply through your local city or town tax office…"*

The row tells the family the right thing three times and then links them somewhere they cannot apply.

**The nine correct routes, all verified live by me 2026-08-20:**

| town | apply route | contact |
|---|---|---|
| Vaughan | `vaughan.ca/residential/property-tax-assessment/tax-payments-and-assistance` → *"Property Tax Deferral for Seniors and Disabled Persons (PDF)"* | Service Vaughan 905-832-2281 · service@vaughan.ca |
| Richmond Hill | `richmondhill.ca/en/online-services/Tax-Assistance-Programs.aspx` → `…/documents/Tax-Deferral-Application.pdf` | 905-771-8949 · **revenue@richmondhill.ca** · mail 225 East Beaver Creek Rd |
| Markham | `markham.ca/permits-licences-taxes/property-taxes/tax-relief-and-rebates` → "Apply Senior Tax Relief Online" | 905.477.5530 · **etax@markham.ca** |
| Newmarket | `newmarket.ca/resident-services/property-taxes/property-tax-rebates` → "Application for Property Tax Deferral" | 905-953-5300 ext. 2140 · **taxes@newmarket.ca** · fax 905-953-5150 |
| Aurora | `aurora.ca/town-services/apply-register-and-pay/property-taxes/` → "Property Tax Deferral Program Form" | Access Aurora **905-727-1375** · tax@aurora.ca · 100 John West Way |
| King | `king.ca/propertytaxes` → "Tax Deferral Application" | Finance **905-833-5321 ext. 4572** |
| East Gwillimbury | `eastgwillimbury.ca/en/municipal-services/tax-rebate-and-incentive-programs.aspx` → "Seniors Tax Deferral Application" | Customer Service 905-478-4282 |
| Georgina | `georgina.ca/municipal-government/taxes/tax-rebate-and-incentive-programs` → 2026-07 fillable PDF | **revenue@georgina.ca** · mail 26557 Civic Centre Rd, Keswick L4P 3G1 |
| Whitchurch-Stouffville | `townofws.ca/live/property-taxes/tax-appeals-rebates-and-grants/` | **revenue@townofws.ca** · 905-640-1900 ext 2462/2240 · tax@townofws.ca |

**Fix:** keep `york.ca/york-region/regional-property-taxes` as `overview_url` **only**; **empty
`apply_url` and `eligibility_url`** and carry the nine routes in prose. A single regional apply_url
is not repairable by pointing it somewhere better — there are nine right answers.

## A6. ⚠ TWO GATES NOBODY IN THE SWEEP FOUND, and both can defeat an application

**(a) THE LIEN.** Our row says only *"Interest-free; repaid in full on sale/transfer of title
(spousal transfer exempt)"*. Three towns publish something stronger:
- **East Gwillimbury**: *"The amount of the tax deferral **may be registered as a lien** against the owner's property."*
- **Richmond Hill** form: *"The amount of the tax deferral **may be registered as a lien** against the owner's property."*
- **Aurora** form: *"The amount of the tax deferral **may be registered as a lien** against the owner's property."*

A lien registered on title is not the same fact as "repay on sale" — it affects refinancing and
shows on a title search. **A family should be told before they apply, not after.**

**(b) THE ARREARS BAR — you must be CURRENT to defer.** Two towns publish it:
- **Markham**: *"For seniors who are up to date on their taxes but need help in the future."* and
  *"**In order to qualify for the Tax Deferral, all taxes must be received in full by September 30**
  of the year for which the application refers."*
- **Richmond Hill**: *"If the account is in arrears, a tax deferral cannot be processed."*

⭐ **And Markham publishes the answer for the family this excludes** — a separate *Low-Income Seniors
Property Tax Assistance Program* that forgives late-payment charges on arrears and then enrols you in
the deferral. **It is 65+/GIS only, so it is out of V1's population — but the routing fact is in
scope:** in Markham, a family in arrears is on the wrong programme and there is a named door.
Markham's 2026 deadline for it is **March 30, 2026** (already past).

**(c) THE 75% CEILING** — published by East Gwillimbury, Newmarket, Markham, Richmond Hill and
Aurora, all read by me today: *"The cumulative amount of the deferred and outstanding taxes
(including interest) cannot exceed 75% of the assessed value of the property."* Our row does not
carry it.

## A7. C-12-4 — the SECOND deferral, on the water bill — **CONFIRMED, NEW ROW**

**CARRIED: nothing.** Re-derived by me at 2026-08-20 08:57 EDT — no York water/wastewater deferral
exists in `data/programs.csv`.
**East Gwillimbury's page, loaded by me today, verbatim:**
> "The Town also has a similar deferral option for water/wastewater."

Form path `forms.eastgwillimbury.ca/Taxes_Water_Sewer/Seniors-Low-Income-Deferral-Water-Application`.
**Verdict: BUILD-PROGRAM (new row), confidence MEDIUM** — the offer is first-party stated, but the
form's own eligibility prose is unread, so per the six-test bar this is *a lead with a named door*,
not a fully evidenced row. **Do not infer its eligibility from the property-tax row** — that is the
exact mistake this whole spec is correcting. Pair it with the Georgina phone item.

## A8. Freshness trigger — CONFIRMED, and it is now overdue

Regional Council approved a review of the Low-Income Seniors and Persons with Disabilities Tax Relief
Program on **2024-03-27**; *"Initial findings from survey results will be reported to York Regional
Council in 2025"*; **findings still pending as of today**. Thresholds ($23,000/$40,000) have not moved
and are **not indexed** on any page I read.
**Do not restate the thresholds as settled.** Standing trigger; the promised 2025 report is now ~8
months overdue, which is itself a reason to re-check before a family relies on the numbers.

## A9. The "wrong tier" correction — **REFUTED. Do not re-file.**

Re-derived from `data/programs.csv` at 2026-08-20 08:57 EDT. The row already carries lower-tier
administration in all three places a reader looks:
- `administering_body`: *"York Region (lower-tier municipal tax offices administer)"*
- `plain_language_summary`: *"You apply through your local city or town tax office and re-apply each year by September 30."*
- `notes`: *"Administered by the LOWER-TIER municipality (apply at your city/town tax office); annual deadline Sept 30."*

**Confirmed refuted.** (The row's defect is the URLs, §A5 — not the tier prose.)

---

# B. ⭐ THE HOME-REPAIR CORRECTION SPEC — `prog_york_home_repair_program`

**Verdict: DEPTH-EDIT (`prog_york_home_repair_program`) — EMPTY three URLs, fix the dollar figure,
hedge the programme — plus the PHONE item stands.**

**This is not a confidence downgrade.** The required edit is to **empty or repoint `overview_url`,
`eligibility_url`, `apply_url` and `action_url`.**

### B1. The URL defect — re-verified by me today, and it is worse than "wrong page"

**CARRIED, quoted from `data/programs.csv` read 2026-08-20 08:57 EDT** — `overview_url`,
`eligibility_url`, `apply_url` **and** `action_url` are **all** `https://www.york.ca/support/housing/`.

**I loaded that URL today: HTTP 200, 223,877 bytes.** Extracted body text: 21,460 characters.
**Occurrences of "home repair": 0. Occurrences of "repair": 0. Occurrences of "Renovate": 0.**

The hub names **exactly 16 programmes and supports**, none of them home repair: Apply for Subsidized
Housing · Find Emergency Housing · Find Affordable Housing · Long-term Care Homes · Rent and Utility
Assistance · Housing Developments · Information for Housing Providers · Housing and Homelessness
Actions · Housing Options with Housing York Inc. · Non-profit Housing · Co-operative Housing ·
Housing York Inc. · Rent Supplement · Market Rent · Federal Co-operatives · Housing with Supports.

> **A wrong URL on a dead programme is worse than no URL, because it looks like verification.**
> A caregiver clicking our `apply_url` lands on a real, current, well-maintained page that offers
> them nine other things and gives no signal that the thing they came for is gone.

### B2. The negative legs — four re-verified by me today (the brief asked for two), plus two new ones

| leg | method | my result today (2026-08-20) |
|---|---|---|
| **4. york.ca Solr** | `york.ca/search?search="Home Repair Program"` — the working parameter is `?search=`, **not** the decoy `?keys=` | **RE-VERIFIED. HTTP 200. Body: *"Results 1 - 5 of 5"*, and all five are council records** — *Regional Council April 21 2016* · *Council November 13 2014 Committee of the Whole* · *Committee of the Whole Agenda April 7 2016* · *Council Minutes November 13 2014* · *Committee of the Whole Report 6 2016*. **Zero live pages.** |
| **5. centralhealthline** | `centralhealthline.ca/listServices.aspx?id=10905&region=YorkRegion` | **RE-VERIFIED. HTTP 200, 73,270 B.** Category *"Home Maintenance and Repair - York Region"* lists **Mr. Fix Senior** and the **nine** York Region Snow Removal Assistance Network entries. The phrase "home repair" occurs **once** — in the category's own title. **No York Region home-repair grant.** |
| **7. ⭐ NEW — the global nav** | york.ca renders its **entire site nav** on every page; I extracted it from the housing hub | **The complete york.ca global navigation contains ZERO occurrences of "repair".** This is a stronger leg than the sitemap: it is the site's own authored menu of everything it offers, not a crawl artefact. |
| **8. ⭐ NEW — the healthline cross-link** | the Vaughan windrow record's own *"See Also"* | The record points *"See Also : Home Maintenance and Repair"* — i.e. the funder's sibling index **routes** to that category, and that category (leg 5) has no York grant in it. |
| 1. Region sitemap (3,292 URLs) | inherited — **NOT re-derived by me** | recorded as the sweep's, not mine. **A grep citation is not a grep** — I am not restating it as my own. |
| 2. 582-doc `/resource/` library | inherited — not re-derived | as above |
| 3. Council Subject Index "H", Nov-2022–Jun-2026 | inherited — not re-derived | as above |
| 6. Housing Solutions 2022 report (DocumentId=40695) | inherited — not re-derived | as above |

**Caveat I must keep attached to all of it:** *"york.ca's on-site search does NOT index PDF text"* —
so **leg 4 alone would not be an absence.** It is legs 5, 7 and 8, which are not site-search based,
that make this a positive absence. Legs 1–3 and 6 remain the sweep's claims and are labelled as such.

### B3. ⚠ THE ROW DEFECT THAT IS SEPARATELY TRUE — the "$5,000" has been wrong since November 2014

**CARRIED, quoted:** `typical_annual_value_high` = **`5000`**; `typical_annual_value_notes`:
*"Council-set grants up to $5,000 for accessibility modifications or critical home repairs. Income and
home-value thresholds are indexed annually…"*; `notes`: *"GRANTS (not repayable), **base $5,000**,
accessibility mods + critical repairs; home-value cap ~$400k+5% / income ~2×LICO (indexed)."*

**I fetched the source PDF myself today** — `york.ca/media/62766/download`, **HTTP 200,
application/pdf, 98,009 bytes, 9 pages**, extracted with `pypdf`. (403s WebFetch; 200 to curl with a
browser UA, exactly as the method note says.) It is *"Clause 15 in Report No. 6 of Committee of the
Whole… adopted, without amendment, by the Council of The Regional Municipality of York at its meeting
held on **April 21, 2016**"*, titled *"15 Update on the York Region Home Repair Program"*.

**Verbatim:**
> "On November 13, 2014, Council approved updates to the program through Clause 1 of Report No. 2 of
> the Commissioner of Community and Health Services. The update expanded eligibility to low-income
> households, **raised the single-grant limit from $5,000 to $7,500, and introduced a life-time
> maximum of $15,000** for homeowners who may need assistance in subsequent years."

Also verbatim, and all absent from our row:
> "In 2015, the program included a home value limit of **$424,175** and an income limit of **$77,269**."
> "The household income limit is based on the **40th percentile** of the income range in York Region"
> "Indexed to affordable home ownership threshold in the Regional Official Plan, updated annually."
> "Households that exceed the income limit **by up to 5%** may receive funding provided there are
> extenuating circumstances that warrant approval." *(same 5% discretion on home value)*
> "The program has an annual budget of **$300,000**." — 2015 activity **54 grants / $282,897**
> (2014: 32 / $150,282), i.e. **94% of budget consumed**.
> "**Seventy-seven per cent of clients who received funding were seniors**"
> "Staff transitioned from calls for applications to a **continuous intake** system"

**⚠ A correction to our row's diagnosis framing, from the same PDF:** *"The program initially limited
eligibility to seniors and people with disabilities. One of the 2014 Council-approved updates… was
expanding eligibility to low-income households who are not seniors or people with disabilities."*
So disability is **not** a gate — it is one of three qualifying routes. Our
`eligible_diagnosis_categories` = `physical_disability` is narrower than the programme ever was.

**⚠ Honesty note on the brief's claim about this PDF.** My brief says the 2014/2016 Council report
*"ratifies two of the row's hardest-won notes — York declined Ontario Renovates for homeowners, and
the $50,000 forgivable loan is the housing-provider stream."* **I grepped the full extracted text of
this PDF: it contains no occurrence of "Renovates", "forgivable", or a $50,000 provider stream.**
Those two notes may well be true and sourced elsewhere, but **this document does not ratify them** —
do not cite it for them.

### B4. Termination, and why the PHONE item stays PHONE

**No termination date was found by anyone, including me.** The Commissioner holds delegated approval
authority, so a quiet wind-down leaves no council paper — which is precisely why an absence of
records cannot be read as a positive termination. The evidence supports **"no live public presence
since 2016"**, not **"cancelled on date X"**.

**⛔ PHONE STAYS PHONE. Do not convert this to a ship or to a deletion by inference.**

**Required row edits (all of them, not a subset):**
1. **Empty `overview_url`, `eligibility_url`, `apply_url`, `action_url`.** Do not repoint to
   `york.ca/support/housing/` or anything else on york.ca — there is no correct page.
2. `typical_annual_value_high`: **5000 → 7500**; add a **$15,000 lifetime maximum**.
   Add the 2015 thresholds ($77,269 income / $424,175 home value) **with their date and the 5%
   discretion**, labelled *"2015 figures, indexed annually, current values unpublished"*.
3. `confidence`: **medium → low**, and the plain-language summary must **lead with the uncertainty**,
   not bury it. Suggested opening: *"We can't confirm this programme is still running. York Region
   ran a Home Repair Program with grants up to $7,500 (lifetime max $15,000), but it has had no live
   page since 2016 and the Region's own site, search index and the regional service directory don't
   list it. Call Access York at 1-877-464-9675 and ask for Housing Services before you count on it."*
4. Widen `eligible_diagnosis_categories` beyond `physical_disability`, or note the three routes.
5. **KEEP** the two notes that still stand: York **declined** Ontario Renovates for homeowners, and
   the **$50,000 forgivable loan is the housing-PROVIDER stream, not a homeowner benefit** — flag
   their source as *not* this PDF (see B3).

---

# C. ⭐ THE FARE CORRECTION SPEC — `prog_york_mobility_on_request` (Y191)

**Verdict: DEPTH-EDIT (`prog_york_mobility_on_request`).**

### Six tests
1. **Entity** — York Region Transit, the Region's own paratransit. Confirmed.
2. **URLs, loaded today** —

| URL | status 2026-08-20 |
|---|---|
| `yrt.ca/en/fares-and-passes/fare-chart.aspx` | **200 LOADED-OK** (106,103 B) — live fare table |
| `yrt.ca/en/fares/fare-prices.aspx` *(the stored path)* | **404** → redirects to `/Common/pagenotfound.aspx?aspxerrorpath=/en/fares/fare-prices.aspx` |
| `yrt.ca/en/fares-and-passes/tap-transit-assistance-program.aspx` | **200 LOADED-OK** (115,385 B) |

3. **Catchment** — all nine York municipalities, region-wide. Unchanged.
4. **In-population** — functional eligibility, no diagnosis or income gate. Unchanged.
5. **Contact** — 1-888-762-2950 (TTY 711); TAP 1-877-464-9675 ext. 75581.
6. **Currency** — the live fare chart states **"Fares increased on July 1, 2026."** in the **past
   tense**. First-party, dated, current.

### The defect, both sides quoted

**CARRIED, `typical_annual_value_notes`, quoted verbatim from the 2026-08-20 08:57 EDT read:**
> "Fare is the same as a regular YRT trip ($4.12 PRESTO / $4.50 cash adult, as of 2026; **YRT fares
> increase July 1, 2026**). No separate registration fee."

**THE LIVE PAGE TODAY, `yrt.ca/en/fares-and-passes/fare-chart.aspx`, verbatim:**
> "**Fares increased on July 1, 2026.** Learn more about the fare changes."
> "YRT Fare Chart | Payment Methods | Adult 1 | Youth 2 | Senior 3 | Child 4
> **PRESTO $4.24 · $3.29 · $2.60 · $2.60**
> **Cash, Credit or Debit $4.65 · $4.65 · $4.65 · $4.65**
> Ride to GO 5 Free Free Free Free"

Both figures moved and the forward-looking clause is **seven weeks in the past**. Confirmed
independently by me from the live page, not from the sweep's news article.

**REPLACEMENT SENTENCE — true in both windows, no "will increase":**
> *"Fare is the same as a regular YRT trip. Since July 1, 2026 the adult fare is **$4.24 by PRESTO**
> and **$4.65 by cash, credit or debit** (a 3% increase approved in the Region's 2026 budget; the
> previous fares were $4.12 and $4.50). Youth 13–19 pay $3.29 by PRESTO and children 6–12 pay $2.60;
> children 5 and under ride free. There is no separate registration fee for Mobility On-Request."*

### ⭐ A fare-band finding the sweep did not have, and it matters for our population

The live chart defines the bands: **"Adult: Ages 20 to 64 years"** · **"Youth: Ages 13 to 19 years"**
· **"Children: Ages six to 12 years. Children five years and under ride free."**

**V1 serves care receivers aged ≤65, so a large share of our paratransit riders are NOT adults for
fare purposes.** Quoting only the adult fare over-states the cost for every rider under 20 — by
**$0.95 per PRESTO trip** for a teenager and **$1.64** for a child. Carry the whole band table, not
the adult line.
*(Also live and worth carrying: PRESTO fare capping, and **"Ride to GO"** — free YRT travel with a
valid GO fare.)*

### URL repoint
`yrt.ca/en/fares/fare-prices.aspx` **404s today** (confirmed by me, not inherited). The tree moved to
`/en/fares-and-passes/`. **Repoint any stored fare URL to
`https://www.yrt.ca/en/fares-and-passes/fare-chart.aspx`.**

### Name and alias
**Do NOT rename.** "Mobility On-Request" is correct and current. The row already carries the legacy
alias correctly, quoted: *"'Mobility Plus' is the retired brand name — families and York service
navigators still say 'Mobility Plus', so match it as an alias."* **Confirmed carried. Do not re-file.**

---

# D. The TAP items — `prog_york_tap` (Y191's second half)

**Verdict: DEPTH-EDIT (`prog_york_tap`) — narrow, for the sunset only.**

### D1. The "inverted eligibility gate" correction — **REFUTED. Do not re-file.**

**CARRIED `diagnosis_gate_notes`, quoted verbatim (read 2026-08-20 08:57 EDT):**
> "Eligibility: York resident, age 18–64, income within limits, and NOT already receiving a
> transit-specific benefit through Ontario Works or ODSP (the Transit Discount Program). **NB this
> excludes ONLY those already getting OW/ODSP transit help; being on OW/ODSP per se does NOT exclude
> you; it is an anti-double-dip rule**, the inverse of the Peel/Halton OW/ODSP auto-qualify bypass."

**THE LIVE PAGE TODAY, verbatim:**
> "Currently not receiving transit assistance through Ontario Works or the Ontario Disability Support
> Program (e.g. Transit Discount Program)"

**The carried row states this MORE carefully than the correction does**, and the live page's
*"(e.g. Transit Discount Program)"* confirms our reading exactly. **Refuted. Do not re-file.**
The row also correctly carries the honest modelling note about why this is prose and not a
`program_interaction`.

### D2. The sunset — **CONFIRMS, but ⚠ it does not reach served prose**

**CARRIED `notes`:** *"Program currently authorized through 2026-12-31 (re-verify continuation — see
`int_york_tap_program_sunset_dec_2026`)."*
**LIVE PAGE TODAY, verbatim:** *"The program will run until December 31, 2026."*
Also live and new: *"Applications for 2026 are now being accepted by telephone… **There are a limited
number of spots available.**"*

**⚠ THE FLAG THE BRIEF ASKED FOR — and the answer is no.** I read the row's
`plain_language_summary` in full today. It ends:
> "…You reapply each year, and you load the discount onto a PRESTO card."

**The sunset is in `notes` and in a tracked interaction. It is NOT in the plain-language summary.**
Toronto's lesson applies exactly: *a note in a field nobody serves is not a plan.* The sunset is
**133 days away** and the row's served prose invites a family to apply for an annual programme
without saying it may not exist next year.

**Required edit — add to `plain_language_summary`:**
> *"TAP is approved to run until December 31, 2026 and spots are limited. It has not yet been
> confirmed for 2027 — worth asking when you call."*

Add the same to the fare/value prose so it survives compaction. **This is the one TAP edit that
must ship.**

---

# E. ⭐ THE PLAY CORRECTION SPEC — `prog_york_play` (with Y193)

**Verdict: DEPTH-EDIT (`prog_york_play`) — three separate fixes.**

### E1. The "these four have no own-municipal program" sentence — **CONTRADICTED BY OUR OWN DISK**

**CARRIED `notes`, quoted verbatim (read 2026-08-20 08:57 EDT):**
> "Sits ABOVE the optional municipal recreation programs (Vaughan RecAssist, Richmond Hill Fee
> Assistance, Newmarket CARE, Aurora F.A.I.R. Access, King CAP); **Markham, East Gwillimbury,
> Georgina and Whitchurch-Stouffville have no own-municipal program and route here.**"

**CONTRADICTED, in the same file, at the same read (2026-08-20 08:57 EDT):**
`prog_east_gwillimbury_fair_eg` **is on disk and we ship it.** Its own `notes` say, verbatim:
> "Three streams: FAIR EG general programs, FAIR EG – Older Adults, FAIR EG – Aquatics… **The 6th of
> 9 York municipalities with its own rec subsidy.**"

**Two rows in one file, each asserting the other is impossible.** `prog_york_play` says East
Gwillimbury has no municipal programme; `prog_east_gwillimbury_fair_eg` says it is the sixth
municipality that does. This is not a sourcing problem — it is an internal consistency failure that
any reader of our own data would hit.

- **Markham** — the sweep reports an unpublished programme (905-477-7000 ext. 6258). **Unpublished =
  unverifiable by the six-test bar. → PHONE**, and until then the blanket sentence cannot stand.
- **Georgina and Whitchurch-Stouffville** — correct (browser-verified absences, Y012/Y015). Two of
  four right.

**Fix:** delete the blanket sentence. Replace with the six that are established (Vaughan RecAssist ·
Richmond Hill Fee Assistance · Newmarket CARE · Aurora F.A.I.R. Access · King CAP · **East
Gwillimbury FAIR EG**), name Georgina and Whitchurch-Stouffville as verified absences, and mark
Markham **unconfirmed pending the phone call.**

### E2. The "sits ABOVE" stacking claim — scope it per municipality, and I can only source ONE town

**CARRIED, quoted:** *"Sits ABOVE the optional municipal recreation programs…"* — asserted once,
across five municipalities.

**RICHMOND HILL — loaded by me today** (`richmondhill.ca/en/learn-more/Fee-Assistance.aspx`, HTTP 200,
146,752 B). Its eligibility list ends, verbatim:
> "**Are not receiving funding from another source OR are receiving funding from York Region PLAY and
> require assistance with top-up**"

⚠ **That is narrower than "stacking is permitted".** Richmond Hill's default is *no other funding*;
PLAY is a **named exception, and only for a top-up**. Also published there today, and useful: LICO
thresholds (**$29,380** for 1 person, rising to $77,750 for 7), a **$200 per family member** annual
subsidy that must be used by December 31 and does not carry over, and — a disability hook —
*"a current Ontario Disability Support Program (ODSP) statement with income and name/address"*
accepted as proof of income.

**VAUGHAN — NOT ESTABLISHED TODAY.** Vaughan's Fee Assistance page loaded in Chrome (the only lane
that works); its subsidy forms **403 on every lane** including in-browser fetch. What I can report:
**the word "PLAY" appears ZERO times on Vaughan's Fee Assistance Programs page** (RecAssist ×11,
"York Region" ×7). I could **not** load the form the brief says contradicts the stacking claim.
**→ NV-HOLD on Vaughan's stacking rule; PHONE item raised.** I will not assert a contradiction I
could not read.

**Fix:** *state stackability per municipality, or not at all.* Ship Richmond Hill's rule verbatim
(top-up only); mark Vaughan, Newmarket, Aurora and King **unestablished**. **One sentence across five
municipalities is five claims; I could source one.**

### E3. Y193 — the camp streams — **CONFIRMED, and two things moved**

`york.ca/support/financial-assistance/recreation-subsidies` — **200 LOADED-OK today (221,976 B).**

**Confirmed verbatim:** the auto-qualifier — *"Receive Ontario Works, Ontario Disability Support
Program or **Assistance for Children with Severe Disabilities**"* — and the full name *"Positive
Leisure Activities for Youth (PLAY)"*. **Our row's name is current; no rename.**

**⚠ MOVE 1 — three streams, three DIFFERENT statuses today, and the row carries none of them:**
- **PLAY 2026: OPEN** — but *"applications for Summer 2026 are now closed. Any new applications
  submitted will be considered for **Fall 2026 and Winter 2027 periods only**."*
- **Summer Day Camp 2026: CLOSED** — *"The approval period for the summer day camp subsidy is from
  January to August."*
- **Youth Overnight Camp 2026: OPEN** — *"Applications for the 2026 PLAY Youth Overnight Camp are now
  open."*

The pool recorded only "Summer 2026 closed". **A family asking about camp today gets a different
answer for each of the three streams.**

**⚠ MOVE 2 — our overnight-camp eligibility is TOO NARROW.**
**CARRIED `diagnosis_gate_notes`, quoted:** *"Youth Overnight Camp 12–17, **restricted to** Housing
York Inc./non-profit/co-op residents."*
**THE PAGE TODAY, verbatim:** *"Families who live in York Region, who have children and **meet at
least one of the following criteria** may be eligible: Receive Rent Subsidy · Live in one of the
following communities, Housing York Inc., York Region non-profit Housing, Co-operative Housing
Community in York Region · Receive Ontario Works, Ontario Disability Support Program or Assistance
for Children with Severe Disabilities"*

**It is OR, not AND.** An ODSP or ACSD family that does **not** live in Housing York **qualifies**,
and our row tells them they don't. Given ACSD is the disability key, this is our population.
**Fix `diagnosis_gate_notes`.**

**Also confirmed today, worth carrying:** *"York Region does not guarantee space in programs or
camps."* and *"Applications only need to be submitted once per calendar year."*

---

# F. Y077 + Y200 + the snow/windrow network — **BUILD-PROGRAM ×9**

**Verdict: Y077 → BUILD-PROGRAM, nine rows. Y200 → REJECT (subsumed — it is the same finding as
Y077, counted differently; do not build a second row).**

**The network is 9 of 9.** Y200's framing ("five of nine") and Y077's ("eight municipal records")
count different things — a published disability limb vs. the existence of a record. Neither is the
answer. **The answer is that every one of the nine towns does something, and they do four different
things.** One row would be wrong in seven of nine.

### F1. The four shapes — verified by me today
| shape | towns | what a family actually gets |
|---|---|---|
| **Universal, automatic, no application** | **Vaughan** | every residential driveway cleared, free |
| **Universal by OPT-OUT** | **Richmond Hill** | cleared unless you decline before Nov 15 |
| **Application-gated service** | Aurora · Georgina · King · Markham · Newmarket · Whitchurch-Stouffville | the town clears your windrow if you qualify |
| **Cash reimbursement — the town clears NOTHING** | **East Gwillimbury** | $150 back after *you* hire and pay a contractor |

> **Telling a York family "your town will clear your windrow" is wrong in East Gwillimbury and
> misleading in the six application-gated towns. Telling a Vaughan family to apply is wrong too —
> there is nothing to apply for.**

### F2. ⭐ THE WHOLE-HOUSEHOLD GATES — all four quoted verbatim, all loaded by me 2026-08-20

This is the hidden gate and no programme title hints at it.

- **Georgina** (`georgina.ca/living-here/roads-and-sidewalks/winter-maintenance-and-snow-removal`, 200, 88,707 B):
  > "**Households are eligible if each person over the age of 12 meets one of the following
  > requirements:** 65 years of age or older, or Under 65 years of age and have a formal doctor's note
  > or Functional Abilities Form (FAF) identifying they are unable to shovel snow. **Applicants must
  > reapply every year to receive the service.**"
- **Whitchurch-Stouffville** (`townofws.ca/live/roads-parking-and-traffic/winter-roads/windrow-clearing/`, 200, 101,398 B):
  > "The Town provides a windrow snow clearing service to seniors and physically challenged residents
  > **where there is no able-bodied person living in the household** at no cost."
- **Markham** (`markham.ca/neighbourhood-services/roads-sidewalks/winter-road-services`, 200, 185,282 B):
  > "To qualify for this program, **all individual(s) residing in the household must be 60 years or
  > older** (proof of age is required)."
  > "**If any members of the household are between the ages of 12 years and 60 years, a current and
  > valid doctor's certificate confirming they are physically unable to clear snow must be provided.**"
  > "The City of Markham's Snow Windrow Removal Assistance Program is designed to help disabled and
  > older adults (60 years or older) maintain road access from their driveways during the winter season."
- **Aurora** (`aurora.ca/town-services/roads-and-traffic/winter-maintenance/windrow-removal-pilot-program/`, 200, 111,393 B):
  > "If you are under 65 years of age and **all occupants of the address over the age of 16 are unable
  > to remove snow**." · "$200 non-refundable fee per household." · "The applicant must provide a
  > provincial disability permit or a note from a doctor (on doctors letterhead)."

> **A disabled parent living with a healthy teenager is ineligible in at least four of nine towns.**
> Markham's floor is **60**, not 65 — the only York town using 60 — and its disability route covers
> **ages 12–60**, squarely in our population.

**Paraphrase loses the answer.** Each of these must be carried as the town's own sentence.

### F3. ⭐ Vaughan — C-CRIT-3 CONFIRMED, and the first finder's "verified absence" was the wrong answer

`centralhealthline.ca/displayService.aspx?id=222816` — **200 LOADED-OK today, 59,211 B.** Verbatim:
> "Service Description : **Windrow-clearing service for all residential driveways** windrow machines
> clear about **80 per cent** of snow left by plows at the end of the driveway **within four hours**
> after the plow has passed, not complete driveway does not provide individual services"
> "**Fees : None**" · "**Application : Not applicable**" · "Eligibility / Target Population : Residents of Vaughan"

The first finder's "verified absence" for Vaughan is **literally true and produces the wrong caregiver
answer**: there is no programme *keyed to disability* because **every** driveway is already cleared,
free, automatically. **Carry the lesson in the row, verbatim:**

> ***"No programme keyed to disability" and "no help available" are different findings, and only one
> of them is an answer.***

**⚠ AND THE ADDRESS ON THAT RECORD IS WRONG — confirmed by me today, verbatim:**
> "Address : Vaughan City Hall, 2141 Major Mackenzie Dr **Newmarket**, ON L6A 1T1"

Right street, wrong city. **The postal code adjudicates it: `L6A` is Vaughan/Maple; Newmarket is
`L3X`/`L3Y`.** Carry **"2141 Major Mackenzie Dr, Vaughan ON L6A 1T1"**. Do not propagate the error.
*(This is the second time in this cluster a first-party record is quotable and wrong — see the by-law
number in §A1.)*

### F4. C-12-6 — East Gwillimbury's cap is **75, not 150** — CONFIRMED

**POOL CLAIM (Y077, from the 211central record):** *"a one-time grant of $150 … **150 grants** will be
available for this pilot program"*.
**THE TOWN'S OWN PAGE TODAY** (`eastgwillimbury.ca/en/municipal-services/snow-removal-financial-assistance-program.aspx`, 200, 90,249 B), verbatim:
> "**75 grants are available.**" · "$150 financial grant." · "Be 65 years of age or older at the date
> of application **or be an applicant with a permanent physical disability**."

**Take 75. The registry is stale.** Registries are strong for existence and catchment, weak for
currency — exactly as the rule says.

**⚠ And EG's gate is narrower than "disability":** *"a **permanent physical** disability"*. A
developmental disability or serious mental illness does not obviously qualify. Carry the word
"physical" — do not soften it.

### F5. C-12-7 — the Richmond Hill contradiction resolves to **ONE service** — CONFIRMED

Y064 (universal windrow clearing, no application) and the Y077 network record name the **identical**
richmondhill.ca windrow URL, give eligibility as *"Residents of Richmond Hill"*, Fees: None, and an
**opt-out** application. **They are the same service. Do not build two rows.** Richmond Hill is the
universal/opt-out shape, like Vaughan.
*(`richmondhill.ca/en/find-or-learn-about/Windrow-Clearing-Program.aspx` **404s today** — the page has
moved within richmondhill.ca; the programme is still named in the site's live nav. Repoint before
build; do not record a 404 as a discontinuation.)*

### F6. ⚠ King's on-page contradiction — still live today, and it is a caregiver trap

Both sentences are on `king.ca/SnowRemoval` today (200, 213,538 B):
> "**The Township does not have a windrow clearing program.**"
> "How do I sign up for the Senior Snow Removal Assistance Program? **The Township of King can assist
> by providing services to senior citizens and persons with disabilities.**"

The first is about the general population; a caregiver reading top-down concludes no help exists.
**Our row should lead with the second sentence and explain the first.**

### F7. ⏰ TIMING — **Y319's headline claim is wrong today**

**Y319 asserts:** *"AS OF 2026-08-19 ONLY KING'S WINDOW IS OPEN — a diarisable, time-critical fact and
the most actionable thing in the set."*

**King's page today, verbatim:** *"…application period for the 2025–2026 Senior Snow Removal Program
is **now closed**."* — and no 2026–2027 window is announced on it.

**Corrected statement: as of 2026-08-20, ZERO of the nine windows are open.** King's is the first to
open — historically **August 25** — i.e. in **five days**. Georgina and Whitchurch-Stouffville say
*"check back in the fall"*. The published sequence is King **Aug 25–Oct 24** → Newmarket **Sept 1–30**
→ Aurora **Oct 2–Nov 1** → Richmond Hill **opt-out by Nov 15**. **They do not overlap.**
Carry as a diarisable sequence, **not** as "King's is open".

---

# G. The 6×9 table (Y319) — **ships as the structural row, with its PROG cells re-verified**

**Verdict: structural row, SHIP as corrected.** I verified only the **PROG** cells, as scoped. I did
not re-open absence cells.

| class | PROG cells I verified today | result |
|---|---|---|
| **4. Tax deferral** | **9/9** | ⭐ **ALL NINE CONFIRMED PROG.** No PROG cell collapsed. But the *content* of the cells is more varied than the table records — see §A2/§A4. |
| **5. Snow/windrow** | **9/9** | ⭐ **ALL NINE CONFIRMED PROG**, in four shapes. Vaughan confirmed as UNIV, not absence. |
| **1a/1b. Waste (assisted collection / bag exemption)** | Vaughan (Y320), Aurora (Y321), Markham (Y322) | Vaughan **PROG confirmed**; Aurora **PROG confirmed**; **Markham is UNIV, not PROG and not an absence** — see below |
| **6. Library** | Aurora, King, EG, Georgina, W-S (Y344–Y348) | **all five confirmed PROG**; King and W-S carry a real home-delivery **absence** alongside |

**No PROG cell turned out to be an absence.** The table's cell *labels* survive. **Its headline
timing claim does not** (§F7), and its class-4 cells are internally more varied than a single
"PROG Sept 30" label conveys.

---

# H. Per-item verdicts — the municipal programme rows

All ten pages below were fetched by me on 2026-08-20 and **every quoted sentence was matched against
today's body**, not the sweep's transcript. All returned HTTP 200 with plausible body sizes (no
nav-chrome or challenge costumes).

| item | URL | status today | verdict |
|---|---|---|---|
| Y014 | `townofws.ca/town-hall/accessibility/assistive-devices/` | 200, 99,461 B | **BUILD-PROGRAM** |
| Y016 | `georgina.ca/inclusion` | 200, 55,616 B | **BUILD-PROGRAM** |
| Y017 | `georgina.ca/inclusion` | 200, 55,616 B | **BUILD-PROGRAM** |
| Y018 | `king.ca/Inclusion` | 200, 213,511 B | **BUILD-PROGRAM** |
| Y019 | `king.ca/Inclusion` | 200, 213,511 B | **BUILD-PROGRAM** |
| Y021 | `aurora.ca/…/inclusion-services/` | 200, 129,251 B | **BUILD-PROGRAM** |
| Y022 | `aurora.ca/…/inclusion-services/` | 200, 129,251 B | **BUILD-PROGRAM** |
| Y320 | `vaughan.ca/residential/garbage-and-recycling/medical-waste-exemption-program` | **200 in Chrome only** | **BUILD-PROGRAM** |
| Y321 | `aurora.ca/town-services/accessibility/` | 200, 122,162 B | **BUILD-PROGRAM** |
| Y322 | `markham.ca/neighbourhood-services/recycling-garbage/clear-bag-garbage` | 200, 176,825 B | **REJECT as a row — must-carry prose** |
| Y330 | `eastgwillimbury.ca/en/government/parking-and-idling-control.aspx` | 200, 154,988 B | **BUILD-PROGRAM** |
| Y344 | `aurorapl.ca/accessibility/` | 200, 295,395 B | **BUILD-PROGRAM** |
| Y345 | `kinglibrary.ca/accessibility` | 200, 83,692 B | **BUILD-PROGRAM** |
| Y346 | `egpl.ca/services/home-library-service` | 200, 125,680 B | **BUILD-PROGRAM** |
| Y347 | `georginalibrary.ca/…/visiting-library-service/` | 200, 68,953 B | **BUILD-PROGRAM** |
| Y348 | `wsplibrary.ca/accessibility/` | 200, 304,034 B | **BUILD-PROGRAM (+ absence leg)** |

### H1. Y014 — Assistive devices at Town facilities (Whitchurch-Stouffville) — **BUILD-PROGRAM**
**Six tests.** 1. Town of Whitchurch-Stouffville, its own accessibility function. 2. 200 today.
3. Town facilities. 4. Quoted: *"We also have several assistive devices available at our facilities to
help remove barriers for people with disabilities."* 5. (905) 640-1900 · customer.service@townofws.ca ·
111 Sandiford Drive. 6. Live page; ⚠ **currency is the weak leg — the only signal is a footer
`© 2024`.** Ship at **medium** on currency, high on content.
**Full inventory re-verified verbatim today** (the pool's version was accurate):
> "Leisure Centre – for access to aqua wheelchairs and Hoyer lifts · Library – for access to accessible
> computer stations with scanners, zoom text and voice assistive technology. We also offer large print
> books, audiobooks and e-books · Museum – for magnification sheets · Town offices – vote tabulators
> and assistive hearing devices during elections or for interpretive service, large format print items
> and other alternative formats of documents and forms."
Plus: *"Guide dogs and other service animals are welcome in all Town facilities except where excluded
by law."* and — worth carrying — *"In places where service animals aren't allowed by law, we will take
other measures to make sure everyone can still access our programs and services."*
**A Hoyer lift and an aqua wheelchair at the municipal pool decide whether a family can use a public
facility at all.** Route: *"please contact each facility directly"* — there is no central intake.

### H2. Y016 — B.A.S.E. Camp (Georgina) — **BUILD-PROGRAM**
**Six tests.** 1. Town of Georgina, funded by Canadian Tire Jumpstart Charities. 2. 200 today.
3. Town of Georgina. 4. Quoted: *"specialized summer camp program for children with special needs and
disabilities, made possible through funding support from Canadian Tire Jumpstart Charities."*
5. inclusion@georgina.ca · 905-476-4301. 6. Live fees and dated sessions.
**⚠ THE NAMED EXCLUSIONS — carry verbatim, they are the whole answer for many families:**
> "staff are unable to assist with **toileting, medication administration or feeding**."
A "specialized camp for children with disabilities" that cannot serve a child needing personal care.
**⏰ THE FIVE-DAY WINDOW, verbatim:** *"Applications will be accepted from Wednesday, May 27 at
8:30 a.m. …"* Fees confirmed today: *"Two-day session … $125 per child · Four-day session – June 29 to
July 3 (excluding July 1) | $250 per child"*. Ages 6–13.
**These operational facts decide whether a family gets a summer.** Carry the window in served prose.

### H3. Y017 — Georgina inclusion supports — **BUILD-PROGRAM**
All four limbs re-verified verbatim today:
> "Inclusion support: If an individual requires support to participate in recreation activities, **a
> caregiver or volunteer is admitted to the program at no charge.**"
> "Adaptics is a sensory drop-in program for school-aged children (4 - 14yrs) - no music and minimal
> noise levels."
> ⏰ "…support cannot be guaranteed; we ask that you **submit your request no later than May 1** to
> inclusion@georgina[.ca]"
> ⚠ "**An Adapted Membership is required.** Please contact the pool **905-722-1429** for an application."
**The separate paid Adapted Membership gate for adapted swim appears nowhere else in York and a
caregiver would not guess it.** Georgina's name for the free companion is **"caregiver or volunteer"**
— see §I.

### H4. Y018 — Inclusion Membership (King) — **BUILD-PROGRAM**
Quoted today: *"Introducing King Township's Inclusion Membership – a free membership that makes it
easier for families and individuals with a disability to access the one-on-one support they need"*,
*"available starting **January 5, 2026**"*, *"The membership is now required for signing up for
one-to-one support in a Township program."*
**⭐ THE ORDERING TRAP — verified live today, verbatim, and it costs money:**
> "**Do not register for the camp that you requested support for until support has been confirmed by
> the Township.**"
A family that books first can lose the fee. **This must be in served prose, not notes.**
Free to residents **and non-residents** — rare in York. Annual renewal of the Participant Intake Form.
Contact: inclusion@king.ca · ServiceKING 905-833-5321.

### H5. Y019 — King adaptive equipment loans — **BUILD-PROGRAM**
Verified today: *"Hippocampe-All-terrain Wheelchair is available for use on the trails at Cold Creek
Conservation Area."* Free to registered participants; book ahead via coldcreek@king.ca.
**⚠ Phrase "Wheelchair Basketball" and the Snoezelen room as *announced*, not available** — the page
labels them "Coming Soon". A future-dated fact must be true in both windows.

### H6. Y021 — Mediator Passes (Aurora) — **BUILD-PROGRAM**
Quoted verbatim today:
> "Mediator Passes are available to allow the individual requiring support to be accompanied by a
> Mediator into our Aquatics, Fitness, Gymnasium drop-in programs and pay as you go activities
> **without additional cost to the Mediator**."
**⭐ The naming IS the finding.** No caregiver searching "support person", "attendant" or "companion"
finds the word **"Mediator"**. Carry the local name **and** a plain-language alias — see §I.

### H7. Y022 — Aurora Inclusion Services — **BUILD-PROGRAM**
Two unusual doors, both re-verified verbatim today:
> (1) no diagnosis required for the virtual programs — *"…regardless of formal disability or not."*
> (2) ⏰ *"…at least **two weeks notice** prior to the start of a program to allow for adequate time to
> confirm a staff member."*
Participant Intake Form *"should be completed at minimum every 2 years"* (**biennial** — King's is
annual; see §I). External support persons need a Police Vulnerable Sector Screening.
**⚠ Dated negative, phrased for both windows:** the page says *"March 2027 - see you then!"* —
state Inclusion March Break Camps as **next scheduled for March 2027**, not as an annual programme.

### H8. Y320 — Medical Waste Exemption (Vaughan) — **BUILD-PROGRAM**
**Loaded in Chrome today** (curl/jina/WebFetch all 403). Six quoted sentences, all matched verbatim:
> "Does someone in your household have a **medical condition that results in additional waste that
> cannot be recycled**?"
> "The program provides garbage tags for **20 additional bags/bins per year at no cost**."
> "The form **must be signed by a medical professional** before it is returned to the City as outlined
> in the application."
> "**This program excludes personal protective equipment (PPE).**"
> ⏰ "**Applications are accepted throughout the year** and can be renewed annually."
> ⭐ "**To protect your privacy, all tags provided are standard City of Vaughan garbage tags.**"
**The only programme of this class anywhere in York with no application window at all.** The privacy
provision is a dignity fact worth carrying verbatim — the City deliberately does not mark the
household. Contact: Service Vaughan 905-832-2281 · service@vaughan.ca · 2141 Major Mackenzie Dr,
Vaughan ON L6A 1T1 *(the correct address — cf. §F3)*.

### H9. Y321 — Assisted Recycling and Garbage (Aurora) — **BUILD-PROGRAM**
Quoted verbatim today:
> "If you are **unable to place your recycling or garbage material at the curb**, or **require
> additional collection for dialysis waste** you may qualify for the Town of Aurora's assisted
> collection service."
Fills both class 1a and 1b for Aurora. Free; physician's certification required; annual review.
**⚠⚠ A DISCOVERABILITY FAILURE WORTH CARRYING: it lives on the ACCESSIBILITY page, not on any garbage
or recycling page**, and on that page it sits in a **collapsed accordion** — invisible to a naive
main-content read. **A caregiver searching Aurora's waste section will not find it.** That is a fact
about the service, not just about our crawl, and it belongs in the row.
**⚠ Dialysis-only on the volume side** — Aurora has no general medical-waste allowance.
Access Aurora 905-727-1375 · 100 John West Way.

### H10. Y322 — Markham has no bag limit — **REJECT as a row; MUST-CARRY as prose**
Quoted verbatim today: *"Use regular size clear garbage bag, keep under 18 kilograms. **There is no
bag limit.**"* and *"**Small privacy bags for personal garbage items, 4 bags per collection.**"*
**Not a programme:** no application, no eligibility gate, no administering decision. Per the
disability-relevance inclusion rule this is **routing knowledge, not a row**.
**But it must reach served prose, because the alternative is actively misleading.** A row or answer
saying *"Markham has no medical-waste exemption"* would be true and useless. The correct answer to a
Markham caregiver asking about incontinence or dialysis waste volume is: **there is no limit to be
exempted from, and opaque privacy bags are permitted inside the mandatory clear bag.** The clear-bag
rule would otherwise read as a privacy problem for a family disposing of medical waste; the
privacy-bag allowance is the published answer to that too.

### H11. Y330 — Accessible Parking Exemption (East Gwillimbury) — **BUILD-PROGRAM**
Quoted verbatim today: *"Accessible Parking Exemption — Residents **or visitors** with a valid
Accessible Parking Permit may park in some no-parking areas."*
⭐ Explicitly **not resident-gated** — matters for a family driving in for an appointment.
**⚠ THE OPERATIONAL TRAP, verbatim:** *"You do not leave your parked vehicle on the road **between 2
and 6 a.m.**, unless you have an on-street overnight parking permit"* — **an Accessible Parking Permit
does not beat East Gwillimbury's overnight ban.** Also: permits are not valid during snow events.
**⏰ Currency + refresh trigger:** the exemption sits inside a **one-year parking pilot beginning
2026-05-01** (*"Learn more about EG's Parking Pilot Program"*), reviewable ~May 2027. Set the trigger.
Contact: 905-478-4282 · Civic Centre, 19000 Leslie Street.

### H12–H16. The five libraries (Y344–Y348) — **BUILD-PROGRAM ×5**
All quoted sentences re-verified verbatim today.
- **Y344 Aurora PL** — *"homebound and have no alternative means of obtaining library materials"*;
  CELA *"…self-identify as requiring this service, then you are eligible for CELA registration"*.
  **⚠ Rationing note to carry: VLS is explicitly capacity-limited — *"availability of volunteers"* —
  it is not a guaranteed benefit.** 905-727-9494 (x275 CELA).
- **Y345 King TPL** — CELA confirmed, same self-identify clause. ⭐ **The honest nuance: CELA mails to
  the home, so the print-disability case is covered — a mobility-only case with no print disability is
  not.** Home delivery is a verified absence here.
- **Y346 EG PL** — ⭐ **the broad gate is the find and must not be narrowed in the row:** *"Do you
  struggle to get to the library due to **any sort of limitation**?"* … *"a convenient solution for
  **busy families, shift workers**, or anyone who may have difficulty making a trip to the Library."*
  **East Gwillimbury deliberately does not require a disability for home delivery.** Most York library
  delivery services gate on disability or homebound status; this one does not, and a caregiver who
  assumes they must prove something will not ask. Holland Landing Branch 905-836-6492.
- **Y347 Georgina PL** — *"unable to visit the library in person for an extended period due to
  disability, illness, or surgery"* — age-open, not seniors-gated. *"no fines charged"*; ⚠ *"VLS
  volunteers are **not authorized to transport** VLS patrons to our branches."* 905-476-5762.
- **Y348 W-S PL** — *"visually impaired, or struggle with reading or language"*; *"accessible formats
  and communication supports for **all Library-created documents upon request**"*. explore@wsplibrary.ca
  · 905-642-7323. **Home delivery = verified absence.**

⭐ **The cross-town shape the build must preserve: two of York's nine libraries offer no home delivery
at all (King and Whitchurch-Stouffville), and in both cases CELA is the only substitute — which covers
a print disability but not a mobility-only case.**

---

# I. The within-region divergence the build must preserve (dossier §1.4)

Verified against my Y014–Y022 rows today. **Nine municipalities, and they do not agree on anything.**

| axis | what diverges (verified today unless marked) |
|---|---|
| **What the free companion is CALLED** | Aurora **"Mediator"** · Vaughan **"Support Person Access"** *(not re-verified today)* · Markham and King **"external support person"** · Georgina **"caregiver or volunteer"** |
| **Who pays for 1:1 support** | King and Newmarket free · **Vaughan charges the family, rate unpublished** *(→ PHONE)* |
| **Notice period** | Aurora **two weeks** · Georgina **May 1** for camps · Markham May 19 *(not re-verified)* · King *"before you register"* |
| **Intake renewal** | King **annual** · Aurora **biennial** (*"at minimum every 2 years"*) |
| **Membership required** | King **yes, since 2026-01-05** · Richmond Hill yes |
| **Application window** | Georgina B.A.S.E. Camp **five days (May 27–31)** · Vaughan medical waste **year-round, no window** |

> **⭐ No caregiver searching "support person" finds the word "Mediator."**
> **Every row must carry the local name AND a plain-language alias** (`free companion / support person
> admission`). This is the single highest-leverage build instruction in my cluster — the benefit
> exists in at least five towns under five names, and the name is the only thing a family searches on.

---

# Phone ledger — 6 items, ranked

| # | who | ask | why it stays PHONE |
|---|---|---|---|
| **1** | **Access York 1-877-464-9675 → Housing Services** | Does the **Home Repair Program** still run? Is the cap still **$7,500** with a **$15,000 lifetime** maximum? What are the **current indexed** income and home-value thresholds? **Is there a live URL?** | Six negative legs and no termination record. The Commissioner holds delegated approval authority, so a quiet wind-down leaves no paper. **Absence of records ≠ cancellation.** Cannot be shipped or deleted by inference. |
| **2** | **Georgina Revenue — revenue@georgina.ca · 905-476-4301** | Is there a **tax-deferral deadline**? Georgina alone publishes none, on page or on its 2026-07 form — while eight towns publish **Sept 30**, 41 days out. Also: does Georgina offer the **55–64 partial** stream? | A deadline cannot be inferred from neighbours; guessing costs a family a year. |
| **3** | **YRT / York Region 1-877-464-9675 ext. 75581** | Is **TAP extended into 2027**? *"The program will run until December 31, 2026"* is 133 days out and spots are *"limited"*. Also confirm an ODSP recipient with **no** transit benefit qualifies. | A published sunset is a fact; continuation is not. |
| **4** | **Markham Recreation 905-477-7000 ext. 6258** | Does Markham run its **own** recreation fee-assistance programme, and what are its terms? | **Unpublished = unverifiable.** It is the load-bearing counter-example to the PLAY blanket sentence and cannot be shipped without prose. |
| **5** | **Service Vaughan 905-832-2281 · service@vaughan.ca** | (a) Can RecAssist be **combined with York Region PLAY**? (b) What does Vaughan **charge a family for 1:1 support**? | Vaughan is 403 on curl, r.jina.ai and WebFetch today; its subsidy forms could not be read in-browser either. **NV-HOLD, not an assertion.** |
| **6** | **East Gwillimbury Customer Service 905-478-4282** | What is the eligibility test for the **water/wastewater deferral**? Is its deadline also Sept 30? Does the 2025/26 snow grant (**"pilot"**, 75 grants) continue into **2026/27**? | The offer is first-party stated but the form's eligibility prose is unread. Do not infer it from the property-tax row. |

---

# Method notes measured on this run

1. **⛔ `r.jina.ai` is no longer a Vaughan bypass.** It returns a **Cloudflare managed-challenge
   interstitial of its own** (`cZone: 'r.jina.ai'`, 403, ~5.8 KB, *"Just a moment…"* + *"Enable
   JavaScript and cookies to continue"*). Vaughan was 403 on **curl (Akamai), r.jina.ai (Cloudflare)
   and WebFetch** today. **Vaughan is browser-lane-only again — revert the standing rule.**
2. **Collapsed accordions defeated two of my pages, not one.** Markham's tax-deferral body and
   Aurora's assisted-collection section are both **invisible to text extraction** and were recovered
   only by regexing **raw HTML**. Georgina's windrow programme has the same shape. **Any Markham,
   Aurora, Georgina or Whitchurch-Stouffville "absence" needs a raw-HTML or full-`textContent` re-grep
   before it is recorded.**
3. **Page-vs-form is a real distinction and the sweep collapsed it.** Aurora, King and Vaughan publish
   a *category label* on the page and the *actual eligibility test* only on a downloadable form. A
   verifier reading pages alone gets three "NO-ELIGIBILITY-PROSE" cells that are in fact fully
   specified. **Always fetch the form.**
4. **First-party and quotable is not the same as true.** Two independent instances in this cluster:
   East Gwillimbury's by-law digit (§A1) and the healthline Vaughan address (§F3). **When one
   first-party source disagrees with two others, count the sources — do not privilege the one you
   found first.**
5. **york.ca's global nav is a cheap, strong absence leg** — it is authored, not crawled, and it
   renders on every page. Zero occurrences of "repair" in it is worth more than a sitemap sweep.
6. **`york.ca/media/<id>/download` behaves exactly as documented**: 403 to WebFetch, **200 to curl
   with a browser UA**, extractable with `pypdf`. Confirmed on a 9-page, 98 KB council report.

---

**Prepared by Verifier V2 (municipal layer), 2026-08-20. No files under `data/` were modified.**

---
---

# SECOND BATCH — 11 rows (transit · libraries · fire)

**Verified live 2026-08-20**, after the first batch. **Reported separately so movement rates stay
distinguishable.** Nothing under `data/` was edited.

**Register re-derived, not inherited.** `notes/w0p2_pool/york/york_pool.csv` at 2026-08-20 09:16 EDT:
**429 lines / 428 data rows**, dispositions **NEEDS-VERIFICATION 143 · SHIP 120 · ABSENCE 75 ·
DEPTH 50 · OUT-OF-SCOPE 24 · PHONE 16**. All 12 ids named in the second brief are present
(Y396–Y400, Y404–Y407, Y413, Y423, Y426). **Confirms the peer's counts; no id collision with my first
batch.** Batch 1 needs no rework.

## Second-batch verdict summary

| verdict | n | items |
|---|---:|---|
| BUILD-PROGRAM | 2 | **Y397** Priority & Courtesy Seating · **Y400** Newmarket PL support-person waiver + VLS |
| BUILD-PROGRAM (promoted from NV) | 1 | **Y396** myRide Travel Training — *see the currency ruling* |
| BUILD-PROGRAM (new, my find) | 1 | ⭐ **YRT Support Person Assistance Card** — a disability-keyed fare concession the fares-tree sweep missed |
| DEPTH-EDIT | 1 | **Y398** Vaughan PL collections → depth on Y047/Y048 |
| PHONE | 1 | **Y399** Markham PL Work Experience Program |
| ABSENCE — ship, **narrowed** | 1 | **Y405** no disability fare *for the rider* — must be re-scoped |
| ABSENCE — ship as written | 1 | **Y406** no taxi scrip |
| ⛔ **ABSENCE — DO NOT SHIP** | 1 | **Y407** "eight of nine" — **REFUTED at two cells by me today** |
| ABSENCE — ship, with a tier caveat | 1 | **Y413** fire registry ×7 |
| NV-HOLD | 1 | **Y404** accessible taxis at meter rate |

**Movement: 5 of 11 moved materially (45%).** Higher than batch 1's 35%, and concentrated in the
absence records — which is the expected shape, because **absences are the claims most likely to be
under-verified and hardest to falsify by re-reading the same page.**

---

## ⛔ B2-1. Y407 — "no borrowable sensory/disability kit in EIGHT of nine" — **REFUTED. DO NOT SHIP.**

The peer asked me to **verify the method, not the conclusion.** I did, and the method produced two
false absences. **This is the most consequential finding in either batch.**

### Refutation 1 — Whitchurch-Stouffville publishes a collection literally named "Sensory Kit"

`wsplibrary.ca/lendery/` — **200 LOADED-OK today, 303,933 B.** Its own Lendery sidebar navigation
reads: *"Lendery · Home & Garden Equipment · Sports & Fitness Equipment · Snowshoe-lending ·
Technology Equipment · Chromebooks · **Sensory Collections** · Park Passes · Rom Passes · zoopass"*.

The **"Sensory Collections"** link, taken verbatim from the page's own HTML today:
```
https://wsplibrary.bibliocommons.com/v2/search?custom_edit=false&query=collection%3A%22Sensory%20Kit%22&searchType=bl&suppress=true
```
The catalogue collection is named **`collection:"Sensory Kit"`**. The label appears three times in the
sidebar and again on a linked promotional image module.

**Y407 claims, quoted:** *"WHITCHURCH-STOUFFVILLE … each system's own accessibility page loaded in
full with a browser UA (200 / … 304,032 B) and keyword-scanned; each publishes assistive TECHNOLOGY …
but **NO borrowable sensory kit**."*

**The byte count matches what I loaded — the finder read the right site and the wrong page.** The
sensory collection is not on the accessibility page; it is in the **Lendery**.
⚠ **And my own batch-1 Y348 note has the same hole:** it records that all 29 child sitemaps and 97
page URLs were enumerated and grepped — but the grep pattern was
`home|deliver|bound|outreach|visit|senior|shut|door|mobile|book`, **which contains no sensory, kit,
autism, dyslexia or adaptive term.** A 97-URL enumeration with the wrong keyword list is not a sweep.

### Refutation 2 — Georgina's Lendery lends C-Pens, explicitly disability-framed

`georginalibrary.ca/services/library-services/lendery/` — **200 LOADED-OK today, 84,661 B**, verbatim:
> "**C-Pens** are handy, portable devices designed to make reading and learning more accessible for
> people of all ages… **C-Pens are particularly helpful for individuals with dyslexia, vision
> impairments, or other reading challenges.** They can assist with reading comprehension by defining
> words, translating text into different languages, and even saving notes for later… **Place a hold on
> a left-handed C-Pen, or a right-handed C-Pen** in the catalogue."

That is a borrowable assistive device with a **quoted disability hook** and a left/right-handed pair —
an accessibility refinement. ⚠ **And Y398 records C-Pens as Vaughan-only**, with the pool pre-check
*`"C-Pen" 0`* hits. **Two of nine systems lend them.**

### The method flaw, named

**The nine systems were not checked the same way.** Y407 checked the **accessibility page** for King,
Whitchurch-Stouffville, Georgina and Newmarket, and the **Library of Things** for Richmond Hill and
Aurora. **Both false absences are in the accessibility-page group, and both real collections are in
the Lendery.** The error correlates exactly with which page was read.

> **The transferable rule: in York libraries the disability *lending* lives in the Lendery /
> Library of Things; the accessibility page describes in-branch *technology*. Checking one is not
> checking the other — and this is the mirror image of batch 1's Aurora finding, where the assisted-
> collection programme lived on the accessibility page and not on the waste page.**
> **A disability service can live in either place. An absence needs both.**

**And the peer's own warning was right and was not applied:** *"a library catalogue search is not a
site search — a kit can exist as a catalogue record with no web page."* W-S's Sensory Kit is exactly
that: **a catalogue collection with no web page of its own**, reachable only from a nav link.

### What I could and could not establish

| system | status after my check |
|---|---|
| Vaughan | **HAS** — four collections (Y398), confirmed today |
| **Whitchurch-Stouffville** | ⭐ **HAS** — `collection:"Sensory Kit"`, published and linked. *I verified the collection is published; I could not count its items (BiblioCommons returned a 485 KB JS shell to `format=rss`).* |
| **Georgina** | ⭐ **HAS** — C-Pens, dyslexia/vision-framed, holdable |
| Aurora | **UNRESOLVED** — my raw grep of `aurorapl.ca/library-of-things/` (200, 539,467 B) returned one sensory hit and it is *"Franklin Sensors"*, **a stud finder**. The finder's "not found, not absent" qualifier is correct and stands. |
| East Gwillimbury | Busy Bins — **correctly excluded**, no disability hook |
| Richmond Hill | ⚠ **method concern** — the page returns only **8,974 characters** of static text from a 191,602-byte response. The 13 categories Y407 lists are **not in the fetched HTML**; they are JS-rendered. The byte count matches the finder's exactly, so the enumeration claim is not reproducible from what was fetched. |
| King · Newmarket · Markham | **UNTESTED by me** — my guessed Library-of-Things URLs 404'd for King and Newmarket, and `markhampubliclibrary.ca/things/` returns **200 / 414,561 B that is a blog post titled "Things graduates should include on their CV"** — a textbook false 200, verified by body not status. **Nobody has enumerated the lending collections for these three.** |

**Disposition: the absence cannot ship at any count.** It is refuted at two cells, unreproducible at
one, and untested at three. **Send it back for a Lendery-scoped re-sweep of all nine**, with a keyword
list that actually contains `sensor|kit|autis|dyslex|adaptive|C-Pen|fidget|weighted|communication`.
**Shipping it as written would tell a Stouffville or Georgina family their library has nothing, when
it has the exact thing they came for.**

---

## ⭐ B2-2. A NEW ROW THE FARES SWEEP MISSED — YRT **Support Person Assistance Card**

Found while testing Y405. **Not in the second brief and not in the pool rows I was given as a row of
its own** — Y405 names `prog_york_yrt_support_person_card` in its `route` field, but the record is
worth building and it **directly qualifies Y405's absence.**

**Why the fares sweep missed it:** Y405's method is *"the complete YRT fares-and-passes section
enumerated — ALL 16 `/en/fares-and-passes/` CHILD PAGES EXTRACTED FROM ITS HTML."*
**The Support Person Assistance Card is not a `/en/fares-and-passes/` child.** It lives at
`https://www.yrt.ca/en/schedules-and-maps/support-person-assistance-card.aspx` — **confirmed in
yrt.ca's sitemap.xml and in the fares nav, which lists it under "Programs" while linking out of the
fares tree.** A section enumeration cannot find a programme the section only links to.
*(I first guessed the `/en/fares-and-passes/` path and got a **404** — the guess reproduces the
finder's blind spot exactly.)*

### Six tests
1. **Entity** — York Region Transit. Real, its own application form and card.
2. **URLs** — `yrt.ca/en/schedules-and-maps/support-person-assistance-card.aspx` **200 LOADED-OK today
   (101,620 B)**; application form PDF linked on-page. *(the `/en/fares-and-passes/…` path **404s** —
   do not store it.)*
3. **Catchment** — YRT conventional + Viva, all nine municipalities.
4. **In-population, quoted:**
   > "Customers who need to be accompanied by a support person when travelling on YRT **because of
   > their disability (permanent or temporary)** may apply for the Support Person Assistance Card."

   No age floor; explicit under-16 provision. Squarely in population.
5. **Contact** — YRT (form mailable on request by phone); applications **by mail only**.
6. **Currency** — same-site first-party dated signal (*"Fares increased on July 1, 2026"*); live
   application form.

### The facts to carry, all quoted from today's page
> "The Support Person Assistance Card **permits a support person to travel with the eligible customer
> (cardholder) at no additional cost**. A cardholder may travel with **different support persons at
> different times**. **Additional companions must pay a fare.**"
> "A support person is someone who assists the cardholder with **communication, mobility, personal
> care/medical needs or with access to goods, services or facilities**."
> "The card will be issued for a **maximum of 10 years** for customers aged 16 years old and over, and
> for a **maximum of five years** for customers under the age of 16."
> "**Part B** must be completed and stamped by an authorized regulated health care professional…
> **Licensed physician · Registered nurse · Registered occupational therapist · Physiotherapist ·
> Licensed optometrist or ophthalmologist · Certified rehabilitation specialist**"
> "One (1) current passport-quality photo… **50 mm wide by 70 mm high**… **Incomplete forms will not
> be accepted.**"

**⚠ A drafting defect on YRT's own page, worth carrying so a family isn't tripped by it:** the page
describes **only Parts A and B**, then instructs that the photo's reverse *"must be initialed by the
authorized regulated health care professional who completes **Part C** of the application form."*
**Part C is never defined on the page.** Tell the family to have the professional initial the photo
back **and** complete their section, and not to worry about the missing label.

**Verdict: BUILD-PROGRAM.** The broad certifier list (an OT or physiotherapist will do — not only a
physician) and the **10-year** validity are the two facts that most change a family's effort estimate.

---

## B2-3. Y405 — no disability fare — **SHIP, but NARROWED**

**The absence is real for the rider and I confirmed its core evidence myself in batch 1**, from the
live fare chart: *"Adult: Ages 20 to 64 years. Youth: Ages 13 to 19 years. Senior: Ages 65+ years.
Children: Ages six to 12 years. Children five years and under ride free."* — **four categories, none
disability-based.** Cash/credit/debit is **$4.65 flat for everyone**. Re-confirmed today:
`transit-fare-assistance.aspx` (200, 99,481 B) — *"YRT offers two special discount programs"* (TAP and
YRT@Work).

**⚠ But as written the row over-claims.** "No disability fare on YRT conventional service" will be
read by a caregiver as *"being disabled gets you nothing on the bus"* — and that is false, because the
**Support Person Assistance Card is a disability-keyed fare concession on exactly that service**, with
a medical certification gate.

**Re-scoped wording:**
> *"YRT has no reduced fare for a rider's own disability — fares are set by age only (adult, youth,
> senior, child), and a disabled adult pays the full $4.24 PRESTO / $4.65 cash fare. What does exist:
> the **Support Person Assistance Card**, which lets a support person travel with you free; **TAP**,
> which is income-based, not disability-based; and **Mobility On-Request** paratransit at the same
> fare. Unlike Milton and Oakville, York publishes no disability fare concession for the rider."*

Keep the cross-area warning — **Milton and Oakville publish disability concessions and we carry
them** — it is the reason the row exists.

---

## B2-4. Y406 — no taxi scrip in York — **SHIP as written**

Three legs, and the third is what makes it an answer rather than a null: **Markham Transit ran a taxi
scrip programme from the 1980s until it was folded into York Region Transit's Mobility Plus service** —
the scrip did not vanish, it *became* the paratransit service we already carry. I independently
confirmed the enumeration leg today (`transit-fare-assistance.aspx` names only TAP and YRT@Work).
The row's own **medium-confidence caveat on the lower tier is correct and should survive** — eight of
nine municipalities have no municipal transit at all, so there is little to enumerate, but it was not
enumerated.
**Reads with Y405 and the peer's CHATS note:** *"CHATS is unable to provide wheelchair-accessible
transportation to residents of York Region."* **No disability fare + no scrip + no CHATS wheelchair
service = the honest answer for a low-income York wheelchair user is that the options are thin:**
Mobility On-Request, TAP on income, the Support Person card for a companion, ADAPT, Routes' single
accessible van, or a private operator. **Say the thinness plainly rather than padding the list.**

---

## B2-5. Y404 — accessible taxis at meter rate — **NV-HOLD** (I tested the call; the disposition holds, for a firmer reason)

Loaded in Chrome today (vaughan.ca is browser-lane-only — see the batch-1 method note). Quoted verbatim:
> "Did you know the city of Vaughan was the **first** municipality in York Region to **provide** a
> wheelchair accessible taxi service **at a meter rate**? This allows people with disabilities in
> Vaughan, the Township of King and the City of Markham to take a taxi…"
> "The accessible taxi can accommodate a passenger in a wheelchair or scooter as well as other passengers."
> "All accessibility taxi drivers are trained on how to provide accessible customer service to people
> with disabilities, as required by the Accessibility for Ontarians with Disabilities Act (AODA)."

**The peer is right that it has a disability hook** — a meter-rate guarantee that exists *because* the
vehicle is accessible is disability-specific, not generic. It passes the inclusion rule.
**It fails the six-test bar on three tests, and I searched for the missing one and it is not there:**
- **Test 5 Contact — FAILS.** I regexed the rendered page for any booking route (broker, operator,
  phone). **No match.** No broker, no number, no licensed operator named.
- **Test 6 Currency — FAILS.** No body date; the only signal is a 2022-10 image asset path.
- **Test 2 URLs — FAILS on the child leg.** No by-law cited, no licensing schedule, no child page.

**And a fourth problem neither the finder nor the brief names, which I think is decisive: the sentence
is historical, not operative.** *"…**was the first** municipality… **to provide**"* is civic-pride
retrospective on a **business-licensing** page. It does not say the service runs today, name an
operator, or state a current fare rule.

**⚠ The risk of shipping it as routing knowledge as-is** is the home-repair failure in miniature: it
asserts a **three-municipality catchment (Vaughan, King, Markham) published by one municipality**, with
nothing to call. Telling a Markham family "you can get an accessible taxi at meter rate" on that basis
is plausible-looking guidance they cannot act on — **and given Y405/Y406, this is precisely the family
with no other options, i.e. the worst family to hand a dead end.**

**Verdict: NV-HOLD + PHONE (Vaughan licensing).** If a broker or operator can be named it becomes a
genuinely valuable row — a meter-rate guarantee decides affordability for a wheelchair user. Until
then it is neither a row nor safe routing knowledge.

---

## B2-6. Y413 + the fire axis — **SHIP the absence, but it is NOT a seventh class on the 6×9 table**

The peer asked me to rule explicitly. **My ruling: do not make it 7×9. Model it as a two-tier axis.**
Stated explicitly, with the reason:

**All six classes on the 6×9 table share a property the fire axis does not have: the lower tier is the
sole provider.** If Georgina does not clear your windrow, nobody does. If your town has no bag-limit
exemption, there is no regional one. **The fire registry is different: there is a regional substitute
that covers all nine municipalities — York Regional Police's Vulnerable Person Registry.**

Putting fire in the same table as windrow would render as **"7 of 9 have nothing"**, which is false and
would produce the wrong caregiver answer in seven municipalities. The true shape is:
**every York family has a registry (YRP's); Vaughan families additionally have a municipal one.**

**Y413's own text already contains the argument for this**, and it should be honoured rather than
overridden: *"⚠ BUT SEE THE PERSONAL MEDICAL INFORMATION KIT ROW: THE FILE-OF-LIFE SHAPE EXISTS AT THE
REGIONAL TIER, so reporting the lower-tier absence alone is misleading."* **Exactly. The same logic
governs the registry itself, not just the File of Life.**

**What must survive into the build (the within-region divergence, preserved):**
- **Vaughan** — municipal fire registry **in addition to** the regional one. The load-bearing sentence,
  as the peer verified it: *"**Please note: the City's registry is separate from York Regional Police's
  registry.**"* → **a Vaughan family must register TWICE for full coverage**, and nothing on either
  side tells them so. Retention: *"the list is retained for a period of one year from the date
  received"* — **an unrenewed entry silently disappears**, which makes this a diarisable annual task,
  not a one-time action.
- **Richmond Hill** — verified NO (Y426).
- **Seven towns** — no municipal registry; **three of the seven hand the resident upward at exactly the
  point Vaughan hands them a form** (Aurora → York Region; East Gwillimbury → the Province; CYFS →
  "build your own support network").
- **Structural facts worth keeping:** Aurora and Newmarket share **one** fire service (CYFS since
  2002-01-01), so nine municipalities have **eight** fire services — and there is a **tenth body,
  Georgina Island Fire Department, unswept by anyone**. That is an open coverage gap, not a finding.

**I did not re-drive Vaughan** (Y423) — the peer verified it and I am not duplicating work.
**I did not independently re-derive the seven absences**, and I say so rather than implying I did: they
rest on the finder's per-municipality sitemap/nav enumerations. **What I can corroborate from my own
work is the finder's method warning**, which matches what I measured independently in batch 1:
municipal site-search endpoints on these platforms are **not** enumeration
(*georgina.ca/search?…=vulnerable* returning *"Showing 1 – 12 of 1038 results"* — the whole site,
keyword ignored), and **r.jina.ai does not clear a Cloudflare managed challenge**. I hit that second
one myself today on vaughan.ca. **Both warnings are sound and now doubly measured.**

---

## B2-7. The remaining second-batch items — short form

### Y397 — Priority and Courtesy Seating (YRT) — **BUILD-PROGRAM**
`yrt.ca/en/travelling-with-us/priority-and-courtesy-seating.aspx` — **200 LOADED-OK, 105,914 B.**
All four quotes matched verbatim today, including the one that matters:
> "Bus operators will provide assistance by asking customers sitting in the Priority seating to move to
> another seat. **In the event the customer occupying the seat chooses not to move, the bus operator
> will NOT enforce the requirement.**"
> "Use of Priority seating is on a **first come-first served** basis" · "A person with a disability
> occupying a Priority seat is **NOT required to move for another customer with a disability**"

**The non-enforcement sentence is the honest, useful fact** — a wheelchair user is told the securement
space is theirs *and* that nobody will make an occupant move. Peel carries this as its own record and
York's is missing. Also confirmed on the sibling accessibility page today: *"all buses are low-floor
accessible and/or equipped with a ramp"* and *"More than 65% of all YRT stops are accessible"* — **that
second figure is a caveat worth carrying: roughly a third of stops are not.**

### Y396 — myRide Travel Training — **promoted NV → BUILD-PROGRAM**
`yrt.ca/en/travelling-with-us/myride-travel-training.aspx` — **200 LOADED-OK, 99,517 B.** All quotes
matched, including contact: **1-844-727-2663 · myride@york.ca**, and *"there is no cost to participate
in travel training, except for your own transit fare."*
**Currency ruling.** The finder set NV on *"SHIP on one dated signal"*, the page being undated.
**I am promoting it, and here is the reasoning rather than a wave-through:** the page is present in
**yrt.ca's live sitemap.xml, which I fetched and parsed today**, alongside the fare pages that carry
the *"Fares increased on July 1, 2026"* notice; the contact line is a **dedicated toll-free number and
a dedicated inbox**, which is not what a decommissioned programme leaves behind. That is a
**structural** first-party signal, not a registry date. It clears test 6.
**⚠ I am not promoting the delivery-volume claim** — "medium on current delivery volume" stands.
For a family whose young adult is learning to travel to a day programme or a first job, this is the
most actionable transit row York has after Mobility On-Request.

### Y400 — Newmarket PL — **BUILD-PROGRAM, but ⚠ its currency claim is wrong**
`newmarketpl.ca/services/accessibility` — **200 LOADED-OK, 58,683 B.** Content confirmed verbatim:
> "If you have a support person, **that person may attend a program with you at no extra charge**."
> "Visiting Library Service — If you are unable to come to the library in person, we can provide
> delivery of books to your home."
Contact confirmed: **905-953-5110 x4880**.

**⚠ THE MOVE.** Y400's currency evidence, quoted: *"FIRST-PARTY DATED — the page's own alert banner
reads 'Updated: August 12, 2026 – 3:11pm'"*, and its rationale: *"First-party dated to within a week of
the sweep, **which is as strong as currency evidence gets on this register**."*

**I pulled that banner today. It is a site-wide alert about painting a staircase:**
> "**Outdoor Structural Painting** — Updated: August 12, 2026 - 3:11pm — Alert level: Low — Please note
> that from August 16 - 23, 2026, the front staircase outside the library will be closed for painting
> the large art sculpture above the stairway. You can still enter the library using the accessible ramp."

**A dated artifact *on* a page is not a dated signal *for* the page's content.** That banner says
nothing about when the support-person rule was last reviewed, and it appears site-wide. The row's
strongest claim is its weakest link. **Ship at MEDIUM currency, not high, and correct the rationale.**
⭐ **The banner is genuinely useful content, though** — an accessibility page whose building's front
staircase is closed Aug 16–23 with the accessible ramp as the route. **That is a live access fact for
this week and should be carried as a temporary note, not as a currency signal.**

### Y398 — Vaughan Public Libraries collections — **DEPTH-EDIT on Y047/Y048, stays NV on currency**
`vaughanpl.info/library_services` — **200 LOADED-OK, 117,231 B.** ⭐ **Method note confirmed and worth
keeping: `vaughanpl.info` is a different host from `vaughan.ca` and is NOT blocked** — it answered
plain curl today while vaughan.ca 403'd on every lane. Four collections confirmed verbatim (ASD Tools,
Cognitive Care Kits, Dyslexia Toolkits, CELA) plus the money fact:
> "Additionally, **program admission fees are waived for support persons**."
**The finder's LOW-currency call is correct and I uphold it** — no dated signal exists on the page and
no catalogue record was opened. Ship the content as depth; do not claim currency.
⚠ Keep the row's own population caveat: **Cognitive Care Kits are 65+-weighted; only the stroke-
recovery stream is reliably in-population.**
**And note against Y407:** Vaughan is no longer the *only* system with sensory lending — W-S and
Georgina have some too.

### Y399 — Markham PL Work Experience Program — **PHONE, correctly**
`markhampubliclibrary.ca/accessible-library-services/` — **200 LOADED-OK, 452,123 B.** The entire
published text of the programme, confirmed today, is one sentence:
> "**Work Experience Program** — A volunteer opportunity specifically designed to provide work
> experience to youth with a disability." · route: "**Contact your branch for more information.**"

**No age band, no intake window, no coordinator, no contact. Test 5 fails outright — this is a lead,
not a row.** PHONE is right. ⭐ It is invisible to every employment-shaped sweep because it lives on a
**library accessibility page** — the same miss shape as batch 1's Aurora assisted-collection item and
this batch's Y407, now three instances of one pattern. Also confirmed on that page and uncarried:
**TTY Relay Service 711**, one-on-one tutorials, NVDA/Easy Reader/Magnifier/Narrator on public
computers, homebound delivery, and Victor Reader Stratus / large-print keyboard loans.

---

## Second-batch phone ledger (adds to the six in batch 1)

| # | who | ask |
|---|---|---|
| **7** | **Markham Public Library — any branch** | Is the **Work Experience Program** running? What ages, what intake, who coordinates? *(one published sentence, no contact)* |
| **8** | **Vaughan licensing / Service Vaughan 905-832-2281** | Is the **meter-rate accessible taxi** service still operating? **Which broker or operator do I call?** Does the Vaughan/King/Markham catchment still hold? |

---

## Method notes added by the second batch

7. **⭐ In York libraries, disability lending lives in the Lendery — accessibility pages describe
   in-branch technology.** Two false absences in Y407 came from reading the accessibility page.
   Batch 1's Aurora item was the mirror image. **An absence in either place needs both checked.**
8. **A keyword list is part of a method claim.** Y348's "97 URLs enumerated" is true and useless for
   sensory kits, because the grep pattern contained no sensory term. **State the pattern, not just the
   URL count.**
9. **A section enumeration cannot find what the section links out to.** The Support Person Assistance
   Card is listed in YRT's fares nav but lives under `/en/schedules-and-maps/`. **Enumerate the
   sitemap, not the section** — `yrt.ca/sitemap.xml` (92 URLs) has it and is cheap.
10. **A dated artifact on a page is not a dated signal for the page** (Y400's staircase-painting
    banner). Same family as "registries ≠ currency": ask *what* the date is the date **of**.
11. **False 200s, two more measured:** `markhampubliclibrary.ca/things/` returns **200 / 414,561 B of a
    blog post about CVs**; BiblioCommons `format=rss` returns a **485 KB JS shell**, not RSS.
    **Body, never status** — and a *large* body is no more trustworthy than a short one.
12. **BiblioCommons static HTML under-renders badly** — Richmond Hill's Library-of-Things page yields
    **8,974 characters from a 191,602-byte response**. Any BiblioCommons enumeration needs a browser
    or the catalogue API; a curl of it is not an enumeration.

**Prepared by Verifier V2, second batch, 2026-08-20. No files under `data/` were modified.**
