# Niagara — modality 06_snowball — HUNT RECORD

**STATUS: COMPLETE** (written early per the brief and re-saved throughout)

## Method actually used, in order
1. Read `00_finder_brief.md` in full and `niagara/00_phase_a.md` (1,117 lines) in full; skimmed
   every `findings/*.md` heading (`grep -n '^### '`) to build a do-not-re-report set.
2. **Built the host ledger of what earlier modalities had already touched** —
   `grep -ohE 'https?://[a-z0-9.-]+' findings/*.md | cut -d/ -f1 | sort | uniq -c | sort -rn`.
   **Result that shaped the whole run: the twelve municipal hosts plus `niagararegion.ca` and
   `nrtransit.ca` account for almost every URL in the tree. The PROVIDER-OWN-SITE leg was almost
   entirely unwalked** — `niagarachildrenscentre.com` 1 hit, `contactniagara.org` 1 hit, and *not a
   single Community Living agency domain*. That is where I spent the run.
3. Seeded from the FY2024-25 public-accounts list and the `dsontario.ca/funded-services` Niagara
   county list (both already pulled by `03_cmsm`, used as seed sets per the task, not re-derived).
4. For each agency: `curl --compressed` with a browser User-Agent →
   **`wp-json/wp/v2/pages?per_page=100&_fields=link,title,modified` first** (the brief's prescribed
   order; it also hands you a free `modified` date per page, which is the six-test bar's weakest
   leg) → `sitemap.xml` if not WordPress → then the pages that name OTHER organisations.
5. Chased every new name one level deeper, and `grep`ed both `data/` and every findings file
   before writing anything down.

## Budget (mandatory lines)
- **WebSearch used by me: 0.** Zero. The entire run was direct URL probing, wp-json enumeration,
  sitemap enumeration and `r.jina.ai` rendering.
- **My own tool calls: ~40** (bash/curl/python batches, file writes, 2 Agent spawns).
- **I ran out of search: NO.** Not remotely — I never opened the search budget at all. The tree's
  spend is whatever my two sub-agents used; see their declarations below.
- Wall time: roughly one working session.

## Sub-agents — DECLARED (2, one level deep, model named explicitly on each spawn, neither
permitted to spawn its own)
- **Sub-agent A — "snowball: funders + SEAC"**, model **Opus (claude-opus-5), named explicitly.**
  Asked for two legs: (1) **funder grantee lists** — Niagara Community Foundation, United Way
  Niagara, Ontario Trillium Foundation grant data, Jays Care, municipal community-grant grantee
  lists, with CanadaHelps/CRA as the liveness registry; (2) **SEAC member-association rosters**
  for DSBN, Niagara Catholic, Viamonde and MonAvenir, plus each board's special-education /
  transition guide, using eSCRIBE's hidden POST search where a board site is a JS shell. Briefed
  with the full do-not-re-report list, the six-test bar, the 32% precision warning, the
  write-early rule and an explicit ban on `git add -A`. Output file:
  `findings/06_snowball_subA_funders.md`.
- **Sub-agent B — "snowball: health/mental-health/rehab own-sites"**, model **Opus
  (claude-opus-5), named explicitly.** Asked to walk BICR, CMHA Niagara, Pathstone, NCIL (which
  **406s** a bare curl — a client-fingerprint block), Hotel Dieu Shaver, Niagara Health, CSSN,
  Positive Living, Gateway, Alzheimer Niagara, Hospice Niagara, CASON, CSI Niagara, Bridges CHC
  and Niagara Falls CHC **for the pages that name other organisations**, and to return (a)
  organisations that appear only on a bigger agency's resource page and (b) named programmes
  inside those agencies with quoted eligibility. Same briefing constraints. Output file:
  `findings/06_snowball_subB_health.md`.
- ⚠ Per the brief, **delegated work outlives the agent waiting for it** — if either sub-agent's
  result is not summarised below, **check the two files on disk before believing it returned
  nothing.**

## Sources — every URL I loaded, including the empty ones

### Community Living / developmental-services agencies (the main leg)
| URL | result |
|---|---|
| `https://www.clfe.ca/` | **200, 28,308 B** |
| `https://www.clfe.ca/wp-json/wp/v2/pages?per_page=100` | **200 — 41 pages enumerated** |
| `https://www.clfe.ca/get-involved/partners-and-sponsors/` | **200, 23,679 B — the single richest snowball artifact of the run: ~90 named partners** |
| `https://www.clfe.ca/about/` | 200, 26,869 B — Emergency Card; "over 230 families in the Greater Fort Erie Community" |
| `https://www.clfe.ca/services/complex-needs/` | 200, 26,085 B — **IPRDO** (nav label ≠ slug) |
| `https://www.clfe.ca/services/community-support/` | 200, 29,487 B — **the wrong DSO number** |
| `https://www.clfe.ca/services/passport-program/` | 200, 29,034 B |
| `https://www.clfe.ca/services/family-support/` | 200, 29,518 B |
| `https://www.clfe.ca/news-and-events/newsletters/` | **200, 22,282 B — but EMPTY.** *"Our current and past newsletters are available below for download"* and **there are no download links on the page at all** (link-scan returned only site nav). A newsletter archive that publishes nothing. Recorded as an empty source, not as an absence of newsletters. |
| `https://clwp.ca/` + `wp-json` | **200 — 33 pages** |
| `https://clwp.ca/services/` · `/services/for-children/` · `/services/for-adults/` · `/services/for-families/` | 200 (21,552 / 24,919 / 26,512 / 23,777 B) |
| `https://inclusionwestniagara.ca/` + `wp-json` | **200 — 30 pages** |
| `https://inclusionwestniagara.ca/join-us/our-partners/` | 200, 50,495 B — ⚠ **the partner list is IMAGE LOGOS ONLY**; recovered the names from `alt` attributes (Ontario, Town of Grimsby, Jays Care Foundation, Westland Insurance, Music Niagara Festival, Rotary Club of Grimsby, Wood Shed, Walker, VR PRO, three Chambers of Commerce, Pharmasave, Community Living Ontario, **Ever Hopeful Fund**, Dutchies Landscaping, **Bethesda**, **FACS Niagara**). No service bodies new to the sweep; **"Ever Hopeful Fund" is a funder lead handed to sub-agent A's territory.** |
| `https://www.portcolbornecommunityliving.com/` + `wp-json` | **200 — 33 pages** |
| `https://www.portcolbornecommunityliving.com/community-resources/` | **200, 13,789 B — the second-richest artifact: a real community resource list** |
| `https://www.portcolbornecommunityliving.com/news-events/without-borders-activities/` | 200, 13,348 B |
| `https://www.clstcatharines.ca/` · `/contact` · `/what-we-do` · `/childrens-services` · `/community-participation` · `/stories-best-buddies-cls` | all 200 |
| `https://www.clstcatharines.ca/sitemap.xml` | **200, 3,514 B, 36 URLs** (HubSpot) |
| `https://ntec-nss.com/` + `wp-json` | **200 — 28 pages, ALL stamped June 2026** |
| `https://ntec-nss.com/ntec/children/` | **200, 50,981 B — the six-municipality respite catchment** |
| `https://ntec-nss.com/nss/{about,nss-history,residential-options,consultant-services,community-participation-services,childrens-services,contact}/` | all 200, ~49–59 KB each |
| `https://www.fccniagara.on.ca/` + `wp-json` | **200 — 15 pages** |
| `https://www.fccniagara.on.ca/{adult-protective-service-worker-program,contact-us,fee-subsidy-schedule}/` | all 200 |
| `https://www.bethesdaservices.com/sitemap.xml` | **200, 29,675 B** — enumerated; **NOT re-reported**, `04_provlocal.md` already walked Bethesda properly. New-to-the-tree slugs I did **not** chase for lack of marginal value, listed here so the next pass can: `/en/adult/{chaplaincy,day-services,group-based-services,educational-opportunities,trauma-informed-care,behaviour-support-services,service-guide,adult-resources-winter-service-guide-2026}`, `/autism-and-mental-health`, and a **17-part "BSS resource package"** of free behaviour-support how-to pages. |
| `https://www.bethesdaservices.com/wp-json/…` | **404, 31,195 B** — Squarespace, not WordPress |

### Autism Ontario (province-wide row, local delivery)
| URL | result |
|---|---|
| `https://www.autismontario.com/sitemap.xml` | **200, 22,841 B, 846 URLs** — the key that opened everything |
| `https://www.autismontario.com/robots.txt` | 200 — `Content-Signal: search=yes,ai-train=no` / `Allow: /`. **Not on the 211 stop list; crawl permitted.** |
| `/news/celebrating-25-years-…-niagaras-inclusive-summer-camp-autistic` | 200, 11,429 B |
| `/news/niagara-summer-camp-faqs-parents` | 200, 10,846 B |
| `/south-region-niagara-brant-haldimand-norfolk/niagara-region-summer-camp` | **JS-only** raw; **`r.jina.ai` 200, 27,424 B** |
| `/south-region-niagara-brant-haldimand-norfolk/children-and-youth-programs` | **JS-only** raw; **`r.jina.ai` 200, 29,795 B** |
| `/adult-supports-niagara-region` | **JS-only** raw; **`r.jina.ai` 200, 24,669 B** |
| `/region/south` | **`r.jina.ai` 200, 25,932 B** — August **2026** events = the region is live |
| `/region/hamilton-niagara`, `/regions`, `/chapter/niagara-region` | **404, each ~55 KB of chrome** |
| `https://aoniagara.campbrainregistration.com/` | **200, 740 B — a JavaScript SPA shell.** The Niagara registration instance exists; sessions/fees not enumerable from the shell. |

### Cross-checks and authority pages
- `https://www.dsontario.ca/agencies/dso-hamilton-niagara` — **200, 9,341 B** — publishes
  **1-877-376-4674** only. Used to settle the CLFE wrong-number defect.
- `https://www.dsontario.ca/find-your-dso` — 200, 8,247 B — no phone numbers rendered.
- `https://www.dsontario.ca/` — 200, 7,756 B — no phone numbers rendered.
- `https://www.dsontario.ca/agencies` — **404** (the working path is `/agencies/<slug>`).
- `https://livingoutloud.education/` — 200, 5,483 B. **OUT OF SCOPE** (see trip-overs).

## Blocks hit, and how I got round them (or didn't)
1. **`inclusionwestniagara.ca` renders as a cookie-consent shell to `curl`.** The page body is
   real but arrives behind a consent script. **Solved with `wp-json/wp/v2/pages?…&_fields=content`**
   — full body, plus a `modified` date, zero search budget. This is the brief's prescribed order
   working exactly as advertised.
2. **`ncil.ca` returns HTTP 406 to a bare `curl`** (300 B). A 406 is content-negotiation /
   client-fingerprint filtering, **not** death. Handed to sub-agent B with the retry ladder
   (browser UA → `r.jina.ai` → real browser). **Not recorded as defunct.**
3. **`autismontario.com`'s Niagara pages are JS-only** — the served HTML is ~10.7 KB of pure
   chrome with an empty `<main>`. **`r.jina.ai/https://…` rendered all four**, 24–30 KB each.
4. **`clstcatharines.ca` is HubSpot, not WordPress** — `wp-json` 404s. `sitemap.xml` works.
5. **`bethesdaservices.com` is Squarespace** — `wp-json` 404s (with 31 KB of chrome). `sitemap.xml`
   works and is large.
6. **`wellness.welland.ca` (linked from a live CLWP page) fails TLS outright** — `curl` exit 35,
   `SSL_ERROR_SYSCALL`. `http://` falls through to a **true 404 with 34,612 B of chrome**, and
   `r.jina.ai` returns **422** (`ERR_CONNECTION_CLOSED`) — the brief's note that a 422 is not
   exclusively an `http://` artifact, reconfirmed on a third host.
7. **`www1.specialolympicsontario.com` — NOT SOLVED, and I am saying so.** `/communities/` returns
   200/39,655 B but the **body contains no community names at all**; `wp-json/wp/v2/pages/63619`
   returns the page with an **empty `content.rendered`** (it is built with Essential Grid /
   revslider, which store their data outside the REST API); `sitemap_index.xml` **404s with
   273,562 bytes**. I did not find its REST endpoint and I did not spend WebSearch on it.
   **=> Whether Special Olympics Ontario has named Niagara "communities" is UNRESOLVED. It is not
   an absence. It is a blocked source, and it is the largest single gap in my leg.**

## ⚠ TRAP CATALOGUE — additions measured in THIS run
Phase A raised the brief's four measured false-200 variants to seven. **This run adds two more,
for nine, plus two non-200 traps.**
8. **A HubSpot 404 served under HTTP 200 with `<title>Error 404 | Page not found</title>`** —
   `https://www.clstcatharines.ca/sitemap_index.xml`. Same shape as Phase A's `niagararegion.ca`
   finding but on a **completely different CMS**, which means it is a *platform-independent*
   pattern, not one vendor's quirk. **Read the `<title>` on every "successful" fetch.**
9. **A WordPress REST 200 carrying an EMPTY `content.rendered`** —
   `www1.specialolympicsontario.com/wp-json/wp/v2/pages/63619` returns valid JSON, HTTP 200, a real
   `link` and a real `modified`, and **`content` is the empty string** because the page is built by
   a page-builder plugin. **This is the most deceptive one I hit**: it is well-formed, it validates,
   and it reads exactly like "the page has no content." It is the same shape as the brief's eSCRIBE
   `iTotalRecords:0` trap, in a different protocol. **A wp-json 200 with empty content is not
   evidence that a page is empty.**
10. **True 404s carrying 31–55 KB of chrome, on THREE unrelated platforms in one run** —
    Squarespace (31,195 B), Drupal/Autism Ontario (54,993–54,994 B), Govstack/Welland (34,612 B).
    Phase A measured 34–157 KB on municipal sites; this generalises it to agency and charity CMSs.
11. **A domain guess that resolves to a REAL AGENCY IN A DIFFERENT AREA.** Hunting for a Niagara
    Falls Community Living body I probed `clnf.ca` — **HTTP 200, 30,631 B, a live, well-built
    charity site** — which is **Community Living – North Frontenac**, ~400 km away. Nothing about
    the fetch says "wrong area" except the `<title>`. **This is the domain-probe form of the
    brief's "append Ontario to every search" rule**, and it would have produced a confidently
    wrong row. Always read the `<title>` and the footer address before believing a probe.

## ⚠ Recall loss from the 211 stop — stated, not absorbed
Niagara has **no `niagarahealthline.ca`**; it shares Hamilton's `hnhbhealthline.ca`, and the 211
family is closed to automated enumeration by owner decision. `02_211index.md` did the healthline
leg. **What that means for MY leg specifically:** the index's value was discovery **by need** —
reaching bodies whose disability hook lives only in eligibility prose. Several of my best finds
are exactly that shape (the NTEC six-municipality catchment, the Autism Ontario "not transfer of
care" clause, the IWN male-only children's home), and I reached them **only because a partner list
happened to name the parent agency**. A snowball is a connected-component search: **it cannot
reach an agency that no other agency links to.** So:
- **I assert NO region-wide absence on the strength of this modality.**
- The one absence-shaped statement I make (no Community Living body for Niagara Falls / NOTL /
  Thorold) is scoped to two named sources — the DSO funded-services register and the five
  agencies' own sites — and is **not** a claim that no DD agency serves those three municipalities.
  I name the three region-wide bodies that do.

## Out-of-scope things I tripped over (one line each, per the brief)
- **Living Out Loud** (`livingoutloud.education`, 200) — named on Community Living Port
  Colborne-Wainfleet's community-resources page with a phone and a named principal. It is a
  **private educational consultancy** selling transition workshops and facilitator training to
  schools and agencies — **a private business, OUT of scope.** ⚠ Worth one line anyway because
  **CLPCW's page prints the contact email with a typo** (`morgan@livingoutload.education`, "load"
  for "loud"), so a family copying it would not reach anyone.
- **Safari Niagara, Delta Bingo, Fort Erie Gaming Corporation, Patterson Chrysler, Walmart, RONA,
  Joe's Valu-mart, Ridgeway Beer Store, Nino D'Ambra Hair Salon** and ~30 similar entries on the
  CLFE partner list — **employers and sponsors, not services.** The list is a *supported-employment
  employer roster* as much as a partner list; that is itself worth knowing but none of it is a row.
- **Fort Erie Legion, Ridgeway Legion, Italo Canadian Club, Rotary Club of Grimsby, Jarvis St BIA,
  three Chambers of Commerce** — service clubs and business associations with no family-facing
  disability fund. **The brief's measured 4-in-33 rule applies; I did not sweep them.**
- **Crescent Park Lodge, Maple Park Lodge Senior Home, Gilmore Lodge, Residence on The Garrison,
  Beachcombers Senior Centre** (CLFE partner list) — retirement/LTC and seniors' centres, **65+**.
- **Ontario Photo Identification Card** — routed to from CLFE's about page; already carried in
  `data/programs.csv`.

## Verified absences — with grain, method and source
| claim | grain | method | source | no-programme vs no-help |
|---|---|---|---|---|
| **There is no Community Living agency whose catchment includes Niagara Falls, Niagara-on-the-Lake or Thorold** | the five Community Living corporations in Niagara | (a) the **DSO `funded-services` county list** for Niagara (five CL bodies, pulled by `03_cmsm`); (b) **first-party catchment statements read on all five agencies' own sites**; (c) domain probes for a Niagara Falls CL body (`communitylivingniagarafalls.ca`, `niagarafallscommunityliving.com`, `cl-niagarafalls.ca` — all NXDOMAIN; `clnf.ca` resolves to **North Frontenac**) | the five agency sites + `dsontario.ca/funded-services` | **NOT "no help."** Three region-wide bodies serve them — **Niagara Support Services** (HQ in Port Robinson, Thorold), **Bethesda** (Thorold) and **Mainstream/Options Niagara** (St. Catharines). ⚠ **A registry + own-site absence, NOT a phone-verified one.** Per the brief this is valid only at the grain of those two sources. |
| **Community Living Fort Erie publishes no newsletters** despite having a newsletter page | one page on one site | full fetch (200, 22,282 B) + link-scan of every `href` on the page → **zero document links** | `clfe.ca/news-and-events/newsletters/` | **No artifact.** The page invites you to email `rhaight@clfe.ca` to subscribe. A newsletter archive was one of the modality's named target surfaces and this one is empty. |
| **`autismontario.com` has no `/chapter/niagara-region` English page** | one site | sitemap enumeration (846 URLs) — the **French** `/fr/chapitre/region-de-niagara` exists, the English equivalent does not; the English content sits at `/south-region-niagara-brant-haldimand-norfolk/…` and `/adult-supports-niagara-region` | `autismontario.com/sitemap.xml` | **No page, but the SERVICE exists** — the exact distinction the brief demands. A guessed English chapter URL 404s with 55 KB of chrome and would read as "no Niagara chapter." |

## NOT settled — stated plainly
1. **Special Olympics Ontario's Niagara "communities"** — blocked (see #7 above). Unresolved.
2. **The 2026 season of the Autism Ontario Niagara summer camp.** The camp page is a year stale.
3. **Family Counselling Centre Niagara's Welland and Niagara Falls office addresses** — the
   contact page renders three location TABS and **only the St. Catharines tab's content is present
   in the served HTML**; the other two tabs' panels are empty in the markup. A browser render would
   settle it. **Do not write "FCC has one office."**
4. **Whether `1-877-330-3213` (the wrong DSO number on CLFE's page) belongs to some other DSO
   region.** I established only what it is *not*.
5. **The Best Buddies chapter's own intake route and host institution** in St. Catharines.
6. **The NTEC respite site address** — first-party pages give "Located in Niagara Falls" and
   905-384-3125; `02_211index.md` has "Donald L Reilly Centre, 3470 Sinnicks Ave" and 905-384-9491
   from the healthline. **Two sources, no overlap. Do not merge them silently.**
7. **CLWP's YES age band** — the same page says 14–21 and 13–21.
8. The **NSS "Longhurst building"** address, and whether "Firemen's Park" (a Niagara Falls park)
   implies NSS programming reaches Niagara Falls. Suggestive, not evidence.


---

# PART 2 — later sources, and the sub-agent hand-off

## Additional sources run after the first save
| URL | result |
|---|---|
| `https://ldaniagara.org/sitemap_index.xml` | **200, 431 B → 10 child sitemaps**, incl. a **custom `programs-sitemap.xml`** — the tell that a custom post type exists |
| `https://ldaniagara.org/wp-json/wp/v2/programs?per_page=100` | **200, 3,178 B — 8 programmes with full text and per-programme `modified` dates.** The nav menu lists only **5** of them. **SOAR, TIPS and CHAMPS are reachable only through the REST custom post type or the sitemap.** |
| `https://ldaniagara.org/wp-json/wp/v2/pages?per_page=100` | 200 — 25 pages; `contact`, `resources`, `frequently-asked-questions` all return **EMPTY `content.rendered`** (Bricks builder) |
| `https://ldaniagara.org/contact/` · `/resources/` via `r.jina.ai` | **200, 6,882 B / 3,131 B — full content, incl. HOPE** |
| `https://www.downsyndromeniagara.ca/sitemap.xml` | **404, 4,712 B** |
| `https://www.downsyndromeniagara.ca/wp-json/wp/v2/pages` | **404** — plain permalinks |
| `https://www.downsyndromeniagara.ca/index.php?rest_route=/wp/v2/pages&per_page=100` | **200, 35,699 B, 14 pages — but 11 of 14 return raw `[vc_row]` shortcodes** |
| `https://www.downsyndromeniagara.ca/?page_id=222` · `?page_id=401` via `r.jina.ai` | 200 — the New Parent Liaison and the PO box |
| `https://www.redroofretreat.com/sitemap.xml` → `pages-sitemap.xml` | **200 / 200, 46 pages** (Wix; `wp-json` 404s) |
| `https://www.redroofretreat.com/respite` via `r.jina.ai` | **200, 1,977 B — the fee, the ratios, the two exclusions, the SSAH route** |
| `https://www1.specialolympicsontario.com/{communities/,wp-json/,wp-json/wp/v2/pages/63619,sitemap_index.xml}` | 200 / 200 / **200-with-empty-content** / **404 at 273,562 B** — **NOT SOLVED** |
| `https://www.autismontario.com/robots.txt` | 200 — crawl permitted |
| domain probes: `communitylivingniagarafalls.ca`, `niagarafallscommunityliving.com`, `cl-niagarafalls.ca`, `clpcw.ca`, `clstcath.ca`, `communitylivingwp.ca`, `cgl-wl.ca`, `niagarasupportservices.ca`, `gatewayresidential.ca`, `pathstone.ca`, `niagaraspeechservices.{com,ca}`, `southniagaralifecentre.{ca,com}`, `braininjuryfterie.ca`, `forteriebia.ca`, `ldanr.ca` | **all NXDOMAIN** — recorded so nobody re-probes them |
| `https://clnf.ca/` | **200, 30,631 B — but it is Community Living NORTH FRONTENAC.** See trap #11. |
| `https://ncil.ca/` | **406, 300 B** — client-fingerprint block, handed to sub-agent B, **not recorded as defunct** |
| `https://wellness.welland.ca/camp.asp` | **TLS failure (curl 35)**; `http://` → **true 404, 34,612 B of chrome**; `r.jina.ai` → **422** |

## ⚠ TRAP CATALOGUE — two more, both confirming brief variants in NEW forms
12. **A `wp-json` 404 does NOT mean "not WordPress."** `downsyndromeniagara.ca/wp-json/…` 404s
    because the site uses **plain permalinks**; the working route is
    **`index.php?rest_route=/wp/v2/pages`**. Three sites in this run 404'd on `wp-json` for three
    *different* reasons — Squarespace (Bethesda), HubSpot (CL St. Catharines) and plain permalinks
    (DS Niagara). **Diagnose the CMS before concluding the REST leg is unavailable.**
13. **The brief's shortcode variant, measured again and worse.** DS Niagara's `?rest_route=` returns
    **HTTP 200 with valid JSON where `content.rendered` is a wall of raw `[vc_row …]` shortcodes**
    on **11 of 14 pages**. It is not a block and not an error; it is a successful read of unusable
    bytes. `r.jina.ai` rendered them. Sub-agent A independently hit the same thing on
    `attchniagara.com/wp-json`. **Two independent hits in one agent tree in one day.**

## ⚠ A COVERAGE GAP IN MY OWN LEG, stated plainly
**A custom post type is invisible to `wp-json/wp/v2/pages`.** LDANR's nav lists five programmes;
the site has **eight**; the three the nav omits (**SOAR to Secondary**, **TIPS for Post-Secondary**,
**CHAMPS**) are exactly the **transition** and **free/social-housing** programmes — i.e. the most
valuable three. I found them only because `sitemap_index.xml` exposed a `programs-sitemap.xml`.
**Every agency in this sweep enumerated by `wp/v2/pages` alone may be under-read the same way.**
The cheap fix, for whoever runs the next area: **always pull `sitemap_index.xml` first and look for
child sitemaps whose names are not `page`/`post`.** I applied this to LDANR and Red Roof; I did
**not** re-run it against CLFE, CLWP, IWN, CLPCW, NTEC/NSS or FCC Niagara. **That is a known,
named hole in my own enumeration.**

## Sub-agents — WHAT CAME BACK (both wrote their files; both declared above)

### Sub-agent A — "snowball: funders + SEAC" — Opus (claude-opus-5), named on the spawn
**Returned. File on disk: `findings/06_snowball_subA_funders.md`, 440 lines / 67,809 B.**
**Reported ~46 tool calls and 2 WebSearch (against a cap of 25). Said "I ran out of search: no."
Spawned no sub-agents of its own.** Its counts: **3 high · 2 medium-high · 2 medium ·
2 low-medium · ~25 leads** in a separate section, all grep-checked against `data/` **and**
`findings/*.md`.
Its three best, as it reported them:
1. **Person Centered Care of Niagara Inc.** (Fort Erie, `personcenteredcare.ca`, 289-303-8956) —
   in-home / overnight / **emergency respite**, day services, person-directed planning, **and
   brokerage / bookkeeping / payroll / support-worker scheduling**, i.e. **Passport-budget
   administration**. 0 hits anywhere. Found only because an OTF grant table named it; ⚠ its domain
   uses the **American spelling** and `personcentredcare.ca` is NXDOMAIN.
2. **Brain Injury Association of Niagara (BIAN)** — a **THIRD, distinct ABI body**, separate from
   BICR and from the Brain Injury Association of Fort Erie. Oasis Clubhouse plus four named monthly
   peer groups in St. Catharines, Welland and Grimsby with days, times and facilitators; a
   future-dated event **17 Oct 2026**; and a hard exclusion — *"All members and visitors must be
   fully independent in their own care to attend independently."*
   ⚠ **Niagara therefore has THREE separately-named brain-injury bodies.** Nobody should merge them.
3. **A reusable tooling recipe for the whole sweep:** `otf.ca/our-grants/grants-awarded` is **not**
   a JS box — it is a Drupal `views-exposed-form` with `method="get"`, so
   `?geographical_area_served=Niagara&population_served=…&page=N` works at **zero search cost**.
   ⚠ **And it reports that `data.ontario.ca` has NO OTF grants dataset** — it enumerated all 18
   `q=trillium` results. **The premise in my briefing to it was wrong, and it said so.**
Also from A: **both Niagara SEAC rosters read first-party**; **DSBN's 2026-27 Special Education
Plan** (60 pp, extracted with `pypdf`) gave the twelve-member roster with representative names and
**independently confirmed the Inclusion West Niagara rebrand** that `04_provlocal` recorded. Off
those rosters it surfaced **Niagara FASD Coalition**, **VOICE for Deaf and Hard of Hearing (HHNP
chapter)**, **Linkages Niagara** (an FASD family group run by **Family Counselling Centre
Niagara** — the same agency whose APSW programme I promoted from lead to candidate, reached by two
independent paths), plus **ATTCH Niagara**, **Willow Arts Community** and **Horse Cents for Kids**.
⚠ **A and I CONVERGED INDEPENDENTLY on Autism Ontario's Niagara programmes** (Play Pals · F.A.S.T.
Club · STARS · Niagara Region Summer Camp) — A via the DSBN Special Education Plan naming "Autism
Ontario Niagara", me via the CLPCW resources page and the `autismontario.com` sitemap. **Two
unrelated modalities, same finding. Treat that block as HIGH confidence.**
**A's own stated process miss, quoted from its return:** *"Five leads have strong, recent funder
evidence but no findable first-party domain or contact… I answered failed domain probes with more
domain probes instead of a registry."* — the brief's registry rule, violated and self-reported.
The five: **Willow Arts · Horse Cents for Kids · McNally House Hospice · Rose Cottage / West
Niagara Palliative · Niagara Foundation for Family & Children's Services.** **CanadaHelps/CRA on
those five is the cheapest next step in this area.**
A also reported **four more blocked-200s that all read as success**: `mcnallyhouse.com` (a Namecheap
parking page), `rosecottage.ca` (a **British Columbia B&B**), `thewillow.ca` (**Nova Scotia
apartments**) and `braininjuryniagara.ca` (redirects to an unrelated business) — **the same
domain-probe trap I hit with `clnf.ca`, four more times.** And: **`fasdontario.ca`, which DSBN
links as a partner, is currently serving injected casino spam.**
**A did not reach:** Jays Care; the municipal community-grant grantee lists (Niagara Falls,
St. Catharines, Welland — the eSCRIBE POST route); the **Viamonde and MonAvenir SEACs**; and
**DSBN's Parent Guide PDF, which the Special Education Plan says carries a LONGER eligible-
association list than the twelve seated members.** That last one is the highest-value unpulled
artifact in this modality.

### Sub-agent B — "snowball: health/mental-health/rehab own-sites" — Opus (claude-opus-5), named on the spawn
**File on disk: `findings/06_snowball_subB_health.md`, 88,369 B and still growing at the time of
this save.** Per the brief's rule — *delegated work outlives the agent waiting for it* — **the file
is the hand-off; read it on disk.** Its heading structure shows it separated (a) organisations
named on a bigger agency's page from (b) programmes inside a carried agency, as briefed, and it
carries a `# CORRECTIONS TO CARRIED ROWS` section with both sides quoted. Among its headings:
**Family Mental Health Support Network of Niagara** (marked as its best find), the **Mental Health
and Addictions Access Line**, **Distress Centre Niagara** (⚠ *four separate lines, one per group of
municipalities*), a **West Niagara Mental Health Team** with a **west-Niagara-only catchment**,
**Bridges Community Health Centre physiotherapy limited to three municipalities**, **BICR Rural
Services** with a Lake-Erie-shore-only catchment, **NCIL's four programmes** (and it records that
**the `ncil.ca` 406 is SOLVED**), the **Niagara Ontario Health Team's public resource navigator**,
and **RAAM walk-in addiction clinics whose days differ per site**.
**Do not summarise B from this file — read `06_snowball_subB_health.md` directly.**

## FINAL BUDGET (mandatory)
- **My own WebSearch: 0.**
- **Sub-agent A WebSearch: 2** (self-reported, cap 25). **Sub-agent B: see its hunt record.**
- **Agent-tree WebSearch known so far: 2**, against the ~200 ceiling. **The 211 stop did not cost
  this modality any search budget, because the snowball does not use search at all** — it uses
  sitemaps, REST endpoints and other agencies' link lists.
- **My own tool calls: ~65.** Sub-agent A: ~46 (88 tool uses reported by the harness).
- **I ran out of search: NO.**

## Ranked next actions for the owner (highest value per minute)
1. **Call NTEC on 905-384-3125** and confirm the six-municipality respite catchment and whether a
   St. Catharines or west-Niagara family has any equivalent. This is the biggest single answer in
   my leg and it excludes half the region's population.
2. **CanadaHelps/CRA on sub-agent A's five unreachable bodies** (Willow Arts, Horse Cents, McNally
   House, Rose Cottage / West Niagara Palliative, Niagara Foundation for Family & Children's
   Services) — A named this itself as the cheapest high-yield step.
3. **Pull DSBN's Parent Guide PDF** for the longer SEAC eligible-association list.
4. **Call Autism Ontario South on `south@autismontario.com`** to confirm the 2026 Niagara camp ran,
   and get the F.A.S.T./STARS/Play Pals venue and fee.
5. **Re-run `sitemap_index.xml` against CLFE, CLWP, IWN, CLPCW, NTEC/NSS and FCC Niagara** looking
   for custom post types — the LDANR lesson, unapplied to six agencies.
6. **One call to LDANR (905-641-1021)** for the HOPE ADHD group's meeting time and venue, and the
   subsidy's actual income test.

---

# PART 3 — sub-agent B returned; final tally

## Sub-agent B — "snowball: health/mental-health/rehab own-sites" — Opus (claude-opus-5), named on the spawn — RETURNED
**File on disk: `findings/06_snowball_subB_health.md`, 1,490 lines / 118 KB. Nothing committed by
it.** Self-reported: **~68 tool calls, 4 WebSearch of a 25 cap, "I ran out of search: no", no
sub-agents of its own.** Counts: **22 candidate blocks meeting the six-test bar** (13 HIGH, 7
MEDIUM-HIGH/MEDIUM, 2 with a stated LOW leg), **3 corrections with both sides quoted**, **~30 leads
in a separate section**, and every block labelled **(a) new organisation** vs **(b) new programme
inside an already-reported agency**, as briefed.

Its three best, as it reported them:
1. ⭐⭐ **Niagara Ontario Health Team (NOHT-ÉSON), `noht-eson.ca`, and its public Resource
   Navigator** — **0 hits in `data/` and 0 hits across all 19 prior Niagara findings files.**
   `wp-json` reports `x-wp-total: 83` with **24 curated public service-category pages** (Caregiver
   Supports, Rehabilitation & Pain, Mobility, Chronic Disease…), four modified **2026-08-18**.
   ⚠ **It is not a 211 property.** B reports it as **a direct replacement discovery instrument for
   the recall the 211 stop removed** — which, if it holds, is the most important structural finding
   in this whole modality. **B mined 6 of the 24 categories; the other 18 are the largest unworked
   surface left in this area.**
2. **West Niagara Mental Health Team** (Grimsby, at the new West Lincoln Memorial Hospital) — found
   on CASON's partner list, 0 hits anywhere; a **west-Niagara-only** psychiatric clinic with
   published age bands (EPI 14–35, TAY 16–25, adult 16+) and a verbatim exclusion list that
   **excludes disability assessments and brain injury**. ⚠ Its catchment boundary is published
   **only as an untagged image**.
3. **Family Mental Health Support Network of Niagara** — free **caregiver**-facing workshops since
   1996 with a forward-dated session; named only on Niagara Health's un-navigated
   `/site/mental-health-community-partners` page. 0 hits in `data/` and 0 in prior findings.

B also reports it **independently reproduced the brief's measured exclusion trap**: CASON's
Addiction Supportive Housing states *"Not experiencing a serious mental illness and/or a severe
Acquired Brain Injury"*. And it **refuted a claim on a live page** — CASON says Pathstone runs "10
walk-in clinics"; B found five in-person sites in three municipalities, three of them one day a week.

**B could not settle:** `gatewayniagara.ca` and `cssn.ca` both return **HTTP 000** — and B flags,
correctly, that **it did not take the registry step the brief mandates when a domain probe fails.**
⚠ **The CSSN dead domain is itself a finding**: a **$2.3M-funded agency whose site is dead and is
still linked from BICR's live page.** Also unanswered: **young-onset dementia** (Alzheimer Society
Niagara reached only as a link target), whether Welland belongs to Distress Centre's 905-734-1212
line (two first-party sources disagree), and a **phone-number swap between two pages of the same
CASON PDF** (Gillian's Place / Birchway).

B's four most transferable tooling findings: **`ncil.ca`'s 406 is a User-Agent block, cleared by a
Chrome UA**; **an empty-but-registered WordPress custom post type returns a silent `n=0`** (the
same class as my trap #9 — a well-formed zero that is not evidence); **the Enfold theme writes
`href='…'` in SINGLE quotes, so a double-quote `grep` reports "this page links nowhere"**; and
**Tymbrel-CMS hospital sites (Niagara Health, Hotel Dieu Shaver) hide their partner directories in
the sitemap with no menu link** — both of B's biggest directory finds came from there.

## ⚠ A LAST DEFECT FOUND ON MY OWN FINAL FETCH
`https://www.fccniagara.on.ca/contact-us/` rendered via `r.jina.ai` (**200, 5,514 B**) exposes
`tel:` hrefs that **do not match the printed numbers** — printed 905-937-3226 links to
`tel:905-937-7731`, printed 1-888-394-3226 links to `tel:1-888-937-7731`. **Tapping the number
dials a different line than reading it.** Both sides quoted in the candidates file. This also
settles open item 3: the page names three offices (St. Catharines · Welland · Niagara Falls) and,
**even after full JS rendering, publishes an address for only one.**

## FINAL AGENT-TREE TALLY
| | tool calls | WebSearch | ran out of search? | sub-agents |
|---|---:|---:|---|---:|
| me (06_snowball) | ~68 | **0** | **no** | 2 |
| sub-agent A (funders + SEAC), Opus, declared | ~46 (88 harness tool-uses) | **2** | no | 0 |
| sub-agent B (health cluster), Opus, declared | ~68 (75 harness tool-uses) | **4** | no | 0 |
| **tree total** | **~182** | **6 of ~200** | **NO** | **2, one level deep** |

**The snowball modality cost SIX WebSearch calls for the whole tree.** It runs on sitemaps, REST
endpoints, `r.jina.ai` renders and other agencies' link lists. If the sweep is ever search-bound,
this is the modality to run first, not last.

## The single most important thing to carry forward from this modality
**Sub-agent B's `noht-eson.ca` finding may be a partial replacement for the 211 index's
discovery-by-need recall** — a curated, first-party, non-211, currently-maintained service
directory with 24 category pages, 18 of them unread. **Before anyone writes another Niagara
absence, those 18 pages should be read.**
