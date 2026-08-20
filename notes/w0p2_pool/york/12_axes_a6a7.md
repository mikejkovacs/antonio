# York W0P2 — FINDER 12 — AXES A6 (five municipal service classes × 9) + A7 (CICE at Seneca King)

STATUS: **COMPLETE** (2026-08-19). All 54 cells (6 classes x 9 municipalities) established.
Sub-agent A (opus, declared, 63 tool calls) took **Markham / Aurora / King** ->
`12_sub_a_markham_aurora_king.md` (complete on disk, 335 lines).
**Sub-agent B was REFUSED (concurrency ceiling) - I did Whitchurch-Stouffville / East Gwillimbury /
Georgina myself**, plus Vaughan, Richmond Hill and Newmarket gap-fills and A7. See the hunt record.

## THE 6x9 COVERAGE TABLE (service class x municipality) - the deliverable
The brief named five classes; **class 1 splits into two genuinely different services** (door-side
assisted collection vs. exemption from a bag limit) and a municipality can have one without the
other, so it is reported as 1a and 1b. **No cell is left unestablished.**

Legend: **PROG** = municipal program established - **UNIV** = universal service, *you need no program* -
**ABS** = verified absence, method named - **EXT** = the town routes only to an external body -
**SPLIT** = part present, part absent. Cells marked (01)/(crit) come off disk from earlier files and
are not re-reported as finds; **bold** cells are this finder's.

| Class | Vaughan | Markham | Richmond Hill | Newmarket | Aurora | King | Whitchurch-Stouffville | East Gwillimbury | Georgina |
|---|---|---|---|---|---|---|---|---|---|
| **1a. Assisted waste collection** (door-side) | **ABS** + EXT recycling only | PROG (01) | **ABS** | PROG (01) | **PROG** physician-certified | **EXT** Circular Materials, recycling only | **ABS** | **ABS** | **ABS** |
| **1b. Medical / incontinence waste exemption** | **PROG** 20 free tags/yr | **UNIV** "There is no bag limit" | **ABS** universal Double-Up Days only | PROG (01) | **PROG** dialysis only (4 bags) + ABS general | **ABS** green-bin workaround | **ABS** 3 free / 6 max, $3 tags | **ABS** 2 free + 5 tags, $2.30 ea | **ABS** universal Bag Tag Exemption Week only |
| **2. Library home delivery + CELA** | PROG (01) | **PROG** Homebound + CELA | PROG (01) | PROG (01) | **PROG** VLS + CELA | **SPLIT** CELA yes, delivery **ABS** | **SPLIT** CELA yes, delivery **ABS** | **PROG** Home Library Service + CELA | **PROG** Visiting Library Service + CELA |
| **3. Accessible-parking privileges** | ABS (01) | **ABS** By-law 2005-188 | PROG (01) | PROG (01) | **ABS** By-law 4574-04.T | **ABS** By-law 2005-36 | **ABS** | **PROG** no-parking-area exemption | **ABS** enforcement only |
| **4. Lower-tier tax deferral delivery** | PROG (01) Sept 30 | **PROG** Sept 30 | PROG (01) Sept 30 | **PROG** Sept 30 | **PROG** Sept 30 + income caps | **PROG** Sept 30 | **PROG** Sept 30 **+ 55-64 stream** | **PROG** Sept 30 **+ water deferral** | **PROG** **NO DEADLINE PUBLISHED** |
| **5. Snow / windrow own page** | UNIV (crit) free, automatic | **PROG** free, 60+ / 12-60 w cert | **UNIV** free, opt-OUT | PROG (01) ODSP, 100 cap, Sept 1-30 | **PROG** $200, ODSP fee-exempt, Oct 2-Nov 1 | **PROG** free, Aug 25-Oct 24 | **PROG** free, household test | **PROG** $150 grant, 75 cap, *reimbursement* | **PROG** free, household test, Nov 15-Mar 15 |

### What the table says that no single-municipality answer could
1. **Class 5 is 9-for-9 and takes FOUR different shapes.** Vaughan and Richmond Hill clear every
   driveway automatically for free (Richmond Hill by **opt-out** before Nov 15); six towns run an
   application-gated service; **East Gwillimbury runs no clearing service at all and instead
   reimburses $150 toward a contractor the family hires itself.** Telling a York family "your town
   clears the windrow" is wrong in seven of nine.
2. **The application windows do not overlap and most are already shut.** King **Aug 25 - Oct 24** /
   Newmarket **Sept 1-30** / Aurora **Oct 2 - Nov 1** / Richmond Hill opt-out **by Nov 15** /
   Georgina and Whitchurch-Stouffville "check back in the fall". **As of 2026-08-19 only King's
   window is open.** This is a diarisable, time-critical fact and the most actionable thing here.
3. **THE WHOLE-HOUSEHOLD ELIGIBILITY TEST IS THE HIDDEN GATE, AND IT IS NEAR-UNIVERSAL.** Georgina:
   *"each person over the age of 12"* must qualify. Whitchurch-Stouffville: *"where there is no
   able-bodied person living in the household."* Markham: *"If any members of the household are
   between the ages of 12 years and 60 years, a current and valid doctor's certificate confirming
   they are physically unable to clear snow must be provided."* Aurora: *"all occupants of the
   address over the age of 16 are unable to remove snow."* **A disabled parent living with a healthy
   teenager is ineligible in at least four towns** - and no program title hints at it.
4. **Class 1b is where the towns diverge most sharply, and "no program" is usually the wrong answer
   in both directions.** Markham has no bag limit at all (nothing to be exempted from); Vaughan gives
   20 free tags a year on a physician-signed form with no deadline; Aurora covers **dialysis waste
   only**; five towns publish nothing and cap the family at 6 bags (Stouffville) or charge
   $2.30-$6.00 a bag.
5. **Class 4 is 9-for-9 PROG - and the deadline premise needs correcting, not just applying.**
   **Eight of nine towns publish Sept 30 on their own pages**, East Gwillimbury attributing it to
   **York Region By-Law A-0399-2004-026**. The outlier is **Georgina, which publishes no deadline at
   all** - not on the page, not on the form. See `00_corrections_12_axes.md`.

## Candidate blocks
Sub-agent A's Markham / Aurora / King blocks live in `12_sub_a_markham_aurora_king.md` and are NOT
duplicated here (they ARE carried into the extract). What follows is my own municipalities.

### Medical Waste Exemption Program - City of Vaughan (defeats the standing "Vaughan is unreachable" rule)
- **What it is:** the City mails a household **20 free garbage tags a year** where a medical condition
  produces extra non-recyclable waste.
- **Who runs it:** City of Vaughan - municipal (lower-tier).
- **Catchment:** City of Vaughan curbside households (the page sits in the City's own residential waste tree).
- **Disability hook - QUOTED:** *"Does someone in your household have a **medical condition that
  results in additional waste that cannot be recycled**? The City of Vaughan's Medical Exemption
  program is designed to **assist those who regularly need to dispose of extra garbage due to medical
  reasons**."*
- **Ages:** none published - age-open, household-based.
- **Cost / value, quoted:** *"The program provides garbage tags for **20 additional bags/bins per year
  at no cost**."*
- **A dignity provision worth carrying verbatim:** *"**To protect your privacy, all tags provided are
  standard City of Vaughan garbage tags.**"* - the City deliberately does not mark the household.
- **How to apply, quoted:** *"Download and complete the **Medical Waste Exemption Application** (PDF).
  The form **must be signed by a medical professional** before it is returned to the City... Incomplete
  forms will be returned to the applicant. If approved, **two sheets** of City of Vaughan garbage tags
  will be mailed to the address provided."*
- **No deadline - quoted:** *"**Applications are accepted throughout the year** and can be renewed
  annually"* on *"the anniversary date of the applicant's program approval"*, via a separate renewal
  form; the renewal date arrives in the letter accompanying the tags. **The only one of these classes
  anywhere in York with no application window at all.**
- **Named exclusion, quoted:** *"**This program excludes personal protective equipment (PPE).**"*
- **URLs:**
  - `https://www.vaughan.ca/residential/garbage-and-recycling/medical-waste-exemption-program` - **LOADED-OK via `r.jina.ai` (HTTP 200, 197,691 bytes)**; **direct curl is 403 (Akamai)**
  - `https://www.vaughan.ca/residential/garbage-and-recycling` - **403 direct**, **LOADED-OK via r.jina.ai** (HTTP 200, 90,958 bytes)
  - application PDF `https://www.vaughan.ca/sites/default/files/Waste%20Program%20Application%20Form.pdf` - linked, not fetched
  - renewal PDF `https://www.vaughan.ca/sites/default/files/Waste%20Program%20Application%20Form%20(Renewal).pdf` - linked, not fetched
  - `https://www.vaughan.ca/sites/default/files/135-2017.pdf` - **Waste Collection Bylaw 135-2017**, linked, not fetched
- **Contact:** Vaughan City Hall, 2141 Major Mackenzie Dr., Vaughan ON L6A 1T1; Service Vaughan 905-832-2281 / service@vaughan.ca.
- **Currency evidence:** page footer *"Copyright 2026 City of Vaughan"*; live application and renewal PDFs; the waste by-law cited by number.
- **Confidence:** HIGH. **Shape: PROGRAM.** **New?** NOT carried; in no finder file.
- **METHOD NOTE - THIS REVERSES A STANDING SWEEP RULE.** The pool records vaughan.ca as
  *"cannot be sitemap-enumerated, 403s WebFetch, and is Akamai-blocked -> browser lane only."*
  **`r.jina.ai` clears it**, and it returns the City's full mega-nav, from which **the entire 29-page
  residential waste tree was enumerated** without a browser. Two finders and the orchestrator treated
  Vaughan as fetch-hostile, and this program sat one nav level down the whole time.

### VERIFIED ABSENCE - Vaughan has NO door-side assisted waste collection
- **METHOD (named):** the City's own waste tree enumerated in full from the r.jina.ai-rendered mega-nav
  - **29 `/residential/garbage-and-recycling/...` pages**, all listed in the hunt record. There is **no
  assisted-collection page**. This corroborates finder 01's search-side null (*"no Vaughan program;
  surfaced Circular Materials"*) on an independent leg - an enumeration rather than a query.
- The recycling side routes to **Circular Materials' Special Accommodation Recycling Service** (see
  sub-agent A's block, which established it for King and flagged it as probably York-wide).
- **Shape: ABSENCE (garbage/organics) + EXT (recycling).**

---

# CANDIDATE BLOCKS

## EAST GWILLIMBURY

### ⭐ Snow Removal Financial Assistance Program — Town of East Gwillimbury
- **What it is:** a $150 cash grant reimbursing a resident with a disability (or a senior) who
  **hires their own** snow-clearing contractor for the driveway and/or walkway. East Gwillimbury does
  NOT clear driveways — this is a subsidy for buying the service, a third shape distinct from
  Richmond Hill/Vaughan (universal clearing) and Newmarket (the Town clears for 100 households).
- **Who runs it:** Town of East Gwillimbury, Customer Service — municipal (lower-tier).
- **Catchment:** in the source's words — *"The owner or primary renter must occupy the property on
  which the application is made"*; East Gwillimbury addresses only; *"Only one application per
  municipal address will be approved."*
- **Disability hook — QUOTED:** *"Be 65 years of age or older at the date of application **or be an
  applicant with a permanent physical disability**."* And, in the documentation list, the under-65
  route is named explicitly: *"**Proof of disability (for residents 64 years and younger)** such as a
  provincial disability permit or a note from a doctor (on doctor letterhead)."*
  ⚠ Note the gate is **permanent PHYSICAL disability** — this is the exact trap the finder brief
  names (cf. "Independent Living"). A developmental or mental-health disability is not on its face
  covered; the accepted proof ("a provincial disability permit", i.e. an Accessible Parking Permit)
  points the same way. Do not write this row as "for people with disabilities" unqualified.
- **Ages:** 65+, **or under-65 with a permanent physical disability** (the page's own 64-and-younger
  proof clause). Squarely in V1's 0–65 population.
- **Cost / value:** free to apply; **$150 grant**. *"75 grants are available"* — hard cap.
  *"Only 75 grants are available for the 2025/2026 winter season."*
- **How to apply:** **in person only** — *"Applications will be accepted in-person at the Civic Centre
  (19000 Leslie Street), Sports Complex (1914B Mount Albert Road) or Health and Active Living Plaza
  (160 Jim Mortson Drive) during regular facility hours."* Reimbursement model: *"Once residents have
  hired and paid for a snow-clearing service provider, they may submit their application with proof
  immediately."* Bring: the printed application form, proof of age OR proof of disability, **proof of
  payment to a service provider**, proof of residence (tax roll number or water bill).
  Payment *"within four to six weeks"* by cheque. Printed forms are available at the Civic Centre,
  Sports Complex and **both library branches** if the family cannot print at home.
- **Exclusions, quoted:** *"Not have claimed a credit on any other property for the same winter
  season"*; *"Not live in a condominium dwelling whereby all snow removal is the direct responsibility
  of the condominium corporation."*
- **URLs:**
  - `https://www.eastgwillimbury.ca/en/municipal-services/snow-removal-financial-assistance-program.aspx` — **LOADED-OK** (HTTP 200, 90,248 bytes, full text extracted)
  - `https://www.eastgwillimbury.ca/en/municipal-services/snow-clearing.aspx` — **LOADED-OK** (parent; links it as *"Snow Removal Financial Assistance **Pilot** program"*)
- **Contact:** Customer Service **905-478-4282**; Civic Centre, 19000 Leslie Street, Sharon ON L0G 1V0 — from the program page and the snow-clearing page.
- **Currency evidence:** the page names the **2025/2026 winter season** grant cap; the parent
  snow-clearing page carries the promo banner today (2026-08-19).
  ⚠ **Naming divergence worth flagging:** the program page calls it a *program*, the parent page calls
  it a *"Pilot program"* — a pilot's continuation into 2026/27 is not established. → PHONE.
- **Confidence:** HIGH on the program as published for 2025/26; MEDIUM that it runs in 2026/27.
- **Shape:** **PROGRAM (subsidy-to-buy, not service-delivery).**
- **New?** NOT in the York inventory, and in no finder file. `snow_or_yard_assistance` for EG.

### Accessible Parking Exemption — Town of East Gwillimbury (Parking Pilot, from 2026-05-01)
- **What it is:** a municipal on-street exemption letting a provincial Accessible Parking Permit
  holder park in some no-parking areas in East Gwillimbury.
- **Who runs it:** Town of East Gwillimbury, By-law Enforcement Services — municipal.
- **Catchment, quoted:** *"**Residents or visitors** with a valid Accessible Parking Permit"* — note it
  is explicitly NOT resident-gated, which matters for a family driving in for an appointment.
- **Disability hook — QUOTED:** *"Residents or visitors with a valid Accessible Parking Permit may
  park in some no-parking areas."* (Keyed to the provincial APP under the Highway Traffic Act; the
  Town issues no permit of its own.)
- **The limits, quoted in full:** *"Your vehicle does not obstruct traffic; You do not block
  intersections, fire hydrants or park in fire routes; Your vehicle is parked facing the correct
  direction; **You do not leave your parked vehicle on the road between 2 and 6 a.m., unless you have
  an on-street overnight parking permit**; Your Accessible Parking Permit is visible."*
  ⚠ **The overnight carve-out is the operational trap** — an APP does NOT beat EG's 2–6 a.m. ban.
  Separately, *"Parking permits are not valid during snow events or winter maintenance operations."*
- **Cost:** none for the exemption. (Residents also get *"15 free on-street parking permits each
  year"*, with up to 15 more at $14 each — general, not disability-keyed.)
- **How to apply:** no municipal application — display a valid provincial APP.
- **URLs:** `https://www.eastgwillimbury.ca/en/government/parking-and-idling-control.aspx` — **LOADED-OK** (HTTP 200, 154,943 bytes).
- **Contact:** By-law Department (email link on page); Customer Service **905-478-4282**, Civic Centre 19000 Leslie Street.
- **Currency evidence:** the exemption sits inside a **one-year parking pilot program beginning
  May 1, 2026**, taken to the **March 10, 2026 Committee of the Whole** with a published report and
  presentation. Dated and current.
  ⚠ Because it lives inside a **one-year pilot**, it is scheduled to be reviewed by ~May 2027.
- **Confidence:** HIGH.
- **Shape:** **PROGRAM (exemption).**
- **New?** NOT carried; in no finder file.

### Property Tax Deferral — Town of East Gwillimbury delivery (Low-Income Persons with Disabilities)
- **What it is:** East Gwillimbury's own delivery of the York Region low-income-disability tax
  deferral — the form, office and deadline a family actually uses.
- **Catchment, quoted:** *"Property must be located in York Region and be owned by the applicant or
  spouse of applicant as of January 1 of the taxation year"*; *"Property must be applicant's
  principal residence."*
- **Disability hook — QUOTED (the receipt test, which is NOT what our carried row says):**
  *"Applicant or spouse of applicant must be in receipt of benefits under one of the following
  programs: **Ontario Disability Support Program (ODSP)**; **Social Assistance Reform Act disability
  amounts**; **Guaranteed Annual Income Supplement for the Disabled (GAIN)**. AND Applicant must
  provide a copy of their most recent income tax assessment notice."*
  ⚠ **This is a receipt-of-benefit test, not the DTC-eligibility test our row carries.** See
  corrections file.
- **Cost / value, quoted:** *"Only the property tax increase can be deferred"*; *"This accumulated
  deferral does not incur any penalty or interest"*; *"The cumulative amount of the deferred and any
  outstanding taxes (including interest) cannot exceed **75% of the assessed value of the property**"*;
  *"The amount of the tax deferral **may be registered as a lien** against the owner's property."*
  Repaid *"upon disposition or transfer of the property except for a transfer of ownership to a
  spouse."*
- **DEADLINE, quoted:** *"Seniors and Disabled Persons must apply **annually for the tax deferral by
  September 30** of each taxation year for which the deferral is requested."*
- **⭐ The legal anchor, quoted — this is the fact that settles the region-wide question:**
  *"Tax Deferral Program Persuant to Regional Municipality of York **By-Law No. A-0399-2004-026** and
  its amendments."* [sic — the Town's own typo] The deferral is a REGIONAL by-law delivered by the
  lower tier, which is why Vaughan, Richmond Hill and East Gwillimbury all publish Sept 30.
- **How to apply:** the Town's **"Seniors Tax Deferral Application"** (the disability stream shares the
  seniors form — a real findability trap: a family under 65 will not look under "Seniors").
  Also: *"The Town also has a similar deferral option for water/wastewater"* —
  `forms.eastgwillimbury.ca/Taxes_Water_Sewer/Seniors-Low-Income-Deferral-Water-Application`
  (surfaced from the sitemap; a **second, separate deferral on the water bill** that no other York
  town has surfaced and that we do not carry at all).
- **Also on the page — a general hardship route worth knowing:** *"If there have been any major
  changes to your property such as … or the **registered owner is experiencing extreme poverty**, you
  may be entitled to a reduction in your taxes under **s. 357 of the Municipal Act**"* (357/358
  Application Form).
- **URLs:** `https://www.eastgwillimbury.ca/en/municipal-services/tax-rebate-and-incentive-programs.aspx` — **LOADED-OK** (HTTP 200, 95,940 bytes).
- **Contact:** Customer Service **905-478-4282**, Civic Centre 19000 Leslie Street, Sharon ON L0G 1V0.
- **Currency evidence:** live page carrying current-cycle instructions and live linked application forms.
- **Confidence:** HIGH.
- **Shape:** **PROGRAM (lower-tier delivery of a regional by-law).**
- **New?** ENRICHMENT of `prog_york_property_tax_deferral_pwd` + a genuinely new water/wastewater deferral.

### VERIFIED ABSENCE — East Gwillimbury has NO assisted waste collection and NO medical/incontinence waste exemption
- **METHOD (named, two legs):** (1) **Sitemap enumeration** — `eastgwillimbury.ca/sitemap.xml` fetched
  (HTTP 200, 44,025 bytes) and every `<loc>` grepped for
  `assist|waste|garbage|recycl|exempt|parking|tax|defer|rebate|snow|windrow|plow|librar|homebound|delivery|accessib|disab`.
  The waste tree contains exactly three pages — `waste-collect-water-services-and-environment`,
  `garbage-recycling-and-green-bin`, `recycling-changes` — and **no assisted-collection or
  exemption page exists on the site**. (2) The **full text of the collection page was read** (HTTP 200,
  118,083 bytes, whole body extracted, accordions included): it publishes the limits —
  *"Residents can place up to two bags/items and up to five additional bags with collection tags, for
  a total of seven items"* at **$11.50 (plus tax) for a sheet of five tags** — with **no medical,
  incontinence, disability or hardship exemption of any kind**, and no door-to-door assistance.
- **The operational consequence for a caregiver:** an East Gwillimbury family generating extra
  medical/incontinence waste **pays $2.30 per extra bag**, every collection, with no exemption to
  apply for. That is a real, checkable, uncarried fact — and it is the opposite of the Markham answer.
- **Also established:** EG's curbside collection is delivered by **GFL** under contract (1-833-779-4351
  for missed collection / 1-866-421-5625 for bulky items) and blue-box recycling has moved to
  **Circular Materials** (1-877-667-2626), so an accommodation request has **three different owners**
  depending on the stream. Any accessibility accommodation on the recycling stream is Circular
  Materials' to give, not the Town's.
- **RESIDUAL:** the Town could grant an unpublished accommodation by phone. → PHONE ledger.
- **Shape:** **ABSENCE (published-offer absence, sitemap-complete).**

### Snow clearing — East Gwillimbury does NOT clear driveways (context for the grant above)
- Quoted from `snow-clearing.aspx` (LOADED-OK): *"Snowplows push snow to the curb and the end of
  driveways. **Removing snow from the windrow is the property owner's responsibility.**"* and, in the
  FAQ, *"**The Town does not clear driveways.**"* Plowing thresholds are published (local roads at
  10 cm, secondary at 8 cm, sidewalks at 2.5 cm within 24 hours).
- **This is why the $150 grant exists** — EG is the "buy it yourself, we'll help pay" shape. Stating
  "your town clears the windrow" would be wrong here and right in Vaughan and Richmond Hill.

---

## GEORGINA

### ⭐ Windrow Snow Clearing Program — Town of Georgina (found in a COLLAPSED ACCORDION)
- **What it is:** the Town clears the plow windrow across the end of the driveway, free, for households
  where nobody can shovel. Application-based, annual re-registration.
- **Who runs it:** Town of Georgina, Operations / Service Georgina — municipal (lower-tier).
- **Catchment, quoted:** *"available to residents of Georgina who require assistance in clearing their
  snow windrow and who meet the requirements below."*
- **⭐ Disability hook — QUOTED IN FULL, and the structure is the important part:**
  *"**Households are eligible if each person over the age of 12 meets one of the following
  requirements:** 65 years of age or older, **or** Under 65 years of age and have a formal doctor's
  note or **Functional Abilities Form (FAF)** identifying they are unable to shovel snow. Applicants
  must reapply every year to receive the service."*
  ⚠ **This is a WHOLE-HOUSEHOLD test, not an individual one.** A disabled parent living with a
  healthy 13-year-old is **not eligible**. Every single York windrow program we have now seen with an
  application gate uses this "no able-bodied person in the household" shape (Georgina and
  Whitchurch-Stouffville explicitly) — and a caregiver would never guess it. This is the single most
  important operational fact in this class.
  ⚠ Note also the under-65 door is **functional** ("unable to shovel snow"), not diagnostic — no
  ODSP receipt, no DTC. A **Functional Abilities Form** is named as an accepted document.
- **Ages:** whole household; every member **over 12** must qualify. Under-65 route explicit.
- **Cost:** none published (no fee named anywhere on the page).
- **Cap:** **none published** — unlike Newmarket (100 households) or East Gwillimbury (75 grants).
- **Service level, quoted:** *"After a minimum 7.5-centimetre (three-inch) snowfall event"*, *"Within
  24 hours after the snow plowing of roads and sidewalks are completed"*, and the exclusions:
  *"the service does not include clearing the snow from the private walkways to a residence, the
  driveway or the snow windrow left by the sidewalk plow."* Season: *"Annually in parallel with the
  winter season, typically Nov. 15 - March 15."*
- **How to apply:** *"contact Service Georgina to apply at 905-476-4301, ext. 3001 or
  info@georgina.ca."* ⏰ **Status today (2026-08-19), quoted:** *"The application for the 2025/2026
  windrow program is closed for the season… We encourage you to check back in the fall to apply for
  the next program year."* — i.e. the 2026/27 window has NOT opened yet. A caregiver reading this in
  August must diarise the fall.
- **URLs:** `https://www.georgina.ca/living-here/roads-and-sidewalks/winter-maintenance-and-snow-removal` — **LOADED-OK** (HTTP 200, 88,670 bytes). Child: `https://georgina.ca/snow#FAQ` (same page anchor). `https://www.georgina.ca/sites/default/files/2023-12/Winter%20Control%20Guide%202023%20-%20accessible.pdf` — linked, not loaded.
- ⚠ **METHOD NOTE — this is a collapsed-accordion find.** The program is **not visible** in a normal
  extraction of the page: a `main`-style extract of the first 9,000 characters returns snowplow naming
  contests and mailbox-damage policy and never reaches it. It surfaced only by regexing the **whole
  rendered `textContent`** for `windrow` (12 hits) and reading the accordion bodies. The page's own FAQ
  confirms it: *"Does the Town clear windrows? Georgina offers a Windrow Snow Clearing Program for
  eligible residents, clearing the end of residential driveways after plowing. This program requires
  annual registration."* **Two finders and the orchestrator all missed this.**
- **Contact:** Service Georgina **905-476-4301 ext. 3001** / 705-437-2210 · info@georgina.ca · 26557 Civic Centre Rd, Keswick ON L4P 3G1 — from the page header block.
- **Currency evidence:** the page names the **2025/2026** season explicitly and carries a live
  "closed for the season / check back in the fall" status message.
- **Confidence:** HIGH.
- **Shape:** **PROGRAM (application-gated Town service, free).**
- **New?** NOT carried; in no finder file. Fills `snow_or_yard_assistance` for Georgina.

### Property Tax Deferral — Town of Georgina delivery, and it publishes NO DEADLINE
- **What it is:** Georgina's delivery of the York Region low-income-disability tax deferral.
- **Disability hook — QUOTED from the application form itself:** *"I qualify as a 'low-income disabled
  person' and have attached the following documentation: **Ontario Disability Support Program (ODSP);
  or Social Assistance Reform act; or Guaranteed Annual Income Supplement (GAIN); or Most recent
  income tax assessment notice and documentation verifying one of the above**"*, plus the income test:
  *"For a single person – income tax assessment notice showing income of **$23,000 or less**; or For a
  family of two or more – income tax assessment notice showing income of **$40,000 or less**."*
- **⚠ DEADLINE: NOT PUBLISHED.** Neither the Tax Rebate and Incentive Programs page nor the fillable
  application PDF states any deadline. Compare East Gwillimbury, Whitchurch-Stouffville, Vaughan and
  Richmond Hill, all of which publish **September 30**. **Do not tell a Georgina family the deadline
  is Sept 30 on the strength of the other towns** — the Town does not say so. → PHONE.
- **How to apply:** the **"Application for property tax deferral seniors or low-income disabled
  persons"** (fillable PDF), mailed to Town of Georgina, 26557 Civic Centre Rd, Keswick ON L4P 3G1 or
  emailed to **revenue@georgina.ca**.
- **URLs:**
  - `https://www.georgina.ca/municipal-government/taxes/tax-rebate-and-incentive-programs` — **LOADED-OK** (HTTP 200, 50,235 bytes)
  - `https://www.georgina.ca/sites/default/files/2026-07/seniors-and-low-income-disabled-persons-tax-deferral-program_fillable.pdf` — **LOADED-OK** (HTTP 200, 187,205 bytes; text extracted with pypdf)
- **Contact:** revenue@georgina.ca; Town 905-476-4301 / 705-437-2210; info@georgina.ca.
- **Currency evidence:** the form's own path is dated **2026-07** (`/sites/default/files/2026-07/`) — a
  form republished last month. Strong currency.
- **Confidence:** HIGH on the criteria; HIGH that no deadline is published.
- **Shape:** **PROGRAM (lower-tier delivery), deadline PHONE.**

### VERIFIED ABSENCE — Georgina has NO assisted waste collection and NO medical waste exemption
- **METHOD (named):** the Town has no XML sitemap (`/sitemap.xml` → 404, `?page=1` → 404,
  `/sitemap_index.xml` → 404) but publishes an **HTML sitemap at `/sitemap`** (HTTP 200, 140,150
  bytes) — enumerated in full and every link grepped for
  `assist|waste|garbage|recycl|exempt|parking|tax|defer|rebate|snow|windrow|plow|librar|homebound|delivery|accessib|disab`.
  The entire waste tree is four pages: `waste-collection`, `waste-and-recycling/bag-tags`,
  `waste-and-recycling/collection-guidelines`, `waste-and-recycling/blue-box-program-changes`. **No
  assisted-collection or exemption page exists.** Then the collection-guidelines and bag-tags pages
  were fetched in full and keyword-scanned for `medical / disab / assist / exempt / incontinen /
  accessib` — **the only "exemption" published is a universal one**: *"**Bag Tag Exemption Week** — Take
  advantage of Bag Tag Exemption Week from May 19 to May 22. Georgina residents can put out up to five
  untagged bags, items or containers for collection."* Four days a year, for everyone, unrelated to
  disability.
- **Shape:** **ABSENCE (published-offer absence, sitemap-complete).** → PHONE for an unpublished accommodation.

### VERIFIED ABSENCE — Georgina grants NO municipal accessible-parking privilege
- **METHOD (named):** `https://www.georgina.ca/living-here/parking` fetched in full (HTTP 200, 59,472
  bytes) and keyword-scanned. The **only** disability content is enforcement, quoted: *"Public parking
  areas are required to provide designated accessible parking spaces to allow people with disabilities
  to have close access to their destination and also allow more space to maneuver wheelchair and
  equipment. **Only vehicles displaying a valid accessible parking permit are allowed to park in these
  spaces. The fine for this parking infraction is $300.**"* There is **no exemption from the three-hour
  limit, no exemption from the Nov 15–Apr 15 2 a.m.–7 a.m. overnight ban, and no municipal permit** —
  the opposite of Richmond Hill and East Gwillimbury.
- **The binding fact for a caregiver, quoted from the winter page:** *"As per the Town's Traffic and
  Parking Bylaw, parking is not permitted on most Town streets from **2 a.m. to 7 a.m., Nov. 15 to
  April 15**."* An APP does not lift it in Georgina.
- **Shape:** **ABSENCE (privileges), with an enforcement-only accessible-space regime.**

---

## WHITCHURCH-STOUFFVILLE

### ⭐ Windrow Clearing Service — Town of Whitchurch-Stouffville (FREE, and the eligibility is a household test)
- **What it is:** the Town clears one car-width of the plow windrow at the end of the driveway, at no
  cost, for qualifying households. Application-based, annual.
- **Who runs it:** Town of Whitchurch-Stouffville, Engineering & Public Works — municipal (lower-tier).
- **Catchment:** Town of Whitchurch-Stouffville residential driveways (the Town's own winter-roads tree).
- **⭐ Disability hook — QUOTED IN FULL:** *"The Town provides a windrow snow clearing service to
  **seniors and physically challenged residents where there is no able-bodied person living in the
  household** at no cost. The snow windrow is the snow bank left across your driveway by the
  snowplow."*
  ⚠ Two gates in one sentence: **"physically challenged"** (a physical-disability gate, like East
  Gwillimbury's — not a developmental or mental-health one on its face) **and** the whole-household
  "no able-bodied person" test, matching Georgina's. **Neither is inferable from the program's name.**
  ⚠ NO-ELIGIBILITY-PROSE on *how* "physically challenged" is proved — no form, doctor's note or
  documentation requirement is published. → PHONE.
- **Ages:** not stated; the "physically challenged" limb is age-open (in-population for 0–65).
- **Cost:** **"at no cost"** — free.
- **Cap:** none published.
- **Service level, quoted:** *"Windrow clearing may take place **up to 12 hours after the road snow
  clearing ends**"*; *"The center portion (**one car width**) of the windrow will be cleared at the end
  of the driveway"*; excludes *"the clearing of the remainder of the snow from private approaches to
  residence or driveways or the windrow left by the sidewalk plow."* Conditions on the household:
  obstructions on Town property must be removed and *"The house number must be visible and
  illuminated."*
- **How to apply:** an annual application. ⏰ **Status today (2026-08-19), quoted twice on the page:**
  *"The application deadline for the Windrow Program for the 2025–2026 season has now closed. We
  encourage you to check back in the fall to apply for the next program year."* The application route
  itself is not published while the window is shut → Customer Service.
- **URLs:**
  - `https://www.townofws.ca/live/roads-parking-and-traffic/winter-roads/windrow-clearing/` — **LOADED-OK** (HTTP 200, 101,389 bytes)
  - parent `https://www.townofws.ca/live/roads-parking-and-traffic/` — **LOADED-OK**
  - ⚠ `https://www.townofws.ca/living-here/roads-and-sidewalks/snow-removal/` — **404** (a guessed path; the live tree is `/live/roads-parking-and-traffic/winter-roads/…`)
- **Contact:** customer.service@townofws.ca · **(905) 640-1900** · Town Hall, 111 Sandiford Drive, Stouffville ON L4A 0Z8 — from the page footer block.
- **Currency evidence:** the page names the **2025–2026 season** and carries a live seasonal status.
- **Confidence:** HIGH on the offer; MEDIUM on the application mechanics (unpublished out of season).
- **Shape:** **PROGRAM (application-gated Town service, free).**
- **New?** NOT carried; in no finder file. Fills `snow_or_yard_assistance` for Whitchurch-Stouffville.

### ⭐ Property Tax Deferral — Whitchurch-Stouffville delivery — the fullest published eligibility in York, and it carries a stream we do not
- **What it is:** the Town's delivery of the York Region deferral, published with **three streams**.
- **Catchment, quoted:** *"if you own a principal residence **in York Region**"* (the Town restates the
  regional catchment, not a municipal one).
- **⭐ Disability hook — QUOTED (a THREE-part conjunctive test, stricter than any other town's):**
  *"To be eligible for a **full** deferral of the tax increase, you must be either: A senior over 65
  years old; **or Disabled, as defined by the Ontario Disability Support Program Act, 1997, receiving
  benefits under the Ontario Disability Support Program, (ODSP) or the Guaranteed Annual Income System
  for the disabled (GAINS) and be eligible to claim a disability amount as defined in the Income Tax
  Act**."*
  ⚠ Note this town requires **ODSP/GAINS receipt AND DTC eligibility** — our carried row states only
  the DTC test, and East Gwillimbury/Georgina state only the receipt test. Three different published
  formulations of the same regional by-law. See the corrections file.
- **⭐ THE UNCARRIED STREAM — a partial deferral for ages 55–64, quoted:** *"To be eligible for a
  **partial** deferral, you must: **Be 55 to 64 years old and receiving a property tax increase of
  more than $100 in a reassessment year**; Have an annual gross household income of $23,000 or less if
  single, or $40,000 or less in the case of a family of two or more persons; Be the owner of the
  property on January 1 of the taxation year."* Our row has **no 55–64 stream at all**, and this is
  squarely in the under-65 population V1 serves.
- **Repayment, quoted:** *"All deferred taxes must be repaid in full upon the sale or transfer of title
  to the property. Repayment is not required if the transfer of the property is being made to a spouse."*
- **DEADLINE, quoted:** *"We must receive your application **no later than September 30** of the
  taxation year for which you are requesting a property tax deferral."*
- **How to apply, quoted:** *"complete and submit the **Property Tax Deferral Application Form for
  Seniors and Low-Income Persons with Disabilities** to us at **revenue@townofws.ca**."*
- **Also on the page — a route we should NOT confuse with this one:** *"Senior Homeowners' Property Tax
  Grant — The Province of Ontario has a grant program to help eligible low income seniors"* (provincial,
  seniors-only, out of V1 population).
- **URLs:** `https://www.townofws.ca/live/property-taxes/tax-appeals-rebates-and-grants/` — **LOADED-OK** (HTTP 200, 108,377 bytes). Parent `https://www.townofws.ca/live/property-taxes/` — **LOADED-OK**.
- **Contact, quoted:** *"please contact us by phone at **905-640-1900 ext 2462 or 2240**, or by email at **tax@townofws.ca**"*; applications to **revenue@townofws.ca**.
- **Currency evidence:** the parent property-taxes page publishes a live instalment due date of
  **September 18, 2026**; the Town's next Council meeting is listed as Nov 18, 2026 — the site is current.
- **Confidence:** HIGH.
- **Shape:** **PROGRAM (lower-tier delivery).**

### VERIFIED ABSENCE — Whitchurch-Stouffville has NO assisted waste collection and NO medical waste exemption
- **METHOD (named):** the Town has no XML sitemap (`/sitemap.xml` → **301 to `/sitemap/`**, which is
  JS-rendered and yields zero links to a fetcher). Worked around by **harvesting the mega-nav link set
  from a rendered page** (167 `href`s) and then walking the waste tree's own child list from the
  section index — **11 waste pages enumerated**, none of them an assistance or exemption page. The
  bag-limit page was then read in full (HTTP 200, 105,921 bytes): *"we will pick up a maximum of
  **three** garbage bags or containers… If you have more than three bags or containers, you need to
  buy a garbage sticker. There is a limit of **six (6)** bags per collection"*; *"Garbage bag tags cost
  **$3.00** (tax included) per bag."* **No medical, incontinence, disability or hardship exemption.**
- **Consequence for a caregiver:** a Stouffville family with medical waste is **capped at six bags** —
  a hard ceiling no amount of money lifts — and pays $3.00 each above three.
- **Shape:** **ABSENCE (published-offer absence).** → PHONE.

### VERIFIED ABSENCE — Whitchurch-Stouffville grants NO municipal accessible-parking privilege
- **METHOD (named):** `https://www.townofws.ca/live/roads-parking-and-traffic/parking/parking-permits/`
  fetched in full (HTTP 200, 111,044 bytes). The Town's complete permit offer is general, quoted:
  *"As a Stouffville resident, you can get a on-street parking permit **12 times per year** if you need
  to park on a street for longer than three hours or for overnight guests"*, plus paid lot permits.
  **No accessible-parking permit holder exemption of any kind is published**, and the winter carve-out
  is absolute: *"You cannot park on the street during winter road maintenance activities, such as snow
  clearing or road salting. If you order an on-street parking permit during winter road maintenance
  activities, the permit will be void."*
- **Shape:** **ABSENCE (privileges).**

---

## CLASS 2 — LIBRARY HOME DELIVERY + CELA (three library systems established)

### Home Library Service + CELA registration — East Gwillimbury Public Library
- **What it is:** monthly delivery of library materials to the home, plus CELA registration for
  accessible-format books.
- **Who runs it:** East Gwillimbury Public Library — municipal library board.
- **Catchment, quoted:** *"available to anyone who lives in East Gwillimbury and has registered for a
  Library Card."*
- **Disability hook — QUOTED (two different gates on two pages, and they are NOT the same):**
  - Home Library Service page (**deliberately broad, no disability gate**): *"Do you struggle to get to
    the library due to **any sort of limitation**? … a convenient solution for busy families, shift
    workers, or anyone who may have difficulty making a trip to the Library."*
  - Accessibility page, CELA (**an explicit print-disability gate**): *"Print alternatives through
    **Centre for Equitable Library Access (CELA)**, which includes books, magazines, newspapers and
    described videos in formats for people with print disabilities. **Anyone who has a visual,
    physical, or learning disability that affects their ability to read print can sign up for this
    service.** CELA collections use a 'Daisy Reader' device."*
- **Ages:** none published — age-open.
- **Cost:** free with a library card; *"Items will be brought to your home or residence and given a
  **slightly longer loaning period**."*
- **How to apply, quoted:** *"To register, **call our Holland Landing Branch at 905 836-6492**, or
  complete the online registration form."* CELA has its own "Sign up for CELA" link.
- **URLs:** `https://www.egpl.ca/services/home-library-service` — **LOADED-OK** (HTTP 200, 125,676 bytes) · `https://www.egpl.ca/services/accessibility` — **LOADED-OK** (HTTP 200, 127,958 bytes) · `https://www.egpl.ca/services/home-library-service/home-library-service-application` — enumerated from the sitemap, not loaded · `https://www.egpl.ca/services/outreach-services` — enumerated, not loaded.
- **Contact:** Holland Landing Branch **905-836-6492**; two branches (Holland Landing, Mount Albert), both single-floor and wheelchair accessible per the accessibility page.
- **Currency evidence:** live registration form; the Town's snow-grant page independently names *"both library branches"* as a current form-pickup point.
- **Confidence:** HIGH. **Shape: PROGRAM.** **New?** Not carried.

### Visiting Library Service (VLS) + CELA — Georgina Public Library
- **What it is:** volunteer-driven delivery of library materials to Georgina residents who cannot get
  to a branch, every 2–4 weeks.
- **Who runs it:** Georgina Public Library (municipal board) with volunteer drivers; the volunteer
  Vulnerable Sector Check fee is reimbursed by **Friends of the Library**.
- **Catchment, quoted:** *"Library materials are made available to **Georgina residents** who are
  unable to access our locations."*
- **⭐ Disability hook — QUOTED:** *"Georgina Public Library offers a visiting library service (VLS) to
  members of our local community who are **unable to visit the library in person for an extended
  period due to disability, illness, or surgery**."* Explicit, age-open, and NOT seniors-gated.
- **Cost:** free. *"There are **no fines charged** for books, audio books, or music CDs"*, and
  *"Volunteers and VLS patrons will **not be held responsible for lost materials**."*
- **⚠ Named limits, quoted (these are the eligibility-prose-not-the-title facts):** *"VLS volunteers
  are **not authorized to transport VLS patrons** to our branches"*; *"Because magazines can be
  difficult to keep track of, we are **unable to lend magazines to VLS patrons living in nursing
  homes**"*; *"**Items with a one-week borrowing period cannot be borrowed**"*; items may not be
  renewed if on hold. Staff-selected materials stretch the cycle to 3–4 weeks.
- **How to apply, quoted:** *"please **call any of our branches** or **email us**."*
- **CELA, quoted with its own step-by-step:** *"**CELA - Centre for Equitable Library Access** (for
  visual, physical, or comprehension disabilities). Ask for details at your library, or sign yourself
  up on the CELA website: Type in the name of your community: **Keswick, Sutton or Pefferlaw**. Click
  on the name of your community (will be shown as **Georgina Public Libraries**). Type in your
  14-digit library card number."* ⚠ The community name to type is a branch town, not "Georgina" — a
  concrete self-serve step a family would otherwise fail at.
- **Also published:** magnifying sheets, carry baskets, large print, talking books on CD, accessible
  computer workstations and **walkers** at the Keswick, Discovery and **Peter Gzowski (Sutton)** branches.
- **URLs:** `https://www.georginalibrary.ca/services/library-services/visiting-library-service/` — **LOADED-OK** (HTTP 200, 68,948 bytes) · `https://www.georginalibrary.ca/services/library-services/accessibility/` — **LOADED-OK** (HTTP 200, 66,153 bytes) · `…/accessibility/accessible-computers/` — enumerated from sitemap, not loaded.
- **Contact:** Georgina Public Library, 90 Wexford Drive, Keswick ON L4P 3P7 · **905-476-5762** · eServices@georgina.ca.
- **Currency evidence:** live volunteer-recruitment terms (VSC through York Regional Police, AODA training, one-year commitment) — an operating, staffed service, not a legacy page.
- **Confidence:** HIGH. **Shape: PROGRAM.** **New?** Not carried.

### CELA and assistive technology — Whitchurch-Stouffville Public Library — ⚠ but NO home delivery
- **What it is:** the Library's accessible-materials and adaptive-technology offer.
- **Disability hook — QUOTED:** *"Through a variety of innovative technology, the Library's collection
  of books and resources are accessible for Library members who are **visually impaired, or struggle
  with reading or language**."*
- **What is published:** *"**CELA audiobooks (from the Centre for Equitable Library Access)**, Large
  Print books, **Braille books**, eBooks, eMagazines, eAudiobooks"*; **ZoomText** (*"enlarges everything
  on the computer screen up to 36 times"*), **JAWS**, **Kurzweil 1000 and 3000** (*"scan the text …
  and the software will convert it into speech and read it aloud"*), UserWay on the website.
  Service animals: *"Guide dogs and other service animals are welcome at Stouffville Library except
  where excluded by law."*
- **Alternate formats on request, quoted:** *"Stouffville Library is committed to providing accessible
  formats and communication supports for **all Library-created documents upon request** … Email:
  explore@wsplibrary.ca Phone: 905-642-7323 … within a reasonable timeframe."*
- **⚠ VERIFIED ABSENCE — WSPL publishes NO home/homebound/visiting delivery service.**
  **METHOD (named):** the Library's Yoast sitemap index was fetched (HTTP 200, 4,678 bytes), **all 29
  child sitemaps walked, and all 97 page URLs enumerated** and grepped for
  `home|deliver|bound|outreach|visit|senior|shut|door|mobile|book`. The only hits are unrelated
  (`/lendery/home-garden-equipment/`, `/childrens-homework-help/`, `/audiobooks/`, dev leftovers
  `/home-page-test-1/` and `/homepage_old/`). **There is no home-delivery page on the site.**
  This is a real gap for a Stouffville family and the opposite of EG's and Georgina's answer.
- **URLs:** `https://wsplibrary.ca/accessibility/` — **LOADED-OK** (HTTP 200, 303,995 bytes) · `https://wsplibrary.ca/sitemap.xml` + 29 children — **LOADED-OK**.
- **Contact:** explore@wsplibrary.ca · **905-642-7323**.
- **Confidence:** HIGH on both the offer and the delivery absence. **Shape: PROGRAM (CELA/AT) + ABSENCE (home delivery).**

---

## THE REMAINING CELLS I FILLED OUTSIDE MY THREE MUNICIPALITIES

### Property Tax Deferral — Town of Newmarket delivery (the cell was open)
- **Disability hook — QUOTED:** *"To be eligible a tax deferral, the property owner must be a senior
  citizen who is at least 65 years of age **or a low-income disabled person** (as determined below)."*
  [sic — the Town's own dropped "for"]
- **DEADLINE, quoted:** *"Seniors and disabled persons must apply annually for the tax deferral by
  **September 30** of each taxation year for which a deferral is requested."*
- **Ceiling, quoted:** *"The cumulative amount of the deferred and outstanding taxes cannot exceed
  **75% of the assessed value** of the property"*; repayable on disposition/transfer except to a spouse.
- **How to apply, quoted:** *"Complete the **Application for Property Tax Deferral**, email it to
  **taxes@newmarket.ca** or **fax it to 905-953-5150**."*
- **Also on the page — the s.357/358 hardship route, quoted:** *"**Persons experiencing sickness and or
  extreme poverty** (should be e-filed with the Assessment Review Board (ARB) and a copy submitted to
  the Town… **Medical and/or financial information must be disclosed** to the Town and to the ARB)."*
  Deadline: *"An application under S.357 must be submitted no later then the last day of February of
  the year following."* ⚠ This is a **separate, sickness-triggered tax-cancellation route with an ARB
  hearing** that no York town but Newmarket spells out — and it is a genuinely different remedy from
  the deferral.
- **URLs:** `https://www.newmarket.ca/resident-services/property-taxes/property-tax-rebates` — **LOADED-OK** (HTTP 200, 151,593 bytes; found by enumerating `newmarket.ca/sitemap.xml`, HTTP 200, 237,756 bytes). ⚠ Content sits in **collapsed "Open all" accordions** — a `main`-scoped extractor misses it.
- **Contact:** **905-953-5300 ext. 2140** / 905-895-5193 · taxes@newmarket.ca · fax 905-953-5150.
- **Confidence:** HIGH. **Shape: PROGRAM.**

### VERIFIED ABSENCE — Richmond Hill has NO assisted waste collection and NO medical waste exemption
- **METHOD (named):** `richmondhill.ca/sitemap.xml` fetched (HTTP 200, 105,044 bytes) and enumerated —
  the whole waste tree is 12 pages, **none an assisted-collection or exemption page**. Then
  `Garbage-and-Recycling-at-Your-Home.aspx` (HTTP 200, 162,186 bytes) and `Garbage-Tags-and-Bins.aspx`
  (HTTP 200, 138,724 bytes) were read in full and scanned for
  `unable / assisted collection / special needs / mobility / physical / medical / disab / exempt` —
  **zero relevant hits** (the single `unable` is about separating a two-piece toilet).
- **The only extra-capacity relief is universal and calendar-based, quoted:** *"**2026 Spring Double-Up
  Days** — Blue zone: March 17-20; Yellow zone: March 24-27. **2026 Fall Double-Up Days** — Blue zone:
  September 15-18; Yellow zone: September 22-25"* — extra items *"without purchasing garbage tags"*,
  for everyone, four windows a year. Same shape as Georgina's Bag Tag Exemption Week.
- **Shape: ABSENCE.** → PHONE (905-771-8800 / access@richmondhill.ca).

### RESOLVED — the pool's open Richmond Hill snow contradiction (Y077 vs Y064)
The pool kept two unreconciled readings: finder 01 said Richmond Hill's windrow clearing is universal
with no application, while finder 02's index carried a "Richmond Hill snow-removal-assistance" record,
and the pool warned *"the two are probably different services … but that has not been checked."*
**They are the same service.** `211central.ca/record/92218676/` — **LOADED-OK** — reads:
*"Windrow clearing service for residents"*, removal *"13 hours after snowfall ends"*, **Eligibility:
"Residents of Richmond Hill"**, **Fees: None**, and the application field is an **opt-OUT**:
*"Submit an online opt-out request form at the City of Richmond Hill website if you wish to decline
service before November 15 each winter season."* Website field: the same
`richmondhill.ca/en/living-here/windrow-clearing-program.aspx` finder 01 loaded. Last Updated
**November 11, 2025**. Contact 905-771-8800, 225 East Beaver Creek Rd.
**Do not build two rows.** Richmond Hill is the UNIVERSAL/opt-out shape, exactly like Vaughan.

---

# AXIS A7 — CICE AT SENECA: SETTLED AS A VERIFIED ABSENCE

**Question:** does Seneca Polytechnic's King Campus (King Township, York Region) host a CICE-type
inclusive post-secondary program for students with developmental disabilities?

**ANSWER: NO — and no CICE program is delivered anywhere in York Region.**

**METHOD (named, three legs, no leg is a fetch-only null):**
1. **Seneca's own full AEM sitemap enumerated** — `senecapolytechnic.ca/robots.txt` names three
   sitemaps; `https://www.senecapolytechnic.ca/aem.sitemap.xml` was fetched (**HTTP 200, 512,212
   bytes, 3,645 URLs**) and every `<loc>` grepped for `cice|community-integration|integration|disab|
   accessib|inclusive`. **ZERO hits for `cice` or `community-integration`.** The only matches are
   policy pages (`accessible-learning-services-policy`, `inclusion-policy`), an EDI fund, and one
   unrelated Azure-AI news release.
2. **The King Campus program list read directly** —
   `https://www.senecapolytechnic.ca/programs/bycampus/king.html` — **LOADED-OK** (HTTP 200, 33,987
   bytes; this page IS server-rendered, unlike `/programs.html`, which is JS-only and returns 604 KB
   of chrome with no program names — a trap). Its complete list of **28 programs** at King is:
   Advanced Investigations & Enforcement · Behavioural Sciences · Child & Youth Care · Early Childhood
   Education · Environmental Landscape Management · Fitness & Health Promotion · Hon. B. Behavioural
   Psychology · Hon. B. Child Development · Hon. B. Crime & Intelligence Analysis · Hon. B. Health
   Administration · Hon. B. Mental Health and Addiction · Hon. B.Sc. Nursing (×3 streams) ·
   Hon. B. Therapeutic Recreation · Infant & Early Child Mental Health · Mental Health Intervention ·
   OTA/PTA · Personal Support Worker · Police Foundations · Practical Nursing · Pre-Health Sciences ·
   Social Service Worker (×3) · Veterinary Assistant · Veterinary Technician · Workplace Safety &
   Prevention. **No CICE, and no inclusive-education program for students with developmental
   disabilities.** The page confirms the campus is in York: *"Located on 282 hectares of woods, lake
   and fields **in York Region**, King Campus is about 40 minutes north of Toronto."*
3. **No other college campus in York Region delivers it.** Seneca is the only college with campuses in
   York (King Campus in King Township; the Markham site is the **"Markham – Seneca International
   Academy"**, an international-student campus, and it too appears on Seneca's campus list with no
   CICE). A WebSearch enumeration of Ontario CICE deliverers (query with "Ontario" appended) returns
   **Humber · Durham · Georgian (Barrie/Owen Sound) · Centennial · George Brown · Mohawk · St. Lawrence
   · Sault · Confederation · St. Clair** — **every one of them outside York Region**. The nearest to a
   York family are Humber (Toronto/Etobicoke), Centennial and George Brown (Toronto), Durham (Oshawa)
   and Georgian (Barrie).
- ⚠ **Blocked and noted:** `humber.ca/explore-programs/…/cice` returns **403 (CloudFront)** to both
  WebFetch and `r.jina.ai` — an r.jina.ai 200 carrying only the CloudFront 403 body, which per the
  standing rule is a BLOCKED fetch, not a thin page. Humber's CICE eligibility prose was therefore
  **not** transcribed and I do not assert it. If the row build wants it, try
  `healthsciences.humber.ca/programs/cice-ontario-college-certificate.html` or a browser lane.
- **Confidence:** HIGH on the Seneca absence (the college's own sitemap + the campus's own program
  list). MEDIUM-HIGH on "no CICE anywhere in York Region" — established from the college-list side
  rather than by walking every Ontario college's campus roster.
- **Shape: ABSENCE — and it is a real answer.** A York family whose young adult wants inclusive
  post-secondary must travel out of region. That is worth carrying as routing knowledge (Seneca sits
  *in* King Township and a family will reasonably assume it is the local door — it is not).
