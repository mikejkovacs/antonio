# Waterloo — 04_provlocal HUNT RECORD

Modality: **provincial/federal programme → its LOCAL DELIVERY AGENT.** Run 2026-08-21. Model: Opus.
Findings file: `04_provlocal.md`. Sub-agent files: `04_provlocal_subA_adp_odsp.md`, `04_provlocal_subB_children.md`.

## Repo pre-checks (done FIRST, per the timestamp rule)
- `git log --oneline -3 -- data/local_resources.csv` → head **268670f**. Every negative claim below is against that state.
- Dumped `loc_cwsds_passport`, `loc_dsocwr`, `loc_employnext` in full. All three confirmed present; all three omit
  every Waterloo municipality from `serves_municipalities`.
- `grep -ic` sweep over `data/local_resources.csv data/programs.csv` for 26 candidate names. Results:
  March of Dimes **13** (all non-Waterloo; employment row is Hamilton-scoped) · legal clinic 9 (none Waterloo) ·
  AccessOAP 8 · Extend-A-Family 3 (Hamilton + Toronto, different corporations) · Christian Horizons 2 ·
  Sunbeam 2 (both inside `loc_dsocwr` notes) · Community Networks of Specialized Care 2 (Central East only) ·
  **0** for: Agilec, Working Centre, Starling, YMCA of Three Rivers, Cambridge Career, Reception House,
  KidsAbility, KW Habilitation, Community Living Cambridge, Elmira, Parents for Community Living,
  Bridges to Belonging, Waterloo Region Community Legal, Lutherwood, Porchlight, Kiwanis Transit,
  Community Support Connections, Carizon, Family Compass.
- **Catchment checked, not just presence** — which is how EDIT 4 (`loc_karis`) was found: it was a "hit", but its
  filter omits Waterloo while its region prose names Waterloo-Wellington.

## Registers ENUMERATED (never grepped for the area name)
| register | how | size | Waterloo slice |
|---|---|---|---|
| **EmployNext KWB service providers** | Locatoraid Pro AJAX controller `admin-ajax.php?action=hc2_ajax&hcs=locatoraid&hca=search` with an EMPTY query → full unpaginated JSON | **36 sites** | **12** |
| **OASIS member agencies** | custom post type discovered via `wp-json/wp/v2/types` → `wp-json/wp/v2/agency?per_page=100&page=1|2`, `x-wp-total: 195` | **195 agencies** | **6** (+Karis, HQ'd here) |
| **CNSC network regions** | rendered page, all eight accountability agencies read | **8 regions** | Central West = CWSDS |
| **MCCSS regional offices** | rendered ontario.ca page, all five regions read | **5 regions** | Central = Waterloo |
| **respiteservices.com host sites** | rendered notice, full list read | **16 communities** | **0 — Waterloo absent** |
| **CWSDS live pages** | `wp-json/wp/v2/pages?per_page=100` | 17 pages | — |
| **DSOCWR live pages** | `wp-json/wp/v2/pages?per_page=100` | 16 pages | — |
| **SDRC live pages** | `wp-json/wp/v2/pages?per_page=100` | 54 pages | — |
| **WRCLS live pages** | `wp-json/wp/v2/pages?per_page=100` | 36 pages | — |
| ADP vendor CSVs (sub-agent A) | data.ontario.ca CKAN | 13 CSVs / 4,908 rows | 203 rows |

## Every source / query run, including the empty ones
**CWSDS** — `cwsds.ca/sitemap.xml` **301, zero bytes** · `sitemap_index.xml` **404** (Avada 404 body read) ·
`wp-json/wp/v2/pages` **200, 17 pages** ✅ · `/contact-us/`, `/program-and-services/`, `/how-to-access-services/`,
`/service-disruption/` all **200 with real prose** ✅ · `http://cwsds.ca/our-services/central-west-passport-program/`
**404** (the path Phase A cited AND the path the government registry links to) ·
`http://cwsds.ca/en/home/` **404** (the path community-networks.ca links to).

**Passport registry** — `r.jina.ai/https://passportfunding.ca/agencies/dso-central-western-ontario` **200, 8,187 b** ✅.

**DSOCWR** — `www.dsocwr.ca/sitemap.xml` **301, zero bytes** · `wp-json/wp/v2/pages` **200, 16 pages** ✅ but
`content.rendered` came back as **raw Divi shortcodes** (measured `wp-json` trap #1) → refetched rendered HTML ·
`/our-community-offices/` **200, 35,805 b** ✅ · `/dso-central-west-region-year-in-review-2025-2026/` **200, 31,940 b** ✅ ·
`wp-content/uploads/2026/06/DSOCWR-Year-in-Review-2025-2026.pdf` **200, 3,409,144 b, 9 pages, pypdf-extracted** ✅.

**EmployNext** — `employnext.ca/sitemap.xml` **301, zero bytes** · `sitemap_index.xml` **200** ·
`employnext.ca/about-us/` **404** · `employnext.ca/service-providers/` **404** · `employnext.ca/` **200** (region
selector; the four subdomains were read off its `href`s, **not guessed**) · `kwb.employnext.ca/sitemap_index.xml`
**200** → `page-sitemap.xml` **200, 12 unique paths** · `kwb.employnext.ca/about-us/` **200, 36,284 b** ✅ ·
`/service-providers/` **200, 37,741 b** but the provider list is **JS-only** (mustache template in the HTML).
Endpoint hunt: `?hcs=locatoraid&hca=search/radius:.../search/Kitchener` → **200 but a 110-byte redirect stub** ·
`admin-ajax.php…&hca=search/search/Kitchener` → **500 "Can't locate class for 'search/search/kitchener/controller'"** ·
`hca=search/search/` → **500** · `hca=locations` → **302** · **`hca=search` → 200, full JSON, 36 records** ✅.

**Respite** — `respiteservices.com/` **301** → `/index.html` **200, 5,357 b** ✅ ·
`dig www.supportyourway.ca` → **74.208.236.157 (resolves — the brief's "DNS-dead" is wrong)** ·
`https://www.supportyourway.ca/...` **curl exit 28 / code 000 (HTTPS times out)** ·
**`http://www.supportyourway.ca/Waterloo/` 200, 5,357 b, MD5 identical to respiteservices.com** ✅ ·
`r.jina.ai/https://www.supportyourway.ca/...` **403 Cloudflare "Just a moment..."** — *the proxy* was challenged,
not the origin (client property, recorded as such) · `http://www.dscwr.com/` and `/respite-coordination-2/`
**timeout, code 000** · `r.jina.ai/http://www.dscwr.com/...` **403** (and note `r.jina.ai` + inner `http://` is the
documented 422 pattern; here it 403'd at the proxy first) · Wayback CDX `url=dscwr.com` → **200s to 2022-01-26, then
nothing** → successor found live, not a dissolution.

**SDRC** — `wp-json/wp/v2/pages` **200, 54 pages** ✅; `content.rendered` again **raw Divi shortcodes**
(trap #2) → rendered HTML used · `/respite-coordination/` **200, 33,414 b** ✅ ·
`/applying-for-services-supports-for-children-and-youth/` **200, 35,844 b** ✅ ·
`/applying-for-services-supports-for-adults/` **200, 32,182 b** ✅ · `/service-coordination/` **200, 33,266 b** ✅ ·
`/locations/` — **200 but the body is a placeholder containing the literal word "CONTENTS"**. Empty page, recorded.
· `/resource-guides/` **200, 34,360 b** but external links are only Sunbeam/OASIS/OADD/OHA/Brightside — no
Waterloo partner-agency link list, so it was NOT a usable seed source. Empty result, recorded.

**SSAH / MCCSS** — `ontario.ca/page/special-services-home` **200, 38,464 b** ✅ ·
`r.jina.ai/https://…/special-services-home` **429 (rate-limited)** — plain `curl` succeeded instead ·
`ontario.ca/page/ministry-children-community-and-social-services-regional-offices` **404** (dead word order) ·
`ontario.ca/page/regional-offices-ministry-children-community-and-social-services` **200, 30,204 b** ✅.

**CNSC** — `community-networks.ca/` **301 → www, 200, 53,583 b** ✅ · `/network-regions/` **200, 51,042 b** ✅ ·
`/cnsco-contact` **200, 51,586 b** but lists only **3 contacts province-wide and none for Central West** — an empty
result that is itself the finding · `cnsc-rsse.ca` **code 000** (guessed domain, discarded — never recorded as a source).

**WRCLS** — `wp-json/wp/v2/pages` **200, 36 pages** ✅ (this host renders content properly — no shortcode trap) ·
`/rural-mobile-legal-clinics/` **200, 21,257 b** ✅ · `/ontario-works-odsp/`, `/cpp-disability/`, `/contact-us/` ✅.

**OASIS** — `/members-membership/` **200, 26,023 b** · `/member-agencies/` **200, 25,004 b** but **only letters A–B
render server-side**; a name-grep of that HTML for Sunbeam / KW Habilitation / Waterloo / Elmira / Cambridge /
Extend-A-Family returned **0 hits each** — *a place-name grep of this register would have produced a false absence,
exactly the failure the brief names.* Enumeration via the `agency` CPT found **all six**. Agency detail pages carry
**no external website link** — empty result, recorded.

**Community Living Ontario** — `communitylivingontario.ca/en/sitemap.xml` **404** · `wp-json/wp/v2/pages` returned
**non-JSON** (parse failure). Abandoned; OASIS carried the register instead. Empty, recorded.

**Sunbeam** — `www.sunbeamcommunity.ca/` **200, 18,422 b** ✅.

## Blocks, traps and how they were handled
1. **`wp-json` returning raw Divi shortcodes — TWICE** (dsocwr.ca, sdrc.ca). A 200 with a large body that is not
   readable prose. Fixed by fetching the rendered HTML with a browser UA. The REST route was still worth it: it gave
   the complete page inventory and `modified` dates for free.
2. **JS-only provider list** (EmployNext). Beaten by identifying the plugin from its asset paths and calling its own
   controller. Two 500s and a 302 along the way, all recorded above.
3. **Body-not-status, three times:** `cwsds.ca/en/home/` and `cwsds.ca/our-services/central-west-passport-program/`
   both 404 with full-looking 14 KB HTML; `sdrc.ca/locations/` 200s with the placeholder word "CONTENTS".
4. **Stale search-index title.** `supportyourway.ca/Waterloo/` is indexed as "Respite Options in Waterloo Region";
   its live body is the generic province-wide notice with **no occurrence of "Waterloo"**. Caught by reading it.
5. **Client-side block mistaken for host death.** `supportyourway.ca` HTTPS times out; HTTP serves fine. Varying the
   client resolved it. **The brief's "DNS-dead" claim is refuted** — `dig` returns an A record.
6. **`r.jina.ai` 429 and 403.** The proxy itself was rate-limited on ontario.ca and Cloudflare-challenged on
   supportyourway/dscwr. Plain `curl --compressed` with a browser UA succeeded where the proxy failed — the reverse
   of the usual direction, and worth remembering.
7. **A guessed domain, discarded:** `cnsc-rsse.ca` failed to connect and was **not** recorded as anything. The real
   CNSC host came from the DSO/CWSDS surface.
8. **UK-namesake hazard:** all 2 of my WebSearch queries carried "Ontario" plus a Waterloo-Region qualifier.

## Verified absences — grain, method, source
1. **Waterloo Region is not a respiteservices.com host community.** *Grain:* the wind-down notice's own contact list
   of host sites "involved this past year". *Method:* full enumeration of the rendered list (16 communities), on two
   byte-identical hosts. *Caveat stated:* scoped to the last year; does not prove Waterloo was never on the platform.
2. **Zero Employment Ontario provider sites in Woolwich, Wellesley, Wilmot and North Dumfries.** *Grain:* the
   EmployNext KWB service-provider register. *Method:* 36-record enumeration of the register's own data endpoint.
3. **No local delivery agent for SSAH or ACSD in Waterloo Region.** *Grain:* MCCSS's five-region office structure.
   *Method:* full enumeration of ontario.ca's regional-offices page (all five regions read), plus the independent
   negative that CWSDS scopes its own SSAH transfer-payment role to Halton. Waterloo → **Central region, Mississauga**.
4. **No Waterloo-specific direct phone line on DSO Central West's own surface.** *Grain:* dsocwr.ca's own offices
   page. *Method:* all three office blocks read; each publishes the same toll-free and differs only by fax.
   *Not asserted as "no local number exists"* — SDRC publishes 519-894-1153 for the same body.
5. **No Central West contact in the provincial CNSC directory.** *Grain:* community-networks.ca `/cnsco-contact`.
   *Method:* full page read; 3 contacts province-wide, none for Central West.
6. **No scheduled WRCLS mobile legal clinic sessions in North Dumfries.** *Grain:* WRCLS's own rural-clinic page.
   *Method:* first-party published statement — "We do not have any scheduled upcoming sessions in North Dumfries" —
   the strongest kind of absence, not a fetch failure.

## Things I could NOT settle
1. **WRCLS mobile-clinic schedules for Woolwich, Wilmot and Wellesley.** Wilmot and Wellesley schedules exist but are
   published **only as PNG posters** (`/uploads/2026/01/Wilmot-FRC-Mobile-Legal-Clinic-Poster…png`,
   `/uploads/2026/01/Wellesley-2026…png`) — dates/venues not machine-readable. **Woolwich's tab has no content in the
   HTML at all.** Not resolvable without OCR or a phone call to (519) 743-0254.
2. **Which Passport extension is right — registry x222 or CWSDS's own Ext. 422.** Both are live first-party
   publications and they disagree. Needs a phone call.
3. **Whether 519-894-1153 is DSO Central West's Waterloo line as DSO would state it.** SDRC publishes it; DSO does
   not publish it anywhere I could read. Exchange matches DSO's Waterloo fax, which is corroboration, not proof.
4. **Why the EmployNext catchment omits Kitchener, Waterloo and Barrie.** Publishing error is the likely reading
   (eight of its own provider sites are in Kitchener/Waterloo) but nothing on the site says so.
5. **Whether any Waterloo MCCSS transfer-payment agency sits outside OASIS membership.** OASIS is a voluntary
   association; there is no published TPA register to check it against. The six-agency set is a **seed set**.
6. **Zero adult respite resources declared to DSO in Waterloo (713 requests).** Reported first-party by DSOCWR, but
   whether that means "no agency declared capacity" or a reporting artifact is not something the PDF settles.

## Sub-agents — 2, one level deep, model named explicitly on both
**Sub-agent A — "ADP vendors + ODSP offices Waterloo" — model: OPUS (named on the spawn).**
- *Asked:* enumerate all 13 ADP vendor CSVs from data.ontario.ca CKAN, filter locally to the seven municipalities
  plus settlement/historic names (Galt/Preston/Hespeler included), name the ZERO municipalities per device class,
  record each dataset's refresh date, make a bounded attempt at ADP **authorizers**, and find the ODSP local
  office(s). Given the enumerate-don't-grep rule, the body-not-status rule, the vary-the-client rule, the
  append-Ontario rule, the grep-the-repo-and-check-the-catchment rule, a 20-call WebSearch cap, and a mandatory
  write-early instruction with a named output path.
- *Returned:* **13 CSVs / 4,908 rows enumerated → 203 Waterloo rows**, all resources `last_modified` 2026-03-25.
  **Wellesley Township has ZERO ADP vendors in all 13 classes**; North Dumfries 2/13, Wilmot 3/13, Woolwich 3/13,
  Cambridge 8/13, Waterloo 8/13, Kitchener 12/13; region-wide zero for myoelectric limb prostheses. Both **ODSP
  offices exact** — Kitchener Waterloo Local Office, 715 Fischer Hallman Rd. Unit 301, N2E 4E9, (519) 886-4700 /
  1-800-441-9820, ODSP.Kitchener@ontario.ca; Cambridge Local Office, 73 Water St. N. 4th Fl Suite 400, N1R 7L6,
  (519) 623-1230 / 1-888-214-0738, ODSP.Cambridge@ontario.ca — read out of the ministry locator's own AJAX backend
  across 43 place queries, with two unresolved routing anomalies (Wallenstein → ODSP **Guelph**; Ayr returns
  **both** offices). Answered the authorizer question rather than blanking it: only communication aids publishes
  authorizers; for the other 12 classes ontario.ca says to email adp@ontario.ca for a per-area list.
  **13/13 entities grepped, zero already carried.** File: `04_provlocal_subA_adp_odsp.md`, 698 lines, written on
  tool call 1 and re-saved 5×. **45 tool calls. Did not run out of search — 3 of 20 WebSearch used.**
- *Cross-check:* its ODSP Cambridge address, **73 Water St. N. Suite 400, N1R 7L6**, is the same building Phase A
  identified as an **Ontario Health atHome** office (Suite 501). Two provincial systems, one Cambridge address.

**Sub-agent B — "Waterloo children's services + OAP" — model: OPUS (named on the spawn).**
- *Asked:* the children's/youth cluster — OAP (AccessOAP + local core-clinical and foundational providers), Infant
  and Child Development, Preschool Speech and Language, the coordinated-access door, whether a SmartStart Hub
  exists, KidsAbility's catchment **in its own words** plus all sites and which serves the townships, and who
  processes SSAH here. Same hard rules, 25-call WebSearch cap, mandatory write-early to a named path.
- *Returned:* **8 entities, ~10 proposed rows, 4 catchment EDITs, 7 verified absences.** Headline finds:
  **ICDP Waterloo is KW HABILITATION, not KidsAbility** (99 Ottawa St S, Kitchener, 519-744-6307 ext 1204,
  icdp@kwhab.ca) and it is the **only body in the cluster that names the rural townships** in its catchment;
  **KidsAbility PAUSED ABA after 2026-01-01** while `/rural-autism-services/` still advertises it — a page that
  would be scraped as live; **KidsAbility IS the SmartStart Hub**, confirmed against the MCCSS table.
  **It independently reached the same SSAH answer I did — MCCSS *Central* region, Mississauga, 1-877-832-2818 —
  from a different route**, and flagged that the brief's "Central West" framing is DSO's grain, not MCCSS's.
  It **declined to bypass `oapproviderlist.ca`'s explicit `User-agent: ClaudeBot / Disallow: /`** and said so rather
  than varying the client — correct call, and the private-OAP-provider enumeration is left open because of it.
  File: `04_provlocal_subB_children.md`, 566 lines. **48 tool calls. Did not run out of search — 2 of 25 used.**
  It committed its own named path only (commit `2ab576a`) — verified with `git status`, no stray files.

## Tool-call count and runtime
- **Mine: ~48 tool calls** (2 Read, ~42 Bash batches each carrying 1–6 HTTP requests or a local parse, 2 WebSearch,
  1 ToolSearch, plus file writes). Roughly 120 HTTP requests inside those batches.
- **Tree total: ~141 tool calls** (48 mine + 45 sub-agent A + 48 sub-agent B).

## Did I run out of search?
**NO.** I used **2** WebSearch calls of the shared ~200 agent-tree budget (respite host agencies; the community legal
clinic). Sub-agent A used 3, sub-agent B used 2 — **7 across the whole tree**. Everything else came from direct URL
probing, sitemap and `wp-json` enumeration, two registry AJAX/REST endpoints, one PDF extracted locally, DNS lookups
and the Wayback CDX API. **The sweep converged; it was not truncated.**
