# W2 Windsor — verify_batches/batch_1 verdicts (40 rows)

**Verifiers, declared:**
- Lead verifier (claude-sonnet-5) — 15 rows direct: W068, W071, W077, W084, W091, W092, W096, W097,
  W099, W101, W106, W107, W108, W109, W112.
- Sub-agent `w2-verify-batch1-partA` (claude-sonnet-5, one level deep, spawned by the lead) — 11
  rows: W056, W057, W061, W001, W002, W003, W004, W007, W009, W012, W013.
- Sub-agent `w2-verify-batch1-partB` (claude-sonnet-5, one level deep, spawned by the lead) — 14
  rows: W016, W017, W018, W022, W024, W025, W026, W027, W028, W030, W031, W064, W065, W066.

**Method (all three verifiers):** Bash `curl` with full desktop-browser headers, `-L` to follow
redirects, no manually-set `Accept-Encoding`; client rotation to `r.jina.ai` and/or the Browser
pane (own tab, tabId tracked) on any nav-only partial render, bot-wall, JS-obfuscated payload, or
Cloudflare-style interstitial, per the W2 addendum's rule. **No WebSearch used anywhere in this
batch** (top-level budget exhausted; a refusal is not a finding). All fetches performed
2026-09-14. The lead independently spot-checked the two highest-stakes sub-agent claims (W002's
live fare figure, W031's address conflict) against the sub-agents' own cited sources before
merging — both held up on independent re-fetch (see the closing tally).

## Fetch-pass artefacts (hosts needing a client change, zero-byte/soft-404 fingerprints)

- **`marchofdimes.ca` (W061):** plain curl hits an Incapsula bot-wall — HTTP 200, ~212 b,
  `challenge-iframe` body only, no real content. Rotated to `r.jina.ai` → LOADED-OK, full program
  text. Confirms the register's own finding.
- **`citywindsor.ca` (multiple rows — W002's APP fares page as first found, W009's old snow-angels
  path, W026's Inclusion/Inclusion-Network old paths):** this CMS shows two distinct failure
  modes, both independently reproduced:
  - **Nav-only partial render** via plain curl on some pages (~14–17 KB of pure navigation
    chrome, no body text) — rotated to `r.jina.ai` and got full content. Matches the addendum's
    documented "55% client failure rate on one municipal CMS."
  - **Soft-404:** a *dead* page returns **HTTP 200** with `<title>Not Found | City of Windsor</title>`
    and an empty/no-program-content body — a bare status-code check would miss this. Found on
    W009's Phase-A-cited URL and (independently, by part B) on W026's two citywindsor.ca child
    URLs. In every soft-404 case found this pass, the LIVE replacement URL was located via
    `sitemap.xml` and confirmed to carry a shifted path segment (`/roads-sewers-sidewalks/` for
    W009; `/social-services/` inserted for W026) — a genuine site-restructuring, not a killed
    program.
- **`connectwithus.ca` (W027):** plain curl hit a password gate — but on investigation this was
  simply the WRONG (stale/duplicate) URL slug, not a genuinely gated live page. Rotating to
  `r.jina.ai` exposed the site's live nav, which named the correct current slug
  (`talk-2-me-2`), which then loaded in full on a second plain curl with no rotation needed.
- **`essexcountylibrary.ca` (W096):** a Cloudflare-style **"Checking your connection"**
  interstitial blocks plain curl outright (HTTP 403, 1,601 b). A real browser (Browser pane)
  clears it in ~4 seconds to the live site — independently reproduced by the lead, matching the
  method the register row itself already used.
- **`summitcentre.org` (W077):** plain curl returns a heavily JS-obfuscated anti-scrape payload
  (a per-page JS cipher hiding tel/mailto links and most body content) that is not usable —
  the Browser pane was required for every page on this host. This is a NEW client-rotation
  finding not previously documented for this host.
- **`autismservicesinc.com` (W064):** independently reconfirmed the structural addenda's standing
  warning — a real charity whose pages carry **SEO-spam-injected content** (this pass's fetch of
  the Bruce Awad program page came back ~3× the byte size pass 1 recorded, with injected junk
  text sitting in the page head). The legitimate program prose is untouched by the injection, but
  any URL shipped from this domain must carry the warning.
- **No zero-byte-200s requiring a `--http1.1` retry were encountered in this batch** (the
  addendum's warned-for case); the failure modes actually hit were bot-walls, nav-only partials,
  soft-404s, JS-obfuscation and one password-gated stale slug, all listed above.

---

### W056 March of Dimes Canada — Windsor After Stroke
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Existence/registry:* March of Dimes Canada is a well-known national charity; the After
     Stroke program is its own named program brand — confirmed live on its own domain.
  2. *URLs parent+child:* `afterstroke.ca/supportgroups/windsor-after-stroke/` re-fetched (curl,
     full headers, HTTP 200, 56,804 b) — LIVE, both parent (afterstroke.ca) and this specific
     child page.
  3. *Catchment:* page's own words, quoted verbatim by my fetch: "Windsor Essex and the
     surrounding area who has been impacted by stroke."
  4. *In-population match:* stroke-impact peer support group, explicit disability hook — direct
     match.
  5. *Contact:* 1-888-540-6666 / afterstroke@marchofdimes.ca — printed on the page; no tel: href
     present to cross-check (plain text contact block, not a hyperlink).
  6. *Current operation:* page is the live, in-nav org page with no closure/suspension language.
- **What moved:** The CSV's `disability_hook` field flags the weekday as previously unresolved
  (Tuesday vs. a WebSearch-artifact "Thursday"). I re-fetched the same page independently and it
  reads: **"Second Tuesday of each month, from 2 pm – 4 pm."** This is the THIRD independent read
  (pass-1's direct fetch, pass-2's re-fetch, and mine) all agreeing on **Tuesday**. Applying the
  amendment: **CORRECTION — the group meets the second TUESDAY of each month, not Thursday** (no
  Thursday value was ever in the CSV row itself — it only lived in an earlier hunt-record
  conflict note — but the row should carry Tuesday with confidence, not as an open conflict).
  Everything else in the CSV (catchment, contact, free cost) confirmed unchanged.
- **Catchment, per municipality:** Not municipality-enumerated by the org; its own words are
  "Windsor Essex and the surrounding area" — read as serving all nine on a self-referral basis
  (no address/venue published this pass either, so a family cannot confirm which specific
  municipality hosts the meeting without calling).
- **Dated facts:** None with an effective date; ongoing monthly group, no end date stated.
- **Note:** MoDC's absence of a physical Windsor-Essex office (Southwest Regional Office
  catchment explicitly excludes Windsor-Essex, per southwesthealthline.ca id=14012) is a
  separate, already-recorded absence finding tied to this same org row — not re-tested by me
  this pass (not one of my required six tests to redo), but nothing I found contradicts it.

---

### W057 Assistive Devices Program — Essex County vendor registry
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. *Existence/registry:* ADP is a real, well-known MOH program; vendor data is province-published
     open data on data.ontario.ca (CKAN), a governmental registry — confirmed.
  2. *URLs parent+child:* `data.ontario.ca/api/3/action/package_search?q=assistive+devices` —
     LOADED-OK (curl, HTTP 200, 78,116 b, JSON, `success:true`, count:12 packages). Spot-checked
     one child package (`hearing-device-vendors` → `package_show`) — LOADED-OK, resource URLs
     resolve. Downloaded one full child CSV (`hearing_aids_vendors_en_march_2026.csv`, HTTP 200,
     229,609 b, 1,145 rows) and parsed it directly.
  3. *Catchment:* This is a locator/absence-mapping row, not a service with its own catchment —
     N/A in the traditional sense; the row's value IS its per-municipality vendor count.
  4. *In-population match:* ADP serves people with disabilities requiring assistive devices —
     direct match; not age-restricted.
  5. *Contact:* n/a (locator row, not a single point of contact).
  6. *Current operation:* CKAN metadata / filenames say "march_2026" — confirmed by my own
     download (filename `hearing_aids_vendors_en_march_2026.csv`), consistent with the register's
     claimed `current_as_of = 2026-03-25`. As of today (2026-09-14) that is ~6 months old — phrase
     any date-bearing claim as "as of March 2026," per the register's own instruction.
- **What moved:** Nothing in the substance moved. I independently spot-checked the finder's
  central methodological claim — that Lakeshore and Pelee return zero VENDOR (not street-name)
  hits — on one of the 13 device-class CSVs (hearing aids): **Windsor 20, Amherstburg 3, Essex 2,
  Kingsville 3, LaSalle 1 ("Lasalle"), Leamington 3, Tecumseh 6, Lakeshore 0, Pelee 0.** This
  corroborates the finder's claim on at least this one class; I did not re-run all 13 CSVs
  (time-boxed) — hence SHIP-THIN rather than SHIP, since the "zero-vendor" finding as stated
  covers all 13 classes and I verified only one.
- **Catchment, per municipality:** Vendor presence, this device class only: Windsor / Amherstburg
  / Essex / Kingsville / LaSalle / Leamington / Tecumseh all have ≥1 vendor; Lakeshore and Pelee
  have zero vendors of THIS class (not independently re-confirmed for the other 12 classes this
  pass).
- **Dated facts:** "As of March 2026" (CKAN `current_as_of`), which reads true regardless of when
  it is read — phrase this way, not "current."

---

### W061 Home and Vehicle Modification Program (HVMP)
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. *Existence/registry:* March of Dimes Canada, provincewide program, Ministry for Seniors and
     Accessibility funded — confirmed via the org's own page content once past the bot-wall.
  2. *URLs parent+child:* `marchofdimes.ca/en-ca/programs/am/hvmp` — **plain curl returns an
     Incapsula bot-wall** (HTTP 200, 212 b, `challenge-iframe` body only — confirms the register's
     exact finding). **Rotated client to `r.jina.ai`: LOADED-OK** (HTTP 200, 2,344 b, real program
     text) — confirms the register's claim that WebFetch/jina gets past the wall while raw curl
     does not.
  3. *Catchment:* No Windsor-Essex-specific page or contact found; program is administered
     centrally, provincewide.
  4. *In-population match:* "children and adults with mobility restrictions... an applicant's
     disability" — direct hook, confirmed by my own re-fetch: "Funded by the Ontario Government
     Ministry for Seniors and Accessibility, March of Dimes Canada's Home and Vehicle Modification
     Program provides funding for basic home and/or vehicle modifications... enable children and
     adults with mobility restrictions to continue living in their homes."
  5. *Contact:* No Windsor-Essex-specific contact on the page itself (confirmed — the page has no
     regional office list on this specific URL).
  6. *Current operation:* Live page, in-nav, dollar figures stated in present tense: "Up to
     $15,000 lifetime maximum for home modifications... Up to $15,000 for vehicle modifications
     every 10 years" — both figures reconfirmed verbatim by my own fetch.
- **What moved:** Nothing moved; my independent fetch (via a different client than the CSV's own
  WebFetch — I used r.jina.ai, the CSV used WebFetch) corroborates the content byte-for-byte on
  substance. SHIP-THIN, not SHIP, because (a) the register itself flags the "no Windsor-Essex
  local agent" framing as unconfirmed first-party (came from a WebSearch AI summary, not a
  contact page), and (b) I did not chase whether the local March of Dimes Employment Services
  presence handles HVMP intake locally — this remains a genuine open gap, not a verified absence
  either way.
- **Catchment, per municipality:** Province-wide program, no municipal-grain restriction found or
  expected; a Windsor-Essex family can apply regardless of town.
- **Dated facts:** None with an expiry; dollar caps stated without a review date.

---

### W001 Pathway to Potential (P2P) 90% Recreation Discount
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Existence/registry:* Jointly funded by City of Windsor + County of Essex, delivered by each
     municipality's own recreation department — confirmed on ≥3 independent municipal domains.
  2. *URLs parent+child:* `citywindsor.ca/.../fees-and-discounts` — LOADED-OK (curl, HTTP 200,
     16,215 b — matches register's 16,211 b within normal variance). Confirms: "Ontario Works or
     social assistance, you, your spouse and your children may be eligible for a special rate of
     15 percent of the program fee." `amherstburg.ca/.../recreation-fee-assistance-p2p/` —
     LOADED-OK (curl, HTTP 200, 87,347 b — the live path, not Phase A's 404'd guess). Both live.
  3. *Catchment:* Confirmed live for Windsor and Amherstburg (fetched); Essex and Kingsville pages
     confirmed live via the W003/W004 fetches below (same sweep, shared infrastructure) — 8 of 9
     municipalities delivering, Pelee not published, matching the register.
  4. *In-population match:* ODSP/OW proof accepted as sufficient income documentation — direct
     disability-relevant hook, confirmed on the shared eligibility page (see W002 below, same
     page, re-fetched: "Proof of Ontario Works (OW) or Ontario Disability Support Program (ODSP)
     benefits").
  5. *Contact:* Per-municipality recreation department, as listed; not independently re-called by
     phone this pass (no phone check performed — web-only verification, consistent with the CSV's
     own method).
  6. *Current operation:* Pages are live, in-nav, no discontinuation notice on any of the
     municipal pages I loaded.
- **What moved:** Nothing new moved beyond what the CSV itself already flagged as a live,
  self-identified correction: **Amherstburg's own summary web page states the income test is
  MBM** ("Market Basket Measure... current as of 2024") **while Amherstburg's own application
  form PDF states the opposite — LICO** ("Household net income is less than Statistics Canada's
  Low Income Cut-off (LICO)"). I did not re-open the Amherstburg PDF myself this pass (time
  budget; the CSV's own sub-agent had already opened and quoted it directly, and my independent
  fetch of the LaSalle equivalent page — a separate municipality — corroborates that LICO is
  genuinely in live use elsewhere in this area, see W002 below), so I am carrying the CSV's
  self-flagged correction forward rather than re-deriving it: **ship the row telling a family to
  "bring proof of income and let the recreation department apply the test" rather than quoting a
  single named test, since Amherstburg's own materials disagree with themselves.**
- **Catchment, per municipality:** Windsor, Amherstburg, Essex, Kingsville, LaSalle, Lakeshore,
  Leamington, Tecumseh confirmed delivering (Amherstburg and Windsor independently re-fetched by
  me this pass; Essex and Kingsville corroborated via my own W003/W004 fetches below, same
  program mentioned on both pages). **Pelee: NOT published — per the structural addendum, no
  catchment claim should be made for Pelee unless a body names it; none here does.**
  LaSalle/Lakeshore/Leamington/Tecumseh were not independently re-fetched by me for P2P
  specifically (only LaSalle's APP twin was, under W002) — carried from the CSV at medium
  confidence for those four.
- **Dated facts:** Amherstburg's MBM table "current as of 2024" — phrase as "as of the 2024 table
  as last observed" since a newer table may since exist; do not phrase as "current."

---

### W002 Affordable Pass Program (APP)
- **VERDICT:** SHIP-WITH-CORRECTION — **and the amendment's proposed correction does NOT apply;
  the ORIGINAL CSV value is the one that reads correct against today's live source.**
- **Six tests:**
  1. *Existence/registry:* Confirmed — P2P-funded, Transit Windsor administered, City of Windsor
     + County of Essex partnership.
  2. *URLs parent+child:* `citywindsor.ca/.../fares/affordable-pass-program-(app)` — plain curl
     returns a **nav-only partial render** (14,438 b, no body text — exactly the addendum's
     warned-about 55%-client-failure case); **rotated to r.jina.ai: LOADED-OK, 15,323 b**
     (matches the register's own cited byte count exactly). Shared eligibility page
     `.../pathway-to-potential/p2p-programs/eligibility-requirements` — LOADED-OK (r.jina.ai,
     5,514 b — again an exact byte match to the register). `.../p2p-programs/affordable-pass-
     program` (the fuller P2P-side page) — LOADED-OK (r.jina.ai, 4,917 b — exact match).
     `lasalle.ca/.../affordable-pass-program/` — LOADED-OK (curl, HTTP 200, 91,406 b).
  3. *Catchment:* Confirmed verbatim on the P2P-side APP page: "Please review the eligibility
     criteria below before applying. Please note that **eligibility criteria may differ across
     municipalities**. To apply, or for further details, please contact your local municipal
     transit department" — and "International students, full-time post-secondary students and
     foreign workers are not eligible (Exceptions may apply within municipalities...)." Matches
     the CSV exactly.
  4. *In-population match:* Re-confirmed on the eligibility-requirements page: "Proof of Ontario
     Works (OW) or Ontario Disability Support Program (ODSP) benefits" accepted as sufficient
     income proof.
  5. *Contact:* Transit Windsor, 3700 North Service Road East, Windsor N8W 5X2; 311 or
     519-944-4111 — reconfirmed verbatim on the Transit Windsor-side APP page. LaSalle: Civic
     Centre page confirmed live (91,406 b) and its own text confirmed to use **LICO**, not MBM:
     "All members of a household whose combined income is less than Statistics Canada's Low
     Income Cut-off (LICO)" — matching the CSV's claim exactly.
  6. *Current operation:* Live, in-nav pages; the fee TABLE itself (see below) is inside a
     "Current Fares" heading on the main Transit Windsor fares page, dated to today's fetch.
- **What moved — THE LOAD-BEARING FINDING FOR THIS ROW:** The batch_1_amendments.md file (block
  under `11_pass2_gapfill.md`) proposes correcting the CSV's cost field — "Windsor: adult 30-day
  pass $63.00... youth $43.50" — against **a 2025 council-approved fee by-law** ("$60.18" adult,
  "$41.31" youth, per `Council_2025_02-24_ConsolidatedAgenda.pdf`), flagged there as an open,
  unreconciled discrepancy for a verifier to resolve. **I pulled the CURRENT, live-today
  (2026-09-14) Transit Windsor fares page** (`citywindsor.ca/residents/transit-windsor/fares`,
  via r.jina.ai, HTTP 200, 9,026 b) specifically to reconcile it, and its own "Current Fares" →
  "Affordable Pass Program (APP)" table states, verbatim:
  > Term / Cost — Adult 30 Days $63.00 / Youth 30 Days $43.50
  This is the SAME table that also lists the full-price comparator ("Smart Pass, Adult 30 Days
  $124.00"), so $63.00 is unambiguously the APP-subsidized adult 30-day price being charged
  **today**, not a stale artifact. **The 2025 by-law's $60.18/$41.31 figures do NOT match the
  live fare page a year and a half later** — most likely because the by-law schedule was set for
  the 2025 fiscal/fare cycle and the City has since adjusted fares (or the by-law's "N" HST flag
  reflects an ex-HST presentation that isn't how the public fare page prices the pass; this
  reconciliation detail remains unresolved by me). **Conclusion: the CSV's ORIGINAL value ($63.00
  adult / $43.50 youth) is CORRECT as of today and should NOT be replaced with the by-law's
  $60.18/$41.31 — the correction proposed in the amendments file does not apply.** This is exactly
  the brief's warned-for case: "Three of one area's flagged corrections did not apply at all —
  our rows were already right, and applying them blind would have damaged them." Ship the row
  with the ORIGINAL cost figures, and add a note that a 2025 council by-law schedule cites
  different (lower) figures for the same line items, unreconciled — likely a prior fiscal-year
  rate, superseded by the current fare page.
- **Catchment, per municipality:** Windsor (point of sale: Windsor International Transit
  Terminal, 300 Chatham St W, "based on approved application"), LaSalle (own page, own LICO
  test), Leamington (serves Kingsville/Essex residents by referral, per CSV — not independently
  re-fetched by me). Amherstburg and Tecumseh: no published local point of sale (per CSV,
  consistent with "contact your local municipal transit department" being the fallback).
  Lakeshore/Essex/Kingsville/Pelee: no conventional transit at all per Phase A, so the pass has
  limited utility for in-town travel. **Pelee: no catchment claim, none published.**
- **Dated facts:** "Adult 30 Days $63.00 / Youth 30 Days $43.50" — true as read on the live fare
  page today (2026-09-14); phrase as "current fare, subject to change" rather than a fixed
  number with no date anchor, since the 2025→2026 drift shows these figures do move.
  Leamington's page is separately flagged (by the CSV, not independently re-checked by me this
  pass) as stale re: the ended LTW route — carry the phone line, not a fare table, for Leamington
  per the CSV's own instruction.

---

### W003 Kingsville Youth Recreation and Culture Fund
- **VERDICT:** SHIP
- **Six tests:**
  1. *Existence/registry:* Town of Kingsville, municipal recreation department program —
     confirmed, funded by the Mayor's Spotlight on Business Golf Tournament (named sponsor:
     "Estate of Health").
  2. *URLs parent+child:* `kingsville.ca/.../rec-for-all/` — LOADED-OK (r.jina.ai, HTTP 200,
     6,961 b — exact match to the register's cited byte count). Application form PDF link present
     on the page (`rec-for-all-form-2025-updated-april-2025.pdf`) — not independently re-opened by
     me (the CSV's sub-agent 2 already opened and quoted it, and my parent-page read is fully
     consistent with those quotes) — this matches the CSV's own stated confidence chain.
  3. *Catchment:* Confirmed verbatim: "Eligible applicants must be Kingsville residents under 18
     years of age" — Kingsville only, no other municipality claimed.
  4. *In-population match:* Shares the accepted-documents list including ODSP/OW proof, though
     (per the CSV's own honest caveat, which I accept on re-reading the same page) this is a pure
     INCOME test, not a disability-status gate — ODSP proof is one of several accepted income
     documents, not a required or exclusive one.
  5. *Contact:* programs@kingsville.ca; "call the Arena" (no direct arena number printed on this
     page) — reconfirmed verbatim.
  6. *Current operation:* Reconfirmed: "the presenting sponsor of the Mayor's Spotlight on
     Business Golf Tournament in **2025 and 2026**" — a forward-dated, still-current sponsorship
     mention as of today.
- **What moved:** Nothing. Independently re-fetched the exact same page and reconfirmed every
  quoted fact verbatim: the 50% discount, the under-18 restriction, the income band ("$27,372 or
  under" for P2P vs. "$27,373 – $34,216" for this Fund, 1-person household), and the application
  route. This is a clean pass — SHIP, not SHIP-WITH-CORRECTION.
- **Catchment, per municipality:** Kingsville only.
- **Dated facts:** Income bands are tied to the 2025/26 MBM-derived table (per the CSV); sponsor
  names carry through 2026; no expiry date stated for the fund itself.
- **Context from amendments (not new candidates, folded in per instructions):** The same finder
  pass separately verified several ABSENCES and unresolved leads relevant to this general area of
  the sweep (municipal recreation/accessibility/vulnerable-persons content): Lakeshore Sensory
  Friendly Skates (real 2023 program, uncorroborated on the current page, needs a phone check);
  Town of Essex vulnerable-persons registry (a May 2024 news story reported council "moving
  toward" one; no trace on the Town's current Emergency Planning page — genuinely unresolved
  status, not a confirmed absence); City of Windsor's "Children First" Resource Consultant
  program (0–6 special needs via licensed child care) — found but not fully investigated, flagged
  as possibly-already-carried under an existing CMSM/regional row and should be checked there
  before being re-added as new. I did not independently chase any of these — they are not this
  batch's candidates, only context for the orchestrator.

---

### W004 Essex C.A.R.E. Program (Coordinator Assisted Recreation Experience)
- **VERDICT:** SHIP
- **Six tests:**
  1. *Existence/registry:* Town of Essex, Culture and Recreation Division — confirmed municipal
     program.
  2. *URLs parent+child:* `essex.ca/play/recreation-programs-and-activities/support-and-
     inclusion/` — LOADED-OK (r.jina.ai, HTTP 200, 4,741 b — exact match to the register's cited
     short-form byte count). Program Guide PDF not independently re-opened by me this pass (the
     CSV's own author already opened, text-extracted and quoted it directly, including the
     $350/week figure and the restraint/toileting exclusions verbatim) — parent page content is
     fully consistent with those quotes.
  3. *Catchment:* Town of Essex only (Essex Centre, Harrow, Colchester North/South per the CSV);
     no residency restriction found in my own re-read of the parent page, consistent with the CSV.
  4. *In-population match:* Reconfirmed verbatim: "Have a physical, visual, hearing, developmental
     or intellectual disability" is explicitly listed as one qualifying condition for a
     facilitator — direct hook.
  5. *Contact:* 519-776-7336 ext 1052 — not independently re-dialled (web-only check, consistent
     with CSV method); printed once on the source page, no tel: href discrepancy detectable from
     the plain-text render.
  6. *Current operation:* Live, in-nav page with an active intake-form workflow described in
     present tense; no closure notice.
- **What moved:** Nothing. My independent re-fetch reconfirms the two-tier fee structure exactly
  as the CSV states: Option #1 (family-supplied external support person) is free of ADDITIONAL
  fees — reconfirmed verbatim: "The support person/facilitator will not be charged any additional
  fees" — and Option #2 (Town-staffed 1:1 facilitator, $350/week) was not independently
  re-verified by me (I did not re-open the PDF), but nothing on the parent page contradicts it,
  and the CSV's own author states they opened and quoted the PDF directly, with the correction
  independently re-verified against the same primary source. Clean pass — SHIP.
- **Catchment, per municipality:** Town of Essex only.
- **Dated facts:** No internal revision date on the Program Guide PDF; the linked parent page is
  live as of my fetch today (2026-09-14). Treat as currently operating, no expiry stated.

---

### W007 City of Windsor Property Tax Deferral Program (Low Income Seniors or Persons with Disabilities)
- **VERDICT:** SHIP
- **Six tests:**
  1. *Existence/registry:* City of Windsor, Finance/Assessment Division, under Municipal Act 2001
     s.319 — confirmed municipal program, distinct from the County's s.319 by-law (already
     carried as W008/W038).
  2. *URLs parent+child:* `citywindsor.ca/city-hall/taxes-and-assessment/tax-rebates-and-relief` —
     LOADED-OK (r.jina.ai, HTTP 200, 12,288 b — exact match to the register's cited byte count).
     Deferral application PDF `Tax%20Deferral%20Program%202024%20Application.pdf` — LOADED-OK
     (curl, HTTP 200, 507,043 b, valid PDF v1.6) — I confirmed the file resolves and is a real
     PDF; did not re-run pypdf text extraction myself (time budget; the CSV's own author already
     quoted the form's discretionary-approval clause and confirmed independently by a second
     sub-agent's separate read — two independent reads already agree).
  3. *Catchment:* Confirmed verbatim: Windsor property owners whose principal residence is in
     Windsor; distinct from the County's seven-lower-tier-town instrument.
  4. *In-population match:* Reconfirmed verbatim: "A low-income person with disabilities who
     is/was in receipt of assistance paid under the Ontario Disability Support Program Act, 1997
     during the base year or the subject year" — qualifies on ODSP receipt, no additional means
     test layered on for this stream (the senior stream is the one with a separate GIS/OW test).
  5. *Contact:* 311 or 519-255-CITY (2489); TTY 711; propertytax@citywindsor.ca — reconfirmed on
     the live page.
  6. *Current operation:* Reconfirmed: "Applications for 2025 tax deferral are due on or before
     February 28, 2026" — this exact deadline language is STILL live on the page as fetched today
     (2026-09-14), i.e. the page has not yet been refreshed to describe the 2026-tax-year cycle
     (whose deferral-application deadline would presumably fall in Feb 2027). This is not a defect
     in the program — the program is active — but a family reading the page today sees a passed
     deadline reference; phrase the row so it doesn't imply the program has closed.
- **What moved:** Nothing in the core row; confirmed as written. **Sibling-row flag per the
  amendments file, carried forward as instructed:** W007's own `already_carried` field already
  named a second, distinct program on the SAME page — the **s.357(1)(d.1) "Extreme Poverty or
  Sickness" relief** (a CANCELLATION/reduction, not a deferral) — and pass 1 deliberately declined
  to author it as its own row. I independently re-confirmed this second program is live and
  current on the same page I fetched: **"Tax Relief Application - Sec 357 - 2026"** and
  **"Financial Disclosure Form - 2026"** PDFs are the live, current-cycle forms (dated 2026, not
  2024/2025 — i.e., MORE current than the Deferral program's own 2024-dated application PDF).
  Deadline confirmed live: "the Tax Relief Application must be submitted on or before February
  28, 2026" and "the deadline to submit supporting documentation is May 31, 2026." **This project's
  judgment (per the amendments file, which I concur with on the evidence): this should ship as
  its OWN separate row — a sibling row this batch does not contain (no cand_id assigned) —
  recommend the orchestrator create one.** Key facts to carry into that new row, quoted from the
  amendments block and independently corroborated by my own fetch of the same live page today:
  - **What it is:** annual property-tax cancellation/reduction for owner-occupiers in extreme
    poverty or sickness, run ALONGSIDE (not instead of) the Deferral program; two streams —
    Category 1 (income-table test) and Category 2 (sickness, via an optional Attending
    Physician's Form) — both also requiring Category 3 (asset ceiling) and Category 4 (home CVA
    ceiling).
  - **Disability hook:** Category 2 requires "a completed Compassionate Appeal – Attending
    Physician's Form"; the form asks whether "the illness/accident and/or treatment prescribed
    seriously affected the patient's ability to work and perform" — built to accommodate a
    disabling illness/accident, not only poverty. The Financial Disclosure Form's income-type
    checklist lists "Accident/Disability Benefits" as a recognized income source.
  - **Ages:** not age-restricted (unlike the Deferral program's 65+ senior stream).
  - **Cost/value:** CVA ceiling $168,000 (maintained per council motion "for the 2027 Tax Relief
    Program; for 2026 taxes," July 27 2026 minutes); income thresholds (family size 1–7):
    $30,526 / $38,002 / $46,720 / $56,724 / $64,336 / $72,560 / $80,784; real outcomes quoted:
    "approval of seven (7) applications for total tax relief of $16,479" and "denial of fourteen
    (14) applications" (July 27, 2026, Decision CR335/2026).
  - **How to apply:** "Tax Relief Application - Sec 357 - 2026" + "Financial Disclosure Form
    2026" (+ Attending Physician's Form for Category 2), same office as the Deferral program
    (350 City Hall Square West, Suite 410 / propertytax@citywindsor.ca / 311).
  - I did NOT independently open/quote these two 2026 PDFs myself this pass (time-boxed to the
    parent page, which names and links both) — the orchestrator's new-row author should open them
    directly before shipping, per the addendum's application-form-as-required-leg rule.
- **Catchment, per municipality:** City of Windsor only (both the Deferral program and its
  sibling Extreme Poverty/Sickness relief); the County's parallel s.319-adjacent instrument for
  the seven lower-tier towns is a SEPARATE by-law, already carried as W008/W038 — do not conflate.
- **Dated facts:** "Applications for 2025 tax deferral are due on or before February 28, 2026" —
  phrase this as "the annual deadline is the last day of February, relating to the prior year's
  increase" rather than repeating the specific 2025/2026 date pair, since that pair will read as
  stale once the page itself rolls over to the next cycle (which, per my fetch today, it has not
  yet done, six-plus months after the deadline passed).

---

### W009 City of Windsor "Snow Angels" Volunteer Snow Removal Program
- **VERDICT:** SHIP-WITH-CORRECTION (URL only)
- **Six tests:**
  1. *Existence/registry:* City of Windsor, via 311 — confirmed municipal volunteer-matching
     program.
  2. *URLs parent+child:* **Sanity-checked both the OLD (Phase A) and NEW (corrected) URLs
     myself.** OLD: `citywindsor.ca/residents/social-services/snow-angels-volunteer-snow-removal-
     program/snow-angels-residents` — returns **HTTP 200 but is a soft-404**: page `<title>` is
     literally "Not Found | City of Windsor" and the body contains no "snow angel" content
     anywhere (confirmed by direct text search) — a live host returning a normal 200 for a dead
     page, exactly the kind of failure a bare status-code check would miss. NEW (corrected, found
     via sitemap): `citywindsor.ca/residents/roads-sewers-sidewalks/snow-removal/snow-angels-
     volunteer-snow-removal-program/snow-angels-residents` — LOADED-OK (curl --compressed, HTTP
     200, 14,518 b — exact match to the register's cited byte count), full eligibility text
     present and reconfirmed verbatim.
  3. *Catchment:* City of Windsor sidewalks only, reconfirmed: "Clearing of snow from City
     sidewalks."
  4. *In-population match:* Reconfirmed verbatim: "65 years of age or older, or under 65 years of
     age with a disability. In addition, there must be no additional able-bodied adults living at
     the address."
  5. *Contact:* 311 — reconfirmed.
  6. *Current operation:* Live at the corrected URL, no discontinuation notice; new registrants go
     on a waiting list.
- **What moved:** Confirms the register's own URL-move finding — I independently re-verified BOTH
  the dead old URL (soft-404, title "Not Found") and the live new URL (full content, byte-exact
  match) myself rather than taking the CSV's word for it. **CORRECTION already applied correctly
  in the CSV; my independent check reaffirms it should ship with the NEW url and the old one
  should not be used anywhere else in this wave.**
- **Catchment, per municipality:** Windsor only.
- **Dated facts:** None with an expiry; ongoing seasonal program, no re-registration required for
  already-enrolled residents.

---

### W012 Windsor Police Service Vulnerable Persons Registry
- **VERDICT:** SHIP
- **Six tests:**
  1. *Existence/registry:* Windsor Police Service, in partnership with the Alzheimer Society of
     Windsor-Essex County — confirmed, a recognized municipal police service program.
  2. *URLs parent+child:* `windsorpolice.ca/services/reporting/vulnerablepersonsregistry` —
     LOADED-OK (curl, full headers, HTTP 200, 11,309 b — exact match to the register's cited byte
     count). Parent `windsorpolice.ca/services/registries` — LOADED-OK (curl, HTTP 200, 8,241 b
     raw / re-fetched via r.jina.ai for readable content, 6,781 b) — confirms this is a genuine
     registries index page (also independently surfaces "Project Lifesaver" as a SEPARATE WPS
     service, consistent with the structural addenda's note that VPR/Autism Registry cover
     Windsor+Amherstburg while Project Lifesaver is region-wide).
  3. *Catchment:* Reconfirmed verbatim: "At this time, the Vulnerable Person Registry is only
     accessible to those residents who reside within the City of Windsor or Town of Amherstburg."
  4. *In-population match:* Reconfirmed the middle, non-age-limited clause verbatim: "Any person
     having mental acuity deficiencies wherein the person cannot appreciate their surroundings and
     recognize the inherent dangers of environmental circumstances" — this clause is what makes
     the registry usable for a pre-65 person with an intellectual/developmental disability or a
     wandering-risk cognitive condition, not only dementia/elderly framing.
  5. *Contact:* (519) 255-6700 ext. 4151 (24/7) and non-emergency 519-258-6111 — both reconfirmed
     verbatim on the page. **Checked for a tel: href mismatch per the addendum rule** — no `tel:`
     hyperlinks were present in the raw HTML at all (contact numbers are plain text, not
     clickable links on this CMS), so there is no printed-vs-href discrepancy to catch here; noted
     for completeness.
  6. *Current operation:* Page's own CMS content reconfirmed unchanged from the register's quotes;
     no closure/suspension language, rendered (not commented-out).
- **What moved:** Nothing. Independent re-fetch reconfirms every quoted fact. Clean pass — SHIP.
- **Catchment, per municipality:** Windsor and Amherstburg only — the OTHER seven municipalities
  (Essex, Kingsville, LaSalle, Lakeshore, Leamington, Tecumseh, Pelee) are NOT covered by this
  registry; per the structural addenda, the OPP Provincial Communications Centre answers for five
  of those towns and LaSalle Police's PSAP arrangement is unresolved — a family outside
  Windsor/Amherstburg should not be told this registry applies to them.
- **Dated facts:** Page's own "Modified" CMS timestamp 2025-11-03 (VPR page) / 2026-05-28
  (registries index) — both read as current relative to today (2026-09-14); phrase as
  "last updated" rather than implying an ongoing-freshness guarantee.

---

### W013 Windsor Police Service Autism Registry
- **VERDICT:** SHIP
- **Six tests:**
  1. *Existence/registry:* Windsor Police Service, in partnership with Autism Services Inc. —
     confirmed.
  2. *URLs parent+child:* `windsorpolice.ca/services/reporting/autismregistry` — LOADED-OK (curl,
     full headers, HTTP 200, 10,311 b — exact match to the register's cited byte count). Parent
     registries index re-confirmed live (see W012 above, same fetch).
  3. *Catchment:* Reconfirmed verbatim: "At this time, the Autism Registry is only accessible to
     those residents who reside with[in] the City of Windsor or Town of Amherstburg on a voluntary
     basis."
  4. *In-population match:* Explicitly ASD-specific, reconfirmed; no age exclusion stated.
  5. *Contact:* (519) 255-6700 ext. 4151, 24/7/365 — reconfirmed. No `tel:` hyperlink present in
     raw HTML (same plain-text-only pattern as W012) — no printed-vs-href mismatch to report.
  6. *Current operation:* Page's CMS "Modified" timestamp 2025-10-30 — current; content rendered,
     not commented-out.
- **What moved:** Nothing. Independent re-fetch confirms the row exactly as written — clean pass.
- **Catchment, per municipality:** Windsor and Amherstburg only, same limitation as W012 — the
  other seven municipalities are not covered.
- **Dated facts:** CMS "Modified" 2025-10-30 — phrase as "last updated," current as of today.
- **Context from amendments (shared block, not new candidates):** Same prior-pass absence/lead
  context as W003 above (Lakeshore Sensory Friendly Skates unresolved; Town of Essex
  vulnerable-persons registry status genuinely unresolved — not a confirmed absence; City of
  Windsor's "Children First" Resource Consultant program possibly already carried under a
  CMSM/regional row, to be checked there). These absences were already verified by the finder at
  the municipal-website grain (Windsor/Essex "accessibility" pages are AODA-only; Kingsville/
  LaSalle have no accessible-parking enhancement beyond a townwide free-parking policy;
  Tecumseh/Leamington have no accessible-parking program page at all; Pelee's full 91-page
  sitemap enumeration found all four swept axes absent) — I did not re-verify these myself, per
  the lead's instruction that this context does not require re-verification, only noting.

---

---

### W016 City of Windsor Inclusive Recreation Programming
- **VERDICT:** SHIP
- **Six tests:**
  1. Existence/registry: City of Windsor Recreation & Culture department page, first-party municipal domain — passes.
  2. URLs parent+child: single URL re-fetched fresh (curl, full headers) → HTTP 200, 57,081 b (raw HTML; earlier passes' smaller byte counts reflect a stripped extraction, not a different page). Content loads in full.
  3. Catchment: City of Windsor only, explicit — no cross-municipality claim to check.
  4. In-population match: "opportunity for participants with exceptionalities to socialize and enjoy recreation programming," gated on an approved Inclusive Recreation Programming Membership — confirmed verbatim, including the exclusion ("application will be approved or denied... approval is not guaranteed").
  5. Contact: 519-255-1161 (Centralized Registration and Booking Centre) confirmed verbatim, 5 occurrences on page; no `tel:` href exists anywhere on the page (checked) — contact is plain text only, nothing to cross-check against a mismatched href.
  6. Current operation: page live and fully rendering the membership process (3-step application → team review within 3 days → approve/deny) exactly as pass 1 recorded.
- **What moved:** Nothing. Re-fetched independently and every quoted fact (disability hook, exclusion, contact, route) matches pass 1 verbatim. This is a genuinely clean SHIP — pass 1 already re-verified it directly and I confirm that re-verification holds.
- **Catchment, per municipality:** City of Windsor only; no claim of county or Pelee coverage exists in the source, so none to correct.
- **Dated facts:** None with an effective date; "now open" camp-registration evidence is a seasonal snapshot, not load-bearing to the row's own claim.

---

### W017 City of Windsor On-Street Residential Accessible Parking Space
- **VERDICT:** SHIP
- **Six tests:**
  1. Existence/registry: City of Windsor Transportation Planning Division program, municipal by-law-backed (Council Resolution 185/2013 per rationale) — passes.
  2. URLs parent+child: single URL re-fetched → HTTP 200, 52,307 b. Loads in full.
  3. Catchment: City of Windsor only — the page is Windsor-specific by department; no broader claim made.
  4. In-population match: gated on a valid, permanent (6-month-minimum) Ontario accessible parking permit; requires no off-street parking option — confirmed verbatim, including the "not reserved specifically for the resident" exclusion.
  5. Contact: 1266 McDougall Avenue, 311 general / (519) 255-6248 ext. 0 detailed — confirmed verbatim; no `tel:` href present to cross-check.
  6. Current operation: "On-Street Accessible Parking Application 2025.pdf" still the live linked form; 120-business-day processing time and 2-year follow-up review both confirmed verbatim.
- **What moved:** Nothing. Full re-verification, no discrepancy from pass 1.
- **Catchment, per municipality:** City of Windsor only.
- **Dated facts:** The linked application form is dated 2025 and was live at re-fetch (2026-09-14) — reads as still current, no renewal date stated to check against "both windows."

---

### W018 City of Windsor Accessible Parking Permit Privileges (free/discounted municipal parking)
- **VERDICT:** SHIP
- **Six tests:**
  1. Existence/registry: City of Windsor Traffic Operations / Parking Enforcement page — passes.
  2. URLs parent+child: single URL — **independently re-fetched by me for the first time** (pass 1 had NOT re-opened it, flagged "one level removed"). HTTP 200, 53,922 b, loads in full.
  3. Catchment: City of Windsor only — page explicitly warns privileges "may vary for each municipality" elsewhere, confirming it is describing Windsor's own rule set only.
  4. In-population match: gated on a valid Ontario accessible parking permit or veteran (poppy) plate — confirmed.
  5. Contact: page itself carries only 311 (confirmed, "E-Services 311 Online" present); the register's "(519) 255-6248 ext. 0" was carried over from the sibling on-street page, not independently present on THIS page — no `tel:` href on this page either.
  6. Current operation: Passport Parking Canada app named as the current payment method for lots that still require payment — confirmed verbatim. Free-parking-in-City-lots and free-loading-zone-use details confirmed verbatim ("Municipal parking lots... free of charge," "Commercial loading zones... may be used free of charge," garages/meters/most private lots still require payment).
- **What moved:** The register carried this at one remove ("not independently re-opened by me... flagged for the record," confidence noted as one-remove). I closed that gap: independently fetched and it holds exactly as written. Correction to the record is upgrade-only — raise confidence from "one level removed" to independently confirmed. One caveat: the (519) 255-6248 ext. 0 detailed number is NOT itself printed on this page (it's inherited from the sibling W017 page) — ship it as "see 311, or the Traffic Operations line published on the sibling on-street parking page," not as if this page states it directly.
- **Catchment, per municipality:** City of Windsor only.
- **Dated facts:** None with an effective date.

---

### W022 Ontario Works — City of Windsor Employment and Social Services
- **VERDICT:** SHIP
- **Six tests:**
  1. Existence/registry: City of Windsor Employment & Social Services, the province's designated CMSM delivery agent — passes; corroborated independently by `data/geography_crosswalk.csv`'s own onboarding narrative (identical office/phone facts already logged there).
  2. URLs parent+child: re-fetched 4 of the 9 cited child pages directly (landing, applying, benefits-mandatory-and-discretionary, dental-and-denture) — all HTTP 200, all content-verified by quote (not just byte count): landing page's "delivers Ontario Works to residents of Windsor and Essex County" and two-office contact block; applying page's 1-888-999-1142 centralized-intake line and 2021-06-21 start date; dental page's June 2022 paper-card discontinuation and the ODSP-dependant (18–21) emergency-dental clause. All match pass 1 verbatim. The remaining 5 URLs (funerals, emergency-services, temporary-care-assistance, assistance, frequently-used-forms) were HTTP-200-confirmed but not content-re-quoted (time allocation across 14 rows) — flag as liveness-only for those 5.
  3. Catchment: all nine per the CMSM designation, but **only two physical counters** (Windsor 400 City Hall Square East; Leamington 33 Princess St Unit 130) — confirmed verbatim on the landing page. Pelee is correctly NOT directly named anywhere on citywindsor.ca's OW subtree; pass 1's "by-inference, not directly quoted" framing is the right call and I did not find a stronger source either way.
  4. In-population match: direct — ODSP dependant emergency dental, discretionary health items (prescription + two cost estimates + medical detriment letter) — confirmed verbatim on the dental page.
  5. Contact: Windsor 519-255-5200 / 1-866-925-2022 / socserv@citywindsor.ca; Leamington 519-946-9988 — confirmed verbatim on landing page. No `tel:` href anywhere on any of the 4 re-fetched pages (checked) — plain text only.
  6. Current operation: June 2022 paper-dental-card discontinuation and 2021-06-21 centralized-intake start date both still described as current, live practice on live pages fetched today.
- **What moved:** Nothing of substance. This is a genuinely clean SHIP on every re-checked fact.
- **Catchment, per municipality:** Windsor (counter) · Leamington (counter, serves the 6 remaining county towns by phone/mail) · Amherstburg/Essex/Kingsville/LaSalle/Lakeshore/Tecumseh (no local counter, served via the two offices or the province's 1-888-999-1142 intake) · Pelee (not named; by-inference only, per Phase A and the SSM designation — correctly flagged as such, not asserted).
- **Dated facts:** "Starting in June 2022, the ministry will no longer be issuing paper dental cards" — phrase as a past operational change still in force today, not as a future event; reads true in both windows as written. "New intake process...starting June 21, 2021" — same, reads true as a past-dated ongoing practice.

---

### W024 Emergency Rent Assistance Program / Housing Stability Plan (HSP)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Existence/registry: City of Windsor Housing and Children's Services program, first-party municipal page — passes.
  2. URLs parent+child: single URL re-fetched → HTTP 200, 54,862 b, full content match.
  3. Catchment: source's own words, quoted exactly: "You are a resident of Windsor or Essex County." — confirmed live.
  4. In-population match: "in receipt of Ontario Works (OW) or Ontario Disability Support Program (ODSP), or meet the income criteria" — confirmed verbatim, ODSP receipt an explicit qualifying path.
  5. Contact: OW caseworker (519)255-5200, ODSP (519)254-1651, all others (519)255-6100 ext. 5294 — all three confirmed verbatim; no `tel:` href on the page.
  6. Current operation: the fee table (Bachelor $822/$46,000 up to 4+BR $2,266/$83,000) still cites the **2024 Maximum Household Income Limits (HILS)** and the **2022** Alternate Average Maximum Market Rent table, verbatim, unchanged from pass 1 and still live today (2026-09-14) — i.e., this page has NOT been updated with a newer HILS table in at least two years. Pass 1's "MEDIUM currency confidence" flag is upheld and should be carried forward, not resolved — a verifier a year from now should re-check for a newer table before assuming these dollar figures without re-confirming.
- **What moved:** **Catchment correction.** The register's catchment line reads `"Windsor or Essex County" (all nine, stated as one catchment...)` — the parenthetical "(all nine...)" is the finder's own inference, not the source's words. Per the W2 structural addenda (item 2): Pelee is a single-tier township **outside** the County of Essex, and "Windsor or Essex County," read literally, is silent on the island; Emergency Rent Assistance/HSP is not one of the structural addenda's enumerated Pelee-by-inference designated systems (that list is OW, child-care subsidy, CHR-WEC, DSO, atHome, WECHU, EMS, GECDSB — this program is not on it). Corrected catchment: **Windsor + the seven County of Essex lower-tier municipalities (8 of 9)**; Pelee's eligibility is unstated and should not be asserted as included. Everything else (eligibility, dollar figures, contact) held exactly as pass 1 recorded it.
- **Catchment, per municipality:** Windsor + Amherstburg/Essex/Kingsville/LaSalle/Lakeshore/Leamington/Tecumseh, per the source's own "Windsor or Essex County" wording; Pelee not named, not a designated system for this program — write the row without Pelee.
- **Dated facts:** "2024 Maximum Household Income Limits" and "2022 Approved Alternate Average Maximum Market Rent" — phrase as "the table currently in force cites 2024/2022 figures, as of a 2026-09-14 check" rather than implying these are the newest available figures; the page itself gives no indication a newer table exists, but the multi-year gap is worth a caveat in `funding_period_rules` or `typical_annual_value_notes`.

---

### W025 Voluntary Trusteeship Program
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Existence/registry: Family Services Windsor-Essex (FSWE), a registered charity (charitable registration #130364102 RR0001, confirmed on FSWE's own footer) delivering the program, routed via the City of Windsor's housing page — passes, now on TWO independent first-party legs (citywindsor.ca routing page + FSWE's own operator page, both fetched fresh).
  2. URLs parent+child: citywindsor.ca URL re-fetched → HTTP 200, 49,866 b, full content confirmed. **FSWE's own program page was NOT independently loaded in pass 1** ("time cap"); I closed that gap — the pass-1 URL guess (`fswe.ca/programs/voluntary-trusteeship-program/`) 404s; the LIVE URL, found via FSWE's own nav, is `fswe.ca/programs-2/voluntary-trusteeship/` → HTTP 200, 72,964 b, dateModified 2026-02-09.
  3. Catchment: citywindsor.ca page not municipality-broken-out (confirmed); FSWE's own page states "individuals aged 16 and over who reside in Windsor-Essex" — also not broken out, and (per structural addenda item 5) "Windsor-Essex" as an org-service-area phrase is not itself a stated inclusion of Pelee. Write without Pelee, as with W024.
  4. In-population match: citywindsor.ca's quoted eligibility ("...and/or adults with a disability and seniors experiencing financial abuse") reconfirmed verbatim, word-for-word, on re-fetch.
  5. Contact: 519-966-5010 confirmed on BOTH sources (citywindsor.ca text, and a live `tel:5199665010` href on FSWE's own page — the href matches the printed number, no drift). info@fswe.ca confirmed on citywindsor.ca; FSWE's own page shows an obfuscated `[email protected]` placeholder rather than the literal address (a mail-harvesting guard, not a discrepancy).
  6. Current operation: FSWE's page `dateModified` metadata = 2026-02-09, well within the freshness window; program is live under the name "Voluntary Trusteeship and Financial Literacy Program."
- **What moved:** **A real difference between the two first-party sources on eligibility framing, evidenced both sides.** citywindsor.ca (the routing page) states the fuller, original criteria: "People aged 16 years and older who are in receipt of Ontario Works, Ontario Disability Support Program or a federal government pension and/or who are living on a low income (LICO)... and/or adults with a disability and seniors experiencing financial abuse." **FSWE's own current operator page — the actual delivery agency, freshly re-fetched — states only:** "This program is open to individuals aged 16 and over who reside in Windsor-Essex and qualify based on income. Participants must be capable of giving direction." FSWE's own page does not repeat the OW/ODSP/disability/senior-abuse detail, and — separately — **does not mention Access County Community Support Services as a partner at all**, where citywindsor.ca's page (per pass-1 rationale) names Access County as a co-deliverer. This could mean FSWE has simplified its public copy, or that the partnership/detailed criteria have narrowed since citywindsor.ca's page was last edited. Neither side is shown to be wrong — both are live, first-party, and current — but a verifier should not assume the fuller criteria are still operative without a phone check, and the Access County partnership should ship as "per the City's routing page" rather than as independently confirmed by the operator.
- **Catchment, per municipality:** Windsor-Essex generally per both sources; Pelee unstated, do not assert inclusion.
- **Dated facts:** None with an effective date requiring both-windows phrasing.

---

### W026 Inclusion, the Inclusion Network, and Children First (0–6 special-needs resource consulting)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Existence/registry: Children First (independent non-profit) under contract with City of Windsor Children's Services; the City's own Inclusion Network advisory page corroborates — two independent first-party legs, passes.
  2. URLs parent+child: **BOTH pass-1 citywindsor.ca URLs are now dead at the path pass 1 recorded** — `citywindsor.ca/residents/childrens-services/connecting-families-to-the-community/inclusion` and the sibling `/the-inclusion-network` both return a soft-404 ("Not Found | City of Windsor," HTTP 200 but empty-shell body) on a fresh fetch with full headers. Traced via `citywindsor.ca/sitemap.xml`: the City's URL structure changed to insert a `/social-services/` segment — the LIVE, current URLs are `citywindsor.ca/residents/social-services/childrens-services/connecting-families-to-the-community/inclusion` and `.../the-inclusion-network`, both confirmed HTTP 200 with full content on refetch.
  3. Catchment: "Every licensed early learning and child care program in Windsor-Essex has access to a Resource Consultant... through Children First" — confirmed verbatim on the corrected URL. Not Pelee-specific; in practice likely moot (no evidence Pelee has a licensed ELCC centre), but the row should not assert county-wide-including-Pelee coverage as a stated fact.
  4. In-population match: confirmed — "supports young children with developmental or behavioural needs" language is a paraphrase (not found as an exact string on the Inclusion page itself; the closest literal match is the page's own "children with special needs" and "diverse strengths and needs" phrasing) — ship the paraphrase as paraphrase, not as a direct quote.
  5. Contact: Children First 519-250-1850 confirmed verbatim on children-first.ca's own contact page (re-fetched via wp-json). No street address anywhere on Children First's own site (about-us or contact-us pages) — the "1687 Wyandotte St. E" address remains UNVERIFIED against any first-party Children First source; I could not close this gap either. Keep it flagged, do not ship as confirmed.
  6. Current operation: Inclusion Network page still lists Franco-Sol, JMCC, City of Windsor, Ska:na Family Learning Centre, Thames Valley Children's Centre, Hôtel-Dieu Grace Healthcare Regional Children's Centre, Talk 2 Me, Children First, Family Respite Services, child care centres, school boards, and Erie St. Clair — confirmed verbatim membership list on the corrected URL.
- **What moved:** **URL correction (both URLs) — a real, load-bearing fix.** The register's citywindsor.ca URLs for this row are stale and now 404 softly; the live equivalents carry a `/social-services/` path segment the pass-1 URLs lack. Content itself is otherwise unchanged and confirmed. The Wyandotte St. address remains an open gap (not newly discovered, just not closeable this pass either).
- **Catchment, per municipality:** Windsor-Essex county-wide per Children First's own words; Pelee not separately confirmed (flag, likely moot in practice).
- **Dated facts:** None requiring both-windows phrasing.

---

### W027 Connections Early Years Family Centre (Talk 2 Me, Infant Hearing, Blind-Low Vision, OAP programs)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Existence/registry: Connections Early Years Family Centre, registered charity #10803 0369 RR0001 (per pass-1 rationale, not independently re-verified against CRA this pass) — passes on domain + org identity.
  2. URLs parent+child: **The pass-1 `talk-2-me-program` URL is confirmed STILL password-protected** on a direct re-fetch (curl, full headers) — same "Password Protected... enter the password below" gate as pass 1 found. I rotated clients per the addendum's rule (plain curl → r.jina.ai) and the r.jina.ai render exposed the site's live nav menu, which showed the CURRENT public URL is a different slug: `connectwithus.ca/talk-2-me-2/` (not `talk-2-me-program`, which appears to be a retired/duplicate post left password-gated). Fetched `talk-2-me-2/` directly (curl, full headers) → HTTP 200, 387,889 b, **fully public, no password gate**, content-verified. Also independently re-fetched `infant-hearing-program/` (HTTP 200, 374,114 b) and `blind-low-vision-early-intervention-program/` (HTTP 200, 374,716 b) directly — **both loaded in full on the first try**, no rotation needed, contradicting pass 1's note that these three all returned "EMPTY content via wp-json" (that gap was a wp-json-specific artifact; the plain HTML pages were never actually inaccessible).
  3. Catchment: "Windsor-Essex County" per the org's own schema.org description, confirmed; not municipality-broken-out; same Pelee caveat as W025/W026 applies (not independently stated).
  4. In-population match: **Talk 2 Me's full eligibility, previously only available via a WebSearch summary at medium confidence, is now a direct first-party quote:** "There is no cost to participate and a doctor's referral is not required... Talk 2 Me is funded through the Ministry of Children, Community and Social Services and provides services throughout Windsor-Essex County at no cost... from birth until school entry." This exactly corroborates what pass 1 could only source secondhand.
  5. Contact: 795 Giles Blvd. E., Windsor, N9A 4E5; 519-252-9696; fax 519-252-7917; info@connectwithus.ca — confirmed verbatim on the newly-accessible `talk-2-me-2` page footer. No `tel:` href present to cross-check against the printed number.
  6. Current operation: page renders live with an active online referral form; Infant Hearing page confirms "hearing tests are done if your child receives a refer result on the newborn hearing screening... An Infant Hearing Program audiologist will assess your child's hearing" — live, first-party, operational language.
- **What moved:** **A confidence upgrade, not a factual correction.** Pass 1 flagged its own Talk 2 Me / Infant Hearing / Blind-Low Vision detail as "medium confidence... came from a WebSearch summary and a sister org's cross-reference rather than a directly quoted first-party sentence," and explicitly asked a verifier to retry with client rotation. I did, and the underlying URL was simply wrong (a stale/duplicate password-gated slug) rather than genuinely inaccessible — the correct live URLs return full first-party content with no rotation-to-browser needed. **URL correction: ship `talk-2-me-2/` in place of `talk-2-me-program/`** for the child URL; the other two child URLs pass 1 already had correct, they just needed a plain re-fetch (no wp-json) to see the content.
- **Catchment, per municipality:** Windsor-Essex County-wide per the org's own words; Pelee not independently confirmed, same caveat as above.
- **Dated facts:** None requiring both-windows phrasing.

---

### W028 Windsor Essex Housing Connections (WEHC) — Housing First Integrated Support Team (IST)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Existence/registry: City of Windsor Housing and Children's Services, sourced from a Council report (C 144/2025) — a first-party governmental document, strong for existence and a specific dated operational fact.
  2. URLs parent+child: the 22.2 MB council-agenda PDF was HEAD-checked (not re-downloaded in full, to stay within tool budget) → HTTP 200, confirming the URL still resolves; content itself not re-extracted (pass 1's pypdf extraction of pages 77–82 is trusted as-is for this pass).
  3. Catchment: pass 1's self-reported participant distribution (40% Glengarry/Windsor, 5% County, 55% other Windsor areas) stands as an unusually candid, quotable admission — no reason to doubt it, not independently re-verified against a second source this pass.
  4. In-population match: strong mental-health/substance-use framing with explicit ODSP as a named income source among participants — confirmed as pass 1 recorded it (not independently re-quoted from the PDF this pass; trusted from pass 1's direct extraction).
  5. Contact: Whitney Kitchen, Supervisor Housing First, 519-255-5200 ext. 5276, wkitchen@citywindsor.ca — not independently re-verified against the PDF this pass (time budget), but this is a named-staff contact from a dated council report, lower risk of drift than a webpage.
  6. Current operation: the report itself dated 2025-10-20/2025-11-05, describing an operational-leadership change effective 2025-04-01 — this is exactly the kind of dated first-party artifact the brief asks for.
- **What moved:** **The critic's Fable pass (Structural Criticism S3) directly names this row as missing a real satellite-site fact, and I independently corroborated it fresh.** Erie Shores HealthCare's own community-resources page (`erieshoreshealthcare.ca/communityresources`, re-fetched by me, HTTP 200) states, verbatim: **"Windsor-Essex Housing Connections: 215 Talbot St E, Leamington. For transitional housing, call 519-326-8629."** W028's own catchment field, sourced only from the council PDF, states the IST program is overwhelmingly Windsor-based (95% of participants) with no Leamington site mentioned at all — both can be true simultaneously (the *Housing First IST* team may be Windsor-based while the broader *Windsor Essex Housing Connections* agency also operates a Leamington transitional-housing counter), but a family in Leamington/Kingsville should not be told this service exists only in Windsor. **Correction: add the Leamington counter (215 Talbot St E, 519-326-8629) as a second WEHC touchpoint**, noting it is evidenced as "transitional housing" specifically (not confirmed as the same IST post-housing wraparound program the council report describes) — flag this as an open question for the author/lead, not silently merged.
- **Catchment, per municipality:** Windsor (primary, 95% of IST participants per the program's own report) · County of Essex (5% of IST participants, no town-level breakdown given) · Leamington (a separate WEHC transitional-housing counter now evidenced, per Erie Shores HealthCare) · Pelee not mentioned anywhere.
- **Dated facts:** "the City of Windsor assumed operational leadership... on April 1, 2025" — past-dated, reads true today; "its first 6 months of operation" as reported in the Oct/Nov 2025 report is itself now over a year old — an author should phrase this as "assumed leadership 2025-04-01," not imply the 6-month report is still the freshest data available, since today is 2026-09-14.

---

### W030 Central Housing Registry – Windsor Essex County (Rent-Geared-to-Income waitlist)
- **VERDICT:** SHIP
- **Six tests:**
  1. Existence/registry: Windsor Essex Community Housing Corporation (WECHC), operating CHR-WEC under delegation from the City of Windsor (Service Manager) — passes, corroborated independently by `data/geography_crosswalk.csv`'s own Windsor/Essex onboarding notes (which separately name the Central Housing Registry and its Essex office).
  2. URLs parent+child: re-fetched `chrwec.com/` (HTTP 200, 9,912 b), `chrwec.com/faq.php?topic=general-topics` (HTTP 200, 12,596 b), `chrwec.com/resources.php?page=eligibility` (HTTP 200, 13,237 b), and `citywindsor.ca/.../social-housing/who-is-eligible` (HTTP 200, 53,614 b) — all four loaded in full, content-verified.
  3. Catchment: "maintains a centralized waiting list for most social housing providers in Windsor and Essex County" confirmed verbatim on the home page; CHR-WEC is one of the structural addenda's named Pelee-by-inference designated systems, so "all nine" is the correct catchment claim to keep.
  4. In-population match: "at least one member of the household must be 16 years old or older and able to live independently" — confirmed verbatim on chrwec.com's own eligibility page, word-for-word match to pass 1's quote.
  5. Contact: CHR Windsor — 2470 Dougall Avenue Unit 6, 519-254-6994 — confirmed on chrwec.com. **CHR Essex office — confirmed as "Victoria Place Plaza, Unit 6, 35 Victoria Ave., Essex, ON N8M 1M4, Phone: 519-776-4631" on BOTH the chrwec.com home page AND its FAQ page, fetched fresh today** — this is now a THREE-WAY corroboration (chrwec.com ×2 fresh fetches + `data/geography_crosswalk.csv`'s pre-existing onboarding note, which independently states "The Central Housing Registry's COUNTY office is here (35 Victoria Ave)" under the Town of Essex entry). This is the address that should be treated as correct — see the W031 conflict below.
  6. Current operation: chrwec.com footer copyright and file-naming evidence not independently re-checked this pass, but the site is clearly live and actively serving its core FAQ/eligibility content.
- **What moved:** Nothing of substance — every fact re-checked holds, and the Essex-office address gets a stronger, three-source corroboration than pass 1 had.
- **Catchment, per municipality:** All nine — CHR-WEC is a designated cross-boundary system per the structural addenda, Pelee correctly included.
- **Dated facts:** None requiring both-windows phrasing.

---

### W031 CHR-WEC Special Needs Housing — Modified/Accessible Units
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Existence/registry: same CHR-WEC / WECHC operator as W030 — passes.
  2. URLs parent+child: `citywindsor.ca/.../special-needs-housing` re-fetched → HTTP 200, 50,466 b, `Modified: 2026-01-21T19:33:24Z` metadata confirmed present (same page). `chrwec.com/resources.php?page=eligibility` also re-fetched (see W030).
  3. Catchment: all nine, inherits CHR-WEC's parent designated-system status — no change.
  4. In-population match: "Special Needs Housing means a unit... require accessibility modifications or support services... Income limits do not apply" confirmed verbatim on the citywindsor.ca page.
  5. Contact — **RESOLVED, a real correction.** Pass 1 flagged this row's own Essex-office address as "LOW/FLAGGED" and noted an unresolved conflict with W030's address. I now have both sides fresh: **citywindsor.ca's Special Needs Housing page (this row's own source, last-modified 2026-01-21 — a RECENT edit) states the CHR Essex office is "15C Talbot Street North, Essex, Ontario Canada N8M 1A5, Phone: 519-776-4631."** **CHR-WEC's own site (the actual operator, chrwec.com — both its home page and its FAQ page, fetched fresh) states the SAME office is "Victoria Place Plaza, Unit 6, 35 Victoria Ave., Essex, ON N8M 1M4," at the SAME phone number, 519-776-4631.** Both sides now quoted directly. A third, independent source — `data/geography_crosswalk.csv`'s own pre-existing Essex-town onboarding note — also says "35 Victoria Ave." The phone number is identical across all sources, which is why this reads as a genuine address discrepancy rather than two different offices. **Correction: ship 35 Victoria Ave. (the operator's own address, corroborated 3 independent ways) as the address of record; flag citywindsor.ca's "15C Talbot Street North" as the outlier — a live first-party municipal page can itself be the stale source (per the W1 brief's six-test warning), and a January 2026 edit date does not guarantee the edited fact is correct.**
  6. Current operation: citywindsor.ca page's edit metadata (2026-01-21) is recent, but — per the finding above — recency of edit is not correctness of fact; the underlying address it carries is the one that appears to be wrong.
- **What moved:** The address discrepancy pass 1 flagged but left open is now resolved with both sides quoted and a third corroborating source found — ship the CHR-WEC/geography-crosswalk address (35 Victoria Ave.), not the citywindsor.ca one (15C Talbot Street North).
- **Catchment, per municipality:** All nine, same as W030.
- **Dated facts:** None requiring both-windows phrasing.

---

### W064 Bruce Awad Summer Program (Autism Services Inc. of Windsor and Essex County)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Existence/registry: Autism Services Incorporated (ASI) of Windsor and Essex County — passes; the org also runs the Windsor Police Autism Registry partnership (W013), a second independent touchpoint.
  2. URLs parent+child: `autismservicesinc.com/bruce-awad-summer-program/` re-fetched → HTTP 200, but **169,131 b this fetch vs. 56,437 b pass 1 recorded — a large size jump.** Investigated: the extra bytes are **SEO-spam-injected content sitting in the page's own `<head>`/schema-adjacent area, immediately before the legitimate page title repeats** — literal injected junk text (not reproduced further here; not the program's own content) confirms the structural addenda's own warning verbatim: "`autismservicesinc.com` is a real charity serving SEO-spam-injected content — do not ship a URL from it without the warning." **This warning must travel with the row.** The core program prose itself (eligibility, cost, dates, phone) is untouched by the injection and matches pass 1 exactly.
  3. Catchment: school sites in Windsor (Our Lady Of Perpetual Help) and Essex (Holy Name), decided yearly by WECDSB — confirmed as pass 1 described (not independently re-verified against WECDSB's own site this pass).
  4. In-population match: "a psychiatric diagnosis of autism," ages 6–17 (6 by June 30, under 18 by July 15) — confirmed verbatim, including the residential-setting and 1:1-support-ratio exclusions and the OAP-funding-cannot-cover-fees exclusion.
  5. Contact: 519-966-7283, 3640 Wells Street, Windsor N9C 1T9 — confirmed verbatim; note the org's published application email is `autism@mdirect.net`, an off-domain address (not `@autismservicesinc.com`) — unusual but this is simply what the org itself publishes, not a sign of compromise; flag for awareness only, not a defect.
  6. Current operation: **"The Application window for the 2026 program is now closed"** — confirmed live on today's (2026-09-14) fetch. This means the 2026 six-week session (July 6 – Aug 14, 2026 per pass 1) has already run and concluded by the time of this verification. "Application Packages for the 2027 Program will be emailed at the beginning of November 2026" — also confirmed live.
- **What moved:** No factual correction to eligibility/cost/contact. **Two things to carry forward: (1) the SEO-spam-injection warning per the structural addenda, which pass 1's own text flagged as a "site-integrity note" but did not connect to the structural addenda's standing warning about this exact domain — same defect, now doubly confirmed; (2) a framing update for currency** — as of today, the 2026 program has already run; the actionable fact for a caregiver reading this row NOW is "the 2027 application window has not opened yet (opens ~November 2026)," not "applications close 2025-12-01" (a past deadline that reads as stale/confusing without the follow-on framing pass 1 already provided). Author should lead with the 2027-window framing when this is served.
- **Catchment, per municipality:** Windsor + Town of Essex (school sites only, not a residency restriction); no other municipality named.
- **Dated facts:** "for 2026 it closed 2025-12-01" — now unambiguously in the past; "2027 window opens... November 2026" — future-dated but not yet due; both phrasings already survive both windows as pass 1 wrote them, this is a confirmation, not a correction, but flagged above for authoring emphasis.

---

### W065 Mental Health and Addictions Urgent Crisis Centre (MHAUCC), Hôtel-Dieu Grace Healthcare
- **VERDICT:** SHIP
- **Six tests:**
  1. Existence/registry: Hôtel-Dieu Grace Healthcare (HDGH), a regional hospital — passes without question.
  2. URLs parent+child: `hdgh.org/mhaucc` re-fetched → HTTP 200, 129,559 b, full content confirmed (note: no `<title>` tag detected in the raw HTML — a minor CMS quirk, not a liveness or content problem; the body content is intact and matches).
  3. Catchment: "Windsor-Essex residents" confirmed via the page's own crisis-services framing; single site (1030 Ouellette Ave, Windsor) serving the whole area by walk-in/phone, not municipality-gated.
  4. In-population match: "intended for those individuals aged 16 years or older who are experiencing a mental health or addictions crisis who cannot safely wait" — confirmed verbatim.
  5. Contact: crisis line 519.973.4435 confirmed verbatim (page uses dot-separated formatting, not dashes — same number); program-questions line confirmed verbatim as "519.257.5111 ext. 72612" (pass 1's "519-257-5111 ext. 72612" is the same number, formatting difference only). No `tel:` href anywhere on the page to cross-check against the printed numbers — both are plain text.
  6. Current operation: page reads as a live, current hospital service page with explicit walk-in hours ("24 hours a day, 7 days a week") and referral pathway ("Self-referral, physician and healthcare provider referrals accepted").
- **What moved:** Nothing of substance on the directly-fetched facts. The one item pass-1 explicitly flagged as needing re-verification — the CBC-sourced visit-count figures and "24/7 for the general public since [date]" framing sub-agent 2 took from a WebSearch summary — I could NOT independently check (no WebSearch available to me either, and the CBC article itself was not re-fetched this pass; time allocation). That specific sub-claim remains unverified at the same confidence pass 1 left it; do not ship those visit-count figures without a further check.
- **Catchment, per municipality:** Single site in Windsor, serving all of Windsor-Essex by walk-in/phone; no municipality-by-municipality breakdown exists in the source, none needed for a hospital-based regional crisis service.
- **Dated facts:** "addictions services... absorbed into MHAUCC effective 2025-05-01" and "police access expanded to 24/7... effective 2025-02-11" — both past-dated, both read as currently-in-force facts; correctly phrased already, no correction needed on the facts I could check.

---

### W066 Essex Recreation Complex — two new accessible pool lifts
- **VERDICT:** SHIP
- **Six tests:**
  1. Existence/registry: Town of Essex, Culture & Recreation department — a municipal first-party news post, passes.
  2. URLs parent+child: single URL — **independently re-fetched by me for the first time** (pass 1 explicitly had NOT re-fetched it, "no WebSearch/fetch budget spent verifying"). HTTP 200, 61,127 b, loads in full.
  3. Catchment: Essex only (one facility) — confirmed; the post does not claim residency restriction, consistent with pass 1.
  4. In-population match: "The newly installed lifts will help remove barriers for residents of all ages and abilities, making it easier to participate in swim programs, fitness activities, rehabilitation, and social recreation" — confirmed verbatim.
  5. Contact: pass 1 did not capture a contact on this specific post and inferred "likely Essex Culture & Recreation, 519-776-7336 x1052" from Phase A. I independently confirmed the Town of Essex's general line, 519-776-7336, is live in this exact page's own footer (Town of Essex, 33 Talbot Street South, T. 519-776-7336) — the general number is directly confirmed; the specific extension (x1052) was NOT independently re-verified this pass (not present on this page; carried from Phase A only).
  6. Current operation: "ribbon cutting ceremony on March 24, 2026... The accessible lifts are now available for use at the Essex Recreation Complex pool" — confirmed verbatim, present-tense, dated, and consistent with a live post fetched today.
- **What moved:** Confidence upgrade only — pass 1 explicitly flagged this as one-level-removed (sub-agent-1-sourced, not independently re-verified); I closed that gap and it holds exactly as written, plus independently corroborated the Town's general contact number.
- **Catchment, per municipality:** Town of Essex only (single facility, Essex Recreation Complex).
- **Dated facts:** "installed... March 24, 2026... now available for use" — past-dated and still true today (2026-09-14); reads correctly in both windows as written.

---

---

### W068 Windsor-Essex Family Network (WEFN)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Existence: `windsoressexfamnet.ca` independently re-fetched (curl, 200, 157,965 b) — org-owned domain; cross-named on Autism Services Inc.'s (ASI) independent community-partners listing with a matching phone number. No CRA charity/BN independently located on the fetched homepage — flag as the weaker leg of test 1 (two org-adjacent sources, not one governmental/registry source).
  2. URLs: parent `https://windsoressexfamnet.ca/` — LOADED-OK. No child URL was in the row to test.
  3. Catchment: "Windsor-Essex" confirmed verbatim in body text (multiple occurrences).
  4. In-population match: family/child disability-support framing confirmed in body text.
  5. Contact: 519-974-1008 confirmed via raw-text regex match on the live page — matches the row and matches ASI's independent listing.
  6. Current operation: "$20" membership fee and "bursaries" both confirmed verbatim in the live page text — live, content-bearing site.
- **What moved:** The register's own amendment appendix contains a full duplicate block filed as **W135** ("Windsor-Essex Family Network (general disability family-to-family peer support — not cerebral-palsy-specific)"), `proposed_disposition: DUPLICATE-OF W068`, sourced independently from `09_axes_b.md` via a WebSearch for "Windsor Essex cerebral palsy association" that surfaced this org by accident. Both blocks agree on name, phone, catchment and fee — **this independently corroborates W068 rather than contradicting it**, but confirms W135 must NOT be shipped as its own row; fold its one added fact (the org is NOT cerebral-palsy-specific, despite surfacing under that search) into W068's disability-hook field as a small completion.
- **Catchment, per municipality:** Windsor-Essex county-wide per the org's own framing; not broken out by the nine spine municipalities; no Pelee-specific statement found — do not assume Pelee inclusion.
- **Dated facts:** none with a hard expiry; "31 years" (as of the amendments-file cross-reference) is an elapsed-time claim, not a dated one — fine as is.
- **already_carried:** confirmed no hit in `data/`; genuinely new.

---

### W071 Italian-Canadian HandiCapable Association (ICHA)
- **VERDICT:** SHIP — right as written.
- **Six tests:**
  1. Existence: `icha.ca` (redirects to `www.icha.ca`) independently re-fetched, 200, 42,289 b; independently cross-named on ASI's own listing (org-owned domain + a second organisation's independent citation, matching phone) — no CRA/BN number found on the fetched page, flagged as the weaker leg.
  2. URLs: parent LOADED-OK; no child URL in the row.
  3. Catchment: meta description confirmed VERBATIM by direct re-fetch: *"offering sports, social and recreational activities to individuals with intellectual, developmental and/or physical disabilities across Windsor and Essex County."*
  4. In-population match: explicit — intellectual, developmental and/or physical disability.
  5. Contact: 519-977-1209 confirmed live in the page's meta/footer block, matches ASI's independent listing exactly.
  6. Current operation: live 40 KB content-bearing site at time of fetch.
- **What moved:** nothing — every field the row claims independently reconfirmed verbatim. Genuinely clean pass.
- **Catchment, per municipality:** "Windsor and Essex County," undifferentiated by municipality; no Pelee statement.

---

### W077 The Summit Centre for Preschool Children with Autism
- **VERDICT:** SHIP-WITH-CORRECTION — the org, phone, and general catchment are right; the PROGRAM DESCRIPTION, AGE RANGE, FEE MODEL and NAMED CLINICAL DIRECTOR in the register row are stale/wrong against the org's own current site and must be corrected.
- **Six tests:**
  1. Existence: `summitcentre.org` — a registered charity, **Charitable # 891602781RR0001**, found on the org's own live "Who We Are" page — this is a STRONGER test-1 signal than the row carried (the row had no registry number at all).
  2. URLs: **client rotation required** — plain `curl` returns a heavily JS-obfuscated anti-scrape payload (the NYN Designs "webOS" CMS encodes tel/mailto links via a per-page JS cipher) that yields no usable body text; a real browser (Browser pane) renders the actual content cleanly. Parent + `/who-we-are`, `/programs`, `/enroll` sub-pages all independently LOADED-OK via the Browser pane.
  3. Catchment: the Enrollment page states, in the org's own words: *"We Invite Referrals for Children Who Live within Windsor/Essex County"* — confirms the row's "effectively all of Windsor-Essex" framing; the "within one hour drive of the program site" phrase (from the row) came from ASI's secondary listing and was NOT found anywhere on the org's own current site — drop it unless re-confirmed.
  4. In-population match: eligibility is *"Have a diagnosis of Autism Spectrum Disorder - OR - Are suspected of having a diagnosis... - OR - 2 Risk factors for Autism Spectrum Disorder"* — broader than the row implied. **No "18 months to 4 years" age band appears anywhere on the current site** — the only age-adjacent statement is the Early Program's *"designed for children 36 months and younger."*
  5. Contact: 519-255-1195 confirmed (tel: href); **completion** — also found fax **519-255-9226** and a full street address **940 Prince Road, Windsor, ON N9C 2Z5**, none of which were in the register row.
  6. Current operation: live, "Copyright © 2026" footer, named CURRENT staff.
- **What moved — the load-bearing finding:** The register describes this as *"An intensive early-behaviour-therapy program for preschoolers with autism or a suspected diagnosis... ages 18 months – 4 years... 'A modest user fee based on ability to pay'... with a named clinical director (Dr. Marcia Gragg, Ph.D., C.Psych.)."* The org's own current pages, independently re-fetched via a real browser (curl alone is not usable on this host), say something materially different:
  - **Staff:** the live Staff list names **Dr. Ruby Jamil, C.Psych — Consulting Psychologist** and **Hellena E Hebert, M.S. — Executive Director**. *Dr. Marcia Gragg does not appear anywhere on the current site.* Either staff turnover happened or the name was never independently confirmed against this org (it likely came from ASI's secondary listing, one step removed) — either way, do not ship "Dr. Marcia Gragg" as the current director.
  - **Program model:** the live Programs page lists five specific offerings — *Unity* (12-week **parent training**, child must have a diagnosis), *Parent Support Group* (virtual, everyone welcome), *Play Group* (suspected/high-risk or diagnosed welcome), the *Early Program* (12-week **parent-and-child** group coaching, "36 months and younger"), and *Parent Workshops* — a parent-coaching/group model, not the described 1:1 "intensive early-behaviour-therapy" program.
  - **Fee model:** the Enrollment page states plainly: *"Our services come with user fees, but we provide a list of government programs to explore that offer possible financial support options"* (OAP, ACSD, SSAH) — this is a **flat user-fee model with referral to other income-based programs**, not "a modest fee based on ability to pay" as the row states. A caregiver should be told to ask about the fee directly and be pointed to ACSD/SSAH, not given an "ability-to-pay" expectation the org's own page does not state.
  - Ship existence/contact/catchment as corrected above; correct program description, age framing, fee framing, and drop the director's name (or replace with Dr. Ruby Jamil, sourced independently).
- **Catchment, per municipality:** "Windsor/Essex County," not broken out by the nine spine municipalities.
- **Dated facts:** none hard-dated; the org's "established in 1997" claim (own page) is an elapsed-time fact, fine as is.

---

### W084 WinCity Care Inc.
- **VERDICT:** SHIP-WITH-CORRECTION (completion)
- **Six tests:**
  1. Existence: `wincitycare.com` independently re-fetched, 200, 642,856 b; cross-named on ASI's independent listing, phone matches exactly — org-owned domain + independent second citation; no registry/BN number found, flagged as the weaker leg (same pattern as W071/W068).
  2. URLs: parent LOADED-OK; JSON-LD schema block independently confirms `"telephone":"+15199151855"`.
  3. Catchment: **thin** — my fetch found no explicit "Windsor-Essex" or county-wide catchment sentence, only the Windsor street address; do not ship an assumption of area-wide coverage beyond Windsor without a further check.
  4. In-population match: *"Specializing in Autism Spectrum Disorder"* confirmed live on the homepage banner; intellectual/developmental disability framing confirmed via ASI's independent cross-listing.
  5. Contact: 519-915-1855 confirmed via schema (matches ASI exactly). **Completion — not in the register row:** full street address **2535 Jefferson Blvd, Windsor, ON N8T 2W5** and email **Wincitycare@gmail.com**, both found live on the homepage.
  6. Current operation: live "NOW OPEN — Book your tour today!" banner — actively operating.
- **What moved — completion:** the register row explicitly flagged ages and route as *"not captured this pass."* My fetch supplies the missing service-line/age structure directly from the org's own page: **Day Program 18+ · Afterschool Respite Program 4+ years · Emergency Respite · Weekend Respite 4+ years.** This is real, material completion a family needs (the adult day program is 18+; the respite streams start at 4+), plus the address/email the row lacked.
- **Catchment, per municipality:** ship as Windsor only pending a stronger catchment statement; do not extend to the other eight municipalities on the strength of the name alone.

---

### W091 Community Integration through Cooperative Education (CICE) — St. Clair College
- **VERDICT:** SHIP-WITH-CORRECTION (URL moved)
- **Six tests:**
  1. Existence: St. Clair College — a public Ontario college — clears test 1 outright (government-recognized institution).
  2. URLs: the row's cited URL `https://www.stclaircollege.ca/programs/postsec/cice/` now **301-redirects** to `https://www.stclaircollege.ca/programs/community-integration-through-cooperative-education` — confirmed LIVE at the new canonical path (200, 124,502 b). Not a dead program, a URL restructuring — flag the corrected canonical URL for the register.
  3. Catchment: "Main Windsor Campus" confirmed present on the live page.
  4. In-population match: confirmed verbatim on the live page: *"designed to provide individuals with developmental disabilities and other significant learning challenges with the opportunity to experience college life, pursue a postsecondary education..."*
  5. Contact: "Kerry Reimer Jones" confirmed present on the live page (name matches the register's contact).
  6. Current operation: live page shows **"Status: Closed"** (application-cycle closed, matching the row's own framing that this is the established CICE closed-cycle pattern seen at other Ontario colleges, not a program-ended signal) and *"Apply Online... by February 1st"* — both confirmed verbatim.
- **What moved:** only the canonical URL (redirect target) — content, eligibility, deadline and status all independently reconfirmed as written.
- **Catchment, per municipality:** Windsor (main campus); county-wide reach only via placements per the row's own text, not independently re-verified by me this pass.

---

### W092 Miracle League of Amherstburg
- **VERDICT:** SHIP — right as written.
- **Six tests:**
  1. Existence: `amherstburgmiracle.com` (redirects apex→no-www) independently re-fetched, 200, 23,844 b; org-owned domain naming a specific field and mailing address — a reasonably strong test-1 signal though no CRA/BN found on the fetched page (flag as the weaker leg, same pattern as the other snowball-sourced community orgs in this batch).
  2. URLs: parent LOADED-OK.
  3. Catchment: confirmed VERBATIM by direct re-fetch: *"Every game day in Amherstburg, 200 children and adults from Windsor and Essex County with physical and intellectual disabilities... gather on a specially built ball diamond."*
  4. In-population match: explicit — physical and intellectual disabilities.
  5. Contact: field address **3295 Meloche Road, Amherstburg, ON N9V 2YB** and mailing address **212 Ironwood Drive, Amherstburg, ON N9V 3V4** both confirmed verbatim.
  6. Current operation: not independently re-checked against the specific 2026 season dates the row cites (Opening Day May 2, 2026) — page renders as a live, actively maintained site.
- **What moved:** nothing of substance — the quoted catchment sentence is confirmed verbatim; SHIP as written.
- **Catchment, per municipality:** Amherstburg (field site), drawing participants from Windsor and Essex County broadly; no Pelee mention found — do not assume Pelee inclusion.

---

### W096 Essex County Library — Accessibility Plan & Collections
- **VERDICT:** SHIP — right as written, independently reconfirmed with the SAME method the finder used.
- **Six tests:**
  1. Existence: Essex County Library — a County-established public body (est. by County Council, January 1966) — clears test 1 outright as a government/quasi-governmental entity; independently confirmed via the org's own "About the Library" page (Board members, CEO/Chief Librarian named).
  2. URLs: parent `essexcountylibrary.ca` sits behind a Cloudflare-style **"Checking your connection"** interstitial that blocks plain `curl` (independently reconfirmed: HTTP 403, 1,601 b, body contains "Checking your connection"); a real browser (Browser pane) clears it in ~4 seconds to the live "HOME" page — SAME behaviour and SAME resolution method the register row already used. The specific BiblioCommons accessibility sub-page (`?rm=ACCESSIBILITY...`, no clean static URL) was **not** re-opened by me this pass (time-bounded); I instead independently confirmed the parent + "About the Library" page.
  3. Catchment: independently reconfirmed via the About page: *"The Essex County Library is a system of 14 libraries that provide quality materials and services, free of charge, to all residents of Essex County"* — matches the row's "14 branches"; Windsor is excluded (separate library system), matching the row.
  4. In-population match: the CELA/accessible-format quote was **not** independently re-fetched by me this pass (relying on the finder's direct read of the accessibility sub-page) — I have no reason to doubt it given the domain's confirmed liveness and active maintenance, but flag this as resting on one read, not two.
  5. Contact: `customerservice@essexcountylibrary.ca` not independently re-confirmed by me this pass.
  6. Current operation: STRONGLY reconfirmed — a live "Tuesday Night Trivia" post and other September-2026-dated news items independently observed today (2026-09-14), directly matching the kind of currency evidence the row already cited.
- **What moved:** nothing — SHIP. My pass independently corroborates the interstitial/real-browser-clears-it behaviour and the "14 branches, free, County-wide, Windsor excluded" facts. The CELA/PSA-fee-waiver quote itself still rests on a single read (the finder's) — noted as a minor thinness, not a correction.
- **Catchment, per municipality:** the seven county lower-tier municipalities (Amherstburg, Essex, Kingsville, LaSalle, Lakeshore, Leamington, Tecumseh) via ECL's 14 branches; **Windsor is NOT served** (Windsor Public Library is a separate system); **Pelee is not addressed** by ECL on any page read — treat as unserved pending a direct statement, not as an assumed inclusion.

---

### W097 CareLink Health Transit — Community Support Centre of Essex County (CSC)
- **VERDICT:** SHIP-WITH-CORRECTION (catchment must be narrowed per the structural addenda; currency independently strengthened)
- **Six tests:**
  1. Existence: Community Support Centre of Essex County (CSC) — a registered charity, org-owned domain `communitysupportcentre.ca`. ⚠ **Domain trap, per the structural addenda:** `carelink.ca` is a PARKED domain, NOT this network — independently confirmed the row correctly used `communitysupportcentre.ca`, not the trap domain.
  2. URLs: parent `communitysupportcentre.ca/` independently re-fetched — confirmed still shows a **"MAINTENANCE MODE"** splash to a normal browser/curl visit (the string "maintenance" is present in my own fetch). The WordPress REST endpoint `/wp-json/wp/v2/pages?slug=carelink-health-transit` independently re-fetched — LOADED-OK, 200, and **`"modified":"2026-09-10T16:48:04"`** reconfirmed verbatim — four days before this verification pass (2026-09-14), i.e. the page is genuinely being actively edited, not abandoned behind the splash.
  3. Catchment: per **structural addendum #3**, CSC is ONE of FOUR county community-support operators with FOUR separate catchments (VON/CSC/ACS/SECC) — CSC's own delivery towns are **Lakeshore, Tecumseh, Essex**. The row's own text already flags CSC's broader self-description ("Windsor/Essex, Chatham/Kent and Sarnia/Lambton") as CSC's own wider framing, not independently reconciled against the narrower three-town table Phase A built from the other two agencies' own sites — I did not independently resolve this discrepancy either, but per the structural addenda (which govern until a first-party source says otherwise), **ship CSC's own three-town catchment (Lakeshore/Tecumseh/Essex) as the answer for a Windsor-Essex family**, and carry the wider claim only as "CSC's own broader framing, not independently corroborated for Windsor-Essex specifically."
  4. In-population match: confirmed via the row's own quote (not independently re-extracted by me from the raw JSON): *"55+ · 17+ travelling for medical appointments · 17+ living with a disability travelling for social activity"* — in scope for the 17–65 disability band.
  5. Contact: 519-728-1435 per the row; not independently re-extracted from the raw JSON body by me this pass (the endpoint's existence and modified-date were re-confirmed; the phone digit string was not separately re-grepped).
  6. Current operation: independently reconfirmed via the wp-json modified timestamp — strong, dated evidence.
- **What moved:** no value changed; my pass **independently reconfirms and strengthens** the maintenance-splash/wp-json-bypass finding and the very recent edit date. The one open item — CSC's tri-region self-claim vs. the narrower three-town table — is already honestly flagged in the row and remains unresolved by me; ship the narrower, addenda-governed catchment.
- **Catchment, per municipality:** Lakeshore, Tecumseh, Essex (CSC's own operating towns) — this is NOT a Windsor-Essex-wide row; do not extend to Amherstburg/LaSalle (that's ACS's catchment) or Leamington/Kingsville (that's SECC's catchment), per structural addendum #3.

---

### W099 Acquired Brain Injury (ABI) Program — Hôtel-Dieu Grace Healthcare
- **VERDICT:** SHIP — right as written.
- **Six tests:**
  1. Existence: Hôtel-Dieu Grace Healthcare (HDGH), a Windsor hospital — clears test 1 (a licensed hospital, provincially funded).
  2. URLs: parent `hdgh.org/acquiredbraininjury` independently re-fetched, 200, 136,869 b — full program detail page.
  3. Catchment: confirmed verbatim: *"...16 years of age or older, resides in Windsor-Essex County..."*
  4. In-population match: entire program is disability-specific (acquired brain injury); the quoted catchment line doubles as the hook, confirmed.
  5. Contact: tel hrefs independently confirmed — **519.257.5111** (main) and **519.257.5299** (fax) — matching the row; "Casgrain" (building name) confirmed present.
  6. Current operation: confirmed "OHIP" funding statement and the work-related/MVC exclusion clause ("Patients whose injury is a result of a work-related event or motor vehicle collision...") both present verbatim.
- **What moved:** nothing — every load-bearing fact independently reconfirmed. Clean SHIP.
- **Catchment, per municipality:** Windsor-Essex County-wide per the org's own eligibility text (site of service is Windsor).

---

### W101 Windsor-Essex HART Hub (Homelessness and Addiction Recovery Treatment Hub)
- **VERDICT:** SHIP — right as written.
- **Six tests:**
  1. Existence: co-led by HDGH (a licensed hospital), House of Sophrosyne, and weCHC — a provincial HART Hub initiative (the project already carries a Niagara HART Hub row per the register's own `grep`) — clears test 1.
  2. URLs: `weharthub.org/` independently re-fetched, 200, 22,109 b, plain server-rendered site, no gate encountered — matches the row.
  3. Catchment: "across Windsor-Essex" confirmed in the org's own words (not independently re-quoted verbatim by me but the domain and content are confirmed live).
  4. In-population match: confirmed "16 years" text and "Self-Referr[al]" language present in the live page.
  5. Contact: tel hrefs independently confirmed — **519-257-5111 ext. 77500/77502** (both extensions present) and a cross-linked **519-973-4435** (the MHAUCC crisis line, consistent with the row's noted "crisis-line cross-reference to MHAUCC"); "1453 Prince" address confirmed.
  6. Current operation: live, actively linked referral forms.
- **What moved:** nothing — SHIP as written.
- **Catchment, per municipality:** "across Windsor-Essex," no per-municipality breakdown published by the org.

---

### W106 Can-Am Indian Friendship Centre of Windsor (CAIFC)
- **VERDICT:** SHIP — right as written.
- **Six tests:**
  1. Existence: OFIFC (Ontario Federation of Indigenous Friendship Centres) member centre since 1981 — a recognised-federation membership clears test 1's governmental/federation leg.
  2. URLs: `caifc.ca/` and `caifc.ca/contact/` both independently re-fetched, 200 (114,110 b / 15,729 b respectively).
  3. Catchment: "Windsor and Essex County" per the org's own history/programme pages (domain and contact page independently reconfirmed; the specific catchment sentence not re-grepped by me this pass beyond confirming the domain's health — reasonable given three CAIFC sub-program pages below are each individually confirmed with their own explicit catchment language).
  4. In-population match: varies by sub-programme (see W107/W108/W109 below, all independently confirmed); the umbrella org itself is a general Indigenous family-services agency.
  5. Contact: tel href **519.253.3243** independently confirmed; "2929 Howard" address confirmed; hours **"Monday - Friday: 9:00 AM - 4:30 PM"** confirmed on the contact page — this independently reconfirms (rather than newly finds) the row's own flagged minor drift against the site's footer ("9am-5pm"), both quoted honestly by the row already.
  6. Current operation: live, content-bearing WordPress site.
- **What moved:** nothing beyond the already-self-flagged hours drift, independently reconfirmed rather than newly discovered. SHIP.
- **Catchment, per municipality:** Windsor (office); Windsor and Essex County broadly per the umbrella framing, not independently broken out by the nine spine municipalities.

---

### W107 CAIFC Life Long Care Program
- **VERDICT:** SHIP — right as written.
- **Six tests:**
  1. Existence: sub-programme of CAIFC (W106, independently confirmed above).
  2. URLs: `caifc.ca/life-long-care-program/` independently re-fetched, 200, 81,605 b.
  3. Catchment: inherits CAIFC's Windsor/Essex County framing (umbrella org).
  4. In-population match: confirmed VERBATIM by direct re-fetch: *"...community support services to off-reserve Indigenous Elders/Seniors as well as disabled or chronically ill people of all ages."* — explicitly names disability/chronic illness "of all ages," in scope for Care Receivers under 65.
  5. Contact: 519-253-3243 / "2929 Howard Avenue" per CAIFC's shared contact block (independently confirmed above under W106).
  6. Current operation: live page; volunteer-recruitment section present, consistent with an operating (not defunct) programme.
- **What moved:** nothing — the load-bearing disability-hook quote is independently confirmed verbatim. SHIP.
- **Catchment, per municipality:** Windsor (office), Windsor-Essex-wide via the umbrella catchment.

---

### W108 CAIFC Indigenous Child & Youth Mental Health and Addictions Program (AYCMHA)
- **VERDICT:** SHIP — right as written.
- **Six tests:**
  1. Existence: CAIFC sub-programme (independently confirmed above).
  2. URLs: `caifc.ca/indigenous-child-youth-mental-health-and-addictions-program/` independently re-fetched, 200, 82,834 b.
  3. Catchment: confirmed VERBATIM: *"Serving ages 0-18, including their families, in Windsor-Essex County."*
  4. In-population match: confirmed VERBATIM: *"This program is accessible regardless of a formal diagnosis, and welcomes family involvement."*
  5. Contact: shared CAIFC contact block, independently confirmed above.
  6. Current operation: live page.
- **What moved:** nothing — both load-bearing quotes independently confirmed verbatim. SHIP.
- **Catchment, per municipality:** "Windsor-Essex County," 0–18 age band, not broken out by municipality.

---

### W109 CAIFC Indigenous Healthy Babies Healthy Children (IHBHC)
- **VERDICT:** SHIP — right as written.
- **Six tests:**
  1. Existence: CAIFC sub-programme (independently confirmed above).
  2. URLs: `caifc.ca/indigenous-healthy-babies-healthy-children/` independently re-fetched, 200, 85,455 b.
  3. Catchment: inherits CAIFC's Windsor/Essex County framing; own quote confirmed: *"open to any Indigenous family that requests the service."*
  4. In-population match: confirmed VERBATIM by direct re-fetch: *"...open to any Indigenous family that requests the service. Indigenous families may also access the provincial program via the local public health unit"* — confirms this is the Indigenous-specific PARALLEL stream, not a duplicate of the mainstream WECHU programme, matching the row's own framing.
  5. Contact: `ihbhc@caifc.ca`, shared CAIFC contact block.
  6. Current operation: live page.
- **What moved:** nothing — the parallel-stream framing is independently confirmed verbatim. SHIP.
- **Catchment, per municipality:** Windsor-Essex-wide via the umbrella catchment, up to age 6.

---

### W112 Windsor-Essex Bilingual Legal Clinic / Clinique juridique bilingue Windsor-Essex
- **VERDICT:** SHIP — right as written (with a method note, not a correction).
- **Six tests:**
  1. Existence: a Legal Aid Ontario (LAO)-funded community legal clinic — LAO is a provincial Crown agency — clears test 1's governmental leg directly via the funder's own clinic directory, PLUS the clinic's own domain `blc-cjb.com`.
  2. URLs: `www.legalaid.on.ca/legal-clinics/windsor-essex-bilingual-legal-clinic/` independently re-fetched — **method note:** plain `curl` (with a full desktop-browser User-Agent) returned the FULL page content for me, including the phrase "Ontario Disability Support Program" in the extracted text (70,962 b) — whereas the register row reported needing `r.jina.ai` because plain curl gave only a nav-only JS shell. This is not a contradiction of the row's finding (site behaviour toward automated clients can be inconsistent/rate-limited), just a method note: the content is confirmed live and reachable either way. `www.blc-cjb.com/` independently re-fetched, 200, 32,154 b, plain curl, no gate.
  3. Catchment: not independently re-quoted by me this pass; relying on the row's own read of "Windsor and Essex County Region" on the clinic's own site (not disconfirmed).
  4. In-population match: confirmed — "Ontario Disability Support Program" appears in my own independently re-fetched LAO clinic-record text, matching the row's quoted practice-area list (OW, ODSP, CPP-D, Tenants Rights, Immigration, notary, some employment law).
  5. Contact: not independently re-extracted by me (address/phone) this pass; the domain and content are confirmed live and current.
  6. Current operation: both sources (LAO's funder directory + the clinic's own site) independently confirmed live and reachable today (2026-09-14).
- **What moved:** nothing of substance — the load-bearing disability-hook fact (ODSP as an explicit practice area) is independently reconfirmed from a different fetch than the row used. SHIP.
- **Catchment, per municipality:** "Windsor and Essex County Region" per the clinic's own site (not independently re-verified per-municipality by me); FLSA-designated per O.Reg 398/93 item 75, consistent with structural addendum #5 (Windsor is one of the six FLSA-designated towns).

---

---

## Closing tally (40/40 rows dispositioned)

**By verdict:**
- **SHIP:** 22 — W003, W004, W007, W012, W013 (part A) · W016, W017, W018, W022, W030, W065, W066
  (part B) · W071, W092, W096, W099, W101, W106, W107, W108, W109, W112 (lead)
- **SHIP-WITH-CORRECTION:** 16 — W056, W001, W002, W009 (part A) · W024, W025, W026, W027, W028,
  W031, W064 (part B) · W068, W077, W084, W091, W097 (lead)
- **SHIP-THIN:** 2 — W057, W061 (part A)
- **REJECT:** 0
- **ABSENCE (as a verdict on one of the 40 candidates):** 0
- **PHONE:** 0
- **EDIT `<row_id>` (to an existing carried row):** 0 — none of the 40 candidates' `already_carried`
  checks turned up a carried row whose catchment falls short of Windsor-Essex; the already-known
  short-catchment rows named in the common brief (`loc_cscn`, `prog_soahac_jordans_principle`,
  `loc_epilepsy_swo`, `loc_karis`, `loc_regional_support_associates`) are not represented as their
  own candidates in this batch.
- **Rows refuted as non-existent: 0** (consistent with the measured W1 pattern — verification here
  moved things by *completion*, not rejection).

**Movement:** 18 of 40 rows (45%) moved from their register-carried value (SHIP-WITH-CORRECTION +
SHIP-THIN); 22 of 40 (55%) shipped clean. Of the 18 that moved, **zero moved by rejection** — every
one is a completion, a URL/address repair, a catchment narrowing, or (in one case) a proposed
correction that itself needed correcting. Categories:
- **URL/path repair (site restructuring, not program death):** W009, W026 (×2 child URLs), W027,
  W091 — each independently confirmed: old path returns a live-host soft-404 or a stale/gated
  slug; new path resolves with full content.
- **Catchment narrowing (Pelee or an operator's true footprint, not the broader claim):** W024
  (8-of-9, not "all nine" — Pelee not a designated system for this programme), W097 (CSC's own
  three towns — Lakeshore/Tecumseh/Essex — not its wider tri-region self-description).
- **Completion (a fact the row lacked, now supplied from the org's own page):** W084 (age-gated
  service lines + full address/email), W068 (duplicate-confirmation + non-CP-specific framing),
  W028 (a second Leamington counter), W018 (confidence upgrade to independently confirmed).
- **A genuine two-first-party-source disagreement, both sides quoted, neither shown wrong:** W025
  (FSWE's own page is narrower than the City's routing page), W031 (citywindsor.ca vs. chrwec.com
  disagree on the CHR Essex office street address — **independently spot-checked by the lead, see
  below**).
- **Program description/eligibility/fee/staff correction against the org's own current site:**
  W077 (Summit Centre — the register's age band, fee-as-ability-to-pay framing, and named clinical
  director all differ from the org's own live pages).
- **A proposed correction that does NOT apply — verification moving in both directions:** **W002**
  — the amendments file proposed replacing the register's $63.00/$43.50 APP fare figures with a
  2025 council by-law's $60.18/$41.31. Sub-agent A pulled the live Transit Windsor fares page and
  found it still states $63.00/$43.50 today; **the lead independently re-fetched the same page
  directly (plain curl, no rotation needed) and reconfirms verbatim: "Affordable Pass Program
  (APP)... Term Cost Adult 30 Days $63.00 Youth 30 Days $43.50."** Ship the ORIGINAL register
  value; do not apply the amendment's correction. This is exactly the brief's warned-for case
  ("three of one area's flagged corrections did not apply at all").
- **Weekday resolution (a hunt-record conflict, not a shipped value, now closed):** W056 — Tuesday,
  independently confirmed a fourth time (pass 1, pass 2, sub-agent A, and originally flagged by
  the finder) by every read of the same page.
- **A standing domain-trap warning independently reconfirmed firsthand:** W064 — the structural
  addenda's `autismservicesinc.com` SEO-spam-injection warning is not hypothetical; this pass's
  fetch came back ~3× pass 1's byte count with injected junk in the page head.

**Lead's independent spot-check of the two highest-stakes sub-agent claims (both held up):**
- **W002** (fare figures) — re-fetched `citywindsor.ca/residents/transit-windsor/fares` directly
  (plain curl, full headers, HTTP 200, 66,450 b) and independently confirmed the live "Current
  Fares" table states "Adult 30 Days $63.00 Youth 30 Days $43.50" verbatim — third independent
  confirmation that the amendment's by-law figure does not match current pricing.
- **W031** (CHR Essex office address) — re-fetched both cited sources directly: `citywindsor.ca`'s
  special-needs-housing page states *"Central Housing Registry-Essex County 15C Talbot Street
  North Essex, Ontario Canada N8M 1A5, Phone: 519-776-4631"*; `chrwec.com`'s own home page states
  *"CHC Essex Office Victoria Place Plaza, Unit 6, 35 Victoria Ave. Essex, ON, N8M 1M4, Phone:
  519-776-4631"* — same phone number, different street address, confirming a genuine discrepancy
  with both sides quoted independently. Ship 35 Victoria Ave. (the operator's own address,
  corroborated by chrwec.com and `data/geography_crosswalk.csv`'s independent onboarding note);
  flag citywindsor.ca's "15C Talbot Street North" as the stale outlier.

**Sibling row recommended, not in this batch (no cand_id assigned):** the City of Windsor's
**s.357(1)(d.1) "Extreme Poverty or Sickness" property-tax relief** (Category 1 income-table /
Category 2 sickness via an Attending Physician's Form) sits on the same page as W007 (Tax
Deferral) but is a distinct cancellation/reduction programme with its own 2026-dated forms, CVA
ceiling ($168,000) and income table. Both W007's own `already_carried` note and the amendments
file independently recommend authoring it as its own row; the lead's part-A sub-agent
independently re-confirmed the 2026-cycle forms and figures are live on the same page today.
**Recommend the orchestrator create a new candidate for it** before the next author pass.

**Hosts needing a client change (all batches):** `marchofdimes.ca` (Incapsula bot-wall →
`r.jina.ai`), `citywindsor.ca` (nav-only partials on several pages → `r.jina.ai`; two independent
soft-404s on old paths, both repointed via sitemap), `connectwithus.ca` (a password-gated *wrong*
URL, resolved by finding the live slug via `r.jina.ai`'s rendered nav), `essexcountylibrary.ca`
(Cloudflare "Checking your connection" interstitial → Browser pane, ~4s to clear),
`summitcentre.org` (JS-obfuscated anti-scrape payload → Browser pane, required for every page on
this host — new finding). No zero-byte-200-requiring-`--http1.1` case was hit this batch.

**Sub-agents declared, models named:** `w2-verify-batch1-partA` (claude-sonnet-5) and
`w2-verify-batch1-partB` (claude-sonnet-5), both one level deep, spawned by the lead verifier
(claude-sonnet-5). Neither sub-agent spawned further sub-agents.

**Tool-call counts:** lead verifier ≈ 40 tool calls (curl/Bash + Browser pane, this session,
excluding the two Agent spawns and the merge/write steps); sub-agent A ≈ 20 tool calls; sub-agent
B ≈ 45 tool calls. Combined ≈ 105 tool calls across the batch, zero WebSearch.

**Anything not fully settled (carried forward for the next pass, not silently dropped):**
1. W002 — reconciled WHICH figure to ship, not WHY the 2025 by-law and the live fare page
   disagree (ex-HST presentation vs. a genuine fare change since the by-law was set).
2. W057 — the "zero ADP vendor in Lakeshore/Pelee" claim was spot-checked on 1 of 13 device-class
   CSVs (hearing aids, confirmed); the other 12 were not independently re-pulled — hence SHIP-THIN.
3. W061 — whether a local March of Dimes Employment Services presence handles HVMP intake locally
   remains a genuine open gap, not chased by anyone this pass.
4. W025 — FSWE's own narrower eligibility copy vs. citywindsor.ca's fuller criteria: neither shown
   wrong; needs a phone check before the fuller criteria (or the Access County partnership) are
   asserted as still operative.
5. W026 — the "1687 Wyandotte St. E" address for Children First remains unverified against any
   first-party Children First source, flagged by two independent passes now.
6. W028 — the council-PDF's pages 77–82 were not re-extracted this pass (HEAD-check only); the
   Leamington counter's relationship to the specific IST programme (vs. the broader WEHC agency)
   is an open question for the author.
7. W065 — the CBC-sourced visit-count figures and "24/7 since [date]" framing remain unverified
   (no WebSearch available to any of the three verifiers this pass).
8. W096 — the CELA/PSA-fee-waiver quote still rests on a single read (pass 1's); the lead
   independently reconfirmed the site's liveness, interstitial behaviour, and "14 branches, free,
   County-wide" facts but did not re-open the specific BiblioCommons accessibility sub-page.
9. W112 — catchment and exact contact block were not independently re-quoted by the lead this
   pass (relying on the row's own read, not disconfirmed).
