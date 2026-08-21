# Niagara — modality `03_cmsm` — findings
**Service System Manager's own site, walked silo by silo. Model: Opus.**
Written early per the finder brief; re-saved throughout. Everything below was read 2026-08-21.

## ⚠ Read this before using anything here
`niagararegion.ca` serves **HTTP 200 with a 404 body** for every wrong path. Detector used
throughout this pass, established empirically at the top of the run:

| path | code | bytes | md5 | `<title>` |
|---|---|---|---|---|
| `/zzzz-definitely-not-a-page.aspx` | 200 | 9,913 | `7003258b711c0a9350d5dc76062e88d7` | **Page not Found - 404 Error** |
| `/qqqq-also-not-here.aspx` | 200 | 9,913 | `7003258b711c0a9350d5dc76062e88d7` | **Page not Found - 404 Error** |

Two unrelated wrong paths → **byte-identical bodies**. Any 9,913-byte / that-md5 response in this
pass is a 404. Every URL recorded LOADED-OK below was checked against that signature AND had its
body read. (A second false-200 md5, `16ebe1e71df0621f168c1b3a25738671`, also 9,913 B, appears for
wrong paths under `/main/` — same length, different hash, same meaning.)

---

# SILO 1 — Ontario Works / social-services discretionary layer

Regional landing: `https://www.niagararegion.ca/social-services/discretionary-benefits/default.aspx`
— LOADED-OK (200, 13,192 B, title "Discretionary Health Benefits"). It fans out to **five** child
pages, all LOADED-OK, all read in full:
`dental-and-dentures.aspx` · `funeral-services.aspx` · `health.aspx` · `housing.aspx` · `utilities.aspx`

Shared intake for the whole silo (verbatim, repeated across the child pages):
- Online: **https://owbenefits.niagararegion.ca** — "the Discretionary Benefits Portal"
- Phone **905-641-9960 ext. 6072** (health / housing / utilities)
- Fax **905-984-8760**
- Mail: **Ontario Works Discretionary Benefit Team, 234 Bunting Rd., St. Catharines, L2R 6Z4**
- "If you're receiving Ontario Works benefits, contact your casemanager directly."

⚠ **Discrepancy to resolve before publishing:** the discretionary pages give the fax as
**905-984-8760**; the Niagara Transit Benefit Pass page (read in Phase A, same team, same address)
gives **905-984-6759**. Both are first-party Niagara Region pages. Publish the phone, flag the fax.

⚠ **234 Bunting Rd. is the St. Catharines Community Service Office** (Phase A's office table) and
**905-641-9960 is its number** — the entire regional discretionary-benefit intake runs out of one
of the five counters, at the St. Catharines end of the region. West-end residents (Grimsby /
Lincoln / West Lincoln) are phoning a long-distance-adjacent exchange with no counter of their own.

### Discretionary Health Benefits (Niagara Region) — HIGH
- **What it is:** a regional fund that pays for health and safety items and services that neither
  OHIP nor ODSP/OW mandatory benefits cover — the single highest-value row in this modality.
- **Who runs it:** Niagara Region, Social Assistance and Employment Opportunities (regional / CMSM).
- **Which municipalities:** all twelve. "Niagara residents."
- **Catchment (source's words):** "Niagara residents receiving Ontario Works or Ontario Disability
  Support Program benefits."
- **Disability hook (verbatim eligibility):** ODSP receipt is one of the two qualifying statuses,
  and the item list is overwhelmingly disability equipment. Quoted list, complete, verbatim:
  > "AeroChambers · Air conditioners for severe asthma, chronic obstructive pulmonary disease or
  > emphysema · Beds due to a move · Blood pressure monitors · Breast pumps · Cleaning costs to
  > prevent eviction due to hoarding · Contact lenses for adults · CPAP supplies · Cribs ·
  > **Electric hospital beds for persons confined to a bed to prevent bedsores** · Electrical
  > muscle stimulation devices · Fridges · Glasses for adults · **Hearing aids** · **Home safety
  > items, such as grab bars, bath transfer benches, toilet and shower commodes** · Medical
  > marijuana vaporizer · **Orthotics** · **Pressure relief mattresses for persons confined to bed
  > to prevent bedsores** · **Prosthetic appliances** · Replacement of household items and personal
  > effects in emergency situations due to fire or flood · Stoves · **TENS machine** · Utility
  > disconnections"
- **⚠ THE ADP-FIRST RULE, verbatim** — this is the rule Phase A flagged and it is on the page:
  > "**The Assistive Devices Program must be used first for all eligible items. If you're receiving
  > Ontario Works, you may qualify to receive the remaining balance.** For more information,
  > contact the Assistive Devices Program at 1-800-268-6021."
  **Read that second sentence carefully.** The eligibility box says OW *or* ODSP; the ADP top-up
  sentence says only "**If you're receiving Ontario Works**". Taken literally the page promises the
  ADP co-payment top-up to OW recipients and is silent about ODSP recipients — who are exactly the
  people most likely to be buying an ADP-funded device. **I could not settle from the website
  whether an ODSP recipient gets the ADP balance covered.** Do not write "Niagara covers the ADP
  co-payment for ODSP recipients" from this page. One phone call to 905-641-9960 ext. 6072 settles
  it, and it should be asked in exactly those words.
- **Ages:** not stated; adult-framed items ("Contact lenses for adults", "Glasses for adults") but
  the list also carries cribs and breast pumps, so it is not age-gated as such.
- **Cost / value:** no global cap published for the health list. Sub-caps are published separately
  (dental $400/yr; housing stability $900 / $1,600 per 24 months; energy $2,000 per utility per 24
  months). **The Region publishes fee schedules for dental and dentures but not for the health list.**
- **⚠ How to apply — the operational rule that will otherwise cost a family the money, verbatim:**
  > "**Applications for financial assistance must be approved by Niagara Region before purchasing
  > an item or service.**"
  Needed: "One estimate outlining the cost for each item or service requested" and "Medical
  verification (letter) to support requests for medical necessities."
- **URLs:** parent `/social-services/discretionary-benefits/default.aspx` LOADED-OK ·
  child `/social-services/discretionary-benefits/health.aspx` LOADED-OK (200, 14,221 B, real body) ·
  portal `https://owbenefits.niagararegion.ca` (see hunt record)
- **Contact:** 905-641-9960 ext. 6072 · fax 905-984-8760 · 234 Bunting Rd., St. Catharines L2R 6Z4
- **Currency evidence:** the page carries a live winter service-disruption banner and links the
  current Discretionary Benefits Portal; the sibling utilities page carries a dated programme
  wind-down notice (below), i.e. the section is actively maintained.
- **Confidence: HIGH** for existence, eligibility, item list, application rule and contact.
  **MEDIUM-LOW on the ODSP/ADP top-up question specifically** — flagged, not smoothed.
- **Modality + provenance:** regional site, discretionary-benefits silo, walked from
  `/social-services/default.aspx`.
- **Already carried?** `grep -i 'Discretionary Health Benefit' data/programs.csv
  data/local_resources.csv` → 1 hit in `local_resources.csv` only, and it is **not** a Niagara row
  (no `Niagara Renovates`, `Niagara Regional Housing` or `Niagara Kids Benefit` anywhere in either
  file; the 15 Niagara-token rows in `local_resources.csv` are the shared HNHB/DSO/Passport bodies
  Phase A already reconciled). **NEW for this area.**

### Emergency Dental and Dentures (Niagara Region) — HIGH, and it carries a measured label trap
- **What it is:** two separate benefits — emergency dental treatment, and dentures — for adults on
  social assistance, plus a routing to Healthy Smiles Ontario for children.
- **⚠ THE TRAP — the two halves have DIFFERENT eligibility, and the disability half is the narrower
  one.** Verbatim:
  > Emergency dental services for adults: "You may be eligible for emergency dental services if
  > you're a Niagara resident who is: **Receiving Ontario Works, or a dependent adult on the
  > Ontario Disability Support Program**"
  > Denture services for adults: "**Niagara residents receiving Ontario Works or Ontario Disability
  > Support Program** may be eligible for denture services."
  So a **person receiving ODSP in their own right appears NOT to be eligible for the $400 emergency
  dental benefit** — only a *dependent adult* in an ODSP household is — while the **same person IS
  eligible for dentures**. That is a real, published, easily-missed asymmetry, and reading the page
  title ("Emergency Assistance") or the section heading would give the opposite answer. It is the
  brief's "read eligibility, never the label" trap in its purest form. Flagged as a question for
  the verifier rather than asserted: the likely explanation is that ODSP recipients get dental
  through their own provincial ODSP dental benefit and the Region backfills only their dependants,
  but **the page does not say that** and I did not find a page that does.
- **Cost / value:** "a maximum of **$400** emergency dental services per year as outlined in the
  Niagara Region emergency adult dental fee schedule." Dentures: "as outlined in the Niagara Region
  adult denture fee schedule." (Neither fee schedule is linked from the page — see hunt record.)
- **How to apply:** "you must make an appointment with the dentist or denturist of your choice."
  Provider-side eligibility is checked through **Accerta's Eligibility Verification Portal**;
  "**All denture services must first have a pre-determination form submitted and approved by
  Accerta.**" So the *provider*, not the family, drives the paperwork — worth telling a caregiver.
- **Children:** "Children and youth age 17 and under are eligible for assistance with dental
  services through **Healthy Smiles Ontario**… automatically enrol children in receipt of Ontario
  Works, Ontario Disability Support Program funds or **Temporary Care**." Provincial programme,
  1-844-296-6306 — routing knowledge, not a new row.
- **Contact:** **905-641-9960 ext. 6056** (a DIFFERENT extension from the rest of the silo's 6072).
- **URLs:** `/social-services/discretionary-benefits/dental-and-dentures.aspx` LOADED-OK
  (200, 11,686 B; note the `<title>` is "Emergency Assistance" — the title does not match the page).
- **Confidence: HIGH** on the published text; the ODSP-recipient dental exclusion is quoted, not
  inferred, but its *meaning* should be confirmed by phone before we answer on it.
- **Already carried?** No.

### Subsidized Funeral and Burial Services (Niagara Region) — HIGH
- **What it is:** the Region pays for a direct-disposition funeral, cremation or burial, at no cost
  to the applicant, and recovers the cost from the estate afterwards.
- **Eligibility, verbatim:** "Niagara residents receiving Ontario Works or Ontario Disability
  Support Program benefits" · "**Low income residents of Niagara may also be eligible**" — i.e. it
  is not gated on social assistance. Dependent child up to 17 is assessed on the parent/guardian.
- **⚠ The two rules that most often lose a family the money, verbatim:**
  > "**Requests for assistance after any payments have been made towards the funeral costs will be
  > denied.**"
  > "Applications for financial assistance must be approved by Niagara Region **before funeral
  > arrangements are finalized**."
- **What is covered:** direct disposition (no ceremony); cremation **through Bayview Crematorium in
  Burlington**, including transport there and back; purchase of a single burial or cremation plot;
  opening and closing costs. "Burial services must take place **within 60 days** of the funeral
  approval. **Niches, mausoleums and tombstones are not eligible items.**" Visitation, urn, clergy,
  notices etc. are the family's own cost.
- **Recovery:** "Niagara Region will recover all costs paid from the estate of the deceased,
  including any income or assets eligible for recovery, such as cash in bank accounts and **CPP
  Death Benefit**." Proof-of-death certificates are "marked 'not for financial gain' until the full
  costs of the services are recovered."
- **Out-of-scope test:** offsets exist for military service, MVA, workplace death, on-reserve First
  Nations members and victims of crime — checked first.
- **How to apply:** portal, or **905-641-9960 ext. 6026**. "you will be contacted **within one
  business day**." Weekend/holiday/religious-timing deaths: apply online or leave a message to be
  prioritised.
- **URL:** `/social-services/discretionary-benefits/funeral-services.aspx` LOADED-OK (200, 17,212 B).
- **Disability relevance:** ODSP-recipient eligibility is explicit; in scope on the
  income-with-a-disability-hook rule. A caregiver of a care receiver who dies is exactly the person
  who needs this and will not find it under a disability heading.
- **Confidence: HIGH.** **Already carried?** No.

### Discretionary Housing Stability Benefits (Niagara Region) — HIGH
- **What it is:** cash for rent arrears or last month's rent, to keep or secure housing.
- **Eligibility, verbatim:** "Niagara residents receiving Ontario Works or Ontario Disability
  Support Program benefits." Triggers listed include, verbatim: "Family violence · **Incapacity or
  death of a supporting caregiver or family member** · Overcrowding · Employment or training
  opportunities · A move to more affordable accommodations · Eviction · Uninhabitable premises where
  there is risk to health and safety · **Significant personal health issues** · **Discharge from
  institutions, such as correctional facilities, hospitals, long-term care homes, interval and
  transition homes**"
  Three of those triggers are disability/caregiving events in plain words — this is a caregiver-
  collapse and hospital-discharge benefit as much as a housing one.
- **Cost / value, verbatim:** "Individuals or couples are eligible for a maximum of **$900 once
  every 24 months**. Families with children are eligible for a maximum of **$1600 once every 24
  months**."
- **⚠ Deadlines, verbatim:** "**Approved before you pay** to secure or maintain housing" and
  "**Received no later than 30 days after your moving date.**"
- **URL:** `/social-services/discretionary-benefits/housing.aspx` LOADED-OK (200, 13,711 B).
- **Contact:** 905-641-9960 ext. 6072 · fax 905-984-8760 · 234 Bunting Rd., St. Catharines L2R 6Z4.
- **Confidence: HIGH. Already carried?** No.

### Utility Benefits — the assessed-for-everything bundle (Niagara Region) — HIGH
- **What it is:** a single assessment against four different utility-relief instruments. Verbatim:
  > "As part of the overall Utility Benefit program provided by Social Assistance and Employment
  > Opportunities, **individuals will be assessed for all utility relief benefits that they may
  > qualify for.**"
  That single sentence is the value of the row: a family applies once and is tested against LEAP,
  the Niagara Emergency Energy Fund, OW/ODSP Discretionary Benefits and OESP together.
- **The four instruments, as the Region states them:**
  1. **Low-Income Energy Assistance Program (LEAP)** — provincial. "up to **$650** in emergency
     assistance for electricity bills (**$780** if your home is heated electrically)" and "**$500**
     for natural gas bills."
  2. **⭐ Niagara Emergency Energy Fund** — **local and the one we do not carry as a Niagara row.**
     Verbatim: "helps with energy related emergencies… assistance with payment of utility arrears
     to prevent disconnection for electricity or natural gas **up to a maximum of $2000 per utility
     once every 24 months**."
  3. **OW/ODSP Discretionary Benefits** — "provided… in collaboration with the Niagara Emergency
     Energy Fund, Low-Income Energy Assistance Fund and the Ontario Electricity Support Program.
     **Discretionary Benefits may also help with water disconnection costs.**" (Water is outside
     LEAP entirely — a real gap this fills.)
  4. **Ontario Electricity Support Program (OESP)** — provincial monthly bill reduction.
- **Eligibility, verbatim:** "a Niagara resident who is receiving: Ontario Works · Ontario
  Disability Support Program benefits · **Low-income**" — the third bullet means the fund is not
  restricted to social assistance.
- **Documents:** "A current bill **and disconnection notice** in your name" + arrears confirmation;
  non-OW/ODSP applicants additionally need ID and income verification for every household member 18+.
- **URL:** `/social-services/discretionary-benefits/utilities.aspx` LOADED-OK (200, 16,680 B).
- **Contact:** portal, or **905-641-9960 ext. 6072**.
- **Confidence: HIGH. Already carried?** `grep -i 'Emergency Energy'` → 1 hit in `programs.csv`,
  which is the **provincial** LEAP-family row, not Niagara's own $2,000 fund. **NEW.**

### ⭐ SETTLES A PHASE-A OPEN QUESTION — the Niagara Kids Benefit end date
Phase A open item #6 was: *"The Niagara Kids Benefit (ex-ProKids) end date. The Region's page 404s;
no first-party dated wind-down notice. 'No regional recreation subsidy' is MEDIUM confidence."*

**Found it.** It is a banner on the **Utility Benefits** page — a page nobody would search for a
recreation subsidy on. Verbatim, first-party, on `niagararegion.ca`:
> "**The Niagara Kids Benefit ends Dec. 31, 2023.**"

That is the dated first-party artifact. **Niagara Region operates no region-wide recreation fee
subsidy; the Kids Benefit ended 2023-12-31.** Phase A's MEDIUM can be raised to HIGH. (It is also a
neat instance of the brief's "what good looks like": the fact was on the wrong page's banner.)

### ⭐ The OW health-benefit layer, including the FULL ADP top-up list — HIGH
`https://www.niagararegion.ca/social-services/ontario-works.aspx` — LOADED-OK (200, 24,129 B).
**All of the substance is inside JavaScript accordions** (`href="javascript:;"` toggles); it is in
the raw HTML and a text extraction recovers it, but a rendered-text reader that does not expand the
accordions sees almost nothing. This is the collapsed-accordion trap the brief names, on the
Region's single most important social-assistance page.

**The OW health benefits, verbatim from the "Health" accordion:**
- "Prescription drug coverage… To fill a prescription, take your current month's **drug card**"
- "**Dental coverage for adults** — Basic dental coverage **for relief of pain and suffering only**"
- "Dental coverage for children — 0-17… free dental care through the **Healthy Smiles Ontario**"
- "**Vision care** — Prescription eyeglasses and eyeglass repairs · Eye exams for participants not
  covered by the Ontario Health Insurance Program (**includes those between the ages of 20 and 64**)"
- "**Diabetic or surgical supplies and dressings** — Prescribed supplies that are not covered under
  other coverage"
- "**Medical travel** — To appointments including **medical, rehabilitation or counselling**"
- **"Assistive devices — The balance of the cost of the device not covered by the Assistive Devices
  Program of the Ministry of Health and Long-Term Care including: Mobility devices · Visual aids ·
  Hearing aids · Orthotics / prosthetics · Speech devices · Medical supplies · Respiratory devices ·
  The cost of an assessment for an assistive device"**

**⭐ That last bullet is the ADP co-payment top-up, in full, and it resolves the ADP-FIRST rule.**
Put the two pages side by side:
- the Discretionary Health Benefits page says "The Assistive Devices Program must be used first for
  all eligible items. **If you're receiving Ontario Works**, you may qualify to receive the
  remaining balance";
- the Ontario Works page lists the ADP balance — for seven device classes **plus the cost of the
  ADP assessment itself** — as a standing OW benefit.
Read together, **the ADP 25% co-payment top-up in Niagara is an ONTARIO WORKS benefit**, delivered
through the casemanager, not a discretionary application. The most likely reason ODSP is not named
is that ODSP recipients receive the equivalent through their own provincial ODSP benefits — but
**neither Niagara page says that**, and I did not find a Niagara page that does. **Still flagged**:
the question to ask 905-641-9960 ext. 6072 is "does an ODSP recipient get their ADP co-payment paid
by Niagara Region, or only by ODSP?" Do not answer it from these pages.

**⭐ Extended Health Benefits (EHB) — the benefit that survives leaving Ontario Works.** Verbatim:
> "If you have high health costs and no longer qualify for financial help from Ontario Works,
> Extended Health Benefits may be available to help to cover the cost of items such as:
> Prescription drugs · Dental care for dependent children · Vision care for dependent children ·
> **Hearing aids** · **Batteries and necessary repairs for mobility devices** · Diabetic supplies ·
> Surgical supplies and dressings · **Transportation for medical appointments should they cost
> exceed more than $15 per month**"
"Batteries and necessary repairs for mobility devices" and a **$15/month medical-transport
threshold** are exactly the operational facts a caregiver never gets from a landing page.
There is also an **Extended Employment Health Benefit** for someone who left OW *for a job* and
whose employer has no health plan.

**Currency:** the page carries a live "Learn how to receive payment during a Canada Post strike"
notice on its parent and the current Healthy Smiles routing.
**Confidence: HIGH** on the published lists; **MEDIUM** on amounts (no dollar figures published for
medical travel or the ADP balance). **Already carried?** No Niagara row.

### ⚠ A DEAD LINK ON THE REGION'S OWN SOCIAL-ASSISTANCE FRONT PAGE
`/social-services/default.aspx` presents a top task, verbatim: *"**Emergency Assistance** —
Financial help in a crisis or emergency for those not receiving social assistance"*, linking
`/social-services/emergency-assistance.aspx`.
**That URL returns the 404 body** (200 status, 9,913 B, `<title>Page not Found - 404 Error</title>`).
So the Region advertises Emergency Assistance — the provincial benefit for someone in crisis who is
NOT on OW/ODSP, which is precisely a family whose caregiver has just collapsed — and its own link
is broken. **A family cannot reach it from the Region's site.** The working route is the provincial
one (`ontario.ca/page/social-assistance`, also linked from that page) or 905-984-6900.
Recorded as a defect for the verifier, not as an absence: Emergency Assistance exists provincially
and Niagara Region is its delivery agent.

---

# SILO 2 — Housing

Section root `https://www.niagararegion.ca/housing-homelessness/default.aspx` — LOADED-OK
(200, 15,895 B). Six children, all LOADED-OK and read:
`affordable-housing/default.aspx` (Community Housing) · `housing-programs/default.aspx` (Shelters,
Outreach) · `housing/providers/default.aspx` · `housing/tenants/default.aspx` (Niagara Regional
Housing) · `housing/homeowners/default.aspx` · `planning-research/default.aspx`.

**Housing Services' own contact block, taken from the APPLICATION FORM PDFs, not the web pages:**
> "Niagara Region Housing Services, **1815 Sir Isaac Brock Way P.O. Box 344, Thorold, ON L2V 4T7** ·
> 905-980-6000 · **Toll free: 1-877-263-7215** · Fax: **905-935-0476** · Email:
> **housing@niagararegion.ca**"
⚠ **Note the toll-free: Housing Services publishes 1-877-263-7215, while the Region's site footer
publishes 1-800-263-7215 region-wide.** Both are first-party. Two different toll-free numbers, one
digit-group apart, is exactly the kind of thing that gets transcribed wrong; carry both, labelled.

### ⭐ Niagara Renovates Program for MULTI-UNIT LANDLORDS — HIGH, and the unusual shape
- **What it is:** a forgivable loan to the **owner of a rental building** to make **accessibility
  modifications for the disabled TENANT living in it**, plus major repairs.
- **Who runs it:** Niagara Region Housing Services (regional / CMSM). Rental properties in Niagara.
- **Which municipalities:** all twelve ("rental properties in Niagara").
- **⭐ The disability hook, verbatim — and read whose disability it is:**
  > "To be eligible, buildings must: Contain two or more self-contained residential units · Need
  > repairs to bring them up to a minimum level of health and safety · **Need permanent
  > modifications to increase accessibility for the occupant's disability** · Have rents at or below
  > the approved average market rents for the full 15 year forgivable period…"
  **"the occupant's disability"** — the occupant is the TENANT. The money follows the tenant's
  disability but is paid to, and applied for by, the landlord.
- **What the accessibility money buys, verbatim:** "Eligible housing modifications for persons with
  disabilities: **Ramps · Handrails and chair / bath lifts · Height adjustment to counter tops ·
  Cues for doorbells / fire alarms**"
- **Cost / value:** forgivable loan written off over **15 years**. Per-unit max **$10,000**;
  per-building max **$25,000** (2–6 units) / **$40,000** (7–15) / **$55,000** (16–25) / **$70,000**
  (26–35) / **$90,000** (36+). "The maximum loan amount includes a **grant portion for accessibility
  repairs up to $5,000 per application**, if needed. **This does not need to be repaid.**"
- **⭐ WHY THIS MATTERS AND WHY IT IS EASY TO GET WRONG:** a disabled tenant cannot apply to the
  homeowner programme — they do not own the home. Antonio's honest answer to "I rent and I need a
  ramp / a bath lift / a doorbell light" in Niagara is **"you cannot apply, but your landlord can,
  and up to $5,000 of it is a grant he never repays"**. That is a completely different, and
  actionable, answer from "there is nothing for renters." **One application per landlord per
  building, ever** — so the ask has to be made once and made right.
- **⚠⚠ CURRENCY — THE MOST IMPORTANT LINE ON THE PAGE, verbatim:**
  > "**This program is closed for 2026. Applications will reopen in 2027.**"
  Both streams carry it. **Nothing we publish may tell a Niagara family to apply now.** The correct
  answer today is "it exists, it is closed for 2026, it reopens in 2027, here is who to ask."
- **How to apply (landlord):** three steps — application + documents (incl. "**Confirmation that the
  building is more than five years old**", two years of building financial statements, current-rent
  confirmation); conditional approval requires "**a minimum of three quotes** from qualified
  contractors" with WSIB and insurance; final approval registers a second mortgage on title; work
  must start **within 45 days**; "**Work that started before written approval by Housing Services is
  not eligible.**"
- **URLs:** parent `/housing-homelessness/housing/homeowners/default.aspx` LOADED-OK · child
  `/government/incentive-programs/affordable-housing/multi-unit-landlord-renovations.aspx`
  LOADED-OK (200, 19,623 B). ⚠ Note the child sits under `/government/incentive-programs/`, not
  under `/housing-homelessness/` — a housing benefit filed under economic-development incentives.
  A sweep that walked only the housing tree would miss both Renovates streams.
- **Contact:** **905-980-6000 ext. 3954**, and the site's mail form
  (`/mailto.aspx?email=homeowners&…`), i.e. the published mailbox is **homeowners@niagararegion.ca**
  for BOTH the homeowner and the landlord stream — same address, same extension.
- **Confidence: HIGH.** **Already carried?** `grep -i 'Niagara Renovates' data/*.csv` → **0 hits.**

### Niagara Renovates Program for Homeowners (repairs and accessibility) — HIGH
- **What it is:** the owner-occupier stream — a forgivable loan for health-and-safety repairs and
  "**Permanent modifications to increase accessibility for the occupant**".
- **Eligibility, verbatim:** household income at or below **$56,000** (1 bedroom) / **$65,500** (2) /
  **$71,000** (3) / **$83,500** (4+); "**Not have assets over $40,000**"; no liens or charges except
  a first mortgage; and a home valued **below the average MLS resale price** — and the Region
  publishes that threshold **per municipality**, which is the only per-municipality number I found
  anywhere in the CMSM silos:
  | municipality | MLS threshold | | municipality | MLS threshold |
  |---|---|---|---|---|
  | Fort Erie | $569,358 | | Port Colborne | $597,898 |
  | Grimsby | $856,692 | | St. Catharines | $639,258 |
  | Lincoln | $766,788 | | Thorold | $689,935 |
  | Niagara-on-the-Lake | $1,239,504 | | Wainfleet | $597,898 |
  | Niagara Falls | $679,086 | | Welland | $568,461 |
  | Pelham | $922,185 | | West Lincoln | $826,500 |
  **All twelve municipalities are named** — worth noting against the property-tax form, which names
  only eleven and drops Thorold. Thorold IS here, at $689,935.
- **Cost / value:** forgivable loan written off over **10 years**, registered on title in second
  position. "The maximum loan amount includes a portion for accessibility repairs, if required, of
  **up to $5,000 that does not need to be repaid**." ⚠ **The overall maximum loan amount is NOT
  published on the page** — only the $5,000 accessibility carve-out. Ask for it.
- **Exclusions, verbatim:** "Landscaping · Routine maintenance · Cosmetic renovations and repairs ·
  **Repairs on any detached dwellings**" — that last one reads oddly against a homeowner programme
  and should be checked before we answer on it; it may be a typo for *detached structures*
  (garages/sheds). **Flagged, not smoothed.** Also barred if previously funded by the Homeownership
  Program, CMHC (until the 10-year forgivable period ends), or Niagara Renovates itself.
- **Default:** repayable if the home is sold, the owner stops living there, funds are misused, or
  eligibility was misrepresented. Work must start **within 30 days** of final approval, and
  "**Work that started before written approval by Housing Services is not eligible.**"
- **⚠ CURRENCY:** "**This program is closed for 2026. Applications will reopen in 2027.**"
- **URL:** `/government/incentive-programs/affordable-housing/renovations.aspx` LOADED-OK (200,
  18,030 B). **Contact:** 905-980-6000 ext. 3954. **Confidence: HIGH. Already carried?** No.

### Community Housing (RGI) wait list + the two disability-specific request forms — HIGH
- **What it is:** the single access point for rent-geared-to-income, public, non-profit and
  co-operative housing across Niagara, run by **Niagara Region Housing Services**.
- **Apply:** the **Housing Services Applicant Portal**, `https://niagara.arcori-istcl.com/waitlist`
  — LOADED-OK (200, 13,769 B; note the Region links it through a `urldefense.com` wrapper, so the
  bare host above is the one to publish). "Reviews may take up to **eight weeks**." "**You cannot
  see your place on the wait list.**"
- **Eligibility, verbatim** — and note the third bullet, which is a disability gate in plain words:
  > "Declare all household income · Not owe rent or other fees to a former community housing
  > provider · **Be able to live independently, with or without support services** · Have one member
  > of the household that is **16 years of age or older**"
  "Be able to live independently, **with or without support services**" is permissive, not
  restrictive — support services do not disqualify. Worth quoting to a family who assumes otherwise.
- **⭐ The four request forms — two of them are disability instruments, and both are PDFs the web
  page only names.** All four LOADED-OK as real `application/pdf` (163–255 KB):
  - **Request for urgent status** (`pdf/urgent-status-form.pdf`, 163 KB, **dated "October 2023"** in
    the PDF header — currency evidence). Web page: *"For a person with physical limitations and
    significantly compromised health because they need to climb stairs in their current residence."*
    **The PDF says more than the page:** "If someone in the household has physical limitations and
    **their building doesn't have an elevator**, they may qualify for urgent status because climbing
    stairs significantly affects their health. To decide on the urgent status request, **a letter of
    support from a doctor, medical professional or support agency is required.** The letter must
    explain the applicant's circumstances." The no-elevator condition and the "**or support
    agency**" alternative to a doctor's letter are **only in the PDF**.
  - **Request for an accessible unit** (`pdf/accessible-unit-form.pdf`, 181 KB, **dated "July 2024"**).
    Again the PDF carries the substance, verbatim: "Several units have been modified with features
    for people with physical disabilities to use. Accessible units have varying degrees of
    modifications and vary by housing provider. Some may have **roll-in showers, lowered counters,
    roll-under sinks, lowered light switches, front stove controls, lowered cabinets, barrier-free
    bathroom**, etc." · **"The use of a scooter or walker does not necessarily qualify a person for
    an accessible unit."** · It is a **physician's form** ("Important Note To Physicians… Physician's
    signature… Physician stamp/label"), with tick-boxes for automatic door opener, barrier-free
    access, lowered counters, knee space under sinks, lowered light switches / raised outlets,
    barrier-free roll-in shower, lowered sink/counter.
    **The scooter/walker sentence appears nowhere on the website.** It is the single most likely
    cause of a wrong expectation, and it is on page 1 of a PDF — the exact pattern the task warned
    about.
  - Request for special priority status (abuse / human trafficking) and Request for an additional
    bedroom — both LOADED-OK; SPP is a province-wide RGI category, not Niagara-specific.
  - "If you need any of the following forms, **call 905-980-6000**."
- **Homeless status referral:** "ask for a homeless status referral from the organization you're
  working with", including Indigenous organizations.
- **URLs:** `/housing-homelessness/affordable-housing/default.aspx` LOADED-OK ·
  `/…/application.aspx` LOADED-OK (200, 22,476 B) · `/…/applicant-information.aspx` LOADED-OK ·
  `/housing-homelessness/nrh/find-a-unit/` (unit finder, per-building pages e.g.
  `…/unit.aspx?id=3505`).
- **Contact:** 905-980-6000 · 1-877-263-7215 (Housing Services) · housing@niagararegion.ca ·
  1815 Sir Isaac Brock Way, PO Box 344, Thorold L2V 4T7.
- **Confidence: HIGH. Already carried?** `grep -i 'Niagara Regional Housing'` → **0 hits.**

### Canada-Ontario Housing Benefit — LOCAL ADMINISTRATION, and the counter-intuitive rule — HIGH
- **⭐ The operational fact, verbatim:** "**There is no direct application process for the
  Canada-Ontario Housing Benefit in Niagara. Eligible households will be contacted by Niagara Region
  Housing Services or a partnering agency.**"
  So the route to COHB in Niagara is: **get on the RGI wait list first.** A family told to "apply for
  COHB" will find no application and conclude it does not exist.
- **⭐ The disability hook, verbatim** — the Region publishes its priority order:
  > "Priority is given to: Survivors of domestic violence or human trafficking · Homeless or at risk
  > of homelessness · Indigenous persons · Seniors · **People with disabilities** · Young adults"
- **Eligibility, verbatim:** "Be on or be eligible to be on the wait list for rent-geared-to-income
  housing managed by Niagara Region Housing Services" · not already receiving RGI or another housing
  benefit · "**Consent to be removed from the Niagara Region Housing Services wait list if approved**"
  — a real trade-off a caregiver must be told about before they accept.
- **Value:** "the difference between 30 per cent of a household's income and the average market rent
  in the area. **For those on social assistance, it helps cover the difference between the shelter
  allowance and the cost of rent and utilities, up to the average market rent.**" Portable anywhere
  in Ontario. Paid by the **Ministry of Finance** to the household or the landlord.
- **Renewal:** annual review; "**All household members over 17 must file a federal income tax return
  for the most recent year to remain eligible.**"
- **Contact:** information centre **1-888-544-5101** or **1-800-263-7776**; after approval,
  **ServiceOntario** is the ongoing contact.
- **URL:** `/housing-homelessness/affordable-housing/cohb.aspx` LOADED-OK (200, 12,124 B).
- **Already carried?** `grep -i 'Canada-Ontario Housing Benefit'` → 5 hits in `programs.csv`, 1 in
  `local_resources.csv` — the **provincial** programme is carried. **What is NEW is the Niagara
  local-administration rule and the Niagara priority list.** This is a *deepening* of a carried row,
  not a duplicate — flagged as such per the brief's de-duplication requirement.

### Housing Allowance Program (Niagara Region) — HIGH
- **What it is:** a monthly rent top-up paid **while you wait** for an RGI unit. Same
  no-direct-application rule as COHB: "Applicants cannot apply directly… Those on the wait list will
  be contacted by Housing Services."
- **Value, verbatim:** "**Families: Up to $350 per month** · **Adults without dependents: Up to $300
  per month**" and, honestly stated by the Region itself, "**The subsidy does not cover the full
  difference between 30 per cent of the tenant's income and the full market rent.**"
- **Two forms:** **In-Situ** (paid to the landlord, tied to the current unit) and **Portable** (paid
  to the tenant, moves with them — the tenant must notify Housing Services before moving). Portable
  recipients get a **T5007 Statement of Benefits** each year.
- **Unit rules, verbatim:** self-contained with sole-use kitchen and bathroom; not shared
  accommodation; "**Have no one living in the unit related to the owner / landlord**"; a lease
  compliant with the Residential Tenancies Act, 2006; "**Hotel / motel rooms may not be eligible**";
  located in Niagara. Units inside existing community housing providers may not be eligible —
  "call the **housing access unit coordinator at 905-980-6000 or 1-800-263-7215 ext. 3931**."
- **Ends when:** an RGI unit is offered, or the agreement expires; then market rent or notice.
- **No disability gate** — it is income-based with no exclusion of ODSP, so an ODSP recipient can
  use it. In scope on the brief's rule.
- **URL:** `/housing-homelessness/affordable-housing/housing-allowance-program.aspx` LOADED-OK
  (200, 18,739 B). **Confidence: HIGH. Already carried?** No.

### Supportive Housing Programs (Niagara Region) — HIGH, and one of them names disability outright
`/housing-homelessness/housing-programs/supportive-housing-programs.aspx` — LOADED-OK (200,
17,163 B). All five programmes are inside JS accordions; the text below is from the raw HTML.

- **Access rule, verbatim:** "Eligibility for all supportive housing programs is **drawn from a list
  of all individuals and families experiencing homelessness in Niagara** and is guided by a
  predetermined list of priorities" — i.e. **coordinated access**, not an application. A family
  cannot apply directly to any of these; they are referred from the by-name list.
  (`/housing-homelessness/planning-research/coordinated-access/default.aspx`)
- **⭐ Permanent supportive housing — the disability hook, verbatim:**
  > "Permanent supportive housing provides a safer, permanent housing option with individualized
  > supports for residents in a community building. The program features **direct case management
  > and onsite supports**, and is designed for individuals experiencing chronic homelessness with
  > complex needs related to: **Mental or physical health · Substance use · Developmental
  > disabilities**. The lead agency is **Good Shepherd**."
  **This is the closest thing Niagara publishes to a supervised-residential placement for a disabled
  adult, and "Developmental disabilities" is named in the source's own words.**
  ⚠ **De-duplication flag per the brief:** `grep -i 'Good Shepherd' data/` → **3 hits in
  `programs.csv`, all Hamilton** (`prog_sam_aphasia`, `prog_good_shepherd_nonprofit_homes`,
  `prog_barrett_centre_crisis`). Good Shepherd is a **carried body under a different area**. The
  Niagara permanent-supportive-housing lead-agency designation is a **catchment extension of a
  carried org, not a new org** — do not author a duplicate row.
- **Transitional housing** (3–18 month stays). Niagara Region names its four funded providers:
  **Bethlehem Housing and Support Services** (bethlehemhousing.ca) · **Canadian Mental Health
  Association – Niagara Branch** (niagara.cmha.ca) · **Matthew House** (matthewhouseforterie.ca,
  Fort Erie) · **YWCA Niagara Region** (ywcaniagararegion.ca).
  `grep` → Bethlehem 0 · Matthew House 0 · YWCA Niagara 0 · **CMHA carried only as Halton and
  Hamilton branches** (`loc_cmha_halton`, `loc_cmha_hamilton`, `loc_coast_halton`, `loc_intac_hamilton`)
  — **CMHA Niagara Branch is NOT carried and is a new local body.**
- **Housing First** and **Home for Good** — both funded through **Gateway Residential and Community
  Support Services** (gatewayofniagara.ca) and **Southridge Community Church** (St. Catharines).
  Home for Good is for "complex needs… **mental health and substance use**". `grep` → both **0 hits**.
- **Bridge Housing** — "**Wayne Campbell Bridge Housing, Niagara Falls**" and "**Bridge Housing,
  St. Catharines (opening in 2026 / 2027)**". The second is a dated forward-looking artifact and is
  itself currency evidence that this section is maintained.
- **Confidence: HIGH** for the programme structure and the named providers (first-party, on the
  funder's own page — and the brief notes the disability hook often exists **only in the funder's
  record**, which is exactly the case here for Good Shepherd's DD line). **MEDIUM** for each
  provider's own current operating detail, which I did not verify on the providers' own sites.

---

# SILO 7 — The CMSM's own counters (this is a benefit fact, and Niagara's is bad)

`https://www.niagararegion.ca/social-services/work-locations.aspx?q=Community+Service+Office`
— LOADED-OK (200, 13,908 B). **Phase A's five-offices/three-phones finding is CONFIRMED**, and I
then loaded each office's own detail page (`locations.aspx?q=<id>&n=<name>`, all LOADED-OK,
14,189–14,245 B), which carry **postal codes and per-office fax numbers the summary table does not**.

| office | address | postal | phone | fax | hours | detail page |
|---|---|---|---|---|---|---|
| **Administration** (not a walk-in counter) | 1815 Sir Isaac Brock Way, PO Box 344, Thorold | **L2V 3Z3** | 905-984-6900 | — | 8:30–4:30 Mon–Fri | `locations.aspx?q=131` |
| **Fort Erie** | 1264 Garrison Rd., Unit 12 | **L2A 1P1** | 905-354-3561 | 905-994-7262 | 8:30–4:30 Mon–Fri | `?q=135` |
| **Niagara Falls** | 5853 Peer St. | **L2G 1X4** | 905-354-3561 | 905-353-1613 | 8:30–4:30 Mon–Fri | `?q=134` |
| **Port Colborne** | 92 Charlotte St. | **L3K 3E1** | 905-734-7975 | 905-834-4445 | 8:30–4:30 Mon–Fri | `?q=137` |
| **St. Catharines** | 234 Bunting Rd., PO Box 850 | **L2R 6Z4** | 905-641-9960 | **905-984-8760** | 8:30–4:30 Mon–Fri | `?q=133` |
| **Welland** | 250 Thorold Rd. West | **L3C 3W2** | 905-734-7975 | 905-735-7307 | 8:30–4:30 Mon–Fri | `?q=136` |

All six pages state the purpose identically and minimally: "Information — **Social assistance and
employment opportunities**." Every one is closed Saturday, Sunday and holidays.

**Three findings that are worth more than the table:**

1. **⭐ The St. Catharines fax question is SETTLED, and it settles a Phase A discrepancy.** The
   St. Catharines Community Service Office's own fax is **905-984-8760** — the same number the
   discretionary-benefit pages give for the Discretionary Benefit Team, at the same address
   (234 Bunting Rd.). The **905-984-6759** on the transit Benefit Pass page is not the CSO fax.
   **Publish 905-984-8760.** (Both sides quoted, per the correction rule: the transit page's
   "fax 905-984-6759" vs the CSO page's "Fax: 905-984-8760".)

2. **⚠⚠ EVERY office detail page carries a STALE COVID CLOSURE NOTICE, in 2026.** Verbatim, on all
   six pages, read 2026-08-21:
   > "**Due to the COVID-19 pandemic, most Niagara Region facilities are closed to the public.**
   > Hours of operation are listed below for phone calls, before leaving, ensure this facility is
   > open to the public."
   This is a live-looking page telling a Niagara family in 2026 that the counter is shut. It is the
   brief's "a page that exists is not evidence a programme runs" in reverse — **a page that exists
   is not evidence a programme is CLOSED either.** Do not repeat this notice to a family; do not
   treat it as evidence the offices are closed. It needs a phone check before we publish hours.
   (The same template also carries an undated "**May 19**: Due to flooding, the Public Health office
   in Welland is closed until further notice" banner — **no year**, so its currency is unknowable
   from the page.)

3. **⚠ Two different postal codes for the SAME regional building, both first-party.** The office
   detail page gives *"1815 Sir Isaac Brock Way, PO Box 344, Thorold, Ontario **L2V 3Z3**"*; the
   Housing Services application-form PDFs give *"1815 Sir Isaac Brock Way P.O. Box 344, Thorold, ON
   **L2V 4T7**"*; and the site footer gives *"1815 Sir Isaac Brock Way, Thorold, ON, **L2V 4T7**"*.
   Both sides quoted. Most likely L2V 3Z3 is the PO-box code and L2V 4T7 the street code, but the
   Region prints PO Box 344 with *both*. Unresolved — flag, do not guess.

**Confirmed from Phase A and re-verified here:** the phones pair up — Fort Erie + Niagara Falls on
905-354-3561, Port Colborne + Welland on 905-734-7975, St. Catharines alone on 905-641-9960.
**Five counters, three phone lines, and seven of the twelve municipalities have no counter at all**
(Grimsby, Lincoln, West Lincoln, Wainfleet, Pelham, Niagara-on-the-Lake, Thorold — the Thorold
address is Administration, and its own page describes it as a Community Service Office in the
summary table while the detail page offers only a phone number). **The entire west end — Grimsby,
Lincoln, West Lincoln — has no counter**, and it is also in a different local calling area (Phase A).
And every regional discretionary benefit is intaked at 234 Bunting Rd., St. Catharines.

### Homelessness Prevention Programs — a per-municipality agency map, and a trusteeship — HIGH
`/housing-homelessness/housing-programs/prevention-programs.aspx` — LOADED-OK (200, 12,967 B).
- **What it is:** Region-funded eviction-prevention delivered by seven named agencies. Services,
  verbatim: "Landlord and tenant education supports · **Referral to community legal services when
  facing eviction** · Problem solving, mediation and conflict resolution · Energy and utility
  assistance · Coordination with financial and employment supports · **Support with money management
  (Targeted Voluntary Trusteeship)** · Help finding new housing options"
  **"Targeted Voluntary Trusteeship"** is the item worth carrying: a Region-funded money-management
  service is directly relevant to an adult with a cognitive or acquired-brain-injury disability
  whose caregiver is asking "who can help him manage the rent?"
- **The agency-by-municipality table, verbatim as published:**
  | city / town | agency |
  |---|---|
  | Fort Erie | Salvation Army – Fort Erie Community and Family Services |
  | Lincoln | **Community Care West Niagara** |
  | Niagara Falls | **Project SHARE** |
  | Port Colborne | **Port Cares** |
  | St. Catharines | **Community Care of St. Catharines and Thorold** |
  | St. Catharines | **The RAFT** |
  | Welland | **The Hope Centre** |
  ⚠ **Seven entries for twelve municipalities.** The table names *offices*, not catchments — two of
  the agency NAMES carry a wider catchment than their table row ("Community Care **West Niagara**",
  "Community Care of St. Catharines **and Thorold**"). **This is NOT evidence that Grimsby, West
  Lincoln, Niagara-on-the-Lake, Pelham, Thorold and Wainfleet have no prevention agency** — it is
  evidence the Region publishes offices by town. Each agency's own catchment must be read off its
  own site before any absence is asserted here. Recorded as an open question, not an absence.
- **`grep` results:** Project SHARE 0 · Port Cares 0 · The RAFT 0 · The Hope Centre 0 · Community
  Care West Niagara 0 · Community Care of St. Catharines and Thorold 0. **All new local bodies.**
- **Confidence: HIGH** for the Region's funding and the agency names (first-party funder page);
  **catchments unverified** (I did not sweep the agencies' own sites — out of this modality's scope
  and flagged for the provider-sweep modality).

### Housing-focused emergency shelters — the funded list — HIGH (context, mostly not new rows)
`/housing-homelessness/housing-programs/emergency-shelters.aspx` — LOADED-OK (200, 16,105 B).
Access is **"Call 211 to connect with a local shelter"**; there is no direct intake number for the
system. Published shelters: **Riordon Street Shelter** (29 Riordon St., St. Catharines,
289-673-5634 — a *temporary* shelter "while a permanent location is established") · Salvation Army
**Booth Centre** (184 Church St., St. Catharines, 905-684-7813, men) · **Southridge Shelter**
(201 Glenridge Ave., St. Catharines, 905-682-2477) · **Summer Street Shelter** (5925 Summer St.,
Niagara Falls, 289-673-5742) · **The Hope Centre** (Welland, 905-788-0744, "Men, women and
families", private bedrooms) · **The RAFT** (17 Centre St., St. Catharines, 905-984-4365 — youth).
No disability gate on any of them; carried here as routing context and because The Hope Centre and
The RAFT recur across other silos.

### Coordinated Access — the mechanism, and it names disability — HIGH (context)
`/housing-homelessness/planning-research/coordinated-access/default.aspx` — LOADED-OK (200,
22,293 B). Niagara runs a **By-Name List** under **Built for Zero Canada** (joined 2019), with a
"**no wrong door**" approach. The Housing and Homelessness Action Plan's own action list includes,
verbatim:
> "Increasing access to low-barrier housing and supports for those experiencing chronic
> homelessness, **especially for those experiencing developmental disability, mental health issues,
> and / or addictions.**"
Independent corroboration, from a planning document rather than a service page, that Niagara's
supportive-housing stack is explicitly aimed at developmental disability. Full guide PDF at
`/housing-homelessness/pdf/coordinated-access-guide.pdf`.

### Accessibility office of the CMSM — MEDIUM-HIGH (a contact, not a benefit)
`/living/accessibility/default.aspx` — LOADED-OK (200, 15,437 B).
- **2024–2029 Multi-Year Accessibility Plan** under AODA/IASR (`/living/accessibility/multi-year-accessibility-plan.aspx`).
- **Contact:** Accessibility Advisor, **905-980-6000 ext. 3252**, 1-800-263-7215,
  **Bell relay 1-800-855-0511**. (Named individual on the page; prefer the role + extension, which
  will outlive the name.)
- Niagara Region has **adopted the Town of Oakville's Universal Design Standards** for its facilities.
- **⚠ Live consultation, and a real service gap in it, verbatim:** "We want your input on the
  availability of **accessible private taxis** in Niagara… **Niagara Region does not offer or provide
  taxi services directly. We issue business licenses for taxis, including accessible taxis.**"
  So accessible *taxi* supply in Niagara is a licensing matter, not a service — and the Region is
  currently consulting because supply is in question. Survey at
  `surveys.niagararegion.ca/s3/Accessible-Taxi-Use-in-Niagara`, deadline "**Monday, March 16**"
  (**no year printed** — currency unknowable from the page).
- **⚠ A typo on the page that will misdirect a caller:** the survey paragraph says "call
  **905-988-6000** ext. 3252" while the contact block on the same page says "**905-980-6000** ext.
  3252". Both sides quoted. **905-980-6000 is the Region's published main number** (site footer);
  publish that one.

---

# ⭐ COORDINATOR-DIRECTED ADDITION — `dsontario.ca/funded-services`, Niagara county list

Pulled on the coordinator's instruction mid-run. `https://www.dsontario.ca/funded-services` —
LOADED-OK (200, **73,072 B**, `<title>Funded services | DSO</title>`; the bare host
`https://dsontario.ca/funded-services` returns the same 73,072 bytes with a different md5, i.e. a
per-request nonce, not a different page). **Verified by the presence of the content I came for** —
the per-county agency lists — not by status or byte count.

The register publishes MCCSS-funded developmental-services agencies **by county**, under each area
DSO. Under **DSO Hamilton-Niagara Region → `Niagara:`** it lists **TEN agencies**, verbatim:

| agency | URL as published | already carried? |
|---|---|---|
| **Bethesda** | bethesdaservices.com | ✅ `loc_bethesda` — carried (Phase A flagged it is a PRIMARY Niagara provider, not out-of-area) |
| **Community Living St. Catharines** | clstcatharines.ca | ❌ **0 hits — NEW** |
| **Community Living Grimsby, Lincoln, West Lincoln** | cl-grimsbylincoln.ca | ❌ **0 hits — NEW** |
| **Community Living Fort Erie** | clfe.ca | ❌ **0 hits — NEW** |
| **Community Living Port Colborne – Wainfleet** | portcolbornecommunityliving.com | ❌ **0 hits — NEW** |
| **Community Living Welland Pelham** | cl-wellandpelham.ca | ❌ **0 hits — NEW** |
| **Karis Disability Services** | karis.org | ✅ `loc_karis` — carried; Niagara is a catchment extension |
| **Family Counselling Centre Niagara: Adult Protective Services** | fccniagara.on.ca/adult-protective-service-worker-program/ | ❌ **0 hits — NEW, and see below** |
| **Mainstream** | mainstreamservices.com | ❌ **0 hits — NEW** (the 6 `grep` hits for "mainstream" are the ordinary English word inside other rows' prose, not this agency) |
| **Niagara Training and Employment Agency / Niagara Support Services** | ntec-nss.com | ❌ **0 hits — NEW** |

Plus, listed under **`Hamilton-Niagara Region:`** (i.e. serving BOTH counties): **Bethesda** and
**Willowbridge Community Services** (willowbridge.ca) — Willowbridge **0 hits, NEW**. Note the
register prints Bethesda's link there as `willowbridge.ca`, which is either a merge or a page
defect; **do not resolve that from this register alone.**

And under **`Children's Services:`** — "If you are looking for information or services for a
child/youth under the age of 18, please contact your local children's access centre" —
**Contact Niagara** (contactniagara.org). **0 hits — NEW, and it is the children's-services access
door for the whole region**, the structural counterpart to DSOHNR for adults.

**⭐ The single most valuable line in this register for us:** *Family Counselling Centre Niagara:
**Adult Protective Services***. We carry the Adult Protective Service Worker programme
(`prog_apsw`) and two local delivery agents elsewhere (`prog_catulpa_apsw` in Simcoe,
`loc_banyan` in Hamilton, `loc_family_services_peel` in Peel) — **but no Niagara APSW agency.**
This register names it. An APSW is the person a family with an adult with a developmental
disability living semi-independently actually needs, and it is invisible on the CMSM's own site.

**⚠ Two cautions on this register, per the brief's registry rule:** it is **STRONG for existence and
catchment, WEAK for currency** — it carries no dates. And the Ottawa measurement the coordinator
relayed (12 licensees holding a licence but no transfer-payment agreement) means **neither this
register nor a public-accounts extract enumerates the provider set on its own.** Treat this as ten
verified leads for the provider-sweep modality, not as a closed enumeration.

**Six of the twelve municipalities have their own named Community Living body** — St. Catharines;
Grimsby/Lincoln/West Lincoln (one agency for the three west-end towns that have no OW counter and
no in-town specialized transit); Fort Erie; Port Colborne–Wainfleet; Welland–Pelham. **Niagara
Falls, Niagara-on-the-Lake and Thorold have no separately-named Community Living agency in this
register** — an open question, not an absence, since the register lists agencies not catchments.

# ⭐⭐ COORDINATOR-DIRECTED ADDITION 2 — `public-accounts-detailed-schedule-of-payments`, FY2024-25

This is the highest-yield single artifact of my run, and it is **dated currency evidence for the
whole Niagara provider set at once** — the thing the brief says a registry cannot give you.

**Method (2 tool calls, 0 WebSearch):**
`curl` the CKAN metadata `https://data.ontario.ca/api/3/action/package_show?id=public-accounts-detailed-schedule-of-payments`
→ HTTP 200, 41,325 B, 23 resources, `metadata_modified 2025-11-14`. Latest resource is **"2024-2025"**
→ `…/resource/1677dc37-00e5-437a-bb39-c918b243f9a9/download/1677dc37-00e5-437a-bb39-c918b243f9a9.csv`
→ HTTP 200, **1,931,765 B, 15,571 rows**. Columns: `Amount $, Ministry, Category, Payment Detail,
Recipient, Statutory, Additional Detail`. **`Payment Detail` is the PROGRAMME NAME** — it is what
makes this a service register and not just an accounting file.

### ⭐ Niagara Region's OWN provincial funding lines — this is the CMSM's actual service portfolio
| amount (FY2024-25) | ministry | `Payment Detail` |
|---:|---|---|
| **$148,494,320** | Children, Community and Social Services | (no detail) — OW + children's + developmental |
| **$130,837,728** | Education | (no detail) — **child care / EarlyON** |
| **$102,772,232** | **Long-Term Care** | (no detail) — **confirms the Region operates LTC homes** |
| **$27,525,989** | Municipal Affairs and Housing | (no detail) — housing / homelessness |
| **$41,570,740** | Health | Municipal Ambulance Operations |
| **$28,368,557** | Health | Official Local Health Agencies (public health) |
| **$6,784,272** | Health | **Community Support Services** |
| **$6,623,637** | Health | **Community Mental Health** |
| **$980,991** | Health | **Assisted Living Services In Supportive Housing** |
| $200,000 | Health | Community Health Programs |

**Three of those lines directly answer silo 6 and were not visible from any Niagara Region web
page I read:** the Region is a funded provider of **Community Support Services**, **Community
Mental Health** and **Assisted Living Services in Supportive Housing**, and it takes **$102.8M from
the Ministry of Long-Term Care**. That is dated (FY2024-25), first-party, provincial confirmation
that Niagara Region runs municipal LTC homes and an assisted-living/community-support line — the
class of programme that is most often invisible on a municipal site.

### ⭐ Niagara bodies with FY2024-25 provincial money — dated proof of current operation
Each of these is a **new local body for this area** unless marked. Amounts are FY2024-25 totals for
the named line. `grep` against `data/programs.csv` + `data/local_resources.csv` in every case.

**Developmental services (MCCSS):**
- **Community Living Fort Erie — $24,735,894** · **Community Living Grimsby Lincoln & West Lincoln —
  $12,639,064** · **Community Living St Catharines — $14,331,386** · **Community Living Welland
  Pelham — $10,592,634** · **Community Living Port Colborne Wainfleet — $9,345,435** — all five
  **NEW**, all five with eight-figure or high-seven-figure current funding. These are the largest
  disability service organisations in the area and we carry none of them.
- **Bethesda Community Services Inc — $38,641,465** (carried as `loc_bethesda`; the amount is
  currency evidence and confirms Phase A's call that Bethesda is a PRIMARY Niagara provider).
- **Karis Disability Services — $188,233,672** (carried as `loc_karis`; province-wide figure).
- **Niagara Support Services — $14,329,945** and **Niagara Training & Employment Agency Inc —
  $1,211,907** — the two halves of the `ntec-nss.com` body in the DSO register. Both **NEW**.
- **Contact Niagara For Children's & Developmental Services — $798,136** — **NEW**; the children's
  access centre for the region.
- **Children's Aid Society Of The Niagara Region — $55,051,562** — **NEW** (context).
- **⚠ Willowbridge Community Services Inc is listed as "(O/A Family Counselling Centre Of BRANT)",
  $3,190,242.** That **resolves the oddity I flagged in the DSO register** (which prints Bethesda's
  link as `willowbridge.ca`): Willowbridge is the Brant-side Family Counselling Centre, and it is
  **NOT** the same body as *Family Counselling Centre Niagara*, which runs Niagara's Adult
  Protective Services. **Two similarly-named agencies in the same DSO area.** Do not merge them.
- **⚠ And the reverse warning the coordinator predicted:** **Family Counselling Centre Niagara has
  NO line in the FY2024-25 public accounts** despite being listed in the DSO funded-services
  register, while **Community Living St Catharines is in BOTH**. So neither register enumerates the
  set alone — exactly the Ottawa measurement, reproduced here in Niagara.

**Health-funded disability bodies (MoH) — several are major and none is carried:**
- **⭐ Brain Injury Community Re-Entry (Niagara) Inc — $7,276,394 under `Payment Detail: Acquired
  Brain Injury`, plus $131,322 under Community and Priority Services.** **NEW, 0 hits.** This is
  Niagara's ABI service and it is the second-largest ABI transfer payment in the province after
  Mind Forward and Dale. A caregiver of an adult with an acquired brain injury in Niagara has a
  named, funded, current agency and we do not carry it. **One of the three most valuable finds of
  this run.**
- **Canadian Mental Health Association – Niagara Branch — $8,183,889 + $1,058,905.** **NEW**
  (we carry CMHA Halton and CMHA Hamilton only).
- **Pathstone Mental Health — $10,249,358 (MoH) + $1,041,976 (MCCSS).** **NEW** — corroborates
  Phase A's flag that Pathstone is Niagara's child/youth mental-health lead.
- **Community Support Services Of Niagara Region (CSSN) — $2,332,197 under `Community Support
  Services`.** **NEW** — this is the community-support/adult-day class the task's silo 6 asks for.
- **Gateway Residential And Community Support Services Of Niagara Inc — $1,811,478 (Community
  Mental Health) + $579,082 (Community and Priority Services).** **NEW**; already named on the
  Region's own Housing First / Home for Good page, so two independent sources agree.
- **⭐ Niagara Centre For Independent Living — $120,606 (MCCSS).** **NEW.** An Independent Living
  Centre in the area — the peer-run, disability-led body type; small money but a real ILC.
- **Alzheimer Society Of The Niagara Region — $2,940,342 + $1,105,780.** **NEW.**
- **Positive Living Niagara — $957,329 + $1,390,725 + $1,141,068.** **NEW** (HIV/AIDS services).
- **Consumer/Survivor Initiative Of Niagara — $190,045.** **NEW** — peer-run mental health.
- **Community Addiction Services Of Niagara — $2,969,418.** **NEW.**
- **Niagara Falls Community Health Centre Inc — $4,960,901** and **Centre de Santé Communautaire
  Hamilton-Niagara Inc — $6,504,108 + $1,242,999 + $855,623 + $538,842 + $151,174 + $137,754**
  (the francophone CHC serving both areas). Both **NEW**.
- **Hospice Niagara — $1,604,137 + $300,000** · **West Niagara Palliative Care Services — $206,116**
  · **Niagara-on-the-Lake Community Palliative Care — $130,079.** All **NEW**.
- **Meals on Wheels, three separate corporations:** **Fort Erie Meals On Wheels Inc — $145,649** ·
  **Meals On Wheels Niagara Falls Ont Inc — $169,761** · **Meals On Wheels Port Colborne Inc —
  $124,430**. All **NEW**. Note there is **no region-wide Meals on Wheels body** — three municipal
  corporations, and nine municipalities not named.
- **2178703 Ontario Inc., O/A Niagara Prosthetics & Orthotics Corp. — $1,552,784 (MoH).** **NEW**,
  and directly relevant: a funded prosthetics/orthotics provider in the area, which pairs with the
  Discretionary Health Benefits list ("Orthotics", "Prosthetic appliances") and the ADP top-up.

**Housing bodies (MCCSS/MMAH):**
- **St Catharines Mainstream Non-Profit Housing Project — $3,791,954** — this is what "Mainstream"
  in the DSO register actually is: a **non-profit housing project**, not a service agency. **NEW.**
- **Bethlehem Housing And Support Services — $347,665 (MCCSS) + $141,199 (MMAH)** — **NEW**;
  independently corroborates the Region's transitional-housing provider list.
- **Welland District Association For Community Living Non-Profit Housing Corp — $178,573** — **NEW**.
- **Niagara Housing Corporation — $692,452 (MCCSS)** — **NEW**; note this is a *different* body from
  Niagara Regional Housing / Housing Services.
- **Niagara Resource Service For Youth (O/A The RAFT) — $153,240** — **NEW**; confirms The RAFT's
  legal name.

**Long-term care (Ministry of Long-Term Care), non-Regional homes in the area:**
**Niagara Ina Grafton Gage Village — $4,045,301** · **Foyer Richelieu Welland Inc — $6,490,910**
(francophone LTC in Welland) · **Babcock Community Care Centre Inc — $5,684,039** · **Magellan
Community Care — $10,618,000** · **Niagara Health System — $10,795,182**. Context for silo 6;
these are non-municipal homes and are 65+-skewed, but Foyer Richelieu is the only francophone LTC
home in the area and is worth a note.

**Confidence on this whole section: HIGH for existence, legal name, funder, programme category and
CURRENCY (FY2024-25). LOW for anything operational** — the file carries no address, phone,
catchment or eligibility. Every one of these is a **verified lead with dated currency**, which is
precisely the pairing the brief says registries usually cannot deliver.

---

# SILO 5 (my own leg) — ⭐ THE THOROLD PROPERTY-TAX QUESTION: the counter is VERIFIED

The full regional-instrument and twelve-counter work went to sub-agent 1 (declared below). I took
one leg myself because it is the headline question: **verify 905-227-6613 ext. 235 as Thorold's Tax
Clerk from a first-party published source.**

### ✅ VERIFIED — first-party, on thorold.ca, in a 2026-dated context
`https://www.thorold.ca/` — LOADED-OK (200, **78,322 B**, `<title>Home | City of Thorold</title>`).
Footer, verbatim:
> "3540 Schmon Parkway, PO Box 1044, Thorold ON, L2V 4A7 · **Phone: 905-227-6613** ·
> Email: contact@thorold.ca"

`https://www.thorold.ca/home-property-utilities/property-taxes/` — LOADED-OK (200, **97,895 B**,
`<title>Property Taxes | City of Thorold</title>`), reached from `thorold.ca/sitemap/` (200,
100,709 B — **Thorold, unlike the Region, serves a real sitemap**). Verbatim, three separate times
on the page:
> "**2026 Final Property Tax Bills** — The 2026 Final Tax Bill will be mailed on or before June 9,
> 2026. If you do not receive your bill by June 17, 2026, please contact the **Tax Clerk at
> 905-227-6613 ext. 235** or by emailing **Taxes@thorold.ca** as soon as possible."
> "The 2026 Interim Tax Bill will be mailed on or before February 6, 2026… please contact the
> **Tax Clerk at 905-227-6613 ext. 235** or by emailing Taxes@thorold.ca"
> "For any additional questions, please email the Tax Clerk at **taxes@thorold.ca** or phone at
> **905-227-6613, ext 235.**"

**So: `905-227-6613 ext. 235` IS the City of Thorold Tax Clerk, published by the City itself, and
`Taxes@thorold.ca` is the mailbox. The 2026 bill dates on the same page are the currency evidence.**
The counter we can supply is real. Also worth carrying: **taxes must be received by 4:30 pm on the
due date**, a tax statement costs **$5 per year per property**, and a tax certificate **$40**.

### ✅ And Thorold's silence is CONFIRMED — verified in the RAW HTML, not the rendered text
I searched the **raw 97,895-byte HTML** of Thorold's Property Taxes page — not a text extraction —
for `defer`, `rebate`, `relief`, `disab`, `senior`, `odsp`, `low income`, `charit`, `357`, `358`:
**every one returns zero substantive hits.** The only matches anywhere in the file are a
`<script async defer>` attribute and two `<!-- disabled -->` HTML comments in the nav markup.
There is no collapsed accordion hiding a relief programme, because there is no such string in the
document at all.

**Grain and method, stated as the brief requires:** this is a verified absence **at the grain of
thorold.ca's Property Taxes page and its sitemap-linked children**, established by **raw-HTML grep
of the served document**, not by a failed fetch and not by a rendered-text read. It is **NOT** a
finding that a Thorold resident is ineligible — the Region's eligibility is region-wide and Thorold
is one of the twelve. It is a finding that **the City of Thorold tells its residents nothing about
it.** Sub-agent 1 holds the other half (whether Thorold is genuinely absent from the Region's
application form, and whether that is a form defect or non-participation).

### ⭐ Independent corroboration of the Thorold exchange, from an unrelated silo
The Region's **Housing Providers Contact List** (`/housing-homelessness/housing/providers/contact-list.aspx`,
LOADED-OK, 28,177 B) lists **"Thorold Municipal Non-Profit Housing Corporation, 28-62 Bolton Ave.,
Thorold L2V 3H7, mailing 61 Ormond St. South, Thorold L2V 4X6, **905-227-6628**". A second,
unrelated `905-227-66xx` Thorold municipal number on a different site — corroborating that the
exchange is Thorold's municipal block, which is the cheap sanity check on a supplied number.

### Also from the provider list — Housing Services' own eviction-prevention worker
**Community Programs Coordinator** (`/housing-homelessness/housing/community-programs-coordinator.aspx`
— LOADED-OK, 12,322 B). Verbatim:
> "A community programs coordinator helps tenants with **life skills, crisis management and referral
> to support agencies**… if a tenant is worried about being evicted, having problems with a landlord
> or neighbour, or **experiencing physical or mental health concerns**, a community programs
> coordinator can help… works with individuals and households **on a voluntary basis** to: Help
> tenants / members avoid eviction… **Provide supports and referrals to help improve lives, such as
> support for aging in place, mental health / addiction counselling, parenting classes** … Mediate
> social issues between neighbours"
- **Eligibility, verbatim:** "**Tenants / members living in non-profit corporations, co-operatives
  and rent supplement units** can request a community programs coordinator." — note this **excludes
  tenants of Niagara Regional Housing's own public-housing units** as written, which is worth
  checking before we answer.
- **Route:** **the tenant can self-refer** — "Call **905-980-6000 ext. 3920**" or submit
  `pdf/eviction-prevention-tenant.pdf`; landlords use `pdf/eviction-prevention-housing-provider.pdf`.
- **Why it matters:** a named regional worker whose job is to keep a tenant with mental-health or
  physical-health problems from being evicted, **who the tenant can call themselves**. That is a
  Layer 1 row. **Confidence: HIGH. Already carried?** No.

### Housing Providers Contact List — ~48 non-profit and co-op providers, with addresses
`/housing-homelessness/housing/providers/contact-list.aspx` — LOADED-OK, 28,177 B. A full
name/address/mailing-address/phone table. Disability- and equity-relevant entries include:
**Gateway Residential and Community Support Services — Canal View Homes, 60 King St., Welland
L3B 6A4 (admin 178 King St., Welland L3B 3J5), 905-735-4445** (the supportive-housing operator named
on the Region's Housing First page — this gives it a street address) · **Bethlehem Housing and
Support Services, 58 Welland Ave., St. Catharines L2R 2M5 (admin 111 Church St., L2R 3C9),
905-641-1660** · Indigenous providers **Ganawageh Urban Homes Inc.** (64 scattered units, 10 Dufferin
St., Fort Erie, 905-871-5333), **Oonuhseh Niagara Native Homes Inc.**, **OHSTO-SERI Urban Aboriginal
Homes Inc.** · municipal non-profits in **Fort Erie**, **Niagara Falls**, **Thorold**.
**Many are managed by two agents** — `c/o Niagara Peninsula Homes, 41 Victoria St., Welland L3B 4L7,
905-788-0166` (16 buildings) and `c/o Shabri Properties Ltd., PO Box 877, St. Catharines L2R 6Z4,
905-684-6333` — so a tenant's real contact is often one of those two, not the building's name.
⚠ **This list is NOT an enumeration of Niagara's non-profit housing set.** Public accounts FY2024-25
names **St Catharines Mainstream Non-Profit Housing Project** ($3,791,954) and **Welland District
Association For Community Living Non-Profit Housing Corp** ($178,573), and **neither appears on the
Region's contact list.** Two sources, two different sets — flagged, not reconciled.

---

# ⚠ SELF-CORRECTION MID-RUN — the A-Z index IS server-side, and it found things the silo walk did not

I recorded earlier in this run that `/main/Service.aspx?footer=1` (A-Z Topics) carried no
server-side list. **That was wrong, and the cause was my own extractor.** My link regex required
`href="…"` with double quotes. The A-Z page emits **single-quoted `href='…'`** (170 of them) and
**uppercase `<A HREF=`** (204). My double-quoted regex saw 37 links — all site chrome — and I
concluded the list was client-side. A quote-agnostic, case-insensitive regex returns **172 entries**.

**Both sides quoted, per the correction rule:** my earlier note said "the A-Z index is NOT usable as
a server-side enumeration"; the corrected measurement is **172 entries, ~150 of them real service
links, fully server-rendered**. (My sibling agent hit the same trap on the same host and reported
6-vs-155; independent reproduction.) **Propagate this to the other W1 areas: a double-quote-only
href regex silently under-enumerates on this CMS, and the failure looks exactly like a JS-rendered
page.**

### What the A-Z index surfaced that the silo walk did NOT

**Two MORE broken links, both advertised as top tasks:**
- **`/social-services/employment-skills.aspx`** — labelled "**Education and Job Skills** — Work with
  your casemanager to create a plan for education and job skills training" on
  `/social-services/default.aspx`, and "Employment Programs" in the A-Z. **Returns the 404 body.**
- **`/health/castle.aspx`** — "**CASTLE Program**" in the A-Z. **Returns the 404 body.**
Together with `/social-services/emergency-assistance.aspx`, that is **three broken links on the
Region's social-services surface, two of them front-page top tasks.** A family clicking "Emergency
Assistance" or "Education and Job Skills" from the Region's social-assistance page lands on a 404.
**Recorded as defects, NOT as programme absences** — Emergency Assistance and OW employment supports
both exist provincially and Niagara Region is the delivery agent.

**The A-Z labels the pages better than the pages label themselves.** `/living/seniors/community-programs.aspx`
is indexed as "**Adult Day Services**" and `/living/seniors/t-roy-adams-centre.aspx` as
"**Dementia care**" — labels that do not appear in the page titles. The A-Z index is therefore a
**synonym map**, useful beyond enumeration.

**The seven named LTC homes** are each an A-Z entry with its own path
(`/living/seniors/long-term-care/homes/<name>/default.aspx`): **Deer Park Villa · Gilmore Lodge ·
Linhaven · Meadows of Dorchester · Northland Pointe · Rapelje Lodge · Woodlands of Sunset**, plus
the **T. Roy Adams Centre** for dementia care. (Sub-agent 2 worked this silo — see its section.)

### ⭐ Niagara Gatekeepers — HIGH, and it is the kind of number a caregiver keeps
`/living/seniors/gatekeepers.aspx` — LOADED-OK (200, 12,816 B). Not reachable from any social-
services or housing page; found only via the A-Z index.
- **What it is, verbatim:** "a phone line that **anyone in the community can call** to help connect
  at-risk older adults with programs and services… Referrals are made by the Niagara Gatekeeper
  program to the most appropriate partner agency."
- **How to reach it, verbatim:** "**Call 905-684-0968** if you know of a senior who may need the
  help of an agency. **The line is open 8:30 a.m. - 8:30 p.m., 365 days a year. Calls are free.**"
  "**All information is kept confidential and callers may remain anonymous.**"
  "**Seniors looking for support may also call themselves.**"
- **Who refers, verbatim:** "bank tellers, pharmacists, apartment managers, emergency services
  personnel, **family members and neighbours**."
- **Its published warning-sign list is a disability-relevant screen in all but name:** "Difficulty
  communicating, including **confusion, memory loss**… Deteriorating home conditions, including
  **extreme neglect or disrepair… excessive clutter**… Deteriorating health such as **difficulty
  seeing, speaking or hearing, poor mobility or balance, recent falls**… **Decreased ability to
  handle money or pay bills**… **Neglect or abuse (emotional, financial, sexual or physical),
  isolation, wandering**"
- **Partner agencies, verbatim:** "Home and Community Care Support Services Hamilton Niagara
  Haldimand Brant · **Alzheimer Society of Niagara** · **Niagara Region Seniors Community
  Programs** · **Niagara Region Mental Health Program**" — the last two are **Region-operated**,
  and independently corroborate sub-agent 2's finding of a Region-run mental-health service.
- **⚠ AGE:** the page says "older adults" / "seniors" and never states a number. Sub-agent 2
  measured Seniors Community Programs at **55+**, which would put **55–65 inside our population**.
  **Do not publish an age for Gatekeepers without settling it.** Also ⚠ the partner list still names
  "**Home and Community Care Support Services HNHB**", a body renamed **Ontario Health atHome** —
  the page is stale on that name.
- **Confidence: HIGH** on the line, hours and referral rule; **MEDIUM** on scope for our population
  pending the age question. **Already carried?** `grep -i 'Gatekeeper'` → 3 hits in `programs.csv`,
  none of them Niagara (different programmes using the same ordinary word). **NEW.**

### ⭐⭐ Niagara Prosperity Initiative — and one funded project HELPS PEOPLE APPLY FOR ODSP
`/social-services/niagara-prosperity-initiative/projects.aspx` — LOADED-OK (200, 17,487 B). Found
only via the A-Z index; it is not linked from the social-assistance landing page.
- **What it is, verbatim:** "Niagara Region established the Niagara Prosperity Initiative in 2008,
  providing an **annual investment to support poverty reduction and prevention activities**", funding
  partnerships of two or more organisations under the **Niagara Poverty Reduction Strategy**.
- **⭐ The find — Project 2 of the 2025–2027 cycle, verbatim:**
  > "**Regional Essential Access to Connected Healthcare (REACH) Niagara** — Project name: Program
  > for Addiction Treatment and Healthcare (PATH)… REACH staff will: Facilitate access to REACH
  > primary care clinics, case management support, culturally informed peer led services… **Help
  > clients complete an Ontario Disability Support Program application package and engage with
  > Niagara Community Legal Clinic for appeals**"
  **A Region-funded service whose published job includes filling in the ODSP application and routing
  the appeal to the legal clinic.** That is the single hardest task in this whole landscape for a
  family, it is funded through 2027, and it is on a page reachable only from an A-Z index.
  `grep` → **REACH Niagara 0 hits · Niagara Community Legal Clinic 0 hits. Both NEW**, and the legal
  clinic is a standing Layer 1 body type we carry for other areas.
- **The other four 2025–2027 projects**, each naming its lead: **Niagara Peninsula Aboriginal Area
  Management Board** (Kowaamjigewin — Indigenous youth employment) · **Gateway** (Intensive Outreach
  Team — "clinical therapy and support to individuals struggling with acute mental health issues and
  addictions referred through Niagara's **Situation Tables**… collaborate with homeless, mental
  health **and developmental teams**, and the Niagara Assertive Street Outreach Team") ·
  **Workforce Collective** (Bridges to Prosperity, with Prosper Canada — financial empowerment) ·
  **Birchway Niagara** (After Care Support, with **Gillian's Place** — post-shelter support for
  survivors of domestic violence and their children, including "**Financial assistance · Medical and
  mental health services · Quality child care and after-school programs**").
  `grep` → Birchway 0 · Workforce Collective 0 · NPAAMB 0 · Prosperity Initiative 0. **All NEW.**
- **Currency:** the cycle is explicitly labelled **"2025 - 2027 projects"** — a dated, forward-dated
  first-party artifact, which is strong currency evidence.
- **Confidence: HIGH** for the funding and the project descriptions (the funder's own page).
  **MEDIUM** for each project's intake route — the page names no phone number for any of them.

---
---

# SUB-AGENT RESULTS (both declared; model **Opus** named explicitly on each spawn)

Full verbatim files are committed alongside this one:
`03_cmsm_sub1_property_tax.md` (736 lines) and `03_cmsm_sub2_children_ltc.md`.
What follows is the load-bearing merge.

## ▣ SUB-AGENT 1 — "Niagara property-tax relief silo" (SILO 5). Opus. ~45 tool calls, **2 WebSearch.**
Asked for: the regional instrument nailed down (by-law, Municipal Act section, deferral vs
cancellation vs rebate, amount, deadline, interest, repayment triggers); the twelve municipal
counters with an advertises-it-or-not column; the Thorold question settled; and the disability-
relevant municipal extras. No sub-agents of its own. **Did NOT run out of search.**

### ⭐ THE REGIONAL INSTRUMENT — SETTLED, and Phase A's by-law number is WRONG
**By-law 96-2006 is current. By-law 87-2001 is REPEALED** — a repeal-and-replace, not an amendment.
Its own clause 6, verbatim:
> "6) That this by-law shall come into force and take effect on January 1, 2006 at which time
> **Regional Municipality of Niagara By-law 87-2001 shall be repealed.**"
Title: "BY-LAW NO. 96-2006 — A BY-LAW TO ESTABLISH CRITERIA FOR APPLICATIONS FOR TAX DEFERRALS BY
LOW-INCOME SENIORS AND LOW-INCOME DISABLED PERSONS." Passed **October 19, 2006** (Peter Partington,
Regional Chair; Pam Gilroy, Regional Clerk) — and **deemed in force retroactively to 1 Jan 2006.**
**⚠ The PDF is hosted by FORT ERIE, not by the Region** —
`forterie.ca/media/dqqj3yem/regional-by-law-96-2006-seniors-disabled-tax-deferral.pdf` (LOADED-OK,
52,868 B, 3 pp). The Region publishes it at no findable path. **Both sides quoted, per the
correction rule:** Phase A's grid says "the Region's By-law 87-2001 deferral in all twelve (Fort
Erie's page cites 96-2006; both numbers appear)"; the by-law itself says 87-2001 is repealed.
**96-2006 is the one to carry.** Why both circulate: **Grimsby still serves the OLD form**, whose
page footers read "Regional Municipality of Niagara / By-law 87-2001 / Page 1 of 3."

- **Statute: Municipal Act, 2001, s.319**, verified verbatim on ontario.ca. The by-law's own recital:
  > "WHEREAS **Section 319 of the Municipal Act, 2001** … **requires** the Regional Municipality of
  > Niagara to pass a by-law providing for deferrals or cancellation of, or other relief in respect
  > of, all or part of a tax increase … for persons assessed as owners who are, or whose spouses
  > are, (a) low-income seniors …; or (b) **low-income persons with disabilities as defined in the
  > by-law**."
  s.319(2) makes it **mandatory** ("shall pass"); **s.319(5)** makes an upper-tier by-law apply to
  lower-tier and school taxes automatically; **s.319(9)** bars interest for 2001+ years.
- **It is a DEFERRAL — not a cancellation, not a rebate.** Fort Erie says it in terms:
  > "It is important to note **this is not a rebate program but rather a deferral** to pay a portion
  > of your property taxes at a later date."
- **⭐⭐ THE DISABILITY HOOK — the by-law's own definition of "owner", and it is WIDER than the
  Region's website admits:**
  > "'owner' means an individual who owns eligible property and who is, or whose spouse or same-sex
  > partner is: i) at least 65 years of age and in receipt of, **or has made application for**, the
  > monthly Guaranteed Income Supplement …; or ii) **disabled and in receipt of, or has made
  > application for, benefits under the Ontario Disability Support Program (ODSP).**"
  **TWO things the websites hide, and both widen who we can say yes to:**
  1. **The ODSP branch has NO AGE FLOOR.** Branch (ii) carries no age term at all. **Fully inside
     our 0–65 population** — this is a disability tax measure that a 34-year-old ODSP recipient who
     owns their home qualifies for, and every page leads with "seniors".
  2. **A PENDING ODSP APPLICATION QUALIFIES** — "in receipt of, **or has made application for**".
     The Region's page says only "in receipt of on-going benefits" and **understates it**.
     Corroborated by the application form: "If an application for benefits is pending approval or
     under appeal, a photocopy of the completed application must be attached."
  3. And the **spouse route**: the owner qualifies if their **spouse or same-sex partner** meets the
     test ("who is, **or whose spouse or same-sex partner is**").
- **Amount, verbatim from the by-law:** "'eligible deferral amount' means that part of the **tax
  increase** for the taxation year in which the application is made **which is in excess of two
  hundred dollars ($200.00)**"; 4(c) "The tax increase must be greater than $200"; **4(d) "The
  accumulated amount of the tax deferral cannot exceed 50% of the current assessed value"**;
  4(a) "Only current taxes but not tax arrears"; 4(b) "Only one deferral granted per owner per
  eligible property per year."
  **Plain-language value: you defer only the year-over-year INCREASE above $200 — not $200 of tax
  and not the bill. If taxes rose $650, you defer $450.** A small annual number that compounds.
  Do not let a caregiver expect their tax bill to go away.
- **Interest: NONE.** 3(c) verbatim: "**No interest charges shall accrue on property taxes deferred
  pursuant to this by-law.**" Three sources (by-law, s.319(9), municipal pages).
- **⭐ Repayment triggers — RICHER than the application form, and caregiver-critical:** 3(a)
  verbatim: "The deferred taxes must be repaid in full as soon as: i) the property is sold; ii) on
  tax sale; **iii) the owner dies**; iv) the owner's title is transferred (**excluding transfer of
  ownership to spouse**); or **v) when the property or owner ceases to be eligible … including when
  an application for GIS or ODSP is rejected.**" And 3(b): "Tax relief amounts … **are not
  transferable to others or the estates of deceased owners.**"
  **Two things to tell a family:** death of the owner IS a trigger (the application form omits it),
  but transfer to a **spouse** is expressly excluded; and **if the ODSP application you qualified on
  is later REJECTED, the whole deferred balance falls due at once** — a real risk when applying on
  a pending application.
- **Stricter terms the web pages soften:** 2(a) principal residence **"for the full year"** for
  which the deferral is sought (not merely "own and occupy"); 2(c) prior years' taxes paid in full;
  "principal residence" as defined by the **Income Tax Act**; and the applicant must permit "the
  local municipality to independently verify all documentation."
- **Deadline: February 28 of the following year** (Region page; unchanged).
- **⭐ The counter, defined generically — this is what decides Thorold:** "'**Treasurer' means the
  Treasurer of the lower-tier municipality within which an eligible property is located.**"
  **The by-law names no municipalities and contains no list at all.**

### ⭐ THE THOROLD QUESTION — SETTLED (a), (b) and (c)
**(a) Thorold IS absent from the Region's application form.** The July-2024 form (LOADED-OK,
157,351 B, PDF v1.7, 4 pp, fully extracted) lists **exactly ELEVEN** municipal addresses on page 4.
Thorold is not among them. Corroborating defect on the same form: **Grimsby's postal code is wrong.**
**(b) 905-227-6613 ext. 235 VERIFIED** — published **four separate times** on thorold.ca's own
property-tax page under the title "**Tax Clerk**", email **taxes@thorold.ca**, current to 2026
billing. **No call was made.** *(I verified this independently on my own leg — two independent
paths, same answer. See "SILO 5 (my own leg)" above.)*
**(c) VERDICT: a FORM-MAINTENANCE DEFECT, not real non-participation. Confidence MEDIUM-HIGH.**
The legal chain is three-stranded: s.319(2) makes the by-law mandatory; **s.319(5)** makes an
upper-tier deferral by-law apply to lower-tier taxes automatically — a lower-tier neither opts in
nor out; and **by-law 96-2006 contains no municipality list**, defining the counter as "the
Treasurer of the lower-tier municipality within which an eligible property is located". Thorold is
within the Regional Municipality of Niagara. The Region's own tax calculator, **on the same page as
the deferral text, enumerates all twelve including Thorold**; and Thorold's own tax page confirms it
collects the regional levy ("tax rates set annually by the Region … are also included on your
property tax bill").
**Stated plainly as a gap:** no Thorold council or staff document affirmatively administering the
deferral was found, and no Region document explaining the omission. **The practical question —
will Thorold's Tax Clerk process an application on the day — is not settled by any document.**
**What this supports us telling a Thorold family:** apply on the Region's form, address it to the
**Municipal Treasurer, City of Thorold** (by-law cl. 5 and form cl. 11 both require the local
Treasurer), and **call 905-227-6613 ext. 235 / taxes@thorold.ca first.** That is a counter nobody
publishes and we can supply it.
⚠ Sub-agent 1 explicitly **declined to carry forward a search engine's unsourced claim that Thorold
"participates"** — the right call.

### THE TWELVE COUNTERS — 8 of 12 advertise the regional deferral, 4 do not
**Phase A's four non-advertisers (NOTL, Pelham, Thorold, Welland) are ALL CONFIRMED — none refuted.**

| municipality | advertises it? | tax counter as published | email |
|---|---|---|---|
| **Fort Erie** | **YES — best in class** | Tax Collection, 1 Municipal Centre Dr., L2A 2S6 · 905-871-1600 · fax 905-871-9984 · submit to "Corporate Services – Attention Treasurer" | taxcollection@forterie.ca |
| **Grimsby** | YES — **but ships the REPEALED 87-2001 form** | Finance – Property Taxes, 160 Livingston Ave., L3M 0J5 · 905-945-9634 · fax 905-945-5010 | taxes@grimsby.ca |
| **Lincoln** | **YES — richest page in Niagara** | Property Tax Inquiries, 4800 South Service Rd., Beamsville L3J 1L3 · 905-563-2799 · "the Tax Clerk at the Town of Lincoln" | propertytaxinquiries@lincoln.ca |
| **Niagara Falls** | YES **+ runs its own** | Taxation and Assessment Officer, **905-356-7521 ext. 4214** · submit to "Finance Department – Attention City Treasurer", 4310 Queen St., PO Box 1023, L2E 6X5 | taxes@niagarafalls.ca |
| **Niagara-on-the-Lake** | **NO** | Revenue Coordinator, **905-468-3061 ext. 230** · Town general 905-468-3266 | (role mailbox on notl.com) |
| **Pelham** | **NO** | Taxation Clerk, 20 Pelham Town Square, Fonthill L0S 1E0 · **905-980-6678** | taxes@pelham.ca |
| **Port Colborne** | YES (names it, no detail) | Tax Department, 66 Charlotte St., L3K 3C8 · 905-835-2900 (Customer Service) · **no tax-specific email published** | customerservice@portcolborne.ca |
| **St. Catharines** | **YES — under a "Disability Assistance Programs" heading** | Financial Management Services / Citizens First, 50 Church St., PO Box 3012, L2R 7C2 · **905.688.5600** · **TTY: type 711** | CitizensFirst@stcatharines.ca |
| **⭐ Thorold** | **NO** | **Tax Clerk, 905-227-6613 ext. 235** · tax dept general 905-227-6613 | **taxes@thorold.ca** |
| **Wainfleet** | YES (one sentence) | Supervisor of Accounting, **905-899-3463 ext. 276** · fax 905-899-2340 | (role mailbox on wainfleet.ca) |
| **Welland** | **NO** | Finance, Civic Square, 60 East Main St., L3B 3X4 · **905-735-1700 ext. 2171** · fax 905-732-1919 | finance@welland.ca |
| **West Lincoln** | YES | 318 Canborough St., Box 400, Smithville L0R 2A0 · 905-957-3346 · fax 905-957-3219 | treasury@westlincoln.ca |

(Sub-agent 1 also recorded two named officers, at NOTL and Wainfleet. **Prefer the role titles and
extensions above** — named individuals churn, per the project's own convention.)
**Every one of the twelve is legally obliged to administer it (s.319(5)) regardless of whether it
says so.** For **NOTL, Pelham, Thorold and Welland we know something the resident's own municipality
does not tell them** — a proactivity opportunity, in the project's own terms.

### The disability-relevant municipal extras — in scope
- **⭐ St. Catharines Payment Extension Program — ODSP-ONLY, and NO AGE TEST.** A water/wastewater
  due-date extension to the last working day of the month. In-person application. It sits under the
  City's "Disability Assistance Programs" heading, which sub-agent 1 confirmed is a real heading.
- **Niagara Falls City deferral** — $500/yr, max 10 years, $5,000 cap, GIS **or ODSP**, applications
  **Aug 1 – Oct 31**, mandatory pre-authorized payment plan, **$150 one-time discharge fee**, and
  **mutually exclusive with the regional deferral** ("you cannot apply to both in the same tax year").
- **⭐ Niagara Falls $102 tenant water rebate — GIS or ODSP, RENTERS ONLY, Aug 1 – Oct 31.**
  **The only item in this entire family that reaches a non-owner.** Together with the Niagara
  Renovates landlord stream, it is one of only two Niagara instruments that reach a disabled tenant.
- **Lincoln-documented "Compassionate Relief Due to Sickness or Extreme Poverty"** — an **Assessment
  Review Board** route that **CANCELS rather than defers**, deadline **Feb 28 of the following
  year**. Province-wide, so **likely available in all twelve** though only Lincoln documents it.
- **Region-wide "Homes built for people with disabilities"** — MPAC exemption of **10% of assessed
  value** of a new home built to accommodate a person with a disability who would otherwise need
  institutional care. **1-866-296-6722 / enquiry@mpac.ca.**
- **s.357/358 cancellation** on fire, damage or demolition — deadline the last day of February of
  the following year (documented by West Lincoln, Lincoln and Pelham).
- Not disability-specific but relevant: **Welland Special assistance program** routed via **The Hope
  Centre 905-788-0744 ext. 221** alongside the Niagara Emergency Energy Fund; **Niagara Falls
  temporary property tax penalty and interest credit** (50% of penalty/interest, applications
  **Aug 4 2026 – Feb 29 2028**, council report **CS-2026-32**, July 14 2026) — a genuinely new find.
- **Seniors-only, out of our population, one line each:** Fort Erie SURF ($140/yr, 65+ GIS —
  ⚠ page not opened by sub-agent 1, stated as a gap); Welland low-income senior water rebate
  ($531/yr, 65+ GIS, ≤100 m³, apply by **May 1**); St. Catharines Water and Wastewater Senior
  Credit; Ontario Senior Homeowners' Property Tax Grant (up to $500).

## ▣ SUB-AGENT 2 — "Niagara children's services + LTC silos" (SILOS 3, 4, 6). Opus. 74 tool calls, **6 WebSearch.**
Asked for: child care fee subsidy with its disability stream; **Special Needs Resourcing with every
agency, grepped from RAW HTML**; the domiciliary-hostel/residential-care per-diem class; municipal
LTC homes; and Region-funded community support / adult day / homemaking, reading eligibility on
every `/seniors/` page. No sub-agents of its own. **Did NOT run out of search.**

### ⭐⭐ SILO 3 — SPECIAL NEEDS RESOURCING: it exists, it was RENAMED, and it was hidden three ways
**The Durham warning paid off, and Niagara's version is worse.**
1. The childcare landing page still advertises a tile "**Modernizing Special Needs Resourcing**"
   pointing at `/projects/special-needs-resourcing/default.aspx` — **which returns the 404 body**,
   and is also gone from the `/projects/` index. **The advertised SNR page no longer exists.**
2. The live content is **renamed** the "**Inclusion Resource Service Model**".
3. It sits under the **provider-facing** section, at a path no parent would find:
   `/living/childcare/service-providers/inclusion-resource-service-model.aspx` (LOADED-OK, 24,893 B).

**The accordion trap, MEASURED: 8 × `hide accordion_container` divs, and 5,753 of the page's 10,359
characters — 55.5% — are invisible to rendered text or a reader view.** Raw and rendered **differed
materially**. ⚠ **But the failure mode differed from Durham's:** in Niagara the **agency names were
in a visible `<p>`**; what hid was the **entire operational layer** — role definitions, the Tier 2/3
referral process, the funding criteria and **the appeals process**. (EarlyON has 11 hidden
accordions; the mental-health page 5.) **So the Durham rule generalises but its symptom does not:
grep the raw HTML regardless of whether the visible text looks complete.**

**The three agencies Niagara funds, verbatim, with their split roles:**
> "**Bethesda Community Services, Niagara Children's Centre and Pathstone Mental Health** provide
> inclusion resource services."
> "**Inclusion quality coordinators are employed by Bethesda Community Services and Niagara
> Children's Centre. Pathstone Mental Health provides behaviour consultant support** as part of the
> model."
and **Niagara Region itself employs the community pedagogical advisors**.
| agency | role | address / phone | carried? |
|---|---|---|---|
| **Bethesda Community Services** | employs inclusion quality coordinators | 3280 Schmon Parkway, Thorold L2V 4Y6 (+ Niagara Family Centre, 3310 Schmon Pkwy) · 905-684-6918 · info@bethesdaservices.com | `loc_bethesda` exists but is **modelled as serving Hamilton** — add the Niagara inclusion role |
| **Niagara Children's Centre** | employs inclusion quality coordinators | 567 Glenridge Ave., St. Catharines L2T 4C2 · 905-688-3550 / 1-800-896-5496 · fax 905-688-1055, referrals fax 905-688-9181 | **0 hits — NEW.** It is **Niagara's children's treatment centre** (the ErinoakKids / Grandview analogue) — a high-value row far beyond SNR |
| **Pathstone Mental Health** | behaviour consultant support | Branscombe Centre, 1338 Fourth Ave., St. Catharines L2S 0G1 · Rotary House, 6432 Thorold Stone Rd., Niagara Falls L2J 1B3 · Mountainview, 1604 Merrittville Hwy RR#2, Welland L3B 5N5 · River House, 102 River Rd., Welland L3B 2R9 · 905-688-6850 · **crisis 1-800-263-4944** | **0 hits — NEW.** "Niagara's single point of access providing intake services for children's mental health" |

**Model mechanics (from the hidden accordions):** a **three-tiered approach**; "all child care
centres and home child care providers contracted with Niagara Region have an assigned community
pedagogical advisor and inclusion quality coordinator"; covers licensed centres, licensed home child
care **and EarlyON locations**.
⚠ **Referral is PROVIDER-initiated, not parent-initiated** — verbatim: "If the inclusion quality
coordinator and educators determine that a child may benefit from Tier 2 or Tier 3 support, **the
child's parent / caregiver will be contacted** to discuss the referral process. **Parent / caregiver
consent is required** before any Tier 2 or Tier 3 services can begin." A parent cannot self-refer;
they can ask the centre to raise it. That is the routing advice.

**⭐ A2b — Short-term specialized support funding (the money attached to inclusion), verbatim:**
> "for temporarily hiring additional non-ratio child care educators to help permanent staff
> implement recommendations from the inclusion quality coordinator and / or behaviour consultant…
> **This is not one-to-one support and does not count toward staffing ratios.**"
- **Ages: "Children 0-13 years of age"** — **wider than the fee subsidy's 12.**
- **Approved in 14-week increments**, renewable.
- **The CENTRE applies, not the family**, "at least five business days before the required start date".
- **CWELCC interacts:** "If the child … is 0 to five years of age (or turning six between Jan. 1 and
  June 30), the child care centre **must use their Canada-Wide Early Learning and Child Care
  allocation** to fund additional staff, if funding is available within the centre's budget."
- "Funded hours … are based on the child's **actual attended hours and days only**… **Support will
  not be paid when the child is absent.**"
- **⭐ APPEALS — PARENTS HAVE STANDING, verbatim: "Parents and / or licensed child care centres have
  the right to appeal funding decisions."** Route: the centre emails **csreferrals@niagararegion.ca**;
  "**within five business days** … a case conference will be held with the parent, child care
  centre, representative(s) of the inclusion quality coordinator agency, community pedagogical and
  quality program manager"; escalation to the Child Services Community Strategies manager.
- **Currency:** "a Quality Development Tool is launching in **Fall 2026**" — page current.
- `grep -i 'Inclusion Resource'` → 2 hits, **both Peel (PIRS)**. **Niagara's model is NEW.**

### SILO 3 — Child care fee subsidy, and its disability route
`/living/childcare/financial-assistance/default.aspx` — LOADED-OK, 24,635 B.
- "financial assistance that covers all or part of the cost of child care for **children up to 12
  years of age** in licensed programs", **including seasonal camps**. Amount "based on income level
  and confirmation of the **reason for care**". "Applications … are processed on a **first come,
  first served basis.**"
- **⭐ The disability route, verbatim** — "**Medical or exceptional circumstances**" is a **third
  reason-for-service alongside employment and school/training**, i.e. the O.Reg 138/15 route where a
  parent who is NOT working or in school still qualifies:
  > "Medical or exceptional circumstances — **Request for child care assistance medical referral
  > form** must be completed by a medical or other relevant professional. It is important to note
  > that for the purposes of this referral, **a determination about whether a person has a
  > disability may only be made by a health practitioner whose profession is regulated under the
  > Regulated Health Professions Act, 1991** and who is acting within the scope of his or her
  > practice."
  ⚠ Niagara does **not** spell out the child-has-a-special-need case in plain words; the referral
  form is the gate, and **the form is not published on the page**. Confidence medium-high on
  existence, medium on scope.
- **A pre-approval pilot exists and is invitation-only:** "Families who have received an invitation
  from Children's Services can apply for pre-approval… **Pre-approval is conditional** on final
  verification… **A child's position on the provider's waitlist stays the same** regardless."
- **⭐⭐ TWO SEPARATE PORTALS, and the Region warns about it in terms:**
  1. **Niagara Child Care Registry = OneHSN, `https://niagara.onehsn.com`** — for the SPACE.
     "birth to age 12, including licensed home child care"; apply to **up to 10 centres, rank up to
     five**. Help desk **905-984-6900 / 888-722-1540**, support@OneHSN.com. Its own honesty about
     the wait, verbatim: "**Due to waiting times for spaces across Niagara, there may be a delay on
     when you are contacted.**"
  2. **Fee subsidy = Mission Inc CSO, `https://www.missioninc.com/cso/niagara/en-ca/services`.**
     Verbatim warning: "**Applying for financial assistance to help cover child care costs is a
     separate process and not included in your application for child care.**"
  **A family must do BOTH.** `grep` → onehsn 0 · missioninc 0 · "Child Care Registry" 0. **All NEW.**
- **Children's Services contact: 905-980-6000 or 1-888-263-7215 ext. 3897**, Mon–Fri 8:30–4:00 ·
  childcaresystems@niagararegion.ca (providers) · **csreferrals@niagararegion.ca** (referrals,
  invoices, appeals). ⚠ Note **1-888-263-7215** here vs the Region footer's **1-800-263-7215** —
  a **third** toll-free variant on the same site. Prefer 905-980-6000.
- Step 3 of the application is an **in-person eligibility appointment** with a caseworker.
  Renewal is annual. Withdrawal needs **two weeks' notice** to both the centre and the caseworker.

### ⭐ SILO 6 — EIGHT municipally-operated LTC homes, 1,053 beds, and **eligibility is 18+**
`/living/seniors/long-term-care/admission.aspx` — LOADED-OK. **This is the `/seniors/` trap paying
off exactly as the task warned.** Verbatim:
> "To be eligible, applicants must: Need on-site 24-hour nursing care / Need help with daily living
> activities / **Be 18 years of age or older** / Have a valid Ontario health card"
**In scope for our 0–65 population.** Admission is via **Ontario Health atHome** — "They determine
your eligibility and priority for admission, and manage the waiting lists" — **905-684-9441 or
1-800-263-5480**. Accommodation rates are set by the Ministry; "**You may qualify for a rate
reduction** if the cost of basic accommodation is beyond your means"; veterans may qualify for extra
help. Complaints: **Ministry Long-Term Care Facility and Support Action Line 1-866-434-0144**.
Director of Seniors Services for all homes: **905-980-6000 ext. 3805**.

| home | municipality | address | phone | beds | note |
|---|---|---|---|---|---|
| **Deer Park Villa** | Grimsby | 150 Central Ave., L3M 4Z3 | 905-945-4164 | 39 | co-located with **Deer Park Suites** assisted living (26 units) |
| **Linhaven** | St. Catharines | 403 Ontario St., L2N 4M8 | 905-934-3364 | 248 | houses the T. Roy Adams Centre; redeveloping to 256 beds + Seniors Community Hub |
| **T. Roy Adams Regional Centre for Dementia Care** | St. Catharines | inside Linhaven | via 905-934-3364 | 17 clients | **behavioural/dementia, temporary, up to 90 days** — the only specialised unit published |
| **Meadows of Dorchester** | Niagara Falls | 6623 Kalar Rd., L2H 2T3 | 905-357-1911 | 120 | **Adult Day Program on site** |
| **Woodlands of Sunset** | Welland | 920 Pelham St., L3C 1Y5 | 905-892-3845 | 120 | — |
| **D.H. Rapelje Lodge** | Welland | 277 Plymouth Rd., L3B 6E3 | 905-714-7428 | 120 | — |
| **Northland Pointe** | Port Colborne | 2 Fielden Ave., L3K 6G4 | 905-835-9335 | 150 | **Adult Day Program on site** |
| **Gilmore Lodge** | Fort Erie | 60 King St., L2A 0G6 | 289-320-8239 (fax 905-991-0044) | 160 | under redevelopment; Gilmore Community Hub |
**`grep` → all eight are 0 hits. ALL NEW.** Independently corroborated by public accounts FY2024-25:
**Regional Municipality of Niagara, Ministry of Long-Term Care, $102,772,232.**
**Verified absence:** no young-adult / ABI / physical-disability specialised unit is published —
established by reading all eight "Features" lists plus the amenities page, not by a failed search.

### SILO 6 — community support, and the age gates are the whole story
- **⭐ Assisted Living — NO AGE GATE PUBLISHED AT ALL.** Verbatim: "Assisted living services are for
  **adults** who can live independently, but need support with key tasks and activities" — *adults*,
  not seniors. Supports listed include "Medication prompts / Bathing / Dressing / Laundry / Light
  housekeeping / **Attendant support**" — attendant support is the classic physical-disability
  service. Eligibility is assessor-gated, verbatim: "Eligibility depends on the specific needs of the
  client as assessed by [the home-care body]. Prospective clients **cannot be on a wait list for
  long-term care**, or need immediate or 24 hour availability of nursing care."
  **Deer Park Suites** (Grimsby): "an assisted living facility with **26 private rental units**",
  landlord/tenant agreement, three meals a day, utilities, centralized bathing suite.
  ⚠ **STALENESS:** the page still says "Home and Community Care Support Services" and "**Hamilton
  Niagara Haldimand Brant Local Health Integration Network**" — **the LHIN was dissolved in 2021**
  and HCCSS became **Ontario Health atHome**. The Region's own LTC admission page (same site) has
  the current name. **Same phone number on both, so the number is live and the org name is ≥4 years
  stale.** Publish the current name with that number. Tours: 905-984-2621 / 1-877-212-3922.
  **Confidence medium-high that under-65 adults are not excluded; NOT proven.** Flag for a call.
- **Seniors Community Programs** — the Region's own page publishes **no numeric age** ("Be an
  **older adult** / Have or be eligible to have an Ontario Health Card / **Not live in a long-term
  care facility**"). 211's record, compiled from the Region's own submissions, gives **55+** for the
  umbrella. Funded by **Ontario Health**, not the municipal levy. Intake **905-984-2621 /
  1-877-212-3922**. Sub-programmes:
  - **Adult Day Program** — "**A supportive recreation program for older adults living with physical
    and cognitive challenges… Care partners benefit from valuable respite. Fees apply.**"
    **FIVE Region-run sites: Niagara Falls, Port Colborne, Fort Erie, Welland, West Niagara**, two of
    them inside LTC homes. **Age 60+ per 211** → **60–65 is inside our population.** Programming
    Mon–Fri 10:00–15:00.
  - **⭐ Niagara Aphasia Program** — "supportive conversation groups online for individuals living
    with aphasia", **no age gate stated**. Aphasia is commonly post-stroke or ABI and hits well
    under 65. Pairs with **Brain Injury Community Re-Entry (Niagara)** from the public accounts.
  - **Outreach Services** — "**Free** help finding and applying to available supports"; consent-based.
  - **Respite Companion Program** — in-home social visits for people living with dementia;
    **$6.50 per hour** (published on Caredove, not on the Region's page); "**No specific age
    requirement is stated**".
  - **South Niagara Health and Wellness** — "**free** ambulatory rehab… A doctor's referral is
    required for the rehabilitation part **and the program can assist with this**." Partners:
    **Hotel Dieu Shaver Health and Rehabilitation Centre, March of Dimes Canada and Niagara College**
    — two disability/rehab bodies that serve working-age adults.
  - Healthy, Safe and Strong Exercise Program and Virtual Wellness — both free.
- **⚠ VERIFIED ABSENCE — the Region's Adult Day Program per-diem is NOT PUBLISHED ANYWHERE.**
  *Grain:* the fee amount for the Region's own ADP. *Method:* the Region's community-programs page
  + **five separate 211 service records** + 2 WebSearches + a Caredove probe. *Result:* every source
  says only "Fees apply" / "Daily fee applies". ⚠ **A widely-cited "$25/day incl. lunch" figure
  belongs to the TOWN OF NIAGARA-ON-THE-LAKE's own separate Adult Day Program — do not conflate.**

### ⭐ SILO 4 — THE DOMICILIARY HOSTEL / RESIDENTIAL-CARE PER-DIEM: **VERIFIED ABSENT, MEDIUM**
Established by **five independent methods, not one empty search**:
1. **The Region's complete A–Z topic index** (parsed to **151 topics** — and only with a
   single-quote-tolerant parser, see the trap below) grepped for
   `domicil|residential|per diem|congregate|boarding|rest home|group home|supportive|special care`
   → **zero matches**. The index is granular enough to list all eight LTC homes, Adult Day Services,
   Gatekeepers, Housing and Social assistance — so it would have listed one.
2. **Full crawl of the housing/homelessness tree** → Niagara's supportive housing is
   **homelessness-gated, not disability-gated**, and **no per-diem is paid to a residential operator**.
3. **Full crawl of the discretionary-benefits tree** → its five children are dental, funeral, health,
   housing and utilities. **No "domiciliary care assistance" line** — and the contrast is exact:
   **Simcoe puts precisely that in this slot, and we carry that row.**
4. **Site-restricted search across `niagararegion.ca` AND `pub-niagararegion.escribemeetings.com`**
   (the council/committee document store) → only LTC and housing results, plus an LTC "Global LOC per
   diem" ($7.38 → $7.53 in 2023) which is **Ministry LTC nursing funding, a different thing**.
5. **Open web search** → surfaced Ottawa's and other municipalities' programmes, never Niagara's.
**Confidence MEDIUM, not high, and sub-agent 2 said so itself:** it could not run the Region's
internal site search (`robots.txt` disallows `/search/`, which I independently confirmed is
client-side anyway, and `pub-niagararegion.escribemeetings.com/Search?q=` returns a true 404,
915 B). Ontario folded domiciliary-hostel funding into **CHPI in 2013**, and Niagara's
homelessness-gated permanent supportive housing (lead agency **Good Shepherd**) is the plausible
successor vehicle. **Recommend one confirming call to 905-980-6000 before recording a hard absence.**

### ⭐ OFF-BRIEF AND IN SCOPE — Niagara Region Mental Health Service (Region-operated)
Found only by following the A–Z. It sits under a **`/health/professionals/` path** — the same
URL-path trap as `/seniors/` — **yet it accepts SELF-REFERRAL.**
`/health/professionals/mental/mental-health-service.aspx` — LOADED-OK, 24,134 B, **5 hidden
accordions**. "Funding for this mental health program has been provided by Ontario Health."
| service | ages (verbatim) | eligibility highlights (verbatim) |
|---|---|---|
| **Assertive Community Treatment Team** | "**16 years of age and over**" | "Live with a psychotic disorder (e.g. schizophrenia) or bipolar disorder with psychotic features"; "Have had multiple hospital admissions"; "Have not been successful with less intensive programming" |
| **Case Management** | "**16 years of age and over**" | "Living with significant mental health challenges / Need help coordinating multiple services / Diagnosed with … depression, anxiety, schizophrenia or bipolar disorder" |
| **Early Psychosis Intervention** | "**14 to 35 years of age**" | "Less than six months of antipsychotic medications OR no prior use". Includes a **free Family Education Group** — "**Family members can also seek support with our program even if their child won't engage.**" |
| **Youth Mental Health and Addiction Service** | "**17 to 25 years of age**" | "Little to no prior counselling / First episode of mental illness requiring treatment" |
| Geriatric Case Management | "60 years of age and older" | excludes LTC residents, dementia as primary issue, crisis response |
**Every service offers "Refer myself, a family member or a friend."** Intake **905-688-2854 ext.
7353**, Mon–Fri 8:30–4:30. Crisis routing published on the same page: **COAST 1-866-550-5205 ext. 1**
(adults) · **988** Suicide Crisis Helpline · **Pathstone 1-800-263-4944** (child in crisis) ·
**Contact Niagara 905-684-3407** (under 18). **Confidence HIGH** — first-party, explicit criteria
per service. The Family Education Group line is the single most caregiver-shaped sentence found in
this whole modality.

### SILO 3 remainder — EarlyON and the OAP absence
**EarlyON Child and Family Centres** carry a disability hook and **11 hidden accordions**.
**Verified absence:** the Region's children's-services pages make **no reference to the Ontario
Autism Program**. *Grain:* all ten pages in the `/living/childcare/` tree. *Method:* raw-file grep
for `autism` across every fetched page. *Result:* zero hits anywhere. **Niagara's child-and-youth
front door for that is Contact Niagara, 905-684-3407**, named on the Region's mental-health page —
not Children's Services. Likewise **no Region programme for transportation to child care or respite
in child care** (grain: the childcare tree's complete link set plus the A–Z index; method: link
crawl + grep).

### Sub-agent 2's tooling corrections to the tree — both reproduced by me
1. **The site emits UPPERCASE `<A HREF=`** — a lowercase grep returned 4 of ~35 links.
2. **The A–Z page uses SINGLE-QUOTED `href='…'`** — a double-quote regex returned 6 entries
   instead of 155. **I hit this same trap independently and corrected it above** (37 vs 172).
3. **The 404 md5 does not reproduce** — the body embeds the server clock, so it changes every
   minute. Use **`<TITLE>…404 Error</TITLE>`** and the stable **9,913-byte** length instead.
   **I reproduced this directly** (`serverCurrentMM = 23` vs `42` on the same wrong path) and have
   corrected my own hunt record.
