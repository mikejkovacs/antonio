# Verifier V1 — York Region regional / CMSM cluster (W0 Part 2)

**Verified live 2026-08-20.** Every URL status below is today's status, loaded by me, not the
sweep's. Where a fact moved, the move is stated, not smoothed over. No files under `data/` were
edited.

Scope: 26 candidates — Y001 Y007 Y010 Y011 Y078 Y079 Y134 Y151 Y153 Y154 Y155 Y156 Y157 Y162
Y164 Y167 Y168 Y169 Y172 Y173 Y174 Y186 Y187 Y188 Y189 Y351.

*(This file is written incrementally. Sections are appended as each item closes.)*

**Second batch added the same day: 11 further rows** — Y414 Y395 Y412 · Y401 Y402 Y403 Y411 ·
Y415 Y416 Y417 Y418 Y419. **37 rows verified in total.** The two batches are reported separately so
their movement rates stay distinguishable; both summaries are below, at the end of each batch.

## Verdict summary — at a glance

| | batch 1 (26) | batch 2 (11) |
|---|---|---|
| BUILD-PROGRAM | 10 (+1 thin) | 3 |
| BUILD-PROGRAM (+ provider row) | 4 | — |
| BUILD-PROVIDER | 4 | 1 |
| BUILD (routing knowledge / depth fact) | — | 2 |
| DEPTH-EDIT | 5 | 1 |
| ABSENCE — confirmed | — | 5 |
| REJECT | 2 | — |
| PHONE | 1 | — |
| **moved** | **17 / 26 = 65%** | **9 / 11 = 82%** |

**Registry-currency NV recovery: batch 1 — 2 of 3 fully (Y078, Y189) + Y169 as a DEPTH-EDIT;
batch 2 — 4 of 4 (Y401, Y402, Y403, Y411).**

**The single thing the build must not get wrong in this cluster:** *first-party* is not
*current*. York links **three** first-party documents as live guidance whose contents are of
three different vintages — a **2014** Job Search Handbook that still offers a benefit **ended
2025-03-01**, a **2014** vision fee schedule inside a **2016** PDF, and **2021–22** Housing with
Supports standards carrying the unpublished **$10,000** asset limit. **Date every York fact to its
own document, and never ship a York PDF's contents as a block.**

---
## Method notes established today (they change how York evidence is read)

1. **`york.ca` returns `Last-Modified: <now>` on every HTML page.** Checked 2026-08-20 09:0x EDT:
   `/health/dental/dental-care-clinics-children` → `Last-Modified: Thu, 20 Aug 2026 12:56:51 GMT`;
   `/health/dental/dental-screening` → `12:57:34 GMT`. The header is the fetch time, not the edit
   time. **No york.ca HTML page can supply a currency date from its headers.** York currency must
   come from the `/media/` PDFs, whose `/CreationDate` and `/ModDate` are real.
2. **The MCCSS office locator is ALIVE and has an undocumented JSON-ish endpoint.** The sweep
   recorded `officelocator.mcss.gov.on.ca` as a TLS failure ("unable to verify the first
   certificate"). Today it loads: `https://www.ontario.ca/page/social-assistance-office-locations/`
   **302s to `http://www.officelocator.mcss.gov.on.ca/`**, and the page's own JS calls
   `connector.aspx?lang=en_CA&q=<postal code>`. That endpoint returns the OW office, the ODSP
   office, the ACSD office and any First Nation delivery site for the address, **first-party, from
   the ministry**. It settled two of my three NV items and produced facts no other modality had.
   **This belongs in the runbook.**
3. **`york.ca/media/<id>/download` + curl browser-UA + pypdf works exactly as the brief says** —
   4 of 4 attempts, 200 `application/pdf`, all with usable `/CreationDate` metadata.

---

## 1. `public_health_dental` — the Sutton question, RESOLVED IN FAVOUR OF C3-1

### ⚠ THE BINDING CONFLICT IN THE BRIEF: I resolve it for **critic #3 (C3-1)**, against C2-1.

I re-fetched the PDF myself today. It is not merely "a Region publication" — it is **better dated
than anything else in this cluster**:

```
curl -L -A "<Chrome UA>" https://www.york.ca/media/97741/download
  -> HTTP 200, application/pdf, 4,266,435 bytes, 4 pages
pypdf metadata:
  /Author       York Region
  /Title        Oral Health for Babies and Children Fact Sheet
  /CreationDate D:20260415142357-04'00'   (2026-04-15)
  /ModDate      D:20260512104223-04'00'   (2026-05-12)
  page 4 footer: 26-PH2-060
```

Page 4, verbatim, under **WHERE TO GET HELP**:

> "If you think your child has a cavity, go to the dentist.
> If you cannot afford to take your child to the dentist, make a screening appointment for your
> child at a York Region Public Health dental clinic.
> **Clinic locations include Markham, Newmarket, Richmond Hill, Sutton and Vaughan.**
> Your child may qualify to receive dental treatment at no cost through the Healthy Smiles Ontario
> (HSO) program, if you meet financial eligibility criteria and they are 17 years of age or under.
> For more information, to make an appointment at a York Region Public Health dental clinic, or to
> apply online for the HSO program, visit york.ca/Dental
> To speak directly with a dental professional from the York Region Public Health Dental Program,
> call **1-877-464-9675 ext. 74388**"

**C3-1 confirms, and it confirms harder than C3 claimed.** The document is a **children's** fact
sheet end to end; the Sutton sentence sits inside a paragraph whose subject is *"your child"* and is
immediately followed by the 0–17 HSO gate. So the fact C2-1 said had only a registry leg — *does the
Sutton clinic serve children 0–17?* — now has a **first-party leg, authored by York Region, created
2026-04-15 and last modified 2026-05-12**, four months old. That is inside any trust window.

**→ C2-1 is broken. The phone item downgrades from OPEN to an optional availability confirm.**

### The york.ca web-estate inconsistency is REAL and still live — carry it in the row

`https://www.york.ca/health/dental/dental-care-clinics-children` — **200 LOADED-OK today**
(`/health/dental/preventive-dental-clinics` **301s to it**; they are one page, which is why two
finders "loaded two pages" and got one). Verbatim from that page today:

> "If you would like to bring your child in for a dental screening call 1-877-464-9675 x74388 to
> book an appointment in **one of our five dental clinics**."

and its Locations block lists **four**, in this order: **Newmarket** 17150 Yonge Street ·
**Richmond Hill** 50 High Tech Road · **Markham** 4261 Highway 7 East · **Vaughan** 9060 Jane Street.
**Sutton appears nowhere on the page.** Hours: *"open Monday to Friday from 8:30 a.m. to 4:30 p.m."*

Also live and quotable on that page today:
> "They are 17 years of age or younger" / "The cost of dental services is difficult to pay"
> "Parental consent and a medical history are needed. Youth who come to a dental clinic without a
> parent have to complete a medical history and may be able to consent for themselves."

**The row must say: five clinics, and the Region's own web page lists only four — if you are in
Georgina, call before you drive.** That is the honest and the useful sentence.

---

## Y078 — York Region Public Health dental clinics — **BUILD-PROGRAM · RECOVERED NV → SHIP**

**Six tests**
1. **Entity** — York Region Community and Health Services (Public Health), Dental Program. Real,
   Region-operated, with named clinic facilities in the Region's own facility directory.
2. **URLs, loaded today (2026-08-20)**
   | URL | status | body |
   |---|---|---|
   | `york.ca/health/dental/dental-care-clinics-children` | **200 LOADED-OK** | full clinics page; "five" in prose, four in Locations |
   | `york.ca/health/dental/preventive-dental-clinics` | **301 → the above** | one page, not two |
   | `york.ca/health/dental/dental-screening` | **200 LOADED-OK** | screening page |
   | `york.ca/media/97741/download` | **200 application/pdf, 4,266,435 B, 4 pp** | the 26-PH2-060 fact sheet quoted above |
   | `york.ca/health/dental/information-...-professionals-and-educators` | **200 LOADED-OK** | the professionals page (see Y010) |
3. **Catchment** — expressed as residency + affordability, not residency alone:
   *"children from families in York Region who find the cost of dental services difficult to pay"*.
   Clinic **locations** are five (Markham, Newmarket, Richmond Hill, Sutton, Vaughan) but the
   catchment is the whole Region — a Georgina family is not excluded by the four-site list.
4. **In-population match** — *"Children 17 years of age or younger"* + *"The cost of dental services
   is difficult to pay"*. **The disability hook is the ACSD/ODSP auto-enrolment into Healthy Smiles
   Ontario**, not the clinic gate — carry it that way, exactly as the sweep's third finder said.
   Age band 0–17 is wholly inside V1's ≤65.
5. **Contact** — **1-877-464-9675 ext. 74388**, Mon–Fri 8:30–4:30 · Health Connection
   1-800-361-5653 · TTY 1-866-512-6228.
6. **Currency — FIRST-PARTY AND DATED: the 26-PH2-060 fact sheet, created 2026-04-15, modified
   2026-05-12, authored by York Region.** This is what the row was missing. The registry dates
   (211central "Last Updated On November 24, 2025") stay as **existence + catchment** corroboration
   only, per the standing rule.

**Verdict: BUILD-PROGRAM.** The NV mark was correct when made and is now discharged.
**⚠ The one thing the build must not do:** merge this with Y010. Public-health dental in York is
**two different shapes of answer** — a *clinic network for children 0–17*, and a *benefit paid
through private dentists for adults 18+*. Sending an adult to a clinic address is sending them to a
door that does not open for them.

---
## Y010 — York Region Ontario Works Adult Dental Program — **BUILD-PROGRAM**

**Six tests**
1. **Entity** — York Region Community and Health Services, Social Services; a Region-administered
   **benefit**, adjudicated by **Accerta** (policy code **YOR**, BIN **311140**) and delivered by
   private dental practitioners. Not a clinic.
2. **URLs, loaded today (2026-08-20)**
   | URL | status | body |
   |---|---|---|
   | `york.ca/media/83246/download?attachment=` | **200 application/pdf, 478,390 B, 15 pp** | the Handbook. **pypdf `/Title` "York Region Ontario Works Adult Dental Program Handbook"; `/Author` York Region; `/CreationDate` 2025-11-28; `/ModDate` 2025-12-03**; p.1 reads **"December 2025"** |
   | `york.ca/health/dental/information-...-professionals-and-educators` | **200 LOADED-OK** | the open-door sentence + the whole CDCP coordination block, live |
   | `york.ca/support/ontario-works/financial-assistance-and-other-benefits` | **200 LOADED-OK** | client-facing menu (see the ⚠ below) |
   **⚠ WebFetch is useless here** — the handbook is `application/pdf`; only curl + browser-UA + pypdf
   reaches it. Confirmed again today.
3. **Catchment** — York Region, expressed by *delivery agency*, not residency: the program is the
   Region's OW dental benefit, and non-recipients qualify on **low income + CDCP status**, not on a
   separate residency test.
4. **In-population match — ⭐ THE OPEN DOOR IS STILL LIVE AND STILL QUOTABLE, TODAY.**
   York, from the professionals page loaded 2026-08-20, verbatim:
   > "**Low income residents not receiving social assistance who are ineligible or waiting to be
   > deemed eligible for CDCP may apply for coverage through the York Region Ontario Works Adult
   > Dental Program.**"

   (⚠ the pool transcribed *"Low-income"* with a hyphen; the live sentence has **no hyphen**. Quote
   it as published.) The Handbook carries the same sentence hyphenated at p.97 of the extract.
   Against Toronto, verified in the Toronto V1 file: *"Discretionary benefits **can only be granted
   to** persons in receipt of OW or Ontario Disability Support Program."*
   **The inversion is real and it holds today.** Covered populations, verbatim from the Handbook:
   *"Ontario Works adult participants (18 and over) • Ontario Disability Support Program (ODSP)
   dependent adults (18 and over) • Eligible non-Social Assistance recipients (Non-SARS)"*.
   Ages **18–64** (0–17 → Healthy Smiles Ontario; 65+ → Ontario Seniors Dental Care Program) —
   the 18–64 band is wholly inside V1.
5. **Contact** — **Access York 1-877-464-9675** (approval letters and denture authorization
   numbers). Accerta 416-363-3377 / 1-877-258-2658 is a **provider** line, not a family line —
   the build must not publish it as a family contact.
6. **Currency** — **first-party and dated: the Handbook, December 2025, `/ModDate` 2025-12-03.**
   Eight months old, inside the window.

**The operational layer no public page carries (all verbatim from the Handbook, re-extracted today)**
- ⏰ **"Please note treatment must begin within 60 days of the date of the approval letter."**
  (appears twice — once for ODSP dependent adults, once for Non-SARS).
- **"The replacement of dentures is authorized through this program once every five years, if
  required."** Prior approval is required to replace early.
- Lab caps **$250** per new denture · **$150** repairs/relines/rebase · **$30** polishing.
- **"Balance billing is not permitted for services covered under York Region's fee schedules"** —
  live on the professionals page today as well as in the Handbook.
- ⚠ **The exclusion that matters most to our population**, verbatim from the Handbook's exclusion
  list: **"Anaesthesia services (General Anaesthetics, Deep Sedation or IV Sedation) (92232 – 92238…)"**
  — **not covered.** For many people with a developmental disability, sedation is the only route to
  treatment; the answer must say this out loud rather than let a family discover it in the chair.
- The **Dental Special Care Plan** is *"limited to Ontario Disability Support Program (ODSP) and
  Assistance for Children with Severe Disabilities (ACSD) clients"* — a genuinely disability-gated
  sub-benefit.

**⚠ A structural finding the sweep did not have.** York's **client-facing** OW benefits page
(`/support/ontario-works/financial-assistance-and-other-benefits`, **200 today**) lists the whole
"Other Benefits" menu as **four items**: *"Dental care · Vision care · Special diet allowance ·
Breast Pump Discretionary Benefit Program"*. **Funerals, vision fee caps, employment-related
expenses and the whole handbook layer are not on it.** So in York, as in Toronto, the family-facing
page is a fraction of the real menu — and in York the eligibility prose lives on a **page written
for dentists**. The build should carry the handbook facts on the row, because nothing a family can
find will tell them.

**Verdict: BUILD-PROGRAM.**

---

## Y011 — CDCP is primary payor, York OW Adult Dental is always secondary — **BUILD-PROGRAM (interaction row)**

**Six tests** — 1. entity/2. URLs/5. contact/6. currency as Y010. **This one improved:** the rule is
no longer PDF-only. It is now **live HTML on the professionals page, loaded 2026-08-20**, verbatim:

> "If a client has dental benefits under the Canadian Dental Care Plan (CDCP), claims must always be
> submitted to that plan (the primary payor) first. **The York Region OW Adult Dental Program is
> always the secondary payor to the CDCP.**"
> "If a claim is submitted for a procedure code not listed in fee schedules for the York Region OW
> Adult Dental Program, no payment will be made, **regardless of coverage under the CDCP**."
> "**Balance billing between the CDCP and the York Region OW Adult Dental Program is not permitted
> and clients must not be charged for any remaining balances.**"
> "The York Region OW Adult Dental Program will also be second payor for dentures when clients are
> covered through CDCP. Eligible OW and ODSP clients must obtain approval from the York Region OW
> Adult Dental Program **before** receiving denture treatment."

3. **Catchment** York Region. 4. **In-population** — a coordination rule, no eligibility prose of
its own; it inherits Y010's. **Verdict: BUILD-PROGRAM** as a `program_interaction` row.
⭐ The sentence a family most needs out of this: *"do not let the office bill you the difference —
that is not allowed."*

---

## Y134 — Housing with Supports — **BUILD-PROGRAM (+ provider rows)** · the count and the route both MOVED

### The count: **21 homes, counted by me on the Region's own page today. Not 22, not 24.**

`https://www.york.ca/support/housing/housing-supports` — **200 LOADED-OK 2026-08-20**. I counted
the Locations block mechanically (`Telephone:` occurrences = **21**, name blocks = **21**). By
municipality heading, exactly as the Region groups them:

| municipality | n | homes |
|---|---:|---|
| **Aurora** | 1 | Cobblestone Lodge Retirement Home |
| **East Gwillimbury** | 7 | Cedar Lane Residential · Country Living Retirement · MacDonald House Seniors · The Newmarket Residence · Queenview Residential · Valley View Rest Home · Westwood Manor |
| **Georgina** | 6 | Fairpark Manor · Halsey Lodge · Hilltop Manor · Pipe and Slipper · Sunnybrook Residential Care · Victoria House |
| **Newmarket** | 7 | Botsford Place · Brigitta's Residential · Brookside Lodge · Heritage Lodge York Region · Hillcrest Residential · Parkview Manor · Prospect House |
| **TOTAL** | **21** | |

**The Region publishes no number at all** — it publishes a list. So "22 homes" (dossier) and "24"
(a finder) are both transcription artefacts, and the correct row value is **21, as listed
2026-08-20**, with a note that the count is derived from the list and can move without notice.
**The northern skew is confirmed and is the geographic fact the answer needs: there is no
Housing with Supports home in Markham, Vaughan, Richmond Hill, King or Whitchurch-Stouffville.**
A family in Markham is placed 40–60 km from home.

### The intake contradiction — stated, not resolved (critic #2's S2-6 tie rule applied)

**Three different doors are published, and no single source names all three.**

| source | class | what it says, verbatim, loaded 2026-08-20 |
|---|---|---|
| `york.ca/support/housing/housing-supports` | **first-party (the funder)** | "**Contact the home you are interested in** and make an appointment to visit… When you choose a home, the home staff will contact York Region and set up an appointment for you." |
| `centralhealthline.ca/displayService.aspx?id=130787` (**Heritage Lodge**) | operator-maintained directory record | "Application submitted with **Community Homes for Opportunity (CHO)** either calling 905-686-0159 or complete Intake Assessment at cmha-yr.on.ca/get-support/community-homes-for-opportunity-16 **or directly to home**" |
| `centralhealthline.ca/displayService.aspx?id=130747` (**Halsey Lodge**) | operator-maintained directory record | Application: "**Hospitals and agencies**, valid Ontario Health Card, Social Insurance Number, Birth Certificate and if possible some history on individual" |

**I do not pick a side, and the row must not either.** Note the nuance the sweep flattened: Heritage's
record does **not** contradict the Region outright — it says CHO **or** directly to the home. Halsey's
record names neither the Region nor CHO, but hospitals and agencies. So the honest row sentence is:
*"Three doors are published — the home itself, CHO (905-686-0159) for the mental-health homes, and a
hospital or agency referral. Which one applies depends on the home. Call the home first and ask which
route it takes; if it says CHO, call CHO."* **Phone flag filed.**

### The eligibility rules that exist nowhere public — re-verified today

`https://york.ca/media/107186/download?attachment=` — **200, application/pdf, 1,062,886 B, 51 pp**,
curl + browser-UA + pypdf. **pypdf `/Author` "Kim, Susie", `/CreationDate` 2022-07-05,
`/ModDate` 2022-07-05; `/Title` is a blank template string ("THIS DOMICILIARY HOSTEL AGREEMENT MADE
this day of , 200")**; its appendix forms carry **EDOCS#9024697, December 2021**. Verbatim:

> "Applicants must meet the following eligibility criteria, as determined by the Region: • Be at
> least 18 years of age • Require supervision in activities of daily living • Not be eligible for
> long-term care • **Not have assets valued at greater than TEN THOUSAND DOLLARS ($10,000.00)** or
> exceed allowable asset limits under the Ontario Works Act or the Ontario Disability Support
> Program Act … • **Not have an income that is greater than the amount determined in accordance with
> the following formula: Per Diem Rate x Number of Days in Month + Personal Allowance = Resident
> Monthly Income Limit**"
> "They also must either: • Have a physical, and/or developmental disability, and/or mental health
> diagnosis, **documented by a medical doctor using the Medical Report (Appendix B-10)** … • Be a
> frail and/or elderly person"

The public page's *"Require financial help\*"* with its footnote *"This will be assessed by York
Region staff"* — **this document is what that footnote means, and a family with $10,001 in savings
is ineligible with nothing public saying so.** ⚠ Currency caveat the build must carry: the document
is **served 2022-07-05 with December 2021 appendices** — four years old. **Ship the $10,000 figure
with its date attached** ("the Region's 2021–22 standards say $10,000"), never as a bare current
number, and never ship a per-diem or personal-allowance dollar figure: **neither is published
anywhere**, and the income test is defined in terms of them.

### The accessibility fact that changes a placement

From CMHA YR-SS's CHO page (`cmha-yr.on.ca/get-support/community-homes-for-opportunity-16`,
**200 LOADED-OK 2026-08-20**), verbatim: *"**Ambulate independently; homes are not fully accessible
and cannot support wheelchairs.** Use of walkers will be assessed on a case-by-case basis"*, and
*"We ARE accepting referrals at this time."* **This sentence appears nowhere on york.ca.** Carry it.

**Verdict: BUILD-PROGRAM (+ provider rows for the 21 homes).** This is the
`residential_care_subsidy` evidence and it is a program, not an absence.

---
## Y164 — York's OW discretionary/mandatory special-supports layer — **BUILD-PROGRAM ×2 + one REJECT inside it**

This candidate is not one row. It is four things, and **one of them is dead.** Split it.

### 2a. Funerals, Burials and Cremations — **BUILD-PROGRAM**

**Six tests**
1. **Entity** — York Region OW, under the *Ontario Works Act*; regulated by the *Funeral, Burial and
   Cremation Services Act*, *Anatomy Act* and *Public Hospitals Act*.
2. **URL** — `york.ca/media/96421/download` (from `/resource/funerals-burials-and-cremations-policy`,
   302) — **200, application/pdf, 376,916 B, 11 pp**. **pypdf `/Author` York Region,
   `/Title` "Funerals, burials and creamations handbook" (the Region's own typo — reproduce it in
   the source citation, not in copy), `/CreationDate` 2025-05-19, `/ModDate` 2025-05-27**;
   p.1 reads **"MAY 2025"**.
3. **Catchment** — York Region, and expressed by *place of death and residency*, not by benefit
   receipt: *"deceased York Region residents"*.
4. **In-population match — the second open door, verbatim:**
   > "This benefit is available for those who pass away while receiving assistance from Ontario
   > Works (OW), Ontario Disability Support Program (ODSP) or/and **Assistance for Children with
   > Severe Disabilities (ACSD)**, as well as for **deceased York Region residents who do not have
   > enough money in their estate to cover funeral expenses** and are determined eligible."
5. **Contact** — Access York **1-877-464-9675**, *before signing anything*.
6. **Currency** — first-party, May 2025. **15 months old** — flag it; dollar figures may have moved.

**⏰ The two traps, both verbatim and both confirmed today**
> "The service provider **should not agree to a contract or provide service before advising the next
> of kin to contact York Region**. York Region will not assist with the cost if a contract has been
> signed or service has been provided prior to approval."
> "York Region is entitled to **recover any money paid** for funeral services from assets/income of
> the deceased person. For example, bank accounts, **Canada Pension Death Benefit** or Life Insurance."

**⭐ A THIRD trap nobody in the sweep captured, and it is the same shape:**
> "York Region **will not assume financial responsibility when another source of funding such as
> Last Post Fund, Veterans Affairs, etc. has been determined**."
A veteran's family that goes to the Last Post Fund first has, by that act, taken York off the hook.

Also verbatim and worth carrying: assessment **"within 24 business hours"**; the exceptional-
circumstances window — *"York Region may consider assisting with the cost of the funeral up to 15
days after the service (i.e., the deceased passed away and required a weekend burial for religious
observances)"*; **MAID is covered** — *"York Region may also assist with the cost of pre-arranged
funeral services for Medical Assistance in Dying (MAID) customers if they meet the eligibility
requirements"*; **BAO Consumer Protection Fee $30**, raised on **2023-07-01**; rates **Funeral up to
$4,270**, child **5–10 $2,120 · 3–4 $1,505 · 1–2 $1,095 · 1–11 months $720 · stillborn $170**;
transport **$1.20/km beyond 40 km**; oversize casket up to **$100**.

### 2b. Vision Care Fee Schedule — **BUILD-PROGRAM, but the CURRENCY CLAIM IS WRONG and must be corrected**

`york.ca/media/108786/download` (from `/resource/vision-care-fee-schedule-0`, 302) — **200,
application/pdf, 352,659 B, 3 pp**. Every dollar figure the sweep transcribed is confirmed
(frame $42.20 · case $2.00 · SV CR39 $68.50 · PALs 1.67 $461.00 · new lenses and frames every 3
years · the 0.5-diopter early-replacement test · *"Children may receive new lenses anytime there is
a change in prescription"*).

**⚠ MOVED — the sweep called this current. It is not.** pypdf metadata: `/Author` **Regional
Municipality of York**, `/Creator` **Microsoft® Word 2010**, `/CreationDate` **2016-01-19**,
`/ModDate` **2016-01-27**. Its own heading reads **"MCSS VISION CARE FEE SCHEDULE CODES/RATES
(2014)"** and its footer reads **"Ministry of Community and Social Services Vision Care Fee Schedule
2014"** — *MCSS*, the ministry's pre-2018 name. The sweep's currency line — *"the vision fee schedule
is currently published in the Region's live Ontario Works Resources index"* — is true of the **link**
and false of the **document**. **Ship the caps as "the 2014 ministry maximums, which York still
publishes as its schedule", never as bare current dollars.** Phone item filed.

Also upheld: the sweep's own internal disagreement resolves **against** classification. The document
says only *"The Ontario Works (OW) Vision Care Benefit provides assistance to eligible individuals"*.
**Do not label vision care mandatory or discretionary — York does not.**

### 2c. The appealability split — **BUILD-PROGRAM (carry as prose on both benefit rows)**

`york.ca/support/ontario-works/appealing-decisions` — **200 LOADED-OK 2026-08-20**, verbatim:
> "You have **30 days** from the day the eligibility decision was made to file a request for an
> internal review. A Notice of Decision letter will be mailed to you within 30 days."
> "If you disagree with the internal review decision you may file an appeal with the Social Benefits
> Tribunal. **You cannot appeal an eligibility decision for a benefit that is discretionary.**"

This is the sentence that tells a family when fighting is worth it. It is live and quotable today.

### 2d. ⚠ **THE FULL-TIME EMPLOYMENT BENEFIT — `REJECT`. DO NOT SHIP IT. (C-16-6 CONFIRMED LIVE)**

I re-ran the whole chain today and every link holds:
- **The provincial rule.** `ontario.ca/document/ontario-works-policy-directives/74-employment-and-participation-benefits`
  — **200 LOADED-OK**, page header **"April 2026"**, verbatim: **"The Full-Time Employment Benefit
  (FTEB) is not available in the IES sites."** What replaced it, same page: the **OEEAAB /
  Participation Benefit — "up to $253 in a 12-month period"** (FTEB was up to **$500**, and only in
  non-IES sites).
  ⚠ Note the URL: the corrections file's `…/71-financial-eligibility` and
  `…/74-employment-related-expenses…` **both 404 today**; the live slug is
  **`74-employment-and-participation-benefits`**.
- **York is an IES site.** `yorkpublishing.escribemeetings.com/filestream.ashx?DocumentId=36897` —
  **200, application/pdf, 1,016,288 B, 12 pp** to curl with a browser UA; verbatim: *"Awarded the
  contract as Service System Manager for the Employment Services Transformation contract in the
  **York region catchment**."*
- **York still publishes the ended benefit, today.** `york.ca/support/ontario-works/moving-towards-employment`
  — **200 LOADED-OK**, and its Related Resources anchor is literally
  `href="/media/80791/download" …>Job Search Handbook`. That file — **200, application/pdf,
  1,973,790 B, 21 pp, pypdf `/Author` York Region, `/CreationDate` 2014-01-27,
  `/ModDate` 2014-12-10** — still reads: *"If you will be working full time you may be eligible for
  a one-time benefit, depending on what you need to start your new job, such as the cost of
  uniforms, safety equipment, tools, etc."*

**→ Telling a York family they can get help with work boots when they start a job has been wrong
since 2025-03-01.** ⚠ And the half-current warning holds: the sentence immediately after it —
*"you may still be eligible to receive benefits for up to six months, which could include a drug
card, dental and vision care"* — **is still right**. One 2014 document, one dead sentence and one
live sentence side by side. **A builder must not treat the handbook as wholesale current or
wholesale stale.**

### 2e. Breast Pump Discretionary Benefit — **BUILD-PROGRAM (thin) · C-16-7 CONFIRMED, INCLUDING ITS CAVEAT**

`york.ca/media/113011/download?attachment=` — **200, application/pdf, 132,793 B, 2 pp**;
pypdf `/Author` **Regional Municipality of York**, `/Title` **"Breast Pump Discretionary Benefit
Application"**, `/CreationDate` **2023-04-04**; doc code **23-5062**. Verbatim eligibility:
> "**If you receive Ontario Works (OW) or Ontario Disability Support Program (ODSP) benefits** you
> may be eligible to receive funding to rent or purchase a breast pump, if needed."

⚠ **This confirms C-16-7's nuance and it is the one that governs the whole cluster: the breast pump
benefit is RECIPIENTS-ONLY.** It **cuts against** the open-door pattern that dental and funerals
establish. **Do not generalise "York's door is open to non-recipients" across the benefit set** —
it is open for **dental** and for **funerals**, and shut for **breast pumps**. Assessors named:
*"Medical Doctor, Nurse (NP, RN, RPN, PHN), International Board Certified Lactation Consultant,
Midwife, Registered Social Worker"*; the health professional faxes the application; approval
*"usually in 2 business days"*; **a breastmilk collection kit is free at a York Region Public Health
breastfeeding clinic**. Amount/cap still unpublished — phone item stands.

---

## Y162 — `prog_york_housing_stability` correction spec — ⚠ **THE CORRECTION CLAIM IS 80% REFUTED BY THE CARRIED ROW**

**Both sides quoted, as the rule requires.**

**(a) The carried row, read from `data/programs.csv` at `2026-08-20 09:00:57 EDT` and re-read at
`2026-08-20 09:12:08 EDT`, verbatim:**
> `[diagnosis_gate_notes]` "REQUIRES the applicant be receiving Ontario Works or ODSP in York
> Region — ODSP receipt is the disability hook (the on-assistance side). Must be homeless or at risk
> of homelessness, a York resident, and **not have received the benefit within the prior two years**.
> **People NOT on OW/ODSP use the Homelessness Prevention Program instead (income-tested, generic —
> deliberately not modelled).**"
> `[renewal_interval_years]` "2"
> `[notes]` "…Apply via a Housing Stability Worker (**toll-free 1-888-256-1112**; or Access York
> 1-877-464-9675, TTY 711). Once every two years… The non-assistance sibling (Homelessness
> Prevention Program) is **generic low-income and deliberately NOT modelled per the
> disability-relevance inclusion rule.**"

**(b) The correction claim** (`00_corrections_03_cmsm.md` §2): *"the row is scoped too WIDE… Add the
recipient gate + the two-year lockout + the correct phone number to the existing row, and open a new
row for HPP."*

**→ Four of the five asserted defects are false.** The recipient gate is in the row. The two-year
lockout is in the row **twice** (prose and a structured field). The 1-888-256-1112 number is in the
row. HPP is not merely mentioned — it is named, characterised, and its exclusion is recorded as a
**deliberate decision under the standing disability-relevance inclusion rule**. This is the
Hamilton pattern reproducing itself: the correction was written from memory of the landscape, not
from a diff of the row. **This is the fifth instance on this pool and the second filed by a
modality lead.**

**What IS wrong, and it is real:** the row's **four URL fields all point at a 301.**
```
curl -I https://www.york.ca/support/financial-assistance/rent-and-utility-assistance
  -> HTTP/2 301
  -> location: https://www.york.ca/support/housing/rent-and-utility-assistance
```
**The live source sentence that the row's own URL no longer reaches**, from
`york.ca/support/housing/rent-and-utility-assistance` (**200 LOADED-OK 2026-08-20**):
> "The Homelessness Prevention Program helps eligible York Region residents, who are homeless or at
> risk of homelessness **not receiving** Ontario Works or Ontario Disability Program benefits, to
> stabilize their housing."
> "To be eligible for the Housing Stability Program, you must: Live in York Region · Be homeless or
> at risk of homelessness · **Receive assistance from the Ontario Works or Ontario Disability
> Support Program** · **Have not received benefits from this program within the last two years**"

### The exact fix — **DEPTH-EDIT on `prog_york_housing_stability`. HPP is an EDIT, not a NEW ROW.**

1. **Repoint 4 URL fields** — `overview_url`, `amount_url`, `eligibility_url`, `apply_url`:
   `https://www.york.ca/support/financial-assistance/rent-and-utility-assistance`
   → `https://www.york.ca/support/housing/rent-and-utility-assistance`
2. **Add to the HPP sentence already in `diagnosis_gate_notes`** the three facts a caregiver needs
   so they are not bounced: HPP's **own phone line is Access York 1-877-464-9675** (Mon–Fri
   8:30–4:30, TTY 711) — **not** the 1-888-256-1112 Housing Stability line; HPP's published income
   table (**1 person $47,952 · 2 $67,814 · 3 $83,056 · 4 $95,904 · 5 $105,224 · 6 $117,458 ·
   7+ $126,870**); and HPP's **wider** benefit list — *"First and last month's rent"*, *"Assistance
   with mortgage payments or arrears"*, *"Landlord and tenant mediation"* — which the Housing
   Stability Program does not cover.
3. **Add the follow-up schedule** (both programs): *"two weeks, one month, three months and six
   months after receiving benefits"*.
4. **`last_verified_date` → 2026-08-20.**

**Why an EDIT and not a NEW ROW.** HPP has **no disability eligibility prose at all** — it is purely
income-tested. Under the project's standing disability-relevance inclusion rule it is **routing
knowledge, not a row**; and the carried row already recorded exactly that judgment. The real problem
was never that HPP is missing — it is that a family reading our row learns HPP exists and cannot
find its door. Putting HPP's phone number and income table **inside the row we already have** fixes
the live wrong answer with one edit and keeps one answer in one place. This sides with 05_news's
row-shape reading over 03_cmsm's, on the inclusion rule.

**Verdict: DEPTH-EDIT (`prog_york_housing_stability`).** Y162 does **not** become its own row.

---
## The three registry-currency NEEDS-VERIFICATION items — outcome: **2 recovered, 1 recovered with a demotion**

### Y078 — **RECOVERED → SHIP.** See §1 above: the 26-PH2-060 fact sheet, `/CreationDate` 2026-04-15,
`/ModDate` 2026-05-12, York Region as author. First-party, dated, four months old.

### Y189 — ODSP office serving York — **RECOVERED → BUILD-PROVIDER, and it over-delivered**

**Six tests**
1. **Entity** — Ministry of Children, Community and Social Services; **Newmarket Regional Office (ODSP)**.
2. **URLs, loaded today**
   | URL | status | body |
   |---|---|---|
   | `ontario.ca/page/regional-offices-ministry-children-community-and-social-services` | **200 LOADED-OK** | Central region "Areas served" list **includes York**; Newmarket office block |
   | `ontario.ca/page/social-assistance-office-locations/` | **302 → `officelocator.mcss.gov.on.ca`**, **200** | the locator app — **alive**, not the TLS failure the sweep recorded |
   | `officelocator.mcss.gov.on.ca/connector.aspx?lang=en_CA&q=<postal>` | **200** | the locator's own data endpoint |
   | `ontario.ca/document/ontario-works-policy-directives` | **200 with a "We can't find that page" BODY** | ⚠ **a soft-404 costume** — a fifth costume for the runbook |
3. **Catchment — SETTLED FIRST-PARTY, and the sweep's MEDIUM confidence is discharged.** I queried
   the ministry's own locator with **six** York postal codes spanning the Region —
   **L3R 9T8** (Markham) · **L6A 1T1** (Vaughan) · **L4G 3S9** (Aurora) · **L3Y 8V3** (Newmarket) ·
   **L4P 3E9** (Keswick/Georgina) · **L0E 1R0** (Sutton) · **L7B 1A1** (King). **Every one returned
   the same single ODSP office.** "ONE ODSP office serves York Region" is now first-party fact, not
   inference from a registry's Areas Served field.
4. **In-population match** — ODSP's statutory gate; 18+ income support, 16+ employment supports.
   In-frame at 18–64.
5. **Contact — ⭐ the locator published two channels no modality in the sweep had:**
   **17215 Leslie Street, Unit 101, Newmarket, ON L3Y 8E4** · **(905) 868-8900** · toll-free
   **1-877-669-6658** · TTY **905-715-7759** · **Central Region 1 Intake: 1-833-750-0757** ·
   **ODSP.Newmarket@ontario.ca** · **Mailing address: PO Box 3399 Stn Main, Markham, ON L3R 6J2**.
   ⚠ **The mailing address is in Markham and the office is in Newmarket** — a family that mails
   documents to 17215 Leslie may be mailing to the wrong place. Nobody had this.
   ⚠ **FAX MOVED:** the sweep carried **905-715-7662** (from the registry). The ministry's own
   regional-office page today publishes **905-895-4330**. Ship the ministry's number.
6. **Currency — first-party and dated: `ontario.ca/…/regional-offices-…`, "Updated: March 30, 2026",
   "Published: December 09, 2021".** Plus a live query response from the ministry's locator today.

**⭐ Bonus the locator produced, which belongs to other rows and to the build:** it also returns the
**Ontario Works** office by address, and York's OW offices are **municipal, not single**:
**Newmarket** 17150 Yonge Street, **905-895-5166** · **Richmond Hill** 50 High Tech Rd,
**905-762-2095** · **Vaughan** 9060 Jane St, **905-660-4882** · **Georgina** 24262 Woodbine Ave,
Keswick, 1-877-464-9675. And the **ACSD Central office** is the same Newmarket building as ODSP.
**"Call Access York" is the Region's answer for OW; the ministry publishes direct office numbers,
which is a better answer for someone who cannot get through the contact centre.**

### Y169 — Ontario Health atHome School Health Support Services — **DEPTH-EDIT, and the currency demotion STANDS in part**

1. **Entity** — Ontario Health atHome (statutory, O. Reg. 187/22 under the *Connecting Care Act, 2019*).
2. **URL** — `ontariohealthathome.ca/community-care/school-supports/school-support-services/` —
   **200 LOADED-OK 2026-08-20**, full eligibility prose present in the body.
3. **Catchment** — as the branch. **See the Y079 demotion below: do not quote the catchment sentence.**
4. **In-population match — quoted, first-party, today:** the student *"Has a valid Ontario health
   card · Is registered as a student at a school as defined under the Education Act · Would
   experience a **significant disruption in school attendance, instruction or participation** without
   the support of this program"*. Home-schooling adds *"Has a valid letter of satisfactory
   instruction from their local school or local school board."*
   **⭐ The service-basket split, confirmed verbatim today and it is the fact families get wrong:**
   the **private-school** and **home-schooling** baskets both list *"Nursing · **Occupational
   therapy** · **Physiotherapy** · **Speech and language therapy** · Diet and nutrition counseling ·
   Information and referral services · Coordination of services · **Personal support services**"*.
   The **publicly funded school** basket does not — because OT/PT/SLP for public-school students are
   the **school board's** responsibility. A family that assumes home care supplies OT is sent in a circle.
   ⚠ **One correction to the sweep's route summary:** it wrote that home-schooled students' parents
   refer directly and public/private go through the principal. Today's page says a principal or
   special-education referral is required for **both public AND private** schools — verbatim, twice:
   *"A referral from the student's school principal or special education representative is required.
   Parents may contact either the school or Ontario Health atHome to begin the process."* Only the
   **home-schooling** stream is parent-initiated.
5. **Contact** — **1-833-515-1234**, 7 days, 365 days.
6. **Currency — PARTIAL.** No dated artifact exists for this page. The best first-party dated signal
   is **site-level**: `ontariohealthathome.ca/newsroom/` — **200 LOADED-OK**, latest item
   **"News Posted: April 7, 2026"**, site copyright 2026. I looked for a dated school-supports
   document and found none; `ontario.ca/page/school-health-support-services` **404s** (⚠ and its 404
   body carries "Updated: December 24, 2025" — **that is the 404 page's date, not the program's**;
   a sixth costume).

**Verdict: DEPTH-EDIT.** ⚠ **Re-derived on disk at 2026-08-20 09:14:50 EDT — this is NOT a new row.**
`loc_oh_athome_toronto` already carries School Health Support Services (referral forms for TDSB,
TCDSB, Viamonde, MonAvenir + Mental Health & Addictions Nursing). The correct build is: put the
**basket-by-school-type split** and the **referral-source rule** on the atHome rows — the existing
Toronto one and the new York one (Y079) — so one answer covers both. The pool's `already_carried: no`
is wrong.

---

## Y079 — Ontario Health atHome, Markham and Newmarket — **BUILD-PROVIDER, WITH ITS HEADLINE FACT DEMOTED (C3-7 upheld)**

**C3-7 was right and I am applying it.** Y079's catchment quote —
*"Residency Requirements: York Region, South Simcoe County, and parts of North Toronto and
Etobicoke"* — comes **only** from `centralhealthline.ca` records **Last Updated 2025-09-02**.
That is a third-party registry, **11½ months old**, outside any trust window. **It does not ship as
a quoted catchment.**

**What ships, and what it rests on:**
1. **Entity** — Ontario Health atHome, Central. First-party: `healthcareathome.ca` **301s to
   ontariohealthathome.ca** (the rename proof), and O. Reg. 187/22 under the *Connecting Care Act, 2019*.
2. **URLs, loaded today** — `ontariohealthathome.ca/find-my-local-office/central/` **200, redirects
   to `/region/central/`**, LOADED-OK, body carries the office list · `/community-care/school-supports/…`
   **200 LOADED-OK** · `/newsroom/` **200 LOADED-OK** · `ontariohealthathome.ca/wp-sitemap.xml` **404**
   (no sitemap route).
3. **Catchment — REPLACED, not quoted.** Ship the operator's own **routing rule** instead of the
   registry's sentence: the provincial line **1-833-515-1234** *"will automatically direct your call
   to the nearest office from your calling location"*. This is first-party, it is what actually
   happens, and it is **safe at the West Woodbridge edge** the sweep flagged (three sources put West
   Woodbridge in Central West while the Central directory claims York entire). **Do not build a
   municipality-to-branch table.**
4. **In-population** — *"People of all ages who are facing the challenges of age, illness, injury,
   or disability"* — ⚠ this too is registry prose. The first-party in-population evidence that ships
   is the **School Health Support Services** eligibility above (Y169) and the self-referral rule
   *"Anyone can make a referral to us on your behalf and with your consent…"*.
5. **Contact — first-party, from `/region/central/` today:** **Markham (Corporate Office)
   11 Allstate Parkway, Suite 500, Markham ON L3R 9T8** · **Newmarket 1100 Gorham Street, Unit 1,
   Newmarket ON L3Y 8Y8** · **North York 45 Sheppard Avenue East, Suite 600, North York ON M2N 5W9**
   (⚠ an **M** postal code — a Toronto address that serves York; keep it, but never as "a York
   office") · Newmarket fax **(905) 952-2404** · `central.patientexperience@ontariohealthathome.ca` ·
   main **1-833-515-1234** · Central toll-free **1-888-470-2222** · TTY 711.
6. **Currency — site-level only, and stated as such:** newsroom **2026-04-07**. **This is the
   demotion.** Row `confidence` should be **medium**, not high, and the row should carry the branch
   addresses (first-party) while **omitting** the catchment quote (registry).

⚠ **The French Language Services Act designation** the brief asks me to carry — *designated public
service agency under O. Reg. 398/93, item 158, with no scoping clause* — **I could not verify today.**
`ontario.ca/laws/regulation/930398` returns **200 with a 54,247-byte JavaScript shell whose only
extractable text is "e-Laws | Ontario.ca"**. Per the standing rule that is **not an absence**. **The
build must verify this in a browser before shipping it**, because "no scoping clause" is a strong
claim: it means a francophone family can demand French service anywhere in the catchment.
⚠ **Also unverified by me:** name discipline. Confirmed on the operator's own estate — the row must
read **"Ontario Health atHome"**, never HCCSS / Central LHIN / Central CCAC.

---

## The remaining SHIP items — six tests, condensed where the sweep held

### Y001 — YSSN Streamlined Access — **BUILD-PROVIDER**
1. Your Support Services Network, York Region's coordinated access point for mental health,
   addictions and dual diagnosis. 2. `yssn.ca/access-services/streamlined-access/` **200 LOADED-OK
   2026-08-20**; the eligibility prose is present in the body today (the sweep needed a browser for a
   collapsed accordion — curl + a tolerant extractor reaches it). 3. Catchment quoted, and **wider
   than York**: *"16 years and older living in **York Region or South Simcoe**"*. 4. Quoted, and it
   names our population explicitly: *"Have a serious mental health concern, and/or addiction, and/or
   **dual diagnosis (mental illness and developmental disability)**"*; 16+ is in frame to 65.
   5. **289-340-0348** · 1-844-660-6602 · fax 905-898-6457 · Mon–Fri 8:30 a.m.–8:30 p.m. ·
   240 Edward Street Unit 3, Aurora ON L4G 3S9. 6. Live site, footer © 2026 — **site-level currency
   only; confidence medium-high**, not high.
   ⚠ **Re-derived on disk 2026-08-20 09:15:35 EDT:** YSSN is carried, but only as
   `loc_yssn_passport` and `loc_yssn_crisis`. **"Streamlined Access" returns 0 hits across `data/`.**
   New row confirmed. It is York's analogue of the carried `loc_the_access_point` — build it the
   same shape.

### Y007 — Chippewas of Georgina Island First Nation, OW administration — **BUILD-PROVIDER ⭐**
1. The First Nation administers its own Ontario Works. 2. `georginaisland.com/cgifn-services/health-wellness/social-services`
   **200 LOADED-OK 2026-08-20** (note: `georginaisland.com` **301s to `www.`**). 3. Georgina Island
   reserve within the Town of Georgina. 4. The disability hook is **jurisdictional, not diagnostic** —
   which is why it matters: *"social assistance in York is administered by York Region"* is **wrong
   at this address**. 5. Ontario Works Administrator **Amanda McCue, (705) 437-1581**, fax
   (705) 437-4597, amanda.mccue@georginaisland.com; Band Representative/Family Support Julie Virgoe
   (905) 955-9568; Band Representative Meghan Milson (705) 930-4622 — all confirmed on the page today.
6. **⭐ CURRENCY UPGRADED — I found an independent first-party corroboration nobody had.** The
   **ministry's own office locator**, queried today for **L0E 1R0**, returns a **fourth** result
   alongside the OW/ODSP/ACSD offices: **"CHIPPEWAS OF GEORGINA ISLAND FIRST NATION, RR #2, PO Box
   13, Sutton West, L0E 1R0, Phone: 705-437-1581."** MCCSS itself lists the Nation as a social
   assistance delivery point, at the same number the Nation publishes.
   ⚠ **AND THE ODSP-EMPLOYMENT-SUPPORTS QUESTION STAYS OPEN, exactly as 09_critic instructed.** The
   locator returns the Nation **without a program tag** — no "(ODSP)", no "(OW)". It corroborates
   *delivery site*, and says nothing about ODSP-ES. **Do not close it either way.**

### Y151 — Housing York Inc. Social Work Program — **BUILD-PROGRAM · ⚠ THE NAME MOVED**
1. York Region Community and Health Services. 2. `york.ca/health/seniors-services/support-services-seniors-and-housing-residents`
   **200 LOADED-OK**; brochure `york.ca/media/121771/download?attachment` **200, application/pdf,
   270,245 B, 1 p**. 3. *"residents living in Housing York Inc. communities"*. 4. Quoted from the
   brochure today: supports for *"Encouraging stable tenancies… Managing family dynamics… Preventing
   eviction · **Managing hoarding and clutter** · **Advocating for client needs, including for
   physical and mental health supports**"*, with the Region's own boundary: *"**People with severe
   primary mental health diagnosis may be better served by a mental health case manager or
   healthcare provider.**"* **No age gate.** 5. **1-877-464-9675 ext. 73433** · CISS.Intake@york.ca ·
   crisis boundary *"1-855-310-COPE (2673)"*. 6. **First-party dated: brochure `/CreationDate`
   2025-03-03, `/ModDate` 2025-03-03, doc code 24-HS4-243.**
   ⚠ **MOVED — three names for one program, and the build must carry all three as aliases:** the
   Region's page heading today is **"Housing York Inc. Social Work Program"**, the brochure's heading
   is **"Social Work Program for Housing York Inc. Residents"**, and the PDF's `/Title` is
   **"York Region's Community Housing Social Worker Program"**. The sweep's name — "Housing Support
   Services (HSS)" — **does not appear on either source today.** Do not ship "HSS".
   ⭐ **A THIRD program on the same page that the sweep did not capture: the "Community Housing
   Family Support Worker Program"** (brochure `york.ca/media/121776/download?attachment`) —
   *"system navigation, financial education training, income benefits education and financial
   assessments to individuals and families who live in community housing"*. **Income-benefits
   navigation, free, for community-housing households — that is our own job description, delivered
   by the Region.** Add it to the pool.

### Y153 — Client Intervention and Support Services (CISS) — **BUILD-PROGRAM, thin, with the age gate loud**
2. Same page **200 LOADED-OK**; brochure `york.ca/media/104416/download?attachment` **200,
application/pdf, 556,713 B, 2 pp**. 4. Quoted today: *"These services are available to **seniors 60
years of age or older** who live in York Region"*. 6. **First-party dated: `/CreationDate` and
`/ModDate` 2025-01-07.** **Verdict: BUILD-PROGRAM but ship it thin — only the 60–65 sliver is in
V1's frame, and the row must say "60+" in its first line** or it over-promises to the 0–59 majority.

### Y154 — LOFT Crosslinks Street Outreach Van — **BUILD-PROGRAM (+ DEPTH on `loc_loft_community_services`) · the funding-table conflict RESOLVES TO SHIP**
2. `york.ca/support/street-outreach` **200 LOADED-OK 2026-08-20**, full body. 3. *"at various
locations throughout York Region"*. 4. Quoted: *"Mental health and addiction resources; Crisis
support, intervention and prevention…"*, staffed by *"mental health workers; harm reduction and
outreach workers; peer support workers; housing outreach workers"*. 5. **call 1-866-553-4053 or
text 416-274-4972**, *"Seven days a week from 2 p.m. to 9 p.m. excluding STAT holidays"*. 6. Live
Region page with current hours and two live channels — **no dated artifact; york.ca HTML cannot
supply one (see method note 1)**.
⚠ **The 08_gapfill conflict — "Crosslinks Street Outreach ($410,751) is in York's 2024 Community
Investment Fund table and not the 2025 table" — does NOT downgrade this row.** A grant table is a
**strike**, not a **discontinuation**, and the standing rule is that strikes never hedge a row. The
Region's own page describes the service in the present tense today, with hours and a dispatch
number. **SHIP.** ⚠ But because the text number is a directly usable answer and a dead one is a real
failure moment, **file a low-cost confirm on the phone ledger** and set a refresh trigger on the
page. ⚠ Keep it distinct from LOFT's **Crosslinks residential** programme — same name, different
service. ⚠ Note the Region's own framing: *"York Region Public Health is a **partnering agency**
working with the Loft Crosslinks Street Outreach Van"* — **LOFT operates it, the Region partners.**
Attribute it to LOFT.

### Y155 — York Region Adult Day Programs — **BUILD-PROGRAM**
2. `york.ca/health/seniors-services/adult-day-programs` **200 LOADED-OK**; brochure
`york.ca/media/103871/download?attachment` **200, application/pdf, 733,123 B, 2 pp**. 3. York Region,
**referral-gated through Ontario Health atHome**. 4. Quoted today, and the streams name our
population outright: **ABI Program** *"For adults 18 years and older, living with the effects of an
acquired brain injury"*; **Aphasia Program** *"For adults 18 years and older living with aphasia or
related communication disorders"*; **The Club** *"adults over the age of 18 who live with enhanced
cognitive impairments and physical disabilities"*. ⚠ **The exclusions are the eligibility**, verbatim:
*"Individuals are not eligible if they require the following: **Two-person transfers** · **Extensive
assistance with personal care** (e.g., changing incontinence products, personal cleansing during
toileting, consistent one-on-one support requirements, assistance with eating etc.) · Management of
severe disinhibited behaviours or disruptive agitation · Management of any behaviours that are
threatening to other clients or staff"*, plus *"**The use of restraints and isolation are not allowed
within the Adult Day Programs**"*. 5. **Christina Burns, 1-877-464-9675 ext. 76079**; referrals only
via **Ontario Health atHome 1-888-470-2222** — **a family cannot self-refer.** 6. **First-party
dated: brochure `/ModDate` 2025-07-08.**
⚠ **Two sites only — Maple Health Centre, 10424 Keele Street, Vaughan and 43 The Queensway North,
Keswick.** Nothing in Markham, Richmond Hill, Newmarket or Aurora. ⚠ **Fee still unpublished:**
*"Each program has a daily fee for service. Subsidies are available for qualified participants upon
intake"* — no figure, no subsidy criteria. **Phone item.**

### Y156 — Short Stay / Respite Program — **BUILD-PROGRAM · ⭐ THE PRICE THE SWEEP CALLED UNPUBLISHED IS PUBLISHED**
2. `york.ca/health/seniors-services/long-term-care-homes` **200 LOADED-OK**. 4. Quoted:
*"Short stay beds are available for **seniors and adults with disabilities** to use while their
regular caregivers are on vacation or need a rest."* 5. **1-888-470-2222** (Ontario Health atHome);
homes 1-866-967-5582. ⏰ *"if you wish to use these services during the peak holiday season you are
encouraged to book well in advance"*.
**⭐ MOVED — the sweep recorded "cost: not published". It is published, one click away.** The page's
"Rates for Long Term Care" button resolves to `york.ca/media/130556/download?attachment` — **200,
application/pdf, 216,124 B, 2 pp; pypdf `/Author` York Region, `/Title` "Important News Regarding
Long-Term Care Home Accommodation Charges", `/CreationDate` 2026-05-26, `/ModDate` 2026-06-09** — a
Ministry of Long-Term Care bulletin, **SPRING 2026**, republished by the Region. Verbatim from its
rate table: **"Short-Stay Resident (Respite Bed) $45.31"** per day. Long-stay basic is **$70.00/day
($2,129.17/month)** as of **July 1, 2026**.
⚠ **Write it in the present tense.** July 1 2026 is in the past today (2026-08-20), so
**"$45.31 a day"** is correct and *"will increase on July 1"* — the bulletin's own future tense —
would be wrong in this window.
⭐ **And a benefit for our population that nobody in the sweep surfaced: the LTC Rate Reduction.**
Verbatim: *"If you are currently paying less than $68.56 per day because you are receiving a
reduction in the basic co-payment, known as a '**Rate Reduction**,' then you should reapply… All
residents receiving a rate reduction should re-apply… for the 2026-27 cycle, beginning on July 1,
2026. Staff at your LTC home will provide you with the application form"*, contact
**LTC.RateReduction@ontario.ca**. **A means-tested co-payment reduction with an annual re-application
cycle is exactly the kind of thing families lose by forgetting.** Add it to the pool as its own
candidate. 6. **First-party dated: 2026-05-26 / 2026-06-09.**

### Y157 — Convalescent Care Program — **BUILD-PROGRAM, thin**
2. Same page **200 LOADED-OK**. 4. Quoted today: *"This service is available to York Region residents
while they recover from an accident or illness. **Residents are entitled to a maximum of 90 days of
convalescent care.**"* — no disability gate; it is a **discharge-crisis** answer for a newly disabled
adult. 5. **310-2222 (no area code required)**; homes 1-866-967-5582. 6. Same page-family currency as
Y156 (the 2026 co-payment bulletin is linked from it).
⭐ The contrast that makes this row worth having next to Y156: **convalescent care is free
(*"This service is provided at no cost. Costs such as a telephone are extra."*) and capped at 90 days;
short-stay respite costs $45.31/day and is not.** One page, two beds, opposite economics. Say both.

### Y167 — SmartStart Hub for York (CTNSY) — **DEPTH-EDIT (`loc_ctn_simcoe_york`)**
2. `ctnsy.ca/Program-Services/SmartStart-Hub.aspx` **200 LOADED-OK 2026-08-20**. 3/4. Quoted today:
*"We serve kids and youth from birth up until their **19th birthday** (or until completion of high
school). **There is no cost** for SmartStart Hub services."* · *"You and your child or youth live in
Simcoe County or York Region"* · *"You have concerns about their development. **No diagnosis is
needed.**"* · *"If you live in Toronto, please connect with the SmartStart Hub at Surrey Place
Toronto."* 5. **1-866-377-0286**, or an online referral form, English or French. 6. Live site with a
current banner (*"CTN is currently in the process of updating our programs and services webpages and
translating them into French"*) — **site-level, undated; confidence medium-high.**
⚠ **Re-derived on disk 2026-08-20 09:15:04 EDT: `loc_ctn_simcoe_york` ALREADY carries "SmartStart
Hub single point of access 1-866-377-0286" and "Birth–19 (to 21 if in school)".** So this is depth,
not a new designation. **And I refute my own brief's expected finding:** the pool flagged an age
"MISMATCH" between the agency (19th birthday) and the province (21 if in school). Reading both
today, the agency's *"or until completion of high school"* and the province's *"up to age 21 if they
are in school"* are **the same rule stated two ways**. The carried row's "Birth–19 (to 21 if in
school)" is **correct and needs no fix.** What to add: **"No diagnosis is needed"**, **"There is no
cost"**, self-referral, and the Toronto→Surrey Place boundary.
⚠ Open, and it belongs to whoever builds the cell: York has **two** plausible child-access front
doors — CTNSY's SmartStart Hub and the Region's KIDS Line. I did not adjudicate that; it is outside
my rows.

### Y168 — York Region Preschool Speech and Language Program — **DEPTH-EDIT (`prog_preschool_speech_language`) — MOVED from SHIP**
⚠ **Re-derived on disk 2026-08-20 09:15:21 EDT: `prog_preschool_speech_language` IS ALREADY CARRIED**
as a provincial row (administering_body MCCSS, no-diagnosis entry, self-referral, no fee, verified
2026-06-23). The pool's `already_carried: no` is **wrong**, and building a second row would split a
child's answer in two. What the carried row does **not** have, and what today's source supplies:
2. `childdevelopmentprograms.ca/speech-and-language/eligibility-criteria-referrals/` **200 LOADED-OK**.
   ⚠ **Method: a tag-stripping extractor returned navigation only; the content is in the raw HTML.**
   Exactly the brief's "try both before calling a page empty" rule — I nearly filed a false absence.
4. ⏰ **The hard deadline, verbatim: *"Children may be referred to the York Region Preschool Speech
   and Language Program (YRPSLP) until **May 31, prior to school entry** (JK, SK or Grade 1 depending
   on your child's earliest enrolment)."*** Plus *"Services are free and a doctor's referral is not
   required"* and the boundary *"**YRPSLP does not provide services for children attending publicly
   funded school**"*.
5. **1-888-703-KIDS (5437)**; six sites, all co-located in York Region's own Early Intervention
   Services offices.
6. Sitemap `lastmod` 2026-03-06 — **site-level; medium-high**.
⚠ **The attribution correction stands and matters:** york.ca lists YRPSLP among its own services;
**the lead agency is Oak Valley Health.** Do not attribute it to York Region.
**Also propose:** a new provider row for **Oak Valley Health — Child Development Programs**, the
delivery body, which `data/` does not carry.

### Y172 / Y173 / Y174 — Catulpa's three York-catchment programs — **BUILD-PROGRAM ×3**
All three loaded **200 LOADED-OK 2026-08-20** with quoted eligibility present in the body, and all
three carry the same first-party dated signal: the Webflow build stamp **"Last Published: Wed Aug 19
2026 20:18:19 GMT"** — *yesterday*. That is the strongest currency evidence in my whole cluster.
- **Y172 Regional Complex Care Services** — *"support children and youth (under the age of 18) who
  have been approved for complex special needs funding by the Ministry of Children, Community and
  Social Services"*; *"There is no fee for this service"*; access *"through Coordinated Service
  Planning at the local level"* — for York that is CTNSY. Contact Tammy Ingram,
  (705) 733-3227 ext. 2504, tingram@catulpa.on.ca. **The complex-special-needs escalation tier has
  no York coverage in `data/` at all.**
- **Y173 Regional Service Resolution Process** — *"where the needs of a child or youth (under the age
  of 18) and their family are extensive or of longer duration and are **beyond the resources
  available in the local community**"*; *"available to children, youth, and families supported by the
  Intensive Service Coordination Service in their local area, but who **still have unresolved
  needs**"*; *"A referral is through local Intensive Service Coordination Services only. Families or
  service providers (with consent) **may self-refer** to Intensive Services Coordination."*
  ⭐ **The York route is published on this page and confirmed in the raw HTML today:
  905-898-1171 / 1-866-257-9776 · ccc@yssn.ca** — **a different intake from YSSN's DS Access line.**
  **This is the named next step when a York family is stuck, and Layer 1 cannot answer it today.**
- **Y174 FASD Key Services and Support Coordination** — *"Suspected or diagnosed with Fetal Alcohol
  Spectrum Disorder"*; *"Designated service area: **Simcoe County and York Region**"*; *"children and
  youth up to the age of 18 (or up to 21 years of age if they remain in school)"*; *"There is no fee"*.
  Route via CTN **1-866-377-0286**. ⚠ **A funding nuance both statements of which are on the page
  today:** *"This program is funded by **Children's Treatment Network of Simcoe York** and delivered
  by Catulpa"* **and** *"Funding is provided by the Ministry of Children, Community, and Social
  Services"* — it is MCCSS money flowing **through** CTN. Carry the flow, not one half of it.
  **FASD is a diagnostic category with no York row at all.**

### Y186 — York-Simcoe Brain Injury Services — **BUILD-PROGRAM (+ provider row for Mackenzie Health CBHS)**
2. The Mackenzie Health page **200 LOADED-OK 2026-08-20**. ⚠ **A near-miss worth recording: the
page's hero region literally renders the string "Enter content here." — an unfilled CMS placeholder.
A verifier reading the top of the page would file it as an empty 200.** The real content is below it.
3. *"York Region, Simcoe County and Muskoka"*. 4. Quoted today: *"To be eligible, patients must be
**16 years and older living with an acquired brain injury**. Service is available to individuals
living within York Region, Simcoe County and Muskoka."* — 16+ is in frame. 5. **905-773-3038 or
1-800-362-7793**; ⚠ **not self-referral** — York and South Simcoe use the hospital's own referral
form (`…/ysbis-request-for-service-form.pdf`), North Simcoe Muskoka use the NSM ABI Collaborative form.
6. **⚠ STILL UNDATED.** No date on the page, no dated artifact found. **Confidence medium on currency;
ship with a refresh trigger.** ⚠ Re-derived on disk 2026-08-20 09:15:21 EDT: **Mackenzie Health
appears in `data/` exactly once — inside `loc_ysan`'s member list — and has no row of its own.**
March of Dimes Canada **is** carried, so this also becomes a **DEPTH-EDIT naming a York delivery
partnership** on the March of Dimes row. **Acquired brain injury has zero York content today.**

### Y188 — the York Employment Ontario provider roster — **BUILD-PROVIDER ×3 + DEPTH-EDIT ×2 · THE ROSTER MOVED SUBSTANTIALLY**
`eoworks.ca/about-us/service-providers/` — **200 LOADED-OK 2026-08-20**, 665,372 B, parsed
mechanically. **The York catchment carries 14 provider entries today — not 12 (lead agent) and not 9
(sub-agent B).** Disability-designated in York, verbatim tags:

| provider | address as published | tags | phone |
|---|---|---|---|
| **Achev** | 420 Hwy 7 East #204B, Richmond Hill L4B 3K2 | General + **Disability Jobseeker Support** | 855-330-8655 |
| **Corbrook** | 300 Supertest Road, Unit 4, North York **M3J 2M2** | **Disability** + General | 416-245-5565 |
| **Deaf Services** | 60 St. Clair Ave. E, Toronto **M4T 1N5** | **Disability Jobseeker Support** (only) | 416-463-1104 |
| **March of Dimes Canada** | 13311 Yonge Street, Suite 202, Richmond Hill L4E 3L6 | General + **Disability** | 905-895-7529 |

⚠ **THE M-POSTAL-CODE RULE BITES HERE AND THE BUILD MUST NOT GET IT WRONG.** Corbrook and Deaf
Services are listed **under the York catchment** with **Toronto (`M`) addresses**. eoworks' "York" is
a **catchment tag, not a location**. Sending a York family to "the York Corbrook office" sends them
to North York. Write it as *"serves York; you travel to Toronto"*.
⚠ **MOVED — phones ARE published per location now.** The sweep recorded *"Phones are NOT published
per-location on eoworks.ca"*. Today every entry carries one. That single change makes this roster
buildable without a browser pass.
⚠ **RNC confirmed GENERAL-only in York** (222 Wellington Street East, Main floor, Aurora L4G 1J5,
905-727-3777) — the per-catchment designation difference the sweep flagged is real. **Do not import
RNC's Peel disability stream into York.**
⭐ **New entries no one in the sweep had:** a **second ACCES Employment site at 1091 Gorham Street,
Unit 302, Newmarket L3Y 8X7**; **COSTI** 3100 Rutherford Road Suite 102, Vaughan L4K 0G6
(905-669-5627); **JVS Toronto** 30 Karachi Drive Unit 66, Markham L3S 0B6 (905-470-9675);
**Next-Steps Employment Centres** 4585 Highway 7 Unit 7, Woodbridge L4L 9T8 (905-851-6551);
**VPI** 398 Steeles Ave West Units 5 & 6, Vaughan L4J 6X3 (905-764-7538); **Stride** listed with the
address *"Mobile Community Services"* (905-693-4252) — a **mobile** provider, which is itself an
answer for someone who cannot travel.
⚠ **Re-derived on disk 2026-08-20 09:15:04 EDT:** `loc_corbrook` **is carried** (`serves_municipalities:
Toronto`, notes *"also serves York Region"*) → **DEPTH-EDIT**: add the Employment Ontario York-catchment
designation and the Disability Jobseeker Support tag. March of Dimes is carried → **DEPTH-EDIT** with
the Richmond Hill EO site. **Achev, Deaf Services and Stride are new → BUILD-PROVIDER.** The general/
newcomer/Francophone providers stay **routing knowledge, not rows.**

### Y351 — the Passport-agency inversion — **REJECT (nothing to build; the carried rows are already right)**
**Re-derived from disk, not inherited, at 2026-08-20 09:12:08 EDT.** Verbatim:
`loc_yssn_passport` `[name]` **"Your Support Services Network — Passport Program (York Region)"**,
`serves_municipalities` = all nine York municipalities, `[notes]` *"York Region Passport agency
(YSSN)… **so this row is York-scoped, do NOT extend it to the rest of Central East**"*;
`loc_catulpa_passport` `[name]` **"Catulpa Community Support Services — Passport Program (Simcoe
County)"**, `[notes]` *"…**so this row is Simcoe-scoped; do NOT extend it to York**"*.
**Finder 08's aside — "York Region's Passport agency is Catulpa, not YSSN" — is refuted by the
carried rows, which not only get it right but already carry the exact anti-extension guard that
would have prevented the error.** Verdict **REJECT**: there is no build action, and the critic's
proposed rule (*any sentence in a finder file that asserts what Antonio carries must quote the row or
be struck*) should be adopted — **my Y162 finding is the same failure mode on the same pool.**

---
# BATCH 1 — verdict summary (26 rows)

| verdict | n | items |
|---|---:|---|
| **BUILD-PROGRAM** | 10 | Y010 dental benefit · Y011 CDCP-secondary interaction · Y078 public-health dental clinics · Y153 CISS · Y155 Adult Day Programs · Y156 Short Stay Respite · Y157 Convalescent Care · Y151 Housing York social work · Y164a Funerals · Y164b Vision caps |
| **BUILD-PROGRAM (+ provider row)** | 4 | Y134 Housing with Supports (+21 homes) · Y154 LOFT Crosslinks van (+DEPTH on `loc_loft_community_services`) · Y186 York-Simcoe Brain Injury Services (+Mackenzie Health CBHS) · Y172/Y173/Y174 Catulpa ×3 *(counted once; three rows)* |
| **BUILD-PROVIDER** | 4 | Y001 YSSN Streamlined Access · Y007 Chippewas of Georgina Island OW · Y079 Ontario Health atHome York · Y189 ODSP Newmarket office |
| **DEPTH-EDIT** | 5 | Y162 → `prog_york_housing_stability` · Y167 → `loc_ctn_simcoe_york` · Y168 → `prog_preschool_speech_language` · Y169 → the atHome rows · Y188 → `loc_corbrook` + March of Dimes (**+ 3 new provider rows**) |
| **BUILD-PROGRAM (thin)** | 1 | Y164e Breast Pump (recipients-only) |
| **REJECT** | 2 | **Y164d Full-Time Employment Benefit — ENDED 2025-03-01, do not ship** · Y351 Passport inversion (carried rows already correct; nothing to build) |
| **PHONE** | 1 | Y187 Employment Ontario SSM contract term — **stays PHONE** |

**Registry-currency NV recovery: 2 of 3 fully recovered (Y078, Y189); Y169 recovered as a
DEPTH-EDIT with site-level currency only.** Y079 — not on my NV list — took the demotion instead.

**Movement rate: 17 of 26 items moved (65%).** Well above the ~25% expectation. The three biggest:
the vision fee schedule is a **2014** document the sweep called current; **Y168 duplicates a carried
provincial row**; and the **short-stay respite price the sweep called unpublished is $45.31/day**.

## Items that MOVED — batch 1

| item | sweep said | verified today, 2026-08-20 |
|---|---|---|
| **Sutton dental (C2-1 vs C3-1)** | OPEN-PHONE; in-population claim has one registry leg | **C3-1 upheld, C2-1 broken.** The 26-PH2-060 fact sheet is a **children's** fact sheet, `/CreationDate` 2026-04-15, `/ModDate` 2026-05-12, and names Sutton. Phone item → optional confirm |
| Y078 currency | registry-only → NV | **first-party dated → SHIP** |
| york.ca clinics page | "five" in prose, four listed | **still true today** — carry the inconsistency in the row |
| **Y164 vision schedule** | "currently published… current" | **a 2014 MCSS schedule inside a 2016 PDF** (`/CreationDate` 2016-01-19). Ship the caps dated |
| **Y164 FTEB** | part of the York benefits layer to ship | **REJECT — ended 2025-03-01 for IES sites; York is an IES site; York still publishes it in a 2014 handbook linked today** |
| Y164 breast pump | (C-16-7) SHIP-with-one-gap | **confirmed, and recipients-only — it CUTS AGAINST the open-door pattern.** Do not generalise |
| Y164 funerals | two traps | **three traps** — the Last Post Fund / Veterans Affairs bar was never captured |
| **Y134 count** | 21 / 22 / 24 across three finders | **21, counted on the Region's page today.** The Region publishes no number, only a list |
| Y134 route | york.ca vs operators contradict | **three doors, not two** — the home · CHO · hospitals and agencies. Heritage's record says CHO **or** the home. Stated, not resolved |
| Y134 standards doc | "dated December 2021" | served **2022-07-05**; December 2021 is on the **appendix forms**. `/Title` is a blank template string |
| **Y162** | carried row "scoped too wide"; needs gate + lockout + phone; open a new HPP row | **4 of 5 defects refuted by the carried row.** Real defect: **all four URL fields 301**. HPP = **edit, not new row** |
| **Y168** | SHIP (new row) | **DEPTH-EDIT — `prog_preschool_speech_language` is already carried** |
| **Y169** | SHIP → NV (registry currency) | **DEPTH-EDIT — School Health Support Services is already on `loc_oh_athome_toronto`.** Route summary also corrected: **private schools need a principal referral too** |
| **Y079** | SHIP, high confidence | **catchment quote DEMOTED** (registry, 2025-09-02, 11½ months). Ships on the 1-833 nearest-office rule instead. Confidence → medium |
| **Y189** | MEDIUM on "one office" | **SETTLED first-party** — 7 postal codes, one ODSP office. **New: `ODSP.Newmarket@ontario.ca`, Central Region 1 Intake 1-833-750-0757, a Markham PO-box mailing address, and a corrected fax (905-895-4330, not 905-715-7662)** |
| **Y007** | site self-attestation | **corroborated by MCCSS's own office locator** (L0E 1R0 returns the First Nation). ODSP-ES question still open, as instructed |
| **Y151** | "Housing Support Services (HSS)" | **that name is on neither source today** — three other names are. Plus a **fourth program on the page nobody captured** (Community Housing Family Support Worker) |
| **Y156** | cost "not published" | **$45.31/day**, Ministry of LTC bulletin SPRING 2026 republished by York. **Plus the LTC Rate Reduction**, a means-tested co-payment cut with an annual re-application |
| **Y188** | 12 or 9 providers; phones not published | **14 York entries; phones ARE published now.** Corbrook and Deaf Services carry **`M` (Toronto) addresses under the York catchment** |
| Y188 Corbrook | new | **carried** (`loc_corbrook`) → DEPTH |
| Y154 | CIF funding-table conflict → NEEDS-VERIFICATION | **SHIP** — a grant table is a strike, not a discontinuation; the Region's page is live and present-tense. Confirm call filed, not a hold |
| Y167 age "mismatch" | agency 19 vs province 21 — a conflict | **not a conflict** — "until completion of high school" and "to 21 if in school" are the same rule. **The carried row is already right** |
| Y186 | LOADED-OK | **loads, but its hero renders the literal string "Enter content here."** — a near-miss empty-200 |
| Y187 | SHIP with doubt | **PHONE, unchanged.** eSCRIBE doc re-verified: *"April 2022 – March 2024 + 2 years extension period"*. WCG's own page claims the role in the present tense, undated. **Not resolved** |

---
# BATCH 2 — 11 rows (Y414 Y395 Y412 · Y401 Y402 Y403 Y411 · Y415 Y416 Y417 Y418 Y419)

**Verified live 2026-08-20, same day, same rules.** Reported separately so the movement rates stay
distinguishable. Register re-read at **09:19:23 EDT: 428 rows** (was 353 at 08:52) — append-only,
no id renumbered, nothing I had already done needed redoing.

## The provincial directive set, all loaded by me today

| directive | on-page stamp | footer | status |
|---|---|---|---|
| **2.3 Emergency Assistance** | April 2026 | **Updated: May 20, 2026** | **200 LOADED-OK**, 134,933 B |
| **7.1 Summary of benefits** | April 2026 | **Updated: May 20, 2026** | **200 LOADED-OK**, 141,602 B |
| **7.2 Health benefits** | July 2022 | **Updated: April 14, 2026** | **200 LOADED-OK**, 147,126 B |
| **7.3 Extended health benefits** | April 2022 | **Updated: April 14, 2026** | **200 LOADED-OK**, 151,466 B |
| **7.4 Employment and participation benefits** | April 2026 | — | **200 LOADED-OK**, 144,232 B |
| **7.7 Other benefits** | October 2018 | **Updated: April 14, 2026** | **200 LOADED-OK**, 137,609 B |

⚠ **Two directive URLs in the corrections registers are dead today** —
`…/71-financial-eligibility` and `…/74-employment-related-expenses-and-other-employment-benefits`
both **404**. The live slugs are `71-summary-benefits` and `74-employment-and-participation-benefits`.
⚠ **And ontario.ca's 404 page is a costume:** it returns a body carrying **"Updated: December 24,
2025 / Published: June 30, 2021"** — that is the *404 page's* date. `…/document/ontario-works-policy-directives`
(no slug) returned **200 with a "We can't find that page" body**. **Do not read a date off a page
you have not confirmed is the page you asked for.**

---

## Y415 — the FTEB absence — **ABSENCE, CONFIRMED ON ALL THREE LEGS TODAY**

I re-ran the chain independently before your message arrived (it is also §2d of batch 1), and the
7.1 footnote you quoted is exact:

> **Directive 7.1, "Updated: May 20, 2026", footnote 3, verbatim:** "Effective March 1, 2025, the
> Full-time Employment Benefit is no longer available in Integrated Employment Services ( IES ) sites."
> **Directive 7.4, "April 2026", verbatim:** "The Full-Time Employment Benefit ( FTEB ) is not
> available in the IES sites." · non-IES maximum **"up to $500 in a 12-month period"**; the
> replacement **OEEAAB "up to $253 in a 12-month period"**.
> **eSCRIBE DocumentId=36897, 200/application/pdf/1,016,288 B/12 pp, PowerPoint `/CreationDate`
> 2022-09-08:** "Awarded the contract as Service System Manager for the Employment Services
> Transformation contract in the **York region catchment**."
> **York's live page today:** `york.ca/support/ontario-works/moving-towards-employment` **200**, and
> its Related Resources anchor is literally `href="/media/80791/download" …>Job Search Handbook`.
> **That file, 200/application/pdf/1,973,790 B/21 pp, pypdf `/Author` York Region,
> `/CreationDate` 2014-01-27, `/ModDate` 2014-12-10**, still offers the benefit.

**I accept your framing and I would sharpen it.** This is not merely the inverse of Kinark — it is
the reason **"first-party" and "current" are two different tests, and my batch-1 cluster failed the
second one twice more**: York's **Vision Care Fee Schedule** is a first-party document published on
a live index that carries **2014 ministry rates in a 2016 PDF**, and York's **Housing with Supports
Standards of Care** is a first-party document served 2022 with December 2021 appendices. **Three
first-party York documents, three different vintages, all linked as current.** The operating rule
for this whole cluster: **date every York fact to its document, and never ship a York PDF's contents
as a block.**

---

## Y414 — Extended health coverage on leaving OW — **BUILD-PROGRAM ×2 · ⚠ AND THE HANDBOOK SENTENCE IS WRONG WHERE IT MATTERS MOST**

I did what you asked: I tested **each** handbook fact against Directive 7.3 separately. **Three
survive. One does not.**

**The handbook sentence (page 19), verbatim, re-extracted by me today:**
> "If you no longer qualify for Ontario Works because of your earnings, you may still be eligible to
> receive benefits for up to six months, which could include a drug card, **dental and vision care**.
> These benefits could only be available if your employer is not offering them."

**Fact-by-fact against Directive 7.3 (Updated: April 14, 2026), loaded today:**

| handbook fact | directive 7.3, verbatim | verdict |
|---|---|---|
| "up to six months" | *"A person becomes ineligible for this benefit after six months, on the last day of the sixth month"* | ✅ **SURVIVES** |
| "a drug card" | EEHB mandatory list opens with *"prescription drug coverage"* | ✅ **SURVIVES** |
| "only if your employer is not offering them" | *"if a recipient is only eligible for dental coverage through their employer plan, they would be eligible for all benefits under the EEHB **except for dental** coverage"* | ✅ **SURVIVES — and it is benefit-by-benefit, not all-or-nothing** |
| **"dental and vision care"** | the EEHB **mandatory** list reads *"vision care **for dependent children**"* and *"dental care for children aged 17 years and under **whose families are residing in a First Nation community**"*. Adult dental/vision reach the EEHB only via *"**discretionary** benefits except for: health-related discretionary benefits that are issued under the Extended Employment Health Benefit ( EEHB ) (only during the first six months of employment)"* | ❌ **DOES NOT SURVIVE AS WRITTEN** |

**Why this one matters more than the FTEB error.** The FTEB error offers a family something that no
longer exists — they ask and are refused. **This error offers a family something that exists but is
*discretionary*, while implying it is part of the same entitlement as the drug card.** Under York's
own published rule — *"You cannot appeal an eligibility decision for a benefit that is
discretionary"* — a refused **drug card** goes to the Social Benefits Tribunal and a refused
**adult dental** claim goes nowhere. **A family told "dental is covered for six months" will not
know they have no recourse.** Ship the split, not the handbook's sentence.

**⭐ And Directive 7.3 contains a second, separate benefit that York names nowhere — build it as its
own row.** Verbatim:
> "The **EHB** is provided to recipients who have **high prescription drug or other health-related
> costs** but are no longer eligible for income assistance due to income from employment, business
> income, or **other income sources ( e.g. , Canada Pension Plan, Old Age Security, Employment
> Insurance, etc. )**. Recipients are required to continue to meet the prescribed asset limits."

**This is open-ended, not six months, and it is triggered by CPP — i.e. by CPP-D.** For a disabled
adult with high drug costs who ages off or earns off income assistance, this is the single most
valuable thing in the OW benefit set, and **neither York nor Antonio mentions it.**

**The second six months, verbatim:** *"The EEHB may be provided for an additional six-month period
if the Administrator is satisfied that not providing the benefit may: be harmful to the health of a
member of the benefit unit / may jeopardize the employment of a member of the benefit unit / the
benefits are not provided under an employer health plan."* ⚠ *"**During the second six-month period,
recipients are no longer eligible for drug coverage.** Help with drug coverage in the second
six-month period is limited to assisting with the **quarterly deductible costs of the Trillium Drug
Program**."* **So the real horizon is twelve months, and the drug help changes shape at month seven.**
Also carried: *"If a recipient of EEHB is **terminated from employment** they may continue to
receive this benefit for up to six months"*, and *"Extended health benefits may be provided to
recipients **awaiting ODSP determination**… can only receive prescription drug coverage."*

**Six tests** — 1. York Region OW / MCCSS. 2. `york.ca/media/80791/download` **200 pdf** (2014);
`york.ca/support/ontario-works/moving-towards-employment` **200**; Directive 7.3 **200**, Updated
2026-04-14. 3. York Region OW caseload. 4. Not disability-gated; disability-relevant because it is
what carries a drug card past the earnings cliff — and via the EHB, past a CPP-D award. 5. Access
York **1-877-464-9675**, TTY 711, *"Contact your case worker right away to let them know you have
started a new job."* 6. **First-party dated: Directive 7.3, Updated 2026-04-14** (the *handbook* is
2014 and must not be the currency leg).

**Verdict: BUILD-PROGRAM ×2** — (a) **Extended Employment Health Benefit (EEHB) — York**, six months
+ a discretionary second six, with the mandatory/discretionary split stated inside the row; and
(b) **Extended Health Benefit (EHB) — Ontario**, open-ended, high-drug-cost, CPP/OAS/EI-triggered.
⚠ Re-derived on disk **2026-08-20 09:14:41 EDT**: `prog_toronto_extended_health_benefit` exists and
is Toronto-scoped; **York has no analogue** — the pool's `already_carried: no` is correct here.
⚠ **(b) is provincial, not York-local** — it belongs in the landscape regardless of area, and it
should not be filed under York.

---

## Y417 / Y418 / Y419 — the three absences, and they are **three different answers**

I keep them distinct, as you asked, and **one citation moves.**

### Y417 — Guide Dog Benefit — **ABSENCE OF PUBLICATION. CONFIRMED.**
**Directive 7.7 ("October 2018", Updated: April 14, 2026), under the heading `Mandatory benefits`,
verbatim:**
> "Each member of the benefit unit who, due to a disability, has a specially trained dog certified
> for use as a guide, hearing or service dog by an accredited training facility is eligible for an
> amount of **$84 per month** to assist with the costs for the routine care of the dog."
> "Verification can be in the form of a certificate from the training facility **or a registration
> card from the Ministry of the Attorney General**."

**Mandatory → appealable.** York publishes no page, no figure. **The answer is "it exists, ask your
caseworker for it, and a refusal is appealable" — not "York doesn't fund that."**
⚠ Note it is **per member of the benefit unit**, not per dog — Toronto's page says *"per dog, per
benefit-unit member"*; the province says per member. Do not publish a per-dog framing from the
province's text.

### Y418 — Medical Transportation — **ABSENCE OF PUBLICATION. CONFIRMED, BUT THE CITATION IS WRONG.**
⚠ **The pool cites Directive 7.7. The rule is in Directive 7.2 (Health benefits), Updated
2026-04-14.** I found it there and it is not in 7.7 at all. Verbatim:
> "Travel and transportation costs for medical treatment are paid when the costs **exceed $15 per
> benefit unit in a given month**."
> "The per kilometre rate for personal vehicle travel is 41 cents in North and Northeast Regions and
> **40 cents in the rest of Ontario**." *(York is "rest of Ontario" — the pool has this right.)*
> "**A monthly payment equivalent to a transportation pass can be issued** if the participant is
> required to attend on-going appointments."
> "Travel costs **may include the cost of meals and accommodation en route**, if necessary."

**Mandatory above $15/month → appealable.** ⭐ **And 7.2's mandatory list contains two more items
York publishes nothing about, which belong in the same absence-of-publication class:**
> "**The 25% consumer contribution for an assistive device is paid** for any member of a benefit unit
> if these costs are not otherwise reimbursed."
> "**The costs for batteries and repairs for mobility devices** such as wheelchairs are paid if these
> costs are not otherwise reimbursed by another source."
**A York family on OW paying the ADP 25% out of pocket, or paying for wheelchair batteries, is
paying for something OW must cover.** Add both to the batch as new absence-of-publication rows.

### Y419 — cooling devices — **ABSENCE. CONFIRMED, AND IT IS THE THIRD CLASS.**
**Directive 7.7, under `Discretionary benefits`, verbatim in a bullet list:**
> "electric beds to avoid bedsores for persons confined to a bed / **air conditioners for severe
> asthmatics** / electric breast pumps / layettes and baby supplies"

**Discretionary → NOT appealable**, exactly as the pool says. ⭐ **A cross-link nobody drew: "electric
breast pumps" sits in this same list — so York's Breast Pump Discretionary Benefit (batch 1, Y164e)
is the *local implementation of a provincial discretionary item*, which means the air-conditioner
item is a benefit York could implement and has not.** That is a better sentence than "absent": *"the
province lets a service manager fund an air conditioner for a severe asthmatic at its discretion;
York publishes nothing, and the only air-conditioner document York does publish tells housing
providers to restrict window units."*

**The three-way split the build must preserve, in one line each:**
- **Guide dog / medical transportation / ADP 25% / mobility-device repairs** — *"York doesn't
  publish it; it is a mandatory Ontario Works benefit; ask, and a refusal is appealable."*
- **Air conditioner** — *"discretionary province-wide, and York publishes nothing; ask, but there is
  no appeal."*
- **Hardship Fund (Y416)** — *"York genuinely does not have this."*

### Y416 — no York Hardship Fund — **ABSENCE. CONFIRMED, and I verified the substitute route first-party.**
**Directive 2.3 Emergency Assistance ("April 2026", Updated: May 20, 2026), 200 LOADED-OK, verbatim:**
> "Emergency assistance may be provided for a period of **not more than 48 days**; however, more
> than one payment may be issued within the 48-day period."
> "A person who receives emergency assistance does not have participation requirements and
> **cannot appeal decisions** regarding the provision of emergency assistance or the amount of
> assistance issued."
> "**Emergency assistance may not be provided to social assistance recipients**, tourists or visitors."

⭐ **Two corrections to the pool's framing, both from the directive itself:**
1. **The audience match is exact and it strengthens the substitution.** Toronto's Hardship Fund
   serves people **not** on OW/ODSP; Emergency Assistance is **only** available to people **not** on
   OW/ODSP. Same door, same crowd — so "York's nearest equivalent" is a fair thing to say.
2. **The 48 days is not a once-only.** Verbatim: *"Administrators may issue **multiple, discrete
   periods** of emergency assistance (where there is a break in assistance between periods), **in
   any six-month period**, based on their determination of need."* The pool implies a single 48-day
   window. It is not.
⚠ And the directive names the alternative for someone already on assistance: *"if a person in
receipt of social assistance is faced with an emergency situation where additional funds are
necessary, funds may be available through mandatory and/or discretionary benefits"* — **which routes
straight back into Y417/Y418.** The open phone question (is Emergency Assistance used in practice
for drug costs in York?) stands.

---

## Y401 + Y402 — YSSN Crisis and Safe Beds — **RECOVERED NV → BUILD-PROGRAM, AS ONE ROW, NOT TWO**

**⭐ The first-party page the sweep said did not exist, exists.** I found it by enumerating YSSN's
own sitemap: `yssn.ca/sitemap_index.xml` → `page-sitemap.xml` →
**`https://yssn.ca/crisis-services/310-cope/crisis-beds/` — 200 LOADED-OK, 101,662 B**, with
**`<lastmod>2025-03-30T20:42:45+00:00</lastmod>`** in YSSN's own sitemap. That is the first-party
dated signal both rows were missing. (⚠ 17 months old — carry it as medium, not high.)

**Six tests**
1. **Entity** — Your Support Services Network, York Region. 2. URL above, **200**, plus
   `yssn.ca/crisis-services/` **200 LOADED-OK**, plus both registry records re-loaded today
   (`centralhealthline.ca/displayService.aspx?id=218934` **200**; `…id=207506` **200**).
3. **Catchment** — York Region and South Simcoe (the registry's *"Counties: Regional Municipality of
   York; South Simcoe County"* / *"Counties: Simcoe ; York"*).
4. **In-population match** — YSSN's own page publishes **no eligibility gate**. The gate exists only
   in the Newmarket registry record, verbatim today: *"Individuals who are **16 years of age and
   older, with a mental disorder (diagnosis not required)** who are in crisis **with police
   involvement**, are able to be safely supported in the community, are not at risk of harming
   themselves or others, and are voluntarily willing to abide by the requirements of the safe bed
   program."*
   ⚠ **THE POOL DROPPED "WITH POLICE INVOLVEMENT" FROM ITS QUOTE, AND IT IS THE GATE.** The record's
   purpose sentence says the beds *"divert persons in a mental health and/or addictions crisis from
   **incarceration, the justice system**, and/or unnecessary hospitalization"*, and the case story
   YSSN publishes on its own page is of a man *"referred to the Safe Bed Program **by police**"*.
   **This is a justice-diversion bed.** A family calling 310-COPE without police involvement may not
   be eligible, and the row must say so or it sets up a failure moment.
5. **Contact** — **1-855-310-COPE (2673)**, TTY **1-866-323-7785**, live chat, 24/7. Verbatim from
   YSSN: *"Crisis and Safe Beds are accessible through our Community Crisis Response Service,
   310-COPE."* **No self-referral, no direct number, no walk-in.**
6. **Currency** — YSSN sitemap `lastmod` **2025-03-30**, first-party. (Registry legs: Aurora
   *"Last Updated: January 28, 2026"*; Newmarket *"Last Updated: February 22, 2023"* — three years
   stale, corroboration only.)

**⚠ THE ROW SHAPE MOVES, AND I AM OVERRULING THE POOL'S STATED REASON FOR SPLITTING THEM.** The pool
kept Aurora and Newmarket as two rows *"because the two records diverge on the one field that
matters most — Newmarket publishes an eligibility gate and Aurora publishes none."* **That
divergence is a registry artefact, not a service fact.** YSSN publishes **one** service, called
"Crisis and Safe Beds", with **no sites and no addresses at all**. Building two site rows would
publish a distinction the operator does not make — and would publish an address the operator
deliberately withholds: **the Newmarket record's postcode is "N1N 1N1", a placeholder for a
confidential address. Never publish it, and never publish a street address for a safe bed.**
**Build ONE row, first-party, route = 310-COPE, no addresses, gate attributed to the registry with a
phone flag.**

⭐ **The sibling-gap finding stands and is the useful half:** York's safe beds are **mental-health /
justice-diversion** beds. **There is no developmental-disability emergency safe bed in York.** The
bridge for a DD family is Streamlined Access's **"dual diagnosis (mental illness and developmental
disability)"** limb (Y001) — and that is the thing to tell the family.

---

## Y403 — Mary Centre — **RECOVERED NV → BUILD-PROVIDER (thin), AND THE YORK OFFER IS NARROWER THAN THE POOL GUESSED**

The pool held this at NV because *"the York-specific service list is not established"* and the
guessed `/services/` path 404'd. **I established it from the site's own link graph.**
`marycentre.com/how-we-help/` — **200 LOADED-OK, 1,013,979 B**, verbatim:

> "Over hundred (100) adults benefit annually from our **community connections services** in the
> Greater Toronto Area and the **Regions of Peel and York**."
> "…adults in the **Greater Toronto Area and Region of Peel** in Mary Centre homes with full-time
> support as well as supported independent living apartments."

**→ York gets COMMUNITY CONNECTIONS. York does NOT get Mary Centre homes.** The pool's guess — *"the
York offer is the residential / community-connections / respite side"* — is **half wrong on the half
that would hurt**: a family told Mary Centre offers residential support in York would be told
something false. Also verbatim: *"Some of our services, such as **respite, do require an additional
fee**"* — so respite is **not free**, which the pool listed under an unpublished cost.
**Route confirmed first-party:** DSO first, then *"Each person with a developmental disability who
has been involved with the local DSO and has been accepted for services is eligible for Passport
Program Funding… if you would like to **purchase services from Mary Centre** we can discuss the
various opportunities"* — **a Passport-purchasable provider**, which is the useful frame.
**Contacts:** support@marycentre.com · Toronto 416-630-5533 · Peel 905-866-6300 — **no York phone,
no York address** (Toronto office **M3K 1E5**, an M postal code, correctly excluded as a York
location). **Currency:** first-party, © 2012–2026 and a dated Executive Director Update.
**Verdict: BUILD-PROVIDER, thin, catchment "serves York from outside it", York service =
community connections only.** ⚠ Its existence means the **LifeShare / host-family absence is not yet
verified** — that stands.

---

## Y395 — CTN Family Fund — **DEPTH-EDIT (`loc_ctn_simcoe_york`), not a new row**

`ctnsy.ca/About-Us/CTN-Family-Fund.aspx` — **200 LOADED-OK 2026-08-20, 50,671 B**, content present.
Verbatim: *"Families of kids and youth with disabilities and developmental needs often face
additional costs… The CTN Family Fund helps address some of these pressures by providing modest,
financial support for essential needs not fully funded through other sources. **Support may be used
for items such as transportation to appointments, therapeutic or safety equipment and some
medications.**"* CTN is a registered charity, **Charitable Registration Number 830649141RR001** —
which is itself a verifiable first-party identifier the sweep did not record.
⏰ **The operational trap is the whole row:** *"If you are a family that would like to apply for
support from the CTN Family Fund, please **talk with one of your current service providers**."*
**A family cannot apply.** Same shape as ErinoakKids' Family Support Fund and as Inclusion Support
Services. **No cap, no criteria, no amounts published** — the gate is a provider's judgement plus an
internal policy on a provider-only hub. **Phone item: what is the cap and who decides?**
⚠ **Re-derived on disk 2026-08-20 09:15:04 EDT:** `loc_ctn_simcoe_york` is carried and says nothing
about CTN holding money for families. **DEPTH-EDIT is the right shape** — one CTN answer, not two.
Contact CTNfamilyfund@ctnsy.ca · 1-866-377-0286 · 13175 Yonge St., Richmond Hill L4E 0G6 (**L** ✓).
**Currency: site-level only** (live page in the permanent About Us tree, dated news items) —
**medium**, and I did not independently date the fund page itself.

## Y412 — adult incontinence products go in the green bin — **BUILD (depth fact, region-wide)**

`york.ca/search?search=incontinence` — **200 LOADED-OK, 198,078 B**, and the result set is complete
and uncapped: **"Results 1 - 5 of 5"**. The Region's Bindicator entry, verbatim:
**"Adult Incontinence Products — Please place this item in the green bin."**
A first-party, region-wide disposal instruction that **removes volume from a capped bag limit** —
the practical answer for a family in Whitchurch-Stouffville (3 free / 6 max), East Gwillimbury
(2 free + $2.30 tags) or Georgina, where no medical-waste exemption is published at all.
⚠ **Currency is site-level only** (footer © 2022–2026); the Bindicator is a live tool with no date.
**Ship it as a depth fact on the municipal waste rows (Y320–Y329), not as a program row** — there is
no eligibility, no application and no gate. ⭐ And keep the structural conclusion: **waste collection
is a lower-tier service in York while the Region runs processing and depots, so no regional
medical-waste exemption can exist** — that closes the tier question rather than leaving it open.

## Y411 — Personal Medical Information Kit, York Region Paramedic Services — **RECOVERED NV → BUILD (routing knowledge)**

`york.ca/health/paramedic-services/personal-medical-information-kits` — **200 LOADED-OK, 256,533 B**,
full body including an FAQ the sweep did not transcribe. Verbatim: *"The kit is designed to be
visible and easily accessible by paramedics or other emergency services."* · *"**The kits are being
distributed across York Region.** York Region residents may also receive their own kit by contacting
Access York at 1-877-464-9675… **Supplies may be limited, please call or email to arrange a pickup
time.**"* Pickup: **17150 Yonge Street, 1st and 3rd Floor Access York Service Counter** · **50 High
Tech Road, 3rd Floor, Richmond Hill**. Bulk: *"For requests of 11 copies or more, please email."*
⭐ **Two FAQ facts that make this a real answer for our population, neither in the pool:**
*"if emergency contacts are unable to make care-related decisions on your behalf, it is recommended
you also include your **Power of Attorney's** contact information"*, and the reassurance
*"**paramedics will still provide treatment**… The kit does not replace a thorough medical
assessment"*.
**Currency:** the page is live and describes active distribution in the present tense; the pool's
*"Updated June 2024"* is on the replacement **form**, not the page — **medium on current stock,
high on existence**. **NV discharged on existence; ship it as routing knowledge**, attached to the
vulnerable-persons-registry rows. ⭐ **Keep the cross-tier correction: File of Life is absent in all
seven municipalities swept and York Region runs the equivalent at the REGIONAL tier — reporting the
municipal absence alone would be true and misleading.**

---

# BATCH 2 — verdict summary (11 rows)

| verdict | n | items |
|---|---:|---|
| **BUILD-PROGRAM** | 3 | Y414a EEHB (York) · Y414b EHB (provincial, **file it provincially**) · Y401+Y402 **merged** YSSN Crisis and Safe Beds |
| **BUILD-PROVIDER** | 1 | Y403 Mary Centre (thin — York = community connections only) |
| **BUILD (routing knowledge / depth fact)** | 2 | Y411 Personal Medical Information Kit · Y412 green-bin instruction |
| **DEPTH-EDIT** | 1 | Y395 CTN Family Fund → `loc_ctn_simcoe_york` |
| **ABSENCE — confirmed** | 5 | Y415 FTEB · Y416 Hardship Fund · Y417 Guide Dog *(of publication)* · Y418 Medical Transportation *(of publication)* · Y419 cooling devices |

**NV recovery: 4 of 4** (Y401, Y402, Y403, Y411) — all four found a first-party leg the sweep missed,
three of them by **enumerating the operator's own sitemap or link graph** rather than guessing paths.

**Movement rate: 9 of 11 items moved (82%).** Only Y415 and Y417 confirmed exactly as filed.

## Items that MOVED — batch 2

| item | pool said | verified today |
|---|---|---|
| **Y414** | the health sentence "SURVIVES" | **three facts survive, one does not.** "dental and vision care" is mandatory only for **dependent children** (vision) and **children ≤17 in a First Nation community** (dental). Adult dental/vision are **discretionary → not appealable**. The handbook implies one entitlement where there are two classes |
| **Y414** | one row | **two rows** — and the EHB (open-ended, CPP/OAS/EI-triggered, high-drug-cost) is **provincial**, not a York row |
| **Y418** | rule is in Directive 7.7 | **it is in Directive 7.2.** 7.7 does not contain it |
| **Y418** | guide dog + medical transportation | **four items, not two** — 7.2 also makes the **ADP 25% consumer contribution** and **batteries/repairs for mobility devices** mandatory, and York publishes neither |
| **Y416** | 48 days | **48 days per period, and "multiple, discrete periods… in any six-month period"** |
| **Y416** | nearest route is EA | **and the audience matches exactly** — EA is available *only* to non-recipients, the same crowd Toronto's Hardship Fund serves |
| **Y401/Y402** | two rows; "no first-party YSSN page was loaded" | **one row. The first-party page exists** — `yssn.ca/crisis-services/310-cope/crisis-beds/`, sitemap `lastmod` 2025-03-30. **YSSN publishes no sites and no addresses**; the two-site split is a registry artefact |
| **Y402 gate** | "16+ with a mental disorder in crisis…" | **the quote drops "with police involvement"** — these are **justice-diversion** beds, and that is the gate |
| **Y403** | York offer = "residential / community connections / respite" | **community connections only.** Mary Centre **homes are Toronto and Peel**. And respite carries a fee |
| **Y411** | "Updated June 2024" is the page's currency | that date is on the **replacement form**; the page describes **active distribution** today. Plus two FAQ facts (POA, "paramedics will still treat") |
| **Y419** | absent | absent **as a York benefit**, and the province lists it as discretionary *beside* "electric breast pumps" — **which York DID implement**. So it is a benefit York could fund and has not |
| directive URLs | `71-financial-eligibility`, `74-employment-related-expenses…` | **both 404.** Live slugs are `71-summary-benefits`, `74-employment-and-participation-benefits` |

---

# PHONE LEDGER — both batches (no calls made)

1. **Housing with Supports — which door?** Call **each home** (21 numbers on york.ca). The Region
   says contact the home; Heritage's record says CHO (905-686-0159) *or* the home; Halsey's says
   hospitals and agencies. Ask: *who takes the application for a subsidised bed here?* Second
   question: **is the home wheelchair accessible** — CMHA says the CHO homes are not, and york.ca
   never mentions it.
2. **Housing with Supports — the money.** Access York **1-877-464-9675**: what is the current per
   diem and the monthly personal allowance? Both are load-bearing (the income test is *defined* in
   terms of them) and **neither is published anywhere**. Same call: **is the $10,000 asset limit from
   the 2021–22 Standards of Care still the figure?**
3. **York vision care caps.** Access York: are the **2014 MCSS amounts** ($42.20 frame, $68.50 SV
   CR39, $461.00 PALs 1.67) still what York pays in 2026?
4. **Adult Day Programs — the fee.** **1-877-464-9675 ext. 76079** (Christina Burns): what is the
   daily fee at Maple and at Keswick, and what are the subsidy criteria?
5. **Breast Pump Discretionary Benefit — the cap.** Access York: is there a maximum, and does it
   cover purchase as well as rental?
6. **Employment Ontario SSM — the contract.** ⚠ **STAYS PHONE, unresolved by design.** EOWorks
   **1-888-353-8140** or ServiceCentre@eoworks.ca: **who holds the York catchment SSM contract
   today?** The only dated artefact (eSCRIBE 2022-09-08) gives *"April 2022 – March 2024 + 2 years
   extension period"*, which expired in March 2026; WCG's own page claims the role in the present
   tense and is undated. Two agents hit the same wall on the same document. **Do not infer.**
7. **Sutton dental — availability, not existence.** Access York **1-877-464-9675 ext. 74388**:
   the Sutton clinic is named in the Region's own April 2026 fact sheet but appears on no web page —
   *what days does it run and does it take children 0–17?* **Downgraded from OPEN to a confirm.**
8. **LOFT Crosslinks van — is the text line live?** **416-274-4972** / 1-866-553-4053. Low cost,
   and a dead dispatch number is a real failure moment. Not a hold.
9. **York Emergency Assistance and drug costs.** Access York: is Emergency Assistance used in
   practice to cover prescription or medical-supply costs for someone not on OW/ODSP? This is the
   only thing standing between "York has no Hardship Fund" and a usable substitute.
10. **CTN Family Fund — the cap.** CTNfamilyfund@ctnsy.ca: what is the maximum, what are the
    criteria, and can a family ask a provider to apply on their behalf?
11. **Personal Medical Information Kits — stock.** Access York: are kits currently in stock at both
    pickup sites? The page itself says *"Supplies may be limited."*
12. **YSSN Crisis and Safe Beds — the police gate.** **1-855-310-COPE (2673)**: can a family reach a
    safe bed **without** police involvement? The registry gate says "with police involvement" and
    YSSN's own page says nothing. This decides whether we can offer it to a caregiver at all.

---

*Verified by V1, 2026-08-20. Every URL status above is today's, loaded by me. Every disk claim
carries the clock time it was read and was re-derived, not inherited. No files under `data/` were
edited.*
