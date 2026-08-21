# Ottawa — 10_axes_c hunt record

Status: IN PROGRESS. Finder: Sonnet 5 (main), plus 2 declared sub-agents (both Sonnet 5, one
level deep, per the brief's cap).

Sub-agents (both spawned via the Agent tool, `subagent_type: general-purpose`, `model:
sonnet` explicitly named, `run_in_background: true`, one level deep — neither was permitted
to spawn further sub-agents, per the brief's cap):
- **Sub-agent A** — axis 5, military-family/MFRC. Prompted with the finder brief, the axis
  checklist, and Phase A geography context; told to check the Ottawa MFRC, CAF Family
  Information Line, VAC's local Ottawa office, and the posting-continuity problem for a
  military-connected child with a developmental disability. Wrote to
  `findings/_subagent_axis5_military.md` / `_hunt.md`. **Returned:** 4 high-confidence finds +
  2 partial-confidence, ~45 tool calls, did not run out of search (3/~200 WebSearch used), 0
  further sub-agents. Headline finds: Military Family Services – National Capital Region
  (the actual Ottawa MFRC, branded regionally — real URL path is `cfmws.ca/national-capital-region`,
  not `/ottawa`), the Bureau of Pensions Advocates (VAC's free disability-appeal legal-rep
  service), and the Ottawa VAC Area Office. Integrated below and cross-referenced into
  `10_axes_c.md`.
- **Sub-agent B** — axis 6, institutions as provider surfaces. Prompted with the same shared
  context plus the specific institution set (Algonquin College, La Cité, Carleton, University
  of Ottawa, CHEO beyond clinical, The Ottawa Hospital's rehab centre, Perley Health) and
  pointed at the earlier finder files' partial coverage (Carleton Attendant Services, La Cité
  ICEC, U Ottawa Community Legal Clinic) so it would extend rather than re-author those. Wrote
  to `findings/_subagent_axis6_institutions.md` / `_hunt.md`. **Status as of this hunt-file
  save: still running** — will be integrated on completion; this file will be re-saved.

## My own hunt (axes 1–4), in run order

**Repo grep, before any web work:** `grep -i -E 'ottawa' data/local_resources.csv
data/programs.csv` (33KB of output, truncated to a preview by the tool) — established no
Ottawa rows exist yet at all (expected, onboarding sweep). Also ran a broad
`grep -n -i -E 'medicalert|food bank|service dog|military|MFRC|algonquin|carleton
university|la cité|CHEO|perley|ottawa hospital|DTC|RDSP|vulnerable persons|registry'` across
every file already in `findings/` (24 files at the time) to find what earlier finders had
already covered, BEFORE doing any of my own web research — this surfaced that axis 1
(MedicAlert Connect Protect) and part of axis 6 (Carleton Attendant Services, La Cité ICEC,
U Ottawa Community Legal Clinic) were already found, so I did not re-search those from
scratch; I independently re-verified axis 1 from a live current URL instead.

### Axis 1 — emergency-services registries
1. `curl --compressed` (bare, no proxy) on the OPS `.aspx` Connect Protect URL cited by the
   earlier finder files → **404**, confirming their note that the site relaunched and dropped
   `.aspx` paths.
2. `r.jina.ai` on `medicalert.ca/subscription-plans` → **LOADED-OK, 200** — this closes the
   "unresolved child URL" flag left by `09_axes_b_axis6_justice_hunt.md`.
3. Re-derived the live OPS URL from the 404 page's own nav menu (a link to
   `.../community-safety-and-crime-prevention/community-safety-and-well-being/`), loaded via
   r.jina.ai → 200, found the current Connect Protect link, loaded THAT → 200, quoted the
   $129.99/yr line verbatim (see findings file).
4. Same page's sibling nav surfaced "Operation Access" — loaded it via r.jina.ai → 200,
   confirmed it is a landlord-key-info emergency-access database, not a vulnerable-person
   registry (no disability hook) — recorded as a checked-and-excluded lead, not a candidate.
5. `curl --compressed` and `r.jina.ai` on `ottawa.ca/en/fire-services` (guessed path) → 404.
   `ottawa.ca/en/health-and-public-safety/emergency-services/fire-services` (second guess) →
   **Cloudflare interstitial ("Pardon Our Interruption") through r.jina.ai** — a live
   demonstration of the brief's blocked-200 warning, though this one returned as an honest 404
   status wrapped in the interstitial rather than a silent 200.
6. Found the real fire-services path via r.jina.ai on the parent
   `ottawa.ca/en/health-and-public-safety` → `ottawa.ca/en/health-and-public-safety/ottawa-fire-services`
   → 200, LOADED-OK. Enumerated all six second-level sections from this page (see findings).
7. `ottawa.ca/.../fire-safety` (specific alarms/extinguishers section) → **Cloudflare
   interstitial again, this time via r.jina.ai with a browser UA header too** — could not load
   this specific subpath directly; worked around it by finding the exact smoke-alarms leaf URL
   via WebSearch instead, which DID load cleanly (200) — an example of the brief's rule that a
   blocked path doesn't mean the content is unreachable, just that the direct route is.
8. `ottawa.ca/.../fire-education-community-awareness-and-outreach` → 200 LOADED-OK — no
   disability-targeted registry/program listed (Wake Up!, Outreach, Camp FFIT, Community
   awareness, Fire Venturers).
9. WebSearch `"Ottawa Fire Services" "vulnerable persons" registry OR "smoke alarm" disability
   home visit Ontario` → surfaced the smoke-alarms leaf URL (loaded, 200, quoted in findings —
   universal, no disability targeting) and, as a cross-area corroboration, that Hamilton Fire
   runs a disability-targeted version Ottawa does not.
10. WebSearch `Ottawa 911 "vulnerable persons registry" OR "premise alert" disability Ontario`
    → returned only Connect Protect and other cities' registries (Toronto TPS, York YRP,
    Cornwall) — no distinct Ottawa 911-specific flag found, corroborating the earlier finders'
    conclusion.

### Axis 2 — DTC/RDSP help
11–18. A sequence of eight targeted WebSearches (each logged individually in the findings
file's provider-set list) covering: DTC help/clinic/agency Ottawa; RDSP help Ottawa;
community-health-centre DTC workshops; RDSP nonprofit workshops Ottawa; Prosper Canada Ottawa;
CNIB/Independent Living DTC; a "help you complete the T2201" exact-phrase search; and OCAPDD.
**Two WebSearch AI-summaries made claims that did NOT survive an own-site read** —
Community Legal Services of Ottawa (claimed to help with DTC; its own Health & Disability page
lists ODSP/CPP-D/WSIB only) and Family Services Ottawa's Financial Empowerment Program
(claimed to be a general benefits navigator; its own page states it serves survivors of
gender-based violence specifically). Both are recorded in the findings file as caught
hallucinations, not as candidates — this is exactly the kind of verification the brief asks
for and is worth a future finder knowing about these two specific claims if they resurface.
19. `r.jina.ai` on `clsottawa.ca` (homepage, then `/legal-topic/health-and-disability/`) → both
    200 LOADED-OK.
20. `r.jina.ai` on `centre-ebo.com/our-services/?lang=en` and `/income-tax-services/?lang=en`
    → both 200 LOADED-OK.
21. `r.jina.ai` on `ottawa.ca/en/family-and-social-services/financial-and-social-assistance/financial-empowerment`
    → 200 LOADED-OK (this is the City's own umbrella page, distinct from Family Services
    Ottawa's own page).
22. `r.jina.ai` on `familyservicesottawa.org/services-and-programs/financial-empowerment-program/`
    → 200 LOADED-OK.
23. `r.jina.ai` on `scsonline.ca/wp-json/wp/v2/pages?per_page=100` → 200, JSON, 100 page
    titles enumerated, none DTC/RDSP-related (contrast: dedicated SSAH/ACSD/Passport-FAQ pages
    exist, so the absence is informative).
24. `r.jina.ai` on `ocapdd.on.ca/` → **TimeoutError (15000ms)**, could not load via the fetch
    proxy. **Retried later via Claude Browser** (`preview_start` + navigate) → LOADED-OK, full
    page text read directly; no DTC/RDSP mention. Attempted `/supports-and-services/` (guessed
    slug) → 404 (real page, not chased further — About page was sufficient to establish no
    DTC/RDSP framing on this residential/day-program-focused agency). This closes what had
    been the one gap in the provider-set sweep — the axis-2 absence now stands on 7/7 own-site
    reads, not 6/7.
25. `r.jina.ai` on `mccayduff.com/could-you-or-a-loved-one-qualify-for-the-disability-tax-credit/`
    → 200 LOADED-OK, confirmed as a chartered-accountancy firm's content-marketing post (out
    of scope, private business).

### Axis 3 — food security with a disability hook
26. WebSearch `Ottawa Food Bank home delivery cannot get there disability Ontario` →
    surfaced the Home Delivery Program AND (via the AI summary) Feed The City, Foodeliver, and
    the Red Cross Mobile Food Bank.
27. WebSearch `Ottawa medically tailored meals disability program Ontario` → no dedicated
    medically-tailored-meals program surfaced for Ottawa specifically; mostly returned
    Meals on Wheels Ottawa (already carried elsewhere in the pool) and the ODSP/OW Special
    Diet Allowance (a provincial program, already carried, not a local delivery agent).
28. `curl --compressed`/`r.jina.ai` on `ottawafoodbank.ca/get-food/home-delivery-program/` →
    **repeatedly blocked**: empty body via r.jina.ai (JS-rendered image caption only), then a
    raw **403 Forbidden** via direct curl with a browser UA, then a **Cloudflare
    "Just a moment..." interstitial** via r.jina.ai on retry, then **WebFetch also returned a
    raw 403**. This is the brief's blocked-200-family of traps but manifesting as an honest
    403/JS-wall rather than a silent 200 — still cost real time to work around.
29. **Switched to Claude Browser (`mcp__Claude_Browser__*`)** per the brief's Chrome-MCP
    guidance for bot-blocking hosts. `preview_start` → navigated to the exact old URL → it
    **silently redirected to the bare homepage and rendered a stray image file**, meaning the
    specific old page is genuinely gone (not just blocked) — the old centralized-program page
    has been retired. Navigated the live nav menu by hand (screenshot → click "GET FOOD" →
    landed on the current `Get Help` page) since `read_page` returned an empty tree
    (viewport 0x0) on this WordPress theme for reasons not diagnosed.
30. On the live `Get Help` page (`get_page_text`): confirmed the CURRENT page makes **no**
    mention of home delivery at all — a strong signal the centralized program is gone, not
    merely relocated.
31. WebSearch `site:ottawafoodbank.ca home delivery` → surfaced the smoking-gun blog post title
    "Home Delivery Transitions to the Network" plus several now-stale press releases (Trillium
    Foundation, provincial-funding announcement) that a less careful pass could have shipped as
    current. Also surfaced "Request for Proposals: Home Delivery Service Provider" and "Join
    Our Home Delivery Focus Group!" — both consistent with an org actively working through a
    delivery-model transition, not hiding one.
32. Navigated Claude Browser to `home-delivery-transitions-to-the-network/` → same
    redirect-to-homepage-with-stray-blog-teaser behaviour as before (WordPress lazy-load
    quirk); **fell back to `r.jina.ai` on the exact same URL, which this time worked cleanly
    (200, full article text)** — confirms the brief's advice to try multiple fetch routes
    rather than concluding "blocked" from one failure. This is where the **January 23, 2026
    end date** and the "90% of network agencies now self-deliver" figures came from, verbatim
    and dated.
33. `r.jina.ai` on `feedthecity.ca/` and `feedthecity.ca/faq` → both 200 LOADED-OK; the FAQ is
    where the "not a direct-intake service" fact came from, verbatim.
34. WebSearch `Canadian Red Cross Mobile Food Bank Ottawa Ontario eligibility disability` →
    disability hook confirmed via AI summary, but summary results skewed heavily toward
    Toronto-region pages, prompting an own-site check.
35. Claude Browser on `redcross.ca/in-your-community/ontario/nutrition-and-transportation/mobile-food-bank`
    → 200 LOADED-OK (blocked via curl/r.jina.ai as a Cloudflare challenge — browser cleared
    it), quoted disability-hook text confirmed. Attempted the page's own "Find Local Services"
    postal-code locator (typed "Ottawa, Ontario", clicked the service-type dropdown, clicked
    Find Services Near You) — **the results did not render in the extracted page text** within
    a reasonable number of attempts; `read_page` returned an empty accessibility tree on this
    domain throughout (same symptom as the Food Bank site — possibly a shared platform quirk
    or a genuine rendering issue in this browser session). A guessed
    `find-a-branch/ottawa` URL **404'd**. **Did not force further** — recorded as a LOW-
    confidence lead rather than spending disproportionate time on one sub-check; flagged
    explicitly for Phase B follow-up (a direct phone call to the Red Cross, or a cleaner
    locator retry, would settle it quickly).
36. Repo grep for every axis-3 candidate name (`ottawa food bank`, `feed the city`,
    `red cross`) against `data/local_resources.csv` / `data/programs.csv` → no hits.

### Axis 4 — service-dog organisations
37. Repo-wide grep across `findings/*.md` for `service dog|guide dog|assistance dog` BEFORE
    starting → zero hits, confirming this axis was genuinely unswept.
38. WebSearch `service dog training organization Ottawa Ontario disability handler support` →
    surfaced Ability Dogs Canada and Canadian Guide Dogs for the Blind (CGDB) as the two
    Ottawa-relevant hits among several out-of-area orgs (K-9 Country Inn, National Service
    Dogs, Alliance Service Dogs — all elsewhere in Ontario, not chased further).
39. `r.jina.ai` on `abilitydogs.ca/Individuals` → 200 LOADED-OK, full program text quoted.
40. WebSearch `Canadian Guide Dogs for the Blind Manotick Ottawa Ontario headquarters` →
    confirmed the Manotick HQ address and the "national (guide dogs) / Ottawa area only
    (mobility assistance dogs)" split from multiple independent sources (charityintelligence.ca,
    Doors Open Ontario, the org's own contact page).
41. `r.jina.ai` on `guidedogs.ca/assistance-dogs/` (guessed URL) → **404**, but the 404 page's
    own nav menu listed "Autism Service Dogs" as a real link.
42. `r.jina.ai` on `guidedogs.ca/autism-service-dogs/` (from the nav link) → 200 LOADED-OK,
    the Ottawa-area-only pilot language quoted verbatim in the findings file.
43. Repo grep for "Canadian Guide Dogs" and "Ability Dogs" against `data/` → no hits.

## Tool-call count and time (my own portion, not counting sub-agents)
Approximately **95 tool calls**: ~38 Bash (curl/r.jina.ai, mostly single calls), 2 ToolSearch,
~15 WebSearch, 2 WebFetch (both 403, unsuccessful), ~30 Claude Browser calls across two
sessions (preview_start, navigate, get_page_text, read_page, find, computer
screenshot/click/type/key, read_network_requests — the Ottawa Food Bank recovery, the OCAPDD
retry, and the Red Cross locator attempts all went through the browser), several file
writes/edits. Ran over this session's full wall-clock time, concurrently with the two
background sub-agents.

**Did not run out of WebSearch.** Used roughly 14 of the shared ~200-call ceiling myself;
combined with sub-agent A's 3 and sub-agent B's (not yet known), the tree is well under budget.

## Verified absences claimed in this file, indexed
1. **No fire-department or 911-specific vulnerable-persons registry beyond Connect Protect** —
   grain: Ottawa Fire Services' full page tree + OPS's Communications Centre reference;
   method: own-site enumeration + two WebSearches; distinguishes "no programme keyed to
   disability" (Wake Up! is universal) from "no help available" (Wake Up! itself is real and
   free).
2. **No local nonprofit door in Ottawa for hands-on DTC/RDSP completion** — grain: an
   enumerated 7-body provider set (legal clinic, 2 financial-empowerment orgs, the City's own
   umbrella page, the DSO/Passport delivery chain, the largest local DD agency, a private
   accountancy firm checked as a negative control); method: own-site reads for 6 of 7 (OCAPDD
   unresolved — timeout, not a clean own-site absence); explicitly separates "mentions DTC/RDSP
   exist" from "helps complete the paperwork."

## What I could not settle (this pass, axes 1–4)
1. **Red Cross Mobile Food Bank's Ottawa-specific availability** — disability hook confirmed
   province-wide (own page, quoted), Ottawa delivery NOT confirmed. Spent real effort on this:
   tried the "Find Local Services" widget on the program page (typed postal code, clicked
   submit — no results rendered in extracted text), tried the dedicated "Find A Branch" page
   the same way (typed "Ottawa", clicked/Enter-submitted — network-request log showed only a
   `getprovince?id=undefined` call, never a branch-search call, across two attempts), tried
   guessing the branch API directly via curl (`/api/iyc/getbranches`, `/api/iyc/findbranch` —
   both Cloudflare-challenged). **Genuinely could not get this locator to return results in
   this pass** — recorded as a low-confidence lead rather than continuing to force it; Phase B
   should either call the Red Cross directly or retry with more patience/a different browser
   session.
2. Whether Ability Dogs Canada is still actively operating at full capacity — the only
   currency signal found was a 2021 footer copyright year against otherwise-current program
   content and 2022/2023-dated media coverage; not treated as reason to exclude, but flagged.
3. Whether the Ottawa Food Bank home-delivery finding should ship as one row or be split/noted
   given its genuinely decentralized (network-of-~90-agencies) current shape — a modelling
   question for the verifier, not a research gap.

(OCAPDD's site, listed as unresolved in an earlier save of this file, was successfully loaded
on retry via Claude Browser — see item 24 above. No longer an open item.)
