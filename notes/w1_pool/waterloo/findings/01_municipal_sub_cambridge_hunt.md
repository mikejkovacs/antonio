# HUNT RECORD — City of Cambridge, Ontario (cambridge.ca)
# FINDER: municipal-sub / Cambridge. Model: **claude-opus-5** (declared by parent).
# Date: 2026-08-21. STATUS: COMPLETE.
# Sub-agents spawned: **NONE** (task forbade it).
# **WebSearch calls used: ZERO. I did not run out of search — I never used any.**
#   The entire sweep was done by sitemap enumeration + direct URL probing + raw-HTML grep,
#   as the brief instructs. This leaves the whole shared agent-tree search budget intact
#   for siblings. Recorded explicitly because "converged without search" and "truncated by
#   the search cap" must be distinguishable, and this is the former.
# Approximate tool calls: ~22. Wall time: roughly one working session, single pass, no retries needed.

## Method, in order

1. **Read the shared finder brief** `/Users/michaelkovacs/Developer/Antonio/notes/w1_pool/00_finder_brief.md` in full.
2. **Wrote both output files as stubs in the FIRST tool call**, before any fetching, and
   appended after every verified cluster (6 separate appends). Nothing was held in memory to
   the end. Per the brief's host-sleep rule.
3. **Sitemap first.** `https://www.cambridge.ca/sitemap.xml` → HTTP 200, 152,600 bytes,
   **651 `<loc>` URLs** extracted. This was the primary enumeration for the whole sweep.
   The sitemap also carries `<lastmod>` per URL, which I used for currency evidence.
4. **Direct URL probing** of every plausible page, with `curl -s --compressed` per the brief's
   gzip rule. **Every fetch verified by its BODY, not its status** — byte counts recorded below
   and readable content quoted in the findings file. No parked domain, no "Page non trouvée",
   no Cloudflare interstitial, no zero-byte body encountered on this host.
5. **Raw-HTML grep, not rendered text.** This was decisive — see "The accordion trap" below.
6. **Local text extraction** via a namespaced helper script
   `<scratchpad>/detext.py` (namespaced per the shared-`/tmp` rule; the session scratchpad is
   agent-private, never bare `/tmp`).

## Every URL fetched, with status and byte count (ALL verified by body)

### cambridge.ca — primary sweep
| URL (path under https://www.cambridge.ca) | Status | Bytes | Notes |
|---|---|---|---|
| /sitemap.xml | 200 | 152,600 | 651 URLs — the enumeration backbone |
| /resident-services/equity-accessibility/ | 200 | 109,237 | section index |
| /resident-services/equity-accessibility/accessibility/ | 200 | 88,138 | ★ CAAC, AODA route, MYAP, NAAW provider list |
| /resident-services/equity-accessibility/accessibility-applications/ | 200 | 75,190 | ★ PAL full name, 4 intake forms |
| /resident-services/equity-accessibility/support-accommodations/ | 200 | 96,739 | ★ richest page on the site — Leisure Buddy, Sunblast, inclusion facilitators, PAL |
| /resident-services/roads-sidewalks/snow-removal-assistance-program/ | 200 | 82,421 | ★ 7 collapsed accordions |
| /resident-services/taxes/ | 200 | 114,002 | ★ the tax deferral, accordion 9 of 10 |
| /resident-services/taxes/property-tax-account-billing/ | 200 | 81,508 | billing only — confirms Phase A's read of THIS page |
| /recreation-culture/camps/ | 200 | 169,323 | ★ 2026 subsidy dates |
| /recreation-culture/funding-grants/ | 200 | 166,495 | ★ both grants |
| /recreation-culture/activities-guide-program-registration/ | 200 | 109,054 | ★ Activities for Less entry point |
| /recreation-culture/pools-aquatics/fees-memberships/ | 200 | 89,487 | verified absence (no PAL/AFL line) |
| /recreation-culture/pools-aquatics/swim-schedules-lessons/ | 200 | 155,749 | ★ Sensory Swim / AquaBility |
| /resident-services/parking/parking-permits/ | 200 | 79,293 | ★ accessible parking, $400 fine, no exemption |
| /resident-services/parking/parking-tickets/ | 200 | 73,788 | verified absence (no disability ground) |
| /resident-services/water-sewer/water-account-billing/ | 200 | 100,433 | verified absence (leak-only relief) |
| /resident-services/utilities/ | 200 | 87,436 | verified absence |
| /resident-services/fire-department/ | 200 | 73,422 | verified absence (no registry) |
| /resident-services/fire-department/fire-safety/ | 200 | 97,551 | only hook = strobe smoke alarms, info-only |
| /resident-services/emergency-planning-preparedness/ | 200 | 111,389 | verified absence (no registry) |
| /resident-services/hospitals-healthcare/ | 200 | 79,316 | fetched; routing content, nothing municipal in scope |
| /resident-services/weather-wellness/ | 200 | 81,832 | fetched; generic heat/air-quality advice |
| /business-building-development/building-planning/building-permits/ | 200 | 131,913 | verified absence (no fee waiver) |
| /business-building-development/building-planning/affordable-housing/ | 200 | 78,425 | routes to Region |
| /business-building-development/building-planning/additional-residential-units/ | 200 | 81,109 | ARU $10k grant |
| /mayor-city-council-government/boards-committees/ | 200 | 103,344 | ★ Accessibility Advisory Committee |
| /mayor-city-council-government/accessible-content/ | 200 | 88,247 | fetched |
| /news/posts/city-launches-new-pilot-micro-grant-program/ | 200 | (read) | ★ micro-grant launch |

### Off-sitemap first-party hosts — where the real numbers lived
| URL | Status | Bytes | Notes |
|---|---|---|---|
| https://online3.cambridge.ca/activitiesforless | 200 | 32,213 | ★★ **the entire LICO income table, the $300 value, the 20-day processing, the 7 drop-off points, the NOA-only proof rule.** NONE of this is on cambridge.ca. |
| https://online2.cambridge.ca/palcardapp | 200 | 31,892 | ★★ **full PAL eligibility, age floor 4, temporary cards, attendant rules, the whole reciprocity table.** NONE of this is on cambridge.ca. |
| https://form.cambridge.ca/Community-Services/Leisure-Buddy | 200 | 104,530 | intake form live |
| https://form.cambridge.ca/Community-Services/Program-Ready-Checklist | 200 | 92,941 | live |
| https://form.cambridge.ca/Community-Services/Participant-Information-Form | 200 | 273,615 | live |

**★ The single most important methodological finding of this sweep:**
`online2.cambridge.ca` and `online3.cambridge.ca` are **separate hosts and are NOT in
cambridge.ca/sitemap.xml**. A sitemap-only sweep — the approach the task told me to lead with —
finds the program NAMES and misses every NUMBER. Both hosts were reached only by extracting
outbound `href`s from the cambridge.ca pages. **Any sibling finder sweeping Kitchener / Waterloo /
the townships should extract and follow outbound `online*.<city>.ca` and `form.<city>.ca` links,
not just enumerate the sitemap.** This is worth promoting into the shared runbook.

## The accordion trap — measured on this host, twice

The task warned that a past agent wrote "no fee-assistance program" while the program sat in a
collapsed JS accordion. **That trap is live on cambridge.ca and I hit it twice.** Both were
recovered only because I grepped the RAW HTML rather than reading extracted text:

1. **The property tax deferral for disabled persons** sits inside
   `collapse_097642cc-8d37-487c-adb4-4f012acba504_9` — the **ninth of ten** accordions on
   `/resident-services/taxes/`. This is the item Phase A could not confirm. It is also NOT on
   `/resident-services/taxes/property-tax-account-billing/`, which is the page Phase A read and
   which genuinely is billing/portal content — **Phase A's observation was accurate about the
   page it looked at, and wrong only about which page to look at.**
2. **The Snow Removal Assistance Program's entire operational spec** — the 50-person cap
   consequences, the waitlist rule, the no-reapplication rule, the CSC pay-for-service
   alternative, and the whole what-is-cleared specification — sits in **seven** accordions
   (`collapse_3e099d65-dc58-4ce8-a214-dd1f0048f145_1` … `_7`). A rendered-text read returns the
   opening paragraph and the eligibility bullets and loses everything else.

Also accordion-hidden: Activities for Less (`collapse_5bae1ba5-…_4`), both grants
(`collapse_395d6d04-…`, `collapse_dc0fb0b6-…`, `collapse_d70f5c69-…`), the swim program
descriptions (`collapse_29e967ae-…`), the NAAW committee list and CAAC
(`collapse_9e01f49b-…`, `collapse_44b54cea-…`), and the ARU how-to-apply
(`collapse_dceef708-…`). **On this CMS, accordion content is present in the served HTML** — it is
CSS/JS-collapsed, not lazy-loaded — so `curl` + grep recovers it fully. No browser was needed.

## GovStack / CMS-origin confirmation
The task's predicted pattern is confirmed. PDFs and documents serve from
`https://media-003-ca.cdn.govstack.com/cambridge-ca/media/<hash>/<filename>`:
- 2026 parking permit applications ×4, e.g. `…/media/wfhfpu2i/2026-residential-parking-permit-application-remediated.pdf`
- MYAP 2024-2025 progress report `…/media/ag3fujps/myap-2024-2025-progress-rep-ro.docx`

**A bonus:** the GovStack links carry a `src=` query parameter that preserves the **pre-rebuild
cambridge.ca URL**, e.g. `src=https%3A%2F%2Fwww.cambridge.ca%2Fen%2Flearn-about%2Fresources%2FMYAP-2024-2025-Progress-Report.docx`.
That means the old `/en/<section>/<Page>.aspx` URL structure is recoverable from live links —
useful for Wayback lookups on this and the sibling Waterloo-region municipal sites, which are
likely on the same platform.

## Currency evidence gathered (sitemap `lastmod`, first-party)
| Page | lastmod |
|---|---|
| /resident-services/taxes/ | **2026-07-14** |
| /recreation-culture/camps/ | **2026-06-16** |
| /resident-services/equity-accessibility/support-accommodations/ | **2026-04-02** |
| /resident-services/roads-sidewalks/snow-removal-assistance-program/ | **2026-03-27** |
| /news/posts/city-launches-new-pilot-micro-grant-program/ | 2026-02-19 |
| site root | 2026-08-19 |

Plus dated artefacts inside the content: the AFL application is titled "**2026** Activities For
Less" and demands the "**2025** tax year" NOA; the camps page carries live **March 11 / March 15 /
June 15 2026** subsidy deadlines; the Community Grants page publishes a **2026-09-30 → 2026-11-30**
intake for the 2027 cycle plus **Oct 19** and **Nov 18 2026** information sessions; four **2026**
parking permit PDFs; a **2024-2025** progress report against a **2024–2028** accessibility plan.
**Currency is not in doubt anywhere in this modality.**

## Queries and probes that returned NOTHING (recorded per the brief)
- Raw-HTML grep across **every** Cambridge page fetched for `vulnerable person|vulnerable persons registry|special needs registry|medical registry` → **zero matches sitewide.**
- Grep of `/resident-services/parking/parking-tickets/` for `disab|accessib|exempt|appeal|screen|dispute|assist|relief|hardship` → only navigation-chrome matches, zero body matches.
- Grep of the aquatics fee schedule for `PAL|adapt|assist|activities for less|support person|attendant` → only an unrelated "Children aged two and under are free".
- Grep of `/resident-services/utilities/` and `/water-account-billing/` for `arrear|low.income|hardship|subsid|defer|disab` → no income- or disability-keyed match.
- Grep of the building-permit page for `waiv|exempt|ramp|barrier|disab` → only the site-wide AODA disclaimer and Building-Code "elevator" references.
- Grep of the taxes page's `href`s for a deferral/rebate application form or PDF → **no link exists**; the only published route is physical pickup.
- Sitemap term scan for `activities-for-less`, `pal`, `leisure-buddy`, `sunblast` as URL slugs → **none exist as pages.** All four live inside other pages' accordions.

## VERIFIED ABSENCES — each with GRAIN, METHOD and SOURCE
Stated per the brief's rule: "no programme keyed to disability" and "no help available" are
different findings, and I have said which each time.

1. **No municipal vulnerable-persons / special-needs / medical registry.**
   GRAIN: the City of Cambridge and Cambridge Fire Department's own published services.
   METHOD: full sitemap enumeration of all 8 `/fire-department/*` paths + 3 full page fetches
   (73,422 / 97,551 / 111,389 bytes) + sitewide raw-HTML grep across all 28 fetched pages.
   SOURCE: cambridge.ca. **This is an absence of the service entirely, not merely of a
   disability keying** — no registry exists and the City makes no referral to a Waterloo
   Regional Police or regional one. Whether the Region or WRPS runs one is out of my modality
   and is handed to the regional finder.

2. **No disability-grounds parking-ticket appeal, and no fee/time exemption for Accessible
   Parking Permit holders.** GRAIN: the City's own parking pages. METHOD: 2 full fetches + grep.
   SOURCE: cambridge.ca. **Absence of a DISABILITY-KEYED provision only** — the ordinary ticket
   dispute route exists and is open to everyone. And the City states the positive-negative
   explicitly: "Accessible spaces are subject to the same rates and regulations as regular
   spaces." That quote makes this a confirmed policy, not an inferred gap.

3. **No income- or disability-based water/utility relief or arrears assistance.**
   GRAIN: City water and utility billing. METHOD: 2 full fetches + full read + grep.
   SOURCE: cambridge.ca. **Absence of an INCOME/DISABILITY-KEYED program** — a leak-adjustment
   mechanism does exist but its gate is a repaired physical leak with proof of repair, so
   inability to pay qualifies for nothing.

4. **No home-accessibility, renovation, ramp grant, or permit-fee waiver for an accessibility
   retrofit.** GRAIN: City building/planning/housing programs. METHOD: sitemap enumeration of
   `/business-building-development/*` + 3 full fetches + grep. SOURCE: cambridge.ca.
   **Absence of a DISABILITY-KEYED building benefit** — the ARU $10k grant exists with no
   disability hook, and provincial/federal retrofit programs are already carried.

5. **No City-run family-facing affordable-housing or secondary-suite program.**
   GRAIN: the City's affordable-housing page. METHOD: full fetch + read.
   SOURCE: cambridge.ca, which routes explicitly: "Community housing in Cambridge is run by the
   Region of Waterloo." **Absence at the municipal tier, with the service confirmed to exist at
   the regional tier** — this is a routing finding, not a gap in help.

6. **Individuals cannot access the Community Grants Program.** GRAIN: that program.
   METHOD: quoted exclusion list. SOURCE: cambridge.ca. **But NOT an absence of individual
   grant access in Cambridge** — the Cambridge Community Connections micro-grant explicitly
   admits "Individual resident" and names "Experiencing disability" as a priority. Recording
   only the first half would have been the exact "no help available" error the brief warns about.

7. **No stale municipal transit claim on cambridge.ca.** GRAIN: pages I fetched.
   METHOD: the transit claims I hit were on the PAL application and are current and
   City-flagged-as-new. NOT a full sweep of `/resident-services/transportation/` — see below.

## Blocks encountered and how I got round them
**None.** No 403, no 404, no TLS error, no bot-block, no gzip-binary read, no JS-only page on
any host in this modality. `r.jina.ai` was NOT needed and was not used. The only obstacle was
the accordion/collapsed-content trap, defeated by grepping raw HTML instead of extracted text
(described above). Recorded plainly because a clean run should be distinguishable from a lucky one.

## Things I did NOT settle — hand these on
1. **The Sunblast / Imagination Station and Adaptive Sport FEES.** Not published on any
   cambridge.ca page; they are priced inside CORAL (ActiveNet,
   `anc.ca.apm.activecommunities.com/cambridgeont`). I did not drive the CORAL catalogue —
   it is a JS registration app and out of proportion for this modality. A verifier wanting the
   dollar figure should either load the CORAL deep links in a browser or phone
   inclusion@cambridge.ca. Everything else about both programs (ages, ratio, hours, route) is
   settled and quoted.
2. **Whether Cambridge's tax deferral is the Region of Waterloo's s.319 program or a purely
   municipal one.** The City describes it in its OWN voice ("one of the tax rebate programs the
   City of Cambridge offers") and never names the Region. What IS settled: a Cambridge homeowner
   on ODSP can apply to the City for a deferral, annually, after final bills, minimum $50, form
   picked up at 50 Dickson Street. The Region-relationship question belongs to the regional
   finder — if the Region publishes a region-wide deferral, the two records must be reconciled
   rather than double-authored.
3. **The exact day/time grid for Sensory Swim.** The schedule is a rendered table; I confirmed
   the program, its description and that it occupies multiple weekly blocks (9–11 am,
   11:30 am–1 pm, 1–2:30 pm among them) but did not reconstruct the full day mapping from HTML.
   Best read in a browser.
4. **The ARU Financial Assistance program document.** Deliberately unpublished — obtainable only
   by emailing planning@cambridge.ca. Its qualifying criteria are therefore not web-verifiable.
5. **`/resident-services/transportation/`** — present in the sitemap, NOT fetched in depth.
   Deliberate: transit is regional and explicitly out of my modality. Flagging it so the
   orchestrator knows it is unexamined rather than assuming I cleared it. **If anyone wants the
   "stale municipal transit page" check completed, that one page is the gap.**
6. **The MYAP 2024–2028 PDF and the 2024-2025 progress report** were located and their URLs
   verified but their full contents were not extracted. They may contain commitments (e.g. the
   stated "Expanding and enforcing accessible parking at City facilities") that a deep-dive would
   want.
7. **The N1R 5W8 vs N1R 8S1 postal-code discrepancy** for 50 Dickson Street (Tax Office vs
   Recreation and Culture). Both are first-party and current. Not resolvable from the web;
   carry the department-specific one.

## Cross-modality hand-offs (things I found that are NOT mine)
1. **★ The NAAW Committee roster** on the City accessibility page is a first-party list of
   Waterloo Region disability agencies: **Bridges to Belonging Waterloo Region, Canadian Hearing
   Services, CNIB, Community Support Connections, Independent Living Waterloo Region, KW
   Access-Ability, KW Habilitation, Thresholds Homes and Supports.** Route to the charity/provider
   finder rather than letting it be re-derived. (Brief's caution applies: "Independent Living"
   named a program elsewhere that required a permanent PHYSICAL disability — read eligibility,
   not the name.)
2. **★ `loc_employnext` already exists in `data/local_resources.csv`** as "EmployNext —
   Employment Ontario service system manager (**KW**-Barrie)" — a carried body whose catchment
   already covers Kitchener-Waterloo and therefore Cambridge. Any W1 finder surfacing Employment
   Ontario for Waterloo Region must **extend that row's geography, not author a second**. This is
   the exact cross-area duplication the brief flags at ~18%.
3. **The PAL card is a multi-municipality artefact** administered by Cambridge but honoured in
   Kitchener, Waterloo, Woolwich, Wilmot, GRT and Guelph. Kitchener/Waterloo/township finders will
   hit it from their side. **One row, Cambridge-as-administrator, multi-municipality catchment** —
   not five rows. Note the gaps: North Dumfries and Wellesley do not appear in the table.
4. **Community Support Connections** (519-772-8787, info@cscmow.org) is a regional Meals-on-Wheels
   /community-support agency, not Cambridge-only. Same one-row caution.
5. **PAL → GRT Transit Support Person** is an INTERACTION worth modelling; confirm at
   https://www.grt.ca/en/rider-information/transit-support-person.aspx (regional finder).
6. **Region of Waterloo child care subsidy** — the subsidy is the Region's row; the City-side
   registration procedure and its 2026 dates are mine and are recorded.

## Defects found on the City's own site (report-worthy, and Layer 1 should not copy them)
1. **`inclusion@cambrdge.ca`** — misspelled domain in both the visible text and the `mailto:` href
   in the Step-1 intake instructions on /support-accommodations/. Every other instance on the site
   is correct. A caregiver following the intake instructions emails a dead domain.
2. **Leisure Buddy described contradictorily** — "trained program staff" on one page,
   "connects **volunteers**" on another, sharing one form URL.
3. **"Adapted Leisure Swim" vs "Sensory Swim"** — one program, two names, and the name used in
   the accessibility section does not appear on the schedule at all.
4. **"Wilmont"** for Wilmot Township in the PAL reciprocity table.
5. **"Canadian Hearing Society"** on the fire-safety page (renamed to Canadian Hearing Services
   years ago; the City's own accessibility page uses the current name).
6. **A legacy CMS mailer with a double slash and a pre-rebuild `ref`** as the only water-billing
   appeal route.
7. **Six different phone numbers** across programs — (519) 623-1340 general; 623-1340 ext. 4531
   AFL; 519-513-2823 AFL (conflicting); (519) 513-7076 accessibility; (519) 623-1340 ext. 4248
   Community Connections; (519) 513-6705 Community Grants. Carry the program-specific one.
8. **A personal staff mailbox (`tavaresz@cambridge.ca`)** used as the public AFL contact where a
   program mailbox (`activitiesforless@cambridge.ca`) exists. Prefer the durable one.
9. **Jumpstart linked over plain `http://`** in two places.

## Compliance notes against the brief
- ✅ "Ontario" suffix rule: **not applicable — I ran zero web searches.** No namesake-city
  contamination was possible. Every source was a first-party cambridge.ca-family host reached by
  direct URL.
- ✅ Every 200 verified by body, with byte counts; `curl --compressed` used throughout.
- ✅ Sitemap-led, search kept for disambiguation (and never needed).
- ✅ Raw-HTML grep, not rendered text — and it mattered twice.
- ✅ GovStack CMS-origin host checked and confirmed.
- ✅ Pre-flag grep against `data/programs.csv` and `data/local_resources.csv` run for 15 terms;
  every non-zero hit individually inspected and shown to be a non-Waterloo entity.
- ✅ Corrections quote BOTH sides (the Phase A tax-relief claim; the Leisure Buddy staffing
  contradiction; the Adapted-Leisure-Swim/Sensory-Swim naming).
- ✅ Absences carry grain + method + source, and distinguish "no disability-keyed programme"
  from "no help available".
- ✅ Both output files written in the first tool call and re-saved 6 times during the run.
- ✅ No files committed; no `git add` performed. Nothing outside my two output paths was touched.
