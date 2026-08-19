# FINDER 03 / SUB-AGENT A — York Region OW discretionary + mandatory health benefits (CMSM layer)

Sweep date: 2026-08-19. Target cell: The Regional Municipality of York, as CMSM, its own schedule of OW discretionary benefits + administration of mandatory special-necessity benefits.

## HEADLINE

**York's door is NOT closed the way Toronto's is.** There is no York equivalent of Toronto's "can only be granted to persons in receipt of OW or ODSP" sentence. Both of York's two published item-level benefit policies explicitly extend to **non-recipients** — low-income York residents who are not on social assistance. This is a material difference from Toronto and should be modelled as such.

York does **not** publish a single consolidated discretionary-benefits schedule. What it publishes is three item-level policy documents (adult dental, vision, funerals) plus one housing-arrears program; everything else is "speak to your Ontario Works team," with no published caps. The absence method is stated in §6.

---

## 1. What York actually publishes (the CMSM layer)

### 1.1 York Region Ontario Works ADULT DENTAL PROGRAM HANDBOOK — December 2025
- URL: `https://www.york.ca/media/83246/download?attachment=` — **PDF-EXTRACTED** (curl HTTP 200, `application/pdf`, 478,390 bytes, 15 pages; text via pypdf).
- Linked from `https://www.york.ca/health/dental/information-dental-and-other-health-professionals-and-educators` — **LOADED-OK** (curl HTTP 200, 286,591 bytes raw HTML; the anchor title attribute is "CHS SS SD York Region Dental Handbook December 2025"). `https://www.york.ca/dental` — **LOADED-OK**, serves the same page as `/health/dental`.
- **DATED CURRENCY EVIDENCE:** cover reads "December 2025"; PDF metadata Author "York Region", CreationDate 2025-11-28, ModDate 2025-12-03. In-text: "Effective October 1, 2024, the dental office is responsible for confirming eligibility ... via AccertaWorX". Coordination-of-benefits section is written against the Canadian Dental Care Plan, i.e. post-2024. **This is the freshest local benefit document York has.**

**THE OPEN-DOOR SENTENCE (verbatim):**
> "Low-income residents not receiving social assistance who are ineligible or waiting to be deemed eligible for CDCP may apply for coverage through the York Region Ontario Works Adult Dental Program."

Population covered (verbatim list):
> "The York Region Ontario Works (OW) Adult Dental Program provides dental benefits for the following clients: • Ontario Works adult participants (18 and over) • Ontario Disability Support Program (ODSP) dependent adults (18 and over) • Eligible non-Social Assistance recipients (Non-SARS)"

Denture services go wider still — "OW adults (18 and over) **and dependent children**; ODSP recipients (including spouse, dependent adults (18 and over) and dependent children); Eligible Non-SARS **and dependent children**" — and: "Denture treatment for OW and ODSP dependent children and non-SARS children may not covered by Healthy Smiles Ontario (HSO). Requests for dentures for children may be considered through York Region's OW Adult Dental Program."

Operational mechanics:
- Plan administrator = **AccertaClaim ServiCorp Inc.** Group/Policy code **YOR**. Carrier BIN **311140** under the TELUS Health Network. Accerta: Toronto 416-922-6565, toll-free **1-800-505-7430**. Mail claims: Accerta Claims, Station "P", P.O. Box 310, Toronto ON M5S 2S8.
- OW adults: dental office verifies eligibility itself on the AccertaWorX portal (`https://accertaworx.accerta.ca`) with policy code YOR + name/DOB or 9-digit Member ID. Client proves status with a MyBenefits Statement of Assistance (printed, on-screen, or screenshot) plus government ID.
- **ODSP dependent adults and Non-SARS need an approval letter first**: "Clients can request services through their ODSP caseworker or call York Region Access York (1-877-464-9675) and an approval letter will be sent to the dental office once authorized." Treatment must begin **within 60 days** of the approval-letter date.
- **Dentures require a prior authorization number from Access York (1-877-464-9675)** before treatment, to confirm no denture in the last five years.
- Fee basis: MCCSS Schedule of Dental Services and Fees + MCCSS Schedule of Dental Hygienist Services and Fees, minus York's own exclusions.

**York-specific EXCLUSIONS (this is York narrowing the provincial schedule — a real CMSM-layer fact):**
- Polishing (11107) not covered.
- White/plastic-resin restorations in permanent molars and premolars paid only at the cost of silver amalgams.
- Posterior endodontic treatment (33131, 33141) approved for anterior and premolar teeth only.
- **General anaesthetic, deep sedation and IV sedation are NOT covered at all** (92222–92228, 92232–92238, 92332–92338, 92441–92448). Materially important for a family with a disabled adult who cannot tolerate treatment awake.
- **Only four units of scaling covered.**
- Cast partial dentures not covered as such — "may only bill at the cost of acrylic partials."

**Item-level dollar caps (denture side, DAO/ODA codes; York's published fees):**
| Item | Cap |
|---|---|
| Specific examination (10104 / 01204) | $18.00 |
| Complete denture — maxillary / mandibular | $400.00 / $478.00 |
| Complete immediate — maxillary / mandibular | $456.00 / $533.00 |
| Complete transitional/provisional — max / mand | $250.00 / $267.00 |
| Complete overdenture — max / mand | $483.00 / $561.00 |
| Partial acrylic with clasps — max / mand | $328.00 / $328.00 |
| Partial acrylic immediate — max / mand | $349.00 / $349.00 |
| Adjustment (per arch) | $20.00 |
| Repair, no impression | $44.00 |
| Repair, with impression | $56.00 |
| Partial repair/addition, impression | $117.00 |
| Reline chairside | $83.00 |
| Reline lab-processed complete — max / mand | $133.00 / $155.00 |
| Reline lab-processed partial | $128.00 |
| Rebase complete — max / mand | $206.00 / $228.00 |
| Rebase partial | $167.00 |
| Partial remake on existing framework | $277.00 |
| Tissue conditioning | $34.00 |
| Name in denture | $32.00 |
| Prophylaxis and polish per denture | $27.00 |
| Lab-processed mouth guard per arch | $74.00 |
| **Laboratory fee, per NEW denture (in-house + commercial combined)** | **$250.00 max** |
| Lab fee — denture repairs, relines, rebase | $150.00 max |
| Lab fee — denture polishing | $30.00 max |

**Frequency rule: "The replacement of dentures is authorized through this program once every five years, if required."** Earlier replacement needs prior approval (patient requests through caseworker; OW Denture Replacement Form completed by the practitioner). "York Region Ontario Works will not reimburse for dentures replaced within the five-year period without prior approval." Reline/repair of a York-supplied denture needs no prior approval.

**Payer order:** "The York Region OW Adult Dental Program is always the secondary payor to the CDCP." Benefits are NOT coordinated with any other private plan. **Balance billing is prohibited.**

Related but distinct (not the OW discretionary layer): children ≤17 go to Healthy Smiles Ontario (`https://www.york.ca/health/dental/regular-dental-coverage`, `/urgent-or-emergency-dental-coverage` — both **LOADED-OK**; HSO urgent stream is enrollable up to three times before 18, six months' coverage each; York Public Health dental clinics at Newmarket / Richmond Hill / Markham / Vaughan, appointment only, 1-800-735-6625 ext. 74388). Seniors 65+ go to OSDCP (`https://www.york.ca/health/dental/seniors-dental-program` — **LOADED-OK**; clinics Markham, Newmarket, Richmond Hill, Sutton, Vaughan).

### 1.2 York Region OW VISION CARE BENEFIT — fee schedule
- URL: `https://www.york.ca/resource/vision-care-fee-schedule-0` — **PDF-EXTRACTED** (the `/resource/` URL serves PDF bytes directly; curl HTTP 200, 352,659 bytes, 3 pages).
- Currency: PDF metadata Author "Regional Municipality of York", CreationDate 2016-01-19, ModDate 2016-01-27; adopts the **MCSS Vision Care Fee Schedule (2014)**. It is still the currently-published schedule — it is one of only three items listed on York's live Ontario Works Resources page (checked 2026-08-19). Per the project's standing rule, treat as current absent a contrary figure.

> "The Ontario Works (OW) Vision Care Benefit provides assistance to eligible individuals with the purchase of optical goods and services from eye care professionals. Coverage of vision care benefits is limited to basic eyewear and replacements."
> "Payments provided by York Region will not exceed the amounts shown in the MCSS Vision Care Fee Schedule and requests submitted for items not included in the MCSS Vision Care Fee Schedule will not be authorized."

Caps: SV CR39 w/ scratch coat **$68.50**; SV polycarbonate **$76.50**; bifocal CR39 **$94.50**; bifocal poly **$123.00**; PALs CR39 **$205.50**; PALs poly **$243.00**; trifocal CR39 **$132.00**; trifocal poly **$171.00**; **frame $42.20**; **case $2.00**. High-index (≥8 dioptres): SV 1.67 **$300.50**, bifocal 1.67 **$388.50**, PALs 1.67 **$461.00**. Additions: high sphere (10–16 D) $39.75; high cylinder (>6 D) $32.25; prism (≤10Δ) $27.50; high reading add (+4.25 to +6.00 D) $60.00; solid tint $21.50; gradient tint $25.50; photochromic $105.00; re-edging client's own lenses into a new frame $20.00.

**Frequency: "All eligible beneficiaries may receive new lenses and frames every 3 years, when necessary."** "Children may receive new lenses anytime there is a change in prescription." Adults inside the 3-year window need a **significant change** — "a change in refractive error of not less than 0.5 diopter to the sphere or cylinder power, or a change in axis equal to or greater than: 20 degrees for a cylinder power of 0.50 diopters or less; 10 degrees for a cylinder power of more than 0.50 diopters but not more than 1.0 diopter; 5 degrees for a cylinder power of more than 1.0 diopter." The prescriber must state this on the prescription, or the beneficiary files a Significant Change Vision Care Form. New lenses go into existing frames if those are satisfactory. Tints only when prescribed for a medically necessary eye/vision condition. Client may choose a costlier frame and pay the difference to the supplier.

Note: this document does not name its eligible population beyond "eligible individuals" — it does **not** contain a recipients-only gate sentence.

### 1.3 FUNERALS, BURIALS AND CREMATIONS HANDBOOK — May 2025
- URL: `https://www.york.ca/resource/funerals-burials-and-cremations-policy` — **PDF-EXTRACTED** (curl HTTP 200, 376,916 bytes, 11 pages).
- **DATED CURRENCY EVIDENCE:** cover "MAY 2025"; metadata Author "York Region", CreationDate 2025-05-19, ModDate 2025-05-27.
- York's own description on the OW Resources page: "These services are provided as a **discretionary or non-sharable benefit** under the Ontario Works Act."

**THE SECOND OPEN-DOOR SENTENCE (verbatim):**
> "This benefit is available for those who pass away while receiving assistance from Ontario Works (OW), Ontario Disability Support Program (ODSP) or/and Assistance for Children with Severe Disabilities (ACSD), **as well as for deceased York Region residents who do not have enough money in their estate to cover funeral expenses and are determined eligible for assistance**."

And the authority statement:
> "The provision of this discretionary benefit for financial assistance for a funeral, burial and cremation to a person in need is regulated by the Ontario Works Act, in accordance with policy guidelines established by the Ministry of Children, Community and Social Services and York Region."

Rates (all "plus applicable taxes"):
- **Type A Basic Funeral** (direct disposition; also the form used for unclaimed bodies): up to **$1,770**
- **Type B Traditional Funeral**: up to **$4,270**. Child 5–10 **$2,120**; child 3–4 **$1,505**; child 1–2 **$1,095**; 1–11 months **$720**; stillborn **$170**
- **Burial**: up to **$1,300** (includes lot, opening/closing, grave marker)
- **Cremation**: up to **$620**
- Add-ons: death registration at actual cost (no tax); **clergy honorarium up to $100**; coroner's cremation-authorization fee at actual cost; **transportation over 40 km at $1.20/km**; oversize casket up to $100; **Bereavement Authority of Ontario Consumer Protection Fee $30** ("On July 1, 2023, the Bereavement Authority of Ontario (BAO) increased its operator licensing renewal fees to $30 per interment ... Rates have been adjusted to account for the BAO fee.")

Process trap worth surfacing to families: **call before signing anything.**
> "The service provider should not agree to a contract or provide service before advising the next of kin to contact York Region."
> "York Region will not assist with the cost if a contract has been signed or service has been provided prior to approval."
Exception: York "may consider assisting with the cost of the funeral up to 15 days after the service (i.e., the deceased passed away and required a weekend burial for religious observances)."
Eligibility test looks at the deceased and spouse at death — assets, income, RRSPs, life insurance; York does not pay where Last Post Fund / Veterans Affairs applies; York recovers from the estate, CPP death benefit, or life insurance. Assessed **within 24 business hours**; a Funeral Vendor Approval Form goes to the funeral home/cemetery. MAID pre-arranged services may be assisted.
Transportation: York pays if >40 km, or if burial is in a neighbouring municipality (Peel, Durham, Simcoe, City of Toronto). The family pays for a non-neighbouring municipality or out of province/country.
**Upgrades void the contract entirely** — "If the next of kin wishes to upgrade ... York Region will not pay for the cost of funeral, burial, and cremation services and the contract with York Region will be null and void." Upgrades = plot bought at time of death, concrete liners/crypts (unless by-law mandated), headstones, disinterment, extra storage, out-of-province shipping, police escort. Family may self-fund without voiding: prayer cards, organist, flowers, obituary, chapel use at cemetery/crematorium, extra multicultural/religious service charges, gift toward the service.
Unclaimed bodies: Basic Funeral only, no cremation; caseworker emails funeral homes within 5 km of the nearest OW office, widening to 10 km after 3 days.
Apply: next of kin calls **Access York 1-877-464-9675** (TTY 1-866-512-6228 per the handbook cover).

### 1.4 Housing arrears / start-up costs — Housing Stability Program (the OW/ODSP-gated one)
`https://www.york.ca/support/financial-assistance/rent-and-utility-assistance` — **LOADED-OK** (curl HTTP 200, 209,232 bytes).
Two mirrored programs, split by whether you are on assistance:
- **Housing Stability Program** — for "People on Ontario Works or the Ontario Disability Support Program": preventing a utility cut-off; preventing eviction for unpaid rent; **last month's rent deposit**; **moving and storage costs**; **utility deposits and reconnection costs**; **household items**. Eligibility: live in York Region; homeless or at risk of homelessness; receive OW or ODSP; **"Have not received benefits from this program within the last two years."** Apply: **1-888-256-1112**, TTY dial 711. Follow-up at 2 weeks, 1 month, 3 months, 6 months. No published dollar caps.
- **Homelessness Prevention Program** — the non-recipient mirror: first and last month's rent, rental arrears, utility arrears, utility security deposit, reconnection fees, moving costs, mortgage payments/arrears, landlord-tenant mediation. Must **not** receive OW/ODSP; Canadian citizen / PR / refugee; housing costs sustainable against income; household income at or below **1 person $47,952 · 2 $67,814 · 3 $83,056 · 4 $95,904 · 5 $105,224 · 6 $117,458 · 7+ $126,870**. Apply via Access York 1-877-464-9675.

### 1.5 Employment-related expenses
`https://www.york.ca/support/ontario-works/moving-towards-employment` — **LOADED-OK**. Only: "You may get extra financial assistance for expenses like transportation, child care, clothing or equipment" (in the volunteering context), plus "Individualized Employment Related Supports". **No published dollar caps.**

### 1.6 Homemakers Services (CMSM-delivered, disability-relevant)
`https://www.york.ca/support/financial-assistance/homemakers-services` — **LOADED-OK**. "York Region can help cover the cost of an in-home homemaker for people who have a temporary or permanent illness or disability." Laundry, meals, light housekeeping. Eligibility: temporarily or permanently ill or disabled + meet financial need. Apply: Access York 1-877-464-9675. No caps published. (This is the s.55 "homemakers and nurses services" line item surviving as a named York program — worth a row.)

---

## 2. THE ELIGIBILITY GATE — direct answer to the Toronto comparison

**There is no closed-door sentence on any York page or document I loaded.** York's public OW benefits page carries no gate sentence at all:
> "You may get financial assistance for some special items and services in addition to your monthly allowance. Speak to your Ontario Works team to see if you qualify for financial assistance for: Dental care / Vision care / Special diet allowance / Breast Pump Discretionary Benefit Program"
(`https://www.york.ca/support/ontario-works/financial-assistance-and-other-benefits` — **LOADED-OK**, curl HTTP 200, 215,315 bytes; raw HTML grepped for hidden accordion prose — there is none beyond this.)

The two gate sentences York *does* publish both **open the door to non-recipients**:
1. Dental (Dec 2025): "Low-income residents not receiving social assistance who are ineligible or waiting to be deemed eligible for CDCP may apply for coverage through the York Region Ontario Works Adult Dental Program."
2. Funerals (May 2025): "... as well as for deceased York Region residents who do not have enough money in their estate to cover funeral expenses and are determined eligible for assistance."

Only the **Housing Stability Program** is recipients-only ("Receive assistance from the Ontario Works or Ontario Disability Support Program") — and York deliberately mirrors it with the Homelessness Prevention Program for everyone else.

**Modelling implication:** in York, "not on OW/ODSP" does **not** foreclose adult dental, dentures, or funeral assistance. Do not carry Toronto's closed-door framing into York rows.

⚠ Caution for whoever merges this: a WebSearch summary returned the sentence "discretionary benefits can only be granted to persons in receipt of Ontario Works or Ontario Disability Support Program" while a York query was running. That sentence comes from the **Toronto** page in the same result set (`toronto.ca/.../benefits-mandatory-and-discretionary/`), not from any York source. It is NOT a York fact.

---

## 3. MANDATORY vs DISCRETIONARY — the split, and how I established it

**How established.** York publishes no mandatory/discretionary labelling itself except on funerals ("discretionary or non-sharable benefit"). The split is therefore established two ways:
(a) **York's own appeal rule**, verbatim from `https://www.york.ca/support/ontario-works/appealing-decisions` (**LOADED-OK**, curl HTTP 200):
> "If you disagree with the internal review decision you may file an appeal with the Social Benefits Tribunal. **You cannot appeal an eligibility decision for a benefit that is discretionary.**"
(Internal review: written request to the local OW office within **30 days**; Notice of Decision mailed within 30 days. Access York 1-877-464-9675.)
(b) **The provincial classification that binds York as delivery agent** — Ontario Works Policy Directive 7.1 Summary of Benefits, `https://www.ontario.ca/document/ontario-works-policy-directives/71-summary-benefits` — **LOADED-OK via WebFetch**. It sorts benefits into mandatory (paid to all eligible recipients under ss. 2, 13, 14, 40, 47.2, 55, 57(5), 57.1, 57.2, 58, 58.1, 58.3 and 59 of O. Reg. 134/98) versus discretionary (may be provided at the administrator's discretion).

| Benefit | Class | Appealable to SBT? | York evidence |
|---|---|---|---|
| Guide Dog Benefit | **MANDATORY** | **YES** | Directive 7.1 mandatory list. No York-specific page. |
| Medical transportation, $15/month and over | **MANDATORY** | **YES** | Directive 7.1 mandatory list ("medical transportation costs $15 and over"). No York-specific page or cap published. |
| Diabetic supplies; surgical supplies and dressings | **MANDATORY** | **YES** | Directive 7.1 mandatory list. No York-specific page. |
| Prescription drug coverage (ODB formulary) | **MANDATORY** | **YES** | Named on York's OW benefits page (formulary link). |
| Vision care for **dependent children**; routine eye exam every 24 months ages 20–64 | **MANDATORY** | **YES** | Directive 7.1. York's fee schedule sets the eyewear amounts. |
| Assistive-device consumer contribution, batteries/repairs | **MANDATORY** | **YES** | Directive 7.1. |
| Full-time Employment Benefit; OEEAAB | **MANDATORY** | **YES** | Directive 7.1. |
| **Adult dental** (incl. dentures) | **DISCRETIONARY** | **NO** | Directive 7.1 discretionary list; York runs it as the "OW Adult Dental Program" with its own exclusions and caps. |
| **Adult vision / eyeglasses** | **DISCRETIONARY** | **NO** | Directive 7.1 discretionary list; York's Vision Care Fee Schedule sets the amounts. |
| Prosthetic appliances / orthotics | **DISCRETIONARY** | **NO** | Directive 7.1. **No York schedule published.** |
| **Funerals, burials, cremations** | **DISCRETIONARY** | **NO** | York states it itself: "provided as a discretionary or non-sharable benefit under the Ontario Works Act." |
| Employment-Related Expenses; vocational training | **DISCRETIONARY** | **NO** | Directive 7.1; York's employment page names the categories only. |
| Moving expenses; non-medical travel | **DISCRETIONARY** | **NO** | Directive 7.1; York delivers via the Housing Stability Program. |
| Last month's rent, utility arrears/deposits, household items | Delivered by York as the **Housing Stability Program** (a locally-designed program, not a listed statutory benefit) | **NO** | York's rent-and-utility page. |
| Special Diet Allowance | Mandatory allowance (income-support add-on, not a s.55 benefit) | YES | Named on York's OW benefits page. |
| Breast Pump Discretionary Benefit Program | **DISCRETIONARY** (York-named) | **NO** | Named on York's OW benefits page; **no policy document published**. |

**The family-facing takeaway that matters:** in York exactly as in Toronto, **Guide Dog and Medical Transportation are MANDATORY and therefore appealable to the Social Benefits Tribunal**, while the two benefits York documents most thoroughly (adult dental, adult eyeglasses) are **discretionary and are not appealable** — York says so in its own words on the appeals page. Beds/furniture and utility arrears arrive through the Housing Stability Program, also unappealable.

---

## 4. How a family actually applies

| Need | Route |
|---|---|
| Apply for OW / Emergency Assistance | Provincial Social Assistance Digital Application 24/7, or ServiceOntario **1-888-999-1142** Mon–Fri 8:30–5. York does not take the intake itself. (`.../applying-financial-assistance`, **LOADED-OK**) |
| Any special item once on OW | "Speak to your Ontario Works team." No self-serve form. |
| General info / referral | **Access York 1-877-464-9675**, TTY dial 711, Mon–Fri 8:30 a.m.–4:30 p.m. Interpretation available. Mailing/office: **17250 Yonge St, Newmarket ON L3Y 6Z1** (`https://www.york.ca/contact/ontario-works`, **LOADED-OK**). |
| Adult dental — OW adult | Walk into any participating dental office; the office verifies you on AccertaWorX with code YOR. Bring government ID + MyBenefits Statement of Assistance. |
| Adult dental — ODSP dependent adult or low-income non-recipient | Call **Access York 1-877-464-9675** (or ODSP caseworker) for an approval letter sent to the dental office. Treatment must start within 60 days. |
| Dentures (any client) | Practitioner must call **Access York 1-877-464-9675** for an authorization number BEFORE treatment. |
| Dental claim problems | Accerta **1-800-505-7430** / 416-922-6565, then Access York 1-877-464-9675. |
| Funeral / burial / cremation | Next of kin calls **Access York 1-877-464-9675** BEFORE signing any contract. TTY 1-866-512-6228. |
| Rent/utility arrears, last month's rent, moving, household items (on OW/ODSP) | **Housing Stability Program 1-888-256-1112**, TTY 711. |
| Same, not on OW/ODSP | Homelessness Prevention Program via Access York 1-877-464-9675. |
| Appeal | Internal review in writing to the local OW office within 30 days → then SBT, but only for non-discretionary benefits. |

---

## 5. Gaps — items in the brief with NO York-published policy or cap

Prosthetics/orthotics · medical transportation (no York rate or mileage figure) · diabetic supplies · surgical supplies and dressings · guide dog benefit · beds/furniture as a standalone item (folded into Housing Stability "household items") · employment-related expense caps · moving-cost caps · Breast Pump Discretionary Benefit Program (named on the site, zero documentation) · adult vision *eligibility population* (the fee schedule says "eligible individuals" and never defines who).

For these, York is silent and the provincial directive is the only rule that applies. A family gets a figure only from a caseworker.

---

## 6. METHOD by which the absence of a consolidated York discretionary-benefits schedule was established

1. **Full sitemap sweep.** Downloaded `https://www.york.ca/sitemap.xml?page=1` (HTTP 200, 653,778 B), `?page=2` (HTTP 200, 400,957 B), `?page=3` (HTTP 200, 548 B — empty terminator). Extracted **3,292 URLs**. Grepped case-insensitively for `ontario-works` (9 hits, all enumerated in §1/§4), `discretion` (**0 hits**), and for dental / vision / eyeglass / denture / funeral / burial / prosthe / orthot / guide-dog / diabet / special-diet / breast-pump / transport / utility / rent / hardship. Every relevant hit was fetched.
2. **Every `/support/ontario-works/*` sibling loaded** (all HTTP 200 via curl, raw HTML, text extracted): `financial-assistance-and-other-benefits`, `applying-financial-assistance`, `appealing-decisions`, `ontario-works-resources`, `getting-payments-and-information-updates` (listed, not loaded), `assistance-young-parents` (listed, not loaded), `moving-towards-employment`, plus `/support/ontario-works` itself and `/contact/ontario-works`.
3. **Raw-HTML grep for hidden accordion prose** on the benefits page (215,315 B) — confirmed the visible four-item list is the whole of the DOM content. Not a text-extractor artefact.
4. **York's own Ontario Works Resources library** (`/support/ontario-works/ontario-works-resources`, HTTP 200) is the authoritative list of what York publishes for OW. It contains exactly **three** items: Agreement to Rent, Funerals/Burials/Cremations Policy, Vision Care Fee Schedule. There is no discretionary-benefits directive in it. The adult dental handbook is not even filed there — it is filed under Public Health's dental-professionals page, which is why a benefits-page-only sweep would miss it.
5. **On-site search.** `https://www.york.ca/search?search_api_fulltext=…` returns an unexecuted form (the correct parameter is `search=`). Re-ran with `?search=…&items_per_page=25` for "discretionary benefits" (263 results), "guide dog" (370), "medical transportation" (658), "special necessities" (849), "diabetic supplies". York's Solr index is a fuzzy OR match, not phrase-exact — it surfaced no OW discretionary-benefits document in the top 25 of any query, only the pages already found plus unrelated council agendas.
6. **Council reports checked.** Pulled York eSCRIBE documents by id: **49402** (Committee of the Whole, Community and Health Services, 2026-04-09, "2025 York Region Health and Well-Being Review", PDF-EXTRACTED, 9 pp) — grepped for discretion/dental/vision/transport/guide dog: **no benefit-schedule content**, it is an advocacy/funding report. **18168** (Commissioner, Community and Health Services, 2020-06-02, PDF-EXTRACTED, 12 pp) — the only "discretionary" hits are the temporary COVID-era provincial emergency discretionary benefit ($100 single / $200 family, 100% provincially funded), now expired; not a standing York schedule. **47591** (Commissioner of Finance, 2025 Operating, 2025-09-02, PDF-EXTRACTED, 22 pp) — no benefit-item hits.
7. **Web searches** (every one with "Ontario" appended per the rule): York Region OW discretionary benefits schedule/council report; "York Region" OW "discretionary benefits" policy dental vision; York Region OW "medical transportation" benefit caseworker; York Region OW vision care eyeglasses; escribemeetings York OW discretionary benefits. These surfaced the December 2025 dental handbook (the single biggest find, which is **not** in the sitemap and **not** on the OW pages) and otherwise returned other CMSMs' schedules (Bruce County allowable-expenses chart, Peterborough discretionary benefits policy, DNSSAB) — confirming that peer CMSMs publish consolidated schedules and **York does not**.
8. Provincial classification pulled from Directive 7.1 to label the split, since York publishes no labelling of its own.

**Conclusion of the absence method:** York Region does not publish a consolidated Ontario Works discretionary-benefits schedule, directive, or allowable-expenses chart, in any form reachable from its sitemap, its OW resource library, its on-site search, or its council-report stream. It publishes three item-level policies (adult dental Dec-2025, vision fee schedule 2016/MCSS-2014, funerals May-2025) and one locally-designed housing-arrears program. Everything else routes through a caseworker with no published figure.

---

## 7. URL status ledger

| URL | Status | What was loaded |
|---|---|---|
| https://www.york.ca/support/ontario-works | LOADED-OK | curl 200, 238,694 B HTML → text |
| https://www.york.ca/support/ontario-works/financial-assistance-and-other-benefits | LOADED-OK | curl 200, 215,315 B HTML → text + raw grep |
| https://www.york.ca/support/ontario-works/applying-financial-assistance | LOADED-OK | curl 200, 219,089 B |
| https://www.york.ca/support/ontario-works/appealing-decisions | LOADED-OK | curl 200, 215,017 B |
| https://www.york.ca/support/ontario-works/ontario-works-resources | LOADED-OK | curl 200, 203,674 B |
| https://www.york.ca/support/ontario-works/moving-towards-employment | LOADED-OK | curl 200, 216,901 B |
| https://www.york.ca/contact/ontario-works | LOADED-OK | curl 200, 191,159 B |
| https://www.york.ca/resource/funerals-burials-and-cremations-policy | **PDF-EXTRACTED** | curl 200, 376,916 B, 11 pp, pypdf |
| https://www.york.ca/resource/vision-care-fee-schedule-0 | **PDF-EXTRACTED** | curl 200, 352,659 B, 3 pp, pypdf |
| https://www.york.ca/media/83246/download?attachment= | **PDF-EXTRACTED** | curl 200, application/pdf, 478,390 B, 15 pp, pypdf |
| https://www.york.ca/health/dental/information-dental-and-other-health-professionals-and-educators | LOADED-OK | curl 200, 286,591 B |
| https://www.york.ca/dental · https://www.york.ca/health/dental | LOADED-OK | curl 200, 247,797 B (identical; /dental serves /health/dental) |
| https://www.york.ca/health/dental/regular-dental-coverage | LOADED-OK | curl 200, 288,406 B |
| https://www.york.ca/health/dental/urgent-or-emergency-dental-coverage | LOADED-OK | curl 200, 278,568 B |
| https://www.york.ca/health/dental/seniors-dental-program | LOADED-OK | curl 200, 259,041 B |
| https://www.york.ca/support/financial-assistance/rent-and-utility-assistance | LOADED-OK | curl 200, 209,232 B |
| https://www.york.ca/support/financial-assistance/homemakers-services | LOADED-OK | curl 200, 214,524 B |
| https://www.york.ca/support/financial-assistance/recreation-subsidies | LOADED-OK | curl 200, 221,976 B |
| https://www.york.ca/support/ontario-works/recreation-subsidies | **404** | curl 404 (page lives under /support/financial-assistance/) |
| https://www.york.ca/sitemap.xml?page=1 / ?page=2 / ?page=3 | LOADED-OK | 200 / 200 / 200-empty; 3,292 URLs |
| https://www.york.ca/search?search=… | LOADED-OK | 200; fuzzy OR index, no phrase match |
| https://www.york.ca/search?search_api_fulltext=… | LOADED-OK but **INERT** | 200; wrong param — returns "Enter a search query and click Apply". Do not record an absence off this form. |
| https://yorkpublishing.escribemeetings.com/filestream.ashx?DocumentId=49402 | **PDF-EXTRACTED** | 200, 237,173 B, 9 pp |
| https://yorkpublishing.escribemeetings.com/filestream.ashx?DocumentId=18168 | **PDF-EXTRACTED** | 200, 266,025 B, 12 pp |
| https://yorkpublishing.escribemeetings.com/filestream.ashx?DocumentId=47591 | **PDF-EXTRACTED** | 200, 1,279,500 B, 22 pp |
| https://yorkpublishing.escribemeetings.com/MeetingsPublishSearch.aspx?SearchText=… | **404** | endpoint does not exist |
| https://www.ontario.ca/document/ontario-works-policy-directives/71-summary-benefits | LOADED-OK | WebFetch; used only to LABEL mandatory vs discretionary |

## 8. Suggested Layer 1 rows out of this cell

1. **York Region Ontario Works Adult Dental Program** — CMSM discretionary; open to OW adults, ODSP dependent adults, and low-income non-recipients; Accerta/YOR; York-specific exclusions incl. **no sedation/GA coverage** and 4 scaling units; denture caps + $250 lab cap + 5-year replacement; secondary to CDCP; not SBT-appealable. Verified 2026-08-19 against a Dec-2025 source.
2. **York Region OW Vision Care Benefit** — CMSM discretionary; MCSS 2014 fee schedule; frame $42.20; **3-year replacement**, children on any prescription change, adults need a defined significant change; not SBT-appealable.
3. **York Region Funeral, Burial and Cremation Assistance** — CMSM discretionary; **open to non-recipients with an insufficient estate**; $1,770 / $4,270 / $1,300 / $620 plus add-ons; must contact York BEFORE signing; 15-day retroactive exception; estate recovery.
4. **York Region Housing Stability Program** — OW/ODSP recipients only; last month's rent, moving/storage, utility deposits and reconnection, household items; once per two years; 1-888-256-1112. (Pair with Homelessness Prevention Program for non-recipients — income thresholds listed above.)
5. **York Region Homemakers Services** — cost of an in-home homemaker for people with temporary or permanent illness or disability; financial-need tested; Access York.
6. Routing knowledge (not rows): guide dog benefit, medical transportation ≥$15, diabetic and surgical supplies are **mandatory and SBT-appealable**, requested from the OW caseworker; York publishes no local figures.
