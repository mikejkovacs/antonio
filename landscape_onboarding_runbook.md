# Landscape Onboarding Runbook

**Version:** 1.17 (2026-10-01 — **session E2: §8, the refresh path, is FILLED** — prioritization (core first, measured), per-field cadence from the rot history, the event-trigger register, gate consequence, a capacity model with its extrapolations labelled, what must be automated, the demand review with measured numbers, and cycle 1 scheduled. **The runbook now covers both halves of its purpose: §4 adds a new area, §8 keeps 1,695 rows true.** Previously v1.16 — W2 close-out: Windsor/Essex/Pelee, the twelfth and final area in scope; 12 instrument-and-method findings folded in. **The onboarding arc is complete at 76.1% of Ontario's population (10,818,649 people; = 76.5% against the municipal-only denominator); what follows is refresh (E2), not onboarding.** Full history in the changelog below.)

> **THE SPRINT'S QUALITY CONSTANT — measured, not asserted.** Session E0c deleted Halton from a
> history-less copy of the repo and re-ran this method against it blind. **Row recovery: 25/25 = 100%**
> (14 programmes · 5 local resources · 2 interactions · 4 crosswalk rows), plus 6/6 cross-area catchment
> extensions and 28/28 alias tokens, with the coverage grid 28/28 dispositioned. The geography spine was
> partly assisted by the validator's MMAH check and that is declared in the dossier.
> **But the sweep did NOT converge**: three passes, none dry, and the critic still found seven new things.
> The recovery number says the method finds what it looks for; the convergence result says **the modality
> table was what needed fixing, not the diligence.** Full record: `notes/dossiers/halton.md`.
>
> **W1 added the second constant (2026-08-28, 895 verifier verdicts over five areas): VERIFICATION IS
> EDITING, NOT TRIAGE.** 98.5% of rows MOVED under verification, 88.9% by completion, 5.4% by rejection,
> 1.5% came back clean — and **zero were refuted as non-existent.** Budget it as an edit pass at
> ~7,600 agent tokens per row, and make `SHIP-WITH-CORRECTION` the verdict you expect, not the exception.
> Full record: `notes/w1_verification_calibration.md`, memory `verification-is-editing`.
**Purpose:** The repeatable, jurisdiction-neutral method for bringing a new slice of the benefits landscape to full depth — so adding a municipality (and later a province, or running a refresh) is *execution against a checklist*, not re-derivation. This document is the gate for M2 (populate Toronto / Peel / Halton).

**Changelog**
- **v1.17 (2026-10-01, session E2)** — **§8 Refresh path filled; the stub is gone.** The runbook's stated
  purpose was always both halves — add a new area (§4) *and* refresh an existing one (§8) — and §8 had been
  a shape-only stub since v1.0, deferred to roadmap item F3. E2 filled it from measured history, not intent.
  The load-bearing findings:
  **(a) The CORE is refreshed first, before any area — and that is not the intuitive answer.** Measured
  2026-10-01: the core's 176 dated rows have a median `last_verified_date` of **2026-06-15** and an oldest of
  **2026-05-26**, while every slice's median is August or September. **The core is simultaneously the oldest
  data in the system and the only data every family reads on every turn.** Staleness cost is age × exposure
  and the core maximises both; the instinct after an onboarding sprint is to refresh what you just built,
  which is the freshest thing you have.
  **(b) A strict quarterly re-verification of all 1,695 rows by agent passes is NOT sustainable — and the
  arithmetic says so.** ~420 rows a quarter forever, at ~7,600 agent tokens a row. The resolution is to split
  the commitment: **a cheap automated universal check that says WHERE to look** (URL liveness with
  bot-block-aware triage, PDF year-stamp drift, a rate-field date watch) **plus expensive agent
  re-verification aimed only where it, a trigger, or a family's own turn points.** Until that automation
  exists the quarterly commitment is being met on the overdue tail only — **§8.5 says so plainly rather than
  implying full coverage.**
  **(c) Triggers outrank age.** A row three weeks old whose rate changed last Tuesday is wrong now. §8.3 is
  the register: the 8 modelled `re_verification_trigger` rows (two with hard dates falling due next — York's
  TAP sunset 2026-12-31 and the March Break window in early December), the calendar the data does not model
  (July indexation, budget days, council fee cycles via eSCRIBE), and reported reality, where **one credible
  user report outranks a whole quarter of age** — the 2026-07 pass began as exactly one.
  **(d) A blank `last_verified_date` is invisible to an oldest-first sort.** 15 Ottawa rows shipped without
  one; they are named in §8.1 and a validator rule is cycle 1's first job.
  Also: per-field cadence derived from the **measured 2.8% genuine break rate** (11 of 399 in the 2026-07
  sweep) over today's **2,283 distinct URLs**, with the two-axis rule — **link currency and legal currency are
  independent, and a live page under a repealed Act is more dangerous than a dead link because a dead link
  announces itself** · the demand review's thresholds fixed in advance (propose an uncovered area at 5 threads
  in a quarter; re-admit a pruned name at 3) with the first reading recorded — **wellington 2, kingston 1,
  no dropped names in 153 turns** · cycle 1 scheduled in six passes · the standing items the waves generated
  (the 321-line phone ledger, the population-scope screen owed on the first eleven areas) · and **§8.10, which
  leaves one conflict in the record VISIBLE rather than resolved**: W0 and W2 measured the WebSearch ceiling
  differently and the safe rule is the conservative one.
- **v1.16 (2026-10-01)** — **W2's measured findings — Windsor/Essex/Pelee, the twelfth and last area,
  170 verified rows shipped and live — one versioned edit** (full record with every measurement in
  `notes/w2_runbook_items.md`, 12 items; dossier `notes/dossiers/windsor.md`). Three of them are
  INSTRUMENT findings that would each cost a future wave a day:
  **(a) The WebSearch call ceiling is SESSION-WIDE, not per-agent** (item 1). Nine parallel finders
  shared one 200-call budget and exhausted it in 15 minutes; every agent after pass 1 — passes 2 and 3,
  the critic, all six verifier batches — ran **search-free and still converged** (organisations
  148 → 44 → 4). Budget it as a shared resource like the concurrency cap: search to FIND an index,
  then enumerate the index without it.
  **(b) Point a critic at the LOOP, not only the rows** (item 3). The critic met the ≤2 bar on
  organisation count, but its larger find was procedural: 177 `CORRECTION to Wnnn` blocks across 72
  rows had been suppressed by the extractor as duplicates, so **verifiers were reading
  pre-correction text.** The critic brief now carries an explicit pipeline audit — count blocks in,
  count blocks out, state the numbers. Fourteenth instance of `ingest-shape-blindness`.
  **(c) Onboarding an area INVALIDATES every probe that used it as uncovered** (item 4). Scenario 23
  still read "London … (not a covered local area)" three weeks after London shipped — passing both
  arms while testing nothing. Phase F now greps the scenario file, the assertion file and
  `locale_fixtures.json` for the new area and every municipality in it. **A stale negative probe is
  worse than a missing one: it reports green.**
  Also: **the wire check is a CONTENT check** — diff every figure, number and programme name in the
  live answer against the rows it used; W2 caught a transposed form name that way, invisible to the
  token assertion (item 5). **`regenerate_artifacts.sh` must cover every generated file including
  docs** — a CI freshness check and its regeneration step are one change, not two (item 6). **The
  number of gate arms is DERIVED** — eleven areas could not fit one control, so W2 ran three; and the
  big control is again the arm that misses proactivity, now measured twice (item 7). **Seven
  assertions fired on correct answers in one gate** — the eleventh phrasing-vs-behaviour instance and
  the largest batch; two new shapes, a `must_not` matching the answer's own refusal and a lookahead
  that excluded the right sentence. Treat a gate read with zero assertion fixes as evidence the read
  was shallow (item 8). **A multi-value crosswalk field needs a served READING rule, not just the
  values** — `oh_athome_region: A|B` made both arms confidently pin one branch (item 9). **The
  population-scope check belongs in VERIFICATION**, not in the budget conversation at merge time
  (item 10). Plus agent hygiene (an orphaned shell loop outlived its agent by 12 hours, item 11) and
  an honest gap: **W1 wrote no dossiers and neither wave tracked per-activity hours**, so E2's
  capacity model has timings for the six W0 areas only — the dossier is now a DoD deliverable the
  close-out fails without (item 12).
- **v1.15 (2026-09-14)** — **W1's measured method findings — Ottawa, Durham, Waterloo, London and
  Niagara, five areas onboarded in one wave, 769 verified rows shipped and live — one versioned edit**
  (full record, every item with its measurement, in `notes/w1_runbook_items.md`, 139 items; that file's
  numbering is per-append, so this entry is the canonical consolidation). The load-bearing ones:
  **(a) Verification is editing, not triage** (items 53, 132; the blockquote above). 895 verdicts: 98.5%
  moved, zero refuted as non-existent. A verifier briefed to sort ship-from-reject marks 17 of 17
  "confirmed" and loses every correction; the "what moved" line is the load-bearing field. Spine-first
  subsetting (never cut corrections, interactions, absences or intake routing; cut leaf providers by
  weakest confidence) raised completion:rejection from 7.9:1 to 17–41:1 by filtering out rows that were
  never candidates before paying six-test rates on them.
  **(b) A correction that exists only in store-only `notes` does not exist** (item 139 rule 4; W1's
  gate). Scenario 72 failed in BOTH arms because the taxi-plate-queue refutation lived in a field the
  renderer never serves. **The authoring brief must state the served shape** — which fields render,
  which are capped, at what length — and a wrong-door refutation goes in the served summary, FIRST.
  **(c) A truncation cap is a guard, never a serving shape** (items 137, 139). `COMPACT_TRUNCATE_LOCAL`
  cut 293 W1 local summaries at 400 chars, 292 mid-sentence, ~41K verified tokens gone; the slice-size
  projector measured THROUGH the cut and called the areas fitting. Caps now sit above every live
  maximum. **Size and loss are one measurement** — any instrument that measures the served artifact
  reports what the renderer removed to produce it.
  **(d) The slice ceiling is a batch constant, re-justified by the next batch — and the number that
  binds is PREFIX HEADROOM** (item 137; §4A). Raised three times (60/80K → 90/120K → 120/145K →
  120/155K), each because verified rows would otherwise be held back; retrieval was measured twice as
  costing MORE, and more rows do not change that arithmetic. Project slice size in ROWS through the
  renderer, not tokens-per-row: W1's per-row cost landed inside projection (665–778 vs 720) and the
  overrun was entirely the count, from composite finder blocks splitting into several real rows.
  **(e) A block is a property of the CLIENT, not the host — vary the client before writing any absence**
  (items 3, 27, 30, 41, 87, 92, 129, 133). Measured in five directions in one wave: `octranspo.com`
  403s a browser and serves curl; `ajax.ca` filters on UA and would have cost its whole municipal layer;
  `ottawa.ca` is Imperva-fronted and 200s a challenge body at every header level (only `r.jina.ai`
  clears it); several charities return EMPTY BODIES over HTTP/2+brotli and yield only on HTTP/1.1; and
  **a curl that sets `Accept-Encoding: br` by hand gets a zero-byte 200 from live hosts** — that one
  manufactured false findings on eighteen agencies across three areas. The rotation: plain curl → full
  browser headers → `--http1.1` → `r.jina.ai` → a real browser, in host-specific order, recording which
  worked. Retry is not a diagnostic (fifteen retries on a UA-gated host look like diligence).
  **(f) The blocked-200 class is a standing class, not a list of hosts — fifteen-plus variants**
  (items 2, 8, 13, 46, 84, 111, 127). The dangerous new ones: a **parked domain for sale** serving clean
  content (`viamonde.ca`; reach org domains from a third-party link, never a guess); the **nav-only
  partial render** that clears a byte floor AND a block-string check (55% client failure rate on one
  municipal CMS — an absence from one fetch is a coin flip); a **fake `sitemap.xml`** under a 200 on
  the very host whose other variants tell you to fall back to the sitemap; a Cloudflare interstitial
  rendered by the proxy as **tidy markdown**; and a soft-404 at a fixed byte count (9,913 on
  `niagararegion.ca` — measure the fingerprint once per host). **Verify by the presence of the content
  you came for, never by size and never by the absence of a block marker.**
  **(g) Text extraction reads HTML COMMENTS; a browser DOM cannot** (item 26 — three stale "closed"
  banners in one wave, all disabled code, one of which I reported upward as real). A fact that appears
  ONLY in extracted text is a candidate for commented-out dead code; a fact that appears only in a
  browser is behind JS. Both directions. Companion: a fake-200 host poisons the Wayback CDX status
  column — diff capture LENGTHS.
  **(h) Read the POLICY and the APPLICATION FORM, not only the page — a required leg for every
  fee-assistance, subsidy or deferral programme** (items 29, 38, 50, 64, 74, 100). Whitby's MS-410 grants
  100% on ODSP receipt alone while the page shows an income table; London's Ontario Renovates form
  narrows "disability" to PHYSICAL and EXEMPTS THE RDSP from the asset ceiling — on no web page;
  Niagara's tax-deferral by-law admits a *pending* ODSP application and calls the whole balance due if
  it is rejected. Third-party administration of someone else's money carries a fee published nowhere
  the family looks (8% and 10% on Passport). Where surfaces disagree, ship the binding rule and say the
  page misleads; where one publisher contradicts itself, carry the SAFEST reading and record the
  disagreement so the next refresh does not "fix" it back. And **"accepted as proof of income" is not
  "qualifies on receipt"** — establish which, per programme, and quote the clause.
  **(i) An absence carries the grain it was established at, and the grid must not promote it** (items
  82, 99, 107). Three faces of one rule: a municipal "no" is not an area "no"; an organisation's own
  "no" is not a place's "no" (Lacrossing Barriers runs at a host its operator does not list — the
  own-site leg is necessary and not sufficient); and **a municipal-grain cell for a service with no
  municipal grain manufactures a false absence** at exactly the towns with the fewest services
  (residential DD placement is county-grain and vacancy-matched). Establish that the service HAS a
  municipal grain before filling a municipal cell.
  **(j) "We carry this body" is not "we carry what it does"** (items 83, 112, 89, 14). Abilities Centre
  was in the pool the whole sweep; its free full-day summer programme for disabled youth was not.
  When a candidate is an organisation, enumerate its PROGRAMME LIST; when a body has several sites,
  the service list is PER SITE (TVCC's Strathroy site runs tykeTALK and not autism services); a
  two-region NAME is a claim about the organisation, not any stream it runs (CMHA Waterloo Wellington
  serves no Waterloo children); and check a carried body's CATCHMENT, not only its existence.
  **(k) Corroboration is by BACKEND, not hostname — and a skin is one witness but not one enumeration**
  (items 18, 52, 56, 61, 79, 117). Four 211 hostnames share one dataset (identical 8-digit ids), so
  "two-index corroboration" was one witness twice — and the register claimed it. But skins serve
  different SUBSETS, so one skin does not cover the dataset either. A detail endpoint is not
  portal-scoped: a `durham-…?id=` URL is no evidence the record serves Durham. A cap is a property of
  the DEPLOYMENT (three 211 skins, three caps). And **establish an index's FAMILY before applying a
  family-level decision to it** — `familyinfo.ca` is healthline, not 211.
  **(l) ⛔ The 211 family is not a discovery instrument** (item 78; owner 2026-08-21; memory
  `source-compliance-211`). No automated enumeration, ever, and no hunting for an unprotected endpoint.
  The cost is stated per area rather than absorbed: discovery BY NEED, measured at 37–76% of records
  keyword-blind. The replacements have their own gaps — the healthline family (enumerate its REGION
  parameter; split on `rptRegionalServices` vs `rptOtherServices`; `alphaListing.aspx` is uncapped),
  three provincial registers (below), Ontario Health Team directories (57 province-wide, one swept),
  `parasportontario.ca`, and the provider-own-site leg.
  **(m) A register's absence under the name you expect is not the register's absence** (items 35, 49,
  51, 63). `dsontario.ca/funded-services` enumerates MCCSS-funded agencies BY COUNTY; the Public
  Accounts "Detailed Schedule of Payments" names recipients with dollar amounts (an Ottawa agency
  taking $17.6M with zero mentions across 396 candidates) — but it proves operation in a fiscal year
  one to two years old, **never currency** (Craigwood: funded 2023-24, closed December 2024); the ADP
  authorizer register exists for exactly one device class. Every one is a seed set, not a census.
  **(n) Council business is the modality that sees what changes — enumerate it, never search it**
  (items 72, 75, 86, 105). eSCRIBE's `GetSearchData.asmx` + `PastMeetings` enumerates any Ontario
  municipality's agenda packages free; its GET search returns a convincing `iTotalRecords:0` and its
  multi-word search OR-matches the whole corpus. Enumerate → download → grep found a transit contract
  extended by a year, a Sunday-service expansion nobody was hunting, and **a 30 August
  re-certification deadline that removes a family's transit, announced in committee minutes and on
  no transit surface.** Plus four zero-cost REST endpoints behind JS-only municipal searches
  (`/svc/`, `/api/`, `ajax-*.php`, `admin-ajax.php`), and **`wp/v2/types` before `wp/v2/pages`** — a
  pages-only dump is a confident count of the wrong set.
  **(o) A well-formed empty answer is the hardest absence to doubt, and four mechanisms manufacture one
  on demand** (items 55, 69, 75, 102). A live CIOC shell over an emptied database; an AJAX endpoint
  returning "No Resources Found" on a missing parameter; a JS-shell site search returning
  byte-identical bodies for six unrelated queries; a proxy that degrades mid-session. **Run two
  unrelated queries and diff the bodies; re-fetch a page you already read before recording any
  absence late in a run; verify by finding something you KNOW is there before believing you found
  nothing** — including from your own tooling.
  **(p) Convergence is a counting claim; a pass may not certify itself dry** (items 120, 121, 125,
  126, 119). Ottawa's pass 3 read as dry because the register append had silently dropped 42 of 55
  blocks; four areas had no register at all. The ingest step lost finished work TWELVE ways, every
  one a PROXY (heading depth, a label, a leading id, a meta word) for the real test the code already
  had. Rules: read convergence off the register's growth curve, never a pass's own report; **an
  extractor is an instrument and is calibrated in BOTH directions** against grep-confirmed present and
  absent fixtures; **finders run the ingest tool against their own output before reporting**; the
  tool prints any file with 3+ candidate-shaped blocks that contributed no row; and **a consolidation
  is an incremental, committed operation** — write the count first, then reconcile to it.
  **(q) Multi-agent hygiene, four violations in one wave, none by the agent that suffered them**
  (items 23, 97, 118, 135). A DIRECTORY path in `git add` is `-A` scoped to that directory, and I did it
  twice; the sharper rule: **while agents are writing, commit nothing in their output directory at
  all.** Give each agent its scratch directory and browser tab IN THE PROMPT rather than instructing it
  to invent one. A sub-agent's finding is a CANDIDATE and the parent is its first verifier. A hostname
  in a brief is a hypothesis (`niagarahealthline.ca` is NXDOMAIN; I wrote it). An instrument measured
  once is a hypothesis and the brief says WHERE it was measured.
  **(r) The geography spine admits a First Nation by declaration, never by lookup** (item 138; owner
  2026-09-14). Three London-area Nations administer their own Ontario Works; a row with
  `municipality_type=first_nation` is admitted only if named in `validate_data.SPINE_EXEMPTIONS` with a
  reason, carries a `cmsm` naming the Nation's own office, and has a cmsm-tagged local row serving it.
  The area lead-in pulls them out of "the lower-tier municipalities of the County". Ontario has 133;
  add one per wave as its own office is VERIFIED — never because a name appears in a catchment.
  **(s) Structural facts that are not derivable and must be sourced per area** (items 4, 5, 10, 11, 17,
  1, 9, 16, 15, 7): the DESIGNATION and the COUNTER are different facts (London holds the CMSM
  designation; Middlesex County runs the OW counter); the tier split runs in both directions (the
  County runs transit here); French school boards are NOT Viamonde/MonAvenir east of the GTA; a CTC
  does not follow the DSO/home-care boundary; the Passport agency is not derivable from the DSO
  region and may sit outside the area; the home-care postal router needs a FULL six-character code
  from a page you loaded, is suffix-sensitive, has table errors, and answers silence as "unknown code"
  — triangulate it against the region's office list and the healthline's sub-region names; an
  `everyday_names` entry is checked against the SPINE (Fort Erie's "Thunder Bay" neighbourhood would
  have routed a city of 108,000 to Niagara); and an incorporation date before the Baldwin Act (1849)
  is evidence AGAINST municipal incorporation.
  **(t) The gate, read the W1 way** (§4A, Phase G). When the suite's attached areas cannot fit one
  control under the window, split by AREA — every scenario in exactly one gate — and re-derive the
  split at MEASURED sizes (W1's five new areas came in at 594K against a 310K projection, and the
  planned split did not fit). Five of gate B's seven raw regressions were assertions firing on
  correct answers (71's `must_not` matched the denial for the second time since R1; acronym dots ended
  a regex window; a markdown link split a name from its acronym). **The 834K control MISSED the
  guide-dog proactivity canary that the sharded arm caught** — more context was not more proactivity;
  read the canaries by hand. Every scenario from id 72 ships a FAIL probe and, where it has a
  `must_not`, a correct-refusal control (`test_grounding_assertion_negatives.py`).
- **v1.14 (2026-08-20)** — **the W0 Part 2 resume wave's measured method findings — Hamilton, Peel,
  York and County of Simcoe — one versioned edit** (full record, with every item and its measurement,
  in `notes/w0p2b_runbook_items.md`; that file's numbering is per-append, so this entry is the
  canonical consolidation). The load-bearing ones:
  **(a) A fetch is verified by its BODY, never by its status.** The blocked-200 class now has four
  measured variants: a jina/proxy 200 carrying only navigation chrome (item 1, vaughan.ca — a real
  browser got 40,858 chars from the same URL), a jina 200 carrying a **Cloudflare interstitial**
  that reads like a successful read (item 20-region, midlandlibrary.com), a bare 200 with a zero-byte
  body (item 5, mukibaum.com), and a `wp-json` 200 returning raw Divi shortcodes — a successful API
  read carrying no prose (ntpl.ca). Treat every 200 as unverified until its body contains content you
  can quote; `curl --compressed` is now mandatory in the default probe (item 13-region: simcoe.ca
  returns raw gzip without it and the binary reads exactly like a block).
  **(b) Registries settle liveness; domain probes don't** (item 5, Toronto V2 — five "dead org" calls
  refuted via Wayback CDX, CRA/CanadaHelps and healthline records; the one true death was
  registry-dated). And a dissolution may be a **merger with a live successor** (item 11).
  **(c) Enumerate registers; never grep them by geography** (item 19, York: an O. Reg. 398/93
  place-name scan found no York agency, the critic's full 216-item enumeration found three — one with
  no scoping clause at all). Simcoe's FLSA remake reproduced the shape.
  **(d) A taxonomy NULL is not an absence until the sister index's same node is checked** (item 40,
  York: 211central's disability-transportation node returns zero York records while centralhealthline
  returns six — and 211central *holds* two of them, untagged). Taxonomy-first (v1.13 item 2) still
  stands; one index is not the network. Related: **healthline listing pages render TWO alphabetical
  runs under one heading and the restart IS the region boundary** (item 41 — reading them as one list
  turned 6 in-York records into 27).
  **(e) ⚠ A CORRECTION MUST QUOTE BOTH SIDES — the source's claim AND the carried row's current
  value** (item 22, the wave's headline finding: `data/programs.csv` was on disk the whole Hamilton
  sweep, the orchestrator characterised rows from one-line inventory summaries instead, and the critic
  **refuted 6 of 15** recorded corrections. One pointed the *opposite* way to the truth). A correction
  is a claim about a difference, and a difference cannot be evidenced from one side.
  **(f) Timestamp the diff — any negative disk claim older than the last commit is unverified**
  (item 42, four instances in one day across four agents; `git log --oneline -- <path>` is the
  one-line guard). Its fourth instance is the operative one: the rule is hardest to remember **when
  the finding feels important**, which is exactly when it does the most damage.
  **(g) The early-write rule is UNCONDITIONAL and propagates to every level of the tree** (item 39:
  a finder briefed its sub-agent "return findings in your final message"; both hand-off SendMessages
  then failed because the parent had completed, and only the coordinator's overriding early-write
  instruction saved 24 verdicts). A parent's output-hygiene preference never overrides it. Alongside
  it: **agents commit NAMED PATHS, never `git add -A`, in a shared tree** (item 44 — control-arm
  artifacts were swept into an unrelated agent's `-A` commit and the deploy published old bytes over
  new data), and **helper files are namespaced per agent, never bare `/tmp`** (item 9 — a sibling's
  stale file made an extractor print a 211 record as the requested page).
  **(h) The critic AUDITS THE LOOP'S OWN WORK, not only the world** (item 23-region, Simcoe: at the
  third loop the error rate moved from the landscape to the *artefacts* — a ratified condition whose
  paste never happened, an adjudication that closed an axis its own evidence left open, a merge
  directive with two ids transposed, three finder-dispositioned notes silently promoted to SHIP. The
  critic caught all four, but only because it was told to). **Every adjudication that imposes a
  condition names the file and field the condition lands in, and the next loop's first act is to
  verify it landed.**
  **(i) The category axes are a SHARED, ACCUMULATING checklist across areas**, not a per-area
  brainstorm — the current standing list is carried in Phase B2. Its hardest member is the
  **stigmatised class** (item 34, Peel: eleven live sexuality/relationships/abuse-prevention
  programmes, none in any of the four indexes the sweep used — a fully-executed 15-vocabulary ×
  3-index absence check would have returned a confident, wrong absence). Indexes structurally
  under-recall these; an own-site read of the obvious provider set is a required leg.
  **(j) The absence bar rises again.** Name the **GRAIN** of every absence (item 19-region, Simcoe,
  twice: three complete transit fare tables settled a claim "for the service area" where the area runs
  **eight** systems; healthline enumerations settled "Simcoe County" where three municipalities sit in
  the **Central** health region). **A universal service is not an absence** (item 21, Vaughan clears
  every residential windrow free). **Every bounded absence needs an own-site leg over its
  named-and-checked list** (item 36, four Peel providers; the area's epitaph: every absence asserted
  in it was eventually refuted — five times). **A provider registry is not currency evidence** (item
  33 — STRONG for existence and catchment, WEAK for currency; currency needs a first-party dated
  artifact), and **a carried agency's own LIVE page can be the stale source** (item 31 — Surrey Place
  and Empower Simcoe both route families to respiteservices.com, dead since 2025-04-01; the page
  loads fine, the ROUTE on it is dead).
  **(k) The 37% measurement.** A keyword-driven index sweep is structurally blind to about a third of
  relevant records — **measured at 37%** on a complete Hamilton Red Book enumeration: 153 of 1,563
  records carry a disability hook in their eligibility prose and **56 of those 153 have no disability
  keyword** in name, AIRS classification or target-population tag (item 38). Read the eligibility
  field on every record in a full enumeration. Its siblings: the hook may exist **only in the funder's
  registry record**, never on the operator's own site (item 17), and keyword enumeration truncates at
  the **service-line** level as well as the agency level (item 25).
  **(l) Candidate-register hygiene.** `cand_id`s are **append-only and frozen before anything cites
  them** (item 37, Peel: positional ids re-pointed 274→288 mid-critique and every by-id citation in
  critic 1's report dangles). **A sweep that PULLS an enumeration must CONSUME it** (item 35: Kerry's
  Place has 46 Peel-tagged programmes, the register held 3). And **report NO-ELIGIBILITY-PROSE by KIND
  and DISPOSITION, never as one number** (item 43, Simcoe: 14 flagged records decomposed to 5
  corrections, 3 routing bodies, 2 income-only rows that ship *because* they have no disability gate,
  2 verification threads, and absences, which have no prose by definition).
  **(m) Catchment fixes are per-row verdicts, never a sweep** (item 32, Simcoe: 17 of ~22 rows omit
  the separated cities, but FIVE are genuinely sub-county and a blanket "add Barrie/Orillia" would
  corrupt them — including two specialized-transit rows where the wrong catchment books a family a
  ride that will not come). Its mirror is the **onboarding step this wave added**: before authoring
  any org, check `data/` for **"do we already carry this body under another area?"** (item 6, measured
  at ~18% of one provider sample — Karis scoped Hamilton-only while serving 11 in-scope areas; Bob
  Rumball scoped Milton while the main campus is North York — and repeated after).
  **(n) Cheap routes that beat expensive ones.** WordPress `wp-json` REST beats site search and costs
  no WebSearch budget (item 10), and a WAF that 403s the shell is beaten by the site's **own
  `wp-json` called SAME-ORIGIN from inside a browser** (item 12-region, empowersimcoe.ca) — order:
  curl `wp-json` → browser same-origin `wp-json` → browser DOM `textContent`. Same-origin `fetch()`
  from one loaded page pulls **four pages per tool call with accordion content included** (item 29).
  **Probe a normal User-Agent before assigning a browser** (item 23: hamilton.ca blocks on
  User-Agent, not JS — `curl -A "<desktop Chrome UA>"` returns full Drupal HTML including accordion
  bodies, after ~50 browser tool calls had been spent). **Ontario publishes ADP VENDOR registries as
  open data** (item 15, data.ontario.ca CKAN, 13 CSVs, ~4,900 rows) — a standing source for every
  area's provincial-programme → local-delivery-agent modality. **Check for OPEN DATA before
  establishing an index's cap** (item 24: Hamilton's whole `community_info_211` question was answered
  by the HPL Red Book's ArcGIS FeatureServer — but an export can be a SUBSET of the live index, so an
  absence measured only against an export is not a verified absence).
  Also folded in without their own inline home: collapsed accordions live in `textContent`, not
  `innerText` (2); community-index caps are per-instance and sometimes absent entirely (3); the
  specialist directory is not a superset of the general one (4); eScribe agendas index attachments by
  `DocumentId` (7); recreation-desk programmes never reach council agendas (8); SPA props can be
  URL-decoded locally (13); a local paper's search box may be network-wide (14); a coverage-grid
  `expected_tier` is a hypothesis, not an answer, and two finders can reach opposite dispositions and
  both be right (15-region); a refused sub-agent spawn is "unswept", not "swept and empty", and must
  be a mandatory hunt-record line (16-region); healthline host repoint `northsimcoemuskokahealthline.ca`
  → `nsmhealthline.ca` (16); MyCommunityHub's REST API paginates only by `pageNumber` (18); a
  cross-area fact recalled from memory must be re-scoped against the crosswalk before use (20);
  a page read is not a page harvested — extraction misses are their own failure class (17-region);
  curated indexes lag reality **in both directions**, resurrecting dead bodies and hiding live ones
  (18-region); an accessibility-page-only sweep scores real services empty (21-region), and a
  municipality's accessibility index may be genuinely EMPTY — a finding, not a failed search (27);
  **institutions are provider surfaces** (22-region: a base, a school board, a college and a local
  charity each ran services for our population and none appears in any index as a provider); cross-check
  a source against ITSELF before shipping a figure (26); freeze the pool before invoking the critic
  (28); a French-language *referral notice* reads to a keyword sweep exactly like a French-language
  *service* claim — designation is a legal status, check the regulation (York); and the cost note
  that Hamilton's ~29% of the E0c baseline is the wave's first clean **efficiency** measurement,
  where Toronto's ~29% was partly a search ceiling and Simcoe's was a delegation cap (30, with 16-region).
- **v1.13 (2026-08-19)** — **the Toronto retro's eleven measured method findings
  (`notes/w0p2_runbook_items.md`), one versioned edit.** The load-bearing ones: (1) the
  v1.11 "CIOC caps at 145" rule was stated too generally — Toronto's index is not CIOC at all
  and its cap is 500; the rule becomes *identify the platform first, then establish ITS cap
  empirically* (a round number repeating across unrelated queries). (2) OR-matched keyword
  enumeration under-recalls invisibly — drive the TAXONOMY for coverage, exact-phrase for
  names, keywords as supplement. (3) The WebSearch 200 ceiling is **per agent-tree, not
  session-wide** — a finder shares its budget with its own sub-agents; "I ran out of search"
  is now a MANDATORY hunt-record line. (4) The municipal modality starts at the municipality's
  own **accessibility/AODA services index** — Toronto's most productive page hangs off the
  corporate AODA tree where a benefits-shaped crawl never goes. (5–6) The title-vs-eligibility
  trap generalises to the URL PATH (three in-scope Toronto programs live under
  `/seniors-services/`) and to the municipality's own disability TAG (Toronto's picker: 41
  programs, its disability filter returns 6). (7) After a site relaunch a 404 means "URL
  moved" until proven otherwise, and every stored URL for that org must be re-verified —
  staging hosts are archives, never source URLs. (8) The PDF recipe: WebFetch writes the real
  file to disk even when it reports corrupted binary — extract locally with `pypdf`. (9) `curl`
  against the Wayback CDX API dates a program's disappearance — added to the verified-absence
  method. (10) Finders write output files EARLY and re-save — a host sleep killed six finders
  and only the one that had written survived intact. (11) A row edit carrying a FUTURE
  effective date is written so it reads true in both windows ("runs until X and is not being
  renewed", never "ended on X"), and the gate's hand read covers every scenario surfacing the
  dated fact.
- **v1.12 (2026-08-17)** — **two Definition-of-Done items, both added because something that
  looked green was not (session W0).** (1) **The candidate pool is committed, not just the
  scorecard.** E0d published "102 adjudicated-shippable finds" and committed its scorecard and
  the E0c half of its pool, but never its own 247 candidates or the four blind judges' verdicts.
  W0 could itemise only ~65 of the ~105 finds the plan promised and reported the rest lost; they
  were recovered only because that session's scratchpad happened to survive on an uncleaned
  machine. A measurement you cannot re-derive is a number, not evidence. (2) **A `row`
  disposition must name a row id that exists in `data/` and classifies into that area.**
  `audit_coverage_symmetry.py` had been taking the word `row` on trust, and nine Halton cells
  were reading green with nothing behind them — HARP among them, recorded as a finding where a
  shipped row belongs. Both are cheap checks against the same failure: coverage that is asserted
  rather than demonstrated.
- **v1.11 (2026-08-13)** — **two silent-failure bugs in Phase B step 0, found by session E0d's critic.**
  Both fail in the direction that *looks like completeness*, which is why they survived E0c. (1) **A CIOC
  keyword search silently caps its result set — measured at 145 records.** Several different queries
  returned exactly 145; alphabetically-late entries vanish with no warning or marker. A capped search is
  **not** an enumeration: when a query returns the cap, split it by community, taxonomy node or narrower
  terms until each slice is under the cap, and say so in the hunt record. (2) **Every web search must
  disambiguate the area name — append `Ontario`.** A bare `"Halton"` collapses onto Halton, Cheshire, and
  it poisons the **news/what-ended sweep** specifically, the one modality where a thin result reads as
  "nothing changed" rather than as a failed search. Many Ontario areas have UK/US namesakes, so this is a
  wave-wide hazard. Also records the easier CIOC parameter route (read them off OpenCIOC's public source).
  **No other part of the method changed** — E0d was a configuration measurement, not a method revision, and
  its cheap-finder result is one sample awaiting a second. Full record: `notes/e0d_results.md`.
- **v1.9 (2026-08-12)** — **what the blind Halton validation changed (session E0c).** Recovery was perfect;
  the *sweep* was not, and four fixes follow from that. (1) **Three modalities added to Phase B** —
  **agency snowball** (organisations list each other; the small ones appear only on a bigger one's resource
  page — the highest-yield modality measured), **provincial programme → local delivery agent** (produced an
  entire layer seven other modalities missed), and **local news + council/staff reports** (the only modality
  that sees what is new, ending or just changed, and the one that resolved whether a programme with a dead
  public page was still running). (2) **The stopping rule now requires two dry passes across the FULL
  modality table** — Halton's seven-modality pass 1 did not converge and pass 2's *new* angles produced whole
  categories, so "two dry passes" of whichever angles you started with proves nothing. (3) **A fetch-only
  "not found" is no longer a verified absence** — a fetch-only agent wrote that a town had no recreation
  subsidy when the programme was sitting in a collapsed JavaScript accordion; an absence must now survive a
  browser check and the disposition must name the method. (4) **Phase B step 0 gains a fetchability toolkit**
  — the `r.jina.ai` scheme rule, CIOC search-parameter recovery, and the search-budget warning that bit six
  of thirteen agents. Also: the critic is now asked for **structural** criticisms, not only rows.
- **v1.8 (2026-08-12)** — **Phase A stops inferring what the province already states (session E0c).** Two new
  crosswalk columns, both required, both checked against the committed MMAH snapshot by `validate_data.py`.
  (1) **`service_area`** — the Service System Manager's area, written down instead of inferred from
  `municipality_type`/`upper_tier`. The inference is correct for the six areas it was written against and
  **misfiles 193 of Ontario's 444 municipalities**; W1 hits it on London/Middlesex. (2) **`designation`** —
  City/Town/Township/Municipality, so the locale matcher emits the one qualified form a place actually has
  instead of inventing all six. Inventing them manufactured 6 of the 26 projected collisions out of nothing,
  including handing a Northumberland township the token "City of Hamilton"; live tokens drop 406 → 288 with
  **zero bare names lost**. Also: Phase A now requires the **area-name aliases** the wave manifest lists per
  area (ten areas are named for a city but serve a county — a Strathroy family writes "Middlesex"), the
  separated-city map is demoted to the case where the city is not a crosswalk row at all, and
  `AMBIGUOUS_TOKEN_RESOLUTIONS` is the declared, one-entry-per-token escape hatch on drop-on-ambiguity.
  **Store-only: core and every slice are byte-identical across the change.**
- **v1.7 (2026-08-12)** — **the method the 41-area sprint actually runs (session E0b).** Four changes, all
  aimed at the same failure: at wave scale, "we looked and found nothing" and "we didn't look" produce the
  identical output. (1) **Phase B gets a STOPPING RULE** — finder passes run per modality, each blind to the
  others, and continue until **two consecutive passes surface zero new candidates**; the convergence curve is
  recorded. A flat curve from pass 1 means the sweep was too narrow, not that the area is empty. (2)
  **Phase B2 — the adversarial critic** becomes its own phase with its own exit condition: a *fresh* agent on
  the frontier model, different search angles, **scored solely on holes found**, which must document where it
  hunted (an empty report after a genuine hunt is evidence; a lazy one is not). (3) **Phase C2 — the coverage
  grid**: 28 cells derived from the six built areas, every one dispositioned as a row or a **verified absence
  with a source and a date**, enforced by `scripts/audit_coverage_symmetry.py --strict`. (4) **Phase G's
  control arm is now `--context-mode wave`** — core plus the areas under test — because the full-corpus
  control does not survive to 47 areas. Every area also ships an **evidence dossier**
  (`notes/evidence_dossier_template.md`); its timings are what E2's refresh capacity model is built from, so
  they are a deliverable, not a nicety.
- **v1.6 (2026-08-11)** — **the Ontario-expansion architecture change (session E0).** Three §4A rewrites, all
  measured, none argued. (1) **A local resource serving several covered areas now renders into EACH of their
  slices** instead of being promoted to core — Phase B's "know what extending costs" warning inverts, because
  extending a shared DSO/CTC/Passport body is now cheap and touches only the areas it serves. Under the old
  rule, 47 areas would have put Ontario's whole regional tier in the block every user reads (projected
  278K–334K tokens against a ~300K trigger). (2) **A local row add/remove to an ALREADY-COVERED area is now
  slice-only** — the three derived-count sites left core, so its gate narrows structurally, like a field edit.
  Onboarding a NEW area still rewrites core (the area list cannot leave — a family with no slice has only that
  enumeration to answer "do you cover Ottawa?") and still needs a full gate. (3) **Size warns became absolute
  real-token budgets** — core warn 280K / fail 300K, slice warn 45K / fail 50K *(the slice band was later
  raised to 60K/80K in W0 — §4A point 3 is current)* — because the old
  share-of-corpus ratios go blind exactly at scale: at 47 areas an 8%-of-compact slice warn sits near 94K, so
  a slice could pass its architecture trigger in silence. Report core tokens and the deepest slice in
  every wave's tracker row.
- **v1.5 (2026-08-11)** — **sharding fast-follow.** The sharded context shipped live 2026-08-11
  (`notes/retrieval_design.md` §10) and its classification rules are enforced by the pre-commit hook + CI, so
  this runbook was rewritten to match the terrain: new **§4A** carries the **gate-scope rule** — gate size is
  decided by **row count and jurisdiction, not workflow** (field edit on a local row narrows structurally; a
  local row add, any fed/prov change, or a reclassifying edit is a core rewrite and a full gate) — plus the
  seconds-long core-diff check that settles it and the **attribution protocol** for reading any gate. Four
  hazards that now **block a commit** are folded into their phases: `municipality_type`/`upper_tier` and the
  hand-maintained separated-city map (A), **one service area per local program** (C), **cross-area
  interactions** and the two allowlists (D), and the regenerate/commit surface incl. the new slice file (F).
  One genuinely new hazard is documented for the first time: **a new area can silently break an existing
  area's locale routing** by colliding on a name, so Phase F now requires reading the matcher
  **exclusion-list diff** (A step 6, F step 3). Also: golden scenarios carry an `area` and new spellings become
  locale fixtures (G); the compact-survival caveat is half-retired (the locale bridge is now derived per slice);
  the province stub records that the area model is Ontario-specific and must be generalised first.
- **v1.4 (2026-06-26)** — added the **County of Simcoe worked example** (§6) after onboarding Simcoe as the
  6th area (the **first two-tier COUNTY**, and the largest: 16 lower-tier municipalities). Three reusable
  lessons: (1) **a shared DSO region can still split the Passport agency by sub-area** — Simcoe is DSO Central
  East (operated by YSSN, shared with York) yet its Passport agency is **Catulpa**, not YSSN; verify the Passport
  agency per sub-area even when the DSO region is reused (so DSO/CTC reuse ≠ Passport reuse). (2) **the home-care
  boundary can split a county** — 13 Simcoe municipalities are Ontario Health atHome North Simcoe Muskoka but the
  3 southernmost (Bradford West Gwillimbury, New Tecumseth, Adjala-Tosorontio) are *Central*; when the OH atHome
  postal-code lookup is blocked, resolve the split from a **home-care provider's service-area record** (SE Health's
  "Simcoe County except …" enumeration nailed it). (3) **parallel research agents scale the per-municipality sweep**
  — a regional-programs + provider-landscape + two geography agents (north/south) fan-out kept a 16-municipality
  build thorough without 16 serial passes. Also: townofbwg.com 404s robot fetches (mid-migration), empowersimcoe.ca
  403s WebFetch — recorded for the refresh path.
- **v1.3 (2026-06-15)** — added the **York worked example** (§6) after onboarding York as the 5th area
  (the most-regional two-tier region). Two reusable lessons captured there: (1) a region can pull
  *recreation* up to the regional tier too (York PLAY), not just transit — verify the rec tier, not
  only the transit tier; (2) a local program can **invert** a known interaction — York's TAP fare
  subsidy *excludes* OW/ODSP transit recipients where Peel/Halton *auto-qualify* them; with no
  mutual-exclusion interaction `kind`, carry such facts in compact-surviving program text (honesty
  over coverage). Also: yssn.ca / vaughan.ca / ctnsy.ca WAF-block robots — recorded for the refresh path.
- **v1.2 (2026-06-03)** — added principle **§2.12 (disability-relevance scope — not a poverty directory)** and a disability-relevance scope gate as the first step of Phase C, after the Toronto pass trimmed three generic low-income emergency funds (Rent Bank, Energy Fund, Hardship Fund) that had no disability hook. (memory `disability-relevance-inclusion-rule`.)
- **v1.1 (2026-06-03)** — validation-by-use revision after onboarding **Peel** (the first
  two-tier region). Changes, all from lessons that slowed or could have misled the Peel run:
  (1) Phase A now specifies **two-tier modeling** — one crosswalk row *per lower-tier
  municipality*, not one per region; (2) the region/city service split is a **default, not a
  law** — verify which body delivers each service (Peel pulls specialized transit + the fare
  subsidy *up* to the region); (3) service geographies can **subdivide between lower-tier
  cities** of the same region (Peel's home-care boundary splits Mississauga from
  Brampton/Caledon); (4) new **alias-resolution convention** (§2.10) — aliases live in the
  crosswalk only; (5) new principle (§2.11) — **regional bodies span multiple units; reuse,
  don't re-author** (DSO/CTC/Passport agency); (6) Phase B gains an up-front **access-method
  probe** + the href-extraction technique; (7) Appendix A gains a **compact-survival** caveat
  — behavioral requirements must reach the runtime context, not live only in `notes`; (8) §6
  template gains a two-tier per-city block, and **Peel is added as a second worked example**.
- **v0.1 (2026-06-02)** — first draft (Hamilton worked example; single-tier).

**How to read this document.** It is deliberately split so it survives change:
- **§2–§5 are the invariant method** — the steps, principles, and Definition of Done. They are written in *logical* terms (entities, records, joins) and name no file. They do not change run-to-run.
- **§6 is the per-jurisdiction parameter block** — the *only* thing that changes when you onboard a new area. Fill one out per jurisdiction; Hamilton is the worked example.
- **Appendix A is the storage binding** — the *only* place that names the current storage (the 8 CSVs in `data/`). It maps each logical operation in §4 to today's mechanism. **If storage migrates (CSV → DB), you rewrite Appendix A and nothing else.**

> Design constraints this structure enforces (do not collapse them): (1) invariant method is separated from per-jurisdiction parameters; (2) storage mechanics are quarantined to Appendix A. See memory `landscape-onboarding-runbook-plan`.

---

## 1. When to use this runbook

Three triggers. **This version fully specifies the first; the other two are stubs to be filled when first exercised** (decision 2026-06-02).

| Trigger | Status in v0.1 | What changes |
|---|---|---|
| **New local area** (a municipality/region added to the `local` tier) | **Fully specified** (§2–§6) | A new geography entry + that area's local programs and providers. The federal/provincial tiers are untouched. |
| **New province** | **Stub** (§7) | The whole provincial tier changes, plus the federal tier's province-specific interactions. Larger; not yet exercised. |
| **Refresh** (periodic re-verification of existing records) | **Fully specified** (§8) — *filled 2026-10-01, session E2* | No new entities; re-verify existing rows against source and update `last_verified_date`. Carries the prioritization rule (**core first**), per-field cadence, the event-trigger register, gate consequence, the capacity model, and the scheduled cycle. Tied to the freshness commitment. |

**As of 2026-10-01 the onboarding arc is finished — 12 of 12 Ontario areas live — so §8 is now the
path this runbook is actually walked for.** §4 remains fully specified and is what any re-entry into
the 35 uncovered areas would use. §7 (new province) is still a stub and is not scheduled. All three
paths inherit §2 (principles), §5 (Definition of Done) and Appendix A unchanged; only their *step
sequence* differs.

---

## 2. Principles (invariants that govern every run)

These hold regardless of jurisdiction or trigger.

1. **Reliability over polish.** Ship a *smaller, trustworthy* set rather than comprehensive-but-flaky. A family that clicks a citation and lands on a dead page loses trust the whole tier depends on. (memory `reliability-over-polish`.)
2. **Model to full depth — to the extent it exists in reality.** Every included entity gets full relational depth (requirements, evidence, dependency joins, interactions, verified URLs) *as far as that depth is real*. Thin-where-genuinely-thin is fine; skipped-for-expedience is not. (memory `model-programs-full-depth`.)
3. **Single source of truth.** The logical entities have exactly one authored home (see Appendix A). Rendered/derived artifacts are compiled from it, never hand-edited in parallel. (memory `feedback-clean-eval-loop`.)
4. **Order: research → strategy → sign-off → populate.** Do not author records before the owner has signed off on the strategy for that area. Once signed off, execution is the goal — proceed in the same pass.
5. **Honesty over coverage in classification.** Don't fake program-shaped fields for non-programs (or vice versa). Each entity type stays in its own home. (the program-vs-provider test, §4 Phase C.)
6. **Same model both sides.** Any validation run uses the project default model, used identically for internal grading and external demo, so feedback isn't confounded. Current default: **`claude-sonnet-5`, thinking OFF, max_tokens 16000** (memory `model-and-runtime-config` — the canonical record; live 2026-08-10, superseding `claude-opus-4-8`). Always set `thinking` explicitly: omitting it means OFF on Opus 4.8 but ADAPTIVE on Sonnet 5.
7. **Ontario vocabulary discipline.** Say "landscape," not "cobble." Resolve a user's self-described place to its service region transparently (a user in Mississauga is told "Peel region, which Mississauga is part of"), never silently.
8. **Verify in-browser where the source blocks robots.** Several authoritative sources (canada.ca, hamilton.ca) block `curl`/WebFetch (403/WAF) or render via JS. Use the Chrome MCP for those, read-only. (memory `chrome-mcp-for-canada-ca`, `chrome-mcp-usage-patterns`.)
9. **Population bounds are fixed.** Care Receiver lives in Ontario, age ≤ 65, severe lifelong developmental disability. An entity that doesn't serve this population doesn't ship. (memory `v1-population-bounds`, `v1-ontario-only-scope`.)
10. **Alias resolution lives in the crosswalk, not in program rows.** Former-municipality / neighbourhood aliases are recorded **once**, in the crosswalk row's `former_municipalities`. A program's locale filter (`serves_municipalities`) carries only the **canonical municipality name(s)**. Resolution is **alias → city → region**: recognise the alias via the crosswalk, then match the canonical city against `serves_municipalities`. Do **not** stuff aliases into every program row — it doesn't scale past a single-city area and blurs which municipality owns a program. (Confirmed against Hamilton, which already follows this; formalised after Peel, where 3 cities made the anti-pattern obvious.)
11. **Regional bodies span multiple local units — reuse, don't re-author.** A single DSO region, Children's Treatment Centre, or Passport agency often serves several of our local units (e.g. DSO Central West, ErinoakKids, and the CWSDS Passport agency all serve **both Peel and Halton**). When the next unit in the same region is onboarded, **extend the existing row's `serves_municipalities`** rather than creating a duplicate provider. Flag such spanning rows in their `notes` at authoring time so the reuse is obvious to the next run.
12. **Disability-relevance scope — not a poverty directory.** Only include a program/provider that is **disability-specific or clearly disability-relevant** to a person with a severe lifelong developmental disability or their caregiver. *Income-based ≠ out of scope* — a program with no disability gate stays if it has a real disability hook (transit for a non-driver, the affordability lever for adapted recreation, accessible-unit housing, supported independent living, OW/ODSP-gating, or a documented high-need area like DD dental access). But a **generic low-income program with no disability hook does not ship as a row** (e.g. a rent bank/hardship fund any low-income renter uses that excludes ODSP). If it matters only for *routing* the household correctly, keep that as **interaction knowledge**, not a program row. (memory `disability-relevance-inclusion-rule`; added after the Toronto pass trimmed three generic emergency funds.)
13. **The served shape is part of the brief, and a fact that is not in a served field does not exist (v1.15).** The
    renderer serves some fields, caps some, and never serves `notes`. An author who does not know that writes a
    wrong-door refutation into `notes` (W1's scenario 72 failed in both gate arms this way) or a 1,000-character
    summary that is cut at 400 (293 W1 local rows, 292 mid-sentence). Every authoring brief states which fields
    render and at what cap; every correction a family could be misdirected without goes in the served summary
    FIRST; and a truncation cap is a guard set above the live maximum, never a serving shape. (memory
    `ingest-shape-blindness`, thirteenth way.)
14. **Verification is editing, not triage (v1.15).** Measured over 895 verdicts: 98.5% of rows moved, zero were
    refuted as non-existent. Brief and budget a verifier as an editor whose load-bearing output is *what moved*,
    with `SHIP-WITH-CORRECTION` as the expected verdict. A verifier briefed to sort ship-from-reject confirms
    everything and loses every correction. (memory `verification-is-editing`.)

---

## 3. Roles & tools

- **Researcher (read-only sweeps):** gathers and verifies entities against source. Tools: Chrome MCP for WAF/JS-gated sites; direct fetch where allowed; government directories / federation member lists for corroboration.
- **Author (populates records):** writes the logical records per §4 once the strategy is signed off. Only the author touches the source-of-truth store (Appendix A).
- **Owner (sign-off + gated validation):** approves the per-area strategy before population, and is the *only* trigger for a full validation run (§4 Phase G).

---

## 4. The invariant method — new local area

Phases run in order. Each phase states its **goal**, **steps**, and **exit condition**. Steps name logical operations (e.g. "add a geography entry"); the storage binding for each logical operation is in Appendix A.

**Read §4A first.** Since the sharded context shipped, some steps below can fail at *commit* time, and the size
of the validation run at the end is decided by what you changed, not by which workflow you ran.

**Every area produces an evidence dossier** — `notes/evidence_dossier_template.md`, copied to
`notes/dossiers/<slug>.md` and filled **as you go, not at the end**. It is what turns "comprehensive" into a
claim with receipts: which sources were swept and how they were reachable, the convergence curve, every
candidate *including the rejected ones and why*, the critic's report, the grid, the phone-only tail, and the
timings. The timings are load-bearing beyond this area — E2 builds the 47-area refresh capacity model out of
them, and it cannot be built from guesses.

---

## 4A. Sharding — where a row renders, and how big a gate the change needs (read before Phase A)

Since **2026-08-11** the served context is **sharded** (`notes/retrieval_design.md` §10): one shared **core**
(behaviour + every federal/provincial row + all reasoning tables + the derived COVERAGE INDEX), byte-identical
for every user, plus one **slice per service area** carrying that area's local tier. `web/lib/context.ts`
serves the core plus whichever slice(s) the locale matcher picks from the conversation. Two consequences for
this runbook:

1. **Every row must reach at least one destination, and only ONE class may reach several.** Core, or a service
   area — and a **local resource serving several covered areas renders into each of their slices**
   (duplicated). Everything else is single-destination. This is enforced by `scripts/validate_data.py` via the
   pre-commit hook and CI, so a row that doesn't classify is **rejected at commit time**. The authoritative
   classification rules are the docstring of **`scripts/shard_classify.py`** — read them there; they are
   deliberately not restated anywhere else. The phases below flag the four places a real onboarding trips them.
2. **How big a gate a change needs is decided by ROW COUNT and JURISDICTION — not by which workflow you are
   running.** That rule is below, and it lives only here.
3. **Core and every slice have absolute size budgets**, in real tokens: core **warn >280K / fail
   >300K**, slice **warn >120K / fail >155K**, and the **served prefix (core + that area's slice)
   warn >360K / fail >400K**, because no family is ever served a core or a slice; they are served
   the sum, and each being "in budget" does not make the sum servable.
   **⚠ v1.15 — the slice line is a BATCH CONSTANT and the prefix line is the one that binds.** The
   slice band has been raised three times (60/80K → 90/120K in R1 → 120/145K → 120/155K in W1),
   each time because verified rows would otherwise have been held back and each time with the same
   reasoning: the prefix stays under 400K, cost is a couple of cents per turn for the affected areas
   only, retrieval was measured twice as costing MORE, and the gate that runs anyway answers whether
   the model degrades. The block above `SIZE_FAIL_SLICE_TOKENS` in `validate_data.py` carries each
   raise's rationale. **What every wave reports is PREFIX HEADROOM for its deepest area** — after W1
   London serves 382,554 real tokens on the wire (17.5K under the line; the validator's estimate ran
   ~3.5% high on W1 content). The day core + deepest slice cannot fit under 400K is the day per-query
   retrieval on the requirements/evidence/joins block (`notes/retrieval_design.md` §11.4) is due —
   not before, and not because a slice crossed a line that was set for the previous batch.
   *(Historical note, kept for the reasoning:)*
   **The slice band was raised from 45K/50K on 2026-08-17, on the first measurement of a
   COMPLETED area.** The old band was set in E0 when the deepest slice was 29,193 tokens and no
   area had been built to the six-test bar — a projection from incomplete areas. Halton, retro'd
   to the bar in W0, went from 25 rows / 19,127 tokens to 83 rows / ~54,100: **2.8x the tokens
   for 3.3x the rows, with per-row cost FALLING from 765 to 652**. A completed area is roughly
   three times an incomplete one, and the old ceiling made one impossible to ship. Halton is also
   the friendliest case at four municipalities; Niagara has twelve. **This is a reasoned raise,
   not a measured-safe one** — what the budget protects is whether the model can still USE a
   slice that size, and only a golden gate answers that. `validate_data.py` prints them on every run and fails past the ceiling;
   `scripts/measure_context_tokens.py` gets the exact count from the API when a number has to be exact. Past
   300K core, agentic index+fetch retrieval reopens — the architecture decision sharding won. Report both
   numbers in every wave's tracker row.

### The gate-scope rule (measured 2026-08-11 — `notes/retrieval_design.md` §10.5–§10.7)

| What you changed | What moves | Gate |
|---|---|---|
| **Field edit on an existing LOCAL row** — a URL, prose, a corrected amount, `last_verified_date` | core stays **byte-identical**; only that area's slice changes | **Narrows structurally to that area's scenarios.** A guarantee, not a judgement — no other area's users can see a changed byte, and their cached prefix survives. |
| **Add or remove a LOCAL row in an ALREADY-COVERED area** (program / local resource / single-area interaction) | core stays **byte-identical**; only that area's slice changes | **Narrows structurally to that area's scenarios** — same guarantee as a field edit. *Changed 2026-08-11: it used to be a full gate. See below.* |
| **Onboard a NEW area** — any `geography_crosswalk` row for an area with no slice yet | core changes in **three** lines: the local-tier header list, the `geography_crosswalk (…)` municipality enumeration, and that area's COVERAGE INDEX line. None live in any slice. | **Core rewrite for every user → full gate.** This cannot be fixed — see below. |
| **Any FEDERAL or PROVINCIAL row, any change at all** — edit, add, remove; a census addition, a deep-dive depth pass | core, by definition | **Full gate.** Sharding changed nothing on this axis. |
| **A reclassifying edit** — `serves_municipalities` or `jurisdiction` changes on an existing row | the row **MOVES** between artifacts (core ↔ slice, slice ↔ slice) — and since 2026-08-11 a `serves_municipalities` edit can change how many slices a resource lands in | **Full gate.** A "routine refresh" that touches these two fields is not routine. |

**Why a local row add/remove narrowed (E0 Arm B, 2026-08-11).** It used to change core in two derived lines —
`programs (N rows)` in the schema summary and the area's COVERAGE INDEX count — plus the hand-written Scope
totals. So one added local row rewrote the block every family in the province reads: a full golden gate and a
~$0.59 cold cache rewrite over a row nobody outside that area can use. Those counts were decoration; the model
reads the rows themselves. All three count sites were removed, and the change class is now slice-only,
**measured**: a dummy Hamilton program and a dummy Toronto resource each left `alpha_context_core.txt`
byte-identical (`git diff` empty; only that area's slice moved). `check_coverage_sync.py` is now inverted — it
**fails if a derived count reappears** in the served prose, because a silently re-widened gate is exactly the
kind of thing nobody notices until a wave costs a full suite over one row.

**Why onboarding a NEW area did NOT narrow, and cannot.** The area LIST has to stay in core. A family in
Ottawa gets no slice at all, so "do you cover Ottawa?" is answerable only from the enumeration every user
reads. Removing it to save a gate would break the one question sharding created. Measured the same way: adding
one new-area crosswalk row changes core in the three lines above. *(At full Ontario coverage the answer is
always yes, so the index can eventually compress — a saving, not a constraint.)*

What sharding *did* buy for an onboarding is narrower and still worth having:
`check_shard_reconstruction.py` proves an onboarding **cannot alter another area's local data** — every row
sits in exactly the artifacts its own fields and the classification manifest agree on. Residual risk to an
existing area is confined to those three enumerations. That is a real argument for gating an onboarding on **a
representative subset plus the new area's scenarios** rather than the full suite — but it is a **judgement
about risk, never a structural guarantee**. Record it as one, and get owner sign-off on the scope you pick
(memory `gated-opus-run-approval`).

### When one control cannot fit — split by AREA, never by dropping scenarios (v1.15)

A wave's control is core + every area the treatment attaches (Phase G). Once the standing suite attaches
six covered areas and a wave adds five, that block is **past the 1M window** (W1: 1,065,260). The owner's
ruling (2026-08-21): **gates split by area, every scenario in exactly one, nothing dropped**
— **and the NUMBER of gates is derived from measured sizes, not fixed at two (v1.16).** W2 needed
**three**: eleven covered areas in one control came to 1,339,835, so it split into windsor alone
(core + slice) · the six W0 areas (control 733,602) · the five W1 areas (control 846,721) — a
subset gate is a judgement about risk, never a structural guarantee, and it needs sign-off each time.
Derive each gate's area list mechanically (`scripts/w1_derive_wave_areas.py --ids …`), and **re-derive it
at MEASURED sizes after authoring**: W1's five new areas were projected at 310K and came in at 594K, so
the planned split (5 new + Hamilton + Simcoe) was itself past the window and had to become
5-new-only / six-covered. Run the arms SEQUENTIALLY — concurrent arms cost R1 ≈$8–9 in forced cold
rewrites. Each area's re-sample is cheap; a re-run of a wave control is a cold write of the whole block.

### Check it, don't argue it (seconds, not reasoning)

Regenerate, then diff the core:

```bash
sh scripts/regenerate_artifacts.sh && git diff --stat -- alpha_context_core.txt web/prompt/alpha_context_core.txt
```

Byte-identical core = the narrow gate applies, and nothing outside the touched slice moved. Non-empty = core
rewrite, full gate. Run this **before** proposing a gate scope; it settles the question mechanically instead
of by argument.

### Reading a gate once you have run one

Whenever you run or read a golden gate, apply the attribution protocol in memory
**`golden-suite-variance-floor`**: the suite churns **more against its own re-run** than between two different
systems, so **no regression is attributable from one sample per arm**. Re-sample the disputed scenarios in the
control arm (`scripts/diff_golden_arms.py --resample`, and `--b-resample` for the treatment), read the failing
**item** rather than the pass/fail, then read the **answer** rather than the item. Program-mention diffs are a
diagnostic, never a gate. This is not sharding-specific — it governs every gate this runbook triggers.

### The COVERAGE INDEX is derived — nobody hand-writes area prose for it

`build_alpha_context.coverage_index()` computes the per-area lines from `geography_crosswalk`, so a newly
onboarded area appears there for free and the index can never enumerate an area the data doesn't carry. Since
2026-08-11 it lists **areas and their municipalities only, no row counts** — that is what made a local row add
slice-only. Live per-area counts are still printed by `validate_data.py` on every run, off the served path,
which is where the wave tracker should read them from.

What *is* still hand-written is the area enumeration in `alpha_system_prompt.md`, and
`check_coverage_sync.py` fails the build if it drifts from `data/` (memory `prompt-coverage-sync`). That is
why **onboarding** still needs a human prose edit and not just a regenerate — and it is the check that caught
the York omission. A **local row add no longer touches any hand-written prose at all**.

---

### Phase A — Geography resolution (do this first; nothing else is trustworthy without it)
**Goal:** resolve the municipality to the non-coincident service regions that actually deliver to it, plus the names families use for it.
**Steps:**
1. Identify the area's **service-delivery structure** — single-tier vs. two-tier, and which body delivers which class of service. (For Ontario: CMSM/DSSAB delivers Ontario Works + child care + social housing; in two-tier regions social services sit at the *region* while transit/recreation sit at the *lower-tier city*. memory `cmsm-city-program-split`.)
   - **⚠ The region/city split is a DEFAULT, not a law — verify per service.** Some regions pull services that "should" be at the city *up* to the region. **Peel** delivers *specialized transit (TransHelp) and the income-based fare subsidy (Affordable Transit) at the REGION*, leaving only conventional fixed-route transit + recreation at the lower-tier city. Check, per region, which body actually delivers transit, the fare subsidy, and recreation before you assume.
   - **⚠ THE DESIGNATION AND THE COUNTER ARE DIFFERENT FACTS, and both belong in the row (v1.15).** London holds
     the CMSM designation for all nine London/Middlesex municipalities; the **County of Middlesex** runs the
     Ontario Works counter, the child-care subsidy and discretionary benefits for the eight county towns, while
     social housing genuinely routes to the City. A family sent to the designated manager for OW walks into
     the wrong building. The renderer's `ssm_city` lead-in states the split; the per-service routing is data.
     A shared provincial intake number is NOT evidence of a shared service.
   - **The tier split runs in BOTH directions (v1.15).** Peel pulls transit UP to the region; Middlesex's
     upper-tier County runs the inter-community transit none of its eight lower tiers could. Check which
     body delivers each service; assume neither direction. And "no transit" is not "no way to a medical
     appointment" — when a transit cell is empty, the next question is the NEED (VON, community support
     services), not the cell.
2. Identify the **overlapping service regions** the municipality belongs to (developmental-services office, home-care region, children's-treatment catchment, school boards, etc.). These are *not* derivable from the municipality name — look each up.
   - **⚠ A service geography can SUBDIVIDE between the lower-tier cities of one region.** Don't assume all of a two-tier region shares every overlapping boundary. In **Peel**, home care splits: Mississauga → Ontario Health atHome *Mississauga Halton*, while Brampton + Caledon → *Central West*. Capture the home-care (and any other split) region **per lower-tier city**, not once for the region.
   - **⚠ NONE OF THE OVERLAPPING REGIONS IS DERIVABLE FROM ANOTHER — source each per area (v1.15).**
     Niagara shares its DSO region, Passport agency and home-care region with Hamilton and has its OWN CTC;
     Durham's Passport agency is in Peterborough and one DSO region holds three Passport agencies (YSSN,
     Catulpa, Canopy); Ottawa's is reached only after DSO transfers the file — a two-hop route a family
     needs stated. French school boards are **not** Viamonde/MonAvenir east of the GTA (Ottawa: CEPEO and
     CECCE; London's Catholic board is Csc Providence). Look each up on the province's own table, every time.
   - **⚠ THE HOME-CARE POSTAL ROUTER (`hccss-prod-func…/FindMyRegion?postalCode=`) — use it exactly this way
     (v1.15).** It needs a FULL six-character code taken from a page you loaded (a bare FSA 404s with an empty
     body; an invented suffix on a real FSA can return a confident WRONG region). Silence means "not in my
     table", never "no region" (Grimsby's town hall is absent). Its table has errors (two Brock Township
     codes return Central; every other line of evidence says Central East). And it answers by POSTAL CODE,
     not municipality — one township returned three regions across its own territory. So: probe 2–4 real
     codes per municipality, **triangulate against the region's own office list and the healthline's
     sub-region names**, write the row to the populated core and SAY the edges differ.
3. Capture **former-municipality / neighbourhood aliases** (names families still use — e.g. "Ancaster" → Hamilton; "Streetsville"/"Port Credit" → Mississauga; "Bolton" → Caledon). In a two-tier region, aliases resolve to the **lower-tier city**, which then resolves to the region (principle §2.10).
   - **⚠ ALIASES ARE THE UNGUARDED PART OF PHASE A — source every set (E0c).** The validator checks the
     municipality name, its designation and its service area against the MMAH snapshot, so those three
     cannot be got wrong silently. **It checks nothing about aliases.** In the blind Halton run every alias
     set came back correct, but one town's came back **unsourced** — the agent listed the neighbourhood names
     and flagged, correctly, that it could not verify them against a municipal page. That flag is the
     behaviour to want, and the gap it names is the one to close: **record a source per alias set in the
     dossier** (town history page, amalgamation record, planning-community list), and treat an unsourced set
     as a finding to chase, not a set to ship. An alias nobody can source is how a family's own neighbourhood
     name silently fails to reach their slice.
   - **⚠ CHECK EVERY `everyday_names` VALUE AGAINST THE SPINE, not only against the area (v1.15).** Fort
     Erie's sourced neighbourhood list includes "Thunder Bay" — a real Fort Erie place name and a city of
     108,000. `served-beats-unserved` would have routed every Thunder Bay family to Niagara. A neighbourhood
     name that equals one of the 444 municipalities is a name to DROP, not to resolve. (Intra-area collisions
     — Grassie in Grimsby and West Lincoln — are harmless: one slice.)
   - **The historical-incorporation test has a date (v1.15):** an "incorporated 1804" claim predates the
     Baldwin Act (1849) and cannot mean municipal incorporation in the sense the rule uses — evidence
     against, not for. Lambeth (London) is the police-village class again: everyday name only.
4. Create the geography entry/entries:
   - **Single-tier area → ONE crosswalk row** (Hamilton).
   - **Two-tier region → ONE crosswalk row PER LOWER-TIER MUNICIPALITY** (Peel = 3 rows: Mississauga, Brampton, Caledon). Each row shares the region-level fields (`upper_tier`/`cmsm` = the region; DSO, CTC, school boards) but carries that city's own `former_municipalities`, its conventional-transit/recreation reality, and any **per-city** subdivided geography (e.g. `oh_athome_region`). Put the **human-readable bridge** ("the Region of Peel, which Mississauga is part of") in each row — the *derived* bridge now renders per slice for free (Appendix A, compact-survival caveat).
   - **⚠ EVERY crosswalk row needs `service_area` and `designation`. Both are DATA, neither is derived**
     (added 2026-08-12, session E0c). Fill them from the committed MMAH snapshot
     `scripts/fixtures/projected_ontario_crosswalk.csv`, and `validate_data.py` will hold you to it —
     blank, misspelt or disagreeing with the province is a **commit-blocking error**, with the official
     value quoted in the message.
     - **`service_area`** — the Service System Manager's area name, written out, identical for every
       municipality of the area. It decides which slice this municipality's whole local tier renders into,
       and the area's **slug** (the slice filename, and the value golden scenarios pin) is derived from it:
       `County of Simcoe` → `simcoe`. **Do not infer it from `upper_tier`.** That inference was the rule
       until E0c and it misfiles **193 of Ontario's 444 municipalities**: Middlesex County's towns are
       served by the City of London, Essex by Windsor, Elgin by St. Thomas, Perth by Stratford, Frontenac
       by Kingston, SD&G by Cornwall, Brant by Brantford, Haliburton by Kawartha Lakes, Prince Edward by
       Lennox & Addington, Haldimand by Norfolk — and every municipality in the nine northern DSSABs is
       single-tier while its manager is the district board. **W1 hits this on its first area with a county:
       London.** `municipality_type` and `upper_tier` stay, but they are now descriptive of the MUNICIPAL
       tier only.
     - **`designation`** — City / Town / Township / Municipality / Village, as MMAH designates it. The
       locale matcher builds exactly one qualified form from it ("Town of Milton"). A wrong one is silent
       twice: the family's own spelling stops matching, and the invented form can steal a token from a real
       place that holds that designation — which is precisely how a Township of Hamilton in Northumberland
       would have generated "City of Hamilton".
   - **⚠ Carry the area-name ALIASES the manifest lists for this area.** `notes/ontario_wave_manifest.md`
     gives an `area-name aliases to carry` line per area, because **ten areas are named for a city but serve
     a county**: a Strathroy family writes **"Middlesex"**, never "London". Skipping them is a silent recall
     loss for exactly the rural families the local tier exists to reach — they are not decoration, and the
     wave is not done without them.
   - **⚠ A FIRST NATION joins the spine by DECLARATION, never by lookup (v1.15; owner 2026-09-14; item 138).**
     A First Nation is not an MMAH municipality, and it may administer its own Ontario Works — three
     London-area Nations do. A row with `municipality_type=first_nation` is admitted only if its name is in
     `validate_data.SPINE_EXEMPTIONS` with the stated reason (its own social-assistance office, VERIFIED),
     is `covered` with a `service_area` (slice routing only — the Nation is not part of the City or County),
     carries a `cmsm` naming the Nation's own office, has no designation or upper tier, and has a
     `cmsm`-tagged local row that serves it (X3 enforces this). The area lead-in then pulls it out of "the
     lower-tier municipalities of the County" and says the service manager does not administer OW there.
     Regional-body columns are the provincial bodies whose mandate covers residents (mark `medium` unless
     verified per Nation); `school_boards` stays blank unless on-reserve schooling is verified. Ontario has
     133; add one per wave as its own office is verified — **never because a name appears in a provider's
     catchment.** A separate spine table joined at match time is the right long-term shape; not in a wave.
5. **⚠ SHARDING — a separated city needs either a crosswalk row or a map entry.** A city that is single-tier
   municipally but whose social services another body delivers is fine **as a crosswalk row** — since E0c you
   just write its real `service_area` (that is the whole point of the column). The hand-maintained
   `shard_classify.SEPARATED_CITY_SERVICE_AREA` remains only for cities that are **not crosswalk rows at all**
   and reach the data solely through `programs.serves_municipalities`: today exactly **Barrie → County of
   Simcoe** and **Orillia → County of Simcoe**. **Prefer the crosswalk row** — it is checked against the
   province, it carries the overlapping regions a family needs, and it puts the city in the locale matcher.
   Use the map only when you are deliberately not modelling the city's own geography. Either way the city
   needs one of the two: without it, a program serving it resolves to **no** service area (the
   commit-blocking error above), and a family writing their city's name reaches no slice.
6. **⚠ SHARDING — check the new area's names for collisions with areas already onboarded.** Municipality and
   former-municipality names enter the locale matcher automatically, and **any token that resolves to more
   than one area is dropped as ambiguous — symmetrically**, so the *existing* area loses the token too. This is
   the one second-order effect an onboarding can have on an area nobody touched: today `york`, `sheridan` and
   `clearview` are dropped exactly this way. Scan the candidate municipality and alias list against
   `web/prompt/locale_matcher.json` before you author, and expect to confirm the actual exclusion diff in
   Phase F. A dropped token is not fatal — compound forms still route ("Clearview Township", "King City") —
   but it means families in the *older* area need another name to land their slice, so it is a decision, not
   an accident. **Measured province-wide (E0b, re-measured E0c against the shipped designation-aware
   generator): 20 tokens go ambiguous at 47 areas, 7 of them a place's own current name, and exactly ONE live
   token breaks — `hamilton`, in W4.** Drop-on-ambiguity stays the default. The single escape hatch is
   `build_locale_matcher.AMBIGUOUS_TOKEN_RESOLUTIONS`: one declared entry per token, naming the winner, the
   loser, the reason, and the form by which the loser stays reachable. It is empty today; its first entry is
   W4's. Never add one to quiet a diff.
**Exit:** a geography entry exists for the area (one row single-tier; one per lower-tier city two-tier) that lets a downstream answer say "your developmental-services office is X" and "the Region of Peel, which Mississauga is part of" instead of guessing, and resolves an alias/lower-tier place name to the right area.

### Phase B — Entity discovery (sweep until it goes dry, not twice)
**Goal:** a category-comprehensive candidate list of the area's local content.

**⚠ THE STOPPING RULE (v1.7). "Two sweeps" was a count, and a count is not a stopping rule** — it says when
you may stop, never whether you are done. At wave scale that is the difference between an area that is empty
and an area nobody looked at. So:

> **Run finder passes per MODALITY, each blind to the others, and continue until TWO CONSECUTIVE passes
> surface zero new candidates. Record the convergence curve in the dossier.**

The modalities, each a genuinely different way of finding the same landscape — fan them out in parallel
(§4.1 of `notes/spec_ontario_expansion_prereqs.md`: discovery is embarrassingly parallel, verification is not):

| Modality | What it is |
|---|---|
| CMSM/DSSAB programme pages | the service system manager's own site, including the A–Z index, not just disability-framed pages |
| Municipal sites | **every lower-tier municipality**, separately — recreation and transit live here and differ town by town. **First step (v1.13): find the municipality's own accessibility / "services for people with disabilities" index** — Toronto's most productive page hangs off the corporate AODA section, not the social-services or recreation tree, so a benefits-shaped crawl never reaches it. It is a curated list a human already built. **But never use the municipality's own disability TAG as a scope filter** — Toronto's benefits picker enumerates 41 programs and its "People with a Disability" filter returns 6, excluding Fair Pass, the Hardship Fund and the Welcome Policy. And **the title-vs-eligibility trap applies to the URL PATH too**: three in-scope 18+ Toronto programs sit under `/seniors-services/` URLs. Read eligibility, never the label, the tag, or the path |
| ⛔ ~~211 Ontario~~ **— NOT A DISCOVERY INSTRUMENT (owner 2026-08-21, v1.15)** | The 211 family (`211ontario.ca` and its regional skins, `ementalhealth.ca`/`esantementale.ca`) disallows this crawler: **no automated enumeration, ever, and no hunting for an unprotected endpoint behind their gates** (`notes/w1_robots_compliance.md`; memory `source-compliance-211`). A candidate already surfaced stays, confirmed first-party on the org's own site — the directory record was never the stored citation. **State the cost per area rather than absorb it**: this was discovery BY NEED, and 37–76% of an index's disability-hooked records carry no disability keyword. The rows below are the replacements; each has its own gaps. **Establish an index's FAMILY before applying this decision to it** — `familyinfo.ca` is healthline-family and permitted. |
| **Healthline family** (`<region>healthline.ca`, `familyinfo.ca`; v1.15) | A genuinely separate platform from 211 (5–6 digit ids vs 211's 8), open to plain curl, with a finer disability taxonomy. **Enumerate its REGION parameter first** — `hnhbhealthline.ca` serves Niagara as two values and Grimsby, Lincoln and West Lincoln appear ONLY in the second. Its listing pages hold two repeaters, `rptRegionalServices` and `rptOtherServices` — split on the repeater id, never by eye. `alphaListing.aspx` is an uncapped full enumeration (1,914 names, 52 fetches) — **its parameter is `filter=`, NOT `letter=` (v1.16); `letter=` returns a page that looks like a valid EMPTY result.** Its own catchment field can be wrong in the narrowing direction (a region-wide transit record scoped to Pelham): search per community AND region-wide, and diff. |
| **Three provincial registers** (v1.15) | **`dsontario.ca/funded-services`** — MCCSS-funded agencies BY COUNTY, the grain a wave needs. **Public Accounts "Detailed Schedule of Payments"** (data.ontario.ca; every dataset literally named "transfer payment" returns zero resources) — recipient + dollar amount; STRONG for existence at a past date, **never currency**. **ADP vendor CSVs** by device class (and the authorizer register exists for exactly one class, `communication_aids`). Each is a seed set, not a census; no absence may be asserted from any alone; run all three per area. |
| **Council business — eSCRIBE** (v1.15) | `pub-<name>.escribemeetings.com`: `GetSearchData.asmx` + `PastMeetings` enumerates meetings and agenda items for any Ontario municipality at zero search cost. **Enumerate → download → grep; never search** — GET search returns a convincing `iTotalRecords:0`, multi-word search OR-matches the whole corpus. This is the modality that sees what is new, ending or just changed, and W1's best finds came from it (a transit contract extension; a re-certification deadline that removes a family's transit, on no transit surface). |
| **By-laws, policies and application forms** (v1.15) | A required leg for every fee-assistance, subsidy, deferral or housing programme, not a modality of last resort: the by-law states the rule, the form states the price and conditions, the page is a summary a communications team wrote. Where they disagree the family read the page. Municipal by-law registers, `/media/<N>/download` (Drupal) and `/sites/default/files/` enumerations, and the fees-and-charges schedule are where a small municipality's help lives as a SENTENCE rather than a programme. |
| **Ontario Health Team directory** (v1.15) | A curated, recently maintained, non-211 local directory (`noht-eson.ca`). 57 OHTs province-wide; check for one in every area. |
| **`parasportontario.ca`** (v1.15) | An uncapped 225-club registry with a "Disability Specific" field, for the adapted-sport axis. Its operator field can be wrong and it links dead club domains — the club is alive per the record; the URL must never ship. |
| **National charities' local chapters, enumerated alphabetically** (v1.15) | Parkinson Canada – Durham surfaced with zero hits in `data/` and zero across 42 pool files. The project carries no Alzheimer/Dementia Society row, no service-dog provider and no provincial/demonstration school in ANY area — province-wide gaps that no area sweep names. Run `scripts/audit_sibling_analogues.py` against the wave's registers, not only `data/`. |
| Funding aggregators | charity and grant directories (the source class that found the whole 2026-08 charity batch) |
| CTC / hospital / **school-board** family-resource guides | what the providers hand parents, which is often a better index than any government page. **Include both school boards** — E0c found the Catholic board's transition guide naming local agencies with addresses while the public board's named none |
| Regional community legal clinic | the ODSP/appeals view of what exists locally |
| **Agency snowball** *(added by E0c — the highest-yield modality it measured)* | directories list organisations; **organisations list each other**, and the small ones appear only on a bigger one's "community resources" page. Walk partner lists, referral pages, newsletters, annual reports and funder grantee lists, then repeat one level deeper on anything new. In Halton this produced the three richest artefacts of the whole sweep, none of them reachable by directory search |
| **Provincial programme → local delivery agent** *(added by E0c)* | for each provincial/federal programme with a named local agent, ask *who runs this here, at what address, on what phone*. This produced an entire layer seven other modalities missed — lead-agency designations, the ODSP-Employment-Supports provider list from provincial open data, ADP authorizers. **Where the answer is "administered centrally, no local agent", that is a real answer and gets recorded** |
| **Local news + council/staff reports** *(added by E0c)* | the only modality that sees what is **new, ending, or just changed** — and the only one that resolved whether a programme with a dead public page was still running. A staff report states a programme's rules and uptake more precisely than its public page. The service manager's **grant-recipient list is itself a programme index** |

**⚠ FAN-OUT IS REAL, LARGE AND CURRENTLY UNMEASURED — observe it before you bound it.** Of the 25 agents
that ran in the E0c Halton validation, **10 were never launched by the executor**: finders hired their own
sub-hunts, two of *those* hired helpers in turn, and the tree ran three levels deep with no visibility into
the bottom two. That fan-out was **25% of the run's cost**, and its yield was uneven in both directions — one
self-spawned sub-hunt found a community foundation's disability-earmarked housing endowment that nothing else
reached, while three others found roughly one row between them.

**Do NOT infer from that that fan-out should be capped.** It has not been measured against a bounded arm, and
the one thing it demonstrably did was find something a narrower sweep would have missed. What is certain is
only that it is currently **invisible** — cost attributable, findings not.

**So the requirement here is DECLARATION, not restriction:** a finder that spawns helpers must report **what
it spawned, with what brief, and what each returned**, and must **name the model explicitly** rather than
relying on inheritance (a sub-agent may inherit the *session* model rather than its parent's, so an agent run
on a cheaper tier can silently spawn helpers on the expensive one). Declaration costs nothing and loses
nothing; it is what makes the next wave able to decide the cap on evidence. **Whether to cap, and at what
depth, is open — session E0d carries it.**

**⚠ TREAT THE SEARCH-CALL CEILING AS SHARED, AND PLAN NOT TO NEED IT (v1.16; item 1).** Nine parallel
finder agents shared **one 200-call WebSearch budget** and exhausted it in ~15 minutes — W2 measured it
as session-wide. **W0 (Toronto) measured the opposite**, concluding it was per agent-tree; both records
stand and §8.10 keeps the conflict visible rather than picking a side. The conservative reading is the
operational one. Everything launched
afterwards — passes 2 and 3, the Fable critic, all six verifier batches — ran **search-free and the wave
still converged** (organisations 148 → 44 → 4). So: **budget search as a shared resource the way the
concurrency cap already is**, give each search-using agent an explicit allowance, and plan the shape
W2 arrived at by accident — **search to FIND an index, then enumerate the index with fetch, sitemap and
snowball, which need no search at all.**

**⚠ AN AGENT'S SHELL LOOP CAN OUTLIVE THE AGENT (v1.16; item 11).** A verifier batch's bulk-fetch loop
(`while read … done < urls.txt`) was still running **12 hours** after its agent had reported and every
fetch had completed — found by the owner, not by me. When an agent finishes, check for orphaned
processes it started: a loop whose consumer is gone is invisible and free-running.

**⚠ MULTI-AGENT HYGIENE, as W1 measured it (v1.15; items 23, 25, 59, 97, 113, 118, 135).** Four violations in
one wave, none by the agent that suffered them, each caught only because the victim noticed:
- **While agents are writing, commit NOTHING in their output directory.** A DIRECTORY path in `git add` is
  `-A` scoped to that directory — it swept thirteen in-flight files once and a staging file nine rows behind
  its working tree once, both by the orchestrator who wrote the rule. Naming files is not enough while the
  files are still growing; the safe commit is after the last agent reports. Verify CONTENT after a commit in
  a shared tree (`git show HEAD:<path>`), not the message — the message is the racy part.
- **Give each agent its scratch directory and browser tab IN THE PROMPT** (`…/scratchpad/<area>_<modality>/`;
  `tabId` always passed, own tab always created). An instruction four capable agents broke is a design
  problem: a sibling overwrote a helper script (silent empty output, exit 0) and two browser tabs were hijacked.
- **A sub-agent's finding is a CANDIDATE and the parent is its first verifier.** A search-snippet finding
  promoted into a parent's file is how a lead becomes a row without anyone deciding it should.
- **A hostname in a brief is a hypothesis** (`niagarahealthline.ca` is NXDOMAIN — the orchestrator wrote it;
  the real host is `hnhbhealthline.ca`). **An instrument measured once is a hypothesis**, and the brief says
  WHERE it was measured so the next agent knows whether it has been tested on their terrain (two
  instruments hardened into W1's brief on one area's evidence needed a second area to bound).
- **A consolidation is an incremental, committed operation** — the Ottawa register rebuild died three times
  holding the whole table in memory while ~380 KB of finder research survived the same outages under the
  early-write rule. Append and commit in batches; write the COUNT first, then reconcile to it; and
  **script a consolidation of fixed-format blocks** rather than asking an agent to judge it.

**Finders WRITE OUTPUT FILES EARLY and re-save as they go (v1.13).** A host sleep killed six Toronto
finders and a sub-agent mid-run; only the one that had already written its files kept its work product.
A finder that holds everything in context until the end is one interruption away from losing all of it.
Corollary, same run: delegated work OUTLIVES the agent waiting for it — extracts landed hours after the
requesting agent was restarted, each fuller than the version it replaced. **Anything that reports "my
sub-agent returned nothing" is re-checked on disk before it is believed.**

**⚠ THE EARLY-WRITE RULE IS UNCONDITIONAL AND PROPAGATES TO EVERY LEVEL OF THE TREE (v1.14; full record
`notes/w0p2b_runbook_items.md`).** A finder may not brief its sub-agents against it — "don't write repo
files, return findings in your final message" cost a Hamilton sub-agent both its hand-off messages when
the parent completed first, and only the coordinator's overriding instruction saved 24 verdicts. A
parent's output-hygiene preference never overrides the rule. Two companions in a tree several agents
write concurrently: **commit NAMED PATHS, never `git add -A`** (an unrelated agent's `-A` swept
swapped gate-arm artifacts into its commit and the deploy published old bytes over new data), and
**namespace every helper file per agent — never bare `/tmp`**, which is shared between siblings and
once made an extractor print a stale 211 record as the requested page.

**A flat curve from pass 1 is a finding about the sweep, not about the area.** Three passes that each surface
nothing, in an area with 60,000 people and a recreation department, means the modality set was too narrow.

**⚠ AND THE CONVERSE, MEASURED IN E0c: two dry passes only mean something if the MODALITY SET IS COMPLETE.**
Halton ran seven modalities in pass 1 and did not converge; pass 2's three *new* angles then produced whole
categories pass 1 could not structurally reach, and the critic found seven more things after that. The
stopping rule is therefore **two consecutive dry passes across the FULL table above**, not two dry passes of
whichever modalities you happened to start with. A pass that only repeats earlier angles cannot count as dry.

**Steps:**
0. **Probe each authoritative domain's access method FIRST, and record it in the §6 parameter block.** Before deep verification, spend one probe per domain to learn how to read it — this saves a dozen wasted round-trips later.

   **⚠ A FETCH-ONLY "NOT FOUND" IS NOT A VERIFIED ABSENCE (measured, E0c).** In Halton, a competent agent
   working fetch-only wrote *"the Town of Halton Hills has no recreation fee-assistance programme of its
   own."* It has one. The canonical page was dead, the Town's own camps page linked to a 404, its site
   search returned an empty shell, and the surviving text sat inside a **collapsed JavaScript accordion** on
   a different page — reachable only by driving a browser and clicking it open. **Before writing any cell as
   a verified absence, the absence must survive a browser check of the responsible body's own site**, and
   the disposition must say which method established it. Two more false absences from the same run: the
   community index reported no Down syndrome association (the school boards' SEAC lists have one), and no
   adult dual-diagnosis provider (there is one, on the *neighbouring region's* healthline).

   **⚠ THE ABSENCE BAR, as the resume wave measured it (v1.14; full record
   `notes/w0p2b_runbook_items.md`).** Every absence in this wave that was asserted in Peel was later
   refuted — five times — so before a cell ships as verified-absent:
   - **Name the GRAIN.** An absence is valid only at the grain its source actually covers. Three
     complete transit fare tables do not settle "the service area" where the area runs eight systems;
     healthline enumerations do not settle "Simcoe County" where three municipalities sit in the
     **Central** health region. State the grain in the disposition, not just the method.
   - **A universal service is not an absence.** "No programme keyed to disability" and "no help
     available" are different findings, and the second is what the family needs (Vaughan clears every
     residential windrow free, recorded twice as an absence).
   - **Own-site leg over the named-and-checked list.** Enumerate the PROVIDER SET first — "which
     agencies could plausibly run this?" — then sweep each provider's own surface **including its
     sitemap**, not just its service pages. Index records are not a substitute for provider sites.
   - **A provider registry is not currency evidence.** Third-party registries update on the
     *registry's* schedule: grade them STRONG for existence and catchment, **WEAK for currency**
     (~95 registry-listed clinicians, 30 at a site closed five months earlier). Currency needs a
     first-party dated artifact — and note that a carried agency's own LIVE page can itself be the
     stale source, so **check a routing page's DESTINATION, not that it 200s**.
   - **Read eligibility on every record — the 37% measurement.** A keyword-driven index sweep misses
     about a third of relevant records: 56 of 153 disability-hooked Red Book records carry no
     disability keyword in name, classification or tag. In a full enumeration the eligibility field is
     read per record, never reached by disability-term search — and the hook may exist only in the
     **funder's** record, never on the operator's site. **W1 re-measured the rate at 76% in Durham**
     (203 of 267; 41% of records carry no Topic field at all) — 37% was one instance, not a constant.
   - **An absence carries the GRAIN it was established at, and the grid must not promote it (v1.15;
     items 82, 99, 107).** A municipal "no" is not an area "no" (three Niagara municipal absences were
     correct as written and wrong about the area, because a regional body provides the thing). An
     organisation's own "no" is not a place's "no" — Lacrossing Barriers runs at Abilities Centre, which
     its operator's own Ontario page does not list: **the own-site leg is necessary and not sufficient;
     the second leg is the HOST** (venues, hubs, partners that would run it locally). And **before filling
     a municipal-grain cell, establish that the service HAS a municipal grain** — DSO South West places by
     vacancy across a county and no agency's prose excludes anyone; writing three Middlesex townships as
     "uncovered" would manufacture false absences at exactly the towns with the fewest services.
   - **"We carry this body" is not "we carry what it does" (v1.15; items 83, 112).** When a candidate is an
     organisation, the sweep is not finished until its PROGRAMME LIST is enumerated — Abilities Centre's
     free full-day summer programme for disabled youth sat in a fee table the whole sweep. When a body has
     several sites, the service list is PER SITE (TVCC Strathroy runs tykeTALK and NOT autism services;
     "TVCC has a Strathroy site" is true and misleads every autism family in the county).
   - **In a municipality under ~30,000, search for the HELP, not for a programme name (v1.15; item 31).**
     Grimsby's fee help is in a Canva flipbook; NOTL's is a sentence on a camp page; Wilmot's is filed under
     budget-and-finance. A sweep looking for a named programme writes an absence that is false. Read the
     camp brochure, the fees-and-charges schedule, the community guide and the registration page.
   - **"Absent from `data/`" is NOT "absent from the pool" (v1.15; item 128).** For an area that has not
     shipped, absence from `data/` is the expected state. `grep` the area's own `<area>_pool_v2.csv` as well.
   - **Trace the SUCCESSOR before writing an absence (v1.15; item 73).** Durham's domiciliary hostels: the
     NAME is dead (zero hits across four years of council business), the SERVICE is alive under Lakeridge
     Health — joined by the same phone number, the same wording, the same population. A shared phone number
     is stronger provenance than a shared name. Write the successor; do not write a per-diem row and do not
     write an absence.
   - **"I enumerated the site" is a claim about ONE surface (v1.15; items 47, 76, 111, 116, 130).** A nav
     crawl misses `wp-json`-only pages; raw HTML misses JS accordions; `wp/v2/pages` misses nineteen other
     post types (**`wp/v2/types` first**); a Drupal sitemap omits the whole document layer (HEAD-scan
     `/media/<N>/download` AND `/sites/default/files/`) and can contain exactly one URL for a police
     service; `?page=N` sections are absent from sitemaps (**sitemap ∪ nav-crawl is the minimum**); a
     single frontier pass under-enumerates (a second wave found 36 more pages). A nav-crawl cannot close a
     large municipal site at all — crawl wide, then **rank the cache by disability-keyword density**.
   - **A well-formed EMPTY answer is the hardest absence to doubt, and four mechanisms manufacture one on
     demand (v1.15; items 37, 55, 69, 75, 102).** A live CIOC shell over an emptied database (its own body
     carries the retirement notice; the result set does not); `ajax-results.php` returning "No Resources
     Found" when a parameter is omitted; a JS-shell site search returning byte-identical bodies for six
     unrelated queries; `r.jina.ai` degrading mid-session to a uniform stub for a page it served in full
     minutes earlier. **Run two unrelated queries and diff the bodies. Re-fetch a page you already read
     before recording any absence late in a run. Verify by finding something you KNOW is there before
     believing you found nothing — including from your own tooling** (`LC_ALL=C` on bounded-repetition
     greps; reported twice, unreproduced, recorded as both).
   - **Any self-imposed cap is a truncation and belongs in the hunt record (v1.15; items 48, 57).** A
     260-visit crawl cap with 276 URLs queued was reported as finished; "exactly 1,200" results across four
     queries was the agent's own `maxpages=60`. A sweep bounded by its own budget is indistinguishable from
     a converged one unless it says so.

   **Techniques that paid for themselves in E0c — try these before concluding a source is unreachable:**
   - **⚠ A FETCH IS VERIFIED BY ITS BODY, NEVER BY ITS STATUS (v1.14).** Four measured variants of the
     blocked-200: a jina/proxy 200 carrying only **navigation chrome** (a browser got 40,858 chars from
     the same URL), a jina 200 carrying a **Cloudflare interstitial** that reads like a successful read,
     a bare 200 with a **zero-byte body**, and a `wp-json` 200 returning **raw Divi shortcodes**. A jina
     403 or challenge likewise says nothing about the target. Treat every 200 as unverified until its
     body contains content you can quote; add **`curl --compressed`** to the default probe (some
     municipal hosts return raw gzip without it, and the binary reads exactly like a block).
     **⚠ v1.15: the class has FIFTEEN-PLUS variants and is a standing class, not a list of hosts** (items
     2, 8, 13, 46, 84, 111, 127): a 200 carrying "Page not found"; a 212-byte Incapsula stub; a 200
     carrying a 404 body **including a fake `sitemap.xml`**; a true 404 carrying 34–157 KB of chrome; a
     **parked domain for sale** serving clean content (`viamonde.ca` — reach org domains from a
     third-party link, never a guess); a WordPress password gate at 400 KB; a soft-404 at a fixed byte
     count (9,913 on `niagararegion.ca` — fingerprint once per host); an id-space template page instead of
     a 404; a Cloudflare interstitial rendered by the proxy as **tidy markdown**; and the worst — the
     **nav-only partial render**, 3,906 bytes of perfect navigation with the article silently missing,
     which clears a byte floor AND a block-string check (55–58% client failure rate on `ottawa.ca`; an
     absence from one fetch of a large municipal CMS is a coin flip). **Verify by the presence of the
     CONTENT YOU CAME FOR** — eligibility prose you can quote — never by size, never by the absence of a
     block marker. **Never set `Accept-Encoding` by hand**: a curl advertising `br` explicitly gets a
     zero-byte 200 from live hosts (eighteen agencies across three areas were about to be recorded dead).
     Re-fetch any zero-byte 200 before writing anything down.
   - **⚠ A BLOCK IS A PROPERTY OF THE CLIENT, NOT THE HOST — vary the client before writing any host as
     blocked (v1.15; items 3, 27, 30, 87, 92, 129).** Measured in five directions: `octranspo.com` 403s a
     browser and serves curl; `ajax.ca` filters on UA and serves full browser headers (it would have cost
     the richest municipal layer in Durham); `london.ca` is UA-gated (a header, not a browser — fifteen
     retries all 403'd and looked like diligence); `ottawa.ca` is Imperva-fronted and 200s a challenge body
     at every header level, cleared only by `r.jina.ai`; `glebecentre.ca`'s Cloudflare 403 yielded to
     `r.jina.ai` and not to HTTP/1.1; several charities return EMPTY BODIES over HTTP/2 + brotli and yield
     only on **`curl --http1.1`**; `Community Care Concepts` serves NO TLS at all (200 on http — any
     https-upgrading tool records the volunteer-transport provider for three bus-less townships as dead).
     **The rotation: plain curl → full browser headers → `--http1.1` → `r.jina.ai` → a real browser**, in
     host-specific order (it is not a ladder), recording which client worked. Retry once with a pause only
     AFTER the client is varied — an intermittent block (`ottawa.ca` by URL depth) is a third category. A
     WAF that blocks page routes often leaves `wp-content/uploads/` open: harvest the hrefs in a browser,
     fetch the files with curl.
   - **⚠ TEXT EXTRACTION READS HTML COMMENTS; A BROWSER DOM CANNOT (v1.15; item 26).** Three stale
     "closed until further notice" banners in one wave, all disabled code inside `<!-- -->`, one reported
     upward as real. **A fact that appears ONLY in extracted text is a candidate for commented-out dead
     code; a fact that appears only in a browser is behind JS.** Confirm every closure/suspension banner
     renders before reporting it. Companion: on a fake-200 host the Wayback CDX status column is useless
     — diff capture LENGTHS. And an Internet Archive outage writes an HTML error page under a `.pdf`
     filename that greps as a clean miss (111 of 173 in one run) — test the body for "Temporarily
     Offline" and count the file types you actually got before grepping.
   - **Read the `tel:` href as well as the printed number (v1.15; item 94).** One page prints
     905-937-3226 and links `tel:905-937-7731`; a phone user dials a different line than a desktop reader
     records. One grep, now a required leg of six-test #5. And `middlesex.ca` ROT13-obfuscates every email —
     a text scrape records `@email`.
   - **Legal currency has a third axis: the VERSION segment (v1.15; items 124, 134, 21, 113).** A live,
     first-party `ontario.ca/…/930398/v39` URL pins a repealed consolidation; strip the version and re-read
     (it settled a designation question with a third answer neither finder had). A first-party guide can be
     built on a repealed Act (London's RGI guide cites the repealed O. Reg. 298/01 421 times). e-Laws serves
     byte-identical SPA shells for different regulations — every e-Laws "LOADED-OK" is a misleading-200 —
     but **French e-Laws renders as static HTML**, and there is a REST endpoint
     (`/laws/api/v2/legislation/en/doc-search/regulation/<id>`). When two agents cite two instruments, ask
     what QUESTION each answers before asking which is newer: O. Reg. 272/25 designates AREAS for provincial
     offices; O. Reg. 398/93 designates AGENCIES per programme, and the designation is programme-scoped.
   - **Two scraping self-corrections worth keeping (v1.15; item 65):** a link regex requiring a double-quoted
     `href` under-recalled 5× (37 links → 172); an MD5 of the 404 body is not a stable detector because the
     body embeds the server clock — use `<title>` and the stable length.
   - **Corroboration is by BACKEND, not hostname (v1.15; items 18, 52, 56, 61, 79).** `211ontario.ca`,
     `211north.ca`, `211central.ca` and `cneo-nceo.ca` return identical 8-digit record ids — one dataset,
     and "two-index corroboration" on a register row was one witness twice. But the skins serve different
     SUBSETS, so one skin is not an enumeration either. A detail endpoint is not portal-scoped (a Durham
     `?id=` URL rendered a Toronto-only record). A cap is a property of the DEPLOYMENT — three 211 skins,
     three caps; establish it per instance by high-page probe. `latitude`/`longitude` zeros silently widen
     to province-wide; a 429 body (228 b) reads as "0 results" while the legitimate empty page is 160 b — a
     size threshold is not a block detector in either direction. Tell platforms apart by record-id shape.
   - **Registries settle liveness; domain probes don't (v1.14).** When a domain probe fails, the next
     step is a REGISTRY — Wayback CDX, CRA/CanadaHelps, healthline — not another domain probe: five
     "dead org" calls were refuted that way and the one true death was registry-dated. Before recording
     a dissolution, look for a **live successor** (a "dissolved" United Way had merged, same office).
   - **Enumerate a register; never grep it for the area name (v1.14).** A place-name scan of
     O. Reg. 398/93 found no York agency; the full 216-item enumeration found three delivering into
     York, one with no scoping clause at all. When a register lists ENTITIES and you need COVERAGE,
     only enumeration answers the question.
   - **A taxonomy NULL needs the sister index's same node checked (v1.14).** 211central's
     disability-transportation node returns zero York records; centralhealthline returns six — and
     211central holds two of them, untagged. One index is not the network. Related: **healthline
     listing pages render TWO alphabetical runs under one heading, and the restart IS the region
     boundary** — reading them as one list turned 6 in-York records into 27.
   - **WordPress `wp-json` REST beats site search and costs no WebSearch budget (v1.14).** Order to
     try: `curl` the `wp-json` → the same call **same-origin from inside a browser** (a WAF that 403s
     the shell filters on client fingerprint, not path) → browser DOM `textContent`. The API also gives
     real paths where guessed ones 404, and `modified` dates for free.
   - **Ontario publishes ADP VENDOR registries as open data (v1.14)** — data.ontario.ca CKAN, 13 CSVs
     by device class, ~4,900 rows with a City column and a refresh date. A standing source for every
     area's provincial-programme → local-delivery-agent modality (the ministry publishes no list of
     *authorizers*; that is not true of vendors).
   - **`https://r.jina.ai/<url>` extracts text from PDFs and clears most 403s.** Direct PDF fetches return
     unparsed binary. **The inner scheme must stay `https` — `r.jina.ai/http://…` fails with 422 every
     time.** That one detail opened two anchor-provider sites that had 403'd across three passes.
   - **The local-PDF recipe (confirmed twice independently, Toronto):** WebFetch reports a large gov PDF
     as corrupted binary **but writes the real file to disk and prints the path** — extract it locally
     (`pypdf` is present on this machine; `pdftotext` is not). This turned four unreadable fetches into
     three of one finder's five best findings.
   - **`curl` against the Wayback CDX API dates a program's disappearance** (WebFetch is blocked for
     web.archive.org; curl is not). It converts "the page is gone" into "the page went from live to
     redirect between these two dates" — the strongest single leg of the Toronto Renovates absence.
     Part of the verified-absence method.
   - **A website RELAUNCH requires re-verifying EVERY stored URL for that org (measured, Toronto).**
     Surrey Place and Community Living Toronto both relaunched inside one sweep window and both broke URLs
     *partially* — a one-URL spot-check falsely clears the org. **After a relaunch, a 404 means "URL
     moved" until proven otherwise — never "program ended"** (`cltoronto.ca/myjobmatch/` 404s; MyJobMatch
     is live at myjobmatch.ca). Retired staging hosts may still serve old article bodies: useful as an
     archive, never stored as a source URL.
   - **A CIOC community directory's keyword search** (`halton.cioc.ca`, `hipinfo.ca` and their kin) is
     `results.asp?STerms=<terms>`, with a `CMID=<n>` community filter and `CMType=L` to switch *areas
     served* → *located in*. Recover the parameters by fetching `<host>/pages/search-widgets` **and asking
     for every embeddable snippet character-for-character, including form action URLs and input names** — a
     summarising prompt, or the same page through a text proxy, silently drops them. `tresults.asp?TC=<code>`
     returns a taxonomy node's full unpaginated list. **E0d found a second, easier route: the OpenCIOC
     platform is open source, and the parameter names can be read straight off its public GitHub source
     when the widget page resists.**
   - **⚠ A community-index keyword search SILENTLY CAPS its result set — and the cap is
     INSTANCE-SPECIFIC (v1.13, correcting v1.11's "the cap is 145").** E0d measured 145 on Halton's CIOC
     instance; Toronto's index (`211toronto.ca` → `211central.ca`) is **not stock CIOC at all** — it is
     WordPress over Findhelp data, `?STerms=` is ignored, the real interface is `GET /results/` with
     `searchTerms` + `searchLocation` + **mandatory `latitude`/`longitude`** (without lat/lng it silently
     degrades to province-wide), paginated 20/page via `ajax-results.php?…&p=N` — and ITS cap is **500**.
     A node returning 146 there was a coincidence, which is exactly how a hard-coded number misleads.
     **The rule: identify the platform first, then establish ITS cap empirically — look for a round number
     that repeats across unrelated queries.** A capped search is not an enumeration: say so in the hunt
     record and re-run it split — by community, taxonomy node, or narrower terms — until each slice comes
     back under the cap. It fails silently in the direction that looks like completeness.
   - **⚠ OR-matched keyword enumeration UNDER-RECALLS invisibly (measured, Toronto).** The Brain Injury
     Society of Toronto appears in no OR-matched `brain injury` result set — only under exact-phrase.
     **Drive the TAXONOMY for coverage, use exact-phrase for names, treat keywords as a supplement.**
   - **⚠ Disambiguate the area name in EVERY web search — always append `Ontario`.** A bare `"Halton"`
     search collapses onto Halton in Cheshire, UK, and E0d measured that it poisons the **news / what-ended
     sweep** specifically — the modality least able to self-correct, because a thin result there reads as
     "nothing changed" rather than as a failed search. Many Ontario service areas have UK or US namesakes
     (London, Windsor, Cambridge, Chatham, Norfolk, Middlesex, Perth, Oxford, Essex, Kingston, Hamilton…),
     so this is a wave-wide hazard, not a Halton one.
   - **A 403 or a TLS error on a gov/agency host is usually bot-blocking, not death** (memory
     `url-freshness-bot-block-false-negatives`). If two independent proxies also fail *at the origin*, the
     host is blocking datacentre egress — say so rather than recording the body as defunct.
   - **Municipal CMS origins survive site rebuilds**: when `town.ca/...pdf` 404s after a redesign, the same
     path on the CMS origin host often still serves.
   - **Budget the search allowance — the 200-call WebSearch ceiling is PER AGENT-TREE, not session-wide
     (measured, Toronto; E0d could not settle it).** An agent shares its budget with its own sub-agents,
     so a finder spawning two sub-agents splits one budget three ways — the sub-agents' searches are what
     exhaust the parent. Brief agents to lead with direct URL probing and sitemap enumeration and keep
     search for disambiguation, and **"I ran out of search" is a MANDATORY line in the hunt record** —
     without it a truncated sweep is indistinguishable from a converged one.

   Observed methods (Hamilton + Peel):
   - **Chrome MCP** (`navigate` + `get_page_text` + `javascript_tool`) — needed for sites that WAF-block robots (hamilton.ca) and works for peelregion.ca. **Caveat:** some sites (peelregion.ca) hold a long-poll connection so `find` / `read_page` never reach `document_idle` (45s timeout) — use `get_page_text` + `javascript_tool` instead, not `find`/`read_page`.
   - **WebFetch** — works for many org/city sites (mississauga.ca, brampton.ca, and the Peel DD-provider/legal-clinic sites). Note: the Chrome MCP allowlist **blocks** mississauga.ca / brampton.ca ("Navigation to this domain is not allowed"), but WebFetch serves them — the opposite of hamilton.ca. There is no universal rule; probe.
   - **Extract child URLs, don't guess them.** Deep pages rarely follow the obvious pattern (Peel's TransHelp apply page is `/services/transhelp-eligibility`, not `/transhelp/apply` — the guess 404'd). Pull real hrefs from the hub page via `javascript_tool` (map links to `URL.pathname` to dodge the privacy guard that blocks query-string output), then verify each.
1. **Reuse province-wide entities as-is.** Province-wide organizations (e.g. ARCH, Autism Ontario, Community Living Ontario) are authored **once** at the provincial tier with no locale filter and apply everywhere — do **not** re-enter them per area. **Also reuse same-region bodies** already authored for an adjacent unit (principle §2.11): a DSO region / CTC / Passport agency that spans this area and a previously-onboarded one gets its `serves_municipalities` extended, not a duplicate row.
   - **⚠ SHARDING — extending is now CHEAP, and that is the point.** Extend the row; a duplicate row is still
     worse. Since **2026-08-11** a local resource whose catchment spans several covered service areas renders
     into **each of their slices** (duplicated), not into core (`shard_classify.classify_resource` — read its
     docstring for the rule and the reason). So extending a shared DSO/CTC/Passport body to the new area grows
     **that area's slice and the other areas it already serves**, and leaves the block every other family in
     the province reads untouched. The validator reports the full manifest every run
     (`SHARDING — N local resource(s) serve >1 covered area and are DUPLICATED across M slice(s) …`) — read it
     after regenerating and confirm the area set is what you meant, because that manifest is what
     `check_shard_reconstruction.py` holds the artifacts to.
     *Before this change the row was promoted to CORE, so extending grew what every user in every area reads —
     which is why it used to be "a conscious decision each time". At 47 areas that rule put the province's
     entire regional tier in core (projected 278K–334K against a ~300K trigger); see
     `notes/spec_ontario_expansion_prereqs.md` §3.* (Programs get no such treatment — a municipal program is
     delivered by one service system manager, so it must resolve to exactly one area. See Phase C.)
   - **Passport-agency coverage is partial by design — author the new region's agency when onboarding it.** We currently carry **4 of the ~9 provincial Passport agencies**, which fully cover our 5 local regions (Passport Hamilton-Niagara → Hamilton; **CWSDS Central West → both Peel and Halton**; Family Service Toronto → Toronto; YSSN → York). A new local area in a *different* DSO/Passport region has **no** Passport agency modelled yet — add it as part of that area's Phase B (the program rows `prog_passport_*` already exist; you're adding the local `program_administrator` `local_resources` row + phone, FK'd via `administers_programs`). Without it, the alpha can only fall back to "find your DSO."
2. **First sweep — framed search:** the obvious disability / recreation / transit pages of the municipal site + the relevant regional bodies.
3. **Second (confirmatory) sweep — the full A–Z / services index**, *not* just disability-framed pages. The Hamilton pilot found nearly as many genuine programs on the second sweep as the first — the misses hid in property-tax, social-services, and housing silos a disability search skips. **Budget this sweep every time; one pass is not complete.**
4. Record candidates with their source URL and a provisional kind (Phase C).
**Exit:** the candidate list has **converged** — two consecutive passes surfaced nothing new — and the
convergence curve, with the source register (URL · modality · fetchability · date read), is in the dossier.

**⚠ CONVERGENCE IS A COUNTING CLAIM; A PASS MAY NOT CERTIFY ITSELF DRY (v1.15; items 120, 121, 125, 126).**
Ottawa's pass 3 read as dry because the register append had silently dropped 42 of 55 blocks; four other
areas had run 26–45 finder files each with no register at all. A pass that found nothing and a pass whose
output was dropped produce the identical sentence. So: **convergence is read off the REGISTER'S growth curve**
(`scripts/w1_convergence_report.py`), never off a pass's own report; a consolidation of fixed-format blocks
is **parsing, not judgement — script it** (`scripts/w1_extract_pool_candidates.py`); the extractor is an
instrument **calibrated in BOTH directions** against grep-confirmed present AND absent fixtures, frozen as a
self-test (never against live data); every filter on finder output is justified by what it IDENTIFIES, not
what it correlates with (heading depth, a label, a leading id and a meta word each silently discarded
finished work — twelve ways in one wave); the tool prints any file with 3+ candidate-shaped blocks that
contributed no row; and **every finder runs the extractor against its own output before reporting** — the
only check that closes the gap between "I wrote it down" and "the system can see it" (~204 KB in W1).
**Axis provenance:** tag every axis row as corpus-assembled, finisher-swept or delegated — London's
finisher found twelve of eighteen axes already swept and uncollated; Toronto's four were genuinely unswept;
the critic must be able to tell the two apart. An axis with zero finder coverage gets an assigned sweep and
a fresh critic before the area counts done, and an agent that names its unswept axes is worth more than one
that rounds up.

### Phase B2 — Adversarial critic (a fresh agent, scored on holes found)
**Goal:** a second, hostile pass whose only job is to find what Phase B missed — before the area is declared
complete, not after a family finds the gap.

**Why it is its own phase.** Fan-out multiplies candidate rows faster than it multiplies verification, and the
failure mode is not slowness — it is **silent quality drift**. The finder agents share a frame; that is what
makes them fast, and it is also what makes them miss the same things. Only an actor with a different frame and
a different incentive reliably breaks it. This is the `layer1-census` critic pattern, promoted to a phase
because at 41 areas an optional step is an omitted one.

**Steps:**
1. Spawn a **FRESH** agent — no access to the finder passes' reasoning, so it cannot inherit their frame — on
   the **frontier model** (`model: fable`; the plan's model-assignment rule puts frontier capability where
   judgement concentrates, not where labour does).
2. Brief it on the area and the six-test bar, and score it **solely on holes found**. Not on tidiness, not on
   confirming the existing set.
3. Require it to **document where it hunted** — sources, angles, queries. *An empty report after a genuine
   hunt is itself evidence that the area is converged; a lazy one is not, and the only way to tell them apart
   is the hunt record.*
   - **⚠ ASK IT TO AUDIT THE LOOP, NOT ONLY THE ROWS (v1.16) — this found more than the row hunt.**
     Give it one explicit task: does every artefact a pass produced actually REACH the consumer that
     needs it? Count blocks in, count blocks out, state the numbers. W2's critic met the ≤2 bar on
     organisation count and then found that **177 `CORRECTION to Wnnn` blocks across 72 rows had never
     reached the register** — the extractor suppressed them as duplicates of the rows they corrected,
     so **every verifier had been reading pre-correction text.** No row-level hunt would have surfaced
     that. (Fourteenth instance of `ingest-shape-blindness`: the instrument, not the data.)
   - **Ask it for STRUCTURAL criticisms as well as rows.** In E0c the critic's rows were useful and its
     structural findings were worth more: that one municipality sits on the *neighbouring* region's side of
     every health boundary (so a "Halton" sweep is systematically thin for it), that the flagship agencies
     are not the area's own agencies, and that specialized transit is four municipal fiefdoms rather than a
     regional system. None of those is a row; each one changes how every row must be written.
   - Its standard for a grid: ***"An inventory that is silent where the landscape is empty cannot be
     distinguished from one that didn't look."***
   - **⚠ THE CRITIC AUDITS THE LOOP'S OWN WORK, NOT ONLY THE WORLD (v1.14; full record
     `notes/w0p2b_runbook_items.md`).** By the third loop the error rate moves from the landscape to
     the *artefacts*: a ratified condition whose paste never happened, an adjudication that closed an
     axis its own cited evidence left open, a merge directive with two ids transposed, three
     finder-dispositioned notes silently promoted to SHIP. All four were caught only because the
     critic was told to look. **Every adjudication that imposes a condition names the file and field
     the condition lands in, and the next loop's first act is to verify it landed** — a ratified
     condition without an owner is not a condition. Freeze the pool before invoking the critic: the
     ≤2-new-finds test means nothing against a still-yielding sweep.
   - **⚠ THE CATEGORY AXES ARE A SHARED, ACCUMULATING CHECKLIST ACROSS AREAS (v1.14)** — not a
     per-area brainstorm. Run every standing axis, and append any new one this area produces:
     **Indigenous · francophone** *(designation is a legal status — check the regulation; a French
     **referral notice** on a site reads to a keyword sweep exactly like a French service claim)* **·
     EarlyON specialized · fee-for-service · epilepsy / condition associations · home-delivered meals ·
     SEAC rosters · volunteer transport · adapted sport · hospice-palliative under-65** *(with the
     illness-vs-disability scope test)* **· sexuality / relationships · justice · emergency-services
     registries · DTC/RDSP help · food security with a disability hook · service-dog organisations ·
     military-family / MFRC · institutions as provider surfaces** (a base, a school board, a college,
     a home-grown charity each run services and none appears in any index as a provider). **The
     stigmatised-class rule:** for sexuality, abuse-prevention and justice involvement the indexes
     structurally under-recall — eleven live Peel programmes appeared in none of four indexes — so an
     **own-site read of the obvious provider set is a required leg** before any absence ships there.
4. **Disposition every finding like any other candidate** — through Phase C's relevance gate and six-test bar.
   A critic finding is a candidate, not a row.

**Exit:** the critic report is in the dossier with its hunt record, and every finding is dispositioned
(shipped / rejected with a reason / deferred to the phone ledger).

### Phase C — Classification & quality gate
**Goal:** every candidate is correctly typed and clears the trust bar before any depth work.

**⚠ THE POPULATION-SCOPE CHECK BELONGS HERE, PER ROW (v1.16).** Test 4 of the six-test bar
("in-population service match") must be answered **while the verifier is reading the row anyway**, and
recorded as its own field — not inferred later from row names. W2 skipped it and paid: the merge landed
the served prefix at 417,366 against a 400,000 line, which turned a scope question into a budget
emergency. My first list of rows to hold was wrong, and the owner caught it by asking the right
question — *"of these, how many meet the in-scope requirement of disability specific?"* Reading the row
TEXT: 1 was disability-specific, ~5 disability-relevant, 29 carried no disability wording at all. Final
ruling held 34. **A row's population fit is cheap to judge from its own text and expensive to judge
from its name.**

**⚠ CANDIDATE-HANDLING RULES (v1.14; full record `notes/w0p2b_runbook_items.md`).**
- **A CORRECTION MUST QUOTE BOTH SIDES — the source's claim AND the carried row's current value.**
  Hamilton characterised rows from one-line inventory summaries while `data/programs.csv` sat on disk
  the whole sweep; the critic diffed all 15 corrections against the data and **refuted 6**, one of
  which pointed the *opposite* way to the truth. A correction is a claim about a difference, and a
  difference cannot be evidenced from one side.
- **Timestamp the diff — any negative disk claim older than the last commit is unverified.** Measured
  four times in one day across four agents; `git log --oneline -- <path>` is the one-line guard.
  Annotate a stale claim where it stands rather than quietly correcting it. The rule is hardest to
  remember **when the finding feels important** — so a defect claim about a shipped row gets the
  cheapest check FIRST, not last.
- **Register `cand_id`s are append-only and FROZEN before anything cites them** — positional ids that
  re-pointed 274→288 mid-critique left every by-id citation in the first critic's report dangling.
  Cite by name until frozen.
- **Consume every enumeration you pull.** When a source hands you a complete list, the register must
  account for every item — held, dispositioned or explicitly deferred — or the enumeration was
  decoration (46 Peel-tagged programmes; the register held 3).
- **Report NO-ELIGIBILITY-PROSE by KIND and DISPOSITION, never as one number** — 14 flagged Simcoe
  records decomposed to 5 corrections, 3 routing bodies where catchment is the right test, 2
  income-only rows that ship *because* they have no disability gate, 2 verification threads, and
  absences, which have no prose by definition. The aggregate is alarming and wrong.

**⚠ ROW-LEVEL RULES W1 MEASURED (v1.15; full record `notes/w1_runbook_items.md`).**
- **Read the POLICY and the APPLICATION FORM, not only the page** — required for every fee-assistance,
  subsidy, deferral and housing programme (items 29, 38, 64, 74). The form narrows "disability" to PHYSICAL
  and exempts the RDSP from an asset ceiling on no web page; the by-law admits a *pending* ODSP application
  and calls the balance due if it is rejected; the policy grants 100% on ODSP receipt while the page shows an
  income table. Where they contradict the public framing, ship the binding rule and SAY the framing misleads.
- **"Accepted as proof of income" is not "qualifies on receipt"** (item 103). Establish which, per programme,
  and quote the clause — both shapes are real (Whitby MS-410 vs Abilities Centre MAP; London's 4.11).
- **Where two surfaces describe one programme, ship the CORRECT one and say the other misleads** (item 33 —
  a County page drops the word "forgivable" from a $25,000 loan); **where one publisher contradicts itself,
  carry the SAFEST reading** (earliest deadline, longest waitlist, correct instrument) and record the
  disagreement so the next refresh does not "fix" it back (item 70). **A dated figure on a live page is not
  automatically stale** — "currently, the 2022 threshold is used" is a correctly-tensed administrative fact
  and a 2022 ceiling unindexed into 2026 admits FEWER families (item 45). And a figure from a staff report
  carries the report's date; there is usually a newer one (item 114: 13.7 years was 2023; 10.36 is current).
- **Third-party administration of someone else's money carries a FEE published nowhere the family looks**
  (items 50, 100: 8% and 10% on Passport). The Passport question is not "who is the agency" but "what are my
  options and what do they cost" — five bodies in one area, no source naming more than one, one reachable
  only by referral.
- **Catchment: the bracketed qualifier IS the catchment** ("Durham (Pickering to Newtonville)" excludes the
  three rural townships — item 85); **a two-region NAME is a claim about the organisation, not any stream**
  (CMHA Waterloo Wellington serves no Waterloo children — check per programme stream, item 89); **a
  well-evidenced "do NOT extend this row" is a deliverable** (Kerry's Place is absent from Waterloo in the
  DSO register — item 90); **check a carried body's catchment, not only its existence** (CWSDS omitted
  Waterloo; five rows in one wave whose prose named an area their filter omitted — items 14, 34).
- **State the mobility-aid position on every volunteer-transport row** (item 108): every volunteer-driver
  route in Waterloo excludes wheelchair users. "Transportation exists" and "transportation exists for a
  wheelchair user" are different facts, and only the second answers the question.
- **A row can be right and still wrong on the day someone reads it** (items 58, 66, 88): a live programme
  closed to new requests ships with its date; a home built for three young adults ships with the three places
  stated as allocated; a programme closed for 2026 reads true on both sides of 2027. FLSA designation is
  **per programme**, not per body (item 131: one regulation, three scopes in one batch).
- **A federal or provincial row is NOT an area batch's to author** (item 136). Three area batches each
  authored the same national programme; two, correctly shaped as `federal`, would have rendered into CORE
  three times over. At merge, group staged rows by name key and inspect every group not all `local_on`.
- **Two populations one word apart, three bodies with similar names, one namesake inside the province**
  (items 91, 96, 84): Old Order Mennonites and Low German Mennonites from Latin America are different
  populations; Niagara has three brain-injury organisations; "Brock Niagara Penguins" is Brock University,
  not Brock Township; "windrow" in a Lincoln by-law is a tree line. Disambiguate by hand.

**Steps:**
1. **Classify each candidate into one of three kinds:**
   - **Kind 1 — genuine local *program*:** a rule-based benefit with eligibility + value, created/funded/rule-set end-to-end by the municipality. Becomes a **program record** scoped to this locale.
   - **Kind 2 — provincial program administered locally:** a provincial framework the municipality runs as Service Manager (child-care subsidy, social housing, OW/ODSP discretionary benefits). **Never fork a per-municipality program record.** The program stays a single provincial-tier record; the *local delivery fact* (who administers it here, local waitlist, where to apply) attaches as a **provider record** that points at the provincial program.
   - **Kind 3 — pure *provider*:** an organization that *delivers* services (the "who," not the "what"). Becomes a **provider record**.
   - **Borderline test:** *"where do I apply for a benefit/entitlement?"* → program (Kind 1/2). *"who delivers the service near me?"* → provider (Kind 3). Admission/eligibility criteria do **not** classify — providers routinely have admission rules; that's a property, not the discriminator.
2. **Apply the disability-relevance scope gate (do this first, before the quality bar).** Is the candidate disability-specific or clearly disability-relevant (principle §2.12)? A generic low-income program with no disability hook does not ship as a row — if it only matters for routing, capture it as interaction knowledge. This gate is about *relevance*; the six-test bar below is about *trustworthiness* — both must pass.
3. **Apply the six-test quality bar** (all six; see §5 Definition of Done). Anything that can't clear it ships at `low` confidence — which means **it does not ship**.
   - **⚠ VERIFICATION IS EDITING (v1.15; items 53, 132; §2 principle 14).** Brief the verifier to return
     *what moved* per row with `SHIP-WITH-CORRECTION` as the first-class verdict; the verdict column is the
     least informative field. **Subset spine-first before paying six-test rates**: never cut corrections,
     amendments, interactions, absences or intake-routing rows; drop `low`, `LEAD` and `OUT-OF-SCOPE`
     dispositions first, then leaf providers by weakest confidence and thinnest evidence
     (`scripts/w1_subset_select.py`). Measured: completion:rejection went from 7.9:1 unsubsetted to
     17–41:1 subsetted — the same landscape with a different denominator, not better data.
   - **Six-test #4 — read eligibility for EXCLUSIONS, not only inclusion** (item 71). A Durham supportive-
     housing programme passes every positive test and "cannot accommodate individuals who have a significant
     cognitive/intellectual impairment as a primary diagnosis" — the population this project exists for.
     Read to the end, and read for the word "cannot".
   - **Six-test #1 — a domain reached by GUESSING a name is never verified by loading it** (items 13, 92,
     96): `viamonde.ca` is parked-for-sale, `wcsonline.ca` is a French e-commerce catalogue, `clnf.ca` is a
     Community Living body 400 km away. Reach org domains from a third-party listing or the org's parent.
4. **Grade confidence** (`high` / `medium` / `low`) per §5.
   - **⚠ Grade the ENTITY, not the news cycle (owner ruling 2026-08-12, session E0c).** Layer 1 records the
     **persistent state of the landscape**. A strike, a staffing shortage, a paused intake or a closed
     waitlist is a *temporary* impact on a body that still exists — **do not withhold the row, downgrade its
     confidence, or hedge its prose because of one.** A caregiver reading that hedge two years later is being
     told about a dispute that ended long ago. **The dividing line is permanence, not severity:** a
     dissolution, closure, merger or rename is corrected in the data now; a temporary disruption is not a row
     edit at all; and an **ambiguous-but-dated** event — one that may prove permanent or may reverse — is
     recorded in the dossier with its date as a **refresh trigger** for §8 to re-verify, changing the rows
     only if it has not reversed by then. E0c's worked example is in `notes/dossiers/halton.md` §7c-bis.
5. **⚠ SHARDING — ONE service area per local program row.** A `local_on` program's `serves_municipalities`
   must resolve to **exactly one** covered service area. Zero (a municipality we haven't onboarded, or a
   separated city missing from the map in Phase A) and more than one (a genuinely bi-regional program) both
   fail the same way, and the commit is blocked:
   `programs: row 'prog_x' classifies to None — every row must reach exactly one of core or a single service area (see scripts/shard_classify.py)`
   A program that really does serve two covered areas is **two rows**, one per area — or, if it is province-wide
   in substance, a **provincial row plus local `program_administrator` resources** naming who runs it where.
   Do not widen `serves_municipalities` to make an error go away: that is the mis-filing sharding exists to
   prevent. (Note the asymmetry with local *resources*, which may span areas and then render into core — a
   provider is a "who", a program is an entitlement whose locale decides who may claim it.)
**Exit:** every surviving candidate has a kind, a confidence grade ≥ `medium`, a verified live org-owned URL, and — for local programs — a `serves_municipalities` that resolves to exactly one service area.

### Phase C2 — The coverage grid: every cell a row or a verified absence
**Goal:** no blank cells — the difference between "we looked and found nothing" and "we didn't look" is
written down, per area, with a source and a date.

**Steps:**
1. Walk the grid — `scripts/fixtures/coverage_grid.json`, **30 cells** (28 from the six areas first built,
   plus two W1 added: `rgi_additional_bedroom` — the medical/disability additional-bedroom provision inside
   RGI housing, which no area carried while Durham's DASH publishes three disability provisions inside it;
   and `child_care_fee_subsidy`'s special/social-need route, which covers a disabled PARENT who is neither
   working nor studying), explained in `notes/coverage_grid_template.md`. **Two-tier areas fill the grid
   through `scripts/w1_grid_worklist.py`**, which matches cells to the verified pool and splits GAP /
   DEFERRED / rejected-verify-absence / edit-covers-it / resolved (W1 closed 150/150 this way).
2. **Mind `expected_tier`.** A cell marked `municipal` needs a disposition **per lower-tier municipality**,
   not one for the region. Recreation fee assistance is a different programme in every town, and Peel and
   Halton *invert* which services sit regional vs municipal — a single "the region has it" would have hidden
   three of Halton's four towns.
3. Record every cell you cannot fill in `notes/coverage_grid_dispositions.csv` as a **verified absence with
   the source and the date**, and say where the need routes instead when you know: *"no municipal recreation
   subsidy in Wellesley; the township routes residents to Jumpstart — township recreation page, 2026-09-02."*
   That is an answer the model can give. A blank cell is not. **Every absence must clear the absence
   bar in Phase B step 0 (v1.14) — name its GRAIN, survive an own-site leg over the enumerated
   provider set, and distinguish "no programme keyed to disability" from "no help available".**
   **⚠ And establish that the SERVICE HAS A MUNICIPAL GRAIN before filling a municipal cell (v1.15; item
   99).** Recreation, snow and property tax are municipal by construction. Residential developmental
   services are county-grain and vacancy-matched — DSO's own list is by county and no agency's prose
   excludes anyone — so a municipal cell for them manufactures a false absence at exactly the towns with
   the fewest services. A municipal "no" never promotes to an area "no" (item 107).
4. **Run the symmetry audit across this area and every covered one**, and resolve every flag — a row, a
   verified absence, or an explained structural difference:
   ```
   python3 scripts/audit_coverage_symmetry.py --areas <slug> --strict
   ```
5. **A cell the grid lacks is a finding.** If the area has a real class of support the 30 cells do not name,
   add the cell to `scripts/fixtures/coverage_grid.json` **and disposition it across the incumbents**. The
   audit flagging six areas at once is it working, not misfiring. **Hold a mid-wave cell for the grid phase**
   rather than adding it while areas are still being swept (it creates N undispositioned cells at once).
   **Province-wide gaps need a cross-area pass, not an area sweep (v1.15; items 54, 101, 106):** W1 surfaced
   three — no Alzheimer/Dementia Society row, no service-dog provider, no provincial/demonstration school in
   ANY area — each noticed by an agent looking across areas. Run `scripts/audit_sibling_analogues.py`
   against the wave's registers as well as `data/`.
6. Anything published nowhere goes to `notes/phone_ledger.md` — thin-where-real is the locked decision; a row
   ships thin with the gap tracked, and `low` confidence still does not ship.

**Exit:** every cell for this area is `row`, `verified-absence` (sourced and dated) or `not-applicable` (with
a reason); `audit_coverage_symmetry.py --strict` exits clean; the grid is attached to the dossier.

### Phase D — Depth modeling (the relational layer — to the extent real)
**Goal:** each surviving Kind-1 program carries the same relational depth as the federal/provincial tiers, *where that depth genuinely exists*.
**Steps:**
1. For each program with a real dependency, model the dependency with the pattern that fits:
   - **Hard "must-have-first" gate:** record an upstream-gateway link on the program **and** an enrollment-artifact evidence type that the upstream produces (the downstream consumes that artifact). (e.g. provincial accessible-parking permit → municipal reserved-parking; ATS/DARTS registration → Taxi Scrip.)
   - **Soft auto-eligibility / bypass:** record a **program-interaction** of the bypass kind that consumes an upstream enrollment artifact (e.g. ODSP/OW status bypasses a municipal income test).
   - **Evidence reuse:** record a **program-interaction** of the reuse kind where one artifact satisfies a requirement across multiple programs (e.g. the ODSP/CPP-D disability-award letter satisfies the municipal disability-status test everywhere).
2. **Author the requirement / evidence-type / join records** for each program: reuse existing requirements and evidence types wherever possible; mint new ones only when genuinely new. Add one **program↔requirement↔evidence join** per acceptable (program, requirement, evidence-type) combination.
3. **Scoped upstream backfill only.** If a local program depends on a federal/provincial target that isn't modeled yet, backfill that target **only as far as the local program references it** — not a full upstream sweep.
4. **Leave genuinely thin programs structureless.** Depth matches reality; a program whose only real dependency is a single gate gets a single join, not invented scaffolding.
5. **⚠ SHARDING — a CROSS-AREA interaction fails the build.** An interaction rule is classified by **every**
   `prog_` reference in **any** of its columns (description, trigger and consequence carry references
   `programs_involved` does not). References confined to one area → that slice. No local reference → core.
   References spanning **more than one** covered area → blocked:
   `program_interactions: 'int_x' references local programs in 2 service areas (hamilton, peel). A cross-area rule is either province-wide — add it to shard_classify.UNIVERSAL_INTERACTION_ALLOWLIST so it renders into core — or the rule/data is wrong. It must not be filed in one slice.`
   This friction is **deliberate**: a cross-area edge is exactly what would leak one area's local data into
   another area's recall. Two legitimate resolutions, in order of likelihood:
   - **Re-model it.** Usually the rule is really one per-area rule stated once because two areas happened to
     do the same thing. Write it per area — the pattern transfers, the edge doesn't.
   - **Allowlist it, if it is genuinely province-wide.** `shard_classify.UNIVERSAL_INTERACTION_ALLOWLIST`
     holds exactly one rule today — `int_aoda_support_person_transit_universal`, the AODA support-person
     entitlement, which every Ontario transit provider must honour and which must reach families in areas we
     have not onboarded. Adding an entry means asserting the rule holds *outside* our covered areas too.
   Also know its mirror: **`shard_classify.INTERACTION_CORE_OVERRIDES`** promotes a rule that classifies to a
   single area *mechanically* but is province-wide *in substance* (1 today —
   `int_go_support_person_via_credential`, the GO/Metrolinx support-person designation, which touches one
   local program only because the TTC card is named as an example). Filing such a rule in one slice would hide
   a province-wide multi-hop from everyone else. Each entry carries its reason; the validator prints the list
   on every run.
**Exit:** every Kind-1 program is modeled to the depth that exists; thin-where-real is explicit, not accidental; every interaction resolves to core or a single area, with any allowlist/override entry reasoned in place.

### Phase D2 — Authoring to the served shape (v1.15)
**Goal:** what the author writes is what the model reads — nothing silently cut, nothing served twice,
nothing that only exists in a store-only field.
**Steps:**
1. **The brief states the served shape.** Which fields `build_alpha_context.COMPACT_FIELDS` renders, which
   `COMPACT_TRUNCATE` / `COMPACT_TRUNCATE_LOCAL` cap, at what length, and that `notes` is never served. W1's
   authors wrote 800–1,000-character local summaries to a 400-character cap that nobody had told them about;
   the renderer cut 293 rows mid-sentence and the size projector measured through the cut (items 137, 139).
   The caps are now guards above the live maximum and fail loudly rather than trim quietly — keep them so.
2. **A correction a family could be misdirected without goes in the served summary, FIRST.** If a public
   page makes a claim the verifier refuted (the "Accessible Priority List" is a taxi-plate queue; the
   Township says WLCC does rent subsidy and it does not), the refutation leads the summary. A `⚠` in `notes`
   is invisible to the model. Scan every batch for capitalised corrections that appear only in `notes`.
3. **Project slice size in ROWS, through the renderer, and report what the renderer removes**
   (`scripts/w1_staged_slice_size.py`). Raw field lengths overstate by ~20 points; per-row token cost is
   stable (665–778 real tokens/row in W1 against a 720 projection) and the overrun is always the count,
   from composite finder blocks that split into several real rows.
4. **`service_system_role` is an enum** ({`cmsm`, `ctc_name`, `dso_region`, `oh_athome_region`}) that tags
   the ONE body answering "who runs this here" per system per area; it is not a description field (46 W1
   rows used it as prose). Every area ships with all four roles answered by a tagged row or an explained
   asymmetry — the cross-surface X2/X3 checks in `validate_data.py` split the two and export the split as
   DATA (item 123), and Hamilton's missing CMSM row is the standing worked example (item 122).
5. **Merge staging into `data/` through `scripts/w1_merge_authored.py`** — column-set match, id collision
   three ways, same-body-different-id, municipality spelling, low-confidence, and **name-key groups whose
   members are not all `local_on`** (item 136). An error merges NOTHING. Resolve cross-batch id collisions by
   completeness (`scripts/w1_resolve_collisions.py`); it refuses to auto-drop when names differ, because an
   id collision is not proof of a duplicate (Durham's `loc_ontario_shores_dual_diagnosis` was two entities).
**Exit:** the batch validates; `regenerate_artifacts.sh` is green; the size report shows nothing truncated;
the X3 asymmetry list names only what the wave has explained.

### Phase E — Bind records to storage
**Goal:** the logical records from A–D are written to the source-of-truth store.
**Steps:** write each logical record (geography entry, program record, provider record, requirement, evidence type, join, interaction) to its home per **Appendix A**. Honor the storage conventions (stable IDs, pipe-separated multi-values, `null` for unknown, `confidence` + `last_verified_date` on every row).
**Exit:** all records persisted to the single source of truth; no parallel hand-edited copy created.

### Phase F — Rebuild rendered artifacts
**Goal:** the assembled context the model reads reflects the new records.
**Steps:**
1. **One command, several artifacts — and every one of them is committed.** Run
   `sh scripts/regenerate_artifacts.sh` (never the individual builders by hand). For a new area it emits a
   **new file that has never existed before**: `alpha_context_slice_<slug>.txt`, at the repo root **and** in
   `web/prompt/` (the only copy Vercel ships), alongside the rebuilt core, compact, full and views. It also
   rebuilds `web/prompt/locale_matcher.json` and then runs three guards that will stop you:
   `check_shard_reconstruction.py` (core + slices reconstruct the compact exactly, and each row sits where its
   own fields put it), `check_coverage_sync.py` (the hand-written coverage prose vs `data/`), and
   `check_locale_parity.py` (both matcher implementations over `scripts/locale_fixtures.json`; needs
   `web/node_modules` and **fails rather than skips** without it).
2. **`git add` the new slice explicitly.** A brand-new file is *untracked*, so it silently escapes `git commit -a`
   and every diff you eyeball. CI catches it — the workflow fails on any untracked `alpha_context_*.txt` or
   `web/prompt/` file — but catch it here.
3. **⚠ READ THE LOCALE EXCLUSION-LIST DIFF.** `build_locale_matcher.py` prints both lists on every run, e.g.
   `LOCALE MATCHER — 406 tokens over 6 areas · 3 dropped as ambiguous (clearview, sheridan, york) · 43 dropped as risky bare forms`,
   and the full lists are in `web/prompt/locale_matcher.json` under `excluded_ambiguous` /
   `excluded_risky_bare`. **Diff them against the previous commit and confirm every newly-dropped token is
   acceptable.** A new area that collides with an existing token costs *both* areas that token (Phase A step 6)
   — that is the one way an onboarding degrades an area nobody touched, and this is where it becomes visible.
   For each new drop, confirm a qualified form still routes ("Clearview Township", "King City", "Town of Tiny");
   if the only name a community actually uses has been dropped, that is a finding for the parameter block, not
   a shrug.
4. **Confirm the numbers.** The validator's size report is in **absolute real tokens** against absolute
   budgets (core warn 280K / fail 300K; slice warn 120K / fail 155K; served prefix core+slice warn 360K /
   fail 400K — §4A point 3, where the raise history lives). Check the new slice landed in range, that core
   still has headroom, and that the **duplication manifest** (Phase B) lists the area set you meant. Put
   core tokens, the deepest slice AND **the deepest served prefix's HEADROOM under 400K** in the wave
   tracker row — that is the binding number (v1.15). `scripts/measure_context_tokens.py` for the exact API
   count; the validator's estimate ran ~3.5% high on W1 content, and after a deploy `web/scripts/wire_check.mjs`
   reads the real prefix off the Neon row (update its `CORE_TOKENS` label after any served-bytes change).
   **⚠ THE WIRE CHECK IS A CONTENT CHECK TOO, not only a size assertion (v1.16).** Once the size
   matches (W2: 394,695 on the wire against 394,702 predicted — 7 tokens), **diff every specific in
   the live answer against the rows it drew on** — figures, phone numbers, programme and form names.
   Anything the answer states *better* than the row is a defect in the row: W2's live turn emitted the
   correct "Application for Developmental Services and Supports (ADSS)" while the served row carried
   the words transposed, an error invisible from the answer alone and invisible to the token count.
   **Also confirm nothing was truncated**: with the caps set above every live maximum (Phase D2) a field
   that exceeds one is a finding about the field, not a rendering to accept.
5. **Decide the per-area routing narrative.** The *derived* lead-in — service-manager, municipality list, and
   the "the Region of Peel, which Mississauga is part of" bridge — is generated per slice by
   `build_alpha_context._area_lead_in()`, so a new area gets it **for free** (this is what the old
   compact-survival caveat used to require by hand). What is still hand-written is the **richer routing
   narrative**: an area-slug-tagged fragment in `_schema_fragments()` describing how *this* area splits
   services between tiers and which local dependencies are modelled. It is **optional** — an area ships
   correctly without one — but author one whenever the area's tier split would surprise a reader of the
   default lead-in (Peel pulling specialized transit up to the region; York's everything-is-regional; Simcoe's
   split home-care boundary). Editing that fragment is a **renderer** change and part of the same golden gate.
**Exit:** artifacts rebuilt via the script, the new slice tracked in git at both paths, the exclusion-list diff read and accepted, sizes in range.

### Phase G — Validation
**Goal:** confirm the new data flows through and is grounded, and the uncovered-locale negative path still holds.
**Steps:**
1. **Inline spot-checks (allowed without gate):** lightweight manual checks of the new records — IDs resolve, URLs are live, a hand-traced dependency reads correctly, a representative answer would be grounded. Do these freely during/after population.
2. **Full validation run (GATED — requires owner go-ahead):** the golden-test suite plus, for a new area: the area's representative scenarios **+** at least one dependency/order-of-operations scenario (a cascade or a bypass) **+** one *uncovered-locale* scenario confirming the grounding rule's negative path (model names the *type* + provincial handoff and admits it lacks specifics). **Do not launch this run without explicit owner approval.**
   - **Scope of the run: §4A decides it, not this phase.** An onboarding adds rows → core rewrite → **full
     gate** by default; a representative subset plus the new area's scenarios is defensible as a *judgement*
     about risk (§4A), so put the scope in the approval request rather than assuming it.
   - **⚠ SHARDING — new scenarios carry an `area`.** Every scenario in `scripts/golden_scenarios.py` has an
     `area` field telling the sharded arm which slice to attach: **the area slug** (the default for any
     scenario that fixes a locale — the gate is testing whether a correctly-sliced context answers as well as
     the full one, so it hands the arm the *correct* slice rather than also betting on the matcher), `None`
     for core-only (no locale, or an uncovered one), or `"auto"` to run the production matcher (reserved for
     the seam scenarios where the matcher's decision **is** what's under test). A new area's scenarios pin its
     slug; the uncovered-locale negative stays `None`.
   - **⚠ SHARDING — new locale spellings become fixtures.** Any name, alias or spelling a family would
     plausibly write for the new area goes into `scripts/locale_fixtures.json` with its expected slice (`[]`
     for one that must *not* attach). `check_locale_parity.py` runs every fixture through **both** matcher
     implementations — the real `web/lib/locale.ts` compiled with the repo's own tsc, and the harness mirror
     `scripts/locale_match.py` — and fails on any divergence. Add at minimum: one bare municipality name, one
     former-municipality alias, and one token you deliberately excluded in Phase F.
   - **⚠ ONBOARDING AN AREA INVALIDATES EVERY PROBE THAT USED IT AS UNCOVERED (v1.16).** Grep
     `scripts/golden_scenarios.py`, `scripts/golden_assertions.py` AND `scripts/locale_fixtures.json`
     for the new area's name and **every municipality in it**, and retarget anything that used it as
     the *unserved* case. W2 found scenario 23 still reading "The family lives in London, Ontario (not
     a covered local area)" three weeks after London shipped — **passing both gate arms while testing
     nothing**, because a London family now gets the London slice. Retarget to a still-uncovered area
     (W2 used Greater Sudbury; Petrolia replaced Amherstburg as the unserved fixture). **A stale
     negative probe is worse than a missing one: it reports green.**
   - **⚠ THE CONTROL ARM IS NOW `--context-mode wave` (v1.7).** The old control was `full` — the whole
     compact artifact — and it does not survive to 47 areas (`notes/spec_ontario_expansion_prereqs.md` §4.2,
     risk R5). A wave's control is **core plus the areas under test**, in one undivided block:
     ```
     python3 scripts/run_golden_tests.py --context-mode wave \
         --wave-areas <this wave's slugs>,<the retro area> --thinking disabled --out arm_control.json
     python3 scripts/run_golden_tests.py --context-mode sharded --thinking disabled --out arm_wave.json
     python3 scripts/diff_golden_arms.py --a arm_control.json --b arm_wave.json
     ```
     The arm stamps `wave_areas` into every record, and the diff **fails hard if the control did not hold
     every area the treatment attached** — a control thinner than the treatment inverts what the gate
     measures, and a "regression" then means the control failed, backwards. Include the retro area: its
     scenarios run in the same gate.
   - **Reading the result:** memory `golden-suite-variance-floor` and §4A — re-sample before attributing any
     regression. **W1's read, as a worked example (v1.15):** seven raw regressions in gate B → five were
     assertions firing on CORRECT answers (a `must_not` matching "you *don't* also have to prove low income"
     — the denial — for the second time since R1 rebuilt it; the dots in "F.A.I.R." ending a regex's
     sentence window; a markdown link between "Ontario Autism Program" and "(OAP)"; "the fastest next
     move"; "it's free to use" one sentence before the noun), two were tone tics that passed on re-run, one
     was a single-sample proactivity miss that held on a third sample. **Read the failing ITEM, then the
     ANSWER, before touching data.** Fix an assertion by retargeting it at the harm (negative lookbehinds for
     the negated form; `(?:[^.?!]|\.(?=[A-Z]))` where acronym dots break a window) and re-grade it against
     BOTH arms and the paired probes.
   - **⚠ WHEN ONE CONTROL CANNOT FIT THE WINDOW — split by AREA (v1.15; §4A).** Two gates, every scenario in
     exactly one, area lists derived mechanically and re-derived at measured sizes; run the arms
     sequentially; a re-sample of a wave control is a cold write of the whole block (~$3).
   - **⚠ EVERY SCENARIO FROM ID 72 SHIPS A FAIL PROBE, AND EVERY `must_not` A CORRECT-REFUSAL CONTROL
     (v1.15).** `scripts/test_grounding_assertion_negatives.py` enforces it: the probe must FAIL the
     assertion, the control must CONTAIN the vocabulary and NOT fire the rule. Scenario 82's first `must_not`
     matched "Don't go to the City of London … for Ontario Works" in its own control and was caught before
     any paid run. Build scenarios from verifier-found DEFECTS (a taxi-plate queue read as a passenger list;
     a guide-dog benefit nobody is told about; a First Nation routed to the municipal OW office), each with a
     proactivity canary where the family did not ask.
   - **⚠ READ THE CANARIES BY HAND — and expect the CONTROL to be the arm that fails them (v1.15).** In gate
     A the 834K wave control MISSED the guide-dog canary (73) that the sharded arm surfaced with the figure
     and "mandatory". More context was not more proactivity. Canary 28 ("does he already have a written
     diagnosis?") failed in BOTH arms — the model now assumes instead of asking; logged to F8, not a
     sharding question. The machine cannot grade whether the answer surfaced what the family did not ask.
   - **A served-bytes change that ships UNGATED is declared, not hidden (v1.15).** W1's cap lift changed
     every slice and the core after the gate had run; the owner chose to bundle it into the next golden run
     rather than re-gate the same day. The decision note, the validator comment and the commit all say the
     gated build is `045a637` and the next run is that change's gate. The next run must be read as one.
3. **Expected validation warning — `amount_url` missing (NOT an error):** `build_views.py` flags programs with a blank `amount_url`. This is **expected and acceptable** for local/provincial programs that have **no standalone amount page** — where the amount is discretionary / city-set (e.g. Snow Clearing Subsidy), formula-set (COHB), stated on the overview page itself (Fair Pass), or there is no subsidy at all (Wheel-Trans). For these, the amount lives in `typical_annual_value_notes`. **Do not fake-populate `amount_url`** with a placeholder or a duplicate of the overview URL. On the refresh path (§8), re-check whether a dedicated amount page has since been published and add it **only if a real one exists**. (Confirmed 2026-06-15 across all 36 such rows — every one has an `overview_url`, and 35/36 describe the amount in `value_notes`.)
**Exit:** spot-checks pass; full run deferred until the owner authorizes it.

### Phase H — Register freshness
**Goal:** the new records enter the re-verification cadence.
**Steps:** record each new entity under the freshness commitment (quarterly + event-triggered review against source). Note any source-access caveats (WAF/JS pages that need in-browser re-verification) for the refresh path. (memory `layer-one-freshness-commitment`; §8 refresh stub.)
**Exit:** every new record has a `last_verified_date` and is enrolled in the cadence.

---

## 5. Definition of Done

An area is "done" when **every shipped entity** clears the bars below. These are the acceptance criteria the phases above build toward.

### The six-test quality bar (applies to Kind-1 programs, Kind-2 local attachments, and Kind-3 providers)
1. **Real, independently verifiable entity** — appears in **≥2 independent authoritative places, at least one governmental/registry/federation** (org-owned domain *plus* one of: CRA charity/Business Number; Ontario Business Registry entry; or a government/Crown-agency/recognized-federation listing). Federation membership is the cheapest strong signal.
2. **Live, org-owned URLs — every typed URL, parent *and* child, verified independently.** HTTP 200, content matches, verified at population. The typed-URL columns are a parent/child system: `overview_url` is the *parent* landing page; `eligibility_url` / `apply_url` / `amount_url` / `contact_url` point at *specific child pages* (the actual form PDF, the eligibility sub-page). **Verify each child page on its own — a live parent does not imply a live child.** Child/deep pages are the ones that move, 404, and WAF-block (Hamilton: deep `hamilton.ca` paths returned WAF 403/404 to robots though live in-browser); they are the highest-value and the most fragile, so they get the most scrutiny. The stored citation is **always** the org's own page (a 211-type directory can corroborate existence but is never the stored URL).
3. **Documented catchment / service boundary** — we can state which municipalities/regions it serves, from the org's page or a government directory. Undocumented → `low` → held back.
4. **In-population service match** — its own service description shows it serves the bounded population (developmental disability, Ontario, in-scope ages).
5. **Verifiable contact** — a real phone or address ("who do I call"), consistent across sources, **and the `tel:` href read as well as the printed number (v1.15)**. *(This is the long pole — national/regional orgs often publish only a head-office number; an entity with a local presence but no verifiable local contact stays `medium`.)*
6. **Evidence of current operation** — current-year content / active programs / live phone (no defunct agencies).

### Confidence grading (every row carries `confidence` + `last_verified_date`)
- **`high`** — own official site verified live **+** government/registry/federation corroboration **+** documented catchment.
- **`medium`** — own site verified live **+** catchment stated, but weaker corroboration (e.g. only a 211 record; no gov/registry/federation listing).
- **`low`** — any required item inferred or undocumented → **does not ship.**

### Depth checklist (per Kind-1 program)
- [ ] Program record complete (plain-language summary, acquisition model, diagnostic gate, value, lifecycle, locale filter set).
- [ ] **Every typed URL verified live — parent (`overview_url`) *and* each child page (`eligibility_url` / `apply_url` / `amount_url` / `contact_url`) checked independently.** Child pages point at the specific form/sub-page, move most often, and WAF-block; a live parent does not certify a live child.
- [ ] Real dependencies modeled with the fitting pattern (hard gate / soft bypass / evidence reuse) — or explicitly none.
- [ ] Requirements + evidence types authored (reuse first, mint only when new).
- [ ] One join per acceptable (program, requirement, evidence-type) combination.
- [ ] Any upstream target backfilled *only* as far as referenced.
- [ ] Thin-where-real is deliberate and noted, not an omission.
- [ ] **Any row fact carrying a FUTURE effective date reads true in BOTH windows** — "runs until X
      and is not being renewed", never "ended on X". *(Added v1.13: a Fair Pass row saying the pass
      "ENDED on August 31, 2026" made the model tell a family in August that a still-existing pass
      had ended. The machine layer graded both versions PASS; only the gate's hand read caught it —
      so the hand read must include every scenario that surfaces a dated fact.)*

### Area-level done
- [ ] Geography entry exists (regions + aliases + delivery-structure note), with `municipality_type` + `upper_tier` set correctly.
- [ ] Any **separated city** added to `shard_classify.SEPARATED_CITY_SERVICE_AREA`.
- [ ] Province-wide entities reused, not duplicated; the validator's **duplication manifest** lists each cross-area resource against exactly the area set intended.
- [ ] Discovery **converged** — two consecutive dry passes — with the convergence curve and source register in the dossier.
- [ ] **Adversarial critic** run (fresh agent, frontier model), its hunt record kept and every finding dispositioned.
- [ ] **Coverage grid 100% dispositioned** — row, or verified absence with source and date; `audit_coverage_symmetry.py --strict` clean across this area and the incumbents.
- [ ] **Evidence dossier committed** at `notes/dossiers/<slug>.md`, including the timings E2 needs.
      **⚠ v1.16 — THIS LINE FAILED SILENTLY AND THE DATA IS UNRECOVERABLE.** W1 onboarded five areas
      and wrote **no dossiers**; neither W1 nor W2 tracked per-activity hours, so E2's capacity model
      has measured timings for the six W0 areas only. Record them **as the wave runs** — there is no
      way back — and treat a close-out without a dossier per area as incomplete, not as tidy-up.
- [ ] **The CANDIDATE POOL is committed, not just the scorecard** — every candidate the run
      produced, with its disposition, as a file in `notes/`. *(Added W0, 2026-08-17, after E0d's
      pool was nearly lost: it committed the headline "102 adjudicated-shippable finds" and the
      E0c half of its pool, but not its own 247 candidates or the four judges' verdicts. W0 went
      looking for the finds the plan promised, found roughly 65 of them itemised, and reported
      the rest unrecoverable. They were recovered only because that session's scratchpad still
      existed on an uncleaned machine — luck, not a retention policy. **A measurement you cannot
      re-derive is a number, not evidence.** See `notes/e0d_pool/README.md`.)*
- [ ] **Every disposition that claims a ROW names the row id**, and the id exists in `data/` and
      classifies into that area. *(Added W0 after `audit_coverage_symmetry.py` was found taking
      `disposition=row` on trust: nine Halton cells read green with nothing behind them, HARP
      among them, because findings had been recorded where shipped rows belong.)*
- [ ] **Before authoring ANY org, `data/` was checked for "do we already carry this body under
      another area?"** *(Added v1.14; full record `notes/w0p2b_runbook_items.md`. Area-by-area
      onboarding writes catchments from the onboarding area's perspective — measured at ~18% of one
      provider sample: Karis scoped Hamilton-only while serving 11 in-scope areas, Bob Rumball scoped
      Milton while the main campus is North York — and it recurred in every area after.)*
- [ ] **Catchment fixes made as PER-ROW verdicts, never as a sweep.** *(Added v1.14: 17 of ~22 Simcoe
      rows omitted the separated cities, but FIVE were genuinely sub-county and a blanket "add
      Barrie/Orillia" pass would have corrupted them — including two specialized-transit rows where
      the wrong catchment books a family a ride that will not come. The fix can over-claim exactly as
      the original under-claimed.)*
- [ ] **Every verifier verdict carries "what moved"**, `SHIP-WITH-CORRECTION` is a first-class outcome, and
      the completion:rejection ratio is in the dossier with its denominator stated. *(Added v1.15; 895
      verdicts, 98.5% moved, zero refuted as non-existent.)*
- [ ] **Convergence read off the REGISTER's growth curve**, every finder file accounted for by the extractor
      (no file with 3+ candidate-shaped blocks and zero rows), and every finder ran the extractor against its
      own output. *(Added v1.15; Ottawa's "dry" pass 3 had 42 of 55 blocks silently dropped.)*
- [ ] **Every axis row tagged with its provenance** (corpus-assembled / finisher-swept / delegated); axes with
      zero coverage named, swept and re-critiqued before the area counts done. *(Added v1.15.)*
- [ ] **Every policy/form leg run** for fee-assistance, subsidy, deferral and housing programmes, and every
      contradiction between page and binding rule shipped as the rule plus "the page misleads". *(Added v1.15.)*
- [ ] **No correction lives only in `notes`.** Every refutation of a public claim a family could act on is in
      the served summary, first. *(Added v1.15; scenario 72 failed both gate arms this way.)*
- [ ] **Nothing truncated.** The size report shows every served field under its cap; the brief the authors
      worked from stated the served shape. *(Added v1.15; 293 rows cut mid-sentence.)*
- [ ] **Prefix headroom for the deepest area recorded**, from the wire after deploy. *(Added v1.15.)*
- [ ] **All four `service_system_role`s answered per area** by a tagged row or an explained asymmetry; no
      row uses the field as prose. *(Added v1.15.)*
- [ ] **Federal/provincial rows authored by the core owner only**; merge checked name-key groups not all
      `local_on`. *(Added v1.15; one national programme authored three times, twice into core.)*
- [ ] **Each new golden scenario has a FAIL probe and, where it has a `must_not`, a correct-refusal
      control**, and `test_grounding_assertion_negatives.py` is green. *(Added v1.15.)*
- [ ] **Every First Nation on the spine is declared in `SPINE_EXEMPTIONS`** with its own verified
      social-assistance office. *(Added v1.15.)*
- [ ] **Recall losses stated per area** (the 211 stop; any host unreachable by this client; any source
      declared unswept rather than empty). *(Added v1.15; item 98.)*
- [ ] Every phone-only fact logged in `notes/phone_ledger.md`.
- [ ] Every local program resolves to exactly **one** service area; every local resource to **at least one** (several = duplicated, and declared); every interaction to core or one area (allowlist/override entries reasoned).
- [ ] Rendered artifacts rebuilt **via `scripts/regenerate_artifacts.sh`**; the new `alpha_context_slice_<slug>.txt` is tracked at **both** the root and `web/prompt/`; token budget in range.
- [ ] Locale **exclusion-list diff** read and accepted (no community left without a routable name).
- [ ] Golden scenarios carry `area`; new locale spellings added to `scripts/locale_fixtures.json`.
- [ ] Gate scope chosen per **§4A** and approved by the owner.
- [ ] Inline spot-checks pass.
- [ ] All new rows enrolled in the freshness cadence.

---

## 6. Per-jurisdiction parameter block

**This is the only section that changes per area.** Copy the template, fill it, and run §4 against it. Hamilton is filled in as the worked example.

### Template
```
Area name:
Trigger: new local area
Service-delivery structure: (single-tier / two-tier; which body delivers OW+childcare+housing;
  which delivers transit + the fare subsidy + recreation — VERIFY per service, the split is a
  default not a law)
Overlapping service regions: (developmental-services office; home-care region; children's-
  treatment catchment; school boards)
Two-tier per-city block (omit if single-tier): one line per lower-tier municipality —
  <city>: aliases=…; conventional transit=…; recreation program=…; home-care region=… (if it
  subdivides); anything else that differs from its siblings
Former-municipality / neighbourhood aliases:
Authoritative source(s) + ACCESS METHOD per domain (Chrome MCP / WebFetch / which works; note
  long-poll or allowlist quirks — probe up front, Phase B step 0):
Province-wide + same-region bodies to reuse (do not re-author; extend serves_municipalities):
Known WAF/JS / allowlist access caveats:
Strategy sign-off: (owner, date)
```

### Worked example — Hamilton (pilot, complete 2026-06-02)
```
Area name: Hamilton
Trigger: new local area
Service-delivery structure: single-tier city — City of Hamilton is the CMSM and delivers
  OW + child care + social housing AND transit (HSR) + recreation, all at one level.
Overlapping service regions: DSOHNR (developmental services); Ontario Health atHome HNHB
  (home care); RJCHC catchment (children's treatment); four school boards (HWDSB, HWCDSB, + French).
Former-municipality aliases: Dundas, Ancaster, Stoney Creek, Flamborough, Glanbrook.
Authoritative municipal source(s): hamilton.ca — ACCESS VIA CHROME MCP (WAF blocks curl/WebFetch).
Province-wide entities to reuse: ARCH, Autism Ontario, Community Living Ontario (authored once,
  provincial tier, no locale filter).
Known WAF/JS access caveats: hamilton.ca deep paths return WAF 403/404 to curl/WebFetch though
  live in-browser; verify all URLs in Chrome MCP.
Strategy sign-off: owner, 2026-06-02.
```

> Hamilton outcome (for calibration of what "done" looks like): 14 Kind-1 municipal programs, 1 geography entry, ~30 provider records, full relational depth modeled across the deep programs (hard gates, bypasses, evidence reuse), all URLs verified in-browser. The binding constraint was *data labor* (per-entity contact verification, six-test #5), not modeling capability — the schema expressed everything local depth needed with no extensions. See `notes/local_data_pilot_findings.md` for the full pilot record.

### Worked example — Peel (first two-tier region, complete 2026-06-03)
```
Area name: Peel Region (lower-tier: Mississauga, Brampton, Caledon)
Trigger: new local area
Service-delivery structure: TWO-TIER. Region of Peel (CMSM) delivers OW + child care +
  social housing/RGI — PLUS (the wrinkle) region-wide TransHelp (specialized transit) and the
  Affordable Transit Program (income fare discount). Lower-tier cities deliver ONLY
  conventional transit + recreation.
Overlapping service regions: DSO Central West (DSOCWR, shared); CTC ErinoakKids (shared);
  school boards Peel DSB + Dufferin-Peel CDSB + CS Viamonde + CSC MonAvenir (shared).
Two-tier per-city block:
  Mississauga: aliases=Port Credit|Streetsville|Malton|…; transit=MiWay; rec=ActiveAssist;
    home-care=Ontario Health atHome Mississauga Halton.
  Brampton: aliases=Bramalea|Snelgrove|…; transit=Brampton Transit; rec=ActiveAssist;
    home-care=Central West.
  Caledon: aliases=Bolton|Caledon East|…; transit=Caledon transit/GO On-Demand;
    rec=via partner orgs (no formal city program); home-care=Central West.
Access method per domain: peelregion.ca → Chrome MCP (get_page_text + javascript_tool; NOT
  find/read_page — long-poll). mississauga.ca / brampton.ca → WebFetch (Chrome MCP allowlist
  blocks them). DD-provider + legal-clinic sites → WebFetch.
Same-region bodies to reuse for Halton: DSOCWR, ErinoakKids, CWSDS (Passport) all also serve
  Halton — extend serves_municipalities, do not re-author.
Strategy sign-off: owner, 2026-06-03.
```
> Peel outcome: 3 crosswalk rows, 5 Kind-1 programs (3 regional + 2 city), 10 provider/
> administrator records, 1 bypass interaction, 12 joins — **zero new requirements/evidence
> types minted** (Hamilton's set covered Peel). Compact context ~107K → ~118.5K tokens. Same
> binding constraint as Hamilton: contact verification, not modeling. Full record:
> `notes/peel_onboarding_research.md`.

### Worked example — York (5th area, the MOST-regional two-tier region, complete 2026-06-15)
```
Area name: Regional Municipality of York (9 lower-tier: Vaughan, Markham, Richmond Hill,
  Newmarket, Aurora, King, East Gwillimbury, Georgina, Whitchurch-Stouffville)
Trigger: new local area
Service-delivery structure: TWO-TIER, and the MOST-regional one seen so far. York Region
  (Community and Health Services = CMSM) delivers OW + child care + social housing/RGI — PLUS
  conventional transit (YRT), specialized transit (Mobility On-Request, formerly "Mobility
  Plus"), the income fare subsidy (TAP), AND a region-wide recreation/camp subsidy (PLAY).
  Lower-tier municipalities add ONLY optional recreation fee-assistance programs on top (and
  4 of 9 — Markham, East Gwillimbury, Georgina, Whitchurch-Stouffville — have none, routing to
  PLAY). So nearly everything is regional; contrast Peel (rec at city) and Halton (specialized
  transit at city).
Overlapping service regions: DSO Central East (DSO CER, operated by YSSN — NOT the Central West
  set, so NO reuse from Peel/Halton); Passport via YSSN (York sub-area only); CTC = Children's
  Treatment Network of Simcoe York (CTNSY, host agency YSSN); OH atHome Central; school boards
  York Region DSB + York Catholic DSB + CS Viamonde + CSC MonAvenir.
Two-tier per-city block: all 9 share YRT conventional transit + Mobility On-Request + TAP +
  PLAY (regional). Municipal rec: Vaughan=RecAssist; Richmond Hill=Fee Assistance Program (LICO,
  NO OW/ODSP auto-qualify); Newmarket=CARE; Aurora=F.A.I.R. Access (waitlists when full);
  King=CAP; Markham/East Gwillimbury/Georgina/Whitchurch-Stouffville=none (route to PLAY).
Access method per domain: york.ca / yrt.ca → WebFetch (live). Municipal rec sites → WebFetch,
  EXCEPT vaughan.ca (Cloudflare 403s robots — confirmed live via index, re-verify in-browser).
  yssn.ca → 403s WebFetch (WAF) — use Chrome MCP / in-browser for DSO/Passport/Crisis re-verify.
  ctnsy.ca pages also 403 some robot fetches.
Same-region bodies to reuse: NONE from Peel/Halton (different DSO region). Kerry's Place (HQ
  Aurora) extended from Toronto to York. Partners for Planning added at the PROVINCIAL tier
  (province-wide, no locale filter). PAL (Parent Advocacy Link) NOT shipped — informal FB group,
  fails the six-test bar (peer-support routing knowledge only).
Strategy sign-off: owner (York beta users Leah B. + Sophie P.), 2026-06-15.
```
> York outcome: 9 crosswalk rows, 9 Kind-1 programs (4 regional + 5 city), 10 provider records
> (+ Partners for Planning at the provincial tier; Kerry's Place extended), 3 interactions
> (1 PLAY OW/ODSP/ACSD bypass + 2 re_verification_triggers: YRT fare increase 2026-07-01, TAP
> sunset 2026-12-31), 20 joins — **zero new requirements/evidence types minted** (Hamilton's set
> covered York, as with Peel). Compact context ~155K tokens. New wrinkle vs Peel/Halton: TAP's
> income fare subsidy EXCLUDES anyone already getting OW/ODSP transit support (the OPPOSITE of
> the Peel/Halton OW/ODSP→fare-subsidy bypass) — no clean interaction `kind` for a mutual
> exclusion, so it's carried in compact-surviving program text, not an interaction row (honesty
> over coverage). Same binding constraint: contact verification, not modeling.

### Worked example — County of Simcoe (6th area, the FIRST two-tier COUNTY + the largest, complete 2026-06-26)
```
Area name: County of Simcoe (16 lower-tier: Wasaga Beach, Collingwood, Clearview, Midland,
  Penetanguishene, Tiny, Tay, Springwater, Bradford West Gwillimbury, New Tecumseth, Innisfil,
  Essa, Adjala-Tosorontio, Oro-Medonte, Ramara, Severn). Separated single-tier cities Barrie +
  Orillia are NOT county members but the County delivers their social services.
Trigger: new local area (beta contact Andrew R., Wasaga Beach)
Service-delivery structure: TWO-TIER COUNTY. County of Simcoe (Service System Manager) delivers
  OW + child care + social housing/RGI + Ontario Renovates + discretionary health benefits PLUS
  the region-wide Simcoe County LINX conventional transit AND LINX PLUS+ specialized transit —
  all at the COUNTY (upper) tier. Lower-tier municipalities add only some local conventional
  transit (Wasaga Beach Transit, Colltrans, Mid-Pen, BWG Transit, Innisfil's Uber-model) and
  recreation fee-assistance (only Collingwood, Tiny, Innisfil, Oro-Medonte have a real means-
  tested one; most route to Jumpstart). Sub-county specialized transit: South Georgian Bay
  TransitPLUS (Wasaga Beach+Collingwood+Clearview, Landmark Bus Lines) + New Tecumseth's own
  Community Transportation Program; Community Reach runs Midland/Penetanguishene accessible transit.
Overlapping service regions: DSO Central East Region (operated by YSSN — SHARED with York, reuse
  loc_dso_central_east); Passport via CATULPA Community Support Services (Simcoe agency — NOT the
  York YSSN agency, NEW row); CTC = Children's Treatment Network of Simcoe York (CTNSY — SHARED
  with York, reuse) + RVH Children's Development Services as the Simcoe lead site; OH atHome SPLIT
  (North Simcoe Muskoka for 13; Central for Bradford WG + New Tecumseth + Adjala-Tosorontio);
  school boards Simcoe County DSB + Simcoe Muskoka Catholic DSB + CS Viamonde + CSC MonAvenir.
Access method per domain: simcoe.ca WebFetch-OK (PDFs parse-locally; Ontario Renovates URLs are
  year-stamped + en-dash). townofbwg.com 404s robots (mid-migration → in-browser re-verify).
  empowersimcoe.ca 403s WebFetch (registry-corroborated). OH atHome postal lookup blocked →
  resolve the home-care split from a home-care provider's service-area record (SE Health NSM).
Same-region bodies to reuse: DSO Central East (loc_dso_central_east), CTNSY (loc_ctn_simcoe_york),
  YSAN (loc_ysan) — extend serves_municipalities, do NOT re-author. Catulpa is NEW (Simcoe Passport).
Strategy sign-off: owner, 2026-06-26 (scope = whole county).
```
> Simcoe outcome: 16 crosswalk rows, 10 Kind-1 programs (4 county-tier + 2 sub-county specialized transit +
> 4 municipal rec), 12 new provider rows (+3 extended: DSO CER, CTNSY, YSAN), 1 bypass interaction, 27 joins —
> **zero new requirements/evidence types minted** (Hamilton's set still covers everything, as with Peel/York).
> Compact context ~225K tokens (chars/4). New wrinkles vs prior units: (1) Passport agency differs WITHIN a
> reused DSO region (Catulpa vs YSSN); (2) the home-care boundary splits the county (3 south munis = Central).
> Full record: `notes/simcoe_onboarding_research.md`. Same binding constraint: contact verification, not modeling.

### Worked examples — W1 (Ottawa · Durham · Waterloo · London · Niagara, shipped 2026-09-14)

Five areas in one wave, 769 verified rows, two gates, one deploy. The per-area structural facts — which
body runs which counter, the tier split, the regional-body assignments, the First Nations, the recall
losses — are in **`notes/w1_structural_addenda.md`** (per-area rules) and the area registers under
`notes/w1_pool/`. The method findings are `notes/w1_runbook_items.md` (139 items, consolidated into this
version's changelog). The three owner decisions of ship day — slice line to 155K rather than hold rows
back; the First Nations exemption; the truncation caps lifted without a second gate — are recorded in
`notes/w1_decision_local_summary_cap.md`, `notes/w1_decision_first_nations_spine.md` and the block above
`SIZE_FAIL_SLICE_TOKENS` in `scripts/validate_data.py`. **London is the first SSM-city area** (a single-tier
city managing a county's lower tiers) and Niagara the first with twelve municipalities; both shapes recur
in W2 (Windsor/Essex).

### Next areas (M2 — parameter blocks to be filled at sign-off)
- **Toronto** — single-tier; city delivers everything (former municipalities North York / Scarborough / Etobicoke are aliases). **ONE crosswalk row.**
- **Peel** — ✅ DONE 2026-06-03 (two-tier; worked example above).
- **Halton** — ✅ DONE 2026-06-11 (two-tier; specialized transit stays at the city — the Peel inverse).
- **York** — ✅ DONE 2026-06-15 (two-tier; worked example above; the most-regional region — transit *and* rec regional).
- **County of Simcoe** — ✅ DONE 2026-06-26 (first two-tier COUNTY + largest, 16 munis; worked example above; Passport-agency-differs-within-shared-DSO-region; home-care split).
(Structure verified 2026-06-02; memory `mvp-local-launch-set`, `cmsm-city-program-split`.)

---

## 7. New-province path — STUB

*Not yet exercised; fill when first onboarding a second province.* Inherits §2 (principles), §5 (Definition of Done), and Appendix A unchanged. Expected differences from the local path:
- The **entire provincial tier** is new (not a locale slice), and the **federal tier's province-specific interactions** must be re-examined.
- Phase A becomes "provincial program inventory + provincial gateway mapping" rather than a single geography entry.
- The local path then runs *per municipality* within the new province, reusing §4 as-is.
- Population bounds and scope memories may need revisiting (current scope is Ontario-only).
- **⚠ SHARDING — the area model is Ontario-specific and must be generalised first.**
  `shard_classify.service_area_of()` encodes the Ontario CMSM / upper-tier structure (single-tier → itself,
  lower-tier → `upper_tier`, plus the separated-city map), and `AREA_PREFIXES` is a list of Ontario naming
  conventions ("Regional Municipality of", "County of", "United Counties of"). A province with different
  local-government structure — BC regional districts, Quebec MRCs, Alberta's municipal districts — does not
  fit either, and both the slice slugs and the locale matcher are derived from them. **Generalising the area
  model is a prerequisite of the second province, not a detail of it**, and the whole provincial tier is core
  by definition, so the work is a full-gate change (§4A).

## 8. Refresh path — the repeatable freshness operation

**Filled 2026-10-01 (session E2), the last session in the Ontario arc.** Onboarding is finished at
12 of 12 areas; **from here the method's job is keeping 1,695 rows true, not adding more.** Everything
below is derived from measured history — the six W0 dossiers, W1's and W2's verification numbers, the
2026-07 URL sweep, and the live `last_verified_date` distribution as of 2026-10-01. Where a number is
extrapolated rather than measured, it says so.

This section serves the freshness commitment (memory `layer-one-freshness-commitment`: **minimum
quarterly review of every program row, plus event-driven re-verification**). The `layer1-refresh`
skill is the thin entry point; this is the method.

> **⚠ THE STATE OF THE DATA ON THE DAY THIS WAS WRITTEN — measured, and it sets the first cycle.**
> 1,680 of 1,695 rows carry a `last_verified_date`. **140 rows (8%) are already past the quarterly
> line; 55 are past 120 days; none has passed the 6-month staleness line.** The oldest cohort is
> **34 rows tied at 2026-05-27 — 127 days** — and it is the original census core: `prog_dtc`,
> `prog_dso`, `prog_passport_baseline`, `prog_passport_full`, `prog_cdb`, `prog_cdb_child`, `prog_adp`,
> `prog_cdcp`, `prog_cpp_d`, `prog_trillium_drug` and the rest of the federal/provincial spine.
> **61 of the 140 overdue rows are core rows**, which every family in the province reads on every turn
> — and the single most-cited rows in the whole system are in that tied-oldest cohort.

### 8.1 The prioritization rule — core first, and it is not the intuitive answer

**Rule, in order:**

1. **Anything hit by an event trigger, on or after its date** (§8.3). Triggers outrank age: a row that
   is three weeks old and whose rate changed last Tuesday is wrong *now*.
2. **The CORE, oldest first.** Not an area. The core.
3. **Slices, oldest `last_verified_date` first**, one area per pass.
4. **Anything a family's own turn flagged** — the demand review's LOCAL GAP signal (§8.7).

**Why core outranks every area, measured.** The core's 176 dated rows have a **median
`last_verified_date` of 2026-06-15 and an oldest of 2026-05-26** — 83 of them are from May. Every
slice's median is August or September. So the core is simultaneously **the oldest data in the system
and the only data every single family reads.** Staleness cost is `age × exposure`, and the core
maximises both. The instinct after an onboarding sprint is to refresh the areas you just built;
the measurement says they are the freshest thing you have.

```bash
# the worklist, oldest-first, with age in days — run this first, always
python3 - <<'PY'
import csv, datetime
TODAY = datetime.date.today()
rows = [(r.get('last_verified_date',''), r.get('program_id') or r.get('resource_id'),
         r.get('jurisdiction',''), r.get('name','')[:60])
        for f in ('programs','local_resources')
        for r in csv.DictReader(open(f'data/{f}.csv'))]
dated = sorted((d,i,j,n) for d,i,j,n in rows if d.strip())
for d,i,j,n in dated[:40]:
    age = (TODAY - datetime.date.fromisoformat(d)).days
    print(f"{age:4d}d  {d}  {j:14s} {i:46s} {n}")
print(f"\nNO last_verified_date: {[i for d,i,_,_ in rows if not d.strip()]}")
PY
```

**⚠ A blank `last_verified_date` is invisible to an oldest-first sort — it sorts as nothing at all.**
15 Ottawa programme rows carry no date (W1 shipped them that way): `prog_octranspo_access_pass`,
`prog_ottawa_hand_in_hand`, `prog_octranspo_travel_training`, `prog_ottawa_ehss`,
`prog_ottawa_rural_css_transportation`, `prog_ottawa_ontario_renovates_homeowner`,
`prog_ottawa_accessible_parking_privileges`, `prog_ottawa_tax_relief_sickness_poverty`,
`prog_ottawa_rotary_home_childrens_respite`, `prog_ottawa_home_support_services`,
`prog_first_words_ottawa_renfrew`, `prog_ottawa_anchor`, `prog_special_olympics_ottawa`,
`prog_mfs_ncr_sensory_lending_library`, `prog_horizons_life_ottawa`. **Treat a blank as infinitely
old and put it at the head of the queue.** The worklist above prints them separately so they cannot
hide. *(Making the field required in `validate_data.py` is the permanent fix — §8.6.)*

**Scope a pass as ONE of these, and say which:**
- **A field-level freshness pass** over a named set (the core's federal rows; one area's slice).
- **A single-row deep re-verification** — escalate to `layer1-program-deepdive`, which re-runs the
  full rubric rather than checking fields.
- **A row add/retirement pass** — a programme ended, an agency amalgamated. **Different job, different
  cost, different gate** (§8.4). Never bundle it into a freshness pass silently: "re-verify Hamilton"
  and "re-verify Hamilton and drop the two dead programmes" are different-cost jobs.

### 8.2 Per-field cadence — derived from the measured rot history

**Source currency has two independent axes and passing one says nothing about the other** (memory
`legal-currency-vs-link-currency`):
- **link currency** — does the URL resolve?
- **legal currency** — is the content still in force? Measured in W1: `london.ca` serves an official
  MMAH *Guide to Rent-Geared-to-Income Assistance* built on the **repealed** Social Housing Reform
  Act, 2000, with **421 citations to the repealed O. Reg. 298/01**. A live page under a repealed Act
  is **more dangerous than a dead link, because a dead link announces itself.**

**The measured base rate.** The 2026-07 sweep covered **399 URLs and found 11 genuine breaks (2.8%)**;
the majority of raw automated failures were **bot-block false negatives**, not dead links. `data/` now
carries **2,283 distinct URLs** (3.9% PDFs, 3.1% with a `202x` year string in the path), so a full
sweep should expect **~60 genuine breaks and several times that many false alarms.** The triage, not
the sweep, is the cost.

| Field class | Cadence | Why — the measured failure mode |
|---|---|---|
| **Dated rate / amount fields** (`typical_annual_value*`, ODSP/Passport/transit fares) | **On the trigger date, every time** — never on age alone | Indexation is scheduled, not random. ODSP indexes every July; YRT fares changed July 2026. A quarterly sweep can be 89 days late to a known date. |
| **`action_url`, `alt_action_urls`** — the form, the portal, the actual door | **Quarterly, and first within the pass** | Fastest-rotting class, measured: year-stamped form PDFs (Toronto property tax, Milton transit), CDN-hosted PDFs, Salesforce/JS portals. A dead `action_url` is the one break that stops a family mid-application. |
| **`apply_url`, `eligibility_url`, `amount_url`, `contact_url`** (child pages) | **Quarterly** | Child/deep pages are what move, 404 and WAF-block; a live parent never certifies a live child. |
| **`overview_url`** (parent landing pages) | **Semi-annually** | Slowest-rotting. Dies in bulk site migrations, not individually — so when one municipality's parent URL breaks, **sweep that whole host**, don't fix one row (Halton Hills' dedicated page died in a town site migration and took its content with it). |
| **Policy documents cited as authority** (guideline PDFs, directives, by-laws, RGI guides) | **Semi-annually AND on any legislative change** | The legal-currency axis. Identify the Act and regulation the document is built on and confirm those are in force. A superseded guide points the wrong way. |
| **`funding_period_rules` and any prose with a dated transition** | **Annually, and on the embedded date** | Passport's claim-deadline rule embeds the Apr-1-2026 cutover and the Mar-31-2027 deadline; the worded examples go stale on their own schedule. |
| **Catchment / boundary fields** (`serves_municipalities`, `jurisdiction`, `service_area`) | **Only on a reported change** — never on cadence | They almost never move, and touching them is **never routine**: the row relocates between artifacts and the gate goes full (§8.4). |
| **Contact phone / address** | **Semi-annually**, and the `tel:` href read as well as the printed number | Both drift, and they drift apart from each other. |
| **Store-only prose** (`notes`, internal rationale) | **Opportunistically** | Never served; it cannot mislead a family directly. |

**⚠ Never repoint a URL on an automated failure alone** (memory
`url-freshness-bot-block-false-negatives`). Datacenter-IP `curl`/WebFetch requests draw refusals and
404s from WAF-protected hosts that are perfectly live in a real browser — AccessOAP and the King CAP
form were both near-misses in the 2026-07 pass and would have been "fixed" into worse links. **Triage
into hard-broken vs suspicious:** a clean `404` with browser headers from an `ontario.ca`/municipal
host is usually real; `000`/refused/`403` from `canada.ca`, AccessOAP, Salesforce/Civikit portals
(`forms.*`, `enrichking.ca`) and the Halton/YSSN hosts is usually bot-blocking. Confirm a suspicious
one in real Chrome before touching it, and when you keep a URL that fails automated checks, **leave a
store-only `notes` flag saying so** — otherwise the next pass re-litigates it.

### 8.3 The event-trigger register

**Triggers outrank age.** Three sources, all of which must be swept at the start of a cycle:

**1. The modelled triggers in the data — 8 rows, `program_interactions.kind = re_verification_trigger`.**

```bash
python3 -c "
import csv
for r in csv.DictReader(open('data/program_interactions.csv')):
    if r['kind']=='re_verification_trigger': print(r['interaction_id'],'|',r['source_url'][:60])"
```

Two carry hard dates that fall due next and **must be actioned on schedule, not on sweep**:
- **`int_york_tap_program_sunset_dec_2026`** — York's Transit Assistance Program is authorised only
  **through 2026-12-31.** On/after that date, re-verify whether it was renewed. If it lapsed and the
  row still describes it as live, every York family asking about transit gets a wrong answer.
- **`int_march_break_window_annual`** — the March Break Reimbursement Fund opens **mid-December** and
  closes mid-to-late January. Its window is wrong for most of the year by construction; re-verify in
  early December so the row is right when families need it.

The rest are structural rather than dated (`int_dtc_re_verification_at_18`,
`int_age_18_transition_density`, `int_marriage_of_adult_cr_program_effects`,
`int_rdsp_dtc_loss_plan_stays_open`) or already applied (`int_odsp_july_2026_rate_increase`,
`int_york_yrt_fare_increase_july_2026` — both July 2026, both landed).

**2. The calendar, which the data does not model:**

| When | What to re-verify |
|---|---|
| **Each July** | ODSP basic-needs and shelter maxima (annual indexation); transit fare schedules, which cluster on the same date |
| **Each July** | CDB / federal benefit-year rollover — the amount, the working-income exemptions, and the year label in any prose quoting them |
| **Federal and provincial budget days** | Any row whose amount or threshold the budget names |
| **Each early December** | The March Break fund window; any seasonal intake |
| **Municipal council cycles** | Fee schedules and by-law amendments — the **eSCRIBE** modality in §5 is what sees these, and it is the one that found W1's best finds (a transit contract extension; a re-certification deadline that silently removes a family's transit) |

**3. Reported reality** — a beta user says a figure is wrong; a worker says a programme ended; a
comment on an artifact. **A single credible report outranks a whole quarter of age.** It is also the
cheapest signal the project gets, and the 2026-07 pass began as exactly one of these (a forum thread
about Henson Trusts) and found real gaps.

### 8.4 Gate consequence per refresh type

**The rule lives in §4A and only there — read it, don't re-derive it.** What matters here is that
**refresh is the one path whose gate genuinely narrows**, and the four cases are:

| Refresh action | Gate |
|---|---|
| Field edit on an existing LOCAL row (URL, prose, a corrected amount, `last_verified_date`) | **Narrows structurally to that area's scenarios** — core stays byte-identical, so no other family can see a changed byte |
| Add/remove a LOCAL row in a covered area | **Narrows to that area's scenarios** — same structural guarantee |
| Any federal or provincial row, any change | **Full gate.** This is the core, by definition — and it is also where §8.1 sends you first, so **budget a full gate for the core pass** |
| A reclassifying edit (`serves_municipalities`, `jurisdiction`) | **Full gate.** The row moves between artifacts; a "routine refresh" that touches these two fields is not routine |

**Confirm which case you are in mechanically, not by intent:**

```bash
sh scripts/regenerate_artifacts.sh && git diff --stat -- alpha_context_core.txt web/prompt/alpha_context_core.txt
```

A byte-identical core *is* the narrow gate's guarantee. A changed core means full, whatever the change
felt like.

**Two standing precedents the owner has set on refresh gating:**
- **Factual/URL freshness with no behavioural risk has shipped UNGATED once, deliberately** (2026-07-15,
  11 URL fixes + two content corrections). That was a one-off owner call, not a standing rule; the
  `gated-opus-run-approval` default still governs anything touching voice, over-claiming or new
  reasoning.
- **An ungated change makes the NEXT golden run its gate.** W1 lifted the truncation caps ungated and
  W2's gate covered it. If a refresh ships ungated, **write down which future run is its gate** —
  `notes/w1_decision_local_summary_cap.md` is the worked example.

### 8.5 The capacity model for the 12 areas in scope

**⚠ READ THIS CAVEAT FIRST — the inputs are incomplete and cannot be reconstructed.** W1 onboarded
five areas and **wrote no dossiers**; neither W1 nor W2 tracked per-activity hours. The measured
timings below come from the **six W0 dossiers** plus W2's wall-clock and spend. **Everything labelled
*(extrapolated)* is arithmetic on those, not an observation.** Do not let this model read as measured
where it isn't; record real timings in the next pass and replace the extrapolations.

**What is measured:**

| Measurement | Value | Source |
|---|---|---|
| Verification cost per row | **~7,600 agent tokens** | W1, 895 verdicts |
| Verification movement rate | **72% (W2) – 98.5% (W1)** of rows change under verification | W1, W2 |
| Rows refuted as non-existent | **0 of 1,097** | W1 + W2 |
| Genuine URL break rate | **2.8%** (11 of 399) | 2026-07 sweep |
| Retro of an already-built area (discovery + verification) | **29–79% of a fresh onboarding** — a range, not a number | W0 Part 2, six areas |
| Area retro wall-clock | **~2h15m** (Toronto, ~800 tool calls) | `notes/dossiers/toronto.md` |
| Discovery wall-clock, parallel | **~75 min / 13 agents** (Halton) | `notes/dossiers/halton.md` |
| **The binding constraint** | **synthesis, not discovery** — one executor reading 13 reports and reconciling contradictions (~35 min on Halton, longer than any single finder) | `notes/dossiers/halton.md` |

**⚠ A refresh is NOT a retro, so the 29–79% range is the wrong anchor.** A retro re-runs discovery
(finders, passes, a critic) against an area to find what was missed. **A refresh runs verification
only** — no finders, no critic, no convergence requirement, no new entities. The right anchor is the
verification phase alone, which is why the model below is built on rows-per-pass rather than on
area-equivalents.

**The model (extrapolated from the rows above):**

| Pass | Rows | Agent tokens *(extrapolated at 7,600/row)* | Gate | Notes |
|---|---:|---:|---|---|
| **Quarterly: the overdue tail** | ~140 today, steady-state ~420/quarter if all 1,680 rows are on a quarterly cycle | ~1.1M → ~3.2M | full if core is in it | The honest shape: a strict quarterly commitment over 1,695 rows means **~420 rows a quarter, every quarter, forever** |
| **Core-only pass** | 176 | ~1.3M | **full** | Highest value per row — oldest data × universal exposure |
| **One area's slice** | ~90–200 | ~0.7M–1.5M | **narrows to that area** | Twelve of these is the whole local tier |
| **URL liveness sweep** (all 2,283) | — | small (fetch, not reasoning) | none until something is edited | Must be automated — §8.6 |

**The conclusion the arithmetic forces, stated plainly: a strict quarterly re-verification of all
1,695 rows by agent passes is not sustainable as hand-run work, and pretending otherwise is how a
freshness commitment quietly becomes a lie.** ~420 rows a quarter is roughly two W2-sized verification
efforts every three months, indefinitely, for data that mostly has not changed. **The resolution is
not to weaken the commitment — it is to split it in two:**

1. **A cheap, automated, universal check** that runs often and tells you *where* to look — URL
   liveness, PDF year-stamp drift, a rate-field date watch (§8.6). This covers all 2,283 URLs and
   1,695 rows at near-zero reasoning cost.
2. **Expensive agent re-verification aimed only where (1) or a trigger or a family's turn points.**

That inverts the cost: the quarterly obligation is met by the sweep, and the agent passes become
targeted rather than exhaustive. **Until the automation in §8.6 exists, the quarterly commitment is
being met by hand on the overdue tail only — say so rather than implying full coverage.**

### 8.6 What must be automated for this to be sustainable

Named here, as the deliverable; none of it is built yet. **The URL health check is the one that
unblocks the capacity model**, and it has been an open follow-up since 2026-07 (memory
`layer1-url-freshness-pass-2026-07`, item 2) without being written down as a roadmap item.

1. **Bot-block-aware URL liveness sweep** (highest value; a one-session build). Walk every typed URL
   in `data/` (2,283 today), with browser-like headers, and classify into **live / hard-broken /
   suspicious** using the host rules in §8.2 rather than the status code alone. Output a worklist, not
   a diff — **it must never edit data**, because the false-negative rate is the whole problem. Ship it
   as a script plus a periodic run; CI is the wrong home, since a bot-block would redden an unrelated
   build.
2. **A `last_verified_date` completeness check in `validate_data.py`.** 15 rows shipped with the field
   blank and an oldest-first sort cannot see them. This is a five-line validator rule and it closes the
   hole permanently.
3. **PDF year-stamp detection.** 88 PDFs and 71 URLs carrying a `202x` string in the path. A path whose
   year is older than the current benefit year is a near-certain stale document, detectable by regex.
4. **A rate-field date watch.** Any row whose prose or value is indexed annually gets its own expected
   next-change date; the check reports rows whose change date has passed without the row being touched.
   This is what makes "triggers outrank age" operable rather than aspirational.
5. **The decline-by-area / local-gap review** — already built as `npm run gaps:areas` (§8.7). Run it
   each cycle; it is free.

### 8.7 The demand review — every cycle reads what families actually asked

**This replaces the retired W3 scope checkpoint.** Re-entering the 35 uncovered areas is always an
owner decision; this exists so the decision is made on measured demand rather than anecdote.

```bash
cd web && npm run gaps:areas              # add --since / --show-turns to read the turns
```

Three signals, all otherwise invisible in the logs:
- **DEMAND** — a family named an uncovered Ontario municipality. The turn looks fine; nothing errors;
  the only trace is the place name in their own words.
- **DROPPED NAME** — a family wrote one of the 187 names S1 pruned (Bramalea, Keswick, Malton…). **This
  is the relief valve's only evidence base**: a dropped name is re-admitted on measured frequency,
  never on argument.
- **LOCAL GAP (advisory)** — a slice *was* attached and the answer still reached for gap language. A
  heuristic phrase match, so **read the turns, don't count them** — a legitimate scope decline
  (clinical, legal, non-Ontario, 65+) trips it. What it is good for is ranking which covered area to
  send a pass at.

**Measured 2026-10-01 (153 turns logged, all time):**

| Signal | Reading |
|---|---|
| DEMAND | **wellington** 2 threads · **kingston** 1 thread |
| DROPPED NAMES | **none** — the S1 prune has drawn no measured complaint in 153 turns |
| LOCAL GAP | toronto 1 · peel 1 |

**The thresholds, set here so a future cycle applies them rather than re-arguing them:**
- **Propose an uncovered area to the owner** when it reaches **5 distinct threads in a quarter**, or
  **3 threads two quarters running**. Report it with its numbers, its population and its manifest rank
  — and with the wave-size finding from the plan, since onboarding one area alone is the most
  expensive possible schedule.
- **Propose re-admitting a dropped name** at **3 distinct threads**, since the fix is a one-line
  crosswalk alias and the cost of being wrong is near zero.
- **Send a refresh pass at a covered area** when its LOCAL GAP count leads the table **and** reading
  the turns confirms the gap language was about missing local data rather than a correct decline.

**Wellington is the one to watch.** It is first on both demand and the manifest's population order for
uncovered areas (241,026), which means demand and population agree — the ordering work holds.
Two threads is below the threshold; do not propose it yet. Record the number each cycle.

### 8.8 The first cycle — scheduled

**Cycle 1, to run 2026-10 → 2026-12.** In this order, because the order is the rule in §8.1:

| # | Pass | Scope | Gate | Why now |
|---|---|---|---|---|
| 1 | **Fill the 15 blank `last_verified_date` rows** (Ottawa) + add the validator rule (§8.6 item 2) | 15 rows | store-only if dates only; narrow if a fact moves | They are invisible to every future sort until this is done |
| 2 | **The core's overdue tail** | the **61** core rows past 90 days, starting with the **34-row cohort tied at 2026-05-27 (127d)** — `prog_dtc`, `prog_dso`, `prog_passport_baseline`/`_full`, `prog_cdb`, `prog_cdb_child`, `prog_adp`, `prog_cdcp`, `prog_cpp_d`, `prog_trillium_drug` … | **full** | Oldest data × every family reads it, and the DTC/DSO/Passport rows are the most-cited in the system. The highest-value pass available |
| 3 | **Build the URL liveness sweep** (§8.6 item 1) and run it over all 2,283 URLs | tooling | none | Converts the quarterly obligation from exhaustive to targeted |
| 4 | **The W0 six's slices**, oldest first: **halton · peel · toronto** (June 2–3), then **york** (Jun 15), **simcoe** (Jun 26), **hamilton** | ~79 local rows past 90 days, plus whatever the sweep flags | **narrows per area** | They are the oldest slices; W1's and W2's are August–September and are not due |
| 5 | **The December triggers**, on schedule | `int_york_tap_program_sunset_dec_2026` (on/after **2026-12-31**) · `int_march_break_window_annual` (**early December**) | narrow (york) / full (provincial) | Dated, known, and wrong the moment they pass |
| 6 | **The demand review** | `npm run gaps:areas`; record the numbers; apply §8.7's thresholds | none | Free, and it is the only evidence for the relief valve |

**Not in cycle 1, and deliberately:** W1's and W2's eleven slices (August–September dates, not due
until roughly **2026-11 → 2026-12**); the 34 held out-of-population Windsor rows (a scope pass, not a
freshness pass — §8.9); and `fund_spend_catalog`'s 82 rows, all dated 2026-06 and store-only, which
ride the Passport rows' pass.

### 8.9 Standing refresh items the waves generated

Carried here so they are not lost. None is a freshness failure; each is a known, dated piece of work.

| Item | Detail |
|---|---|
| **Population-scope screen on the first eleven areas** | W2's owner ruling held **34 out-of-population rows** out of Windsor. The W0 and W1 areas were **never screened this way** and may carry equivalents. This is a scope pass, and it is also a **budget lever** — every row removed is prefix headroom. `notes/dossiers/windsor.md` §10 |
| **The phone ledger** | **321 lines** of facts published nowhere, each needing a phone call. Includes `loc_tvcc` × Windsor-Essex (is 519-967-9214 a TVCC line?) and `loc_tvcc` × Munsee-Delaware (which school?). A standing, owner-or-human task; agents cannot close these |
| **Flagged-not-applied carry-overs** | `prog_soahac_windsor_jordans_principle` (sibling row; a `local_on` programme must resolve to one slice) · `prog_rsa_enhanced_specialized_services` (London-only) · `loc_jmcc` "Matchett/Matchette" · an NCCE routing sentence for area prose |
| **Halton Hills recreation assistance** | URL repointed in 2026-07 but the **content was never re-confirmed** — the 50%-off / $300-per-activity / 3-week-camp figures. `last_verified_date` deliberately left at 2026-06-03. Small job; it is in cycle 1 pass 4 |
| **Lumenus GCSN → LCSN rename** | URL fixed; the served `name`/`short_name` still say "Griffin/GCSN". Served-field edit, so narrow-gated |
| **`amount_url` and other intentionally-blank typed URLs** | 504 of 1,005 programmes have an `amount_url`; the blanks are expected. Each cycle, check whether a real dedicated page has since been published — **populate only if one exists, never fake-populate** |

### 8.10 One conflict in the record, left visible

**The WebSearch call ceiling: two waves measured it differently and neither was sloppy.**

- **W0 (Toronto, 2026-08-19)** concluded it is **per agent-tree, not session-wide** — four finders
  reported exhaustion, then the orchestrator searched successfully and a freshly-launched agent had a
  full budget. `notes/dossiers/toronto.md` §7.
- **W2 (2026-09-14)** measured it as **session-wide** — nine finders launched together shared one
  200-call budget and exhausted it in ~15 minutes, after which every agent in the session was dry.
- **W0 (Halton)** recorded a third shape: six of thirteen agents hit the cap.

**The operationally safe rule is the conservative one: treat the budget as SHARED and plan not to need
it** — search to find an index, then enumerate the index with fetch, sitemap and snowball, which W2
proved converges. A refresh needs far less search than an onboarding did, so this binds less here than
it did in a wave. **It is recorded rather than resolved because resolving it would need a deliberate
experiment, and no refresh pass should spend its budget running one.**

---

## Appendix A — Storage binding (the quarantined section)

**This is the only place that names the current storage.** Everything above refers to *logical operations*; this table maps each to today's mechanism. **Source of truth = 8 CSV tables in `data/`. The renderer `build_alpha_context.py` reads them and writes the assembled context; it is the only reader, never a second source.** If storage migrates to a database, rewrite this appendix only.

| Logical operation (from §4) | Current home | Key fields |
|---|---|---|
| Add a **geography entry** (Phase A) | `data/geography_crosswalk.csv` | municipality, **`designation`**, **`service_area`** (both required, both checked against the MMAH snapshot), `municipality_type`/`upper_tier`, overlapping region set, former-municipality aliases, delivery-structure note |
| Add a **Kind-1 program record** (Phase C/E) | `data/programs.csv` (`jurisdiction = local_on`) | `program_id` (prefix `prog_`), `serves_municipalities` = locale key, typed URLs, `acquisition_model`, `is_gateway`, `gateway_program_id`, `confidence`, `last_verified_date` |
| Attach a **Kind-2 local delivery fact** (Phase C/E) | `data/local_resources.csv` (the provincial program row is **not** forked) | provider row with `administers_programs` FK → the provincial `program_id` |
| Add a **Kind-3 provider record** (Phase C/E) | `data/local_resources.csv` | `loc_`-prefixed row; type ∈ service_provider / intake_routing / advocacy_legal / community_hub / program_administrator; `jurisdiction` = `local_on` (or `provincial_on` for province-wide orgs) |
| Add a **requirement** (Phase D) | `data/requirements.csv` | `requirement_id` (prefix `req_`), category, role, reusability flags |
| Add an **evidence type** (Phase D) | `data/evidence_types.csv` | `evidence_type_id` (prefix `et_`); for enrollment artifacts: `is_enrollment_artifact = true` + `produced_by_enrollment_in_program_id` |
| Add a **program↔requirement↔evidence join** (Phase D) | `data/program_requirement_evidence.csv` | (`program_id`, `requirement_id`, `evidence_type_id`) + `is_mandatory`, `is_primary`, recency/age/diagnosis conditions |
| Record a **hard "must-have-first" gate** (Phase D) | `programs.csv` `gateway_program_id` **+** an enrollment-artifact row in `evidence_types.csv` | the gate link + the artifact the downstream consumes |
| Record a **soft bypass / evidence-reuse** interaction (Phase D) | `data/program_interactions.csv` | `interaction_id` (prefix `int_`), `kind` ∈ bypass / evidence_reuse / cascade / …, `programs_involved`, `source_url` |
| Diagnosis vocabulary bridge (if a new name surfaces) | `data/diagnoses.csv` | `dx_`-prefixed; `maps_to_categories` |
| Record a **separated city**'s service area (Phase A) | `scripts/shard_classify.py` `SEPARATED_CITY_SERVICE_AREA` | hand-maintained `{city: service area}`; not derivable — separated cities are not crosswalk rows |
| Declare a **province-wide interaction** that spans areas (Phase D) | `scripts/shard_classify.py` `UNIVERSAL_INTERACTION_ALLOWLIST` (and `INTERACTION_CORE_OVERRIDES` for its mirror) | `interaction_id` + a written reason; both lists are printed by the validator on every run |
| **Rebuild rendered context** (Phase F) | run **`sh scripts/regenerate_artifacts.sh`** — one command, do not call the builders by hand | regenerates *everything* generated: `views/*.csv`; `alpha_context_{compact,full,core}.txt`; `alpha_context_slice_<slug>.txt` per service area; the `web/prompt/` copies of core + slices (the only files Vercel ships, synced by `web/scripts/sync-prompt.mjs`); `web/prompt/locale_matcher.json`; `web/prompt/prompt_version.txt`. Then runs the guards: `check_shard_reconstruction.py`, `check_coverage_sync.py`, `check_locale_parity.py` (needs `web/node_modules`; fails rather than skips). **A new area's slice is a new, untracked file at two paths — `git add` it** (CI fails on any untracked `alpha_context_*.txt` / `web/prompt/` file). Forgetting the rebuild ships **stale Layer 1 data**; forgetting the `git add` ships an area with **no local tier at all**. |
| **Validation run** (Phase G, gated) | `scripts/run_golden_tests.py` (defaults: `claude-sonnet-5`, `--thinking disabled`, `--max-tokens 16000`; `--context-mode=sharded` uses each scenario's `area`) | golden suite; only with owner go-ahead. Full 44 ≈ **$4.76**. Scope per **§4A**; read the result per memory `golden-suite-variance-floor` (`scripts/diff_golden_arms.py --resample`). |

**Storage conventions (current store):** stable lowercase snake_case IDs (never reused/changed); pipe `|` for multi-value fields (commas live in notes); blank = `null` (not `"unknown"`); booleans `true`/`false`; `confidence` + `last_verified_date` on every authored row. Match each file's existing **line-ending convention** when appending (today the LF files are `diagnoses.csv`, `geography_crosswalk.csv`, `local_resources.csv`, and `means_test_rules.csv`; the other six — `programs`, `program_interactions`, `program_requirement_evidence`, `requirements`, `evidence_types`, `fund_spend_catalog` — are CRLF. **Detect per file, never assume** — a wrong guess appends a mixed-ending line that validates fine but corrupts the diff; a robust guard `rstrip`s trailing terminators and re-adds the *detected* one. Corrected 2026-08-06 after the note's old "only geography_crosswalk is LF" claim caused a slip on `local_resources`). For batch appends, a guarded one-off script (csv module + per-file line-ending detection + an abort-if-already-present check) writes cleanly and is safe to re-run; delete it after — the CSVs are the source of truth, not the script. (Full schema: `schema.md`.)

> **⚠ Served-survival caveat (Phase F gotcha) — updated for sharding.** The runtime no longer reads the compact
> artifact at all: **the served bytes are `alpha_context_core.txt` + the area slices.** Both are built by the
> same renderer and drop the same fields — notably `geography_crosswalk` **`notes`** and program/resource
> `notes`, and joins are filtered to mandatory+primary (`build_alpha_context.py` `COMPACT_FIELDS`). So the rule
> stands, restated: **any behavioral requirement must reach the core or the right slice, never live only in a
> `notes` field.**
>
> **What is now automatic:** the two-tier user-facing **bridge** ("the Region of Peel, which Mississauga is part
> of") is *derived per slice* by `build_alpha_context._area_lead_in()` from `municipality_type` / `upper_tier` /
> the municipality list, so a newly onboarded area gets it for free. That part of this caveat is retired.
> **What is still hand-written:** the richer per-area routing narrative (an area-slug-tagged fragment in
> `_schema_fragments()`) — optional, but author one when the area's tier split would surprise a reader
> (Phase F step 5). Editing a fragment is a **renderer** change, not a voice change: `alpha_system_prompt.md`
> stays untouched, and the served diff is golden-gated (§4A).
>
> After any Phase E write, **regenerate and grep the new slice** (`alpha_context_slice_<slug>.txt`) to confirm
> the area's rows — and any behavior that depends on them — actually appear where a family in that area will
> see them.

---

## Related
- `scripts/shard_classify.py` — **the authoritative classification rules** (its docstring): which artifact every row renders into, and the two hand-maintained maps (separated cities, universal interactions).
- `notes/retrieval_design.md` §10 — the shipped sharding record, incl. §10.5–§10.6, the measurements §4A's gate-scope rule is derived from.
- `notes/local_data_pilot_findings.md` — the Hamilton pilot this runbook generalizes (raw lessons, re-verify list).
- `notes/local_data_schema_decision.md` — the three-kinds model + six-test bar, with rationale.
- `schema.md` — the full Layer 1 / Layer 2 table definitions (storage detail).
- `notes/mvp_build_plan.md` — where this runbook sits in the MVP milestone chain (it gates M2).
- Memories: `model-programs-full-depth`, `reliability-over-polish`, `feedback-clean-eval-loop`, `cmsm-city-program-split`, `mvp-local-launch-set`, `layer-one-freshness-commitment`, `v1-population-bounds`, `v1-ontario-only-scope`, `landscape-not-cobble`, `chrome-mcp-for-canada-ca`, `model-and-runtime-config`, `retrieval-sharding-decision`, `store-only-vs-served-gate`, `golden-suite-variance-floor`, `prompt-coverage-sync`, `gated-opus-run-approval`.
