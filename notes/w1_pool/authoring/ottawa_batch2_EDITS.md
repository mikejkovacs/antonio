# Ottawa batch 2 — EDITs, deferrals and escalations

Authored 2026-08-28 from `notes/w1_pool/authoring/ottawa_batch2_INPUT.csv` (64 verified rows).
Rows shipped: 17 → `ottawa_batch2_programs.csv`, 34 → `ottawa_batch2_local_resources.csv`.
The 13 candidates below did **not** become rows. Each is either a correction that folds into a
row someone else owns, an absence, or an escalation that has not been verified to the bar.

Everything here is written from the verifier's `what_moved`, which wins over the finder's
evidence fields wherever the two disagree.

---

## A. EDITs into rows owned by Ottawa batch 1

These name a batch-1 candidate rather than a `data/` id, because no Ottawa row exists in `data/`
yet. Apply at merge.

### A1 — O025 · OCTC → CHEO alias, and a **hijacked domain**
**Target: the CHEO Children's Treatment Centre row (batch 1, O003).**

⚠ `https://www.octc.ca/` now **redirects to `https://promediq.ro/`, a Romanian cardiology clinic**
(HTTP 200, 44,636 b, page titled *"Cardiolog București"*). An expired agency domain re-registered
by a third party, live and reachable by anyone who Googles the old name off a referral letter.
`cteo.ca` no longer exists.

So the alias must carry a **negative instruction**, not just a rename:
> *"OCTC is now CHEO's Children's Treatment Centre. The old octc.ca and cteo.ca web addresses are
> no longer CHEO's — octc.ca now points at an unrelated business and cteo.ca no longer exists. Use
> cheo.on.ca."*

Why we must carry it at all: **CHEO's own live CTC page nowhere says "formerly the Ottawa
Children's Treatment Centre."** There is no breadcrumb from the old name to the new one on the
successor's own site, and the name is still on referral letters, school IEP files and parent memory.

Other corrections for the same row:
- **Date: ship the YEAR, not the day.** The amalgamation is first-party-corroborated only to
  **2016** (CHEO's own reporting documents and a combined "CHEO-OCTC" financial statement). The
  frequently-asserted 2016-10-01 is unverified and nothing a family acts on depends on it. Phrase:
  *"OCTC amalgamated into CHEO in 2016 and now operates as CHEO's Children's Treatment Centre."*
- **Catchment is much larger than "Ottawa"**, verbatim: *"Our Children's Treatment Centre services
  are located at our main site on Smyth Road in central Ottawa. Additional programming and services
  are available at our sites in Kanata, East Ottawa, **Renfrew and Cornwall**."* Five sites, all
  first-party:
  - 395 Smyth Road, Ottawa K1H 8L2 — 613-737-0871, fax 613-523-5167, toll-free 1-800-565-4839
  - Western Ottawa – Kanata, **inside the Western Ottawa Community Resource Centre**, 2 MacNeil
    Court, Ottawa K2L 4H7 — 613-831-5098, fax 613-831-9098, toll-free 1-866-391-2914
  - Eastern Ottawa — 2211 Thurston Drive, Ottawa K1G 6C9 — 613-737-7600 ext. 2500, fax 613-738-4230
  - Renfrew County — at the back of Renfrew Victoria Hospital, 499 Raglan Street North, Renfrew
    K7V 1P6 — 613-433-8239, fax 613-433-8265, toll-free 1-888-790-9166
  - Eastern Counties — 600 Campbell Street, suite 100, Cornwall K6H 6C9 — 613-932-2327,
    fax 613-932-5688, toll-free 1-866-558-2327
  (The Kanata site is co-located inside WOCRC, one of the nine Snow Go agencies — a real
  cross-reference, not a coincidence.) Do not tell a Renfrew family they must come to Smyth Road.
- **ADD an under-4 restriction:** *"We offer direct therapy services to children under the age of
  four at one of our Ottawa Community Locations."* Older children are served differently.
- **ADD the low-barrier channel**, which is the most useful line on the page for a caregiver in
  crisis: *"We offer over the phone consultation and support with a CTC social worker. Please call
  613-737-0871 (press 2926 or 0). You can reach us Monday to Friday from 9 am to 3 pm. A social
  worker will call you back the same day or next day."* Same-or-next-day callback, no referral.
- **FLSA:** CHEO is designated at O. Reg. 398/93 **item 63.1**, for **both** the Ministry of Health
  **and** MCCSS — i.e. across all its MoH/MCCSS programmes, unlike the scoped designations on WOCRC
  and Pinecrest-Queensway.

### A2 — O027 · OC Transpo Customer Service Centres are OPEN, and the pass route is wrong
**Target: batch 1's O058 correction, plus the Community Pass (O005) and EquiPass rows.**

**Mechanism confirmed independently in the raw HTML, twice on the page:**
`<style type="text/css">#covid-19-closure { … }</style>` immediately followed by
`<!--<div id="covid-19-closure"><p>For the health and safety of our customers and staff, Customer
Service Centres are closed until further notice starting April 8.</p>…</div>-->`. The CSS rule
survives; the div is **inside an HTML comment and cannot render**. A Wayback capture of 2026-07-29
shows the identical commented-out block three weeks earlier. This is a 200 whose body contains dead
comment markup that reads as live body copy once tags are stripped but comments are not.
**Do not record OC Transpo CSCs as closed.** The "April 8" carries no year and must never be
rendered as a current or past service state.

Durable phrasing: *"OC Transpo Customer Service Centres are open; a COVID-era closure notice remains
in the page source as an HTML comment and does not render."*

⚠ **But the positive claim in that record is also wrong, and that is the shippable half.** The route
"the Rideau CSC, a ServiceOttawa Centre, or participating Shoppers Drug Mart / Loblaws / Real
Canadian Superstores" is taken from the **Youth/Pre-teen** discount sections. It is not the route for
the three disability fare products. First-party, from the EquiPass page: pick up a form at the
**Rideau CSC**, at three named **City of Ottawa Client Service Centres** — City Hall / Laurier
(110 Laurier Avenue West), Ben Franklin Place / Nepean (101 Centrepointe Drive), Orléans
(255 Centrum Blvd.) — or at **City of Ottawa Community and Social Support Centres**; submit **only**
by fax 613-746-7648, by mail (1500 St-Laurent Blvd, K1G 0Z8), or in person at those same locations.
**Shoppers/Loblaws/RCS is where you LOAD a Presto card, not where a discount is set.**
And the CSC is **not** "the only in-person channel": there are at least four locations, and the
**Community pass has no in-person requirement at all** — it is phone-only, 613-560-5000.

*(Already folded into `prog_octranspo_access_pass.notes` for the Access Pass side.)*

### A3 — O023 · OC Transpo fare-product interaction (Community vs EquiPass vs Access)
**Target: a `program_interactions` row plus notes on the Community Pass (batch 1, O005), EquiPass,
and `prog_octranspo_access_pass` (this batch).** Not authorable here — `program_interactions` is
outside this batch's output surface.

⚠ **THE TWO WARNINGS ARE ASYMMETRIC, AND THAT ASYMMETRY IS THE USABLE FACT.**
- **The ODSP/EquiPass rule is an ELIGIBILITY BAR, not advice.** The advisory phrasing ("You should
  not apply for an EquiPass if: You receive ODSP") is real and on the page — but the same page's FAQ,
  under the heading ***"Who is not eligible for the EquiPass discount?"***, lists *"Those receiving
  Ontario Disability Support Program (ODSP) benefits. You are eligible for a Community Pass."* And
  the reduced-fares eligibility table requires the applicant to ***"DO NOT receive transportation
  benefits from Social Services."*** **An ODSP family that applies anyway is refused, not merely
  overpaying.**
- **The Access Pass warning IS only value advice:** *"If you are a Para Transpo customer who never
  uses OC Transpo, you should not buy the Access pass. The pass will not offer you any savings."*

⚠ **A HARD AGE CLIFF LANDING EXACTLY ON V1's POPULATION BOUND.** Community pass page, verbatim:
*"You no longer need to renew your pass every two years. Once issued, your Community pass will
remain valid for as long as you qualify for ODSP **or until you turn 65**."* Two facts in one
sentence: the two-year renewal is **abolished**, and the pass **terminates at 65**.

**The cash quote is on the wrong page and the useful clause is missing.** *"Discounted fares are not
available when paying cash"* appears nowhere on `/en/fares/reduced-fares/`. The real first-party
sentence is on the **Para fares** page: *"Discounted single-ride fares must be paid with a Presto
card or with ParaPay. Discounted fares, including Senior fares, cannot be paid by cash. **Cash,
credit card and debit card payments will be charged the price of an Adult fare.**"* The last clause —
you are charged the Adult fare, not refused — is the part a caregiver needs.

**Presto vs ParaPay is not uniform across the three products.** Community pass: both Presto and
ParaPay ($1.75 / $43.25 each). Access pass: *"You cannot buy an Access pass through ParaPay"*, and
the Para fares table marks it *"(Not available on ParaPay)"* — so a Para-only rider on ParaPay
cannot hold an Access pass at all.

**Application routes differ per product:** Community — phone only, 613-560-5000, 10 days to
approval. Access — phone (10 days), or mail/fax 613-746-7648 (*"at least 3 weeks … plus mailing
time"*), or in person (same-day). EquiPass — paper form, submitted **only** by fax 613-746-7648,
mail, or in person; **~30 business days** to a decision; renewal required before expiry. All three
carry a **30-day** use-the-discount rule.

**A real cross-product trap, first-party:** *"Customers eligible for both a Senior Pass and EquiPass
should use two Presto cards … a Presto card can only be set for one type of discount at a time …
Refunds will not be issued for tapping the wrong card on the wrong day."*

Dates: Community/Para fares *"effective January 1, 2026"* — current. The Access-pass page label
*"effective January 1, 2025"* is a **stale label on current figures** — do not carry the 2025 date.
EquiPass thresholds: *"In 2026, the 2024 threshold is used"* — a rule, not an expiring date.

### A4 — O037 · Canada Video Relay Service is an access channel, not a programme
**Target: the City of Ottawa 3-1-1 routing row.** **Deliberately not authored as a row.**

The finder's own open question is answered **no**. Shipping this as a programme would tell a Deaf
family there is an Ottawa disability service called "VRS" when what exists is a way to phone the
City. It should land as a **contact/access field on the 3-1-1 row** — *"reachable through Canada VRS
at 613-580-2400 in ASL or LSQ"*.

⚠ **And any shipped text must name the registration step or it is an instruction that fails at the
first move.** Calling 613-580-2400 "via VRS" requires the caller to already be a **registered Canada
VRS user with the app**; you cannot dial it cold. The City page links `srvcanadavrs.ca`, which is
where the action is. If a standalone row is ever wanted, it is for **Canada VRS itself** as a
national service — the thing a family registers for.

Note the City publishes **Bell Relay 7-1-1** alongside VRS on several service pages; that pairing is
already carried on `prog_ottawa_ehss`, `prog_ottawa_home_support_services` and
`loc_ottawa_employment_ontario`.

### A5 — O041 · Vehicle-for-Hire Accessibility Fund
**Target: a note on the Para Transpo Taxi Coupon Program row (batch 1, O040).** Not a standalone
caregiver-facing row — it is a governance/funding mechanism with no application.

⚠ **THE HEADLINE NUMBER IS WRONG AND THE PAGE CONTRADICTS ITSELF — CARRY THE INCONSISTENCY, DO NOT
RESOLVE IT.** The City's own page says, in the same section: *"Uber and Lyft **voluntarily**
contribute **$0.07 per trip** to the Accessibility Fund"* (present tense) **and** *"an increased
Voluntary Per-Trip Surcharge of **$0.10** took effect on **July 1, 2020**."* Both sentences are live.

**"Surcharge" is doing false work: it is VOLUNTARY, three times over** — *"the authority to
negotiate, finalize and execute the establishment of a **voluntary** per-trip surcharge"*, *"Uber and
Lyft **voluntarily** contribute"*, *"**Voluntary** accessibility surcharges will be negotiated with
any new PTCs."* A caregiver-facing row implying a mandated levy would be wrong.

**The allocation is three-way and two limbs reach a family**, verbatim: funds go *"to provide support
for non-profit and community agencies to **expand accessible transportation in rural areas**,
**reduce the cost of taxi coupons** and **increase the number of taxi coupons per customer**."* Those
two coupon limbs are the reason this belongs on the coupon programme's row.

Council actions confirmed with first-party eScribe permalinks: approval **2019-03-27**, committee
report **2021-06-17**.

### A6 — O148 · Ottawa's municipally-operated long-term care homes
**Target: the City LTC / Adult Day Program row (batch 1, O142).**

Confirmed verbatim with its arithmetic: *"The City operates **four** long-term care homes: **Carleton
Lodge (161 licensed beds) · Centre d'accueil Champlain (160) · Garry J. Armstrong (180) · Peter D.
Clark (216)**"* = **717 beds**. All four present-tense, none consolidated or divested.

**The part that serves a caregiver**, verbatim and usually missed: *"**Carleton Lodge and Centre
d'accueil Champlain offer Adult Day Programs** for seniors who have dementia or face other barriers
that prevent them from taking part in regular activities. Small group activities promote good health
and social interaction. **The programs also provide a break for caregivers.** To apply for an adult
day program, contact the Home and Community Care Support Services Champlain or **call 310-2222 (no
area code)**."*

- **`310-2222` (no area code) is a number this project does not carry anywhere** and it is the adult
  day programme intake. Add it.
- ⚠ **But read the label:** the City page names the destination as *"Home and Community Care Support
  Services Champlain"* — the **retired** organisational name — while linking to
  `ontariohealthathome.ca`. Ship the current name (Ontario Health atHome, per `loc_oh_athome_champlain`)
  and keep the number.
- **Centre d'accueil Champlain is the francophone home**, and one of the two running an adult day
  programme — a francophone-axis fact worth drawing out.
- Also: *"The homes are accredited by Accreditation Canada"*; *"All four … have registered nurses,
  registered practical nurses, and personal support workers on duty 24-hours a day."*
- Bed counts are licence-dependent — phrase as *"as published by the City on its own care-and-services
  page."*

### A7 — O184 · MCCSS East region office — ship one half, hold the other
**Target: the SSAH / MCCSS Eastern Regional Office row (batch 1, O154).**

**347 Preston / K1S 3H8 is CONFIRMED FIRST-PARTY**, verbatim, with two details usually missing:
*"**347 Preston Street, 3rd floor**, Ottawa, Ontario **K1S 3H8** · Tel: **613-234-1188** ·
**SSAH / ACSD Fax: 613-787-5284** · Toll-free: **1-800-267-5111**."* The SSAH/ACSD fax is the
operational number — those programmes are filed on paper.

⚠ **The 351 Preston / K1S 2T7 (ODSP office) half is NOT corroborated first-party** and rests on a
single 211-family record. `ontario.ca`'s social-assistance office locator returned **404**
(`/locations/socialassistance/searchresult?q=Ottawa`), so the ODSP address could not be confirmed
from the province's own surface. **Ship the MCCSS half; hold the ODSP half at `low` until it is
confirmed on the ODSP side** — and `low` does not ship.

⚠ **The name is wrong.** Ontario.ca's own heading is **"East region"**, not "Eastern Regional
Office", and the Ottawa office is **one of three** under it (347 Preston Ottawa; 33 King Street W,
4th Floor, Oshawa L1J 1A1; 11 Beechgrove Lane, Kingston). A caregiver told "the Eastern Regional
Office" and given one address may be sent to the wrong one of three. The office's own area served
spans 13 named areas across eastern Ontario — **this is not an Ottawa-only body.**

An oddity to record rather than smooth: ontario.ca publishes the **same** Tel 613-234-1188 and
toll-free 1-800-267-5111 against **both** the Ottawa and Oshawa blocks. Either a genuine shared
switchboard or a publishing error — do not present it as settled either way.

### A8 — O193 · "My Rec Pass" is not the shipped name
**Target: `prog_ottawa_hand_in_hand` (this batch, already folded into its `notes`), plus the
Inclusive Recreation financial-options row (batch 1, O032).** **Deliberately not authored as a row.**

The council staff report's "My Rec Pass" shipped as **"Active Ottawa membership"** — *"our new Active
Ottawa memberships… With three levels to choose from – **Basic, Plus, or Super**."* A caregiver
asking for a "My Rec Pass" at a counter will not be understood.

**The interaction question is answered: it does NOT interact with Hand in Hand.** The Active Ottawa
page makes no mention of fee support. Ottawa has **two** recreation-affordability doors — Ottawa Hand
in Hand and a separate *"Financial options – Inclusive Recreation"* page under the City's Inclusive
Recreation hub — plus a membership pricing product. Ship the two doors; carry Active Ottawa only as
the pricing context they sit against.

One Active Ottawa clause **is** disability-relevant and would otherwise be missed: *"**Household
friendly option – One price covers up to two adults and all children under age 25 at the same
address.**"* An adult child under 25 living at home stays on the household membership rather than
paying an adult rate. Also: citywide access at any participating facility, unlimited visits, no
initiation or cancellation fees, a 10-visit pass "for the price of nine" expiring one year after
purchase, and offers of up to 20% off. Restructuring effective **2025-12-01**, now past — phrase as
in force since then, not as an upcoming change.

### A9 — O158 · ADP Ottawa vendors — the filter excludes most of Ottawa
**Target: `prog_adp` (carried, `provincial_on`) — add to `notes` / `program_mechanics`.**
No vendor rows authored: 177 vendor records are a dataset, not a body, and they do not belong in
`local_resources`.

**LEAD WITH THE STRUCTURAL ASYMMETRY, not the vendor counts:** *"A family gets assessed by an
**authorizer** (found through their own clinician network — **no directory**), then takes the
authorization to a **registered vendor of their choice**."* Two steps, and **there is no authorizer
directory.** That asymmetry is what actually stalls families.

⚠ **THE OTTAWA FILTER USED SO FAR EXCLUDES MOST OF OTTAWA, and this is an error, not an open
decision.** The vendor extract filtered on `City = Ottawa` and **excluded the former-municipality
City values — Nepean, Kanata, Orléans, Gloucester, Vanier, Stittsville, Greely, Manotick** — which
appear as separate `City` values in the province's CSVs. **All of those have been the City of Ottawa
since amalgamation in 2001.** A vendor list that omits Kanata, Nepean and Orléans is not a
City-of-Ottawa vendor list, and it bites hardest exactly where the counts are already thin: mobility
aids (44 rows / 11 businesses), visual aids (5/5, all Low-Tech), facial prosthetics (3/3) and TTY
(1 row — Canadian Hearing Services only). **Union the former-municipality values before any vendor
count is published.**

Currency, confirmed to the day: `metadata_modified = **2026-03-25**` on **every one of the nine
vendor packages** (respiratory equipment and supplies, communication aid, hearing device, facial
prosthetics, garments/pumps/braces, mobility aid, prosthetic limbs, home oxygen therapy, visual aid
services), 4,908 rows province-wide. The datasets move as a single batch, so **one freshness trigger
covers all thirteen device classes.** Phrase as *"the province last refreshed the ADP vendor datasets
on 2026-03-25; vendor lists change between refreshes, so call before travelling."*

Two smaller notes: the Communication Aids CSV carries a `Device` value reading *"Communication Aids
(Individual Authorizers)"* — class-specific and narrow, **not** a general authorizer directory; and
`ontario.ca/page/assistive-devices-program-mobility-aids` returned 404 (recorded, not re-tested).
Each package also carries **French** resources that were not used — noted for the francophone axis,
though vendor records are unlikely to differ.

### A10 — O210 · our carried SCIO rows may repeat the catchment error
**Target: `loc_sciontario_hamilton` and `loc_sciontario_barrie` (both in `data/`).**

SCIO publishes, verbatim on its contact page: ***"We serve all of Ontario."*** It runs fourteen
regional offices. `loc_sciontario_hamilton` currently carries an Area Served of *"Brant, Brantford,
Burlington, Haldimand, Hamilton, and Niagara Region"* framed as the catchment. **That regional
framing is the office's service point, not an eligibility boundary**, and the same correction that
was applied to the new Ottawa row (`loc_sciontario_ottawa`) should be applied to both carried rows:
describe them as *"the X regional office of SCIO, which serves all of Ontario."*

Also add to both, if absent: `referrals@sciontario.org` is the **new-client** address (distinct from
the general `info@`), and the French route is *"1-877-422-1112 — Appuyer sur 1 pour services en
français."*

### A11 — O409 · MNO catchment-blindness — **diagnosis keep, prescription discard**
**Target: `prog_mno_community_support_services_simcoe` (carried) — NO EDIT TO ITS
`serves_municipalities`.**

**The diagnosis is confirmed, both sides quoted.** We carry
`prog_mno_community_support_services_simcoe.serves_municipalities =
Barrie|Orillia|Wasaga Beach|Collingwood|Clearview|Midland|Penetanguishene|Tiny|Tay|Springwater|
Bradford West Gwillimbury|New Tecumseth|Innisfil|Essa|Adjala-Tosorontio|Oro-Medonte|Ramara|Severn`
— eighteen Simcoe names, no Ottawa — while MNO runs an **Ottawa Region Métis Council** and its head
office is in Ottawa (Suite 1100 – 66 Slater Street, K1P 5H1). This is invisible to every check that
asks *"do we carry this body?"*, because the answer is yes; only a check of the carried row's
**catchment** finds it.

⚠ **BUT THE PRESCRIBED FIX — "one edit to one row's `serves_municipalities`" — IS THE WRONG SHAPE AND
WOULD MAKE THE CARRIED ROW FALSE.** That row is **council-scoped by design**: its `name` is
*"Community Support Services Program — Métis Nation of Ontario (**Midland**)"* and its
`administering_body` is *"Métis Nation of Ontario (**Georgian Bay Métis Council, Midland**)"*. Adding
Ottawa asserts that the **Midland council serves Ottawa**. It does not.

**The correct fix is a sibling row per council** — the one-row-per-office pattern the project already
applies to VLRC clinics. Done for Ottawa in this batch as `loc_mno_ottawa_region_council`, authored
as a **council/routing row with the programme marked unconfirmed**, because the council-contacts page
is a directory of councils, not of programmes, and does not say which councils deliver CSS.
**Do not create an Ottawa CSS programme row until that is confirmed.**

The carried row's programme facts (the fill-out-the-forms sentence, the ODSP naming, the "available
to all Indigenous people" widening, the elderly-and/or-chronically-ill narrowing) are verified
2026-08-20 and **not disputed**. This is not a defect in the carried row.

**The sibling-analogue instruction is right and should be executed** — the same shape will hold for
Durham, Waterloo, London and Niagara — **as sibling rows, not as catchment widenings.** Run the pass
across the finished registers, not just `data/`. The Indigenous axis is where this hits hardest: its
own stated trap is that a nation may administer its own services, so an area-scoped catchment on a
nation-scoped programme is exactly the wrong shape.

---

## B. Absences — restated at their proper grain

### B1 — O143 · Community Funding Framework: **the absence holds, but only CFF-scoped**
No row. ⚠ **The corrected URL matters — the recorded one 404s;** the live page is the City's
community-funding overview under `ottawa.ca`.

The eleven priority groups are confirmed verbatim, in the City's own order: *"2SLGBTQQIA+ community
members · Francophones · Immigrants and newcomers · Indigenous Peoples · Older adults · People living
in poverty · **People with disabilities** · Racialized people · Rural residents · Women · Youth."*
Three funding priorities the record lacked: **Poverty reduction · Community development · Social
infrastructure**. A sixth stream also exists — **Civic Events Funding**.

⚠ **THE ABSENCE FAILS AT THE GRAIN A FAMILY CARES ABOUT AND MUST BE RESTATED.** At its literal grain
— *"a City-funded (as opposed to OHA-funded) adult day program, homemaking service, or medical
transportation service, branded as such, **under the CFF**"* — it survives. But:
- **The City runs two adult day programmes itself**, first-party on its own long-term-care page (see
  A6): *"Carleton Lodge and Centre d'accueil Champlain offer Adult Day Programs."* City-**operated**,
  not CFF-funded, and their apply route is Ontario Health atHome or **310-2222**.
- **The City does run a municipal homemaking service** — `prog_ottawa_home_support_services`, in
  this batch.

So: **this must never be read as "the City runs no adult day programme" or "no homemaking service".**
Restate as CFF-scoped only, and cross-reference both.

The "trap" the finder identified is confirmed a second time on a City-run programme: the referral
gate is provincial even on a City service. (WOCRC states *"We are a Health Service Provider (HSP)
funded, in part, by Ontario Health"* and its Adult Day Program requires an Ontario Health atHome
referral and a confirmed dementia diagnosis, on the same webpage as its City-funded Snow Go Assist.)

Currency, now first-party-linked: *"On **March 11, 2026**, City Council approved the recommendations
of the **Community Funding Framework Midterm Review Report**"*, with an eScribe permalink and the
report at `DocumentId=297716`; plus the **2024 Community Funding Annual Report** at
`documents.ottawa.ca/sites/default/files/cf_annual_report_2024_en_0.pdf`. **The recipient enumeration
judged "out of budget" is one fetch away — do it rather than ship an absence.** Stream status is
published in the page title ("Project Funding - open", "Emerging Community Need Funding - closed") —
a free freshness signal; phrase as *"streams open and close on an annual cycle and the City marks
status in the page title — check before applying."*

### B2 — O250 · Somerset West CHC: **the conclusion was right and the method was invalid**
No row. The v2 correction ("REFUTED, not merely downgraded") is **too strong** and shipping it as
written would discard a correct finding.

**Mechanism confirmed independently:** `swchc.on.ca/sitemap.xml` is a **WIX-generated sitemap index**
(`generatedBy="WIX"`) listing five children, one of which is
`dynamic-programs_p_7106f1f4_66eb_4fad_8707_fc5d49184f35_0_5000-sitemap.xml`, containing **exactly 64
`<loc>` entries**. A nav walk of a Wix or JS-rendered site is not an enumeration, and the original
absence was built on one.

**But all 64 programme slugs were then enumerated, and none is keyed to a physical or developmental
disability.** The set is early-years/prenatal, harm reduction and HIV, community-specific
counselling, five seniors' programmes, food security, primary care and chronic disease, mental
health, housing and social, fitness, and three French-language programmes. **Record it as: the
pass-1 conclusion stands, at its proper grain and by a valid method.**

⚠ **ONE ENTRY IS A GENUINE CANDIDATE AND BOTH PASSES MISSED IT:** `complex-respiratory-care-program`.
A complex/technology-dependent respiratory service is squarely inside the "medically fragile or
technology dependent" needs type the City itself uses. **Flagged, not shipped** — its own page was
not read. See C3.

A francophone finding falls out of the enumeration: SWCHC publishes at least three French-language
programmes (`programme-parascolaire`, `les-libellules`, `toi,-moi-et-la-mère-l'oie`) while **not**
being FLSA-designated. Designation and delivery are different questions.

**The transferable rule, restated so it is usable:** for any Wix/JS-rendered agency site, fetch
`/sitemap.xml`, follow the `dynamic-*-sitemap.xml` children, and enumerate `<loc>` — *then* decide.
**Any CHC absence in this register resting on a nav walk is suspect on the same grounds.** Best
currency anchors, and neither pass used them: sitemap `lastmod` — dynamic programmes 2026-07-24,
pages 2026-08-20, blog posts 2026-07-22.

### B3 — O262 · Wabano Centre: the absence is narrowed, and the correction needs tightening too
No row. The v2 correction is **upheld in full**: an absence built on
`wp-json/wp/v2/PAGES?per_page=100` is a complete dump of **one** WordPress post type and is silent
about every other one. Wabano's programming also lives in the **events** type, which that endpoint
cannot return, so *"no dedicated disability/developmental program exists"* is refuted at its own grain.

⚠ **But the correction over-corrects.** What the events type actually contains is an **FASD awareness
DAY** — an awareness event, not a service. The honest finding: *"Wabano runs FASD-related awareness
programming and is listed by FASD ONE; the claim that no disability programming exists is refuted,
but **no dedicated disability/developmental service was found either**."* Shipping "there is a
disability program at Wabano" would be wrong in the other direction.

**The generalisable rule, so it binds:** a `wp-json` enumeration is complete for the post type it
names and silent about every other one. An absence built on `/pages` must (a) say so, and (b) first
pull **`wp-json/wp/v2/types`** — one call — then sweep every content-bearing type it returns.
**`types` is the cheap universal probe; `/pages` is not.**

The same class bit twice more elsewhere in this pool and belongs in the method log: Horizons'
`/summer-camp/`, `/programs-fees/` and `/admission-requirements/` exist in `wp-json` but are absent
from the site's navigation link graph; and the CHEO Play and Learn block sits inside a JS-collapsed
accordion that plain `curl` + HTML-strip does not expose and `r.jina.ai` does. **A nav walk, a
link-graph crawl and a raw-HTML fetch each have their own blind spot, and none of them is the
sitemap.** Three near-misses (Bernard Grandmaître Respite Centre, the Wabano Clinic autism-welcome
statement, the Eye/Dental Clinic) were not re-tested. Events calendar live through at least
2026-10-23; cite as "read 2026-08-22", since calendars roll.

### B4 — O282 · Ottawa's FLSA-designated agencies — **do NOT ship a completeness claim**
No row. This is a method rule that has now been applied **per row** across this batch, which is what
the Ottawa addendum asks for.

The refutation is confirmed verbatim — item 7: *"**Andrew Fleck Child Care Services** in respect of
the programs carried out on behalf of the Ministry of Children and Youth Services."* The operator of
CISS is designated, and the "complete set of six" missed it because the reader matched on the
programme brand (CISS) rather than the legal name (Andrew Fleck) — the operator/brand seam.

⚠ **BUT THE CORRECTION UNDERSTATES ITS OWN CASE BY ABOUT A FACTOR OF SIX, AND SHIPPING IT AS WRITTEN
WOULD RE-ASSERT A FALSE COMPLETENESS CLAIM.** Reading the current consolidation, the Ottawa-area
designated agencies with a real disability or disability-adjacent hook include **at minimum**:

| Item | Agency | Scope |
|---|---|---|
| 6.1 | Amethyst Centre Ottawa / Centre Amethyst d'Ottawa | MoH |
| 7 | Andrew Fleck Child Care Services | MCYS programmes |
| 8 | L'Arche-Ottawa | MCCSS — blanket |
| 14 | Association pour l'intégration sociale d'Ottawa | MCCSS |
| 20.2 | Canadian Mental Health Association, Ottawa Branch | MoH |
| 63.1 | **CHEO** | Ministry of Health **and** MCCSS |
| 95.1 | Counselling and Family Service Ottawa | incl. the Community Integration Program |
| 148.1 | **Meals on Wheels Ottawa** | MoH |
| 159 | Options Bytown Non-Profit Housing Corp | *"but only in respect of the Supportive Housing Program"* |
| 160 | OCAPDD | *"but only in respect of community participation services and support, employment supports, supported independent living and supported group living settings"* |
| 161 | Ottawa-Carleton Regional Residential Treatment Centre | MCSS |
| 164 | The Ottawa Hospital | **General Campus only** |
| 165 | Ottawa Salus Corporation | scoped to six named sites/services |
| 168 | Personal Choice Independent Living | *"but only in respect of supportive housing services, attendant care services and case co-ordination programs **at the Bronson Avenue site**"* |
| 172 | Pinecrest-Queensway CHC | *"but only in respect of the programs carried out by the Ontario Early Years Centre Ottawa West-Nepean"* — **First Words is NOT covered** |
| 183 | Service Coordination for Persons with Special Needs (SCS → DSOER) | **unscoped**, MCCSS |
| 200 | Les Sœurs de la charité d'Ottawa — Élisabeth-Bruyère, Résidence Saint-Louis, Saint-Vincent | MoH / LTC |

**Do not ship "the complete set is exactly six plus Andrew Fleck."** Ship the per-row rule:
designation is a per-agency (often per-programme, sometimes per-**site**) field, checked against the
current consolidation. Site-level scoping is the trap.

⚠ **AND THE STATUTORY RIGHT AT CISS IS NARROWER THAN THE CORRECTION CLAIMS.** Item 7 designates
Andrew Fleck *"in respect of the programs carried out on behalf of the Ministry of Children and Youth
Services"* — a **scoped** designation. CISS is delivered as the City of Ottawa's Special Needs
Resourcing under the child-care envelope (Ministry of Education / CWELCC), which is not obviously "on
behalf of MCYS". Ship it as *"Andrew Fleck Child Care Services is an FLSA-designated agency for its
ministry-funded children's programmes"* — true and checkable — **not** as an unqualified right at the
CISS front desk. Andrew Fleck's own site offers service in French anyway, so the practical answer is
unchanged; the legal one should not be overstated.

**Document facts:** the current consolidation has **265 numbered items, of which 45 read "Revoked"**
(~220 live) — the *"~215 items"* figure came from a pinned `/v39/` and is close by luck, not method.
Current from 1 January 2026, current to the e-Laws currency date of 19 August 2026; last amendment
O. Reg. 332/25. **Because items are revoked and renumbered regularly, any designation fact must be
dated to the consolidation it was read from — and citations must use the UNVERSIONED regulation
URL, never a `/vNN/` path**, which freezes superseded ministry names (measured on L'Arche, item 8).

⚠ **One designation could not be settled this pass and is carried unverified on `loc_ocapdd`:**
e-Laws served `ontario.ca/laws/regulation/930398` as a ~54 KB React shell to every client tried, and
the `/api/navigation/...` endpoint 502'd, so the two e-Laws REST calls the addendum specifies could
not be made from that batch. The OCAPDD scoping clause (item 160) is quoted above from the reading
that did succeed; re-confirm it at the next refresh.

---

## C. Escalations — verified enough to name, not enough to author

### C1 — Infant Hearing Program (Ottawa and Renfrew County)
`firstwords.ca`, verbatim: *"The **Infant Hearing Program** offers free hearing screenings to babies
**ages 0 to 2 months** living in **Ottawa and Renfrew County**."* One of the province's three
mandated early-identification programmes, dead-centre for this population, and it shares a website
with First Words while having a different age band. **Needs its own row after a first-party pass.**

### C2 — Blind-Low Vision Early Intervention Program (Eastern Ontario)
Same site, verbatim: *"The **Blind-Low Vision Early Intervention Program** offers free support and
services to children **ages 0 to school entry** living in **Eastern Ontario** who are blind or have
low vision."* ⚠ **Its catchment is EASTERN ONTARIO — wider than First Words — and must not inherit
`prog_first_words_ottawa_renfrew`'s.** Needs its own row.

### C3 — Somerset West CHC, `complex-respiratory-care-program`
See B2. A complex/technology-dependent respiratory service inside a CHC. Enumerated from the sitemap;
**its own page has not been read.** Escalate as a candidate rather than folding it into an absence.

### C4 — The Royal's **Forensic Dual Diagnosis Consultation Clinic**
Carried in `loc_royal_integrated_forensic`'s summary and notes because it is the most useful item on
that page for an Ottawa caregiver, but it deserves its **own row**: *"provides consultation and
support to individuals with a developmental disability who appear to be on a forensic trajectory **in
efforts to divert the individual from entering the forensic system**. The team consists of a
Registered Nurse, a Behavioural Therapist and a consulting Psychiatrist."* Upstream diversion —
help **before** the criminal justice system. ⚠ The referral route is **probable, not certain**: the
sentence *"Access to this service requires a referral from a physician. Individuals without a family
doctor may request a referral from a walk-in clinic physician"* sits immediately **above** the clinic
description rather than inside it. Settle that before a row ships.

### C5 — MFS-NCR **Family Navigation**
Under which the Sensory Lending Library sits: *"Reach out to our main inbox to find out **what
community resources are available to you and your family in the National Capital Region**."*
MFS-NCR runs a **navigation service** for military families in Ottawa — structurally the same job
this project does, for a defined population. Worth a row of its own, not a footnote under a lending
library. Adjacent uncarried MFS-NCR services in the same sitemap subtree: a Veterans stream including
**care-for-the-caregiver**, **COPE (Couples Overcoming PTSD Everyday)**, Legion Family Support,
Mental Health First Aid, goodnight-bags, child-care-in-the-ncr, deployment-support-for-families.

### C6 — Ottawa Rotary Home's **Adult Respite** and **Adult Day Program**
Named on the operator's own site alongside the Children's Respite programme this batch authored, but
not modelled in depth (no eligibility, cost or booking mechanics gathered). Adults 21+ are served.
Also unmodelled: the Medically Complex Program and the Preschool Program.

---

## D. Cross-cutting method items surfaced by this batch

1. **Cite FLSA designations against the UNVERSIONED regulation.** A pinned `/vNN/` path freezes a
   superseded ministry name — measured on L'Arche (item 8), where the pinned French text says
   *"ministère des Services sociaux et communautaires"* and the current English says *"Ministry of
   Children, Community and Social Services."* Applies to **every** FLSA citation in this pool.
2. **`cafconnection.ca → cfmws.ca` is a URL-freshness trigger** for every row pointing at
   cafconnection.
3. **Phone-ledger items from this batch.** ⛔ Do not publish: `613-748-5899` (claimed DSOER intake;
   no first-party support) · `613-621-3048` (LDAO-C; the correct number is 613-621-3043) ·
   `613-741-4390` (claimed OC Transpo customer service; on no source page) · `613-563-4021` and
   `TTY 613-567-2937` (claimed VLRC Ottawa; not on VLRC's own page, likely stale CNIB-era) ·
   `613-741-5525` (the Glebe Centre's transposed digit for Ontario Health atHome; correct is
   613-745-5525) · `1-822-668-8258` (published by CJFO for Legal Aid Ontario; **there is no 822 area
   code in the NANP** — LAO's line is 1-800-668-8258). ✅ To ledger as first-party but needing a live
   confirmation: `613-567-1119` (Aphasia Centre, on a page unchanged since 2024-10-18) ·
   `msfncr@cfmws.com` vs `mfsncr-sensorylibrary@cfmws.com` (a two-letter transposition; one is wrong
   and a mistyped mailbox fails silently).
4. **A "misleading 200" class was measured twice more here** — a dead HTML comment that reads as body
   copy once tags are stripped (OC Transpo), and a video transcript carrying a retired catchment
   while the real boundary lives on a sibling page (ANCHOR). Both misled a pass on `ottawa.ca` /
   `octranspo.com`. Non-body text on a City page is a recurring trap, not two accidents.
