# Windsor — modality 04_provlocal — HUNT RECORD (lead agent)

Lead: claude-sonnet-5, named explicitly. Two sub-agents spawned, ONE level deep, both
claude-sonnet-5, declared — see `04_provlocal.md`'s closing section and their own `_hunt.md`
files for their tool-call counts and WebSearch counts.

## Setup
- Read in full, in order: `notes/w1_pool/00_finder_brief.md`, `notes/w2_pool/00_w2_addendum.md`,
  `notes/w2_pool/windsor/00_phase_a.md` (738 lines, two reads).
- Created scratch dir
  `/private/tmp/claude-501/.../scratchpad/w2_04_provlocal/` (not heavily used — I worked mostly
  via WebSearch/WebFetch rather than local file manipulation).

## Pre-flight greps (before flagging anything)
- `grep -il` for ODSP/Ontario Works/Passport/SSAH/ACSD/Autism Program/AccessOAP/Developmental
  Services Ontario/Family-Managed Home Care/Ontario Health atHome/Enhanced Respite/MFTD/
  Assistive Devices/Healthy Smiles/Community Homelessness Prevention/COHB/Ontario Renovates/Home
  and Vehicle Modification/Employment Ontario/Jordan's Principle/Electricity Support/Preschool
  Speech/Infant and Child Development/Blind-Low Vision/Infant Hearing/Special Needs Resourcing
  against `data/programs.csv` — all present as provincial rows EXCEPT "Community Homelessness
  Prevention" (0 hits — CHPI is not carried under any name in `data/programs.csv` at all;
  out of scope for a local_resources finder to fix, flagged for the program-row track).
- `grep -ic` for CNIB / Canadian Hearing / March of Dimes / Easter Seals / Kerry's Place / Bob
  Rumball / CSCN / Community Living Essex / Community Living Windsor / JMCC / John McGivney /
  Family Services Windsor / Windsor Essex / Access County / South Essex Community Council / SECC
  / Community Support Centre of Essex against `data/local_resources.csv` — CNIB 11, Canadian
  Hearing 8, March of Dimes 10, Easter Seals 3, Kerry's Place 5, Bob Rumball 4, CSCN 9, all
  others 0.
- Pulled the full row text for every CNIB/Canadian Hearing/March of Dimes/Easter Seals/Kerry's
  Place/Bob Rumball/CSCN hit via a python csv script to check `serves_municipalities` —
  **none of the carried CNIB, Canadian Hearing Services, March of Dimes, Kerry's Place or Bob
  Rumball rows list any Windsor-Essex municipality; Easter Seals returns 0 org rows at all
  (only stray text matches).** These catchments genuinely STOP SHORT of Windsor-Essex as far as
  the carried data shows — I did NOT independently verify each org's own site to confirm they
  truly have no Windsor-Essex presence (that was assigned to sub-agent A; see its hunt record).
  I am reporting the catchment-gap fact from the repo side, not asserting a verified absence on
  the organisations' own sites myself.
- Pulled `loc_cscn`'s full row — confirmed the catchment/region-description internal
  contradiction described in `04_provlocal.md` §B.

## My own direct research (WebSearch + WebFetch; no sub-agent)
- "Special Services at Home" Windsor Essex Ontario fund management agency → Family Respite
  Services (familyrespite.org) surfaced immediately, first-party confirmed by direct WebFetch of
  `/special-services-home` and `/` (home page, full program list).
- "John McGivney Children's Centre Ontario Autism Program Entry to School Windsor" → confirmed
  JMCC delivers Entry to School; page itself NOT independently WebFetched (only WebSearch
  summary) — flagged in the findings file for a verifier.
- "Ontario Autism Program AccessOAP Windsor Essex service provider" → confirmed AccessOAP is
  the centralized intake body (no local office — a genuine "administered centrally" answer) and
  surfaced Autism Services Inc. of Windsor and Essex County as a separate local charity.
- Direct WebFetch of `familyrespite.org/assistance-children-severe-disabilities` — confirmed FRS
  also administers ACSD, with a caveat: the search-engine-paraphrased "270 Erie St. E" MCCSS
  mailing address (from an earlier snippet) did NOT appear on the page I actually fetched
  first-party — **I did not carry that address into the findings file because I could not
  confirm it directly; it may be stale or a different program's address. Left for sub-agent B /
  a verifier to settle against the actual ODSP office address.**
- WebSearch "Community Living Essex County Windsor programs address phone" and "Community Living
  Windsor programs address phone Passport SSAH" — both orgs surfaced with addresses; **neither
  org's own site (`communitylivingessex.org`, `clwindsor.org`'s deeper pages) was fully
  WebFetched by me** — `clwindsor.org/government-support` WAS fetched directly and confirmed;
  `clwindsor.org/funding-supports/passport-funding/` and
  `clwindsor.org/administration-of-passport-funds/` were attempted — **the latter returned a
  direct 404** on WebFetch despite appearing as a live-looking search-result title. Per the
  tooling rule ("after a relaunch, a 404 means URL moved, not program ended") I did NOT record
  this as evidence the fee page doesn't exist — I recorded it as unresolved and flagged for a
  verifier to retry (possibly via a different path or a browser rather than WebFetch).
- WebSearch + WebFetch (`webps.ca/`) — Windsor Essex Brokerage for Personal Supports confirmed
  first-party; home page only, no deeper page fetched (fees/eligibility unresolved, flagged).
- WebSearch + WebFetch (`autismservicesinc.com/`) — Autism Services Inc. confirmed first-party.
- WebSearch "Family Services Windsor-Essex Passport SSAH address phone" → surfaced FSWE/
  "Avenues" as a third distinct Passport/SSAH support service (budgeting, not fund management or
  free application-help) — a genuinely different role from both FRS and Community Living
  Windsor. Direct WebFetch of `fswe.ca/` succeeded (full program list, address, phone); the
  Avenues-specific page (`fswe.ca/programs/support-services/avenues-support-services/`) was only
  reached via a WebSearch summary, not independently WebFetched — **this is where the strongest
  direct quote of a Passport/SSAH administration FEE existing-but-unpublished came from**
  ("The cost of this service varies depending on the services chosen, and you can contact FSWE
  to discuss potential fees and payment details") — confirming the addendum's warning, though
  the underlying page itself should be re-fetched directly by a verifier for a belt-and-braces
  check.
- WebSearch "CSCN passport funding fund management fee agency-managed Windsor Ontario" and
  "Family Respite Services fund management fee percentage Windsor Essex SSAH Passport" — **NO
  numeric fee found for either CSCN's or FRS's own administration cut.** This is a genuine
  search-exhaustion result on a narrow question, not a converged absence — I ran two more
  queries and both search engines' own summaries explicitly said "the search results do not
  contain specific information about fund management fees" — recording as an OPEN ITEM, not a
  verified absence (the six-test bar for an absence was not met: I did not sweep CSCN's or FRS's
  full site, only searched).

## The DSO-office correction (§A of the findings)
- Triggered by re-verifying Phase A's Passport-agency section as part of the `loc_cscn`
  catchment check. Direct WebFetch of `https://www.cscn.ca/developmental-services-ontario-1`
  returned a FOUR-office table (London/Windsor/Owen Sound/Stratford) that includes a Windsor
  office Phase A's own source (`passportfunding.ca`'s agency page) did not list. Re-read Phase
  A's own Sources section to confirm it really did rely on `passportfunding.ca` (via r.jina.ai)
  rather than `cscn.ca` directly for this specific claim — confirmed (Phase A's "Sources" block
  lists `passportfunding.ca/agencies/dso-south-western-ontario-region` for the Passport-agency
  section but does not list `cscn.ca/developmental-services-ontario-1` anywhere in its Sources).
  This is a genuine first-party-source disagreement, not a re-read of the same page — logged as
  a correction with both sides quoted per the brief's correction rule (`git log` timestamp check
  not applicable here since this is a same-wave Phase A document, not a shipped row — the
  "timestamp any negative claim about the repo" rule applies to claims about ALREADY-SHIPPED
  `data/` rows, and Windsor is not shipped yet).

## Verified absences / non-findings
- **CHPI (Community Homelessness Prevention Initiative) is not carried anywhere in
  `data/programs.csv` under any spelling I tried** (grep for the full name returned 0 hits,
  distinct from "COHB" which returns 10). This is a program-catalogue gap, not a Windsor-Essex
  local-delivery-agent question — noted, not pursued further (assigned partly to sub-agent B for
  the local-delivery-agent angle regardless of whether the program row itself exists yet).
- **No numeric Passport/SSAH administration fee found for CSCN or FRS**, despite multiple
  targeted searches (see above) — genuinely unresolved, not a verified absence (six-test bar not
  met — I searched, I did not sweep the full site).

## Self-imposed caps / truncations
- I did not independently WebFetch: `communitylivingessex.org` (any page), `clwindsor.org/
  funding-supports/passport-funding/`, `jmccentre.ca/get-help/autism-services/entry-to-school/`,
  `fswe.ca/programs/support-services/avenues-support-services/`, or a deeper page on `webps.ca`
  beyond its home page. All are flagged individually in the findings file at medium confidence
  pending a verifier's direct fetch. This was a time/scope trade-off given the sub-agents were
  covering an overlapping but distinct set of programmes concurrently — I prioritized breadth
  (surfacing every distinct local-delivery-agent body in the SSAH/ACSD/Passport/OAP cluster,
  which turned out to be FIVE separate organisations — CSCN, FRS, Community Living Essex County,
  Community Living Windsor, FSWE — plus Windsor Essex Brokerage as a sixth adjacent one) over
  fully deep-verifying each one's every page.
- Did not attempt the 211/eMentalHealth family at any point (per the sourcing rule) — several
  WebSearch result LISTS surfaced 211ontario.ca / 211north.ca / 211central.ca / healthline URLs
  in their snippets (search-engine behaviour, not my own querying of those hosts); I did not
  click through to or fetch any 211-family URL, and where a search summary appeared to draw from
  one, I treated it as unconfirmed and pursued the organisation's own first-party site instead
  (FRS, FSWE, CLW, webps.ca, autismservicesinc.com, cscn.ca — every claim in the findings file
  that carries "own words" / "own page" was independently fetched or is explicitly flagged as
  NOT yet independently fetched).
- I did not run out of search — WebSearch calls used by me directly: **12**. No WebSearch cap
  was hit.

## Second pass — closing two of the flagged gaps
- Re-fetched `communitylivingessex.org/` directly (LOADED-OK this time — first attempt was a
  search-summary only) — confirmed the full programme list; addresses still not independently
  confirmed (Contact page not fetched) — confidence stays medium, now for a narrower reason.
- Re-fetched `jmccentre.ca/get-help/autism-services/entry-to-school/` directly (LOADED-OK) —
  catchment, ages and duration confirmed first-party; bumped to high confidence.
- Retried `fswe.ca/programs/support-services/avenues-support-services/` directly — **404 again**,
  same as the `clwindsor.org/administration-of-passport-funds/` 404 earlier. Two independent 404s
  on pages that read as live in search-engine snippets is a pattern worth naming: either both
  paths have moved (site relaunch) or WebFetch is hitting a bot-block that presents as 404 rather
  than 403 on these two specific hosts. Did not have Chrome MCP budget/need to escalate to a
  browser for these two low-stakes detail pages given everything else already shipped at
  medium-to-high confidence without them — left as an open item for a verifier with browser
  access.

## Third pass — triangulating the DSO Windsor office claim
- Fetched `dsontario.ca/agencies/dso-southwest` directly — it lists only ONE office ("Main
  Office", London), no Windsor entry. This DISAGREES with `cscn.ca`'s own DSO page.
- Re-fetched `cscn.ca/developmental-services-ontario-1` via raw `curl --compressed` with a
  browser UA (not WebFetch this time) and grepped the saved HTML myself for "Deziel" to rule out
  a WebFetch AI-summary artifact — confirmed the Windsor office line sits directly under the
  region-catchment sentence on CSCN's own page, verbatim, not a hallucination or mis-scoped
  quote. Recorded both sources' text in the findings file rather than silently picking a side.
- Ran the extractor dry-run twice against my own file (`python3
  scripts/w1_extract_pool_candidates.py --area windsor --pool-dir notes/w2_pool --dry-run`).
  First pass: 9 candidate-shaped blocks found in `04_provlocal.md`, correctly matching my
  intended 9 distinct bodies (DSO SW Region/Windsor office info feeding the CSCN edit, FRS,
  Community Living Essex County, Community Living Windsor, FSWE, Windsor Essex Brokerage,
  Autism Services Inc., JMCC/Entry to School, City of Windsor OW) — but several headings used a
  `## <Letter>. <Name> — <description>` pattern rather than the brief's required bare
  `### <Name>`. Second pass, after adding clean `### <Name>` sub-headings for every section that
  lacked one: same 9 candidates now extracted with cleaner names (e.g. "John McGivney Children's
  Centre" instead of a name string still carrying its description tail). **This is exactly the
  ingest-mismatch class the brief warns about — my file "looked" fine on a read-through both
  times; only the extractor showed the heading-shape problem.**

## Fourth pass — Kerry's Place / Bob Rumball / FRS Enhanced Respite, then WebSearch ran out
- Direct WebFetch of `familyrespite.org/enhanced-respite` — confirmed FRS is ALSO the Windsor-
  Essex local agent for Enhanced Respite Funding (MFTD), a THIRD programme beyond SSAH/ACSD.
  Page uses stale "CCAC" terminology (pre-2017 name for what is now Ontario Health atHome) —
  flagged for currency, not treated as invalidating the eligibility/dollar facts.
- Attempted three more WebSearch calls (Kerry's Place Windsor, Bob Rumball Windsor, FRS Enhanced
  Respite/MFTD) — **⚠ I RAN OUT OF SEARCH: "this session has used its web search budget (200 of
  200 WebSearch calls)."** Per the brief, the ~200-call WebSearch ceiling is PER AGENT-TREE — I
  share it with both sub-agents, and between the three of us (my own 12 WebSearch calls + both
  sub-agents' calls, not yet known to me at the time this was hit) the tree exhausted the budget
  mid-way through my fourth pass. **This is the mandatory line: I ran out of search.**
- Pivoted to direct WebFetch on guessed/known URLs instead of search, which still worked and
  produced two clean verified absences:
  - `kerrysplace.org/contact-us/` LOADED-OK — three regions enumerated (Central/Toronto/East),
    none touching Windsor-Essex. Verified absence, grain = the org's own complete office list.
  - `bobrumball.org/` LOADED-OK (its `/locations` path 404'd — moved or never existed; the home
    page carries the same facility list) — three facilities (North York, Parry Sound, Barrie),
    none in Windsor-Essex. Verified absence, same grain.
- Did NOT attempt March of Dimes / CNIB / Canadian Hearing Services / Easter Seals myself after
  the WebSearch budget ran out — these were already assigned to sub-agent A, whose results I had
  not yet received; re-confirming them via WebFetch-only guessed URLs without search would have
  risked duplicating sub-agent A's work on the same orgs for no benefit. Left to the merge step.

## My own tool-call count
Approximately 45 tool calls (2 Read of the required briefing files, 2 Bash for the pre-flight
greps/CSCN row dump/raw curl fetch, 15 WebSearch (3 of which failed on the exhausted budget), 18
WebFetch, file writes/edits). Ran across four passes while the sub-agents worked in the
background: initial sweep, gap-closing re-fetches, DSO-office triangulation, and a final
absence-verification pass that hit the WebSearch ceiling.

---

# Appended: Sub-agent A hunt record (children's/health/vision/hearing cluster)
Model: claude-sonnet-5, explicitly named on the spawn. Read back in full by the lead
(claude-sonnet-5) before merging into `04_provlocal.md`. Source file:
`scratchpad/w2_04_provlocal/subagent_a_hunt.md` (116 lines).

# Subagent A — Children's/Health/Vision/Hearing cluster — Hunt Record (Windsor-Essex, W2)

Started 2026-09-14. Model: claude-sonnet-5.

## Pre-flight: existing-data grep (data/local_resources.csv, data/programs.csv)
- JMCC / John McGivney / Matchett: NOT FOUND anywhere in local_resources.csv or programs.csv. New territory.
- CNIB: 11 rows carried (CELA, VLRO Halton/Peel, Capability Support Services, Barrie Public Library, DCDSB Pathways, Newbury Community Listings, London Transit, VLRC St. Catharines, CNIB Ottawa Hub, VLRC Ottawa, VLRC Kitchener). None in Windsor-Essex. No CNIB Windsor row.
- Canadian Hearing Services (CHS): loc_chs_mississauga, loc_chs_hamilton, loc_chs_newmarket, loc_chs_london. loc_chs_london's own service_system_region text: "London Region (London, Middlesex, Bruce, Elgin, Grey, Huron, Lambton, Oxford and Perth)" — does NOT mention Windsor/Essex. No CHS Windsor row exists yet.
- March of Dimes Canada: loc_modc_employment (Hamilton), loc_mod_york (York/South Simcoe), loc_bisms/loc_york_simcoe_brain_injury (brain injury, different org), loc_modc_after_stroke_niagara (Niagara), loc_modc_passport_eastern (Ottawa/Eastern). None in Windsor-Essex.
- Easter Seals: loc_joyce_scott_homes, loc_ycdsb_seac, loc_sawubona — none are actually Easter Seals Ontario itself (false-positive matches on other text). No dedicated Easter Seals Ontario row found.
- CSCN (Community Services Coordination Network): loc_cscn — serves_municipalities = London/Middlesex-area municipalities ONLY (London, Adelaide-Metcalfe, Lucan Biddulph, Middlesex Centre, Newbury, North Middlesex, Southwest Middlesex, Strathroy-Caradoc, Thames Centre + 3 First Nations). service_system_region text says "DSO South West Region (London/Middlesex, Windsor/Essex, Chatham/Kent, Sarnia/Lambton, Elgin, Oxford, Huron, Perth, Grey and Bruce)". CRITICAL: the row's own notes already state "CSCN's contact page lists five locations — London plus Owen Sound (519-371-8428), Stratford (519-272-0500) and Windsor (519-945-3797), which are DSO offices for other parts of the region". So CSCN's own contact page already lists a Windsor number/office as a DSO office. **CATCHMENT STOPS SHORT confirmed at pre-flight — candidate EDIT of loc_cscn to extend DSO South West Region service (not Children's Services, which is 5 counties not including Essex) into Windsor/Essex with the Windsor office detail.** Need to verify the Windsor office address/phone independently this session.

## Research log (program by program)

### JMCC (John McGivney Children's Centre)
- WebSearch "John McGivney Children's Centre Windsor Ontario programs services" — general overview, confirmed core services.
- WebSearch "John McGivney Children's Centre satellite site Leamington OR Essex OR Tecumseh" — turned up jmccentre.ca/locations/leamington-lebanese-club/, no other satellite confirmation.
- WebFetch https://jmccentre.ca/ and /get-help/ — 200 LOADED-OK, program list, SmartStart Hub, no PSL/ICDP/BLV/IHP/SNR named directly.
- curl https://jmccentre.ca/robots.txt and /sitemap_index.xml and /page-sitemap.xml and /mc-locations-sitemap.xml — all 200, used to enumerate every real page and location entry (avoided guessing URLs). page-sitemap lastmod 2026-09-14 (today).
- WebSearch "jmccentre.ca 'Preschool Speech and Language'" — empty (no jmccentre.ca hits), confirms PSL is NOT branded/hosted on JMCC's own site.
- WebSearch "jmccentre.ca 'Infant and Child Development' OR 'Infant Hearing' OR 'Blind-Low Vision'" — empty for jmccentre.ca directly; surfaced other orgs' pages only.
- WebSearch "jmccentre.ca locations Leamington satellite site" — found /locations/leamington-lebanese-club/ and /locations/crock-a-doodle/ (community outreach venues per the mc-locations-sitemap, not clinical satellites).
- WebFetch https://jmccentre.ca/get-help/speech-language-therapy/ — 200, no PSL name.
- WebFetch https://jmccentre.ca/get-help/audiology-services/ — 200, CONFIRMS "JMCC is a service provider for the Ontario Infant Hearing Program... Referrals are directed through the lead agency, Connections Early Years Family Centre." Key pivot finding.
- WebFetch https://jmccentre.ca/contact-us/ — 200, address/phone confirmed (3945 Matchett Road, Windsor N9C 4C2).
- WebFetch https://jmccentre.ca/who-we-are/about-jmcc/ — 200 but thin, no program list.
- WebFetch https://jmccentre.ca/locations/ — 404 (no browsable index; individual location pages exist but aren't linked from a hub page).
- WebFetch https://jmccentre.ca/get-help/smartstart-hub/ — 200, confirms single-point-of-access, partners named (Children First, Connections, Hôtel-Dieu Grace Healthcare, WECHU), birth-19, no diagnosis/referral needed.

### Connections Early Years Family Centre (PSL/IHP/BLV)
- WebSearch "'Connections Early Years Family Centre' Windsor Infant Hearing Program" — found connectwithus.ca/infant-hearing-program/, confirmed screens Windsor-Essex AND Chatham-Kent newborns, address 795 Giles Blvd E.
- WebSearch "'Connections Early Years Family Centre' Windsor Essex 'Infant and Child Development' OR 'Preschool Speech and Language'" — confirmed Talk 2 Me = PSL branding, lead agency status.
- WebFetch https://www.connectwithus.ca/ — 200, full program list (EarlyON, Talk 2 Me, IHP, BLV, Be Back Soon, OAP Caregiver-Mediated Early Years, WERECE Mentorship).
- WebFetch https://www.connectwithus.ca/blind-low-vision-early-intervention-program/ — 200, BLV eligibility/referral/contact confirmed, catchment "Windsor-Essex and Chatham-Kent."
- WebFetch https://www.connectwithus.ca/contact/ — 404 (guessed URL wrong; address instead sourced from homepage + program pages, which agreed).

### Children First in Essex County (ICDP/SNR)
- WebSearch ""Infant and Child Development Program" Windsor Essex lead agency" — inconclusive directly, but surfaced City of Windsor children's services pages.
- WebSearch ""Infant and Child Development Program" Windsor Ontario site:eriestclairhealthline.ca" — surfaced oaicd.ca directory (Ontario Association for Infant and Child Development) as a lead.
- WebFetch https://www.oaicd.ca/infant-child-development-program — 200, CONFIRMS "Children First in Essex County" as the Windsor-Essex ICDP agency. Key pivot finding.
- WebSearch ""Children First" Essex County Windsor "Infant and Child Development" OR "Special Needs Resourcing"" — address/phone/catchment corroborated (2565 Ouellette Ave).
- WebFetch https://www.eriestclairhealthline.ca/displayService.aspx?id=40409 — 200, address/phone/catchment "Windsor and Essex County", ages 6 and under, last updated 2026-09-14 (today).
- WebSearch ""Children First" Essex County website childrenfirstwe.ca OR childrenfirst.ca" — found children-first.ca.
- WebFetch https://www.children-first.ca/ — 200, named "Infant & Child Development" program confirmed; mentioned "Windsor and Kingsville, Ontario (two office locations noted)" — UNCONFIRMED second office, see below.
- WebFetch https://www.children-first.ca/about/ — 200, funders (City of Windsor, Ontario), no ICDP/SNR terminology used explicitly.
- WebSearch "children-first.ca 'Services for Child Care Centres' OR 'Special Needs Resourcing' Windsor Essex" — surfaced children-first.ca/services-for-child-care-centres/ and citywindsor.ca/.../Inclusion page.
- WebFetch https://www.children-first.ca/services-for-child-care-centres/ — 200 LOADED-OK on retry (initial guess at /programs/ 404'd). Describes "Inclusion Services"/Program Support Funding but does NOT itself carry the "every licensed" universal-access quote — that came from the City of Windsor page instead (see below). Correcting an earlier draft that had mis-sourced this quote to WebSearch summarization.
- WebFetch https://www.citywindsor.ca/residents/social-services/childrens-services/connecting-families-to-the-community/Inclusion — 200 LOADED-OK, first-party PROGRAM-OWNER source (City of Windsor administers SNR/Inclusion Services, Children First delivers it), carries the "every licensed early learning and child care program in Windsor-Essex has access to a Resource Consultant... through Children First" quote verbatim. This is the strongest single source in the whole file for the SNR finding.
- WebFetch https://www.children-first.ca/contact/ — 200, lists ONLY the Windsor address (105-2565 Ouellette Ave) — contradicts the homepage's passing "Windsor and Kingsville" mention. Kingsville office left UNCONFIRMED / flagged for phone check.
- WebSearch "'Children First' Kingsville office address Essex County" — FAILED: "this session has used its web search budget (200 of 200 WebSearch calls)" — session-wide WebSearch cap hit (shared across concurrent sibling subagents in this W2 onboarding run, not this subagent's own ~21 calls alone). Switched to WebFetch/curl only for the remainder of the task. Kingsville address never independently confirmed as a result — logged as an open item, not asserted as fact.

### SmartStart Hub
- Covered above under JMCC — WebFetch https://jmccentre.ca/get-help/smartstart-hub/, 200, confirmed.

### Jordan's Principle
- WebSearch "Jordan's Principle Windsor Essex regional service coordinator First Nations agency" — no direct Windsor-Essex hit, general background only.
- WebSearch ""Jordan's Principle" "Can-Am Indian Friendship Centre" Windsor" — Can-Am Indian Friendship Centre of Windsor confirmed to exist (caifc.ca) but NO evidence found connecting it to Jordan's Principle coordination specifically — not carried as a finding.
- WebSearch ""Jordan's Principle" navigator OR coordinator Windsor Essex Ontario Indigenous children" — surfaced soahac.on.ca/services/jordans-principle as the lead.
- WebFetch https://www.soahac.on.ca/services/jordans-principle — 200, CONFIRMS Windsor as one of 4 SOAHAC JP delivery sites (London, Waterloo Wellington, Owen Sound, Windsor). Key pivot finding.
- WebSearch "SOAHAC Windsor site location Southwest Ontario Aboriginal Health Access Centre" — address/phone surfaced (1405 Tecumseh Rd W).
- WebFetch https://www.southwesthealthline.ca/displayservice.aspx?id=12158 — 200, independently CONFIRMS SOAHAC Windsor site address/phone/fax/email, catchment explicitly "Windsor, Essex County, Aamjiwnaang First Nation, Caldwell First Nation, and Delaware Nation at Moraviantown," last updated 2026-06-15.
- **POST-HOC GREP (run late, should have been run earlier — noted as a process gap): `grep -i -E 'soahac|jordan' data/local_resources.csv data/programs.csv` found this is ALREADY CARRIED as `prog_soahac_jordans_principle` (W1 Waterloo pass, last_verified 2026-08-22) — its own notes already quote "London - WATERLOO WELLINGTON - Owen Sound - Windsor" as the catchment sentence, but `serves_municipalities` was never extended past the 7 Waterloo-area municipalities. MAJOR EDIT CANDIDATE — see main findings file.**

### DSO South West Region / Essex County funded agencies
- WebFetch https://dsontario.ca/funded-services — 200, AI-summarized fetch.
- WebFetch https://www.dsontario.ca/agencies/dso-southwest — 200, states single London office (later found to be incomplete/misleading — see CSCN finding below).
- curl https://dsontario.ca/funded-services -o /tmp/dso_funded.html — 200, 73KB, raw HTML DIRECTLY READ (not grepped for area name alone) via python string search + manual read of a 4000-char window starting at "Windsor – Essex" to confirm the by-county structure and get the exact 8-agency list verbatim from source, independently of the AI-mediated WebFetch summary. Cross-checked against the Sarnia-Lambton and Toronto Region blocks above/below it to confirm consistent county-block structure.
- WebFetch https://www.dsontario.ca/find-your-dso — 200, confirms Windsor and Essex both listed under DSO South West Region.
- WebFetch https://www.cscn.ca/contact — 200, MAJOR FINDING: lists a genuine physical DSO Windsor office (Unit 309, 3200 Deziel Drive, Windsor ON N8W 5K8, 519.945.3797) alongside London/Owen Sound/Stratford DSO offices — contradicts the dso-southwest agency page's "single office" framing. This corroborates and extends the pre-existing loc_cscn row notes, which had already flagged the Windsor phone number without an address.
- Post-hoc grep of the 8 agency names against local_resources.csv found `loc_karis` (Karis Disability Services, Toronto-based, GTA/Simcoe/Halton-Peel catchment only) — SECOND catchment-stops-short EDIT candidate, parallel to loc_cscn. Other 7 agencies not found — genuinely new, not modelled to depth (out of scope for this brief's 5 named programmes).

### CNIB
- WebSearch "CNIB Windsor Ontario office location community hub" — address surfaced (4900 Wyandotte St E, Suite 200) via 211-family-adjacent aggregation; NOT used as sole evidence per the 211 off-limits rule.
- WebFetch https://www.cnib.ca/en/office-locations — 200 but content returned did NOT surface a Windsor entry (only Regina/Saskatoon/Toronto-national shown) — inconclusive, likely a JS-driven province/city filter tool that WebFetch's markdown conversion didn't fully render.
- WebFetch https://www.cnib.ca/en/event/cnib-mobile-hub-windsor-ontario — 403 Forbidden via WebFetch.
- curl -A "Mozilla/5.0..." same URL — 403 confirmed directly (not a WebFetch-specific block).
- curl via r.jina.ai proxy of the same URL — 200, but body reads "Access denied — you are not authorized to access this page" — i.e. the underlying CNIB page itself now refuses even Googlebot-style access; read as an EXPIRED calendar event, not proof of an ongoing recurring Mobile Hub presence.
- WebSearch "cnib.ca Windsor community hub services 'Windsor' -event" — surfaced caredove.com/cnibwindsor as a stronger, non-211, non-cnib.ca-calendar source.
- WebFetch https://www.caredove.com/cnibwindsor — 200 LOADED-OK, first-party-adjacent (CNIB's own booking backend), confirmed 4900 Wyandotte Street East, Windsor + 3 service lines (Blind/Low Vision Rehabilitation, Friendly Visiting, Support Group). No phone on this page.
- Phone number 519-253-1900 and "Suite 200" remain WebSearch-snippet-only (211-family-adjacent aggregation), not independently corroborated by a directly-fetched first-party page — flagged MEDIUM in the findings file, recommend phone verification.

### Canadian Hearing Services (CHS) Windsor
- WebSearch "'Canadian Hearing Services' Windsor Ontario location chs.ca" — address/phone surfaced (300 Giles Blvd E, Unit A3).
- WebFetch https://www.chs.ca/windsor — 200 but thin nav-only content.
- WebFetch https://www.eriestclairhealthline.ca/displayService.aspx?id=40196 — 200, full detail: catchment "Chatham-Kent, Windsor, and Essex County", General Support Services line present (matches loc_chs_london's valuable pattern), last updated 2026-07-21.
- WebFetch https://www.eriestclairhealthline.ca/displayService.aspx?id=144230 — 200, turned out to be the generic Toronto HQ record, not Windsor-specific — discarded, not used as Windsor evidence.
- WebFetch https://www.chs.ca/locations/windsor — 200 LOADED-OK on retry, fuller content: address, hours, hearing-test pricing (free 55+, $80 under 55, 90-day trial).
- curl alphaListing.aspx?filter=C&region=WindsorEssex — 200, used to independently find the eriestclairhealthline record IDs for CNIB and CHS (id=112308 CNIB, id=40196/144230 CHS) rather than guessing them from search snippets alone.

### March of Dimes Canada Windsor-Essex
- WebSearch "'March of Dimes Canada' Windsor Ontario services location" — no direct Windsor office found; surfaced Southwest Regional Office (London) as the likely regional container.
- WebFetch https://www.southwesthealthline.ca/displayservice.aspx?id=14012 — 200, VERIFIED ABSENCE: "Windsor-Essex is not included in this office's service territory" stated explicitly, last updated 2026-02-09.
- WebSearch "'March of Dimes' Windsor Ontario attendant care OR employment services OR 'After Stroke'" — surfaced afterstroke.ca/supportgroups/windsor-after-stroke/.
- WebFetch https://www.afterstroke.ca/supportgroups/windsor-after-stroke/ — 200, schedule "Second Tuesday of each month, 2-4pm" (conflicts with an earlier WebSearch-engine paraphrase that said "Thursday" — treated the directly-fetched page as authoritative, flagged the conflict in the findings file rather than silently picking one).
- No further search budget available to chase MoDC employment-services/assistive-devices/home-modification presence in Windsor-Essex specifically beyond the After Stroke group — logged as an UNRESOLVED GAP, not a verified absence, in the findings file.

### Easter Seals Ontario Windsor-Essex
- WebSearch "'Easter Seals' Ontario Windsor office camp OR chapter" — surfaced marketing-copy mentions of Windsor-Essex (historical founding city, generic "communities we serve" language) but no office.
- WebFetch https://www.easterseals.org/contact-us/ — 200, VERIFIED ABSENCE: full 9-office list given (Toronto, Barrie, Kingston, Burlington x2, Guelph, London, Sudbury, Thunder Bay) — no Windsor entry. Camps at Perth (Merrywood) and London (Woodeden) only.

## Self-imposed caps / truncations
- Did not independently verify: CNIB Windsor phone number/suite (single WebSearch-snippet source); Children First's claimed Kingsville second office (mentioned once, not on the agency's own Contact page, WebSearch budget ran out before a second attempt); the Windsor After Stroke group's exact weekday (Tuesday vs Thursday conflict, unresolved); March of Dimes' Windsor-Essex employment/assistive-device/home-modification presence beyond the After Stroke group (not chased due to WebSearch budget exhaustion).
- Did NOT enumerate or search behind the 211 family (211ontario.ca, 211north.ca, ementalhealth.ca) per the off-limits rule — where a 211-family result surfaced in a WebSearch aggregation (CNIB Windsor address/phone, Easter Seals marketing copy), it was treated as a discovery lead only and cross-checked against a non-211 source (chs.ca, cnib.ca, caredove.com, eriestclairhealthline.ca, southwesthealthline.ca, citywindsor.ca, dsontario.ca, cscn.ca, soahac.on.ca, oaicd.ca) before being carried as a finding. eriestclairhealthline.ca and southwesthealthline.ca were used freely per the explicit task instruction that the local healthline platform is permitted (separate from the 211 family).
- Did not spawn further sub-agents (per instruction).
- Did not edit any data/ files (per instruction) — grep checks against existing CSVs were read-only.

## "I ran out of search" — TRUE, partially
WebSearch hit a SESSION-WIDE cap ("200 of 200 WebSearch calls") partway through the Children First Kingsville-office check, late in the task. This is a shared session budget (this task appears to run as one of several concurrent W2 subagents), not a per-subagent allowance — my own WebSearch call count was roughly 21-22 when the cap hit. All research after that point used WebFetch and curl only, which was sufficient to complete every remaining planned check (SOAHAC address corroboration, CSCN/DSO Windsor office, City of Windsor Inclusion Services page, Children First's own Services-for-Child-Care-Centres page). The one item that went unconfirmed as a direct result of the cap: Children First's Kingsville second-office claim.

## Tool-call tally (approximate, this subagent only)
- WebSearch: ~22 calls issued, 21 succeeded, 1 hit the session-wide cap and failed.
- WebFetch: ~30 calls (a small number 404'd on first guess — /jmccentre.ca/locations/, /connectwithus.ca/contact/, /children-first.ca/programs/ — and were either abandoned or retried with a corrected URL found via WebSearch or the sitemap).
- Bash/curl: ~9 calls (sitemap XML fetches, raw-HTML county-block read for dsontario.ca/funded-services, eriestclairhealthline alphaListing pulls for the "I" and "C" letters, r.jina.ai proxy fallback for the blocked CNIB event page, pre-flight and post-hoc greps of local_resources.csv/programs.csv).
- Total tool calls this subagent: roughly 65-70 across the whole task.


---

# Appended: Sub-agent B hunt record (income/housing/employment cluster)
Model: claude-sonnet-5, explicitly named on the spawn. Read back in full by the lead
(claude-sonnet-5) before merging into `04_provlocal.md`. Source file:
`scratchpad/w2_04_provlocal/subagent_b_hunt.md` (249 lines).

# W2 Windsor-Essex — Subagent B hunt record (provincial/federal local-delivery-agent research)

Session start: 2026-09-14. Model: claude-sonnet-5 (explicitly named in task).

## Pre-flight grep of existing carried data (data/local_resources.csv, data/programs.csv)

Ran per-term grep across both files before treating anything as new. Result: NONE of the
existing rows that mention ADP / Healthy Smiles / CHPI / COHB / Ontario Renovates / HVMP /
Employment Ontario / ODSP / OESP / March of Dimes / ODEN carry a `serves_municipalities` or
`service_system_region` that reaches Windsor, Amherstburg, Essex, Kingsville, LaSalle,
Lakeshore, Leamington, Tecumseh or Pelee. Every existing row for these program families is
scoped to Niagara, London/Middlesex, Halton, York, Simcoe, Waterloo, Durham, Ottawa, Peel,
Toronto or Hamilton — i.e. everything here is genuinely new for Windsor-Essex. Confirmed
`loc_adp_vendor_registry_niagara` as the template row pattern to follow (device-class CKAN
vendor registry, ONE row not N vendor rows, SHIP-THIN, per-municipality distribution in notes).

## Task 1 — ADP vendor CSVs (CKAN data.ontario.ca)

- `curl --compressed "https://data.ontario.ca/api/3/action/package_search?q=assistive+devices&rows=20"` →
  200, JSON. count=12 packages. LOADED-OK.
- Packages found (matches the Niagara pass exactly): assistive-devices-application-management-adam-system
  (0 resources — ADAM is a system, not a vendor list), municipal-provincial-cost-sharing-system-mpcs-interface
  (0 resources — MCCSS interface, not a vendor list), respiratory-equipment-and-supplies-vendors,
  communication-aid-vendors, hearing-device-vendors (3 sub-datasets: hearing aids, hearing implants,
  TTY/telecommunication devices), diabetes-education-program (NOT a vendor CSV — programs, skipped, out of
  ADP-vendor scope), facial-prosthetics-vendors (= ocular-maxillofacial), mobility-aid-vendors,
  home-oxygen-therapy-vendors, garments-pumps-and-braces-vendors (2 sub-datasets: pressure-modification,
  orthotic), prosthetic-limbs-vendors (2 sub-datasets: conventional, externally-powered/myoelectric),
  visual-aid-services.
- Downloaded all 13 EN vendor CSVs via curl --compressed directly from data.ontario.ca/dataset/.../download/...csv
  — all 13 returned 200 and parsed cleanly as CSV (UTF-8 BOM, columns Vendor, Device, Address, City, Postal Code,
  Telephone, E-mail). Filenames all end `_en_march_2026.csv` — CKAN `current_as_of` = 2026-03-25 (same currency
  window as the Niagara pass).
- Filtered each CSV's City column (python csv.DictReader, case-insensitive exact/prefix match) against the nine
  Essex County municipality names: Windsor, Amherstburg, Essex, Kingsville, LaSalle (+ "La Salle" variant),
  Lakeshore, Leamington, Tecumseh, Pelee (+ "Pelee Island" variant).
- Cross-checked the "Lakeshore" and "Pelee" zero-results by grepping the RAW files for those substrings to catch
  false negatives — found "Lakeshore" appears 15x across 4 files but EVERY instance is a street name (Lakeshore
  Rd/Dr/Blvd) inside a DIFFERENT city's address field (North Bay, St Catharines, Mississauga, Oakville,
  Burlington, Etobicoke) — never as City=Lakeshore. "Pelee" — 0 raw hits anywhere in any of the 13 files.
  VERIFIED ABSENCE for both, grain = full 13-CSV device-class sweep, method = CKAN vendor registry census
  cross-checked by raw substring grep against false negatives.
- Per-device-class vendor counts for Essex County — see subagent_b_income_housing.md candidate row for full
  breakdown. Headline: **Facial/ocular-maxillofacial prosthetics = ZERO vendors anywhere in the nine
  municipalities** (province-wide dataset has 35 vendors, none in Essex County — biggest single gap).
  **Town of Lakeshore and Pelee Island = ZERO vendors for ANY of the 13 device classes** — a family there
  must travel for every device type, not just the thin ones. LaSalle and the Town of Essex each have only
  2 vendors total (both hearing-aid vendors) — everything else (mobility, respiratory, oxygen, prosthetics,
  orthotics, communication aids) must be sourced in Windsor.
  Windsor itself carries every device class; Amherstburg/Kingsville/Leamington/Tecumseh each have thin but
  non-zero coverage (1-3 vendors) concentrated in mobility aids, hearing aids and visual aids.

Tool-call tally for Task 1: 1 WebSearch-equivalent (none — used curl, not WebSearch), ~6 Bash calls
(1 CKAN API fetch, 1 batch curl download of 13 CSVs, 3 analysis/verification passes).

## Task 2 — ADP authorizers in Windsor-Essex

- WebSearch "Assistive Devices Program authorizer Windsor Regional Hospital Ontario ADP" — no
  named authorizer surfaced, only generic ADP process description.
- WebFetch `eriestclairhealthline.ca/listservices.aspx?id=11231&region=WindsorEssex` (ADP
  Authorizers for Mobility, Windsor-Essex filter) — LOADED-OK (200) but returned a genuine
  EMPTY RESULT: "there are currently no service records for the category selected." This is a
  verified absence of a LISTED entry on a working directory tool, not a fetch failure — logged
  as such, not claimed as "no authorizers exist in Windsor-Essex" (that would overclaim).
- WebFetch `ontario.ca/page/assistive-devices-program` — LOADED-OK (200); no searchable
  authorizer directory published; page defers to per-equipment-category subpages / direct ADP
  contact.
- WebFetch `hdgh.org/programsservices` (Hôtel-Dieu Grace Healthcare) — LOADED-OK (200); lists
  Inpatient Rehabilitation and Toldo Outpatient Rehabilitation Centre but neither page names ADP
  authorization explicitly.
- `windsorregionalhospital.org` — does not resolve (curl HTTP 000). Correct domain is `wrh.on.ca`.
  curl `wrh.on.ca` — LOADED-OK (200, 116KB) but keyword grep ("seating clinic," "wheelchair,"
  "assistive device," "ADP," "rehab") on the fetched page returned ZERO hits — likely fetched a
  generic landing page, not the specific rehab-services subpage; did not drill further given
  budget. UNRESOLVED — genuine open question, logged honestly rather than guessed.

## Task 3 — Healthy Smiles Ontario (WECHU)

- WebSearch "Healthy Smiles Ontario Windsor-Essex County Health Unit dental program" — surfaced
  `wechu.org/dental/healthy-smiles-ontario` as the clear first-party target.
- WebFetch that URL — LOADED-OK (200); full program description, eligibility (incl. automatic
  enrollment for ACSD/ODSP households — direct disability hook), two clinic addresses (Windsor
  1005 Ouellette Ave; Leamington 33 Princess St), hotline 519-258-2146 ext. 1199. High
  confidence, single clean fetch, no blocking.

## Task 4 — CHPI

- WebSearch "Community Homelessness Prevention Initiative CHPI City of Windsor Housing and
  Children's Services" — surfaced `citywindsor.ca/.../housing-with-supports-and-homelessness-
  prevention` plus CBC News historical funding articles (2019-2020, useful for scale/history
  only, NOT current figures).
- WebFetch that citywindsor.ca URL — LOADED-OK (200) via WebFetch's own JS-rendering; extracted
  real content (Rent/Utilities assistance, Housing First, By-Names Prioritized List).
- Cross-checked with a raw `curl --compressed` of the SAME URL — returned mostly script/
  boilerplate with almost no visible text (confirmed via a Python tag-stripped text dump) —
  this page is **JS-only** for a bare HTTP client; WebFetch's renderer got past it. Logged both
  results explicitly rather than only reporting the successful path.
- WebSearch "City of Windsor CHPI ... annual budget report" — only old (2019-2020) CBC dollar
  figures found; did not find a current CHPI budget or a distinct standalone application form —
  logged as a genuine gap (CHPI likely bundled into the City's broader housing/homelessness
  umbrella rather than one discrete "apply here" page).
- A follow-up WebSearch for "City of Windsor Housing and Children's Services Homelessness
  Prevention Program apply intake" was REJECTED — session WebSearch budget exhausted (see below).

## Task 5 — COHB

- WebSearch "Canada-Ontario Housing Benefit Windsor apply City of Windsor housing" — surfaced
  `chrwec.com/cohb.php` and `wechc.com/windsor-essex-housing-benefit` as first-party targets.
- WebFetch `chrwec.com/cohb.php` — LOADED-OK (200); full administration structure, eligibility,
  catchment ("Windsor and Essex County," explicit), two separate contact points (CHR Windsor
  office 2470 Dougall Ave Unit 6; CHC Housing Benefit Team). High confidence, clean fetch.

## Task 6 — Ontario Renovates / HVMP

- WebSearch "Ontario Renovates City of Windsor program application" — surfaced a City of Windsor
  mailing address for applications (400 City Hall Square East, 3rd Floor Suite 301) but the
  AI-summary blended in OTHER CMSMs' current-year details (Waterloo Region delivering "on behalf
  of" federal/provincial — this looks like a search-summary confusion, NOT evidence Windsor's
  own program is delivered by Waterloo; treat with caution, flagged in the candidate row).
- WebFetch `citywindsor.ca` (attempted for a specific accessibility-CIP page) — connection
  refused (`ECONNREFUSED`); did not retry with the correct Ontario-Renovates-specific URL within
  budget — logged as an open follow-up rather than fabricating page content.
- WebSearch "City of Windsor Ontario Renovates program apply forgivable loan accessibility" —
  confirmed the $25,000 forgivable loan / $5,000 accessibility-grant structure and the mailing
  address, but this is a general provincial-pattern summary (drawing on London's 2026
  announcement) rather than a Windsor-specific first-party fetch — flagged as PROVINCIAL-PATTERN
  in the candidate row, not Windsor-confirmed.
- HVMP (March of Dimes): WebSearch "Home and Vehicle Modification Program Ontario March of Dimes
  Windsor Essex" — surfaced `marchofdimes.ca/en-ca/programs/am/hvmp`.
  - `curl --compressed` on that URL returned HTTP 200 but the BODY was an Incapsula bot-wall
    challenge iframe (962 bytes, no real content) — confirmed by reading the raw HTML directly.
  - WebFetch on the SAME URL succeeded (got past the bot-wall via its own renderer) and returned
    real program text (funding caps, program goals) but NO Windsor-Essex-specific office/contact
    info — the page itself may simply not publish one.
  - `r.jina.ai/https://www.marchofdimes.ca/en-ca/programs/am/hvmp` — also succeeded, returned the
    same content as WebFetch (cross-confirms WebFetch's extraction was accurate, not a
    hallucination) — still no Windsor-Essex contact surfaced.
  - Did NOT locate/fetch a March of Dimes "contact us" or "regional offices" page to verify the
    "London or North York office" claim, which originated from the WebSearch AI-summary only —
    flagged explicitly as UNVERIFIED FIRST-PARTY in the candidate row rather than stated as fact.

## Task 7 — Employment Ontario disability-keyed providers

- WebSearch "Employment Ontario Windsor Essex disability employment services provider" —
  surfaced Windsor Essex Employment Group (WEEG) as the disability-specific standout, plus
  Community Living Windsor and a healthline listing URL.
- WebFetch `eriestclairhealthline.ca/listservices.aspx?id=10707&region=WindsorEssex` ("Employment
  Assistance for People with Disabilities," Windsor-Essex filter) — LOADED-OK (200); clean
  6-organization list with full addresses/phones, genuinely disability-category-filtered.
- WEEG (`weeg.ca/about`) — attempted FOUR different ways, ALL FAILED:
  1. WebFetch — `ECONNREFUSED`.
  2. `curl --compressed` (default UA) — HTTP 000, no response, no file written.
  3. `curl --compressed` with an explicit browser User-Agent — HTTP 000 again, no file written.
  4. `r.jina.ai/http://www.weeg.ca/about` (http, not https, per the inner-scheme note) — HTTP 422,
     explicit TimeoutError after 15s trying to reach weeg.ca itself (the proxy's own error
     message confirms the ORIGIN is unreachable, not an r.jina.ai-side problem).
  **weeg.ca is a genuinely blocked/unreachable host across every method tried this session.**
  WEEG's mission statement is known ONLY from the WebSearch AI-summary — flagged as
  UNVERIFIED FIRST-PARTY in the candidate row.

## Task 8 — OESP + local utility per municipality

- WebSearch "EnWin Utilities Ontario Electricity Support Program Windsor" — confirmed EnWin as
  Windsor's distributor + OESP program description + a "Keep the Heat" companion program.
- WebSearch "Essex Powerlines electricity utility Essex County municipalities service area" —
  confirmed Amherstburg/LaSalle/Leamington/Tecumseh via TWO independent-looking pages
  (essexpowerlines.ca and essexpower.ca) agreeing on the same four municipalities.
- WebSearch "Kingsville Essex Lakeshore Pelee Island electricity utility Hydro One service area
  Ontario" — surfaced E.L.K. Energy ("serves Essex, Harrow, Belle River, Comber, Kingsville and
  Cottam") and Hydro One's Windsor-Essex regional-plan pages.
- WebSearch ""E.L.K. Energy" service area Essex Kingsville Harrow Cottam Belle River Comber" —
  cross-confirmed the same six-place list, plus the ENWIN Group acquisition claim (late 2025 —
  NOT independently verified first-party, flagged).
- curl `elkenergy.com/about-us/about-us` — LOADED-OK (200); full first-party text confirms
  "Belle River, Comber, Cottam, Essex, Harrow and Kingsville," wholly owned by the Corporation
  of the Town of Essex. **Strongest single source in this whole task.**
- WebSearch "Pelee Island electricity utility provider Hydro One township" — confirmed via a CBC
  News article on a 2019 multi-week outage that Hydro One serves ~500 Pelee Island residents via
  submarine cable from Leamington.
- curl `lakeshore.ca/en/living-here/utilities.aspx` — **404 Not Found** (wrong path guessed).
  curl `lakeshore.ca` homepage — LOADED-OK (200, 92KB) but only a single generic "Utilities"
  nav-menu label found, zero substantive content on the utility provider — did NOT resolve which
  utility serves the REST of Lakeshore township (outside Belle River/Comber, which E.L.K. Energy
  confirms). **Logged as a genuine unresolved gap, not guessed as Hydro One by default.**

## Task 9 — ODSP income-support local office

- WebSearch "ODSP office Windsor Ontario Disability Support Program location address" — FOUR
  independent secondary-source listings (eriestclairhealthline.ca, 211north.ca, canpages.ca,
  yellowpages.ca) converged on the same address/phone: 270 Erie St E, Windsor, ON N9A 7E3;
  519-254-1651 / 1-800-387-7327. Convergence across four independent listing sources is a
  reasonably strong signal, but NONE is the ministry's own page
  (`officelocator.mcss.gov.on.ca` was surfaced but not itself queried/fetched this pass) —
  flagged as medium confidence, follow-up recommended, not claimed as first-party-verified.

## Hosts blocked / workarounds

- **marchofdimes.ca** — Incapsula bot-wall blocks raw curl (200 status but a challenge-iframe
  body, no real content). WORKAROUND: WebFetch's own renderer got past it; r.jina.ai also got
  past it and returned matching content (cross-confirms WebFetch wasn't hallucinating).
- **weeg.ca** — unreachable by EVERY method tried (WebFetch ECONNREFUSED, curl HTTP 000 twice,
  r.jina.ai 15s TimeoutError reaching the origin). NO successful workaround found this session.
  Genuinely could not verify WEEG first-party; relied on WebSearch AI-summary only, flagged as
  such throughout.
- **windsorregionalhospital.org** — wrong domain, does not resolve (HTTP 000). Correct domain
  `wrh.on.ca` does resolve (200) but the specific rehab/ADP content wasn't found on the page
  fetched — did not drill into site navigation further given budget.
- **citywindsor.ca** (the CHPI/homelessness page specifically) — JS-only via raw curl (script
  boilerplate only); WebFetch's renderer succeeded. A SEPARATE citywindsor.ca URL attempt
  (for an Ontario-Renovates-specific accessibility CIP page) hit `ECONNREFUSED` outright — not
  retried within budget.
- **lakeshore.ca** — reachable (200 for the homepage) but the specific utilities subpage guessed
  at 404'd, and the homepage itself carried no substantive utility-provider content — genuine
  content gap, not a blocking issue.

## Self-imposed caps / truncations

- Did not attempt a fifth workaround for weeg.ca (e.g. Google cache, Wayback Machine) — judged
  the marginal value low relative to remaining task budget; flagged the gap honestly instead.
- Did not independently WebFetch the citywindsor.ca Ontario Renovates program page itself
  (relied on WebSearch AI-summary for that candidate) — flagged as PROVINCIAL-PATTERN /
  not-Windsor-confirmed in the candidate row rather than overclaiming.
- Did not query the MCCSS office locator tool directly for ODSP — relied on 4-source secondary
  convergence instead; flagged as medium confidence.
- Did not resolve the rest-of-Lakeshore-township OESP utility question — flagged as an open
  question rather than defaulting to "probably Hydro One" as if confirmed.
- **"I ran out of search" is TRUE for the second half of this task**: partway through Task 6/
  approaching Task 9, a WebSearch call was REJECTED with "this session has used its web search
  budget (200 of 200 WebSearch calls)." This is a SESSION-WIDE cap (shared with sibling
  subagents running in parallel in the same lead session — `subagent_a_*.md` files were already
  present in this scratch directory before I started, confirming a parallel sibling agent was
  also consuming the same budget). Two planned WebSearch calls (rest-of-Lakeshore utility; City
  of Windsor CHPI apply/intake specifics) were never issued as a result. All subsequent research
  for the remaining tasks used WebFetch/curl/r.jina.ai only.

## Running totals (approximate, counted from this transcript)

- WebSearch calls ISSUED: ~18 (16 succeeded and returned results; 2 were rejected outright by
  the session-wide 200-call budget cap, not counted toward "succeeded").
- WebFetch calls: ~9 (7 returned useful first-party content; 2 failed at the transport level —
  marchofdimes.ca's FIRST WebFetch attempt actually succeeded, it was the raw curl that failed;
  weeg.ca's WebFetch failed with ECONNREFUSED; a citywindsor.ca accessibility-CIP WebFetch also
  ECONNREFUSED).
- curl/Bash calls: ~24 (CKAN API + 13-file CSV download/parse/verify pipeline for Task 1;
  several direct page fetches and text-extraction passes for Tasks 4/6/7/8/9).
- r.jina.ai proxy calls: 2 (1 succeeded for marchofdimes.ca HVMP, 1 timed out for weeg.ca).
- ToolSearch: 1 (loaded WebFetch + WebSearch schemas at session start).
- Write: 2 (this hunt file, the candidate-rows file), each re-saved as research progressed.
- Total tool invocations this session: approximately 55-60.

---

# Merge pass (lead, claude-sonnet-5) — final

Read both sub-agent findings + hunt files in full (not skimmed) before folding anything into
`04_provlocal.md`. Per the coordinator's instruction, **no WebSearch was spent on this merge
pass** (the tree's shared budget was already exhausted, confirmed independently by all three
agents). Verification during the merge was limited to: (1) cross-checking each sub-agent's
claims against ITS OWN cited URLs/quotes for internal consistency, (2) noting where the two
sub-agents or the lead independently corroborated the same fact from different sources/pages
(DSO Windsor office: 3 independent paths; `loc_cscn` catchment gap: 2 independent paths; DSO
funded-agency list: 4 of 8 names cross-confirmed against my own independently-discovered orgs;
ODSP office address: 2 independent paths converging on 270 Erie St E), and (3) flagging every
claim either sub-agent itself marked unverified/low-confidence as such in the merged file,
rather than silently upgrading it.

No new candidates were invented during the merge — every `### <Name>` heading added in this
pass traces to a specific sub-agent finding, quoted or closely paraphrased from their files.
Two candidates were deliberately NOT given their own new rows because they duplicate an entity
already carried elsewhere in `04_provlocal.md` under my own earlier research: A.L.S.O. and the
Windsor-Essex Brokerage domain question were merged/cross-referenced rather than duplicated.

Ran the extractor dry-run again after the full merge (see the final orchestrator report for the
result) to confirm every new heading parses.
