# Waterloo — modality `03_cmsm` — HUNT RECORD
Agent model: **Opus** (named explicitly on this arm). Date 2026-08-21. Ran ~2 hours.
Findings file: `03_cmsm.md`. Sub-agent files: `03_cmsm_subA_tax.md`, `03_cmsm_subB_children.md`.

## Method
Walked the Service System Manager's own site silo by silo. Lead was **direct URL probing +
sitemap + nav-href enumeration**, not search. Every page fetched with
`curl --compressed -L -A "<desktop Chrome UA>"` into a per-agent scratch directory
(`…/scratchpad/cmsm/`, namespaced — never bare `/tmp`), saved as raw HTML, then extracted with a
local Python extractor that (a) isolates `<main>`, (b) **converts `<button>`/`<summary>`/`<div>`
to line breaks so collapsed-accordion bodies survive**, (c) inlines every `href`. Accordion
content is in the markup; the extractor reads it. **This is why the biggest find in this modality
was reachable at all.**

## The accordion trap — CONFIRMED LIVE, and it held the single best find
The Region of Waterloo runs Umbraco (robots.txt disallows `/umbraco/`, `/bin/`, `/views/`;
asset paths carry `uSkinned` and `sitebuilder-css-bundle`). Its accordions ship collapsed with the
body present in the HTML.
- **`…/public-health/dental-health/access-dental-care/`** — the visible page is generic
  "how to find a dentist" advice. **Accordions 7 and 8 of 8** carry the ODSP discretionary dental
  top-up, the dependent-adult-child route, the emergency dental benefit for people on NO
  assistance, and the OW↔CDCP stacking rule. A rendered-text read of the top of that page finds
  none of it.
- **`…/apply-for-community-housing/`** — every special-priority category, all three "other rental
  assistance" programmes (COHB, BBFP) and the whole FAQ are in accordions.
- **`…/garbage-and-organics/garbage/curbside-waste-support/`** — the eligibility prose for both
  disability programmes is in a 10-item FAQ accordion.
- **`dsontario.ca/funded-services`** — the entire county-by-county agency register is in
  accordions inside an 18KB page.

## The sitemap is INCOMPLETE — nav-href enumeration found pages it omits
`https://www.regionofwaterloo.ca/sitemap.xml` → 200, 37,863 bytes, **1,245 unique URLs**.
`robots.txt` advertises `/sitemap-xml/` instead — fetched, **byte-identical**, same 1,245.
Diffing the sitemap against the 437 hrefs on a single interior page surfaced **live service pages
absent from the sitemap**:
- `…/employment-and-financial-supports/housing-assistance/` (200) — alias of the renters/homeowners landing page
- `…/garbage-and-recycling/garbage/medical-waste-disposal/` → **301** → `…/garbage-and-organics/garbage/curbside-waste-support/` — **the Curbside Waste Support programmes are not in the sitemap under either path.** Found only via the `/programs-and-services/accessibility-supports/` page.
- `…/long-term-care/community-programs-for-older-adults/homemaking-support/` — a **second live path** for the homemaking page (sitemap only has `/seniors-and-long-term-care/…`)
- `…/public-health/pregnancy-parenting-and-child-health/growth-development-parenting/parenting-and-substance-use/` — a second live path
- Legacy `/en/*.aspx` URLs still resolve: `…/en/living-here/ontario-works.aspx` returned **200 with a byte count identical to the new-path page** (229,124) — rewritten, not redirected. So an old link in a directory record will not 404 and will not look stale.
**Lesson for this wave: on this CMS a sitemap-only sweep misses disability programmes.**

## Every source and query, INCLUDING the empty ones

### Region of Waterloo pages fetched (all `curl --compressed -L`, all verified BY BODY, not status)
| page | HTTP | bytes | note |
|---|---|---|---|
| `/sitemap.xml` | 200 | 37,863 | 1,245 URLs |
| `/sitemap-xml/` | 200 | 37,863 | identical |
| `/robots.txt` | 200 | 222 | Umbraco disallows |
| `…/employment-and-financial-supports/` | 200 | 226,940 | |
| `…/ontario-works/` | 200 | 229,124 | **who must apply in person** incl. discretionary benefits |
| `…/ontario-works/after-applying-for-ontario-works/` | 200 | 227,944 | **the OW benefit list**; May-2025 overpayment rule |
| `/en/living-here/ontario-works.aspx` | **200** | 229,124 | legacy path still served |
| `…/welcome-spaces/` | 200 | 224,095 | three sites; phone hours 9–3 |
| `…/financial-support-for-renters-and-homeowners/` | 200 | — | |
| `…/housing-assistance/` | 200 | 223,702 | **not in sitemap** |
| `…/funding-for-home-repairs/` | 200 | 225,290 | **Ontario Renovates** |
| `…/help-paying-rent/` | 200 | 223,801 | Starling; emergency rent |
| `…/utility-bill-help/` | 200 | 223,795 | **WREAP income table** |
| `…/housing-and-shelter/` | 200 | 226,997 | |
| `…/apply-for-community-housing/` | 200 | 286,911 | **HILs by municipality; COHB; BBFP** |
| `…/apply-for-community-housing/living-in-community-housing/` | 200 | 240,428 | |
| `…/help-to-find-and-keep-a-home/` | 200 | 228,050 | **still says "Lutherwood" 3×** |
| `…/help-to-find-and-keep-a-home/housing-support-programs/` | 200 | 227,309 | **Supportive Housing / PATHS** |
| `…/emergency-shelters-and-transitional-housing/` | 200 | 257,012 | **BridgeCare medical-needs shelter**; per-shelter accessibility |
| `…/public-health/dental-health/` | 200 | 226,633 | |
| `…/public-health/dental-health/access-dental-care/` | 200 | 239,604 | **⭐ the accordion find** |
| `…/garbage-and-organics/garbage/curbside-waste-support/` | 200 | 241,097 | via 301, **not in sitemap** |
| `/programs-and-services/accessibility-supports/` | 200 | 224,532 | the hub that pointed at curbside |
| `…/accessibility-supports/accessible-taxi-services/` | 200 | 222,429 | |
| `…/seniors-and-long-term-care/community-programs-for-older-adults/` | 200 | 224,172 | |
| `…/community-programs-for-older-adults/homemaking-support/` | 200 | 222,710 | **⭐ HSSP — no age gate** |
| `…/community-programs-for-older-adults/sunnyside-supportive-living/` | 200 | 223,278 | 55-with-mental-health rule |
| `…/community-programs-for-older-adults/dementia-programs-and-services/` | 200 | 227,329 | loaded, not written up |
| `…/sunnyside-home-long-term-care/` | 200 | 276,077 | 263 residents |
| `…/children-and-youth/…/planning-access-and-inclusion/` | 200 | 251,329 | handed to sub-agent B |
| `…/children-and-youth/…/help-paying-for-child-care/` | 200 | 286,865 | handed to sub-agent B |
| `…/public-health/…/children-with-special-needs/` | 200 | 226,976 | handed to sub-agent B |
| `…/news…/region-and-wrdsb-agree-to-closure-date-for-elmira-children-s-centre/` | 200 | 76,853 | **2021: Region EXITED direct child-care operation** |

### PDFs pulled and extracted locally with pypdf
| doc | HTTP | bytes | pages | yield |
|---|---|---|---|---|
| Ontario Renovates **Fact Sheet** `/media/z4lmvbaj/…-or_ontario_renovates_-_fact_sheet.pdf` | 200 | 293,142 | 7 | **the entire programme** — income table, ODSP/OW income bypass, $5,000 non-repayable grant, death-of-owner default, the deadline contradiction. **Version 3, 2026-05-22.** |
| Ontario Renovates **Application Form** `/media/5ipavyaj/…` | 200 | 361,070 | — | pulled, corroborative |
| KPMG **Service Review Appendix A — Service Profiles** `/media/qjlb5azi/…` | 200 | 2,104,514 | **191** | **⭐ the discretionary-benefits ITEM LIST** (2019) |
| **Community Services Committee agenda 2017-09-12** `calendar.regionofwaterloo.ca/Council/Detail/…/SA2017-0912.pdf` | 200 | 8,659,371 | **309** | **⭐ discretionary structure + finances**; WREAP's four funding pots; after-hours service; Red Cross protocol |

### Off-site probes
| host | result |
|---|---|
| `dsontario.ca/funded-services` | **200**, 18,340 — county register (see findings) |
| `r.jina.ai/https://www.dsontario.ca/funded-services` | **403** — proxy blocked where direct curl worked. **Inverse of the usual pattern; worth remembering.** |
| `tcmhomes.com` | 200, 12,016 — Tri-County Mennonite Homes (Aldaview) |
| `sdrc.ca` | 200, 39,699 |
| `eafwr.on.ca` | 200, 406,847 |
| `elmiradcl.com` | 200, 12,306 |
| **`kwhab.ca` (apex)** | **522 Cloudflare "Connection timed out"**, 7,212 |
| **`www.kwhab.ca`** | **200**, 18,944 — same org. **The failure is the apex host, not the organisation.** |
| `web.archive.org/cdx/…?url=kwhab.ca` | 200s at 2026-03-13, 04-21, 05-08, **06-06** — independent liveness |
| `pclkw.org` | 200, 205,088 |
| `sunbeamcentre.com` | 200 → **redirects to `sunbeamcommunity.ca`** (register URL stale) |
| `communitylivingcambridge.ca` | 200, 8,049 |
| **`ilcwr.org`** | 200 → **redirects to `ilwr.ca`** — org rebranded to **Independent Living Waterloo Region**; the Region's live page still links the dead brand |
| `traverseindependence.ca` | 200, 84,238 |
| `here247.ca` | 200, 19,569 |
| `forms.regionofwaterloo.ca/` (root) | **200 but redirects to `www.regionofwaterloo.ca/`** — the forms host serves only deep paths, no browsable index. The two deep paths I have (`/Waste-Management/Assisted-Waste-and-Medical-Exemption`, `/External/Community-Services/Housing/Housing-Services-Contact-Form`, `/External/Community-Services/Internal-Review`) came from page links, not enumeration. **Unexplored surface.** |

### Dead ends and empty results — recorded because a truncated sweep must be distinguishable
- **`/search/?q=discretionary+benefits`** → 200, 17,769 bytes, **body contains no results** — only
  chrome and a list of the seven municipality websites. **Region site search is JavaScript-only.**
  (A byte-count check would have passed this. The content I came for was absent — the finder
  brief's nav-only-partial-render rule applied and caught it.)
- `/en/search.aspx?q=discretionary` → **404** (61,773 bytes — the 404 page is BIG; do not read
  size as success on this host).
- `/sitemap.xml.gz` → **404**.
- **`pub-regionofwaterloo.escribemeetings.com/`** → 200, 43,411, but the whole UI is ASP.NET
  `__doPostBack` — `SearchResult.aspx?Keywords=…` and `Search.aspx?q=…` both **404**. **eSCRIBE
  full-text search is not reachable by URL on this instance.** I reached council documents through
  `calendar.regionofwaterloo.ca/Council/Detail/<meeting-slug>/<doc>.pdf` instead, which does work.
- The news URL Google surfaced for **"Ontario Works benefits will be changing"**
  (`/Modules/News/index.aspx?feedId=…&newsId=02a718dc-…`) → **404**. Legacy news module retired.
  **I could not read that item.** It is the one lead most likely to describe a benefit change and
  it is unresolved — see Unsettled.
- Searching for a **Waterloo domiciliary hostel / residential-services-home per-diem** returned
  **only Ottawa** results (Ottawa's Residential Services Homes, its open-data set, its 211 record).
  No Waterloo equivalent surfaced from any angle.

### WebSearch calls: **4** (all with "Ontario" appended, per the brief)
1. `Region of Waterloo Ontario Works discretionary benefits dental vision prosthetics funeral Ontario`
2. `"Region of Waterloo" discretionary benefits policy Ontario Works medical transportation ADP co-payment Ontario`
3. `discretionary benefits Ontario Works eyeglasses dentures hearing aids Waterloo Region Ontario` (domain-restricted to regionofwaterloo.ca / escribemeetings.com) → surfaced Access Dental Care, the 2017 agenda and the KPMG report — **the three most valuable sources in this run**
4. `"Region of Waterloo" domiciliary hostel OR "residential services" per diem … Ontario` → empty for Waterloo
5. `Waterloo Region council report discretionary benefits schedule vision care funerals moving costs Ontario` (domain-restricted) → the KPMG service-profiles PDF
(Five queries; four distinct rounds.)

## VERIFIED ABSENCES

1. **The Region of Waterloo publishes no Community Services presence in any of its four
   townships.**
   *Grain:* the Region's own website — the complete 1,245-URL sitemap plus all 28 Community
   Services pages loaded. *Method:* (a) full sitemap enumeration grepped for every township and
   township-settlement name — **26 hits, all water/wastewater, road-and-bridge, library-branch or
   land-development**, none a service page; (b) raw-HTML grep across all 28 fetched pages —
   **exactly 16 hits per page, which is the site-wide footer**, the sole exception being the
   community-housing page at 20, where the four extras are the income-limit table heading
   "Wellesley, Wilmot Township"; (c) a sitemap grep for `rural|mobile|outreach|township|satellite`
   returned only two 2021 COVID mobile-vaccination news items. *What would refute it:* an
   unpublished outreach schedule confirmed by phone to 519-883-2100. **I did not phone.**

2. **No discretionary-benefits schedule, amount, cap or deductible is published anywhere on
   regionofwaterloo.ca.**
   *Grain:* the Region's own website. *Method:* full sitemap enumeration (no discretionary-benefits
   URL exists), nav-href enumeration of the whole Employment and Financial Supports section, and
   the site's own search (JS-only, unusable). The item list exists only in a **2019** consultant
   report and a **2017** council agenda. *This is an absence of PUBLICATION, not of the programme*
   — the programme is confirmed live by two 2026-current pages.

3. **"Prosthetics" and "moving costs" appear in no Waterloo source I reached** — not in the 2019
   item list, not in the 2017 report, not on any live page. **This is NOT a verified absence** (no
   source states Waterloo does not fund them) and I am recording it as *unfound*, not as *absent*.

4. **The DSO register lists no children's access centre for DSO Central West / Waterloo**, where
   the DSO Hamilton-Niagara block does carry one. *Grain:* `dsontario.ca/funded-services`, that
   page only. *Method:* full accordion extraction of all DSO region blocks. One register is not the
   network — this does not mean Waterloo has no under-18 access point.

## Corrections / discrepancies found — BOTH SIDES quoted, per the brief
1. **Ontario Renovates deadline — three dates, two of them in the same PDF.** Web page: "apply
   **before December 1**". Fact sheet p1: "apply **before November 15, 2026** and have a signed
   agreement by December 15, 2026". Fact sheet p2: "Deadline to submit application is
   **December 1, 2026**." *Both sides are Region of Waterloo, both live 2026-08-21.*
2. **Homemaking waitlist — two Region pages, two numbers.** `…/homemaking-support/`: "approximately
   **2–3 years**". `…/help-to-find-and-keep-a-home/`: "about **three to four years**". The same two
   pages also disagree on the service list (the second includes **grocery shopping**).
3. **Ontario Renovates Cambridge drop-off postal code.** Home-repairs page: "150 Main St.,
   Cambridge, ON **N1R 6R1**". Welcome Spaces page and Phase A: "150 Main Street, Cambridge, ON
   **N1R 6P9**". Same street address, two postal codes on two Region pages.
4. **Ontario Renovates phone.** Web page: **519-575-4400**. Fact sheet: "call the Region at
   **519-575-4821**". Both live, both first-party. The fact sheet number is the programme-specific
   one.
5. **The Region's site is mid-rebrand and half-applied.** `…/help-to-find-and-keep-a-home/` says
   "**Lutherwood** is a non-profit agency…" and "**Lutherwood** Housing advisors" three times
   while linking `starlingcs.ca`; the sibling page `…/help-paying-rent/` says "**Starling Housing
   Services**" throughout. A family told to look for Lutherwood will not find that name on the
   destination site.
6. **The Region links a dead brand for physical-disability supportive housing** —
   `http://www.ilcwr.org/` (Independent Living Centre of Waterloo Region), which redirects to
   `ilwr.ca` (**Independent Living Waterloo Region**). The routing page 200s; its destination has
   moved on. *Exactly the "check a routing page's DESTINATION, not that it 200s" case.*
7. **The DSO register's own Waterloo links are decaying** — `sunbeamcentre.com` redirects to
   `sunbeamcommunity.ca`, and the Karis link is the malformed `http://wwhttps//karis.org/home/`.
   Register = STRONG for existence, **WEAK for currency**, as the brief says.
8. **Community-housing income limits contain a published anomaly** — Wellesley/Wilmot 3-bedroom
   **$42,000** is LOWER than 2-bedroom **$56,000**. Transcribed as found; **not corrected.**
9. **Two Caredove links on the Region's homemaking page carry `?utm_source=chatgpt.com`.** Recorded
   as found. Strip the parameter; and a verifier should confirm the destinations are intended.

## Sub-agents — 2, one level deep, model named explicitly on both spawns
### Sub-agent A — **Opus** — the seven property-tax-deferral front doors
*What I asked:* the per-municipality application route for all seven lower tiers (page URL + load
status, form URL, phone, email, address, whether the page names it as REGIONAL, the stated
deadline, anything additional of the municipality's own), plus whether By-law 98-048's 1998/2001
thresholds are still administered as written. Briefed with the Phase A closure verbatim so it
would build rather than redo, with Cambridge flagged as the open one, with the accordion hazard
(including "a tax deferral in accordion 9 of 10"), the `forms.<town>.ca`-not-in-sitemap hazard,
the `curl -L` 301-body hazard, the read-the-policy-and-the-form rule, the append-"Ontario" rule,
the both-sides correction rule, a mandatory `grep` against `data/` before flagging, a **25-call
WebSearch cap**, and an unconditional write-early instruction to
`03_cmsm_subA_tax.md`.
*What came back* (reported: **~35 tool calls, ~2,975 pages + 6 PDFs + 8 sitemaps swept,
2 of its 25 WebSearch cap, did not run out of search, spawned nothing**), written to
`03_cmsm_subA_tax.md` — **that file is authoritative over this summary**:
- **Only FIVE of the seven front doors exist in public.** Kitchener, Waterloo, Wellesley, Wilmot
  and Cambridge publish something; **North Dumfries and Woolwich publish nothing at all** —
  verified by whole-site sweeps (North Dumfries **183 pages + 600 PDF names**, Woolwich
  **162 pages + 399 PDF names**), with zero empty bodies. The programme still binds those two
  municipalities; it is the **published route** that is missing, so a family there must phone
  cold: **North Dumfries 519-632-8800** · **Woolwich 519-669-1647 / tax@woolwich.ca** (named
  staff: Treasurer Colm Lynn ext. 6026, Manager of Revenue Teresa Armstrong ext. 6016).
- **Two live application forms located**, both off the service page:
  **Kitchener** `kitchener.ca/media/nd4l52nn/fin_rev_tax_deferral_application.pdf` (+ policy
  `/media/1dxbqfqq/fin_rev_tax_deferral_policy.pdf`) and **Waterloo**
  `media-002-ca.cdn.govstack.com/waterloo-013-ca/media/phqf5brl/tax-deferral-application.pdf`.
  **Wellesley's policy is served only from the CMS ORIGIN host**,
  `wellesley-017-ca.govstack.com/media/kqzhqide/regional-tax-relief.pdf` — exactly the
  origin-host hazard in the brief.
- **Cambridge — the open one — is answered: it DOES participate**, and the content sits **in a
  collapsed accordion** on `cambridge.ca/resident-services/taxes/`, while the
  `/property-tax-account-billing/` page Phase A checked genuinely carries none. **Cambridge is
  also the one municipality that does NOT present it as regional** — it frames it as "programs
  the City of Cambridge offers" — and it states **no deadline**, only "once the City issues the
  final tax bills". 519-623-1340 / servicecambridge@cambridge.ca / 50 Dickson St.
- ⚠ **Wilmot's page mislabels the POLICY as an application form.** No application form exists there.
- **Only Kitchener states the November 1 deadline on its page.** Waterloo and Wellesley carry it in
  the PDF only; Wilmot and Cambridge state none.
- **THRESHOLD VERDICT: still administered as written — no drift.** Triple-sourced, both sides
  quoted: policy §4 "the first **3.0%** … deferrals where the impact exceeds **$50.00**"; the
  **live Kitchener form** computes "(d) Owners cost (First 3% = 3% of previous year tax) …
  (e) *must exceed $50.00*"; the **live Waterloo form** repeats it. The policy self-dates its last
  amendment: "amended **June 27, 2001**." The **ODSP limb carries no age condition** — the 65 floor
  sits only in the GIS/senior limb, and the disabled-person stream requests no proof of age.
- **New eligibility material Phase A did not carry:** 1-year prior ownership · principal residence ·
  **arrears block it** · one dwelling only · prorated in 2–6-unit buildings · and **the spouse of an
  eligible person may be the applicant**, with spouse defined to include one-year cohabitation and
  co-parenthood — **so a caregiving spouse on title qualifies.**
- It independently found **WREAP** and greped it to 0 hits in `data/` and 0 in the pool —
  **corroborating my own WREAP find from a different page.**
- Its unsettled: the Region's eScribe agenda archive has JS-only full-text search, so a browser
  agent should search it for "98-048" (it rates the risk low: three municipalities serve the
  identical 2001-dated policy and two live forms compute the same numbers); and it flags — without
  asserting — that **the policy triggers relief only in a REASSESSMENT year, and Ontario's
  reassessment cycle has been postponed since 2016**, which could make the deferral dormant in
  practice. That is a significant caveat for row-writing and it is correctly left open.
- **Process note it volunteered, worth propagating:** its first sweep regex returned **zero hits for
  Wellesley** — a municipality it had already manually confirmed carries the programme — because
  Wellesley's wording ("tax relief for low income seniors and/or disabled persons") matched none of
  its terms. It caught this and re-grepped every cached dump with a wider **14-term fixed-string
  list** before recording any absence. **All three of its absences rest on the second pass. Had it
  trusted the first, it would have shipped a false absence.**

### Sub-agent B — **Opus** — Children's Services / Special Needs Resourcing
*What I asked:* every SNR/resource-consultation agency serving Waterloo Region with municipalities
covered, eligibility verbatim, cost, intake route and contacts; child-care fee subsidy depth
including any special-needs extension past 12 and the CWELCC interaction; EarlyON operators
especially any township site; and the Region's Public Health child-development streams' local
delivery agents. Briefed with the **measured Durham finding** (a regional page showed one of four
SNR agencies in the visible flow, the rest HTML-only — grep raw HTML), the accordion hazard, the
read-eligibility-not-the-label rule, the read-the-policy-and-the-form rule, the parked-domain
body-not-status trap, `curl --compressed -L`, append-"Ontario", the sitemap-is-incomplete note, a
mandatory `grep` against `data/` with KidsAbility called out by name, a **25-call WebSearch cap**,
and an unconditional write-early instruction.
*What came back (reported: **~40–55 tool calls, 0 of 25 WebSearch used, did not run out of
search, spawned no sub-agents**), written to `03_cmsm_subB_children.md`, 835 lines:*
- **11 HIGH / 4 MEDIUM / 1 LOW-MEDIUM / 3 leads.**
- **SNR here is a TWO-agency collaborative, not a four-agency panel** — the **SNR Collaborative
  (SNRC)** = **KidsAbility** (SPOT team) + **KW Habilitation** (ELCCFR Resource Consultants,
  99 Ottawa St S, Kitchener N2G 3S8). Single access point **SNAP**, hosted at KW Hab,
  **519-514-7627 / snap@kwhab.ca**. Region-wide, all seven municipalities, **ages 0–12**,
  **no diagnosis required**, parents may self-refer. It verified this against the raw HTML of the
  Region page and all ten SNRC pages plus the print brochure — **so the Durham hidden-agency
  pattern does NOT repeat here, and that is a checked negative, not an unchecked one.**
- Best finds: (1) a **PDF-only** subsidy layer — the special/social-need referral form asks "For
  school-aged only, is the referral to support an **indefinite** need?", and states "Child Care
  Subsidy will **not** reimburse any fees charged for completing this form"; (2) SNAP's exclusion,
  in the Parent Guide PDF p.10 only — it covers licensed child care and before/after-school
  **"(except School Board operated programs)"**, so a child in a WRDSB/WCDSB extended-day
  programme is outside SNAP; (3) **EarlyON On-Site Services** on `earlyyearsinfo.ca` (`modified`
  2026-08-18) — an entire disability layer invisible from the Region's own site, including that
  **KidsAbility is the SmartStart Hub for Waterloo Region, birth–18, or 21 if in a publicly funded
  school**, plus Monarch House free LookSee developmental screening clinics, an SNR
  resource-consultant drop-in, a WRFN Family Resource Coach, and Public Health Neighbourhood Nurses.
- Answers to the questions I set: SNR **does** cover licensed **home** child care (Parent Guide
  comparison table "Special needs resources available — Yes Yes No", plus two extra consultants
  placed across all licensed home-child-care agencies); it reaches **EarlyON** only as an informal
  drop-in table, not as the SNAP tiered service; subsidy covers before/after-school and summer
  camps; **no age extension past 12** — a verified absence at region grain from four artifacts
  including the application form; CWELCC and subsidy **stack**.
- It reported unsettled: **SNR's cost to the family is never stated in words** on 10 web pages and
  2 brochures — free is near-certain but unquotable, so **do not ship the word "free"**; the
  2024 outcome of the home-child-care consultant pilot is unpublished; **`wrfn.info` returns 403
  Cloudflare to both curl and r.jina.ai** (recorded as datacentre-egress blocking, needs a
  browser); and three SNRC pages (Crisis Spaces, Subsidy Only Referral, Therapeutic Recreation
  leisure group) are **JS-only `forms.com` embeds** — names only, no eligibility, age or cost.
- Cross-modality hand-offs it made: `/workflow/waterloo-summer-camps/` carries an uncaptured dated
  change — "**Beginning September 2025, the City of Waterloo is arranging its own inclusion
  support**" (previously via the City of Kitchener) — with **0 hits** for it across the three
  `01_municipal*` files; and **SNRC's `/about/` links to `kidsability.ca/spot`, which 404s.**
- De-confliction it did on its own initiative: KidsAbility (83 hits) and KW Hab are already
  covered in `04_provlocal_subB_children.md`, so it did not re-author them; `SNRC` /
  "Special Needs Resourcing" score **0 hits** there and HBHC **0 hits across all four sibling
  files**, so its work is additive rather than duplicative.

## Tool-call count and search budget
- **Approximately 55 tool calls by me** — ~30 curl fetch/probe batches (covering ~50 distinct
  URLs), 4 local PDF extractions, ~10 extractor/grep passes, 5 WebSearch, 2 sub-agent spawns,
  and the file writes.
- **I did NOT run out of search.** I used **5 WebSearch calls**. Sub-agent B reported **0 of its
  25-call cap** and explicitly did not run out. Sub-agent A's usage is in its own file.
  Tree total is far under the ~200-call ceiling, and **search was not the limiting factor in this
  modality — direct probing and PDF extraction did nearly all the work.**

## What I could not settle
1. **No current discretionary-benefits schedule with amounts.** The item list is 2019 (KPMG); the
   finances are 2016. The 2017 report itself flags a coming report on "**strategies to reduce
   spending** of the Discretionary Benefits", so limits have probably tightened. **Do not ship
   dollar figures.** Next step: an ATIP/records request, or a phone call to 519-883-2100 option 1.
2. **`ADP co-payment top-up` is not confirmed for Waterloo** under that name. "Assistive devices"
   and "mobility aids" are the published wording. Do not write an ADP-co-pay row on this evidence.
3. **"Ontario Works benefits will be changing"** — a Region news item Google still indexes; its URL
   **404s** (retired news module). Unread. Highest-value single unread artifact in this modality;
   try Wayback CDX on `regionofwaterloo.ca/Modules/News/*`.
4. **Ontario Renovates deadline** — three published dates. Must be settled by phone (519-575-4821).
5. **Homemaking waitlist** — 2–3 years or 3–4 years, two live Region pages. Settle by phone
   (519-893-8494 ext. 6342).
6. **No published list of Supportive Housing providers or buildings**, and nothing on whether a
   personal-needs allowance is paid to residents of those settings (the CHPI mechanism).
7. **`Request for Additional Bedroom Form` (`rowcas-form-f027`) not opened** — its eligibility
   prose is the likely route to a bedroom for equipment or an overnight attendant. Cheap next step.
8. **`forms.regionofwaterloo.ca` is an unexplored surface.** Its root redirects away; I only have
   three deep paths taken from page links. There may be more application forms there than the
   website exposes.
9. **The 2019 phrase "Low Income individuals residing independently in the Region"** — on its face
   this excludes people in supervised settings from discretionary benefits. Unverified against any
   current policy.
10. **I did not phone anyone.** Several of the items above are one phone call each.

## Late additions after the sub-agents reported
- **`rowcas-form-f027-request-for-additional-bedroom-form.pdf`** — opened after all. 200,
  218,010 bytes, Document Number 4391298 Version 2. It carries three exhaustive disability grounds
  and three exclusions (non-remitting conditions only; **scooters/outside mobility aids excluded**
  from the equipment ground; **a live-in caregiver cannot be a relative**) that appear on **no web
  page**. Written up in the findings file. Unsettled item 7 is now CLOSED.
- Sub-agent A's WREAP find and mine were reached from **different pages** and agree — the
  strongest corroboration in this run.
- Sub-agent A's tax-silo output **supersedes** anything in this file about the seven front doors;
  read `03_cmsm_subA_tax.md`.
