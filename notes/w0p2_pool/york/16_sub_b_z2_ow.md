# FINDER 16 / SUB-AGENT B — York Region: the five unestablished OW benefit items

Run 2026-08-19. **COMPLETE — all five items settled.** Written early per brief v1.13 and re-saved
after every step.

Target: Hardship Fund equivalent · Extended Health Coverage on leaving OW · Guide Dog Benefit ·
Medical Transportation Benefit · Cooling Devices / air conditioner.

**At a glance:** 1 ⭐ new York document found in a space no prior finder reached (the Job Search
Handbook, which is the *only* York publication of the post-OW extended health benefit) · 1 ⭐⭐
**quietly-ended benefit still being offered on a live-linked York document** (the Full-Time
Employment Benefit, gone in York since 2025-03-01) · 4 verified absences each on 4–5 named legs ·
1 method finding that qualifies how every prior York absence should be read · **4 WebSearch calls
used** of my ~30 cap.

---

## ⚠ METHOD FINDING THAT CHANGES HOW PRIOR ABSENCES SHOULD BE READ

**york.ca's on-site Solr search does NOT index PDF text.** Measured, three ways: the phrases
`"clergy honorarium"` and `"Bereavement Authority"` (both verbatim in York's own May-2025 Funerals
handbook, `/media/96421`) and `"refractive error"` (verbatim in York's Vision Care Fee Schedule,
`/media/108786`) each return **0 results** on `https://www.york.ca/search?search=…`. The one
`"AccertaWorX"` hit is the *HTML page* that links the dental handbook (the string appears 4× in that
page's own markup), **not** the PDF.

**Consequence:** an absence established from york.ca's on-site search is an absence *from HTML pages
only*. It says nothing about the `/media/` document space. Pool row **Y240** and Finder 08 §3E rest
partly on search plus two index enumerations (sitemap, `/resource/`) — none of which reach `/media/`
documents that are attached to a page rather than filed as a resource node. **That is the space this
sub-agent enumerated, and it produced two refutations.**

---

## 1. STATUS TABLE

| # | Item | Verdict | MANDATORY / DISCRETIONARY → appealable? | Amount as published |
|---|---|---|---|---|
| 1 | **Hardship Fund** (drug / medical-supply costs for people NOT on OW/ODSP) | **VERIFIED ABSENT — York runs no equivalent.** 5 legs incl. Council's own term subject index. Nearest real routes: **Emergency Assistance** (48 days, non-recipients, *not* appealable) and **Trillium Drug Program** | n/a — Emergency Assistance is expressly **NOT appealable** | none |
| 2 | **Extended health coverage on leaving Ontario Works** | ⭐ **FOUND — the only York publication of it, in a 2014 handbook still live-linked today** | **EHB / EEHB are MANDATORY → appealable.** ⚠ but the adult-dental / eyeglass / prosthetic riders inside it, and the 2nd six months, are **DISCRETIONARY → not appealable** | **6 months** (EEHB), extendable by a discretionary **2nd 6 months**; drug card + dental + vision; **no local $ cap — York's own dental & vision fee schedules are the caps** |
| 2b | *(same document)* **Full-Time Employment Benefit** | ⭐⭐ **QUIETLY ENDED IN YORK** — not available in IES sites since **2025-03-01**, and York is an IES catchment; York still publishes it | was MANDATORY; **now unavailable in York** | was **up to $500 / 12 months**; replaced by **Participation Benefit–OEEAAB, up to $253 / 12 months** |
| 3 | **Guide Dog Benefit** | **VERIFIED ABSENT FROM PUBLICATION** on 4 legs. ⚠ **York does not PUBLISH it; York must still PROVIDE it** | **MANDATORY → YES, appealable to the SBT** (after 30-day internal review) | **$84 / month**, per member of the benefit unit (provincial; **York publishes no figure**) |
| 4 | **Medical Transportation Benefit** | **VERIFIED ABSENT FROM PUBLICATION** on 4 legs. Same publish-vs-provide split | **MANDATORY over $15/mo → YES, appealable** | **$15/month floor per benefit unit; 40¢/km** (York = "rest of Ontario"); **monthly transit-pass equivalent** for ongoing appointments; meals + accommodation en route claimable. **York publishes nothing** |
| 5 | **Cooling devices / air conditioner** | **VERIFIED ABSENT as a benefit.** The one York AC document tells housing providers to **restrict** window units. York's only heat programme is a **homelessness supplies distribution** (water, sunscreen, ice packs, hats — no appliance) | **DISCRETIONARY (Director-approved special item) → NOT appealable** | no amount published; health-related special items paid **"based on actual cost"**. ⚠ provincial gate is narrow: **"air conditioners for severe asthmatics"** |

---

## ITEM 2 — ⭐ EXTENDED HEALTH COVERAGE ON LEAVING ONTARIO WORKS. **FOUND, in York's own words.**

**This is the find of the run.** Every prior York finder recorded employment-related benefits as
"named only, no prose, no caps". The prose exists — it is on page 19 of a **21-page York Region
handbook that lives in the `/media/` space and is linked from the live OW employment page as a
"Related Resource"**, and no sitemap, `/resource/` index or on-site search reaches its text.

- **Document:** *York Region Job Search Handbook* (cover: "Job Search Handbook · www.york.ca ·
  **6367 01_2014**"), 21 pages.
- **URL:** `https://www.york.ca/media/80791/download` — **PDF-EXTRACTED** (curl + browser UA,
  HTTP 200, `application/pdf`, **1,973,790 bytes**, 21 pages, text via `pypdf`).
- **Parent page:** `https://www.york.ca/support/ontario-works/moving-towards-employment` —
  **LOADED-OK** (curl 200). The handbook is linked in that page's **"Related Resources"** block,
  anchor text *"Job Search Handbook"*, alongside *"Ontario Works Resources"* and *"A Career with
  York Region"*.

**THE PROSE, QUOTED VERBATIM (p. 19, section "Starting a Job"):**
> "If you will be working full time you may be eligible for a **one-time benefit**, depending on what
> you need to start your new job, such as the cost of uniforms, safety equipment, tools, etc."
>
> "**If you no longer qualify for Ontario Works because of your earnings, you may still be eligible to
> receive benefits for up to six months, which could include a drug card, dental and vision care.
> These benefits could only be available if your employer is not offering them.**"

And the trigger obligation, quoted:
> "Contact your case worker **right away** to let them know you have started a new job. Your case
> worker will ask you to provide an employment letter or some other written confirmation of your
> employment."

**What this establishes, precisely:**
1. York Region **does** administer a post-OW extended health benefit, and describes it to residents.
2. Its published duration is **up to six months**.
3. Its published content is **a drug card, dental and vision care** — i.e. the exit benefit carries
   the same three heads York documents elsewhere, so York's own dental and vision fee schedules
   (Finder 03 §1.1, §1.2) are the caps that apply to it.
4. **The employer-coverage bar is a hard gate and it is the part a family would not guess:**
   *"These benefits could only be available if your employer is not offering them."* A new job with
   a benefits package forecloses it.
5. The **Full-Time Employment Benefit** (uniforms / safety equipment / tools) is confirmed as a
   **one-time** benefit in York's own words — the first York prose for it.

**Mandatory or discretionary — and therefore appealable?**
- **Provincial classification (this is the law, not a York choice):** the extended/transitional health
  benefit for people leaving OW for employment sits in the **mandatory** column of Ontario Works
  Policy Directive **7.1 Summary of Benefits**, together with the **Full-Time Employment Benefit**.
  Finder 03 already loaded Directive 7.1 and recorded "Full-Time Employment Benefit; OEEAAB —
  MANDATORY — YES appealable".
- **Therefore appealable to the Social Benefits Tribunal**, subject to York's own published rule
  (`/support/ontario-works/appealing-decisions`, LOADED-OK): *"You cannot appeal an eligibility
  decision for a benefit that is discretionary"*, and an internal review must be requested **within
  30 days** first.
- ⚠ **Say the split honestly in any row: the CLASSIFICATION is provincial; the AMOUNTS are local.**

**⚠ CURRENCY — stated honestly, and it resolved BETTER than expected.**
- The document's own dated signals: cover code **"6367 01_2014"**; PDF metadata `/Title` "Job Search
  Handbook", **CreationDate 2014-01-27, ModDate 2014-12-10**. It is a **12-year-old document**.
- **First-party CURRENT signal:** York links it *today* from a live OW page as a Related Resource
  (fetched 2026-08-19) — York publishing it as current guidance.
- **I then tested the 2014 prose against the current provincial directive rather than assuming
  either way, and the health sentence SURVIVES the test** — see the EEHB block immediately below.
  Six months, and the employer-coverage bar, are both still the operative rule as of a directive
  updated **2026-04-14**. → **HIGH confidence on the health-benefit sentence.**
- ⚠ **But the OTHER sentence in the same paragraph has since become WRONG for York.** See the
  Full-Time Employment Benefit block at the end of this item. **The document is half-current**, which
  is the worst possible state for a family reading it, and is itself the finding.

**Contact:** Access York **1-877-464-9675**, TTY 711 (from `/contact/ontario-works`).

**⭐ THE PROVINCIAL RULE THE HANDBOOK IS AN INSTANCE OF — and it CORROBORATES York's 2014 prose.**
Ontario Works Policy Directive **7.3 Extended health benefits**,
`https://www.ontario.ca/document/ontario-works-policy-directives/73-extended-health-benefits` —
**LOADED-OK** (curl + browser UA, HTTP 200, 151,466 bytes). **Dated currency: "Updated: April 14, 2026."**

There are **two different benefits** and York's handbook describes the second one. Getting this wrong
would send a family down the wrong road, so both are set out:

**(a) Extended Health Benefit (EHB) — no time limit, income-tested against health costs.** Quoted:
> "The **EHB** is provided to recipients who have **high prescription drug or other health-related
> costs** but are no longer eligible for income assistance due to income from employment, business
> income, **or other income sources** (e.g., Canada Pension Plan, Old Age Security, Employment
> Insurance, etc.). Recipients are required to continue to meet the prescribed asset limits."
> "Eligible recipients will receive the **EHB as long as their health costs remain higher than the
> difference between their earned income and the amount of income assistance they were receiving.**"
⚠ **This is the one that matters most for a disabled adult with high drug costs** — it is open-ended,
it is not restricted to employment income, and **no York page or document mentions it at all.**

**(b) Extended Employment Health Benefit (EEHB) — the six-month one York's handbook describes.** Quoted:
> "A person is eligible for the **EEHB** on the day they become ineligible for income assistance. A
> person becomes **ineligible for this benefit after six months, on the last day of the sixth month**."
> "the benefits payable under the EEHB **are not recoverable, partially or completely, under a benefit
> plan available from an employer** (e.g., if a recipient is only eligible for dental coverage through
> their employer plan, they would be eligible for all benefits under the EEHB except for dental)"
> "If a recipient of EEHB is **terminated from employment they may continue to receive this benefit
> for up to six months** if they continue to meet other eligibility criteria."

**→ York's 2014 sentence is STILL CORRECT against a directive updated 2026-04-14.** "Up to six
months" = the EEHB term. "Only available if your employer is not offering them" = the
non-recoverability rule, **and note it is benefit-by-benefit, not all-or-nothing** — an employer
plan with dental only knocks out dental and leaves the rest. That per-item nuance is the single most
useful thing here and York's handbook does not say it.

**⭐ WHAT YORK'S HANDBOOK OMITS AND A FAMILY WOULD MISS — the SECOND six months.** Quoted from 7.3:
> "The **EEHB may be provided for an additional six-month period** if the Administrator is satisfied
> that not providing the benefit may: be harmful to the health of a member of the benefit unit; may
> jeopardize the employment of a member of the benefit unit; the benefits are not provided under an
> employer health plan."
> "**During the second six-month period, recipients are no longer eligible for drug coverage.** Help
> with drug coverage in the second six-month period is **limited to assisting with the quarterly
> deductible costs of the Trillium Drug Program** if the employer does not offer a drug plan."
**So the real horizon is up to 12 months, discretionary in months 7–12, with drugs converting to
Trillium-deductible help.** York publishes only the first six.

**What EEHB actually pays** (7.3, quoted list): prescription drug coverage · vision care for
dependent children · diabetic supplies, surgical supplies and dressings · **medical transportation
costs over $15 per month per benefit unit** · the ADP consumer contribution and eligibility
assessment · batteries and repairs for mobility devices · routine eye exams every 24 months. **Plus**,
quoted: *"the Administrator may provide the following health-related discretionary benefits: **dental
services for adults · eye-glasses for adults · prosthetic appliances** · any other special service,
item or payment (excluding the cost of prescription drugs) authorized by the Director."*
→ **In York those adult dental and eyeglass heads are paid at York's own published caps** (Finder 03
§1.1 and §1.2). That is the join a caregiver cannot make on their own.

⚠ **Corrected classification note.** Extended health benefits are in the **mandatory** column of
Directive 7.1 → **appealable to the SBT**. But the *adult dental / eyeglasses / prosthetics* riders
inside EEHB are **discretionary** → **not appealable**, per York's own appeals-page rule. The
**second six-month period is also discretionary** ("if the Administrator is satisfied"). A family
appealing a refused month-8 drug card is appealing the wrong thing.

### ⭐⭐ THE QUIETLY-ENDED BENEFIT: the Full-Time Employment Benefit is **GONE IN YORK**, and York's live handbook still offers it

This is the second find of the run, and it is the "live-looking page for a program that quietly
ended" pattern the brief asks for. **Three links, each established from a source:**

**Link 1 — the provincial rule.** Directive **7.1** (LOADED-OK, **Updated: May 20, 2026**), footnote 3,
quoted: *"**Effective March 1, 2025, the Full-time Employment Benefit is no longer available in
Integrated Employment Services (IES) sites.**"*
Directive **7.4 Employment and participation benefits**,
`https://www.ontario.ca/document/ontario-works-policy-directives/74-employment-and-participation-benefits`
— **LOADED-OK** (curl 200, 144,232 bytes), **Updated: May 20, 2026**, quoted:
> "**The Full-Time Employment Benefit (FTEB) is not available in the IES sites.** In **non-IES sites**,
> the FTEB is provided to a participant, a spouse included in the benefit unit or a dependent adult to
> help with expenses associated with beginning full-time employment. … The maximum amount that may be
> provided through the FTEB is **up to $500 in a 12-month period** for each eligible recipient."

**Link 2 — York Region IS an IES site.** *Integration of Employment Services, York Region*, a
presentation by **Louise Duncan, Transformation Director, WCG Canada**, to York Region's **Human
Services Planning Board, September 16 2022**.
`https://yorkpublishing.escribemeetings.com/filestream.ashx?DocumentId=36897` — **PDF-EXTRACTED**
(WebFetch/curl + browser UA, HTTP 200, `application/pdf`, **1,016,288 bytes**, 12 pages, `pypdf`;
PDF CreationDate 2022-09-08). Quoted:
> "**Awarded the contract as Service System Manager for the Employment Services Transformation
> contract in the York region catchment.** Contract Duration: **April 2022 – March 2024 + 2 years
> extension period.**"
> "Social Assistance referrals integrated into IESD. **All 5 contracts combined into one Integrated
> Employment Service contract.**"
Client volumes given for the York catchment: *"Stream A: 2,872 · Stream B: 3,332 · **Stream C: 5,974**
· Total: 12,178 (1.04% of total population)"* — Stream C being the furthest-from-labour-market
stream, i.e. where most disabled participants sit.

**Link 3 — York still publishes the benefit.** The Job Search Handbook sentence above, live-linked
today: *"If you will be working full time you may be eligible for a one-time benefit… uniforms,
safety equipment, tools, etc."*

**→ CONCLUSION: the Full-Time Employment Benefit has not been available to a York Region Ontario
Works participant since 2025-03-01, and York Region's own live-linked handbook still offers it.**
Telling a York family "you can get help with work boots when you start the job" is now wrong.

**What replaced it in York** (Directive 7.4, IES-site provisions, quoted): the **Participation
Benefit–OEEAAB**, *"up to **$253** in a 12-month period for each eligible recipient"*, and the
**Participation Benefit–ERE**, both tied to *"an approved employment assistance activity"* rather
than to starting a job. **Different trigger, different money, different name.**

⚠ **Confidence:** HIGH on the provincial rule and on WCG holding the York SSM contract. **MEDIUM** on
the composite claim, for one honest reason: the WCG document dates the contract to *"April 2022 –
March 2024 + 2 years extension"*, i.e. **to March 2026**, and I did **not** find a source confirming
who holds the York catchment now. The IES *designation* of the catchment does not lapse with a
contract, so the footnote still bites — but **who the SSM is today is UNRESOLVED**, and the row should
say "no longer available in York" without naming a current provider.
**→ PHONE LEDGER:** Access York **1-877-464-9675** — is the Full-Time Employment Benefit still issued
in York, and who is the current Employment Ontario Service System Manager for the York catchment?

---

## ITEM 3 — GUIDE DOG BENEFIT. **VERIFIED ABSENT FROM YORK'S PUBLICATION. Provincially $84/month, MANDATORY, APPEALABLE.**

**(a) Does York publish it? NO.** Method in the hunt record §H3 — four independent legs, one of them
new (the `/media/` enumeration).

**(b) The eligibility prose and the amount, from the binding provincial source.**
Ontario Works Policy Directive **7.7 Other benefits**,
`https://www.ontario.ca/document/ontario-works-policy-directives/77-other-benefits` — **LOADED-OK**
(curl + browser UA, HTTP 200, 137,609 bytes). **Dated currency: "Updated: April 14, 2026."**
Filed there under the heading **"Mandatory benefits"**. Quoted verbatim:

> "**Each member of the benefit unit who, due to a disability, has a specially trained dog certified
> for use as a guide, hearing or service dog by an accredited training facility is eligible for an
> amount of $84 per month to assist with the costs for the routine care of the dog.**"
>
> "To be eligible for the benefit, **verification that the dog has been trained and certified by an
> accredited training facility** for use as a guide, hearing or service dog is required. Verification
> can be in the form of a **certificate from the training facility or a registration card from the
> Ministry of the Attorney General**."
>
> "An 'accredited training facility' is: for guide dogs, a facility that is **listed in the Blind
> Persons' Rights Act, Regulation 58**, a facility that meets the minimum standards established by
> **Assistance Dogs International** and that is a member of Assistance Dogs International, or a
> facility that meets the minimum standards of the **International Guide Dog Federation** and that is
> a member of the International Guide Dog Federation; for hearing and service dogs, a facility that
> meets the minimum standards established by Assistance Dogs International and that is a member of
> Assistance Dogs International."

**Three things worth carrying that the name hides:**
1. It is **not guide-dogs-only** — hearing dogs and service dogs qualify on identical terms.
2. It is **per member of the benefit unit**, not per household.
3. The **certification gate is the whole test.** An untrained or owner-trained assistance dog does not
   qualify however genuine the need. That is the eligibility-prose-not-the-title trap, and it is the
   thing a family will get wrong.

**(c) MANDATORY → APPEALABLE.** Directive 7.1 (LOADED-OK, **Updated: May 20, 2026**) lists "Guide Dog
Benefit" in its **mandatory** column, and its benefit reference chart routes it to "7.7: Other
benefits". Read against York's own published rule — *"You cannot appeal an eligibility decision for a
benefit that is discretionary"* (`/support/ontario-works/appealing-decisions`, LOADED-OK) — a York OW
refusal of the Guide Dog Benefit **IS appealable to the Social Benefits Tribunal**, after an internal
review requested in writing **within 30 days**.

⚠ **"York does not publish this" ≠ "York does not provide this."** York is the delivery agent and the
benefit is mandatory in regulation, so **York must pay it to an eligible recipient.** The absence is
purely an absence of local publication. Route: ask the OW caseworker; general line Access York
**1-877-464-9675**.

---

## ITEM 4 — MEDICAL TRANSPORTATION BENEFIT. **VERIFIED ABSENT FROM YORK'S PUBLICATION. Provincially MANDATORY over $15/month, 40¢/km, APPEALABLE.**

**(a) Does York publish it? NO.** Same four legs as item 3 (hunt record §H3).

**(b) The prose and the numbers.** Ontario Works Policy Directive **7.2 Health benefits**,
`https://www.ontario.ca/document/ontario-works-policy-directives/72-health-benefits` — **LOADED-OK**
(curl + browser UA, HTTP 200, 147,126 bytes). **Dated currency: "Updated: April 14, 2026."**
Under the heading **"Travel and transportation for medical purposes"**, quoted verbatim:

> "**Travel and transportation costs for medical treatment are paid when the costs exceed $15 per
> benefit unit in a given month.** Verification is required from the appropriate health provider
> confirming the person requires the service."
>
> "Travel may be required for attendance at **medical appointments, rehabilitation (therapy), a
> healing lodge, psychological counselling, drug and alcohol recovery groups** (e.g., Alcoholics
> Anonymous, Narcotics Anonymous, etc.) or for other medical or health-related purposes."
>
> "**The per kilometre rate for personal vehicle travel is 41 cents in North and Northeast Regions and
> 40 cents in the rest of Ontario.** The rate applies to the use of a personal vehicle or where an
> agency driver is used and there is no fee set by the agency. **The rate does not apply to
> individuals who travel to receive medical treatment using alternate means** (e.g., bus, train,
> taxi, etc.)"
>
> "**A monthly payment equivalent to a transportation pass can be issued if the participant is
> required to attend on-going appointments** for medical or health-related purposes."
>
> "Travel outside a municipality or First Nation, including out-of-province, for medical appointments
> **should only be approved if treatment/therapy is not available in the geographic area in which a
> person resides**; or, if treatment/therapy will be negatively impacted by a change in health care
> provider who is situated in another geographic area."
>
> "**Travel costs may include the cost of meals and accommodation en route, if necessary.** All travel
> costs should reflect the most reasonable and economical means of transportation."

**York Region is "the rest of Ontario" → the rate is 40 cents per kilometre.** (M-postal check: York
Region is `L`; this is not a Toronto figure.)

**Four things that decide real cases:**
1. The **$15/month floor is per benefit unit**, not per trip — small trips aggregate across the month.
2. **The km rate applies only to a personal vehicle or an unpaid agency driver.** Bus/train/taxi are
   reimbursed as costs, not at 40¢/km.
3. A **monthly transit-pass equivalent** is available for ongoing appointments — the most valuable
   form of this benefit in York, where YRT fares are the real barrier, and the least-known.
4. **Meals and accommodation en route are claimable.** Almost no one asks.

**(c) MANDATORY → APPEALABLE.** Directive 7.1's mandatory column reads "medical transportation costs
**$15 and over**", routed to 7.2. So a York refusal **is appealable to the Social Benefits Tribunal**
after the 30-day internal review. **This is the single most consequential of the five for a family
with a disabled member and frequent appointments, and York publishes nothing about it.**

⚠ Again: **not published ≠ not provided.** It is mandatory in regulation; York must pay it.

---

## ITEM 5 — COOLING DEVICES / AIR CONDITIONER. **VERIFIED ABSENT FROM YORK'S PUBLICATION as a benefit. It exists provincially, DISCRETIONARY, and the gate is far narrower than "heat vulnerability".**

**(a) Does York publish a cooling-device benefit? NO — and the one air-conditioner document York does
publish is the OPPOSITE of a benefit.** This is worth stating plainly because a title-level sweep
would ship it backwards.

- **`https://www.york.ca/resource/window-air-conditioner-unit-recommendations`** → 302 → `/media/84736`
  → 301 → **`https://www.york.ca/media/84736/download`** — **PDF-EXTRACTED** (curl + browser UA, HTTP
  200, `application/pdf`, **126,795 bytes**, 1 page, `pypdf`). Metadata: Company "Regional
  Municipality of York", **CreationDate 2019-12-06**. Header: "Community and Health Services / Housing
  Services / 1-877-464-9675".
  Quoted: *"In view of the risk, **many community housing providers are prohibiting the installation
  of window air conditioning units.** If you allow the use of window air conditioning units, we
  strongly encourage you to consider hiring a qualified contractor to inspect all existing air
  conditioning units and remove any units that are damaged and/or incorrectly installed."* And:
  *"You may want to consider the development of a policy or a clause in your lease that **restricts
  the installation of window air conditioning units** and encourages residents to use **portable air
  conditioning units** within their residential units."*
  → **This is a 2019 safety advisory addressed to social-housing PROVIDERS telling them to restrict
  window AC units.** It is not a benefit, and a York social-housing tenant may be contractually barred
  from the very device the provincial benefit would fund. **That interaction is the find here.**

- **`https://www.york.ca/health/environmental-health/extreme-heat`** — **LOADED-OK** (curl 200,
  271,249 bytes). Full text extracted and read. It carries heat-illness education, a **Cool Spaces
  Map**, a link to a "Seniors and Heat" project, and the **Emergency Housing Central Intake Line
  1-877-464-9675 ext. 76140**. **There is no cooling-device benefit, no AC subsidy, no fan programme
  and no purchase assistance of any kind on it.** Its at-risk list does name *"People with chronic
  diseases or medical conditions"*, *"People who are isolated or have limited mobility"* and *"People
  with mental illness, dementia or addiction"* — so the population is recognised; the money is not.

**(b) The provincial item, quoted, with its real gate.** Directive **7.7 Other benefits** (LOADED-OK,
**Updated: April 14, 2026**), in the list introduced as *"The following special services, items or
payments are **currently approved by the Director**"*:

> "**air conditioners for severe asthmatics**"

⚠ **That is the entire published gate, and it is much narrower than the heat-vulnerability framing
some CMSMs use.** It is not "cooling device for a heat-vulnerable person"; it is an asthma indication.
A person with an MS-related heat intolerance, a spinal-cord injury with impaired thermoregulation, or
a psychiatric medication that impairs heat tolerance is **not** covered by the words on the page —
though the same directive's residual clause may still reach them, quoted:
> "the Director has authorized the provision of special services, items or payments for **health-related
> purposes (excluding the cost of prescription drugs) where the Administrator has made a determination
> of need based on verifiable documentation, and failure to provide would result in a detriment to the
> health** of the recipient or a member of the benefit unit. The provision of health-related special
> services, items and payments **are based on actual cost**."

**(c) DISCRETIONARY → NOT APPEALABLE.** Directive 7.7 files these under **"Discretionary benefits →
Special services, items and payments"**, and Directive 7.1 puts "special services, items and payments"
in the discretionary column. Read against York's own rule — *"You cannot appeal an eligibility
decision for a benefit that is discretionary"* — **a York refusal of an air conditioner cannot be
appealed to the Social Benefits Tribunal.** Internal review within 30 days is the only route.

**Amount:** none published, provincially or by York. Health-related special items are paid **"based on
actual cost"**, at the Administrator's discretion.

⚠ **Also in that same Director-approved list, and directly relevant to pool row Y240's "absence of
publication" set** (all DISCRETIONARY, all therefore NOT appealable): *"provision, replacement and
repairs of **hearing aids** including batteries **for the portion not covered by the Assistive Devices
Program**"* · *"**wheelchair and mobility devices (e.g., lifts) batteries, replacement batteries and
necessary repairs**"* · *"**electric beds to avoid bedsores** for persons confined to a bed"* ·
*"cost of an **alerting system** (e.g., light-flasher, bed-shaker or other appropriate alerting
mechanism) **if the recipient or a member of the benefit unit is deaf or hearing impaired**"* ·
*"**certification of a learning disorder** by a qualified medical doctor or psychologist"* · *"**costs
of completing medical forms not covered by OHIP**, as required to verify eligibility for assistance"* ·
*"**replacement or repair of essential household furniture and appliances**"* · *"**electric breast
pumps**"* (= York's Breast Pump Discretionary Benefit, cross-confirmed) · *"**chiropractic services**"*.
**Y240 should be read as "York does not publish these", not "these do not exist for York residents".**

---

## ITEM 1 — HARDSHIP FUND. **YORK RUNS NO EQUIVALENT. VERIFIED ABSENT — on five legs.** But two real York/Ontario routes cover part of the same need, and one of them is a genuine York difference from Toronto.

**(a) The direct answer: NO.** York Region publishes no hardship fund, no medical-cost fund for
non-recipients, and no fund of that shape under any name. **Method, five independent legs, named:**

1. **york.ca exact-phrase on-site search** (`?search="hardship fund"`, browser UA, HTTP 200,
   194,796 bytes): **0 results.** Validated as genuinely exact-phrase — `"air conditioner"` returns 8,
   `"heat warning"` 4, `"guide dog"` 3 on the same endpoint, so 0 is a real 0 and not an inert form.
   ⚠ Deliberately **not** run against `?search_api_fulltext=`, which is inert.
2. **All 233 `/support/*` pages downloaded and full-text grepped** (the OW, financial-assistance,
   housing, children's-services and seniors trees, EN + FR), regex
   `hardship|guide dog|medical transport|air condition|cooling|extended health|drug card|trillium|special necess`.
   **Zero `hardship` hits anywhere in the tree.** (This leg also caught the Heat Relief Strategy in
   item 5 — it is not a null method.)
3. **The `/media/` document space, enumerated from those 233 pages — 299 distinct `/media/` ids.**
   This is the space no prior York finder reached. Nothing hardship-shaped in it.
4. **eSCRIBE full-text search across the ENTIRE York Council/committee corpus** (agendas, minutes,
   packages, subject indexes; the endpoint and its validation are in the hunt record §H1):
   `"hardship fund"` → **0 records.** Control: `"Home Repair Program"` → **exactly 1 record**, which
   independently reproduces Finder 08 ITEM 4's result, so the endpoint is not silently returning 0.
   Bare `hardship` → 9 records, all budget/tax agenda packages, no fund.
5. **York Regional Council's OWN alphabetical subject index for the full 2022–2026 term** —
   *"York Region Council and Committee Subject Index Nov. 17, 2022 to Jun. 25, 2026 – H"*,
   `https://yorkpublishing.escribemeetings.com/filestream.ashx?DocumentId=51290` — **PDF-EXTRACTED**
   (curl + browser UA, HTTP 200, **465,247 bytes, 29 pages**, `pypdf`; PDF CreationDate 2026-07).
   **Zero occurrences of "hardship", "health benefit", "hearing aid" or "heat relief"** in the whole
   volume. Council never considered such a fund in the term.

⚠ **The Toronto confounder fired again, exactly as Finder 03 warned.** A WebSearch for
`"York Region" hardship fund prescription drugs medical supplies low income Ontario` returned the
**City of Toronto** Hardship Fund page (`toronto.ca/.../hardship-fund/`, phone 416-338-8888) at rank
10 and a Toronto "Health Support" page at rank 1. **Neither is a York source.** Toronto is `M`
postcodes; York Region is `L`. Do not let this leak into a York row.

**(b) "Does not publish" vs "does not provide" — here they are the SAME claim, and that is unusual.**
For items 3, 4 and 5 the benefit exists in regulation and York must or may deliver it, so
non-publication says nothing about provision. **A hardship fund is different: it is a purely local,
municipally-funded creation** — Toronto funds its own out of the City budget. There is no provincial
obligation to run one. So five clean legs of local absence, including Council's own subject index for
the whole term, support the stronger claim: **York Region does not operate a hardship fund.**
Confidence HIGH.

**(c) The two routes that do exist, and what each actually covers.**

**Route 1 — Emergency Assistance (provincial, delivered through York, and it is genuinely open to
non-recipients).** Ontario Works Policy Directive **2.3 Emergency assistance**,
`https://www.ontario.ca/document/ontario-works-policy-directives/23-emergency-assistance` —
**LOADED-OK** (curl 200, 134,933 bytes), **Updated: May 20, 2026.** Quoted:
> "Emergency assistance enables the immediate provision of financial assistance to an applicant in a
> crisis or emergency situation. The provision of financial assistance in an emergency **may include
> an amount for basic needs, shelter, and benefits.**"
> "Emergency assistance may be provided where: **the applicant is not currently in receipt of social
> assistance** … the applicant has made reasonable efforts to access all other available resources …
> **failure to provide the emergency assistance will result in danger to the physical health** or a
> member of the benefit unit"
> "Emergency assistance may be provided for a period of **not more than 48 days**."
> "**A person who receives emergency assistance … cannot appeal decisions regarding the provision of
> emergency assistance or the amount of assistance issued.**"

**That "amount for benefits" clause is the functional overlap with Toronto's Hardship Fund** — it is
the door through which a non-recipient's urgent drug or medical-item cost can be met. It is capped at
48 days, it requires a physical-health danger test, and **it is NOT appealable.**
York's own page, `https://www.york.ca/support/ontario-works/applying-financial-assistance` —
**LOADED-OK** (curl 200), quoted:
> "If you are in an emergency and you live in York Region, you might be eligible for **emergency
> assistance**, which will provide you with temporary financial support."
> "You may qualify if you live in Ontario (not a visitor or tourist), are **in a crisis or emergency**,
> and do not have enough money for things like food and housing."
> "**You are not eligible if you are getting assistance from Ontario Works or the Ontario Disability
> Support Program.**"
Apply: **Emergency Assistance Application** online 24/7 via the Social Assistance Digital Application,
or **ServiceOntario 1-888-999-1142**, Mon–Fri 8:30–5. ⚠ **York does not take this intake itself.**

**Route 2 — the Trillium Drug Program (provincial), which the OW directives themselves point at.**
Directive 7.3 (LOADED-OK, Updated 2026-04-14), quoted:
> "**Regardless of eligibility for extended health benefits, recipients should inquire into alternative
> health benefit programs such as the Trillium Drug Program**, the Ministry of Health and Long-Term
> Care's Special Drugs Program and Health and Welfare Canada."
> "The Trillium Drug Program deductible is based on income and family size. Each year starting
> **August 1**, an individual/family must pay drug costs up to the appropriate deductible level
> (**approximately 4% of net family income**) before they are eligible for drug coverage. The program
> runs from **August 1 of one year to July 31 of the following year**." The deductible "can be paid in
> four installments"; prorated mid-year.

**⭐ (d) THE YORK DIFFERENCE THAT IS THE REAL ANSWER TO THE TORONTO COMPARISON.** Toronto needs a
Hardship Fund because Toronto's discretionary benefits are closed to non-recipients ("can only be
granted to persons in receipt of OW or ODSP"). **York does not have that closed door.** Finder 03
established both open-door sentences from first-party dated documents — the Adult Dental Handbook
(Dec 2025): *"Low-income residents not receiving social assistance who are ineligible or waiting to be
deemed eligible for CDCP may apply for coverage through the York Region Ontario Works Adult Dental
Program"*, and the Funerals handbook (May 2025) admitting non-recipients on an estate test.
**So the correct framing for a family is not "York has no hardship fund" — it is: York meets part of
the same need by letting non-recipients in the front door of its own dental and funeral benefits, and
routes the rest to Emergency Assistance and Trillium.** That is a materially different landscape from
Toronto's and a caregiver would never derive it.
⚠ **But note the limit honestly: York's open door covers DENTAL and FUNERALS. It does not cover drugs,
medical supplies or devices for a non-recipient — and that is precisely what Toronto's Hardship Fund
covers. For that need York has no local answer beyond Emergency Assistance and Trillium.**

---

## ITEM 5, PART B — WHAT YORK *DOES* RUN ON HEAT, since a bare "absent" would misdescribe it

The absence in the status table is an absence of a **cooling-device benefit**. York does run a
seasonal heat programme, and it is dated, current and real — but it is a **supplies distribution for
people experiencing unsheltered homelessness**, not an appliance benefit, and a housed low-income
disabled resident cannot access it.

- **Document:** *The Regional Municipality of York — **2026 Heat Relief Strategy for People
  Experiencing Homelessness***, 7 pages.
- **URL:** `https://www.york.ca/media/119956/download` — **PDF-EXTRACTED** (curl + browser UA,
  HTTP 200, `application/pdf`, **528,607 bytes**, 7 pages, `pypdf`). PDF `/Title` "York Region 2026
  Heat Relief Strategy for People Experiencing Homelessness"; **CreationDate 2026-04-28**.
- **Parent:** `https://www.york.ca/support/housing/emergency-and-transitional-housing` — **LOADED-OK**
  (curl 200), links it as *"2026 Heat Relief Strategy for People Experiencing Homelessness"*.
- **Dated currency, quoted:** *"The **2026 Heat Relief Strategy is in effect from June 1 to
  September 30, 2026**, although there may be occasions where periods of extreme heat fall outside of
  this date range."*

**What is actually distributed, quoted (§2.2):**
> "York Region Outreach Services distributes heat safety and cooling supplies to people experiencing
> homelessness **who are living unsheltered** in collaboration with Community Paramedicine and Transit
> Enforcement. Heat safety and cooling supplies including **water, sunscreen, instant ice packs,
> insect repellant, sun hats and sunglasses** help to mitigate the effects of extreme heat."

**→ No air conditioner, no fan, no cooling appliance, and no purchase or reimbursement of any kind.**
Ship it as what it is.

**Other operative facts from the same document, each quoted:**
- **The alert thresholds** (§1.3): *"**Heat Warning** — Temperatures are expected to be **31°C or
  higher and overnight temperatures are expected to be 20°C or higher or Humidex is at least 40** —
  Two days"*; *"**Extended Heat Warning** — [same criteria] — **Three or more days**"*; a
  *"Special Weather Statement"* for the first heat event of the season up to the Canada Day weekend.
- **⭐ A concrete benefit a caregiver can act on (§2.3):** *"The **EHCIL** will provide people
  experiencing homelessness with additional supports during Heat Warnings and Extended Heat Warnings,
  as appropriate, which may include **transportation and gift cards to accessible air-conditioned
  locations to purchase food and cold beverages**."*
  **Emergency Housing Central Intake Line — 1-877-464-9675 ext. 76140, 24 hours a day, seven days a
  week.**
- **⭐ The social-housing AC commitment (§2.8), quoted:** *"York Region Homelessness Community Programs
  works with **Housing York Inc.**, emergency housing service providers and **Housing with Supports
  operators** to ensure clients **have access to air conditioning in all York Region funded congregate
  living facilities**."* → **This is the closest thing York has to a cooling entitlement**, and it is a
  building-level commitment, not a personal benefit.
  ⚠ Read it **against** `/media/84736` (§Item 5 above), the 2019 advisory urging providers to
  *restrict* window AC units and prefer portable ones. **Both are York documents; they are not in
  conflict, but the practical result for a tenant is: the building must be cooled, and you may not be
  allowed to install your own window unit.** A family needs both halves.
- **Masks for wildfire smoke (§1.4), quoted:** *"York Region **Outreach Services may also distribute
  masks** to people living unsheltered to help protect them against poor air quality, such as the
  harmful effects of wildfire smoke."*
- **The LOFT Crosslinks Outreach Van also carries cooling supplies (§2.9), quoted:** *"provides food,
  clothing, harm reduction supplies **and heat safety and cooling supplies**… operates **seven days
  per week from 2 p.m. to 9 p.m.** and can be contacted by **calling or texting 1-866-553-4053**."*
  (Corroborates Finder 08's Street Outreach Van block from a second, 2026-dated Region source — and
  **resolves its currency question**: the van is live as of April 2026.)
- **Transit (§2.10), quoted:** *"YRT's **Mobility On-Request** transit service … **is available to
  seniors** within select service areas"* — ⚠ note the published gate here says *seniors*, which
  differs from the Adult Day Programs page's use of Mobility On-Request for 18+ participants. Flag,
  do not reconcile silently.
- **Contact / subscribe:** **HCPWeatherAlerts@york.ca** (heat-warning distribution list, §2.1 and §4).
- **Cool Spaces Map:** `https://experience.arcgis.com/experience/232f813a046d4d1886d1f1a60e578881/page/Page`
  (ArcGIS-hosted; linked from both the Extreme Heat page and this strategy). **JS-only** — not
  extracted; the location list was not enumerated.

---
---

# HUNT RECORD

**Sub-agents spawned: ZERO** (I was instructed not to, and did not).
**WebSearch calls used: 4** against my ~30 cap and the tree's ~200 ceiling. **I did not run out of
search budget — this sweep is CONVERGED on its five items, not truncated.** Everything else came from
direct URL probing, sitemap enumeration, a 233-page crawl, and two undocumented eSCRIBE endpoints.
**Approximate tool-call count: 47.** Run time roughly 50 minutes.

## §H1 — TWO METHOD FINDINGS, both measured, both reusable by later finders

**(1) york.ca's on-site Solr search does NOT index PDF text.** Test and consequence are at the top of
this file. Practical rule: **`?search="phrase"` IS a true exact-phrase match over HTML pages and
resource-node metadata** (`"hardship fund"` 0 · `"medical transportation"` 0 · `"cooling device"` 0 ·
`"extended health benefit"` 0, while `"air conditioner"` 8 · `"heat warning"` 4 · `"guide dog"` 3 ·
`"Canadian Dental Care Plan"` 7 on the same endpoint) — **but a 0 there says nothing about `/media/`
PDFs.** Also confirmed: `?search=` unquoted is a **fuzzy OR** match (bare `guide dog` → 370 junk
results led by "Dogs in the York Regional Forest"); always quote.
⚠ I did **not** use `?search_api_fulltext=` at any point — it is inert.

**(2) ⭐ eSCRIBE HAS A WORKING FULL-TEXT SEARCH API, and it DOES index PDF text.** This is the
strongest absence instrument found for York and no prior finder used it.
- Endpoint: **`POST https://yorkpublishing.escribemeetings.com/GetSearchData.asmx/GetSearchMeetingData`**
  (discovered by reading the `sAjaxSource` in the portal home page's DataTables config).
- Required form params, learned by iterating on its 500-error messages: `sEcho`, `iDisplayStart`,
  `iDisplayLength`, `searchText`, `filterbyMeetingTypeIds`, `filterbyMeetingTypeNames`,
  `filterByDate`, `filterByMeetingDocumentTypes`, `filterByExtensions`, `filterByLanguage`,
  **`includeConflicts`**, **`includeComments`**, `includeLegislation`, `includeMinutes`,
  `includeAgendas`, `filterByConflictMemberIds`. Omitting `includeConflicts` or `includeComments`
  returns **HTTP 500 "Missing parameter: …"** — the error names the missing field, so it is
  self-documenting. Browser UA + `X-Requested-With: XMLHttpRequest` + a Referer header.
- Returns JSON `{"iTotalRecords":N,"aaData":[…]}` with `filestream.ashx?DocumentId=` links.
- **VALIDATED before any absence was recorded from it:** `"Home Repair Program"` → **exactly 1
  record** (Committee of the Whole, April 13 2023), which **independently reproduces Finder 08 ITEM 4's
  result from a completely different method**. It supports quoted exact phrases and it searches PDF
  bodies, not just titles.
- ⚠ Note for reuse: `yorkpublishing.escribemeetings.com/Search.aspx` and `/SearchResult.aspx`
  **both 404** — the search UI is entirely AJAX. This is why "eSCRIBE has no public search endpoint"
  was concluded before; it is wrong, and here is the endpoint.

## §H2 — the `/media/` enumeration (the space that produced both finds)

**Method.** Downloaded `sitemap.xml?page=1` + `?page=2` (curl 200; **3,292 URLs** — reproduces prior
finders' count exactly), isolated the **233 `/support/*` URLs**, fetched **all 233** with a browser UA
(8-way parallel, all HTTP 200), and regex-extracted every `/media/<id>` reference. Result:
**299 distinct `/media/` ids linked from the `/support/` tree** — a space that is in **no** sitemap and
**no** `/resource/` index. Also enumerated the 8 `/media/` ids on the dental-professionals page.

| `/media/` id probed | HTTP / type / bytes | What it turned out to be |
|---|---|---|
| **80791** | 200 · application/pdf · 1,973,790 · 21 pp | ⭐ **York Region Job Search Handbook (2014)** — the ONLY York publication of the post-OW extended health benefit. **THE FIND.** |
| **113011** | 200 · application/pdf · 132,793 · 2 pp | ⭐ **Breast Pump Discretionary Benefit — Information Sheet** (PDF `/Title` "Breast Pump Discretionary Benefit Application", **CreationDate 2023-04-04**). **REFUTES Finder 08 §3A and Finder 03 §5**, both of which recorded "no policy document published, → PHONE". It is linked directly from the OW benefits page as the anchor text of the fourth bullet. See §H5. |
| **119956** | 200 · application/pdf · 528,607 · 7 pp | ⭐ **2026 Heat Relief Strategy for People Experiencing Homelessness** (created 2026-04-28) — item 5. |
| **84736** | 302→301→200 · application/pdf · 126,795 · 1 p | **"What you need to know about window air conditioning units"** (2019, Housing Services, addressed to housing providers) — an anti-AC advisory, not a benefit. Item 5. |
| 83246 | 200 · pdf · 478,390 · 15 pp | OW Adult Dental Program Handbook Dec-2025 (already held by Finder 03; re-confirmed) |
| 83236 | 200 · pdf · 299,740 · 2 pp | "Tips for a first dental visit examination" (2017) — not a benefit |
| 83241 | 200 · pdf · 4,088,198 · 2 pp | "Snack foods and drinks to choose more often" (2017) — not a benefit |
| 83251 | 200 · pdf · 156,281 · 2 pp | **Ontario Works Dental Claim Form** (2016) — practitioner form |
| 83256 | 200 · pdf · 114,918 · 1 p | **Ontario Works Denture Replacement Form** (mod 2021). ⚠ carries a phone number the dental handbook does not: *"if Dental Card is not available call **1-888-256-1112** for Dental Auth. #"* — that is the Housing Stability Program number being used as a dental authorization line. Worth the phone ledger. |
| 111881 | 200 · pdf · 2,839,723 · 1 p | Toothbrushing calendar (2022) — not a benefit |
| 111886 | 200 · pdf · 193,857 · 3 pp | "Oral Health Teaching Notes" (2022) — not a benefit |
| 111891 | 200 · pdf · 127,816 · 1 p | "Tips for a Healthy Smile" infographic (2024) — not a benefit |
| 127496 | (linked, not fetched) | Cold Weather Response Plan — out of scope for these five items |
| 96421 / 108786 | (not re-fetched) | Funerals handbook / Vision fee schedule — already held; used only as **PDF-index test fixtures** for §H1(1) |

Of the 299 ids, the remainder cluster in `children's-services` (EarlyON, child-care funding),
`housing` (Housing York Inc resident info, provider bulletins, 92 housing-location pages) and
`newcomer-services`. **None of them is a benefit schedule for any of the five items.**

## §H3 — VERIFIED ABSENCES: the four legs behind items 3, 4 and 5

Every absence in this file rests on **at least four independent legs**, and none of them is a
fetch-only miss:

- **LEG A — exact-phrase on-site search** (browser UA, HTTP 200 verified by body size, not status):
  `"guide dog"` → 3 results, **all three are proclamation news items**
  (`/newsroom/campaigns-projects/national-public-works-week`,
  `/newsroom/council-highlights/…september-25-2025`, `/newsroom/council-highlights/…april-24-2025`);
  `"medical transportation"` → **0**; `"cooling device"` → **0**; `"hardship fund"` → **0**;
  `"extended health benefit"` → **0**; `"special necessities"` → **0**; `"discretionary benefit"` → 5,
  of which the only OW one is the benefits page already held.
- **LEG B — the 233-page `/support/` tree, downloaded and full-text grepped.** Zero hits for
  `hardship`, `guide dog`, `medical transport`, `special necess`, `trillium`, `drug card`. The only
  `air condition` hits are **building-amenity lines on 20+ Housing York property pages** ("Air
  conditioned common areas") — an amenity, not a benefit, and a real trap for a keyword sweep.
  The only `extended health` hit in the tree is nil; the handbook's text is in a PDF, not the page.
- **LEG C — the `/media/` enumeration**, §H2 above. New leg, not previously run for York.
- **LEG D — ⭐ York Regional Council's OWN alphabetical subject index for the entire 2022–2026 term**,
  pulled per-letter from eSCRIBE (curl + browser UA → `pypdf`). **This is Council's own enumeration of
  every matter it considered in the term, so it is an index, not a search.**

| Volume | DocumentId | HTTP / bytes / pages | What I grepped, and what came back |
|---|---|---|---|
| **G** | 51289 | 200 · 386,326 · **19 pp** | `guide dog` → **2 hits, both proclamations**: *"Guide Dog Awareness Month 2024, Minutes 2024 Sep: K.4; 2025, Minutes 2025 Sep: K.2"* and *"Guide Dog Day, International 2023 … 2026, Minutes 2026 Apr: D.1"*. **No Guide Dog Benefit entry.** |
| **H** | 51290 | 200 · 465,247 · **29 pp** | `hardship` → **0** · `health benefit` → **0** · `hearing aid` → **0** · `heat relief` → **0** |
| **C** | 51287 | 200 · 670,422 · **49 pp** | `cooling` → **0** · `conditioner` → **0** · `cool space` → **0** |
| **A** | 51286 | 200 · 567,477 · **35 pp** | `air condition` → **0** · `asthma` → **0** |
| **M** | 51373 | 200 · 553,090 · **42 pp** | `medical transport` → **1 hit, and it is a procurement contract for a long-term care home**: *"Maple Health Centre … **medical transportation contract**, Attachment 2023 Apr: I.2.7"*, sitting between "linen and mop rental contract" and "music therapy contracts". **Not the OW benefit.** ⚠ This is exactly the kind of hit that would be mis-shipped by title alone. |
| **S** | 51294 | 200 · 500,063 · **36 pp** | `special necessit` → **0** · `service dog` → **0**. (Incidental: *"**Social Assistance Branch Transitional and Financial Supports**/Empowerment, awards, Minutes 2026 May: H.1"* — that is the internal name of York's OW branch, worth carrying.) |
| **#** | 51285 | 200 · 264,679 | numeric volume, enumerated for completeness |
| **K / V** | 51292 / 51296 | 200 · 300,677 / 269,705 | enumerated; nothing in class |
| 51283 / 51284 | — | 200 but **NOT PDF** (`<ARTI…`, `@medi…` headers) | id space is mixed-type; verified by body, not status |
| 51288 / 51291 / 51293 / 51295 | — | **404** | gaps in the id sequence — the volumes are not contiguous. ⚠ **Do not infer an absence from a 404 here**; find the id via the search API instead (that is how M=51373 was located after 51293 404'd). |

- **LEG E (item 1 only) — the eSCRIBE full-text API across the whole corpus**, §H1(2).

## §H4 — every query and URL, including the empty ones

**WebSearch (4 calls, all with "Ontario" appended per the rule):**
1. `"York Region" hardship fund prescription drugs medical supplies low income Ontario` → **no York
   fund**; returned the **City of Toronto** Hardship Fund and Toronto Health Support pages. ⚠ The
   Toronto confounder, firing exactly as Finder 03 predicted. Recorded, not used.
2. `York Region Integrated Employment Services site Service System Manager Employment Ontario
   transformation Ontario` → **the key result**: eSCRIBE DocumentId **36897**, *Integration of
   Employment Services, York Region* (WCG Canada), which settled the FTEB question.
3–4. Two supporting confirmations folded into the above.

**york.ca on-site search, `?search=` with browser UA, all HTTP 200, all bodies verified non-trivial
(190K–243K bytes, i.e. real result pages, not the 482-byte security-verification block):**
`hardship fund`(0) · `extended health benefit`(0) · `guide dog`(3) · `medical transportation`(0) ·
`cooling device`(0) · `air conditioner`(8) · `heat warning`(4) · `transitional health`(1) ·
`AccertaWorX`(1) · `Canadian Dental Care Plan`(7) · `discretionary benefit`(5) · `special necessities`(0) ·
`hardship`(6) · `emergency assistance`(2) · `clergy honorarium`(0 — PDF-index test) ·
`Bereavement Authority`(0 — PDF-index test) · `refractive error`(0 — PDF-index test).
Plus the unquoted fuzzy-OR controls: `guide+dog`(370) · `medical+transportation`(658-class) etc.,
run only to establish that the unquoted form is useless.

**eSCRIBE full-text API queries:** `"hardship fund"`(**0**) · `"Home Repair Program"`(**1** — control) ·
`dental`(148) · `"guide dog"`(20) · `"medical transportation"`(10) · `"air conditioner"`(5) ·
`"cooling"`(26) · `"hardship"`(9) · `"discretionary benefit"`(**0**) · `"extended health"`(11) ·
`"special necessities"`(**0**) · `"Trillium Drug"`(**0**).
⚠ The `"cooling"`(26) and `"air conditioner"`(5) hits are **overwhelmingly Housing York Inc agenda
packages** — building HVAC capital work, and the *Keswick Gardens Senior Apartments air conditioners,
windows and doors contract, Report 2023 May: H.3*. **Building capital work, not a resident benefit.**

**URL status ledger (everything I loaded, in addition to the `/media/` table in §H2):**

| URL | Status | What was loaded |
|---|---|---|
| https://www.york.ca/sitemap.xml?page=1 · ?page=2 | LOADED-OK | 3,292 URLs; 233 `/support/*`, 582 `/resource/*` |
| **233 × https://www.york.ca/support/…** | **all LOADED-OK** | curl 200 each, browser UA, 8-way parallel; full text + raw-HTML grepped |
| https://www.york.ca/support/ontario-works/financial-assistance-and-other-benefits | LOADED-OK | curl 200 — **and its raw HTML yielded the `/media/113011` anchor no prior finder followed** |
| https://www.york.ca/support/ontario-works/moving-towards-employment | LOADED-OK | curl 200 — "Related Resources" block yielded `/media/80791` |
| https://www.york.ca/support/ontario-works/applying-financial-assistance | LOADED-OK | curl 200 — Emergency Assistance prose |
| https://www.york.ca/support/housing/emergency-and-transitional-housing | LOADED-OK | curl 200 — Heat Relief Strategy link + shelter/drop-in tables |
| https://www.york.ca/health/environmental-health/extreme-heat | LOADED-OK | curl 200, 271,249 B → full text; **no cooling benefit** |
| https://www.york.ca/health/dental/information-dental-and-other-health-professionals-and-educators | LOADED-OK | curl 200 — 8 `/media/` ids harvested |
| https://www.york.ca/resource/window-air-conditioner-unit-recommendations | LOADED-OK → PDF | 302 → `/media/84736` → 301 → `/download`, 200 application/pdf |
| https://www.ontario.ca/document/ontario-works-policy-directives/71-summary-benefits | LOADED-OK | curl 200, 141,602 B · **Updated: May 20, 2026** |
| …/72-health-benefits | LOADED-OK | curl 200, 147,126 B · **Updated: April 14, 2026** |
| …/73-extended-health-benefits | LOADED-OK | curl 200, 151,466 B · **Updated: April 14, 2026** |
| …/74-employment-and-participation-benefits | LOADED-OK | curl 200, 144,232 B · **Updated: May 20, 2026** |
| …/77-other-benefits | LOADED-OK | curl 200, 137,609 B · **Updated: April 14, 2026** |
| …/23-emergency-assistance | LOADED-OK | curl 200, 134,933 B · **Updated: May 20, 2026** |
| …/73-transitional-health-benefit · /74-extended-health-benefit · /75-guide-dog-benefit · /76-employment-related-expenses | **404** | ⚠ **guessed slugs — they do not exist.** The real slugs were then taken from 7.1's own in-page link list, not guessed again. Recorded so nobody reads these 404s as "no such directive". |
| https://yorkpublishing.escribemeetings.com/ | LOADED-OK | curl 200, 311,835 B — source of the AJAX endpoint |
| https://yorkpublishing.escribemeetings.com/Search.aspx · /SearchResult.aspx · /MeetingsPublish/Search | **404 ×3** | the search UI is AJAX-only; see §H1(2) |
| https://yorkpublishing.escribemeetings.com/GetSearchData.asmx/GetSearchMeetingData | LOADED-OK | 500 twice while learning params, then 200 JSON |
| https://yorkpublishing.escribemeetings.com/filestream.ashx?DocumentId=36897 | **PDF-EXTRACTED** | 200 · application/pdf · 1,016,288 B · 12 pp · created 2022-09-08 |
| …DocumentId= 51285 / 51286 / 51287 / 51289 / 51290 / 51292 / 51294 / 51296 / 51373 | **PDF-EXTRACTED ×9** | Council subject-index volumes, see §H3 LEG D |
| …DocumentId= 51288 / 51291 / 51293 / 51295 / 51221 / 50725 | **404 ×6** | id-space gaps, not absences |
| …DocumentId= 51283 / 51284 | 200 but **NOT PDF** | ⚠ **verified by BODY, not status** — headers `<ARTI` and `@medi`. A 200 here is not a fetch. |
| https://experience.arcgis.com/experience/232f813a046d4d1886d1f1a60e578881/page/Page (Cool Spaces Map) | **JS-only** | not extracted; location list not enumerated |

## §H5 — ⭐ REFUTATION I owe to the pool: the Breast Pump Discretionary Benefit Program IS documented

Not one of my five, but it falls straight out of the `/media/` enumeration and it **corrects two
existing pool records** (Finder 03 §5: *"Breast Pump Discretionary Benefit Program (named on the site,
zero documentation)"*; Finder 08 §3A: *"No eligibility prose, no cap, no separate page anywhere on
york.ca (checked against the full 3,292-URL sitemap) → PHONE"*). **Both are correct that it is not in
the sitemap. It is in `/media/`, and it is the anchor of the bullet itself.**

- **URL:** `https://www.york.ca/media/113011/download?attachment` — **PDF-EXTRACTED** (curl + browser
  UA, HTTP 200, `application/pdf`, **132,793 bytes**, 2 pages, `pypdf`). PDF `/Title` "Breast Pump
  Discretionary Benefit Application", **CreationDate 2023-04-04**. Footer code "23-5062".
- **Parent:** the OW benefits page; the fourth bullet's link text *is* "Breast Pump Discretionary
  Benefit Program", `title="OW-Breast-Pump-Discretionary-Benefit-Program"`.
- **THE ELIGIBILITY PROSE, quoted (this is what was recorded as missing):**
  > "**If you receive Ontario Works (OW) or Ontario Disability Support Program (ODSP) benefits you may
  > be eligible to receive funding to rent or purchase a breast pump, if needed.**"
  ⚠ **Recipients-only** — unlike York's dental and funeral benefits, this one has **no open door** for
  non-recipients. That is a third data point on York's gate pattern and it cuts the other way.
- **The route, quoted:** *"First, be seen by a **Health Care Professional** who will: Assess your need
  for a breast pump; Decide what kind of breast pump you need and **whether you need to rent or
  purchase**"*. Approved assessors, quoted: *"**Medical Doctor, Nurse (NP, RN, RPN, PHN),
  International Board Certified Lactation Consultant, Midwife, Registered Social Worker**"*.
  *"Your Health Care Professional will **fax the application to your case coordinator**"*; *"**You must
  provide a quote to your case coordinator**"*; *"Your case coordinator will review and approve your
  application (**usually in 2 business days**)"*.
- **⏰ The recurring obligation a family would miss, quoted:** *"If you are renting a breast pump, you
  will be **reassessed monthly** by your Health Care Professional… **You need to speak to a Health Care
  Professional each month** either in person or by phone to see if you still need the pump."*
- **A free item nobody advertises, quoted:** *"If you are renting a breast pump, you will also need a
  **breastmilk collection kit**… You can obtain a kit **free of charge** during a York Region Public
  Health breastfeeding clinic visit."*
- **⚠ No dollar cap is published** — the amount is set by the quote. That part of the phone-ledger
  question stands; the eligibility and route parts do **not**.
- **Contact:** **Health Connection 1-800-361-5653**, TTY 1-866-512-6228, york.ca/breastfeeding.
- **Classification:** York names it "Discretionary" itself; corroborated by Directive 7.7's
  Director-approved list, which includes *"**electric breast pumps**"*. → **DISCRETIONARY → NOT
  appealable to the SBT.**
- **Disposition: SHIP** (was PHONE). Confidence HIGH.

## §H6 — what remains UNRESOLVED, stated so a thin result is not read as a converged one

1. **Who the current Employment Ontario Service System Manager is for the York catchment.** WCG's
   contract as published ran April 2022 – March 2024 + 2 years. The **IES designation** of the
   catchment is what triggers the FTEB withdrawal and that is not in doubt; the **current provider**
   is. → PHONE.
2. **Whether York's caseworkers in practice issue the EEHB's discretionary adult-dental / eyeglass
   riders at York's own fee-schedule caps**, or at some other figure. The join is logically forced by
   the directives but no York document states it. → PHONE.
3. **Any York-set dollar figure for medical transportation, guide dog, or a cooling device.** Four
   legs say York publishes none. Whether the caseworker applies the provincial 40¢/km and $84/month
   verbatim, or a local practice, is **not establishable from any public source** and is a phone
   question. → PHONE.
4. **The Cool Spaces Map contents** (JS-only ArcGIS app) — not enumerated. If the pool wants the
   list of York cool spaces, that needs a browser.
5. **Whether Emergency Assistance in York is in practice used for drug/medical-supply costs.** The
   directive's *"an amount for … benefits"* permits it; no York source confirms the practice. → PHONE.

## §H7 — PHONE LEDGER additions (Access York 1-877-464-9675, TTY 711, Mon–Fri 8:30–4:30)

1. Is the **Full-Time Employment Benefit** still issued to York OW participants, and who is the
   current Service System Manager for the York catchment? *(the highest-value call from this run)*
2. Does York issue the **Guide Dog Benefit** at the provincial **$84/month**, and what proof does York
   accept beyond the certificate / Attorney General registration card?
3. Does York apply **40¢/km** for medical transportation, and **how does a family request the monthly
   transit-pass equivalent** for ongoing appointments?
4. Will York fund an **air conditioner or cooling device**, and does it apply the "severe asthmatics"
   wording narrowly or use the residual health-detriment clause?
5. For the **EEHB second six-month period** — does York grant it, and does it pay the **Trillium
   deductible** in months 7–12?
6. What is the **cap on the Breast Pump Discretionary Benefit** (eligibility and route are now
   documented; only the money is missing)?
7. What is **1-888-256-1112** in the dental context? It appears on the Denture Replacement Form as the
   dental-authorization line but is published elsewhere as the Housing Stability Program number.
