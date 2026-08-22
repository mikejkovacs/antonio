# Waterloo Region — PASS 2 thin axes — HUNT RECORD

STATUS: IN PROGRESS (2026-08-21). Model: claude-opus-5. Sub-agents: none.
Re-saved as findings land.

## Method note before anything else
211 was NOT used for discovery (owner decision, 2026-08-21). Where a pass-1 file recorded a
211/healthline record on one of my axes I treated it strictly as a POINTER and re-confirmed
first-party on the organisation's own site before writing a block. Recall loss is stated per
axis below rather than absorbed.

## ⭐ FIRST FINDING OF THE PASS — a parser defect, not a coverage gap
`09_axes_gapclose_subA.md` (home-delivered meals) and `09_axes_gapclose_subB.md` (food security)
are BOTH written with `## ` headings, several with a numeric prefix
(`## ⭐⭐ 1. Community Support Connections — Meals on Wheels`).
`scripts/w1_extract_pool_candidates.py` line ~`re.split(r'^#{3,4}\s+', text, flags=re.M)` matches
`###` and `####` only. **Neither file contributes a single row.** Verified:
`grep -c '^### ' 09_axes_gapclose_subA.md` → 0, `09_axes_gapclose_subB.md` → 0, and neither
"Community Support Connections" nor "Food Bank of Waterloo Region" appears in
`waterloo_pool_v2.csv` (135 rows, enumerated).
⚑ Two of my nine "thin" axes were therefore BLIND SPOTS OF THE REGISTER, not of the sweep.
That distinction is the point of pass 2 and it should be checked in every other W1 area before
anyone reads a zero as an absence.

## AXIS 1 — MEALS — DISPOSITION: **NOT AN ABSENCE. Two agencies, complete seven-municipality coverage, both with an explicit disability hook.**
Sources run, all first-party:
| URL | result |
|---|---|
| `https://www.communitysupportconnections.org/services/meals-on-wheels/` | 301 → `https://communitysupportconnections.org/meals-on-wheels/`, **200**, body read |
| `https://communitysupportconnections.org/wp-json/wp/v2/pages?per_page=100` | **200**, **57 pages** with `modified` dates — zero search cost, and it is what gave the 2026-08-10 currency |
| `…/about/`, `…/fees/`, `…/contact/` | all **200**, bodies read |
| `https://www.communitycareconcepts.ca/` **and** `/mow.htm` over **https** | **curl exit 35 / HTTP 000** — no working TLS |
| `http://www.communitycareconcepts.ca/mow.htm`, `/index.htm`, `/contact.htm`, `/location.htm` | all **200**, bodies read |
| `curl -I` on three CCC pages | **`Last-Modified: Thu, 23 Apr 2015`** on every one — the site is frozen |
| `https://www.wellesley.ca/en/living-here/resources/Message-from-Community-Care-Concepts…pdf` | **404** (a live search result pointing at a dead municipal PDF) |
| `https://directory.woolwich.ca/Home/View/woolwich-community-care-concepts` | **https → connection reset** (curl 35, also via `r.jina.ai` → 422 `ERR_CONNECTION_RESET`); **http → 404 for every path incl. `/`**. Host unreachable to any client I have. NOT resolved. |
| `https://www.wwhealthline.ca/displayService.aspx?id=209219` and `…=209407` | **200**, bodies read — Ontario Health atHome, **"last completely updated on May 28, 2026"** |
**Recall-loss statement:** the disability hook on CCC's Meals on Wheels sits in ELIGIBILITY prose (*"Older adults and adults with disabilities"*) that appears on the Ontario Health atHome record and, on the agency's own site, only as *"seniors and special needs clients"* on the **home** page — never on the meals page. This is the 37%-class hook. The healthline family (permitted) carried it; **211 was not used.**
**Two method findings for the pool:** (1) `Last-Modified` on a static-HTML municipal/charity site is a free, decisive currency probe and nobody in this area's pass 1 used it; (2) a **no-TLS** host reads exactly like a dead host to an https-first prober.

## AXIS 2 — JUSTICE — DISPOSITION: **NOT AN ABSENCE, and the provider-set read was the only thing that worked.**
Provider set enumerated first, then each read on its own site: CMHA WW · John Howard Society WW · CJI · Victim Services WR · CNSC/CWSDS · HSJCC Waterloo-Wellington.
| URL | result |
|---|---|
| `https://cmhaww.ca/programs/mental-health-and-justice-services/` | **200**, 17,204 B — but **page-dated "Jun 6, 2018"** |
| `https://cmhaww.ca/wp-json/wp/v2/pages?per_page=100` (pages 1 **and** 2) | **200**, **155 pages** enumerated. **The MH&J page is NOT among them.** `?search=justice` → 4 records, all YOUTH or index |
| `https://cmhaww.ca/services/adults/` | **200** — and it **DOES** list Mental Health and Justice Services. Both sides now on record; they disagree |
| `https://cmhaww.ca/find-help/do-you-suspect-or-have-you-witnessed-abuse-of-adults-with-developmental-disabilities/` | **200** — **ReportON**, Ontario's 24/7 line for suspected abuse of adults with developmental disabilities: **1-800-575-2222**, reportONdisability@ontario.ca, TTY 416-916-0549 / 1-844-309-1025. ⚑ **`grep -ic 'ReportON' data/local_resources.csv` → 1, and that 1 is an incidental mention inside the Brampton Caledon Community Living row — ReportON is NOT carried as a programme.** Provincial, so out of my local scope, **but it is a real Layer 1 gap and I am flagging it up rather than absorbing it.** |
| `https://jhswaterloo.ca/` | **curl 000** — dead |
| `https://www.jhsww.ca/` | **200 but 434 bytes**, containing only the org's name. A stub |
| `https://johnhoward.on.ca/waterloo/` + `/services/`, `/services/adult-programs/`, `/services/youth-programs/`, `/contact/` | all **200**, bodies read. This path, not a domain, is the agency's real surface |
| `https://www.vswr.ca/` and every sub-path via curl | **403**, 15,482-byte branded error page. `r.jina.ai` → **"Robot Challenge Screen"**. **Browser: LOADED-OK.** Read `/`, `/services/client-eligibility/`, `/special-needs/`, and harvested the full 57-link internal nav via DOM |
| `https://www.community-networks.ca/` + `/network-regions/`, `/developmental-disabilities-justice-toolkit/`, `/cnsco-contact/` | all **200**, bodies read |
| `https://hsjcc.on.ca/` + `/waterloo-wellington-regional-hsjcc/` | **200** both; the 40-committee link set harvested from the home page at zero search cost |
| `https://www.k-wseniorsdayprogram.ca/` | **200** — chased because VSWR's `/special-needs/` list describes it as serving *"seniors **or physically challenged adults**"*. **The org's own current site says only "older adults"** — no under-65 hook. ⛔ **Out of scope, and VSWR's description is stale.** Recorded so nobody re-chases it. |
**Recall-loss statement, and it bit hard here.** The stigmatised-class rule says the indexes structurally under-recall justice. It is worse than that in this area: **`vswr.ca` 403s every non-browser client**, so the single most operationally important sentence on this axis — the active-mental-health-crisis exclusion — is **unreachable to a fetch-only agent by any route**, index or otherwise. Pass 1 was competent and still could not get it. **A browser leg is not optional on this axis in this area.**

## AXIS 3 — VULNERABLE-PERSON REGISTRY — DISPOSITION: ⭐⭐⭐ **PASS 1'S VERIFIED ABSENCE IS REFUTED. The registry is live and Waterloo Region is one of five partners.**
| URL | result |
|---|---|
| `https://www.vulnerablepersonsregistry.ca/` | **200**, body read, footer **"© 2026"** |
| `/Home/Faqs` · `/Home/WhoCanRegister` · `/Registries/Pre` | **200** each, bodies read |
| `/Home/Partners/1`…`/5` | **200**, five distinct communities. `/6`–`/9` fall back to home → **the partner set is exactly five, established empirically, not assumed** |
| `https://wrfn.info/` | **curl → 403**; **browser → LOADED-OK** (Cloudflare "Just a moment…" clears) |
| `https://wrfn.info/Community-Links.htm` | **LOADED-OK via browser.** Publishes the VPR and links to `https://www.vulnerablepersonsregistry.ca/Home/Index` — first-party Waterloo confirmation |
| WRFN internal-link crawl (25 paths, fetched in-page) | 2 of 25 contain "vulnerable person": `/Community-Links.htm` and `/CommunityNewsAndUpdates/` |
**The method lesson, stated for the register:** pass 1's absence was rigorous — three independent own-site surfaces, 6,431 municipal/regional sitemap URLs, WRPS Drupal search, all correct. **It failed because the service is not published by the tier that runs it.** ⚑ **An own-site enumeration answers "does this TIER publish it", never "does it EXIST."** When a service class is normally municipal and the municipal surfaces are empty, the next step is the **shared third-party operator** and the **community agencies that signpost it**, not a conclusion. Pass 1's own `02_211index.md` held the pointer and pass 1's `08_axes.md` wrote the opposite; **no one reconciled the two files.** Cross-file contradiction inside one area's own pool should be a standing check.

## AXIS 4 — DTC / RDSP — DISPOSITION: **PARTIAL. The teaching service exists and pass 1 missed it; the form-filling service genuinely does not.**
| source | result |
|---|---|
| `wp-json/wp/v2/search?search=disability+tax+credit` and `…=RDSP` run against **8** Waterloo agency domains in one loop | `kwhab.ca` 0/0 · `bridgestobelonging.ca` 0/0 · `houseoffriendship.org` 0/0 · **`sunbeamcommunity.ca` 0/1** · **`www.eafwr.on.ca` X/1** · `www.clcamb.ca`, `kwaccess.ca`, `caminowellbeing.ca` → **no REST endpoint, NOT covered by this leg** |
| `https://sunbeamcommunity.ca/2025/05/23/your-disability-tax-credit-questions-answered/` | **200** — the CRA webinar, and the pointer to `sdrc.ca` |
| `https://sunbeamcommunity.ca/2024/01/18/12336/` · `/2025/10/14/applying-for-and-understanding-odsp/` | **200** each — the same topic in 2024 and an ODSP variant in 2025, i.e. **recurring, not one-off** |
| `https://www.sdrc.ca/workshops-and-training/` · `https://www.sdrc.ca/` | **200** each — **a domain no pass-1 file opened.** `grep -rn 'workshops-and-training\|Workshops and Training' findings/` → **0 across all 45 files** |
| `https://www.eafwr.on.ca/canada-disability-benefit-disability-tax-credit/` | **200**, 79,208 B — an ED-signed blog post routing to Plan Institute's national helpline |
| `https://www.wrcls.ca/` + `/resources/`, `/cpp-disability/`, `/ontario-works-odsp/`, `/ahwenehaode-indigenous-justice-program/`, `/contact-us/` | **200** each. `/mobile-legal-clinics/` → **404 though it is in the site's own nav** (the working path is `/rural-mobile-legal-clinics/`) |
**Method find worth reusing:** a `for domain; for term` loop over `wp-json/wp/v2/search` is the cheapest possible provider-set sweep — **eight agencies, sixteen queries, zero WebSearch budget, ~20 seconds** — and it is what surfaced the one real hit. Its failure mode is silent: three of eight domains have no REST endpoint and return nothing that looks different from a genuine zero. **Always print which domains errored and exclude them from the denominator.**

## AXIS 5 — FOOD SECURITY — DISPOSITION: **NOT AN ABSENCE. Swept by pass 1, invisible to the register, re-verified by me.**
| URL | result |
|---|---|
| `https://www.thefoodbank.ca/find-food/` | **200**, 38,190 B, FAQ read — the hamper-delivery clause quoted verbatim |
| `https://www.thefoodbank.ca/wp-json/wp/v2/agency-partner?per_page=100` | **200**, headers `x-wp-total: 63`, `x-wp-totalpages: 1` — **provably not capped**; 10 disability-serving members re-derived from the live data |
| `https://www.thefoodbank.ca/wp-json/wpgmza/v1/markers` | **200**, **47 markers** with address/hours/phone. Township members confirmed: Woolwich CS (Elmira), Wellesley Food Cupboard, Wilmot & Wellesley Resource Centre (New Hamburg), Cambridge Food Bank |
⚠ **47 markers vs the site's own "120+ programs" — the public map is not an enumeration.** Recorded so nobody treats it as one.

## AXIS 6 — MILITARY / MFRC — DISPOSITION: ⭐ **PASS 1'S OPEN QUESTION ANSWERED — an MFRC's published catchment names Waterloo.**
| URL | result |
|---|---|
| `https://www.cafconnection.ca/London.aspx` | **301 → `https://cfmws.ca/southwestern-ontario/`**, 200 — the legacy hostname is the cheap way in |
| `https://cfmws.ca/southwestern-ontario/military-family-resource-centre` | **200**, 36,774 B — **the 14-county catchment list naming WATERLOO** |
| `…/military-family-resource-centre/contact-us` | **200** — Wolseley Barracks address, 519-660-5366, programs@swomfrc.ca |
| `https://cfmws.ca/support-services/education/education-supports/national-child-and-youth-disability-reimbursement-program` | **200**, 28,439 B — **Reserve Force explicitly eligible; three 2026-27 application windows published** |
**Zero WebSearch calls on this axis.** The whole thing came from guessing a legacy `.aspx` hostname and harvesting `disabilit`-matching hrefs off the regional page.

## AXIS 7 — INDIGENOUS — DISPOSITION: **one verified absence (Friendship Centre), two new candidates, and the social-assistance trap resolved as a BOUNDARY, not a correction.**
| URL | result |
|---|---|
| `https://ofifc.org/friendship-centres/` | **curl → 403** (15,482 B branded page); `r.jina.ai` → 304-byte failure. **Browser → LOADED-OK.** JS-paginated; `avada_portfolio` REST returns 0; in-page `fetch()` of the paginated URLs returns nothing. **Only navigating `/find/page/2/?paginate=true` and `/page/3/` and reading the rendered DOM works.** **31 centres enumerated; no Waterloo/Kitchener/Cambridge/Guelph entry.** |
| `https://www.sixnations.ca/` + `/ontario-works/` + `/social-services/` | **200** each — *"all Six Nations band members **residing in its territory**"*. Page-modified **2026-08-21** |
| `https://healingofthesevengenerations.ca/` + `/mission-vision/`, `/other-supports/`, `/material-supports/`, `/programs/`, `/contact/` | **200** each; `/contact-h7g/` and `/programs/court-supports/` **404** (nav labels ≠ paths). A post dated **21 Aug 2026** |
| `https://www.soahac.on.ca/` + `/locations/waterloo-wellington` | **200** — **already found by pass 1** (`08_axes.md`), not re-authored here |
| `https://www.whiteowlnative.ca/` | **curl 000.** Not chased further; **not recorded as an absence** |
| `https://mncfn.ca/` | **200**; Mississaugas of the Credit is in Haldimand County, outside the area. Not pursued |

## AXIS 8 — EPILEPSY / CONDITION — DISPOSITION: **NOT AN ABSENCE. ESCO runs seven real family programmes; the axis gap was description, not existence.**
| URL | result |
|---|---|
| `https://epilepsysco.org/wp-json/wp/v2/pages` | **curl → 403**, the same 15,482-byte page. ⚠⚠ **Pass 1 read this host by `curl` earlier the SAME DAY and got `wp-json` with `modified` dates.** Either a new block or a rate trigger |
| `/programs-services/`, `/about/areas-served/`, `/about/contact-us/` | **LOADED-OK via browser** — programme set, catchment, and the phone-is-not-the-intake-route rule |
| `https://www.wrdss.ca/` · `https://waterloodownsyndrome.ca/` | **curl 000** both. ⛔ **NOT an absence** — the registry leg was not run |
| `https://www.autismontario.com/regions`, `/chapters/waterloo`, `/chapter/waterloo-region` | **404** each; `/region` **200** but only six mega-regions; `/region/west`, `/south`, `/central-east` contain **no** Waterloo/Kitchener/Cambridge mention. **UNSETTLED** |

## AXIS 9 — SERVICE DOGS — DISPOSITION: **BOTH pass-1 open items CLOSED.**
| URL | result |
|---|---|
| `https://www.dogguides.com/` | **200, 41,651 B, REAL BODY.** ⚠ **Pass 1 recorded this exact URL as a Cloudflare block at 41,650 B.** The block was UA- or rate-conditional. **Retry a transient block with a header before recording it** |
| `/get-a-dog-guide/` · `/about-us/faqs/` | **200** each — seven programmes with age gates, national catchment, free, and two hard exclusions |
| `https://workingpaws.ca/` | **200 but 3,285 B and the body is a MAINTENANCE PAGE.** `www.` host → 000 |
| `k9countryinn.com` × 3 probe variants | **000** each. **Wayback CDX registry leg run: newest archived 200 for the root is 2014-02-12**, favicons to 2014-05, nothing since |

## ⚠ A CROSS-CUTTING METHOD FINDING: ONE CDN IS BLOCKING FOUR UNRELATED ONTARIO NONPROFIT HOSTS, AND ITS 403 IS FINGERPRINTABLE
`vswr.ca`, `ofifc.org`, `epilepsysco.org` and `vswr.ca`'s sub-paths all return a **403 whose body is
exactly 15,482 bytes** with `<meta name="robots" content="noindex">` and a Google-Fonts link for
Open Sans/Roboto; `wrfn.info` returns a Cloudflare "Just a moment…" instead. ⚑ **The byte-identical
403 across unrelated organisations means it is one CDN product, not four decisions**, and it
covers **an Indigenous federation, an epilepsy charity, a victim-services agency and a family
network** — i.e. it lands hardest on exactly the stigmatised and minority-serving bodies the
stigmatised-class rule says are already under-recalled. **Practical rule: a 15,482-byte 403 is not
a dead host and not a hostile organisation; it is one CDN default, and a browser clears it.**

## Budget, blocks and honesty
- **WebSearch calls used: 5.** **I did NOT run out of search** — most of this pass was direct URL
  probing, `wp-json`, REST endpoints and a browser, per the brief's "lead with direct probing" rule.
- **Approximate tool calls: ~75.** Wall time roughly 2 hours.
- **Sub-agents spawned: NONE.**
- **211 was not used at any point**, for discovery or corroboration.
- **Blocks I did NOT get round:** `directory.woolwich.ca` (TLS connection reset to every client
  including `r.jina.ai`; plain http 404s on every path including `/`). `wrdss.ca` /
  `waterloodownsyndrome.ca` (no such host; registry leg not run). Autism Ontario's regional
  structure. **None of these is written as an absence.**
- **Everything in the findings file is a first-party read by me** except two clearly-labelled
  second-hand items: pass 1's `wp-json` `modified` dates for `epilepsysco.org` (the host began
  blocking between their pass and mine) and pass 1's measurements of National Service Dogs' and
  Autism Dog Services' closed intake, which I cite rather than re-verify.

## END-OF-PASS: the register was fixed underneath me, and I ran the extractor
- Mid-pass, another agent changed `parse_blocks` from `#{3,4}` to `#{2,4}` (its new comment cites
  Durham's pass-2 finder finding the same defect) and re-ran the extractor. `waterloo_pool_v2.csv`
  went **135 → 182 rows**, recovering among others the Food Bank blocks from
  `09_axes_gapclose_subB.md` as **W165/W166**. **My 52-block measurement and their fix are
  independent and agree.**
- That mid-write re-run parsed my file before I had cleaned two headings, creating **W173
  `MEDICALLY-TAILORED MEALS`** (a topic, not an organisation) and **W180 `⛔ Working Paws`**
  (`clean_name` strips `⭐⚠✅❌🔴🟡🟢` but **not `⛔`**). Headings fixed here; **the two rows still
  carry the bad names and need editing in the CSV**, and `clean_name` should gain `⛔`.
- **A dedupe defect worth a critic's eye, measured:** `already_present` suppressed
  **Community Support Connections** on the single shared token `connections`, matching
  *Cambridge Community **Connections** Grant* (W028); and it suppressed my **Meals on Wheels** and
  **Mental Health and Justice Services** blocks against the ORGANISATION rows W010/W144 and W084.
  ⚑ **An organisation being in the register is not evidence that one of its programmes is.** I
  renamed the four headings to lead with programme-distinctive tokens and verified each against
  the live matcher before re-running.
- I then ran `python3 scripts/w1_extract_pool_candidates.py --area waterloo --append` (waterloo
  only, no other area's CSV touched). It appended **10 rows** — my 6 remaining blocks plus
  **W183–W185**, three EarlyON findings recovered from `09_axes_gapclose.md`.
  **Register now 192 rows; 21 of them are from this file.**
