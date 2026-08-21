# waterloo — 07_browser HUNT RECORD

**STATUS: COMPLETE.** Model: **Opus (claude-opus-5)**. Modality: real browser
(`mcp__Claude_Browser__*`) plus the shell legs the browser findings needed.
The first run was killed mid-file by a host usage limit; `07_browser.md` and
`07_browser_sub_registry.md` survived because of the unconditional write-early rule. The resumed
run (**Opus**) closed the remaining deferred items through one declared sub-agent and wrote the
closure table at the foot of `07_browser.md`.

## Sub-agents — DECLARED. Two across the two runs, both **Opus**, both one level deep, neither permitted to spawn.

| # | run | model named on the spawn | scope asked | returned | tool calls | WebSearch | files |
|---|---|---|---|---|---|---|---|
| **registry** | first | **Opus (claude-opus-5)** | the Dunara Homes verdict as a REGISTRY problem, not another domain probe; and Wellesley Hospice | ⚠ **PARTIAL.** Dunara **fully settled** (merger into Thresholds Homes and Supports, 1 May 2020) plus **six Thresholds programmes** written up. **Wellesley Hospice left `_(pending — in progress)_`.** | not reported (interrupted) | not reported | `07_browser_sub_registry.md` (19 KB), `07_browser_sub_registry_hunt.md` (stub) |
| **subL** | resumed | **Opus (claude-opus-5)**, named explicitly on the spawn | WRFN (housing PDF + `userContent` Wayback layer) · `forms.*` hosts · the GovStack accordion layer across all seven municipalities · Wellesley Hospice · any new disability-gated municipal programme | ✅ **COMPLETE.** Items 1, 2 and 4 CLOSED; item 3 confirmed as overlap with `01_municipal`; item 5 an honest negative. 3 high-confidence candidate clusters, 2 medium, ~35 named-but-unverified housing bodies, 3 verified empties, 2 flagged-not-asserted corrections. | **≈52** | **0** | `07_browser_subL_layers.md` (45 KB), `07_browser_subL_layers_hunt.md` (14 KB) |

⚠ **The resumed run's 2-sub-agent allowance was shared with `08_axes`** (sub-agent C, Opus). **Two
total, one level deep, both declared, model named explicitly on each spawn.**

## ⛔ THE 211 STOP — what it cost this modality
No 211-family host was touched. **The cost was concentrated on two legs and is stated rather than
absorbed:**
1. **Wellesley Hospice is precisely what a curated index settles in one lookup.** It was reached
   only because WCHC happened to publish an `event-type` taxonomy archive — ⚑ **structure luck,
   not method.** A different CMS and the item would still be open.
2. **The ~35 housing bodies could not be checked BY NEED.** The enumeration is therefore complete
   with respect to **the document** and **not** with respect to **the region**. That distinction is
   the whole recall loss, and it is written into the findings file as well.
⚠ **The sanctioned `wwhealthline.ca` replacement was NOT run by this modality** — flagged as an
un-run leg rather than implied coverage.

## MEASURED TRAPS — new ones this modality contributed
- ⚠⚠ **Wayback's `id_` replay TRUNCATES AT EXACTLY 1,048,576 bytes, and the truncated stub STILL
  PARSES.** `file` reported "23 pages" on a broken PDF. Proven against true sizes of **2.07 MB** and
  **1.37 MB**. **Check the byte count against the origin's `Content-Length` before trusting a
  Wayback PDF.**
- ⚠⚠ **Every resolving `forms.<town>.ca` host 301s to the main site**, so its clean 200 is the
  **homepage**. `forms.kitchener.ca` and `forms.cambridge.ca` are **NXDOMAIN**. A "200" on a
  `forms.*` probe means nothing on its own.
- ⚠⚠ **A WordPress `sitemap_index.xml` can omit an entire TAXONOMY.** WCHC's has 8 sitemaps and none
  covers `event-type` — which is where the hospice lives. **A sitemap-complete sweep can still be
  content-incomplete, and the gap is a whole content type, not a page.**
- ⭐ **`import()` pdf.js inside the page** is the route for a PDF reachable only in the browser.
  Do not base64 it out — ~14× cheaper in-page, and it solved a blocker two agents had failed on.
- ⚠ **A legacy Dreamweaver `MM_showMenu` site defeats BOTH href-scraping and rendered-text
  extraction at once** (parent's Community Care Concepts finding, above): the items are JavaScript
  string literals inside an HTML-commented `<script>`, and in a real browser they materialise into
  a **hidden layer**, so `document.body.innerText` still lacks them. **Scrape
  `document.querySelectorAll('a')` off the LIVE DOM** — neither the delivered HTML nor the rendered
  text is sufficient.

## Tool-call count, runtime, search budget
- **Parent (both runs): ≈45 tool calls** — browser DOM scrapes and page loads, `curl`/Wayback CDX
  legs, `pypdf` extractions, and the file writes.
- **Sub-agent subL: ≈52 tool calls, 0 WebSearch.** Sub-agent registry: not reported (interrupted).
- **I did NOT run out of search.** ⚠ **The resumed run of this modality used ZERO WebSearch calls.**
  The constraint was never search — it was the host usage limit on the first run, and the browser
  tab cap on the second.

## Housekeeping — the tab discipline the brief demands
⚠ `tabs_create` hit the **tab cap**. The sub-agent **did not reuse a live tab** (two tab hijacks
were measured in this wave). It closed **`tab-3` — `sandyhillchc.on.ca`, an OTTAWA tab left over
from a prior wave and belonging to none of this wave's areas** — then worked only in **`tab-11`**
and closed it on exit. **All scratch files namespaced `waterloo_subL_*`**; the parent's are under
`scratchpad/wl_parent/` with a `wl_parent_` prefix. **No sibling's helper was overwritten.**

## OPEN, named so a truncated leg stays distinguishable from a converged one
1. **~35 WRFN-named housing bodies** — leads at test 1 only; need a first-party / healthline pass.
2. **Woolwich and Wellesley Hospice's current session** — phone **519-664-3794**.
3. **WCHC's own site count** — nav says 3 sites, footer says 4 (including a **New Hamburg site in
   Wilmot**). They disagree; neither was settled.
4. **The COHB "ends March 2029" claim** — flagged, deliberately NOT written as a correction.
