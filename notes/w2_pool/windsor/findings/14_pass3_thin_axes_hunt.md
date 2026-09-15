# W2 Windsor — Modality 14 (pass 3) hunt record

Lead model: claude-sonnet-5. Today: 2026-09-14. No WebSearch used at any point in this modality —
confirmed unavailable (the session's 200-call budget was exhausted by earlier passes) and not
attempted by the lead or either sub-agent. Method throughout: direct curl (`--compressed`, Chrome
UA), sitemap/`wp-json` enumeration, and the Claude Browser MCP where curl was blocked or the page
was JS-rendered.

## Pre-work (lead)

Read, in order: the wrapper (`w2_finder_common.txt`), `notes/w2_pool/00_pass2_brief.md`, the
145→192-row register `notes/w2_pool/windsor/windsor_pool_v2.csv` in full, and the two named
pass-1 hunt records (`findings/10_axes_c_hunt.md`, `findings/08_axes_a_hunt.md`) — plus, since the
wrapper's own required reading list names them and the pass-2 brief says the common rules bind
pass 3, the two foundational documents `notes/w1_pool/00_finder_brief.md` and
`notes/w2_pool/00_w2_addendum.md`, to get the evidence bar, absence bar and tooling rules right
before briefing sub-agents. Extracted the exact list of pass-2 organisation rows (W149–W192, 44
rows; W146–W148 are policy/record rows, correctly excluded from job B per the task's own
instruction to snowball ORGANISATIONS, not records) via a python csv read of the register.

## Sub-agents: 2 spawned, one level deep, both claude-sonnet-5, both declared

- **jobA_thin_axes** — the five axes pass 1 (`10_axes_c`) called PARTIAL/search-starved:
  sexuality & relationships, DTC/RDSP help, the agency training/workshop layer, EarlyON
  specialized developmental streams per operator, and the abuse-prevention accommodation/exclusion
  axis. Briefed with the full evidence bar, absence bar, tooling traps, client-rotation ladder, and
  pass 1's own stated stopping points per axis (quoted verbatim in the brief so it would push past
  where pass 1 stopped rather than repeat it). Scratch:
  `scratchpad/w2_14_pass3_thin_axes/subagent_jobA/` (34 raw fetched files retained alongside its
  two output files). Reported back: 4 candidates (all high or medium-high confidence), 7 verified
  absences with grain stated, several still-unresolved items named explicitly (SACC's own domain,
  Hiatus House's sudden unreachability, Welcome Centre Shelter's accommodation ambiguity, CVITP's
  Windsor-specific clinic list). ~45 Bash/curl calls, ~20 Claude Browser MCP calls, 0 WebSearch, 0
  WebFetch (curl preferred for byte-count control). Ran to completion, no hard time/turn limit hit.

- **jobB_snowball** — one snowball level on the 13 organisations named in the task brief (drawn
  from the 44 pass-2 additions): H4, Regional Children's Centre, Ontario Health atHome/Erie St.
  Clair, WEConnectKids, weCHC, Pozitive Pathways, BANA, Mental Health Connections, Vision Loss
  Rehabilitation Canada–Windsor, Crown Accessible Medical Transportation, In Honour of the Ones We
  Love, Bryerswood, and Up About Down's four unexplored partners (IndustryMOVERS, Sunshine Dance,
  Chasing Hazel Foundation, Sharing A Purpose). Briefed with the same evidence/absence bar plus
  known base URLs pulled directly from the register so it wouldn't waste calls re-discovering them.
  Scratch: `scratchpad/w2_14_pass3_thin_axes/subagent_jobB/` (98 raw fetched files, including a
  6.1 MB council PDF extracted with pypdf, retained alongside its two output files). Reported
  back: 31 candidate blocks (15 high, 5 medium-high, 9 medium, 2 low-medium), 4 enrichments to
  existing register rows, one genuinely new organisation (Youth Wellness Hub Windsor Essex, via
  the WEConnectKids directory), and two organisations (H4, Crown Accessible) where a genuine
  absence was confirmed rather than a candidate forced. ~115 tool calls (curl + pypdf + python
  text-clean + grep), 0 WebSearch, 0 WebFetch.

Both sub-agents wrote their output files early and re-saved as they worked (confirmed by file
mtimes spanning their full run, not a single end-of-run write).

## Lead spot-checks (the lead is the sub-agents' first verifier)

The lead independently re-fetched, with its own curl call (not reusing either sub-agent's cached
file), the single best find each sub-agent named:

- `https://www.communitylivingessex.org/resources/asap/` (jobA's "As Safe As Possible") — re-fetch
  returned HTTP 200, 68,378 bytes — **identical byte count** to jobA's own reported fetch — and
  contained the quoted "intellectual disability" and "Solicitor General" language verbatim. Not a
  fabrication; independently confirmed.
- `https://www.weconnectkids.org/ProgramDirectory` (jobB's single best find, the WEConnectKids
  Program Directory) — re-fetch returned HTTP 200, 111,017 bytes — **identical byte count** to
  jobB's own reported fetch — and contained "AMANI" and "Mental Health and Addiction[s]" language
  verbatim, matching the candidate write-ups built from it.

Both sub-agents' raw fetched artifacts remain on disk in their scratch directories (HTML, XML,
JSON, and one PDF) for any deeper re-check a verifier wants to run.

## Verified absences established this pass (job A; grain, method, source stated in each case)

1. **UHC (Unemployed Help Centre, uhc.ca)** — no tax-clinic/DTC/RDSP content anywhere on the
   current site. Grain: the site's own 83-URL page-sitemap.xml, fetched live 2026-09-14, read in
   full — zero tax/finance/DTC/RDSP-named pages. Method: sitemap enumeration. Resolves pass 1's
   own unresolved contradiction between a CBC news snippet and UHC's current homepage; does not
   disprove a past/discontinued program.
2. **Libro Credit Union** — no RDSP-specific page/product, and no Windsor branch. Grain: Libro's
   own 16-article advice-sitemap.xml (no RDSP article) and its locations-sitemap.xml (Windsor-Essex
   branches only in Amherstburg, Essex, Kingsville, Leamington — no Windsor branch). Method:
   sitemap enumeration.
3. **Plan Institute** — no named Windsor-Essex community partner. Grain: Plan Institute's own
   "Our Partners, Networks, and Funders" page (dateModified 2026-06-23), full text read — only
   BC/national partners and national coalitions named. Does not mean a Windsor-Essex family can't
   use Plan Institute's national resources — only that there is no local delivery partner.
4. **EarlyON operators Franco-Sol, Great Beginnings Child Center, Ska:na Family Learning Centre,
   Drouillard Place Early Years Centre** — no disability-specific developmental sub-programme on
   any of their own sites, completing the 7-operator sweep (pass 1 had individually swept only 2
   of 7). Grain and method per operator documented in `findings.md`'s job-A axis-4 section. The
   two disability-relevant programmes that DO exist across the 7 operators (Talk 2 Me/PSL at
   Connections Early Years, ICDP at Children First) are already in the pool (W027, W049) and were
   strengthened, not superseded, by this pass — Connections' "Talk 2 Me" page TITLE was confirmed
   via Claude Browser MCP to literally read "Talk 2 Me - Preschool Speech and Language Program,"
   though the page BODY remains password-protected on every client tried.
5. **Community Living Windsor (clwindsor.org)** — no sexuality/relationships or abuse-prevention
   page anywhere on the site. Grain: the site's own 55-URL Wix pages-sitemap.xml, all read; no
   page titled or path-named for sexuality, relationships, dating, abuse or safety training.
   `/mentalhealthresources` and `/social` are the closest unexplored candidates — NOT opened this
   pass, flagged for a verifier.
6. **WECHU's sexual health clinic** — re-confirmed universal, no DD-specific stream, this time by
   directly fetching the page's own body text (15,879 b) rather than pass 1's WebSearch synthesis.
   Strengthens, does not change, pass 1's finding.
7. **Planned Parenthood Windsor** — confirmed no own domain under three plausible name guesses (all
   DNS failures). Weak-method absence (guessed hostnames only, no directory search possible without
   WebSearch) — a differently-named or differently-branded agency could still exist.

## Verified absences established this pass (job B)

8. **Homelessness and Housing Help Hub (H4)** — no recoverable partner roster. Grain: H4's own
   citywindsor.ca page (15,568 b) plus its linked 45-page "What We Heard Report" PDF (6.14 MB,
   62,986 chars extracted via pypdf) — the PDF is organized by service category, not a partner
   list, names only acronym-level entities (C.O.A.S.T., M.C.R.R.T., M.H.R.T., Probation & Parole,
   Southwest Detention Centre, ETS, OW/ODSP) in its text layer, and named-org logos did not
   extract as text. Method: direct PDF text extraction, full read. Three other H4-linked PDFs
   (Council Project Update, Feasibility Study, Home Together 10-Year Master Plan) were NOT
   fetched — a genuine truncation, not folded into this absence.
9. **Crown Accessible Medical Transportation** — no fee schedule, wheelchair-capacity spec, or
   per-municipality catchment breakdown exists anywhere on its 6-page WordPress site. Grain: every
   nav link (Home/Services/Medical Supplies/Medical Links/Testimonials/Contact) checked. Method:
   full-site nav sweep, confirmed via the site's own wp-json page-list link. A genuine correction
   to the pass-2 row's cost field DID surface here — see Enrichments below — the absence is
   specifically about a published rate table, not about payment-source information generally.

## Still unresolved (explicitly, not silently dropped) — job A

- **Sexual Assault Crisis Centre of Essex County's own domain — STILL NOT LOCATED**, despite 11
  guessed hostnames across pass 1 and this pass, all DNS failures, plus a Wayback CDX lookup that
  returned "Temporarily Offline" for every query this session (a genuine tool outage, not a
  negative result). **New this pass:** its EXISTENCE and phone number (519-253-3100) are now
  corroborated first-party by Windsor Regional Hospital's own SA/DVTC page, a source other than
  SACC's own (unfound) site — clears test 1 partially but not the full six-test bar.
- **Hiatus House (hiatushouse.com) — UNREACHABLE this session on every client tried**: plain curl
  (DNS/connection failure), Claude Browser MCP ("navigation denied or failed"), r.jina.ai
  (`net::ERR_ABORTED`). Three independent clients, three independent failure modes. This is NOT
  the same as pass 1's successful load of this exact host earlier in the same wave — something
  changed. Could not re-check its accommodation/exclusion status. Do NOT conclude the org is
  defunct from this alone — it is referenced as a live referral partner on WRH's own SA/DVTC page
  fetched the same session.
- **Welcome Centre Shelter — accommodation/exclusion status remains genuinely unresolved.** A
  deeper read this pass (the "Get Help" page and its full FAQ list, not just the home page) still
  found no DD/cognitive-disability inclusion or exclusion statement. Stronger negative than pass
  1's, still an open question requiring an intake call, not an absence.
- **CRA CVITP tax-clinic locator for a Windsor-specific disability stream — NOT completed.** The
  locator's interactive form did not surface cleanly via Claude Browser MCP within the time
  available; deprioritized once CVITP's own overview page confirmed it is a generic (not
  disability-specific) program.
- **Victim Services of Windsor & Essex County's VQRP+ disability clause** — still resting on pass
  1's WebSearch-only, unconfirmed status; not re-checked first-party this pass.

## Still unresolved — job B

- **Ontario Health atHome's Windsor branch/office address** — not recoverable without a
  JS-rendered postal-code lookup (`/find-my-local-office/` is a JS tool, static HTML carries no
  Windsor listing); flagged as a genuine gap, not a missed grep.
- **MHC's Healthy Mind, Life Skills, and Peer Led Initiatives pages** — returned JS-shell/thin
  content on plain curl (1,400–1,600 chars post-clean) and were not retried with the browser MCP.
- **Chasing Hazel Foundation's Windsor-Essex catchment** — not stated anywhere on the org's own
  site (checked across all 4 fetched pages, explicit grep for "windsor"/"essex", zero hits); its
  presence in this register rests entirely on Up About Down's own partner-page listing, not on
  Chasing Hazel's own content — a genuine evidence gap the verifier should weigh.
- **In Honour's other five named programs** (Meals From The Heart, Breakfast Program at RCC,
  Cooking Classes, Comfort Carts, Blankets for Palliative Patients) — identified by name and URL,
  not individually fetched. URLs given in `14_pass3_thin_axes.md`'s In Honour section for a
  follow-up pass.
- **RCC's crisis-support and departments pages** returned JS-shell only on curl and were not
  retried with the browser.
- **PCMH (family.cmho.org) and Pleo (pleo.on.ca)** — named on RCC's caregiver-support page, not
  independently fetched (province-wide umbrella bodies by name, flagged as unverified leads).
- **SmartStart Hub** — named on the WEConnectKids homepage with no hyperlink; the register already
  carries SmartStart Hub rows for other regions (Erinoak, Hamilton, TVCC), suggesting a
  Windsor-Essex-specific one may exist and not yet be captured. Flagged as a LEAD only.

## Enrichments to existing register rows (both sides quoted, per the correction rule)

- **W186 — Crown Accessible Medical Transportation, cost/payment correction.** Pass 2's row states
  cost/value as *"Not published on either source — private-pay, fee not stated."* This pass found,
  on Crown's own `/services/` page (25,204 b), the explicit statement: *"WE OFFER DIRECT BILLING
  FOR MEDICAL TRIPS FOR THE ONTARIO DISABILITY SUPPORT PROGRAM (ODSP), VETERANS AFFAIRS, INSURANCE
  COMPANIES (WITH SOME RESTRICTIONS), ONTARIO WORKS AND MANY OTHER ORGANIZATIONS."* Crown is NOT
  purely private-pay — it offers direct billing to ODSP specifically. Fee amounts themselves are
  still not published anywhere on the site.
- **W188 — Bryerswood Youth Camp, accessibility claim vs. accessibility fundraising appeal.** The
  homepage badge reads *"Accessible To All."* The SAME homepage's donations section reads *"Please
  help us renovate the Activity Centre so that it can be made accessible. We require insulation, a
  heating system and modifications to the building, both to the interior and the exterior so that
  all can access the building and enjoy the use of it."* Both quotes should travel into the
  register together so families aren't told the site is barrier-free today when the org's own
  fundraising appeal says otherwise.
- **W182 — Vision Loss Rehabilitation Canada, Windsor address/hours precision.** Adds the fax
  number (519-253-4440), exact hours ("Services by Appointment, Monday to Friday, 8:30-4:30"), and
  the national service-tier structure (Primary Services -> Specialized Services) the Windsor
  office delivers — recommended as enrichment to W182 rather than a new row, since the service
  content itself is national, not Windsor-unique.
- **`loc_one_stop_talk` — a second regional-delivery partner.** One Stop Talk's Windsor-Essex
  access route is via WEConnectKids/HDGH-RCC, distinct from the existing register row's
  "Halton delivery: ROCK and Woodview" framing. Recommend adding HDGH/RCC as a second named
  regional delivery partner on the existing province-wide row rather than creating a new
  Windsor-specific row.

## Self-imposed caps / truncations (both jobs, consolidated)

- jobA did not open FRS's "Respite Care for People with Autism" page (sibling to the Parent's
  Module candidate); did not open CLW's `/mentalhealthresources` or `/social` pages; did not
  re-check Victim Services' VQRP+ clause first-party; did not complete the CRA CVITP locator; did
  not re-attempt Hiatus House after the 3-client rotation failed; did not re-attempt Wayback CDX
  for SACC after its "Temporarily Offline" response; did not sweep WEFN's or Up About Down's own
  event calendars for axis-3 workshop content.
- jobB did not fetch 3 of 4 H4-linked PDFs beyond the "What We Heard" report; did not fetch
  PCMH/Pleo; did not retry 3 thin MHC sub-pages with the browser; did not fetch weCHC's own
  AMANI/Black Health sub-page URLs (content sourced from the WEConnectKids directory cross-check
  instead); did not fetch In Honour's other 5 named programs; did not fetch VLRC's
  concentrated-programs page; did not independently fetch youthhubyqg.com (Youth Wellness Hub's
  own site) — its candidate rests on the WEConnectKids directory entry alone.
- Neither sub-agent used WebSearch at any point (unavailable, per the brief).

## Tool-call accounting

- **Lead:** ~10 calls (register/CSV reads, 2 required-reading files, 2 independent spot-check
  curl fetches, file assembly).
- **jobA_thin_axes:** ~45 Bash/curl calls, ~20 Claude Browser MCP calls, 0 WebSearch, 0 WebFetch.
- **jobB_snowball:** ~115 tool calls (curl + pypdf + python text-clean + grep combined), 0
  WebSearch, 0 WebFetch.
- **Total this modality (lead + both sub-agents): ~190 tool calls, 0 WebSearch calls.**

## Extractor check (mandatory, run before reporting)

`python3 scripts/w1_extract_pool_candidates.py --area windsor --pool-dir notes/w2_pool --dry-run`
— run against `14_pass3_thin_axes.md` after assembly. Headings are written as exactly `### <Name>`
throughout, no label prefixes, no ids. Where a heading contains a separator, it uses a double
hyphen (`--`) rather than a true em dash or a single-hyphen-space pattern, specifically because the
extractor's `clean_name()` splits only on `" — "` / `" – "` (em/en dash with surrounding spaces) or
`" - "` (single hyphen with surrounding spaces) followed by a lowercase letter — `--` matches
neither pattern, so headings like "BANA Clinical Services (Individual Therapy -- CBT-E/CBT-T)" and
"Sharing A Purpose (SAP) -- programme description" are NOT split into a generic pre-dash lead, and
no two headings in this file reduce to the same cleaned name.

**Actual dry-run result:** `14_pass3_thin_axes.md` → 52 headings, 35 with candidate fields. Of
those 35, **34 registered as new candidates not yet represented in the register** (printed as
W193–W226). The one exception — **IndustryMOVERS (Industry Dance Co.) — Special Needs Dance
Classes** — was correctly suppressed by the extractor's `already_present()` containment check:
every substantive token in that heading and block (industrymovers, industry, dance, special,
needs, classes) is already present in pass 2's own W189 row text, because pass 2's original
candidate for IndustryMOVERS was built from the same `specialneedsdanceclasses` URL and already
captured that exact framing. This matches this block's own "Already carried?" field verbatim
("confirmation/depth of the same specific class, not a new sub-programme") — **not a heading
defect, a correct duplicate suppression.** The dry-run's printed total of 36 new candidates
includes 2 from a sibling modality's file (`15_pass3_records.md` — Pelee Island Medical Clinic,
Tecumseh Snow Angels Program), not this file; 34 + 2 = 36 reconciles exactly. The "1 file(s) hold
3+ candidate-shaped blocks and have never contributed a row" warning fired for this file only
because this is a bootstrap run with 0 rows yet appended from ANY finder in this wave — expected
pre-consolidation state, not a defect (same explanation pass 1's own extractor check gave).

## Summary for the orchestrator

**Candidate count by confidence:** job A — 4 (3 high, 1 medium-high). Job B — 31 (15 high, 5
medium-high, 9 medium, 2 low-medium). **Total: 35 candidate blocks.**

**Three best finds, one line each:**
1. As Safe As Possible (Community Living Essex County) — a free, disability-specific
   human-trafficking/exploitation-prevention training program for people with an intellectual
   disability, funded by the Solicitor General, found via `wp-json` page enumeration pass 1 never
   ran for this org; independently re-verified by the lead.
2. The WEConnectKids Program Directory (`weconnectkids.org/ProgramDirectory`) — a live, filterable
   directory of ~20 Windsor-Essex child/youth mental-health programs with full contact/eligibility
   text, which directly seeded 6 of job B's candidates and supplied a catchment quote an org's own
   page lacked; independently re-verified by the lead.
3. Windsor Family Credit Union's RDSP product — resolves the DTC/RDSP axis pass 1 could not clear,
   with explicit DTC-eligibility language quoted directly from the product page.

**Verified absences:** 9 total (7 job A, 2 job B), each with grain, method and source stated above.

**Hosts blocked and by which client:** familyrespite.org (curl/r.jina.ai CDN-blocked, cleared by
Claude Browser MCP); franco-sol.ca (curl 403 WAF, cleared by browser); hiatushouse.com
(unreachable on ALL three clients tried this session — a currency flag, not a resolved block); no
other hard blocks — every other host in both jobs resolved on plain curl or one client-rotation
step.

**Sub-agents declared:** jobA_thin_axes (claude-sonnet-5) and jobB_snowball (claude-sonnet-5),
both one level deep, both spawned successfully (no refused spawn this time — the concurrency cap
that blocked pass 1's sub-agent attempts was not hit).

**Tool-call count:** ~190 total across lead + both sub-agents; 0 WebSearch calls anywhere in this
modality.

**Extractor dry-run:** see orchestrator's captured terminal output.

**New organisations vs. programme-level additions (the number the convergence read needs):**
- Job A's 4 candidates are all effectively new PROGRAMME-level finds under already-carried parent
  orgs (CLE, WRH, FRS, WFCU) — WFCU itself was not previously carried as an org at all (only two
  unrelated "WFCU Centre"/"WFCU Community Pool" name collisions existed in the register), so WFCU's
  RDSP candidate is arguably a new-organisation-plus-programme in one block.
- Job B's 31 candidates: **1 new organisation** (Youth Wellness Hub Windsor Essex, low-medium
  confidence, found via the WEConnectKids directory, own site not independently loaded) and **30
  programme-level additions** under the 13 already-known organisations.
- **Combined across this modality: 2 new-organisation-shaped candidates (WFCU, Youth Wellness Hub
  Windsor Essex) out of 35 total candidate blocks; the remaining 33 are programme-level depth under
  organisations the register already carries.** This pass converged hard on DEPTH, not new
  organisations — consistent with two prior passes having already done the broad enumeration this
  area needed.
