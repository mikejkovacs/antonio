# FINDER 01 — MUNICIPAL (Peel) — HUNT RECORD
Run date 2026-08-19. Modality: mississauga.ca + brampton.ca + caledon.ca, each swept separately.
Written early per v1.13 and re-saved throughout.

---

## BROWSER-NEEDED (orchestrator to run — exact URL + exact question)

1. **https://www.mississauga.ca/miway-transit/travelling-with-us/accessible-services/**
   Q: Is there any collapsed accordion, tab or expandable panel on this page naming a **support-person card, attendant card, or an application/registration** for the single-fare provision? I fetched the page and enumerated the whole MiWay sitemap (40 URLs) and found none — I need the accordion check to convert "no card" from medium-high to a verified absence. This is the open grid cell `support_person_transit_card`.

2. **https://www.mississauga.ca/recreation-and-sports/sports-and-activities/therapeutic/attending-therapeutic-programs/**
   Q: Does the sentence "A support person can attend recreation programs for free if an individual requires assistance to safely participate" sit inside a section scoped to therapeutic programs, or is it presented as a City-wide admission policy? Also: is any card, letter or proof required at the desk?

3. **https://ca.apm.activecommunities.com/activemississauga/Activity_Search/fine-art-studio-fundamentals-adapted-13-17/139911**
   (and the equivalent Activity_Search detail page for any Adapted or Therapeutic activity — click "View fee details")
   Q: **What does an Adapted or Therapeutic program actually cost?** NARROWED — I got into the ActiveNet REST API with plain `curl` and pulled 71 live session records with real Fall 2026 dates, sites, ages and capacities (written up in `01_municipal.md`), so the catalogue is no longer opaque. But **fees are the one field the API withholds**: the list response returns only a "View fee details" link and `rest/activity/detail/<id>` carries payment terms ("Fall 50% now+50% Oct 5") without a dollar figure. A browser click on "View fee details" for one adapted swim and one therapeutic class would close it.

4. **https://www.mississauga.ca/wp-content/uploads/2026/01/06152121/Appendix-2-2024-Accessibility-Annual-Status-Update.pdf**
   Q: This PDF is a **scanned image** — 10.2 MB, 21 pages, `pypdf` extracted 770 characters of junk. Does it name any resident-facing program not already in my candidate list? Needs OCR or a browser read. LOW priority — the 2023–2028 Multi-Year Plan (which DID extract cleanly) turned out to be strategic rather than a program enumeration, so this one probably is too.

5. **https://www.mississauga.ca/council/committees/accessibility-advisory-committee/**
   Q: Do the committee's published minutes/agendas name any resident-facing program or any program change? Not loaded by me. LOW priority.

6. Sub-agent BROWSER-NEEDED items for Brampton and Caledon are at the top of `01_municipal_sub_brampton.md` and `01_municipal_sub_caledon.md` respectively — read those files, they are separate from this list.

---

## METHOD — what I actually did

### Enumeration, not keyword search (the v1.13 rule)
I led with **robots.txt + sitemap enumeration and direct URL probing**, and used WebSearch only twice, for disambiguation. No community-index keyword search was run by me, so no result cap applies to my work — but see the note at the end for the 211 finder.

### The silent-recall trap I hit and cleared — mississauga.ca has PER-SUBSITE sitemaps
`https://www.mississauga.ca/sitemap.xml` → `wp-sitemap-posts-page-1.xml` returns **743 page URLs**, and its top-level prefixes are:
```
568 services-and-programs · 87 council · 26 our-organization · 21 events-and-attractions
13 projects-and-strategies · 6 city-of-mississauga-news · 4 contact-us · 3 home · + 12 singletons
```
**Recreation, MiWay and Library do not appear in it at all.** They are separate WordPress installs with their own sitemaps:
- `https://www.mississauga.ca/miway-transit/wp-sitemap.xml` — 200, 40 page URLs
- `https://www.mississauga.ca/recreation-and-sports/wp-sitemap.xml` — 200, 67 page URLs (note `/recreation/` 301s to `/recreation-and-sports/`)
- `https://www.mississauga.ca/library/wp-sitemap.xml` — 200, 49 page URLs
- combined subsite total: **156**
**Anyone who enumerates only the root sitemap loses every recreation, transit and library program on the site** — which is to say, almost every candidate I found. Recording this as a reusable finding.

### The sitemap is not complete either
`https://www.mississauga.ca/recreation-and-sports/camps/recreation-support-program/` is **NOT in the recreation sitemap**. I found it only by following a link from `/camps/camp-information-and-forms/`. So sitemap enumeration is a floor, not a ceiling — link-following on top of it was necessary and productive.

### Never used the disability tag or path as a filter
Two of my best finds prove why:
- **Outdoor Maintenance Subsidy** is titled "…for Residents with Low Income" and sits under a low-income path, but its eligibility reads "Are at least 65 years old, **or have a disability**" plus an explicit ODSP route.
- **Next Step to Active Living** sits under `/therapeutic/` with a wellness-sounding name, and is in fact a diagnosis-gated adult day program requiring a physician referral.
Conversely the City's own accessibility index at `/our-organization/accessibility-at-the-city/` lists only **8 links**, and misses the Outdoor Maintenance Subsidy, the Recreation Support Program, NSTAL, Sauga Stroke Breakers, the support-person free-admission policy and the City-issued accessible parking permit. **The curated index was a starting point, not an enumeration.**

---

## SOURCES AND QUERIES — everything I ran, including the empty ones

### robots.txt / sitemap probes
| URL | Result |
|---|---|
| https://www.mississauga.ca/robots.txt | 200 — WordPress; declares `Sitemap: https://www.mississauga.ca/wp-sitemap.xml`; disallows `/miway-transit/r/` |
| https://www.mississauga.ca/sitemap.xml | 200 — index with 3 children |
| https://www.mississauga.ca/wp-sitemap-posts-page-1.xml | 200 — 743 URLs |
| https://www.mississauga.ca/miway-transit/wp-sitemap.xml | 200 |
| https://www.mississauga.ca/recreation-and-sports/wp-sitemap.xml | 200 |
| https://www.mississauga.ca/recreation/wp-sitemap.xml | **404** — the path 301s to /recreation-and-sports/ |
| https://www.mississauga.ca/library/wp-sitemap.xml | 200 |
| https://www.brampton.ca/robots.txt | 200 — SharePoint (`/_layouts/`, `/_api/`, `/_vti_bin/`, `/_catalogs/`, `/EN/Search/`); **no sitemap declared** |
| https://www.caledon.ca/robots.txt | 200 — eSolutions/Vision CMS (`/en/inc/`, `/feedback/`); **no sitemap declared** |

### Pages LOADED-OK by me (all via WebFetch unless noted)
- /services-and-programs/accessibility/ — **404** (my first guess at the accessibility index; wrong path — see the "extract, don't guess" rule)
- /our-organization/accessibility-at-the-city/ — LOADED-OK (the real index)
- /our-organization/accessibility-at-the-city/accessibility-plans-and-reports/ — LOADED-OK
- /home/accessibility/ — LOADED-OK
- /services-and-programs/community-support-programs/outdoor-maintenance-subsidy-for-residents-with-low-income/ — LOADED-OK
- /services-and-programs/property-taxes/apply-for-a-tax-rebate/tax-rebate-for-residents-with-low-income/ — LOADED-OK
- /services-and-programs/transportation-and-streets/parking/apply-for-a-city-issued-accessible-parking-permit/ — LOADED-OK
- /services-and-programs/community-support-programs/information-for-older-adults/ — LOADED-OK (checked deliberately for the title trap; it is a link hub, and it surfaced `peel.cioc.ca` and two legacy `/portal/` URLs)
- /miway-transit/travelling-with-us/accessible-services/ — LOADED-OK
- /miway-transit/fares/fare-prices/ — LOADED-OK
- /recreation-and-sports/sports-and-activities/ — LOADED-OK
- /recreation-and-sports/sports-and-activities/assistance-programs/ — LOADED-OK
- /recreation-and-sports/sports-and-activities/assistance-programs/active-assist/ — LOADED-OK (correction source)
- /recreation-and-sports/sports-and-activities/assistance-programs/jerry-love-childrens-fund/ — LOADED-OK
- /recreation-and-sports/sports-and-activities/therapeutic/ — LOADED-OK
- /recreation-and-sports/sports-and-activities/therapeutic/attending-therapeutic-programs/ — LOADED-OK
- /recreation-and-sports/sports-and-activities/therapeutic/next-step-to-active-living/ — LOADED-OK
- /recreation-and-sports/sports-and-activities/therapeutic/sauga-stroke-breakers/ — LOADED-OK
- /recreation-and-sports/home/adapted-programs/ — LOADED-OK
- /recreation-and-sports/camps/camp-information-and-forms/ — LOADED-OK
- /recreation-and-sports/camps/recreation-support-program/ — LOADED-OK
- /library/using-the-library/accessibility/ — LOADED-OK
- /library/using-the-library/accessibility/homebound-service/ — LOADED-OK

### PDFs downloaded and extracted locally
- Multi-Year Accessibility Plan 2023–2028 — `curl` 200, `pypdf` **11 pages, 17,697 chars** extracted cleanly. Grepped for program/service/fund/grant terms. **Result: strategic, not a program enumeration.** Its value is corroborative — it independently states "Providing inclusive and adapted recreation programs" and "Continue to expand therapeutic programs across City community centres", which satisfies the not-itself-as-source test for the Adapted and Therapeutic records.
- 2024 Annual Accessibility Status Update — `curl` 200, **10.2 MB / 21 pages, but a SCANNED IMAGE**: `pypdf` returned 770 characters of section numbers and whitespace. Not readable by my tools. → BROWSER-NEEDED #4.

### WebSearch queries run (2 only — I stayed well inside the per-agent-tree ceiling)
1. `MiWay Mississauga Ontario "support person" transit card attendant free application` — returned the two City pages I already had, plus **independent directory records**: 211 Central / 211 Ontario record **69806677**, torontoservicedirectory record 69806677, halton.cioc.ca record **PEL0002**. No card, no application form anywhere. Confirms the absence from a second angle.
2. `"City of Mississauga" Ontario "adult day program" disability recreation Huron Park OR "Central Registry"` — **the highest-yield call of the run.** Surfaced NSTAL's independent listings (211 Central 69806694, halton.cioc.ca **PEL0572**, mississaugahaltonhealthline service **163444**, caregiverexchange, Central Registry's Adult Day Programs index, and a live Caredove booking endpoint), plus the facts the City page omits: the Huron Park street address (830 Paisley Blvd. W.), Central Registry's number (905-281-4443), and that the program is "partially funded through Ontario Health" with "a daily rate to attend."
Both queries carried "Ontario" or an unambiguous city name, per the rule.

### ActiveNet REST API — read directly with curl (NOT a browser)
The registration catalogue is a JS single-page app, but its REST API answers unauthenticated POSTs:
`POST https://anc.ca.apm.activecommunities.com/activemississauga/rest/activities/list?locale=en-US`, header `page_info: {"order_by":"","page_number":N,"total_records_per_page":20}`, body `{"activity_search_pattern":{"activity_select_param":2,"activity_keyword":"<kw>"},"activity_transfer_pattern":{}}`.
Queried for `Adapted`, `Snoezelen`, `Sensory`, `Children in Motion`, `Multi-Sport`, `Therapeutic`; two pages each; de-duplicated by activity id → **71 unique live sessions**. This turned "a page exists" into dated first-party currency evidence, and surfaced two things the City pages omit (an adapted **preschool 3–6** swim stream, and **Fun Swim For Women and Girls – Therapeutic Pool**) plus one discrepancy (Fine Art Studio Fundamentals Adapted is **13–17** in the catalogue, 13–18 on the City page).
**Fee endpoints probed and failed:** `rest/activity/detail/feeinfo?activity_id=…` → `"No result found"`; `rest/activity/detail/meta?…` → `"No result found"`; `rest/activity/<id>/detail` → empty. `rest/activity/detail/<id>` succeeds but has no fee field. Recording the dead ends so nobody re-probes them.

### Not loaded (named here so nobody assumes they were checked)
- /library/using-the-library/accessibility/centre-for-equitable-library-access-cela/
- /council/committees/accessibility-advisory-committee/
- /services-and-programs/property-taxes/rebates-reduction-assistance/subsidy-for-outdoor-maintenance/ (legacy duplicate path)
- /services-and-programs/property-taxes/rebates-reduction-assistance/tax-assistance-for-residents/ (legacy duplicate path)
- /miway-transit/fares/affordable-transit-program/ (already carried; I took the $72.50 ATP monthly figure from the fare table instead)
- /library/using-the-library/library-of-things/ and /open-window-hub/ (possible assistive-device lending; low priority, unchecked)
- The 2025 MiWay Annual Accessibility Report PDF (used only as a currency date)

---

## VERIFIED ABSENCES — with the method named

**A1. MiWay publishes NO support-person / attendant CARD, and no application for the single-fare provision.**
*Method:* full sitemap enumeration of the MiWay subsite (`wp-sitemap-posts-page-1.xml`, **40 URLs**, listed and read) — `/travelling-with-us/accessible-services/` is the only accessibility page and there is no support-person, attendant, card or application page anywhere in the subsite; plus both fare pages loaded and read; plus a targeted web search that returned only the same two City pages and third-party directory mirrors of them. The benefit is real and is stated twice; the artefact a caregiver would apply for does not exist.
*Strength:* enumeration + two independent directory mirrors. **Not yet browser-confirmed for a collapsed accordion** → BROWSER-NEEDED #1. I would ship the row on this and let the browser pass harden it.

**A2. Mississauga's own curated accessibility index is NOT an enumeration of the City's disability services.**
*Method:* loaded `/our-organization/accessibility-at-the-city/` and counted its links (8), then compared against the programs I found by sitemap enumeration and link-following. Six substantive programs are absent from it, named in the METHOD section above. This is a finding about method, not about Mississauga — record it so the next area's finder does not treat a curated index as complete.

**A3. The Mississauga Multi-Year Accessibility Plan 2023–2028 does not enumerate resident-facing programs.**
*Method:* downloaded the PDF, extracted all 11 pages to text (17,697 chars), grepped the full text for `program|service|subsid|support person|inclusion|adapted|therapeutic|library|transhelp|miway|fund|grant|assist`. Every hit is a strategic commitment or a corporate/employment initiative. Recording this because "a multi-year accessibility plan enumerates programs" was an explicit expectation in my brief, and for Mississauga it is **false** — the plan is AODA-compliance-shaped. Do not spend a second pass on it.

---

## BLOCKS AND HOW I GOT ROUND THEM
- `/services-and-programs/accessibility/` → **404**. My guess at the index path was wrong. Cleared by sitemap enumeration, which gave the real path `/our-organization/accessibility-at-the-city/`. This is the "extract child URLs, don't guess them" rule biting exactly as documented.
- The **ActiveNet registration catalogue** (`anc.ca.apm.activecommunities.com/activemississauga/…`) is a JavaScript single-page app. WebFetch cannot read it, so **no Adapted-program prices exist in my output**. Not worked around — escalated as BROWSER-NEEDED #3.
- The **2024 status update PDF** is a scanned image; `pypdf` defeated. Not worked around — escalated as BROWSER-NEEDED #4. I did not attempt OCR.
- No 403s, no WAFs, no bot-blocking encountered on mississauga.ca. `r.jina.ai` was not needed and was not used.

---

## SUB-AGENTS SPAWNED (2, one level deep, both declared model `opus`)

**Sub-agent 1 — BRAMPTON.** Asked for: brampton.ca corporate accessibility index + multi-year accessibility plan PDF; recreation adapted/inclusive programs and support-worker admission policy; ActiveAssist (Brampton) current amounts and eligibility prose verbatim as a correction check; **Brampton Transit support-person/attendant card on conventional transit (the required deliverable)** plus low-income fare; Brampton Library home delivery / accessible formats / assistive tech; municipal accessible parking permits, snow/yard assistance, tax rebates with a disability route; Accessibility Advisory Committee; francophone services published by the City. Given the full evidence bar, the "Ontario"-suffix search rule, the fetch-only-is-not-absence rule, the carried-inventory exclusion list, and an explicit prohibition on spawning its own sub-agents. Output file: `01_municipal_sub_brampton.md`.
*Returned:* see that file and the summary section below.

**Sub-agent 2 — CALEDON + FRANCOPHONE.** Asked for: caledon.ca corporate accessibility index + **Multi-Year Accessibility Plan PDF read locally**; recreation adapted/inclusive programming and the current verbatim eligibility/cost/contact for the carried row "Caledon Recreation Support & Inclusion Services"; what Caledon actually has for transit (Caledon Transit On-Demand / GO) and whether it publishes anything on accessibility, support-person travel or low-income fares — **as a verified absence if nothing is published**; Caledon Public Library accessible services; municipal accessible parking, snow/windrow assistance, tax/water rebates with a disability route; Accessibility Advisory Committee; **plus the francophone municipal axis across all three cities**. Explicitly warned that Caledon is small and rural and must not come out thin by default, that its programs typically sit in collapsed accordions and PDFs, and that it may not spawn its own sub-agents. Output file: `01_municipal_sub_caledon.md`.
*Returned:* see that file and the summary section below. (Confirmed working — it had already appended a Caledon windrow-removal row to `notes/phone_ledger.md` while I was writing this.)

Per the rule, I read both sub-agent output files back myself rather than trusting the returned summaries.

---

## COST / EFFORT
- **My own tool calls: approximately 31** (3 Bash enumeration/extraction batches, ~18 WebFetch, 2 WebSearch, file writes).
- Two sub-agents, each running its own budget under the shared per-agent-tree WebSearch ceiling.
- **I did NOT run out of WebSearch** — I used 2 of my own calls. Lead-with-enumeration kept the search budget almost entirely intact for the sub-agents.
- Wall clock for my own pass: roughly 20 minutes.

---

## HANDOFF NOTES FOR OTHER FINDERS
- **For the 211 / community-index finder:** the Peel community index is **CIOC** — `http://peel.cioc.ca/`, named "Peel Database" on the City's own older-adults page. Peel records are **also mirrored on the Halton CIOC instance** under a `PEL` record prefix (`halton.cioc.ca/record/PEL0002` = MiWay, `halton.cioc.ca/record/PEL0572` = NSTAL). Per v1.13 establish that instance's result cap empirically before making any enumeration claim from it, and note that Halton's CIOC was measured at 145 — do not assume Peel's is the same number.
- **For the Halton area file, if anyone revisits it:** **Next Step to Active Living accepts Halton residents** ("Must be a Mississauga or Halton region resident"). A Mississauga-run adult day program is a Halton candidate too.
- **For the CMSM finder:** the Child Care Fee Subsidy and the property-tax rebate both surface on City pages but are Region of Peel programs; I did not sweep them beyond noting the Mississauga delivery route for the rebate.
