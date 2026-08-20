# York TIER-2 BUILD REPORT — what shipped, what did not, and why

**Written 2026-08-20 (session R1).** Files produced:
`scripts/add_w0p2_york_tier2_rows.py` · `scripts/apply_w0p2_york_tier2_edits.py`.
Nothing under `data/` was touched, `regenerate_artifacts.sh` was not run, nothing was committed.

**York's label is SWEPT, NOT CONVERGED and this build inherits it.** Nothing here makes York
complete. §C is still unverified, the phone ledger is still 20 items, and the two structural
open threads (Margaret Bahen's five unnamed partner hospices; YRDSB's six CTEP agencies and nine
locations) are still open.

---

## Totals

| | count |
|---|---|
| programs authored | **39** |
| local_resources authored | **12** |
| edits | **1** (a demotion, not an append) |
| **rows total** | **51** |
| estimated tokens added | **~33.6K** (measured 658/row across all fields; served fields are a subset, so the real slice delta is lower) |
| York slice projection | 55,396 + ~33.6K ≈ **~89K** — inside the 90K warn and well inside the 120K fail |

---

## Per-class breakdown

| class | shipped | not shipped |
|---|---|---|
| **§A BUDGET** | **46 rows** — the nine windrow rows, three of the four §A2 rows, the whole §A3 board ladder (10 rows + 2 routing/advocacy resources), §A4's nine hospice/bereavement/sport resources + Circle of Care, §A5's inclusion/waste/parking layer (9) and six library rows | Vaughan Public Libraries' four collections (see below); Markham's no-bag-limit (REJECT as a row, shipped as prose); §A6 in full (provincial / cross-area, belongs to a core batch) |
| **§B EVIDENCE — closed by a load** | **4 items**: Y143 Child Care Fee Subsidy · Kayla's Children Centre · Cortellucci Hospice Vaughan's eligibility re-quote · the three blocked windrow doors (Richmond Hill, Newmarket, Vaughan) | — |
| **§B EVIDENCE — load run, did NOT close** | — | **YCDSB PEP's `pep@ycdsb.ca`** (see below). PEP itself shipped; the email did not. |
| **§B — ruled out before this build** | — | ADAPT · Y404 Vaughan meter-rate taxis · Y407 sensory-kit absence · Y080 Kinark · Y398 Vaughan PL |
| **§C UNVERIFIED — verified and shipped** | **0** | — |
| **§C UNVERIFIED — left shelved** | — | **all of it**, unchanged. Not promoted on the register's disposition. |
| **§D PHONE** | **0** (correctly) | all 20 stay PHONE. Nothing was invented around them. |

---

## §B — the loads I ran, and what each returned

| item | load | result |
|---|---|---|
| **Richmond Hill windrow** | `richmondhill.ca/sitemap.xml` → `richmondhill.ca/en/living-here/windrow-clearing-program.aspx`, HTTP 200, 139,886 B | ✅ **CLOSED.** The page MOVED; the old `/en/find-or-learn-about/Windrow-Clearing-Program.aspx` 404 was never a discontinuation. New URL is in the City's own sitemap. Recovered more than the shelf had: "50,000+ local, residential driveways", the two-hour start / 13-hour completion, "a minimum of one car width", "we do not clear to bare pavement", the reflective driveway marker, "Once you have opted out for the season, you cannot opt back in", and the winter 2025/26 deadline having passed with no 2026/27 window announced. |
| **Newmarket windrow** | `newmarket.ca/roads-transportation/roads-sidewalks/snow-removal` (200, 176,125 B) → `heynewmarket.ca/Windrows` (200, 72,543 B) | ✅ **CLOSED, and it is richer than "Sept 1-30".** Newmarket turns out to be the only **means-tested** windrow programme in York, with a **100-applicant cap**, first come first served, and a disability route that runs on **ODSP receipt instead of an income document**. |
| **Vaughan windrow** | `vaughan.ca` 403 on every fetch lane including `/sitemap.xml`; loaded in **Chrome** via the City's own site search → `/residential/roads-and-traffic/roads/winter-maintenance/windrow-clearing` | ✅ **CLOSED.** First-party URL now stored. And it **corrects** the third-party record: the City's own page says the machines "can only clear a portion of the driveway entrance" and **publishes no 80 per cent figure at all**. |
| **Y143 Child Care Fee Subsidy** | `york.ca/support/financial-assistance/child-care-fee-subsidy`, HTTP 200, 233,244 B / 27,266 chars | ✅ **CLOSED.** Every load-bearing sentence matched today's body: the exceptional-circumstance clause, the 15-business-day appeal, the 60-day document deadline, Form CCS 6 and CCS 24, the income-limit table and the priority clause. |
| **Kayla's Children Centre** (test 5: no door) | `kaylaschildrencentre.org/about/` and `/contact/`, both HTTP 200 | ✅ **CLOSED.** 36 Atkinson Avenue, Thornhill ON L4J 8C9 · (905) 738-5542 · office@kaylas.org / office@kaylaschildrencentre.org · Charitable Reg. 12646 2332 RR0001 · `/about/` page-dated **2026-05-28**, footer © 2026. ⚠ **The obvious spelling does not resolve**: `kaylaschildrenscentre.com` is NXDOMAIN. Confirms the TLD/spelling-guess rule — one wrong character reads as a dead organisation. |
| **Cortellucci Hospice Vaughan** (test 4: eligibility inherited, not re-quoted) | `hospicevaughan.com/` and `/community-services/`, both HTTP 200 | ✅ **CLOSED.** Re-quoted first-party: *"Our programs and services are provided to people of all ages, free of charge."* Address, three phones and both referral faxes confirmed. ⚠ The circulating child-and-youth stream *"18 years or younger"* **did not appear** on either page and is **not carried**. |
| **YCDSB PEP `pep@ycdsb.ca`** | `ycdsb.ca/programs-services/special-education/secondary-transition/` (200, 272,177 B) · `ycdsb.ca/?s=Pathways+to+EmployABILITY` (200) · the board's own PEP flyer PDF pulled from its Google Drive link (200, 1,232,180 B, 2 pp, extracted with `pypdf`) | ⛔ **DID NOT CLOSE.** `pep@ycdsb` has **zero occurrences** on all three surfaces; the flyer's "FOR FURTHER INFORMATION, PLEASE CONTACT:" block extracts empty (it is an image). **The address is not shipped.** PEP itself DID clear: its eligibility is verbatim first-party from the board's own flyer, and its currency rests on a **separate, dated board news post of May 15, 2025** naming the programme. The row ships at **medium** and routes through the school, not through an email nobody can verify. |
| **Vaughan Fire VPR** | verified against `data/programs.csv`, not re-authored | ✅ **CONFIRMED ALREADY SHIPPED.** `prog_yrp_vulnerable_person_registry` carries both load-bearing facts verbatim in `notes`: *"Please note: the City's registry is separate from York Regional Police's registry"* (register TWICE) and *"update this information annually as the list is retained for a period of one year from the date received"*. **No new row, no edit.** |

---

## Items NOT shipped, one line each

| item | why |
|---|---|
| **ADAPT (transportation)** | No operator, catchment, gate, contact or URL exists in any verification file. A name is not a row. |
| **Y404 Vaughan accessible taxis at meter rate** | NV-HOLD + PHONE. The sentence is historical (*"was the first municipality... to provide"*) and the rendered page carries no broker, operator or booking number. A wheelchair user is the worst family to hand a dead end. |
| **Y407 "no sensory kit in eight of nine libraries"** | ⛔ REFUTED at any count; two false absences measured. Needs a Lendery-scoped re-sweep, out of scope. **Not encoded anywhere**, including as a softened version. |
| **Y080 Kinark's York sites** | The required rebuild (drop Thornhill, drop the clinician count, delete SLP/OT/Psychological Assessment, re-verify four sites first-party) was not done, so no Kinark York row ships. |
| **Y398 Vaughan Public Libraries' four collections** | The verifier upheld LOW on currency and `confidence: low` does not ship. It is depth on a row we do not carry, so there was nothing to attach it to. Stays shelved. |
| **Y322 Markham's no-bag-limit** | REJECT as a row (no application, no gate, no administering decision) and MUST-CARRY as prose — it ships inside `prog_vaughan_medical_waste_exemption`'s notes, because "Markham has no medical-waste exemption" would be true and useless. |
| **Y224 CHATS Meals on Wheels** | PHONE. Test 4 fails on the operator's own site — zero occurrences of "disabilit" or "eligib" — and the disability limb exists only in a funder's registry record. Carried as a **warning** inside the Circle of Care row, not as a row. |
| **Y225 Langar Seva · Y311 Doane House** | NV-HOLD: neither has a first-party dated artifact from 2025 or 2026. Doane routes to `info@myhospice.ca`, which is noted on the Margaret Bahen row. |
| **§A6 in full** (Extended Health Benefit · LTC Rate Reduction · Caledon/Dufferin Project Lifesaver · the CWELCC camp mechanic) | Provincial or cross-area. They render into the shared core, so they belong to a core batch with a core gate, not to an area build. The CWELCC mechanic is flagged by name inside the Kayla's row as a question to ask, not as a York fact. |
| **§C in full** | UNVERIFIED, and shelved as unverified. No §C item was promoted on the register's disposition. |

---

## Contradictions resolved, with the quote from each side

**1. YRDSB PEAK eligibility — NOT resolved, and both sides ship. This was a ruling, not a judgment call.**
- Web page (`/student-support/special-education/work-experience-program`): *"having an identification of a **Mild Intellectual Disability or Developmental Disability or Autism**"*
- Brochure PDF (`www2.yrdsb.ca/sites/default/files/2025-01/PEAK%20Brochure.pdf`): *"Identified with an **Intellectual Disability or Autism**"*

Both are in `prog_yrdsb_peak`'s `diagnosis_gate_notes` with the conflict named and the family sent to
the school to settle it. The same two sources also disagree on hours — *"4-5 hours per day 5 days per
week"* vs *"four hours per day and four or five days a week"* — and both are carried.

**2. Vaughan windrow — the third-party record vs the City's own page. RESOLVED to the City.**
- Third party (`centralhealthline.ca` record): *"windrow machines clear about **80 per cent** of snow left by plows at the end of the driveway **within four hours**"*
- City of Vaughan, own page, read in Chrome today: *"they can only clear **a portion of the driveway entrance** – residual amounts of snow may be left behind"* … *"The windrow-clearing service is completed **up to four hours after a snowplow has passed**."*

The 80 per cent figure is **not carried**. The four-hour figure is, in the City's own phrasing.
The same third-party record's address error (*"2141 Major Mackenzie Dr **Newmarket**, ON L6A 1T1"*)
is recorded and not propagated — the postal code adjudicates it.

**3. Y151's name — three live names and one dead one. RESOLVED by shipping all three as aliases.**
- Region's page heading: *"Housing York Inc. Social Work Program"*
- Brochure heading: *"Social Work Program for Housing York Inc. Residents"*
- Brochure PDF `/Title`: *"York Region's Community Housing Social Worker Program"*
- Earlier sweep: *"Housing Support Services (HSS)"* — **on neither source today; never shipped.**

**4. Community Housing Family Support Worker catchment — NOT resolved, and said so in the row.**
- Web page: *"individuals and families who live in **community housing** across York Region"*
- Intake form 23-2056: *"Households must: **Live in York Region**"* — no housing condition.

Row ships at `medium` with the contradiction stated, because the difference decides whether a
private-market York family with a disabled member can use it.

**5. King's snow page contradicts itself, and the order on the page is the trap.**
- *"The Township does not have a windrow clearing program."*
- *"How do I sign up for the Senior Snow Removal Assistance Program? The Township of King can assist by providing services to senior citizens and persons with disabilities."*

The row leads with the second sentence and explains the first, because a caregiver reading top-down
concludes no help exists and stops.

**6. YCDSB SEAC membership — the count. RESOLVED to "five York bodies plus a pointer to the Region".**
The live page names **nine** organisations. Four do not belong in an answer to a York family: **ABC
Ontario** is a giftedness body with no York chapter (giftedness is an Education Act exceptionality,
not a disability — REJECT on the disability-relevance rule); **Easter Seals Ontario** (M3C 3N6) and
**Inclusion Action in Ontario** (N3Y 4M7, Norfolk) are out-of-region HQs; and *"Early Intervention
Services, York Region"* **is York Region itself** (`loc_york_eis`) and must not be double-carried.
⛔ The board's own current page publishes **`ldayr.org`**, which resolves to a Turkish online casino.
`ldays.org` is stored; the board's link is never copied.

**7. Newmarket PL's currency claim — REFUTED, and the row ships at medium.**
- Claim of record: *"FIRST-PARTY DATED — the page's own alert banner reads 'Updated: August 12, 2026'"*
- What that banner actually is: *"**Outdoor Structural Painting** — Updated: August 12, 2026 … the front staircase outside the library will be closed for painting"* — site-wide, and about a staircase.

A dated artifact *on* a page is not a dated signal *for* the page's content. `medium`, with the
reasoning in the row.

---

## Phone-only facts — recorded here, NOT written into `notes/phone_ledger.md`

These are the questions this build could not answer by reading. The four the shelf ranked highest
(Home Repair · Housing with Supports per diem · Georgina's tax-deferral deadline · the Employment
Ontario SSM contract) are unchanged and unaddressed. New or newly sharpened by this build:

1. **YRDSB Special Education, `Special.Ed@yrdsb.ca` / 905-727-0022 ext. 3235** — *Which six agencies run CTEP classes, at which nine locations, and which of them accept a referral directly from a parent?* Verified absence on both plan pages; the board publishes neither list.
2. **YRDSB, same line** — *What is the referral route into the Preschool Home Visiting Program for Deaf and Hard of Hearing children? Can a parent self-refer?* Genuinely unpublished, confirmed against the full page text.
3. **YCDSB, 905-713-1211** — *Is there a published contact for the Pathways to EmployABILITY Program?* `pep@ycdsb.ca` could not be verified on any board surface; the flyer's contact block is an image.
4. **Kayla's Children Centre, (905) 738-5542** — *Is the respite apartment still $50 a night? Is the therapy clinic still open to the public with no diagnosis required? Is the camp CWELCC-capped for ages 2-5?* All three circulate from an earlier sweep and none appeared on the pages loaded today.
5. **Hope House Community Hospice, 905-727-6815** — *Is there a Richmond Hill site?* The organisation's own contact page publishes Aurora only, with zero occurrences of "Richmond Hill"; the 10909 Yonge St address came from third-party records and is not stored.
6. **Margaret Bahen Hospice / myhospice.ca, 905-967-1500** — *Which are the five community hospice organisations you partner with across York?* JS-rendered and unnamed; this is a hospice's own enumeration of York's set and the highest-value open thread on the axis.
7. **Special Olympics York North (Newmarket & Area), via Leanne Harding** — *What does it cost, and what is the published municipality list?* Cost unpublished; catchment was inferred from venue addresses.
8. **Special Olympics York South, Margaret French 905-898-1676** — *Is Vaughan Bocce at Maple Community Centre still running?* Its own schedule line reads *"starting Thursday September 12, 2024"*.
9. **Islanders Sledge Hockey Club — web form only, no phone exists** — *What does a season cost?* Unpublished; the club's newest dated content is 2025.
10. **Circle of Care, 416-635-2860** — *What does Meals on Wheels cost?* Their own instruction is *"Call Circle of Care for list of pricing"*.
11. **CHATS, 905-713-6596 / 1-877-452-4287** — *Your funder's record says you serve adults with disabilities as well as adults 55+. Is there an age floor on the disability route?* Blocks a would-be meals row for York's other four municipalities.
12. **Town of Georgina, 905-476-4301** — *Is there a deadline for the snow clearing assistance application?* The Town says only to check back in the fall. ⚠ Separate from, and not to be confused with, the tax-deferral question — **Georgina's Sept 30 question is 41 days out from today** and eight of nine towns publish that date while Georgina publishes none. **A deadline cannot be inferred from neighbours and none was written.**
13. **Township of King, ServiceKING 905-833-5321** — *What proof does the Senior Snow Removal Assistance Program require, and is the 2026-2027 window opening about August 25?* Its window is the first of the nine and is **five days out**.
14. **Town of Newmarket, 905-895-5193** — *Is the Residential Windrow Opening Pilot continuing for 2026/27, and does the September 1-30 window hold?* Only the 2025/26 cycle is published.
15. **City of Markham, 905-477-7000** — *When does the Snow Windrow Removal Assistance application window open?* No window is published on the winter road services page.
16. **Town of East Gwillimbury, 905-478-4282** — *What are the eligibility rules on the water/wastewater deferral form?* The form's own prose is unread and must not be inferred from the property-tax deferral.
17. **Autism Ontario, 416-246-9592 ext. 259** — *What is York Region's current route and address?* The chapter structure is gone; `/region/central-east` is live but never says "York", so Central-East-covers-York is a lead, not a catchment.

---

## Standing method notes this build added or confirmed

1. **A 404 on a municipal page is a MOVE until proven otherwise.** Richmond Hill's windrow page was recorded as a 404; it was live all along at a different path, in the City's own sitemap. Checking `sitemap.xml` cost one request and closed a block that had held a nine-row split.
2. **A spelling guess produces false absences exactly like a TLD guess.** `kaylaschildrenscentre.com` is NXDOMAIN; `kaylaschildrencentre.org` is a live organisation running a school, a clinic, respite and a pool. One character.
3. **`vaughan.ca` is browser-lane-only and it has not flipped back.** 403 to curl on the page, on the sitemap, on every path tried, 2026-08-20. `vaughanpl.info` is a different host and is not blocked.
4. **A first-party document being first-party does not make it current** — confirmed again on YCDSB's PEP flyer, which is linked live from a current page and is stamped "Revised Jan 2022". The independent currency came from a dated news post, not from the document.
5. **An image is not extractable text, and an empty extraction is not an absence** — the PEP flyer's contact block extracts empty because it is a graphic. The email was not shipped, and it was also not recorded as non-existent.
