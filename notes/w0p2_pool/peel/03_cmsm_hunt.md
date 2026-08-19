# FINDER 03 — CMSM LAYER (Region of Peel) — HUNT RECORD

STATUS: COMPLETE. Runtime ~1 session. Tool calls: **31** (2 Bash-batched sitemap/PDF/probe rounds counted individually below).
WebSearch calls used: **3** — I did NOT run out of search. Sitemap enumeration replaced keyword search for this layer.
Sub-agents launched: **0 — BLOCKED, see below.**

---

## BROWSER-NEEDED (for the orchestrator's serial browser pass)

1. **URL:** `https://peelregion.ca/services/second-unit-renovations`
   **Question:** Does this page describe a live program, and is "Peel Renovates" named on it? Capture eligibility, income limits, dollar caps, whether accessibility renovations are covered, and whether applications are open.
   **Why:** returns **403 Forbidden** to curl, to WebFetch, AND through `https://r.jina.ai/https://…` (the proxy returned Peel's own "Access denied" page, so the block is server-side, not a client fingerprint). It is also absent from both the sitemap and the A–Z index. This is the single highest-value unresolved item — it bears on carried row "Peel Renovates".

2. **URL:** `https://childcare.earlyyears.peelregion.ca/cso/en-ca/services`
   **Question:** Which agencies operate Peel's EarlyON Child and Family Centres — capture the full operator/location list. Does any location advertise a specialized developmental, inclusion or special-needs stream?
   **Why:** JS-only OneHSN registration system; not fetchable. CDRCP is confirmed as one operator but the full list is not obtainable without a browser. The brief flagged EarlyON operators as measured at ZERO coverage in Toronto.

3. **URL:** `https://www.icdspeel.ca/` (child pages — "How to Refer", eligibility)
   **Question:** Eligibility prose, ages, cost, referral route for Infant and Child Development Services Peel. And: is the site actually current? Its copyright reads 2016.
   **Why:** the landing page carries no eligibility prose; the record cannot ship without it.

---

## METHOD THAT WORKED — full sitemap enumeration, not keyword search

`https://peelregion.ca/sitemap.xml` is a live Drupal `simple_sitemap` INDEX (lastmod **2026-08-19T10:30:05-04:00**), with two child pages:
- `sitemap.xml?page=1` (2,000 URLs) · `sitemap.xml?page=2` (1,349 URLs) → **3,349 unique URLs**.
This is a COMPLETE enumeration of peelregion.ca with **no keyword cap involved**, so the community-index cap trap does not apply to this layer. Saved in scratchpad as `peel_urls.txt`.

Top-level sections by URL count: construction 1041 · waste 520 · press-releases 475 · about 301 · business 250 · by-laws 162 · health 139 · services 88 · water 75 · housing-social-support 67 · transportation-roads 45 · children-parenting 45 · transhelp 29 · paramedics 28.

I then pulled the **full A–Z services index** (`/a-z`) as an independent cross-check. **The two disagree** — the A–Z omits `/services/second-unit-renovations` (which exists but 403s) and omits the COHB and property-tax-rebate pages (which exist in the sitemap). So neither index alone is authoritative; using both is what caught the Peel Renovates absence cleanly.

### Host gotcha (worth recording for the next Peel finder)
`www.peelregion.ca` **301-redirects to `http://peelregion.ca`** — a cross-host redirect WITH a scheme downgrade. WebFetch will not follow it and returns a redirect notice. **Call the no-www host over `http://` directly.** Every peelregion.ca fetch below succeeded once I did that. (The ACCESS FACTS note that peelregion.ca "generally works" is right, but only via the no-www host.)

---

## SUB-AGENTS — BLOCKED, not skipped
I attempted to launch my 2 permitted opus sub-agents (Sub A: early-years/EarlyON/child-care special-needs layer; Sub B: housing verification of Peel Renovates / Peel Housing Stability / residential care subsidy). **Both calls failed with "Concurrent subagent limit reached. You can run 20 subagents at once."** — the tree-wide slot pool was fully held by other finders. I did not retry, and instead executed both sub-briefs myself. Coverage of both sub-scopes is in the candidate file; the only items I could not close are the three BROWSER-NEEDED ones above, none of which a sub-agent could have closed either (all three are browser-gated, not effort-gated).

---

## VERIFIED ABSENCES

Method for all of these: **complete sitemap enumeration (3,349 URLs, case-insensitive grep) PLUS the full A–Z services index**, two independent indexes of the same site. Where a live page states the absence, I say so.

| Cell / thing | Result | Method |
|---|---|---|
| `snow_or_yard_assistance` | **ABSENT at Region tier.** All 7 `snow` hits are winter road ops, snow fences, a snow-storage EA, press releases, waste-sorter entries. | sitemap + A–Z. Expected — snow clearing is a lower-tier function in a two-tier region; belongs to the Brampton/Mississauga/Caledon finders. |
| `homemaking_support` | **ABSENT at Region tier.** Zero hits for `homemak`. Nearest Region service is the centre-based Bathing Assistance Program; in-home support routes to Ontario Health atHome. | sitemap + A–Z |
| `public_health_dental` (adults 18–64) | **ABSENT — clean negative.** Peel publishes exactly two dental pages: screening clinics for "Children 17 years and younger" (free), and OSDCP for those who "Are 65 years or older". Nothing for 18–64. | sitemap + A–Z + both pages LOADED-OK |
| CDCP adult clinic | **ABSENT.** The CDCP is mentioned only on the 65+ page — "You may also qualify for the Canadian Dental Care Plan (CDCP) and still be eligible for OSDCP if you meet the above criteria." Peel runs no adult CDCP clinic. **Unlike Toronto, Peel's two dental pages do NOT contradict each other.** | both pages LOADED-OK |
| `smartstart_or_child_access` | **NOT ON peelregion.ca** — zero hits for `smartstart`. Peel's functional equivalents are PIRS (child care inclusion), the EarlyON Resource Consultant line 905-795-3527 ext. 3550, and EveryMind's `wheretostart.ca` intake. I could NOT confirm any of these is formally the SmartStart Hub. | sitemap + A–Z; wheretostart.ca LOADED-OK and does not use the term |
| Peel Renovates | **NO LIVE PAGE.** See correction C1. `peelregion.ca/peelrenovates` → 404, `/services/peel-renovates` → 404, `/housing-social-support/peel-renovates` → 404; zero program hits for `renovat` in 3,349 URLs; no A–Z entry. | sitemap + A–Z + 3 live HTTP probes + Wayback attempt + off-site PDFs |
| Peel Housing Stability (by that name) | **NO PAGE.** Zero hits for `stability`. Live equivalent is "Keep housing and avoid eviction". | sitemap + A–Z |
| `residential_care_subsidy` / domiciliary hostel | **NOT PUBLISHED — and I am explicitly NOT calling this a verified programme absence.** Zero hits for `domicil`, `hostel`, `residential-care`; no A–Z entry; a targeted web search found Ottawa's equivalent and OW Policy Directive 6.11 but nothing for Peel. A Peel program probably exists unpublished. **→ PHONE.** | sitemap + A–Z + WebSearch, all negative — a fetch-only negative, which the brief says is not enough |
| Discretionary-benefit dollar caps | **NOT PUBLISHED ANYWHERE.** Neither `/services/disability-additional-benefits` nor the 2025/10 request form states a single dollar figure. The standing fact "expect confirmation of 2018-era figures, not correction" resolves here as: **Peel has no published figures to confirm.** | page + PDF both LOADED-OK |

---

## BLOCKS AND WORKAROUNDS

- **`www.peelregion.ca` → `http://peelregion.ca` 301 with scheme downgrade.** Workaround: call the no-www host over http directly. Worked every time.
- **`/services/second-unit-renovations` → 403.** Tried curl (403), WebFetch (403), and `r.jina.ai` (returned Peel's own "Access denied" page, i.e. the 403 is genuine and server-side). **Not worked around → BROWSER-NEEDED #1.**
- **Wayback CDX with a regex `filter=` parameter → HTTP 504 Gateway Time-out.** Retried with three simple `url=` prefix queries (`peelregion.ca/housing/renovates*`, `peelregion.ca/peelrenovates*`, `peelregion.ca/housing*`), all of which returned **empty**. So Wayback did not date the disappearance; the off-site municipal PDFs did the dating job instead (form stamps `HUM-0510 17/12` and `HUM-0537 16/11`).
- **`childcare.earlyyears.peelregion.ca` OneHSN system → JS-only.** Not fetchable → BROWSER-NEEDED #2.
- **Big PDFs:** all three extracted cleanly with `pypdf` after a plain `curl`. No corrupted-binary path needed.

---

## SOURCES LOADED (in order)

1. `https://peelregion.ca/robots.txt` — LOADED-OK (Drupal; sitemap not disallowed)
2. `https://peelregion.ca/sitemap.xml` — LOADED-OK (index, 552 bytes)
3. `https://peelregion.ca/sitemap.xml?page=1` — LOADED-OK (2,000 urls)
4. `https://peelregion.ca/sitemap.xml?page=2` — LOADED-OK (1,349 urls)
5. `https://www.peelregion.ca/human-services/financial-support` — **301 REDIRECT, not followed** (this is how the host gotcha was found)
6. `http://peelregion.ca/services/disability-additional-benefits` — LOADED-OK
7. `https://peelregion.ca/sites/default/files/2025-10/ODS-Discretionary-Benefit-Request-Form_0.pdf` — LOADED-OK, HTTP 200, 466,959 bytes, 1 p., pypdf. **Form stamp `V-10-700 2025/10`.**
8. `http://peelregion.ca/services/ontario-works-or-emergency-assistance` — LOADED-OK
9. `http://peelregion.ca/housing-social-support/financial-social-support/community-support` — LOADED-OK (→ HART Hub, Accerta, Benefits Wayfinder, Immigration Peel, 211 Central)
10. `http://peelregion.ca/services/children-who-need-extra-support-child-care` — LOADED-OK → **PIRS**
11. `http://peelregion.ca/services/respite-care` — LOADED-OK
12. `http://peelregion.ca/services/adult-day-services` — LOADED-OK
13. `http://peelregion.ca/services/bathing-assistance` — LOADED-OK
14. `http://peelregion.ca/housing-social-support/financial-social-support/canada-ontario-housing-benefit` — LOADED-OK
15. `http://peelregion.ca/housing-social-support/housing-subsidy/types-housing-subsidies` — LOADED-OK (5 subsidy types, 2026 income limits)
16. `http://peelregion.ca/transhelp/travelling/travelling-support-persons-companions-others` — LOADED-OK
17. `http://peelregion.ca/transhelp/eligibility-categories-application-guidelines/transhelp-eligibility-application-guidelines` — LOADED-OK
18. `http://peelregion.ca/housing-social-support/help-housing` — LOADED-OK ("The housing screening tool is no longer available")
19. `http://peelregion.ca/services/funeral-arrangements-financial-help` — LOADED-OK
20. `http://peelregion.ca/housing-social-support/financial-social-support/keep-housing-avoid-eviction` — LOADED-OK
21. `http://peelregion.ca/transhelp/fares-payments` — LOADED-OK
22. `http://peelregion.ca/housing-social-support/financial-social-support/apply-rebate-your-property-taxes` — LOADED-OK
23. `http://peelregion.ca/services/dental-screening-clinics` — LOADED-OK
24. `https://peelregion.ca/sites/default/files/2026-06/transhelp-passenger-guide.pdf` — LOADED-OK, HTTP 200, 527,281 bytes, **36 pages**, 46,212 chars extracted with pypdf
25. `http://peelregion.ca/services/water-bill-relief-program` — LOADED-OK
26. `http://peelregion.ca/services/healthy-babies-healthy-children` — LOADED-OK
27. `http://peelregion.ca/services/disability-support-program` — LOADED-OK (pure ODSP signposting, nothing local)
28. `http://peelregion.ca/children-parenting/earlyon-child-family-centres` — LOADED-OK → PIPP, Resource Consultants
29. `http://peelregion.ca/children-parenting/child-care-subsidy/check-your-child-care-subsidy-eligibility` — LOADED-OK but **EMPTY of policy** — it is only a calculator widget. **No special-needs age extension or priority is published.** I specifically looked for the special-needs age-cap extension and it is not on this page.
30. `http://peelregion.ca/housing-social-support/canada-homeshare-peel` — LOADED-OK ("currently on hold")
31. `http://peelregion.ca/housing-social-support/apply-housing-services` — LOADED-OK (10-month review time)
32. `https://wheretostart.ca/infant-toddler-services/` — LOADED-OK → **EveryMind**
33. `https://peelregion.ca/services/second-unit-renovations` — **403** (curl), **403** (WebFetch), **403** (r.jina.ai)
34. `https://peelregion.ca/services/peel-renovates` — **404** · `https://peelregion.ca/housing-social-support/peel-renovates` — **404** · `https://peelregion.ca/peelrenovates` — **404**
35. `http://peelregion.ca/a-z` — LOADED-OK (complete A–Z services index)
36. `https://www.brampton.ca/EN/residents/Building-Permits/second-dwelling/Documents/Peel Renovates Financial Assistance.pdf` — LOADED-OK, HTTP 200, 662,333 bytes, pypdf. Stamp `HUM-0537 16/11`.
37. `http://www7.mississauga.ca/Departments/Rec/older-adult/docs/Peel Renovates Homeowners' Renovation Assistance.pdf` — LOADED-OK, HTTP 200, 159,158 bytes, pypdf. Stamp `HUM-0510 17/12`.
38. `http://peelregion.ca/about/people-peel/peace-mind-one-repair-time` — LOADED-OK but **IRRELEVANT** — it is about Peel Living's Mobile Recovery Team (tenant maintenance backlog), not Peel Renovates. A false lead from the `repair` grep.
39. `http://peelregion.ca/services/dental-care-ontario-seniors` — LOADED-OK (65+; CDCP mention; Service Peel addresses)
40. `https://www.icdspeel.ca/` — LOADED-OK (landing page only; copyright 2016)
41. `http://peelregion.ca/services/bus-fare-discounts` — LOADED-OK (Affordable Transit Program, fares as of April 1 2026)
42. `http://peelregion.ca/services/dementia-program-seniors-living-community` — LOADED-OK (Thrive; 65+ → out of scope)
43. `https://infopeel.ca/snipcal/` — LOADED-OK (SNIP calendar, address, hours)
44. `https://www.cdrcp.com/` — LOADED-OK (CDRCP; charity number; 2025 AGM; EarlyON operator)
45. `http://peelregion.ca/about/accessibility/municipal-accessibility-plan-2026-2030` — LOADED-OK. **Low yield for program discovery** — it names TransHelp, CRCs, Peel Living, Ontario Works, Paramedic Services, Seniors Health and Wellness Village, PAMA, LTC homes, family shelters and senior day trips, all already known. The useful new item is the accessible-format route: `Accessibility@peelregion.ca`, 1-888-919-7800, and the form at `https://web.apps.peelregion.ca/forms/s/Accessible-format-request-form`.

## WEB SEARCHES RUN (3 — all appended "Ontario")
1. `"Peel Renovates" Region of Peel homeowner renovation assistance Ontario` → surfaced the two off-site municipal PDFs and `/services/second-unit-renovations`. **Productive.**
2. `Region of Peel "residential care subsidy" OR "domiciliary hostel" Ontario Works per diem` → **nothing for Peel.** Returned Ottawa's Residential Services Homes and OW Policy Directive 6.11 only.
3. `"Peel Renovates" 2026 applications closed OR paused OR discontinued Ontario` → inconclusive; indicated Peel is "no longer accepting applications" for the Second Unit stream, and confirmed Toronto Renovates was discontinued for want of provincial funding. **Did not settle the homeowner stream.**

## NOT SWEPT — deliberately, per the standing facts
Funding aggregators, service clubs, fraternal orders, hospital foundations (province-wide funder register already built). Also skipped as out-of-modality: the 1,041 construction URLs, 520 waste URLs, 162 by-laws, and the 475 press releases (finder 05 owns news).

## TRIPPED OVER, OUT OF SCOPE (one line each)
- **Water Bill Relief Program** — generic low-income, no disability hook. Sunsets 2027-03-31.
- **Thrive Program (dementia)** — explicit 65+ minimum.
- **Dental care for Ontario seniors (OSDCP)** — 65+.
- **Long-term care / Peel's 5 LTC homes** — 65+-oriented residential care, not a benefit.
- **Canada HomeShare Peel** — on hold by Peel's own statement; no disability hook.
