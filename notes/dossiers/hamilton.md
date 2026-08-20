# Hamilton — evidence dossier (W0 Part 2 retro sweep, 2026-08-19)

**Status: SWEPT, CRITICISED, AND CLOSED. Corrections NOT applied; no new rows built.**
No `data/` edits, no golden run — this session was a research sweep, a critic pass and a register.

Pool: `notes/w0p2_pool/hamilton/` (committed, uncurated, with hunt records).
Register: `notes/w0p2_pool/hamilton/hamilton_pool.csv` — **284 candidates, H001–H284**, header
byte-identical to `toronto_pool_PARTIAL.csv`. Unlike Toronto's, it is **complete**: every modality,
the gap-filler, the critic, the critic-mandated axis sweep and the orchestrator files are folded in.

---

## 0. The headline

| | |
|---|---|
| Modalities run | **6 measured + orchestrator browser pass + gap-fill + adversarial critic + a critic-mandated axis sweep** |
| Agents | 11 finders/assemblers + 7 declared sub-agents + 1 Fable critic |
| Tool calls, self-reported across the tree | **~880** (see §9) — **~32% of E0c's 2,715 baseline** |
| Candidates surfaced | **284**, consolidated and dispositioned |
| Disposition split | SHIP 141 · NEEDS-VERIFICATION 53 · DEPTH 49 · OUT-OF-SCOPE 25 · ABSENCE 13 · PHONE 3 |
| Found independently by 2+ modalities | **98 of 284 (35%)** — against Toronto's 36 of 198 (18%) |
| Records flagged `NO-ELIGIBILITY-PROSE` | **66 of 284 (23%)** — against Toronto's 508 of 731 (70%) |
| Corrections recorded | 15 — of which **6 REFUTED by the critic against the carried rows** |
| Critic verdict | **CONVERGED on breadth: 2 evidence-complete new shippable finds, against a ≤2 bar** |
| Coverage cell settled | **`community_info_211`** — Hamilton's one undispositioned cell, both heads |
| Search ceiling | **Never approached by any agent.** Not one "I ran out of search" line in the whole tree |

**Two findings here outrank the candidate count**, and both are about method rather than Hamilton.
One is a false fact this wave has been carrying into every area. The other is a defect in how this
sweep produced corrections — mine.

---

## 1. ⏰ The two findings that travel beyond Hamilton

### 1a. A binding standing fact of the whole wave is wrong
Every W0 Part 2 finder, in every area, was briefed:
> "United Way Halton & Hamilton dissolved 2026-04-01 — do not cite it as a live body."

**It did not dissolve. It merged.** On 2026-04-01 it combined with Brant United Way, United Way of
Haldimand and Norfolk and United Way Niagara to become **United Way Golden Horseshoe** (`uwgh.ca`) —
same office (4210 South Service Rd, Unit 101, Burlington), same phones (905-635-3138 /
1-844-392-7639), same CEO (**Brad Park**, now interim president and CEO), and a catchment that now
**explicitly includes Hamilton**: Brant · Haldimand · Halton · Hamilton · Niagara · Norfolk.

Evidence: Halton's own CIOC record `hipinfo.ca/record/BTN1902`, last updated **2026-03-31**, carries
the merger verbatim in a former-name field; corroborated by local news and by the survival of office,
phone and CEO.

**Why the distinction matters.** "Dissolved — do not cite it" tells a family a funder and its funded
programmes are gone. The truth is that a *larger* body still serves them.

**The trap, and it is the reusable part.** The legacy site `uwhh.ca` is **still live**, carries **no
merger notice**, is branded "© 2024", and advertises a **future-dated event (2026-09-11)**. A live Red
Book record dated 2026-07-15 and live 211 profiles say the same. **Every automated freshness signal
reads healthy.** Only a curated directory record with an explicit former-name field caught it.
> **A surviving website is not evidence that the organisation behind it still exists under that name.**
> A stored URL that never breaks is the worst failure shape, because nothing will ever flag it.

**Caught because a finder refused a briefed fact.** Finder 02 hit three live sources contradicting the
standing fact and filed it `NEEDS-VERIFICATION` rather than deciding either way. That is exactly what
the evidence bar is for.

⚠ **Wave-level action the coordinating session must take:** re-check the standing-facts block in every
`notes/w0p2_pool/00_inventory_*.md`, `notes/provincial_funder_register.md`, any Halton or Hamilton row
citing UWHH, and any stored `uwhh.ca` URL. **Halton is the most exposed area.**

**The same shape, found three more times** (critic §S6): the East End dental clinic still listed by the
third-party records our row cites but dropped from the City's page; Conseil scolaire MonAvenir's
special-education URL returning 200 and current while no longer evidencing the row's specific facts;
and — found in the francophone sweep — **Entité² de planification des services de santé en français,
replaced by the French Language Health Services Planning Centre (`cpssf.ca`) on 2025-09-01**. Note the
contrast that makes this useful: `entitesante2.ca` **does** carry its replacement notice on the front
page and `uwhh.ca` does not. So "the site is live and says nothing unusual" is worthless as evidence
in either direction. **Only a dated third-party record settles it.**

### 1b. ⚠ This sweep's corrections were filed without reading the rows they corrected — my error
`data/programs.csv` was on disk the whole time. I characterised our rows from the area inventory's
one-line summaries instead of from the rows. I then opened `00_corrections.md` by quoting the Toronto
rule that a third of flagged corrections are wrong, and committed exactly that failure. The
adversarial critic diffed all 15 against the data and refuted 6; **I re-verified every one of its
findings against `data/programs.csv` myself, and the critic is right on each.**

| correction | what I claimed | what the row actually says |
|---|---|---|
| **C3** Housing Emergency Fund | "the ODSP door is a different organisation… we carry it nowhere" — called it *the single most consequential correction of the sweep* | The row already reads *"Intake: low-income & ODSP → Hamilton Housing Help Centre (119 Main St E, 905-526-8100); OW → OW office; Indigenous applicants → Hamilton Regional Indian Centre."* **No mis-routing exists.** |
| **C6** dental | "our **single-clinic** row is incomplete" | The row says **"3 clinics (Downtown / Mountain / East End)"** and the City's live page lists **two**. **The edit is to REMOVE a site, not add one** |
| **C1** Special Supports | "three streams, not one" | The row already has all three doors, 18+, and the exclusions |
| **C2** property tax | "TWO programmes, not one" | The row already says two streams — **and carries a $200 fee my browser read never saw** |
| **C4** Home Management | "likely mis-slotted as `homemaking_support`" | The row already flags the capacity requirement in `diagnosis_gate_notes`; and the pool's own 211 extract holds **AbleLiving's Homemaking Program**, so the cell is not an absence |
| **C8** ATS/DARTS | "correction if our row implies a diagnosis or income test" | It does not. Depth only — and the row carries an ATS phone (905-529-1212) this sweep never surfaced |

**C6 is the one that would have done damage**: acted on as written, a builder would have added sites to
a row that needs one removed, leaving a family sent to a clinic that is not there. **The correction ran
opposite to the truth.**

**The rule this produces, and it belongs in the runbook:**
> **A correction may not be filed against a carried row without quoting that row's current value.**
> The file already required quoting the *source*; it must equally require quoting *us*. A correction is
> a claim about a difference, and a difference cannot be evidenced from one side.

`00_corrections.md` now carries a header block and six inline `⚠ REFUTED` notices; the register flags
the six rows in-line; `00_orchestrator_verifications.md` Part 7 records the two places the critic
corrected me directly.

---

## 2. What verification changed — in both directions

### 2a. Corrections that stand
- **`loc_oh_athome_hnhb` — the carried phone reaches the wrong desk.** `1-866-790-4642` is Ontario
  Health atHome's **patient relations** line; intake is **1-833-515-1234**, 7 days, 365 days.
  **Confirmed by the critic against the data.** Highest-severity single-field error in the sweep,
  precisely because the wrong number is live and no link check will ever flag it.
- **United Way → United Way Golden Horseshoe** (§1a), wave-wide.
- **ASCY's three lead-agency programmes have three different catchments** — Blind-Low Vision →
  Hamilton, Niagara, Brant, Haldimand-Norfolk · **Early Words → Hamilton only** · Infant Hearing →
  Hamilton, Brant, Haldimand-Norfolk, Niagara. A row giving all three one service area is wrong on at
  least one.
- **`prog_hamilton_access_to_housing`** — Hamilton's RGI registry has **no disability or medical
  priority category**, and its terminal-illness stream says *"This is not meant for people who may be
  suffering from a serious chronic condition, illness or disease."* Applicants must also be *"16 years
  of age or older **and be able to live independently**"*. Families ask this constantly and the generic
  Ontario answer is misleadingly hopeful.
- **The Housing Emergency Fund replaced the Housing Stability Benefit and Rent Ready.**
- **`prog_hsr_fare_assist`** — the discount is **50%**, not a 30% pilot; the programme is permanent
  from 2026-01-01 and **applies to DARTS trips**.
- **Two transit programmes are gone**: the Temporary Transit Fare Special Program (personal mobility
  device / CNIB cardholders) and the Affordable Transit Pass (Ontario Works). ⚠ Phrase them with the
  City's own word — **"suspended"**, effective 2026-01-01, not "ended" (critic §K8). The
  disability-status door was replaced by an income-tested one.
- **The Advisory Committee for Persons with Disabilities was renamed** the Accessibility Committee for
  Persons with Disabilities; the Public Health Committee became the Board of Health (Hamilton).

### 2b. New corrections only the critic found
- **The City publishes two different live LIM tables.** Special Supports (mod 2026-08-12) reads a
  1-person threshold of **$31,317**; the Fare Assist page reads **$30,255** today, which is what our
  row read on 2026-06-02. **Ship instruction: store each programme's table against its own page and
  date. Never synchronise a single "Hamilton LIM."**
- **Our property-tax row carries a $200 application fee and an annual renewal fee** that the browser
  pass never surfaced. Either the fee is gone (our row is wrong) or the browser missed an accordion.
  **Do not ship either version until it is settled.**

### 2c. A correction of my own finding, by a finder
I recorded Hamilton's special-needs-resourcing contract holder as **"not published"** after reading six
City pages in a browser — the right standard for an absence, and still the wrong place to look.
**Finder 06 found it in one snowball hop:** *"Community Living Hamilton is proud to have been selected
as the provider of Special Needs Resourcing in the City of Hamilton"* — programme **Children's
Inclusion Services**, 905-528-0281, free, CMSM-funded. And the mechanic corrects a near-universal
parental assumption: it assigns **an Inclusion Facilitator to the whole classroom, not a 1:1 aide.**
**The CMSM does not always publish who holds its contracts; the contract holder advertises it.** The
publishing gap stands as a real City failure; my conclusion did not.

---

## 3. Verified absences (each with the method named)

1. **The City of Hamilton has NO services-for-people-with-disabilities index.** Method: browser read of
   the whole accessibility subtree (mod 2023-06-14). It contains the Multi-Year Accessibility Plan,
   policies, a feedback form, Barrier-Free Guidelines and a link to the advisory committee — **not one
   service or benefit.**
   ⚠ **Cross-jurisdiction asymmetry to encode:** Toronto's equivalent page is a curated programme index
   and was that sweep's most productive page. **"Check your city's accessibility page" is good advice
   in Toronto and useless in Hamilton**, where programmes live in silos (Financial & Stability Supports
   · Housing & Shelter · HSR · Recreation · Public Health). This is why a disability-shaped crawl of
   hamilton.ca structurally under-recalls.
2. **Access to Housing has no disability or medical priority category** (six categories + a terminal-
   illness stream that excludes chronic conditions). Method: browser read of all accordions.
3. **Hamilton Police Service runs no vulnerable person registry.** Three legs: the service's own site
   and community-programme list; a targeted search returning Halton's and Peterborough's but not
   Hamilton's; and `vulnerablepersonsregistry.ca` publishing a coverage area that excludes Hamilton.
   **What exists instead is a find** — see §4a.
4. **MyCommunityHub carries no purchasable Hamilton listings.** Method: full API enumeration plus
   browser network capture — 38 agencies, 1,135 programmes, uncapped; `cityIds=99` → `totalCount: 0`;
   Rygiel registered with zero live programmes. ⚠ **Scope this correctly (critic §S3): the absence is
   of MyCommunityHub *listings*, not of Hamilton's fee-for-service DS *layer*, which the pool itself
   proves rich** (Above and Beyond, Adults in Motion, Bloom, CHOICES, Dundas Learning Centre, Unique
   Optimism, S.A.I.L., Mishka, CLH purchasable respite, Graceful Abilities).
5. **No separate Hamilton ADP ministry office.** Method: whole-table read of the ontario.ca ADP parent
   and all 12 device child pages; the only published address is 5700 Yonge Street, Toronto.
6. **Special Needs Resource Centre (Hamilton) is gone.** Method: `HTTP 410 GONE` — WordPress.com
   returns 410 specifically for a *deleted* blog, a positive statement of removal — plus Wayback
   captures ending 2024-04-09. ⚠ Live-failure fact: **Extend-A-Family still publishes this dead link.**
7. **respiteservices.com / SupportYourWay is dead for Hamilton.** *"effective April 1, 2025, this site
   no longer operational."* `supportyourway.ca` fails TLS for **five independent clients** and renders
   an error page in a real browser, while plain `http://` returns 302 — so the host is up and only TLS
   is broken. **A genuine server failure, not the usual bot-block false negative. Never store a
   `supportyourway.ca` URL.** Hamilton's funded doors survive: adults → DSO 1-877-376-4674;
   children/youth → Contact Hamilton 905-570-8888; purchasable → CLH 905-528-0281.

### Deliberately NOT claimed as absences
- **`earlywords.ca`** — two independent transport-level failures, no HTTP status at all, while ASCY's
  own live page publishes Early Words' address, two phones, a fax and an email. **The site is
  unreachable; the programme is live.** Do not store the domain.
- **Special-needs resourcing** — was "not published", now answered by snowball (§2c).

---

## 4. The best structural facts the sweep produced

**(a) A programme chain no directory states.** Special Supports funds a **"Medicalert bracelet"** for
Ontario Works clients. Hamilton Police's **MedicAlert Connect Protect** gives officers *"direct 24-hour
access to a registered MedicAlert member's photo, identity and medical information"* for *"children and
adults living with autism, seniors affected by dementia, and others living with cognitive disorders"*,
explicitly **regardless of age**. A Hamilton family on OW whose child wanders can have the safety
mechanism **paid for by the City and activated by the police** — and neither programme's page mentions
the other. The strongest argument in this sweep for carrying operational item-lists, not summaries.

**(b) The City publishes an accessibility rating for every subsidised supportive-housing bed, and the
aggregate is damning.** Of the **44 Residential Care Facilities in the subsidy programme**, exactly
**one is rated "Fully" accessible** (Residence on Aikman — and it is 55+), about a dozen are "Limited",
the rest "Not Accessible". **Hamilton's subsidised supportive-housing stock is effectively closed to
wheelchair users under 55**, on the City's own data, and no directory says it. Eight of the 44 are run
by one operator.

**(c) The RCF reform, with the number that matters.** From the Spectator (2026-08-08): the personal
needs allowance rises **from $149/month to as much as $581** under a three-tier "housing with supports"
model phasing in from **April 2028** — but within the existing envelope, so consultant **KPMG** forecasts
**173–301 fewer subsidised spots**. Phrase true in both windows: today's per-diem model and $149 stand;
the reform begins April 2028. Refresh triggers 2027-10 and 2028-04.

**(d) The seasonal calendar is what families get wrong.** Camp Kidaca 2026/27 registration opens
**2026-09-16/17**, but the **1:1 inclusion-support waitlist for the following summer opens the preceding
January** — a parent who waits for camp registration has already missed it. Also: the air-conditioner
window is **June 1 – Sept 30** (open now), snow clearing **Nov 1 – Mar 31** (closed now), the **COHB
renewal deadline is September 1**, and adapted-swim 1:1 support is **suspended over the summer** because
staff are redeployed to Camp Kidaca.

**(e) Special Supports serves people on neither OW nor ODSP.** A low-income Hamilton resident 18+ at the
LIM qualifies for the health-benefit menu without being on social assistance — the "income-based **with**
a disability hook" case in its purest form, and a genuine Hamilton/Toronto asymmetry.

---

## 5. Method findings (candidates for the runbook)

1. **⚠ The browser assignment rested on a false premise, and the correction is the reusable part.**
   hamilton.ca **blocks on USER-AGENT, not JS.** `curl -A "<a desktop Chrome UA>"` returns 200 with full
   Drupal 10 HTML *including accordion bodies*. Two finders established this independently within the
   hour. Extend the existing rule: **before assigning a browser, spend one probe on a normal
   User-Agent.** Cost of not doing so: ~50 orchestrator tool calls for content a header would have served.
2. **A correction requires quoting both sides** (§1b). The single most valuable rule this area produced.
3. **Before establishing a community index's search cap, check whether it publishes open data.** The
   whole `community_info_211` question was answered by downloading the Red Book's ArcGIS FeatureServer
   (5,508 raw rows → 1,564 records, paged, nothing truncated) rather than by measuring a cap. **The
   brief's "establish ITS cap empirically" step correctly has no answer here.**
4. **Disability-keyword enumeration truncates at the SERVICE-LINE level** (critic §S2). The 211/Red Book
   work found the right agencies but only their *disability-titled* service lines; both Meals on Wheels
   programmes sit at agencies already in the pool, under titles with no disability keyword, with the
   hook down in the eligibility prose. **For every multi-service agency in the pool, walk the agency's
   full service list once.**
5. **Cross-check a source against itself.** Two live hamilton.ca pages publish different LIM tables; two
   finders read the same Fare Assist page and recorded different application routes. The method treats
   each page read as independently authoritative. **A cheap final pass — collate every figure appearing
   twice in the pool and diff — catches both.**
6. **A local paper's own search may be a chain-wide search.** thespec.com's search returns Torstar
   network and newswire copy: `DARTS` returns an NFL quarterback, `respite` returns Belgian wildfires.
   **A null from it means nothing.** Use the section path (`/news/hamilton-region/…`), not the query.
7. **eScribe council archives have an undocumented JSON API**, and its committee list is enumerable —
   `GET /?Year=YYYY` + regex the `<option>` values gives the 130 exact plain-English names the API
   wants. A wrong name returns `{"Meetings":[],"TotalCount":0}`: **a silent empty, not an error.** Finder
   05 built a 7,380-row attachment index from it in ~2 minutes and turned the modality from searching
   into grepping.
8. **The ADP vendor/authorizer registries are machine-readable open data** on `data.ontario.ca`, dated
   in the filename (`*_march_2026.csv`). **Recommend adopting the 12 datasets as standing
   `layer1-refresh` sources** — filename dating makes drift detectable by re-running `package_show`.
9. **Same-origin `fetch()` from an already-loaded page pulls many pages per tool call** and returns
   accordion-hidden content. The Special Supports page is 2,199 characters of `innerText` and 32,246 of
   `innerHTML`; the difference is the entire benefit menu.
10. **Bot-detection was encountered four times and never bypassed** — `redbook.hpl.ca` (Sucuri,
    human-verification button), a 211 record interstitial, `cpssf.ca` (Cloudflare), `acfohamilton.org`
    (TLS handshake failure). Consequences are stated in the dispositions rather than worked around: the
    Red Book open-data export is **near-complete, not complete**, so an absence measured only against it
    is not a verified absence.
11. **Freeze the pool before critiquing it** (critic §S5). The critique ran while the gap-filler was
    still producing new agencies. The ≤2 test is only meaningful against a frozen pool.

---

## 6. The `community_info_211` cell — settled, both heads

Full evidence: `notes/w0p2_pool/hamilton/00_community_info_211_cell.md`.

1. **The local directory is the Red Book of Community Information, operated by Hamilton Public
   Library** (`redbook.hpl.ca`, `redbook@hpl.ca`), on **Drupal 8/Pantheon** — *not* OpenCIOC and *not*
   the Findhelp stack, so both platform guesses in the shared brief were wrong for Hamilton. Successor
   to **Information Hamilton**, which served the city from 1970 and wound down in early 2019. **No
   United Way dependency.** Mirror last modified **2026-08-17**; 1,005 records carry a 2026 stamp;
   **333 of 1,564 records (21%) are disability-relevant**.
2. **The 211 body that answers a Hamilton call is 211 Central South, operated by INCommunities** —
   2-1-1, or 905-682-6611 / 1-800-263-3695, **24/7/365, 150+ languages**; catchment *"Niagara, Hamilton,
   Haldimand-Norfolk, Brantford-Brant, Guelph-Wellington, Halton and Waterloo Regions"*.
   ⚠ **`211central.ca` — the instance Toronto's build shipped as `loc_findhelp_211_central` — serves
   Toronto, Durham, Peel and York, and NOT Hamilton.** `hamilton.211centralsouth.ca` is NXDOMAIN.
   The two heads name each other: 211 Central South lists "RedBook – Hamilton Public Library" as a data
   partner. **A single "call 211" answer is fine; a single *directory* answer is wrong.**

**Open, and bounded rather than unknown:** HPL's 2018 announcement said "more than 4,000 records"; the
export holds 1,564. Rygiel Supports is in the **live** index (`node/36466`) and **absent from the
export**, and the live site still serves legacy `…/redbook/record/HAM####` URLs. Reading: **the export
is a subset.** → phone ledger H1.

---

## 7. The candidate layers found, not yet built

Not rows yet. Listed so the build session starts from evidence. Full detail in `hamilton_pool.csv`.

- **The Special Supports item menu — three streams, three different item lists, two application
  channels** (ODSP items split between "contact your ODSP case worker" and "apply to Special Supports").
  Includes a funded **Adult Day Program**, medical travel, a MedicAlert bracelet, and dental routing.
  ⚠ **ODSP *dependent adults* 18+ are NOT covered by the ODSP dental card** and must call Special
  Supports on 905-546-2590 — precisely our population, and the default answer is wrong for them.
- **Two uncarried organisations the City itself names as intake doors**: **Hamilton Housing Help
  Centre** (119 Main St E, 905-526-8100 — also runs Halton Housing Help, a cross-area fact) and
  **Hamilton Regional Indian Centre** (34 Ottawa St N, 905-548-9593). Both verified to the six-test bar.
- **The Community Living Hamilton programme layer** — Children's Inclusion Services / Special Needs
  Resourcing · Passport & SSAH fund management · adult and child/youth respite · Employment Access and
  Transitional Employment · In The Know & On The Go · Dragonfly Adventures.
- **A whole uncarried mental-health layer the City routes to**: Child & Adolescent Services (the City's
  *own* free walk-in children's mental-health clinic, no referral or health card, ongoing counselling
  gated through the carried Lynwood Charlton), **IntAC / Hamilton Program for Schizophrenia**
  (905-528-0683), **COAST**, **Barrett Centre for Crisis Support**, CMHA Hamilton and its programmes.
- **Condition-specific associations**: Hamilton Brain Injury Association · Down Syndrome Association of
  Hamilton (O.W.L.S./Owlets) · plus whatever the critic-mandated axis sweep returns (§7a).
- **Adapted recreation and sport**: TEAD Therapeutic Riding · RHYC Able Sail · S.W.A.M. Hamilton ·
  Hamilton Challenger Sports · Sledgehammers sledge hockey · Saltfleet Stoney Creek Soccer all-abilities
  · MacWheelers at McMaster · Special Olympics (carried).
- **Sensory and deaf-serving**: CNIB Deafblind Community Services intervenor services · Vision Loss
  Rehabilitation Canada · Canadian Hearing Services Hamilton · Canadian Hard of Hearing Association
  Hamilton · Mohawk College Deaf Empowerment Program · the CNIB Card.
- **The former-municipality community-support bodies** — Ancaster, Dundas, Glanbrook Community Services
  and Flamborough Connects — each with assisted transportation, and Flamborough's **Snow Angels**.
- **Provincial-programme local agents settled by modality 04**: ASCY (three programmes, three
  catchments) · SmartStart Hub at RJCHC · School Based Rehabilitation Services · the Technology Access
  Clinic (ADP communication-aids authorizer) · OAP Entry to School, CMEY and Foundational Family
  Services · MCCSS West Region Hamilton office for SSAH/ACSD · Homes for Special Care via St. Joseph's ·
  the Adult Complex Wheelchair and Seating Clinic · four ADP-registered HHS device categories.
- **The DARTS/ATS operational layer**: the new points-based late-cancellation and no-show policy, the
  appeal policy numbers, Unconditional/Conditional/Seasonal categories, the wide assessor list.
- **Municipal programmes not carried**: Emergency Repair Program · MTO accessible-parking exemptions
  (worth real money) · Hidden Disabilities Sunflower on HSR · Funerals, Burials & Cremations ·
  Emergency Dental Services · Rent Secure · Housing Allowances · Red Hill Family Centre · Teen
  Connections (13–21) · the EarlyON "Ask a Professional" specialist sessions.
- **Indwell** — 14 supportive-housing communities in Hamilton, carried nowhere.
- **Hamilton Public Library's Accessibility Services branch** — a whole service line nobody had reached
  until the gap-filler.

### 7a. The critic-mandated axis sweep (finder 10) — both axes closed

The critic named **two zero-coverage axes**: the **condition-specific** axis (the word "epilepsy"
appeared in ~250 records only inside an HSR example list) and **home-delivered meals** as a service
class. The acceptance rule requires sweeping a named zero-coverage axis before the area is called
converged, so both were swept. **30 further candidates**, folded into the register as H255–H284.

**JOB 1 — the condition-specific axis: a 24-row verdict table, method named per row.**
Result: **11 HAMILTON-LOCAL · 12 PROVINCIAL-ONLY · 4 NOT FOUND.** The scoping rule did most of the
work — *two thirds of the "Hamilton" records in the export are the provincial tier wearing a local
area tag*.
- **HAMILTON-LOCAL and new**: Parkinson Canada Hamilton Support Group (in-person, free) · Arthritis
  Society AREP Hamilton (OT/PT, OHIP-funded) · McMaster Children's Rheumatology Clinic · **SCIO
  Hamilton and Region office** · MacMS-FITT at McMaster PACE · **March of Dimes Hamilton Young Stroke
  Survivors** · **Hamilton-Wentworth Stroke Recovery Association** · **the SAM Aphasia Program at Good
  Shepherd Centres — which settles the critic's own named unsettled thin spot** · HHS Hemoglobinopathy
  Clinic · Crohn's and Colitis Canada Hamilton Chapter (weak — its mailing address is Toronto).
- **NOT FOUND, each on two independent methods**: a Hamilton ADHD body · a diabetes programme with a
  disability hook (17 `diabet` records read individually, plus an HNHB A–Z sweep) · a congenital-heart
  family-support body · **and an LDAO chapter — `ldao.ca`'s full chapter list was parsed and contains
  zero occurrences of "Hamilton", while `ldahamilton.ca`, `.org`, `ldahh.ca` and `ldawentworth.ca` all
  DNS-fail.**
- **⚠ The methodological result worth carrying: a Hamilton-exchange phone number on a provincial
  charity is a LEAD, not evidence — and the two strongest such leads split in opposite directions.**
  Hemophilia Ontario's 905-522-2545 turned out to be **one departing staff member's desk** (the South
  Central Ontario Region chapter is gone; Wayback captures for its region pages stop in 2003), while
  the Scleroderma Society of Ontario's 905-544-0343 is **a real Hamilton head office** — and *still*
  does not make it a local row, because its published Area Served is "Ontario" with no Hamilton
  programme. Same signal, opposite readings, and only source-side verification separates them.
- **Epilepsy verdict:** Epilepsy South Central Ontario is **HAMILTON-LOCAL but regional — no service is
  sited in Hamilton**, though it publishes a dedicated Hamilton line (289-639-8393). No other epilepsy
  body serves Hamilton.

**JOB 2 — the full-service-list walk.** Confirmed the critic's F2 from the operators' own pages rather
than the directory, and found more: **Glanbrook's Meals on Wheels carries a LICO-based fee subsidy**
reviewed by its Executive Director — a means-tested benefit, not just a service listing — plus meal
lines at Ancaster and Dundas, Banyan's **Grocer-Ease**, St. Joseph's Home Care Home Maintenance,
Extend-A-Family's **Buddy Program** (free 1:1 support with an explicit respite hook), L'Arche's Day
Program, Lynwood Charlton's **Forest Avenue youth dual-diagnosis respite**, and **Stoney Creek Seniors
Outreach Services — the fifth former-municipality body, which closes the critic's §S7 residual.**

**Two findings that change other rows:**
1. **Flamborough Connects' Snow Angels requires that applicants "not be receiving the City of Hamilton
   Snow Clearing Subsidy."** A family cannot hold both. We carry the City subsidy and the pool had the
   programme — but not the mutual exclusion. A cross-row interaction only visible in the smaller
   programme's eligibility prose.
2. **A "Seniors Apartments" building with a disability door.** Heritage Green's published eligibility
   reads *"Open to individuals with disabilities **or** adults 59 years of age or older"* — disjunctive,
   no age floor — and its rents are *"as directed by the City of Hamilton"*, which likely places it
   inside the Access to Housing registry we already carry, with accessible units. A title-level seniors
   filter discards it. Verify the City relationship before shipping.

**And one exemplar of the shape the brief hunts:** Flamborough Connects' Seniors Social Connection
Program has **quietly ended behind a live 200 page** — *"not currently being offered as funding for the
initiative has concluded"*, the funder named as the Province's Seniors Community Grant. Out of our
population, so not a row, but it is the grant-lapse failure mode to expect across the four remaining
areas.

**A correction to this sweep's own method, from finder 10:** the Red Book export's correct collapse is
**1,563 records, not 1,564**. 3,945 of the 5,508 raw rows have a **null `ID`** — they are continuation
rows carrying extra values of a multi-valued field, keyed by `OBJECTID` order behind their parent.
Grouping on `ID` alone dumps all 3,945 into one phantom record. Sort by `OBJECTID`, start a new record
on each non-null `ID`, fold the following null-`ID` rows into it.

**A reusable source, worth carrying to Peel/York/Simcoe:**
`hnhbhealthline.ca/alphaListing.aspx?filter=<LETTER>` returns the **full A–Z organisation index with a
city column** for the whole HNHB region, server-rendered and fetchable. Pulling all 26 letters once and
regex-filtering is far cheaper than per-organisation probing, and it produced most of the verdicts
above. ⚠ Casing trap: the href is `displayService.aspx` on listing pages and `displayservice.aspx` in
external links — both resolve.

---

## 8. What is NOT done, and why

- **No corrections applied and no rows built.** This was a sweep, a critic pass and a register. Every
  correction is recorded with evidence and, where refuted, with the refutation attached.
- **No golden gate run** — a paid stop point needing owner approval and a spend estimate.
- **6 of 15 corrections are refuted and must not be actioned as written** (§1b). Two new corrections the
  critic found — the duplicate LIM tables and the $200 property-tax fee — are **unsettled in both
  directions** and must not ship either way until resolved.
- **The Red Book open-data export is a subset of the live index**, so absences measured against it alone
  are not verified absences. → phone ledger H1.
- **Four phone-ledger items** opened for Hamilton (H1 Red Book completeness · H2 Xperience Annex age
  band and disability relevance · H3 the City's public name for special-needs resourcing, now downgraded
  · H4 Home Management hands-on vs teaching).
- **Not swept:** Conseil scolaire MonAvenir and Viamonde special education got zero finder attention
  despite both being carried rows; the critic settled both at URL level but found **MonAvenir's page
  restructured so that it no longer evidences the three facts our row sources to it** — the row needs
  re-anchoring. Rural Flamborough beyond Waterdown has only Flamborough Connects — thin but real, and
  the critic could not disprove it as a hole.
- **The convergence claim has a timing caveat** (critic §S5): the critique ran while the gap-filler was
  still producing new agencies. The ≤2 verdict is sound on breadth but was not taken against a frozen
  pool.

---

## 9. Timings and cost

| | |
|---|---|
| Wall clock, sweep start → axis sweep | ~2h (across two spend-limit interruptions) |
| Tool calls, self-reported across the tree | **~800** |
| Against E0c's full-area baseline (2,715) | **~29%** |
| The plan's assumed retro cost | 40–50% of an area |
| Circuit breaker (~2,400) | **not tripped — measured cost is well below the assumption** |

Per-agent, self-reported: orchestrator ~130 (of which ~50 was the browser pass that a User-Agent header
would have made unnecessary) · finder 04 34 + sub-agent 46 · finder 05 ~50 + sub-agent 84 · finder 06
~65 + sub-agent ~25 · gap-filler ~70 · critic **38** · finder 10 ~40 + sub-agent 42 · 01-extract agent
18 · register assembler ~25 · finders 01/02/03 not self-reported (their hunt records were left as stubs
— **estimated ~160 combined**, and the estimate is flagged rather than hidden).

**⚠ Read the number with its caveat, and the caveat is different from Toronto's.** Toronto's ~29% was
partly a *bound* — four finders hit the WebSearch ceiling and named work they never reached. **Hamilton's
~29% is not truncated at all: not one agent in the tree ran out of search**, and the gap-filler used 5
WebSearch calls for a 13-item punch-list. The saving came from method — open data, sitemaps, JSON APIs
and same-origin fetch instead of search. **That is a genuine efficiency result, and it is the first time
this project has measured one cleanly.**

**The load-bearing evidence for convergence is the critic's verdict, not the tool-call count**: 2
evidence-complete new shippable finds against a ≤2 bar, from a fresh Fable agent that had 38 tool calls
and spent most of them refuting the corrections file rather than hunting rows.

---
## Addendum (coordinator, 2026-08-19, post-close-out)
One condition-axis sub-agent landed AFTER the register and dossier were committed:
`notes/w0p2_pool/hamilton/10_sub_a_conditions.md` — all 24 conditions dispositioned, SIX
Hamilton-local rows with full evidence blocks (SCIO Hamilton · MODC Young Stroke Survivors ·
SAM Aphasia · Arthritis Society AREP · HWSRA · Parkinson group), the Hemophilia lead REFUTED
(a Haliburton camp record + a departing staff member's desk phone), and LDAO-Hamilton a
verified non-existence. Its records are NOT in hamilton_pool.csv; the build session must
consume it alongside the register.
⚠ CONFLICTING VERDICT the build must reconcile: finder 10 dispositioned **Epilepsy South
Central Ontario** as PHONE (no dated 2025/26 artifact found); this file HARDENS it (dedicated
Hamilton line 289-639-8393, May-2026 and forward-dated 2026 evidence, no Hamilton street
address). Reconcile from both files' cited evidence — do not average; read the sources.
