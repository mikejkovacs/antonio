# FINDER 03 / SUB-AGENT A — York Region OW discretionary + mandatory health benefits (CMSM layer)

STATUS: IN PROGRESS (interim save 1)
Sweep date: 2026-08-19

## Confirmed so far

### A. York publishes only TWO OW benefit policy documents
`https://www.york.ca/support/ontario-works/ontario-works-resources` — **LOADED-OK (curl HTTP 200, raw HTML, text extracted)**.
The resource library for Ontario Works lists exactly three items:
- Agreement to Rent
- Funerals, Burials and Cremations Policy — described on-page as: "These services are provided as a discretionary or non-sharable benefit under the Ontario Works Act."
- Vision Care Fee Schedule

### B. Funerals, Burials and Cremations Handbook — PDF-EXTRACTED, dated MAY 2025
URL `https://www.york.ca/resource/funerals-burials-and-cremations-policy` — **PDF-EXTRACTED** (the /resource/ URL serves the PDF bytes directly; curl HTTP 200, 376,916 bytes; pypdf, 11 pages). PDF metadata: Author "York Region", Title "Funerals, burials and creamations handbook", CreationDate 2025-05-19, ModDate 2025-05-27. Cover line: "MAY 2025". **This is dated currency evidence.**

**Open-door eligibility (contrast with Toronto):**
> "This benefit is available for those who pass away while receiving assistance from Ontario Works (OW), Ontario Disability Support Program (ODSP) or/and Assistance for Children with Severe Disabilities (ACSD), as well as for deceased York Region residents who do not have enough money in their estate to cover funeral expenses and are determined eligible for assistance."

Rates (all "plus applicable taxes"):
- Type A Basic Funeral (direct disposition / unclaimed bodies): up to **$1,770**
- Type B Traditional Funeral: up to **$4,270**; child 5–10 **$2,120**; child 3–4 **$1,505**; child 1–2 **$1,095**; 1–11 months **$720**; stillborn **$170**
- Burial: up to **$1,300**
- Cremation: up to **$620**
- Add-ons: death registration at actual cost; clergy honorarium up to **$100**; coroner's cremation fee actual cost; transportation over 40 km at **$1.20/km**; oversize casket up to **$100**; Bereavement Authority of Ontario fee **$30** (BAO fee raised to $30 on 2023-07-01, per the handbook).

Process: next of kin must call York Region Access York **1-877-464-9675** BEFORE signing any contract — "York Region will not assist with the cost if a contract has been signed or service has been provided prior to approval." Exception: up to 15 days after the service in exceptional circumstances (e.g. weekend burial for religious observance). Assessed within 24 business hours; caseworker sends a Funeral Vendor Approval Form to the funeral home/cemetery. York Region recovers from the estate/CPP death benefit/life insurance. Transportation covered if burial is in a neighbouring municipality (Peel, Durham, Simcoe, City of Toronto); family pays if farther or out of province/country.
Not covered (upgrades void the contract): plot purchased at time of death, concrete liners/crypts (unless by-law mandates), headstones, disinterment, extended body storage, shipping out of province, police escort. Family may self-pay for: prayer cards, organist, flowers, obituary, chapel use, extra multicultural/religious service charges.

### C. Vision Care Fee Schedule — PDF-EXTRACTED
URL `https://www.york.ca/resource/vision-care-fee-schedule-0` — **PDF-EXTRACTED** (curl HTTP 200, 352,659 bytes, 3 pages). Metadata Author "Regional Municipality of York", CreationDate 2016-01-19, ModDate 2016-01-27. Adopts the MCSS Vision Care Fee Schedule (2014) codes/rates.
> "The Ontario Works (OW) Vision Care Benefit provides assistance to eligible individuals with the purchase of optical goods and services from eye care professionals. Coverage of vision care benefits is limited to basic eyewear and replacements."
> "Payments provided by York Region will not exceed the amounts shown in the MCSS Vision Care Fee Schedule and requests submitted for items not included in the MCSS Vision Care Fee Schedule will not be authorized."

Caps: single-vision CR39 $68.50; SV polycarbonate $76.50; bifocal CR39 $94.50; bifocal poly $123.00; PALs CR39 $205.50; PALs poly $243.00; trifocal CR39 $132.00; trifocal poly $171.00; **frame $42.20; case $2.00**; high-index SV 1.67 $300.50, bifocal 1.67 $388.50, PALs 1.67 $461.00; additions (high sphere $39.75, high cylinder $32.25, prism $27.50, high reading add $60.00, solid tint $21.50, gradient tint $25.50, photochromic $105.00, re-edge own lenses $20.00).
**Frequency: "All eligible beneficiaries may receive new lenses and frames every 3 years, when necessary." Children may receive new lenses any time the prescription changes.** Adults inside the 3-year window need a "significant change" (≥0.5 D sphere/cylinder, or an axis shift of ≥20°/10°/5° by cylinder power). Tints covered only when prescribed for a medically necessary condition. Client may pick a costlier frame and pay the difference.

### D. Appeal gate — verbatim
`https://www.york.ca/support/ontario-works/appealing-decisions` — **LOADED-OK (curl HTTP 200)**:
> "If you disagree with the internal review decision you may file an appeal with the Social Benefits Tribunal. **You cannot appeal an eligibility decision for a benefit that is discretionary.**"
Internal review: written request to the local OW office within **30 days** of the decision; Notice of Decision mailed within 30 days.

### E. Public benefits landing page is thin
`https://www.york.ca/support/ontario-works/financial-assistance-and-other-benefits` — **LOADED-OK (curl HTTP 200, 215,315 bytes raw HTML; grepped, no hidden accordion prose beyond what is extracted)**. Full benefit content is only:
> "You may get financial assistance for some special items and services in addition to your monthly allowance. Speak to your Ontario Works team to see if you qualify for financial assistance for: Dental care / Vision care / Special diet allowance / Breast Pump Discretionary Benefit Program"
No dollar figures, no eligibility gate sentence, no mandatory/discretionary labelling.

### F. Contact / how to apply
- `https://www.york.ca/contact/ontario-works` — LOADED-OK. Ontario Works, **1-877-464-9675**, TTY dial 711, 17250 Yonge St, Newmarket ON L3Y 6Z1.
- `https://www.york.ca/support/ontario-works/applying-financial-assistance` — LOADED-OK. Apply via the provincial Social Assistance Digital Application or Emergency Assistance Application 24/7, or ServiceOntario **1-888-999-1142**. Access York (**1-877-464-9675**, Mon–Fri 8:30–4:30) "can also support ongoing Ontario Works customers with referrals to other programs and services." Benefits themselves: "Speak to your Ontario Works team."

## Still to do
- Council reports / budget for a discretionary-benefits schedule with item-level caps
- Dental (regular + urgent/emergency) coverage pages
- Mandatory-vs-discretionary split for guide dog, medical transportation, diabetic/surgical supplies
