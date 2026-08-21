# Durham Region — REGIONAL property-tax relief + regional water/sewer relief

Finder sub-agent (Opus), 2026-08-21. Narrow assignment: settle the regional property-tax relief
instrument first-party, and sweep regional water/utility relief. Hunt record in
`03_cmsm_sub_tax_hunt.md`.

**Headline:** the instrument is a **DEFERRAL under Municipal Act s.319, enacted by the REGION, not
by the towns** — settled from a Durham lower-tier treasurer's report and corroborated by two
lower-tier administration pages. It is **presently dormant** (no reassessment-related increases
exist to defer), and the province-wide reassessment that would reopen it is still postponed. The
Region publishes the programme but **does not publish the enabling by-law, the deadline, or the
dormancy** — the operative detail lives only on the eight towns' pages, and those pages disagree
with each other and with the Region.

---

## (1) Regional Reassessment Deferral Program (low-income seniors / low-income persons with disabilities)

### Regional Reassessment Deferral Program
- **What it is:** A deferral — not a rebate — of the portion of an annual property-tax increase
  that is caused by an MPAC reassessment, for low-income homeowners who receive GIS (seniors) or
  ODSP (persons with a disability). The deferred amount becomes a lien on the home and is repaid
  when the home is sold or ownership changes.
- **Who runs it:** The Regional Municipality of Durham (upper tier) **enacts and determines** it;
  the eight local area municipalities **administer** it (take the application, apply it to the
  tax roll). Tier: regional, locally administered.
- **Which municipality/municipalities:** All eight — Ajax, Brock, Clarington, Oshawa, Pickering,
  Scugog, Uxbridge, Whitby. (Administration is NOT uniform in practice — see "Non-uniformity"
  below, which corrects the Region's own claim.)
- **Catchment:** in the Region's words — "Durham Region offers several property tax rebate
  programs, administered by local municipalities. Program eligibility requirements and rebates
  are the same in all local area municipalities, but the application processes may be different
  for each of them."
  (`https://www.durham.ca/regional-government/property-taxes/` — LOADED-OK)

#### a. By-law number and Municipal Act section
- **Municipal Act section: s.319 — SETTLED, first-party, from a Durham lower-tier treasurer.**
  Municipality of Clarington staff report **FND-008-20** (Trevor Pinn, Director of
  Finance/Treasurer; Council meeting April 14, 2020; Resolution #C-168-20), ¶1.7, verbatim:

  > "Section 319 of the Municipal Act, 2001 does not apply to the Municipality of Clarington as it
  > applies to a municipality other than a lower-tier municipality. This section provides relief to
  > low-income seniors and low-income persons with disabilities. The relief is in the form of a tax
  > deferral or cancellation of a tax increase on residential property. **Any relief under this
  > section is determined by the Region of Durham.**"

  (`https://weblink.clarington.net/weblink/0/edoc/308819/FND-008-20.pdf` — LOADED-OK, 200,
  160,402 bytes, 9 pages, text extracted with pypdf and read.)

  Corroborated by the City of Pickering, which administers it:
  > "Please note: Deferred amounts represent a lien against the property, under provisions
  > established under **Section 319** of the *Municipal Act*, and must be repaid when the property
  > is sold or a change in ownership occurs."
  (`https://www.pickering.ca/property-roads-safety/property-taxes/tax-deferrals-grants-and-rebates/`
  — LOADED-OK)

  **This resolves the Oshawa-vs-Whitby split in the task brief.** They are not competing citations
  for one programme; they are **two different programmes**:
  - **s.319** = the REGIONAL reassessment deferral (the subject of this block). Clarington's
    treasurer states s.319 "does not apply to" a lower-tier municipality at all.
  - **s.365 / s.357(1)(d.1)** = a *separate*, locally-run **sickness or extreme poverty**
    cancellation. Whitby runs it as its own page ("Property Tax Appeal: Sickness or Extreme
    Poverty … requests are forwarded to the Assessment Review Board (ARB) for a hearing as
    delegated by Council"); Oshawa runs the same thing via a "Municipal Act, Section 357
    application form selecting the sickness or extreme poverty (S. 357 (1)(d.1)) reason". Whitby
    by-law #7856-22 under s.365 is therefore **not** the enabling by-law for the reassessment
    deferral and should not be recorded as such.

- **By-law NUMBER: NOT SETTLED — and I can state a verified absence about where it isn't.**
  The Region does not publish it. Method + grain, so this can be re-checked cheaply:
  - `sitemap.xml` carries **813** `/media-manager/media-pages/bylaw/…` pages; the full slug set
    was grepped for `tax|relief|defer|elder|low-income|senior|disab|charit|rebate|assess`. Every
    tax hit is a rate / ratio / levy / clawback / capping by-law.
  - The by-law library's own search API (recovered from the page's JS and replayed; proven live by
    a control query) returns **"No results match your search."** for `deferral`, `relief`,
    `elderly`, `disability`, `low income`, `reassessment`, `phase-in` and `tax policy`.
  - The 2026 rating by-law (**2026-006**, "Taxation for Regional General Purposes – 2026",
    adopted 01/28/2026, authority Report #2026-COW-5) was read in full (5 pages, pypdf) and
    contains **no** relief or deferral clause.
  - Two targeted web searches (both with "Ontario") surfaced no Durham by-law number.
  - **Grain:** this is an absence in *Durham Region's published by-law library and website*, not
    an absence of the by-law. A s.319 programme requires a by-law; Durham's public library is
    weighted to 2014-2026 and this one almost certainly predates the digitised set. **To close
    this, ask the Regional Clerk / Finance (605 Rossland Rd E, Whitby; 905-668-7711) or file the
    question with an area treasurer.**

#### b. Deferral, cancellation or rebate — DEFERRAL
The operative verb on every first-party page is **defer**, and both administering towns describe a
**lien repayable on sale**. Region, verbatim:
> "Under this program, eligible residential homeowners may be able to **defer** annual
> reassessment related tax increases, in excess of five per cent or $100, on their personal
> residence."

**⚠ Correction-grade nuance — the Region's own page mislabels it.** Both Regional pages file this
under the heading **"Property tax rebate program for low income seniors and persons with
disabilities"**, under the question "Are there any property tax **rebate** programs?" — while the
body text says *defer*. To a family these are opposite things: a rebate is money they keep, a
deferral is a debt secured against the house. **Model it as a deferral; do not let the Region's
"rebate" heading leak into an answer.**

Separately, s.319 permits *either* deferral or cancellation (per Clarington FND-008-20: "in the
form of a tax deferral **or cancellation** of a tax increase"). Durham has chosen **deferral only**
— no first-party Durham source describes a cancellation arm.

#### c. Who qualifies — the disability arm is REAL, CURRENT and has NO age bar
Region, verbatim (identical wording on two pages):
> "The Regional reassessment deferral program is available to low-income seniors where the eligible
> property owners is 65 years or older and receives the Federal Guaranteed Income Supplement (GIS).
> **This program is also available to low-income persons with a disability who are eligible for the
> Ontario Disability Support Program (ODSP).**"

The 65+ age bar attaches **only to the seniors arm**. The disability arm is gated on ODSP
eligibility with **no age condition stated anywhere** — so it is squarely inside this project's
0–65 population, not a seniors programme. Pickering states the disability test as: "must be
eligible to receive payment under the *Ontario Disability Support Program Act* (ODSP) or the
Guaranteed Annual System (GAINS)". Whitby's disability page states it as: "Be a current recipient
of the Ontario Disability Support Program (ODSP)" — i.e. Whitby requires *current receipt*,
Pickering accepts *eligible to receive*.

Both towns add an ownership condition the Region omits: **the applicant or spouse must have owned
the property for at least one year before the date of application**, and it must be the principal
residence.

#### d. Amount / mechanics and deadline
- **Amount (Region):** "annual reassessment related tax increases, **in excess of five per cent or
  $100**". Pickering states the mechanic precisely: "The deferral amount is limited only to the
  assessment related tax increase in excess of the first 5% or $100, **whichever is greater**."
  So the homeowner absorbs the first 5%-or-$100 and defers only the excess. It is **not** a
  deferral of the whole tax bill, and **not** a deferral of a budget-driven tax increase — only the
  slice attributable to reassessment.
  - ⚠ **Whitby drops the 5% on both of its own pages**, stating only "the portion of your tax
    increase related to reassessment that is over $100" / "over $100.00". That is narrower relief
    than the Region publishes.
- **Application route (Region):** the Region publishes no form and no deadline. Both Regional
  pages end the same way: "Contact your local area municipality for more information." Contacts for
  all eight towns are at
  `https://www.durham.ca/regional-government/property-taxes/understanding-your-property-tax-bill-resources/`
  (LOADED-OK).
- **Deadline: the REGION publishes none.** The towns publish different ones, and only for their
  *own* grant programmes (see Non-uniformity). Whitby is the only town giving a deferral-specific
  process note: "If you participated in this program in the previous year, we'll send you the
  application forms the next July to prove that you still qualify" and "Application for this
  program must be made annually to ensure continued eligibility."

#### e. STATUS — DORMANT, and the trigger is still not scheduled
- **No Region statement of dormancy exists.** Both durham.ca pages present the programme in the
  present tense with no closure notice. Verified by reading both pages in full this session. So
  the Region's silence is the only "side" the Region gives us.
- **The dormancy claim is a TOWN's, and it is on Whitby's *seniors* page**, verbatim:
  > "**Tax deferral** — This program is currently closed and will re-open when the next Province
  > wide re-assessment takes place with the Municipal Property Assessment Corporation."
  (`https://www.whitby.ca/services-and-payments/property-taxes/tax-rebate-and-relief-programs/low-income-seniors/`
  — LOADED-OK, 200, 110,945 bytes)
- **⚠ Whitby contradicts itself.** Whitby's **disability** page carries the same deferral with **no
  closure notice at all**, presented as live: "Contact us for a copy of the Tax Deferrals
  Application and complete it to defer a portion of your reassessment related property tax
  increase."
  (`.../tax-rebate-and-relief-programs/low-income-homeowner-with-disabilities/` — LOADED-OK, 200,
  109,826 bytes.) **A caregiver reading the disability page would be told to apply for a programme
  Whitby's own seniors page says is closed.**
- **Independent corroboration that the trigger has not fired.** MPAC, first-party: "As part of the
  Ontario Government's Budget on March 24, the Minister of Finance announced the Province's
  decision to once again postpone a province-wide property assessment update due to the pandemic.
  Property assessments for the 2022 property tax year will continue to be based on January 1, 2016
  current values." (`https://mpac.ca/en/News/Generic/NoAssessmentUpdateyear`, dated March 25, 2021
  — LOADED-OK.) Web search (with "Ontario") reports the postponement has been re-filed by
  regulation each year since and that **2026 assessments continue to be based on fully phased-in
  January 1, 2016 values**; I did **not** verify that 2026 figure against a first-party MPAC or
  Ministry of Finance page, so treat the 2026 year specifically as MEDIUM confidence while the
  underlying fact (no province-wide reassessment since the Jan 1 2016 valuation) is HIGH.
- **Net effect for a family:** with no reassessment since 2016 valuations, **there is no
  reassessment-related tax increase to defer**, so the programme has nothing to act on regardless
  of what any page says. **It is a "know it exists, it reactivates on the next province-wide
  reassessment" row, not an "apply now" row.** Do not surface it as actionable relief today, and
  do not surface it as a way to reduce a current tax bill.

#### f. Repayment, interest, and sale of the home
- **Repayment on sale — SETTLED, two independent first-party towns:**
  - Pickering: "Deferred amounts represent a lien against the property … and must be repaid when
    the property is sold or a change in ownership occurs."
  - Whitby (both pages): "This deferral is a lien on your property due and payable in full once you
    sell your house or transfer ownership."
- **Interest — NOT SETTLED.** No Durham first-party source (Region or any of the eight towns)
  states whether interest accrues on a deferred amount. s.319 permits a by-law to charge interest,
  so this can only be closed from the by-law text or from a treasurer. **Flag as unknown rather
  than asserting "no interest."**

#### Non-uniformity — a correction to the Region's own claim (both sides quoted)
- **What the Region says:** "Program eligibility requirements and rebates are the same in all local
  area municipalities, but the application processes may be different for each of them."
  (`https://www.durham.ca/regional-government/property-taxes/`)
- **What the towns publish:** for the *deferral*, the eligibility text genuinely differs (Whitby
  omits the 5% threshold; Whitby requires current ODSP receipt where Pickering accepts eligibility
  or GAINS). Separately, each town runs its **own local grant/rebate** for the same population —
  these are the "additional property tax rebate programs" the Region says towns "may have", and
  they are **not** uniform:

  | Town | Local low-income grant/rebate | Disability arm? | Deadline |
  |---|---|---|---|
  | Pickering | **$620** for 2026 | Yes (ODSP) | **August 19** |
  | Scugog | **$375** | Yes (ODSP) | **August 31** |
  | Oshawa | grant, amount not published on the page | Yes (ODSP) | **Jan 1 – April 30** |
  | Whitby | rebate, amount not published on the page | Yes (ODSP) | **December 31** |
  | Brock | grant | **NO — seniors/GIS only** | **Jan 1 – Sept 30** |
  | Uxbridge | **none** — Tax Rebates page carries only the charity rebate | — | — |
  | Ajax | none found on its property-tax pages | — | — |
  | Clarington | not located (see hunt record) | — | — |

  **The practical finding for a family: which town you live in changes the money and the deadline
  by months.** A Pickering household gets $620 by Aug 19; the same household in Brock gets nothing
  from the disability arm at all. Sources, all LOADED-OK:
  `oshawa.ca/living-here/property-taxes/tax-rebates-and-reductions/`,
  `pickering.ca/property-roads-safety/property-taxes/tax-deferrals-grants-and-rebates/`,
  `scugog.ca/home-property-roads/property-taxes/tax-incentive-and-rebate-programs/`,
  `townshipofbrock.ca/resident-services/property-taxes/tax-rebates-and-reductions/`,
  `whitby.ca/services-and-payments/property-taxes/tax-rebate-and-relief-programs/` (+ its two
  child pages), `uxbridge.ca/living-here/property-taxes/tax-rebates`,
  `ajax.ca/life-in-ajax/town-services/property-tax-services/`.

- **Contact:** The Regional Municipality of Durham, 605 Rossland Road East, Whitby, ON L1N 6A3;
  311 (in-region), 905-668-7711, toll-free 1-800-372-1102 — from
  `https://www.durham.ca/regional-government/property-taxes/`. Town tax offices with addresses and
  phone numbers are listed on the Region's "Understanding Your Property Tax Bill & Resources" page
  (read in full; Ajax 905-683-4550, Brock 705-432-2355, Clarington 905-623-3379, Oshawa
  905-436-3311, Pickering 1-866-683-2760, and the rest).
- **Currency evidence:** the 2026 regional rating by-law 2026-006 adopted 2026-01-28 (read);
  Pickering's grant page states a **2026** amount ($620); Ajax publishes 2026 instalment due dates;
  the Region's property-tax page cites a **2025** average assessed value of $483,100. The
  programme pages are live and maintained. The *deferral itself*, however, has no dated artifact
  showing it has been used since 2020 — consistent with dormancy.
- **Confidence:** **HIGH** that it is a s.319 regional deferral with a lien repayable on sale, that
  the disability arm is real with no age bar, and that the 5%/$100 threshold and dormancy are as
  described. **LOW** on the by-law number (not found). **UNKNOWN** on interest.
- **Modality + provenance:** direct URL probing of durham.ca + `sitemap.xml` enumeration (2,407
  URLs) + replaying the by-law library's private JSON API recovered from page JS; then the decisive
  hit came from web search #2 → Clarington FND-008-20; then a per-town sweep of all eight lower
  tiers' own tax pages via their sitemaps.
- **Already carried? NEW for Durham — but the project already carries FOUR sibling rows, and one is
  an exact structural template.** Enumerated `data/programs.csv` (508 rows) and
  `data/local_resources.csv` (244 rows) field-by-field rather than line-grepping (CSV rows span
  lines, so `grep -c` over-counts). No Durham property-tax row exists. The siblings:
  - **`prog_york_property_tax_deferral_pwd`** — "York Region Property Tax Deferral (Low-Income
    Persons with Disabilities)", `administering_tier=region`, `administering_body` = "York Region
    (lower-tier municipal tax offices administer)", `age_max=65`, `gateway_program_id=prog_odsp`.
    **This is the same instrument in the next region over and the Durham row should be modelled on
    it.** Two substantive differences the verifier must not copy across: York defers **the whole
    annual increase** (Regional + local + Provincial portions) where **Durham defers only the
    reassessment-related slice above 5%-or-$100**; and York's row records **interest-free**, which
    is exactly the field Durham's sources leave unknown — **do not inherit "interest-free" from the
    York row.** York also has a published Sept 30 deadline; Durham's Region publishes none.
  - `prog_hamilton_property_tax_deferral` — two streams, increase-only (no interest) vs full tax
    (interest + $200 fee).
  - `prog_toronto_property_tax_relief`, `prog_barrie_property_tax_deferral`.
  - Also relevant: `prog_eg_water_wastewater_deferral` (East Gwillimbury) shows the project already
    models a **water/wastewater** deferral where one exists — Durham has none (see part 2).
  - `git log --oneline -1 -- data/programs.csv data/local_resources.csv` → `268670f` (W1 Simcoe
    home-care commit) — i.e. `data/` is current as of this session, so the absence is a live one.

---

## (2) Regional WATER and SEWER bill relief

Water and sanitary sewer in Durham are **regional and user-rate funded**, explicitly outside the
property-tax levy — Region, verbatim: "The Region also provides water and sanitary sewer services,
billed on a consumption basis, to customers who are connected to the municipal systems. These
services are user rate supported and are not funded from Regional property taxes."

### Water bill payment arrangements + age-60 due-date extension (Region of Durham, Utility Finance)
- **What it is:** The Region's entire published water-bill hardship offer, held inside a collapsed
  accordion literally titled **"What if I can't afford to pay my bill?"** on the water-billing
  page. Read out of the raw HTML (durham.ca is Umbraco and serves every collapsed panel inline).
  Verbatim, in full — this is all of it:
  > "We offer payment arrangements if you have difficulty paying a bill.
  > We can extend the date on your bill if you are 60 years of age or older.
  > We may be able to help through Housing Help Durham."
- **Who runs it:** The Regional Municipality of Durham, Finance Department, Utility Finance.
- **Which municipality/municipalities:** All eight, wherever a property is connected to the
  regional system (drop-box locations are listed at all eight municipal offices plus Regional HQ).
- **Disability hook:** **NONE.** There is no disability, ODSP, or low-income test anywhere on the
  water-billing page. The only demographic concession is **age 60+**, which is a *seniors*
  concession and out of this project's 0–65 population as a targeting criterion.
- **Ages:** the due-date extension is 60+. Payment arrangements carry no age or income test.
- **Cost / value:** no dollar value; it is time, not money — no amount is waived.
- **How to apply:** contact Water Billing. `waterbilling@durham.ca`; the page's contact link is a
  JS-obfuscated `emailContactV2(...)` mailto, and `waterbilling@durham.ca` is published in clear
  elsewhere on the same page and on the leak-detection brochure. Phone 905-666-6211 /
  1-800-465-6611 (from the brochure). Mail: The Regional Municipality of Durham, Utility Finance,
  605 Rossland Road East, PO Box 720, Whitby, ON L1N 0B1.
- **URLs:** `https://www.durham.ca/living-here/my-property/water-billing/` — **LOADED-OK** (200,
  158,311 bytes; anchor `#What-if-I-cant-afford-to-pay-my-bill`);
  `https://www.durham.ca/living-here/water-and-sewer/water-billing-and-rates/` — **LOADED-OK**
  (200, 28,308 bytes; read in full — it is a MyDurhamWater portal FAQ and carries **no** relief
  content).
- **Currency evidence:** the page references the current MyDurhamWater portal and 2026 user-rate
  budget; the water by-law consolidation is dated **January 2026**.
- **Confidence:** HIGH — read verbatim from the raw HTML of the accordion.
- **Already carried?** No Durham water row in `data/`. NEW. Sibling for shape:
  `prog_eg_water_wastewater_deferral` (Town of East Gwillimbury water/wastewater deferral) — note
  East Gwillimbury actually **defers** the bill, whereas Durham only rearranges the due date.

### Housing Stability Program (HSP) — the utility-arrears instrument, and it DOES reach a water bill
- **What it is:** Durham's discretionary housing/homelessness benefit; the Region routes
  can't-pay-my-water-bill customers to it from the water page ("We may be able to help through
  Housing Help Durham").
- **Who runs it:** Region of Durham, Social Services (CMSM). Tier: regional.
- **Catchment / eligibility, verbatim:** "The Housing Stability Program (HSP) provides help for
  qualified Durham residents to keep affordable rental housing and financial assistance for
  unexpected heat or hydro bills. For eligible, low-income households, benefits could include heat
  or **utility arrears to a maximum of two months**, as well as connection fees and security
  deposits." Elsewhere on the same page: "Rent arrears to a maximum of two months … Last month's
  rent deposit. Moving costs based on the size of the household."
- **⚠ Framing conflict worth flagging to the verifier:** the HSP prose is written around **rental**
  housing ("to keep affordable rental housing"), yet the Region's *water* page — where the customer
  of record is by definition the **property owner** ("We only set up residential accounts in the
  owner's name") — points owners at it. Whether HSP will actually pay a homeowner's regional water
  arrears is **NOT settled by any published source.** Do not assert that it will.
- **Disability hook:** **NONE stated.** It is a low-income test, not a disability test.
- **How to apply:** online form
  `https://forms.durham.ca/IEHSD/Homelessness/Housing-Stability-Program-Application` (linked from
  two Regional pages; not independently loaded this session — verifier should load it).
  `HousingStabilityProgram@durham.ca`; **905-666-6239 ext. 1803**.
- **URLs:** `https://www.durham.ca/living-here/living-with-low-income/housing-outreach-eviction-prevention-and-utility-and-rent-arrears-resources/`
  — **LOADED-OK** (200, 28,243 bytes, read in full).
- **Confidence:** HIGH that HSP exists with a two-month utility-arrears cap; MEDIUM that it covers
  a regional water bill for a homeowner.
- **Already carried?** No **Durham** HSP row. NEW — but the project already carries the same
  instrument for three other CMSMs: `prog_york_housing_stability` ("Housing Stability Program —
  York Region"), `prog_peel_housing_stability`, `prog_halton_housing_stability_fund`, plus
  `prog_hamilton_housing_emergency_fund`. **Durham's is the fifth of a known family** — model it on
  the York row and carry Durham's own two-month arrears cap and the 905-666-6239 ext. 1803 number.

### Leak forgiveness / bill adjustment — **VERIFIED ABSENCE, and it points the other way**
- **Grain:** the Region of Durham's **Water By-law #089-2003**, office consolidation dated
  **January 2026** — the governing instrument for regional water rates and charges.
- **Method:** downloaded the consolidated PDF (200, 609,722 bytes), extracted **all 44 pages /
  81,547 characters** with pypdf, and keyword-scanned the full text.
- **Result:** **zero** occurrences of `relief`, `senior`, `disab`, `low income`, `low-income`,
  `hardship`, `forgive`, or `payment arrangement`. There is **no leak-forgiveness credit** — the
  by-law says the opposite, s.26(3), verbatim: "The Commissioner of Works or the Commissioner of
  Finance **may estimate the amount of water lost from leaks and charge the Consumer
  accordingly**." s.26(1): "The Consumer is responsible for the repair or replacement of a leaking
  or defective Service Pipe."
- The Region's own leak material is **prevention only, not forgiveness** — the leak-detection
  brochure (`/media/hwkk2xoi/leakdetectionbrochurerevised.pdf`, 200, 2,047,030 bytes, 2 pages,
  extracted and read) warns "A continual leak only 3 mm in size can waste about 325 m3 per month,
  or over $1,000" and offers no adjustment route.
- The **only** discretionary billing adjustments in the by-law are narrow and technical: correcting
  an estimated read at the next accurate read (s.18(7)); an adjustment where the Region *authorises*
  continuous running (s.18(8)); suspension of billing while a supply is frozen (s.18(9)); and a
  meter-test adjustment if the meter over-registers (s.19(3)).
- **Arrears escalation, verbatim (s.58(5), as amended by By-law 46-2021):** after 44 days "the
  Commissioner of Finance may authorize further collection action … which may include the **water
  arrears being transferred to the municipal tax roll or water service shut off**." Collection fees
  per Schedule "F" apply. **This is the operationally important fact for a family: an unpaid Durham
  water bill can end up on the property tax roll, or the water can be shut off.**
- **URL:** `https://www.durham.ca/media/cdqbpy4f/water-and-sewer-system-office-consolidation-by-law-89-2003-january-2026.pdf`
  — **LOADED-OK**; index page `https://www.durham.ca/media-manager/media-pages/bylaw/water-by-law-15/`
  — **LOADED-OK** (By-law No. 089-2003, adopted 12/17/2003).

### Verdict on the brief's universal-service test
**Regional water/sewer relief is a UNIVERSAL SERVICE, not an absence — and it is thin.** Every
Durham water customer, disabled or not, can ask for a payment arrangement; nobody gets a
disability-keyed discount, credit, or leak write-off, because none exists in the by-law or on any
Regional page. The single demographic concession (a due-date extension at 60+) is a seniors
concession. **There is no disability hook anywhere in Durham's regional water offer.** The correct
Layer 1 disposition is: **routing knowledge, not a program row** — with two exceptions worth
carrying, the HSP two-month utility-arrears benefit (low-income hook, reachable from a water bill),
and the arrears-to-tax-roll / shut-off escalation, which is the kind of consequence a family needs
warned about rather than discovered.

---

## What I could not settle
1. **The Region's by-law number** for the s.319 programme, and therefore its exact operative
   wording and its **interest** treatment. Not published anywhere I could reach — see the method
   and grain in (1)(a). Needs the Regional Clerk / Finance, or an area treasurer.
2. **Whether a 2026 province-wide reassessment has been announced.** MPAC's first-party notice I
   read is dated 2021 (about the 2022 tax year). Web search says 2026 is still on Jan 1 2016
   values; not first-party verified for 2026 specifically.
3. **Whether HSP will pay a homeowner's regional water arrears** (its prose is rental-framed).
4. **Clarington's low-income tax grant**, if it has one — a full raw-HTML grep of its
   property-taxes page (120,792 bytes, covering the `#Adjustments` panel) found **no** ODSP / GIS /
   low-income / deferral term at all. Either Clarington does not run one, or it lives on an
   unlinked child page or PDF. MEDIUM confidence; worth one call from the verifier.
   (**Ajax is now settled as an absence** — its A-Z services sitemap was swept afterwards and
   carries no residential tax-relief service.)
5. **The `forms.durham.ca` HSP application form** was not loaded — only linked.
