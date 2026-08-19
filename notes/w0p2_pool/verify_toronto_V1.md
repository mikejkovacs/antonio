# Verifier V1 — City of Toronto municipal cluster (W0 Part 2)

**Verified live 2026-08-19.** Every URL below was loaded by me today; the status recorded is
today's status, not the sweep's. Where a fact moved, the move is stated, not smoothed over.

Scope: the City's discretionary/mandatory benefit menu (A), Homemakers and Nurses (B),
Every Child Belongs (C), Wheel-Trans Travel Training (D), Toronto Community Crisis Service (E),
Habitat Services (F), AIS operational depth (G).

## Verdict summary

| verdict | n | items |
|---|---:|---|
| BUILD-PROGRAM | 9 | A1 Guide Dog · A3 Medical Transportation · A4 Dental & Dentures (OW/Accerta) · A8 Extended Health on leaving OW · A9 Funeral and Burial · A10 TESS Cooling Device · B Homemakers & Nurses · C Every Child Belongs · E Toronto Community Crisis Service |
| BUILD-PROGRAM (+ provider row) | 2 | D Wheel-Trans Travel Training · F Habitat Services |
| DEPTH-EDIT | 5 | A0 governing rule → new rows + `prog_toronto_hardship_fund` · A2 Special Diet → `prog_special_diet_allowance` · A5 Eyeglasses → `prog_toronto_tess_medical_items` · A7 other-source health supports → new EHB row · A11 caps/exclusions → `prog_toronto_tess_medical_items` · G AIS → `prog_toronto_adapted_inclusive_rec` |
| REJECT | 2 | A6 Medication (already carried provincially) · Air Conditioner Assistance Program (65+ / pregnancy streams, no disability hook) |
| PHONE | 3 | see the phone ledger at the end |

**Nothing here is low confidence.** Two facts are carried at medium and are labelled.

---

# A. The City's benefit menu

## A0. The governing rule — ⚠ THE QUOTED SENTENCE IS NOT ON THE PAGE

**Verdict: DEPTH-EDIT — carry the real sentence, on every new TESS row and on `prog_toronto_hardship_fund`.**

The dossier's governing quote — *"Discretionary benefits extend to both Ontario Works and ODSP
recipients"* — **does not appear on the City's directive.** I pulled the page's full text today.
The City's actual sentence is:

> "Discretionary benefits can only be granted to persons in receipt of OW or Ontario Disability
> Support Program. the issuance of these benefits is discretionary with eligibility criteria and
> procedures for each benefit. The caseworker must discuss any requests for an item not defined as
> a discretionary benefit in OW Regulation 59 with a Supervisor, Direct Program (SDP), and the
> benefit can only be authorized with the SDP's approval."
> *(lowercase "the" is the City's own typo — reproduced, not corrected)*

The **fact** the sweep drew from it is right (ODSP recipients are in). The **framing is wrong in a
way that matters to a caregiver**: the City's sentence is primarily a *closed door* — "can only be
granted to persons in receipt of". A low-income Toronto family not on OW or ODSP gets nothing from
this menu and must be routed to the Hardship Fund (416-338-8888, option 3). Writing it as "extends
to" tells a family to ask for something they cannot have.

Also verbatim, and worth carrying: *"Legislation allows for the provision of other special
services, items or payments which are health-related where if they were not provided, it would
result in a detriment to the health of the participant or a member of the benefit unit. These
discretionary health-related benefits are cost-shared 80/20."*

**A second structural correction.** The dossier calls this "the City's discretionary-benefit menu…
~12 items". The City's own directive splits it three ways, and most of the assignment's items are
**mandatory**, not discretionary:
- **Mandatory** (verbatim list): Prescription Drug Benefits · Dental and Vision Care for dependent
  children · Diabetic supplies · Medical Transportation · Surgical Supplies and Dressings ·
  **Guide Dog Benefit** · Employment Start-Up Benefits · Batteries and necessary Repairs for
  Mobility Devices · Child Care Start Up Costs · Transition Child Benefit
- **Discretionary** (verbatim list): dental services for adults · prosthetic appliances including
  vision care for adults · funerals and burials and the extraordinary costs of transporting a
  deceased person · other item, service or payment as authorized by the ministry, including
  equivalent funds for utility and/or heating arrears (+ Newborn Child Allowance). Plus:
  *"Employment and Social Services grants equivalent benefits to vocational training and
  retraining, travel and transportation."*
- **Neither** — TESS-administered programmes with their own pages: Medical Items/Devices/Supplies,
  Cooling Devices, Special Diet, Extended Health Benefit, Hardship Fund.

Guide Dog and Medical Transportation are **mandatory entitlements**, not discretion. That is a
better answer for a family: it is not a favour, and a refusal is appealable
(Appeals Review Unit **416-397-0292**).

### The single best source the sweep under-used

`https://www.toronto.ca/community-people/employment-social-support/health-support/` —
**Date modified: May 13, 2026** — **LOADED-OK today**. It is the consumer-facing enumeration of the
entire menu (Hardship Fund · dental · dentures · eyeglasses · funeral · medication · guide dogs ·
extended health on leaving OW · medical transportation · special diet · other-source supports),
and it is **eight years fresher than the 2018 directives the sweep leaned on**. Every A-item below
is anchored on it *and* on its directive.

**Currency posture confirmed (critic §1.4 upheld).** The stale-directive warning really was
inverted: $84/month and the $250 special-diet cap are both reproduced on the 2026-05-13 consumer
page. Old page, current figures.

### URL load status — A cluster, all checked 2026-08-19
| URL | status |
|---|---|
| `.../employment-social-support/health-support/` | **200 LOADED-OK**, Date modified 2026-05-13 |
| `.../assistance-through-ontario-works/policies-and-procedures/` | **200 LOADED-OK** |
| `.../policies-and-procedures/benefits-mandatory-and-discretionary/` | **200 LOADED-OK**, mod. 2018-10-02 |
| `.../policies-and-procedures/guide-dog-benefit/` | **200 LOADED-OK**, **updated 2022-09-28** |
| `.../policies-and-procedures/medical-transportation/` | **200 LOADED-OK**, mod. 2019-04-01 |
| `.../policies-and-procedures/special-diet/` | **200 LOADED-OK**, mod. 2018-03-20 |
| `.../policies-and-procedures/dental-services/` | **200 LOADED-OK** |
| `.../policies-and-procedures/extended-health-benefit/` | **200 LOADED-OK**, mod. 2024-01-10 |
| `.../policies-and-procedures/funerals-and-burials/` | **200 LOADED-OK**, mod. 2024-01-25 |
| `.../health-support/medical-supplies-and-devices/` | **200 LOADED-OK**, mod. 2026-06-30 |
| `.../health-support/eligible-emergency-dental-procedures/` | **200 LOADED-OK** |
| `.../wp-content/uploads/2017/11/99ad-special-diet-schedule-2014-tess.pdf` | **200, application/pdf** (a 2014 form) |
| `.../support-for-people-in-financial-need/air-conditioning-assistance-for-low-income-seniors/` | **200 LOADED-OK**, mod. 2026-08-10 |
| `https://www.donvalleylegal.ca/blog/discretionary-benefits-.../` | not re-fetched — **not relied on**; every A-item below is now City-sourced |

Contact, whole cluster: **TESS 1-888-999-1142** · Application Support Centre **416-338-8888**
(option 3 medical items/cooling, option 4 funerals) · Appeals Review Unit **416-397-0292**.

---

## A1. Guide Dog Benefit — **BUILD-PROGRAM** (`prog_toronto_guide_dog_benefit`)

**Six tests**
1. **Entity** — City of Toronto, Toronto Employment & Social Services; an Ontario Works *mandatory*
   benefit under O. Reg. 134/98 s.55. Independently verifiable: it has its own City directive page
   *and* its own section on the 2026-05-13 consumer page.
2. **URLs, loaded today** — parent `.../health-support/` **200 LOADED-OK** (mod. 2026-05-13);
   child `.../policies-and-procedures/guide-dog-benefit/` **200 LOADED-OK**
   (**"Page Updated: September 28, 2022"** — the sweep recorded "not separately dated"; it is dated).
3. **Catchment** — City of Toronto (TESS is the OW delivery agent for the single-tier city).
4. **In-population match, quoted eligibility** —
   > "People receiving Ontario Works who, due to a disability, have a specially trained dog
   > certified for use as a guide, hearing or service dog can apply for this benefit."

   Directive text: *"any client, spouse or dependant who, due to a disability, has a specially
   trained dog certified for use as a guide, hearing or service dog"*. **Not vision-only** —
   hearing and service dogs are named.
5. **Contact** — TESS 1-888-999-1142; applied through the assigned OW caseworker.
6. **Current operation** — consumer page modified 2026-05-12/13 carries the live $84 figure;
   directive updated 2022-09-28.

**⚠ Two facts the sweep did not have, and one it got slightly wrong**

**(a) There is a second documentation route.** Verbatim: *"You will need to provide your dog's
certificate from the accredited training facility **or a registration card from the Ministry of the
Attorney General**."* Nobody in the sweep captured the MAG alternative. For a family with a dog that
was not trained at an ADI/IGDF school, that second route is the whole answer.

**(b) The City publishes what "accredited training facility" means** — verbatim:
> "For guide dogs, a facility that is listed in the Blind Person's Rights Act, a facility that is a
> member and meets the minimum standards of Assistance Dogs International, or a facility that is a
> member and meets the minimum standards of the International Guide Dog Federation.
> For hearing and service dogs, a facility that is a member and meets the minimum standards of
> Assistance Dogs International."

**(c) The litigation layer — verified, and narrower than the brief states.**
*Ontario (Minister of Children, Community and Social Services) v. Robinson-Cooke*, **2024 ONSC 3556
(Div. Ct.), decided 2024-07-18**, upheld the HRTO's finding that the accreditation requirement is
discriminatory on the basis of disability, contrary to the Human Rights Code — because the single
accrediting body has no Ontario location certifying service dogs for people with mental-health
disabilities (outside veterans/first responders). The **Court of Appeal denied leave 2025-02-28**
(COA-24-OM-0263). Sources: Income Security Advocacy Centre (posts dated 2024-08-15 and 2025-03-10),
CanLII citation, CBC coverage of a claimant still not receiving the benefit.

**The precision correction:** the case was against the **provincial ODSP** Guide Dog Benefit, not
the City's OW benefit. The City's OW benefit is a *separate* benefit that **applies the identical
accreditation gate and still publishes it today** (2026-05-13). So the two-layered answer stands,
but must be written accurately:

> *The rule as written: the dog must be certified by an accredited training facility, or registered
> with the Ministry of the Attorney General. The rule as challenged: in 2024 the Divisional Court
> upheld a Human Rights Tribunal finding that this accreditation requirement discriminates against
> people with mental-health disabilities, and the Court of Appeal refused to revisit it in February
> 2025 — the case was about ODSP's version of the benefit. Toronto's Ontario Works page still lists
> the accreditation requirement as of May 2026. If the person you care for has an owner-trained
> service dog, apply anyway, keep the refusal in writing, and ask a legal clinic about it — this is
> live ground, not settled ground.*

**Field-ready.** Name: Guide Dog Benefit (Toronto Ontario Works). Catchment: City of Toronto.
Ages: none published. Value: **$84.00 per month, per dog, per benefit-unit member**, reviewed every
12 months; *"No receipts with respect to the care provided to the dog are required."* Route: speak
to your OW caseworker with the certificate or MAG registration card. Confidence: **high**.

---

## A2. Special Diet Allowance — **DEPTH-EDIT (`prog_special_diet_allowance`)** — moved from SHIP

**We already carry it.** `prog_special_diet_allowance` is a live provincial row with the $250/month
cap, the certifier list, the schedule mechanics and Form 3111E already modelled. The sweep proposed
SHIP because it read the Toronto page in isolation. Toronto adds **no local rule of its own** — the
certifier list and the $250 cap on the City page are the provincial rule restated. Building a second
row would duplicate a row and split a caregiver's answer in two.

Three Toronto-side facts worth adding as depth, all verified today:
- Verbatim, and not in our row: *"Within 90 days of your Special Diet Allowance ending, a letter and
  new Application for Special Diet Allowance form will be mailed to you. You can reapply if
  necessary."* — a re-application prompt families miss.
- Verbatim: *"Your caseworker will review your eligibility for Special Diet Allowance at least once
  every 12 months."*
- Verbatim cap: *"the cumulative total of the Special Diet Allowance cannot exceed the maximum of
  $250 per month"* — confirms our row, from a second jurisdiction's page.

⚠ **The schedule the City links is a 2014 form** (`99ad-special-diet-schedule-2014-tess.pdf`,
**200 today, application/pdf**, uploaded 2017). Do not present it as the current per-condition
amounts; our provincial row's schedule is the better source. Confidence: **high** on the depth
facts, **medium** on the linked PDF's currency (deliberately not used).

---

## A3. Medical Transportation — **BUILD-PROGRAM** (`prog_toronto_medical_transportation`)

**Six tests**
1. **Entity** — OW *mandatory* benefit (O. Reg. 134/98 s.55(1) health benefits), TESS-administered.
2. **URLs** — parent `.../health-support/` **200 LOADED-OK** (2026-05-13); child
   `.../policies-and-procedures/medical-transportation/` **200 LOADED-OK** (mod. **2019-04-01**).
3. **Catchment** — City of Toronto.
4. **Quoted eligibility** — consumer page, verbatim: *"People receiving Ontario Works may be issued
   money for transportation costs to attend medical appointments. This is available if: you have
   regular appointments with a doctor, dentist or other health professional, or you are attending an
   addiction treatment program, your transportation costs are $15.00 per month or more, and your
   transportation costs are not already being covered."* Directive: *"the cost of transportation
   that is reasonably required in any month for medical treatment for members of the benefit unit
   and that is not otherwise reimbursed … if the cost of that transportation in the month is $15 or
   more."* The designated-professional list is published in full (physician, optometrist,
   occupational therapist, physiotherapist, dentist, denturist, dietician, midwife, nurse,
   pharmacist, speech language pathologist, audiologist, psychologist, chiropractor, chiropodist,
   podiatrist and others).
5. **Contact** — 1-888-999-1142; issued via caseworker.
6. **Current operation** — restated on a page modified 2026-05-13.

**⚠ The cap, and the refresh trigger — CONFIRMED, and re-sited.** The cap is **not** on the
directive (which carries no maximum at all). It is on the consumer page, verbatim:
> "The maximum monthly amount of medical transportation benefit that a person may receive when
> taking public transit cannot be more than the cost of a TTC Monthly Pass."

The TTC Monthly Pass is **discontinued 2026-08-31**. So: **the cap's denominator ceases to exist in
12 days and the City has not re-denominated it.** Record as a hard refresh trigger, **September 2026**,
on this row *and* cross-referenced from `prog_toronto_fair_pass`. Phrase the row so it is true in
both windows — e.g. "capped at the cost of a TTC monthly transit pass; the TTC retires the monthly
pass on 2026-08-31 in favour of fare capping, and the City has not yet published a replacement
ceiling, so ask your caseworker what the current monthly maximum is."

**Two operational facts nobody captured**, both verbatim and both caregiver-load-bearing:
- **Taxi route:** *"If you cannot take public transit because of medical reasons, you can arrange
  for taxi service instead. Before you make taxi arrangements, ask your health professional to write
  in the note that, due to medical reasons, you need to take a taxi to your appointments. Provide
  this note to your caseworker so that funds may be issued to you **in advance** of your medical
  appointments."* Note the TTC-Pass cap is written as applying *"when taking public transit"* — the
  taxi stream is not obviously bound by it. **→ PHONE ledger.**
- **Review cycle:** *"Medical transportation is reviewed every six months or when there is a change
  in the number of medical appointments, whichever occurs first."*
- **The trap** (directive, verbatim): *"If transportation needs are being met by another means such
  as employment benefits to participate in an Ontario Works activity, or issuance of TTC tokens, no
  additional funds will be issued."*

Value: reimbursement, $15/month floor, capped as above. Route: caseworker + a note from the health
professional stating appointment frequency. Confidence: **high** (**medium** only on what the cap
becomes after 2026-08-31).

---

## A4. Dental and dentures (Ontario Works / Accerta) — **BUILD-PROGRAM** (`prog_toronto_ow_dental_dentures`)

Distinct from `prog_toronto_public_health_dental` (Toronto Public Health clinics / CDCP), which we
already carry. This is the **social-assistance** dental stream, administered by AccertaClaim
Servicorp Inc.

**Six tests**
1. **Entity** — TESS, delivered by Accerta under the City's Dental Services directive.
2. **URLs** — `.../health-support/` **200 LOADED-OK** (2026-05-13) ·
   `.../policies-and-procedures/dental-services/` **200 LOADED-OK** ·
   `.../health-support/eligible-emergency-dental-procedures/` **200 LOADED-OK**.
3. **Catchment** — City of Toronto.
4. **Quoted eligibility — the disability hook is explicit and unusual:**
   > "Through Ontario Works/Emergency Assistance, adults (18 years and older, including adult
   > dependents), as well as **dependents 18 years and older whose parent is receiving Ontario
   > Disability Support Program (ODSP)**, are eligible for emergency dental treatments."

   And the rule that surprises families, verbatim:
   > "Note: Adult dependents (aged 18 and up) of people receiving ODSP are covered by **Ontario
   > Works** for dental instead of by ODSP."

   Directive: *"Emergency Dental Program for Adults in receipt of Ontario Works (OW) Emergency
   Assistance (EA) and dependents 18 years and older of Ontario Disability Support Program (ODSP)
   clients… a limited emergency program geared to adult social assistance recipients, 18 years of
   age and older."*
5. **Contact** — 1-888-999-1142; **appeals 416-397-0292** (named on the page for dental/denture
   denials specifically).
6. **Current operation** — *"Eligibility records for each OW, EA and ODSP clients and his/her
   dependents are provided to Accerta on a **daily basis**"*; coverage is automatic on becoming
   eligible, with no application. Page mod. 2026-05-13.

**Field-ready.** Covers emergency dental treatment; dentures; replacements, repairs and relines; lab
fees and exams. Amounts from the eligible-procedures page (sweep-captured, page **200 today**):
complete upper $469 · complete lower $577 · partial upper $482 · partial lower $506 · replacement
once per 5 years · repairs capped $88 per denture per 12 months · relines once per 36 months.
**Two hard operational rules, verbatim:** *"Employment and Social Services does not reimburse dental
costs"* and *"Denture costs cannot be reimbursed"* — the dentist/denturist must get **pre-approval**
first. Tell the dentist you are on assistance and bring the Statement of Assistance and Health Card.
Children 0–17 go to Healthy Smiles Ontario instead (1-844-296-6306). Confidence: **high**.

---

## A5. Eyeglasses / vision care for adults — **DEPTH-EDIT (`prog_toronto_tess_medical_items`)** — moved from NEEDS-VERIFICATION

The sweep's settling fact was "the City's own eligibility prose, which the finder never obtained".
**I obtained it today**, so the record is closed — but it closes as depth, not as a row: our Medical
Items row already says it covers eyeglasses, and the Hardship Fund row already names eyeglasses.
A third row would fragment one answer across three.

Verbatim eligibility:
> "People receiving Ontario Works Assistance/Emergency Assistance, dependents aged 18 and older
> whose parent is receiving Ontario Disability Support (ODSP) and low-income Toronto residents who
> cannot afford the cost of eyeglasses can apply for this benefit."

Depth to add (all verbatim-sourced, page mod. 2026-05-13): the benefit is a **voucher faxed to City
Optical**, not cash — *"your caseworker will fax a voucher for eyewear to City Optical"*; usable at
**all City Optical locations**; **905-713-4033**; ODSP adult dependants go through the *parent's ODSP
caseworker*; non-recipients go through the Hardship Fund. Eye exams: OHIP covers one major exam
every 12 months under 20 and 65+, and *"People between 20 and 65 can get a free eye exam, once every
24 months if they are receiving Ontario Works or Ontario Disability Support Program"* — a
20-to-64 gap-filler that is exactly our population. Confidence: **high**.

---

## A6. Medication — **REJECT (already carried)**

The City's medication text is a pointer, not a benefit: *"People receiving Ontario Works/Emergency
Assistance automatically qualify to have the cost of their prescription medications covered under
the Ontario Drug Benefit Program."* We already carry `prog_odb` and `prog_trillium_drug`. No City
eligibility rule of its own, no City money. **Routing knowledge, not a row.**
Worth carrying as depth on the new Extended Health row (A8): the ODB→Trillium hand-off on leaving
OW, and *"Ask your caseworker if you need help paying the Trillium Drug Program deductible"* —
the City will cover the Trillium deductible, which is a real and unadvertised fact.
(⚠ the City's own page has a broken/garbled link in this section — do not copy its URL.)

---

## A7. Health-related supports from other sources — **DEPTH-EDIT (fold into A8's row)**

Not a programme; a City-published routing list, verbatim heading *"Other Health-Related Support for
People Receiving Social Assistance"*: the Ministry of Health *"provides some health care services
free of charge to people who receive Ontario Works"* — **ambulance fees**, dental care for children,
eye exams, and **physiotherapy services at OHIP-funded clinics**. The ambulance-fee waiver is the
one families are surprised by (a co-payment bill arrives and they pay it). Confidence: **high**.

---

## A8. Extended health coverage on leaving Ontario Works — **BUILD-PROGRAM** (`prog_toronto_extended_health_benefit`)

Three named streams on one page. Build as one row with three branches — they share a route
(the caseworker, *before* the file closes) and a failure mode (nobody tells you).

**Six tests**
1. **Entity** — TESS; O. Reg. 134/98 s.58/59 (reproduced on the directive).
2. **URLs** — `.../health-support/` **200 LOADED-OK** (2026-05-13) ·
   `.../policies-and-procedures/extended-health-benefit/` **200 LOADED-OK** (mod. **2024-01-10**).
3. **Catchment** — City of Toronto.
4. **Quoted eligibility** — directive: *"Eligible for social assistance in the month preceding
   application for these benefits"* and *"Cost of the requested health benefit exceeds the amount of
   excess income."* Consumer page, per stream:
   - **Extended Employment Health Benefit** (leaving OW for employment income): *"Your eligibility
     will depend on whether your employer covers your health benefits."* Regulation: eligibility runs
     six months and *"the administrator may extend the period… by an additional six months if the
     administrator is satisfied that not to do so may be harmful to the health of a member of the
     benefit unit or may jeopardize the employment of a member of the benefit unit"* → **up to 12
     months**; ODB for the first six, then Trillium (with the deductible payable by the City).
   - **Extended Health Benefit** (leaving OW for other income): *"Your eligibility will depend on the
     cost of the medically-based items you need and the amount of your income and assets."*
     ⚠ hard timing rule, verbatim: *"If you require a medical item within the **first month** of
     leaving Ontario Works, provide your caseworker with proof… If your file has been closed for
     longer than one month, you can apply for coverage through Toronto's Hardship Fund."*
   - **Employment Health Benefit for people in Better Jobs Ontario** — ongoing during training;
     *"You are no longer eligible for this benefit after the training program finishes, or if you
     leave the training program early."*
5. **Contact** — 1-888-999-1142, via the caseworker while the file is still open.
6. **Current operation** — restated on a page modified 2026-05-13; directive 2024-01-10.

**Why it belongs to us.** It is income-based with an explicit disability hook: what it carries
forward is *"Help paying for medical supplies and special devices"*, ADP co-payments, mobility-device
batteries and repairs, medical transportation and routine eye exams. It is the single benefit most
likely to be lost the month a caregiver or a disabled adult starts working. Confidence: **high**.

---

## A9. Funeral and Burial Assistance — **BUILD-PROGRAM** (`prog_toronto_funeral_burial`)

Confirmed symmetry gap: `prog_halton_funeral_burial` ships and Toronto does not.

**Six tests**
1. **Entity** — TESS, Client Special Services Unit / Funeral Services Unit; OW discretionary benefit
   (named verbatim in the City's discretionary list).
2. **URLs** — `.../health-support/` **200 LOADED-OK** (2026-05-13, the accordion the sweep could not
   expand — I have its full text) · `.../policies-and-procedures/funerals-and-burials/`
   **200 LOADED-OK** (mod. 2024-01-25). ✅ **The sweep's open "NEEDS BROWSER #3" is closed** — the
   accordion content is served in the page body at `?accordion=funeral-expenses`; it needed a
   different URL, not a browser.
3. **Catchment** — deceased **Toronto residents**.
4. **Quoted eligibility** — *"This benefit is available for those who pass away while receiving
   assistance from Ontario Works (OW) or Ontario Disability Support Program (ODSP), as well as for
   deceased Toronto residents who do not have enough money in their estate to cover funeral
   expenses."* Directive: *"…who do not have sufficient funds in their estate to fully cover the cost
   of a basic funeral, burial and/or cremation."* **Not restricted to social assistance recipients**
   — same as Halton's, and the ODSP clause is the direct hook for us.
5. **Contact** — **416-338-8888, option 4**; Mon–Fri 8:30 a.m.–4:30 p.m.
6. **Current operation** — page modified 2026-05-13; a named unit, a named option-number, a stated
   after-hours procedure.

**The order-of-operations rule — this is the whole value of the row** (verbatim):
> "must authorize services **before** you sign a contract with a funeral service provider or
> cemetery"

and, if the death happens after hours or on a weekend, *"you must advise the Funeral Service
Provider that you plan to apply for financial help from Toronto Employment and Social Services on
the next business day."* If the deceased **was** on OW/ODSP the route is different: go to the funeral
provider directly and tell the Funeral Director, who contacts the Client Special Services Unit.

**Two facts a grieving family must not be surprised by**: TESS *"is entitled to recover any money
paid for funeral services from assets/income of the deceased person. For example, bank accounts,
Canada Pension Death Benefit or Life Insurance"*, and *"The Funeral Services Unit will mail a
'Letter of Intent' to all recovery sources."*

**Amounts are not published** — the page says only *"in accordance with the established rates"*
(covering funeral services, burial including opening/closing the plot, and cremation including
interment in a pre-owned or cemetery-provided plot or scattering). **→ PHONE ledger.**
Confidence: **high** on eligibility, route and rules; the value field ships with no dollar figure.

---

## A10. Free portable air conditioner (TESS Cooling Devices) — **BUILD-PROGRAM** (`prog_toronto_cooling_device`)

**⚠ The sweep's unresolved conflict #1 is RESOLVED: there are two different programmes.**
`03_cmsm_extract.md` §2299 could not reconcile "open, medical conditions" against the picker's
"CLOSED, seniors/pregnant/infants only". Both were right, about different things:

| | TESS **Cooling Devices** | **Air Conditioner Assistance Program** |
|---|---|---|
| page | `/health-support/medical-supplies-and-devices/` (mod. **2026-06-30**) | `/support-for-people-in-financial-need/air-conditioning-assistance-for-low-income-seniors/` (mod. **2026-08-10**) |
| gate | prescription + qualifying **medical condition** | **65+** as of 2026-12-31 with self-identified medical need, **or** pregnant / parent of an infant under 1 |
| also | any age; OW/ODSP or low-income | must live in an apartment **3+ storeys**; LIM thresholds $30,255 (1 person) → $95,675 (10) |
| verdict | **IN SCOPE — build** | **REJECT — out of scope** (65+-only stream; the pregnancy/infant stream has no disability hook) |

**Six tests (TESS Cooling Devices)**
1. **Entity** — TESS, delivered *"through our delivery partner"*.
2. **URL** — `.../health-support/medical-supplies-and-devices/` **200 LOADED-OK**, Date modified
   **2026-06-30**. (Both the stored `/support-for-people-in-financial-need/health-support/…` variant
   and the live `/employment-social-support/health-support/…` path return **200** — no repoint needed.)
3. **Catchment** — Toronto residents.
4. **Quoted eligibility — materially stricter than the sweep recorded.** The sweep captured only
   the condition list. The gate is a *prescription plus a severity test*, verbatim:
   > "A prescription from a physician or nurse practitioner with a diagnosis is required. The
   > diagnosis must indicate that a cooling device is required to control the room
   > temperature/humidity as part of a treatment plan, and failing to provide this care would result
   > in a hospitalization or severe risk to life."

   Conditions named: *"cancer · chronic heart or chronic lung conditions such as Chronic Obstructive
   Pulmonary Disease (COPD) · heart or neurological conditions · HIV · people on dialysis · **people
   with chronic mental disorders on medication** · severe asthma"*. Exclusion, verbatim:
   *"Toronto Employment & Social Services does not cover the cost of a central air conditioner or
   ceiling fans."*
5. **Contact** — OW/ODSP via caseworker; everyone else **416-338-8888 option 3**.
6. **Current operation** — 2026 window named with 2026 dates on a page dated 2026-06-30.

**Value:** *"In 2026, eligible residents will receive a portable air conditioner unit purchased and
installed by the City of Toronto through our delivery partner. There is no cost to the resident to
receive the unit or to have it installed."* Frequency: *"Eligible residents may apply for cooling
benefits for their household once every four years, without exception."*

**Phrase true in both windows.** The window is **May 1 – July 31**; today (2026-08-19) it is
**closed**, and the City has published only 2026 dates so far. Ship it as:
> *The City gives out free portable air conditioners, delivered and installed at no cost, to people
> whose doctor or nurse practitioner prescribes one for a medical condition. Requests are only taken
> in a summer window — May 1 to July 31 in 2026 — and one household can get a unit once every four
> years. The window is closed for this year; the City has published a May-to-July window each
> season, so plan to call in early May and have the prescription ready before you do.*

Refresh trigger: **April 2027** — confirm the next window's dates. Confidence: **high**.

---

## A11. Item-level caps and named exclusions — **DEPTH-EDIT (`prog_toronto_tess_medical_items`)**

Re-verified today on a page modified 2026-06-30. Our row carries the ADP co-pay mechanic and the
institutional exclusion but none of the caps. Add: *"People receiving Ontario Works Assistance or
Ontario Disability Support Program (ODSP) can apply"*; the exclusion verbatim — *"No funding
available for any medical benefits or supplies to persons residing in institutions such as
Long-Term Care Homes, Homes for the Aged, Jails, Convalescent Homes, Treatment and Special Care
Facilities, Group Homes, Long Term, or Chronic Care Facilities"*; and the frequency caps (blood
pressure monitor 2 yrs · breast prostheses 2 yrs · compression stockings two pairs per 6 months ·
orthotics 3 yrs · hearing aids 5 yrs · mastectomy bras 12 months · medical alert bracelet 2 yrs ·
wigs 1/yr · diabetic socks 6 months · CPAP tubing and filters 6 months, masks annually · temporary
ostomy supplies up to 6 months), plus the named non-coverage (fitting fees for braces/splints;
ceiling track lifts; central AC; ceiling fans).

⚠ The one that reroutes a family: **incontinence supplies are not covered for dependent children
under 18** — the City redirects to Easter Seals Ontario. Our row does not say this, and a parent of
a child in diapers is exactly who reads it.

---

# B. Homemakers and Nurses Services — **BUILD-PROGRAM** (`prog_toronto_homemakers_nurses`)

Fills the open `homemaking_support` cell. Confirms the sweep exactly; nothing moved.

**Six tests**
1. **Entity** — City of Toronto, Seniors Services & Long-Term Care; delivered through community
   agency contracts under the provincial *Homemakers and Nurses Services Act*, with the City as
   delivery agent.
2. **URLs** — parent (City disability index)
   `.../city-services-for-people-with-disabilities/` **200 LOADED-OK**; child
   `.../children-parenting/seniors-services/seniors-health-services/homemakers-and-nurses-services/`
   **200 LOADED-OK**, **Date modified January 21, 2026**.
3. **Catchment** — *"Must be a resident of the City of Toronto"* / *"Live in a self-contained unit
   within the City of Toronto"*.
4. **Quoted eligibility — the whole published list, confirmed verbatim today:**
   > "18 years of age or over (priority is given to applicants who are seniors)" ·
   > "Must be a resident of the City of Toronto" ·
   > "Have limited income and limited liquid assets, as determined by a financial assessment" ·
   > "**Have a physical disability or mental condition that a physician confirms, in writing, is not
   > expected to improve; OR are sixty-five years of age or over and have a sustained or periodic
   > impairment**" ·
   > "Is unable to carry out homemaking tasks that are necessary to maintain independence, health and
   > well-being" ·
   > "Have a stable medical and/or mental health status, is compliant with a medically recommended
   > treatment plan, and is able to self-direct their care" ·
   > "Unable to access homemaking assistance through other formal or informal supports" ·
   > "Live in a self-contained unit* within the City of Toronto" ·
   > "Live in a home that does not pose an environmental risk to service providers"

   **The 65+ clause is an alternative route, not a gate.** 18-plus with a physician-confirmed
   non-improving condition is a first-class eligibility path — so this is in scope despite the
   `/seniors-services/` URL. That URL placement is precisely why every disability-shaped crawl
   misses it, and it is the reason to carry the row.
5. **Contact** — **416-392-8579**.
6. **Current operation** — page modified 2026-01-21; a live intake line and a described multi-step
   intake still in place.

**Field-ready.** Plain summary draft: *"The City pays for in-home homemaking — light housekeeping,
laundry, shopping and meal preparation — for Toronto residents with limited income whose disability
or health condition stops them doing those things. It is not a seniors-only programme, even though
it lives on the City's seniors pages: an adult 18 or over qualifies if a physician confirms in
writing that the condition is not expected to improve. Call 416-392-8579 to start; there is a phone
screening, then a home visit for a financial and functional assessment, then a contracted agency is
assigned. Seniors are given priority and there is a wait list, so call before the need is urgent."*
Value: subsidised; **no fee schedule is published** — the caseworker sets the subsidy at the
financial assessment. **Two caveats to carry:** the self-contained-unit rule excludes rooming
houses, shelters and retirement homes; and "able to self-direct their care" is a real gate for
someone with significant cognitive impairment. Confidence: **high**.

---

# C. Every Child Belongs — **BUILD-PROGRAM** (`prog_toronto_every_child_belongs`)

**Six tests**
1. **Entity** — City of Toronto Children's Services (the CMSM function), delivered through five
   named contracted agencies.
2. **URL** — `.../licensed-child-care/services-for-children-with-extra-support-needs/`
   **200 LOADED-OK**, **Date modified May 14, 2026**. (Single City page; no separate
   eligibility/apply child page exists — noted rather than assumed.)
3. **Catchment** — City of Toronto; children in Toronto **licensed** child care (centre-based or
   licensed home child care).
4. **Quoted eligibility** — the programme is for *"children with extra support needs"*, and the
   page defines the term: *"The term 'extra support needs' refers to 'special needs'."*
   *"Each child care program has access to an Every Child Belongs Resource Consultation Staff who
   works with the child care program and family to develop strategies and carry out individualized
   support plans for a child."* The hook is the definition, not the title — and it holds.
5. **Contact** — **SmartStart Hub 1-833-575-KIDS (5437)**; the Resource Consultation Staff contact
   is on each centre's registry page.
6. **Current operation** — page modified 2026-05-14 with five currently-named delivering agencies.

**Field-ready.** Plain summary draft: *"If your child has extra support needs and is in a licensed
Toronto child care programme, the City puts a resource consultant into that programme — at no cost
to you — to build an individual support plan with you and the staff, and to coach the centre. You
do not apply directly: ask the centre supervisor, or your home child care agency's home visitor, to
make a request for service. If your child is not in a programme yet, start with the Toronto
SmartStart Hub at 1-833-575-KIDS."*
Ages: not stated on the page; effectively the licensed-child-care range (0–12) — **record as
"not published", do not invent the bound.** Cost: none to the family. Confidence: **high**.

**Knock-on for the org-tier verifier — three delivering agencies we do not carry:** Centennial
Infant and Child Centre · Silver Creek Centre for Early Learning & Development · Yes I Can Nursery
School. (Holland Bloorview, Play and Learn + Scarborough sites, is already carried.)

---

# D. Wheel-Trans Travel Training — **BUILD-PROGRAM** (`prog_ttc_travel_training`)

**Six tests**
1. **Entity** — Toronto Transit Commission, Wheel-Trans Family of Services (municipal agency).
2. **URLs** — parent `https://www.ttc.ca/accessibility` **200 LOADED-OK**; child
   `https://www.ttc.ca/wheel-trans/family-of-services/travel-training` **200 LOADED-OK**.
3. **Catchment** — TTC service area (City of Toronto).
4. **Quoted eligibility** — *"Wheel-Trans offers a free Travel Training program for all Wheel-Trans
   customers who are required to take conventional transit."* Eligibility is **derivative of
   Wheel-Trans registration**, which is itself disability-tested — so the disability hook is real but
   inherited. State that dependency in the row rather than implying an independent test.
5. **Contact** — **traveltraining@ttc.ca · 416-472-2393**.
6. **Current operation** — live booking email and phone on the current page; the served Travel
   Training Brochure is dated **2024-11-03** and the Handbook **2024-06-25**.
   ⚠ **This is the weakest currency evidence in my cluster.** The page carries no date-modified, and
   the strongest dated artefacts are 2024. The sweep's *"over 700 Travel Training sessions since
   2017"* comes from a TTC *Access* newsletter, not the programme page. Confidence: **medium-high**
   on active operation; **high** on existence, eligibility, cost and contact.

**Field-ready.** Free; *"Our travel trainer will spend up to four 1:1 sessions travelling with the
customer on the route of their choice"*, covering *"planning your trip with the accommodations you
need, wayfinding and navigation, how to use PRESTO, boarding vehicles, requesting accessible
features, problem solving tips for when unexpected challenges, such as delays and closures happen"*.

**Why it earns a row rather than depth on Wheel-Trans:** Family of Services conditional trips move
riders off door-to-door service onto part-conventional trips. Travel Training is the support that
makes that survivable, and a family told "your trips are now conditional" is not told this exists.
Interacts with `prog_toronto_fair_pass` (PRESTO use is trained here) and with the 2026-09-01
fare-capping change. Confidence: **high** / operation **medium-high**.

---

# E. Toronto Community Crisis Service — **BUILD-PROGRAM** (`prog_toronto_community_crisis_service`)

**Six tests**
1. **Entity** — City of Toronto (Community Safety and Wellbeing), delivered by four community anchor
   partners with Findhelp | 211 as dispatch.
2. **URLs** — parent `.../community-safety-wellbeing-programs/toronto-community-crisis-service/`
   **200 LOADED-OK**; child (dashboard)
   `.../toronto-community-crisis-service-dashboard/` **200 LOADED-OK**.
   ⚠ **Neither page carries a "Date modified" line** — unusual for toronto.ca and worth noting as a
   method fact. Currency therefore rests on the dashboard's data, below.
3. **Catchment** — *"city-wide"*.
4. **Quoted eligibility** — *"The Toronto Community Crisis Service (TCCS) provides free,
   confidential, in-person mental health supports city-wide from mobile crisis worker teams. TCCS
   supports Toronto residents **16 years of age or older** and is available 24 hours a day, seven
   days a week."* No upper age bound. **In scope** — mental-health crisis response reaching the
   functional-severity threshold our `dx_severe_mental_illness` definition describes, and the
   population it serves overlaps ours heavily (autistic adults and people with intellectual
   disabilities in crisis are precisely who a police response harms).
5. **Contact** — **dial 211**, 24/7 · **TTY 1-888-340-1001**.
6. **Current operation — strong and dated.** The live Service Dashboard, published
   **2025-12-19**, reports calls for service, mobile dispatches and call sources **through May
   2026**, and notes *"call transfers from 911 Communications, Toronto Paramedics Services
   (implemented in January 2025)"*. That is the best currency evidence in my cluster.

**⚠ One sweep claim I could not confirm and would not ship: the citywide-since date "2024-09-26".**
The City page states city-wide coverage as present fact but publishes no expansion date. Ship
"city-wide" without a date, or leave the date out entirely — do not assert 2024-09-26 from our own
notes.

**Field-ready.** Anchor partners: TAIBU Community Health Centre · 2-Spirits · CMHA Toronto ·
Gerstein Crisis Centre. Dispatch: 211 Central Region (Findhelp). Free. Plain summary draft:
*"If someone 16 or older is in a mental health crisis in Toronto and you do not want to call the
police, dial 211 and ask for the Toronto Community Crisis Service. Trained crisis workers come to
you, any hour, any day, anywhere in the city. They can also help afterwards — food, harm reduction
supplies, a shelter referral, a ride to hospital if that is what is needed, and a follow-up
connection to ongoing support."* Confidence: **high**.

---

# F. Habitat Services — **BUILD-PROGRAM** (`prog_toronto_habitat_subsidy`) **+ provider row** (`loc_habitat_services`)

Settles the `residential_care_subsidy` cell. **Scope-question 1 is settled IN** per
`notes/w0p2_pool/README.md`; the functional-impairment framing is carried below, in the source's own
words rather than ours.

**Six tests**
1. **Entity** — Mental Health Program Services of Metropolitan Toronto, operating as **Habitat
   Services**; a non-profit under agreement with the City of Toronto, jointly funded with the
   Ministry of Health. Independently verifiable three ways: its own site, the City's Supportive
   Housing Grants page, and a 211 Central record.
2. **URLs** — `https://habitatservices.org/` **200 LOADED-OK** · `.../intake-and-referral/`
   **200 LOADED-OK** · `https://211central.ca/record/69795770/` **200 LOADED-OK** ·
   City Supportive Housing Grants page **200 LOADED-OK**.
   ⚠ `https://habitatservices.org/for-tenants/` was **404** at sweep and I did not re-test it — do
   not store it.
3. **Catchment** — *"Habitat Services funds and monitors 45 boarding homes and 31 apartment units at
   sites across the City of Toronto"*; applicants must be *"living/staying or planning to live/stay
   in Toronto"*. (The 211 record's coverage field reads "Greater Toronto Area", which is broader than
   the programme's own words — **prefer the programme's words**.)
4. **Quoted eligibility — carries the functional-impairment framing explicitly:**
   > "Individuals 16 years and older with **mental health challenges that are seriously impacting
   > their lives**"; applicants must "qualify for a housing subsidy under the criteria set by the
   > Ministry of Health" and be "willing to accept some level of support from the housing provider".

   *"seriously impacting their lives"* is the source's own functional-severity test, which is what
   `dx_severe_mental_illness` requires — *"Psychiatric conditions reaching the level of substantial
   functional impairment in work and self-care."* This is an eligibility match, not a title match.
   Some homes *"offer higher support and/or programs for addictions and/or managed alcohol."*
5. **Contact** — Habitat Services **416-537-2721** · info@habitatservices.org · 2238 Dundas St W,
   Suite 301, Toronto M6R 3A9, Mon–Fri 8:30–16:30. Referrals: **The Access Point 416-640-1934**.
6. **Current operation** — 211 Central record **last updated 2026-05-14**; the City lists the
   "Habitat Housing Access Project" for the **2025-04-01 to 2028-03-31** funding term on a page
   modified 2026-04-13; the live intake page publishes current rent rates.

**Field-ready.** Ages 16+, no upper bound. Value: **tenants on ODSP pay $543.30 per month**; tenants
on Ontario Works pay **$356.72 per month**; other income pays *"a rate that is calculated as a
percentage of income"*; anyone ineligible for subsidy pays *"an individual rent negotiated with the
home Owner/Operator"*. Rent is **room and board** — boarding homes provide meals, 24-hour staffing
and housekeeping. Route: **not direct** — *"All referrals to Habitat-funded housing must be made
through The Access Point office"*, professional referral or self-referral; Habitat's intake team
then matches to a vacancy, forwards to the owner/operator, and the owner/operator may interview.

**Frame it honestly.** This is the only thing Toronto has where another municipality would have a
Residential Care Subsidy or Domiciliary Hostel programme — the City runs no programme under either
name. It is not an entitlement: it is a vacancy match, and the operator gets a say. Say that.
Confidence: **high** on existence, eligibility, rents, route and City relationship.
**Medium and flagged:** whether a separate Personal Needs Allowance top-up exists — Habitat's pages
do not mention one and the sweep found no City page confirming or denying it. Absence of evidence.
**→ PHONE ledger.**

---

# G. AIS operational depth — **DEPTH-EDIT (`prog_toronto_adapted_inclusive_rec`)** — partly already carried

**⚠ Two of the three facts named in the brief are ALREADY IN THE ROW.** `prog_toronto_adapted_inclusive_rec`
already carries the annual membership renewal (`renewal_interval_years: 1`, and
`diagnosis_gate_notes`: *"information package + in-person needs assessment, annual renewal"*), the
four-week lead time (`notes`: *"AIS hotline 416-395-6128 (call >=4 weeks before registration)"*), and
the 1:1-support limitation. Reporting them as new would have double-counted. What is genuinely
missing is the **caps** and the **sub-services**.

**Six tests**
1. **Entity** — City of Toronto, Parks, Forestry & Recreation — Adapted and Inclusive Recreation
   Services. Already carried.
2. **URLs, loaded today** — `.../city-services-for-people-with-disabilities/accessible-recreation/`
   **200 LOADED-OK**, **Date modified September 25, 2025** ·
   `.../accessible-recreation-facilities-equipment/` **200 LOADED-OK**, **Date modified April 7,
   2026** · the stored `.../adapted-inclusive-services-first-contact-form/` **200 LOADED-OK**.
3. **Catchment** — City of Toronto.
4. **Quoted eligibility** — membership-gated: *"To access Adapted and Inclusive Services (AIS) you
   need an AIS membership"*; therapeutic facility time requires *"medical documentation issued by a
   regulated medical practitioner with the prescribed activity stated and confirmation of a
   disability and/or injury"*.
5. **Contact** — AIS hotline **416-395-6128** (Mon–Fri 9 a.m.–4 p.m., TTY available) ·
   **aiscw@toronto.ca**.
6. **Current operation** — one page modified 2026-04-07, the other 2025-09-25; a live registration
   portal; a dated service notice (below).

**Depth to add — the caps, verbatim (this is the new material):**
> Inclusive services can be provided: "for up to a maximum of **two weeks per child** for summer
> camps city-wide" · "for **one recreation activity** during each of the following seasons: fall,
> winter, spring".
> Inclusive services **cannot** be provided: "for evenings and weekends in the summer" · "for museum
> camps and activities at the Creative Arts Centre" · "in cases where participants require 1:1
> support for behavioural, personal or medical care".
> "People who bring their own support person must let staff know and complete the **external support
> agreement**."

And the scope limit families hit in the washroom, verbatim: *"Inclusive staff only assist in the
washroom by providing verbal prompts, assisting with buttons, minimal dressing assistance and
washing hands."* Plus: *"Assignments of Inclusive staff are based on individual application and
availability. There is **limited availability of inclusive support staff**."* — the row currently
reads as though inclusion support is available on request. It is rationed.

**Sub-services to add** (separately bookable, separately priced, separately gated):
- **Therapeutic pool and fitness time** — medical documentation required, drop-in, no booking,
  *"Space is limited"*; fees or memberships apply.
- **Sledge loan** — free during leisure skates; *"book a sledge a minimum of **10 business days** in
  advance"* via the hotline or aiscw@toronto.ca.
- **Snoezelen multi-sensory room**, Agincourt Recreation Centre, 31 Glen Watford Dr., Scarborough —
  $8.50 per 45-minute session, 24-hour cancellation or the $8.50 is added to the next visit.

**⚠ ITEM MOVED — the Snoezelen room is closed.** The live page carries a dated service notice:
> "**August 2025:** The Snoezelen Room, located in Agincourt Recreation Centre, is closed until
> further notice due to technical issues."

The sweep recorded it as bookable at $8.50. It has been closed for a year on a page last touched
2026-04-07. Ship it as *"closed until further notice since August 2025 — call the hotline before
planning a visit"*, phrased so it stays true if it reopens. Refresh trigger on the facilities page.

**Row-level consequence:** `last_verified_date` moves to 2026-08-19, and `confidence` can go from
`medium` to `high` — the row is now anchored on two dated City pages with quoted operational rules.

---

# PHONE ledger — lines needed (no calls made)

1. **Funeral and Burial Assistance — the amounts.** The City publishes only *"in accordance with the
   established rates"*. Ask the Application Support Centre, **416-338-8888 option 4**: what are the
   current maximums for a basic funeral, for burial (open/close), and for cremation, and is there an
   estate-value threshold below which help is automatic? *(Halton's equivalent row also ships with no
   dollar figure, so this closes a cross-area gap, not just a Toronto one.)*
2. **Medical Transportation after 2026-08-31.** The published cap is "the cost of a TTC Monthly
   Pass", and the TTC retires the monthly pass on 2026-08-31. Ask TESS, **1-888-999-1142**: what
   replaces the cap from September 2026 — a fare-capping equivalent (47 trips), a fixed dollar
   amount, or nothing? Second question on the same call: does the TTC-Pass ceiling apply to the
   **taxi** stream, which the page describes as an alternative *"instead"* of public transit?
3. **Habitat Services — Personal Needs Allowance.** Neither Habitat's pages nor any City page
   confirms or denies a PNA top-up alongside the $543.30 ODSP rent. Ask Habitat Services,
   **416-537-2721**: do tenants receive a personal needs allowance, and if so from whom and how much?
   *(This is an absence of evidence, not evidence of absence — do not ship it as "there is none".)*

---

# Items that MOVED on verification

| item | sweep said | verified today |
|---|---|---|
| A0 governing quote | *"Discretionary benefits extend to both OW and ODSP recipients"* | **Not on the page.** Real text: *"Discretionary benefits **can only be granted to** persons in receipt of OW or Ontario Disability Support Program."* Same fact, opposite emphasis — it is a closed door for non-recipients |
| A0 menu shape | "the City's **discretionary**-benefit menu is ~12 items" | Three different layers. Guide Dog and Medical Transportation are **mandatory entitlements**; the City's discretionary list is four bullets |
| A2 Special Diet | SHIP (new row) | **DEPTH** — `prog_special_diet_allowance` already ships with the $250 cap, certifiers and Form 3111E. Toronto adds no local rule |
| A5 Eyeglasses | NEEDS-VERIFICATION (eligibility never obtained) | **Obtained → DEPTH** on `prog_toronto_tess_medical_items`; a separate row would fragment one answer across three |
| A6 Medication | listed as a menu item to build | **REJECT** — pointer to ODB/Trillium, both already carried |
| A9 Funeral accordion | "NEEDS BROWSER #3 — OPEN" | **Closed without a browser.** The content is served at `?accordion=funeral-expenses`; it was the wrong URL, not a JS block |
| A10 air conditioner | one programme, open-vs-closed conflict unresolved | **Two programmes.** TESS Cooling Devices (medical, in scope) vs Air Conditioner Assistance (65+ / pregnancy, **out of scope**, closed 2026). Conflict resolved |
| A10 AC eligibility | "qualifying medical conditions (cancer, COPD, HIV, dialysis…)" | **Stricter**: prescription from a physician or NP, *and* the diagnosis must show that without it there would be *"a hospitalization or severe risk to life"* |
| A1 Guide Dog docs | certificate from an accredited training facility | **Second route exists** — *"or a registration card from the Ministry of the Attorney General"*, never captured |
| A1 Guide Dog case | "the accredited training facility gate was ruled discriminatory" | True, **and it was against ODSP's benefit, not the City's OW benefit**; leave to appeal denied 2025-02-28 (COA-24-OM-0263). The City still publishes the gate |
| A1 currency | Guide Dog page "not separately dated" | **Dated: updated 2022-09-28** |
| A2/A24 currency | Special Diet "not separately dated" | **Dated: modified 2018-03-20** |
| A3 cap location | cap quoted from the directive | The directive carries **no maximum**; the TTC-Pass cap is on the consumer page (2026-05-13) |
| G AIS | "annual renewal + four-week lead time not carried" | **Both already in the row.** What is new: the two-week camp cap, one-activity-per-season, the named exclusions, the external support agreement, the washroom scope limit, staff rationing, and the sub-services |
| G Snoezelen | bookable, $8.50/45 min | **Closed until further notice since August 2025** (technical issues), on a page dated 2026-04-07 |
| E TCCS | "city-wide since 2024-09-26" | City-wide **confirmed**; **the date is not published anywhere I could load** — do not ship it |
| — | — | **New best source**: `/employment-social-support/health-support/` (mod. **2026-05-13**) carries the whole menu, eight years fresher than the directives the sweep relied on |

---

*Verified by V1, 2026-08-19. Every URL status above is today's. No data files edited.*
