# Durham — modality 03_cmsm — hunt record

Agent: **Opus**, named explicitly. Ran 2026-08-21, roughly 2 hours wall clock.
Approx. **95 tool calls by me** (≈55 `curl`/fetch invocations, many batching several URLs;
~10 local Python extractions; 2 WebSearch; file writes and 6 commits), plus two sub-agents.

## Method — how the durham.ca surface was actually walked

1. **Sitemap enumeration, not site search.** `https://www.durham.ca/sitemap.xml` — HTTP 200,
   **66,161 bytes, 2,407 `<loc>` entries**. `robots.txt` (200) disallows only `/bin/ /config/
   /install/ /umbraco/ /views/ /members-area/` and points at `/sitemap-xml/`. Stripped the
   1,100 `/news/posts/` entries → **1,307 real pages**, then filtered by silo.
2. **Every page fetched with `curl --compressed` and a real Chrome User-Agent.** Sizes recorded
   per page; typical durham.ca page is 130–195 KB.
3. ⚠ **Verified by the presence of the content I came for, not by byte-count and not by the
   absence of a block marker.** Every page in the findings file is quoted from prose I read;
   the nav-only partial-render failure mode would have produced a page with the chrome and no
   accordion text, and every one of these carried its accordion text.
4. ⭐ **The key platform fact for this area: durham.ca is Umbraco and it ships every collapsed
   accordion panel inside the served HTML.** So the measured Durham trap — "durham.ca shows
   only ONE of four SNR agencies in the visible flow" — is fully recoverable by `curl` + grep.
   I confirmed all four SNR agencies, the OAP-D consortium paragraph, all eight OW additional-
   benefit categories, all five LTC homes and all nine housing accordions this way. **A
   rendered-text or screenshot read of durham.ca under-reports systematically.**

## Sources loaded — durham.ca (all HTTP 200 with real bodies unless marked)

| bytes | page |
|---|---|
| 181,902 | `/living-here/ontario-works-social-assistance/` |
| 141,175 | `/living-here/ontario-works-social-assistance/additional-benefits/` |
| 141,100 | `/living-here/ontario-works-social-assistance/income-and-employment-supports-division-programming/` |
| 137,292 | `/living-here/ontario-works-social-assistance/supports-in-the-community/` |
| 174,096 | `/living-here/living-with-low-income/` |
| 151,921 | `/living-here/living-with-low-income/housing-outreach-eviction-prevention-and-utility-and-rent-arrears-resources/` |
| 143,173 | `/living-here/living-with-low-income/disability-tax-credits-and-benefits/` |
| 161,831 | `/living-here/living-with-low-income/id-and-benefits-access-hubs/` |
| 165,586 | `/living-here/housing-and-homelessness/` |
| 146,502 | `/living-here/housing-and-homelessness/housing-supports/` |
| 144,869 | `.../housing-supports/apply-for-housing/` |
| 144,966 | `.../community-housing/rent-geared-to-income-housing-rgi/` |
| 145,899 | `.../durham-access-to-social-housing-dash/` |
| 134,072 | `.../community-housing/` |
| 182,460 | `.../community-housing/housing-durham/` |
| 135,945 | `.../apply-for-housing/other-community-housing-providers/` |
| 137,387 | `/living-here/housing-and-homelessness/homelessness-supports/homelessness-support-services/` |
| 137,740 | `/living-here/accessibility/accessible-modified-housing/` |
| 81,531 | `/living-here/child-care-and-early-years/children-with-special-concerns-and-needs/` |
| 144,620 | `/living-here/child-care-and-early-years/child-care-fee-help-subsidy/` |
| 134,468 | `/living-here/long-term-care-and-adult-day-programs/` |
| 153,149 | `.../adult-day-programs/` |
| 195,946 | `.../long-term-care-homes/` |
| 134,583 | `.../respite-care/` |
| 107,242 | `/regional-government/property-taxes/` |
| 134,039 | `/living-here/counselling/adults-with-developmental-disabilities-services/` |
| 158,311 | `/living-here/my-property/water-billing/` (handed to sub-agent 2) |
| 143,754 | `/living-here/emergency-services/ambulance-and-paramedics/` |
| 144,080 | `/living-here/emergency-social-services/` |
| 72,059 | `/doing-business/housing/` |
| 100,645 | `/doing-business/housing/at-home-in-durham/` |
| 14,002 | `/media-manager/media-pages/bylaw/community-paramedicine-for-long-term-care-prgoram/` |
| 13,970 | `/media-manager/media-pages/bylaw/by-law-to-authorize-undertaking-of-works-on-private-residential-property-durham-greener-homes-retrofit-financing-program/` |

**PDFs downloaded and `file`-verified as real PDFs, extracted locally with `pypdf`:**
- `/media/owbpepue/2025_09_01_fee_subsidy_page_for_website_special_or_social_need.pdf` (140,157 b, 1 p) — **the highest-value single document of the sweep**
- `/media/jvlgd3ve/2026-03-27_snr_caregiver_infographic_final.pdf` (1,012,974 b, 2 p) — the four SNR agencies with direct phone/email
- `/media/os0edpox/2026-03-27_snr_handbook_final.pdf` (4,529,691 b)
- `/media/03oghegp/2025-09-01_fee_subsidy_parent_information_handbook_rev01.pdf` (382,839 b)
- `/media/i5mhzntx/modified-unit-application-form.pdf` (359,697 b)
- `/media/r0jff…` → `/media/r0zfjj5h/durham-phb-guidelines.pdf` (306,480 b)
- **Report #2025-COW-14** *Housing and Homelessness Service and Financing Strategy 2025-2034*
  (496,235 b, **36 pages**, 107,530 chars extracted) — see the block-and-workaround below.

**Non-durham.ca sources loaded:** `https://ophi.durham.ca/en` (200, 5,907 b) ·
`https://durhamgreenerhomes.ca/` (200, 26,603 b) · `.../financial/loans/durham-region/`
(200, 10,943 b) · `https://www.dsontario.ca/funded-services` (200, 18,337 b) ·
`http://web.archive.org/cdx/search/cdx?...` (Wayback CDX API).

## Blocks, failures and workarounds

- ⚠ **durham.ca's site search is a JS shell and it manufactures false absences.** `/search/?q=…`
  returns **HTTP 200 for every query**, and I measured six unrelated queries — *Ontario
  Renovates · home repair · accessibility modification · domiciliary · residential care ·
  funeral* — returning bodies of **13,035–13,038 downloaded bytes / 55,651–55,652 bytes on
  disk**, i.e. **byte-identical shells**. That is trap 5's signature: a 200 that reads like a
  successful empty search. The platform is **Cludo** (`customer.cludo.com/scripts/bundles/
  search-script.min.js`, `data-cludo-customer-id="10000003"`, `data-cludo-engine-id="10000003"`,
  `/scripts/GOV/cludo-search.js`). I tried the public API directly —
  `POST https://api.cludo.com/api/v3/10000003/10000003/search` → **HTTP 401
  `{"Message":"Authorization has been denied for this request."}`** (no search key exposed in
  the page or the loader). **Workaround: I never used site search for coverage** — the sitemap
  enumeration and the 813-entry by-law register did that job. **Anyone who greps durham.ca via
  its own search box will record absences that are not real.**
- ⚠ **`https://www.durham.ca/en/resources/Housing-and-Homelessness-Service-and-Financing-Strategy-2025-2034-Report-2025-COW-14.pdf` → HTTP 404** after the site relaunch. Per the brief's
  relaunch rule this means "URL moved", not "report withdrawn". **Workaround: Wayback CDX**
  (`web.archive.org/cdx/search/cdx?url=…`) showed four captures, all the same digest
  (`O7TR34HVR7FAL27IR35JC7QZFDBP2LUO`), most recent **2026-01-15**; pulled the `if_` raw copy
  (496,235 b, `file` → real PDF v1.6) and extracted 36 pages with `pypdf`.
- ⚠ **A correction I made against myself.** I had written that the `dsontario.ca` register
  points at a dead legacy durham.ca URL. **Loading it refuted me**:
  `/en/living-here/adults-with-developmental-disabilities---services.aspx` → **200, 23,920 b,
  and the body contains the Adult Protective Services prose**; `/en/living-here/durham-access-to-social-housing-dash.aspx` → **200, 26,862 b, 10 content matches**. The corrected finding:
  **legacy `/en/*.aspx` PAGE URLs still resolve; legacy `/en/resources/*.pdf` paths 404.**
  Both sides are quoted in the findings file.
- No host in this modality blocked me. `durham.ca`, `ophi.durham.ca`, `durhamgreenerhomes.ca`
  and `dsontario.ca` all served real bodies to a plain `curl --compressed` + Chrome UA on
  every path tried. **No `r.jina.ai` fallback was needed.**

## Registers enumerated (not grepped)

1. **durham.ca sitemap** — 2,407 URLs, all pulled, filtered by silo. This is what settled the
   funeral/burial and home-renovation absences at the page grain.
2. **The Region's by-law register** — **813** `media-pages/bylaw/` entries in the sitemap,
   listed in full and scanned. This is where **Community Paramedicine for Long-Term Care
   (By-law 014-2022)** and **Durham Greener Homes (By-law 2026-001)** came from; neither has a
   service page. Nothing named *domiciliary*, *hostel*, or *residential care* appears in it.
3. **`dsontario.ca/funded-services`** — the coordinator's flagged register. Confirmed: it
   publishes MCCSS-funded agencies under **45** county/region headings. **"Durham Region:"
   carries 10 entries**, enumerated in full in the findings file. Net-new to the wave from it:
   **Community Living Oshawa/Clarington** (0 in `data/`, mentioned in 4 sibling files) and
   ⭐ **"The Regional Municipality of Durham, Adult Community Support Services"** (0 hits
   anywhere — a Region service-line NAME that exists on no current durham.ca page). Karis (3
   hits) and Kerry's Place (18 hits) are already carried.
   ⚠ Its Durham link is a legacy URL — see the self-correction above. **Registry = STRONG for
   existence and catchment, WEAK for currency**, exactly as the brief says.
   **I did not run `public-accounts-detailed-schedule-of-payments`** — it is a
   recipient+dollar register whose grain is the provincial transfer-payment layer, which is
   modality `04_provlocal`'s silo, not the CMSM's own site. Flagging it as unworked by me
   rather than claiming it.

## Verified absences — grain, method, source

1. ⚠ **No Ontario-Renovates-class home-accessibility renovation grant, at the Service-Manager
   grain (Region of Durham, all eight municipalities).** Four independent methods, three of
   them enumerations: (a) full 2,407-URL sitemap scan — zero pages matching
   `renovat|repair|forgivable|homeowner` in the housing tree; (b) full text of all 11 housing
   pages read — the only "renovation" prose is Housing Durham's **tenant**-relocation policy;
   (c) the Region's own ten-year strategy **Report #2025-COW-14**, 36 pages, enumerates every
   housing programme it funds and contains none; (d) **`ophi.durham.ca`** — the Region's OPHI
   envelope, which funds Ontario Renovates in several other service areas, is **developer-facing
   only** ("forgivable loan, covering up to 75 per cent of the capital costs for eligible
   affordable units") and **"Applications for OPHI have now closed."**
   **Not settled by phone.** Confidence medium-high on absence; the Region publishes no
   sentence saying "we do not offer one."
2. ⚠ **No funeral-or-burial page anywhere on durham.ca** — `grep -iE
   'funeral|burial|bereav|cemeter'` over all 2,407 sitemap URLs → **zero hits**, while the OW
   landing page lists `<li>Funeral and burial</li>` as a **bare, unlinked list item** in a list
   where every other item is a hyperlink. Grain: the Region's public web surface. **This is an
   absence of a ROUTE, not proof the benefit does not exist** — the deeper hunt for the rate
   and the policy went to sub-agent 1.
3. **Not asserted as absences:** the domiciliary-hostel / residential-care class (delegated,
   see sub-agent 1) and regional water relief (delegated, see sub-agent 2). Where I did not
   work a silo to the bottom I have said so rather than recording a zero.

## Unresolved / handed on

- **Whether an under-65 adult is admitted to the Region's LTC respite bed in practice.** The
  page frames it as "families that are caring for elderly relatives" but states no age rule,
  and LTC eligibility is provincial (18+). Framing recorded; no age bar asserted.
- **Whether Community Paramedicine for LTC / High Intensity Supports at Home still runs in
  Durham, and how a family refers in.** The by-law is dated 2022; there is no service page.
- ⚠ **The Region's OW "Community Support" outreach table lists a CANNINGTON address under the
  UXBRIDGE heading** (16 York Street, Cannington — the same site as Brock's, ~35 km from
  Uxbridge, on different Mondays). Shared north-Durham site, or a copy error. **Do not ship
  "Uxbridge outreach is in Uxbridge."**
- ⚠ **Two different phone extensions for the Housing Stability Program on two Region pages**
  (ext. **3474** on `/housing-supports/`, ext. **1803** on the low-income page), both read
  first-party this session. Both recorded; neither picked.
- ⚠ **Two different CDBS phone numbers** — 1-800-387-0642 ext. 2829 (web page) vs
  905-668-7711 ext. 2829 (the Region's own 2026-03-27 SNR infographic PDF). Both recorded.
- ⚠ **Three different VHA URLs for the Extreme Clean programme on Region pages**, one of them
  visibly corrupted (`.../extensionreme-cleaning/` — an "ext."→"extension" find-and-replace
  accident on durham.ca). Verify the live VHA path before shipping.
- ⚠ **"To receive additional benefits, you must already be an Ontario Works client"** — read
  literally this excludes ODSP recipients from Durham's discretionary layer, which would be
  unusual. Flagged, not resolved by me; sub-agent 1 was asked to settle the ODSP route.

## Sub-agents — 2, one level deep, both **Opus**, model named explicitly on each spawn

1. **`03_cmsm_sub_ow`** — asked to settle (A) the OW/ODSP discretionary and mandatory
   special-supports layer for Durham with **dollar figures and eligibility prose**, hunting
   council/committee staff reports, Region policy PDFs, the funeral-and-burial rate, and
   whether ODSP recipients can access it; and (B) whether Durham runs a **domiciliary-hostel /
   residential-care per-diem** programme (Hamilton's `prog_hamilton_rcf_subsidy` and Peel's
   `prog_peel_housing_with_supports` are the carried analogues) — per-diem rate, comfort
   allowance, disability gate, participating homes, intake. Briefed with the Umbraco-accordion
   fact, the r.jina.ai route, the pypdf route, a ~12-query WebSearch cap, the shared agent-tree
   ceiling, an explicit ban on spawning further sub-agents, and the unconditional write-early
   rule (own findings + hunt files).
2. **`03_cmsm_sub_tax`** — asked to settle the **regional property-tax instrument** first-party
   (by-law number, Municipal Act section, **deferral vs cancellation vs rebate**, who qualifies,
   amount, deadline, dormant y/n and who says so, repayment/interest on sale), quoting BOTH
   SIDES of the Region-says-active vs Whitby-says-dormant conflict; plus **regional water and
   sewer bill relief** off `/living-here/my-property/water-billing/` (which has a
   "What if I can't afford to pay my bill" accordion), stating whether any of it carries a
   disability hook or is a universal service. Same tooling constraints and write-early rule.

Both were told **not** to git commit — this parent commits. Their returns are recorded in the
"sub-agent returns" section appended below when they land.

## Did I run out of search?

**No.** I used **2 WebSearch queries** in total, both with "Ontario" appended per the trap-1
rule. Everything else was direct URL probing, sitemap and by-law-register enumeration, the
Wayback CDX API, and local PDF extraction. Sub-agent budgets were capped at ~12 queries each.
