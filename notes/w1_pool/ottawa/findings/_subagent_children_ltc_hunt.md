# Ottawa — Children's Services + LTC/Community Support — hunt record

Read 2026-08-21. Sub-agent scope: Silo A (child-care fee subsidy, Special Needs Resourcing,
Infant and Child Development Program / preschool speech-language pathology) + Silo B
(municipal LTC homes as City operator, City-funded community support services).

Sub-agents spawned: **ZERO** — this brief forbids spawning; everything below is first-hand.

## Grep baselines (run before writing anything up as new)

- `grep -i "special needs resourc" data/programs.csv data/local_resources.csv` → hit only the
  existing `prog_special_needs_resourcing` shared row (Hamilton/Toronto/Peel/Halton/York notes).
  No Ottawa note yet.
- `grep -i "child.*care.*fee.*subsid\|fee subsidy"` → hit `prog_child_care_fee_subsidy` (base
  provincial row) and `prog_york_child_care_fee_subsidy` (a York-specific row — different
  pattern than the shared-row-with-notes approach used for SNR; noted for the lead in case
  Ottawa should get its own row instead of a note, matching York's precedent).
- `grep -i "infant and child development\|preschool speech"` → hit only `prog_icdp` (base row).
  No Ottawa note yet, no `prog_preschool_speech_language` row at all — flagged in the findings
  file as a possible gap (First Words may need a NEW program row, not a depth-note).
- `grep -i "andrew fleck\|children's inclusion support\|\bciss\b"` → hit ONLY three York Region
  rows (`prog_york_housing_social_work`, `prog_york_community_housing_fsw`, `prog_york_ciss`)
  that share the acronym "CISS" for an UNRELATED seniors' program (Client Intervention and
  Support Services, York, 60+). No Andrew Fleck, no Ottawa CISS. Confirmed new — see the
  findings file for the name-collision warning.
- `grep -i "carleton lodge\|peter d\. clark\|garry j\. armstrong\|centre d.accueil champlain\|western ottawa community resource\|eastern ottawa resource centre"` →
  NOTHING. All new for Ottawa (WOCRC/EORC were named only inside Phase A's Snow Go table, not
  as standalone resource rows).
- `grep -i "first words\|pinecrest-queensway\|pqchc"` → NOTHING. New for Ottawa.

## Sources and queries, including empties

### Silo A — child care fee subsidy
- WebSearch "Ottawa Ontario child care fee subsidy ottawa.ca site:ottawa.ca" → surfaced the
  exact ottawa.ca sub-page set (About, eligibility calculator, apply, contact-us).
- Direct probe `https://r.jina.ai/https://ottawa.ca/en/family-and-social-services/childrens-services/child-care/child-care-fee-subsidy`
  → **404** (real Ottawa 404 page). Guessed URL was wrong; the real path is
  `.../childrens-services/child-care-fee-subsidy/...` (no `/child-care/` segment) — corrected
  after the WebSearch.
- Loaded via r.jina.ai, all 200: `get-help-your-child-care-costs` (About, 10,912 b),
  `child-care-fee-subsidy/check-your-eligibility-child-care-fee-subsidy` (12,352 b),
  `child-care-fee-subsidy/apply-child-care-fee-subsidy` (6,117/6,070 b — fetched twice, byte
  count varied slightly between fetches, likely a live-content timestamp difference, not a
  problem), `apply-child-care` (11,763 b — the general child-care application page, which
  carries the "Children with special needs" application-step text distinct from the
  fee-subsidy medical-form door).
- `child-care-fee-subsidy/contact-us` was NOT independently re-loaded by me; the contact
  number/email came from a WebSearch snippet summary only — flagged medium-confidence in the
  findings file.
- No "reason for care" section existed on the eligibility-calculator page (it's a numeric
  calculator, not an eligibility-category list) — the "Parent/Caregiver or Child is a person
  with a special or social need" quote came from the separate `apply-child-care-fee-subsidy`
  documents-checklist page instead.

### Silo A — Special Needs Resourcing / CISS
- WebSearch "Ottawa Ontario resource consultant inclusion licensed child care special needs
  agency City of Ottawa" → surfaced BOTH the City's provider-facing page and Andrew Fleck's
  own CISS page in one query.
- WebSearch "Ottawa Andrew Fleck OR Crossroads Children special needs resourcing child care
  Ottawa" → corroborated the agency and surfaced the named intake coordinator (Ginette Bédard)
  and phone/email from a search-snippet summary, later independently confirmed by loading the
  page directly and decoding the HTML-entity-obfuscated emails myself.
- Loaded directly (curl, no block encountered — afchildrensservices.ca does not bot-block):
  `https://www.afchildrensservices.ca/childrens-inclusion-support-services/` (200, 127,506 b
  raw HTML). Extracted body text with a small Python regex-strip script (removed
  script/style/tags) rather than r.jina.ai, since the raw curl succeeded cleanly.
- Loaded via r.jina.ai: the City's provider-facing page
  (`child-care-service-providers/inclusion-support-children-special-needs`, 200, 2,677 b — a
  surprisingly SHORT page, mostly a funding-source paragraph, not the fuller family-facing
  content) and the City's family-facing page
  (`special-needs-child-care/inclusion-support-children-special-needs`, 200, 5,266 b — this is
  the one that actually names CISS, the Inclusion Pedagogist Program, and CHEO as the three
  partners).
- Also loaded `special-needs-child-care` (About, 200, 9,812 b) and
  `special-needs-child-care/resources-families-children-special-needs` (200, 9,839 b — this
  one covers CAMPS, not CISS; noted no CISS/Fleck mention here, which is fine, it's scoped to
  recreation resources not inclusion-support delivery).

### Silo A — ICDP / First Words
- WebSearch "Ottawa Ontario Infant and Child Development Program OR preschool speech and
  language CHEO" → surfaced firstwords.ca, cheo.on.ca/first-words-program, 211north.ca (ICDP
  record), pqchc.com/services/first-words, and ontario.ca's own PSL program page, in one query.
- Loaded directly (curl, all 200, no blocks): `firstwords.ca/communication-checkup` (44,423 b),
  `cheo.on.ca/en/clinics-services-programs/first-words-program.aspx` (40,978 b — this is a big
  page; most of the extracted text was the CHEO site's global A-Z clinic nav menu, and the
  actual First Words content (lead-agency naming, referral route) sits near the END of the
  page after the developmental-milestone content — had to search past the ~8,000-char mark to
  find it, a pattern the brief warned about (content buried past an obvious front section)),
  `firstwords.ca/` (109,346 b — the home page, which is where the "0 to school eligibility"
  age-cap language and the two SISTER programs — Infant Hearing Program, Blind-Low Vision
  Early Intervention Program — were found; these two are NOT part of my assigned scope but
  worth flagging to the lead as possible future finds, same operator), `pqchc.com/services/
  first-words` (229,317 b — a large PQCHC page; the First Words FAQ content was found by
  searching for the third occurrence of the string "First Words" in the extracted text, since
  the first two hits were nav-menu repeats).
- WebSearch "Infant and Child Development Program Ottawa Champlain agency delivering referral"
  → surfaced the OAICD provincial directory and a WebSearch-summarized CHEO Access Team
  mailing address (395 Smyth Road) that I did NOT independently verify on a CHEO first-party
  page — flagged medium-confidence in the findings file.
- Loaded directly: `oaicd.ca/infant-child-development-program` (200, 24,311 b) — confirmed the
  exact Ottawa agency name in the province-wide directory: "CHEO Infant and Child Development
  Service / Service de Développement Ottawa."
- **I did NOT locate a CHEO-first-party page specifically for ICDP** (as distinct from the
  general CTC page already captured in Phase A). This is a genuine gap, not a verified
  absence — I did not do an own-site sweep of cheo.on.ca's sitemap for an ICDP-specific URL;
  I relied on the OAICD directory + Phase A's Champlain Healthline record instead, given time
  budget. Flagged for Phase B / the lead.

### Silo B — municipal LTC homes
- WebSearch "City of Ottawa municipal long-term care homes Peter D. Clark Garry J. Armstrong
  Centre d'accueil Champlain" → surfaced the City's own "Care and services" page directly,
  plus an ArcGIS map-layer service (`maps.ottawa.ca/arcgis/rest/services/
  CommunitySocialServices/MapServer/10` and `/11`) that I did NOT query — a potential future
  source for exact home addresses/geolocation if needed, noted but not pursued (out of budget
  for this pass).
- Loaded via r.jina.ai: `long-term-care/care-and-services` (200, 6,726 b — bed counts,
  services, food, activities, the Adult Day Program paragraph, all quoted in the findings
  file) and `long-term-care/city-operated-homes/centre-daccueil-champlain` (200, 17,963 b —
  loaded but not deeply mined beyond confirming the francophone designation, since
  `care-and-services` already carried the aggregate bed-count table).
- Direct probe of the bare LTC section root, `long-term-care` (no sub-path) via r.jina.ai →
  **200 status but a "Pardon Our Interruption" bot-check interstitial, 554 bytes** — a
  blocked-200 variant not previously catalogued for r.jina.ai itself (the brief documents this
  shape for direct ottawa.ca curls via Incapsula; here it recurred one layer up, through
  r.jina.ai, on the bare section-root URL specifically — the same-domain SUB-pages loaded
  fine). Worked around by going straight to the known sub-page instead of the root.
- WebSearch for room-rate/subsidy figures → returned a synthesized WebSearch summary citing
  benefitswayfinder.org and an ontario.ca page; **I did not independently load either source**
  — the $1,731.62/$2,066.21/$2,438.81 rate figures and the $27,338 threshold are
  WebSearch-snippet-sourced only, flagged medium-confidence, and are PROVINCIAL rate figures
  applicable to every Ontario LTC home (not an Ottawa-specific fact) — lower priority to
  verify since they don't change with the geography.
- `about-long-term-care-apply` URL surfaced by WebSearch but **not independently loaded** —
  flagged as a gap for the verifier.

### Silo B — City-funded community support services
- WebSearch "Ottawa Ontario City-funded community support services adult day program
  homemaking meals on wheels Community Funding Framework disability" → surfaced WOCRC/EORC
  program pages, the City's Older Adult Plan funding-information page, and Council on Aging of
  Ottawa — no direct hit on a City page enumerating disability-specific CSS funding recipients.
- WebSearch "City of Ottawa Community Funding Framework disability community support services
  grant recipients" → surfaced the CFF Overview page (which names "People with disabilities"
  as a priority group — the load-bearing finding) plus several financial-report / annual-
  report PDF links that I did NOT open (see below).
- WebSearch "City of Ottawa Sustainability Fund community support services agencies funded
  list disability" → came back with a synthesized non-answer ("the search results do not
  contain a specific list") — **this is a genuine dead end, not a tooling failure**: I did not
  find a City page that enumerates CSS grant recipients by name and amount in an easily
  searchable form. The 2024/2025 "Community and Social" financial reports
  (`documents.ottawa.ca/.../cf_annual_report_2024_en_0.pdf` and similar) likely contain this
  list but were judged out of budget to open and parse for this pass — **flagged explicitly as
  an unexhausted lead**, not a verified absence of City CSS funding for disability programs.
- Loaded via r.jina.ai: `community-funding/overview` (200, 4,623 b — the priority-groups list
  quote) and `older-adult-plan-funding/funding-information` (200, 10,798 b — confirmed
  seniors-only scope, out of population per the brief).
- Direct probe of the bare `community-and-social-support-funding` parent page → **200 status,
  199-byte body, r.jina.ai flagged "This page contains iframe that are currently hidden,
  consider enabling iframe processing"** — a FOURTH distinct blocked-200 variant encountered
  this pass (bot-check interstitial on the LTC root; iframe-hidden-content near-empty body
  here). Would need an actual browser render (Chrome MCP) to see the real content; judged not
  worth the tool-call cost given the sub-pages already answered the load-bearing question.
- Loaded directly (curl, no blocks): `wocrc.ca/programs/seniors-and-adults-with-a-physical-
  disability/` (200, 31,702 b — the HSP/Ontario-Health funding disclosure, the full CSS
  program list), `wocrc.ca/program/adult-day-program/` (200, 28,512 b — the OHA-referral +
  dementia-diagnosis gate), `wocrc.ca/program/meals-on-wheels/` (200, 29,052 b).
- EORC's own site (`eorc-creo.ca`) was surfaced by WebSearch but **not independently loaded** —
  I judged the WOCRC evidence sufficient to establish the OHA-vs-City funding pattern and did
  not spend budget confirming it repeats identically at EORC. This is a gap: I am generalizing
  from ONE of the nine Snow Go agencies to the network. Flagged for the verifier.

## Verified absence

**Grain:** "A City-funded (as opposed to Ontario-Health-atHome-funded) adult day program,
homemaking service, or medical-transportation service, branded as such, delivered by a
community agency under the Community Funding Framework, beyond Snow Go/Snow Go Assist and
Ottawa Hand in Hand (both already captured in Phase A)."
**Method:** Own-site read of WOCRC's full "Seniors and Adults with a Physical Disability"
program page (the most likely candidate agency, one of the nine Snow Go network agencies) plus
two WebSearch queries targeting the City's own funding-recipient disclosures.
**Source:** wocrc.ca (own site, read in full) + City of Ottawa CFF overview page (own site,
read in full) + two WebSearch queries that returned no City-published recipient list.
**Result:** NOT FOUND at this grain, but **NOT asserted as a settled absence** — the 2024/2025
Community Funding annual-report PDFs were not opened, and EORC's own site was not
independently checked. This is a "ran out of budget before converging" gap, explicitly
distinguished from a verified absence per the brief's own standard.

## Blocked URLs and how I got round them (or didn't)

| URL | what happened | resolution |
|---|---|---|
| `ottawa.ca/.../child-care/child-care-fee-subsidy` (guessed path) | 404 (real page) | WebSearch found the correct path (no `/child-care/` segment) |
| `r.jina.ai/https://ottawa.ca/.../long-term-care` (bare section root) | 200 but a "Pardon Our Interruption" bot-check interstitial, 554 b | Went to the known sub-page (`/care-and-services`) instead, which loaded cleanly |
| `r.jina.ai/https://ottawa.ca/.../community-and-social-support-funding` (bare parent) | 200 but 199-byte body, r.jina.ai reported hidden iframe content | Not resolved — would need a Chrome MCP browser render; judged not worth the cost since sub-pages answered the load-bearing question |

## Tool calls + timing

- **Approximate tool calls: ~38** — 6 WebSearch, ~24 Bash (curl fetches + Python text-
  extraction one-liners + grep baselines), ~6 file writes/appends (early-write discipline per
  the brief), 2 Read (the two required briefing files).
- **I did NOT run out of WebSearch.** 6 queries used out of the shared ~200-call ceiling.
  Direct URL probing and WebSearch-then-load carried nearly all of it.
- Ran roughly continuously across the two silos; no sub-agents spawned (forbidden by this
  brief); no host interruption encountered.

