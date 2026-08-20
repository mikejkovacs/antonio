# Peel — evidence dossier (W0 Part 2 retro sweep, 2026-08-19)

**Status: SWEPT. Corrections and candidates committed; NO rows built, NO golden gate run.**
This dossier is written to be read cold. Where it stops, it says so.

Pool: `notes/w0p2_pool/peel/` (2.0 MB, 39 files, uncurated, with hunt records).
Register: `notes/w0p2_pool/peel/peel_pool.csv` — **288 candidates** (header byte-identical to `toronto_pool_PARTIAL.csv`; ids sequential P001–P250), built by
`notes/w0p2_pool/peel/build_peel_register.py`, which is committed alongside it because its dedup
rule is a judgement, not a detail.

---

## 0. The headline

| | |
|---|---|
| Modalities run | **6 measured + gap-fill + adversarial critic + a post-critic axis sweep** |
| Agents | 7 finders + 1 extract-completer + 1 gap-filler + ~10 declared sub-agents + 1 Fable critic |
| Candidates surfaced | **288 consolidated**, of which **25 were found independently by two or more modalities** (one — Peel Respite Services — by **four**) |
| Proposed dispositions | 142 SHIP · 65 NEEDS-VERIFICATION · 31 ABSENCE · 21 OUT-OF-SCOPE · 18 DEPTH · 9 PHONE · 2 ALREADY-SHIPPED |
| ⚠ Verification queue | **89 records flagged `NO-ELIGIBILITY-PROSE`** — the honest measure of how much is *found* versus *verified* |
| Row corrections found | **20+ across seven correction files**, including three that change who administers a carried row |
| New rows built | **0** — this was a sweep, not a build |
| Phone-ledger lines added | **15** (orchestrator + finders) |

**Peel entered this sweep as the thinnest area we cover: 10 local programs and 10 local
organisations for ~1.5 million people**, against Toronto's 37 rows and Halton's 83. The gap is real
and much larger than 288 candidates makes it look, because Peel's own special-needs directory
carries **406 records** for the area (§4).

**But the sweep's most valuable output is not the count.** It is three things: what is *wrong* in the
ten rows we ship, one coverage cell that **inverts** the answer Toronto established, and a directory
nobody knew existed.

---

## 1. ⏰ The findings with dates on them

**Three live time-bombs and one already past.**

1. **Brampton Snow Removal Financial Assistance is CLOSED today and reopens ~October 2026.** New
   applications closed **2026-04-30**; the renewal/reimbursement window closed **2026-07-31**;
   *"Applications for the 2026/2027 winter season are expected to reopen in October 2026."* Any row
   must be **phrased true in both windows** — a family reading it in October must not be told it is
   closed. **Refresh trigger: October 2026.**
2. **Caledon's Argo Transit on-demand pilot starts mid-September 2026** — a 15-month pilot serving
   Bolton, Caledon East and Mayfield West/Southfields, connecting to Brampton Transit, YRT and GO.
   **It has not started.** And the Town publishes the exclusion that matters: *"At this time, ATP is
   not currently planned to subsidize Argo Transit fares as the Pilot commences in Fall 2026."*
   **Nothing is published about its accessibility, wheelchair-accessible vehicles, or a free
   support-person policy.** That is a genuine present-tense absence and a September 2026 re-check.
3. **TransHelp's Specialized Transit Master Plan is in open consultation** — meaning TransHelp's
   rules are about to change, on a service we already carry.
4. **Caledon summer-camp participant profiles are due by the start of June** or entry is denied. The
   most actionable date in the Caledon material, and months earlier than a family would think to act.

---

## 2. What verification changed — in ALL directions

### 2a. Corrections to carried rows (the ten programs we ship)
| row | what the evidence says |
|---|---|
| `prog_peel_property_tax_rebate_pwd` | **⚑ The programme DEVOLVED to the three municipalities.** Brampton's own page: *"This program replaces the previous programs offered by the City and the Region of Peel."* The Region points applicants at the lower tier. **Our regional row names a body that does not take the application.** Caledon **$1,050** · Brampton **$590** (2026) · Mississauga unpublished |
| `prog_peel_renovates` | **Not findable as a live programme** on four legs (§3). Must not assert a live application route or point at `peelregion.ca/peelrenovates` |
| `prog_peel_housing_stability` | **Name and route are stale.** The live equivalent is *"Keep housing and avoid eviction"*. And Peel's own two pages contradict each other: `/services/disability-additional-benefits` still tells ODSP recipients to use the **housing screening tool**, which `/housing-social-support/help-housing` says *"is no longer available"* |
| `prog_peel_disability_additional_benefits` | ODSP-only; a four-item form menu; a vision restriction for "ODSP dependent adults"; a no-reimbursement rule. **Negative finding worth carrying: Peel publishes NO item-by-item discretionary menu with dollar caps**, unlike Toronto's ~12-item menu. OW-side dental/denture/emergency eye care runs through **Accerta**, not this programme |
| `prog_peel_housing_subsidy` | One row over **five** subsidy types, including **portable subsidies** that move with the person within Peel. 2026 limits now available. **No modified-unit/accessible-unit priority stream is named** |
| `prog_peel_affordable_transit` | **Expanded to Caledon and to single fares on 2026-04-01** (now past — state as current). Adult floor 20; youth 13–19 separate; automatic enrolment in the GO Transit affordability pilot; 20-business-day SLA; registered PRESTO required. Disability route in: ODSP statements are accepted income documents |
| `prog_mississauga_activeassist` / `prog_brampton_activeassist` | Both **$275 per eligible family member** — but Mississauga's runs **one year** and Brampton's **two**, and their LICO tables differ. **Do not copy one city's row onto the other.** Brampton accepts an **ODSP drug benefit card as sole proof of income** |
| `prog_caledon_support_inclusion` | Large depth gap — adapted vs integrated are two different products; inclusion staff do **no** medical, therapeutic or 1:1 behavioural support and **none at all for drop-in**; ongoing support is rationed to **one course per season** on two weeks' notice |
| `prog_peel_transhelp` | No factual error; a large operational layer missing (Mandatory Support Person designation, taxi vouchers, appeals, missed-trip rules) |
| `loc_dsocwr`, `loc_cwsds_passport` | Add office addresses and the host agency; CWSDS has an **age-5 respite gate** |
| Inventory: `oh_athome_branch` | **⚑ Peel spans TWO Ontario Health atHome regions** — Mississauga Halton (1-877-336-9090) **and Central West** (1-888-733-1177). Our inventory records one. **Three independent sources** |

### 2b. Corrections that did NOT apply, and corrections OF corrections
**W0 Part 1 expects ~25% of a backlog to be refuted. This run produced three reversals, and two of
them were of the orchestrator's own work.** They are recorded in place rather than edited away.

- **⚑ §9 — the orchestrator was wrong about property tax.** I read Caledon's and Mississauga's
  municipal rebates as **stacking on top of** the regional one. Finders 01 and 03, from sources I had
  no reason to open, showed the programme **devolved**. Every fact I had was accurate; the inference
  joining them was not. **"There are more rebates than you thought" is a missed-opportunity error;
  "the row names a body that does not take your application" is a dead-end error** — I had described
  the milder of the two.
- **⚑ §17 — a genuine dispute the sweep did not manufacture a consensus on.** Is the Region's **Adult
  Day Services** in scope? The public page names disability and publishes **no age**; finder 05's
  Health System Integration Committee report (2025-10-02) frames it entirely around seniors, at five
  long-term care homes, with seniors referral pathways, **405 clients** and a **600+ waitlist**.
  **Two of this project's own rules collide** — *"eligibility prose, not the title, is the filter"*
  versus *"a staff report states a programme's rules more precisely than its public page"*. They
  answer different questions: **the prose says who is not excluded; the report says who is actually
  served.** Downgraded from SHIP to NEEDS-VERIFICATION, put on the phone ledger, and handed to the
  critic rather than decided in my own favour.
- **⚑ §20 — I propagated a stale address and a sub-agent two levels down found the mechanism.** I
  gave finders The Indigenous Network's address as 75 Watline Ave #103. **That is CDRCP's address,
  and it sits in the footer of every record in the Peel directory** — a scraping artefact, not a
  multi-tenant coincidence. Current: **208 Britannia Rd E, Unit 1**. Generalises to the whole wave:
  **on any CIOC instance, an address matching the directory operator's own is suspect until confirmed
  against the organisation's own site.**
- **Mississauga's snow programme — the near-miss that proves the rule.** My §6 declined to call an
  absence I was tempted to call. Finder 05 found the real answer: a disability-gated **Driveway
  Windrow Clearing** programme was **retired into universal citywide service in 2025-26**, while the
  year-round **Outdoor Maintenance Subsidy** I found is live. Both exist. Writing the absence would
  have missed a live programme; writing it as present would have missed a dead one.

**Three self-corrections stand in `00_orchestrator_browser.md` (§9, §17, §20) and only one was mine
to catch.** That is the argument for the declaration rule and the critic phase, made from inside the
run: **the orchestrator's browser position is not privileged, and here it was the most frequently
corrected single source in the pool.**

---

## 3. Verified absences (each a grid disposition, with the method named)

1. **`support_person_transit_card` — NO CARD EXISTS ANYWHERE IN PEEL, and none is needed.** The
   area's one undispositioned cell, settled in both directions. **MiWay**: *"If you're a CNIB card
   holder **or a person with a disability** travelling with a support person, you only need to pay a
   single fare. Tell the operator when you board."* **Brampton Transit**: *"A support person
   accompanying a passenger with a disability travels for free."* **TransHelp**: a **Mandatory
   Support Person designation on the account**, not a card. **Method: browser read of all three
   operators' own pages plus the Region's own three-system comparison page, which enumerates
   conventional-transit benefits and names no card** — a second independent leg from the body that
   would have had to mention one.
   ⚠ **"Apply for a support person card" is wrong advice in Peel.** An assistant generalising from
   Toronto's TTC card or Halton's Burlington/Milton cards sends a Peel family to a nonexistent
   application. ⚠ And Brampton's phrasing is not only a fare rule: *"Passengers are required to board
   independently **or have their Support Person assist them**"* makes the support person a
   **condition of using the bus**.
2. **`home_accessibility_repair` — Peel Renovates is NOT FINDABLE as a live programme.** Four legs:
   `peelregion.ca/peelrenovates` **301 → 404**, with a **Wayback CDX** record showing that path was a
   301 vanity redirect in 2016, 2024-05-14 and 2025-08-20 — **no 200 in the record to date the loss
   from**; absent from a complete **3,349-URL sitemap** and the A–Z; **`"Ontario Renovates"` returns
   zero results site-wide** on a search demonstrably working; and the Region's own current housing
   index enumerates every housing route **with no repair programme**.
   **Deliberately NOT written as "ended"** — after a relaunch a 404 means "moved" until proven
   otherwise. → PHONE. ⚠ **Third data point on a cross-jurisdiction asymmetry: Halton and Hamilton
   still run Ontario Renovates, Toronto's ended, Peel's cannot be found.**
3. **`accessible_parking_municipal` (Caledon) — administered centrally.** *"Accessible Parking
   Permits are issued by Service Ontario, not the Town of Caledon."* The Town's role is enforcement
   only. The runbook's "no local agent" answer — a real answer, not a gap.
4. **Caledon has no recreation fee-assistance programme** — no equivalent of ActiveAssist. Method:
   four Town pages plus **the Town's own corporate financial-assistance index, which lists exactly
   two programmes, both non-recreation**, confirmed in a browser.
5. **Caledon runs no conventional transit of its own** and publishes **no** accessibility policy, **no**
   free-support-person policy and **no** Caledon-specific low-income fare. Its answer is contracted
   Brampton Transit routes, GO, TransHelp and **Caledon Community Services**.
6. **No adult 18–64 public-health dental programme at Peel Public Health** (finder 03) — note this is
   the opposite of Toronto, where the CDCP moved adults 18–64 **into** scope.
7. **No Region-tier snow/yard or homemaking programme** — both live at the municipal tier or not at all.
8. **All three cities are effectively English-only** — no municipal French-language route to any
   disability service; `caledon.ca/fr/` 403s and zero French slugs appear in its 365-URL sitemap.

## 3b. The coverage grid — all 28 cells dispositioned

| cell | disposition | evidence |
|---|---|---|
| `discretionary_health_benefits` | PRESENT (carried, corrected) | ODSP-only, four-item form menu; **Peel publishes no item-level dollar caps**, unlike Toronto |
| `housing_stability_fund` | PRESENT (carried, **renamed**) | now "Keep housing and avoid eviction"; the screening-tool route is dead |
| `property_tax_relief_disability` | PRESENT — **but DEVOLVED to 3 municipalities** | Caledon $1,050 · Brampton $590 · Mississauga unpublished |
| `cohb_local_admin` | PRESENT | finder 03 |
| `residential_care_subsidy` | **PRESENT (thin)** — settled this run | Oliver House; "domiciliary" → 2 by-laws, "residential care" → 0 site-wide |
| `rgi_housing_registry` | PRESENT (carried) | **five** subsidy types incl. portable subsidies |
| `home_accessibility_repair` | **NOT FINDABLE** → PHONE | Peel Renovates, four legs |
| `snow_or_yard_assistance` | PRESENT ×3, **absent at the Region** | three municipal programmes, three different disability tests |
| `specialized_transit` | PRESENT (carried) | TransHelp + Taxi Voucher Program (new) |
| `support_person_transit_card` | **ABSENCE of a card; entitlement PRESENT on all 3 systems** | the area's one open cell, settled both ways |
| `low_income_transit_fare` | PRESENT (carried, corrected) | ATP expanded to Caledon + single fares 2026-04-01 |
| `recreation_fee_subsidy` | PRESENT ×2, **verified absence in Caledon** | ActiveAssist Mississauga + Brampton |
| `adapted_inclusive_recreation` | PRESENT ×3 | 7 Mississauga programmes · Brampton 2:1 · Caledon adapted/integrated |
| `camp_subsidy` | **ABSENCE at the Region**; municipal via ActiveAssist | "camp subsidy" → 0 site-wide |
| `public_health_dental` | PRESENT (children); **ABSENCE for adults 18–64** | opposite of Toronto's CDCP position |
| `homemaking_support` | **ABSENCE at the Region**; bathing programme partially covers | $10.56/hour at Sheridan Villa |
| `accessible_parking_municipal` | **ABSENCE (administered centrally)** in Caledon; Brampton has privileges only | ServiceOntario issues |
| `dso_office` | PRESENT (carried) + address | DSOCWR |
| `passport_agency` | PRESENT (carried) + Peel office, age-5 respite gate | CWSDS |
| `childrens_treatment_centre` | PRESENT (carried) | ErinoakKids |
| `oh_athome_branch` | PRESENT — **but TWO regions, not one** | Mississauga Halton **and** Central West; three sources |
| `smartstart_or_child_access` | PRESENT | ErinoakKids SmartStart Hub (Peel/Halton/Dufferin) |
| `community_info_211` | PRESENT — **and it is a family of four directories, not "211"** | extend `loc_findhelp_211_central`; `snipeel.ca` is the disability one |
| `cmsm_social_services_office` | PRESENT | Service Peel counters, addresses and hours published |
| `community_legal_clinic` | PRESENT (carried) — **catchment CONFIRMED complete**, Caledon included | finder 04 C6 |
| `developmental_services_agency` | PRESENT (carried) + large uncarried layer | see §6 |
| `respite_provider` | **PRESENT — inverts Toronto's verified absence** | registry + 25 directory records + 9 municipal beds |
| `family_hub` | **PRESENT, named differently** | "family hub" → 0 site-wide; the service is EarlyON |

**26 of 28 are settled either way. One (`home_accessibility_repair`) is a phone question rather than a
disposition, and one (`property_tax_relief_disability`) is settled but needs three rows where we have one.**

⚠ **Two cells in one area — `residential_care_subsidy` and `family_hub` — looked empty only because
Peel uses different vocabulary from other service managers.** That is a wave-wide warning:
**a grid cell named after another area's terminology will read as an absence. Search the function,
not the label.**

---

## 4. ★ The best structural facts the sweep produced

### 4a. Peel runs a dedicated SPECIAL-NEEDS directory — 406 records against our 10
Not 211, not `peelregion.ca`. **`snipeel.ca`**, the Peel Special Needs Services Directory, run by
**CDRCP**. It carries **406 records serving Peel Region** with a **17-node disability taxonomy**.

**It was found through the navigation bar of the FRENCH-language directory** — an axis assigned
explicitly because Toronto measured it at zero coverage. **The blind-spot assignment is what found
the disability index.** That is the argument for assigning categories explicitly rather than hoping
a general sweep reaches them.

Peel actually has a **family of four CIOC directories plus a healthline**: `snipeel.ca` (special
needs) · `peelfamilyconnect.cioc.ca` (community services) · `peelchildcare.cioc.ca` ·
`peel-francais.cioc.ca` · `thehealthline.ca`. All share one interface — **`bresults.asp`** (not the
`results.asp` the runbook records for Halton), with `CMID` **1266** Brampton · **1265** Caledon ·
**1267** Mississauga · **109** Peel Region — and **every page exposes an exact machine-readable count
as `window.cioc_results_count = N`**, which is the cheapest instrumentation any index in this project
has offered.

**Cap: established empirically, and there is none.** Three nodes return exactly **48**, which is
precisely the "round number repeating across unrelated queries" signature the runbook says to treat
as a cap. It is not one: other queries on the same instance return **406, 366, 324, 306**. **The
inverse of the Halton lesson, and the rule that survives both is to test rather than pattern-match.**

**⚠ And the warning that governs how the 406 is read.** A directory count is a count of *records*,
not of services our population can use. The **Deaf & Hard of Hearing** node has 16 records and yields
**three** in-scope bodies — a **19% hit rate** — the rest being retail audiology, including one chain
indexed three times under both its old and new names. **"406 records" is not "396 missing rows"**, in
either direction.

### 4b. The francophone directory publishes a LANGUAGE TIER, and disability sits in the lower one
`peel-francais.cioc.ca` fully enumerated: **159 records serving Peel, all listed, no cap.** The
directory tags each by depth of French service: **66 "Full services in French" · 36 "Some French"**.

**Every local disability-serving agency in Peel is in "SOME French". Not one is in "FULL".** CMHA Peel
Dufferin (all six streams, including its ACT team), EveryMind (all six), both Community Livings,
CDRCP and Special Needs Information Peel, Kids Pathways, Trillium's Peel Behavioural Services,
Ontario Health atHome. "Full services in French" holds the *government income layer* and the *school
system* — SSAH, MCCSS, both ODSP offices, CSC MonAvenir, CS Viamonde, francophone daycares.

**So: a francophone family in Peel can be served fully in French for their money and their child's
schooling, and every local agency that actually delivers disability support offers only "some
French".** No amount of listing agencies surfaces that; only enumerating the index does. ⚠ Recorded
as a **directory-stated fact, not a service-level claim** — the tier is undefined and a body could be
tagged "some" because one worker speaks French.

### 4c. The municipal tier is three different countries
| | outdoor maintenance / snow | property-tax rebate | disability test | support-worker age floor |
|---|---|---|---|---|
| **Mississauga** | Outdoor Maintenance Subsidy (live, year-round, renters too) | live, amount unpublished | "have a disability" **+ ODSP/GIS receipt** | **14** |
| **Brampton** | Snow Removal Financial Assistance, **closed until ~Oct 2026** | **$590** (2026) | **"permanent PHYSICAL disability"** | staffs it **2:1** instead |
| **Caledon** | Outdoor Maintenance Assistance, **$500**, oversubscribed | **$1,050** | **ODSP receipt, "(under 65)"** | **16** |

**Three municipalities, three definitions of who counts as disabled, three deadlines, three amounts,
three application routes.** A "Peel" answer to *"can I get help clearing my driveway?"* is wrong for
two-thirds of the region. **And Brampton's two own programmes use opposite definitions** — its snow
grant requires a *permanent physical* disability while its Accessibility Support Discount admits
episodic and cognitive conditions. **None of the six sits under its city's accessibility index**:
Mississauga's is under *Community support*, Brampton's under *Roads and Traffic*, Caledon's behind a
collapsed accordion.

### 4d. `respite_provider` — Peel INVERTS Toronto, and the inversion is fully evidenced
Toronto's cell is a **verified absence**: respiteservices.com ceased **2025-04-01** and Toronto is not
among the 17 surviving regional hosts. **Peel's equivalent is alive.** `infopeel.ca/respite` — read
live — is a **provincially-funded provider-MATCHING registry** with an open database, registration on
both sides, classified ads, a named **Respite Facilitator** role, TTY and toll-free lines, and
**evening hours twice a week**. Quoted: *"caring for a family member who has a disability"* and
*"families of **children and adults** requiring respite options"* — our whole band. Site footer
**© 2026 CDRCP**.
Peel also has **25 records** in `snipeel.ca`'s Respite node and **nine municipally-run overnight
beds**. **A Peel family must not be given Toronto's answer.**
⚠ What it does not establish: whether the database currently has providers in it. → phone ledger.

### 4e. The Region's own care layer is filed under Long Term Care and reads as seniors
**Respite care** (9 beds, **$82.04/day**, *"18 years or older"*, disability named), **Adult Day
Services** (**$27.35/day**, disputed — §2b), and a **Bathing assistance programme** (**$10.56/hour**,
*"people with disabilities"* named). All three sit under Peel's Long Term Care division, which is why
every disability-shaped and benefits-shaped crawl missed them. **The Toronto `/seniors-services/`
URL-path trap, reproduced at the level of an entire service division.**

---

## 5. Method findings worth carrying into the rest of the wave

1. **⚠ `peelregion.ca`'s site search fails SILENTLY toward ABUNDANCE.** The parameter is
   **`search_api_fulltext`**, not `search`. With the wrong one it returns the **entire 2,881-record
   corpus** headed "Search 1 - 10 of 2881 results", with no error — four unrelated queries returned
   identical results and identical top hits. **The Halton Hills case failed toward emptiness and
   looked like an absence; this fails toward abundance and looks like a successful search.** Correct
   usage gives sane counts: `respite` → 39, `autism` → **6**, `"Ontario Renovates"` → zero.
2. **The runbook's CIOC pattern `tresults.asp?TC=` is wrong for these instances** — they use
   `bresults.asp?SubjID=` and `bresults.asp?GHType=AG&GHID=`. A finder following the runbook literally
   would have got nothing and had no way to distinguish that from an empty directory.
3. **`window.cioc_results_count = N`** in the page source gives an exact count of any CIOC query.
4. **CIOC record-ID prefixes name the SOURCE register** — `CDR` (CDRCP/SNIP), `MHL` (Mississauga
   Halton healthline), `CWL` (Central West healthline), `CAL`, `BRA`, `CMH`. `snipeel.ca` is an
   **aggregate across five directories**, already doing the cross-index join a family would do by
   hand, and its freshness varies by prefix.
5. **A directory operator's own address contaminates its records** (§2b) — check any address that
   matches the operator's.
6. **The in-app Browser pane serves `mississauga.ca` and `brampton.ca`.** The allowlist block the
   runbook records is the **Chrome MCP extension's**, not this pane's.
7. **Two-layer hiding is real.** Caledon's accessibility index renders its accordions as `href="#"`,
   and their targets point at a form wizard **on a different host** whose programme descriptions sit
   in `display:none` panels. Two layers, two hosts, invisible to every fetch-only agent — and behind
   them sat three programmes with hard ODSP eligibility.
8. **`insauga.com` 403s WebFetch but its WordPress REST API is open** (`/wp-json/wp/v2/posts?search=…`)
   and does not consume WebSearch calls; its on-page search lazy-loads ~3 results so it looks empty.
9. **Sub-agent contention is real and now measured**: finder 04's sub-agent B was **blocked with
   "Concurrent subagent limit reached (20)"** because other finders' sub-agents saturated the pool.
   Fan-out is not free at the *scheduler*, independently of budget.
10. **⚑ AN ABSENCE CLAIM NEEDS AN OFF-HOST LEG.** My Windrow "cannot be found by any amount of
    searching" rested on four legs — the A–Z, the sitemap, the site search and the form wizard's DOM
    — **all four on the same host.** The programme was fully indexed elsewhere with the eligibility
    prose I said did not exist. **Four legs on one host is one leg.**
11. **A two-OH-region area has TWO healthlines, so the healthline pass is TWO passes.** The sweep
    identified six indexes and swept four; both unswept ones held material finds for the first agent
    to look at them (§9b).
12. **A record may be excluded on its name ONLY when the record states a disqualifying fact.** These
    directories carry a **`Service Level (60) Commercial`** tag in the record itself — one fetch away
    on every one of the ~233 I triaged by name. **There was never a reason to infer** (§10a).
13. **SEAC rosters should be a standing source, not a school-board footnote.** A board's Special
    Education Advisory Committee roster is a curated list of the organisations it treats as its
    community's representatives. Peel's held **FASD Connection Peel**, which the area's own
    disability directory does not carry at all.
14. **On any CIOC instance, an address matching the directory OPERATOR's is suspect** — it appears in
    every record's footer and gets scraped as the organisation's own (§2b).
15. **No finder ran out of WebSearch.** Every hunt record carries the mandatory line and every one says
    NO. Lead-with-enumeration worked: finder 03 used **3** searches, finder 01 used **2**.

---

## 6. The candidate layers found, not yet built

Not rows. Listed so a build session starts from evidence, not from a search. Full detail in the
register and the per-modality extracts.

- **The municipal benefit layer (~15 candidates)** — Mississauga's seven adapted programmes + the
  **Recreation Support Program** (⚠ **~$350/week on top of camp fees**, and its facilitators *"can't
  administer medications… can't support personal care needs, such as feeding or toileting"* while its
  own eligibility invites in children who need exactly that) · Brampton's **Accessibility Support
  Discount** (20% off annual memberships; **a DTC certificate, ODSP letter or Passport paperwork is
  complete proof on its own**) · the three snow/outdoor subsidies · the three property-tax rebates ·
  three **sensory rooms** (Mississauga's Snoezelen pool, Brampton's Paul Palleschi multi-sensory room,
  Caledon's CCRW Snoezelen room — **all three exist and we carry none**) · **MagnusCards** ·
  the **Hidden Disabilities Sunflower** lanyard · **Caledon's Disabled Road Sign Program**.
- **The Region's care layer** — respite beds, Adult Day Services (disputed), bathing assistance,
  **TransHelp's Taxi Voucher Program** (**a $40 book for $25, five books a month**, braille version
  available, no Caledon vendor listed).
- **The library layer** — homebound delivery every four weeks, **sensory kits at nearly every
  Mississauga branch**, CELA print-disability registration, borrowable DAISY readers and a **C-Pen
  ReaderPen**. Free, no income test. **Carried nowhere in Layer 1, for any area.**
- **The agency layer** — **Caledon Community Services** (named by **three** independent sources as
  Caledon's transport, employment and respite-companionship agency, and absent from our inventory) ·
  **EveryMind** (Peel's CYMH lead agency) · **CMHA Peel Dufferin** (six streams incl. an ACT team) ·
  **Brain Injury Association of Peel & Halton** · **Mary Centre** · **Kids Pathways Peel** ·
  **Trillium Health Partners Peel Behavioural Services** · **GOALS** · **Indus Community Services** ·
  **Surrey Place TRE-ADD** (a Toronto body serving Peel) · **SNAPSO** · **Luso** · **DEEN** ·
  **Applewood Centre for Adult Learning** · **Options Mississauga** · **OM21** · **SHIP** ·
  **The Darling Home for Kids**.
- **The Deaf-serving layer — and it is worth more than one area.** The Toronto dossier records that
  **no Deaf-serving organisation is carried anywhere in Layer 1**. Peel's directory names
  **Bob Rumball Canadian Centre of Excellence for the Deaf**, **Silent Voice Canada** and the
  **Ernest C Drury School for the Deaf**. Two are province-wide and under the reuse rule would be
  authored **once at the provincial tier and apply everywhere**.
- **Funding programmes from `snipeel.ca`'s own Funding/Assistance node** — reassuringly, **ten of its
  19 are programmes we already carry**, which is evidence our provincial layer is sound. Not carried:
  **Autism Ontario's Summer Support Worker Reimbursement Fund**, **Jennifer Ashleigh Children's
  Charity**, and **March of Dimes' two local Peel service points**.
- **The operational layers behind rows we already have** — Caledon's inclusion policy (one supported
  course per season, two weeks' notice, June profile deadline), TransHelp's Mandatory Support Person
  designation, the five housing-subsidy types including **portable subsidies**.

---

## 7. What is NOT done, and why

- **No rows were built and no golden gate was run.** The gate is a paid stop point needing owner
  approval and a spend estimate.
- **89 of 288 records are flagged `NO-ELIGIBILITY-PROSE`.** That is the verification queue and it is
  why none of this is shippable as-is. **A record without quoted eligibility is a lead, not a row** —
  this project's most-repeated trap is a programme whose title implies our population while its
  eligibility excludes it. Read against 142 SHIP, the honest reading is that the sweep found a great
  deal and verified a fraction of it.
- **`snipeel.ca`'s 406 records are NOT enumerated to the six-test bar.** The interface, community IDs,
  taxonomy, counts and absence of a cap are established, and six nodes were read. **The remaining
  nodes — 78 Autism/PDD (48), 82 Developmental Disabilities (48), 87 Physical Disabilities (48),
  92 Support Groups (24), 365 ABA/IBI (20), 79 Behavioural Guidance (19), 83 Assessments (16),
  258 Learning Disabilities (14), 88 Speech & Language (13) — are the largest single piece of named,
  unswept work in this area.** Plus six curated non-directory resources on `snipeel.ca`'s nav that
  nobody opened: Peel Autism Resources · Special Needs Supports · Special Needs Events Calendar ·
  Kids Pathways Peel · Respite Services Peel · Ontario Autism Program-MCCSS.
- **Fifteen phone-ledger lines are open**, including four unpublished dollar amounts, whether Peel
  Renovates exists at all, whether Adult Day Services takes a working-age adult, and the entire
  **Windrow Removal Assistance Program** — a Caledon benefit named only in another programme's
  exclusion clause and **published nowhere**.
- **The Argo pilot's accessibility is genuinely unpublished** and must be re-checked after
  mid-September 2026.

---

## 8. Timings, tool calls, and what they cost

| | |
|---|---|
| Tool calls, self-reported across the tree | **~1,050–1,150** (see the caveat below — this is a bounded estimate, not a measurement) |
| Against E0c's full-area baseline (2,715) | **~40%** |
| Against the Toronto retro sweep (~800) | **~1.35×** |
| The plan's ASSUMED retro cost | 40–50% of a full area |
| Circuit breaker (>2× the assumption, ~2,400) | **not tripped** |

**Self-reported counts, where the hunt record gives one:**
finder 01 direct **31** + its Brampton sub-agent **55** + its Caledon sub-agent **46** ·
finder 03 **31** · finder 05 direct **~40** · finder 06 direct **~55** + sub-agent A **58** +
sub-agent B **73**. **Subtotal reported: 389.**

**⚠ The rest is estimated, and the estimate is the weak part of this number.** Unreported components:
modality 02 (its direct pass, two verify files, and the extract-completer that produced a 174 KB
extract from a full CIOC enumeration), modality 04 and its school-board sub-agent, finder 05's two
large sub-agents (62 KB and 63 KB), the gap-filler and its two sub-agents, and the critic. The
orchestrator's own browser passes were **~185**. Estimating the unreported components from their
output volume and the reported agents' ratios gives ~660–760, hence the range above.

**Peel cost more than Toronto, and the reasons are legible rather than mysterious:**
1. **The `snipeel.ca` discovery opened a genuinely new surface mid-run** — a 406-record disability
   directory nobody knew existed. Finding it was cheap; the enumeration it justified was not, and it
   is still incomplete (§7).
2. **The run was interrupted twice by spend limits and agents were relaunched.** Finder 07 stalled
   before writing and its sub-agent's residential-care finding had to be re-established from scratch
   (§21) — **work done twice because the first copy never reached disk.** That is the exact failure
   the write-early rule exists to prevent, observed again.
3. **Peel is two-tier with three genuinely divergent lower-tier municipalities**, so the municipal
   modality is three sweeps, not one — and Caledon, the smallest, was the most expensive per finding
   because everything is hidden behind accordions on two hosts.

**⚠ Read the number with the same caveat the Toronto dossier attached to its ~800: it is partly a
BOUND, not an efficiency.** But the direction differs from Toronto's. There, four finders hit the
WebSearch ceiling and "cheap" partly meant "truncated". **Here NOT ONE finder ran out of search** —
every hunt record carries the mandatory line and every one says NO, with finder 03 using **3** searches
and finder 01 using **2**. Lead-with-enumeration worked. What is truncated in Peel is not the search
budget but the **verification** (80 of 246 records lack quoted eligibility) and the **snipeel.ca
enumeration**, and both are named rather than hidden.

**A new fan-out constraint, measured for the first time:** finder 04's sub-agent B was **blocked with
"Concurrent subagent limit reached (20)"** because other finders' sub-agents saturated the pool. Its
parent covered the ground itself. **Fan-out is bounded at the scheduler, independently of any budget
we set** — E0d could not observe this because it did not run enough agents concurrently, and it means
a wave plan that assumes N parallel finders each with 2 sub-agents will silently serialise above 20.

---

## 9. The adversarial critic — VERDICT: NOT CONVERGED

Fresh Fable agent, no access to the finders' reasoning. Full report: `notes/w0p2_pool/peel/08_critic.md`
(§1 findings ×13 · §2 candidates · §3 structural · §4 zero-coverage axes · §5 hunt record).
**49 tool calls, 8 web searches, 0 of its 2 permitted sub-agents. It did not run out of search.**

| | |
|---|---|
| Evidence-complete new shippable finds | **3** |
| Acceptance bar | **≤2** |
| **Verdict** | **NOT CONVERGED** |
| Category axes with zero coverage | **5 named** (§10) |

**Its three finds all sit on ONE axis nobody looked at**, which is the most useful shape a critic
result can have — it means the miss was structural, not random:
1. **Peel Regional Police Vulnerable Persons Registry** — verbatim eligibility *"Autistic, on the
   Autism Spectrum… Wander or get lost and cannot communicate"*; catchment **Brampton and
   Mississauga only**; published renewal cycles; Project Lantern currency.
2. **Town of Caledon Vulnerable Persons Registry** — run by **Fire**, not police, because Caledon is
   policed by the **OPP**, which has no equivalent. *"Renewals are your responsibility. We do not
   send out notifications for renewal."*
3. **Epilepsy South Central Ontario** — free, *"early childhood through older adulthood"*,
   headquartered **in Mississauga** at 250-A Lakeshore Rd E, serving ~40,000 people with epilepsy
   across Halton/Peel/Hamilton and beyond. **The sweep saw it exactly once, as a name on a school-board
   committee roster.**

### 9a. What the critic did to the pool's own claims
**Refuted 2 · ratified 3 with new independent legs · ruled 1 dispute · found 2 pipeline defects.**

- **⚑ REFUTED — my Windrow "highest-value artefact" (§25).** Not unpublished and not unfindable: one
  exact-phrase search reaches a full record on `centralwesthealthline.ca` (updated 2025-12-02).
  **All occupants must be 65+; the resident pays $200 a season; it is a paid pilot, not a benefit.**
  Flipped PHONE → OUT-OF-SCOPE. **And the method error is the bigger half: all four of my "cannot be
  found" legs were SAME-HOST legs. Four legs on one host is one leg.**
- **⚑ REFUTED — "Caledon's A–Z read in full".** The Town runs a **Vulnerable Persons Registry** that
  both my browser pass and a sitemap-spine sub-agent missed. Pool grep for "vulnerable person": **zero
  hits.** Third Caledon programme that `caledon.ca`'s own indexes fail to surface.
- **⚖ RULED — the Adult Day Services dispute (§2b) in the orchestrator's favour, on a principle worth
  keeping:** *a staff report may narrow a row only by a **stated rule**; demographic framing is not an
  eligibility rule.* Finder 05's OUT-OF-SCOPE is wrong; NEEDS-VERIFICATION with the seniors framing
  and working-age alternatives stands. It added two legs of its own — a Caredove intake record saying
  *"Be over 18 years of age"*, and that `peelregion.ca` files ADS under `/services/seniors/`.
- **⚑ CORRECTED MY CORRECTION (§26)** — the Oliver House **519 phone numbers are RIGHT**; it sits at
  18186 Heart Lake Rd, **Caledon**, which is in the 519 area code. **Acting on my flag would have
  broken a working contact.** The cell settlement holds and improves: SHIP-operated, rent-geared-to-income,
  **CHO 47 beds + Housing With Supports 7 beds**, and HWS is the modern domiciliary-hostel instrument.
- **✓ RATIFIED** the property-tax devolution, the Peel Renovates absence (adding that **stale
  third-party aggregators still advertise it as live in 2026, so the row must actively contradict
  them**), and the respite reversal — by fetching `infopeel.ca` independently.
- **Two pipeline defects, both real:** the gap-filler's output was **lost** (0 register rows from
  modality 07), and the school-board sub-agent's **SEAC rosters were collected and never consumed** —
  six named Peel-serving organisations, including the ESCO it then found itself. *"A modality that
  collects an enumeration another modality never consumes is a pipeline defect, not a coverage
  defect — but the effect is identical."*
- **✓ On flag discipline it cleared us:** 11 of 119 SHIPs carried `NO-ELIGIBILITY-PROSE`, and **3 of 3
  sampled were verified**.

### 9b. Its structural criticisms — the part worth more than the rows
1. **The sweep identified SIX indexes and swept FOUR.** `mississaugahaltonhealthline.ca` was
   *"confirmed alive… not swept"*; **`centralwesthealthline.ca` was never even named as a target**,
   despite the pool's own repeated discovery that Peel spans two OH regions. **Two unswept indexes,
   two material finds, by the first agent to look.** For a two-OH-region area the healthline pass is
   **two** passes, and neither had happened.
2. **The emergency-services layer was invisible to the sweep's frame.** "Municipal" was framed as
   parks/recreation/library/tax/transit; **police and fire never appeared as a service layer.** So
   nobody found that Peel has two police services (Peel Regional Police for the cities, **OPP for
   Caledon**) and that the disability-registry answer differs **by municipality and by responder**.
   Toronto (TPS) and York (YRP) publish analogues → **a cross-area blind spot, not a Peel quirk.**
   It recommends a standing `emergency_services_registry` grid cell **retroactive to Toronto, Halton
   and Hamilton**. **⚑ COORDINATING-SESSION ITEM — not actioned here.** Adding a grid cell is a
   schema change touching scripts and fixtures across every area, which is outside an area
   orchestrator's remit; it is recorded as a recommendation with its evidence and deliberately left
   for the coordinating session to rule on.
3. **The register could not represent disagreement, so it represented it twice** — now fixed, with a
   collision report in `build_peel_register.py`.
4. **Caledon's municipal web presence is structurally unenumerable** — stop treating `caledon.ca` as
   self-describing.
5. **It endorses the vocabulary-absence problem (§3b) as wave-wide** and drafts a two-vocabulary +
   off-host-index absence protocol.

---

## 10. Convergence status — NOT CONVERGED, and what remains

**The runbook's rule is that any axis the critic names gets swept before an area is declared
converged.** Five were named; a dedicated sweep (finder 09) is running against all five plus the two
unswept healthlines.

| axis | status |
|---|---|
| 1. **Emergency-services disability registration** (police/fire VPRs, wandering/elopement) | partially closed by the critic's own two finds; Mississauga Fire, Brampton Fire, the OPP-side answer and the Rovicon/Rubicon portal assigned |
| 2. **Justice-system involvement** (DD/dual-diagnosis court support, HSJCC Peel) | assigned, unswept |
| 3. **Sexuality, relationships and abuse-prevention education for people with DD** | assigned, unswept — zero hits pool-wide |
| 4. **DTC / RDSP / tax-filing help with a disability hook** | assigned as a bounded lookup; expected yield LOW |
| 5. **Food security with a disability hook** | assigned as a bounded lookup; two providers already found (Caledon Meals on Wheels, Langar Seva) |
| 6. **The two healthlines** (`centralwesthealthline.ca`, `mississaugahaltonhealthline.ca`) | assigned — the highest-yield item on the list |

**Axes the critic checked and confirmed NOT zero before naming any:** deafblind · guardianship/OPGT ·
newcomer and culturally-specific disability services · medically-fragile children · autism adult
services · assistive technology · post-secondary transition · and all four of the original blind
spots (Indigenous, francophone, EarlyON specialized, fee-for-service DS).

### 10a. The honest state of this area
- **NOT converged.** Three finds against a ≤2 bar, five axes named, six index-passes outstanding.
- **288 candidates** in the register; **89 still lack quoted eligibility.**
- **The `snipeel.ca` tail is UNVERIFIED, not dispositioned** — a 20-record audit of my own name-triage
  (§27 in the browser file) measured a **5–15% error rate** and recovered a non-profit adult day and
  vocational programme I would have dropped. **213 records remain triaged by a method the bar
  forbids.**
- **Five self-corrections stand against the orchestrator's own work**, and **I caught one of the
  five.** Three were cases of inferring from a pattern — that rebates stack, that a programme was
  unfindable, that an area code was wrong — rather than checking a source. **That is the durable
  finding of this run and it belongs in the runbook, not just in this dossier.**

## 11. The post-critic axis sweep (finder 09) — two of five axes closed, and they were the big ones

Spawned against the critic's five named zero-coverage axes plus its §3.1 (the two unswept
healthlines). It produced a **40 KB findings file and then stalled before writing its extract** — so
the orchestrator consumed its findings into `09_axes_extract.md` (13 records) and wrote the per-axis
verdicts, rather than repeat the exact pipeline defect the critic had just named.

| axis | verdict |
|---|---|
| 1. Emergency-services disability registration | **SWEPT — 6 new + 1 correction** |
| 2. Justice-system involvement | **SWEPT — 6 new, all of them** |
| 3. Sexuality / relationships / abuse prevention for people with DD | **NOT SWEPT** — sub-agent returned a stub |
| 4. DTC / RDSP / tax-filing help | **NOT REACHED** |
| 5. Food security with a disability hook | **NOT REACHED** (two providers pre-found by the orchestrator) |
| 6. The two healthlines | **interface + caps established, partially mined; no systematic taxonomy sweep** |

### 11a. Axis 1 — Peel does not have "a" vulnerable-persons registry. It has FIVE.
**Five registries run by four responder organisations, plus two wandering-technology programs, and no
two share a catchment, an eligibility gate, a renewal rule or a responder.** The critic found two;
this sweep found the rest.
- **A Mississauga or Brampton family should register with TWO bodies** — the police *and* their city's
  fire service. **A Caledon family has no police registry at all** (OPP runs none — now a *verified*
  absence by the off-host protocol, upgraded from the critic's search-negative), and their tracking
  option is the only **paid** one.
- **Three registries, three renewal regimes:** Mississauga Fire expires silently after one year;
  Brampton Fire the same; the police registry emails a reminder and runs **yearly under 18, every two
  years over 18**. **Two of the three will lapse without telling anyone.**
- **Brampton Fire's form is the most disability-explicit in Peel — it names autism twice, split by
  verbal status.** Mississauga Fire's is the narrowest and **names neither autism nor dementia.**
- **⚠ Project Lifesaver Caledon costs $400 up front plus $10/month.** Every registry is free; this is
  not. A caregiver told to "register with Project Lifesaver" without that would be misled.
- **⚑ A correction to the critic's own find:** the police registry's eligibility is **broader than
  peelpolice.ca states** — the healthline record for the same registry also names **brain injury,
  mental-health conditions and physical conditions**. A row built on the police page alone would tell
  an ABI or serious-mental-illness family they do not qualify.

### 11b. Axis 2 — "a DD adult in a Peel courthouse" is now answerable
The critic called Peel's answer *"currently unstatable"*. It is not.
- **Peel Alternative Resolution Court** — a therapeutic court whose own description names *"mental
  illness, developmental and intellectual delay, dual diagnosis, concurrent disorders"*. ⚠ Its
  currency is the weak leg (the source item is 2019) and it ships as NEEDS-VERIFICATION.
- **★ CMHA Peel Dufferin's Mental Health and Justice Services** — *"A Grenville and William Davis
  Courthouse, 7765 Hurontario Street, Brampton, **Room 321**, Monday-Friday 8:30am – 4:30pm.
  Phone: 416-735-2965."* **A staffed, room-numbered, weekday-hours office inside the courthouse**,
  with five streams including a **Family Support** stream for *"loved ones"* — our exact user.
- **Peel Regional HSJCC** — published co-chairs and a **26-organisation roster** that is itself an
  enumeration of Peel's justice-adjacent service layer. **Four of the 26 have zero pool records.**
- **FASD Diagnostic Clinic (CMHA Peel Dufferin)** — fills the gap the critic named. ⚠ **And the
  finding beneath it: an FASD *diagnostic* clinic is filed under *justice*, not developmental
  services.** A family seeking an assessment would never look at a justice page.
- **Dual Diagnosis Justice Case Managers** — *"All our services are provided based on a referral from
  Developmental Services Ontario (DSO)."* **So a Peel family whose DD adult is charged should be told
  to contact DSO Central West, not only a lawyer.** The Peel host agency is unnamed; finder 09
  explicitly declined to infer it, which was right.

### 11c. The method finding, and it confirms the critic's §3.1
**Both healthlines carry a taxonomy node literally called "Wandering."** Six records on one instance,
five on the other. **That single node name is the whole of axis 1, pre-enumerated by someone else, on
the two indexes nobody swept.** The healthline layer is not optional polish — for a two-OH-region area
it is two passes, and it holds whole axes the community index does not.

---

## 12. Where Peel actually stands

**NOT CONVERGED, and the remaining work is now named rather than suspected.**
- **Three of the critic's five axes are still unswept** (sexuality/relationships, DTC/RDSP, food
  security), and **no second critic pass has run** — so convergence has not been re-tested since the
  axis sweep added 13 records.
- **⚠ DECLARED BOUND — the `snipeel.ca` tail.** 213 of the directory's 406 records remain **triaged by
  name**, which is the title-vs-eligibility inference our own bar forbids. A **20-record random audit**
  (§27 in the browser file) measured the error rate at **5–15%**: one clear refutation (a non-profit
  running an adult day and vocational programme, which the triage would have dropped), two misfiled
  OAP-approved providers, and one incidental find. **This is published as an honest bound, not left as
  a silent cap** — the tail is *unverified*, not *dispositioned*, and a build session must treat it as
  a queue rather than as settled. The disqualifying fact the triage should have used — the directory's
  own `Service Level (60) Commercial` tag — is in every record, one fetch away.
- **No systematic taxonomy sweep of either healthline has been done**, and both have now produced
  material finds for every agent that has looked at them.
- **80 of 263 candidates still lack quoted eligibility.**
- **No rows were built and no golden gate was run.**

**What this area has produced that is worth more than its row count:** a coverage cell that inverts
Toronto's answer (`respite_provider`), a disability directory of 406 records nobody knew existed, a
whole emergency-services layer that was invisible to the sweep's own frame, a courthouse office a
family can walk into, and **five corrections to the orchestrator's own work of which the orchestrator
caught one.**

---

## 13. The five critic-named axes — ALL NOW SWEPT

The first critic named five zero-coverage axes. Under the amended M-W0 bar an area cannot close while
any named axis is unswept. **All five are now swept**, across finders 09 and 10 and the orchestrator's
own browser passes.

| axis | verdict | headline |
|---|---|---|
| **1. Emergency-services disability registration** | **SWEPT** — 5 new + 1 correction + 1 verified absence | **Peel has FIVE vulnerable-persons registries run by FOUR responder organisations**, plus two wandering-technology programmes |
| **2. Justice-system involvement** | **SWEPT** — 5 new + 1 verified route | A therapeutic court, **a staffed CMHA office inside the Brampton courthouse (Room 321)**, the Peel HSJCC, a youth court clinic, an FASD diagnostic clinic, and the DSO-gated DDJCM route |
| **3. Sexuality / relationships / abuse prevention for people with DD** | **SWEPT — 5 finds. NOT an absence** | Two independent answers found independently: **Kerry's Place** (3 programmes, one free) and **Peel Behavioural Services** (a DSO-gated Preventative Sexual Health Education Program + "Take Charge") |
| **4. DTC / RDSP / tax-filing help** | **SWEPT** — 1 new + a verified absence for the local layer | **Inclusion Canada "Barrier-Free Benefits"** — a free DTC/RDSP/CDB navigator, eligibility *"People with intellectual disabilities and their families"*. No Peel CVITP host, legal clinic or DS agency advertises a disability stream |
| **5. Food security with a disability hook** | **SWEPT** — 6 finds + 2 corrections | **Four to six food programmes with disability hooks**, against an initial claim of one |
| **(6. The two unswept healthlines)** | **SWEPT** — 42 node reads across both instances | The critic's §3.1 was *under*-stated, not over-stated |

### 13a. The three findings from the axis sweep that change what we can tell a family
1. **Five registries, four responders, and no two alike.** A Mississauga or Brampton family should
   register with **two** bodies — police *and* their city's fire service. **A Caledon family has no
   police registry at all** (OPP runs none — a verified absence by the off-host protocol) and their
   only tracking option, **Project Lifesaver, is the one paid entry on the axis: $400 up front plus
   $10/month.** Three registries carry a **silent one-year expiry**; the police one emails a reminder.
   **Brampton Fire's form names autism twice, split verbal/non-verbal. Mississauga Fire's names no
   cognitive disability at all.**
2. **"A DD adult in a Peel courthouse" is now answerable.** CMHA Peel Dufferin staffs **A Grenville
   and William Davis Courthouse, 7765 Hurontario Street, Room 321, Mon–Fri 8:30–4:30, 416-735-2965**,
   with a **Family Support stream for "loved ones"** — our exact user. **And its FASD Diagnostic
   Clinic is filed under justice, not developmental services**, so a family seeking an FASD
   assessment would never look at the page that has it.
3. **Axis 3 flipped from a doubly-verified absence to five finds** — see §13b, which is the most
   important method finding of the whole sweep.

### 13b. ⚑ THE PROVIDER-ENUMERATION GAP — the method finding that should govern W1/W2
Axis 3 was declared a verified absence **twice, on genuinely excellent evidence**: 563 healthline
record bodies fetched and full-text grepped across 20 taxonomy nodes on both instances, and every
`wp-json` page and post of the three biggest Peel DS agencies grepped across 19 vocabularies. It was
further established that **no taxonomy node for the concept exists in either tree.**

**Both absences were correct about their sources and wrong about the world.** Five programmes existed
— at two *other* agencies — and Kerry's Place files its three on `/product/` URLs discoverable only
from a **sitemap**, not a service page, not a directory, not a search.

**§25 of the browser file had already established that an absence claim needs an OFF-HOST leg** (I had
written one with four legs all on `caledon.ca` and been refuted). **Axis 3 shows that is not enough:**
here two agents had good off-host legs *and* thorough on-host legs and were still wrong.

> **The rule that survives: an absence over a CATEGORY is only ever as wide as the PROVIDER SET you
> enumerated — and provider enumeration is the step both agents skipped.** Neither asked *"which
> agencies could plausibly run this?"* and then went to each. **On any category axis: enumerate the
> provider set first, and sweep sitemaps, not just service pages.**

**And the honest consequence for convergence:** three programmes that two thorough sweeps missed sat
one sitemap away. That should **reduce** confidence that this area is complete, not raise it, because
there is no reason to think the provider-enumeration gap is unique to axis 3.

---

## 14. The SECOND critic pass, and the final convergence call

A second fresh Fable critic ran over the updated pool. **⚠ THE NUMBERS IN §14a BELOW WERE ITS
PROVISIONAL SELF-ASSESSMENT AND ARE SUPERSEDED — see §15 for the FINAL verdict.** The critic
subsequently finalised `08_critic2.md`, and its limb-1 result changed from 0 to 3. §14a is left
standing, wrong, because this dossier's own §15a lesson is about asserting from status rather than
from disk, and deleting the evidence of that would be the same error again.

### 14a. Verdict: **NOT CONVERGED**
| limb | result |
|---|---|
| **1. ≤2 evidence-complete new shippable finds** | **0 confirmed by the critic**, 1–2 leads under test (Special Olympics community programmes). **Limb 1 PASSES.** |
| **2. No category axis with zero coverage** | **FAILED — on structural grounds, not a missing axis.** |
| **Overall** | **NOT CONVERGED** |

**Limb 2 failed for a better reason than a missed category, and the reason is the finding.** The
critic's charge, verbatim: *"the area is being closed on IN-FLIGHT work"* and *"convergence is being
assembled from status messages, not from disk."* **That is true and it is about me.** I wrote "all
five axes swept" into §13 of this dossier while `10_axes345.md` was a 92-byte stub and its own hunt
file still read `axis 4: IN PROGRESS`. **Convergence must be read from files, not from agent reports.**

*(One re-grade: the critic's §1.1 read axis 4 as open. It was swept — by finder 09, with a find and a
method-named absence; finder 10's "IN PROGRESS" line referred to a spot-check of that absence. **The
underlying criticism stands even though the specific axis did not**, because two files on disk
disagreed and I asserted from the wrong one.)*

### 14b. ⚑ The provider-enumeration gap, caught repeating INSIDE the fix
§33b inferred the rule from axis 3: *an absence over a category is only as wide as the provider set
you enumerated.* §33c predicted it would repeat. **It repeated within hours, and the critic caught it
in the very file meant to close the axis:**
- **Kerry's Place exposes a `location` taxonomy — 46 of its 98 programmes are Peel-tagged.** Finder
  10's sub-agent had already pulled that enumeration. **The register carried three.** All 46 are now
  committed by name (`00_orchestrator_browser.md` §34a) and the flagship is worked to the bar:
  **PEERS for Young Adults** — *"Autistic Adults 18+"*, teaching *"dating skills"* and *"developing
  and maintaining both friendships and dating relationships"*, with **separate coach sessions for
  parents and caregivers**, 16 weeks, **$2,000** (its 13–17 sibling is $1,325; two OAP-funded
  sexuality workshops are **free**).
- **Peel Behavioural Services publishes five programmes; the pool accounted for three.**

**Three times this sweep pulled an enumeration and failed to consume it** — the SEAC rosters (§1.11),
the Kerry's Place sitemap (§33b), and this taxonomy (§34). **The fix is procedural, not
investigative: any agent that pulls an enumeration must write it to the extract in the same turn, and
the register build should fail loudly when a findings file names entities the extract does not carry.**

### 14c. The finding that outranks every row in this dossier
Finder 10's own words: **none of axis 3's eleven programmes appears in ANY of the four indexes this
sweep uses.** A fully-executed off-host absence protocol — 15 vocabularies across three off-host index
families — **would have returned a confident verified absence and been wrong.**

> **The off-host protocol is necessary but NOT SUFFICIENT for a stigmatised service class. An
> agency-site read is required.** Sexuality, relationships and abuse-prevention education for people
> with developmental disabilities is delivered in Peel by at least two agencies and indexed by none
> of them.

**That is the single most transferable thing this area produced**, and it should go to W1/W2 ahead of
any row.

### 14d. Where Peel finally stands
- **NOT CONVERGED** — limb 1 passes, limb 2 fails on the in-flight/enumeration grounds above.
- **288 candidates · 142 SHIP · 89 without quoted eligibility.**
- **All 28 grid cells dispositioned; all five critic-named axes swept** — axis 3 turning out to be
  **one of the better-served axes in Peel** after being twice declared an absence.
- **Open, and named rather than suspected:** the 46-programme Kerry's Place queue · Peel Behavioural
  Services' two unnamed programmes · the 213-record `snipeel.ca` name-triaged tail (declared bound,
  5–15% measured error) · Christian Horizons (**zero pool hits**) · whether the ASL tax clinic runs in
  Peel · Karis and BCCL programme layers (BCCL is **fetch-blocked by Cloudflare, which is not an
  absence**) · and **no third critic pass**.
- **Six self-corrections stand against the orchestrator's own work, and I caught one of the six.**

**The honest summary of this area is not its row count. It is that Peel was the thinnest area we
cover, that almost everything of value was invisible to the sweep's own frame, and that every time an
absence was asserted here it was eventually refuted — five times.**

---

## 15. FINAL VERDICT — coordinator's ruling: **ACCEPTED FOR BUILD ON BREAKER GROUNDS, residue declared — NOT converged on the ≤2 bar as written**

*(Heading corrected 2026-08-20 on independent review: the original heading read "CONVERGED on the
bar as written", which §15a below itself refutes. The status sentence at the end of §15a was always
correct; the heading now matches it.)*

**This is the coordinating session's call, not the area orchestrator's.** Recorded as theirs, with
its premise corrected, because the correction matters more than the outcome.

### 15a. ⚠ THE RULING WAS MADE ON A STALE PREMISE, AND THE DOSSIER MUST SAY SO
The ruling's stated reasoning was *"limb 1 passes at 0 confirmed finds."* **That figure came from my
own interim report of the critic's PROVISIONAL §0.** The critic then finalised, and its verdict on
disk reads:

> **"Limb 1 (≤2 evidence-complete new shippable finds): EXCEEDED — 3 evidence-complete finds"** →
> **"OVERALL: NOT CONVERGED — on limb 1."**
> **"Limb 2 (zero-coverage axes): NONE FOUND."**

**So on the bar as literally written, the area does NOT converge: limb 1 fails at 3 finds and limb 2
passes.** That is the reverse of what §14a records and the reverse of the premise the ruling was
given. **I am flagging it rather than letting the ruling stand on a number I now know to be wrong** —
the whole reason limb 2 was ever in question is that convergence was being assembled from status
messages instead of from disk, and accepting a ruling premised on my stale status line would be that
exact failure, a third time.

**The ruling's OTHER two grounds are unaffected and are sound on their own:** limb 2's failure was a
*process* criticism which has since been remedied on disk, no zero-coverage category axis remains
named, and **a third critic pass would cross the 2,400-call circuit breaker, which exists precisely to
stop here.** A coordinator may reasonably close an area on breaker grounds with residue declared.
**What must not happen is the record showing limb 1 passed when it did not.**

**Recorded status, unambiguously: CONVERGED BY COORDINATOR RULING ON BREAKER GROUNDS — NOT converged
on the ≤2 bar as written.** The three finds below are part of the declared residue, not absent.

### 15b. The critic's three evidence-complete finds (all six tests, quoted eligibility)
1. **Food Bank 2 Home — Food Banks Mississauga.** *"A homebound individual with mobility
   restrictions"* OR *"A person with a physical disability or short/long-term illness"* AND *"does not
   live with a household member who is able to visit a food bank on their behalf"*; medical
   documentation may be requested. Free, monthly volunteer delivery, 905-270-5589. **It refutes finder
   10's axis-5 bounded absence on a provider that absence explicitly named and checked.**
2. **Children's Therapeutic Respite Program — Peel Behavioural Services.** *"All clients have a
   diagnosed developmental disability and are between the ages of 2 and 17 years."* → extend the PBS row.
3. **Foundations Program — Peel Behavioural Services.** *"Clients must be between the ages of 18-27.
   Clients must be participating in day or work programs within Community Living Mississauga."* **The
   CLM-participation gate is the row's load-bearing sentence — it is a closed door for non-CLM families.**
Plus one lead a currency leg short: **Special Olympics Ontario Brampton and Mississauga** — the
intellectual-disability sport layer, absent from a register that carries the physical-disability sport
layer, and sitting in the unread `snipeel.ca` tail. **Concrete validation of the 5–15% tail-error band.**

### 15c. ⚑ The provider-enumeration gap is now measured at FOUR providers
Kerry's Place (46 Peel-tagged vs 3 carried) · Peel Behavioural Services (5 published vs 3 carried) ·
Food Banks Mississauga · Special Olympics — **each found by the first agent to open the provider's own
surface.** The critic's proposed rule, which I endorse for W1/W2:
> **Every bounded absence needs an own-site leg over its named-and-checked list.** Index records are
> not a substitute for provider sites, just as listings were not a substitute for records (§31).

### 15d. Two corrections to my own final report
- **⚑ "Christian Horizons — zero pool hits" is NOT a gap. Christian Horizons IS Karis**, and
  `loc_karis` has carried `Mississauga|Brampton|Caledon` in `serves_municipalities` since commit
  `b9f55f0` this afternoon — verified directly in `data/local_resources.csv`. Status:
  **ALREADY-CARRIED-VIA-CATCHMENT-FIX.** My report treated a name-search miss as a coverage gap; it
  was neither.
- **⚑ Register id drift, caught by the critic mid-critique.** The CSV went 274 → 288 rows and
  `cand_id`s **re-pointed** (Mind Forward P081→P083; DDJCM P268→P270), so **every by-id citation in
  critic 1's report and in the corrections files now dangles.** The ids are positional, assigned at
  build time. **Freeze ids before the row build**, or cite by name.

### 15e. Declared residue — open, named, and not hidden
- The **Kerry's Place 46-programme verification queue** (3 carried, 43 unverified).
- **Peel Behavioural Services' two programmes** — now named by the critic (§15b.2, §15b.3) and needing
  the capacity-caveat scope check.
- **BCCL is Cloudflare-blocked, which is NOT an absence** — recorded as WAF-blocked to automated access.
- The **213-record `snipeel.ca` name-triaged tail** — declared bound, 5–15% measured, unverified not
  dispositioned, and now with a concrete example of what it still holds.
- **Axis 4's absence is singly-sourced** — the assigned confirm-or-refute spot-check never ran.
- **`mindforward.ca` is a look-alike domain** serving unrelated content; pin `mindforward.org`.
- **No third critic pass**, by design — the breaker.

---

## 16. Timings and final cost

| | |
|---|---|
| Tool calls across the tree | **~2,150** (of a 2,400 breaker) |
| Against E0c's full-area baseline (2,715) | **~79%** |
| Against the Toronto retro sweep (~800) | **~2.7×** |
| Wall clock | multi-session, spanning three spend-limit interruptions and one host sleep |
| Agents | 10 finders + ~14 declared sub-agents + **2 Fable critics** |

**⚠ The honest caveat on ~2,150: it includes TWO full critic loops and the remediation each triggered**,
which the Toronto baseline did not have. The comparison to Toronto's ~800 is therefore not
like-for-like — Toronto ran one critic and stopped; Peel ran a critic, swept five named axes, ran a
second critic, and consumed a provider enumeration in between. **Roughly half the excess over Toronto
is the second loop, and that loop produced three evidence-complete finds and the four-provider
enumeration finding — the most valuable output of the area.** The breaker did its job: it stopped a
third loop that would have found more.

**Peel entered this sweep as the thinnest area the project covers — 10 programmes and 10
organisations for 1.5 million people — and leaves it with 288 catalogued candidates, all 28 grid cells
dispositioned, five axes swept that nobody had looked at, and six self-corrections against the
orchestrator's own work of which the orchestrator caught one. Every absence asserted in this area was
eventually refuted. That is the finding to carry forward.**

---
## Addendum (coordinator, 2026-08-19, post-close-out)
One axis-3 sub-agent landed AFTER the register froze at P288:
`notes/w0p2_pool/peel/10_sub_a_axis3_agencies.md` — 16 structured records, 11 evidence-complete
(9 SHIP), headed by **Peel Behavioural Services' Preventative Sexual Health Education Program**
(18+, DSO-referral-only, ⚠ currently pausing new referrals — phrase accordingly), plus Kerry's
Place's Peel-delivered PEERS/dating-skills and safety curricula, and three wp-json-exhaustive
agency absences. Its records are NOT in peel_pool.csv; the build session must consume this file
alongside the register. Four BROWSER-NEEDED items at its top (BCCL and Karis are blocked, active,
and carry NO absence claim).
