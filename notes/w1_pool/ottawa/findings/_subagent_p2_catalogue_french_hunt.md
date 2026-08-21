# Hunt record — Ottawa pass-2 sub-agent A (Angles 3 + 6)
Status: IN PROGRESS (written early per brief).
Model named on spawn: opus. Sub-agents spawned: NONE (forbidden by task).

## Log
- Read 00_finder_brief.md in full.
- Read all 396 names from ottawa_pool.csv.

## Angle 3 — ottawa.ca enumeration (NOT search)
- `https://ottawa.ca/sitemap.xml` → 301 → `https://ottawa.ca/en/sitemap.xml` = **200, 78,029 bytes, 1,906 <loc> entries. A REAL XML ENUMERATION.** Pass 1 concluded "no A-Z index" (pool O053) after `/en/a-z-services` 404'd; that conclusion was reached without trying sitemap.xml. **Client that worked: `curl --compressed` with a desktop Chrome UA.**
- `?page=2` → 404, `?page=3..6` → 200 but 0 `<loc>` (generic page). So the sitemap is ONE chunk = complete at 1,906.
- `https://ottawa.ca/fr/sitemap.xml` → 200 but 6,183 bytes / 0 `<loc>` — **no separate French sitemap.** French URLs are carried as `xhtml:link hreflang="fr"` alternates inside the EN sitemap. Measured: 1,877 of 1,906 EN URLs carry a FR alternate; 29 do not.
- `https://ottawa.ca/en/sitemap` (HTML) → **200 / 212 bytes = the Incapsula stub** (the brief's blocked-200). `https://ottawa.ca/jsonapi` → same 212-byte stub. Drupal JSONAPI is closed.
- Section histogram of the 1,906: city-hall 729 · recreation-and-parks 699 · arts-heritage-and-events 233 · living-ottawa 57 · 3-1-1 56 · planning 54 · **family-and-social-services only 23** · business 16 · parking-roads-and-travel 10 · health-and-public-safety 3.
  → **The sitemap indexes only leaf "transaction/service" nodes, not section landing pages.** So the sitemap alone UNDER-ENUMERATES the service tree; it had to be combined with a link crawl (below).
- Blocked-200 behaviour confirmed by depth, as the task warned: `curl` got a real body for `/en/family-and-social-services` (1,157 b Incapsula JS challenge) and a 212-byte stub for the 4-segment `/…/help-paying-health-services`. **Round: `https://r.jina.ai/https://ottawa.ca/…` returned the full page including the "In this section" child-nav.** All tree-walking below used the jina client.
- Built a BFS crawler (`crawl.py`) over `family-and-social-services`, `health-and-public-safety`, `living-ottawa`, `parking-roads-and-travel`, `recreation-and-parks`, `residents` via r.jina.ai, harvesting `In this section` child links — i.e. an enumeration of the nav tree, not a keyword search.

## Angle 6 — French as the primary route
- WebSearch `Réseau des services de santé en français de l'Est de l'Ontario répertoire fournisseurs Ottawa` → found **RSSFE (rssfe.on.ca)**, which publishes provider lists. `https://www.rssfe.on.ca/ressources/trouvez-des-services/` LOADED-OK 200 26,351b (plain curl, no proxy needed).
- `https://www.rssfe.on.ca/a-notre-sujet/membres-info/repertoire-des-membres-corporatifs/` LOADED-OK 200 32,010b — **a categorised Ottawa/Eastern-Ontario francophone provider list. This is the gold seam Angle 6 was aiming at.**
- WebSearch `"centre de jour" adultes "déficience intellectuelle" Ottawa services en français` → surfaced **`ottawa.cioc.ca`** record URLs with `?Ln=fr-CA`. Probed `https://ottawa.cioc.ca/` and `https://ottawa.cioc.ca/record/OCR2207?Ln=fr-CA` → **both 302 to `https://www.cioc.ca/` (the vendor homepage). The Ottawa CIOC instance is DEAD/retired**, though Google still serves its records. Recorded, not treated as a live index.
