# Durham W1 — hunt record, `08_axes_sub_stigma2`

Agent: **Opus (claude-opus-5)**. Sub-agents spawned: **NONE** (forbidden on my spawn).
STATUS: COMPLETE.

## Inherited, not re-run
- `08_axes_sub_stigma_hunt.md` domain-probe table (200/403/000) — reused verbatim.
- Its Central East Healthline node list for my axes — reused as the node set. ⚠ NOTE: the prior
  agent recorded WHICH nodes it enumerated but wrote out RESULTS only for the hospice nodes
  (10166/10167/10168/11236). The record content for my axes' nodes did not survive, so those
  nodes are re-read (the node DISCOVERY is reused; the node CONTENT had to be re-fetched).

(The mandatory "I ran out of search" line is answered at the foot of this file: **no**.)

## Leg 1 — Central East Healthline taxonomy re-read (15 nodes × 2 region slugs = 30 fetches, all 200)
Extractor `<scratchpad>/08stigma2_extract.py` splits each page at `pnlOtherServices` so the two
alphabetical runs are read as **located-in** vs **located-outside-but-serves** (the brief's
"the restart IS the region boundary" trap).
⚠ CONFIRMED AGAIN: the **Durham West "located in" run is polluted with Toronto addresses** —
e.g. node 10092 lists COSTI North York, Counterpoint (Yonge St) and Native Child & Family Services
of Toronto as "located in Durham West". Address read off every record; nothing was taken on the
heading alone.

| node | title | Durham-ADDRESSED records found |
|---|---|---|
| 10464 | Victim Services | **1** — Victim Services of Durham Region (605 Rossland Rd E, Whitby) |
| 10669 | GBV Prevention | (see 10835/402601 — same Durham bodies) |
| 10714 | GBV Shelters | Herizon House (Ajax) · Bethesda House (Bowmanville) · The Denise House (Oshawa) · Muslim Welfare Home (Whitby) · YWCA Durham Y's Wish (Oshawa) |
| 10835 | Adult Survivors of Abuse | Bethesda House · Denise House · **Durham Rape Crisis Centre** · **Luke's Place** · YWCA Durham (Long-Term Counselling / Supportive Housing / Y's Wish) · Herizon House · Muslim Welfare Home |
| 10092 | IPV Counselling | **ZERO Durham-addressed records in either slug** — all 9 are Toronto/Etobicoke |
| 10501 | Child Abuse / Well-being | (Durham CAS expected; see below) |
| 402601 | Abuse & Sexual Assault Helplines | Bethesda House · Denise House · Durham Rape Crisis Centre |
| 10096 | Sexual Health Clinics | Durham Region Health Dept Sexual Health Clinic **Oshawa** + **Pickering** · Durham Community Health Centre (2 sites) · Durham College + Ontario Tech Campus Health Centre · Durham Women's Care Clinic · Pregnancy Help Centre of Durham (Oshawa + Ajax) |
| 10455 | **LGBTQ+** | ⛔ **ZERO Durham-addressed records in EITHER slug.** 22 records, every one Toronto or Ottawa. |
| 402613 | Family Planning | **empty node — 0 records in both slugs** |
| 10572 | Food Banks | 24 + 11 Durham-addressed (Brock ×2, Clarington, Scugog, Uxbridge, Oshawa ×5, Whitby ×3, Ajax ×2, Pickering ×1) incl. **Community Care Durham — Community Food Box, Pickering-Ajax** |
| 10978 | Community Food Programs | **empty node — 0 records in both slugs** |
| 10719 | Community Meals | GATE 3:16 (Oshawa) · The Refuge Youth Outreach (Oshawa) · Salvation Army Oshawa/Whitby |
| 11237 | MH Courts & Diversion | **CMHA Durham** (60 Bond St W, Oshawa) · **Durham Mental Health Services – Court Support Services** (Oshawa Courthouse, 150 Bond St E) |
| 10977 | **Service Animals** | ⛔ **ZERO Durham-LOCATED records.** 4 outside-but-serves: Canadian Guide Dogs for the Blind (Manotick) · CNIB Guide Dogs (Toronto) · Lions Foundation of Canada Dog Guides (Oakville) · National Service Dogs (Cambridge) |

**This is the stigmatised-class prediction landing exactly as the axis file says it does:** the
LGBTQ+ node and the IPV-counselling node each return ZERO Durham bodies, and Family Planning and
Community Food Programs are empty nodes. A null here is the expected result, not evidence.

## Where the 211 ban costs me — stated, not absorbed
Measured in this area: **76% of index records carry their disability hook only in eligibility
prose.** My five axes are the worst-hit shape in the whole checklist, because the hook I need is
*exactly* an eligibility clause:
- **food** — "free delivery … adults with needs related to aging or physical or mental health" is
  an eligibility field, not a name, not a taxonomy tag;
- **victim services** — a disability-accommodation clause sits in eligibility prose;
- **DTC/RDSP help** — no taxonomy node anywhere names it; it is *always* a line inside another
  agency's service description;
- **sexuality/relationships for people with a developmental disability** — never a node.
The healthline's taxonomy has **no leaf for DTC help and no leaf for relationship/sexuality
education**, so for axes 1 and 3 I have no index leg at all and the own-site leg is the ONLY leg.
Any absence I write on axes 1 and 3 is therefore **weaker than the same absence would have been
before 2026-08-21**, and I say so in each disposition.

## Leg 2 — provider own-site enumeration (the REQUIRED leg for the stigmatised classes)
Domain probes NEW to this file (the prior agent's table is inherited and not repeated):
`200 durhamcommunitylegalclinic.ca` · `200 aidsdurham.com` · `200 dmhs.ca (→ Lakeridge Health)` ·
`200 durhammentalhealth.ca` · `200 preciousminds.com` · `200 kerrysplace.org` ·
`200 community-networks.ca` · **`403 communitycaredurham.on.ca` (Cloudflare)** ·
**`403 dafrs.com` (Cloudflare "Just a moment…", confirming the prior agent)** ·
`000 durhamclc.on.ca` `000 pflagdurham.ca` `000 pflagdurham.com` `000 acdr.ca` `000 cnsc-rsnc.ca`
(all five = wrong guessed domain, not death).

### ⭐ The JS-shell that was really a REST endpoint — JHS Durham's 42 programmes
`jhsdurham.on.ca/durham/justice-services/` and its three siblings each return a **different**
HTML file that renders **only the "Welcome" blurb** — a nav-only partial render exactly as the
brief warns; four different byte-counts, zero programme content. `wp-json` on `jhsdurham.on.ca`
404s, but the site is an alias of **`johnhoward.on.ca`** (found via the `oembed` link in the
shell), whose `wp-json` exposes a custom post type **`jhs-program` (`x-wp-total: 365`)**.
The post type carries no office field — but **`/find-services/programs-services-lookup/` renders
ALL 365 programme modals server-side (878 KB)** with the office name in each modal's meta line.
Parsed it → **42 Durham Region programme cards**, enumerated in the findings file.
Cost: zero WebSearch. This is the "we carry this body ≠ we carry what it does" rule paying off —
the org's own local site would have yielded nothing.

### ⭐ durham.ca is Umbraco and shipped the whole low-income subtree to `curl --compressed`
`durham.ca/sitemap.xml` → 2,409 URLs; the `living-here/living-with-low-income/` branch has 20
child pages including **`/disability-tax-credits-and-benefits/`**, **`/file-your-taxes/`**,
**`/id-and-benefits-access-hubs/`** and **`/food-supports/`** — the whole of my axis 3 and half of
axis 4, none of it reachable from a taxonomy node.
⚠ First guess `durham.ca/en/living-here/financial-assistance.aspx` **404'd** — the `/en/…aspx`
pattern is the OLD site. Sitemap first, guessed paths never.

### ⚠⚠ Where the 211 ban costs me — now with the Region's OWN sentence as proof
`durham.ca/living-here/living-with-low-income/food-supports/` says, verbatim:
> "Find information about a wide variety of food support programs, including community meals,
> food banks, **food programs for seniors, people with disabilities, and those with special
> dietary needs**, plus more at **211 Durham**."
**The Region of Durham itself routes the disability-keyed food question to the one instrument I
am forbidden to enumerate.** That is not an inference about recall loss; it is the region's own
statement that the disability-hooked food layer is held there and nowhere else on its site. My
axis-4 sweep is therefore materially narrower than it would have been before 2026-08-21, and any
axis-4 absence must be read against that sentence.

## Leg 3 — ⭐ the Feed the Need in Durham GraphQL endpoint (a JS-only site that was a REST endpoint)
`feedtheneedindurham.ca` serves an **807-byte Vue SPA shell** — `<div id="app"></div>` and nothing
else. Every path (`/about-us/`, `/index.html`, `/sitemap.xml`) returns the same 669-byte shell, and
`wp-json` 404s. Per the brief's rule, I went looking for the endpoint instead of giving up:
1. `curl` the module bundle `/assets/index-f91d4ad8.js` (157 KB);
2. grep it for `api|wp-json|graphql` → **`https://ftnd-web-app-bra9hyf2emfjb2g0.canadacentral-01.azurewebsites.net/api/graphql/`**;
3. POST an introspection query → query fields include **`agencies`**;
4. introspect the `Agency` type → `displayText, modifiedUtc, render`;
5. `{agencies{displayText modifiedUtc render}}` → **all 63 member agencies**, each with address,
   hours, a service sentence, phone, email and a **per-record `modifiedUtc`**.
Cost: **zero WebSearch calls.** This is where four of the five axis-4 candidates came from, and it
is the layer no food-bank *list* exposes — the "closed programme" records (CMHA Durham, DMHS, AIDS
Committee of Durham, Durham CHC) and the delivery clauses are all in the service sentence.
⚠ The endpoint returns **HTTP 400 with a populated `data` body** (partial GraphQL errors). Reading
the status alone would have discarded 115 KB of good data — the brief's "a 200 is verified by its
body" rule cuts both ways.

## Leg 4 — Region of Durham, read as a provider surface
`durham.ca/sitemap.xml` (2,409 URLs) → the `living-here/living-with-low-income/` branch (20 pages).
Read in full: `/disability-tax-credits-and-benefits/` (143,803 B), `/file-your-taxes/` (162,627 B),
`/id-and-benefits-access-hubs/` (162,460 B), `/food-supports/` (141,617 B),
`/ontario-works-social-assistance/additional-benefits/` (141,804 B). Every accordion and the full
services-by-hub table were present in the served HTML — **no browser needed, exactly as the Umbraco
note predicts.**

# VERIFIED ABSENCES (grain · method · source · the universal-service distinction)

1. **No Durham-based service-dog organisation.** *Grain:* an organisation located in any of the
   eight municipalities. *Method:* healthline taxonomy node 10977 (both region slugs — the
   located-in run is **empty in both**, all four records filed as located-outside) + the
   *Service Dog Providers in Ontario* registry PDF (Oct 2019, five CAGADS Ontario schools, none in
   Durham) + one WebSearch across Oshawa/Whitby/Bowmanville/Pickering returning only commercial
   obedience trainers and the OSPCA animal centre. *Universal-service distinction:* **Lions
   Foundation Dog Guides places dogs FREE across all of Canada and COPE covers a 3-hour radius of
   Barrie, which includes Durham — the absence is of a LOCAL BODY, not of the service.**
   *Registry caveat:* the PDF is strong for existence/catchment, **weak for currency (2019)**.

2. **No Durham agency that fills in a DTC form or opens an RDSP with a family.** *Grain:* the
   Region, on the narrow "who sits with you and completes the T2201" question. *Method:* the
   Region's own DTC page (which answers by naming **seven federally-funded navigators, none in
   Durham or the GTA**) + own-site programme-list reads of Durham Community Legal Clinic (full
   practice list, modified 2026-06-02), Community Development Council Durham (44 `wp-json` pages),
   North House (all `wp-json` pages), Grandview Kids (`wp-json` search for "disability tax credit"
   → 3 irrelevant hits) + one WebSearch. *Universal-service distinction:* **the CVITP clinic
   network, the Region's Mobile ID & Benefits Access Hubs with Service Canada on site handling
   Canada Disability Benefit applications, and the national navigators all serve Durham families —
   what is missing is a local T2201 helper.** *Known hole:* **Durham Family Resources (`dafrs.com`)
   is Cloudflare-blocked to both `curl` and `r.jina.ai` and was NOT reached.**

3. **Victim Services of Durham Region has no disability-keyed stream.** *Grain:* the organisation,
   region-wide (the only Durham-addressed record under node 10464). *Method:* browser/own-site read
   of its complete published programme list (9 programmes, none disability-keyed) + the healthline
   eligibility field (record updated 2026-02-17). *The exclusion is by omission and is quotable:*
   its own accessibility statement promises service *"regardless of race, class, sexual orientation
   or gender"* — **disability is absent from that list**. *Universal-service distinction:* VSDR is
   free, 24/7, self-referral, 300+ languages — **a disabled victim is served; there is simply no
   disability-keyed stream to carry as a row.**

# Blocked / failed, and how it went
- **`communitycaredurham.on.ca` — 403 Cloudflare to `curl`.** Solved with
  `https://r.jina.ai/https://…` (inner scheme kept `https`). Two pages recovered in full.
- **`dafrs.com` (Durham Family Resources) — 403 to `curl` AND to `r.jina.ai`** (*"This page maybe
  requiring CAPTCHA"*). **NOT SOLVED.** Recorded as bot-blocked, **not** as defunct.
- **`jhsdurham.on.ca` sub-pages — nav-only partial render.** Solved via the provincial parent's
  server-rendered lookup page (see Leg 2). `jhsdurham.on.ca/wp-json` 404s; `johnhoward.on.ca/wp-json`
  works.
- **`feedtheneedindurham.ca` — JS-only SPA.** Solved via its GraphQL endpoint (Leg 3).
- **`victimservicesdurham.ca/sitemap.xml` — a VENDOR BOILERPLATE.** It returns 21 URLs, **all of
  them for `smartdeskcrm.com`** (the CMS vendor's own marketing site). A sitemap that 200s with
  well-formed `<loc>` entries and contains nothing about the organisation is a new variant of the
  blocked-200 worth adding to the brief. Solved by reading the home page's nav instead.
- **`www.dogguides.com/programs/` — 404** after what looks like a site relaunch. Per the brief this
  means "moved", not "ended"; not chased further.
- **`durham.ca/en/living-here/financial-assistance.aspx` — 404.** The `/en/….aspx` pattern is the
  OLD Region site and still ranks in search results. Sitemap-first fixed it.
- **`durhamclc.on.ca`, `pflagdurham.ca`, `pflagdurham.com`, `acdr.ca`, `cnsc-rsnc.ca`, `thendf.ca`,
  `nourishanddevelop.ca`, `stvincentskitchen.ca`, `durhamoutlook.ca` — all `000`.** Every one was a
  **guessed** domain; the live ones are `durhamcommunitylegalclinic.ca`, `pflagdurhamregion.com`,
  `aidsdurham.com`, `community-networks.ca`, `tndf.ca` (email domain, from the FTND record).
  **A `000` on a guessed domain is evidence about my guess, not about the body.**
- **`grep` broke twice on this machine**: the default `grep` is **ugrep**, which throws
  *"exceeds complexity limits"* on `.{0,120}` patterns against UTF-8 municipal HTML. `LC_ALL=C`
  fixes it. Worth knowing before an agent reads an empty result as an absence.

# The Durham namesake trap — it is not only UK/US, Ontario has its own second Durham
A WebSearch for Durham food-bank delivery returned **"Durham and District Food Bank"** with a
`southwesthealthline.ca` record and a `brucegrey.cioc.ca` record — that is the **village of Durham
in West Grey, Grey County**, ~200 km away, and its record explicitly offers telephone intake and
**delivery**, which is exactly what I was hunting. **Appending "Ontario" does not defend against
this one; appending a municipality name does.** Discarded, and recorded so the next agent does not
"find" it.

# Sub-agents
**None.** My spawn forbade them.

# I ran out of search
**No.** I used **4 WebSearch calls in total** and stopped searching because the axes had converged
on direct evidence, not because of the ceiling. Everything else came from direct URL probing,
sitemap enumeration, `wp-json`, a GraphQL endpoint and `r.jina.ai`. The agent-tree budget is
essentially untouched by this file.

# Tool-call count and run
Approximately **55–60 tool calls** (≈45 Bash, 4 WebSearch, 2 Read, 1 ToolSearch, plus the file
writes), over roughly one session-hour. Files written early and re-saved **four times**.

# What I could not settle (handed to the verifier, not buried)
1. **Durham Family Resources (DAFRS)** — Cloudflare-blocked at both instruments. Needs a real
   browser. It is a core Durham developmental-services agency and its programme list is unread.
2. **JHSD's Sex Trade Housing Support Program** — cites **Homelessness Partnering Strategy**
   funding, a programme replaced by Reaching Home in 2019, on a live page. Phone before shipping.
3. **DCLC's "Your Way Forward"** GBV legal project — its own site says *"Our funding … is set to
   **end in March 2026**"* and asks the federal government to recommit, while DCLC still lists it
   under **Current Projects**. **Status today (Aug 2026) unknown.**
4. **Canadian Guide Dogs for the Blind** — healthline says it serves Durham; the provider registry
   caps it at a 200 km radius of Ottawa. Unsettled; flagged, not asserted.
5. **Which agency is CNSC's Central East accountability agency** — the page lists eight without
   pairing them to regions in the served HTML.
6. **Durham Dual Diagnosis Collaborative Clinic (DDCC)** — the page renders only a portal shell to
   `curl`; needs a browser leg.
7. **Whether Durham OW pays the mandatory guide-dog benefit and at what rate** — absent from the
   Region's published benefits list; entitlement is regulatory. Needs a phone call.
8. **Community Care Durham's food-box eligibility** — the operator says "all residents of Durham
   Region", the index says "adults with needs related to aging or physical or mental health".
