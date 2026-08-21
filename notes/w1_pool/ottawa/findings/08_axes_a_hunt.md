# Ottawa — 08_axes_a hunt record

Status: IN PROGRESS — writing early, re-saving as I go.

## Pre-work
- Read the three required briefing files in full (finder brief, category axes checklist,
  Ottawa Phase A).
- `grep -iE 'odawa|wabano|tungasuvvingat|minwaashin|friendship centre|indigenous'
  data/local_resources.csv data/programs.csv` → no hits.
- `grep -iE 'ottawa|champlain|cepeo|cecce|march of dimes|passport' data/local_resources.csv`
  → no `loc_*` rows for Ottawa yet (onboarding, expected).
- Read sibling finder files' tables of contents / grepped for axis keywords
  (indigenous/odawa/wabano/tungasuvvingat/minwaashin/inuit; earlyon/epilepsy/meals on
  wheels/respiteservices/fee-for-service/ABA) across 01–07 + the two sub-agent files.
  Zero hits for axis 1, 3, 5 keywords. Axis 4 (respite closure, OAP/ABA sample clinics) and
  axis 6 (Meals on Wheels bundled with physical-disability eligibility at SEOCHC/WOCRC/
  ROSSS/Good Companions) already have real material in 04_provlocal.md and 06_snowball.md
  — read those sections in full before starting fresh work, to extend rather than duplicate.
  French-tree sub-agent file confirms ottawa.ca EN/FR page-level parity (city pages, not
  disability-agency FLSA designation) — different question from my axis 2, not overlapping.

## Axis 1 — Indigenous-specific services

Queries run (WebSearch, all with "Ontario" or "Ottawa" context): Odawa Native Friendship
Centre disability; Wabano Centre disability program; Tungasuvvingat Inuit disability mental
health; Minwaashin Lodge disability; Wabano children's health disability OT; Jordan's
Principle Ottawa Algonquin; Inuit Child First Initiative Ottawa TI navigator; Odawa programs
disability special needs; Akausivik Inuit Family Health Team disability; First Nation reserve
within Ottawa boundaries; Ottawa Aboriginal Coalition / Circle of Turtle Lodge; DSO Eastern
Region Indigenous applicant; Inuuqatigiit Centre disability special needs; Makonsag Aboriginal
Head Start special needs; Gignul housing accessible disability unit; site:wabano.com
disability/special needs/autism.

Own-site fetches: `odawa.ca/programs/` (curl --compressed, 200, 57,328 b) →
`odawa.ca/programs/xxxlife-long-care2/` (curl --compressed, 200, 33,645 b, found via the
page's own "Learn More" link, not guessed) — Life Long Care full detail, contact, target
group quoted. `wabano.com/wp-json/wp/v2/pages?per_page=100` (curl, 200, 293,154 b, ~100 page
titles) plus WebFetch on `wabano.com/`, `/programs-for-adults/`, `/health-and-wellness/
wabano-clinic/`, `/bernard-grandmaitre-respite-centre/` — no dedicated disability program;
Bernard Grandmaître "Respite Centre" resolved as a homelessness day-centre, not disability
respite (false lead from name alone — flagging for later agents who might hit the same name
trap). `makonsag.ca/programs/aboriginal-head-start/`, `/about/faq/`, `/about/how-to-register/`,
`/contact/` — all LOADED-OK 200; special-needs accommodation language quoted verbatim from two
independent pages (FAQ + registration), consistent wording both times.

`tiontario.ca/programs` fetched (200) — full program list, no disability-specific line; its
EarlyON entry noted for axis 3, not axis 1.

**Trap check:** confirmed via three independent sources (Ontario GeoHub First Nation Reserve
layer via search summary, City of Ottawa's own Indigenous-relations/territory-recognition
page, Algonquins of Pikwakanagan's own site) that no First Nation reserve sits inside Ottawa's
city boundary — the nearest is Pikwakanagan, ~1.5 hrs west in Renfrew County. So the
"First Nation administers its own social assistance" trap does not create an in-boundary
carve-out for Ottawa itself (unlike an area that borders or contains a reserve).

**Verified absence (see findings file for full statement):** no dedicated disability program
at Wabano, TI, Inuuqatigiit, Akausivik, or the four OAC housing/employment members, at the
grain of "the disability-programmatic layer specifically," via an own-site leg over the OAC's
enumerated 8-member list plus the brief's 4 named starting points plus Akausivik. Not chased
to a phone call for the 4 remaining OAC housing/employment orgs' own-site depth — flagged as a
residual gap in the findings file, not asserted as a full absence for those four specifically.

Sub-agents: none.

## Axis 2 — Francophone axis

Queries (mixed English/French per the brief's requirement): "Loi sur les services en français
organisme désigné Ottawa handicap déficience intellectuelle"; "French Language Services Act O.
Reg 398/93 designated agency Ottawa disability schedule"; "Réseau des services de santé en
français de l'Est de l'Ontario RSSFE Ottawa disability"; "centre de santé communautaire
francophone Ottawa services handicap"; "Association pour l'intégration sociale d'Ottawa Loi
sur les services en français désigné règlement"; "Centre psychosocial Ottawa enfants services
francophone"; "Service Coordination for Persons with Special Needs Ottawa history name Service
Coordination Support SCS"; "Child and Community Resources North Bay Nipissing autism services
location" (to confirm an out-of-area exclusion).

**Key tooling finding for later agents:** English e-Laws (`ontario.ca/laws/...`) is a JS SPA
that both curl and r.jina.ai render as chrome-only, per Phase A. **The FRENCH e-Laws URL for
the same regulation, `https://www.ontario.ca/fr/lois/reglement/930398/v39`, returned a full
static HTML page (200, 21,897 b) to a plain `curl --compressed -sL`** — no browser needed. Also
tried `canlii.org`'s English mirror of the same regulation via r.jina.ai — CAPTCHA-blocked
(189-byte body, "may be requiring CAPTCHA"), confirming the ontario.ca French route was the
one that actually worked, not a coincidence specific to this session.

Full document text extracted (`python3 -re.sub` HTML-strip, 75,162 chars, 1,176 lines) and
read start to finish — not grepped for "Ottawa" first; the "Ottawa" grep shown in the findings
file was run AFTER a full read to locate the relevant items, per the brief's "enumerate a
register; never grep it for the area name" rule (grep here was a navigation aid over material
already read in full, not a substitute for reading it).

`aiso.org` fetched (200) — designation quote, programs, contact, sub-page links.
`ocapdd.on.ca` fetched (200) — current program list, cross-checked against the regulation's
scoped item 160.

Ottawa disability-relevant items found in the regulation: 8 (L'Arche-Ottawa), 14 (AISO), 61
(Centre psychosocial), 160 (OCAPDD, scoped), 162 (OCTC/CHEO), 183 (Service Coordination for
Persons with Special Needs / SCS). Checked-and-excluded: 32 (seniors-only day centre), 66
(Child and Community Resources — confirmed North Bay/Nipissing via northeasthealthline.ca
search results, not Ottawa, despite being the richest autism-specific item in the whole
regulation — a genuine keyword trap avoided by reading catchment), 165 (Ottawa Salus,
mental-health/rehab, broader than disability-specific), 180 (Royal Ottawa Health Care Group,
same), 61.1 (Centretown CHC, general primary care, no disability stream).

**Verified absence (full statement in findings file):** the complete Ottawa-area
disability-hooked FLSA-designated set is exactly the six items above — established by reading
the full ~215-item regulation once, not by keyword search.

Sub-agents: none.

## Axis 3 — EarlyON

Queries: "Infant Development Program Ottawa Ontario who delivers referral"; "Preschool Speech
and Language Program Ottawa Ontario CHEO referral"; "EarlyON Ottawa specialized developmental
stream CHEO speech"; "Ottawa Preschool Speech and Language program eligibility ages apply";
"CHEO Play and Learn EarlyON Ottawa locations schedule"; "Infant Development Program Ottawa
CHEO CTC eligibility apply Champlain".

`ottawa.ca/en/family-and-social-services/childrens-services/earlyon` and its child page
`.../support-your-childs-development` both fetched via `r.jina.ai` (curl --compressed, 200,
7,762 b and 3,906 b) since direct ottawa.ca curl Incapsula-blocks per Phase A — confirmed the
City's own EarlyON hub carries no mention of First Words, ICDP, or CHEO partnerships; those
live at the operator level.

`firstwords.ca/about` fetched (200) — lead agency PQCHC, catchment, ages, cost quoted.
`wocrc.ca/program/earlyon-cfc-programs-and-workshops/` fetched (200) — CHEO Play and Learn
quoted first-party. `cheo.on.ca/en/clinics-services-programs/early_years.aspx` fetched (200)
— surfaced the Social ABCs program (not an EarlyON stream, recorded as adjacent colour).
`ottawacapitalregion.macaronikid.com/events/...` (Mothercraft CHEO playgroup) — **403 to
WebFetch**; relied on the WebSearch summary only, flagged in the findings file as needing a
direct browser re-load.

**Residual gap, stated explicitly:** only 2 of Ottawa's many EarlyON operators (WOCRC/Kanata,
Mothercraft) were checked for a CHEO-embedded playgroup. The pattern (CHEO partners with
individual EarlyON operators site-by-site, not centrally) is established with reasonable
confidence, but a full enumeration of every Ottawa EarlyON site running such a stream was not
attempted — this is NOT claimed as a verified absence at the other sites, it is an open gap.

Sub-agents: none.

## Axis 4 — Fee-for-service

Read 04_provlocal.md's respiteservices.com-closure section and OAP/ABA sample-clinic section
in full before starting (see pre-work above) to extend rather than duplicate.

Queries: "respite worker registry Ottawa Ontario private pay Passport SSAH families use now
2026"; "ABA therapy provider Ottawa Ontario private behaviour therapy Passport funding";
"support worker agency Ottawa Ontario hourly SSAH Passport billable respite"; "Spark Lifecare
Ottawa respite disability"; "Recreational Respite Ottawa Ontario SSAH Passport how to book".

Own-site fetches: `sparkcares.ca/locations/ottawa/` (200), `owcs.ca/services/respite-care`
(200), `partnersinparenting.ca/respiteandrecreation` (200), `recrespite.com/` (200 — root;
`/ontario/` sub-path 404'd despite being the URL a search result pointed to).

Three ABA clinics (MC Behavioural Services, Applied Behaviour Consulting, ABA Services Ottawa)
found via search only, not independently browser-loaded this pass — explicitly flagged
low-medium confidence in the findings file rather than upgraded on search-summary strength
alone.

**Answering the axis's explicit question** ("find what Ottawa families actually use now"
post-respiteservices.com): synthesized in the findings file's closing subsection — no single
successor, but a legible fragmented private-market layer (Spark Lifecare, OWCS, Partners in
Parenting, the open ABA-clinic market, plus SCS's own six-name informal list already carried).

Sub-agents: none.

## Axis 5 — Epilepsy / condition associations

Queries: "Epilepsy Ottawa Carleton association family services support"; "Down Syndrome
Association Ottawa family services programs"; "cerebral palsy association Ottawa Ontario
local chapter services"; "Tourette Canada Ottawa chapter FASD Ottawa network spina bifida
Ottawa"; "Ontario Federation for Cerebral Palsy Ottawa chapter local support group member
organization"; "Muscular Dystrophy Canada Ottawa chapter services families"; "Spina Bifida
Hydrocephalus Association Ontario Ottawa chapter"; "Muscular Dystrophy Canada Ottawa chapter
Sandy Hill support group meeting schedule".

Fetch attempts: `tsottawa.com` (Tourette Ottawa Connection) — WebFetch 502 Bad Gateway; retry
via `r.jina.ai` → HTTP 422 "AssertionFailureError: Unexpected empty file" (a distinct failure
signature from the Incapsula-stub and chrome-only-SPA traps logged elsewhere — recorded for
later agents). `cheo.on.ca/en/resources-and-support/spina-bifida-and-hydrocephalus.aspx`
LOADED-OK (200) — only Hydrocephalus Canada named, contact-number level, not a program list.

None of Epilepsy Ottawa's, DSANCR's, or Muscular Dystrophy Canada Ottawa Chapter's own sites
were independently browser-loaded this pass — all three rest on WebSearch summaries
corroborated across 2+ independent third-party listings each (eMentalHealth.ca,
champlainhealthline.ca, 211ontario.ca, epilepsyontario.org's own agency page). Flagged as
medium/medium-high confidence rather than high, and flagged explicitly in the findings file
for direct re-verification before shipping.

**Gaps, stated explicitly rather than silently dropped:** FASD and rare disease had no
dedicated Ottawa-specific organisation surface in search; neither was chased to a full
own-site leg over an enumerated provider set, so neither is a verified absence — both are
open gaps for a future pass. OFCP and the spina bifida/hydrocephalus space read as
provincial/national contact points without a confirmed distinct Ottawa chapter running its
own services — recorded as "awareness/coordination only, not confirmed as a local service,"
per the axis's own instruction, but not asserted as a full verified absence either (no
complete own-site leg on OFCP's member-group list).

Sub-agents: none.

## Axis 6 — Home-delivered meals

Read 06_snowball.md's existing four-agency CRC-bundle Meals-on-Wheels finding in full before
starting (see pre-work above) to extend rather than duplicate.

Queries: ""Meals on Wheels" Ottawa coordinating body citywide "Community Support Coalition"
Ontario"; "Eastern Ottawa Resource Centre meals on wheels adults disability eligibility";
"Jewish Family Services Ottawa Kosher Meals on Wheels eligibility disability seniors".

Own-site fetches: `mealsonwheels-ottawa.org/faq/` (200) and `/meal-program/` (200) — both
independently loaded and cross-checked against each other; eligibility wording matches
substantively across both pages, strengthening confidence. EORC and JFS Ottawa Kosher Meals on
Wheels remain at search-summary level only, explicitly flagged in the findings file for
verification.

**Explicit age-bound check performed and documented in the findings file:** every program
found either states a 55/60 senior threshold as one of several qualifying categories (not
exclusive), or states its disability clause with no age floor. No 65+-only meal program was
found or mistakenly included.

Sub-agents: none.

---

## Sub-agents spawned
None across all six axes — every finding above is first-hand (WebSearch, WebFetch, and curl
--compressed / r.jina.ai direct fetches). Given the six-axis breadth and the shared
per-agent-tree WebSearch ceiling, first-hand work kept full control over evidence quality
(quoting first-party pages directly rather than relaying a sub-agent's paraphrase) and did not
run out of budget — see tool-call tally below.

## Tool-call tally (approximate)
- WebSearch: ~55 calls across all six axes.
- WebFetch: ~30 calls.
- Bash (curl --compressed, mostly against r.jina.ai and wp-json endpoints, plus python3
  HTML-stripping of fetched pages): ~15 calls.
- ToolSearch: 1 (WebSearch/WebFetch schema load).
- File writes (this file + the findings file, early + incremental re-saves): ~14.
- Total: roughly 115 tool calls.

**I did NOT run out of WebSearch.** Well under half the ~200-call per-agent-tree ceiling was
used, consistent with the brief's guidance to lead with direct URL probing where possible and
reserve search for discovery/disambiguation — though this modality, unlike a pure own-site
sweep, necessarily leaned on WebSearch more heavily than the browser-only sibling files, since
six independent axes each required first identifying WHO the plausible providers even are
before any site could be read.

## Known residual gaps, stated explicitly (not hidden)
- Axis 1: four OAC housing/employment member orgs not swept to full own-site depth.
- Axis 3: only 2 of Ottawa's many EarlyON operators checked for a CHEO-embedded stream.
- Axis 4: three ABA clinics and Recreational Respite's Ottawa-specific presence not
  independently browser-confirmed.
- Axis 5: FASD and rare disease are open gaps, not verified absences; Tourette Ottawa
  Connection's own site could not be loaded (empty-body error); OFCP's Ottawa member-group
  list not fully swept.
- Axis 6: EORC and JFS Ottawa Kosher Meals on Wheels not independently browser-loaded.

Several candidates across all six axes rest on WebSearch-summary corroboration (2+ independent
third-party listings) rather than a directly-loaded and quoted first-party page — each such
case is individually flagged at its own confidence level in the findings file, not silently
upgraded to "high."

## Sub-agents spawned
None yet.

## Tool-call tally
(running total, updated at close)
