# PEEL — FINDER 09 — ZERO-COVERAGE AXIS SWEEP — HUNT RECORD

Run date 2026-08-19. Every web search carried "Ontario".
**Written on tool call 2 and re-saved constantly.**

## BROWSER-NEEDED
*(populated as the run proceeds)*

## VERDICT LINES
- axis 1 (emergency-services disability registration): IN PROGRESS
- axis 2 (justice-system involvement): IN PROGRESS — large yield on centralwesthealthline
- axis 3 (sexuality/relationships/abuse-prevention ed for DD): PENDING
- axis 4 (tax-filing / RDSP-uptake with a disability hook): PENDING
- axis 5 (food security with a disability hook): PENDING
- task 6 (healthline sweep): INTERFACE ESTABLISHED — see below

---

## ★ TASK 6 — THE TWO UNSWEPT HEALTHLINE INSTANCES: INTERFACE RECOVERED

**Both hosts LOADED-OK over plain `curl` with a browser UA (HTTP 200); no 403, no JS gate on
listing or record pages. WebFetch also works. No browser required for this index.**

### The real interface (recovered from the sites' own DOM, not assumed)
| surface | URL form | what it is |
|---|---|---|
| topic tree (top level) | `listCategories.aspx?id=N` | 27 top-level topics, **identical `id`s on both instances** |
| category node | `listServices.aspx?id=N` | the record list for one taxonomy term |
| record | `displayService.aspx?id=N` | one service record |
| A–Z | `alphaListing.aspx?filter=A` … `Z` | full alphabetical org list |
| region filter | `&region=<RegionName>` appended to `listServices.aspx` | narrows a node to one sub-region |
| advanced search | `advancedSearch.aspx` | ASP.NET postback (`__VIEWSTATE`) — **not** a GET API |

**⚠ Method note the runbook should carry: the basic search box is an ASP.NET `__doPostBack`
(`javascript:SearchSubmit()`), so there is NO GET query-string search on these instances.**
The taxonomy nodes + the A–Z listing ARE the enumerable surfaces. This is different from the CIOC
`bresults.asp` family Peel's community directories use, and different from `snipeel.ca`. Anyone who
tried `?q=` or `?search=` and got nothing would wrongly conclude the index was closed.

### The region vocabularies (from each home page's own tab nav) — this is the Peel split, stated
- **`centralwesthealthline.ca`** regions: `CentralWest` · `Dufferin` · **`BoltonCaledon`** ·
  **`Bramalea`** · **`Brampton`** · **`NorthEtobicokeMaltonWestWoodbridge`**
- **`mississaugahaltonhealthline.ca`** regions: `MississaugaHalton` · `HaltonHills` · `Milton` ·
  `Oakville` · **`NorthWestMississauga`** · **`SouthWestMississauga`** · **`East`** · `SouthEtobicoke`

**So Peel is split across the two instances exactly as the critic's §1.12 predicted: Brampton +
Caledon (+ Malton) live on centralwesthealthline; Mississauga lives on mississaugahaltonhealthline.
Neither instance alone covers Peel. A one-instance sweep of Peel is structurally incomplete.**

### CAP — established EMPIRICALLY (not assumed)
- `listServices.aspx?id=10461` (Courts and Court Assistance, Central West) returned **74 records in
  one page, no pagination controls, no truncation notice.**
- `listServices.aspx?id=10772` returned **32**; `id=10466` returned **13**; `id=10361` returned
  **1**; `id=10084` returned **0** with an explicit "no service records for the category selected"
  message.
- Counts are **not** round and do not repeat across unrelated nodes (74/32/13/1/0), which is the
  opposite of the Halton cap signature. Region-filtering `10772` (32 → 23 for `region=Brampton`)
  returns a strict subset, consistent with genuine filtering rather than a capped window.
- **Verdict: no cap at these sizes on either instance; single-page full listings.** Larger nodes are
  re-checked below as they are driven.
- **The record page exposes an exact "This information was last completely updated on <date>"
  stamp**, which is the currency evidence for every record below.

---

## SOURCES AND QUERIES
*(populated as the run proceeds — see the per-axis sections)*

## SUB-AGENTS
*(declared as spawned)*

## TOOL-CALL COUNT
*(final)*

## I ran out of search: *(final)*
