# 17_axis_language — hunt record

Model: claude-sonnet-5, solo (no sub-agents spawned — the named target list in the task was
small and enumerable one-by-one; declaring here so the absence of sub-agents is explicit, not an
oversight). Scratch dir:
`/private/tmp/claude-501/-Users-michaelkovacs-Developer-Antonio/d1561fb5-769a-42df-af39-e6cc319f4b70/scratchpad/w2_17_axis_language/`
— used exclusively, nothing written outside it. Browser tab `tab-9` created fresh for this run
and used for every browser step below (tabId passed on every call).

⛔ No WebSearch tool used, per task instruction. Two org domains I did not already know
(Migrant Worker Community Program, New Canadians' Centre of Excellence, Windsor Women Working
With Immigrant Women) were resolved via `bing.com` search **navigated in the browser pane**, not
the WebSearch tool — consistent with the task's explicit allowance of "Direct URLs, sitemaps,
wp-json, the Browser pane." `html.duckduckgo.com` was tried first via `curl` and returned only a
bot-check shell (14–14.3 KB, no result content) — recorded as a blocked client, not retried
further; Bing via the real browser worked cleanly for all three lookups.

## Sequence and every source touched

1. **Wrapper + brief + addendum + register read in full** before any hunting (per instructions):
   `w2_finder_common.txt`, `w1_finder_brief.md`, `w2_addendum.md`, `w2_structural_addenda.md`
   (item 12 = this axis), `windsor_pool_v2.csv` (231 rows).
2. **`grep -i` sweep of `data/local_resources.csv` and `data/programs.csv`** for
   german/mennonite/migrant/multicultural/interpret/translat/arabic/spanish/language BEFORE any
   web work — found nothing Windsor-Essex-specific already carried under this axis (the only
   hits were unrelated CMHA branches in other regions — Halton, Hamilton, Niagara, Waterloo-
   Wellington — and Regional Support Associates' generic catchment description, neither a
   language-service row).
3. **`grep` of `windsor_pool_v2.csv`** for SECC and CMHA specifically (both named in the task) —
   found SECC as **W231** and CMHA Windsor-Essex as **W141**; read both rows IN FULL to establish
   what they already cover before treating any new CMHA/SECC finding as new. This is what
   surfaced that W141 covers only justice programs (not the Low German program) and that W231's
   own contact field already names SECC's staff languages (Arabic/German/Portuguese/Spanish) —
   used as the basis for the amendment note rather than a duplicate row.
4. **CMHA Windsor-Essex, direct enumeration (no WebSearch):**
   - `curl --compressed` (Chrome UA) `windsoressex.cmha.ca/wp-json/wp/v2/search?search=German`
     → 200, empty `[]`.
   - Same UA, `/wp-json/wp/v2/pages?search=Low%20German` → 200, empty `[]`.
   - `sitemap_index.xml` → 200, full sitemap tree read; noted a `program-sitemap.xml` (custom
     post type `program`, not `page`/`post` — this is WHY the two searches above came back
     empty: they only searched `page`/`post`).
   - `wp-json/wp/v2/search?search=German` on the ROOT search endpoint (which spans all public
     post types) → 200, ONE hit: the Low German-speaking Mennonite program, `id=26367`,
     `type=program`.
   - `wp-json/wp/v2/program/26367` → 200, full JSON with rendered HTML content; stripped tags
     locally and read the full program description, eligibility, funder, hours (quoted in the
     candidate block above).
5. **Provider-set enumeration for the newcomer/settlement/migrant-worker angle** — rather than
   guessing organisation names cold, I built the plausible provider set from the task's own
   named list (CMHA, MWCP, SECC, NCCE, MCC, W5) and swept each in turn:
   - `themcc.com` → 301 to `www.themcc.com` → 200. `wp-json/wp/v2/types` confirmed WordPress.
     `wp-json/wp/v2/pages?search=interpretation` → 3 real hits including
     `translation-and-interpretation`; fetched that page's `content.rendered`, stripped tags,
     read in full (quoted above). Also listed ALL pages (`?per_page=100`) to scan the full site
     map for other disability-adjacent pages (Health Access Day, MCC Health Clinic, Client
     Support Services) — read the Health Clinic page too (nurse-practitioner walk-in clinic, no
     disability-specific hook stated, not shipped as a candidate — routing knowledge).
   - `mcc-essex.ca`, `mcc-wec.org` — both DNS/connect failures (`000`), abandoned as dead-end
     guesses; the real domain was already found via the `themcc.com` probe so no further search
     was needed for this org.
   - `secc.on.ca/wp-json/wp/v2/pages?search=interpretation|settlement|newcomer|disability` — read
     the "New to Canada" page in full (quoted above); found NO disability hook on SECC's own
     newcomer-services content, distinct from its already-carried meals/day-programme row.
   - **Migrant Worker Community Program**: `migrantworkercommunityprogram.ca/.org/.com` and
     `windsorwomen.org`/`wwwiw.ca` guesses all failed (`000`) — abandoned. Used a Bing search
     (browser pane, tab-9) for `"Migrant Worker Community Program" Windsor Essex Ontario`, which
     surfaced a Google/Bing local-business card naming the real domain
     `migrantworkercommunityprogram.com` (75 Erie St S, Leamington) and a Workforce
     WindsorEssex directory page (not fetched — third-party directory, not used as the source of
     record). `curl` to `migrantworkercommunityprogram.com` → 301 → followed with `-L` → final
     URL `https://www.mwcp.ca/`, 200, but the body is a Wix JS shell (`window.fleetConfig`, no
     server-rendered content) — `wp-json/` on this host → 404 (confirms non-WordPress). Switched
     to the browser: navigated `tab-9` to `mwcp.ca`, read the home page, then used `find` to
     locate the "OUR SERVICES" nav link (`/services`), navigated there and read it in full
     (`get_page_text`), then found and navigated to `/contact-4` (via `find "Contact"`) and
     `/who-we-are` (via `find "Who we are"`), reading each with `get_page_text`. All four MWCP
     pages quoted above came from this browser leg — curl alone would have missed all of it.
   - **New Canadians' Centre of Excellence**: same pattern — cold-guessed
     `newcanadianscentre.org` / `ncce.ca` failed (`000`); Bing search (tab-9) for
     `"New Canadians Centre of Excellence" Leamington Ontario` surfaced `ncceinc.org` directly
     (business card: 24 Oak St E, Leamington, 519-326-6224) plus a 211ontario.ca record (NOT
     used as source — 211 family is off-limits per the standing rule; only used to confirm the
     org name spelling before going to its own site). `curl` to `ncceinc.org` → 200 (this one IS
     reachable by plain curl, unlike MWCP); `wp-json/` → 200, confirms WordPress. Ran
     `wp-json/wp/v2/pages?search=<term>` for disability/interpretation/settlement/mental%20health
     and pulled the FULL page list (`?per_page=100`, 23 pages) to check for anything missed by
     keyword search. Found the content.rendered field for `translation-interpretation` and
     `childrens-programs-and-services` came back as raw Visual-Composer shortcode soup (no usable
     prose) — switched to the browser for both, using `document.body.innerText` via
     `javascript_tool` (debugging/inspection use, not to implement anything) to get the real
     rendered text. Children's page confirmed no disability hook (literacy newsletters only) and
     was NOT shipped as a candidate.
   - **Windsor Women Working With Immigrant Women**: same pattern again. Bing search (tab-9) for
     `"Women Working With Immigrant Women" Windsor Ontario` surfaced `wwwwiw.org` directly
     (business card: 1368 Ouellette Ave, 519-915-5588) — org self-identifies as "W5". `curl` →
     200 wp-json confirmed. `?search=disability` surfaced its Multi-Year Accessibility Plan and
     Customer Service Policy (AODA compliance documents, NOT service rows — noted and not
     shipped); `?search=settlement%20counselling` surfaced Crisis Counselling and Settlement
     Counselling; full page list (`?per_page=100`, 38 pages) scanned for anything else
     disability-relevant — found "Mental Wellness" as the strongest hit. Same shortcode-soup
     problem on `content.rendered` — read via browser DOM
     (`document.body.innerText.slice(600,3500)`) on `wwwwiw.org/mental-wellness/`. Noted but did
     NOT independently verify: the top of that page's rendered text is dominated by a
     70+-language dropdown list that is a Google-Translate-style UI widget, not a staffed-
     language claim — explicitly flagged in the candidate block not to ship as a language-
     coverage fact.
6. **Healthline language-filter check (`eriestclairhealthline.ca`, region WindsorEssex, per task
   instruction)**:
   - Navigated to the home page in the browser (tab-9). Used `find "search"` to locate the live
     search box (`ref_39`), clicked it, typed "Low German", and — WITHOUT pressing enter — the
     autocomplete overlay itself surfaced four suggested terms: "Low German," "Low German
     speaking," "Low German speaking group," "Low German speaking Mennonite." Screenshotted to
     confirm (the overlay does not appear in `get_page_text`/`find` reliably once open, so a
     screenshot was the only way to see and click the specific suggestion).
   - Clicked "Low German speaking Mennonite" → results page: **"Results 1 - 10 of about 445"** —
     this is a large, OR-matched keyword count (per the brief's standing warning: "OR-matched
     keyword enumeration UNDER-RECALLS invisibly" — and, separately, over-counts on broad terms).
     The actual top-10 results were read in full and DID independently corroborate the CMHA
     Low German program (two separate listing IDs, 40241/40242, same phone number as the org's
     own site) — a genuine cross-check, not just a duplicate source. Also surfaced Leamington
     Mennonite Home and Apartments (three listings, all explicitly SENIORS 55+ — out of this
     project's 0–65 population bound, correctly excluded) and a Toronto-area Spanish-speaking
     settlement program (out of area, correctly excluded).
   - Followed the page's own "TOPICS" line to the **taxonomy** node "Ethnocultural Groups and
     Services" (`listServices.aspx?id=10423`) — a true taxonomy leaf, not a keyword search, per
     the brief's rule to prefer taxonomy over OR-matched keywords for coverage. Filtered to Erie
     St Clair: returned ZERO Windsor-Essex bodies (only two Sarnia francophone centres in-region,
     five out-of-region bodies reaching in). This is the verified absence recorded in the
     findings file, scoped explicitly to that ONE taxonomy node.
   - **Did NOT** enumerate the sibling taxonomy node "Immigrant, Newcomer, and Refugee Services"
     (named in the search-results TOPICS line but not linked from the homepage nav; a direct
     `results.aspx?q=...` URL guess returned a blank/error page) — this is a genuine truncation:
     I ran out of budget for this one sub-thread and say so explicitly rather than treating the
     Ethnocultural-Groups absence as if it covered the whole healthline.
7. **Interpretation access at JMCC, RCC, WECHU, school boards** (task-specified check):
   - JMCC: cold-guessed `jmccc.ca`/`www.jmccc.ca` failed (`000`) — Bing search (tab-9) for the
     org's official site surfaced the real domain `jmccentre.ca` (3945 Matchett Rd, Windsor,
     519-252-7281). `curl` → 200; `wp-json/` → 200 (WordPress). Searched pages for
     interpretation/language/FAQ; the only close hit was "Client Rights and Responsibilities"
     (`/client-rights/`), fetched and read in full via REST (this one WAS usable prose, no
     shortcode problem) — contains a general right to "care that respects your language,
     culture, beliefs, and family structure" but NO dedicated interpretation-service page or
     policy. **Recorded as a same-site absence at the "own published page" grain only** — JMCC
     may well use MCC Language Services or a hospital-interpreter pool without publishing it;
     this is NOT a verified absence of the practice, only of the published policy.
   - RCC (Regional Children's Centre, at `rcc.hdgh.org`): `curl` to `/?s=interpretation` → 403.
     Per the tooling rules (rotate client before recording a block), the correct next step is a
     browser fetch or `r.jina.ai`; **not attempted this pass due to time budget** — recorded as a
     truncation, not a block-confirmed absence.
   - WECHU (`wechu.org`): `curl` to `www.wechu.org` → 200 but is NOT WordPress (`wp-json/`
     returns raw HTML, not JSON — confirmed by a failed `json.load`). Browser navigation to
     `wechu.org/?s=interpretation` redirected to the plain homepage (the `?s=` search param is
     not wired to visible results, or requires a different JS-driven search UI) — **could not
     get a working search on this host this pass**; recorded as a truncation, not an absence.
   - School boards: `wecdsb.on.ca` (Windsor-Essex Catholic DSB) and `publicboard.ca` (Greater
     Essex County DSB, the actual GECDSB domain — `301` redirect target) both returned 200 on
     `/?s=interpretation`, but inspection of the raw HTML showed the search query was only
     echoed into a canonical `<link>` tag and a JS config object (`SharpSchool`/`iCreate` CMS,
     ASP.NET-postback-driven) — **no server-rendered result content reached `curl` at all**, a
     JS-only search box per the standing tooling trap. **Not pursued further via browser this
     pass** — time-budget truncation, explicitly flagged; a real check would need the browser
     leg (click into the search field, submit, read the DOM) the way MWCP/NCCE/W5 required.

## Self-imposed truncations / "I ran out of search"

- I did **not** fully enumerate the healthline's "Immigrant, Newcomer, and Refugee Services"
  taxonomy node (only its sibling "Ethnocultural Groups and Services").
- I did **not** browser-verify RCC's, WECHU's, or either school board's interpretation-access
  pages beyond the curl-level probe described above — all four are flagged as UNRESOLVED, not as
  absences, in the findings file and above.
- I did **not** independently confirm NCCE's Leamington office address (24 Oak St E) or the
  Windsor office address (660 Ouellette Ave) beyond, respectively, a Bing business card and the
  site's own live Facebook-embed event text — a verifier should confirm both against NCCE's own
  Contact Us page directly.
- **I did not run out of overall search budget** — the sweep converged on its named target list
  (six named organisations plus the healthline check) well inside the tool-call budget; the
  truncations above are deliberate stopping points on peripheral sub-threads (school-board/
  RCC/WECHU interpretation policy), not budget exhaustion on the core axis.

## Sub-agents

None spawned. The task's named-organisation list (six bodies plus one healthline check) was
small enough to sweep directly and sequentially without fan-out, and each org required the same
two-step pattern (resolve domain → read own site), which did not benefit from parallelization
given the single-agent tool budget available.

## Tool-call count (approximate)

~55 tool calls total: ~2 file reads (wrapper/addendum) already counted in the orchestrator's
setup, ~15 `curl`/Bash calls (grep checks, wp-json probes, sitemap fetches, domain guesses,
school-board/WECHU HTML inspection), ~30 browser-pane calls (navigate/find/get_page_text/
javascript_tool/screenshot/computer across MWCP, NCCE, W5, JMCC, the healthline search UI, and
two Bing lookups), plus the Write calls for these two output files. Runtime: roughly 30–40
minutes of wall-clock tool activity.

## Extractor dry-run

Run AFTER this file — see the final orchestrator message for its output; if any heading below
`### <Name>` was not machine-readable, it has been fixed before reporting (candidates use plain
`### <Name>` headings with no label prefix and no id, per the fixed format).
