# 05_news — City of Windsor area — hunt record

Lead: me (claude-sonnet-5). Two sub-agents spawned, ONE level deep, neither spawned children —
both model **claude-sonnet-5**, both explicitly named on the spawn call.

- **Sub-agent 1 — council business (eSCRIBE sweep).** *Asked:* enumerate council business
  (agendas/minutes/staff reports) for all 9 municipalities + County of Essex, last 18 months,
  for disability-relevant items (transit/para-transit, housing benefit changes, fee-assistance
  changes, agency closures/mergers/renames, grants to disability-serving agencies, deadlines);
  specific named leads to chase (LTW bus end, Handi-Transit, Windsor Housing Benefit/COHB,
  Tecumseh Snow Angels transition, County tax by-law, Sun Parlor Home, community paramedicine).
  Told to use eSCRIBE's `GetSearchData.asmx` hidden POST search (never the GET form, which
  returns a false `iTotalRecords:0`), write early, and declare the platform per municipality.
  *Came back:* file at `scratchpad/w2_05_news/subagent1_council.md`, COMPLETE. Confirmed the
  Tecumseh Snow Angels → Community Support Centre of Essex County transition (Council,
  2026-07-28, exact quote) — **I independently re-fetched
  `tecumseh.ca/news-notices/posts/council-connect-july-28-2026/` myself and the quote matches
  verbatim** (spot-check, not a full re-verification of every item it found). Also surfaced: the
  County's Oct 2025 LTW bridge-funding decision (the LATER decision to actually end support was
  NOT located — flagged as a gap, most likely a Jan–Apr 2026 County budget/feasibility report it
  did not find by keyword search); a County "Residential Services Homes (RSH) Per Diem Rate"
  update (2026-03-04, PDF not opened — flagged for follow-up, likely developmental-services
  group-home funding tied to Windsor's CMSM role); LaSalle's own "Handi-Transit" budget-line
  mention (distinct from/possibly same contractor as Windsor's, not disambiguated); several
  routine Sun Parlor Home governance items (low relevance); Amherstburg/County Accessibility
  Advisory Committee items (CNIB and "Italian Canadian Handicapable Association" presented to
  ECAAC 2025-10-02, not deep-dived). Verified absences at the eSCRIBE-full-text-index grain for
  "Handi-Transit"/"Snow Angels"/"Sun Parlor"/"Community Living"/"ODSP"/"respite"/"fee
  assistance"/"housing benefit" across pub-amherstburg, pub-lasalle, pub-lakeshore,
  pub-townofkingsville and coe-pub, each dated to meetings ≥2025-03-01, method stated as
  reliant on eSCRIBE's own PDF text-extraction completeness (not independently verified).
  Declared its own tool-call count and WebSearch use in its own hunt-record section (see that
  file directly — I have not duplicated its full tally here to avoid transcription error;
  the orchestrator should read `subagent1_council.md`'s own Hunt Record section for the exact
  numbers). Windsor city council's own eSCRIBE/agenda platform was **not reached** by
  sub-agent 1 in the excerpt I reviewed before this notification — this is the single biggest
  gap in the council-business sweep (see "What I could not settle" below) and should be
  chased in Phase B if Windsor's own agenda system differs from `coe-pub`/the seven towns'.

- **Sub-agent 2 — local news media sweep.** *Asked:* sweep Windsor Star, CBC Windsor, AM800,
  Windsor News Today, the smaller-town papers, and each municipality's own news-release pages,
  18 months, for disability-relevant closures/suspensions/relaunches/renames/mergers,
  transit/housing-benefit changes, Caldwell First Nation news, and deadlines. *Came back:* file
  at `scratchpad/w2_05_news/subagent2_media.md`, COMPLETE, 7 findings + 5 verified absences.
  I independently re-fetched and confirmed its two strongest findings myself:
  **Bruce Awad Summer Program deadline** (re-fetched both the deadline post AND the program's
  own permanent page, extracting substantially more admissions/fee/exclusion detail than the
  sub-agent's summary carried) and **MHAUCC** (re-fetched HDGH's own first-party service page
  directly, confirming the addictions-absorption date and current hours/referral route; did
  NOT independently re-fetch the CMHA joint-release quote or the CBC 1-year visit-count figures
  it cites — flagged as sub-agent-sourced-only in my findings file). Its other findings (LTW
  end already known from Phase A, Handi-Transit budget near-miss, Sun Parlor Home review,
  Caldwell LT-Go stop) were folded into my findings file as context/out-of-scope notes rather
  than full candidates, per my own read of the evidence bar — see reasoning inline in
  `05_news.md`.

## My own direct research (lead)

### Tooling notes for this wave (add to the shared trap list)
- **`citywindsor.ca`'s newsroom pages are 100% server-rendered, not JS-only** — despite the
  landing `/newsroom` page being a JS shell (Handlebars/knockout, empty on plain curl), every
  individual article at `/newsroom/<slug>` returns full body text on a plain `curl --compressed`
  fetch, including a machine-readable publish date in a `data-portal-startdate="..."` attribute
  next to a static "Published" label. **This is the opposite of the JS-only pattern the brief
  warns about — check the ARTICLE page before assuming the whole newsroom needs a browser.**
- ⚠⚠ **`citywindsor.ca`'s `/v1/Search/portal` POST endpoint is a trap I fell into and should be
  flagged for future waves.** It is an Azure Cognitive-Search-backed endpoint (`EUMSearchSource`,
  `ContentType eq 'EUM News'` in a `data-filter` attribute visible in the newsroom page's raw
  HTML). Calling it directly via `curl -X POST` with a hand-built JSON body (searchText +
  OData-style filter + top/skip) returned HTTP 200 but **ignored `top` entirely and returned a
  577 MB response** (full `PageContent` HTML duplicated across what looked like the ENTIRE
  content index, not a filtered/paginated result) — twice, at `top:50` and again at `top:3`.
  The browser's own POST to the same endpoint (captured via Chrome DevTools network capture)
  returned a normal-sized response, so the site's own JS is sending some additional
  parameter/header my hand-built body was missing that constrains the result set — I did not
  find it. **Do not hand-roll a POST body against this endpoint; if you need it, capture the
  browser's actual outgoing request (headers + body) via the DevTools network panel rather than
  guessing the schema from the visible `data-filter` attribute alone**, or avoid it altogether
  and go straight to `sitemap.xml` + direct article URLs (which is what worked). Two large
  temp files (577 MB, 208 MB) were generated and deleted from
  `scratchpad/w2_05_news/` — noting this so a disk-usage check doesn't flag them as unexplained.
- **Multi-agent browser-tab collision, confirmed live**: my first `tabs_context`-obtained tab
  ("seed") was silently navigated away from `citywindsor.ca` to `caldwellfirstnation.ca` mid-task
  — almost certainly sub-agent 1 or 2 reusing the same shared MCP tab group. The task brief's
  "create your own browser tab, always pass its tabId" instruction is NOT just hygiene, it is
  load-bearing: I had to call `tabs_create` explicitly (not just `tabs_context`) to get an
  isolated tab (`tab-1`) after this happened. **Sub-agents sharing a browser tab group with the
  lead is a real, observed failure mode this wave**, not a theoretical one.
- **Windsor Police Service's `sitemap.xml` is a fast, zero-WebSearch-cost enumeration path** for
  its "Registries" section — one sitemap fetch surfaced the Vulnerable Persons Registry, Autism
  Registry, and Project Lifesaver pages together as sibling `/services/registries/*` URLs.
- **A WordPress site's 404 page can be a live spam-injection vector** — `autismservicesinc.com`
  (an otherwise legitimate, actively-maintained charity site) returned a 404 for a guessed
  `/contact-us/` path whose body was polluted with unrelated adult-content spam links (a classic
  compromised-plugin pattern). The legitimate contact info was recovered from the site's own
  working nav/footer on 200-status pages instead; the spam content was not used for anything and
  is not reproduced in the findings file. Flagged in the findings file as a site-integrity note
  for whoever manages this provider relationship.

### Direct fetches (lead, not via sub-agent)
- `wecf.ca/` , `/available-grants/`, `/agency-funds/`, `/2025-annual-meeting-grant-awards-ceremony/`
  — all 200, plain curl with a browser UA (bare `weccf.ca`/`weecf.ca` guesses DNS-failed first;
  the real domain is `wecf.ca`, found via one WebSearch call). No disability-earmarked fund or
  disability-hooked 2025 grant recipient found — see verified absence in findings file.
- `weareunited.com/`, `/gethelp/` — 200 each; no funded-agency directory page found by direct
  navigation (guessed `/agencies/` and `/funded-partners/` both 404'd); not chased further with
  WebSearch (budget exhausted — see below).
- `citywindsor.ca/sitemap.xml` (200, 49,917 b → 2,496 URLs) — grepped for
  housing-benefit/cohb/handi-transit/snow-angel/windrow/community-partnership/grant/transit/
  news/disability/accessibility paths; this is how I found the APP-Leamington, P2P-Neighbourhoods,
  Transit-Windsor-governance, School-Extras-Transition, and Outreach-Winter-Expansion articles,
  all confirmed by direct fetch of the individual article URL with its `data-portal-startdate`.
  **No `housing-benefit`, `cohb`, or `handi-transit` path exists anywhere in the City's own
  sitemap** — corroborates Phase A's "Handi-Transit has no first-party website" finding and
  extends it: the City's OWN site has no dedicated page for it either, only budget-line mentions
  (per sub-agent 1's council-business find) and the Transit Windsor Accessibility Plan PDF Phase
  A already cited.
- `windsorpolice.ca/` , `/sitemap.xml`, `/services/registries/vulnerable`,
  `/services/registries/autism`, `/services/project-lifesaver` (the `/services/registries/
  project-lifesaver` sitemap URL 404'd; the working one lacks `/registries/`) — all 200 except
  that one 404, plain curl, no UA rotation needed.
- `windsor-essexprojectlifesaver.com/index.php`, `/eligibility_criteria.php`,
  `/program_cost.php`, `/client_registration.php` — all 200; `/contact_us.php` returned **409**
  (not chased further — contact info was fully available from the footer repeated on every
  other page).
- `hdgh.org/mhaucc` — 200, plain curl.
- `autismservicesinc.com/`, `/bruce-awad-summer-program/`,
  `/2025/11/18/the-application-window-for-the-2026-summer-program-is-open-until-december-1st-2025/`
  — all 200; `/contact-us/` (guessed) → 404 with injected spam body (see tooling note above);
  real contact info recovered from working pages instead.

### WebSearch used (lead)
3 calls before hitting the **shared per-agent-tree ceiling** (the exact message: "this session
has used its web search budget (200 of 200 WebSearch calls)"). My 3: domain-discovery for the
WindsorEssex Community Foundation and United Way (1 productive — found `wecf.ca`), plus 2 that
returned the ceiling message and were abandoned (Windsor Housing Benefit follow-up, Handi-Transit
follow-up via `site:citywindsor.ca`). **I ran out of search** — this is the mandatory line. The
ceiling was consumed by the combination of Phase A (4 calls), sub-agent 1 (unknown, mid-file at
notification time — see its own hunt record), and sub-agent 2 (13 calls), all sharing my tree's
budget. After hitting it I pivoted entirely to direct URL/sitemap/eSCRIBE navigation, which is
where the Vulnerable Persons Registry / Autism Registry / Project Lifesaver / APP-Leamington /
Transit-Windsor-governance finds all came from — **zero-WebSearch discovery outperformed the
search-budget-limited early phase for this modality**, worth noting for future waves that hit
the ceiling early.

### Self-imposed caps / truncations
- Did not chase United Way Windsor-Essex's funded-agency list beyond two direct-navigation
  guesses (budget-conscious once WebSearch was exhausted).
- Did not open the County of Essex's RSH per diem rate PDF (`FileStream.ashx?DocumentId=28388`)
  that sub-agent 1 flagged — time-boxed, left as an explicit follow-up in the findings file.
- Did not independently re-verify sub-agent 2's Sun Parlor Home, Caldwell LT-Go, or
  Handi-Transit-budget findings beyond reading its cited URLs list — flagged their confidence
  levels as sub-agent-sourced (LOW-MEDIUM / MEDIUM / MEDIUM respectively) in the findings file
  rather than upgrading them without independent verification.
- Did not sweep the seven county municipalities' own news-release pages directly myself
  (delegated to sub-agent 2's remit; did not duplicate).
- Did not chase whether OPP-policed county municipalities (Essex, Kingsville, Leamington,
  Lakeshore, Tecumseh) have their own Vulnerable-Persons/Autism registries distinct from the
  Windsor-Essex Project Lifesaver umbrella — one direct navigation to `opp.ca`'s homepage found
  no obvious nav link; not chased further (would need WebSearch or per-detachment page
  guessing, both time-boxed out). **Open item.**

## What I could not settle
1. Whether Windsor's own City Council eSCRIBE/agenda system was reached by sub-agent 1 (it
   appeared to focus on `coe-pub` + the seven towns) — Windsor is the largest municipality in
   the area and its own council business (as opposed to `citywindsor.ca`'s newsroom, which I
   covered directly) may hold additional disability-relevant items not surfaced by either of us.
   **Partial resolution (lead, direct navigation, zero WebSearch):** Windsor does NOT use
   eSCRIBE for its own council agendas — `citywindsor.ca/city-hall/city-council-meetings/
   council-calendar` links to `opendata.citywindsor.ca/Tools/CouncilAgendas`, a
   date-tree/filter tool (confirmed 200, ~1 MB, lists meetings back to 2022 with
   Agenda/Minutes/Video links per meeting, e.g. "City Council - Monday, September 14, 2026" with
   Agenda/Consolidated Agenda/Final Consolidated Agenda materials). This is a full enumeration
   surface but has no evident full-text search (unlike eSCRIBE's POST endpoint) — a Phase B
   pass would need to open individual meeting agendas/minutes PDFs directly, which neither
   sub-agent 1 nor I had budget to do. **Left as an open item**, not attempted further.
2. The exact County decision (date, report number) that ended LTW funding effective
   2026-04-30 — sub-agent 1 found the October 2025 BRIDGE-funding decision but not the later
   decision to actually stop; Phase A's citation for the 2026-04-30 end date came from
   leamington.ca/kingsville.ca's own pages, not a County council record.
3. The RSH (Residential Services Homes) per diem rate PDF content (see above).
4. Whether Amherstburg's or Tecumseh's County-tax-relief by-law non-publication (a Phase A open
   item) has any 2025-2026 council record explaining why — not searched for specifically.

---

## Sub-agent 1 (council/eSCRIBE) — final hunt record, folded in after review

**Declared:** model **claude-sonnet-5**, one level deep, spawned no children. Status: COMPLETE
(file `scratchpad/w2_05_news/subagent1_council.md`, 128 lines final). I read it back in full as
its first verifier (see the merged findings above for what survived and how each item was
handled — one duplicate candidate avoided via a pool cross-check, one critical correction
added, several context/absence notes folded in, one full candidate written from its evidence).

### Platform per municipality (its own enumeration — genuinely useful for future waves)
| Municipality | Platform | Full-text search? |
|---|---|---|
| County of Essex | eSCRIBE (`coe-pub.escribemeetings.com`) | YES — hidden POST, used extensively |
| Amherstburg | eSCRIBE (`pub-amherstburg`) | YES |
| LaSalle | eSCRIBE (`pub-lasalle`) | YES |
| Lakeshore | eSCRIBE (`pub-lakeshore`) | YES |
| Kingsville | eSCRIBE (`pub-townofkingsville` — NOT `pub-kingsville`, which does not resolve) | YES |
| Tecumseh | Govstack/eSolutions CMS (news) + CivicWeb (not fully explored); site search is a client-side Google CSE widget | Browser-only (curl gets an empty shell) |
| Leamington | Sliq/Harmony meeting calendar (`csg001-harmony.sliq.net`); `events.leamington.ca` WAF-blocks curl AND r.jina.ai; **`leamington.ca/municipal-ai`, a generative AI site-search tool ("municiPal AI"), worked excellently and effectively did the full-text-search job**, citing primary-source URLs | Browser + municipal-ai |
| Town of Essex | Govstack/eSolutions CMS; header site-search box never returned results through repeated browser-automation attempts (typed+Enter, typed+click) — **UNRESOLVED**; no municipal-ai endpoint (404) | Sampled news categories by hand only — **treat as PARTIAL** |
| Pelee | WordPress, plain PDF archive (438 files, no metadata/date filter, `wp/v2/search` doesn't index the PDF library) | NO full-text search — sampled 2 annual summary PDFs only, not the ~90 in-window agenda/minutes PDFs — **treat as PARTIAL** |
| Windsor (City) | `opendata.citywindsor.ca/Tools/CouncilAgendas` (Sliq/Harmony meeting-LIST tool, not item-level full text) + `citywindsor.ca/search?q=` (site search) | Site search works but is NOT date-sortable and its multi-word/AND-style queries frequently return "No results found" even when both terms plainly co-occur (tested: "Windsor Housing Benefit," "WEHB 2026," "Handi-Transit agreement" all zero, despite single-term queries for the same concepts returning dozens of hits) — **looks like a strict-phrase/AND bug in Windsor's own search engine, not a real absence. Windsor's own council business should be treated as INCOMPLETELY covered by this sweep.** This corroborates and extends my own hunt record's note above about `opendata.citywindsor.ca/Tools/CouncilAgendas` having no evident full-text search — between the two of us, Windsor city council's own business (as opposed to `citywindsor.ca`'s newsroom, which I covered directly) remains the single biggest coverage gap in this modality's sweep. |

### eSCRIBE mechanism — a trap variant beyond the one in the shared brief
Confirmed the brief's warning (GET form's convincing-but-wrong `iTotalRecords:0`) AND found a
second variant: the working call is a **POST with the full legacy-DataTables-1.9 form-urlencoded
parameter set** (not JSON — a JSON POST errors) — omitting any of the boilerplate DataTables
params (sEcho, iColumns, mDataProp_0, etc.) alongside the custom eSCRIBE fields also silently
returns `iTotalRecords:0`, not just an error. It also observed `iDisplayLength` values under
~50 returning inconsistent/partial results on repeat identical calls (looks like a
caching/race quirk in eSCRIBE's backend) — the practical fix was always requesting a large
`iDisplayLength` (300). **Worth folding into the shared brief's eSCRIBE trap note for future
waves**, since it is one level more subtle than "use POST not GET."

### Search terms run (5 eSCRIBE hosts × 15 terms, full sweep)
accessib, disability, transit, subsidy, "housing benefit", "Handi-Transit", "Snow Angels",
"Sun Parlor", "tax relief", paramedicine, ODSP, grant, "fee assistance", Passport, respite,
"Community Living" — raw output (4,365 lines) saved to `raw_escribe_results.txt` in the shared
scratch directory. Plus targeted coe-pub searches chasing the LTW decision ("Leamington to
Windsor Transit", "LTW", "Transit Feasibility", "Leamington-Windsor", "Regional Transit
Service") before the Leamington primary source made most of them moot.

### WebSearch
**0 successful calls.** Its one attempted call (`Tecumseh Ontario "Snow Angels" "Community
Support Centre of Essex County" transition`) was refused — the shared 200-call ceiling was
already exhausted by other agents in the tree (Phase A, my 3, sub-agent 2's 13, and whatever
other modality agents in this same multi-modality sweep had already spent) before sub-agent 1
made its first attempt. **Sub-agent 1 ran out of search before it started** — every one of its
findings after that point came from direct curl/browser navigation, on-site search tools
(Google CSE, "municiPal AI"), and eSCRIBE's own full-text search.

### Hosts that needed a real browser (curl/r.jina.ai insufficient)
- `events.leamington.ca` — WAF block on both plain curl and r.jina.ai ("Access to the requested
  resource has been blocked due to security reasons"); fine via a real browser.
- `tecumseh.ca/search/` — client-side-only Google CSE widget; curl sees an empty shell.
- Windsor and Essex Town's own site search worked via curl for basic GETs but needed the
  browser for interactive typing/submission in several cases.

### Tool-call count
Roughly 90–100 total: ~45 Bash/curl (host probing, eSCRIBE mechanism reverse-engineering, the
5-host × 15-term sweep script, PDF downloads), ~30 Claude_Browser calls (Tecumseh, Leamington,
Windsor, Essex Town, Pelee), 1 WebSearch (refused), ~2 file writes.

### What a follow-on pass should prioritize (sub-agent 1's own list, carried forward)
1. Windsor's own council-business full-text search (the Sliq/Harmony platform's own search API,
   if one exists, was not explored beyond the meeting-list page).
2. Open the RSH per-diem PDF (`coe-pub` DocumentId=28388) — see merged findings above.
3. County of Essex Jan/Feb 2026 budget papers, for the LTW wind-down's exact County-side line
   item (now lower priority — Leamington's primary source already explains why/when).
4. Town of Essex — fix or work around the non-cooperating site search, or paginate news
   categories by hand across the full 18-month window (only sampled here).
5. Pelee — download and grep all ~90 in-window agenda/minutes PDFs (only 2 Year-in-Review
   summaries sampled).
6. Kingsville/LaSalle/Lakeshore/Amherstburg — add "COHB", "AODA", "developmental services",
   "group home", "autism", "March of Dimes", "CNIB", "CMHA" to the eSCRIBE term list; the
   current 15-term sweep was comprehensive but not exhaustive.
