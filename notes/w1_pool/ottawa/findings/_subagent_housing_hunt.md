# Ottawa — housing silo — hunt record (subagent)

All read 2026-08-21.

## Pre-flight grep against existing data (before flagging anything as new)

Ran against `data/programs.csv` and `data/local_resources.csv` before starting the sweep:
- COHB / "Canada-Ontario Housing Benefit": hits are Toronto (`prog_toronto_cohb`), Peel
  (`prog_peel_cohb`), Hamilton (`prog_hamilton_cohb`) — no Ottawa row.
- "rent bank"/"housing stabilization": Toronto HSF + Rent Bank (split by assistance status),
  York Housing Stability, Simcoe Housing Retention — no Ottawa row.
- "ontario renovates"/"home accessibility"/"accessibility renovation": Hamilton, Peel, York,
  Simcoe all carry an Ontario-Renovates-class row — no Ottawa row.
- "ottawa community housing"/"OCHC": zero hits anywhere in `data/`.
- RGI/"social housing registry"/"centralized waiting list": Hamilton (Access to Housing), Peel
  (Housing Subsidy), Toronto (Access to Housing), Halton (HATCH), York (Subsidized Housing
  RGI), Simcoe (Subsidized Housing) — every prior area has one; Ottawa does not.
- "supportive housing": several area-specific charity-run supportive housing rows exist
  (AbleLiving, Good Shepherd, CMHA Baldwin, etc.) — none in Ottawa.
- Second pass after finding specific candidates: `grep -i "Ottawa Salus\|Cornerstone\|John
  Howard Society\|Shepherds of Good Hope\|Ottawa-Carleton Association for Persons with
  Developmental Disabilities\|OCAPDD\|Ottawa Community Housing\|March of Dimes\|Housing
  Solutions" data/programs.csv data/local_resources.csv` — only "March of Dimes" and "Housing
  Solutions" (York Region Home Repair Program) hit, both unrelated to Ottawa. No duplicates.

Conclusion: every one of the five target classes in my brief is an established coverage-grid
cell elsewhere and genuinely absent for Ottawa going in. Confirmed nothing here is "new to the
project" — it's "new to Ottawa," per the brief's onboarding framing.

## Sources run, in order, with what each returned

1. `curl r.jina.ai .../family-and-social-services/housing` — guessed URL, **404** (honest City
   404 page, not a block). Told me the URL structure had drifted from my guess.
2. `curl r.jina.ai .../en/search?query=social%20housing%20registry` — empty (iframe-hidden JS
   search widget, not extractable via r.jina.ai). Abandoned site-search in favour of direct nav.
3. WebSearch "Ottawa social housing registry centralized waiting list Ontario ottawa.ca" —
   productive: surfaced housingregistry.ca and the correct
   `family-and-social-services/housing-and-homelessness` URL tree.
4. `curl r.jina.ai .../family-and-social-services/housing-and-homelessness` — **200, 6,795
   bytes**, full landing-page nav list read verbatim, including the Ontario Renovates program
   link (found without a dedicated search).
5. `curl r.jina.ai .../subsidized-housing` (Facts at a glance) — **200**, city-wide facts
   (22,500 units, 51 providers, ~10,000 households waiting, 5+ year waits).
6. `curl r.jina.ai .../subsidized-housing/rent-geared-income-assistance` — **200, 4,870
   bytes**, full eligibility/apply/contact text in one page — this was the richest single page
   of the sweep (asset limits, HILs, both LPAS categories, apply address, contact number).
7. `curl direct housingregistry.ca/` — **200, 45,033 bytes**, no block encountered (this is a
   WordPress site on its own domain, not ottawa.ca, so no Incapsula issue).
8. `curl r.jina.ai housingregistry.ca/the-process/` — **200, 12,250 bytes** — found the
   Accessible/Modified Unit form detail here, NOT on the ottawa.ca side. This confirms the
   brief's "own-site leg over the named-and-checked list" advice: the City's summary page did
   not mention the accessible-unit matching mechanism at all; only the delegated body's own
   process page did.
9. `curl r.jina.ai housingregistry.ca/faqs/` — 200, 3,046 bytes, general FAQ content, not
   separately quoted (redundant with `/the-process/`).
10. `curl r.jina.ai .../subsidized-housing?page=3008666` (Portable Housing Benefit, guessed
    query-param tab URL) — **empty (iframe-hidden warning, 246 bytes)**. The `?page=NNNN` tab
    links on this City CMS are **JS-rendered tabs, not real page loads** — r.jina.ai/curl
    cannot follow them. Same empty result for `?page=3005681` (Rent Supplement) and
    `/housing-resources` and `/supportive-housing-program` on the first attempt.
11. **Fix for #10:** switched to Chrome MCP (browser tab), which renders the JS. Confirmed the
    "In this section" tab links actually resolve to their OWN real slugs
    (`/subsidized-housing/portable-housing-benefit`,
    `/subsidized-housing/rent-supplement-program`,
    `/subsidized-housing/supportive-housing-program`) rather than the `?page=` query strings —
    the query-string URLs I'd guessed from the r.jina.ai nav-list markdown were themselves
    stale/wrong, not just JS-blocked. Navigating directly to the real slugs worked with
    r.jina.ai too where I retried them afterward.
12. Chrome MCP `navigate` + `get_page_text` on
    `.../subsidized-housing/supportive-housing-program` — full text read (thin page, routes to
    the Registry).
13. Chrome MCP on `.../subsidized-housing/portable-housing-benefit` — full text read (this is
    COHB under an alternate City-side label — confirmed by cross-reading against the Rent
    Supplement page, which names it explicitly as "The Canada-Ontario Housing Benefit (COHB)
    program").
14. WebSearch `"Canada-Ontario Housing Benefit" Ottawa "Portable Housing Benefit" city of
    ottawa` — surfaced the eScribe council report PDF (`DocumentId=208197`) and the correct
    `rent-supplement-program` URL.
15. `curl direct` the eScribe PDF — **200, 163,804 bytes, a real bilingual PDF** (not
    Incapsula-blocked; eScribe is a different host from ottawa.ca). Extracted locally with
    `pypdf` per the brief's "big gov PDFs" tooling note — worked cleanly, no corruption
    reported. 11 pages; read the first 6 (EN + FR duplicate content, so only needed the EN
    half). Gave the dated funding figures.
16. Chrome MCP on `.../subsidized-housing/rent-supplement-program` — redirected internally to
    `/rent-supplement-program-tenants`; full comparison table read (RGI vs COHB side by side,
    the priority-group list, the "by invitation only" line).
17. WebSearch "Ottawa rent bank emergency fund arrears eviction prevention Ontario city
    funded" — surfaced Toronto/Hamilton comparanda plus the correct lead: "Apply for financial
    assistance" and the EHSS program name.
18. Chrome MCP `navigate` to the guessed
    `.../employment-and-financial-assistance/help-people-not-receiving-financial-assistance` —
    **redirected** to `.../financial-and-social-assistance/apply-financial-assistance?page=1014104`,
    landed on the Ontario Works tab, not EHSS. Confirms Phase A's "after a site relaunch, a URL
    moved" pattern extends into this section too.
19. `find` + click on an "Essential Health and Social Supports (EHSS)" link inside that page —
    click did not visibly navigate (SPA-tab quirk again).
20. WebSearch `"Essential Health and Social Supports" Ottawa ottawa.ca rent arrears eviction
    site:ottawa.ca` — gave the correct direct URL
    (`.../apply-financial-assistance/essential-health-and-social-supports-ehss`).
21. Chrome MCP `navigate` directly to that URL — **worked**, full wizard read across all 6 tabs
    (Before you begin / Eligibility / What you need / Apply / What's next / Contact) by
    clicking the tab buttons with `computer` at their on-screen coordinates (the `find` +
    `ref`-click approach intermittently failed to advance the SPA state on this page; clicking
    raw pixel coordinates on the tab buttons after a `screenshot` worked reliably).
22. WebSearch "City of Ottawa supportive housing developmental disabilities mental health
    funded program Ontario" — surfaced Residential Services Homes, Red Maple/JTH (John Howard
    Society), Ottawa Salus, Shepherds of Good Hope.
23. Chrome MCP on `.../apply-financial-assistance/residential-services-homes` — full wizard
    read across all 7 tabs (Before you begin / Eligibility / What you need / Cost / Apply /
    What's next / Contact). This was the second-richest single page of the sweep.
24. `curl r.jina.ai johnhoward.on.ca/ottawa/services/residences/` — **200, 14,763 bytes** —
    read the Red Maple/JTH section in full; funder not named on this page, so I did NOT
    write it up as a confirmed City-funded candidate — flagged as a lead only.
25. `curl r.jina.ai salusottawa.org/supportive-housing/` — **200, 1,786 bytes** — read in full;
    no City-funding language found, operates under the Residential Tenancy Act — excluded from
    my candidate list as likely Ministry/Ontario-Health-funded, not City.
26. Chrome MCP on `.../ontario-renovates-program/homeowner` — full wizard read across all 6
    tabs (Before you begin / What you need / Eligibility / Apply / What's next / Contact).
    Confirmed via `r.jina.ai` earlier for the parent page and the homeowner intro.

## Blocked / dead / misleading URLs, and how I got round them (or didn't)

| URL | what happened |
|---|---|
| `ottawa.ca/en/family-and-social-services/housing` (guessed) | Honest 404, real 404 page, not a block. Fixed by finding the real landing page via WebSearch. |
| `ottawa.ca/en/search?query=...` | 200 but empty — JS search widget behind an iframe, not extractable via r.jina.ai or curl. Did not chase further; direct navigation + WebSearch fully substituted for site search. |
| `.../subsidized-housing?page=3008666`, `?page=3005681`, and the bare `/supportive-housing-program`, `/housing-resources` slugs (first attempt) | All returned 200-with-empty-body via r.jina.ai/curl — **a fifth blocked-200 variant beyond the four the brief lists**: an SPA tab-panel URL that curl/r.jina.ai load correctly (200, correct title in the `<title>` sometimes) but whose actual tab content only renders client-side after a JS tab-switch event that a static fetch never fires. Fixed by using Chrome MCP to render the JS, and in most cases by discovering the tab's REAL canonical slug (not the `?page=` query string) once the page had rendered, which curl could then fetch normally afterward. |
| `.../employment-and-financial-assistance/help-people-not-receiving-financial-assistance` | Redirects to a different current URL (`apply-financial-assistance?page=1014104`) landing on the wrong tab (Ontario Works, not EHSS) — consistent with Phase A's post-relaunch URL-drift warning. Fixed via a second, more specific WebSearch. |
| `find` + `computer{ref:...}` clicks on several SPA tab-button elements | Intermittently did not advance the visible tab state (page text unchanged after the click was reported successful) — most reliable fix was `screenshot` → read the pixel coordinates of the target tab button off the image → `computer{action:"left_click", coordinate:[x,y]}` directly, rather than trusting the `ref` from `find`/`read_page` on this particular Drupal tab-wizard component. |

## Verified absences

**None asserted.** All five target classes resolved to a positive find (RGI registry, COHB,
EHSS, Residential Services Homes, Ontario Renovates) — there was no coverage-grid cell in my
scope that came back empty after a full own-site sweep. The two "not written up" items
(Red Maple/JTH, Ottawa Salus) are NOT absences — they are real, currently-operating programs
I positively found; I excluded them from the candidate list on a scope test (unconfirmed
City-funding for the former, apparently-non-City-funding for the latter), not because I
couldn't find them. This is flagged explicitly in the findings file so the verifier does not
mistake "excluded on scope" for "searched and not found."

## Sub-agents

**Zero.** I spawned none — everything above is first-hand, per the brief's "at most 2, one
level deep" allowance which I did not need to use.

## Tool call count

Approximately **60 tool calls**: ~20 `curl`/Bash calls (several running r.jina.ai fetches),
~14 Chrome MCP navigate/get_page_text/find/computer/screenshot calls, 6 WebSearch calls, 1
pypdf extraction script, ~8 grep/pre-flight Bash calls, 2 file writes (this pair, saved early
and re-saved at completion), plus ToolSearch calls to load WebSearch/WebFetch and the
claude-in-chrome tool set.

**I did NOT run out of WebSearch.** Used 6 of the shared ~200-call ceiling — direct URL
probing off Phase A's known `ottawa.ca/en/family-and-social-services/housing-and-homelessness`
tree carried nearly the whole sweep, exactly as the brief recommends; WebSearch was used only
for disambiguation (finding the Registry's own domain, the EHSS program name after a URL
redirect, the Red Maple/Ottawa Salus supportive-housing landscape, and the COHB council
report).
