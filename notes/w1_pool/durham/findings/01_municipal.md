# Durham — modality `01_municipal` — FINDINGS

Eight lower-tier municipalities of the Regional Municipality of Durham, swept **separately**:
Ajax · Brock · Clarington · Oshawa · Pickering · Scugog · Uxbridge · Whitby.
Sweep date **2026-08-21**. Parent agent model: **Opus (claude-opus-5)**.
Sub-agents: 2, one level deep, both **Opus (claude-opus-5)**, both declared in the hunt record.

_Written early and re-saved as the sweep proceeds, per the finder brief._

Extraction method for every block below: `curl --compressed` with full browser headers, body
passed through a local HTML→text extractor and **read as prose**. A status code alone was never
treated as verification.

---

## WHITBY (Town, lower tier)

### Whitby Access Program (recreation fee assistance)
- **What it is:** Town-run recreation fee subsidy giving low-income Whitby residents either 100% or 50% coverage of Town recreation program and membership fees.
- **Who runs it:** Town of Whitby, Community Services — **municipal**.
- **Which municipality:** Whitby only.
- **Catchment:** "To be eligible for the Access Program, you must be a Whitby resident and living within 25% of the low income cut-offs as set by the Government of Canada."
- **Disability hook:** income-based **with an explicit disability-income route** — accepted proof of family income includes the "Most current Government Social Assistance statement through Ontario Works **or Ontario Disability Support Program** listing eligible family members." An ODSP statement is a direct proof route, so an ODSP household qualifies on its statement rather than on a Notice of Assessment.
- **Ages:** all ages, with age-banded caps (see value).
- **Cost / value:** **two tiers, 100% or 50% coverage**, by household size (published table, "Values are updated each year in February"):

  | family size | max income — 100% coverage | max income — 50% coverage |
  |---|---|---|
  | 1 | $27,478 | $34,348 |
  | 2 | $34,206 | $42,758 |
  | 3 | $42,053 | $52,566 |
  | 4 | $51,058 | $63,823 |
  | 5 | $57,908 | $72,385 |
  | 6 | $65,313 | $81,641 |
  | 7 or more | $72,715 | $90,894 |

  Benefit caps, quoted from the page's summary of **Recreation Fee Assistance Policy MS-410**:
  "You can register children ages 0 to 14 in one program or membership per child, per session, up
  to a maximum of **$125 per fall, winter or spring session, and $225 per summer session**." ·
  "You can register participants ages 14 and up for one program or membership per person, per
  session, up to a maximum of **$150 per session**." · "Participants ages 55 and up will have the
  **55+ Recreation Services Membership included** when approved for our Access Program."
- **How to apply:** online Access Program Application, with proof of total family income (most current NOA, **or** an OW/ODSP statement) plus **two** proofs of a Whitby address; a Canada Child Benefit statement is additionally required for any child under 18 listed.
- **URLs:** parent `https://www.whitby.ca/explore-and-enjoy/parks-and-recreation/register-for-a-recreation-program/` — **LOADED-OK** (in sitemap) · child `https://www.whitby.ca/explore-and-enjoy/parks-and-recreation/register-for-a-recreation-program/subsidized-programs/` — **LOADED-OK** (200, 114,688 bytes, full prose read) · policy `https://www.whitby.ca/media-manager/media-pages/policies/municipal-services/ms-410-recreation-fee-assistance-policy/` — in sitemap.
- **Contact:** 905-655-2010; Town of Whitby, 575 Rossland Road East, Whitby, ON L1N 2M8; service@whitby.ca — all from the subsidized-programs page and its footer.
- **Currency evidence:** the page states "**2025 Notice of Assessment will be required as of May 1, 2026**" — a forward-dated, current-cycle instruction, and the income table is the 2026 set.
- **Cross-reference the page itself makes:** "If you receive Ontario Works, speak to your caseworker to request a **Region of Durham Recreation Program Card**. The cards grant access to the same programs and memberships included with our Access Program." Also names the **AAARD** (Advancing Access to Affordable Recreation in Durham) Committee.
- **Confidence:** **high** — full first-party table, policy number, and a dated current-cycle instruction.
- **Modality + provenance:** `01_municipal`; whitby.ca sitemap.xml (847 URLs) → direct fetch.

### Whitby Inclusion Services  ⭐ substantially richer than the Phase A summary
- **What it is:** a free two-year Town membership that unlocks 1:1 and small-group support inside Whitby recreation programs and summer camps, plus discounted individualized swimming lessons.
- **Who runs it:** Town of Whitby — **municipal**.
- **Which municipality:** Whitby only.
- **Catchment:** "eligible only for Whitby residents."
- **Disability hook (quoted):** "You can apply for a **free Inclusion Services membership** with the Town of Whitby. Valid for **two years** and eligible only for Whitby residents, the membership allows you to register for **program support, camp support and discounted rates for aquatics lessons**." The service content is unambiguously disability support: "One-on-one support for children who require a high level of support to have a successful camp experience"; staff "look after specific needs, such as: Feeding needs · Changing and dressing for activities · **Toileting and changing diapers** · Helping in **transfers and mobility**"; "Providing **sensory rooms** at some camps to give participants a safe space to calm down or decompress when they are feeling overwhelmed"; "Using alternative equipment and tools for children with fears, fixations and limited attention spans"; "Providing **visual schedules** to help participants with their daily routines."
- **⚠ SUPPORT-PERSON FREE ADMISSION — Whitby DOES publish one, contrary to the Phase A gap list:** under *Outside support workers* the page states a family may send their child with their own worker, and **"The worker is admitted to the program free of charge."** Conditions: an Outside Support Worker Release Form submitted to the coordinator before the program starts; the worker's **criminal reference check AND vulnerable sector check** submitted beforehand; the Town released from liability. This is a published attendant-free-admission provision for *registered programs* — it is **not** an Access 2 / drop-in-admission policy, and the drop-in question remains open for Whitby.
- **Ages:** children and youth for camp/aquatics support; the membership itself is not age-capped on the page. Placement rule: "For age based programs, we will work with you to evaluate each member's case and determine their program level when considering **chronological age and developmental age**."
- **Cost / value:** the **membership is free**; camp and program support is provided at no separately stated charge; private one-on-one and semi-private (1 instructor : 3 participants) swimming lessons are offered "**at a discounted rate**" — ⚠ **the discount amount is not published**.
- **Rationing / limits (a family must know these before planning):** "You can request **up to two weeks** of inclusion support for your child. Because of high demand, please contact the inclusion services coordinator early to secure your spot. If support is not available during the week you have requested, **you will be placed on a waiting list**." Exclusions: "We do **not** provide support for **Community Connection camps, Station Gallery camps, Playground Program and third-party camps**." The Town also reserves the right to refuse or withdraw a participant whose "needs cannot be safely met," who "poses a danger to themselves or others," or whose "medical, physical or behavioural condition is significantly different to what was disclosed."
- **Medication / EpiPen rules (operational, and they bind the family):** "Staff will **not administer needles or medication**"; staff hand medication to the child at the designated time; medication must arrive daily in the original prescription container; over-the-counter drugs need a doctor's note. Summer camp requires **two EpiPens** on day one — one with the child or counsellor in a waist pack, one locked in the camp office.
- **How to apply:** complete the Inclusion Services Participant Information Form; approval returns a receipt plus email or phone confirmation from the coordinator. For camps, "contact our inclusion services coordinator **before you register**." The page warns: "We recommend starting your membership process as soon as possible to ensure it is in place by registration day."
- **URLs:** `https://www.whitby.ca/explore-and-enjoy/parks-and-recreation/register-for-a-recreation-program/inclusion-services/` — **LOADED-OK** (200, 111,085 bytes, full prose read).
- **Contact:** "inclusion services coordinator" — ⚠ **no direct phone or email published on this page**; Town general line 905-430-4300 / service@whitby.ca; recreation subsidy line 905-655-2010.
- **Currency evidence:** live page inside the current site structure, linked from the current Register-for-a-Recreation-Program section menu; references the current summer camp programme.
- **Confidence:** **high** on existence, structure and the free-worker-admission line; **medium** on cost, because the aquatics discount rate is unpublished.
- **Modality + provenance:** `01_municipal`; whitby.ca sitemap → direct fetch.

### Whitby Snow and Windrow Clearing Services (seniors / persons with disabilities)
- **What it is:** a **free** Town service clearing the plow windrow at the foot of the driveway and the adjacent public sidewalk for eligible seniors and residents with disabilities.
- **Who runs it:** Town of Whitby, Public Works — **municipal**.
- **Which municipality:** Whitby only.
- **Catchment:** "an individual with disabilities who **resides in the Town of Whitby**."
- **Disability hook (quoted):** "If you are a senior (age 65 or over) **or an individual with disabilities** who resides in the Town of Whitby, we provide a free snow windrow clearing program." Eligibility: "you must **not have someone in the home under age 65 who can assist** with snow clearing, and be one either of of the following: 65 years or older, **Certified in writing by a medical doctor to be physically unable to clear snow**." ⚠ **Note the narrowing: "physically unable," certified by a medical doctor.** Unlike Pickering, Whitby does **not** name cognitive or developmental disability. A family whose care receiver has an intellectual or psychiatric disability may not qualify on the published wording — flag for the ledger.
- **Ages:** under-65 qualifies only via the doctor's certificate; 65+ qualifies on age. **In scope** because the disability stream is explicitly open to under-65s.
- **Cost / value:** **FREE.** Verbatim FAQ: "Are there any fees for the service? **There is no fee charged for this service.**" This is the only free seniors/disability snow service found in Durham.
- **What it covers, exactly:** "This service only covers snow clearing on the **Town-owned portion** of your property. Specifically, the ridge of snow left by the plow and any public sidewalks next to the property." Trigger thresholds: "Sidewalks will be cleared when there is at least **5cm/2"** of snowfall. Windrows will be cleared when there is at least **10cm/4"** of snowfall." Timing: "typically begin about **36 hours** after the snow has stopped falling." **No ice, no salt, no sand**: "clearing ice formation is the responsibility of the homeowner… Salt or sand is not provided." No customisation: "customized snow clearing cannot be offered."
- **Absence rule:** "This service is available to those residents who are **not away for more than 45 consecutive days between November 1 and April 15**."
- **Reassurance clause worth carrying:** "You will **not** be removed from the service list if you sometimes receive help."
- **How to apply:** register online for the Windrow program. **Window: "Eligible residents may apply for service beginning September 14, 2026. All applications must be submitted by November 1, 2026."**
- **URLs:** `https://www.whitby.ca/services-and-payments/parking-roads-and-transportation/snow-and-windrow-clearing-services/` — **LOADED-OK** (200, 118,630 bytes, full prose read). Sibling pages in sitemap: `/parking-roads-and-transportation/snow-clearing/` and `/town-hall/by-laws/sidewalk-snow-clearing/`.
- **Contact:** **Windrow Snow Clearing Program, 905-668-3437**, with an email link, published in the page's own contact block (distinct from the Town general line 905-430-4300).
- **Currency evidence:** **explicit 2026 dates in the application window** — Sept 14 2026 to Nov 1 2026. Strongest currency evidence in the Whitby set.
- **Confidence:** **high**.
- **Modality + provenance:** `01_municipal`; whitby.ca sitemap → direct fetch.

### Whitby Accessibility Improvement Grant (policy A-020) — ⚠ OUT OF SCOPE as a family row, recorded as routing knowledge
- **What it is:** a matching-dollars Town grant for making accessibility improvements to facilities, programs and services.
- **Disability hook / why it is out:** the grant is directed at organisations, not families — "Accessibility Improvement Grant funds are allocated in a fair and transparent manner to **Whitby non-profit groups, not-for-profit organizations, and small businesses**." No family-facing stream. Per the finder brief this is **routing knowledge, not a row** — but it is worth telling a family that runs or uses a small community group.
- **URLs:** `https://www.whitby.ca/media-manager/media-pages/policies/accessibility/a-020-accessibility-improvement-grant-policy/` — **LOADED-OK** (200, 70,388 bytes) · procedure `.../a-020-001-accessibility-improvement-grant-procedure/` — in sitemap, not yet loaded · the policy PDF itself is 183.17 KB, linked as a download.
- **Confidence:** **high** that it exists and **high** that it is organisation-facing.
- **Note for the orchestrator:** this grant did **not** appear anywhere in Phase A. It was found by enumerating Whitby's **policy library** out of the sitemap rather than its service pages — the policy library also yielded MS-410 (recreation fee assistance), the four A-0xx accessibility policies, and the `fees-for-services-and-activities-by-law`.


### Whitby Low Income Property Tax Rebate — persons with disabilities stream
- **What it is:** an annual Town **rebate** (not a deferral) against property tax for a low-income Whitby homeowner with a disability.
- **Who runs it:** Town of Whitby, Tax Department — **municipal** (the Region's own words: these rebate programs are "administered by local municipalities").
- **Which municipality:** Whitby only.
- **Catchment:** "Own and occupy a property in the Town of Whitby as your **principal residence**."
- **Disability hook (quoted, and it is a single bright-line test):** "If you're a homeowner in the Town of Whitby and you have a disability and low-income status, you may qualify…" Eligibility: "**Be a current recipient of the Ontario Disability Support Program (ODSP)**, backup is typically sent monthly, if you have any questions please call ODSP directly at **905.440.1030**." ⚠ **ODSP receipt is the ONLY published qualifying route** — a person with a disability on CPP-D, on private LTD, or with no benefit at all is not covered by the published wording.
- **Ages:** no age floor or ceiling stated — the disability stream is separate from the 65+/GIS seniors stream on the sibling page, so **an under-65 ODSP recipient qualifies**. In scope.
- **Cost / value:** ⚠ **the amount is NOT stated on the disability page.** Phase A records **$462.00** from Whitby by-law **#7856-22** (enacted under Municipal Act **s.365**), pro-rated if owned under 12 months. **Both sides recorded:** the by-law carries the figure; the page a resident actually lands on carries none. A family reading whitby.ca's disability tax page learns the programme exists but not what it is worth.
- **How to apply:** "Download or contact us for a copy of the **Application for Low Income Property Tax Rebate Program**. Please submit the application form **and a current statement from (ODSP) Ontario Disability Support Program** to prove that you qualify by email or send it to: Town of Whitby Tax Department, 575 Rossland Rd E, Whitby, ON L1N 2M8." Fax **905.686.7005**.
- **Deadline:** "Applications are due in our office by **December 31 each year** in order to qualify for that year. **Only one rebate will be awarded to each eligible tax roll number per year.**"
- **URLs:** `https://www.whitby.ca/services-and-payments/property-taxes/tax-rebate-and-relief-programs/low-income-homeowner-with-disabilities/` — **LOADED-OK** (200, 112,325 bytes) · parent `.../tax-rebate-and-relief-programs/` — **LOADED-OK** (200, 106,811 bytes) · sibling `.../low-income-seniors/` — **LOADED-OK** (200, 113,445 bytes).
- **Confidence:** **high** on eligibility, route and deadline; **medium** on the amount, because it is carried only in the by-law and not on the service page.
- **Modality + provenance:** `01_municipal`; whitby.ca sitemap → direct fetch.

### ⚠ Whitby tax DEFERRAL — a live contradiction between two whitby.ca pages, both sides quoted
This is a correction-shaped finding, so both sides are recorded per the finder brief.

- **The seniors page says the deferral is CLOSED.** `.../tax-rebate-and-relief-programs/low-income-seniors/`, verbatim: "**This program is currently closed and will re-open when the next Province wide re-assessment takes place with the Municipal Property Assessment Corporation.**" It then describes the programme in the future tense: "**When this program re-opens** Contact us for a copy of the Tax Deferral Application."
- **The disabilities page says nothing about closure and reads as open.** `.../tax-rebate-and-relief-programs/low-income-homeowner-with-disabilities/`, verbatim: "Contact us for a copy of the **Tax Deferrals Application** and complete it to defer a portion of your reassessment related property tax increase. Please submit the form and proof that you qualify by email or send it to: …" and "**If you participated in this program in the previous year, we'll send you the application forms the next July** to prove that you still qualify for the deferral." No closure notice appears anywhere on that page.
- **Consequence for a family, stated plainly:** a Whitby resident with a disability who lands on their own page is **not told the deferral is closed**; only the seniors page carries the closure. This is exactly the kind of stale-page divergence the sweep is meant to catch.
- **What both pages agree on (so it can be carried with confidence):**
  - It is a **deferral, not a rebate, and it is a LIEN**: "**This deferral is a lien on your property due and payable in full once you sell your house or transfer ownership.**" (appears on both pages)
  - Disability eligibility: "This program is also available to **low-income persons with a disability who are eligible for the Ontario Disability Support Program (ODSP)**." (seniors page) / "Be a current recipient of the Ontario Disability Support Program (ODSP)" (disabilities page)
  - Amount deferred: "eligible residential homeowners may be able to defer annual reassessment related tax increases, **in excess of five per cent or $100**, on their personal residence" (seniors page); "Deferral amount will be calculated on the portion of your tax increase related to reassessment that is **over $100**" (disabilities page)
  - "Application for this program must be made **annually** to ensure continued eligibility."
- **Confidence:** **high** that both texts say what is quoted (both pages loaded and read as prose). **Unresolved:** which one is current. Needs a phone call to 905-430-4300 before a row ships.

### Whitby Sickness or Extreme Poverty tax relief (Municipal Act s.357)
- **What it is:** a one-time or temporary cancellation/reduction of property taxes for a homeowner whose **sickness** or extreme poverty makes them unable to pay — decided by the **Assessment Review Board**, not by Council.
- **Who runs it:** Town of Whitby staff receive it; the **Assessment Review Board (ARB)** decides — **municipal intake, provincial tribunal decision**.
- **Which municipality:** Whitby only.
- **Disability hook (quoted):** "**Doctor's Statement**, providing detailed information demonstrating that your **sickness** is causing your inability to pay your property taxes." The suggested evidence list explicitly names disability income: "income statements from your employer **or any other sources of income (e.g. long term disability)**" and "**documentation related to the Ontario Disability Support Program, if applicable**" and "supporting documentation to show that you were unable to work because of sickness (e.g. from the **Workplace Safety and Insurance Board**)."
- **⚠ Why this matters and why it is genuinely separate from the ODSP rebate:** the rebate stream requires ODSP receipt. This route requires **neither GIS nor ODSP** — it is the door for a person with a disability who receives neither, which is a real and common gap.
- **Ages:** none stated.
- **Cost / value:** not a fixed amount — "The Board will decide if you are entitled to a **reduction or cancellation** of taxes and the adjustment amount."
- **Limits the family must know:** "This program is **not intended to assist applicants on an ongoing basis**, but rather it is intended to provide **one-time or temporary relief** due to financial hardship." Documentation is required "for **each adult** living in the household." You must attend the ARB hearing: "**If you do not attend, the ARB may dismiss your appeal.**" Hearings begin as a **teleconference**.
- **How to apply:** "Download or contact us for a copy of the **Sickness or Extreme Poverty Tax Refund Application**," submit by email or post to the Town. The page advises retaining proof of submission (a stamped copy, the sent email, or a Town acknowledgement letter).
- **Deadline:** "**All applications must be received by the last day of February** to make application for the **previous year**." ⚠ Note the retroactive framing — this is a claim about a year already finished, unlike the December 31 rebate deadline.
- **URLs:** `https://www.whitby.ca/services-and-payments/property-taxes/tax-rebate-and-relief-programs/sickness-or-extreme-poverty/` — **LOADED-OK** (200, 112,746 bytes) · by-law `https://www.whitby.ca/media-manager/media-pages/by-laws/cancellation-reduction-or-refund-of-property-taxes/` — in sitemap.
- **Currency evidence:** live page in the current tax-relief section menu alongside the current-cycle rebate pages.
- **Confidence:** **high**.
- **Modality + provenance:** `01_municipal`; whitby.ca sitemap → direct fetch.

### Whitby — free municipal parking for accessible permit holders
- **What it is:** vehicles displaying a valid accessible parking permit park free in Whitby municipal lots and at street meters.
- **Who runs it:** Town of Whitby — **municipal**. This is a municipal benefit **on top of** the provincial Accessible Parking Permit, which is what the sweep was asked to look for.
- **Disability hook (quoted):** "Accessible parking spaces are located throughout the Town of Whitby in municipal parking lots. **Vehicles displaying a valid accessible permit get free parking in municipal lots and at street meters.**"
- **Cost / value:** free parking; no cap or time limit stated on this page.
- **How to apply:** no application — display the provincial permit.
- **URLs:** `https://www.whitby.ca/town-hall/accessibility/` — **LOADED-OK** (200, 131,747 bytes).
- **Confidence:** **medium-high** — clearly stated first-party, but the operative parking by-law was not read, so the exact scope (which lots, whether time limits still apply) is unverified.
- **Modality + provenance:** `01_municipal`; whitby.ca sitemap → accessibility landing page.

### ⚠ Whitby — a second internal contradiction: the snow programme deadline
- **The snow page says November 1.** `.../snow-and-windrow-clearing-services/`: "Eligible residents may apply for service beginning **September 14, 2026**. All applications must be submitted by **November 1, 2026**."
- **The accessibility page says October 31.** `.../town-hall/accessibility/`: "We provide snow removal and windrow clearing services for residents with a disability or who are over the age of 65, who have no able-bodied person under 65 living with them. **Deadline to apply each year is October 31.**"
- One day apart, on the same Town's site, for the same programme. The service page is the more specific and more recently dated of the two, so **carry November 1 and flag October 31 as the stale duplicate** — but both sides are recorded because a correction cannot be evidenced from one side.

### Whitby — items found and recorded but NOT rows
- **Accessibility Improvement Grant (A-020)** — organisation-facing, detailed above. New detail from the accessibility page: it is "**Funded by Transportation Network Companies (TNCs) operating in Whitby**" and runs **three streams** — "Lead Project Grant (up to **$10,000**)", "Small Project Grants (up to **$5,000**)", "Educational Awareness Grant (up to **$2,000**)". ⚠ **One downstream fact IS family-relevant:** "A **$10,000** Accessibility Improvement Grant (matching dollars) was awarded to **Circle Taxi** to assist with continuing **accessible taxi service for the residents of Whitby**." That is a named accessible-taxi operator in Whitby, sourced from the Town. Repo grep for "Circle Taxi": **0 hits** — new.
- **Sensory rooms at Town events (dated, and expanding):** "The Accessibility Advisory Committee, in partnership with Recreation staff, **piloted a sensory room** at the Christmas in the Village event at Brooklin Community Centre and Library. This partnership will **expand in 2025 to support the community at four Signature Town events**."
- **Staff training with a Durham autism charity:** "Recreation staff participated in the **Lived Experience Autism Program offered by Autism Home Base Durham** to support staff's understanding and service provision to **neurodivergent** community members." Repo grep "Autism Home Base": **0 hits** — a cross-modality lead, surfaced from a municipal page.
- **Brain Injury Association of Durham** — named on Whitby's Community Supports page as delivering "**Homelessness Prevention by the Brain Injury Association of Durham**" inside the Region's housing supports. Repo grep "Brain Injury Association": **1 hit, and it is the WRONG one** — `loc_hbia, Hamilton Brain Injury Association`, a Hamilton body. **Durham's is not carried.** Cross-modality lead. (Timestamp guard: `git log --oneline -- data/local_resources.csv` → most recent `268670f`, `8199bb6`, `5553ce9` — the file is actively maintained, so the absence is current, not stale.)
- **Community Care Durham – Whitby**, 20 Sunray St, Whitby, ON L1N 8Y3 — named on the Town's Community Supports page under food supports. Repo grep "Community Care Durham": **0 hits.** Community Care Durham is a major Durham disability/aging service body; cross-modality lead.
- **Bell Relay** instructions naming the Town's own number, **assistive listening**, and **alternate formats on request** — accessibility service facts, not benefit rows.
- Whitby's Community Supports page is overwhelmingly **food bank and homelessness** content with **no disability hook** — per the scope rules that is routing knowledge, not rows, and it was not swept further.

---

## PICKERING (City, lower tier)

### Pickering Recreation Financial Assistance — ⚠ the unpublished-rate case, and it is STILL unpublished after a first-party read
- **What it is:** a City subsidy toward Pickering recreation programs and memberships for low-income residents.
- **Who runs it:** City of Pickering, Community Services — **municipal**.
- **Which municipality:** Pickering only.
- **Catchment:** "The City of Pickering provides financial assistance to qualifying low income **residents**…"
- **Disability hook (quoted):** "Residents who are receiving support from **Ontario Disability Support Program (ODSP)**, or Ontario Works programs can receive financial assistance by **bringing details to the Registration Desk**."
- **Ages:** not stated.
- **Cost / value:** ⚠ **STILL NOT PUBLISHED.** The whole of what the page says about value is: "eligibility to receive subsidization is based on **financial need**" and "applicants must submit their most recent income tax notice, or notice of assessment, with their application." **No percentage, no dollar credit, no income table, no cap.** I read the page body directly (HTTP 200, 94,752 bytes) and this is the complete content — it is not a fetch artefact and it is not hidden in an accordion I missed. Pickering is confirmed as **the only one of the eight publishing no rate**.
- **How to apply:** ODSP/OW recipients bring proof to the Registration Desk; everyone else applies with a Notice of Assessment. "Please visit the Program Registration page for details, contact Registration by phone at **905.420.4621** or email Program Registration."
- **URLs:** `https://www.pickering.ca/parks-recreation-culture/recreation-programs/financial-assistance/` — **LOADED-OK** (200, full prose read) · parent `https://www.pickering.ca/parks-recreation-culture/recreation-programs/` — in sitemap.
- **Contact:** 905.420.4621 (Program Registration), from the page itself.
- **Currency evidence:** live page inside the current recreation-programs section; the site is the post-relaunch structure (the legacy `sitemap_index.xml` path now serves a **404 body under a 404 status with 49,222 bytes of full site chrome** — trap noted in the hunt record).
- **Confidence:** **high** that the programme exists and that ODSP is a qualifying route; **the value is a genuine, verified publication gap, not a research failure.**
- **Modality + provenance:** `01_municipal`; pickering.ca sitemap.xml (684 URLs) → direct fetch.

### Pickering Seniors and Persons with Disabilities Snow Clearing — full mechanics, and a sharp finding about the free tier
- **What it is:** a paid, income-scaled seasonal driveway snow-clearing programme for eligible seniors and residents with permanent disabilities.
- **Who runs it:** City of Pickering — **municipal**.
- **Which municipality:** Pickering only.
- **Catchment:** City of Pickering residents.
- **Disability hook (quoted):** "You must be **over the age of 65, or if under 65 years, have proof of permanent physical or cognitive disability**." And: "**Priority will be given to residents with proof of permanent disability.**" ⚠ **Pickering is the only Durham municipality found that names COGNITIVE disability alongside physical** — Whitby's programme, by contrast, requires being "physically unable" as certified by a doctor.
- **Ages:** under 65 qualifies via permanent disability; 65+ on age. Squarely in scope.
- **Cost / value — the exact published fee table (read from the raw table markup, not a summary):**

  | Single/Family income level | fee |
  |---|---|
  | Receipt of **Guaranteed Annual Income Supplement (GAINS)** | **$0.00** |
  | Net income **less than $90,997** | $114.00 + HST = **$128.82** |
  | Net income **$90,997 – $148,065** | $165.00 + HST = **$186.45** |
  | Net income **$148,065 – $199,900** | $213.00 + HST = **$240.69** |
  | Net income **over $199,900** | **Not Eligible** |

  "The fees will be based on your **taxable income found on line 260 of your Tax Assessment**… If there are **two names registered on the title** for your home, staff will require a copy of **both** Tax Assessments, as the **incomes will be combined**."
- **⚠ THE SHARP FINDING: the $0 tier is unreachable through the disability door.** The only route to a $0 fee is "Receipt of **GAINS**" — the Guaranteed Annual Income System, which is an **Ontario seniors (65+) benefit**. A person under 65 with a permanent disability, on ODSP, cannot be a GAINS recipient, so **the cheapest fee actually available to the disability stream is $128.82**, not $0. Phase A recorded "GAINS recipient $0.00" without drawing out that this closes the free tier to under-65s. A caregiver budgeting for a disabled adult under 65 needs the $128.82 figure, not the $0 one.
- **Rationing — cap AND lottery, and the lottery is CONDITIONAL:** "The program accommodates **750 qualified applicants**." · "Apply any time - Applications will continue to be accepted **until all spots are full**." · "Qualified applications will be selected by the use of an **electronic lottery system, if applicable or necessary**, and applicants will be notified accordingly." ⚠ **Correction to the Phase A framing, both sides quoted:** Phase A recorded "**Capped at 750 applicants, electronic lottery if oversubscribed**", which reads as a lottery you must win. The page's own words make the lottery a **contingency** ("if applicable or necessary") on top of first-come admission that continues "until all spots are full." The cap of 750 is confirmed exactly; the lottery is real but conditional.
- **Season:** "The program operates from **November 1, 2025 to April 30, 2026**."
- **How to apply:** online application form, or print; "**The program fee is required with the application, by cheque, made payable to the City of Pickering.**" ⚠ Cheque-with-application is an access barrier worth carrying — there is no published pay-later or fee-waiver route.
- **URLs:** `https://www.pickering.ca/property-roads-safety/parking-roads-and-driveways/snow-removal-and-clearing/seniors-and-persons-with-disabilities-snow-clearing/` — **LOADED-OK** (200, 97,447 bytes; fee table re-extracted from the raw `<table>` markup to avoid a summarisation error) · parent `.../snow-removal-and-clearing/` — in sitemap · siblings `/snow-clearing-process/`, `/winter-operations-map/`, `/winter-reminders/`, `/snow-safety-tips/` — in sitemap.
- **Contact:** Customer Care Centre (City general line 905.683.7575, from the accessibility page).
- **Currency evidence:** **strong and dated** — a live banner on the page reads "**Spots are still available for the 2025/2026 winter season – apply today!**", and the season dates are the current cycle.
- **Confidence:** **high**.
- **Modality + provenance:** `01_municipal`; pickering.ca sitemap → direct fetch → raw table re-extraction.

### Pickering Tax Grant for Low Income Seniors (65+) and Low Income Persons with Disabilities
- **What it is:** an annual **grant** credited against the property tax account of a low-income Pickering homeowner who is 65+ on GIS **or** disabled on ODSP. The largest local grant in Durham.
- **Who runs it:** City of Pickering, Taxation Section — **municipal**.
- **Which municipality:** Pickering only.
- **Catchment:** "…who **own and occupy their own home**" in Pickering; "Property owner(s) must have owned and occupied the property as their **principal residence for at least one year** at the time of submitting the application."
- **Disability hook (quoted, as an explicit OR):** "a) You are **65 years of age and in receipt of or qualify for the Guaranteed Income Supplement (GIS)**… **OR** b) You are **disabled and in receipt of or qualify for the Ontario Disability Support Program (ODSP)** as provided under the Ministry of Community and Social Services." ⚠ Note "**in receipt of OR QUALIFY FOR**" — on the published wording a person who *qualifies* for ODSP is eligible even if not currently receiving it. That is broader than Whitby's "be a current recipient" and is worth carrying as a difference.
- **Ages:** the disability stream carries **no age floor** — squarely in scope for an under-65 care receiver.
- **Cost / value:** "**The grant for 2026 is $620.**"
- **⚠ The co-ownership trap, quoted in full because it disqualifies real families:** "**Every registered owner must be receiving the GIS/ODSP benefit or must be the spouse of the owner who is in receipt of the benefit.**" · "If the property is co-jointly owned by the husband and the wife, **either one** must be in receipt of GIS/ODSP." · "If the property is owned by individuals who are **not spouses of each other, ALL owners must be receiving the GIS/ODSP benefit**." · "If the property is owned by husband and wife and an additional owner, the additional owner(s) **and** either the husband or the wife must be in receipt of the GIS/ODSP benefit. If the additional owner(s) do not reside at the property, a proof of their address must be submitted." **Consequence: a disabled adult who co-owns with a non-disabled, non-spouse relative — an extremely common arrangement in a caregiving family — is disqualified.**
- **How the money actually arrives:** "The rebate is applied to your account to **offset the final instalment of your property taxes in late September**. **No cheques will be issued.**" And a hard edge: "**Late payment charges** that have been applied to the property tax account in advance of the rebate having been credited to the account **will not be cancelled, reduced or refunded.**"
- **How to apply:** "Low Income Seniors and Low Income Persons with Disabilities Tax Grant Application" — online form with supporting documents, or print and submit by **email propertytaxes@pickering.ca**, **drop off** at Pickering City Hall or the outside dropbox, or **mail to Taxation Section, One The Esplanade S, Pickering, Ontario, L1V 6K7**.
- **Renewal:** "**You must reapply every year** if you have received the rebate for the previous years. With each year's application, the required supporting documents must be provided." · "Only **one application per household** can be made each year." · "An application cannot be submitted by an owner for **more than one property** per year."
- **Deadline:** ⚠ **not stated on the page body I read.** Phase A records **due Aug 19**, credited against the late-September instalment; the page independently confirms the late-September crediting but not the date. **Both sides recorded; the deadline is carried at Phase A's confidence, not raised.**
- **URLs:** `https://www.pickering.ca/property-roads-safety/property-taxes/tax-deferrals-grants-and-rebates/` — **LOADED-OK** (200, 106,585 bytes) · parent `.../property-taxes/` — in sitemap.
- **Contact:** "please contact the **Tax Section at 905.420.4614**, or email property taxes" (propertytaxes@pickering.ca).
- **Currency evidence:** "The grant for **2026** is $620" — an explicit current-year figure.
- **Confidence:** **high** on amount, eligibility, ownership rules and route; **medium** on the deadline.
- **Modality + provenance:** `01_municipal`; pickering.ca sitemap → direct fetch.

### Pickering Tax Deferral for Low Income Seniors (65+) and Low Income Persons with Disabilities — and it names its statute
- **What it is:** a deferral (a **lien**, not forgiveness) of the reassessment-related portion of a property tax increase.
- **Who runs it:** City of Pickering, Taxation Section — **municipal administration of the region-wide programme**.
- **Disability hook (quoted):** the disability stream "must be eligible to receive payment under the **Ontario Disability Support Program Act (ODSP) or the Guaranteed Annual System (GAINS)**"; the seniors stream "must be eligible to receive benefits under the Guaranteed Income Supplement or the Guaranteed Annual Income System (GAINS)". Both require "the applicant or spouse of the applicant must have **owned the property for at least 1 year** before the date of the application."
- **⚠ The statutory hook, which Phase A did not have for Pickering:** "Deferred amounts represent a **lien against the property, under provisions established under Section 319 of the Municipal Act**, and must be repaid when the property is sold or a change in ownership occurs." So **Pickering = s.319**, the same section as Oshawa's rebate, while **Whitby's rebate by-law #7856-22 is s.365**. The Durham statutory picture is confirmed non-uniform.
- **Cost / value:** "The deferral amount is limited only to the assessment related tax increase **in excess of the first 5% or $100, whichever is greater**."
- **⚠ Divergence with Whitby, both sides quoted:** Whitby's seniors page says the regional reassessment deferral "**is currently closed and will re-open when the next Province wide re-assessment takes place with MPAC**." **Pickering's deferral section carries no closure notice at all** and reads as open and applicable. Two municipalities administering the same region-wide programme, describing its status differently. Unresolved — needs a call to Pickering Tax (905.420.4614) and Whitby (905-430-4300).
- **URLs:** as above, same page — **LOADED-OK**.
- **Confidence:** **high** on the quoted terms and the s.319 citation; **unresolved** on whether it is currently accepting applications.
- **Modality + provenance:** `01_municipal`; pickering.ca sitemap → direct fetch.

### Pickering — Hidden Disabilities Sunflower programme (municipal, and distinct from the transit one)
- **What it is:** the City itself participates in the Hidden Disabilities Sunflower programme, with trained staff wearing Sunflower lanyards at City facilities.
- **Who runs it:** City of Pickering — **municipal**. ⚠ **Distinct from Durham Region Transit's Sunflower partnership** recorded in Phase A. A Pickering resident has the signal recognised both on DRT vehicles (regional) and at City facilities (municipal) — two separate adoptions by two separate bodies, and both should be carried.
- **Disability hook (quoted):** "individuals with **hidden or non-visible disabilities** can discreetly signal their need for support by wearing the Sunflower symbol, or if they prefer, **seek out staff wearing Sunflower lanyards, which indicate that they have been trained in the program**."
- **Ages:** all.
- **Cost / value:** free; no application — the point of the programme is that no disclosure or proof is required.
- **URLs:** `https://www.pickering.ca/council-city-administration/accessibility/` — **LOADED-OK** (200, 124,673 bytes) · child `https://www.pickering.ca/council-city-administration/accessibility/hidden-disabilities-sunflower-program/` — in sitemap · news `https://www.pickering.ca/news/posts/pickering-adopts-sunflower-symbol-to-support-residents-with-non-visible-disabilities/` — in sitemap.
- **Currency evidence:** a dated news post announcing adoption, plus the standing accessibility-page section.
- **Confidence:** **high**.
- **Modality + provenance:** `01_municipal`; pickering.ca sitemap → accessibility landing page.

### Pickering — accessible aquatics and facility supports (a real service layer, not just a statement)
- **Disability hook (quoted):** "**all swim programs are fully integrated to accommodate those with special needs**"; "swim instructors are trained to support and develop lesson plans to assist swimmers in **group, semi-private or private** sessions"; "a range of **aquafit** classes provide participants with a variety of options **based on their physical limitations**. Some programs are specifically tailored to assist participants who suffer from physical ailments such as **arthritis, surgical recovery**, or those with a range of ages and abilities."
- **Equipment, as published:** "a **mobile accessible chair lift** that assists entry into the pool for those in wheelchairs or who are unable to use the traditional ladders (**can accommodate up to 400 lbs**)"; "mobile accessible stairs that can be used in multiple pool deck locations, with non-slip surface"; "steps with non-slip treads as well as railings"; "change rooms have **accessible showers, expanded change stalls and change tables**"; arenas "equipped with an **electronic lift**", "designated area in the stands for viewing on Pads 2 and 3", accessible washrooms, "dedicated parking spaces and two ramps."
- **⚠ Note what is NOT here:** Pickering's accessibility page describes **integration and equipment**, not a named **Inclusion Services** programme with a 1:1 support worker of the kind Whitby, Ajax, Oshawa, Scugog and Clarington run. "Fully integrated" may *be* Pickering's answer, or a 1:1 programme may exist unpublished. **Recorded as an open question, NOT as a verified absence** — see the hunt record.
- **Also published:** **3 Assistive Listening Devices** for Council Chambers; a **language translation line** covering "over 100 languages"; Bell Relay via 1.800.855.0511; documents in alternate format on request (large print, text-only for Braille or screen reader) via the Customer Care Centre, **905.683.7575**; a **Universal Change Rooms** page at the Chestnut Hill Developments Recreation Complex; a **Service and Support Animals** page.
- **AAC (Augmentative and Alternative Communication):** Pickering publishes plain-language guidance — "AAC can include gestures, sign language, **communication boards**, picture symbols, speech generating devices, or communication apps" and "AAC can benefit people of all ages… including those with **autism, cerebral palsy, developmental disabilities, acquired brain injuries, stroke**." The how-to text implies physical **AAC boards in City parks** ("Point to an image on the **AAC board** and make a comment… request for an activity **at the park**") — **not yet confirmed as installed hardware; flagged for follow-up.**
- **Currency evidence:** "The City of Pickering's **2026-2030 Multi-Year Accessibility Plan is currently under development**," with an open public survey; a Pickering Museum Village Multi-Year Accessibility Plan 2023-2025 is also published.
- **Confidence:** **high** on the quoted service and equipment facts; **low** on the AAC park boards as physical installations.
- **Modality + provenance:** `01_municipal`; pickering.ca sitemap → accessibility landing page.

---

## AJAX (Town, lower tier)

⚠ **Method correction to Phase A, recorded because it changes how the next agent works this host.**
Phase A recorded: "`https://www.ajax.ca/` — plain curl **403 on deep paths** *and* r.jina.ai returns the
same 403." **I loaded every Ajax deep path I tried at HTTP 200 with full prose**, using
`curl --compressed` with a complete browser header set (User-Agent + `Accept:
text/html,application/xhtml+xml` + `Accept-Language: en-CA`) and following redirects. Examples:
`/explore/parks-recreation/sports-recreation/recreation-financial-assistance/` → 200, 151,696 bytes;
`/…/recreation-programs/inclusion-services/` → 200, 173,495 bytes; `/life-in-ajax/getting-around/accessibility-mobility-services/`
→ 200, 174,989 bytes; and the snow application PDF → 200, 310,905 bytes of real `application/pdf`.
**ajax.ca blocks on client fingerprint, not on path** — the fix is headers, not a proxy. Note also
that the working sitemap entry point is `https://ajax.ca/sitemap_index.xml` (the `www.` host and
`/sitemap.xml` both **301**), which yields `page-sitemap.xml` (149 URLs) + `az-services-sitemap.xml`
(64 URLs). Ajax is **WordPress/Yoast**, so `wp-json` is available if ever needed.

### ⭐ Ajax Snow Removal Program for Qualified Residents — PHASE A'S UNRESOLVED FEE, NOW PRICED
**This closes open question #2 from Phase A** ("Ajax's and Oshawa's snow-programme fees — neither is
published"). The fee is not on any web page; it is on **page 1 of the application PDF**, which the
web page points to only as "For more information **and pricing**… download the Application Form."

- **What it is:** a paid, opt-in Town snow-clearing service for residents 65+ or unable to clear snow because of a physical disability — sold in **two service levels at very different prices**.
- **Who runs it:** Town of Ajax, **Operations and Environmental Services** — **municipal**.
- **Which municipality:** Ajax only.
- **Catchment:** Ajax homeowners. ⚠ **Renters excluded** — see the contradiction below.
- **Disability hook (quoted from the PDF):** "To qualify for this program, you must be: Over 65 with no able-bodied persons under the age of 65 residing at this address **OR Unable to clear snow due to a physical disability as indicated by a doctor's note**." Footnote: "**a doctor's note is required annually unless you have a permanent disability that has been identified by your doctor** (documentation must be included with this application)." ⚠ Like Whitby and unlike Pickering, Ajax's test is **physical** disability only — no cognitive or developmental route is published.
- **Ages:** the disability stream has no age floor. In scope.
- **Cost / value — the published 2025–2026 fee table, verbatim from the PDF:**

  | service level | what it covers | cost |
  |---|---|---|
  | **Service Level 1** | Driveway Area · Windrow at End of Driveway · Municipal Sidewalk · **Pathway to Specified Door** | **$360.70 incl. HST** |
  | **Service Level 2** | Windrow · Municipal Sidewalk | **$41.13 incl. HST** |

  Both carry the note "*price to change **Jan 1, 2027**". **The spread is the story:** Ajax's cheap tier ($41.13) is the least expensive paid snow assistance found anywhere in Durham — cheaper than Clarington's $105.99 and Pickering's $128.82 — while its full tier ($360.70) is by a wide margin the most expensive. A family told only "Ajax charges for snow clearing" is being given a number that could be either.
- **⚠ Level 1 triggers a phone call before you are enrolled:** "If choosing Service Level 1, you will be contacted by a Customer Service Representative to **review the liability agreement**."
- **⚠ THE LIABILITY WAIVER — a caregiver must be told about this before signing.** The applicant must initial, and staff must confirm they explained, a full release: "an Owner (including a tenant) agrees to **release and hold harmless and indemnify** The Corporation of the Town of Ajax… from **any and all liability, loss, or damage of any nature, including but not limited to property damage, personal injury, and death** arising out of or related to the Program, whether arising in tort (**including negligence by the Town Releasees**), strict liability, breach of warranty, contract, or any other cause of action." The internal staff checklist is blunter still: "I have explained the risks involved in choosing the program and **specifically told the residents that they are giving up their right to sue the Town** by participating in the program." The applicant also accepts that Town equipment "could possibly result in **surface damage to driveways** or damage to adjacent shrubs or landscaping" and that the program "may result in hazards such as **slippery and unsafe conditions**."
- **Service triggers and hard limits, quoted:** "Service will be initiated once there is **more than 5 cm (2 inches)** of snow" · "Service is initiated **24 hours after snow has stopped falling and after the Town's plows have completed clearing the roads**" · "the Town **cannot guarantee specific schedules**" · "The Service **does not include sanding or salting** private driveways, nor will the Town provide residents with salt" · "**The Service will not be provided in the event of freezing rain.**"
- **How to apply:** complete and sign the PDF, with a doctor's note if applying on the disability route, and submit either by **mail or in person to Town of Ajax, Operations and Environmental Services, 65 Harwood Avenue South, Ajax, ON L1S 2H9** (cheque payable to Town of Ajax, Attn: Snow Removal Program), or by **email to Operations@ajax.ca — but the form states "*Credit card payments only*"** for the email route (VISA / Mastercard fields are on page 4, and "If paying by credit this page will be destroyed upon payment being processed").
- **Refund rule:** "**No refunds will be issued after January 1, 2026.**"
- **⚠ THREE INTERNAL CONTRADICTIONS inside the Town's own materials — all recorded with both sides:**
  1. **Renters.** PDF page 1: "**NOTE: this program is not to be used as a service to rental tenants**, or as a snow removal service for those travelling out of the country for the winter. Homeowners found to be using the program for the above noted purpose, will have their service terminated and no refund will be provided." PDF page 3, the Release: "an **Owner (including a tenant)** agrees to release and hold harmless…" The same document both excludes and contemplates tenants. **A disabled renter in Ajax cannot rely on the published wording either way.**
  2. **Start time.** PDF page 1: "Snow removal services will begin **seven days** after your application has been processed." PDF page 2: "Service will only begin **seven (7) business days** after this Application Form has been approved by the Town." The web page says "within **seven days** of your application being processed."
  3. **Office hours.** The web page says Operations & Environmental Services is reachable "Monday to Friday, between the hours of **7:30 a.m.** and 4 p.m."; the PDF says "Monday to Friday, between the hours of **8:00 a.m.** and 4 p.m."
- **URLs:** application PDF `https://ajax.ca/wp-content/uploads/2026/03/Senior-Snow-Application-Form-2025-2026-Jan-1-2026.pdf` — **LOADED-OK** (HTTP 200, `application/pdf`, 310,905 bytes, 4 pages, text extracted locally with `pypdf`) · web page `https://ajax.ca/life-in-ajax/getting-around/accessibility-mobility-services/` — **LOADED-OK** (200) · `https://ajax.ca/life-in-ajax/town-services/winter-roads-maintenance/` — linked, in sitemap · `https://ajax.ca/az-services/snow-clearing/` — in sitemap.
  ⚠ **Note the filename trap:** the PDF is called `Senior-Snow-Application-Form`, but the programme's own eligibility text carries a full disability stream. **Per the finder brief's rule, the file name is not the eligibility** — exactly the `/seniors-services/` trap, in PDF form.
- **Contact:** **905-683-2951** (Operations & Environmental Services); winter-storm updates at `www.ajax.ca/WinterResponse` or **905-619-2529 ext. 4124**; Operations@ajax.ca.
- **Currency evidence:** the PDF is titled "**2025 - 2026** Snow Removal Program", is dated in its own filename **Jan 1 2026**, carries a **"price to change Jan 1, 2027"** note and a **"No refunds after January 1, 2026"** rule — an unambiguously current fee schedule.
- **Confidence:** **high**.
- **Modality + provenance:** `01_municipal`; ajax.ca `sitemap_index.xml` → `page-sitemap.xml` → the accessibility & mobility page → PDF link harvested from that page's raw HTML → `curl` → `pypdf` extraction.

### Ajax Recreation Financial Assistance (34%) + FAIR Pass + the 50% Durham Region Social Service Assistance Program
- **What it is:** three stacked-but-not-combinable Town recreation affordability routes.
- **Who runs it:** Town of Ajax Recreation & Culture — **municipal** (the 50% stream is the Town's application of a Durham Region programme).
- **Which municipality:** Ajax only.
- **⚠ The rule that governs all three, quoted:** "**The highest applicable discount applies. Discounts cannot be combined.**"
- **Stream 1 — Recreation Financial Assistance, 34%:** "Ajax Residents may be eligible to receive a **34% discount based on annual household income** to help with the cost of eligible programs." To apply: complete a Financial Assistance Application Form; "Provide a current **Notice of Assessment for each adult in the household**"; provide a current Canada Child Tax Benefit statement if listing children. Annual reset: "Beginning each year on **May 1**, the previous year's NOA and Canada Child Tax Benefit statement will be required." ⚠ **No income table or threshold is published for this stream** — I checked the page's raw `<table>` markup and there is none. Like Pickering's rate, this is a real publication gap.
- **Stream 2 — FAIR Pass (free drop-in access):** "The FAIR pass allows approved residents access to **FREE** Town of Ajax designated **public skate and swim times, drop-in basketball, drop-in open family gym, drop-in pickleball and drop-in table tennis**. Approved residents have access to the FAIR Pass for **one week every quarter**." ⚠ The one-week-per-quarter cap is severe and should be carried plainly — this is not an ongoing free pass.
- **Stream 3 — Durham Region Social Service Assistance Program, 50%, and this is the disability-rich one:** "Residents who are currently receiving income support through the Regional **Ontario Works or Ontario Disability Support Program** may receive a **50% discount**." To apply: a Financial Assistance Application Form, proof of Ajax residency, and **one of** — "a recent **Drug Benefit Eligibility Card**" · "**Screenshot of CRA My Account** showing all recipients and dependents" · "**Approval letter from Durham Region Social Services**" · "**CPP Disability Letter or T4A showing Disability Income**."
  ⚠ **This is the widest disability proof list found in any Durham recreation subsidy, and it reaches beyond ODSP.** A **CPP-Disability** recipient, or anyone with a **T4A showing disability income**, qualifies for 50% off in Ajax without ever touching ODSP. Phase A recorded this correctly; I confirm it verbatim from the page's raw markup.
- **Disability hook:** streams 1 and 2 are income-based; **stream 3 carries the explicit disability hook** (ODSP, CPP-D, or T4A disability income), which is what puts the whole cluster in scope.
- **Ages:** all ages; a separate 55+ / 65+ discount track exists ("Dedicated, affordable recreation programs and services are available for those **55 years+**. In addition, discounts for some eligible programs, services and memberships are available for those who are **65 years+**") — that track is 65+/55+ only and is **not** counted as an in-scope row.
- **How to apply / the sequencing rule that trips families up:** "Eligible programs and services are identified with the **$ symbol** online. **Customers must be approved for financial assistance BEFORE registration, in order to have the discount applied.**"
- **Jumpstart, and how it stacks:** "We are a proud partner of **Canadian Tire Jumpstart Charities**. Jumpstart helps resident kids, **ages 4-17**, in financial need… **If you are currently receiving financial support from the Town of Ajax, Jumpstart may be applied, if eligible, during the registration process.**" Limits: "Jumpstart can only be applied to **one activity per child per session**. Jumpstart **cannot be applied when registering online**, but can be reconciled for eligible programs after online registration by contacting one of our centres." ⚠ So Jumpstart *can* be combined with Town assistance even though Town discounts cannot be combined with each other — a genuine and useful distinction.
- **Camp subsidy route (a separate door, worth carrying):** "For Region residents currently receiving **child care fee subsidy** through Children's Services… If you would like your child(ren) to take part in Town of Ajax **summer, holiday and March break camps**, contact your caseworker at the **Department of Children's Services, Region of Durham, 905-666-6238**."
- **OW route:** "Contact your caseworker at the Department of Social Services, Region of Durham at **905-428-7400**."
- **URLs:** `https://ajax.ca/explore/parks-recreation/sports-recreation/recreation-financial-assistance/` — **LOADED-OK** (200, 151,696 bytes) · `https://ajax.ca/explore/parks-recreation/sports-recreation/recreation-programs/camps/` — in sitemap.
- **Contact:** 1-905-683-4550 · 1-905-619-2529 · 1-866-460-4489 · contactus@ajax.ca (page footer).
- **Currency evidence:** the "beginning each year on May 1, the previous year's NOA… will be required" cycle rule, and the live AAARD partnership statement.
- **Confidence:** **high** on the 34% / 50% / FAIR structure and on the disability proof list; **medium** on the 34% stream's actual income threshold, which is unpublished.
- **Modality + provenance:** `01_municipal`; ajax.ca sitemap → direct fetch → raw-markup re-read for the proof list.

### ⭐ Ajax Inclusion Services — free 1:1 support, and it covers ADULTS
- **What it is:** free Town-provided extra staff or volunteers inside Ajax recreation programs, camps and drop-ins for participants with disabilities.
- **Who runs it:** Town of Ajax Recreation & Culture — **municipal**.
- **Which municipality:** Ajax only.
- **Catchment / cost:** "**Inclusion staff support is free to Ajax residents.**"
- **Disability hook (quoted):** "The Town of Ajax can provide extra staff or volunteers in recreation programs and/or camps to support **children, youth, and adults with special needs** in a low ratio." Self-assessment prose: "You may need extra support if: **You have a physical, medical, behavioural and/or developmental disability** that could affect your safety and fun at a program or that of another person."
- **⚠ Ages — this is the standout:** Ajax explicitly names **adults**. Whitby's equivalent is framed around children and camps. For a family with a disabled adult under 65, Ajax's is the more useful programme, and that difference should survive into the ledger.
- **How to apply — a two-step registration that will trip people up:** "**You must sign up for a general interest recreation program or camp BEFORE you sign up for inclusion support.** Register for one-to-one support using the **barcode**." Exception: "If registering for the **Playgrounds summer program, register FIRST using the one-to-one support barcode** and then contact the Community Recreation Coordinator." Then: "**All new families asking for one-to-one support must come to a meeting** with the Community Recreation Coordinator of Inclusion Services to fill out an information form. **The meeting will take an hour.**"
- **Rationing, quoted:** "You can request support for **one general interest program per session, and up to three weeks of support in summer camps**." · "A limited number of inclusion support spaces are open each session. Ajax will do its best to find support. **Support is based on available resources at the time of registration and is not guaranteed.**" (Ajax's camp cap is **three** weeks; Whitby's is **two**.)
- **Confirmation loop:** "After you register in a one-to-one support barcode, the Community Recreation Coordinator will reach out to you. If staff or volunteers are not available for the program you asked for, the Coordinator will let you know."
- **Drop-in support (no registration):** "An inclusion support staff will be on site to lend assistance, provide adaptations and ease in the transition into a drop-in program. **No registration is required.**"
- **⚠ External support workers — Ajax's wording differs from Whitby's, and the difference costs money:** "External support workers can attend **all** programs. **The family that the external support worker represents must cover any extra costs related to a program.** Ajax may request personal information from the support worker for emergencies." Requirements: the **Outside Support Worker Release Form** plus "an **original and current (within last 6 months) Vulnerable Sector Check**."
  **Compare Whitby, verbatim: "The worker is admitted to the program free of charge."** Ajax makes no such statement and instead puts "any extra costs" on the family. **Recorded as an unresolved difference, not as a finding that Ajax charges** — the sentence is genuinely ambiguous about whether "extra costs" means the worker's admission.
- **Exclusion clause:** "The Town of Ajax has the right to **remove you from a program** if you cannot follow participant criteria. The Town of Ajax Refund Policy will apply."
- **Contact:** **Community Recreation Coordinator of Inclusion Services, 365-282-6032, inclusionservices@ajax.ca** (repeated five times on the page — an unusually well-published direct line). Also 905-683-4550.
- **URLs:** `https://ajax.ca/explore/parks-recreation/sports-recreation/recreation-programs/inclusion-services/` — **LOADED-OK** (200, 173,495 bytes).
- **Confidence:** **high**.
- **Modality + provenance:** `01_municipal`; ajax.ca sitemap → direct fetch.

### ⭐ Ajax Adapted Equipment Loan — free loan of a Rollator, Hoyer Lift or Ice Sledge
- **What it is:** the Town lends mobility and transfer equipment, free, for use in its facilities.
- **Who runs it:** Town of Ajax Recreation & Culture — **municipal**.
- **Disability hook (quoted):** "Ajax provides **free accessible equipment loans** to customers using our facilities. Complete the **Adapted Equipment Loan form** and return to the Ajax or McLean Community Centre, or the Audley Recreation Centre to ask for the use of a **Rollator, Hoyer Lift or Ice Sledge**." Eligibility: "**Only people who have difficulty with physical mobility or a special need can borrow the accessible equipment.**"
- **Cost / value:** **free.** ⚠ A **Hoyer lift** available at a municipal recreation centre is materially significant — transfer equipment is the single most common reason a family stops taking a disabled adult swimming.
- **Limits:** "**Ice Sledges are for use in Town of Ajax arenas. The Rollators must stay in The Town of Ajax.**" (i.e. facility-use loans, not home loans.)
- **Related, from the same page:** "The **Ajax Community Centre has a pool chair lift**. The McLean Community Centre and Audley Recreation Centre are wheelchair accessible. **A Hoyer Lift will be available for use at the Ajax Memorial Outdoor Pool.**"
- **How to apply:** the Adapted Equipment Loan form, returned in person to one of the three named centres.
- **URLs:** `https://ajax.ca/explore/parks-recreation/sports-recreation/recreation-programs/inclusion-services/` — **LOADED-OK**.
- **Confidence:** **high**.
- **Modality + provenance:** `01_municipal`; ajax.ca sitemap → inclusion services page (the loan sits *inside* the inclusion page, not on an equipment page — it would be missed by anyone searching for "equipment loan").

### Ajax Multisensory Space Drop-In, adapted sport and sledge hockey
- **Multisensory Space Drop-In** — "**Multisensory rooms/spaces are dedicated spaces that control a sensory environment** and allow individuals of all ages and abilities to come in and use various equipment to meet their own sensory needs and goals… Using a multisensory space can have a variety of positive benefits, including but not limited to **calming/relaxation, sensory stimulation, fine and gross motor skill development, communication development, socialization**." Locations: **McLean Community Centre – 95 Magill Dr.** and **Audley Recreation Centre – 1955 Audley Rd.** Terms: "**No pre-registration required. Maximum capacity applies. On-site pay-per-play required.**" ⚠ So the space is **not free** — a drop-in fee applies (and the Ajax financial-assistance streams above would be the route to reducing it).
- **Adapted multisport** — "Ajax offers an **adapted multisport class for children with developmental and/or physical disabilities**. Participants must be able to take part in a **1:4 ratio**."
- **Adapted fitness** — "Ajax offers **adapted fitness classes for youth with mild developmental disabilities**. Participants need to be able to take part in a **1:10 ratio**."
- **Sledge hockey** — "**Sledge Hockey is an exciting sport for people with physical disabilities.** The sledges can be specially adapted to meet the needs of each player. **Sledges Available.** When: **September to March; Fridays from 8:45 to 10:15 a.m.**"
- **Accessible Public Swim** — runs at the **Audley Recreation Centre**; "No pre-registration required. Maximum capacity applies. On-site pay-per-swim required."
- **⚠ The ratio requirements are eligibility, not description.** "Participants must be able to take part in a 1:4 ratio" (multisport) and "1:10 ratio" (fitness) are **exclusion criteria** — a participant needing 1:1 cannot join these classes and must go through Inclusion Services instead. This is exactly the measured trap from the finder brief where a programme's title implies inclusion but the eligibility prose narrows it.
- **Playgrounds:** "Ajax has **ten playgrounds that are wheelchair accessible**" and "**two playgrounds that are physically accessible, fit for different developmental ages, and has sensory play equipment**" — **Miller's Creek Park** and **McLean Community Centre (includes fenced area)**. ⚠ A **fenced** accessible playground is a specific and much-asked-for thing for a family with a child who bolts.
- **URLs / confidence / provenance:** all from `.../recreation-programs/inclusion-services/` — **LOADED-OK**; confidence **high**.

### ⭐ Ajax — Hidden Disabilities Sunflower, and Ajax was FIRST in Durham
- **Disability hook (quoted):** "**The Town of Ajax is the first municipality in Durham Region to adopt the program.** By joining the Sunflower, the Town of Ajax is supporting individuals living with **hidden disabilities** by providing a tool that allows customers to **voluntarily identify their needs without disclosing a particular condition**. Customers can choose to wear a Sunflower pin as a subtle way of letting staff know that they have an invisible disability and may require additional support, assistance, or a bit more time."
- **Cost / value:** "The Town of Ajax is happy to offer **Sunflower materials (pin, lanyard, or waterproof wristband) free of charge**. You may request a Sunflower item by completing the **online request form** linked below or contacting **905-619-2529 ext. 3347** by phone."
- **⚠ Durham now has at least THREE separate Sunflower adopters, and they are separate bodies:** **Durham Region Transit** (regional, from Phase A), the **Town of Ajax** (municipal, first), and the **City of Pickering** (municipal). A family should be told the symbol is recognised across all three, and that **Ajax gives out the physical item free** — the others' distribution is not established.
- **URLs:** `https://ajax.ca/life-in-ajax/getting-around/accessibility-mobility-services/` — **LOADED-OK** (200, 174,989 bytes).
- **Confidence:** **high**.

### ⭐ Ajax — PECS communication boards installed in playgrounds (confirmed hardware)
- **Disability hook (quoted):** "To meet the needs of the Ajax Community, and ensure our parks and playgrounds are inclusive, the Town has **installed three large communication boards** at the following playground locations… This feature incorporates **Picture Exchange Communication Systems (PECS)** to provide unique **alternative/augmentative communication supports for limited or non-speaking persons**."
- **Value:** free, public, no application.
- **Supporting artefact:** `https://ajax.ca/wp-content/uploads/2026/03/Lets-Communicate-Picture-Communication-Symbols-Signage-with-QR-code.pdf` — the Town's own picture-communication signage PDF, harvested from the page's raw HTML.
- **⚠ Cross-reference:** this **confirms as installed hardware** the pattern that Pickering's accessibility page only *implies* ("Point to an image on the AAC board… at the park"). Ajax has three, stated as installed. **Pickering's remains unconfirmed** — flagged in the hunt record.
- **Confidence:** **high** for Ajax.

### Ajax — accessible parking enforcement, library assistive tech, and Power up Ajax
- **Accessible parking enforcement (municipal, beyond the provincial permit):** "Did you know? Each year, **Ajax By-law Services issues nearly 330 accessible parking tickets**." Separately, "drivers can receive a ticket for **parking/stopping over a sidewalk or pedestrian path of travel**? **Fines range from $45-$60**." Campaign brochure: `https://ajax.ca/wp-content/uploads/2026/03/RespectTheSpace-Brochure-2022.pdf`. ⚠ **This is enforcement, not a benefit** — unlike Whitby, **Ajax does not publish free municipal parking for accessible-permit holders** on this page. Recorded as an open question, not an absence.
- **⭐ Ajax Public Library — Main Branch assistive technology:** "The Library's **Main Branch has an accessible computer workstation** equipped with special hardware and software… The Main branch also has a **CCTV print magnifier, a DAISY player, a UbiDuo and TextNet software**. Please feel free to ask a staff member for additional information." (A **DAISY player** is a talking-book device for print-disabled readers; a **UbiDuo** is a face-to-face communication device for Deaf and hard-of-hearing users.) Free, walk-in. **Confidence: high.**
- **Power up, Ajax!** — "Stop by any of the Power up, Ajax! locations listed below for **free access to a dedicated power receptacle to plug in and power up**." Relevant to powered mobility devices and medical equipment; the page does not frame it as a disability programme, so it is recorded as an **amenity**, medium confidence on disability relevance.
- **Accessible Pedestrian Signals (APS):** Ajax describes how APS work ("A **cuckoo sound** tells you when the walk symbol is on and you have right-of-way going north or south. A **Canadian melody** sound tells you when you have right-of-way going east or west") but **routes installation requests to the Region** — "please visit the **Region of Durham's Accessible Pedestrian Crossing** web page." So APS in Ajax is a **regional** service delivered on regional roads; the municipal page is signposting.
- **Accessibility feedback / alternate formats:** **accessibility@ajax.ca**, plus an online "Request for Alternate Format/Communication Support" form.
- **Currency evidence for the Ajax accessibility layer:** `2026-Multi-Year-Accessibility-Plan-Mission-Inclusion.pdf`, `Appendix-A-2024-Mission-Inclusion-Plan-Status-Update.pdf`, `Updated-2025-Provincial-Accessibility-Compliance-Report-1.pdf` and `2022-Post-Election-Accessibility-Report-Remediated-10-02-2025.pdf` — all harvested as live links from the page's raw HTML, and all dated.
- **Local scale figure the Town publishes:** "Over 1.85 million people (15.5%) in Ontario have a disability. **In Ajax, this represents over 18,000 residents!**"

---

## PICKERING — part 2: the two biggest finds, both from pages OTHER than the one a resident is sent to

### ⭐⭐ Pickering — 50% fee reduction for PERSONS WITH DISABILITIES — PHASE A'S UNRESOLVED RATE, NOW FOUND
**This closes open question #5 from Phase A** ("Pickering's recreation subsidy amount — the only one of
the eight publishing neither a percentage nor a dollar credit nor an income table").

**Pickering publishes a rate after all — it is just not on the Financial Assistance page.** It is on the
**Program Registration** page, and it is a **disability-specific discount**, not merely an income one.

- **What it is:** a standing **50% reduction** on City of Pickering recreation program fees for persons with disabilities, sitting alongside (and separate from) the LICO-based Low Income Discount.
- **Who runs it:** City of Pickering, Community Services — **municipal**.
- **Which municipality:** Pickering only.
- **Disability hook (quoted verbatim):** "**Persons with disabilities and senior citizens (65+ years of age) are eligible for a 50% fee reduction, except in programs specifically designed for these individuals.** *A copy of a **disability allowance cheque** or a copy of the **disability tax credit form**, must be provided.*"
- **⚠ Why the proof list matters and how it differs from every other Durham municipality:** Pickering accepts a **Disability Tax Credit form** as proof. No other Durham municipality found in this sweep names the DTC. That reaches families who have DTC certification but no ODSP, no CPP-D and no OW — a genuinely different population from Ajax's list (ODSP / CPP-D letter / T4A / Drug Benefit card) and Whitby's (ODSP statement only). A "disability allowance cheque" is the other route.
- **Ages:** the disability stream has **no age limit** — it is stated as an alternative to, not a subset of, the 65+ stream. In scope.
- **Cost / value:** **50% off**, with one carve-out: "**except in programs specifically designed for these individuals**" — i.e. you cannot take 50% off a programme that is already a disability-specific or seniors-specific programme.
- **The separate Low Income Discount, and its disability carve-out:** "Low Income Discounts will be considered with a copy of the applicant's **Notice of Assessment, (family)**. Subsidy is reviewed and based upon **Canada's Low Income cut-off - LICO**." Then the exception, which runs **in the family's favour**: "**Low Income Discount is not available for March Break camps, with the exception of the child having approved disability status*** (confirmation medical paperwork will be required for approval)." ⚠ So a disabled child is the *only* child who can get the low-income discount applied to a Pickering March Break camp.
- **A limit that will catch families out:** "**Some programs and camps are operated by contracted service and therefore may not be subject to City of Pickering discounts.**"
- **How to apply:** submit the required proof through Program Registration — 905.420.4621 / registration@pickering.ca.
- **URLs:** `https://www.pickering.ca/parks-recreation-culture/recreation-programs/program-registration/` — **LOADED-OK** (200, 116,733 bytes) · the page a resident is actually pointed to, `.../recreation-programs/financial-assistance/` — **LOADED-OK** (200) but **carries none of this**.
- **⚠ INTRA-SITE DIVERGENCE, both sides quoted.** Financial Assistance page, in full on the question of value: "eligibility to receive subsidization is based on **financial need**" — no rate, no percentage, no disability mention beyond the ODSP/OW registration-desk route. Program Registration page: "**Persons with disabilities… are eligible for a 50% fee reduction.**" **A Pickering family that follows the site's own "Financial Assistance" navigation never learns about the 50% disability reduction.** This is precisely the measured trap the finder brief warns about — the programme was real and published, just not where the resident is sent.
- **Confidence:** **high** — read verbatim from the page body.
- **Modality + provenance:** `01_municipal`; pickering.ca sitemap → Program Registration page (reached by enumerating the recreation-programs branch of the sitemap, **not** by following the Financial Assistance link).
- **⚠ Correction to Phase A, both sides recorded.** Phase A: "Pickering — **Financial Assistance** under its Access to Recreation Policy… ⚠ **Rate/amount not published anywhere.**" Source now says: a 50% disability fee reduction **is** published, on the Program Registration page. Phase A's claim was true *of the page it read* and false *of the site*. The corrected statement is: **Pickering publishes a 50% disability reduction and a LICO-based low-income discount, but publishes no rate on its Financial Assistance page.**

### ⭐ Pickering Camp Inclusion Support (1:1) — and a toileting rule that is the sharpest municipal divergence in Durham
- **What it is:** free-standing 1:1 staffing support for children with disabilities inside City of Pickering summer camps.
- **Who runs it:** City of Pickering — **municipal**.
- **Catchment:** "Inclusion support is available **exclusively for Pickering residents**."
- **Disability hook (quoted):** "Inclusion support for summer camp is designed to provide tailored **1:1 assistance to children with special needs**… This program is intended to support children who require extra help due to **physical, developmental, and/or learning disabilities**, allowing them to fully engage with the broader camp activities."
- **⚠⚠ THE TOILETING RULE — carry this verbatim, it decides whether a family can use the programme at all:** "**Toilet Training: Participants must be toilet trained, as we do not change diapers during camp.**"
  **Compare Whitby, from its Inclusion Services page:** trained inclusion staff "will look after specific needs, such as: Feeding needs · Changing and dressing for activities · **Toileting and changing diapers** · Helping in transfers and mobility. **We have two staff members present at all times during toileting or dressing.**"
  **Two adjacent Durham municipalities, opposite answers.** For a family whose child is not toilet trained, **Pickering's camp is closed and Whitby's is open** — and neither page says anything about the other. This is the single most decision-relevant municipal divergence found in this sweep.
- **Other eligibility conditions, quoted:** "**Integration:** The child must be able to be integrated into the larger camp program, meaning they should be able to participate in activities **with additional support provided by their 1:1 support staff**." · "**Behavior Expectations:** All participants are expected to adhere to the City's respectful conduct policy. If a participant's behavior goes against the policy—such as **harming staff or other participants—they will be removed**."
- **Rationing and the hard deadline:** "Support is available for a **maximum of 4 weeks**, depending on available resources at the time of registration. It is important to note that **support is not guaranteed and is subject to availability**." · "**Deadline to apply for Inclusion Support: May 30th, 2026.**" · FAQ: "Do you accommodate children with special needs? **Yes. We offer 1:1 support**… **Limited spots are available.**"
  ⚠ **Durham's three published camp-inclusion caps now compare directly: Pickering 4 weeks · Ajax 3 weeks · Whitby 2 weeks.** Pickering is the most generous on duration and the most restrictive on continence.
  ⚠ **Pickering is the only one of the three with a fixed calendar deadline (May 30).** Ajax and Whitby ration by availability at registration; Pickering shuts the door on a date.
- **What is required:** "A **camper profile** will be required for all inclusion support campers" — a downloadable/printable Camper Profile form; the page notes the profile "helps camp staff understand how best to support the child."
- **Standard camp ratios (for context — these are what a child without support gets):** "Ages 3–5: **1 staff to 8 campers**; Ages 5–12: **1 staff to 12 campers**."
- **Extended care:** "Morning Care: 7:00 AM – 9:00 AM; Afternoon Care: 4:00 PM – 6:00 PM. Additional fees apply."
- **How to apply:** apply by the deadline with the camper profile; "Please contact program registration by phone at **905.420.4621** or email **registration@pickering.ca** with any questions."
- **URLs:** `https://www.pickering.ca/parks-recreation-culture/recreation-programs/camps/` — **LOADED-OK** (200, 158,674 bytes).
- **Currency evidence:** "Deadline to apply for Inclusion Support: **May 30th, 2026**" — a current-cycle, dated deadline.
- **Confidence:** **high**.
- **⚠ This also revises the Pickering "no inclusion programme" question I raised earlier in this file.** Pickering's *accessibility* page describes only integration and equipment ("all swim programs are fully integrated"), which reads as "no 1:1 programme." Its *camps* page publishes a full 1:1 inclusion programme. **Recorded as resolved: Pickering DOES run 1:1 inclusion support, for camps.** Whether it runs 1:1 support for non-camp registered programs the way Ajax and Whitby do is **still open** — no page found either way.

### ⭐ Pickering Youth Exceptionalities Camp (ages 13–23) — a disability-specific camp covering the transition years
- **What it is:** a City-run recreational summer camp designed specifically for youth with disabilities.
- **Who runs it:** City of Pickering — **municipal**.
- **Disability hook (quoted):** "**Youth Exceptionalities Camp (13 - 23 yrs)** Join us for a fun filled week of recreational, social, and physical activity! **This camp is designed for youth with disabilities**, looking for an active, engaging, fun, and social summer experience."
- **Ages — and this is why it matters:** **13 to 23**. That band spans the post-secondary-school transition cliff, which is the hardest gap in the whole Ontario landscape for a family. A municipal recreation programme that runs to 23 is unusual and worth surfacing prominently.
- **Support-person provision (quoted):** "Please note: **Campers must be able to manage changing and toileting independently, unless attending camp with a personal support staff.**" ⚠ Note the structure — the continence requirement is **waived if the camper brings their own personal support staff**. That is an explicit, published accommodation route and it is *more* permissive than Pickering's mainstream camp inclusion rule above.
- **Cost / value:** not captured in the extract; a City camp fee applies, and the **50% disability fee reduction** above would ordinarily be blocked by the "except in programs specifically designed for these individuals" carve-out — ⚠ **flagged: this camp looks like exactly the case that carve-out excludes.** Unresolved; needs the fee schedule.
- **URLs:** `https://www.pickering.ca/parks-recreation-culture/recreation-programs/camps/` — **LOADED-OK**.
- **Contact:** 905.420.4621 / registration@pickering.ca.
- **Confidence:** **high** on existence, ages and the support-staff clause; **low** on cost.
- **Modality + provenance:** `01_municipal`; pickering.ca sitemap → camps page.

---

## Whitby — two additions from later pages

### Whitby camp inclusion — the direct contact the Inclusion Services page does not publish
From `https://www.whitby.ca/explore-and-enjoy/parks-and-recreation/camps-and-playground-program/`
(**LOADED-OK**, 200, 138,833 bytes): "**All programs and services are integrated to include campers of
all abilities; Town of Whitby camps also offer inclusion services for extra care if required. If your
child requires inclusion supports at a Town of Whitby camp, please email camps@whitby.ca with your
request for up to two weeks of inclusion support. The inclusion coordinator will reply to your inquiry
to confirm support.**"
- **This fills the contact gap flagged earlier** — the Inclusion Services page names an "inclusion services coordinator" but publishes **no direct email or phone**; the camps page publishes **camps@whitby.ca**. Carry both.
- It also independently confirms the **two-week** camp cap from a second Whitby page.
- **Extended care fee (for cost context):** "Extended care is available 7:30-9:00 a.m. and 4:30-6:00 p.m… **Extended Care fee: $44.85 per week**."

---

## Verified absences and open questions in MY three municipalities

These are stated at the grain their sources cover, with the method named, per the finder brief.

### Vulnerable-person / special-needs registry — **verified absent at the municipal grain for Ajax, Pickering and Whitby**
- **Grain:** the three municipalities' **own websites** — not the Region, and **not Durham Regional Police**.
- **Method:** (1) full **sitemap enumeration** of all three hosts — ajax.ca `sitemap_index.xml` → `page-sitemap.xml` (149 URLs) + `az-services-sitemap.xml` (64 URLs); pickering.ca `sitemap.xml` (684 URLs); whitby.ca `sitemap.xml` (847 URLs) — searched for `vulnerable|registry|special-needs`, which returned **no such page on any of the three** (the only `registry` hits were Whitby's *Heritage Registry* and Pickering's *Lobbyist Registry*). (2) **Direct body reads** of each fire service's public-facing safety page: `whitby.ca/services-and-payments/fire-and-emergency-services/fire-safety/` (200, 161,826 b), `pickering.ca/property-roads-safety/fire-services/home-fire-and-safety-information/` (200, 116,146 b), `ajax.ca/life-in-ajax/town-services/emergency-services-safety/fire-services/` (200, 218,964 b) — keyword-scanned for `vulnerable|registry|special needs|disabilit|mobility|deaf`. **The only "vulnerable" hit anywhere was "vulnerable sector check" inside an Ajax firefighter job posting.** Pickering's only disability content was generic evacuation advice: "This is an important consideration if you are unable to use stairs to evacuate the building during a fire emergency (e.g. **physical disabilities**, medical condition, etc.)."
- **Conclusion:** **no municipal fire-service vulnerable-person or special-needs registry is published by Ajax, Pickering or Whitby.**
- **⚠ What this absence does NOT cover, stated explicitly:** **Durham Regional Police Service (DRPS) is a REGIONAL body and was outside my municipal grain.** If a Durham vulnerable-person registry exists, DRPS is its most likely home. **Flagged as a live lead for a regional modality — not settled here, and it must not be read as "Durham has no registry."**

### Water / utility relief — **not an absence; a jurisdictional fact, and the grain is what matters**
- **In Durham, WATER IS A REGIONAL SERVICE.** The area municipalities do not bill water, so a municipal water-relief programme would be structurally impossible rather than merely missing.
- **Method / evidence:** I loaded `https://www.whitby.ca/services-and-payments/water-services/` (200, 105,111 bytes) and keyword-scanned the body — **no disability, relief, arrears, subsidy or hardship content of any kind**; the section is municipal water infrastructure, not billing. Pickering's and Ajax's sitemaps carry **no water-billing or water-relief page at all** (Pickering's only `water` hits are `waterfront`, `stormwater`, `stagnant-water` and a `water-rescue` news item).
- **Correct statement for the ledger:** "**The Region of Durham bills water; the eight area municipalities do not, so water-relief questions route to the Region.**" ⚠ Per the finder brief's rule, **this is a routing fact, not a verified absence of help** — a regional water assistance programme may well exist and is a regional-modality question.

### Building-accessibility grants — **found in Whitby only, and it is organisation-facing**
- Whitby: **Accessibility Improvement Grant (A-020)** — non-profits and small businesses only, three streams ($10,000 / $5,000 / $2,000), TNC-funded. **Not a family row.**
- **Ajax and Pickering:** no accessibility renovation, ramp or barrier-removal grant appeared in either sitemap or on either accessibility landing page. ⚠ Recorded as **not found**, not as verified absent — I did not read either municipality's Community Improvement Plan by-laws, which is where such a stream would most plausibly hide.

### Support-person / attendant FREE ADMISSION — the Phase A gap, partially closed
Phase A: "Ajax, Whitby, Pickering, Scugog, Uxbridge, Brock — **nothing published either way**… an unpublished-policy gap, NOT a verified absence." **Two of my three moved.**
- **WHITBY — MOVED TO PUBLISHED (for registered programs).** "**The worker is admitted to the program free of charge**" — Inclusion Services page, Outside Support Worker section. ⚠ Scope limit: this covers a **family-provided outside support worker in a registered program**, conditional on a release form plus criminal reference and vulnerable sector checks. It is **not** an Access 2 policy and it says nothing about **drop-in or public swim/skate admission**. That narrower question stays open for Whitby.
- **PICKERING — PARTIALLY MOVED.** The Youth Exceptionalities Camp states campers may attend "**with a personal support staff**," which presumes the support person is admitted — but **no fee treatment is stated**. Pickering publishes no general support-person admission policy. Still an unpublished-policy gap.
- **AJAX — MOVED, BUT AGAINST THE FAMILY, AND AMBIGUOUSLY.** "External support workers can attend all programs. **The family that the external support worker represents must cover any extra costs related to a program.**" Ajax is the one municipality that published something and what it published is a cost-bearing sentence rather than a free-admission one. ⚠ **Genuinely ambiguous** — "extra costs related to a program" may mean the worker's own admission, or only incidental programme costs (materials, trips). **Not resolved; must be phoned** to 365-282-6032 / inclusionservices@ajax.ca before a row asserts either way.
- **The honest summary for the ledger:** of the eight, **Clarington and Oshawa publish an explicit policy** (Phase A), **Whitby publishes free admission for a family-provided worker in registered programs** (this sweep), **Ajax publishes a cost-bearing sentence that needs a phone call** (this sweep), **Pickering implies admission for the Exceptionalities camp only**, and the three rural townships are covered by the sub-agent record. **The general drop-in / Access 2 admission question remains open in six of eight.**

---

## Late additions from by-law and fee-schedule enumeration

### ⭐ Whitby — wheelchair-accessible taxicab owner licence fee is **$0.00**
- **What it is:** Whitby charges nothing to licence a wheelchair-accessible taxicab, while charging $203.00 for a standard one.
- **Who runs it:** Town of Whitby, By-law Services — **municipal**.
- **Disability hook (quoted from the fee schedule):** "**BYL- 11 Wheelchair Accessible Taxicab Owner — Per Vehicle — No — $0.00 — 01-Jan**", set directly against "BYL- 10 **Taxicab Owner** Per Vehicle No **$203.00** 01-Jan" and "BYL- 8 Taxicab Broker Per Licence No $203.00."
- **Why it belongs in the ledger even though it is not a family benefit:** it is a **supply-side municipal lever on accessible transportation**, and it pairs with a second one found on Whitby's accessibility page — "A **$10,000 Accessibility Improvement Grant** (matching dollars) was awarded to **Circle Taxi** to assist with **continuing accessible taxi service for the residents of Whitby**." **Whitby uses both a fee waiver and a grant to keep accessible taxis running.** For a Durham family, the practical fact is: **Whitby has a named accessible taxi operator (Circle Taxi) that the Town actively subsidises**, and accessible taxi owners pay no licence fee.
- **A neat funding loop worth recording:** the same fee schedule prices "**BYL- 12 TNC Broker Per Licence No $16,132.00**" (Transportation Network Company — Uber/Lyft), and Whitby's accessibility page states the Accessibility Improvement Grant is "**Funded by Transportation Network Companies (TNCs) operating in Whitby**." The ride-hailing licence revenue funds the accessibility grants.
- **URLs:** by-law landing page `https://www.whitby.ca/media-manager/media-pages/by-laws/fees-for-services-and-activities-by-law/` — **LOADED-OK** (200, 69,720 b) · the by-law itself, **Fees and Charges By-law 7220-17 (consolidation)**, `https://media-003-ca.cdn.govstack.com/whitby-ca/media/qn4ida1s/7220-17_fees-and-charges-by-law_consolidation.pdf` — **LOADED-OK** (200, `application/pdf`, **1,337,509 bytes, 78 pages**), text extracted locally with `pypdf`.
- **Confidence:** **high** — read off the council-approved fee schedule itself.
- **Modality + provenance:** `01_municipal`; whitby.ca sitemap → by-law media page → **CDN origin PDF** (note the `media-003-ca.cdn.govstack.com` origin, which is the pattern the finder brief predicts survives site rebuilds).

### ⚠ VERIFIED ABSENCE — Whitby's fee by-law carries NO support-person / attendant admission provision
- **Grain:** the **complete council-approved fee schedule** for the Town of Whitby — Fees and Charges By-law **7220-17**, consolidation, **all 78 pages**.
- **Method:** downloaded the by-law PDF and **enumerated every page's extracted text**, searching for `support person` · `attendant` · `Access 2` · `inclusion` · `caregiver` · `companion` · `disab` · `accessib` · `subsid`. This is an enumeration of the register, not a keyword probe of a web page.
- **Result:** **zero hits** for `support person`, `Access 2`, `inclusion`, `caregiver`, `companion`, `disab` and `subsid` anywhere in the 78 pages. The only `attendant` hit is "Body-Rub **Attendant** Per Licence" (a licensing category, not a disability provision); the only `accessib` hit is the wheelchair-accessible taxicab line above.
- **Conclusion, stated at its grain:** **Whitby's fee by-law does not create a support-person or attendant free-admission entitlement, and does not price a disability concession or an inclusion service.** Whitby's *only* published free-admission provision is the Inclusion Services page's "The worker is admitted to the program free of charge," which covers a **family-provided outside support worker in a registered program** — it is a departmental practice statement, **not a council-approved fee provision**.
- **⚠ What this does NOT settle:** whether Whitby honours **Access 2 at a drop-in counter**. A by-law silence is not a counter practice, and the finder brief's measured lesson is that a universal or discretionary practice is not an absence. **Still needs a phone call** to 905-430-4300 / 905-655-2010.

### ⚠ Ajax property tax — Phase A's "none published" CONFIRMED first-party
- **Grain:** `https://ajax.ca/life-in-ajax/town-services/property-tax-services/` — the Town's own property tax service page.
- **Method:** full body read (**HTTP 200, 193,553 bytes**) keyword-scanned for `rebate` · `relief` · `deferral` · `disabilit` · `low income` · `senior` · `assistance` · `hardship` · `319` · `357` · `365`.
- **Result:** **no low-income, disability, seniors, rebate, relief or deferral content of any kind.** The only `assistance` hit is bank-payee help text ("please contact your financial institution to ask for assistance"); the only `365` hit is a phone number (the Stormwater Team at 365-282-6239).
- **Conclusion:** **Ajax publishes no local property-tax grant, rebate or deferral for low-income persons with disabilities** on its property tax page. This confirms Phase A at a grain Phase A did not have.
- **⚠ Still open (Phase A question #8):** whether Ajax nonetheless **administers the region-wide deferral**. The Region states local municipalities administer it, and Whitby, Pickering and Oshawa publish it — **Ajax publishes no deferral page at all.** A silence on a service page is not proof the Town does not administer it on request. Not asserted either way.
- **Note for the ledger:** Ajax does publish `.../aging-well-in-ajax/senior-financial-assistance-benefits/` — but the URL and title are **65+-framed**, and per the finder brief's rule a URL path is not eligibility, so this page should be read for prose before anyone concludes it is seniors-only. **I did not read it; flagged.**

### ⭐ Community Development Council Durham — the LOCAL INTAKE AGENT for LEAP, surfaced from a municipal page
- **What it is:** the Durham intake agency for the **Low-income Energy Assistance Program (LEAP)** — a one-time emergency grant against an electricity or natural gas bill for a household facing shut-off.
- **Who runs it:** **Community Development Council Durham** — **charity / local delivery agent of a provincially-mandated utility programme**. Per the finder brief, a federal/provincial programme is already carried but **its local delivery agent for this area IS a candidate** — this is exactly that case.
- **Which municipality:** surfaced on the **Town of Ajax** site; the agency is **Durham-wide**, not Ajax-only. Stated explicitly as a body serving this area.
- **Disability hook:** ⚠ **LEAP itself is income-based with no disability test in the quoted text.** It earns its place as **the utility-relief door for Durham**, which is one of the sweep's named targets, and because energy-cost shocks bite hardest on households running medical equipment or with a member at home all day. **Flagged as needing a disability hook confirmed at the agency before a row ships** — on the municipal page's wording alone it is routing knowledge, not a disability row.
- **Cost / value:** "**One-time grant** toward electricity or natural gas bill for those facing service shut-off."
- **How to apply:** "**Community Development Council Durham is the local intake agency that offers this program.**"
- **URLs:** `https://ajax.ca/life-in-ajax/town-services/aging-well-in-ajax/senior-financial-assistance-benefits/` — **LOADED-OK** (200, 145,825 bytes).
- **Already carried?** `grep -i "Community Development Council Durham"` → **0 hits**. Also **0 hits** for "LEAP", "Low-income Energy Assistance" and "Ontario Electricity Support" in `data/programs.csv` — ⚠ **the energy-affordability layer appears to be absent from Layer 1 entirely**, which is a breadth observation for the orchestrator rather than a Durham-specific one.
- **Confidence:** **high** that the page says this; **medium** on scope until the agency's own surface is read.
- **⚠ Note on this page and the URL-path rule:** the page sits at `/aging-well-in-ajax/senior-financial-assistance-benefits/` and I read it **precisely because the finder brief forbids reading a URL path as eligibility**. Having read the prose: **most of it genuinely is 60+/65+ framed** (water-bill payment arrangements "for customers 60 years of age or older"; Enbridge monthly billing "for customers 65 years and older"; the Ontario Senior Homeowners' Property Tax Grant), **but LEAP and OESP are not age-gated** and would have been lost to a path-based filter. The rule paid out here.

### Cross-modality leads surfaced from municipal pages (I am blind to the other modalities — passing these through, not claiming them)
From Ajax's Community & Social Supports page (**LOADED-OK**, 200, 203,580 bytes) and Whitby's
Community Supports page. Each carries its repo grep result:

| body | what the municipal page says it does | repo grep |
|---|---|---|
| **Community Living Durham North** | "Community development services and programs" — a developmental-services provider | **0 hits** — new |
| **Durham Mental Health Services** | "Support and Advocacy, Housing Programs" | **0 hits** — new |
| **Durham Community Health Centre (formerly Carea CHC)** | "Health supports and community development services and programs" | ⚠ **see the grep trap below** |
| **Community Development Council Durham** | LEAP local intake agency | **0 hits** — new |
| **Community Care Durham – Whitby**, 20 Sunray St, L1N 8Y3 | food supports (its wider remit is disability/aging services) | **0 hits** — new |
| **Brain Injury Association of Durham** | "Homelessness Prevention by the Brain Injury Association of Durham" | ⚠ **1 hit, WRONG BODY** — the carried row is `loc_hbia, Hamilton Brain Injury Association` |
| **Autism Home Base Durham** | runs the "Lived Experience Autism Program" that Whitby recreation staff trained through | **0 hits** — new |
| **Circle Taxi** | accessible taxi service in Whitby, Town-grant-supported | **0 hits** — new |

⚠ **A GREP TRAP WORTH RECORDING FOR THE NEXT AGENT.** `grep -i "Carea" data/` returned **3 hits**,
which reads as "already carried." **All three are false positives** — the substring sits inside
`health**carea**thome.ca` in three Ontario Health atHome rows:
`"healthcareathome.ca redirects here"` / `"healthcareathome.ca 301s to ontariohealthathome.ca"`.
**Durham Community Health Centre / Carea is NOT carried.** A short org name grepped against a CSV
full of URLs will produce phantom matches; the de-duplication check must **read the matched line**,
not count it. (Timestamp guard: `git log --oneline -3 -- data/local_resources.csv` →
`268670f`, `8199bb6`, `5553ce9` — actively maintained, so the zero results are current.)

Out of scope and deliberately not swept (recorded in one line each per the brief): Ajax's and
Whitby's pages list a large homelessness / food-bank / gender-based-violence provider set
(Cornerstone, North House, John Howard Society of Durham Region, Herizon House, YWCA Durham,
Durham Youth Services, Welcome Centre Immigrant Services, Salvation Army, Feed the Need in
Durham, The Market, Christian Faith Outreach Centre). **Generic low-income or non-disability
services with no disability hook = routing knowledge, not rows.** Also noted and not pursued:
Ajax **Crisis Care Facility By-law #92-2025** (approved 8 December 2025) and the **Ajax Locker
Program** (administered by Salvation Army Hope, 905-427-7123) — homelessness infrastructure.

### ⭐⭐ Whitby policy MS-410 — an ODSP recipient qualifies for 100%, and the web page does not say so
Reading the council-approved policy rather than the web page changes the answer for the most
common Durham case a caregiver will present with. **Both sides quoted.**

- **The policy, verbatim (Recreation Fee Assistance Policy, Policy Number MS 410, 2 pages):**
  > "**1.1** Fee Assistance will be provided based on financial need **and availability of funds** under one of the following two categories:
  > **a) Currently receiving Ontario Works or Ontario Disability Support Program AND/OR the total family income is below the Low Income Cut-offs; fee assistance of 100% will be provided.**
  > **b)** Total family income is within 25% of Low-Income Cut-Offs; fee assistance of **50%** will be provided."
  > "**1.2** Approval will be given for one eligible* municipal recrea[tion]…"

- **The web page, by contrast**, presents the two tiers purely as an **income table** ("This chart shows the maximum household income to qualify… You will receive either 100% coverage or 50% coverage… if you meet these values") and mentions ODSP only in the *proof of income* list — "Most current Government Social Assistance statement through Ontario Works or Ontario Disability Support Program listing eligible family members."

- **⚠ The difference, and why it matters:** on the **policy's** wording, **currently receiving ODSP is by itself a qualifying route to the 100% tier** — the "and/or" makes ODSP receipt an independent alternative to being under LICO. On the **web page's** wording, a family would reasonably conclude they must fall under the published income figure (e.g. $27,478 for a household of one) and that the ODSP statement is merely how they prove it. **An ODSP household in Whitby should be told they qualify for 100% coverage on their ODSP statement.** This is the single most useful correction in the Whitby set.

- **⚠ A rationing condition the web page omits entirely:** the policy conditions assistance on "**availability of funds**." The web page promises coverage to anyone meeting the income test with no funding caveat.

- **URLs:** policy landing page `https://www.whitby.ca/media-manager/media-pages/policies/municipal-services/ms-410-recreation-fee-assistance-policy/` — **LOADED-OK** (200, 70,167 b) · policy PDF `https://www.whitby.ca/media/dhehrv1m/ms-410-recreation-fee-assistance-policy.pdf` — **LOADED-OK** (200, `application/pdf`, **150,269 bytes, 2 pages**), extracted with `pypdf`.
  ⚠ **Fetch note for the next agent:** the PDF href on the landing page is **root-relative** (`/media/dhehrv1m/…`), so a naive harvester passes `curl` a hostless URL and gets `curl: (3) URL rejected: No host part in the URL` — which is easy to misread as a dead link. Prefixing `https://www.whitby.ca` resolves it at 200. (The Fees and Charges by-law, by contrast, exposed an **absolute CDN** href at `media-003-ca.cdn.govstack.com`. **Whitby emits both forms on the same site.**)
- **Confidence:** **high** — read from the council-approved policy document.
- **Modality + provenance:** `01_municipal`; whitby.ca sitemap → **policy library** branch → landing page → PDF.

### ⚠ Second register enumerated, same result — MS-410 also carries NO support-person provision
Searched the full MS-410 text for `support person` · `attendant` · `Access 2` · `drop-in` ·
`drop in` · `admission` · `inclusion` — **zero hits**; the only match in the whole policy was
`disab` inside "Ontario **Disab**ility Support Program."

**So the Whitby support-person question has now been tested against TWO council-approved registers
and neither creates an entitlement:**
1. **Fees and Charges By-law 7220-17**, all **78 pages** enumerated — no support-person, Access 2, inclusion, caregiver, companion or disability-concession line.
2. **Recreation Fee Assistance Policy MS-410**, both pages — same, nothing.

**The honest conclusion, at its grain:** Whitby's free support-person admission exists **only** as
a departmental practice statement on the Inclusion Services web page ("The worker is admitted to
the program free of charge"), scoped to a **family-provided outside worker in a registered
program**. **It is not backed by by-law or policy, and neither register addresses drop-in or
Access 2 admission at all.** That remains an unpublished-policy gap for Whitby and still needs a
phone call — 905-430-4300 or the recreation subsidy line 905-655-2010.
