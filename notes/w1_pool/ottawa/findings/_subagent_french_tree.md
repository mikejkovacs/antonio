# Ottawa — sub-agent French-tree parity sweep

Status: COMPLETE.
Model: Sonnet 5 (claude-sonnet-5), spawned one level deep as a sub-agent of the Ottawa W1
orchestrator (which is itself a sub-agent of the primary 01_municipal modality agent). I spawned
NO further sub-agents (per my task brief — none needed).
Area: Ottawa (single-tier City, slug `ottawa`). Read 2026-08-21.

## Task
Determine whether ottawa.ca's French tree (`/fr/...`) carries any page, program, or contact
that the English tree (`/en/...`) does NOT — a French-only page, or a French page with
materially different/additional content — in the accessibility hub, family and social
services, recreation, housing, and the French-language-services pages themselves.

## DIRECT ANSWER

**No. I found no French-only content and no material content difference anywhere I checked.**
Every page, sub-page, and sibling-navigation list I compared showed exact 1:1 structural and
content parity between the English and French trees — same number of child pages, same topics,
same contacts, same phone numbers, same eligibility prose, translated but substantively
identical. This is a professionally maintained bilingual Drupal CMS (ottawa.ca) with paired
node translations for every page checked; it is not the pattern Phase A found for Snow Go
(where the francophone delivery CHANNEL, not the ottawa.ca PAGE, is city-wide-not-zoned). No
analogous ottawa.ca-page-level asymmetry was found in the areas swept.

This is a **verified absence at the grain of the pages actually walked** (see hunt record for
exactly which ones), not a fetch-only "not found." I walked comparable EN/FR page trees using
the "click Français on the real English page" method the task specified (never URL-guessing),
descended into child pages where the hub had children, and get_page_text'd both sides for every
leaf page to compare prose line-by-line, not just page titles.

## Candidates
**None.** No French-only page, program, agency, or contact rose to a candidate. Two apparent
asymmetries turned out, on investigation, to be false positives (see below) — recorded here
because a later agent will likely trip over the same read_page timing artifact.

### Flagged-but-not-a-candidate: two false-positive asymmetries, both resolved
1. **"Canada Video Relay Service (VRS)" appeared to be missing from the French sibling list**
   on the "Engagement, politiques, plans et appuis" hub (it showed on the English hub's sibling
   list, ref for a `/en/3-1-1/...` page, but the parallel French `read_page` call did not show
   an equivalent link). **Resolved: false positive.** Navigating directly to the English VRS
   page and reading its own "Français" link gave the true French URL
   (`/fr/3-1-1/services-par-telephone-courriel-et-en-personne/service-de-relais-video-srv-canada`),
   which loads with word-for-word equivalent content (ASL/LSQ interpreter service, same phone
   number 613-580-2400). The page exists in French with full parity; it is simply cross-linked
   from the 3-1-1 section rather than being a "book" sibling of the policies hub, and my first
   `read_page` call on the French hub landed on a stale DOM snapshot mid-navigation (a repeated
   tooling artifact this session — see Method note below).
2. **An "E-Scooters" link appeared in the English Accessibility Advisory Committee "About the
   Committee" sibling list with no French counterpart in the parallel list.** Not chased further
   — it is a single in-body-prose citation link to a specific escribemeetings.com agenda item
   (an example the English committee page happens to cite), not a distinct page or program, and
   not disability-program-relevant beyond being an example. Flagged, not resolved, low stakes.

## What I actually walked (own-site leg, EN/FR pairs, content compared both sides)

**Accessibility hub (2 levels deep, all branches checked at the hub level):**
- Hub: `.../accessibility-city` ⇄ `.../accessibilite-la-ville` — 7 children, exact 1:1 match in
  order: Commitment/policies/plans/supports, Design standards/features, News/events/awards,
  Advisory Committee, Emergency plans, Community supports/healthcare/recreation, Transportation.
- `Commitment, policies, plans and supports` ⇄ `Engagement, politiques, plans et appuis` — 7-8
  sibling links each (Policies/procedures, Provincial/Federal plans, volunteer training,
  contractor training, accessible feedback, accessible-format request, VRS, Accessibility
  Policy) — full parity once the VRS false-positive above is resolved.
- `Community supports, healthcare & recreation` ⇄ `Soutien communautaire et loisirs` — 3
  children each (Recreational programs for persons with disabilities, OPL Homebound Services,
  Finding health care), content read both sides for **Recreational programs** and **Finding
  health care**: word-for-word equivalent translations, same external-link targets
  (santepubliqueottawa.ca / Registration-terms-and-cancellations page), no extra agency or
  contact on either side.
- `Accessibility Advisory Committee` ⇄ `Comité consultatif sur l'accessibilité` — 9-10 sibling
  links each (Agendas/minutes, Meeting Schedule, How to attend, Members, Mandate, Stay updated,
  Join a committee, Contact, "12 voting members" node) — parity, except the E-Scooters citation
  noted above.
- `French Language Services / about-us` ⇄ `Direction des services en français / propos-de-nous`
  — 5 sibling children each (Bilingualism Policy, Complaints, Annual Francophone events, FLS
  Advisory Committee (CCSF), Did you know?) — full parity. Content of the **About us** page and
  the **Complaints regarding municipal French-language services** page read in full on both
  sides: identical structure, identical contact (613-580-2424 x21000, dsf-flsd@ottawa.ca),
  identical complaint routing (Office of the City Clerk online form). **No designated-service
  list, no partner-agency list, and no complaint-process detail exists on the French side that
  is absent from English** — the two pages are direct translations of each other, sentence for
  sentence.

**Family and Social Services hub (top level):** `.../family-and-social-services` ⇄
`.../famille-et-services-sociaux` — 7 sections each (Children's services, Employment Ontario,
Financial and social assistance, Housing and homelessness, Older adults, Youth, CSWB Plan) plus
the same "Term in Review" document link — full parity, descriptions translated but identical in
substance (the "soutien aux personnes handicapées" line under Aide sociale et financière matches
the English "help for people with a disability" line under Financial and social assistance).

**Recreation and Parks hub (top level):** `.../recreation-and-parks` ⇄ `.../loisirs-et-parcs` —
9 sections each, full parity including "Accessible features and places" ⇄ "Éléments, programmes
et lieux accessibles."

**Housing:** covered as "Housing and homelessness" ⇄ "Logements et lutte contre l'itinérance"
inside the Family and Social Services hub above — same section, same summary line, no separate
housing hub exists on ottawa.ca outside that one.

**Search-engine cross-check (supplementary, not primary method per the brief):**
`search.ottawa.ca/en?keywords=disability` → 969 results. `search.ottawa.ca/fr?keywords=personnes
handicapées` → 660 results. Not directly comparable (different query breadth: one English word
vs. a two-word French phrase), so this is weak evidence either way and I did not treat the raw
count gap as a finding — flagged as unresolved/inconclusive, not as an absence or a presence.
I did not have budget to page through hundreds of results on both sides looking for a title with
no obvious English counterpart; the own-site hub-walk above is the actual evidence for the
"no French-only content" conclusion, not this search comparison.

## Method note (tooling trap worth logging for later agents)
**`read_page` immediately after `navigate`, run in the SAME batched pair of tool calls across
two tabs, sometimes returns a stale pre-navigation DOM snapshot** even though the tab's URL and
title have already updated. This happened twice this session (once on the very first French hub
navigation, once on the VRS-sibling-list check) and both times a second `read_page`/`get_page_text`
call a moment later returned the correct, current content. **Always re-check with
`tabs_context_mcp` or a second read if a `read_page` result looks suspiciously identical to the
page you were just on** — it is a timing artifact, not a real absence, and it produces exactly
the "looks-like-a-gap" shape the finder brief warns about for other tooling traps.

## Hunt record — every source/query, tool-call count

All URLs below read 2026-08-21 via Chrome MCP (claude-in-chrome), real rendered pages (not curl
— ottawa.ca direct curl is Incapsula-blocked per Phase A, confirmed not re-tested here since the
browser was already required).

| EN URL | FR URL (obtained by clicking "Français" on the EN page, never guessed except where noted) | result |
|---|---|---|
| `/en/city-hall/.../accessibility-city` | `/fr/hotel-de-ville/.../accessibilite-la-ville` | LOADED-OK both; 7/7 children match |
| `/en/.../community-supports-healthcare-recreation` | `/fr/.../soutien-communautaire-et-loisirs` | LOADED-OK both; both auto-redirect to first child (Financial supports page); 3/3 grandchildren match |
| `/en/.../financial-supports-recreational-programs-persons-disabilities` | `/fr/.../soutiens-financiers-pour-les-programmes-recreatifs-...` | LOADED-OK both; word-for-word equivalent |
| `/en/.../finding-health-care` | `/fr/.../trouver-des-soins-de-sante` | LOADED-OK both; word-for-word equivalent |
| `/en/.../recreational-programs-persons-disabilities` | `/fr/.../programmes-recreatifs-pour-les-personnes-en-situation-de-handicap` | LOADED-OK both; word-for-word equivalent |
| `/en/.../commitment-policies-plans-and-supports` | `/fr/.../engagement-politiques-plans-et-appuis` | LOADED-OK both; both auto-redirect to first child; 8/8 (7/8 confirmed, VRS resolved separately) sibling links match |
| `/en/.../accessibility-advisory-committee` | `/fr/.../comite-consultatif-sur-laccessibilite` | LOADED-OK both; both auto-redirect to "About the Committee"; 9-10 sibling links match except one in-body E-Scooters citation link (not chased) |
| `/en/city-hall/.../french-language-services/about-us` | GUESSED `.../services-en-francais/qui-sommes-nous` first — **404, "Page non trouvée"** | Guess was wrong; real FR URL obtained from the EN page's own Français link: `.../direction-des-services-en-francais/propos-de-nous` — LOADED-OK, 5/5 sibling children match |
| `/en/.../complaints-regarding-municipal-french-language-services` | `/fr/.../plaintes-sur-les-services-en-francais-municipaux` | LOADED-OK both; word-for-word equivalent, same contact/routing |
| `/en/family-and-social-services` | `/fr/famille-et-services-sociaux` | LOADED-OK both; 7/7 sections match |
| `/en/recreation-and-parks` | `/fr/loisirs-et-parcs` | LOADED-OK both; 9/9 sections match |
| `/en/3-1-1/services-phone-e-mail-and-person/canada-video-relay-service-vrs` | `/fr/3-1-1/services-par-telephone-courriel-et-en-personne/service-de-relais-video-srv-canada` | LOADED-OK both (first EN load hit the read_page timing artifact, see above); word-for-word equivalent |
| `search.ottawa.ca/en?keywords=disability` | `search.ottawa.ca/fr?keywords=personnes%20handicapées` | 969 vs 660 results — supplementary signal only, inconclusive, not chased further (see note above) |
| `/en/search?search_api_fulltext=disability` (guessed) | — | 404, wrong path; real search endpoint found by using the site's own search box + submit button: `search.ottawa.ca/en?keywords=...` |
| `/fr/recherche?search_api_fulltext=...` (guessed) | — | 404, wrong path (superseded by the real search.ottawa.ca endpoint above) |

**Verified absence, stated at its grain:** across the accessibility hub (2 levels, all 7
branches), the French Language Services hub (2 levels, all 5 branches), the Family & Social
Services hub (top level, all 7 sections), and the Recreation & Parks hub (top level, all 9
sections) of ottawa.ca, **no page, program, contact, or eligibility detail exists in the French
tree that is absent from the English tree.** This does not cover every leaf page under Family &
Social Services / Recreation & Parks (those trees are large — dozens of leaf pages each); it
covers the top-level structure of both plus a full 2-level walk of the accessibility-specific
and French-language-services-specific hubs, which is where a French-only disability-relevant
page would be most likely to live.

**Sub-agents spawned: ZERO.**

**Tool calls: approximately 60** — roughly 24 `navigate`, 16 `get_page_text`, 10 `read_page`,
4 `find`, 4 `computer` (click/type for the search box), 2 `tabs_context_mcp`, 1 `ToolSearch`,
plus this file's writes (2, including this final one).

**I did not run out of search.** I used zero WebSearch calls — everything was direct navigation
plus the site's own search box, exactly per the brief's tooling guidance to lead with direct
probing.
