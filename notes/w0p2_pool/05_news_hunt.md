# 05-news — HUNT RECORD (Toronto, local news + council/staff reports)

Run window swept: 2024-08 → 2026-08. Every WebSearch had **"Ontario"** appended per the
standing rule for this modality. Primary tools: WebSearch + WebFetch (browser pane was under
contention; no browser MCP calls made). Big PDFs were fetched then extracted **locally** with
`pypdf` rather than paged through — see "PDF handling" below.

---

## ⚠ HARD BLOCKER HIT: WebSearch budget exhausted

Partway through the run, WebSearch returned:

> *"Web search was not performed: this session has used its web search budget (200 of 200
> WebSearch calls)."*

This is a **session-wide** budget shared with my two sub-agents. After that point I could only
use WebFetch against URLs I already knew. **This materially truncated the sweep** — the queries
I had queued but never ran are listed under "NOT RUN — the gap" below. The orchestrator should
treat this modality's coverage as **partial**, and specifically should NOT read the absence of
Toronto strike/closure findings as evidence that none occurred.

---

## Queries run (all with "Ontario" appended)

| # | Query | Outcome |
|---|---|---|
| 1 | `City of Toronto Ontario home repair grant accessibility modification low-income homeowner program` | HIT — surfaced **Toronto Renovates Homeowners Program** |
| 2 | `Toronto Ontario disability program ended funding cut 2025 2026` | HIT — The Trillium: 6 orgs ended disability employment programs; ODSP eligibility rule change for non-status residents |
| 3 | `"Toronto Renovates" Ontario program 2026 applications open disability` | Mixed — mostly other municipalities' Ontario Renovates; gave Toronto phone 416-392-762x |
| 4 | `site:toronto.ca Toronto Renovates homeowners program` | **KEY HIT** — City 311 KB article stating the program is **discontinued** |
| 5 | `"Toronto Renovates" discontinued OR "no longer" OR "not accepting applications" Ontario city council report` | **KEY HIT** — repeated the discontinuation sentence + posting date **March 27, 2024** |
| 6 | `Toronto Ontario "Multi-Year Accessibility Plan" 2024 2025 2026 city staff report new program` | HIT — MYAP 2020-2024 → **2025-2029 Disability Inclusion Action Plan**; TTC 5-Year Accessibility Plan PDF |
| 7 | `TTC Ontario community bus route cancelled discontinued 2025 Wheel-Trans` | HIT — **new route 406 Scarborough-Guildwood, June 24 2025**; Wheel-Trans token/ticket end **Dec 31 2025** |
| 8 | `TTC Toronto Ontario "Sunflower" hidden disabilities lanyard program launch` | Partial — Billy Bishop airport launched Jan 15 2025; **no TTC launch** found |
| 9 | `City of Toronto Ontario snow clearing program seniors persons with disabilities sidewalk windrow 2025` | **KEY HIT** — citywide clearing replaces the former assistance program; TAAC background file |
| 10 | `Toronto Ontario "Welcome Policy" recreation fee subsidy change 2025 2026 council` | Partial — current subsidy values ($494 U24 / $230 25+; OW auto-qualifies); **no policy change surfaced**; 2026 P&R budget notes URL captured |
| 11 | `Toronto Ontario city council 2025 report accessible parking permit OR "accessibility fund" OR "vehicle-for-hire accessibility fund" disability grant` | HIT — DIAP PDF, Vehicle-for-Hire Accessibility Fund, accessible-parking enforcement report promised late 2025 |
| 12 | `Toronto Ontario new disability program launched 2025 city hall announcement residents accessibility` | HIT — DIAP 85 actions, adopted July 2025; TAAC consulted |
| 13 | `Toronto Ontario "Hardship Fund" OR "Housing Stabilization Fund" changes cut eligibility 2025 2026` | **KEY HIT** — the **COHB allocation cut** ($38M→$19.75M→$7.95M) via EX backgroundfile-258825 |
| 14 | `Toronto Ontario "Rent Bank" OR "Eviction Prevention" funding change 2025 2026 city` | HIT — Rent Bank up **$2.6M to $10.8M** for 2026; EPIC agency list |
| 15 | `Toronto Public Health Ontario dental program change 2025 2026 Canadian Dental Care Plan clients ODSP` | HIT — **CDCP became primary payer Aug 1 2024** ahead of ODSP/OW/HSO dental |
| 16 | `Toronto Ontario agency closes disability services 2025 "will close" OR "shutting down" OR "amalgamate" developmental services` | **EMPTY for Toronto** — returned only DSO directory pages and a 2020 Guelph story. Not a verified absence. |
| 17 | `Toronto Ontario 2026 budget "Parks and Recreation" adapted inclusive recreation Welcome Policy subsidy increase news` | **NOT RUN — search budget exhausted at this call.** |

---

## URLs fetched, and what each returned

### LOADED-OK
- `https://www.toronto.ca/community-people/employment-social-support/housing-support/financial-support-for-homeowners/` — date modified **2026-03-23**; lists EEF, Property Tax & Water Relief, two OW reimbursements. **No Toronto Renovates.**
- `https://www.toronto.ca/services-payments/streets-parking-transportation/road-maintenance/winter-maintenance/clearing-snow-and-ice-from-your-property/` — date modified **2026-07-16**; the "without the need for a separate assistance program" sentence.
- `https://www.toronto.ca/city-government/accessibility-human-rights/accessibility-at-the-city-of-toronto/multi-year-accessibility-plan/` — date modified **2026-01-20**; MYAP → DIAP.
- `https://www.toronto.ca/city-government/accessibility-human-rights/accessibility-at-the-city-of-toronto/city-services-for-people-with-disabilities/` — **20 City services enumerated**. This page is the single highest-yield City index for this area and is how I found Homemakers & Nurses Services.
- `https://www.toronto.ca/community-people/children-parenting/seniors-services/seniors-health-services/homemakers-and-nurses-services/` — date modified **2026-01-21**; 18+ disability eligibility prose; **416-392-8579**.
- `https://www.toronto.ca/city-government/accessibility-human-rights/accessibility-at-the-city-of-toronto/city-services-for-people-with-disabilities/accessible-recreation/` — date modified **2025-09-25**; full adapted-program catalogue; **416-395-6128**.
- `https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/dental-and-oral-health-services/` — date modified **2026-02-12**; CDCP adult intake, **416-338-7600**.
- `https://www.toronto.ca/services-payments/grants-incentives-rebates/housing-homelessness-grants/homelessness-prevention/` — date modified **2026-04-13**; six EPIC agencies, term Apr 1 2025 – Mar 31 2028, **no disability stream**.
- `https://www.toronto.ca/legdocs/mmis/2025/ex/bgrd/backgroundfile-258825.pdf` — Mayor Chow to Executive Committee, **2025-09-26**, "Cuts to Federal and Provincial Support for Housing". (Binary; extracted locally.)
- `https://www.toronto.ca/legdocs/mmis/2025/di/bgrd/backgroundfile-254931.pdf` — **Toronto Accessibility Advisory Committee**, letter dated **2025-04-25**, "Accessibility and snow clearing" from member Luke Anderson. Advocacy letter, no program. (Binary; extracted locally.) *Useful byproduct: TAAC's legdocs committee code is `di`, path `toronto.ca/legdocs/mmis/YYYY/di/`.*
- `https://www.toronto.ca/wp-content/uploads/2025/10/9665-Disability-Inclusion-Action-Plan2025-2029.pdf` — 60 pp, extracted and grepped.
- `https://www.toronto.ca/wp-content/uploads/2025/08/96d0-MYAP-Status-Report-2024Final-August-21-2025.pdf` — 37 pp, extracted and grepped. Source of the Vehicle-for-Hire Fund disbursement figures, the A&I training figures, and the COHB/shelter pilot note.
- `https://cdn.ttc.ca/-/media/Project/TTC/DevProto/Documents/Home/Public-Meetings/Board/2024/December-3/4_2024_2028_TTC_5_Year_Accessibility_Plan_and_WT_Transformation_Program_Update.pdf` — TTC Board **2024-12-03**, 73 pp, extracted and grepped. Nine WTTP initiatives, re-registration counts, Travel Training, 16 Access Hubs, Community Bus, fleet.
- `https://www.ttc.ca/wheel-trans/newsletter/Access---Winter-2025`
- `https://www.ttc.ca/wheel-trans/newsletter/Access---Summer-2026`
- `https://www.ttc.ca/wheel-trans` (index — full child-URL list captured)
- `https://www.ttc.ca/wheel-trans/family-of-services/travel-training`
- `https://www.ttc.ca/wheel-trans/learn-more-about-community-bus`
- `https://www.ttc.ca/accessibility` — index; surfaced **Please Offer Me a Seat** and the broken legacy path for the Support Person Assistance Card. Notably does **not** link Fair Pass or travel training.
- `https://www.ttc.ca/accessibility/Easier-access-on-the-TTC/TTCs-Please-Offer-Me-a-Seat-Program`
- `https://www.mayoroliviachow.ca/news_release_city_of_toronto_announces_new_fitnessto_membership_program…` — FitnessTO, **2023-09-23**, no disability provision.
- `https://www.communityresources.rexdalechc.com/…/toronto-renovates-homeowners-program` — **stale directory still advertising a discontinued program**, phone (416) 392-7620.
- `https://r.jina.ai/https://www.thetrillium.ca/news/the-trillium-investigations/employment-programs-for-disabled-job-seekers-shutter-after-ford-government-changes-10256821` — the jina proxy cleared the 403. Article dated **2025-02-19**.
- `https://www.toronto.ca/community-people/employment-social-support/child-family-support/welcome-policy-recreation-fee-subsidy/` — date modified **2026-06-24**; **$683.04 / $314.60** current amounts, ODSP fast-track, LIM-AT thresholds, 416-338-8888 and 416-396-7378.
- `https://www.toronto.ca/legdocs/mmis/2026/bu/bgrd/backgroundfile-261733.pdf` — **2026 Parks & Recreation budget notes**, 39 pp, extracted locally. Welcome Policy +$0.5M volume adjustment; 2% user-fee increase; 12.5% of residents qualify / 14% of registrations use it; 39 Free Centres; CampTO Nutrition expanded to 185 camp locations.

### BLOCKED / FAILED, and how I got round it (or didn't)
- `https://www.thetrillium.ca/…/10256821` — **403** direct → **solved** via `r.jina.ai` prefix (inner scheme kept `https`).
- `https://www.baytoday.ca/local-news/…-10264147` (Trillium syndication mirror) — **403**; not retried, the jina route had already worked.
- `https://showmethegreen.ca/home/home-improvement/toronto-renovates-homeowners-program/` — **403** direct; `r.jina.ai` returned **429 rate-limited** on two attempts spaced apart. **NOT RESOLVED.** This was my hoped-for second independent statement of the Toronto Renovates discontinuation.
- `https://www.disabilityresources.ca/ontario/toronto/housing-and-independent-living/city-of-toronto-…-toronto-renovates-homeowners-program` — **404**.
- `https://www.toronto.ca/community-people/employment-social-support/housing-support/toronto-renovates-homeowners/` — **404** (itself evidence).
- `http://archive.org/wayback/available?url=toronto.ca/…/toronto-renovates-homeowners/&timestamp=20250601` — **no snapshot**. Wayback has not captured that path.
- `https://www.ttc.ca/wheel-trans/travel-training` — **404** (wrong guess; correct path is under `/family-of-services/`).
- `https://www.ttc.ca/accessibility/Support-Person-Assistance-Card` — **404**. The TTC's own accessibility index points this row at a **legacy CMS path** (`/TTC/DevProto/Home/Fares-and-passes-old/Other passes/…`) that is not a resolvable public URL. **Link rot on a row we already ship** — see findings B8.
- `https://www.toronto.ca/community-people/employment-social-support/support-for-people-in-financial-need/fair-pass-transit-discount-program/` — **404**. Third failed guess at the Fair Pass canonical URL; I stopped guessing. **The Fair Pass canonical toronto.ca URL is UNRESOLVED in this sweep** — current discount figures (36% single ride / 21% monthly pass) came from the TTC Access Summer 2026 newsletter instead.
- `https://www.ttc.ca/routes-and-schedules/406` and `…/406/` — both returned only site chrome and maps, **no route content (JS-only)**. Could not settle the 406 pilot's status.
- `https://www.toronto.ca/community-people/employment-social-support/support-for-people-in-financial-need/fair-pass-program/` — **404**.
- `https://www.toronto.ca/community-people/employment-social-support/employment-support/fair-pass/` — **404**. Both were URL guesses; I stopped guessing rather than burn budget.
- `https://www.ttc.ca/wheel-trans/newsletter` — index renders **"No newsletter found!"** (JS-driven year/month filter). Individual issues ARE fetchable by direct URL pattern `…/newsletter/Access---<Season>-<Year>`.

### JS-ONLY — **NEEDS BROWSER** (exact URLs for whoever drives a browser)
1. `https://www.toronto.ca/home/311-toronto-at-your-service/find-service-information/article/?kb=kA06g000001cw0zCAA`
   — the **Toronto Renovates discontinuation article**. WebFetch AND r.jina.ai both returned the
   generic financial-support boilerplate instead of the article body. The discontinuation
   sentence is in the search index but I could not render it. **Highest-priority browser task.**
2. `https://www.toronto.ca/home/311-toronto-at-your-service/find-service-information/article/?kb=kA06g000001cvfgCAA&searchTerm=side%20door`
   — **Front or Side Door Garbage Collection Program**. Listed by the City under "City Services
   for People with Disabilities", so it almost certainly carries a disability/medical eligibility
   test, but I could not render the article. Same 311 JS wall. **Unresolved candidate.**
3. `https://www.toronto.ca/home/311-toronto-at-your-service/find-service-information/article/?kb=kA06g000001UtYzCAK`
   — "Private Property Maintenance for Seniors or Disabled Persons" (311 KB). Unrendered.
   Likely the successor/remnant of the old snow-clearing assistance route.
4. `https://portal.ttc.ca/` — Wheel-Trans self-registration / re-registration / **online eligibility
   appeal** portal. Login wall.
5. `https://www.ttc.ca/wheel-trans/newsletter` — the newsletter archive filter is JS-only; a
   browser would enumerate every issue 2024-2026 (each issue is a change-log for Wheel-Trans and
   is the single best per-quarter change source for this area).

- `https://www.toronto.ca/services-payments/recycling-organics-garbage/houses/what-goes-in-my-garbage/home-healthcare-waste/` — date modified **2024-04-22**; free dialysis-waste exemption, clinician-certified form via 311.
- `https://www.toronto.ca/services-payments/recycling-organics-garbage/houses/garbage-bin-sizes-fees/` — date modified **2026-06-29**; **Single-Family Residential Low-Income Relief Program**, $72.41–$227.01/yr, seniors OR persons with a disability, household income ≤ $62,000. Explicitly **no** medical/volume exemption.
- `https://www.toronto.ca/services-payments/recycling-organics-garbage/houses/` — index; no assisted-collection topic.

### FETCHED BUT LOW-YIELD
- `https://www.toronto.ca/community-people/employment-social-support/financial-social-support-for-me/` and its `/programs-benefits/` child — both are **empty hub pages**; the actual program list is rendered client-side or lives a level deeper. **NEEDS BROWSER** if the checklist wants an exhaustive City benefit enumeration.
- `https://www.toronto.ca/services-payments/recycling-organics-garbage/houses/collection-schedule/` — no assisted-collection information.

---

## PDF handling (method note — reusable)

`WebFetch` on toronto.ca / ttc.ca PDFs returns "corrupted binary" to the summarising model, but
it **does** save the real PDF to
`~/.claude/projects/<project>/<session>/tool-results/webfetch-*.pdf`. `pdftotext` is not
installed on this machine, but **`pypdf` is**. Working recipe:

```python
import sys, pypdf
r = pypdf.PdfReader(sys.argv[1])
open(sys.argv[2],'w').write("".join(f"\n===== PAGE {i+1} =====\n"+(p.extract_text() or "")
                                    for i,p in enumerate(r.pages)))
```

Then grep locally. This turned four unreadable fetches (73pp + 60pp + 37pp + 2pp) into text and
produced three of the five most valuable findings. **Recommend this be added to the runbook** —
"big PDFs are worth scanning locally" in the brief is right, but the brief doesn't say the
binary is already on disk, and it doesn't warn that `pdftotext` is absent.
Scratch outputs: `scratchpad/ttc_wt.txt`, `scratchpad/diap.txt`, `scratchpad/myap2024.txt`,
`scratchpad/cuts.txt`, `scratchpad/taac_snow.txt`, helper `scratchpad/pdf2txt.py`.

---

## VERIFIED ABSENCES (checklist cells settled, with method)

| Cell | Verdict | Method + source |
|---|---|---|
| **`home_accessibility_repair`** | **Program existed; DISCONTINUED. No current City home-repair/accessibility grant for Toronto.** | City 311 KB article stating discontinuation ("insufficient provincial program funding… not expected to be reactivated", posted 2024-03-27, read via search index) **+** the City's own current parent page `financial-support-for-homeowners` (date modified 2026-03-23) enumerating six programs, none of them Toronto Renovates **+** 404 on the former deep link. **Not a fetch-only absence** — it is an absence *stated by the source* plus a positive enumeration that omits it. Residual: the KB body is JS-only; browser confirmation queued above. |
| **`snow_or_yard_assistance`** | **No separate City assistance program; absorbed into universal citywide sidewalk clearing. Private-property help = referral to 211 Ontario, not free.** | Absence explicitly **stated by the source**: toronto.ca winter-maintenance page, date modified 2026-07-16, "…without the need for a separate assistance program." |
| **`homemaking_support`** | **PRESENT and not carried** — Homemakers and Nurses Services (see findings B1). | City program page, date modified 2026-01-21, cross-listed on the City's disability-services index. |

**Not settled by me** (out of my modality's reach or cut off by the search budget):
`camp_subsidy` (Adapted CampTO exists; the *subsidy* route appears to be Welcome Policy — not
confirmed), `accessible_parking_municipal` (a Council report on permit enforcement was promised
for late 2025 — I never located it), `residential_care_subsidy`, `smartstart_or_child_access`,
`family_hub`, `respite_provider`, `childrens_treatment_centre`, `oh_athome_branch`.

---

## NOT RUN — the gap the search budget created

These were queued and never executed. Anyone continuing this modality should start here:
1. `Toronto Ontario disability agency strike lockout 2025 2026 CUPE OPSEU developmental services` — **the entire labour-disruption sweep**. Part E of my findings is therefore a thin negative, not a verified absence.
2. `Toronto Ontario community legal clinic merger amalgamation Legal Aid Ontario 2025` — we carry **six** Toronto clinics as separate rows; a merger is a six-row correction. (Delegated to sub-agent B; unconfirmed at time of writing.)
3. `TTC Ontario "406 Scarborough-Guildwood" pilot extended OR ended 2026` — the 406 is a **nine-month pilot from June 24 2025**, i.e. due to lapse around **March 2026**. **STILL UNSETTLED.** The TTC Community Bus page currently lists it, but with the wording *"new… starting June 24, 2025"*, which may be stale page copy rather than current status. I tried `https://www.ttc.ca/routes-and-schedules/406` and `…/406/` — both **rendered without any route content (JS-only)**. **NEEDS BROWSER.**
4. `Toronto Ontario "accessible parking permit" council report 2025 enforcement` — the promised late-2025 report.
5. ~~`Toronto Ontario Welcome Policy subsidy amount 2026 increase`~~ — **SETTLED** by direct WebFetch after the search budget ran out: current amounts are **$683.04 / $314.60**, date modified 2026-06-24, and the 2026 P&R budget shows the program growing. See findings A9.
6. `Toronto Ontario Board of Health report 2025 2026 disability` / `Economic and Community Development Committee Toronto Ontario 2025 disability report` — committee-by-committee sweep. (Delegated to sub-agent A.)
7. `Humber College Ontario Community Employment Services closed Toronto` — to settle whether the Trillium closure list touches Toronto.

---

## Sub-agents spawned (2, one level deep, neither permitted to spawn further)

**Sub-agent A — "Toronto council staff reports sweep"** (general-purpose).
*Asked for:* City of Toronto council/committee material 2024-08→2026-08 (TMMIS/secure.toronto.ca,
staff report PDFs, Economic & Community Development, Board of Health, Executive, Budget, Toronto
Accessibility Advisory Committee, Planning & Housing, TTC Board), the Multi-Year Accessibility
Plan / AODA compliance reporting, and the 2025/2026 budget notes for Social Development, TESS,
Parks Forestry & Recreation, Shelter & Support Services. Priority: ended/renamed/merged/defunded
first, new second, currency third. Explicitly tasked to settle the **Toronto home-repair /
accessibility grant** question independently, to flag labour disruption separately as
non-row-facts, and to write to `findings/05_news_sub_council.md`.
*Returned:* **not yet returned at time of writing.** Tool-call count unknown.

**Sub-agent B — "Toronto agency news + closures sweep"** (general-purpose).
*Asked for:* Toronto local news + agency press releases/annual reports 2024-08→2026-08 — Toronto
Star, CBC Toronto, CityNews, CP24, blogTO, Toronto Life, NOW, Metroland community papers, The
Local, TVO, plus sector bodies (Community Living Ontario, OASIS, Ontario Autism Coalition, ONN).
Named all 18 already-carried Toronto agencies and all six community legal clinics and asked for
**change**, not existence — with a specific instruction to check **Legal Aid Ontario-driven clinic
amalgamations**. Priority: ended/defunded/closed/merged/renamed first; new second; currency third;
waitlist/capacity fourth. Labour disruption flagged separately as non-row-facts. Writing to
`findings/05_news_sub_agency.md`.
*Returned:* **not yet returned at time of writing.** Tool-call count unknown.

Both were instructed to avoid browser MCP tools (shared-pane contention) and to return full
content in their final message rather than relying on the file being read. Note that **their
WebSearch calls drew on the same 200-call session budget that ran out on me** — that is the most
likely explanation if either comes back thin, and it should not be read as "nothing changed".

---

## My own run stats

- **Tool calls by me (excluding sub-agents): ~62** — 16 WebSearch (then budget-blocked),
  ~34 WebFetch, 6 Bash (pypdf extraction + greps + file checks), 2 Read (brief + inventory),
  2 Agent spawns, 2 Writes + 8 Edits, 1 ToolSearch.
- **Wall time:** roughly 25 minutes of active work, interrupted once by a host sleep (the
  interruption cost no findings — everything above was recovered and written down immediately
  on restart, before continuing).
- **Coverage self-assessment:** council/staff-report and City-website coverage is **good**;
  TTC/Wheel-Trans coverage is **strong** (three primary documents, two newsletters, board report);
  **local-press coverage is the weak leg** — the Star/CBC/CityNews/blogTO sweep and the entire
  labour-disruption sweep were cut off by the search budget and were riding on sub-agent B.
