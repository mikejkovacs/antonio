# Waterloo Region property-tax deferral — the seven front doors (03_cmsm sub-agent A, Opus)

STATUS: IN PROGRESS — re-saved as work proceeds (write-early rule).

Phase A established, and this pass CONFIRMS all of it from the primary policy document:
Region of Waterloo By-law 98-048, DEFERRAL only, Municipal Act s.373, ODSP receipt = the
disability test with no age floor, reassessment increases above 3% and over $50, interest-free,
repayable on sale/ceasing eligibility, November 1 deadline, annual reapplication, renters
excluded. ONE regional programme, SEVEN lower-tier front doors.

## HEADLINE RESULTS
1. **CAMBRIDGE IS CLOSED.** Phase A could not confirm it. Found: the content is NOT on
   `/taxes/property-tax-account-billing/` — it is in a collapsed accordion **"Tax Adjustments,
   Rebates, and Deferrals"** on the PARENT page `https://www.cambridge.ca/resident-services/taxes/`.
   (The accordion hazard fired exactly as briefed.)
2. **THE PRIMARY POLICY DOCUMENT AND THE LIVE APPLICATION FORM WERE RECOVERED** — both hosted
   on kitchener.ca, both linked from the live Kitchener page. They settle the threshold question.
3. **The 1998/2001 thresholds ARE still administered as written.** See §3.

## 1. Front-door table
(filling in — see §2 detail blocks, which are ahead of this table)

## 2. Per-municipality detail

### CAMBRIDGE (City) — CLOSED, was Phase A's open one
- Page: `https://www.cambridge.ca/resident-services/taxes/` — **LOADED-OK** (200, 114,002 bytes,
  raw-HTML grep; content sits in a collapsed accordion, invisible to rendered-text extraction).
- `https://www.cambridge.ca/resident-services/taxes/property-tax-account-billing/` — **LOADED-OK**
  (200, 81,508 bytes) but confirms Phase A: **carries NO relief content.** Phase A was looking at
  the wrong page, not at a town that lacks the programme.
- Verbatim eligibility prose:
  > "Tax deferral for seniors and disabled persons
  > Seniors who receive the Old Age Security benefit and supplement, and disabled persons who
  > receive Ontario disability support payments can also apply for a tax deferral.
  > Annual tax increases determine the amount of the deferral. You must pay a portion of the tax
  > increase, with a minimum deferral of $50.
  > Seniors and disabled persons must apply annually for this tax deferral. We only accept
  > applications once the City issues the final tax bills.
  > Pick up an application from the Tax Office located at:
  > 50 Dickson Street
  > Cambridge, ON N1R 5W8"
- Framing header, verbatim: "Some property owners may be eligible for one of the tax rebate
  programs **the City of Cambridge offers**." → **presents it as its OWN, does NOT name the Region.**
- **Deadline: Cambridge states NO November 1 date.** It says only "once the City issues the final
  tax bills" (final billing "occurs in late May", per the same page). This is a real divergence in
  what a Cambridge family is told — the binding regional deadline is Nov 1 and Cambridge's page
  never says so.
- **No online/PDF form.** In-person pickup at the Tax Office only. (`forms.cambridge.ca` probe: §4)
- Contact from the same page: **(519) 623-1340** ("For questions call (519) 623-1340"),
  **servicecambridge@cambridge.ca**, **50 Dickson Street, Cambridge, ON N1R 5W8**.
- Anything extra of its own: **charitable organization tax rebate** (organisations, not families —
  out of scope as a family row); s.357 adjustments; nothing disability-specific beyond the deferral.

### KITCHENER (City) — the richest front door; carries the primary documents
- Page: `https://www.kitchener.ca/taxes-utilities-and-finance/property-taxes/tax-adjustments-rebates-and-deferrals/`
  — **LOADED-OK** (200, 15,570 bytes).
- Verbatim eligibility prose:
  > "Seniors and disability tax deferrals
  > If you receive either the Guaranteed Income Supplement for seniors or if you have a disability,
  > and you receive support through the Ontario Disability Support Program, you can apply for a
  > property tax deferral. Read about the requirements and full program details in the Region of
  > Waterloo policy.
  > To apply for tax deferral, please complete our tax deferral application.
  > Completed applications can be mailed to:
  > Financial Services - Revenue Division / City of Kitchener / PO Box 1113 / Kitchener, ON / N2G 4R6
  > You can also drop off your completed application in our payment boxes on the first floor of City Hall.
  > Submit your application by **November 1** of the tax year for which the application applies.
  > Applications must be submitted annually."
- **Says REGIONAL: yes**, explicitly links "the Region of Waterloo policy".
- **Deadline stated: November 1.** ✓ matches the by-law.
- **FORMS (both LOADED-OK, real PDFs, extracted with pypdf):**
  - Application: `https://www.kitchener.ca/media/nd4l52nn/fin_rev_tax_deferral_application.pdf`
    (200, 37,702 bytes, application/pdf) — **this is the only application form found anywhere in
    the region as a direct PDF.**
  - Region policy: `https://www.kitchener.ca/media/1dxbqfqq/fin_rev_tax_deferral_policy.pdf`
    (200, 24,038 bytes) — **the primary source, reproduced in §3.**
- Contact: **(519) 741-2450** (revenue/tax line, stated three times on the page); general
  519-741-2345, info@kitchener.ca; **200 King Street West, Kitchener, ON N2G 4G7**; mailing address
  for the application is **PO Box 1113, Kitchener, ON N2G 4R6**.
- Anything extra of its own: s.357 cancel/reduce (online form, Feb 28 deadline); charitable rebate
  (organisations); it also ROUTES to the provincial **Ontario Senior Homeowners' Property Tax Grant**
  — seniors-only, out of scope for us (age >65).

## 3. THE THRESHOLD QUESTION — VERDICT: **STILL ADMINISTERED AS WRITTEN. NO DRIFT.**

Evidence is first-party and current: the **live application form linked from Kitchener's current
tax page** still computes the deferral with the 1998/2001 numbers. That is the strongest available
evidence class (the brief's "the numbers on the live form").

**Both sides, as required:**
- The value carried into this task: "only reassessment increases **above 3% and over $50** are
  deferrable"; "ODSP receipt is the disability test with **NO age floor**"; "**November 1**
  deadline"; "**annual** reapplication"; "interest-free but repayable on sale or on ceasing
  eligibility".
- The source (Region policy PDF, §4 "Amount of Tax Relief (Deferral)"), verbatim:
  > "b) the first 3.0% of tax increases are the responsibility of the property owner;
  >  c) for tax increases greater than 3.0%, applications will be accepted for deferrals where the
  >     impact exceeds $50.00;
  >  d) tax increases are the difference between the total taxes levied on the property in the year
  >     preceding reassessment and the total taxes levied in the year of a reassessment."
- The source (live application form, staff calculation block), verbatim:
  > "(d) Owners cost 0.00 (**First 3% = 3% of previous year tax**)
  >  (e) Amount to be deferred* 0.00 [Tax increase (c) - Owner's cost (d)]   *****must exceed $50.00**"
- **→ The two sides AGREE. No correction to make. Phase A's OPEN flag resolves to CONFIRMED.**

Also confirmed verbatim from the policy PDF:
- Approval/amendment history: "approved by Regional Council on April 29, 1998 and this policy was
  subsequently approved by Regional Council on June 24, 1998 and **amended June 27, 2001**."
  (i.e. the 2001 amendment is the LAST one reflected in the operative document.)
- Disability test, **no age condition**: "a low-income disabled person is a person in receipt of an
  increment paid under the Ontario Disability Support Program Act (ODSP) [formerly known the Family
  Benefits Act (Ontario)]". The 65-year floor appears ONLY in the senior limb: "a low-income senior
  is a person who is 65 years of age or older and in receipt of an increment paid under the
  Guaranteed Income Supplement Program (GIS)". **This is the single most valuable fact for us —
  it is the ODSP limb that serves our 0–65 population, and it is age-blind.**
- Deadline: "applications must be submitted **on or before November 1st** in the year for which the
  application applies"; "applications must be made **annually**".
- Deferral not rebate + repayment: "Tax relief shall be in the form of a **deferral**"; "deferred
  until the property is **sold or transferred**, at which time the total amount deferred... becomes
  a debt payable to the applicable Area Municipality"; "If at any time [the person] **ceases to be
  an eligible person**, all tax relief ceases and all amounts previously deferred... become a debt".
- Interest: "Tax relief granted in this policy **will not be subject to interest charges**."
- Who administers: "The administration of this policy is the responsibility of the **Treasurers of
  the Area Municipalities**"; "applications for tax relief will be accepted and processed by the
  **Area Municipality in which the individual resides**"; "applications will be **addressed to the
  Treasurer** of the Area Municipality". This is the by-law's own statement of the seven-front-door
  structure.

### NEW CONDITIONS PHASE A DID NOT CARRY (all verbatim from the policy PDF)
These materially change who actually qualifies and should reach a row:
- **One-year ownership requirement:** "such eligible owner or the spouse of such owner or both has
  or have been assessed as the owner of the property for which the relief is requested for a period
  of **not less than one year immediately preceding the date of application** for relief".
- **Must be the principal residence:** "occupies or occupy the property for which the relief is
  requested as his, her or their **principal residence**".
- **Must be paid up — arrears block it:** "Tax relief applies to **current taxes only, not tax
  arrears**. Tax relief amounts **will not be deferred until payment is received in full** for any
  current or past years amounts payable."
- **One dwelling only:** "No tax relief shall be allowed to an eligible owner... for **more than one
  (1) single family dwelling unit** in a given year".
- **Multi-unit prorating:** "For residential properties of more than one unit and less than seven
  units, tax relief will be granted on a **prorated basis for the unit occupied by the eligible
  owner only**."
- **Spouse of an eligible person also qualifies:** "Persons eligible for tax relief are low-income
  seniors, low-income disabled persons **or the spouse of such eligible persons** owing and
  occupying property". The policy then defines "spouse" to include married, cohabiting ≥1 year,
  co-parents, or parties to a cohabitation agreement. **A caregiving spouse who owns the home can
  be the applicant** — a genuinely useful, non-obvious route.
- **Co-owners who are not spouses must EACH qualify:** "For properties which are jointly held or
  co-owned by persons other than spouse, the **co-owners must qualify** under applicable
  eligibility criteria in order to receive tax relief."
- **Property class limit:** residential/farm property class only.
- **Not transferable on death:** "Tax relief amounts are not transferable to deceased owners."
- ⚠ **REASSESSMENT-YEAR TRIGGER — a live practical caveat.** The policy says relief arises only on
  reassessment: "Tax relief is provided **upon each reassessment** after 1998"; "tax relief is
  provided in each year of **reassessment** following 1998"; and the increase is measured "between
  the total taxes levied... in the year preceding reassessment and the total taxes levied in the
  year of a reassessment." Ontario's assessment cycle has been postponed since 2016, so whether any
  deferrable amount actually arises in a given year is a question for the Area Municipality's
  treasurer. **NOT asserted as a finding — flagged as the one thing a family should ask on the
  phone.** (Not settled in this pass; see §4.)

## 4. Hunt record
(in progress — see final version)
