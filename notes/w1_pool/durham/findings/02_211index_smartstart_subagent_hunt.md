# Durham W1 — HUNT RECORD: SmartStart Hub / Grandview children's-layer roster × 211 index
Sub-agent: FINDER (Opus, claude-opus-5). Lane: Grandview/SmartStart roster + one-by-one 211central.ca check.
NOT touched: centraleasthealthline.ca (sibling), 211 taxonomy enumeration (orchestrator).
Status: IN PROGRESS — file written early and re-saved as work proceeds.

## Method that worked
- grandviewkids.ca is WordPress. `https://grandviewkids.ca/wp-sitemap-posts-page-1.xml` returned HTTP 200 with the
  **complete page inventory (~250 URLs)** under a browser UA. This replaced all site-search and all guessing.
  Zero WebSearch spent on enumeration.
- Extraction: `curl -s --compressed -A "<Chrome UA>"` then a local HTML→text script. Every page below is
  verified BY ITS BODY (quoted), not by status code.

## Pages loaded (all HTTP 200, browser UA, body verified)
| URL | Result | What it gave |
|---|---|---|
| https://grandviewkids.ca/wp-sitemap-posts-page-1.xml | LOADED-OK | full page inventory + lastmod dates |
| https://grandviewkids.ca/wp-sitemap-posts-foundational-service-1.xml | LOADED-OK | 8 OAP Foundational Family Service workshop posts |
| https://grandviewkids.ca/smartstarthub/ | LOADED-OK | **THE FORMAL PARTNER ROSTER** (quoted below) + eligibility |
| https://grandviewkids.ca/smartstart-hub-partners/ | LOADED-OK | partner *process* (Ocean eReferral, About My Child) — names NO partners |
| https://grandviewkids.ca/smartstart-hub-frequently-asked-questions/ | LOADED-OK | cost/age/no-referral rules; Service Nav ext. 2468 |
| https://grandviewkids.ca/resources/service-navigation/ | LOADED-OK | intake route, phones, fax, transfer-of-service |
| https://grandviewkids.ca/resources/community/ | LOADED-OK | ~250-line curated Durham community resource roster |
| https://grandviewkids.ca/a-z-list-of-grandview-programs-and-services/ | LOADED-OK | A–Z program list |
| https://grandviewkids.ca/resources/family-resources/ | LOADED-OK | family resources |

## THE FIND: MCCSS's own formal-partner roster for Durham
From `https://grandviewkids.ca/smartstarthub/`, verbatim:

> "Formal partners are identified by the Ministry of Children, Community and Social Services for all Hubs.
> Our partners, which require formal partnership agreements, were identified as: **Oak Valley Health, Lakeridge
> Health, Healthy Baby, Healthy Child and Infant and Child Development, Resources for Exceptional Children
> (Service Coordination), Access OAP, Kinark Child and Family Services and the Durham Preschool Speech and
> Language program.** Some agreements are still in development."

That is **8 MCCSS-designated formal partners + Grandview Kids itself as the Hub = 9 core bodies.**

## Repo baseline (established before any 211 work)
`grep -i` over `data/local_resources.csv` + `data/programs.csv` from repo root:
- **"Grandview" → 0 hits in both files.** Grandview Kids appears in the repo ONLY in `data/geography_crosswalk.csv`
  and in W1 pool notes. **Durham's Children's Treatment Centre / SmartStart Hub is not carried as a row.**
- "SmartStart" → 14 hits, but ALL are other areas: `prog_erinoak_smartstart_hub` (Peel),
  `prog_hamilton_smartstart_hub` (Hamilton). **No Durham SmartStart row exists.**
- Consequence: for this lane essentially every body is a NEW candidate, not an EDIT.

## 211 index check — status
IN PROGRESS. Recipe in use (full mandatory parameter set; omitting sd/ss/l manufactures a false absence):
`ajax-results.php?sa=area&searchLocation=Oshawa&latitude=43.8970929&longitude=-78.8657912&sd=0&ss=Name&l=&lang=en&dpid=1&searchTerms=<NAME>&p=0`

## ⚠ RECIPE CORRECTION — TWO NEW TRAPS IN THE 211central.ca ENDPOINT (measured, not inferred)

The recipe I was handed guards against omitting `sd`/`ss`/`l`. That guard is necessary but **not sufficient.**
Two further failure modes, each measured against a control:

### TRAP A — a MULTI-WORD `searchTerms` manufactures a FALSE ABSENCE.
`ss=Name` does not do phrase matching. A two-or-more-word term silently fails to match and the endpoint
falls through to generic results. Four paired controls, same municipality (Oshawa), same full parameter set,
only the term length varied:

| multi-word term | verdict | single-token term | verdict |
|---|---|---|---|
| `Lakeridge Health` | NOT FOUND | `Lakeridge` | **17 records**, all "Serving Durham Region" |
| `Resources for Exceptional Children` | NOT FOUND | `Exceptional` | **3 records**, "Resources for Exceptional Children and Youth - Durham Region" |
| `Infant and Child Development` | NOT FOUND | `Infant` | **found** "Durham (Region of). Health Department \| Infant and Child Development" |
| `Access OAP` | NOT FOUND | `AccessOAP` | **found** "AccessOAP \| Intake Services for Autism" |

**Every "not in the index" verdict in this file was re-run with a single distinctive token.** Any Durham
absence recorded from a multi-word query elsewhere in this wave should be treated as unverified.

### TRAP B — a bogus term does NOT return "No Resources Found"; it returns plausible fallback records.
Control: `searchTerms=ZZZQQNOTAREALNAME` returned **5 real records** (Neighbourhood Information Post,
Real Estate Council of Ontario, three ServiceOntario records) with HTTP 200 and no "No Resources Found" div.
So **the presence of results is not evidence of a match.** A verdict is only valid by checking whether the
target name appears in a returned *record name*. This is the false-PRESENCE mirror of the documented
false-absence trap, and it is the easier of the two to fall for.

