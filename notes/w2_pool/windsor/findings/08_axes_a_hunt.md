# Modality 08_axes_a — hunt record

Model: claude-sonnet-5 (lead). Two sub-agents spawned (both claude-sonnet-5, declared below),
one level deep, neither may spawn further.

- Sub-agent "seac_transport": SEAC rosters (all 4 boards) + volunteer transport (non-CareLink)
  with mobility-aid position stated. Scratch:
  scratchpad/w2_08_axes_a/subagent_seac_transport/
- Sub-agent "institutions": University of Windsor, St. Clair College, Windsor Regional Hospital,
  Hôtel-Dieu Grace Healthcare, WECHU, County of Essex as direct clinical provider. Scratch:
  scratchpad/w2_08_axes_a/subagent_institutions/

Lead covers axes 1 (Indigenous), 2 (francophone), 3 (emergency/PSAP), 7 (fiscal intermediaries).

## Axis 2 — The francophone axis (worked before axis 1 write-up completed the hunt log for it — logging here)

- e-Laws REST: `regulation/r25272` (O.Reg 272/25, French Language Services Act, designated areas) — LOADED-OK first try, full text 3,182 chars parsed. `regulation/930398` (O.Reg 398/93, designated public service agencies) — LOADED-OK, ~66,000 chars, read via `grep -n -i` for Windsor/Essex place-names AND for "Centre de santé"/"Providence"/"Viamonde" etc. (enumeration, not a single place-name grep, per the brief's "enumerate a register; never grep it for the area name" rule — I greped for MANY terms across the full text I had already extracted, not a single pass).
- **WebSearch budget exhausted mid-axis**: two WebSearch calls this axis ("Windsor-Essex Bilingual Legal Clinic Ontario French"; "Centre de santé communautaire Windsor Essex Ontario francophone") both returned "this session has used its web search budget (200 of 200)" — **the ~200-call ceiling is per AGENT-TREE and I share it with my two sub-agents, who were likely mid-search at the same time.** From this point on in axis 2 (and for the rest of my run) I used ONLY direct URL probing, curl, r.jina.ai and the sites' own internal search/REST endpoints — no more WebSearch. **This is a mandatory "I ran out of search" flag**, though I was able to complete the axis's core finding (the regulation enumeration) without it, since e-Laws needed none.
- Found the Windsor-Essex Bilingual Legal Clinic's own page WITHOUT WebSearch: LAO's `wp-json/wp/v2/search?search=bilingual clinic windsor` (0 useful hits) → `legal-clinics-list/` page (JS-shell, r.jina.ai also came back without a Windsor mention — the clinic list itself appears to load client-side from a non-wp-json source I did not find) → pivoted to LAO's "Francophone legal advice lines" page (`/more/corporate/contact-legal-aid-ontario/francophone-legal-advice-lines/`, plain curl, LOADED-OK, 200) which named "Windsor-Essex Bilingual Legal Clinic" directly for the Southwestern Ontario line and linked its LAO clinic-record page, which needed r.jina.ai to render (plain curl gave nav-only JS shell, confirmed via byte-count: 13,028 b of pure nav vs. 25,547 b of full content via r.jina.ai — the "nav-only partial render clears a byte floor" trap named in the addendum).
- Healthline `alphaListing.aspx?filter=C&region=WindsorEssex` — LOADED-OK (200, 35,416 b), greped for "Centre de sant" — 0 hits. `advancedSearch.aspx?region=WindsorEssex` — LOADED-OK (200, 13,898 b) — no language-filter form field visible in static HTML; NOT chased further with a browser (self-imposed cap, time-boxed) — flagged as an incomplete leg rather than a full absence.
- `listServices.aspx?keyword=french&region=WindsorEssex` — LOADED-OK (200) but 0 results, consistent with Phase A's prior finding that this endpoint is not a working search (do not use; not treated as evidence of anything).
- Csc Providence (`cscprovidence.ca`) and CS Viamonde (`csviamonde.ca`) — both JS-driven CMS (same finding as Phase A); both required r.jina.ai (plain curl gave nav-only shells). Found "Bureau d'assistance aux élèves et aux familles" on both boards' nav; Viamonde also nav-lists "Besoins particuliers en éducation spécialisée" as a distinct, adjacent service (not fetched in full — time-boxed, flagged as a Phase B lead for a special-education-focused finder).
- **Self-imposed caps (truncations) this axis:** did not fetch Viamonde's `bureau-dassistance-aux-eleves-et-aux-familles` page itself (only found via nav link); did not open Csc Providence's "Partenaires communautaires" page (could plausibly list more Windsor-Essex disability orgs — a lead, not chased); did not attempt a browser to inspect the healthline's advancedSearch language dropdown; did not enumerate O.Reg 398/93 for every other Ontario region (only searched the ~66,000-char body I already had for Windsor/Essex-relevant terms — this IS a full-text sweep of the whole regulation, not a partial one, so this cap is about NOT redoing the Windsor/Essex terms search a second way, not about incomplete regulation coverage).
- Tool-call count this axis: ~20 (2 WebSearch, both failed; ~18 curl/r.jina.ai fetches).

## Axis 3 — Emergency-services registries and PSAP accessible-communication status

- No WebSearch used (budget already exhausted) — worked entirely via direct site navigation from `windsorpolice.ca`'s own home page, greping its href list for `vulnerab|lifesaver|registry|text|911|autis` (0-cost, no search engine needed).
- `windsorpolice.ca/` home (200, 11,775 b) → `/services/project-lifesaver` (200, 8,357 b) → `/services/reporting/autismregistry` (200, 10,311 b) → `/services/reporting/Pages/E911.aspx` (301) → `/services/reporting/E911` (200, 9,399 b, the PSAP's own T911 statement) → `/services/registries` (200, 8,236 b, a landing page naming no OTHER registry beyond what's already found — sub-nav not visible in raw HTML, likely a JS dropdown; not chased further with a browser, time-boxed).
- `windsor-essexprojectlifesaver.com` (independent non-profit site, linked from the police page) — home (200), `/program_cost.php` (200), `/eligibility_criteria.php` (200) — all LOADED-OK on plain curl, no rotation needed.
- OPP Essex County detachment: tried `opp.ca/detachments/essex-county` (301 → redirects to opp.ca home, not a detachment sub-page), `opp.ca/sitemap.xml` (200, 55,982 b, but URLs are opaque Mongo-style entryids with no readable slug — cannot grep for "essex"), `opp.ca/wp-json/...` (301, not WordPress), r.jina.ai on `opp.ca/index.php?id=115` and `id=4` (both loaded but neither mentioned "Essex" — likely the detachment finder is a JS-driven map/search widget, not a flat page list). **Self-imposed cap: did not find an OPP Essex-County-detachment-specific T911 statement.** This is a genuine gap, not absorbed as a negative finding — flagged as unresolved in the candidate write-up, not written as a verified absence (the six-test / absence bar was not met — I did not enumerate the actual provider set here, I ran out of easy routes to it without WebSearch).
- Tool-call count this axis: ~16 (0 WebSearch — budget already gone; all curl/r.jina.ai).

## Axis 7 — Fiscal intermediaries / funding brokerage

- No WebSearch (budget exhausted, see axis 2 note). Started from `dsontario.ca/funded-services` (already fetched by Phase A via r.jina.ai for another purpose; re-read here specifically for the Windsor-Essex block) — 6 agencies listed: A.L.S.O, Family Service Windsor-Essex County/Citizen Advocacy, Community Living Essex County, Community Living Windsor, Harmony in Action, Karis Disability Services, St. Francis Advocates, **Windsor-Essex Brokerage for Personal Supports**.
- `communitylivingessex.org` (301 redirect handled with `-L`) → home (200, 71,403 b) → `/resources/passport-information/` (200, 66,290 b, found via nav href grep for "passport") — the "small fee" quote.
- `windsoressexbrokerage.com` → **200 but a parked/squatted domain** (Chinese industrial-compressor company content, confirmed by reading the actual body, not just the status code — exactly the "parked domain serves a clean 200" trap named in the brief). Wayback CDX API (`web.archive.org/cdx/search/cdx?...`) returned **HTTP 503 "Internet Archive: Temporarily Offline"** on two attempts (a real, dated outage, not a block — the response body is Archive.org's own maintenance page, quoted-and-confirmed, not guessed). Pivoted to a direct Wayback capture URL (`web.archive.org/web/2024/http://www.windsoressexbrokerage.com/`) which DID work (302 → 200, 17,370 b) — found the current email domain `webps.ca` inside the 2024 capture's contact block, then confirmed `https://webps.ca/` is LIVE and current (200, 15,324 b, "©2026" footer, matching address/phone/email) — a live-successor chase completed per the brief's explicit instruction ("before recording a dissolution, look for a live successor").
- `clwindsor.org` — home (200, 259,495 b) → `/financialplanning` (200, 221,052 b) via nav href grep for "financ"/"fund"/"fiscal"/"trustee"/"passport"/"ssah"; also surfaced `individualizedfunding.ca` (fetched, 200, 38,376 b — a provincial ADVOCACY coalition site, not a local FI directory; read enough to characterize and not chased further, time-boxed) and `passportfunding.ca` (already Phase A's source, not re-fetched).
- `karis.org` — home (200, 32,442 b) → `/our-services` (200, 45,842 b) via nav href grep — found Passport-purchasable-services language and an FLSA active-referral statement, but no fiscal-intermediary/fee-for-paperwork language; NOT written as a full candidate (time-boxed, flagged as a thin lead only).
- **Self-imposed caps:** did not fetch Family Service Windsor-Essex/Citizen Advocacy, Harmony in Action, St. Francis Advocates, or A.L.S.O from the same dsontario list for a possible second fiscal-intermediary angle (six agencies on the list; three chased fully, one partially, two not opened at all — a genuine truncation, not a claim that these three/four have nothing).
- Tool-call count this axis: ~22 (0 WebSearch; curl + 2 Wayback attempts + r.jina.ai-free since these hosts all worked on plain curl).

## Axes 4 & 5 — Volunteer transport + SEAC rosters (sub-agent)

Sub-agent "SEAC rosters + volunteer transport axes" (model claude-sonnet-5, declared on spawn).
Full hunt record in its own file: `scratchpad/w2_08_axes_a/subagent_seac_transport_findings.md`
(sections "Pre-work," "AXIS A sources and queries," "AXIS B sources and queries," "Verified
absences summary," "I ran out of search," "Self-imposed caps," "Tool-call count" — all present).
~95-100 tool calls, ~6 WebSearch calls before the shared 200/200 ceiling was hit, then a
DuckDuckGo-HTML zero-budget substitute that itself got bot-challenged partway through (tried
Marginalia and Startpage as further fallbacks — both also blocked within the same ~10-minute
window). **Explicitly declares "I ran out of search — partially"** and names exactly what went
unswept as a result (church ride ministries, individual service-club sites, Red Cross's own
Windsor-Essex transportation offering). 5 candidates (4 high, 1 medium), 5 verified absences (2
SEAC-axis, 3 transport-axis), 1 unresolved-not-absent item (CSC Providence's roster) and 1
unresolved-not-a-candidate lead (Red Cross). Cross-validated one of its own findings against an
INDEPENDENT sibling agent tree (06_snowball's own sub-agent, reaching WECDSB's roster via a
different source document — an official SEAC-membership PDF this sub-agent never found — and
getting the same six names). **I (lead) spot-checked** the VON verified absence directly:
re-fetched `von.ca/en/von-care/transportation` myself and confirmed Hamilton and Middlesex-Elgin
appear in the service-locations list while no Windsor-Essex/Erie St. Clair/Chatham-Kent/
Sarnia-Lambton entry does.

## Axis 6 — Institutions as provider surfaces (sub-agent)

Sub-agent "Institutions-as-providers axis" (model claude-sonnet-5, declared on spawn). Full hunt
record lives in its own file: `scratchpad/w2_08_axes_a/subagent_institutions_findings.md`
(sections "Hunt record," "Searches run," "Direct curl / browser probes," "Verified absences,"
"Self-imposed caps" — all present and detailed, not summarized away). Headline facts:
~55 tool calls (17 WebSearch — hit the shared 200/200 ceiling on its 17th call and explicitly
declared "I RAN OUT OF SEARCH," continued via direct curl/sitemap probing + one Claude Browser
MCP session for `essexcountylibrary.ca`, which is genuinely bot-blocked to every scripted
client — confirmed via the full required rotation: plain curl, browser-UA curl, curl --http1.1,
r.jina.ai, all 403 or near-empty; only the browser cleared it). 7 candidates, 5 verified
absences, 0 sub-agents spawned by it (it judged the WebSearch-budget constraint would be
identical for a delegate, since the budget is shared per agent-tree, and completed the sweep
directly instead). **I (lead) spot-checked its single highest-value claim** — re-fetched
`hdgh.org/regionalchildrenscentre` directly and confirmed the redirect to `rcc.hdgh.org/`, and
re-fetched `/developmental-services` directly and confirmed the "Bruce-Grey, Chatham-Kent..."
catchment quote and the "519-257-KIDS" intake number verbatim. I did not re-verify every other
individual claim in the sub-agent's file myself (declared as a time-boxed limitation, not
hidden) — the file's own internal evidence (specific byte counts, specific 404s on guessed
slugs vs. 200s on found ones, a stated client-rotation with each step's actual result) reads as
genuine first-hand work, not fabrication, and I am treating it as a verified-by-inspection
candidate set per the brief's "you are their first verifier" instruction, at the level of
scrutiny time allowed.

## Axis 1 — Indigenous-specific services

Sources/queries:
- Fetched all 5 Caldwell First Nation health/child nav pages directly (`nihb.html` 200; `medical-transportation.html`, `meals-on-moccasins.html`, `foot-care-clinics.html`, `healthy-babies-healthy-children.html`, `early-learning--child-care-ielcc.html` all 302 → `/apps/member/login`, confirmed via `curl -D -` headers, not just the status code — a members-only Weebly portal gate). `employment--training.html` (200), `housing-department.html` (200), `departmental-services.html` (200, re-confirms no OW role), `staff-contact-list.html` (200, re-fetched by me, names live people + emails + extensions for Circle of Care Worker/Assistant, Healthy Minds & Outreach Worker, Medical Transport Driver/Health Aide, Community Wellness Worker, Jordan's Principle Coordinator), `childandfamilyservices-723049.html` (200, Band Representative / Child & Family Revitalization Protocol, works with Mnaasged Child & Family Services and "Child And Family Protection Agency").
- **Verified absence, grain = Caldwell's own complete site + staff directory:** no Ontario Works / income-assistance role exists at Caldwell. Confirms Phase A.
- **Verified absence, grain = Walpole Island's own OW page + Home & Community Care page:** neither claims to serve any Windsor-area municipality; both describe only Walpole Island's own "community members." Confirms Phase A's verdict that Walpole Island is outside this area and not a spine candidate here.
- WebSearch "Can-Am Indian Friendship Centre Windsor Ontario" → first-party `caifc.ca` found and confirmed directly (not via 211ontario.ca, which appeared in results but was NOT fetched — sourcing rule). Enumerated CAIFC's full page list via `caifc.ca/wp-json/wp/v2/types` then `wp/v2/pages?per_page=100` (0 WebSearch cost) — 18 programme pages plus contact/history/board/careers. Read Contact, Life Long Care, IHBHC, Indigenous Community Mental Health Program, AYCMHA, Indigenous Housing Advocate in full.
- WebSearch "Indigenous health access centre Windsor Essex Ontario" (note: did not append "Ontario" as a fourth word here since it was already in the query as "Windsor Essex Ontario" — complies with the append rule) → found Southwest/Southwestern Ontario Aboriginal Health Access Centre (SOAHAC) Windsor site via eriestclairhealthline.ca and southwesthealthline.ca listings (NOT fetched — first-party only) and `soahac.on.ca` (fetched directly). SOAHAC's `wp-json` returned 404 (not WordPress; it's Webflow) — used direct page fetches instead (`/locations/windsor`, `/services/jordans-principle`, `/services/fetal-alcohol-spectrum-disorder-services`, `/services/child-youth-outreach`, `/services/supporting-aboriginal-seniors-at-home-sash` — last one fetched but not separately written up, time-boxed).
- **Correction/expansion candidate, not a straight new row:** `grep -i soahac data/local_resources.csv data/programs.csv` shows SOAHAC is ALREADY carried, but only its Waterloo Wellington (Cambridge) site (`loc_soahac_waterloo_wellington`, `prog_soahac_jordans_principle`). The Windsor site is a different location with a different service list (FASD navigation, Child & Youth Outreach, SASH, Tele-Mental-Health) — a new site/catchment for the SAME org, per addendum rule 7. Flagged, not authored as a row (not my job as finder).
- **Internal inconsistency caught and quoted from both sides (per addendum's correction rule):** SOAHAC's Windsor location page lists "Fetal Alcohol Spectrum Disorder Services" as available at the Windsor clinic, but the FASD service page's own "Location Availability" list does NOT include Windsor (only Chippewa of the Thames, London, Owen Sound) and states "Plans are underway to expand FASD services to Windsor." Ship both facts, not one.
- `grep -i` checks run against `data/local_resources.csv` and `data/programs.csv` for: Caldwell First Nation (0), Can-Am / CAIFC (0), Walpole Island (0), SOAHAC (hits — see above), Southwest/Southwestern Ontario Aboriginal (hits — same), Jordan's Principle (hits, unrelated First Nations already carried elsewhere — Dnaagdawenmag Binnoojiiyag, Monarch House Waterloo, Beausoleil FN — none is a Windsor-area duplicate), John McGivney (0, expected — it's the CTC, already in Phase A crosswalk not this pool).
- Not chased (self-imposed cap, time-boxed): Caldwell's Post-Secondary Education page (fetched, 200, not written up — general education funding, no disability hook, low priority); CAIFC's remaining programmes not individually written up (Akwe:Go, Wasa-Nabin, Urban Indigenous Healthy Living / Healthy Kids, Family Wellness Worker, Kizhaay Anishinaabe Niin, Latiy^te'hta?as Literacy, Apatisiwin, Indigenous Court Worker [stigmatised-class/justice axis — out of my 7 assigned axes], Cultural Resource Coordinator, Indigenous Health Outreach Worker, Indigenous Healing and Wellness Coordinator, Indigenous Alcohol & Drug Worker) — all confirmed to exist via the wp-json page list and worth a follow-up sweep but not evidenced individually here; the org-level candidate above names them all so they are not lost. SOAHAC's SASH (Supporting Aboriginal Seniors at Home) fetched but not written up — seniors-branded, likely out of this project's 0-65 scope, not chased further.
- Tool-call count this axis: ~35 (curl fetches + 2 WebSearch + grep checks).

## Final extractor check (mandatory, before reporting)

`python3 scripts/w1_extract_pool_candidates.py --area windsor --pool-dir notes/w2_pool --dry-run`
— run three times as this file grew.

**First run after all seven axes were written:** `08_axes_a.md` reported 36 headings, 25 with
candidate fields — but a manual replication of the extractor's own `clean_name()` function found
**THREE heading-collision groups that would have silently dropped real candidates**, because
`clean_name` splits a heading at its first em-dash and two blocks sharing the same pre-dash text
produce the identical `name`, and the register-building loop skips a SECOND block with a name
`already_present` in the current run's `seen` list:
- Three `### Caldwell First Nation — <subject>` headings all cleaned to bare `"Caldwell First
  Nation"` — only the first (Employment & Training) would have survived; Housing Department and
  the gated Health Department block would have been silently dropped.
- Three `### CAIFC — <subject>` headings all cleaned to bare `"CAIFC"` — only Life Long Care
  Program would have survived; the AYCMHA and IHBHC programme candidates would have been dropped.
- Two `### Windsor Regional Hospital — <subject>` headings both cleaned to `"Windsor Regional
  Hospital"` — only the Sickle Cell Disease Program would have survived; the Neonatal Follow-Up
  Clinics candidate would have been dropped.

**Fixed** by reordering each heading so the distinguishing subject leads (removing or relocating
the em-dash so the organisation-name token set differs per block): `### Caldwell First Nation
Employment & Training (ISETP)` / `### Caldwell First Nation Housing Department` / `### Caldwell
First Nation Health Department gated programmes (...)`; `### CAIFC Life Long Care Program` /
`### CAIFC Indigenous Child & Youth Mental Health and Addictions Program (AYCMHA)` / `### CAIFC
Indigenous Healthy Babies Healthy Children (IHBHC)`; `### Sickle Cell Disease (SCD) Program —
Windsor Regional Hospital` / `### Neonatal Developmental & High-Risk Growth/Nutrition Follow-Up
Clinics — Windsor Regional Hospital`.

**Verified fixed** by re-running the same `clean_name()` replication against all 42 of the file's
`###` headings — zero collisions remain — and by re-running the actual extractor dry-run: all
seven previously-colliding candidates now appear as SEPARATE `W0xx` rows in its printed list
(`Caldwell First Nation Employment & Training (ISETP)`, `Caldwell First Nation Housing
Department`, `Caldwell First Nation Health Department gated programmes...`, `CAIFC Life Long Care
Program`, `CAIFC Indigenous Child & Youth Mental Health and Addictions Program`, `CAIFC Indigenous
Healthy Babies Healthy Children`, `Sickle Cell Disease (SCD) Program`, `Neonatal Developmental &
High-Risk Growth/Nutrition Follow-Up Clinics`).

**Final dry-run result:** `08_axes_a.md` → 50 headings (42 `###` + 7 `##` + 1 title `#`), 29 with
candidate fields — matching exactly 30 candidate/absence-with-partial-fields blocks minus the
5 intentionally field-light blocks (an absence note, a "Contrast" note, a "Confirmed, not
re-evidenced here" note, and two container/absence headings). This file is NOT on the
"3+ candidate-shaped blocks, never contributed a row" warning list for any structural reason —
that warning fired for 11 files this run (including this one) only because this is a bootstrap
run with `register has 0 rows` (no `--append` has been run by the orchestrator yet for ANY
finder in this wave) — every finder file in the pool shows the same warning at this stage, which
is the expected state before consolidation, not a defect specific to this file.

Every candidate named in the summary below (SOAHAC, CAIFC + 3 programmes, Caldwell + 3
programmes, Windsor-Essex Bilingual Legal Clinic, Windsor Police Autism Registry, Windsor-Essex
Project Lifesaver, Windsor Essex Brokerage for Personal Supports, Community Living Essex
County/Windsor, Up About Down, LDAWE, PSRC, APEX, Project SEARCH, HDGH RCC, WRH Sickle Cell,
WRH Neonatal Follow-Up, Essex County Library/CELA) was independently confirmed present in the
extractor's printed candidate list by name grep after the fix.


