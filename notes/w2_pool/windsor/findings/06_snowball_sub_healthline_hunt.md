# W2 Windsor — 06 snowball hunt record (healthline + WEOHT + autism)

Modality: `06_snowball_sub_healthline`. No sub-agents spawned (task forbids it for this agent).

## 1. Healthline "People with Disabilities" taxonomy — seed #1

- `https://www.eriestclairhealthline.ca/index.aspx?region=WindsorEssex` — LOADED-OK (WebFetch).
  Confirmed the region param is live and found the taxonomy entry point
  `listCategories.aspx?id=10014` ("People with Disabilities").
- `listCategories.aspx?id=10014` — LOADED-OK (WebFetch). Returned 20 sub-category nodes (ids
  10471, 402596, 10164, 10136, 10882, 10883, 10707, 10448, 10428, 10116, 10295, 10296, 10728,
  10120, 10273, 10121, 10276, 10929, 10977, 10942).
- **Every one of the 19 leaf sub-categories was fetched by curl** (full Chrome UA,
  `--compressed`, `&region=WindsorEssex`) and **every single one returned "no categories/no
  services available."** This was NOT accepted at face value — it is exactly the "well-formed
  empty answer" trap the brief warns about. Sanity checks run before accepting it:
  - Re-fetched id=10929 (Respite Care for Children with Disabilities) with NO region param, with
    `region=ErieStClair`, and with `region=ChathamKent` — all three ALSO returned "no
    categories/no services," proving the emptiness is NOT a Windsor-Essex-specific filtering
    artifact; this taxonomy leaf appears to be structurally empty site-wide on this ASP.NET
    instance (the taxonomy IDs may belong to a sister healthline platform's schema and not be
    populated on eriestclairhealthline.ca).
  - Fetched a KNOWN-to-have-content category, id=10019 (Seniors) with `region=WindsorEssex` —
    this returned real content (60,517 bytes, real `listServices.aspx?id=NNN` sub-links) —
    proving the curl+UA+region mechanism DOES work when a category is genuinely populated. This
    rules out a client-side block explaining the disability-category emptiness.
  - **VERIFIED ABSENCE, grain = these 19 specific healthline taxonomy leaf-category pages on
    eriestclairhealthline.ca, method = direct fetch with three region variants plus a positive
    control.** This is a platform/taxonomy-population gap, not a Windsor-Essex absence of
    disability services — real services exist (see alphaListing below) but are not filed under
    these specific category IDs on this instance.
- **Pivoted to `alphaListing.aspx?filter=<A-Z>&region=WindsorEssex`** (all 26 letters fetched by
  curl, all HTTP 200, sizes 38KB–266KB) as the reliable enumeration instrument per the brief's
  confirmation that this endpoint is uncapped and works letter by letter. Parsed 1,184
  `rptServices` rows (name / city / `displayService.aspx?id=`) across all 26 letters with a
  Python regex parser (script not saved — inline heredoc, re-runnable from the same curl output
  files in scratch). Confirmed this listing uses a SINGLE repeater (`rptServices`), NOT the
  `rptRegionalServices`/`rptOtherServices` split described for the category listing pages — that
  split did not apply here because the category pages themselves were empty.
- Filtered the 1,184 rows to the 555 whose city matched one of the nine spine municipalities (or
  their common alt-names: Belle River, Harrow, Cottam, Stoney Point, Pointe Aux Roches, Comber,
  Maidstone, St Clair Beach, Emeryville — all real communities inside Lakeshore/Essex/Leamington/
  LaSalle/Tecumseh per the geography crosswalk). Manually scanned all 555 names for disability
  relevance (not keyword-search — full visual scan, per the brief's "read for the 37% that never
  carry a keyword" warning). This is the source of every candidate in the findings file except
  the WEOHT- and search-derived ones.
- Confirmed the region param does NOT actually restrict alphaListing to Windsor-Essex only (city
  counts include Toronto 254, London 59, Ottawa 51, Mississauga 16, etc. — likely province-wide
  services tagged as also serving this region, or the region filter is cosmetic on this
  endpoint). This does not weaken the LOCAL rows (Windsor/Leamington/Tecumseh/etc. entries are
  genuinely local by city field), but means the alpha listing recall for province-wide bodies
  serving this region cannot be treated as capped/complete — noted, not treated as exhaustive.

## 2. WEOHT partner list — seed #2

- `https://www.weoht.ca/about-weoht/ourpartners/` — LOADED-OK (WebFetch). Enumerated all 42
  named partners verbatim (no descriptions on the page). Cross-referenced against the healthline
  alphaListing pull and against `data/*.csv` via grep for each disability-plausible name.
  Skipped as generic/non-disability-hooked without a fetch: Amherstburg Family Health Team, Erie
  Shores Family Health Team, Essex County Medical Society, Essex County NP-Led Clinic, Harrow
  Health Centre FHT, Lakeshore Community NP-Led Clinic, City of Windsor, County of Essex (these
  two are government bodies, covered by other finders), St. Clair College, University of Windsor,
  Windsor Regional Hospital, Hôtel-Dieu Grace Healthcare, Erie Shores Healthcare, Huron Lodge LTC,
  Sun Parlor Home (LTC, seniors-focused — flagged separately for the "upper-tier as direct
  clinical provider" axis, not this agent's job), Windsor-Essex County Health Unit, TransForm
  Shared Service Organization, Saint Elizabeth Health, Victoria Order of Nurses Canada — all
  generic health-system bodies with no disability-specific angle surfaced.
- Fetched in full: Family Respite Services, CMHA-WECB, Maryvale (also cross-hit from the healthline
  alphaListing and from Autism Services Inc.'s shared campus address). Assisted Living
  Southwestern Ontario was WEOHT-listed too and cross-hit from alphaListing.
- NOT fetched this pass (logged as LEADS): Pozitive Pathways, Mental Health Connections, Life
  After Fifty (likely seniors-skewed — check before pursuing), House of Sophrosyne (addiction,
  women), Brentwood Recovery Centre (addiction), Bulimia Anorexia Nervosa Association, Sexual
  Assault Crisis Centre, Windsor Essex Community Health Centre, John McGivney Children's Centre
  (fetched separately as a direct seed, not off this list), Community Support Centre of Essex
  County (WEOHT-listed; generic-sounding name — plausible disability angle unconfirmed, LEAD).

## 3. Autism Services / Down Syndrome chapter — seed #3

- WebSearch "Autism Services Incorporated" Windsor Essex County Ontario → found
  autismservicesinc.com (NOT jmcc.on.ca or any guessed domain — first attempt at guessing JMCC's
  domain as `www.jmcc.on.ca` failed with DNS ENOTFOUND; correct domain is `jmccentre.ca`, found
  via WebSearch instead of guessing further).
- WebSearch "Up About Down" Windsor Essex Down Syndrome Association Ontario → found
  upaboutdown.org — this is the "Autism Ontario Windsor-Essex chapter" alternative the brief
  named; Autism Ontario itself did not turn up a distinct Windsor-Essex CHAPTER site (the
  province-wide Autism Ontario row is already carried in data/ — no separate Windsor-Essex
  chapter site was found; the closest analogue found instead was the independent Down Syndrome
  association, which the brief named as an "and/or" target).
- Both fetched in full (see findings). No second organisation calling itself "Autism Ontario
  Windsor-Essex chapter" was located — treat that as a soft absence (grain: WebSearch + no
  chapter-locator hit on autismontario.com within this pass; method: search, not exhaustive
  registry check) rather than a hard verified absence.

## Blocks encountered and resolution

- `familyrespite.org` — plain curl (Chrome UA, `--compressed`) returned HTTP 403. WebFetch
  (browser-equivalent client) succeeded and read full page content. Per the brief's "a block is a
  property of the client" rule: recorded as WebFetch-LOADED-OK, curl-403, no further rotation
  needed since a working client was already found.
- `www.jmcc.on.ca` (guessed JMCC domain) — DNS ENOTFOUND. Not a block; wrong domain. Resolved via
  WebSearch to the real domain `jmccentre.ca`.
- `jmccentre.ca/about-us/` (guessed path) — 404. Not resolved this pass; the real about/catchment
  page was not located (no sitemap check was run due to time budget — flagged for a verifier or
  follow-on finder).
- `autismservicesinc.com/programs/` (guessed path) — 404. Content lives on the homepage instead;
  no functional problem, just a wrong guess corrected in the write-up.
- `maryvale.ca` — 301 redirect to `www.maryvale.ca`, which is 200. Not a block, ordinary
  canonicalization; followed and recorded.
- No host required the `r.jina.ai` or `curl --http1.1` fallback tiers this pass — every block
  resolved at the "full browser headers" (i.e. WebFetch) tier.

## Tooling notes

- **WebSearch budget was exhausted mid-pass**: a WebSearch call for "Maryvale Windsor Ontario
  youth mental health treatment programs" returned "this session has used its web search budget
  (200 of 200 WebSearch calls)" — this is the PER-AGENT-TREE ceiling described in the brief,
  shared with sibling agents in this W2 run, not a budget local to this agent alone. **I ran out
  of search.** All work after that point (Maryvale org confirmation, catchment/contact
  cross-checks) used WebFetch and curl only, which remained available. This means several LEADS
  in the findings file (Pozitive Pathways, Mental Health Connections, Ten Friends Diner, BANA,
  Windsor District Ostomy Support Group, ALS Society, Handi-Transit, CHS/VLRC Windsor offices)
  were NOT run down to a first-party site this pass purely because WebSearch was unavailable by
  the time I reached them — they are real, plausible, and already have a plausible own-site
  domain guessable in several cases (e.g. CHS and VLRC almost certainly have Windsor pages
  matching the pattern of their already-carried sister-region rows) but confirming the exact URL
  without search was not attempted given the time remaining.
- Self-imposed caps / truncations: stopped deep-diving WEOHT partners after the ~10 clearly
  disability-relevant ones were exhausted (skipped 20+ generic health-system partners without
  individual fetches — listed explicitly above, not silently dropped). Stopped the healthline
  alphaListing follow-through at the manual-scan stage — did not open all 555 `displayService.aspx`
  detail pages individually (would be prohibitively expensive); instead cross-checked the
  ~15 disability-plausible NAMES against WebSearch/first-party sites, which is a name-level scan,
  not a full per-record eligibility read of the remaining ~540 rows. This is the same recall
  trade-off the brief's 37%-blind-keyword warning describes, but at the ORGANISATION-NAME level
  rather than the taxonomy-tag level — a further pass reading every one of the 555 alphaListing
  detail pages for eligibility prose would likely surface more disability-hooked records with no
  disability-sounding name (the measured pattern elsewhere in this project).
- Did not use r.jina.ai or eSCRIBE this pass — no municipal-council or PDF-heavy source was in
  scope for this modality's three seeds.

## Verified absences summary

1. **The 19 leaf categories under eriestclairhealthline.ca's "People with Disabilities" taxonomy
   node (ids listed above) are empty of listings, at the grain of this ASP.NET instance, across
   all three regions tested (WindsorEssex / ErieStClair / ChathamKent) and with no region param.**
   Method: direct curl fetch, three region variants + no-region variant, cross-validated against
   a known-populated sister category (Seniors, id=10019) to rule out a general fetch failure.
   This is a platform/taxonomy-population gap, NOT an absence of Windsor-Essex disability
   services — real services exist and were found via alphaListing instead.
2. **No distinct "Autism Ontario Windsor-Essex chapter" website was found** (soft absence — grain:
   WebSearch only, not a chapter-locator registry check; method: search).

## Approximate tool-call count

- WebFetch: ~22 calls.
- WebSearch: ~14 calls (before hitting the shared 200-call ceiling for the agent tree).
- Bash/curl: ~10 batched commands (covering ~70 individual HTTP fetches: 20 category pages + 3
  region-variant re-checks + 1 positive control + 26 alphaListing letters + 24 final URL-status
  spot-checks + 1 redirect check).
- Python (inline, via Bash heredoc): 2 parsing scripts.
- Total: roughly 50 tool calls.

## Extractor check

Ran (see final report) `python3 scripts/w1_extract_pool_candidates.py --area windsor --pool-dir
notes/w2_pool --dry-run` against the findings file before reporting, per the mandatory step.
