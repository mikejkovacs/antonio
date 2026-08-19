# York W0P2 — FRESH ADVERSARIAL CRITIC (Phase B2)

STATUS: IN PROGRESS (2026-08-19, started ~16:10). Written early and re-saved as the attack
proceeds, per the survival rule. Sections fill in below as established.

Read so far: 00_critic_brief · 00_inventory_york · 00_finder_brief · 00_orchestrator_browser
(all 888 lines) · 00_corrections · york_pool.csv (Y001–Y024) · 01_municipal + hunt +
subA (all 616 lines) · 02_211index · 03_cmsm (727 lines) · 04_provlocal (883 lines) · 05_news.
Still to read: 06_snowball, 07_blindspots (48K, still being written — will re-read off disk),
08_sub_a_grants, hunt records, extracts as needed.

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

## 2. NEW SHIPPABLE FINDS
(pending)

## 3. STRUCTURAL CRITICISMS
(pending)

## 4. ZERO-COVERAGE CATEGORY AXES
(pending)

## 5. WHERE I HUNTED
(running log; final form at the end)

## 6. TOOL-CALL COUNT
(running)
