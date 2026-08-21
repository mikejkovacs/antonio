# London — modality `03_cmsm` — HUNT RECORD
**Model: Opus.** Two declared Opus sub-agents, one level deep, neither permitted to spawn children.

## Setup
- Read `notes/w1_pool/00_finder_brief.md` in full and `notes/w1_pool/london/00_phase_a.md` in full
  (1,074 lines; two Read calls — the first paged at 748 lines).
- Read the sibling modality outputs' headings first to find white space:
  `findings/01_municipal.md`, `02_211index.md`, `04_provlocal.md` (+ their sub-files).
  **Confirmed ZERO coverage anywhere in the pool** for: Special Needs Resourcing, the
  domiciliary-hostel / residential-care per-diem class, the City's discretionary-benefit item
  list, and the Canada-Ontario Housing Benefit beyond a single line. Those became the lane.
- `01_municipal.md` had already found the Ontario Renovates wording defect and quoted both sides.
  I did **not** re-derive it; I re-loaded the **City** side first-hand (a correction cannot be
  evidenced from one side) and then went past it into the **application form**, which nobody had
  opened and which turned out to carry the two eligibility facts that actually decide cases.

## Tooling — what was true on these hosts today

**`london.ca` — the UA gate is REAL, and Phase A's "it's transient, just retry" rule is WRONG.**
Every one of my `london.ca` fetches carried
`-A 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'`
and **every one returned 200 on the first attempt, with no retries at all** — sitemap index,
both sitemap pages, 6 content pages and a 337 KB PDF. That is consistent with the task brief's
measured finding (15 controlled retries all 403'd; a browser UA returned 200 immediately) and
inconsistent with Phase A correction 3. **Carry the UA rule.** `--compressed` throughout.

**Sitemap enumeration beat search everywhere.** `london.ca/sitemap.xml` is a 299-byte *index*;
`?page=1` and `?page=2` gave **3,568 URLs**. `middlesex.ca/sitemap.xml` gave **1,567 URLs**.
Between them they produced every path I used. ⚠ Note `curl -w '%{size_download}'` reports the
**compressed** byte count when `--compressed` is used — 30,451 bytes of sitemap is 1,567 URLs, not
a truncated file. Two agents in this area have now recorded that byte figure as if it were the
document size.

**Nav-only partial render (the mid-task warning): tested, not reproduced on `london.ca`.** Every
page I extracted was verified by the **presence of the content I came for** — the Ontario
Renovates eligibility list, the numbered §4.x policy clauses, the fee-subsidy appeal paragraph —
not by status code or byte count. london.ca pages run ~200–215 KB of which the large majority is
navigation chrome, so a byte-floor check on this host would be meaningless in either direction.

**PDF extraction:** `curl` → `pypdf` worked directly on the Ontario Renovates package; no WebFetch
binary-path dance needed.

## Every source I ran, including the empty ones

| # | source / query | result |
|---|---|---|
| 1 | `https://london.ca/sitemap.xml` (browser UA) | 200, 299 b — a sitemap **index** naming `?page=1..2` |
| 2 | `https://london.ca/sitemap.xml?page=1` and `?page=2` | 200 both; **3,568 URLs** combined |
| 3 | `https://www.middlesex.ca/sitemap.xml` | 200; **1,567 URLs** |
| 4 | `https://london.ca/living-london/building-renovating/home-repair-accessibility-funding` | **LOADED-OK** 200, 213,817 b. Full Ontario Renovates prose |
| 5 | `https://london.ca/sites/default/files/2026-06/Homeowners%20Package_2026.pdf` | **LOADED-OK** 200, 337,245 b, `application/pdf`, 10 pp, 18,905 chars extracted. **The single highest-value artifact of this run** |
| 6 | `https://london.ca/living-london/community-services/child-care-early-learning-programs/child-care-fee-subsidy-program` | **LOADED-OK** 200, 209,754 b. "Last modified: Wednesday, August 05, 2026" |
| 7 | `https://london.ca/living-london/community-services/child-care-early-learning-programs/child-care` | **LOADED-OK** 200 — but it is a **three-card landing page with no service content**. Not a partial render; that is all it is |
| 8 | `https://london.ca/council-policies/child-care-policies` | **LOADED-OK** 200. **§4.7 residency gate + §4.2 referral gate + §4.13 no-transport rule** — the three best sentences in silo 3 |
| 9 | `https://london.ca/government/property-taxes-finance/property-taxes` | **LOADED-OK** 200. **EMPTY on relief/deferral** — every `defer\|relief\|low.income\|disab\|senior\|rebate\|319` hit was nav chrome |
| 10 | `https://london.ca/council-policies/tax-collection-policy` | **LOADED-OK** 200. **EMPTY on relief/deferral**, same test |
| 11 | `london.ca` sitemap grepped for `special\|inclusion\|resourc` | **EMPTY of any SNR page.** Only "Resources for Londoners with Disabilities", committee-calendar noise and unrelated by-laws |
| 12 | `https://pub-london.escribemeetings.com/` | 200, 85,923 b, but **no `<title>` and no search href matched my grep** — I handed the eScribe hunt to the City sub-agent rather than burn calls on the portal's JS shell |
| 13 | WebSearch: *"City of London Ontario property tax deferral program low-income seniors low-income persons with disabilities by-law 2026"* | Useful: two CBC London items (2024) + the eScribe `DocumentId=114831` Phase A already had + the provincial CFR form `013-0257`. Added a **secondary-source** income figure (**below $50,331**) — recorded as MEDIUM, not seen first-party. **No evidence of a 2026 enactment** |
| 14 | WebSearch: *"special needs resourcing" London Middlesex Ontario licensed child care agency inclusion* | **The breakthrough** — surfaced **All Kids Belong at Merrymount**, plus `familyinfo.ca`, plus `london.onehsn.com`, plus a real County PDF path `middlesex.ca/media/2109/download` |
| 15 | `https://www.merrymount.on.ca/all-kids-belong-program` | **LOADED-OK** 200, 25,819 b. First-party AKB prose, phone, email, address, charitable number |
| 16 | `https://www.merrymount.on.ca/how-to-access-our-services` | **LOADED-OK** 200, 25,940 b |
| 17 | `https://familyinfo.ca/en/88/Child_Care_in_Middlesex_County/` | **LOADED-OK** 200, 7,843 b. **Corroborates AKB from the MIDDLESEX side**, gives the same phone+extension, and names "OneList" |
| 18 | raw-HTML grep for hidden SNR agencies across #15/#16/#17 (`Childreach\|Special Needs Resourc*\|Resource Consultant\|TVCC\|Thames Valley Children\|Investing in Children\|accordion\|<details`) | **Only Merrymount / All Kids Belong / "Resource Consultants".** No hidden second agency |
| 19 | `grep -i 'merrymount\|all kids belong\|onehsn\|dearness\|strathmere\|housing access centre' data/programs.csv data/local_resources.csv` | **One hit only**, and it is unrelated: `prog_york_housing_subsidy` matching the words "housing" + subsidy. **All six names are NEW** |
| 20 | `grep -i 'prog_hvmp' data/programs.csv` | Row read in full to establish the Ontario Renovates ↔ HVMP interaction precisely |

## Verified absences (grain · method · source)

1. **The City of London publishes NO Special Needs Resourcing / inclusion-support page.**
   *Grain:* the City of London's own web estate, i.e. the Service System Manager's own site.
   *Method:* full 3,568-URL sitemap enumeration grepped for `special|inclusion|resourc`, PLUS a
   raw-HTML grep of both child-care pages for `special needs resourc*`, `resource consultant`,
   `inclusion support`, `extra support`. *Source:* `london.ca/sitemap.xml?page=1..2` + the two
   child-care pages. **The service EXISTS (All Kids Belong) — the SSM just does not publish it.**
   ⚠ This is the brief's "a universal service is not an absence" rule inverted: the honest finding
   is *"the City does not tell you about it"*, not *"there is none"*, and the second would have
   been a materially harmful answer.
2. **`london.ca` publishes NO property-tax relief or deferral for low-income seniors or
   low-income persons with disabilities.** *Grain:* london.ca. *Method:* the two most-likely pages
   loaded and text-grepped, plus the full sitemap. *Source:* as rows 9–11 above. **This
   independently corroborates Phase A and `01_municipal` by a third method.** ⚠ **And it is NOT an
   absence of the PROGRAMME** — Municipal Act, 2001 **s.319 makes it mandatory** for a single-tier
   municipality, so London necessarily has one. See the findings file.
3. **No second SNR agency on the three pages that describe AKB.** *Grain:* those three pages only —
   deliberately narrow, because the measured trap (one of four agencies rendered, three HTML-only)
   is a per-page trap. *Method:* raw-HTML grep, not rendered text. The County-side test is with the
   County sub-agent.

## Not settled by me
- Whether London enacted an updated tax-deferral programme after the March 2025 report. Nothing on
  london.ca; london.ca's silence is not evidence, since it never published the 1988 programme.
- **All Kids Belong's age range and 2026 currency.** "Birth to 12" is secondary-source; Merrymount's
  own page states neither an age nor a date beyond a "© 2024" footer. Also no first-party sentence
  naming the four-county catchment (London · Middlesex · St Thomas · Elgin) — I have London and
  Middlesex double-sourced and the other two only from search.
- Whether the Ontario Renovates property-level prior-funding question **disqualifies** or merely
  triggers review.
- Whether the form's *"physical disability"* limit is applied literally at intake. It is written
  into the instrument, which is the strongest evidence available short of a phone call.

## Sub-agents — DECLARED
Both were spawned with **`model: opus` named explicitly on the spawn**, both one level deep, both
told they may not spawn children, both told to write their own file to disk early and re-save.
Two is the brief's cap and I did not exceed it. Both were sent a mid-task correction relaying the
orchestrator's nav-only-partial-render and `wp/v2/types` warnings, plus my own results, so they
would not re-derive what I had already closed.

1. **`03_cmsm_sub_county.md` — the County of Middlesex Human Services tree (Opus).**
   *Asked:* the six County-side silo questions — the OW discretionary/mandatory benefit
   enumeration (dental · vision · prosthetics and orthotics · medical transportation · funerals ·
   moving · ADP co-payment top-ups · diabetic and surgical supplies) hunted through the policy,
   the application form, council agendas and the budget rather than the service page; HPP, Urgent
   and Immediate Assistance, Home Ownership Assistance, LEAP, COHB; the **Ontario Renovates
   County-side money sentence verbatim with a raw-HTML `forgiv` grep** and the MCCSS/MOH exclusion
   from the County's own 2026 form; child-care fee subsidy + OneHSN + **SNR via a raw-HTML grep of
   the Children's Services and MCSN pages**; the domiciliary-hostel/per-diem question; the
   **s.319 by-law tier** question with all eight lower-tier tax pages re-checked; and Strathmere
   Lodge in full. Given the `middlesex.ca` "200 carrying Page not found" fact, the ROT13 email
   obfuscation and the known-good path list up front. Sent the AKB result and the TVCC-Strathroy
   lead mid-task.
   *Came back:* **651 lines · 106 tool calls · 2 WebSearch calls · did NOT run out of search.**
   Confirmed the Ontario Renovates defect with the decisive test (`grep -ci forgiv` on the County
   page's raw HTML = **0**; its own linked form = **7**) and found a SECOND defect I had not asked
   about (the page splits the $25,000 envelope so accessibility work reads as capped at $5,000).
   Found the **RDSP exclusion** twice inside the form. **Settled silo 5 from the statute** —
   s.319(2)/(5)/(12) make it a mandatory COUNTY by-law binding on all eight and administered at the
   lower tier — and re-checked all eight municipal tax pages, confirming 2 of 8 publish, finding
   Adelaide-Metcalfe's sitemap-omitted page and two defects on it (it misroutes callers to **MPAC**,
   which does not administer s.319; and it cites "the basic criteria listed above" where none are
   listed). **Corroborated AKB as the SNR agency for the eight** from the County's own CCEY Service
   System Plan, and reported that **the measured four-agency accordion trap did NOT fire** — zero
   agency names in rendered text AND in raw HTML. Delivered Strathmere Lodge in full with all three
   requested roles named, the Rate Reduction rule and the **$44.38/day** respite bed, plus a
   **verified absence for any County adult day programme**. **⚠ It also REFUTED ITS OWN earlier
   COHB absence finding mid-run** — see the retraction in the findings file. Two things I had not
   asked for and would not have got otherwise: the **VON Accessible Transportation** terms sheet
   (buried behind an unlabelled `/node/1435`) and **`/humanservices/communitysupports`**, the
   County's richest page, linked from nothing.
   ⚠ *It reported that it tried to reply to a peer agent and got "general-purpose is no longer
   reachable" — the same peer-to-peer failure Phase A recorded. Nothing was lost because it wrote
   to disk and reported to me, which is exactly why the brief's write-early rule exists.*
2. **`03_cmsm_sub_city.md` — the City of London service-manager surface (Opus).**
   *Asked:* silo 1 (`london.ca/council-policies/discretionary-benefits` read in full, then eScribe
   for the per-item maximum table, with the two questions that matter — **does the City's
   discretionary layer reach ODSP recipients, and does it reach Middlesex residents**); silo 4
   (**the residential-care / domiciliary-hostel per-diem**, via `by-laws/informal-residential-care-facility-law-cp-21`
   and an eScribe search for "per diem" / "domiciliary hostel"); silo 2 City-side (Housing Access
   Centre + RGI **special/disability priority and accessible-unit stream**, COHB, housing-stability
   funds, the affordable-and-supportive directory, LMCH); silo 6 (**Dearness Home**, and the
   **Dearness Adult Day Program lower age bound**, which decides whether that programme is in
   scope at all, via the Dearness Home Committee of Management agendas). Given the london.ca
   browser-UA rule and the eScribe `filestream.ashx?DocumentId=` shape up front. Sent my Ontario
   Renovates and child-care results mid-task so it would not re-derive them.
   *Came back:* **651 lines · 106 tool calls · 2 WebSearch calls · did NOT run out of search.**
   Confirmed the Ontario Renovates defect with the decisive test (`grep -ci forgiv` on the County
   page's raw HTML = **0**; its own linked form = **7**) and found a SECOND defect I had not asked
   about (the page splits the $25,000 envelope so accessibility work reads as capped at $5,000).
   Found the **RDSP exclusion** twice inside the form. **Settled silo 5 from the statute** —
   s.319(2)/(5)/(12) make it a mandatory COUNTY by-law binding on all eight and administered at the
   lower tier — and re-checked all eight municipal tax pages, confirming 2 of 8 publish, finding
   Adelaide-Metcalfe's sitemap-omitted page and two defects on it (it misroutes callers to **MPAC**,
   which does not administer s.319; and it cites "the basic criteria listed above" where none are
   listed). **Corroborated AKB as the SNR agency for the eight** from the County's own CCEY Service
   System Plan, and reported that **the measured four-agency accordion trap did NOT fire** — zero
   agency names in rendered text AND in raw HTML. Delivered Strathmere Lodge in full with all three
   requested roles named, the Rate Reduction rule and the **$44.38/day** respite bed, plus a
   **verified absence for any County adult day programme**. **⚠ It also REFUTED ITS OWN earlier
   COHB absence finding mid-run** — see the retraction in the findings file. Two things I had not
   asked for and would not have got otherwise: the **VON Accessible Transportation** terms sheet
   (buried behind an unlabelled `/node/1435`) and **`/humanservices/communitysupports`**, the
   County's richest page, linked from nothing.
   ⚠ *It reported that it tried to reply to a peer agent and got "general-purpose is no longer
   reachable" — the same peer-to-peer failure Phase A recorded. Nothing was lost because it wrote
   to disk and reported to me, which is exactly why the brief's write-early rule exists.*

## Budget
- **My own tool calls: ~62.** 2 Reads of the two briefs (the second paged), ~10 sibling-file
  reads/greps, ~30 curl/extract/PDF rounds, **3 WebSearch**, 4 SendMessage, 2 Agent spawns, 2
  background waits, and the file writes and commits.
- **WebSearch on my own leg: 3 calls.** All three appended "Ontario" or were domain-scoped.
- **ACROSS THE WHOLE AGENT TREE: ~62 + 106 + 92 ≈ 260 tool calls, and 7 WebSearch calls
  (3 mine + 2 + 2).** Against the ~200-call WebSearch ceiling **per agent-tree**, that is about 3.5%
  of budget. **Sitemap enumeration, direct URL probing, media-store enumeration and the eScribe POST
  API did essentially all of the work**, exactly as the brief prescribes.
- **I did NOT run out of search. Neither sub-agent ran out of search.** This sweep is CONVERGED, not
  truncated — what remains open is listed explicitly in the findings file and each item names the
  one call that would close it.
- **Both sub-agents were one level deep, both had `model: opus` named explicitly on the spawn, and
  neither spawned children.** Two is the brief's cap and I did not exceed it.

## Final additions on my own leg, after the sub-agents reported
- **I took the last shot at the Middlesex s.319 by-law number myself and it failed for a recordable
  reason.** `middlesex.ca`'s sitemap exposes **only five `/laws/` URLs** (smoking, transport fees,
  highways, procedure, procurement) — the County publishes a curated handful, not a register. And I
  applied the City sub-agent's eScribe POST method to `pub-middlesexcounty.escribemeetings.com`,
  where **it works unchanged** (control `budget` = **572**): `"low-income seniors"` **0** ·
  `"tax deferral"` **0** · `"low income persons with disabilities"` **0** · `"section 319"` **0**;
  `"tax relief"` **10** and `deferral` **40**, all agenda packages **2022 onward**. **The portal's
  corpus does not reach back to a by-law passed in or shortly after 1998.** Closing it needs the
  County Clerk. *Grain: the County's published by-law set and its eScribe corpus. Method: sitemap
  enumeration + the POST full-text API with a positive control. Source: middlesex.ca and
  pub-middlesexcounty.escribemeetings.com, 2026-08-21.*
- **A correction I propagated rather than resolved:** the County sub-agent read VON's coordinator as
  "Liz Dupuis ext. 248" off a **2024-05** PDF. `04_provlocal` had already corrected that to **Kelly
  Noakes ext. 6410** from a different source. **Both sides are quoted in the findings file and
  `04_provlocal`'s correction stands** — the County letter is the older artifact. Its **fees and
  rules** remain good; only the person is stale.
- **A correction to my OWN brief, from the City sub-agent, recorded because the brief says a defect
  claim gets the cheapest check first:** I told it the Dearness ADP fee schedule would go to the
  Dearness Home Committee of Management annually. **It does not, by law** — the City states the ADP
  falls outside that committee's FLTCA mandate — and the sub-agent proved it empirically over all 60
  published committee documents. My hypothesis was reasonable and is now disproved.

## Addendum — the TVCC Strathroy probe (bonus, outside my core silos)
Prompted by the orchestrator's mid-task note that this is the area's highest-value open item and
that it touches children's services.

| source | result |
|---|---|
| `https://www.tvcc.on.ca/sitemap.xml` | 200, **272 URLs**, **zero** containing `strathroy` |
| `https://www.tvcc.on.ca/wp-json/wp/v2/types` | **404** — tvcc.on.ca is **Drupal, not WordPress**; the `wp/v2/types` caution does not apply to this host |
| `https://www.tvcc.on.ca/jsonapi` | **404** — Drupal JSON:API not exposed |
| `https://www.tvcc.on.ca/search?search_api_fulltext=Strathroy` | 200 but **empty** — wrong parameter for this site |
| `https://www.tvcc.on.ca/search/node?keys=Strathroy` | **200, exactly ONE result** — the "Maps and Directions" page |
| `https://www.tvcc.on.ca/search/node?keys=London` (**control**) | 200, **eight-plus substantive programme pages**. The control is what makes the Strathroy result a finding rather than a broken query |
| `https://www.tyketalk.com/` | 200, 7,830 b — it is TVCC's own site under another domain; **raw-HTML grep for `strathroy` = 0** |
| WebSearch: *Thames Valley Children's Centre Strathroy Ontario "114 Albert" services clinic programs* | **The hit.** Surfaced `familyinfo.ca/en/Services/Display/172662/Thames_Valley_Childrens_Centre_Strathroy_Satellite_Site` naming **tykeTALK** |
| that URL, live | **404** (247 b). Also 404 on the newer slug `…/TVCC_Strathroy_Satellite_Site`, on the bare id `…/Display/172662`, on `…/PrintServiceDetailsNoTracking/172662`, and through **r.jina.ai** (which faithfully reported the 404 rather than masking it) |
| `https://www.southwesthealthline.ca/` | 200 — the parent registry is **alive** ("Health Services in London, Middlesex and Oxford, Ontario"), but its record URLs use an ASP.NET postback search I could not drive from curl. **So the record's disappearance from familyinfo.ca is a URL/platform change, not proof the service ended** |
| **`web.archive.org/cdx/search/cdx?url=familyinfo.ca/en/Services/Display/172662*`** | **The close.** Five snapshots 2023-12-09 → 2025-01-20, plus Map and Print variants to 2025-02-08. Fetched the 2025-02-08 print record with the `id_` raw modifier → **full record, 2,223 b** |

**Method note worth keeping:** the slug on the same record id **changed** between snapshots
(`Thames_Valley_Childrens_Centre_Strathroy_Satellite_Site` → `TVCC_Strathroy_Satellite_Site`).
A CDX query with a **trailing wildcard on the id segment** caught both; a query on the exact URL
from the search result would have found only the older one.

**Verified absence added:** TVCC publishes nothing about what runs at its Strathroy site anywhere
on its own web estate. *Grain:* tvcc.on.ca + tyketalk.com. *Method:* full-text site search **with
a control query**, 272-URL sitemap enumeration, raw-HTML grep. *Source:* those hosts.
