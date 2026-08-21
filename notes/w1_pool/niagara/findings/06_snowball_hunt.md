# Niagara — modality 06_snowball — HUNT RECORD

**STATUS: IN PROGRESS** (written early per the brief, re-saved throughout)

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

