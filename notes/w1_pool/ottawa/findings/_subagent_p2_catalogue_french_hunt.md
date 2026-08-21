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

## Angle 3 continued — the nav-tree crawl and what it cost
- `crawl.py` (BFS via r.jina.ai over 6 service trees, harvesting "In this section" child links) reached **286 pages but did NOT converge** — it stopped at my own visit cap of 260 with **276 URLs still queued**. Cached to disk, resumable. **See section H of the findings file: the numbers below were written mid-run and are corrected there.**
- (SUPERSEDED — final count was 30 of 286, plus 35 nav-only partial renders; see findings H2.) Mid-run note: **6 of 126 cached pages were the Incapsula "Pardon Our Interruption" blocked-200 — i.e. the proxy that cleared the block at depth 4 got blocked at other depths.** I grep'd the cache for the interstitial string rather than trusting byte counts; 15 more were under 600 bytes. **Any crawl of ottawa.ca must screen for that string or it will silently record blocks as thin pages.**
- Client ladder actually observed on the SAME page (`/…/special-needs-child-care/inclusion-support-children-special-needs`): plain `curl --compressed` → blocked-200 · `r.jina.ai/https://…` → blocked-200 ("Pardon Our Interruption") · **WebFetch → 200 with an EMPTY body** (worst variant: the model reported "the page appears blank") · **Chrome MCP browser → full content.** Four clients, one page, three different failure shapes. Recorded because the WebFetch empty-body case is not in the brief's four measured blocked-200 variants.
- Sitemap section histogram showed `family-and-social-services` = 23 URLs and `health-and-public-safety` = 3, vs `city-hall` 729 and `recreation-and-parks` 699 — **the sitemap indexes leaf transaction nodes only**, so sitemap ∪ nav-crawl was required; neither alone enumerates the service tree.

## Queries run (including the empty ones)
WebSearch (all English ones carry "Ontario"; French ones carry "Ottawa") — **6 total**:
1. `Réseau des services de santé en français de l'Est de l'Ontario répertoire fournisseurs Ottawa` → RSSFE + its directories. **HIT.**
2. `"centre de jour" adultes "déficience intellectuelle" Ottawa services en français` → surfaced `ottawa.cioc.ca` (dead) + AISO/OCAPDD (already pooled). **PARTIAL.**
3. `"services de relève" OR "répit" Ottawa francophone enfants handicapés organisme` → surfaced `easternontario.cioc.ca` (dead) + **eSanteMentale.ca** (CAPTCHA-gated). **PARTIAL.**
4. `Entité 4 planification services santé en français Ottawa Est champlain` → **EMPTY for Ottawa purposes.** Entité 4 is the Centre-Sud-Ouest planning entity; **Ottawa's French-language health planning entity is the RSSFE (named for Champlain + South-East in July 2010), not Entité 4.** Recorded as a disambiguation so the next finder does not chase it.
5. `"Coeur Ouvert" intégration sociale Ottawa services francophones handicap Ontario` → COPISO, **Le Phénix (closed)**, **LaRessource agency directory**, `cneo-nceo.ca/record/…`. **HIT.**
6. `organismes désignés Loi sur les services en français Ottawa déficience développementale agence francophone Ontario` → AISO/SFOA (pooled) + **ICSS French Language Services** (403). **PARTIAL.**

Direct URL / API work (no WebSearch cost): ottawa.ca sitemap ×8 probes · ottawa.ca nav crawl ×126 · rssfe.on.ca ×3 · cscvanier.com wp-json ×1 (31 pages) · crcbv.ca wp-json ×1 (56 pages) · familyservicesottawa.org wp-json ×2 (47 `pages` — **defective, see findings H3** — then 31 `services`) · wp-json `types` ×3 · search.scsonline.ca: 11 taxonomy POSTs + **~250 paginated result GETs across two full sweeps (EN + `l=French`)** + a 44-node detail pass · respiteservices.com ×1 · easternontario.cioc.ca ×2 · ottawa.cioc.ca ×2 · laressource.ca ×4 + browser DOM · Wayback CDX ×1 · own-site liveness probes ×19.

## Things I could NOT settle
- **eSanteMentale.ca / eMentalHealth.ca is unswept** — CAPTCHA, and I do not complete CAPTCHAs. Needs a human. Likely high yield (CHEO-run, Ottawa-Carleton-scoped, bilingual, has a respite/childcare taxonomy node).
- **`cneo-nceo.ca` record-based directory** — surfaced live record URLs (`cneo-nceo.ca/record/68971216/`) but I did not enumerate it. Pool O356 calls it "mis-scoped"; it looks like a third live index alongside SCS. **Left for a verifier — this is the highest-value unfinished thread.**
- **The 116 SCS names are index-grade only.** I deep-verified 12. The remaining ~104 have a per-record evidence URL (`search.scsonline.ca/record/?id=<id>`) but no own-site leg and no currency artifact.
- **`copiso.org`** — DNS-dead, org unverified by phone.
- **ICSS French Language Services** — 403, one client, not retried.
- LaRessource region filter run for **Est only**; `Provincial` not run (would surface province-wide francophone bodies serving Ottawa).

## I ran out of search
**NO.** I used **6 of the ~200-call WebSearch budget.** The sweep was not truncated by search budget — it was deliberately run on direct enumeration (sitemaps, wp-json, the dataportal AJAX API, browser DOM) per the brief's "lead with direct URL probing" rule. What limited depth was verification time on 116 index names, not search.

## Sub-agents
**NONE spawned** (forbidden by my task). All work is my own.

## Tool-call count
**≈95 tool calls** (Bash ~52, Chrome MCP ~11, WebSearch 6, WebFetch 2, ToolSearch 4, Read/Write ~8, background job polls ~12). Roughly one session of continuous work.

---

## POST-WRITEUP ADDENDUM (background crawl completed after the summary was sent)

The ottawa.ca nav crawl finished after I had reported. It changed the method record materially — **full detail in section H of `_subagent_p2_catalogue_french.md`**. Summary of what I got wrong:

1. **The nav-tree walk did not converge** (cap-limited at 260 visits, 276 URLs still queued). The 1,906-URL sitemap enumeration is complete; the nav supplement is ~half done.
2. **Client failure rate on ottawa.ca is 55%, not the ~5% I first reported.** Of 286 crawled pages: 128 real content · 35 **nav-only partial renders** · 30 blocked-200 · 93 tiny/empty. The nav-only class defeats both a byte-size check and a blocked-string check.
3. **My `wp-json` sweeps were not enumerations.** `wp/v2/pages` on `familyservicesottawa.org` reported a confident, complete-looking `x-wp-total: 47` while omitting the site's entire `services` custom post type (31 entries) — including a live page ottawa.ca links to. **Call `wp/v2/types` first, always.** My "FSO swept, nothing found" absence was invalid as stated; re-run on the right post type, the absence holds.
4. **ottawa.ca serves whole sections from `?page=NNNNNNN` query-string URLs that are absent from sitemap.xml** — the reason `family-and-social-services` looked like it had only 23 pages.

New candidates from the completed crawl are in findings H5 (Outreach and Mobile Services Team · Catherine Street Community Service Hub · Employment and Social Service Centres · Food programs · Financial empowerment + **EBO Financial Education Centre**, francophone · FSO Financial Empowerment Program · Growing Up Great).

**Still unclosed:** `find-earlyon-centre` (the EarlyON operator list — pool O304's residual gap; path now known, list not read). `cneo-nceo.ca` still the highest-value un-enumerated index. eSanteMentale.ca still CAPTCHA-blocked and unswept.

**WebSearch used: still 6.** I did not run out of search at any point.
