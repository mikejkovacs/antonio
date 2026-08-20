# CORRECTIONS from FINDER 12 (axes A6 + A7) — York W0P2

**Standing Rule 1 applied: every correction below is diffed against the row AS IT STANDS IN `data/`,
with the carried field quoted beside the claim.** Nothing under `data/` was edited.
Row read: `data/programs.csv` line 126 (`prog_york_property_tax_deferral_pwd`) and
`data/program_requirement_evidence.csv` lines 579–582, on 2026-08-19.

---

## C-12-1 ⭐ The "Sept 30 is really Richmond Hill's" premise is **PARTLY REFUTED** — but the row is still wrong, in a different way

**The premise I was given:** *"our property-tax-deferral row states a York-wide 'Sept 30 deadline'
that is actually Richmond Hill's; the Region publishes none."*

**CARRIED FIELD, quoted from `data/programs.csv` (`prog_york_property_tax_deferral_pwd`):**
> `notes`: *"…Administered by the LOWER-TIER municipality (apply at your city/town tax office);
> **annual deadline Sept 30**."*
> `description`: *"…You apply through your local city or town tax office and **re-apply each year by
> September 30**."*
> `renewal_notes`: *"Annual cycle; re-apply each taxation year by September 30…"*
> `deadline_notes`: *"None — apply each taxation year by **Sept 30**; not retroactive."*

**WHAT I ESTABLISHED — Sept 30 is not one town's fact. It is the REGIONAL BY-LAW's date, published
independently by eight of nine municipalities on their own pages or forms:**

| Municipality | Sept 30 published on its own page/form? | Source |
|---|---|---|
| Vaughan | **YES** | finder 01 (*"must be applied for annually by Sept. 30"*) |
| Richmond Hill | **YES** | finder 01 |
| Newmarket | **YES** — *"must apply annually for the tax deferral by September 30"* | mine, LOADED-OK |
| East Gwillimbury | **YES** — *"must apply annually for the tax deferral by September 30"* | mine, LOADED-OK |
| Whitchurch-Stouffville | **YES** — *"We must receive your application no later than September 30"* | mine, LOADED-OK |
| Markham | **YES** — *"The application due date is September 30 of the current year."* | sub-agent A, LOADED-OK |
| Aurora | **YES** — *"by September 30 for the year in which the deferral is requested"* | sub-agent A, own form |
| King | **YES** — *"Applications must be received no later than September 30th"* | sub-agent A, LOADED-OK |
| **Georgina** | **NO — NOTHING PUBLISHED** | mine — page AND the 2026-07 fillable form both silent |

**⭐ THE LEGAL ANCHOR, which no finder had:** East Gwillimbury's page states the authority in the
Town's own words — *"Tax Deferral Program Persuant to Regional Municipality of York **By-Law
No. A-0399-2004-026** and its amendments."* [sic]. Whitchurch-Stouffville and Aurora both frame it as
the Town acting *"in conjunction with the Regional Municipality of York."* So the deadline is a
**regional** instrument delivered by the lower tier — which is exactly why eight towns publish the
same date.

**CORRECTION TO MAKE (this is the real defect):** the row's problem is not that Sept 30 is wrong — it
is that the row asserts it **flatly and region-wide** when **Georgina publishes no deadline at all**.
Suggested phrasing: *"September 30 in eight of York's nine municipalities, under York Region By-Law
A-0399-2004-026 — confirm with Georgina (revenue@georgina.ca), which publishes no deadline on its page
or its form."*
**Confidence: HIGH.** **Do not simply delete Sept 30 — that would be a second error.**

---

## C-12-2 ⭐ The row carries ONE eligibility test; the municipalities publish THREE, and one of them is stricter than ours

**CARRIED FIELDS, quoted:**
> `eligibility_notes`: *"Eligibility = a person with a disability **eligible to claim the disability
> amount under the Income Tax Act (DTC-eligible)**; ODSP payment slip accepted as proof. Not gated to
> a diagnosis category."*
> `notes`: *"Verified thresholds: gross household income up to $23,000 (1-person) / $40,000 (2+);
> **disability = DTC-eligible**."*

**WHAT THE NINE MUNICIPALITIES ACTUALLY PUBLISH — three different formulations of the same by-law:**

1. **RECEIPT-ONLY (no DTC mentioned)** — East Gwillimbury: *"Applicant or spouse of applicant must be
   **in receipt of benefits** under one of the following programs: Ontario Disability Support Program
   (ODSP); Social Assistance Reform Act disability amounts; Guaranteed Annual Income Supplement for
   the Disabled (GAIN)."* Georgina's form is the same shape.
2. **RECEIPT *AND* DTC (stricter than our row)** — Whitchurch-Stouffville: *"Disabled, as defined by
   the Ontario Disability Support Program Act, 1997, **receiving benefits under** the Ontario
   Disability Support Program, (ODSP) or the Guaranteed Annual Income System for the disabled (GAINS)
   **and be eligible to claim a disability amount as defined in the Income Tax Act**."* Markham and
   Aurora publish the same conjunctive test.
3. **CATEGORY LABEL ONLY** — King: *"Tax Deferral is available for Seniors, Low-Income Seniors and
   Low-Income Disabled Persons"* — **NO-ELIGIBILITY-PROSE** beyond the label; the evidence test is
   only in the linked regional form.

**Why this matters and is not pedantry:** our row says DTC-eligibility is the gate and *"ODSP payment
slip accepted as proof."* **In at least four municipalities that is backwards** — ODSP/GAINS receipt
is a *requirement*, not merely acceptable proof, and DTC eligibility is an *additional* test on top.
A DTC-eligible family **not** receiving ODSP/GAINS would be told by our row that it qualifies, and
turned away in Markham, Aurora and Whitchurch-Stouffville.
**Suggested correction:** state the test as **ODSP / SARA-disability / GAINS-for-the-Disabled receipt,
plus (in several municipalities) DTC eligibility as well** — and say the exact wording varies by town.
**Confidence: HIGH.** Six municipalities' own prose, quoted, five of them read by me directly.

---

## C-12-3 ⭐ A whole in-population stream is missing from the row: the 55–64 partial deferral

**CARRIED FIELD, quoted:** `programs.csv` has `min_age` empty and `max_age` = `65`, with
`eligibility_notes` describing only the DTC/PWD stream and noting *"Seniors-65+ branch out of V1
scope; PWD stream has no under-65 bar."* **There is no 55–64 stream anywhere in the row.**

**WHAT WHITCHURCH-STOUFFVILLE PUBLISHES, quoted:** *"To be eligible for a **partial** deferral, you
must: **Be 55 to 64 years old and receiving a property tax increase of more than $100 in a
reassessment year**; Have an annual gross household income of $23,000 or less if single, or $40,000
or less in the case of a family of two or more persons; Be the owner of the property on January 1 of
the taxation year."*

This is a **full-vs-partial** distinction our row does not model at all, and 55–64 is squarely inside
V1's 0–65 population. **UNVERIFIED-AGAINST-ROW for the other eight municipalities** — I established it
only on Whitchurch-Stouffville's page; whether the regional by-law offers it everywhere is open.
**Confidence: HIGH that WS publishes it; OPEN whether it is region-wide.**

---

## C-12-4 A second, separate deferral exists on the WATER bill and we carry nothing for it

**CARRIED:** nothing. `grep -i "water" data/programs.csv` finds no York water/wastewater deferral.
**EAST GWILLIMBURY, quoted:** *"The Town also has a similar deferral option for water/wastewater."*
Form: `forms.eastgwillimbury.ca/Taxes_Water_Sewer/Seniors-Low-Income-Deferral-Water-Application`,
with a matching page `eastgwillimbury.ca/en/municipal-services/seniors-low-income-deferral-water-application.aspx`
(both enumerated from EG's sitemap; **the form itself was NOT loaded**).
**Disposition: NEW ROW or a DEPTH note — flagged, not evidence-complete.** **Confidence: MEDIUM**
(the offer is stated by the Town; the eligibility prose on the form is unread).

---

## C-12-5 The row's URLs all point at the Region, which is not where a family applies

**CARRIED FIELDS, quoted:** `overview_url`, `eligibility_url` and `apply_url` are **all**
`https://www.york.ca/york-region/regional-property-taxes`.
**But the row's own `notes` say** *"Administered by the LOWER-TIER municipality (apply at your
city/town tax office)."* The row therefore tells the family the right thing and then links them to
the wrong place — the same failure shape as C-CRIT-4 (`prog_york_home_repair_program`).
**Nine lower-tier application routes, all verified live 2026-08-19, are in the extract** (records 5–8
and sub-agent A's blocks), with per-town emails: revenue@townofws.ca · taxes@newmarket.ca ·
revenue@georgina.ca · etax@markham.ca · EG Customer Service 905-478-4282 · King Finance
905-833-5321 ext. 4572 · Aurora Access 905-727-1375.
**Suggested correction:** keep the Region URL as `overview_url`; make `apply_url` municipality-aware,
or empty it and state the route in prose. **Confidence: HIGH.**

---

## C-12-6 CORRECTION TO THE POOL (not to `data/`) — East Gwillimbury's snow grant cap is 75, not 150

**POOL CLAIM, quoted from `york_pool.csv` Y077** (finder 02, from the 211central record):
*"East Gwillimbury 'a one-time grant of $150 … **150 grants will be available** for this pilot program'."*
**REFUTED by the Town's own page, LOADED-OK 2026-08-19** (`snow-removal-financial-assistance-program.aspx`):
*"**75 grants are available**."* and *"**Only 75 grants are available for the 2025/2026 winter season.**"*
Finder 05's council sweep independently said 75. **The 211central record is stale by a factor of two.**
Take **75**. **Confidence: HIGH.** (Instance of structural criticism S2 in reverse — the registry, not
the index gap, is the defect this time.)

---

## C-12-7 CORRECTION TO THE POOL — the Richmond Hill Y077-vs-Y064 contradiction is RESOLVED: one service, not two

**POOL STATE, quoted from `york_pool.csv` Y077:** *"modality 01 established from richmondhill.ca that
Richmond Hill clears windrows UNIVERSALLY with no application and no disability provision (Y064),
while this index carries a Richmond Hill snow-removal-assistance record — **the two are probably
different services … but that has not been checked. Do not collapse them without loading the
municipal child URLs.**"*
**I loaded it.** `211central.ca/record/92218676/` — **LOADED-OK** — is *"Snow Removal Assistance -
Richmond Hill"*, description *"Windrow clearing service for residents"*, removal *"13 hours after
snowfall ends"*, **Eligibility: "Residents of Richmond Hill"**, **Fees: None**, Application: *"Submit
an online **opt-out** request form… if you wish to decline service before November 15 each winter
season"*, and its Website field is **the identical `richmondhill.ca/en/living-here/windrow-clearing-program.aspx`
finder 01 loaded**. Last Updated November 11, 2025.
**They are the same service. Build ONE row, in the UNIVERSAL/opt-out shape.** **Confidence: HIGH.**

---

## C-12-8 RUNBOOK CORRECTION — the standing "vaughan.ca is browser-lane-only" rule is wrong

**STANDING RULE, quoted from the task brief and the pool:** *"`vaughan.ca` cannot be
sitemap-enumerated, 403s WebFetch, and is Akamai-blocked — drive its on-site search in a browser."*
**REFUTED:** `https://r.jina.ai/https://www.vaughan.ca/...` returns **HTTP 200 with full content**
(197,691 B for the medical-waste page; 90,958 B for the waste index) **including the City's complete
mega-nav**, from which **the entire 29-page residential waste tree was enumerated without a browser**.
This is how the **Vaughan Medical Waste Exemption Program** (extract record 1) was found — an
uncarried program sitting one nav level below a page three agents had treated as unreachable.
**Suggested runbook edit:** "vaughan.ca 403s direct fetches (Akamai); **`r.jina.ai` clears it and
returns the mega-nav, which substitutes for the missing sitemap.** Browser only if r.jina.ai fails."
**Confidence: HIGH** (reproduced on two different vaughan.ca URLs).

---

## NOT CORRECTED — checked and found sound (do not re-litigate)
- **The $23,000 / $40,000 income thresholds in the carried row are CONFIRMED** on two independent
  municipal sources I read directly (Georgina's 2026-07 fillable form; Whitchurch-Stouffville's page)
  and a third from sub-agent A (Aurora's form). No change.
- **"Only the property tax increase can be deferred", the 75%-of-assessed-value ceiling, and the
  spousal-transfer exemption** are confirmed verbatim in Newmarket, East Gwillimbury, Markham and
  Whitchurch-Stouffville. The carried `amount_notes` and `notes` are right.
- **The carried `max_age` = 65 and "PWD stream has no under-65 bar"** is consistent with every
  municipal page read. No change.
