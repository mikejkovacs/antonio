# W1 · LONDON — three coverage-grid cells the 215-row pool does not cover

Run 2026-08-26. Method: `curl --compressed` with a desktop Chrome User-Agent (the measured
`london.ca` 403 fix), never a hand-set `Accept-Encoding`; ROT13 `data-mail-to` decoded on
`middlesex.ca`; PDFs extracted with `pypdf`. Every URL below was fetched in this run and its
status and byte count recorded. **Every answer is given twice: City of London family / Middlesex
township family.**

**Headline:** all three cells are REAL in London. None is an absence. But the shape of each is
different from what the task brief expected, and one of the three sub-absences (a published
additional-bedroom FORM) holds and is itself the most useful fact on that row.

---

## CELL 1 — `rgi_additional_bedroom` · **CANDIDATE (SHIP-WITH-CORRECTION shape)**

### `cand_id` L-GRID-01 — Additional bedroom for a disability or medical need (London & Middlesex RGI)

**What it is.** The City of London, as service manager for **both** the City and the County of
Middlesex, sets one local occupancy standard. Under it a household can be approved for a **larger
unit than the bedroom count alone would give**, on medical grounds, **only if the household asks
and supplies medical documentation.** Nothing grants it; nothing on the application prompts for it.

**The two live first-party statements, quoted, and they are NOT identical — this is the
correction.**

1. **Community Housing FAQ** (City of London, *Last modified: Tuesday, August 11, 2026*),
   answering *"What bedroom size would I be eligible for?"*:
   > "The unit size is determined by **our local rule regarding occupancy standards**. One bedroom
   > for any two members who are spouses. One bedroom for each additional member of the household.
   > **Additional bedrooms may be approved with supporting documentation based on extensive medical
   > equipment, joint custody of a child or the need for a part-time caregiver.**"

2. **HDN 2026-278, LOCAL RULE – OCCUPANCY STANDARDS (Replaces HDN 2012-177)**, dated
   **February 23, 2026**, signed *Matt Feldberg, Director, Municipal Housing and Industrial
   Development* — the service manager's own binding notice to every housing provider:
   > "Exceptions can be considered by civic administration when a household member requires
   > **significant additional space for medical purposes**. Exceptions may be reviewed when the
   > **household submits a request supported with verifying documentation from a medical
   > professional**."

   And its household definition, which is the **larger and quieter lever**:
   > "A household is determined as: a) An adult or spousal couple b) Any dependent children who
   > reside in the household 50% or more of the time … c) **Any adult dependent of the adult(s)
   > with a medically documented disability** d) **Any dependent adult children as defined in the
   > Ontario Works Act or Ontario Disability Support Program Act.**"
   > "The largest unit a household is eligible for is a unit that has: a) one bedroom for any two
   > members of the household who are spouses b) one bedroom for each additional household member
   > as defined above c) one bedroom if a child is expected and verification is provided"

   HDN 2026-278 also states the statutory basis verbatim — **HSA s. 43** and **O. Reg. 367/11 s. 42**: *"The standards must provide for the household to be permitted a larger unit than
   would otherwise be permitted if a larger unit is reasonably necessary due to a disability or
   medical condition of a member of the household."*

**⚠ THREE CORRECTIONS TO THE TASK BRIEF'S FRAMING, both sides quoted.**

- **The brief said the grounds include "spouses needing separate rooms."** **They do not, in
  London.** HDN 2026-278: *"one bedroom for any two members of the household who are spouses"* —
  with no spousal exception anywhere in the notice, and none in the FAQ. That ground came from the
  **repealed** SHRA/O. Reg. 298/01 list flagged in `notes/w1_finding_rgi_additional_bedroom.md`.
  **Do not ship it for London.** *(This is exactly the currency trap that finding recorded, and it
  fired again here.)*
- **The brief expected a Durham-style "MEDICAL REQUEST FOR ADDITIONAL BEDROOM" form.**
  **London publishes no such form** — see the sub-absence below, which is verified.
- **The two live sources give different ground-lists.** The FAQ names three (equipment / joint
  custody / part-time caregiver); the HDN names one class (significant additional space for medical
  purposes) plus open discretion. **Neither list is closed.** Ship both, and say the request is made
  to civic administration with a medical professional's documentation, not to the housing provider.

### Six tests

1. **Entity** — City of London **Housing Access Centre**, Housing Stability Services, acting as
   service manager under the Housing Services Act, 2011. Governmental; named on `london.ca` and,
   from the other side, on `middlesex.ca`. **PASS.**
2. **URLs, parent and child, each loaded separately (2026-08-26):**
   - Parent `https://london.ca/living-london/community-services/homeless-prevention-housing/community-housing` — **200, 38,016 B**, last modified 2026-08-11.
   - Child (eligibility) `…/community-housing/frequently-asked` — **200, 41,788 B**, last modified 2026-08-11.
   - Child (policy) `https://london.ca/business-development/resources-community-housing-providers` — **200, 45,664 B**.
   - Child (the rule) `https://london.ca/sites/default/files/2026-08/HDN%202026-278%20Local%20Rule-Occupancy%20Standards%20%28Replaces%20HDN%202012-177%29%20-%20AODA.pdf` — **200, 156,647 B, 3 pages**.
   - Child (apply) `https://london.ca/sites/default/files/2021-01/FINAL%20RGI%20Application.pdf` — **200, 240,574 B, 8 pages, "Form no. 3000 (rev.2021-01)"**.
   - Child (checklist) `https://london.ca/sites/default/files/2026-07/Community%20Housing%20Application%20Checklist.pdf` — **200, 287,523 B, 2 pages**.
   - Related `…/2026-02/HDN 2022 - 258_Ceasing To Meet Occupancy Standards…pdf` — **200, 136,106 B**.
   **PASS.**
   ⚠ **One live defect worth reporting to the City, not shipping as a link:** the community-housing
   page's gold *"apply to Rent-Geared-to-Income Housing"* button has `href="https://www.socialhousingapplication.com/. "`
   — a trailing period and space inside the href. It still resolves (200, redirects to the clean
   origin), but do not copy the string.
3. **Catchment, per municipality** — **all nine.** The service-manager rule binds providers in both
   tiers, stated in the notices' own words: HDN 2022-258 §4 — *"the policies and procedures in this
   Housing Division Notice are to be implemented by all Housing Providers in **the City of London
   and County of Middlesex**"*; HDN 2020-244 §ii — *"Housing Providers in the **City of London and
   County of Middlesex (service area)**"*. The RGI application's own header: *"Housing Access Centre
   (HAC) **for the City of London & County of Middlesex**."* HDN 2026-278 itself does not restate
   the geography — the inference is from the sibling notices and the shared HAC, and is stated here
   as an inference. **PASS.**
4. **In-population service match** — direct. HDN 2026-278 counts *"any adult dependent … with a
   medically documented disability"* and *"any dependent adult children as defined in the … Ontario
   Disability Support Program Act"* as household members in their own right; the exception clause is
   keyed to medical need; the FAQ names *"extensive medical equipment"* and *"a part-time
   caregiver"*. A 0–65 household member with a severe lifelong developmental disability is squarely
   inside all three. **PASS.**
5. **Contact** — **Housing Access Centre, Citi Plaza, 355 Wellington Street, Suite 248, 2nd Floor,
   London ON N6A 3N7 · hac@london.ca · Mon–Fri 8:30–4:30 (phones 9:00–4:00).**
   ⚠ **TWO live phone numbers, both first-party, and the labels differ.** The community-housing page
   publishes **519-661-4663** (the same number as **Coordinated Access**, i.e. the emergency-shelter
   line at the same suite); the RGI application form footer publishes **519-661-0861**. Ship
   **519-661-4663** as the current HAC number, since the web page is dated 2026-08-11 and the form
   is rev. 2021-01, and record 519-661-0861 as the form's number rather than dropping it. **PASS,
   with the caveat carried on the row.**
6. **Current operation** — HDN 2026-278 is **dated 23 February 2026** and posted under a `2026-08`
   path; the FAQ carries *Last modified: Tuesday, August 11, 2026*. Two dated first-party artifacts,
   both this year. **PASS.**

### ⚠ SUB-ABSENCE, VERIFIED — there is no published additional-bedroom form, and that IS the row

**Claim:** London/Middlesex publishes **no** medical-additional-bedroom request form, and **no
application question that prompts for it**. A family that does not already know the exception exists
will never be asked.

**Grain and method — three independent first-party enumerations, not a fetch-only miss:**
- **The complete HDN library** (`/business-development/resources-community-housing-providers`,
  loaded and read in full): **80+ notices from HDN 1 to HDN 278**, including every named form the
  service manager publishes — Request for Final Review Form, RGI Annual Review Form, Independent
  Living Assessment, Market Rent Analysis, Rent Arrears Tracking, CRIF, Maintenance Request,
  Information Reporting. **No occupancy/bedroom/medical request form of any kind.**
- **The Community Housing Application Checklist** (PDF, `2026-07`, read end to end). Part 2
  enumerates every *additional* document a household may need: repayment agreement, shared-custody
  agreement or CCB notice, divestment form, proof of pregnancy, proof of full-time enrolment.
  Part 3 covers SPP-DV and SPP-HT. **No additional-bedroom item.**
- **The RGI Housing Application itself** (Form 3000 rev. 2021-01, 8 pages, full text extracted).
  `grep -i bedroom` → **0 hits in 19,741 characters.** The only accommodation questions are:
  > *"Please Note: There are a limited number of social housing units in London that have been
  > modified to accommodate people with physical disabilities. **Is anyone in your household
  > required to live in a wheelchair accessible unit?** … **If yes, we will mail a medical form to
  > you that must be completed by your doctor.** … **Does anyone in your household need support
  > services to live on their own?** … If yes, we will mail a medical form to you that must be
  > completed by your doctor."*
  So the form **does** have a mail-me-a-medical-form mechanic — **for a wheelchair-accessible unit
  and for support services, and not for unit size.**

**What a family must therefore be told, and this is the shippable sentence:** the extra bedroom is
not on the form. It has to be asked for in writing, to civic administration via the Housing Access
Centre, with documentation from a medical professional. Because the request is invisible on every
instrument, a household that never asks simply gets the smaller unit.

**⚠ And the decision is APPEALABLE, on a 10-business-day clock that starts the moment you are told.**
The FAQ, verbatim: *"You may request an internal review if you disagree with eligibility for
RGI/community housing, **size of unit**, priority category, amount of RGI payable, eligibility for
special needs housing. If you disagree with a decision, you are required to complete a **'Request
for Internal Review' form within 10 business days of receiving eligibility decision.** A 'Request
for Internal Review' decision will be processed within **10 business days** and you will be notified
in writing."* **"Size of unit" being on that list is independent proof that unit-size determinations
are made** — and the 10-business-day deadline is the kind of fact that decides an outcome. The form
is published as **Request for Final Review Form**,
`https://london.ca/sites/default/files/2023-04/Request%20for%20Final%20Review%20Form.pdf`, under
HDN 194 on the housing-providers page.

### Adjacent instrument found (do NOT let it be mistaken for the bedroom form)

**London & Middlesex Community Housing (LMCH)** — the local housing corporation and the largest
provider — publishes a **"Unit Modification Request Form – Medical" (Medical Mod Form 1.1)**:
`https://lmch.ca/sites/default/files/2026-02/MedicalMod-Form1.1.pdf` — **200, 409,016 B, 3 pages**,
posted `2026-02`. Its page (`https://lmch.ca/accessibility-lmch` — **200, 11,469 B**, Accessibility
Policy *"approved by the Board in November 2025"*) says verbatim: *"Tenants may request
modifications to their unit if they have documented medical or accessibility needs. Examples may
include: Grab bars · Ramps · Doorway adjustments · Other safety or mobility-related changes.
**Requests must be supported by a health care professional.**"* and — important, quoted —
*"Depending on the required modifications and the design of the building, **it may not always be
possible to complete modifications within a tenant's current unit. In some cases, relocation within
the LMCH portfolio or to another suitable unit may be required.**"* Submit to
**accessibility@lmch.ca · 519-434-2765 · 1299 Oxford St E Unit 5C5, London ON N5Y 4W5**.
⚠ **This is a MODIFICATION form, not a bedroom form**, and it is a **tenant** route (LMCH tenants),
not an **applicant** route. ⚠ **Honest limit:** the PDF's body prose is glyph-encoded and did not
extract; I read its **AcroForm field names** only, which do include *"Health Care Professionals Name
printed"*, *"Organization"*, *"Signature"*, *"Space for Physicians Stamp"* and seven checkboxes.
**A browser read of this PDF is an open item.**

### The two answers

| Question | **City of London family** | **Middlesex township family (all eight)** |
|---|---|---|
| Does the entitlement exist? | **Yes** | **Yes** — same service manager, same local rule |
| What are the grounds? | FAQ: extensive medical equipment · joint custody · part-time caregiver. HDN 278: significant additional space for medical purposes, plus open discretion | **Identical** |
| Who decides? | Civic administration, via the Housing Access Centre | **Identical** |
| Is there a form? | **No** | **No** |
| Is it published on your own municipality's website? | **Yes** — london.ca FAQ + HDN 278 | **⚠ NO.** `middlesex.ca`'s Housing Access Centre page carries **no occupancy-standard content, no unit-size content and no disability hook at all** (page loaded 2026-08-26, **200, 25,764 B**). A Middlesex family reading their own County's housing pages will never learn this exists. |
| Extra local help getting there | HAC only | **HAC plus** the County **Community Navigator, 519-930-1012 · communitynavigator@middlesex.ca** (ROT13-decoded from `data-mail-to`) |

**Never phrase this as "you're part of London."** The County's own words are the right frame:
*"The County of Middlesex works in partnership with the City of London to provide alternative
housing options."*

---

## CELL 2 — `housing_stability_fund` · **CANDIDATE — and it is TWO disjoint programs, not one**

This is where the City/County split is total. **A London family and a Middlesex family have
mutually exclusive access, by the programs' own eligibility words.**

### `cand_id` L-GRID-02a — Housing Stability Bank (CITY OF LONDON ONLY)

**Provider:** The Salvation Army **Centre of Hope**, **Housing Support Services**, *"in cooperation
with the City of London, London Hydro and Union Gas"* (flyer). *"formerly known as **The Rent
Bank**"* (Atlas London record).

**What it pays, verbatim from the first-party flyer:**
- **Rental Arrears** — *"Up to 2 month's rent for rental arrears, based on actual rent"*, **interest-free loan**, requires *"Have received an Eviction Notice"*.
- **Last Month's Rent** — *"Up to one month's rent … based on actual rent"*, interest-free loan.
- **First Month's Rent — ⭐ "(ODSP recipients only)"**. This is the disability hook and it is explicit: *"Up to one month's rent for first month's rent based on actual rent **(ODSP recipients only)**."*
- **Emergency Utility Assistance** — *"Up to a maximum of **$500 per utility or $600 for electrically heated homes**"*, as a **grant** *"(until grant funds are exhausted annually)"* or an interest-free loan; requires a disconnection notice, being the account holder, and *"Have made a minimum $50 payment in the previous 4 months"*.
- Also does **OESP** application help.

**General eligibility, verbatim:** *"Meet the income requirements (Low Income Measure) · Are
employed or receiving a regular source of income (i.e. **OW, ODSP**, CPP, or a pension) · Have
repaid your previous loan(s) · Attend an eligibility appointment."* **Frequency cap:** *"A loan …
can be accessed every **24 months** … and a LEAP grant … every **12 months**."*

**⚠ DATED FACT, phrased to survive its date.** The two rental application portals were **closed on
2026-08-26**, each carrying: *"Please note that all funds for this month have been exhausted and HSB
is no longer accepting new rental assistance application. Please check back early next month for
updated application availability."* **Do not write "the rental loan has ended."** Write: **the
rental-arrears and last-month's-rent loans run on a monthly allocation that regularly runs out
mid-month; when it is exhausted the online application closes and reopens early the following
month.** The independent Atlas London record says the same thing prospectively —
*"availability of rental assistance on a **monthly** basis dependent on funding, check early in the
month for updated application availability"* — which is the phrasing to ship. The **Emergency
Utility Assistance** form was **open** on the same date.

**Six tests**
1. **Entity** — org domain `centreofhope.ca` **plus** a governmental listing: the **City of
   London's** own community-supports page names it verbatim — *"**Housing Stability Bank**: A
   financial assistance program led by the Salvation Army Centre of Hope that helps low-income
   Londoners secure or maintain housing."* Charitable number published first-party:
   **10795 1618 RR0513**. **PASS.**
2. **URLs (2026-08-26)** — parent `https://centreofhope.ca/housing-stability-bank/` **200, 12,911 B**;
   flyer `…/uploads/2023/05/Housing-Stability-Bank-Eng-flyer-april-1-2023.pdf` **200, 208,388 B, 2 pages**;
   appeal `…/uploads/2026/05/HSB-Appeal-process-2026.pdf` **200, 167,432 B**;
   `https://centreofhope.ca/hsb-rental-arrears/` **200, 11,565 B (closed notice)**;
   `https://centreofhope.ca/hsb-lmr/` **200, 11,574 B (closed notice)**;
   `https://centreofhope.ca/hsb-emergency-utility-assistance/` **200, 25,966 B (live form)**;
   City parent `https://london.ca/living-london/community-services/homeless-prevention-housing/community-supports-services` **200, 39,161 B**, *Last modified: Monday, March 23, 2026*. **PASS.**
3. **Catchment** — **City of London only, in three independent statements.** Flyer: *"low income
   **Londoners**"* and, on rental assistance, *"Are **moving within the City of London**."* Atlas
   London: *"Applicants must **reside in London**"*, **Area(s) Served: London**. And structurally:
   the live utility form's provider dropdown is **London Hydro · Union Gas/Enbridge · Wyse Metering
   · Enercare Connections** — **Hydro One and Entegrus, which serve the Middlesex townships, are not
   options.** **PASS — and it is a NO for all eight Middlesex municipalities.**
4. **In-population** — first month's rent is **ODSP-only**; general eligibility names ODSP as a
   qualifying income; the live utility application collects **"OW/ODSP Case Worker"** and
   **"OW/ODSP Member ID"** and has budget lines for **ODSP** and **Medical Expenses**. **PASS.**
5. **Contact — ⚠ read the labels, there are four numbers and two emails in circulation:**
   - **Intake/appointments: (519) 964-3663 ext. 300** (flyer + Atlas), **londonhsb@salvationarmy.ca** (flyer) / **londoncoh.hsb@salvationarmy.ca** (Atlas). Walk-in **281 Wellington St, London ON N6B 2L4**, **Mon–Fri 8:00–4:00**.
   - **Appeals step 1: Housing Support Services Manager, 519-964-3663 ext. 310, hssmanager@salvationarmy.ca** — *not* the intake number.
   - **(519) 661-0343** is the **Centre of Hope switchboard** on the site header, and is what the Salvation Army Strathroy site publishes for London Hydro clients.
   - Named contact: **Melissa Jeffrey, Program Manager** (Atlas, updated 2026-04-17).
   **PASS, with the two-email discrepancy carried on the row rather than silently resolved.**
6. **Current operation** — Atlas London record **last updated 2026-04-17**; appeal document
   *"Revised October 2024"*; the City's page last modified **2026-03-23**; the utility form live and
   accepting submissions on 2026-08-26. **PASS.**
   ⚠ **The flyer is the stale artifact**: dated **April 1, 2023** and it still says **"Union Gas"**,
   a brand retired into Enbridge Gas in 2019. Quote its *amounts and eligibility* (corroborated by
   Atlas), not its *partner list*.

**Published appeal route — worth a row of its own and almost never published by a rent bank.**
Three steps, each with a clock: (1) Housing Support Services Manager, decision **within 7 business
days**, by phone and in writing; (2) written appeal to
**LondonCOH.ExecutiveDirector@salvationarmy.ca**, decision **within 15 business days**, and
*"Representatives will not include the Housing Support Services Manager"*; (3) written appeal to the
**Housing Support Services Appeal Committee, 281 Wellington Street, London ON N6B 2L4**, **within 15
business days** of step 2's response, decision within 15 business days and **final**. Appealable
denials: Rental Arrears · Last Month's / First Month's Rent · Emergency Utility Assistance.

### `cand_id` L-GRID-02b — Homelessness Prevention Program (HPP) — **COUNTY OF MIDDLESEX ONLY**

**Verbatim, County first-party:** *"Problems with hydro bills? Do you have an eviction notice? You
may be eligible for some help through the **Homelessness Prevention Program (HPP)**. This program is
sponsored by the Government of Ontario and **administered by the County of Middlesex**. HPP may be
available to **OW and ODSP recipients** as well as low-income residents of Middlesex County. To see
if you qualify … contact Middlesex County Human Services, at **519-930-1012** or email
**outreach@middlesex.ca** [ROT13-decoded]. **If you are already on OW or ODSP, please contact your
caseworker.**"*

**Two doors, and the second one matters:** a family already on ODSP is told to go to their
caseworker, not to the County line. A family not on assistance calls 519-930-1012.

**Catchment — mutually exclusive with the Housing Stability Bank.** Atlas London, *Eligibility –
Population(s) Served*: *"**Middlesex County residents only (excludes London residents)** with a low
income, and Ontario Works and Ontario Disability Support Program recipients."* **Area(s) Served:
Middlesex County.** All eight municipalities; **no** for a City of London family.

**⚠ What HPP does NOT publish, and the row must say so rather than imply amounts:** no dollar caps,
no covered-cost list beyond *"help with rent and utility payments"* (Atlas), no application form, no
frequency limit, no appeal route. Compared with the Housing Stability Bank's published figures this
is a genuinely thinner answer for a rural family, and that asymmetry is the honest finding.
**SHIP-THIN**; the caps are a phone question → `notes/phone_ledger.md`.

**URLs (2026-08-26):** `https://middlesex.ca/departments/human-services/housing-and-homelessness/homelessness-prevention-program-hpp` — **200, 25,467 B**. Landing `https://middlesex.ca/housing-and-homelessness` — **200, 21,561 B**. Directory `https://www.middlesex.ca/humanservices/communitysupports` — **200, 33,095 B**. Atlas `https://atlaslondon.ca/Services/Display/171030/Homelessness_Prevention_Program_HPP` — **200**, last updated **2025-12-24**.
⚠ **Two 404s to avoid** (both look plausible and both are dead): `…/departments/human-services/housing-and-homelessness` → **404, 20,870 B**, and `…/housing-and-homelessness/homelessness-prevention-program` (without `-hpp`) → **404, 24,327 B**. The **legacy** path the County's own directory prints,
`…/departments/social-services/community-homelessness-prevention-initiative-chpi`, **does still
resolve — 200, 22,014 B, serving the current HPP page** (verified, not assumed), so it is a stale
label rather than a dead link.

### The utility-arrears sub-answer, which is genuinely three different answers by where you live

Independently corroborated by a **thehealthline.ca-family** index (record ids **171030 / 15538 /
15529** — 5–6 digits, i.e. **NOT** the 8-digit 211 backend, so this is a real second witness, not
the same dataset under a different skin), and then confirmed on the operator's own site:

| Your utility | Who does the intake | Source |
|---|---|---|
| **London Hydro** | Salvation Army **Centre of Hope**, 519-661-0343 | Salvation Army Strathroy, first-party |
| **Entegrus** (Strathroy-Caradoc) | **Salvation Army Community and Family Services – Strathroy**, **271 Metcalfe St E, Strathroy ON N7G 1P9 · 519-245-5398**, by appointment | own site + Atlas |
| **Hydro One / Enbridge Gas** (most Middlesex townships) | **The United Way, 1-855-487-5327** | Salvation Army Strathroy, first-party |

Strathroy's own words: *"**Due to contractual arrangements we are only able to offer LEAP assistance
to Entegrus customers.**"* Its **Area(s) Served is Strathroy-Caradoc**, not the County — so do not
promote it to a county-wide door. Own-site leg done: `https://www.sarmystrathroy.com/utility-assistance`
— **200, 140,068 B**. ⚠ Its footer reads *"© 2023"*; the Atlas record was updated **2026-06-07** and
carries the same text, so treat the page as current on content and the copyright line as unmaintained.
⚠ The Centre of Hope's own Atlas record adds one more split: *"Emergency Utility Assistance – **Gas**:
Call **United Way of Greater Simcoe at 1-855-487-5327** for intake"* — i.e. even inside London, the
**gas** stream is not handled by the Centre of Hope.

### Verified absence, at its grain

**Claim: there is no municipal rent-bank-style fund in Middlesex County beyond HPP, and no
County-run last-month's-rent or moving-cost fund.**
**Method (not fetch-only):** enumerated `middlesex.ca`'s **full XML sitemap — 1,568 URLs** — and
grepped it for `housing|homeless|rent|hpp|human-services`, yielding **five** housing pages; loaded
and read every one (HPP, Urgent & Immediate Assistance, Housing Access Centre, the housing landing,
Ontario Renovates / Home Ownership) **plus** the unlinked `humanservices/communitysupports`
directory in full, including its *"Affordable Housing Resources & Supports"* and *"Financial
Supports / Social Assistance"* sections. Then cross-checked against an **independent** healthline
index's whole *"Financial Assistance for Rent and Utilities"* category for this area, which returns
**exactly three** records: HPP, the Housing Stability Bank, and Strathroy LEAP.
**Grain:** the County's own web estate + one independent regional index. Nothing County-run beyond
HPP. **A web search surfaced a "Housing Stability Financial Assistance (HSFA) Program" — it is NOT
a London/Middlesex program and could not be corroborated on either municipality's estate or in the
regional index. Do not carry it.**
⚠ **Not an absence of help:** Ontario Renovates (City-administered for both tiers), Home Ownership
Down Payment Assistance, OESP and provincial LEAP all operate here and are already pool/Layer 1
material.

### The two answers

| Question | **City of London family** | **Middlesex township family** |
|---|---|---|
| Fund name | **Housing Stability Bank** (formerly The Rent Bank) | **Homelessness Prevention Program (HPP)** |
| Run by | Salvation Army Centre of Hope, with the City | **County of Middlesex** Human Services |
| Are you eligible for the other one? | **No** — HPP *"excludes London residents"* | **No** — HSB requires you *"reside in London"* |
| Rent arrears | up to **2 months**, interest-free **loan**, eviction notice required | *"help with rent"*, **amount unpublished** |
| Last month's rent | up to **1 month**, loan, must be moving **within London** | not published |
| First month's rent | up to 1 month — **ODSP recipients only** | not published |
| Utility arrears | grant (till annual funds exhausted) or loan, **$500 / $600 electric-heat**; $50-payment-in-4-months rule | *"help with … utility payments"*, unpublished; plus Entegrus→SA Strathroy, Hydro One/Enbridge→United Way 1-855-487-5327 |
| How to apply | online forms + **519-964-3663 x300** + walk-in 281 Wellington | **519-930-1012 / outreach@middlesex.ca**, **or your caseworker if already on OW/ODSP** |
| Appeal | **published 3-step, 7/15/15 business days** | none published |
| Availability | **monthly allocation; rental streams close when the month's funds run out** | not stated |

**Nine of nine answers differ.**

---

## CELL 3 — `cohb_local_admin` · **CANDIDATE — and the brief's warning is CONFIRMED on both sides**

**⚠ COHB IN LONDON AND IN MIDDLESEX IS REFERRAL-ONLY. A row that reads like an applyable benefit is
a defect. Both service-manager pages say so in their own words, and I am quoting both.**

**City of London** (`…/homeless-prevention-housing/canada-ontario-housing-benefit-cohb` — **200,
38,783 B**, *Last modified: **Wednesday, August 19, 2026***), under the heading *"Can I apply for
COHB?"*:
> "In London, COHB is a **referral-based program and is not open for direct applications from the
> public**. **Households cannot apply directly or ask the City of London to refer them** for the
> benefit. Participating community agencies identify households for referral … If a participating
> community agency identifies you for a possible COHB referral, **the agency will contact you
> directly**."

**County of Middlesex** (`https://www.middlesex.ca/node/2328` — **200, 25,381 B**), same heading:
> "In Middlesex County, the COHB application process is **referral-based and not open to the general
> public. Households cannot apply directly** for a COHB benefit. Eligible households who live in
> **Middlesex County (excluding City of London residents)** are identified by **Middlesex County
> Human Services** in collaboration with local community agencies … If you are identified as
> eligible for COHB, **Middlesex County Community Navigator team or a participating community agency
> will contact you directly**."

**⚠ AND HERE IS THE ONE DIFFERENCE THAT CHANGES WHAT A FAMILY DOES.** London tells you there is
**no door** — you cannot even ask the City. Middlesex publishes **a door to the referring body
itself**, verbatim:
> "Those who live in Middlesex County (excluding City of London residents) experiencing homelessness
> or at risk of homelessness **can contact the Middlesex County's Community Navigator team to
> complete an intake assessment and explore available supports and services. Through the Community
> Navigators, households may be assessed and considered for other available resources and programs
> based on eligibility, need, and availability.** Reach out to the Community Navigator team by phone
> at **519-930-1012**, via email at communitynavigator@middlesex.ca."

**So: a Middlesex family has one number to call that can put them in front of the referral decision.
A London family does not — they can only be found by an agency they are already working with.** The
actionable London advice is therefore *"make sure the agency already supporting you knows you want
to be considered"*, and the City names the sectors those agencies come from: *"community housing,
homelessness, Indigenous, newcomer, youth, **disability**, senior-serving, and violence prevention
programs."*

**The disability hook is explicit on both pages** — *"Persons with disabilities"* is a named
provincial priority group — **and both pages immediately qualify it**, which the row must carry:
City — *"**Being part of a priority group does not guarantee** that a household will be referred for
or receive a COHB benefit"*; County — *"The Middlesex County receives a limited number of COHB
benefits each year … **being part of a priority group does not guarantee access**."*

### Six tests

1. **Entity** — City of London Housing Stability Services and County of Middlesex Human Services;
   final eligibility decided by the **Ontario Ministry of Finance**. Governmental throughout.
   **PASS.**
2. **URLs, each loaded separately (2026-08-26)** — City COHB page **200, 38,783 B**; its parent
   `…/homeless-prevention-housing` **200, 38,567 B** (COHB is a tile on it); County COHB page
   `https://www.middlesex.ca/node/2328` **200, 25,381 B**; the County directory that links it,
   `https://www.middlesex.ca/humanservices/communitysupports` **200, 33,095 B**. **PASS.**
   ⚠ **The County's COHB page is still effectively unlinked from its housing tree** — it is reachable
   from `/humanservices/communitysupports` and from the sitemap, **not** from the Human Services
   sidebar (whose five children are Children's Services, Discretionary Benefits, Employment Supports,
   Housing and Homelessness, Ontario Works). A navigation-tree sweep misses it. This confirms the
   structural lesson already recorded in `03_cmsm.md`, and it is now **two** sweeps in a row.
3. **Catchment** — City page: households *"in the City of London, Middlesex Centre and Thames
   Centre"* for the income table. County page: *"Middlesex County (excluding City of London
   residents)"*. Together the nine municipalities are covered with no gap and no overlap. **PASS.**
   ⚠ **Unresolved anomaly, recorded rather than smoothed over:** the City's income-limit table is
   captioned for **"City of London, Middlesex Centre and Thames Centre"** — the three municipalities
   in the London CMA — while the County's table is captioned **"Middlesex County"**. **The five
   dollar figures are identical on both pages**, so nothing turns on it today, but the captions are
   not consistent and a future rate change could diverge. Do not assert a single province-wide
   caption.
4. **In-population** — *"Persons with disabilities"* named as a priority group on both; and the
   eligibility rules interact directly with ODSP: *"The household must not already receive
   Rent-Geared-to-Income assistance or another housing benefit, **except for the shelter portion of
   Ontario Works or Ontario Disability Support Program benefits**"*, and *"For households receiving
   social assistance, COHB generally pays the difference between the household's shelter allowance
   and its rent and utility costs."* **PASS.**
5. **Contact** — **City:** COHB@london.ca (first/last month's rent top-up for current recipients);
   Housing Stability Services, 355 Wellington St Suite 248, 519-661-4663. **County:** Community
   Navigator team, **519-930-1012 · communitynavigator@middlesex.ca**. **Both, after approval:**
   Ministry of Finance **1-888-544-5101**, TTY **1-800-263-7776**. **PASS.**
   ⚠ **The County publishes THREE different numbers for the Community Navigator across three of its
   own pages** — **519-930-1012** (HPP, COHB, HAC, Urgent), **519-434-7321 ext. 4030** (Urgent &
   Immediate Assistance, "non-urgent") and **519-245-8237 ext. 4030** (the community-supports
   directory's Housing Access Centre entry). Ship **519-930-1012**: it is the number on the most
   pages, on the dedicated COHB page, and on the HAC page. Record the other two rather than
   deleting them.
6. **Current operation** — City page *Last modified 2026-08-19* (seven days before this run); County
   page carries the same restructured content, evidently from the same 2026 rewrite. **PASS.**

### Dated facts, phrased to survive their dates

- **"COHB is currently funded until 2029. There is no guarantee that funding will continue after
  that date."** (both pages, verbatim). Ship as *"funding is committed through 2029, with no
  commitment beyond it"* — **not** as "ends in 2029".
- **Processing:** *"applications are typically processed within six to eight weeks"* by the Ministry
  of Finance — a standing service level, not a dated event.
- **Annual renewal:** *"Annual renewal packages are issued each spring and must be completed by the
  deadline identified by the Province."* Ship as a recurring obligation; **the failure mode is the
  fact worth carrying** — *"Households that do not complete their annual renewal requirements may
  lose eligibility for the program and **may not be eligible for reinstatement**."*
- **The trade-off nobody is told about until they accept:** *"The household must **agree to be
  removed from the Community Housing Waitlist** if a COHB benefit is accepted."* Both pages.
  For a family that has already waited years on a list the City itself describes as *"several
  years… some households may wait longer than 10 years"*, that is the decision, and it belongs on
  the row.

### The two answers

| Question | **City of London family** | **Middlesex township family** |
|---|---|---|
| Can you apply? | **No** — referral only, *"cannot apply directly **or ask the City of London to refer them**"* | **No** — referral only |
| Who can identify you? | **Participating community agencies only** | **Middlesex County Human Services / Community Navigator team**, with local agencies |
| Is there a number you can call to get in front of it? | **⚠ No** | **⚠ Yes — 519-930-1012**, for an intake assessment |
| Contact | COHB@london.ca (existing recipients, first/last month's rent) | communitynavigator@middlesex.ca · 519-930-1012 |
| Income limits | $41,500 / $56,000 / $65,500 / $71,000 / $83,500 (bachelor→4br+) | **Same five figures**, different caption |
| After approval | Ministry of Finance, 1-888-544-5101 | **Same** |

**Three of six answers differ.**

---

## Rollup

- **Cells delivered:** 3 candidates, 0 cell-level absences. **Two sub-absences verified** (no
  published additional-bedroom form anywhere in London/Middlesex; no County rent-bank beyond HPP).
- **City vs County:** **21 answers checked, 14 differ (67%)** — consistent with the addendum's
  measured 59–61%. Cell 1: 2 of 6. Cell 2: **9 of 9** (disjoint programs). Cell 3: 3 of 6.
- **Corroboration check:** the one index used (`atlaslondon.ca`) carries **5–6-digit record ids**
  (171030 / 15538 / 15529) and a `SouthWesthealthline.ca` footer — the **healthline** family, not
  the 8-digit **211** backend. It is a genuine second witness. **No 211 endpoint was crawled.**
- **Open items for a verifier:** (i) browser-read `lmch.ca` MedicalMod-Form1.1 (glyph-encoded);
  (ii) one call to HAC, 519-661-4663, to get the additional-bedroom request in writing and confirm
  whether a form exists internally; (iii) HPP dollar caps → `notes/phone_ledger.md`; (iv) confirm
  whether HAC's current number is 519-661-4663 or 519-661-0861.
