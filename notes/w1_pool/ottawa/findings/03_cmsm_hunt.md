# Ottawa — Modality 03_cmsm — hunt record

All read 2026-08-21. Lead: Sonnet 5 (claude-sonnet-5, thinking off), working directly on
Silo 1 (OW/ESS discretionary), Silo 4 (property tax/water), Silo 6 (residential care/
domiciliary hostel). Two Sonnet-5 sub-agents spawned, one level deep, per the brief's "at most
2, ONE level deep" rule:

- **Sub-agent A ("Ottawa CMSM housing silo research"), model `claude-sonnet-5`** — briefed on
  Silo 2 (Housing: RGI registry, COHB, housing-stability fund, supportive housing, home-
  accessibility grant). Spawned zero sub-agents of its own (brief forbids it). Ran ~60 tool
  calls (~20 curl/Bash, ~14 Chrome MCP, 6 WebSearch, 1 pypdf extraction, ~8 grep/pre-flight,
  2 file writes). Did NOT run out of WebSearch (6 of ~200 used). Returned 5 HIGH-confidence
  candidates covering all five target classes, 1 lead flagged but not shipped (funding source
  unconfirmed), 1 explicitly excluded on scope. Files:
  `findings/_subagent_housing.md` / `_subagent_housing_hunt.md` (kept as source documents;
  content merged into `03_cmsm.md`/`03_cmsm_hunt.md` below).
- **Sub-agent B ("Ottawa CMSM children/LTC silo research"), model `claude-sonnet-5`** — briefed
  on Silo 3 (Children's Services: child-care fee subsidy, Special Needs Resourcing, ICDP/
  preschool speech) + Silo 5 (LTC & community support: municipal LTC homes, City-funded
  community support). Spawned zero sub-agents of its own. Ran ~38 tool calls (6 WebSearch,
  ~24 Bash, ~6 file writes, 2 Read). Did NOT run out of WebSearch (6 of ~200 used). Returned
  6 candidate blocks (4 high, 2 medium/medium-high) plus one explicit verified-negative (not a
  settled absence — see below). Files: `findings/_subagent_children_ltc.md` /
  `_subagent_children_ltc_hunt.md` (kept as source documents; content merged below).

Neither sub-agent reported running out of search. Combined with the lead's own usage (below),
the whole agent-tree used well under the shared ~200-call WebSearch ceiling.

## Grep-first check against existing data (done before any web research, per silo)

- `grep -i ottawa data/programs.csv data/local_resources.csv` (lead, at start) — no Ottawa-area
  program rows exist yet; all hits were incidental (street addresses like "34 Ottawa St N" in
  Hamilton, "Ottawa Street Apartments" as an Indwell building name, Karis's East district
  covering "Ottawa & Kingston", RMHC Canada's note that it also runs an Ottawa House, SCI
  Ontario's region list). Confirms clean onboarding — nothing to de-dupe against for Ottawa
  itself.
- Classes checked for existing PROVINCIAL/other-area rows to build local depth on top of, before
  any candidate was written up (lead): `prog_ssah` (Special Services at Home — province-wide,
  not residential care), Hamilton's `prog_hamilton_rcf_subsidy` (Residential Care Facilities
  Subsidy, "formerly Domiciliary Hostels" — the analogue class hunted for and found in Ottawa as
  Residential Services Homes), Halton's `prog_halton_lifa` (discretionary health benefit
  analogue to EHSS), Toronto's Housing Stabilization Fund / Rent Bank split (Ottawa's EHSS is a
  single combined fund instead — a genuine structural difference worth flagging), Toronto's COHB
  row (`prog_toronto_cohb` — COHB is per-CMSM, confirmed Ottawa needs its own row), the Simcoe
  crosswalk row (names "Special Needs Resourcing" and "Ontario Renovates" as County-delivered
  classes — same classes hunted for and found in Ottawa), `et_special_supports_application` /
  `et_msn_application_form` (Hamilton's naming pattern — Ottawa's own naming, EHSS, is
  different and was not assumed to match).
- Sub-agent A's pre-flight greps (before its sweep): COHB (Toronto/Peel/Hamilton only), rent
  bank/housing stabilization (Toronto/York/Simcoe only), Ontario Renovates/home accessibility
  (Hamilton/Peel/York/Simcoe only), "Ottawa Community Housing"/"OCHC" (zero hits anywhere),
  RGI/social housing registry (every other onboarded area has one; Ottawa didn't), supportive
  housing (several charity-run rows elsewhere, none in Ottawa). Second-pass grep after finding
  specific candidate names (Ottawa Salus, Cornerstone, John Howard Society, Shepherds of Good
  Hope, OCAPDD, Ottawa Community Housing, March of Dimes, Housing Solutions) — only "March of
  Dimes" and "Housing Solutions" (York's Home Repair Program) hit, both unrelated to Ottawa.
- Sub-agent B's pre-flight greps: "special needs resourc" (hit only the shared
  `prog_special_needs_resourcing` row with other-area notes — no Ottawa note), child-care fee
  subsidy (hit `prog_child_care_fee_subsidy` base row + York's standalone
  `prog_york_child_care_fee_subsidy` — flagged the York precedent for the verifier to weigh),
  "infant and child development/preschool speech" (hit only `prog_icdp` — no
  `prog_preschool_speech_language` row exists at all, flagged as a possible new-row-needed gap),
  "andrew fleck/children's inclusion support/CISS" (hit ONLY three unrelated York Region rows
  sharing the acronym for a seniors' program — confirmed name-collision, not duplicate),
  the four LTC home names + WOCRC/EORC (nothing — all new).
- Lead's own mid-sweep grep: `special diet\|pregnancy.*nutrition\|breast.*feeding` — confirmed
  `prog_special_diet_allowance` already carried provincially; Ottawa's OW health-benefits page
  just confirms local delivery via 3-1-1, no new amount. `prog_child_care_fee_subsidy` confirmed
  as the base row before sub-agent B's depth note was merged in.

## Lead's own sources run (Silos 1, 4, 6), in order, with what each returned

1. WebSearch "City of Ottawa Ontario Works discretionary benefits dental vision funeral moving
   Ontario" — generic OW policy-directive results (Toronto, Niagara, provincial pages), not
   Ottawa-specific; useful for baseline OW policy knowledge only.
2. WebSearch "City of Ottawa 'special supports' OR 'discretionary benefits' Employment and
   Social Services Ontario" — surfaced the load-bearing find: "Essential Health and Social
   Supports (EHSS) - Apply for financial assistance | City of Ottawa" and the parent
   "Family and social services" page.
3. WebFetch + curl/r.jina.ai on the EHSS page — first WebFetch call returned an
   AI-summarized (lossy) extraction; switched to raw `curl --compressed
   https://r.jina.ai/https://...` for verbatim text from this point on, per the brief's "quote
   content you actually read" rule.
4. curl/r.jina.ai on `family-and-social-services/financial-and-social-assistance` (parent) —
   first attempt returned an Incapsula "Pardon Our Interruption" bot-check page (a 200-shaped
   block); **retried after a ~3s pause and got a clean 200** — confirms the brief's framing that
   Incapsula blocking is intermittent/fingerprint-based, not a hard wall; a short retry often
   clears it. This pattern (block → retry → 200) recurred on ~6 other ottawa.ca URLs across this
   session and is the dominant tooling friction of this pass, worth flagging forward: **budget
   1–2 retries as normal, not exceptional, for every ottawa.ca fetch.**
5. Full nav-list read of the financial-and-social-assistance parent page — found the "Apply for
   financial assistance" sub-list (Ontario Works, Temporary Care Assistance, Emergency
   Assistance, EHSS, ODSP, ACSD, Home Support Services, Residential Services Homes, Income
   Eligibility Estimator, Funerals) and the "Help paying for health services" sub-list (Dental
   health, Eyeglass and eye exams, Cost of medical supplies, Prescription drugs) — both lists
   became the spine of the rest of the Silo-1 sweep.
6. curl/r.jina.ai on each of: Dental health (+ Dental care for adults, + City dental clinics),
   Eyeglass and eye exams, Cost of medical supplies, Prescription drugs, Funerals, Emergency
   Assistance (blocked-then-retried), Temporary Care Assistance, ACSD, Home Support Services,
   "Other supports and community resources" (found no dedicated medical-transportation/moving-
   cost page — those live only inside the general OW "Health benefits" policy page, item 8
   below) — all eventually 200/LOADED-OK, several requiring 1–3 retries past intermittent
   Incapsula blocks.
7. WebSearch "ottawa.ca 'help paying for health services' dental eyeglasses assistive devices
   Ontario Works" — needed because the direct `?page=1014471` query-param URL for this
   sub-section returned an empty/iframe-hidden body on first fetch; the search surfaced the real
   canonical slug (`financial-and-social-assistance/help-paying-health-services`), which then
   loaded cleanly. Same query-param-vs-real-slug pattern sub-agent A independently hit and
   documented in the housing silo.
8. curl/r.jina.ai on `.../ontario-works/while-receiving-ontario-works/health-benefits` — the
   provincial-mandatory-benefit list page (medical transportation $15/month threshold, special
   diet allowance, pregnancy/breastfeeding allowance, health-benefit continuation when leaving
   OW) — confirms Ottawa delivers these standard mandatory benefits via the normal 3-1-1 door;
   no Ottawa-specific amount beyond the provincial policy.
9. WebSearch "ottawa.ca Ontario Works 'medical transportation' OR 'moving expenses' OR 'moving
   costs' discretionary Ontario" — confirmed moving expenses exist as a DISCRETIONARY OW benefit
   category provincially, but **no dedicated Ottawa page publishes a moving-cost amount or
   process** — folded into the general EHSS/OW-caseworker-discretion finding rather than written
   up as a separate candidate; this is a genuine "own page doesn't exist for this item" gap, not
   a program absence (a caseworker can still grant it case-by-case under EHSS/OW discretion).
10. Property tax/water relief sweep: curl/r.jina.ai on
    `.../taxes/property-taxes/tax-adjustments-rebates-and-deferrals` (parent nav — found the
    full instrument list: cancellation/reduction/refund general (s.357/358), Tax Relief sickness-
    or-extreme-poverty (s.357(1)(d.1)) specifically, Full deferral (Phase A), Partial deferral,
    Provincial Programs, Farm grant, Charitable rebate, etc.), then each relevant child page.
    The general "cancellation, reduction or refund" page took **5 retries** past repeated
    Incapsula blocks before returning content — by far the stickiest block of the session; ended
    up loading correctly on attempt 5 with no code change, confirming this is genuinely
    fingerprint/rate-based rather than a permanent block.
11. curl/r.jina.ai on `.../water-utility-bills/water-utility-deferral-program` (parent) and its
    child page — both loaded cleanly (parent on first try, child on first try) — confirmed the
    water program shares the property-tax deferral's exact disability-eligibility wording and,
    per the shared application-form URL, is literally the same intake form.
12. WebSearch "City of Ottawa water utility bill relief low income disability leak forgiveness
    program Ontario" — cross-confirmed the water deferral program's eligibility text and
    surfaced the separate (non-disability) Leak Assistance Program, checked and excluded.
13. WebSearch "'City of Ottawa' property tax 'sickness or extreme poverty' eligibility income
    threshold Ontario 357" — used to attempt to find a published income threshold for the
    sickness/extreme-poverty cancellation; confirmed via the source itself (once loaded) that
    **no threshold is published by design** — "the threshold for qualification set in law and
    by the Assessment Review Board is exceptionally high" is the operative language, not a
    number.
14. WebSearch "City of Ottawa 'domiciliary hostel' per diem rate number of homes Ontario" and
    "'Residential Services Homes' Ottawa per diem subsidy rate council report Ontario" —
    surfaced `open.ottawa.ca`'s GIS dataset (31 mapped locations, info updated 2024-09-12) and a
    2005-era council report citing a $41.86/day top-up (explicitly NOT carried forward as
    current — 18+ years stale).
15. WebSearch "Ottawa 'residential services' OR 'domiciliary hostel' 2024 2025 per diem budget
    report site:pub-ottawa.escribemeetings.com" — surfaced the 2023-24 Homelessness Prevention
    Program Investment Plan report (`DocumentId=127898`), which gave the current-ish figures
    ($7.6M / ~950 beds / 25 RSHs) used in the write-up. A more recent (2025/26) update was
    searched for but not located within budget — flagged as a gap, not chased further.
16. curl (direct, not via r.jina.ai — escribemeetings.com is a different host, not
    Incapsula-protected) on the 2023-24 HPP Investment Plan PDF — 200, extracted cleanly with
    r.jina.ai's text conversion (no pypdf needed, unlike the housing sub-agent's council-report
    PDF which needed pypdf specifically).
17. curl/r.jina.ai on `open.ottawa.ca/datasets/residential-services-domiciliary-hostels/about` —
    200, confirmed 31 records / info updated 2024-09-12 / data updated 2018-05-17 (stale
    underlying geodata, current metadata) — the 25-vs-31 discrepancy against the 2023-24 report
    is noted in the findings file for the verifier, not silently resolved.
18. curl/r.jina.ai on `.../housing-and-homelessness/residential-services-homes` (overview page,
    distinct from the application-wizard page found via the financial-assistance nav) — took
    3 attempts (empty-iframe, Incapsula block, then 200) before returning the "also known as
    domiciliary hostels" confirmation quote and services list.
19. curl/r.jina.ai on the guessed URL
    `.../housing-and-homelessness/residential-services-homes-domiciliary-hostels` (adding the
    "-domiciliary-hostels" suffix, guessing the URL pattern from the linked virtual-tour page) —
    real 404, not a block; corrected to the actual slug (no suffix) which worked.

## Blocked / dead / misleading URLs (lead's own), and how they were resolved

| URL | what happened | resolution |
|---|---|---|
| `family-and-social-services/financial-and-social-assistance` (bare) | Incapsula "Pardon Our Interruption" 200-shaped block on first attempt | Retried after ~3s, got clean 200 |
| `financial-and-social-assistance?page=1014471` ("Help paying for health services" query-param URL) | 200 but empty body (iframe-hidden warning) | WebSearch found the real canonical slug (`.../help-paying-health-services`), which loaded fine directly |
| `.../apply-financial-assistance/emergency-assistance` | Incapsula block on first attempt | Retried, got clean 200 |
| `.../tax-adjustments-rebates-and-deferrals/property-taxes-cancellation-reduction-or-refund` | Blocked **5 consecutive times** (iframe-hidden empty body, then bot-check interstitial, repeated) | Succeeded on the 5th retry with no change in approach — confirms fingerprint/rate-based blocking, not permanent |
| `.../tax-adjustments-rebates-and-deferrals/tax-relief-unable-pay-due-sickness-or-extreme-poverty` (direct slug) | Blocked on first 2 attempts (empty/iframe) | 3rd attempt returned clean 200 with full eligibility text |
| `.../housing-and-homelessness/residential-services-homes-domiciliary-hostels` (guessed suffix) | Real 404 (honest Ottawa 404 page) | Dropped the guessed suffix; the real slug is `residential-services-homes` with no suffix |
| `.../housing-and-homelessness/residential-services-homes-domiciliary-hostels/visit-local-residence-taking-virtual-tour` | Incapsula block | Not retried further (secondary page, not load-bearing for the write-up; the parent page's overview text already gave the "also known as domiciliary hostels" confirmation) |
| `city-hall/city-news/newsroom/property-tax-and-water-utility-bill-deferral-program-expands-eligibility` (news-release URL surfaced by WebSearch) | Real 404 — the article appears to have been retired/renamed since indexing | Not chased further; the current program pages (Partial/Full/Water deferral) already carry the live eligibility text directly, making the historical "expands eligibility" announcement non-essential |

## Verified absences (lead's own)

- **A dedicated Ottawa page for moving-cost / relocation discretionary benefits.** Grain: the
  City's own "Help paying for health services" + "Other supports and community resources"
  navigation sections, both fully enumerated. Method: own-site nav sweep (all listed child pages
  loaded) plus a targeted WebSearch. Result: moving expenses are a real, provincially-defined
  discretionary OW benefit category (confirmed via search of the OW policy directives), but
  **no Ottawa-specific page publishes an amount, threshold or process for it** — it is granted,
  if at all, at caseworker discretion under the general EHSS/OW intake, with no dedicated public
  page. This is a "no dedicated page" finding, not a "program doesn't exist" finding — a
  caregiver calling 3-1-1 could still be granted it; the absence is of a citable public page, not
  of the underlying entitlement.
- **A published current (2025/26) per-diem rate for Residential Services Homes.** Grain: the
  City's application-wizard page, overview page, and two council reports (2005-era, 2023-24)
  all enumerated. Method: own-site sweep of both Residential Services Homes pages plus two
  targeted WebSearches for budget/council-report figures. Result: **no current per-diem dollar
  figure is published anywhere found** — the only historical figure (2005, $41.86/day) is
  explicitly 18+ years stale and not carried forward; the current, ship-worthy figures are the
  aggregate 2023-24 ones ($7.6M / ~950 beds / 25 RSHs) and the resident-side $149/month
  personal-needs allowance, not a per-diem rate. Not chased to a phone call (out of scope for a
  finder pass); flagged for Phase B.

## Sub-agent hunt-record highlights (full detail in the two `_subagent_*_hunt.md` files, not
duplicated here in full — this section extracts what a merge reader needs)

**Sub-agent A (Housing) — notable tooling finding not previously catalogued in the shared
brief:** a FIFTH blocked-200 variant beyond the brief's four — an SPA tab-panel URL
(`?page=NNNN` query-string tabs on ottawa.ca's Drupal-based pages) that curl/r.jina.ai load
correctly (200, sometimes even the right `<title>`) but whose actual tab content only renders
client-side after a JS tab-switch event a static fetch never fires. Fixed by using Chrome MCP to
render the JS and, in most cases, by discovering the tab's REAL canonical slug (not the `?page=`
query string) once rendered — after which curl could fetch it normally. This matches the lead's
own experience with the `?page=1014471` "Help paying for health services" URL (see source #7
above) — **the two streams independently converged on the same finding**, which raises
confidence this is a systemic ottawa.ca CMS pattern, not a one-off.

**Sub-agent A — verified absence:** none asserted. All five target housing classes resolved to
positive finds; the two flagged-not-shipped items (Red Maple/JTH, Ottawa Salus) are real,
currently-operating programs excluded on a funding-source scope test, not absences.

**Sub-agent B (Children's + LTC) — verified absence:** "A City-funded (as opposed to
Ontario-Health-atHome-funded) adult day program, homemaking service, or medical-transportation
service, branded as such, under the Community Funding Framework, beyond Snow Go/Snow Go Assist
and Ottawa Hand in Hand." Grain, method, source, and result are reproduced in full in the Silo 5
section of `03_cmsm.md` above (WOCRC's own-site read + two targeted WebSearches; explicitly NOT
a settled absence since the CFF annual-report PDFs and EORC's own site were not opened —
budget-limited, not converged).

**Sub-agent B — a second blocked-200 variant, independently found:** a bare ottawa.ca section
root (`.../long-term-care` and `.../community-and-social-support-funding`) returning either a
"Pardon Our Interruption" bot-check interstitial or an iframe-hidden near-empty body via
r.jina.ai, while the SAME domain's specific sub-pages loaded cleanly. Consistent with the lead's
own experience (source #4, #10, #18 above) that ottawa.ca's Incapsula/CMS layer blocks
inconsistently by URL depth/pattern, not uniformly by domain.

## Corrections to Phase A / the task brief, surfaced by this pass

- The task brief's uncertainty about Ottawa's LTC home count/status ("there is at least one, and
  possibly historically more than one under a different name") is RESOLVED: **currently FOUR**
  municipally-operated homes (Carleton Lodge, Centre d'accueil Champlain, Garry J. Armstrong,
  Peter D. Clark), 717 beds total, all currently operating — not consolidated or divested.
- A THIRD Champlain-region intake phone number surfaced (310-2222, no area code, for Home and
  Community Care Support Services Champlain / Adult Day Program referral) beyond Phase A's two
  (1-833-515-1234 info line; 613-745-5525/1-800-538-0520 to request services). Not necessarily a
  contradiction — home-care systems commonly run parallel intake lines for different service
  types — but worth reconciling explicitly rather than silently carrying three unlinked numbers.

## Tool calls + timing

- **Lead (Sonnet 5):** approximately **65–70 tool calls** — ~45 Bash/curl calls (several
  including retries past Incapsula blocks; roughly 55–60 individual HTTP requests once retries
  are counted), 2 WebFetch, 6 WebSearch, 2 ToolSearch, 2 Agent spawns, 1 SendMessage-equivalent
  (none needed — both sub-agents completed cleanly), ~4 file writes/re-saves (early-write
  discipline, per the brief). Ran across roughly the full session alongside the two backgrounded
  sub-agents.
- **Sub-agent A (Housing):** ~60 tool calls, reported in full in `_subagent_housing_hunt.md`.
- **Sub-agent B (Children's/LTC):** ~38 tool calls, reported in full in
  `_subagent_children_ltc_hunt.md`.
- **Combined agent-tree WebSearch usage: 6 (lead's own, though the true count is closer to 9
  given items 1,2,7,9,12,13,14,15 above — call it ~9) + 6 (sub-agent A) + 6 (sub-agent B) ≈ 21
  of the shared ~200-call ceiling.** No part of the tree reported running out of search.
- **I did NOT run out of WebSearch**, and neither did either sub-agent. Direct URL probing off
  Phase A's known ottawa.ca structure carried the large majority of this pass, exactly as the
  brief recommends; WebSearch was used mainly for disambiguation and to route around the
  query-param/SPA-tab URL pattern once it was identified as unreliable for static fetches.
