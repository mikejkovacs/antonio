# Hamilton — corrections to EXISTING carried rows (evidence attached; data/ NOT edited)

> # ⚠⚠ READ THIS BEFORE ACTING ON ANYTHING BELOW
>
> **This file was written without reading the rows it claims to correct**, and the adversarial
> critic caught it. `data/programs.csv` was on disk the whole time; I characterised our rows from
> the area inventory's one-line summaries instead of from the rows themselves. I then opened the
> file by quoting the Toronto rule that a third of flagged corrections are wrong, and committed
> exactly that failure. **I have since verified the critic's findings against `data/programs.csv`
> directly, and the critic is right on every disputed point.**
>
> **Five headline claims below are REFUTED — do not act on them: C1 · C2 · C3 · C4 · C6 · C8.**
> Each now carries an inline `⚠ REFUTED` block with what the row actually says. **C11 and C12 were
> already self-declared as DEPTH, not corrections.** So 6–8 of 15 do not stand as corrections —
> the Toronto base rate, reproduced almost exactly, in a file that warned about it.
>
> **The one that would have done real damage is C6.** It says our dental row is "single-clinic" and
> incomplete. The row actually reads *"3 clinics (Downtown / Mountain / East End)"*, and the City's
> live page lists **two** — Mountain and Downtown, no East End. A builder acting on C6 as written
> would have added sites to a row that needs one **removed**, and left a family being sent to a
> clinic that is not there. **The correction ran in the opposite direction to the truth.**
>
> ### The rule this produces, and it should go in the runbook
> **A correction may not be filed against a carried row without quoting that row's current value.**
> This file already required quoting the *source*; it must equally require quoting *us*. A
> correction is a claim about a difference, and you cannot evidence a difference from one side.
>
> ### What survived, and it is worth more than what did not
> - **C14 (Ontario Health atHome phone) — CONFIRMED by the critic against the data.** The carried
>   `1-866-790-4642` is the patient-relations line; intake is `1-833-515-1234`. Still the
>   highest-severity single-field error in the sweep, precisely because the wrong number is live and
>   no automated check will ever flag it.
> - **C13 (United Way merged, did not dissolve) — stands**, and is wave-wide.
> - **C15 (ASCY's three programmes have three different catchments) — stands.**
> - The **new** material in C3 is real even though its framing was wrong: Hamilton Housing Help
>   Centre and Hamilton Regional Indian Centre are absent from `local_resources.csv` and are two
>   genuine new org rows, and the $3,000–$7,000 per-24-month maxima are new (our row currently says
>   the figure is "not a stable public figure", which is now wrong).
> - Two **new** corrections the critic surfaced that nobody had: the City publishes **two different
>   live LIM tables** (Special Supports $31,317 vs Fare Assist $30,255 for a 1-person household),
>   and our property-tax row carries a **$200 application fee** that the browser pass never saw —
>   so either the fee is gone and OUR row is wrong, or the browser read missed an accordion.
>   **Do not ship either figure until it is settled.**
>
> Full detail: `09_critic.md` §1 (K1–K9) and §S1.

---

Rule from the Toronto run: **expect roughly a third of flagged "corrections" to be wrong** — a
finder's correction can be a correction to the world, not to us. Each item below therefore states
what we appear to carry, what the source says, and **how confident I am that it applies to US**.
Nothing here has been applied to `data/`.

Standing facts that pre-empt several likely false corrections:
- OW rates are frozen; old dated directives are current until a figure is shown otherwise.
- Labour disruption / strikes never hedge a row. Dissolutions and renames do get recorded.
- ⚠ **"United Way Halton & Hamilton dissolved 2026-04-01" is FALSE — see C13. It MERGED into
  United Way Golden Horseshoe.** Left in place, struck through, because the false version was
  pasted into every finder's task in every area of this wave.

---

## C1. `prog_hamilton_special_supports` — the row is almost certainly ONE programme where the source has THREE streams

> **⚠ REFUTED as a correction (critic K3), verified by me against `data/programs.csv`.** The row
> already carries all three doors — *"OW/ODSP recipients auto-qualify; otherwise income below the
> LIM"* — plus 18+ and the exclusions. The three-stream structure is **our current state**, not a
> gap. **The real, unnoticed issue is a figure conflict**: our row reads a 1-person LIM of
> **~$30,255** (site, 2026-06-02) and the Special Supports page now reads **$31,317** (2026-08-12),
> while the Fare Assist page **still** reads $30,255 today. **Two live hamilton.ca pages publish
> different LIM tables.** Ship instruction: store each programme's table against its own page and
> date; **never synchronise a single "Hamilton LIM".** The itemised benefit menu below remains
> genuine DEPTH.
**Source:** hamilton.ca Special Supports Program, **date modified 2026-08-12**, read in a browser
(the item lists sit in collapsed accordions: `article.innerText` 2,199 chars vs `innerHTML` 32,246).
**What the source says:** three eligibility routes — OW recipients · ODSP recipients · **low-income
Hamilton residents 18+ who do NOT receive OW or ODSP**, tested against the StatCan LIM
(1 → $31,317 · 2 → $44,289 · 3 → $54,243 · 4 → $62,634 · 5 → $70,027 · 6 → $76,711 · 7 → $82,857 ·
8 → $88,578 · 9 → $93,951 · 10 → $99,033) — each with a DIFFERENT item list, and two different
application channels (ODSP items split between "contact your ODSP case worker" and "apply to Special
Supports").
**Named exclusions:** sponsored immigrants · refugee status covered under other programs ·
self-employed · residents of homes for special care, hospital, chronic or long-term care.
**Seasonal:** air conditioner applications accepted **June 01 – September 30 only** (OPEN as of
2026-08-19; refresh triggers 2026-10-01 and 2027-06-01).
**Confidence it applies to us: HIGH** for the three-stream structure and the LIM table. The item
lists are DEPTH, not a correction. Full detail in `00_browser_orchestrator.md` §B2.

## C2. `prog_hamilton_property_tax_deferral` — TWO programmes, not one

> **⚠ REFUTED as a correction (critic K2), verified against `data/programs.csv`.** The row already
> says *"Two deferral streams (annual increase, no interest; or full tax, with interest + $200 fee
> + annual renewal)"* and already carries **$44,568** and **4.45% in 2026**. **Reverse finding: the
> row carries a $200 application fee and an annual renewal fee that my browser read never
> surfaced.** Either the fee was dropped — in which case **our** row needs the edit — or the browser
> pass missed an accordion. **Do not ship either version until the fee is settled.**
**Source:** hamilton.ca Tax Assistance Programs, read in a browser.
**Deferral of tax INCREASE** — interest-free while eligible. **FULL deferral of tax** — subject to
interest, **2026 rate 4.45%**. Both: 65+ **OR** ODSP / GIS-disability / CPP-Disability; combined
income **$44,568 or less** (line 15000 of the 2025 CRA Notice of Assessment); principal residence;
owned ≥1 year; annual application; prior-year taxes paid in full; **accumulated deferrals ≤ 40% of
assessed value**; special lien on Tax Certificates; deadline **the last business day of February of
the following year**; **emailed applications no longer accepted**. Contact 905-546-2489 /
tax@hamilton.ca.
**Confidence: HIGH** that the row needs the two-programme split, the $44,568 figure and the February
deadline. **MEDIUM** that our row is currently wrong rather than merely thin — a build session
should diff before editing.

## C3. `prog_hamilton_housing_emergency_fund` — ⚠ the ODSP route is NOT the City, and the Indigenous route is HRIC

> **⚠ REFUTED as a routing correction (critic K1), verified against `data/programs.csv`.** I called
> this "the single most consequential correction found so far". It is not a correction at all: the
> row's notes already read *"Intake: low-income & ODSP → Hamilton Housing Help Centre (119 Main St
> E, 905-526-8100); OW → OW office; Indigenous applicants → Hamilton Regional Indian Centre."*
> **The three-door split, the address and the phone are all already carried.** My severity framing
> would have misallocated build attention — invert it before the build reads it.
> **What IS genuinely new and does stand:** (i) Hamilton Housing Help Centre and Hamilton Regional
> Indian Centre as standalone `loc_` rows — both absent from `local_resources.csv`; (ii) the
> published per-household maxima **$3,000–$7,000 per 24 months**, against a row that currently says
> the figure is "not a stable public figure"; (iii) HRIC's own programmes. That is **two new org
> rows plus depth**, not a mis-routing fix.
**Source:** hamilton.ca Housing Emergency Fund page, read in a browser.
Verbatim: "**The Housing Emergency Fund has replaced the Housing Stability Benefit and Rent Ready
programs.**" Three published intake channels:
- Ontario Works recipients → Housing Services Division, 350 King St E Suite 110, **905-546-4800**
- **Low-income and ODSP recipients → Hamilton Housing Help Centre, 119 Main St. East, 905-526-8100**
- **Indigenous community members → Hamilton Regional Indian Centre, 34 Ottawa St. N., 905-548-9593**
Maxima per 24 months: single $3,000 · couple $4,000 · family of 3 $5,000 · 4 $6,000 · 5+ $7,000.
"Accommodation costs do not exceed 95% of your household income." OW/ODSP get last month's rent +
rent arrears + utility arrears; low-income (non-social-assistance) get **utility and rent arrears
only**. Funds are never reimbursed — "issued direct to the third party where they are owing."
**Confidence: HIGH.** This is the single most consequential correction found so far: our whole
population is ODSP, and the ODSP door is a different organisation. **Neither the Hamilton Housing
Help Centre nor the Hamilton Regional Indian Centre is in the inventory** — both are new rows, not
just a correction.
⚠ Minor: the page labels its low-income threshold table "2022" in one line and "2023" in the next.
Do not publish a year we cannot pin.

## C4. `prog_hamilton_home_management` — likely mis-slotted as `homemaking_support`

> **⚠ REFUTED (critic K6), verified against `data/programs.csv`.** The row is **not** mis-slotted —
> it already says *"Short-term in-home life-skills coaching… The capacity-to-perform-independently
> requirement limits fit for severe DD (kept in scope for milder cases / independent-living
> transitions, with the limitation flagged in `diagnosis_gate_notes`)."* The distinction I "found"
> was already modelled, and modelled more carefully than I stated it.
> **And my suggestion that `homemaking_support` may therefore be an absence is contradicted by this
> sweep's own pool:** `02_211index_extract.md` #11 carries **AbleLiving Services Hamilton —
> Homemaking Program**, and VON's home-support lines sit beside it. The cell has a positive answer;
> I looked at one programme instead of sideways at the pool. The lower income table below is still
> genuine DEPTH.
**Source:** hamilton.ca Home Management Program, **date modified 2026-03-18**.
Verbatim: "It is a **short-term life skills program that works with people who have the capacity and
ability to perform the tasks independently**." It teaches budgeting, routines, system navigation,
time management — it does **not** do housework or personal care.
It also uses a **different, lower, after-tax income table** from every other City programme:
1 → $24,600 · 2 → $30,625 · 3 → $37,650 · 4 → $45,712 · 5 → $51,846 · 6 → $58,473 · 7+ → $65,101.
Contact homemanagement@hamilton.ca · 905-546-2424 ext. 4804; referrals from agencies **or
individuals**; PDF form must be downloaded and emailed as an attachment, or taken by phone.
**Confidence: HIGH** on the facts. **MEDIUM-HIGH** that this is a correction to us: if our row (or
the coverage grid) treats Home Management as Hamilton's homemaking-support answer, that is wrong,
and the `homemaking_support` cell may be an absence. **Needs a check against the row before edit.**

## C5. `prog_hamilton_snow_clearing_subsidy` — the under-65 route is "a physical disability", and the amount is two instalments
**Source:** hamilton.ca Snow Clearing Subsidy, read in a browser.
ALL of: Hamilton resident · **own your home and live in it during the winter season** · **unable to
remove your own snow AND no other adult living in the home who is physically able** · **65+ and/or
have a physical disability** · household income below the StatCan LIM.
**Amount: two instalments of $225 = $450**; the second requires a completed City Snow Removal Expense
log. **Intake November 1 – March 31, or until program capacity is reached.**
Proof of disability under 65: CPP-D statement, CRA Disability Tax Credit, or ODSP.
Purpose is compliance with the **Sidewalk Snow Clearing By-law**; "not to be used for whole driveway
snow clearing." Contact Special Supports 905-546-2590.
**Confidence: HIGH** on the facts; **MEDIUM** that our row misstates them. The load-bearing scope
point is that the under-65 route is explicitly **physical** — a developmental or psychiatric
disability alone is not obviously covered, and the "no other adult physically able" clause excludes
most two-adult households.

## C6. `prog_hamilton_adult_dental_clinic` — TWO clinic sites, and the eligibility is defined by exclusion from Special Supports

> **⚠ REFUTED, AND IT POINTED THE WRONG WAY (critic K4) — the most damaging item in this file.**
> I wrote "MEDIUM-HIGH that our **single-clinic** row is incomplete". The row is not single-clinic:
> it reads **"3 clinics (Downtown / Mountain / East End)"**. The City's live page lists **two** —
> Mountain and Downtown. **So the edit is to REMOVE the East End site, not to add sites.** A builder
> acting on C6 as written would have left a family being sent to a clinic that is not there.
> This is also a live instance of the `uwhh` failure shape: the third-party records our row cites
> (Red Book / healthline) still carry a site the responsible body's own current page has dropped.
**Source:** hamilton.ca Adult & Senior's Dental Health + Emergency Dental Services (mod 2026-04-23).
Verbatim: "For low-income adults **who do not receive coverage through Special Supports** and who do
not have dental insurance, the Public Health Services Dental Clinics provide free dental services…"
Sites: **Mountain Dental Clinic, Unit 106 A-891 Upper James Street** and **Downtown Dental Clinic,
3rd Floor Jackson Square, 110 King Street West**. Application form → fax 905-546-2649 or mail to
Robert Thomson Building, 110 King Street West, 3rd Floor, L8P 3S6. Booking 905-546-2424 ext. 3789.
"The locations are **fragrance / scent free** environments."
Separate walk-in **Emergency Dental Service**: arrive 08:30, triaged by severity; Mountain Mon–Tue
only, Downtown Wed–Fri only, plus a Seniors Bus at Dominic Agostino Riverdale on the last Wednesday
monthly ("Bus Out of service July 31").
**Confidence: HIGH** on the facts; **MEDIUM-HIGH** that our single-clinic row is incomplete.

## C7. `prog_hamilton_ontario_renovates_pwd` vs the Emergency Repair Program — two programmes, one phone number, opposite accessibility rules
**Source:** hamilton.ca Ontario Renovates Programs + Emergency Repair Program.
Ontario Renovates PWD: 10-year forgivable loan **up to $25,000**, interest-free and payment-free,
10% forgiven per year if the owner leaves; household gross income **≤ $60,000**; assessed home value
**≤ $300,000**; loan registered on title.
Emergency Repair Program (**not carried**): **$5,000 grant**, OW/ODSP homeowners only, MPAC value
**≤ $330,000**, first-come first-served until funding is exhausted; eligible repairs include
"**accessibility (repairs to existing accessibility modifications only)**" while ineligible repairs
explicitly include "**accessibility modifications**".
Both via the Housing Loans Officer, **905-546-2424 ext. 2758**.
**Confidence: HIGH.** ERP is a new row; the Ontario Renovates figures are DEPTH. The two different
property-value ceilings ($300K vs $330K) are the kind of detail that decides an application.

## C8. `prog_hamilton_ats_darts` and `prog_hamilton_taxi_scrip` — DEPTH, and one likely misconception to correct

> **⚠ REFUTED as a correction (critic K5), verified against `data/programs.csv`.** The row already
> carries the case-by-case, not-diagnosis-not-income rule, the 14-calendar-day decision window, the
> professional list and the ATS-determines / DARTS-operates split. **DEPTH only.** Note the row also
> carries a phone this sweep never surfaced — **905-529-1212, press 1 for ATS Customer Service** —
> which is a small argument for reading the row before hunting the source.
**Source:** hamilton.ca ATS Eligibility & Registration + Taxi Scrip Program.
Verbatim: "**Eligibility for ATS is considered on a case-by-case basis. It is not based on a
particular disability or income level.**" ATS (the City) determines eligibility; **DARTS is the
contractor**. Up to **14 calendar days** to determine. Two forms (General; Residents of Long-Term
Care). Part 2 completed by **Physician, Nurse Practitioner, RN, Chiropractor, Physiotherapist,
Occupational Therapist, or regulated/licensed MSW**. Possible third-party functional assessment.
Categories: **Unconditional · Conditional · Seasonal**, with a published appeals route.
Taxi Scrip: books **$24 for $40 of coupons, maximum 3 books/month**; coupon value by punched holes
(1=$1, 2=$2, 3=$5); **ATS Photo ID card mandatory**, replacement **$18.84**; sold at HSR Customer
Service (36 Hunter St E) and Municipal Service Centres; applications to ATS c/o 71 Main St West.
**Confidence: HIGH** on the facts. If our row implies a diagnosis-based or income-based test for
DARTS, that is a correction.

## C9. `prog_hamilton_access_to_housing` — two eligibility facts a generic answer gets wrong
**Source:** hamilton.ca Social Housing + Priority Applications (both mod 2024-02-21).
- "To qualify for social housing in Hamilton, applicants must: **Be 16 years of age or older and be
  able to live independently**…"
- **There is NO disability or medical priority category.** The six categories are Special Priority
  (abuse) · Urgent (abuse) · Homeless · Newcomer · Youth (16–17) · Chronological, plus a Terminal
  Illness stream that states: "**This is not meant for people who may be suffering from a serious
  chronic condition, illness or disease.**"
- RGI = 30% of gross monthly income, or a social assistance rent scale for OW/ODSP recipients.
- Owned residential property must be **sold within 180 days** after RGI starts; no arrears to **any**
  Ontario social housing provider; income **and asset** limits since **2023-07-01**.
- ATH 905-546-2424 ext. 3708 · accesstohousing@hamilton.ca · First Place, 350 King St E Suite 110 ·
  fax 905-546-2809.
**Confidence: HIGH.** The "no disability priority" fact is a NEGATIVE we should carry explicitly —
families ask this constantly and the generic Ontario answer is misleadingly hopeful.

## C10. `prog_hamilton_rcf_subsidy` — the order of operations is the opposite of what families assume
**Source:** hamilton.ca Residential Care Facilities Subsidy Program.
The family must **find and be admitted to a facility first**; the **Operator** then refers to the
subsidy programme, and only then does the City do the income/asset intake. Admission needs a
**Schedule 20 assessment** by a healthcare professional.
Eligibility "based on **functional assessments, not specific diagnoses**": 18+ · **able to maintain
personal mobility at the time of admission** · requires help with meals, medication or personal care.
"The program does not cover specialized health or therapy services" (health care, mental health
services, **developmental services** are separate).
"Over 70 Residential Care Facilities in the City of Hamilton and over 40 … part of the subsidy
program"; the City publishes all 44 with ward, operator, phone and an **accessibility rating**.
rcfsubsidy@hamilton.ca; facility complaints 905-546-2026 / rcflicensing@hamilton.ca.
**Confidence: HIGH.** Mostly DEPTH; the "mobility at admission" exclusion is the correction.

## C11. `prog_hamilton_adapted_inclusive_rec` — the 1:1 support route is waitlist-first and mailing-list-gated
**Source:** hamilton.ca Adapted and Inclusive Programming.
"**You must add your child to the waitlist & submit all required paperwork in order for us to
process your registration.**" A different waitlist per season. The paperwork (Support Program
Registration Form + **Individual Accommodation Plan**) is only sent to people on the participant or
agency email database — join via `inclusion@hamilton.ca`. Support is free ("subsidized by the
Recreation Division, at no additional cost to the family"; program fees still apply) and includes
"**assistance with bathroom, changing and eating**".
Dated: Fall 2026 newsletter **2026-08-12**; Fall waitlist opened **2026-08-17**, course code 59552.
Camp Kidaca support waitlist opens the preceding **January** (2026 codes 43383 camp, 43379 Teen
Connections 13–21 at Westmount and Bernie).
City-wide policy quote: participants "are encouraged to bring their own **assistive devices, service
animal or support person at no additional charge**."
⚠ Seasonal: the **1:1 Support Program for swim lessons is suspended over the summer** — "will be
offered again in the Fall while resources are being used to support Camp Kidaca operations."
**Confidence: HIGH.** All DEPTH, no contradiction of our row — but the January-waitlist-for-summer-camp
sequencing is the fact most likely to change an outcome.

## C12. `prog_hamilton_rap` — DEPTH, benefit table and the ODSP documentation shortcut
**Source:** hamilton.ca Recreation Assistance Program.
Families (children under 18): free Family Participation Pass · free Family Skate Pass · **90% off
City registered programs to $150/child** · **50% off affiliated minor-sport house-league fees** (max
$100 baseball/soccer/lacrosse, $150 aquatics/hockey/skating/ringette) · **65% off Camp Kidaca up to
15 days**. Adults/seniors with no children choose ONE of: 75% off Annual Participation Pass · 75% off
Annual Skating Pass · 50% off Annual Waterfit Pass · 50% off Adult Monthly Waterfit. Valid 12 months.
Eligibility LIM after tax (line 23600), same table as Special Supports.
⚠ **An ODSP or OW Drug Benefit Eligibility Card / My Benefits printout is accepted as proof of income
on its own** — no Notice of Assessment needed. Tax-software output is not accepted.
905-546-2424 ext. 4569 · recassistance@hamilton.ca · minimum 2 weeks to process.
**Confidence: HIGH.** DEPTH, not a correction.

---

## Flagged and NOT yet a correction (needs a second source or a phone call)
- **`prog_hamilton_camp_kidaca_support`** — 2026/2027 PA Day, Winter and March Break registration
  opens **2026-09-16 and 2026-09-17 at 8 am**; programmes viewable from 2026-08-18. Streams named:
  Camp Kidaca, Camp Kidaca **Preschool**, Camp Kidaca **Lite** (some dates HWCDSB-only). Whether the
  carried "Support Program" row already reflects the January support-waitlist sequencing is unchecked.
- **Xperience Annex age band** — the City's own pages disagree: **14–29** on `/people-programs/youth-services`,
  **16–29** on the Xperience Annex page. One call to 905-973-5636 settles it. → phone ledger.
- **A municipal vulnerable-person registry** — not found on hamilton.ca; the usual host is the police
  service (Hamilton Police), which was not swept by the browser pass. **Not asserted as an absence.**

---

## C13. ⚠⚠ A **BINDING STANDING FACT** OF THIS WHOLE SWEEP IS WRONG — and it is wave-wide, not Hamilton-only

**The standing fact, as briefed to every finder in every area:**
> "United Way Halton & Hamilton dissolved 2026-04-01 — do not cite it as a live body."

**What actually happened: it MERGED. The entity survives, larger, under a new name.**

Finder 02 refused to accept the standing fact against three live sources and flagged it
NEEDS-VERIFICATION rather than deciding — which is the correct behaviour and is why this was caught.
The orchestrator then settled it.

**The evidence, in order of strength:**
1. **`https://www.hipinfo.ca/record/BTN1902` — LOADED-OK, record Last Updated 2026-03-31.** This is
   Halton's own CIOC community-index record, i.e. a professional information-and-referral body's
   curated entry, and it carries an explicit FORMER-NAME field reading verbatim:
   > "**As of April 1, 2026 United Way Halton and Hamilton have merged with Brant United Way, United
   > Way of Haldimand and Norfolk, and United Way Niagara to become United Way Golden Horseshoe**"
   Organisation name now: **United Way Golden Horseshoe**. Website **https://www.uwgh.ca/**.
   Address unchanged: **4210 South Service Rd, Unit 101, Burlington ON L7L 4X5**. Phone unchanged:
   **905-635-3138 / 1-844-392-7639**.
   **Areas served: Brant County · Haldimand County · Halton Region · Hamilton (City of) · Niagara
   Region · Norfolk County.**
2. Local news (BurlingtonToday, "Four United Way chapters, including Hamilton Halton to merge") —
   the four chapters "officially came together as United Way Golden Horseshoe on April 1, 2026";
   **Brad Park**, former president and CEO of United Way Halton and Hamilton, became the merged
   organisation's **interim president and CEO**. (Article body itself 403s to WebFetch; recorded as a
   corroborating search-index result, not as a loaded page.)
3. The legacy site **`https://uwhh.ca/` is still live** with pre-merger branding, "© 2024 United Way
   of Halton & Hamilton", **no closure or merger notice anywhere on it**, and a **future-dated event,
   "Mayor's Golf Tournament for United Way in Milton", 2026-09-11**.
4. `https://redbook.hpl.ca/node/34576` — a live Red Book record "United Way Halton and Hamilton
   Office", **Last Updated 2026-07-15**, with no closure note. `211ontario.ca` agency profiles for
   United Way Halton & Hamilton are also still live.

**Confidence it applies to us: HIGH.** Two independent professional directories, a news report and
the org's own surviving site all agree on the merger; nothing anywhere says "dissolved".

**Why the distinction is not pedantry.** "Dissolved — do not cite it as a live body" tells a family
that a funder and its funded programmes are gone. The truth is that the same office, the same phone
number and the same CEO now operate across a **six-county catchment that explicitly includes Hamilton**.
Under this project's own standing rule — *dissolutions and renames DO get recorded* — this is a rename
plus a catchment expansion, and the correct instruction is the opposite of the one briefed:
**cite United Way Golden Horseshoe (uwgh.ca), catchment Halton · Hamilton · Brant · Haldimand ·
Norfolk · Niagara.**

**⚠ Scope of the damage — this is a WAVE-LEVEL flag, not a Hamilton one.** The false standing fact was
pasted verbatim into the inventory of every W0 Part 2 area and into every finder's task. Any finder in
any area that hit a United Way reference was instructed to treat it as dead. **Halton is the area most
exposed** (it is the other half of the former name, and E0c swept it against the same funder layer).
The coordinating session should re-check:
- the shared standing-facts block in `notes/w0p2_pool/00_inventory_*.md` for every area,
- `notes/provincial_funder_register.md`, which may carry the old entity or the false dissolution,
- any Halton or Hamilton row or note citing United Way Halton & Hamilton,
- and whether legacy `uwhh.ca` URLs are stored anywhere — the site is live but is now a legacy brand,
  so a stored `uwhh.ca` URL will keep returning 200 while pointing at the wrong organisation. That is
  the worst failure shape: a link that never breaks and is quietly wrong.

**Method note worth keeping.** The live legacy site is the trap here: it returns 200, carries no
notice, and advertises a *future* event — every signal a freshness check reads as "healthy". Only a
curated directory record with an explicit former-name field caught it. **A surviving website is not
evidence that the organisation behind it still exists under that name.**

---

## C14. `loc_oh_athome_hnhb` — ⚠ the carried phone number reaches COMPLAINTS, not care
**Found by finder 04; recorded here because it is a live correction to a carried row, not a candidate.**
Our row carries **1-866-790-4642**. On the current Ontario Health atHome site that is the **patient
relations** line (`patientrelations@ontariohealthathome.ca`, 1-866-790-4642 ext. 3883).
The intake number is **1-833-515-1234**:
> "To contact Ontario Health atHome, seven (7) days a week, 365 days a year call 1-833-515-1234. This
> service will automatically direct your call to the nearest office from your calling location."
**Confidence it applies to us: HIGH** — the number in the row is real and live, which is exactly why
no link-rot or freshness check would ever flag it. A caregiver dialling it reaches the complaints desk.
**This is the highest-severity single-field error found in the sweep**: wrong in a way that is
invisible to every automated check and costs a family a phone call at the worst moment.

## C15. ASCY's three lead-agency programmes have THREE DIFFERENT catchments
See `00_orchestrator_verifications.md` NB#1. Blind Low Vision EIP → Hamilton, Niagara, Brant,
Haldimand-Norfolk · **Early Words Preschool Speech and Language → Hamilton only** · Infant Hearing
Program → Hamilton, Brant, Haldimand-Norfolk, Niagara. Any row giving all three one service area is
wrong on at least one. **Confidence: HIGH** (ASCY's own programme page).
