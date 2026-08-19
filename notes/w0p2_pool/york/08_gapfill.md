# York Region — FINDER 08 (THE GAP-FILLER) — CANDIDATES

Run 2026-08-19. Not a modality: the named list of work the other finders identified but did not reach,
run on a fresh WebSearch budget. **STATUS: COMPLETE — all six assigned items landed.**
Written early per brief v1.13 and re-saved after every step (a host sleep hit mid-run at ~16:09).

**⚠ I used ZERO WebSearch calls.** Everything below came from sitemap enumeration, two undocumented
eSCRIBE JSON endpoints and direct URL probing. Sub-agent A used 8. **Tree total: 8 against a ~200
ceiling — this sweep is converged on its six items, not truncated.**

**At a glance:** 1 ⭐ dead row exposed (`prog_york_home_repair_program`) · 8 SHIP candidates ·
5 NEEDS-VERIFICATION · 7 verified absences with methods named · ~40 agency leads from a grant list
never before swept · 10 phone-ledger lines · and a **1,186-title index of every report York Regional
Council saw in 2024–2026**, built in three scripted calls.

---

## ITEM 1 — ⭐ YORK REGIONAL COUNCIL / COMMITTEE AGENDA CALENDAR, ENUMERATED (not sampled)

Finder 05 read three staff reports found by search and said enumerating the calendar was "the
highest-yield next step in this modality". **Done.** 87 meetings across 2024 · 2025 · 2026 (Regional
Council, Committee of the Whole Wk1/Wk2, Housing and Homelessness Committee, Human Services Planning
Board, Accessibility Advisory Committee, Board of Health, Housing York Inc, Housing Affordability
Task Force), every agenda downloaded and text-extracted, producing a **1,186-title index of every
report and attachment Council saw in the window**. Method (three undocumented JSON endpoints) is in
the hunt record §0 — it took no WebSearch calls at all.

### 1A. ⭐ Community Investment Fund — the delegated-authority mechanism, and the 2026-12-31 cliff

**Source:** *Community Investment Fund Activity Update for 2025 and Amendment to the Community
Investment Fund Framework*, Report of the Commissioner of Community and Health Services, **Committee
of the Whole, April 9, 2026**. `https://yorkpublishing.escribemeetings.com/filestream.ashx?DocumentId=49390`
— **403 to WebFetch; HTTP 200 / 292,032 bytes to `curl` with a browser UA**, 8 pages, extracted with
`pypdf`. Attachment 1 (the Framework itself) is DocumentId **49391** (169,956 bytes, 3 pages).

- **The delegated-authority fact the task asked me to hunt for, quoted:** *"As authorized by Council,
  **the Commissioner of Community and Health Services approves all projects and allocations.**"* And
  the April 2026 recommendation extends that: *"authorize the Commissioner of Community and Health
  Services to approve funding for Community Investment Fund projects during the transition period
  before a new term of Council has confirmed program priorities"*.
  ⚠ **This is the "changes with no public report" case, named.** Which agencies York funds — and
  therefore which local services exist — is a Commissioner's decision, not a Council decision. The
  only public artefact is the annual activity report.
- **⏰ A DATED CLIFF that is decision-relevant for a caregiver today, quoted:** *"**Current funding
  contracts will end by December 31, 2026.**"* New calls *"issued later this year, with funding for
  approved projects beginning in early 2027"*, and projects approved in the transition *"operate until
  December 31, 2027"*. **Every CIF-funded service named in §1B below is contracted only to
  2026-12-31.** Do not describe any of them as permanent.
- **A second, sharper cliff, quoted:** the $1.9M Pandemic Management and Recovery Reserve top-up
  *"has been committed until the end of 2026. When this temporary funding ends, it is anticipated that
  the Community Investment Fund budget will return to levels similar to 2019"* and *"the lack of
  sustainable funding may result in the **discontinuation of community services available to
  residents** including those victimized by crime, tragic circumstances, and human trafficking."*
- **Dollar figures:** 2025 budget **$7.7M** ($5.8M tax levy + $1.9M reserve); 2026 budget **$8.0M**
  ($6.1M + $1.9M). 2025 supported **114 projects by 59 community agencies**, serving **40,000+
  residents**; **agencies requested $15M against the available budget** — i.e. roughly half of
  requested demand is unfunded.
- **Priority areas approved by Council May 2023, quoted:** *"Housing stability · Mental well-being ·
  Diversity, equity, and inclusion · Food security system development · Organizational development ·
  Other critical service and emergency needs"*. ⚠ **Disability is not a CIF priority area in its own
  right** — disability-serving projects enter through housing stability and mental well-being. That
  is why a disability-shaped sweep of york.ca never reaches this list.
- **A program review is under way**, with recommendations to Council *"in the first half of 2027"*.
- **Contact:** Monica Bryce, Director, **1-877-464-9675 ext. 72096**.
- **Confidence:** HIGH. **Disposition:** DEPTH on `loc_york_community_health_services` (the
  delegated-authority mechanism + the 2026-12-31 contract horizon), and the source of §1B.

### 1B. ⭐ THE GRANT-RECIPIENT LISTS — see also ITEM 2

Delivered by sub-agent A into `notes/w0p2_pool/york/08_sub_a_grants.md` (read back off disk by me;
sub-agent A was killed by the same host sleep that killed this session, so its file stops after the
2024 table — sections 3+ were never written). Summarised in ITEM 2 below.

### 1C. Report titles in the 2024–2026 index that are NEW LEADS, with their meeting

Taken from the enumerated title index. **These are leads with a dated committee provenance, not
worked candidates** — each needs the report pulled before it can ship.

| Report title (as tabled) | Committee / year | Why it matters |
|---|---|---|
| **Integrated Living and Participation Model for Adults with Developmental Disabilities** | Communication from the **City of Richmond Hill**, dated **May 14, 2026**, to Committee of the Whole June 11 2026 | A lower-tier municipality formally asking the Region about adult DD living models. Names a model we do not carry. |
| **Disability in York Region — Results from 2022 Canadian Survey on Disability** | Accessibility Advisory Committee | The Region's own disability-prevalence baseline. |
| **Provincial Homelessness and Addiction Recovery and Treatment (HART) Hubs** | Committee of the Whole | York's HART hub designation — a live provincial program with a local site. **Not carried.** |
| **Capital Contribution for Mental Health Community Care Hub as a Funding Grant** | Committee of the Whole | A named new mental-health facility funded by the Region. **Not carried.** |
| **Family Alliance on Severe Mental Illnesses — Letter to York Region Housing and Homelessness Committee** | Housing and Homelessness Committee | A York family-side advocacy organisation for serious mental illness. **Not carried; the population is exactly ours.** |
| **Transporting Patients' Assistive Devices** | Paramedic Services | An operational rule about whether a wheelchair travels with the patient. |
| **Trail Accessibility in the York Regional Forest** | Committee of the Whole | Accessible-trail inventory. |
| **Keswick Adult Day Program Landscaping Renewal** | Committee of the Whole | Implies a **Region-operated Adult Day Program in Keswick** (Georgina). Likely LTC-attached and 65+, but it must be checked — if it is not seniors-only it is a row. |
| **York Region's Proposed 2026 to 2035 Housing and Homelessness Plan** + *Financial Implications* | Housing and Homelessness Committee 2026 | Supersedes the 2024–2027 Homelessness Service System Plan. |
| **Clovis Grant — 360kids** (deputations, 2026) | COW / HHC | 360kids is a York youth-homelessness agency; not carried. |
| **2024 / 2025 York Region Point-in-Time Homelessness Count** | COW | Dated denominators. |
| **Examining Funding Parity Issues for Human Services in York Region** | COW | The Region's own statement of its funding gap. |

- ⚠ **NEGATIVE FINDING, stated explicitly so a thin result does not read as a failed search:** across
  **all 1,186 titles in the 2024–2026 index there is NOT ONE report about a home repair, home
  renovation, home accessibility or Ontario Renovates HOMEOWNER program.** The only hits for
  "forgivable"/"repair" are CMHC loans to **housing providers** for capital repairs. See ITEM 4.
- ⚠ **NEGATIVE FINDING:** no report in the window announces the dissolution, closure, renaming or
  permanent defunding of any program in Antonio's York set. This confirms finder 05's §4 item 4 from
  an enumeration rather than a sample.

---

*(ITEMS 2–6 appended below as the hunt proceeds)*

---

## ITEM 2 — ⭐ THE GRANT-RECIPIENT LISTS (sub-agent A, read back off disk by me)

Full tables in `notes/w0p2_pool/york/08_sub_a_grants.md`. **York Region publishes a complete,
itemised, per-agency, per-project, per-dollar recipient table every year** for the Community
Investment Fund, at `https://www.york.ca/business/assistance-non-profits/community-investment-fund`:
2025 = `york.ca/media/129011/download?attachment=` · 2024 = `.../124291/...` · 2023 = `.../122031/...`.
Sub-agent A was killed by the same host sleep that killed this session; its file stops after the
2024 table and its sections 3+ were never written. **What it did deliver is first-class.**

**~40 disability-serving agencies named across three years.** The ones that matter most:

| Agency | Funded to do (source's words) | $ |
|---|---|---|
| **Lance Krasman Memorial Centre for Community Mental Health** | *"**Application Support Worker: Case management to guide residents through Ontario Disability Support Program application process.**"* | **$139,620 (2024)** |
| **VHA Home HealthCare** | *"Rebound and Reclaim: Comprehensive cleaning services and ongoing support to individuals with **serious mental illness and/or physical disabilities**, at-risk of eviction."* | $314,738 (2025) |
| **LOFT Community Services** | *"Crosslinks Supported Eviction Prevention Pilot … tenants in social housing experiencing **complex mental health and addiction challenges**"* | $383,696 (2025) |
| **Learning Disabilities Association of York-Simcoe** | *"Strategies for Life: Counselling program for young people **aged 19 to 29** … with **diagnosed learning disabilities and/or ADHD**."* | $64,159 (2025) |
| **CHATS** | *"Hoarding/Tenancy Risk Reduction: Support to low-income adults living with **mental illness, specifically hoarding disorder**"* | $94,060 (2025) |
| **YSSN** | *"Outreach Mobile Support Team: **Mental health crisis worker** … follow-up support to individuals and families who have contacted police services for a non-urgent mental health reason."* | $70,434 (2025) |
| **CMHA York Region and South Simcoe** | *"Gender Affirming Health Clinic"* | $59,570 (2025) |
| **Chippewas of Georgina Island First Nation** | *"Circle of Care Team: A mobile, **Indigenous led wellness team** will provide holistic **mental health, addictions, and aftercare support across York Region**"* | $100,000 (2025) |
| **Community Legal Clinic of York Region** | *"**Eviction Prevention Project: Legal supports for tenants with mental health challenges** who were at risk of eviction."* | $378,464 (2024) |

⚠ **The ODSP Application Support Worker at Lance Krasman is the single most on-topic item in the whole
sweep** — a Region-funded caseworker whose entire job is walking York residents through an ODSP
application. It appears in the 2023 and 2024 reports and **NOT in the 2025 report.** → NEEDS-VERIFICATION.

**Agency names that surface nowhere else** (2023 Community Needs stream, 66 agencies): DeafBlind
Ontario Foundation · Shining Through Centre for Children with Autism · S.E.A.S. Centre · Cornerstone
to Recovery · Stamp out Stigma · Live and Let Live Foundation · Community Living Georgina · Cherish
Integrated Services · Home Now.

**Transit Assistance Support Program** — a 34-agency list (2025) of who York gives YRT fares to, i.e.
a de-facto index of the Region's front-line agencies. Disability-serving: CMHA-YRSS · Community Living
Central York · Community Living York South · Hong Fook / HF Care · YSSN · (2024 also) Lance Krasman ·
Cornerstone to Recovery · Cherish Integrated Services · Live & Let Live Foundation.

**Sub-agent A's verified absences (methods in its file):** no per-agency HPP allocation exists — HPP
is a direct-to-resident benefit; york.ca names no contracted Special Needs Resourcing agency roster
because **York delivers child-care inclusion support IN-HOUSE via Early Intervention Services /
Inclusion Support Services** (that is itself a structural fact worth carrying — it differs from
Toronto's five-agency Every Child Belongs model).

⚠ **Sub-agent A reported "eSCRIBE has no public search endpoint". That is WRONG and I refuted it** —
see hunt record §0(b). Its document discovery ran through WebSearch and is therefore not exhaustive.

---

## ITEM 3 — THE NON-DENTAL DISCRETIONARY BENEFITS. **SETTLED, and two of them have real documents.**

The prior finder searched for these and found no York source. **The reason is that they are not on any
benefits-shaped page — they are on `york.ca/support/ontario-works/ontario-works-resources`, a
filtered Drupal resource view, and in the `/resource/` namespace.**

### ⭐ 3A. The menu itself — York names only FOUR, and one of them is the mystery item

**URL:** `https://www.york.ca/support/ontario-works/financial-assistance-and-other-benefits` — **LOADED-OK**.
Complete published list, quoted:
> *"You may get financial assistance for some special items and services in addition to your monthly
> allowance. Speak to your Ontario Works team to see if you qualify for financial assistance for:
> **Dental care · Vision care · Special diet allowance · Breast Pump Discretionary Benefit Program**"*

⚠ **NO-ELIGIBILITY-PROSE on the page itself** — *"Speak to your Ontario Works team to see if you
qualify"* is the whole test as published.
✅ **The "Breast Pump Discretionary Benefit" is REAL and this is its source.** It surfaced in a search
snippet on a prior finder's run and was never run down. It is York Region's own OW page, and the
program's full published name is *"Breast Pump Discretionary Benefit Program"*. **No eligibility
prose, no cap, no separate page anywhere on york.ca** (checked against the full 3,292-URL sitemap).
→ PHONE.

### ⭐ 3B. MANDATORY vs DISCRETIONARY — settled in York's own words

**URL:** `https://www.york.ca/support/ontario-works/appealing-decisions` — **LOADED-OK**. Quoted:
> *"If you disagree with the internal review decision you may file an appeal with the Social Benefits
> Tribunal. **You cannot appeal an eligibility decision for a benefit that is discretionary.**"*
> … *"**You have 30 days** from the day the eligibility decision was made to file a request for an
> internal review. A Notice of Decision letter will be mailed to you within 30 days."*

**This is the rule that decided the Toronto answer, stated by York on its own site**, with the 30-day
internal-review clock. Contact for an internal review: Access York **1-877-464-9675**, TTY 711,
Mon–Fri 8:30–4:30.

### ⭐ 3C. FUNERALS, BURIALS AND CREMATIONS — a full 11-page handbook, **dated MAY 2025**

**Source: "YORK REGION FUNERALS, BURIALS AND CREMATIONS HANDBOOK, MAY 2025", 11 pages.**
`https://www.york.ca/resource/funerals-burials-and-cremations-policy` → redirects to
`https://www.york.ca/media/96421/download` — **HTTP 200, application/pdf, 376,916 bytes**, extracted
with `pypdf`. **This is a practitioner handbook** — *"It has been written for funeral directors and
cemetery and crematorium administrators"* — which is exactly the pattern that hid the dental rules.

- **It is DISCRETIONARY, and the handbook says so, quoted:** *"The provision of **this discretionary
  benefit** for financial assistance for a funeral, burial and cremation to a person in need is
  regulated by the Ontario Works Act, in accordance with policy guidelines established by the Ministry
  of Children, Community and Social Services and York Region."* → **therefore NOT appealable to the
  Social Benefits Tribunal** per §3B.
- **⭐ THE DISABILITY HOOK, quoted:** *"This benefit is available for those who pass away while
  receiving assistance from Ontario Works (OW), **Ontario Disability Support Program (ODSP) or/and
  Assistance for Children with Severe Disabilities (ACSD)**, as well as for **deceased York Region
  residents who do not have enough money in their estate to cover funeral expenses** and are
  determined eligible for assistance."*
  ⚠ **ACSD again.** This is the FOURTH York program in this sweep where Assistance for Children with
  Severe Disabilities is a named direct key (dental/HSO, PLAY+camp, and now funerals). **In York, ACSD
  is a master key** — that pattern belongs in the area prose.
  ⚠ And, as with dental, **non-recipients are admitted** — the estate test, not a caseload test.
- **⏰ THE TRAP THAT COSTS A FAMILY THE WHOLE BENEFIT, quoted twice:** *"The service provider should
  not agree to a contract or provide service before advising the next of kin to contact York Region.
  **York Region will not assist with the cost if a contract has been signed or service has been
  provided prior to approval.**"* Exceptional circumstances: *"York Region may consider assisting with
  the cost of the funeral **up to 15 days after the service** (i.e., the deceased passed away and
  required a weekend burial for religious observances)."*
- **⚠ A second trap that is genuinely counter-intuitive, quoted:** *"If the Proof of Death certificate
  is given to the next of kin, they may submit the death certificate to apply for the **Canada Pension
  Plan (CPP) death benefit** and may have withdrawn any assets… As a result, the eligibility decision
  will be withheld until the amount of monies that may have been recovered by the next of kin is
  known."* And: *"**York Region is entitled to recover any money paid for funeral services from
  assets/income of the deceased person.** For example, bank accounts, Canada Pension Death Benefit or
  Life Insurance."* — claiming the CPP death benefit reduces or delays this benefit.
- **MAID is named, quoted:** *"York Region may also assist with the cost of **pre-arranged funeral
  services for Medical Assistance in Dying (MAID) customers** if they meet the eligibility requirements."*
- **Rates (plus applicable taxes):** Basic/direct-disposition funeral **up to $1,770** · Traditional
  funeral **up to $4,270** · **Burial up to $1,300** · **Cremation up to $620**.
  **Child rates, published:** 5–10 yrs **$2,120** · 3–4 yrs **$1,505** · 1–2 yrs **$1,095** ·
  1–11 months **$720** · **stillborn $170**.
  **Additional charges:** death registration at actual cost · clergy honorarium up to $100 ·
  coroner's cremation authorization at actual cost · **transportation $1.20/km beyond 40 km** ·
  oversize casket up to $100 · **Bereavement Authority of Ontario Consumer Protection Fee $30**
  (BAO raised it to $30 per interment/scattering/cremation on **July 1, 2023**).
- **Named exclusions (upgrades that VOID the contract, quoted):** *"If the next of kin wishes to
  upgrade… **York Region will not pay for the cost of funeral, burial, and cremation services and the
  contract with York Region will be null and void.**"* — plot purchased at time of death, concrete
  liners/crypts, headstones, disinterment, extra storage, shipping out of province, police escort.
  Items the family may pay for itself without voiding: prayer cards, organist, flowers, obituary
  notices, use of a cemetery/crematorium chapel, extra multicultural/religious service charges.
- **Transportation rule, quoted:** York pays if burial is *"outside York Region and within a
  neighbouring municipality (Peel, Durham, Simcoe, and City of Toronto)"*; the family pays for a
  non-neighbouring municipality or another province/country.
- **Route:** next of kin calls **Access York 1-877-464-9675** BEFORE signing anything → assessed
  *"within 24 business hours"* → caseworker sends a **Funeral Vendor Approval Form** direct to the
  funeral home/cemetery.
- **Statutory basis, quoted:** *"regulated by the Funeral, Burial and Cremation Services Act, Anatomy
  Act and the Public Hospitals Act"*, and *"upon receiving a written direction from a delivery agent,
  as defined in the Ontario Works Act, a cemetery operator who has an available lot **shall** provide
  a lot"*.
- **Confidence:** HIGH. **Disposition: SHIP.**

### ⭐ 3D. VISION CARE — the fee schedule, with caps

**Source: "Vision Care Fee Schedule Information and Authorization Form Change"**, 3 pages.
`https://www.york.ca/resource/vision-care-fee-schedule-0` → `https://www.york.ca/media/108786/download`
— **HTTP 200, application/pdf, 352,659 bytes**, extracted with `pypdf`.

- **Quoted:** *"The **Ontario Works (OW) Vision Care Benefit** provides assistance to eligible
  individuals with the purchase of optical goods and services from eye care professionals. **Coverage
  of vision care benefits is limited to basic eyewear and replacements.**"*
- **The cap rule, quoted:** *"Payments provided by York Region will not exceed the amounts shown in
  the MCSS Vision Care Fee Schedule and **requests submitted for items not included in the MCSS Vision
  Care Fee Schedule will not be authorized.**"*
- **Caps (MCSS 2014 schedule, still the operative one):** **Frame $42.20** (code 017) · **Case $2.00** ·
  single-vision CR39 $68.50 · polycarbonate $76.50 · bifocal $94.50 / $123.00 · PALs $205.50 / $243.00 ·
  trifocal $132.00 / $171.00 · prism $27.50 · photochromic $105.00 · re-edging own lenses into a new
  frame $20.00. **High-index (≥8 dioptres): single vision 1.67 $300.50 · bifocal $388.50 · PALs $461.00.**
- **⏰ Frequency, quoted:** *"All eligible beneficiaries may receive new lenses and frames **every 3
  years**, when necessary."* **BUT:** *"**Children may receive new lenses anytime there is a change in
  prescription.**"* — a real and useful asymmetry for a family with a child.
- **The adult early-replacement test, quoted verbatim** (this is a checkable number a caregiver can
  take to an optometrist): *"A significant change in prescription is defined as a change in refractive
  error of **not less than 0.5 diopter** to the sphere or cylinder power, or a change in axis equal to
  or greater than: 20 degrees for a cylinder power of 0.50 diopters or less; 10 degrees for a cylinder
  power of more than 0.50 diopters but not more than 1.0 diopter; 5 degrees for a cylinder power of
  more than 1.0 diopter."* Prescriber must attest, or the beneficiary files a **Significant Change
  Vision Care Form**.
- **Top-up rule, quoted:** *"A client may choose a more expensive frame and **pay the difference in
  cost directly to the supplier**."* — the opposite of the dental program's balance-billing ban;
  the two York benefits diverge on this and a caregiver would not guess it.
- **Tints, quoted:** *"Lens tints will only be covered when they are prescribed by an Optometrist or
  Ophthalmologist for **medically necessary** eye or vision conditions."*
- ⚠ **MANDATORY-vs-DISCRETIONARY: NOT STATED in this document.** Under O. Reg. 134/98 vision care for
  OW recipients is a mandatory benefit, but **I did not find York saying so** and I am not asserting it
  from the regulation. → the classification is NEEDS-VERIFICATION; the schedule and caps are HIGH.
- **Confidence:** HIGH on the caps, frequency and rules. **Disposition: SHIP.**

### 3E. THE REST OF THE MENU — a VERIFIED ABSENCE by enumeration, with the method named

**Hearing aids · prosthetics and orthotics · ADP co-pay · medical transportation · guide dog benefit ·
employment-related expenses: York Region publishes NO page and NO document for any of them.**

**METHOD (this is an enumeration, not a fetch-only miss):**
1. **The Region's own `sitemap.xml`, `lastmod 2026-08-19T10:00:11-04:00`, dumped in full — 3,292 URLs**
   (`https://www.york.ca/sitemap.xml` → `?page=1` and `?page=2`). Grepped for
   `hearing|prosthe|orthot|guide dog|transport|diet|repair|renovat`. The only hits are a garbage
   `bindicator/hearing-aid` sorting page, Vision Zero road safety, and a `repair-cafe` campaign.
2. **The Region's `/resource/` document index — 582 resources, enumerated from the same sitemap.**
   It contains **`funerals-burials-and-cremations-policy`** and **`vision-care-fee-schedule-0`** and
   **nothing else** in this class. There is no hearing-aid, prosthetics, transportation, guide-dog,
   special-diet or breast-pump resource.
3. The OW benefits page (§3A) names four benefits and stops.

**Special diet allowance** — named on the York page (§3A) but with no York prose, no form and no
amounts; it is a **provincially-set MANDATORY benefit** under O. Reg. 134/98 administered by the
caseworker. **York publishes nothing of its own.** → the York-specific administration is PHONE.

**→ PHONE LEDGER**, Access York 1-877-464-9675: does York fund hearing aids / the ADP 25% consumer
share / prosthetics / medical transportation / a guide-dog benefit as discretionary benefits, what are
the caps, and what is the Breast Pump Discretionary Benefit Program's eligibility and cap?

---

## ITEM 4 — ⭐ `prog_york_home_repair_program`: **SETTLED AS A VERIFIED ABSENCE ON THREE INDEPENDENT LEGS**

The task said: find the real page, or establish from a Region source that it no longer runs — and do
NOT conclude "ended" from 404s on guessed URLs. **I did not use a single guessed URL.** Three
enumerations, each of a complete Region-published index, and all three come back empty.

**LEG 1 — the Region's own sitemap, dumped in full.** `https://www.york.ca/sitemap.xml` →
`?page=1` + `?page=2`, **`lastmod 2026-08-19T10:00:11-04:00`** (i.e. today), **3,292 URLs**.
Grepped for `repair|renovat|home.?modif|accessib`. The **only** matches are
`/environment/garbage-and-recycling/bindicator/home-office-equipment`,
`/newsroom/campaigns-projects/repair-cafe` (a waste-diversion event) and accessibility-committee
pages. **The entire `/support/housing/` tree is enumerable from the sitemap and contains 16 program
pages plus 92 individual housing-location pages — none of them is home repair.** The entire
`/support/financial-assistance/` tree has four children: child-care fee subsidy, food access,
homemakers services, recreation subsidies.

**LEG 2 — the Region's `/resource/` document index, 582 documents, enumerated from the same sitemap.**
No home-repair application form, guideline, policy or fact sheet exists in it.

**LEG 3 — ⭐ York Regional Council's OWN SUBJECT INDEX for the whole 2022–2026 term.**
*"York Region Council and Committee Subject Index Nov. 17, 2022 to Jun. 25, 2026"*, published
per-letter on eSCRIBE. The **"H" volume** (DocumentId 51290, 29 pages, curl+UA → `pypdf`) is Council's
own alphabetical index of every matter it considered in the term. **It has no "Home Repair Program"
entry.** What it *does* have under H: *Home Now* · *Housing Accelerator Fund* · *Housing Affordability
Resource Program* · *Housing Provider Loan Program* · *Housing Solutions: A place for everyone* ·
*Housing York Inc.* — the Region's real, current housing program set. Separately, a keyword pass over
all 1,186 report titles in the enumerated 2024–2026 agendas returns nothing.

**CONCLUSION.** **The York Region Home Repair Program is not a live program.** It is absent from the
Region's website (complete sitemap, dated today), absent from the Region's document library, and
absent from Council's own subject index for the entire 2022–2026 term. Finder 05's Wayback CDX
showed the only two captures of `york.ca/homerepair` (both 2024-05-18) were **already 404**.

⚠ **What I did NOT establish, and will not assert:** a Region source that says the words "this program
has ended", and a termination date. The last Council document that names it is the **2014-11-13**
report *"Updating the York Region Home Repair Program"* (`york.ca/media/67956/download`), found by
finder 05, and the eSCRIBE full-text search for the exact phrase `"Home Repair Program"` across the
entire portal returns **exactly one record — the Committee of the Whole agenda package of April 13,
2023.** So the program was still being referred to in a Council package in **April 2023** and has left
no trace since. → **The row must not present it as live.** Disposition: **ABSENCE (row correction) +
one PHONE call to date the ending.**

---

## ITEM 5 — ⭐ GEORGINA ISLAND COMMUNITY PARAMEDICINE: the council memo FOUND, the $1M figure recovered,
and the Community Paramedicine Program's own service prose obtained

**I found the council document finder 05 could not locate.**

**Source: "Provision of Healthcare Supports to Chippewas of Georgina Island First Nation",
Memorandum dated September 25, 2025 from Lisa Gonsalves, Commissioner of Community and Health
Services, to Committee of the Whole October 9, 2025, item H.1.1 — Recommendation: Receive.**
`https://yorkpublishing.escribemeetings.com/filestream.ashx?DocumentId=48012` — **HTTP 200,
235,663 bytes, 7 pages**, curl + browser UA → `pypdf`.
Found by enumerating the Oct 9 2025 COW agenda, cross-checked against Council's own **"C" Subject
Index**, which carries exactly one entry: *"community paramedicine … and Chippewas of Georgina Island
First Nation, **Memo 2025 Oct: H.1.1**"*.

### ⭐ THE FUNDING FIGURE — it is **$1 MILLION**, and finder 05's confounder warning is confirmed
> *"York Region Paramedic Services has submitted a funding proposal to Ontario Health for **$1
> million** to fund expansion of services on the Island. If approved, this funding would cover
> expansion of services, including the purchase of an ambulance, staffing for on-Island coverage, ice
> water rescue equipment, satellite technology, training, Indigenous cultural supports and medical
> supplies. **If the application is unsuccessful, municipal property taxes will not be affected, while
> current services will remain status quo** under existing Community Paramedicine Program funding."*

**The $60,181,585 land-ambulance total and the $2,779,840 Dedicated Offload Nurses figure are a
DIFFERENT envelope. Confirmed: this proposal is $1M. Never conflate them.**

### ⭐ THE OUTCOME — still not decided, and I can now say so from a Region source with a date
> *"**As of September 19, 2025, there has been no official response to the Region's funding proposal
> to Ontario Health.** While the Region awaits a decision, the program will be sustained through
> existing provincial funding allocated to York Region's Community Paramedicine Programs."*

And **no later Council item exists**: the Subject Index covering **Nov. 17 2022 → Jun. 25 2026** lists
this memo and nothing else on the subject. **So through 2026-06-25 there is no published outcome.**
Write it as *"proposed September 2025; no decision published as of the Council record to June 2026"* —
not as "pending" (unbounded) and not as "delivered".

### ⭐ THE COMMUNITY PARAMEDICINE PROGRAM'S OWN SERVICE PROSE — Appendix A, quoted in full
*"York Region Paramedic Services operates the following Community Paramedic initiatives:"*
- **CP@Clinic / Paramedic Referral Program (PRP)** — *"an evidence-based collaborative program where
  Community Paramedics provide programs in seniors' housing buildings and in clients' homes"*
- **Emergency and Transitional Housing Program** — *"regular clinic hours at emergency housing
  (homeless shelter) locations and/or homeless drop-in centers across York Region where paramedics
  provide clients with primary health assessments, health coaching and education, **health care system
  navigation**, influenza vaccination and human service referrals"*
- **Community Paramedicine for Long-Term Care** — *"Supports people who are currently on the long-term
  care waitlist, as well as individuals who are **eligible or soon to be eligible for placement on the
  long-term care waitlist**, to remain safe and stable in their own homes"*
- **Community Paramedicine for Long-Term Care Plus** — *"Extends community paramedicine services into
  long-term care homes… 24/7 diagnostic services, such as point-of-care bloodwork, urinalysis, and
  ultrasound"*
- **Community Paramedicine Program for Georgina Island First Nations** — *"Provides community-based
  clinic to support Georgina Island residents managing chronic health [conditions]… clients can access
  primary health assessments, health coaching and education and health care system navigation"*

⚠ **HONEST SCOPE READING — this is service prose, not an eligibility gate, and there is no age or
disability test published for any stream.** Two of the five streams are seniors-shaped
(CP@Clinic in seniors' housing; both LTC streams). **The two that are age-neutral and in-population
are the Emergency and Transitional Housing stream and the Georgina Island stream.** Do not ship this
as a disability program on the LTC streams' strength.

### Funding status — a dated distinction that matters
> *"These programs are currently supported through **time-limited funding agreements, except for the
> Community Paramedicine for Long-Term Care program which the Province made permanent in August 2025**."*

### The Georgina Island clinic, with real operating numbers
- Launched **June 2025**; *"The clinic currently operates **one day a week for eight hours**"*;
  *"there have been **22 service visits supporting 14 unique clients**"* (to Sept 2025).
  *"The team intends to offer home healthcare visits in the future."*
- Cost: **$50,000 for June–December 2025**; **~$168,000 estimated annual** (staffing, ambulance,
  supplies), *"managed within the Council-approved 2025 budget"*.
- **⚠ FERRY HOURS — A CORRECTION TO THE MEDIA RELEASE.** This memo says *"The ferry is operational
  daily between **6:00 a.m. and 11:30 p.m.**"*; the Oct 29 2025 media release (orchestrator §B9) says
  6:30 a.m. **Prefer the council memo.** *"In winter, the ferry often cannot operate due to ice buildup
  on Lake Simcoe… During winter months, travel is limited to airboats and vehicles, depending on ice
  conditions."*
- **The on-Island health baseline, quoted — this is the fact that makes any York answer wrong if it is
  flattened:** *"The Georgina Island Health Centre runs **clinics only on Thursdays** staffed by a
  nurse practitioner and three nurses due to low federal and provincial funding. The Health Centre is
  working to recruit a new doctor to expand clinic hours after the previous physician left."*
  Paramedic mobile clinics run **Mondays**. *"There are no grocery stores, gas stations or public
  transit on the Island."*
- **Emergency reality, quoted:** *"patients are transported off the Island by ambulance and ferry, a
  process that can take **over an hour during the day** when the ferry is operational and **several
  hours overnight**. … **The absence of a helipad** further limits emergency access."*
  *"Between 2022 and August 2025, there were **179 emergency calls** on the Island."*
- **Standing money:** *"ongoing **annual funding of $16,320** provided to York Region Paramedic
  Services through the **Land Ambulance Service Grant** to support emergency response on Georgina
  Island"*, plus a decommissioned ambulance donated in September 2014 to the Nation's *"volunteer
  Emergency First Response Team"*.
- **Contact:** Chris Spearen, Chief, Paramedic Services, **1-877-464-9675 ext. 74709**.

### ⭐ NEW ENTITY off the same memo — the **Bridging Gaps** program
> *"Since 2023, York Region's Community Safety and Well-being Plan has funded the **community led
> Bridging Gaps program delivered through Georgina Island's Biindigen Wellness Centre**. Funds are
> leveraged through the **Building Safer Communities Fund**. … The Bridging Gaps program, **a
> culturally grounded and trauma-informed wellness initiative integrating traditional healing
> practices with Western approaches**, continues to expand… Between April and July 2025, **over 75
> individuals on Georgina Island have been engaged.**"*
⚠ *"Discussions about ongoing funding for this and other Community Safety and Well-being initiatives
are underway"* — i.e. not secured. This gives the orchestrator's §B9 Biindigen block the named,
funded program it was missing, and moves Biindigen from bare-health-framing toward a nameable service.
Disposition: NEEDS-VERIFICATION (no published disability eligibility prose), but a real named program.

### ⚠ VERIFIED ABSENCE — York Region publishes NO public page for Community Paramedicine at all
**METHOD:** the complete 3,292-URL sitemap (lastmod today). The `/health/paramedic-services/` tree has
exactly five children — ambulance record release, CPR and AEDs, personal medical information kits,
request paramedics for your event, when to call 911. **No community-paramedicine page exists**, and no
URL anywhere on york.ca contains "community paramedic". **A family cannot find this program on the
Region's website.** The only public description is Appendix A of a council memo. → the program's
eligibility, referral route and phone number are **PHONE**.

---

## BONUS FINDS FROM THE SITEMAP ENUMERATION — three of them are strong, and one is a top-3 find

### ⭐⭐ York Region **Adult Day Programs** — 18+, and they include an **ABI** stream and an **APHASIA** stream

**This is the eligibility-prose-not-the-title rule paying off at maximum value.** The page lives at
`/health/**seniors-services**/adult-day-programs`, so every seniors-filtered sweep drops it and every
disability-filtered sweep never reaches it. **It is not a seniors program. It is explicitly 18+ and
two of its five streams are defined by disability, not age.**

- **URL:** `https://www.york.ca/health/seniors-services/adult-day-programs` — **LOADED-OK** (curl+UA).
  Reached by enumerating york.ca's sitemap, not by search.
- **What it is:** Region-operated day programs — *"provide stimulating activities for eligible
  individuals 18 years or older referred by Ontario Health atHome, and **offer caregivers support and
  respite**."*
- **Who runs it:** The Regional Municipality of York, Community and Health Services (regional tier),
  operated directly by the Region.
- **Ages, quoted:** *"York Region's Adult Day Programs are for individuals who are **18 years or older**"*.
- **Disability hook — the streams, each with its own published population, quoted:**
  - **ABI Program** (Maple Health Centre, Tue + Fri 9:00–3:30) — *"For adults **18 years and older,
    living with the effects of an acquired brain injury.**"*
  - **Aphasia Program** (Maple Health Centre, Wed 9:00–3:30) — *"For adults **18 years and older living
    with aphasia or related communication disorders.**"*
  - **The Meeting Place** (Mon–Fri 7:30–6:00) — *"For adults over the age of 18 with (including
    Alzheimer's disease) and other **cognitive impairments**."* (the page's own sentence is malformed)
  - **The Club** (Mon + Thu 7:30–6:00) — *"For adults over the age of 18 who live with **enhanced
    cognitive impairments and physical disabilities**, socially isolated…"*
  - **Keswick ADP Program** (Mon–Fri 7:30–5:00) — frail, socially isolated, or *"diagnosed with
    dementia (including Alzheimer's disease), **an acquired brain injury or aphasia** or other
    age-related illnesses"*.
  ⚠ **ABI and aphasia in the 18+ band are categories with no York coverage in Antonio at all.**
- **Full eligibility test, quoted:** referred by Ontario Health atHome · valid Ontario health card ·
  *"Live in a community setting"* · *"Can adhere to our procedures for medication reminders"* ·
  *"Would benefit from socially interacting with others"*.
- **⚠ NAMED EXCLUSIONS — the part a caregiver must know before hoping, quoted verbatim:** individuals
  are **not** eligible if they require *"Two-person transfers"*; *"Extensive assistance with personal
  care (e.g., changing incontinence products, personal cleansing during toileting, consistent
  one-on-one support requirements, assistance with eating etc.)"*; *"Management of severe disinhibited
  behaviours or disruptive agitation"*; *"Management of any behaviours that are threatening to other
  clients or staff"*. And: *"**The use of restraints and isolation are not allowed** within the Adult
  Day Programs"*.
- **Locations:** **Maple Health Centre, 10424 Keele Street, City of Vaughan** (The Meeting Place,
  Aphasia, ABI, The Club) · **Keswick, 43 The Queensway North, Town of Georgina** (ADP Program).
  ⚠ **Two sites only, one in the far south and one in the far north — nothing in Markham, Richmond
  Hill, Newmarket or Aurora.**
- **Cost, quoted:** *"Each program has a **daily fee for service**. **Subsidies are available for
  qualified participants upon intake to the program.**"* ⚠ **No fee amount and no subsidy criteria are
  published** → NO-ELIGIBILITY-PROSE on the subsidy. Contact **Christina Burns, 1-877-464-9675
  ext. 76079**.
- **How to apply:** **referral only, through Ontario Health atHome Support Services, 1-888-470-2222.**
  A family cannot self-refer. That is a hard routing fact.
- **Operational facts worth carrying:** lunch and snacks served daily; families drop off/pick up or
  arrange **YRT Mobility On-Request** (staff supply the application); *"Participants on a **waitlist**
  … will be offered the opportunity to join **virtual programs**"*.
- **Currency evidence:** live weekday schedules per stream; named current staff contact; linked
  *Adult Day Programs – Bill of Rights* and *Adult Day Programs – Brochure* resources.
- **Confidence:** HIGH on everything except the fee and subsidy figures.
- **New?** **NOT in the York inventory.** Also answers the ITEM 1C lead *"Keswick Adult Day Program
  Landscaping Renewal"* — the Keswick ADP is real, Region-operated, and 18+.
- **Disposition: SHIP.** Fee/subsidy figures → PHONE.

### ⭐ York Region Public Health **DENTAL CLINICS** — this closes the orchestrator's §B10 open question

The orchestrator's dental-handbook block explicitly said: *"Finder 03 must still establish separately
whether York Region Public Health operates actual dental clinic sites."* **It does.**

- **URL:** `https://www.york.ca/health/dental/dental-care-clinics-children` — **LOADED-OK**.
- **Quoted:** *"If you would like to bring your child in for a dental screening call 1-877-464-9675
  x74388 to book an appointment in **one of our five dental clinics**."*
- **Locations published:** **Newmarket** 17150 Yonge Street · **Richmond Hill** 50 High Tech Road ·
  **Markham** 4261 Highway 7 East, Unionville · **Vaughan** 9060 Jane Street.
  ⚠ **The page says five clinics and lists four addresses.** Flag it; do not publish "five".
  **Hours: Monday–Friday 8:30 a.m.–4:30 p.m., by appointment only.**
- **Eligibility, quoted:** First Dental Visit and routine screening — *"Children 17 years of age or
  younger"*. Preventive treatment — *"They are 17 years of age or younger"* **and** *"**The cost of
  dental services is difficult to pay**"* (no income figure published; a self-declared affordability
  test, which is unusually low-friction and worth saying plainly).
- **What preventive covers, quoted:** *"Cleaning (scaling and polishing) · Dental health and oral
  hygiene instruction · Professionally applied topical fluoride · **Sealants**"*.
- **Consent rule worth carrying, quoted:** *"Parental consent and a medical history are needed. **Youth
  who come to a dental clinic without a parent have to complete a medical history and may be able to
  consent for themselves.**"*
- **Screening happens in schools, online and by appointment**, and *"Families in need of financial
  support will be supported with the application process for the Healthy Smiles Ontario Program"*.
- **Contact:** **1-877-464-9675 ext. 74388.**
- **Disposition:** the `public_health_dental` cell is filled **twice over and by two different shapes
  of answer** — a Region-operated CLINIC network (this) and a Region-administered BENEFIT paid through
  Accerta to private dentists (orchestrator §B10). **Say which one in the row.** SHIP.

### LOFT Crosslinks **Street Outreach Van** — a mobile service with a live dispatch number

- **URL:** `https://www.york.ca/support/street-outreach` — **LOADED-OK**.
- **Quoted:** *"York Region Public Health is a partnering agency working with the **Loft Crosslinks
  Street Outreach Van**… mobile services and supplies for people who are street involved, homeless and
  at risk of being homeless at various locations throughout York Region."*
- **Services, quoted:** *"**Mental health and addiction resources · Crisis support, intervention and
  prevention** · Referrals to shelters and other community supports · Sexual health information and
  resources · **Harm reduction services**"*. Staff *"can include: **mental health workers**, harm
  reduction and outreach workers, **peer support workers**, housing outreach workers"*.
- **Cost:** *"Services and supplies are provided at no cost to eligible clients."*
- **⭐ How to reach it — this is the useful part:** *"To schedule a meeting place and time with the
  Street Outreach Van, call **1-866-553-4053** or **text 416-274-4972**."*
  **Hours: seven days a week, 2 p.m.–9 p.m., excluding statutory holidays.**
- ⚠ **A currency question worth resolving:** sub-agent A found the CIF grant *"Crosslinks Street
  Outreach"* ($410,751) in the **2024** recipient table and **not** in the 2025 table, while this
  Region page is live. Two readings: the service moved to a different funding line, or the page is
  stale. → NEEDS-VERIFICATION; the phone/text numbers make it cheap to check.
- **Disposition:** DEPTH on `loc_loft_community_services` (which the orchestrator already corrected
  for York routing) — this is a second, distinct LOFT service delivered in York.

---

## ITEM 6 — ⭐ `snow_or_yard_assistance`: **THE FIVE ARE NAMED.** Finder 05's count is confirmed and closed.

Finder 05 established that *"5 of 9 municipalities run one and we carry none"* but could not name them.
**Named. And they are five completely different program shapes**, which is the point.
**METHOD: each municipality's own `sitemap.xml` dumped and grepped** (`markham.ca` 200 · `king.ca` 200 ·
`townofws.ca` 200 · `eastgwillimbury.ca` 200 · `richmondhill.ca` 200 · `georgina.ca` **404** ·
`vaughan.ca` **403**), then the named pages loaded directly. **Markham's is inside a COLLAPSED
ACCORDION** — the parent page tells you to *"refer to the Snow Windrow Removal Assistance Program
accordion below"* and a naive extractor returns the pointer without the content.

| # | Municipality | Program | Shape | Disability gate (quoted) | Money |
|---|---|---|---|---|---|
| 1 | **Newmarket** | Residential Windrow Opening Pilot | Town-contracted service, capped at 100 households | *"Person with a disability that demonstrates a financial limitation"* + ODSP proof + no able-bodied adult in the dwelling | free |
| 2 | **Aurora** | Windrow Removal Pilot | Town-contracted service | *"all occupants of the address over the age of 16 are unable to remove snow… must provide a provincial disability permit or a note from a doctor"* | **$200**, waived on ODSP/GIS |
| 3 | **King** | **Senior Snow Removal Assistance Program** | Township service, one car-width, **only above 10 cm** | *"The Township of King can assist by providing services to **senior citizens and persons with disabilities**."* News release adds *"who live alone"* | **free** |
| 4 | **East Gwillimbury** | **Snow Removal Financial Assistance Program** | **REIMBURSEMENT — you hire your own contractor** | *"Be 65 years of age or older… **or be an applicant with a permanent physical disability**"*; proof for under-65s = *"a provincial disability permit or a note from a doctor"* | **$150 grant, only 75 available** |
| 5 | **Markham** | **Snow Windrow Removal Assistance Program** | City service, one car-width, **above 7.5 cm**, cleared within 4 hours | *"all individual(s) residing in the household must be **60 years or older**… If any members of the household are between the ages of **12 years and 60 years**, **a current and valid doctor's certificate confirming they are physically unable to clear snow** must be provided."* | free |

**NOT disability-gated — universal, so NOT rows, but a useful negative:**
- **Richmond Hill** — `richmondhill.ca/en/living-here/windrow-clearing-program.aspx` LOADED-OK.
  *"The City provides snow windrow clearing service for **50,000+ local, residential driveways**"* —
  everyone gets it, and the only action is **opting OUT** (deadline **November 15** annually, and
  *"Once you have opted out for the season, **you cannot opt back in**"*). Access Richmond Hill
  905-771-8800.
- **Whitchurch-Stouffville** — `townofws.ca/live/roads-parking-and-traffic/winter-roads/snow-plowing/`
  LOADED-OK: the Town runs *"road, sidewalk, and **windrow** plows"* on a live plow-tracker, with no
  application and no eligibility gate. Universal.
- **Vaughan** — established by finder 05's sub-agent as universal. `vaughan.ca/sitemap.xml` **403s**,
  so I did not re-verify; carried on that finder's evidence, not mine.
- **Georgina** — **NOT SETTLED.** `georgina.ca/sitemap.xml` **404s** and I did not have budget to drive
  the site in a browser. **Do not record Georgina either way.**

### The traps a single regional answer would get wrong
- **Four different age floors: Markham 60 · East Gwillimbury and Aurora's senior route 65 · King 65 ·
  Newmarket 65 · and Aurora's disability route has a floor of 16.**
- **Four different proofs:** ODSP documentation (Newmarket) · provincial disability permit OR doctor's
  letter (Aurora, East Gwillimbury) · doctor's certificate that the person is *"physically unable to
  clear snow"* (Markham) · photo ID only, no disability proof published (King).
- **Two different products:** a service (Newmarket, Aurora, King, Markham) vs **a $150 cash
  reimbursement after you hire someone yourself (East Gwillimbury)**. Telling an EG family "the Town
  will clear your driveway" is wrong.
- **Different snowfall triggers:** King **10 cm** · Markham **7.5 cm** · others unpublished.
- **⏰ Different application windows, and most are ANNUAL AND CLOSED:** King **Aug 25 – Oct 24** (the
  2025/26 window is closed; *"Late applications will not be accepted"*) · Newmarket **September** ·
  East Gwillimbury in-person only, at three named counters, **75 grants first-come**. **This is a
  deadline-shaped benefit class and a caregiver who asks in January has already missed it in most of
  York.**
- **⚠ East Gwillimbury's gate is a permanent PHYSICAL disability** — the exact trap the brief names.
  A person with a developmental disability or serious mental illness does not obviously qualify.
- **Markham auto-renews** a permanent medical condition but requires **annual** re-documentation for a
  temporary one. King auto-renews returning applicants without re-submitting ID.
- King's own page points families to *"community resources (volunteer groups like the **Snow Angels**,
  neighbourhood kids, or a private contractor)"* — a named volunteer route worth a check.

**Disposition:** SHIP King, East Gwillimbury and Markham as new rows (Newmarket and Aurora are finder
05's). **The `snow_or_yard_assistance` cell is PRESENT for York, in five of nine municipalities, and
Antonio carries none of them.**
