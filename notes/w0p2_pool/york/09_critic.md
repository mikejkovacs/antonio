# York W0P2 — FRESH ADVERSARIAL CRITIC (Phase B2)

STATUS: **COMPLETE** (2026-08-19, ~16:10–17:15).

**VERDICT ON CONVERGENCE: NOT CONVERGED.** A fresh critic surfaced **3 genuinely new shippable
finds in about an hour** (Routes Connecting Communities · DSAYR · the Vaughan universal windrow
service) plus four live agency leads (OPVIC · VOICE for Deaf and Hard of Hearing Children ·
Association for Bright Children York North/South · Horses at Heart) — above the ≤2 bar, and all of
them fell out of nameable axes in §4, so the miss is systematic, not residual. Two corrections
(§1: the 398/93 inference; the inverted Passport fact in finder 08) must be applied before the row
build regardless.

Read in full before attacking: 00_critic_brief · 00_inventory_york · 00_finder_brief ·
00_orchestrator_browser (888 lines) · 00_corrections · 00_corrections_04 · york_pool.csv ·
01_municipal + hunt + subA (616 lines) · 02_211index · 03_cmsm (727 lines) · 04_provlocal
(883 lines) · 05_news · 06_snowball (657 lines) · 07_blindspots (629 lines, re-read off disk) ·
07_blindspots_hunt · 08_sub_a_grants (re-read off disk after it grew from 190 to 390 lines —
the still-being-written warning was real) · 08_gapfill_hunt. Grep-checked: 03_sub_housing (COHB),
hunt records, extracts.

## 1. CORRECTIONS

### C-CRIT-1 ⭐ The O. Reg. 398/93 conclusion (§B13) is right on its scan and WRONG in its inference —
### three DESIGNATED agencies deliver into York, and the sweep ships rows for two of them
**Finders' claim (orchestrator §B13):** *"No York AGENCY carries a designation — so there is no
locally-designated transfer-payment agency a francophone family can be routed to as of right"*; the
practical routes are *"the non-designated bodies finder 06 found (AFRY, and the Centre francophone du
Grand Toronto's 'On y va' provision)."*

**What I established (browser, `ontario.ca/laws/regulation/930398`, full consolidated text, 70,608
chars; all 216 schedule items enumerated by regex over `document.body.textContent`, 2026-08-19):**
1. **Item 158: "Ontario Health atHome." — designated, with NO scoping clause at all** (compare its
   neighbours, which are scoped "but only in respect of…"). The body that runs York's home care —
   the same body the sweep is shipping for the `oh_athome_branch` cell — is a designated public
   service agency under the FLSA.
2. **Item 49: "Centre francophone du Grand Toronto" — designated** *"in respect of the programs
   carried out on behalf of the Ministry of the Attorney General, the Ministry of Children, Community
   and Social Services, the Ministry of Health and the Ministry of Labour, Immigration, Training and
   Skills Development."* Finder 06 established CFGT operates York's two French EarlyON sites — so the
   orchestrator's sentence explicitly labels a **designated** agency as "non-designated". (Honest
   caveat: EarlyON is Ministry of **Education** funded, which is NOT in item 49's ministry list — so
   the On y va provision itself may sit outside the designation's scope. But CFGT's MCCSS/MOH-side
   services, which its own services index publishes — santé et santé mentale, enfance et famille —
   are inside it.)
3. **Item 16: "Autism Society Ontario"** — designated *"in respect of the Ontario Autism Service
   Navigation Program"* (MCCSS). Autism Ontario's Central East office in Richmond Hill (finder 02
   candidate 15) is its local delivery presence for exactly that navigation function.

**The corrected two-part answer:** no York-HEADQUARTERED agency is designated (the scan is right, and
I re-verified it against agency names, not just place names: Blue Hills, New Leaf, Kinark, Kerry's,
YSSN, Community Living ×3, Cedar Centre, Krasman, Reena, Southlake, Mackenzie, Oak Valley — all zero
hits). But a francophone family in York — above all in Markham, the designated area — DOES have
designated routes: Ontario Health atHome (unscoped), CFGT (four ministries), and Autism Ontario
(autism service navigation). Writing "no designated agency, routes are non-designated" flattens that.

**Method criticism attached:** the §B13 scan was a PLACE-NAME scan. A designation names the agency,
not its service area — a province-wide or Toronto-named designated body serving York is invisible to
`York|Markham|Vaughan…` greps by construction. The scan answers "is any York-named agency
designated?"; it cannot answer "does any designated agency serve York?" — and the second is the
question a family asks.

### C-CRIT-2 ⭐ Finder 08 carries an INVERTED Passport fact that would corrupt a correct carried row
**Finder 08's claim (`08_sub_a_grants.md` §5, YSSN row):** *"Also York Region's Passport agency is
Catulpa, not YSSN — see existing memory note."*
**REFUTED, from the carried data and every other finder:** `data/local_resources.csv` row
`loc_yssn_passport` — *"YSSN administers Passport funding for York Region"* — and
`loc_catulpa_passport` — *"Catulpa is the agency that runs the Passport program for **Simcoe
County**"*. The memory note finder 08 half-remembered is the SIMCOE fact ("Passport=Catulpa not
YSSN" was recorded about Simcoe's onboarding). YSSN's own site (orchestrator §B3) lists the Passport
Program under its Coordination Services. **If the row build applies 08's aside, it damages a correct
row** — exactly the Hamilton/Toronto "correction refuted by the carried row" failure mode, instance
three-plus-one. Strike the sentence from 08 before consolidation.

### C-CRIT-3 ⭐ The Vaughan snow story is wrong in the useful direction — Vaughan has a UNIVERSAL
### free windrow service, and the network is 9/9, not 8/9
**Finders' claims:** finder 02: *"Vaughan is the one York municipality with no record in this
network"* (211central). Finder 01 sub-agent A, verified absence #1: *"Vaughan has NO municipal
windrow / snow-clearing program keyed to disability"* — presenting the paid CHATS referral as "the
only assistance the City lists", and its cross-municipal note #2 contrasts only Richmond Hill
(automatic) with Newmarket (apply, 100 spots).
**What I established:** `centralhealthline.ca/displayService.aspx?id=222816` — **"York Region Snow
Removal Assistance Network - Vaughan", last updated November 11, 2025** (the same network, same
update date as the eight records finder 02 found): *"Windrow-clearing service for all residential
driveways"*, ~80% of the windrow cleared **within four hours of plowing**, eligibility *"Residents of
Vaughan"*, **Fees: None**, *"Application: Not applicable"*, website
`vaughan.ca/residential/roads-and-traffic/roads/winter-maintenance/windrow-clearing` — a child page
sub-agent A never loaded (it keyword-scanned the parent, saw `windrow=true`, and reported only CHATS).
**Consequences:** (1) sub-agent A's absence is literally true but produces the wrong caregiver
answer — a Vaughan family needs no disability program because the City clears every driveway's
windrow automatically, free; Vaughan is the Richmond Hill shape, not the "paid CHATS or nothing"
shape. (2) Finder 02's 8-of-9 count for `snow_or_yard_assistance` should be **9 of 9** — the ninth
record simply lives in the healthline index rather than 211central. (3) Registry data error worth
noting: the healthline record gives Vaughan City Hall's address as "2141 Major Mackenzie Dr,
**Newmarket**" — the street is right, the city is wrong (it is Vaughan/Maple).

### C-CRIT-4 `prog_york_home_repair_program` — finder 04's handoff completed in the browser: the
### Region's own site search knows the program ONLY from 2014–2016 council records
**Finders' state:** finder 05/04 established the row is unverifiable (all four stored URLs are a
generic landing page; guessed deep paths 404; Wayback shows `york.ca/homerepair` dead since
2024-05) but could not defeat york.ca's JS-only Solr search; the consolidated corrections file
carries it as "confidence downgrade + phone".
**What I established (browser, 2026-08-19):** york.ca's search is Searchstax Solr and its query
parameter is `search=`, not `keys=` (a `keys=` URL renders the widget with NO results — a trap for
the next person). Exact phrase `"Home Repair Program"` returns **5 results, ALL of them
council/committee records dated April 2016 and November 2014** (Table of Contents, Council Nov 13
2014, CoW Agenda Apr 7 2016, Council Minutes Nov 13 2014, CoW Report 6 2016). **Zero live program,
support, or housing pages.** The unquoted query returns 1,143 OR-matched results whose first page
contains nothing relevant (the Solr OR-matches, same behaviour finder 08 measured on eSCRIBE).
**Verdict:** the downgrade is CONFIRMED and strengthened — on the Region's own indexed web estate the
program exists only in decade-old council paper. Still not proof it ended (the 2014 report delegated
changes to the Commissioner, so no paper trail is expected either way): the phone item stands, but
the row should not merely be downgraded — its `overview/eligibility/apply` URLs should be emptied or
pointed at Access York, because every URL it carries actively misdescribes what a family will find.

### C-CRIT-5 The two municipal verified absences HOLD — confirmed on legs the orchestrator did not use
**Whitchurch-Stouffville (Y012):** the Town's *Registration* page (`/play/recreation/registration/`,
loaded via WebFetch 2026-08-19) states in its own words: *"We offer funding through York Region's
recreation subsidies [and] the Canadian Tire Jumpstart program to families who qualify"* — a second
Town page naming only external funders. A site-scoped search (`site:townofws.ca "fee assistance" OR
"financial assistance" OR subsidy`) surfaces no other candidate page.
**Georgina (Y015):** `georgina.ca/recpass` (the Town's monthly access-pass page, not read by the
orchestrator) publishes tiered pricing ($18/$22/$27/$44 + 20% non-resident surcharge) and **no
subsidy, low-income, ODSP or disability discount of any kind**. Both absences survive adversarial
re-checking; I could not break them.

### C-CRIT-6 Finder 03's "four vs five dental clinics" contradiction RESOLVES: the fifth clinic
### exists, in Sutton (Georgina), and york.ca's own Locations block omits it
**Finder 03's flag:** york.ca prose says *"five dental clinics"* while its Locations block, map
widget and facility directory list four (Newmarket, Richmond Hill, Markham/Unionville, Vaughan) —
*"Georgina/northern York has no listed clinic"*, phone to settle.
**What I established:** the fifth clinic was already sitting in finder 02's own record list
(`/92990103/` — 02 listed the id but nobody joined it to 03's contradiction).
`211central.ca/record/92990103/` — **"Dental Clinics - Sutton", 20849 Dalton Rd, Georgina**,
operated by York Region Community & Health Services (Public Health), Children and Youth Dental
0–17 + seniors stream, Fees: None, Health Connection 1-800-361-5653, **Last Updated November 24,
2025**. So "five" is the correct count and the defect is york.ca's Locations block, not the prose.
Northern York DOES have a clinic — the opposite of 03's tentative reading. (Residual: the record is
a registry, not the clinic's own page; keep the phone check, but it is now a confirm-a-known-site
call, not an open hunt. Note also 20849 Dalton Rd is a shared community building — Community Living
Georgina and Routes Connecting Communities publish the same street address.)

### C-CRIT-7 The YRT fare figure the build was told to fetch — fetched, with sources
The corrections file (C1c APPLY) says the build must take the post-increase fare from yrt.ca. It is:
**adult PRESTO $4.12 → $4.24, cash/credit/debit $4.50 → $4.65, a 3% increase effective July 1,
2026**, approved in the Region's 2026 budget. Sources: `yrt.ca/en/news/yrt-fare-changes-coming-july-1-2026.aspx`
+ `york.ca/newsroom/news/yrt-fare-changes-coming-july-1-2026` (both surfaced 2026-08-19; the TAP
50% discount is restated alongside, still live). NB `yrt.ca/en/fares/fare-prices.aspx` is 404 —
the fares tree moved to `/en/fares-and-passes/…` (fare chart at `/en/fares-and-passes/fare-chart.aspx`);
re-point any stored fare URL.

### C-CRIT-8 Finder 08's biggest open question — the Krasman ODSP Application Support Worker —
### is answered: the service is on the live site, gated by OW referral
08 §7.1 asked whether the CIF-funded *"Application Support Worker: case management to guide
residents through Ontario Disability Support Program application process"* ($139,620 in 2024,
absent from the 2025 report) still exists. **It does:** `krasmancentre.com/what-we-do/` (via
r.jina.ai, 2026-08-19) lists **"Application Support Worker (referral through Ontario Works)"**
among current services. Two facts for the row: the route is **referral through Ontario Works**
(not self-referral), and the page's published warm-line number is **1-888-777-0979** — which
matches the healthline listing, partially resolving 08's number conflict (06's 1-888-780-0724 came
from the /contact/ page; both may be live — one phone item, not two).

### C-CRIT-9 Blue Hills Child and Family Centre = York Hills' former name — carry the alias
Not in any finder file: York Hills (finder 06 candidate 10, weak "© 2022" footer) is the renamed
**Blue Hills Child and Family Centre** — `bluehillscentre.ca` 301-redirects to `yorkhills.ca`
(verified 2026-08-19), and the org's LinkedIn slug is still `blue-hills-child-and-familycentre`.
Older directories (yorkinfo.ca record NKT0968) still list "Blue Hills Child and Family Centre,
Children's Mental Health Centre Aurora". Families and old referral lists will search the old name;
the row should carry it as an alias. (The rename also explains part of York Hills' thin
self-published currency.)

### Confirmations from adversarial re-checking (no defect found — do not re-litigate)
- **Aptus Treatment Centre's Richmond Hill site is real** — I suspected the M-namesake trap
  (fax 416-, "Roney Ave" sounded Toronto). Aptus's own contact page lists BOTH sites: 301 Roney
  Avenue, Richmond Hill L4C 2H4 (905-761-7948) and 111 Anthony Road, Toronto M3K 1B7. Finder 02's
  record stands.
- **The §B6 New Leaf refutation HOLDS.** I re-scanned the full consolidated O. Reg. 398/93 text for
  "New Leaf": zero hits — New Leaf holds no FLSA agency designation, consistent with the
  refutation's two legs. The correction-to-a-correction survives its own audit.
- **Y012 / Y015 (Whitchurch-Stouffville and Georgina rec-subsidy absences) HOLD** — see C-CRIT-5.
- **Community Living Georgina is current** (08's open question 4): it sits on YRDSB's SEAC member
  roster today as "Community Living Georgina District", alongside its 211 records updated May/June
  2026. Not merged. (The 2024/2025 transit-list absence means only that it took no transit fares.)
- **Langar Seva's missing contact (07's gap) filled:** langarseva.ca live — +1 416-628-7041 ·
  meals@langarseva.ca · 8054 Torbram Rd, Brampton L6T 3T2; an Aug 30 event posted. ⚠ The live site
  also names **PSW services** and mental-health visiting — richer than the healthline record.

## 2. NEW SHIPPABLE FINDS

### F1 ⭐ Routes Connecting Communities — volunteer transportation for people with functional
### limitations, northern York (uncarried; in no finder file as a candidate)
- **What it is:** a not-for-profit (est. 1989) providing door-through-door volunteer transportation
  plus food delivery, friendly calls and social programs.
- **Who runs it:** Routes Connecting Communities Inc. — charity; York Region CIF-funded (appears in
  the Region's 2023/2024/2025 grant lists, which is where the sweep left it as "routing knowledge").
- **Catchment:** York Region — its own site names Newmarket and Georgina; its CIF-funded Community
  Action Tables are "Northern Georgina" and "Central Newmarket".
- **Disability hook, quoted from routescc.org:** serves people *"experiencing social, physical,
  mental and financial limitations to using common transportation methods"* — a functional-
  limitation gate with **no age restriction stated**.
- **Ages:** none published (NOT seniors-gated on its own prose).
- **Cost:** not published → phone.
- **How to apply:** ride requests via office; a **"2026 Client Handbook"** is published.
- **URLs:** `http://www.routescc.org/` — LOADED-OK (https 301s to http; note for the fetcher).
- **Contact:** (905) 722-4616 · info@routescc.org · 20849 Dalton Road, P.O. Box 160, Sutton West
  L0E 1R0.
- **Currency evidence:** 2026 Client Handbook; current CIF funding (2025 report).
- **Six-test status:** entity ✓ (Region's own grant roster + own site) · URLs ✓ · catchment ✓ ·
  in-population match ✓ (quoted functional-limitation prose; "physical, mental" named) · contact ✓
  · currency ✓. **Gap: fee schedule and booking mechanics → phone.**
- **Why the sweep missed it:** it appeared three times in finder 08's grant tables and once in 03's
  CIF list, always filed under "no disability hook — routing knowledge only, do NOT sweep." The
  eligibility prose on its own site says otherwise. Title-vs-eligibility, in the sweep's own output.

### F2 ⭐ Down Syndrome Association of York Region (DSAYR) — condition-specific family association,
### delivers funded therapy programs (uncarried; in no finder file)
- **What it is:** parent/self-advocate/educator association for Down syndrome across York Region —
  new-parent home visits and packages, **Speech and Occupational Therapy, Music Therapy and Karate
  skill-development programs**, peer connection, WDSD and Buddy Walk events.
- **Catchment:** York Region (name + YRDSB SEAC seat + Richmond Hill PO box).
- **Disability hook:** condition-gated by construction (Down syndrome; families and individuals).
- **Cost:** membership-based; fees not published → phone.
- **URLs:** `https://dsayr.ca/` — LOADED-OK.
- **Contact:** 416-410-DOWN (3696) · 1-800-649-DOWN · info@dsayr.ca · P.O. Box 2063, Station B,
  Richmond Hill L4E 1A3.
- **Independent verification:** current member of YRDSB's SEAC (roster loaded 2026-08-19);
  CanadaHelps charity profile.
- **Six-test status:** entity ✓ · URL ✓ · catchment ✓ · in-population ✓ · contact ✓ ·
  **currency ⚠ — the site's news feed is empty; the SEAC seat is the best currency signal → one
  phone/email touch before shipping.**
- **Why the sweep missed it:** no finder swept condition-specific parent associations (only the two
  ASSIGNED conditions, epilepsy and autism, were covered) and no finder opened the school boards.

### F3 Vaughan universal windrow clearing (cross-listed as C-CRIT-3) — fills
### `snow_or_yard_assistance` for the ninth municipality
Evidence-complete from the funder registry + the City's own child URL: free, automatic, all
residential driveways, ~80% of the windrow within 4 hours; healthline record 222816 updated
2025-11-11; `vaughan.ca/residential/roads-and-traffic/roads/winter-maintenance/windrow-clearing`
(Akamai-blocked to fetch — browser-lane per the standing Vaughan rule if the City's own prose is
wanted). Its row is the **"no program needed" shape**: the correct Vaughan answer is "automatic,"
not "call CHATS and pay."

### Leads surfaced but NOT worked to the bar (hand to the axis sweeps in §4)
- **Ontario Parents of Visually Impaired Children (OPVIC)** and **VOICE for Deaf and Hard of
  Hearing Children** — both hold current YRDSB SEAC seats; neither is in any finder file. Sensory-
  disability FAMILY associations are distinct from the Tri-Regional service programs finder 04 found.
- **Association for Bright Children of Ontario — York Region North and York Region South** — two
  SEAC seats; gifted/LD overlap population.
- **Horses at Heart Therapeutic Equestrian Adventures** — eMentalHealth record places it in York
  Region; the therapeutic-riding axis has zero coverage (CARD, the carried body, is Toronto).
- **Hill House Hospice (Richmond Hill), Evergreen Hospice (Markham), Doane House, Hospice
  Georgina** — the hospice/palliative layer appears only as grant-list names; under-65 palliative
  and bereavement services are unswept.

## 3. STRUCTURAL CRITICISMS

**S1. A place-name scan cannot verify a designation absence.** §B13 scanned O. Reg. 398/93 for York
place-names and concluded "no designated agency a family can be routed to." The schedule names
AGENCIES, not their service areas — so a province-wide or Toronto-named designated body serving
York (Ontario Health atHome, item 158; CFGT, item 49; Autism Ontario, item 16) is invisible to that
scan **by construction**. Rule for the runbook: a designation/registry absence claim must state
which question it answers — "no locally-NAMED entry" versus "no entry SERVING the area" — and the
second requires walking the entries, not grepping the area's names.

**S2. One index is not the network.** Finder 02 wrote "Vaughan is the one York municipality with no
record in this network" from 211central alone; the ninth record sat in the funder's sibling index
(centralhealthline 222816, same network name, same 2025-11-11 update date). 07 had already shown
the reverse failure (CHATS's disability limb lives only in the healthline record). The two indexes
are maintained differently; **any "not in the index" claim should name which index and check the
sibling** — for York that pair is 211central.ca × centralhealthline.ca.

**S3. Municipal depth is radically uneven, and the sweep's own best move was applied to 2 of 9
municipalities.** Sub-agent A's sitemap enumeration (its "highest-yield single move") ran on
Newmarket and Richmond Hill only; Vaughan blocked; Markham got a sitemap grep from finder 01 before
it was killed; Aurora, King, East Gwillimbury, Georgina and Whitchurch-Stouffville got
inclusion/recreation pages ONLY (orchestrator browser triage). Consequence — sub-agent A's own
"likely a nine-municipality pattern" flags were never propagated: **assisted waste collection /
medical garbage exemption, library home-service + CELA, accessible-parking privileges, and
lower-tier property-tax-deferral delivery (form + deadline) are each established for only 3–4 of 9
municipalities.** The corrections file already proves why this matters (the Sept-30 deadline was
one municipality's fact asserted region-wide).

**S4. york.ca's Solr search has a silent decoy parameter.** `?keys=` renders a working-looking
search page with zero results and no error; the real parameter is `?search=`, and unquoted queries
OR-match (1,143 hits for "home repair program"; 5 for the quoted phrase). A finder testing `keys=`
would report "site search returns nothing" and be wrong twice. Runbook item alongside 08's eSCRIBE
endpoints.

**S5. The pool CSV is not the pool.** `york_pool.csv` stops at Y024 (consolidator killed ~15:58 by
the host sleep) — it contains ONLY the orchestrator's browser candidates. Every finder-01–08
candidate exists solely in the finder files. Anyone reading the CSV as the candidate set will
under-count the sweep by ~3×. Rebuild before disposition.

**S6. Finder files can smuggle inverted "memory" facts past the corrections gate.** C-CRIT-2 (the
Passport inversion in 08) happened because a finder restated a remembered fact instead of diffing
`data/`. The corrections file's Standing Rule 1 ("diff before you apply") currently binds the
corrections registers only; **asides inside candidate tables are not routed through it.** Rule:
any sentence in a finder file that asserts what Antonio carries must quote the row or be struck.

**S7. What the sweep did RIGHT and should keep** (so the criticisms above are calibrated): the
M-postal namesake rule caught three real collisions (DramaWay, NCFST, the two North York garderies);
absences carry named methods almost everywhere; the still-being-written warning was real (08 grew
2× between my first and second read); and the cross-index join failure (S2) happened exactly once
in a sweep that cross-checked dozens of facts.

## 4. ZERO-COVERAGE CATEGORY AXES (mandatory — each named precisely enough to sweep)

**A1. The school-board special-education layer.** Four boards serve York (YRDSB, YCDSB, CS Viamonde,
CS MonAvenir — the French boards matter given §B7/Markham). Nobody opened any of them. The one page
I loaded — YRDSB's SEAC — is itself an agency index: 14 member organisations, of which **at least
five are uncarried and in no finder file** (DSAYR, OPVIC, VOICE, ABC York North, ABC York South).
Sweep: both SEAC rosters + member contact lists; special-education plans; home-instruction and
Entry-to-School protocols; the YRDSB Deaf/Hard-of-Hearing preschool page finder 04 grazed.
**Proven live: it produced F2 and four leads in one page-load.**

**A2. Condition-specific parent/family associations beyond the two assigned conditions.** Epilepsy
(07) and autism (02/04) were assigned; nothing else was swept: Down syndrome (F2), blind/low-vision
families (OPVIC), Deaf/HoH families (VOICE), CP, spina bifida, MS/ALS local service arms. Sweep:
SEAC rosters + centralhealthline's condition taxonomies + provincial associations' chapter lists.

**A3. Volunteer / community-support transportation (distinct from YRT paratransit).** The
`specialized_transit` cell was closed on Mobility On-Request; the CSS-agency transportation layer
(Routes CC — F1; CHATS transportation; Carefirst transportation, listed in its own 17-service
record) was never swept. Sweep: centralhealthline taxonomy *Transportation* + `region=YorkRegion`
(the exact method 07 proved on meals).

**A4. Adapted sport / therapeutic recreation charities (non-municipal).** Municipal
adapted-recreation is now rich; the charity layer is zero: therapeutic riding (Horses at Heart —
York record on eMentalHealth; CARD is Toronto and carried as such), Special Olympics community
chapters for York municipalities, para-hockey/sledge clubs beyond King's equipment loans.

**A5. Hospice / palliative / bereavement with under-65 relevance.** Hill House (Richmond Hill),
Evergreen (Markham), Doane House (Newmarket), Hospice Georgina appear only as grant-list names.
Visiting-hospice and caregiver-bereavement services are disability-adjacent and age-open; nobody
read one eligibility page.

**A6. The five unswept municipal service classes in six municipalities** (see S3): assisted
waste / medical garbage exemption · library home service + CELA · accessible-parking privileges ·
lower-tier tax-deferral forms and deadlines · municipal snow programs' own pages (the 211 network's
eight child URLs were never loaded).

**A7 (question, not assertion). Post-secondary inclusive-education programs at York campuses** —
whether Seneca's King Campus (in King Township) hosts a CICE-type program for students with
developmental disabilities is UNRESOLVED (my search did not confirm CICE at Seneca; Humber/George
Brown/Centennial versions are out-of-area). One targeted check.

**Axes checked and NOT zero (for the record):** home-delivered meals (07 closed it), epilepsy (07),
Indigenous on/off-reserve (B9 + 06), francophone (B7/06 + my §1 corrections), EarlyON specialized
streams (04, absence A5), fee-for-service DS (02/06/07).

## 5. WHERE I HUNTED (everything, including nulls)

**Pool / repo (grep + read):** all files listed in the header; `data/local_resources.csv` (YSSN /
Catulpa Passport rows — C-CRIT-2); pool-wide greps for COHB (covered in 03_sub_housing), meals
(zero pre-07), Blue Hills (zero), Seneca/CICE (zero), Routes (grant lists only), Special Olympics
(Reena only), Down syndrome (Cherish clause only), hospice (grant lists only), SEAC (08's SNR note
only), Shadow Lake (zero — noted, not pursued).

**Browser lane (in-app pane):**
- `ontario.ca/laws/regulation/930398` — full text rendered (70,608 chars); agency-name scan (Blue
  Hills, New Leaf, Kinark, Kerry's, YSSN, CL×, Cedar, Krasman, Reena, Catulpa, Southlake,
  Mackenzie, Oak Valley + 12 place names) = all null except the known North York/Glendon hits;
  216-item schedule enumeration by regex → items 16, 49, 158 (C-CRIT-1); item-text pulls for
  scoping clauses.
- `york.ca/search?keys=home+repair+program` → decoy (S4); `?search=home repair program` → 1,143
  OR-matched; `?search="Home Repair Program"` → 5 hits, all 2014–2016 council records (C-CRIT-4).

**WebFetch (loaded):** centralhealthline 222816 (Vaughan windrow — C-CRIT-3);
211central 92990103 (Sutton dental — C-CRIT-6); georgina.ca/recpass (no subsidy — C-CRIT-5);
townofws.ca/play/recreation/registration/ (external funders only — C-CRIT-5);
ontario.ca 2026-27 MCCSS OW-administration service objectives ("102 First Nation delivery sites",
unnamed — Georgina Island ODSP-ES question stays OPEN); r.jina.ai→krasmancentre.com/what-we-do/
(C-CRIT-8); routescc.org (F1; note https→http 301); dsayr.ca (F2); www2.yrdsb.ca SEAC roster (A1);
langarseva.ca (contact fill); bluehillscentre.ca → 301 → yorkhills.ca (C-CRIT-9).
**Failed/redirect fetches:** yrt.ca/en/fares/fare-prices.aspx → 404 (tree moved — noted in
C-CRIT-7); routescc.org https → 301 http.

**WebSearch (7 calls, "Ontario" appended):** townofws.ca site-scoped fee-assistance (null beyond
known pages) · Georgina rec subsidy (null — third-party funders only) · centralhealthline CHATS
snow (→ the nine-record network incl. Vaughan) · Aptus "Roney" (→ two-site confirmation) · Blue
Hills 2026 (→ rename) · ODSP-ES First Nations delivery sites + Georgina Island (**NULL — no public
site list found; nearest instruments are the MCCSS service-objectives pages, which count "102 First
Nation delivery sites" without naming them. The B9 open question REMAINS OPEN; do not close it
either way.**) · YRT July 2026 fares (→ $4.24/$4.65) · Seneca CICE King (**inconclusive** — A7) ·
therapeutic riding York (→ Horses at Heart lead) · Down syndrome York (→ DSAYR). [9 searches total
counting the two axis probes.]

**Not attempted (stated so a truncated hunt is distinguishable from a converged one):** phoning
anything (no phone lane); MyCommunityHub API re-verification (07's method was self-documenting);
Wayback CDX (not needed for any of my claims; its earlier outage untested); the four finder
_extract files beyond greps; CHATS MOW under-65 operator confirmation (already correctly flagged
as phone by 07); Y002 Respite Now operator verification (accepted on the orchestrator's browser
evidence).

## 6. TOOL-CALL COUNT
**~55 tool calls** (≈17 Read, 5 Bash/grep, 1 ToolSearch, 10 browser-pane calls, 12 WebFetch,
9 WebSearch, 1 Write + 4 Edits on this file), ~65 minutes.
