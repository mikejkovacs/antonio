# Toronto retro sweep — 08 ADVERSARIAL CRITIC (Phase B2) — FINAL

Ran 2026-08-18. All 23 finder/orchestrator files read in full (≈9,800 lines), then live
verification with WebFetch, WebSearch, curl, and — unlike every finder — **a real browser**
(the Claude Browser pane), which by itself dissolved two of the sweep's three headline
NEEDS BROWSER items.

**Verdict up front: the sweep has CONVERGED on breadth.** I surfaced **0 evidence-complete new
shippable rows** (2 leads below the bar), which is under the ≤2 threshold. What the sweep still
needed was this correction pass: **1 finder correction was itself wrong (ODSP-ES), 1 warning was
inverted (the 2018 dollar figures are current), and 2 evidentiary claims need re-labelling before
rows are written.**

---

## 1. CORRECTIONS

### 1.1 ⚑ THE ODSP EMPLOYMENT SUPPORTS DISPUTE — SETTLED, and finder 04's correction is the wrong one
- **Finder 04's claim (04_provlocal.md §A, "CORRECTION TO THE TASK PREMISE"):** the prior area's
  "ODSP-ES is retired" finding "does NOT hold up" because the MCCSS ODSP-ES directives are live,
  last updated 2026-03-10, and directive 3.1 still describes the client-chooses-a-provider
  mechanic. It recommended: "do NOT encode 'ODSP-ES is retired' in Layer 1, and re-open the prior
  area's row that did."
- **What I established (loaded live, 2026-08-18):** the ODSP-ES policy-directives collection page
  (`ontario.ca/document/ontario-disability-support-program-policy-directives-employment-supports`,
  last updated 2026-03-10) carries a page-level scope note the finder missed:
  > **"These directives are only for First Nations sites providing ODSP employment supports.
  > If you are a person with a disability looking for a job or to develop new skills, contact
  > Employment Ontario."**
  (The same wording appears on the directive 1.1/preamble pages per search corroboration.)
- **Resolution:** BOTH areas were half right — the classic half-right-correction trap the brief
  names. The prior area's "retired" is correct **for the mainstream population**: the delivery
  route for a non-First-Nations Toronto ODSP recipient is Employment Ontario (WCG Services SSM /
  eoworks.ca, centralized intake 1-888-353-8140), exactly as finder 04's own IES evidence shows.
  Finder 04's counter-correction is the over-reading: the directives are alive *only for First
  Nations delivery sites*, so their currency proves nothing about the mainstream provider-list
  model. **Do not re-open the prior area's row. Encode: "ODSP-ES continues only at First Nations
  delivery sites; everyone else → Employment Ontario," quoting the ministry's own sentence.**
  The 2026-03-10 directive update date and the client-pathway prose are consistent with this —
  they govern the surviving First Nations stream.
- **Why this matters:** it is the exact failure mode the brief warns about (stopping at the first
  contradicting source), and it was about to propagate as a cross-area row reversal.

### 1.2 The Toronto Renovates 311 article is DELETED, not JS-blocked — re-label the evidence
- **Finders' claim (01, 04, 05, all independently):** the 311 KB article
  `?kb=kA06g000001cw0zCAA` is "JS-only / NEEDS BROWSER"; a browser pass was expected to capture
  the City's verbatim "discontinued and is not expected to be reactivated" statement live.
- **What I established (real browser, 2026-08-18):** the URL renders a complete, normal page —
  and it is the generic **"Financial Support for Homeowners"** page (breadcrumb Housing & Shelter
  → Financial Support for Housing, Date modified 2026-03-23, full program enumeration, no repair
  program). Meanwhile a *different* 311 KB id (see 1.3) renders its article perfectly well in the
  same browser. So the 311 KB system is fine; **the Toronto Renovates article no longer exists**
  — the router falls back to the parent page. A Wayback CDX query for the exact article URL
  returned no captures (caveat: CDX is encoding-sensitive on query strings).
- **Consequence for the row:** the ABSENCE STANDS — it rests safely on (a) the live 301 of the
  program URL, (b) the CDX 200→302 timeline on the program URL, (c) the successor page's
  enumeration (which I re-verified in the browser myself), (d) 03_sub's City site-search API
  enumeration and the January-2019 intake-suspension banner from the last archived capture. But
  the strongest sentence — "…is not expected to be reactivated" — **cannot be cited as a live
  City statement.** It must ship as a dated archival statement (311 KB article, posted ~2024-03-27,
  retrieved via search index, article since deleted). The stated *reason* ("insufficient
  provincial program funding") is correct as of that dated statement, and 03_sub's 2023 archived
  banner independently corroborates the provincial-funding cause ("pending confirmation from the
  Province of Ontario on Toronto Renovates funding allocation").
- **The Housing Secretariat routinely-disclosed-records page** still listing "Toronto Renovates"
  is NOT contrary evidence: 03_sub correctly identified it as an FOI records-inventory (page text
  "Revised April 2023") — it catalogues records that exist, not programs that run. Safe to ship
  the absence.

### 1.3 The Front/Side Door garbage collection KB id is the WRONG article — the program's eligibility prose is still unlocated
- **Finders' claim (01 + 01_sub_ops, shared NEEDS BROWSER item):** kb id `kA06g000001cvfgCAA`
  is the Front or Side Door Garbage Collection article; a browser would yield the published
  eligibility wording and physician-form route.
- **What I established (browser, 2026-08-18):** that kb id renders **"Report Missed Waste
  Collection"** (Date modified 2026-07-13) — a different article. It does confirm the service
  exists ("For laneway or front/side door collection, leave your bins and/or items at your usual
  collection point"), but the physician-signature eligibility wording remains **third-party only**
  (Senior Toronto snippet; seniortoronto.ca does not resolve). The candidate is real (the City's
  own disability index lists it) but its eligibility/application block is still below the six-test
  bar. Route: 311 request for the form; one 311 call closes it.

### 1.4 Finder 03's stale-directive warning is INVERTED for the figures I spot-checked
- **Finder 03's claim (§Q):** the Mandatory/Discretionary directive (2018-10-02) and Temporary
  Care Assistance directive (2018-10-01) are stale; the $274/$224 TCA amounts are "almost
  certainly superseded"; "verify every dollar figure."
- **What I established:** the *provincial* OW directive 3.10 currently publishes exactly
  **$274 first child / $224 each additional child** (plus a northern rate of $440/$326 north of
  the 50th parallel, irrelevant to Toronto), and the Guide Dog Benefit is currently **$84/month
  per dog** on both the City page and the ODSP income-support directive 9.9. The 2018 dates
  reflect the OW rate freeze finder 03 itself quoted ("no increase to OW rates since 2018") —
  the pages are old because the rates are frozen, not because the figures drifted. **Verification
  posture for the build: check the provincial directive per figure, but expect confirmation, not
  correction.** (I did not individually verify $39.15 vision / $500/$253 employment start-up /
  $230 Transition Child Benefit; same freeze logic applies.)

### 1.5 Guide Dog Benefit — the accreditation gate has been ruled DISCRIMINATORY and is still enforced (no finder caught this)
- Finder 03 (§A8) transcribed the eligibility verbatim: the dog must be "certified … by an
  accredited training facility." What it missed: the **HRTO ruled that requirement discriminatory
  (disability) and the Divisional Court upheld the ruling 2024-07-18** (Income Security Advocacy
  Centre; CBC reporting notes it continues to be enforced regardless).
- **Why it matters:** an owner-trained or non-accredited-program service dog — common in exactly
  our population — is the eligibility-prose trap here. The honest answer is two-layered: "as
  administered you need accredited certification; that requirement has been ruled discriminatory
  and is under challenge." Ship as depth on the Guide Dog Benefit candidate.

### 1.6 Fair Pass fare capping — VERIFIED INDEPENDENTLY, with one knock-on nobody caught
- I loaded the page the council sub-agent asked someone to load
  (`ttc.ca/riding-the-ttc/Updates/Monthly-fare-capping-coming-to-the-TTC`): **confirmed.**
  Fare capping launches 2026-09-01; ride free after **47 paid trips** in a calendar month on the
  same PRESTO card/mobile wallet/debit/credit; **"Fair Pass customers will be eligible for fare
  capping"** at the same 47-trip threshold (at their discounted single fare); discontinued as of
  2026-08-31: Youth/Adult/Senior monthly passes, the **Fair Pass monthly pass**, and Youth/Senior
  12-month passes. **Continuing: Adult 12-Month Pass and Post-Secondary monthly pass** — worth
  stating so the row doesn't overclaim "all passes ended."
- **The knock-on (new):** TESS **Medical Transportation** (finder 03 §K2) caps reimbursement at
  the **"Cost of TTC Monthly Pass"** — a fare product that ceases to exist 2026-08-31. The cap's
  denominator is being retired; the City will have to re-denominate. Flag on that row with a
  refresh trigger for September 2026.
- Everything else in the transit answer survives: the ~36% Fair Pass single-fare discount, the
  Wheel-Trans fare-media change (tokens/tickets/day passes ended 2025-12-31) is consistent with
  the capping move.

### 1.7 The respite-registry absence — CONFIRMED at the primary source, with one phrasing requirement
- I loaded `respiteservices.com` (closure notice) in the browser: effective 2025-04-01 the site
  is non-operational; the notice lists **17 surviving community host agencies — Toronto is not
  among them** (Halton=CWSDS · Peel=CDRC Peel · York=YSSN · Durham=DFR · Hamilton=Rygiel ·
  Simcoe=Empower Simcoe+Catulpa · Ottawa=SCS · plus Algoma, Chatham-Kent, Frontenac, Muskoka/
  Nipissing, Perth, Sudbury, Thunder Bay, Kenora, Windsor-Essex). Geneva Centre (Toronto) was the
  owner-host and exited. `supportyourway.ca` fails TLS even in a real browser (navigation denied)
  — a family cannot reach it either.
- **Phrasing requirement:** the notice says "**alternative solutions are being explored.**" Ship
  the Toronto absence as "no successor host as of 2026-08" with a refresh trigger, not as a
  permanent state. The Surrey Place "While You Wait" list still routing families to
  respiteservices.com/CHAP (finder 06) makes the stale-referral warning correct.

### 1.8 Small corrections to finder routing notes
- **Hanen/TPSLS intake route (finder 02, late finds):** the 211 Hanen record (updated 2026-08-09)
  says "To apply for Toronto Preschool Speech and Language Services, call 416-921-1073" (Hanen's
  own line). The lead agency's current published route is Surrey Place's online portal /
  1-833-575-KIDS, and delivery partners (George Hull) state referrals go **only** through Surrey
  Place. `tpsls.on.ca` is dead (school-boards sub-agent). Finder 02's "follow up on TPSLS as a
  system we don't carry" is already answered by finder 04's PSL structure — do not build a TPSLS
  row; treat the 211 record's intake instruction as legacy until a call confirms otherwise.
- **TESS Cooling Devices (finder 03 §A1):** the 2026 window was May 1 – Jul 31. **It is closed
  today.** The row must carry the window as an annual cycle, and any answer given now says
  "reopens ~May 2027; interim route = Hardship Fund medically-based AC (EX31.2, up to 2,400 units
  summer 2026)." The finder recorded the window; no one said out loud that it is currently shut.

---

## 2. NEW SHIPPABLE FINDS

**None that clear the six-test bar today.** Two leads worth the verifier's next hour:

1. **Toronto community-based FASD worker (designation layer).** ontario.ca's FASD page (updated
   2026-08-17) routes families to "the Special Needs Coordinating Agency in your area to connect
   with a community-based FASD worker," with the provider directory at `fasdinfotsaf.ca`, and a
   separate **Indigenous FASD/Child Nutrition Program** delivered by 21 Indigenous providers
   province-wide (2026-27 MCCSS service objectives confirm the stream). Nobody swept either
   designation for Toronto. The sweep's only FASD entities are Surrey Place's FASD clinic (6–18,
   confirmed-exposure gate) and FASworld's parent group — the *worker/coordinator* layer is
   plausibly a real Toronto row (or a verified absence). Not evidence-complete: no Toronto agency
   named yet.
2. **Indigenous-specific disability services in Toronto generally** (e.g. Native Child and Family
   Services of Toronto, 30 College St, 416-969-8510; the five Indigenous CYMH agencies finder 04
   listed but no one opened). A whole category with zero coverage in any finder file — see §3.

---

## 3. STRUCTURAL CRITICISMS

1. **The sweep ran on six modalities, not seven.** Finder 07 (gap-fill) was lost to the host
   sleep and delivered a 4-line stub with zero candidates; finder 06's hospitals sub-agent was
   killed before writing anything. Any convergence statement must not count modality 07 as swept,
   and **SickKids + CAMH family-resource guides remain formally unswept** (06 says so itself; its
   solo Holland Bloorview salvage produced the sweep's two best benefit rows, which suggests the
   unswept hospital guides are the highest-yield remaining surface).
2. **No finder had a browser, and the NEEDS BROWSER debt is partly imaginary.** ~19 items were
   deferred as "JS-only, needs browser." My browser pass showed the 311 KB system renders fine —
   one headline item was a *deleted article* (1.2) and another was a *mislabeled article id*
   (1.3). Standing fix for W1/W2: give ONE agent (or the critic) browser access during the sweep,
   and require that any "JS-only" claim distinguish "renders elsewhere in a browser" from "gone."
3. **Directive-citation rule:** finder 04 quoted ODSP-ES directives 1.1 and 3.1 accurately and
   still produced a wrong conclusion because the *collection page's scope banner* ("only for
   First Nations sites") was never captured. Rule for the runbook: when a directive is cited,
   capture the collection/landing page's scope and audience statements, not just the directive body.
4. **Search-index-derived sentences must ship dated and marked archival.** The Renovates
   discontinuation sentence survives only in search indexes of a deleted page. The sweep's
   convention (quote + URL + LOADED-OK status) handled this well overall; the gap is that three
   finders expected a browser to convert the snippet to a live source and none flagged the
   possibility that the page was simply gone.
5. **Categories with zero coverage across all files:** Indigenous-specific services (no finder
   touched NCFST, Anishnawbe Health, 2-Spirits beyond a TCCS partner mention); the francophone
   axis (Centre francophone du Grand Toronto appears only as a PSL French route); EarlyON
   specialized developmental streams (06 left it as an open thread); the fee-for-service DS
   agency MyMaps layer (JS-only, never opened). Each is one line here per the brief; W1/W2 should
   assign them explicitly.
6. **What the sweep did WELL, for the record:** the 211 finder self-diagnosed its own recall
   limit (BIST surfaced only under exact-phrase — direct evidence OR-matched enumeration
   under-recalls); the org-verification sub-agent's directory-vs-own-site diffs (CALC's $120/day,
   DANI's Vaughan reality, Broadview's expired TLS) are exactly the verification layer the
   project's measured 25%-refutation rate demands; and the orchestrator's picker finding (the
   City's own disability filter returns 6 of ~15 relevant benefits) is the best structural fact
   of the whole sweep.

---

## 4. WHERE I HUNTED (including nulls)

**Read in full (23 files):** critic brief · inventory · corrections.md · city_benefits_picker.md ·
01_municipal (+hunt, both subs via the merged file) · 02_211index · 03_cmsm (both pages) ·
04_provlocal · 05_news · 06_snowball (both pages) · 07 stub + hunt · grep passes across
05_news_sub_council, 03_sub_housing, 02 verify for Fair Pass / Housing Secretariat / supportyourway
claims.

**Live checks (every one, with result):**
- Browser `?kb=kA06g000001cw0zCAA` → renders generic homeowners page; article deleted (1.2).
- Browser `?kb=kA06g000001cvfgCAA&searchTerm=side door` → renders "Report Missed Waste
  Collection" (2026-07-13); wrong article id (1.3).
- Browser `respiteservices.com` → closure notice + 17-host list, Toronto absent (1.7).
- Browser `supportyourway.ca/Toronto` → navigation denied (broken TLS) — even a real browser
  fails; the family-facing failure is total.
- curl Wayback CDX for the exact 311 article URL → no captures returned (encoding caveat noted).
- WebFetch `ttc.ca/riding-the-ttc/Updates/Monthly-fare-capping-coming-to-the-TTC` → Fair Pass
  capping confirmed, discontinued/continuing pass lists captured (1.6).
- WebFetch ODSP-ES directives collection page → First Nations scope note captured (1.1);
  two slug guesses for directive 1.1 404'd; WebSearch corroborated the same wording on the
  1.1/preamble pages.
- WebSearch OW TCA amounts → provincial directive 3.10 confirms $274/$224 current (1.4).
- WebSearch guide dog benefit → $84 confirmed + HRTO/Divisional Court ruling surfaced (1.5).
- WebSearch Toronto respite successor 2026 → nothing newer than the closure notice; no successor
  host announcement found (null that supports the absence).
- WebSearch front/side door eligibility → physician-signature wording exists only on
  seniortoronto.ca (dead to fetch) and a 2012-era City PDF; program prose still unlocated (1.3).
- WebSearch NCFST FASD + WebFetch ontario.ca FASD page (updated 2026-08-17) → FASD worker
  designation layer + Indigenous stream identified; no Toronto provider named (§2).

**Deliberately not hunted:** everything the hunt files record as swept — toronto.ca trees, the
211 Central taxonomy batteries, TESS directive index, eoworks roster, TTC accessibility tree,
school-board guides, Surrey Place referral list rings. I spent zero budget re-walking them.

## 5. Tool-call count

**48** (32 file reads/greps/writes over the finders' corpus · 16 live-verification calls:
7 browser, 5 WebFetch, 5 WebSearch, 2 curl — one batch shared).
