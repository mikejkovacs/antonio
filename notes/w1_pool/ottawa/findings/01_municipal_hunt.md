# Ottawa — modality 01_municipal — hunt record

Status: COMPLETE.
Primary agent: Sonnet 5 (claude-sonnet-5).

## Plan (per the modality brief)
1. Find the City's own accessibility / "services for people with disabilities" index first.
2. Then the full A–Z / services index, not just disability-framed pages.
3. Never use the City's own disability TAG as a scope filter — read eligibility prose.
4. Check whether the French tree carries pages the English tree does not.

## Known from Phase A (not re-derived, building on it)
- ottawa.ca direct curl → 212-byte Incapsula bot-block stub with a 200-shaped response.
  r.jina.ai passes through cleanly (confirmed again today, though it rate-limited once mid-run
  and cleared on retry).
- octranspo.com 403s both bare curl AND r.jina.ai but serves a browser UA.
- Six trap-2 services already identified: OC Transpo, Para Transpo, 3 fare products, Ottawa
  Hand in Hand, Revenue Services deferrals, Snow Go/Snow Go Assist.
- Open question: whether the OC Transpo Customer Service Centre closure banner is live or
  stale. **SETTLED THIS PASS — see "Open question resolved" below.**

## Method actually used
No literal City "A-Z services index" page was located by URL guess; instead I entered through
(1) the AODA "Accessibility at the City" hub (found by WebSearch, not by guessing a URL) and (2)
WebSearch snippets naming specific programs, which is functionally the "curated list a human
already built" the brief predicts, per instruction #1. Instruction #2 (full A-Z beyond
disability-framed pages) was delegated to sub-agent A. Instruction #4 (French tree) was
delegated to sub-agent B.

## Sources checked — running log (primary agent only; sub-agents log their own)

| URL | method | result |
|---|---|---|
| `ottawa.ca/en/accessibility` | browser | 200 but redirects to a cultural-funding "Accessibility - Information for applicants" page — NOT the AODA hub. Dead end, noted so a later agent doesn't repeat it. |
| WebSearch `ottawa.ca accessibility office services for people with disabilities Ontario` | WebSearch | surfaced the Corporate Accessibility Office (accessibilityoffice@ottawa.ca) and the "Accessibility at the City" hub existence, but not its direct link. |
| WebSearch `site:ottawa.ca "people with disabilities" services` | WebSearch | **the productive query** — surfaced "Specialized programs and services - Inclusive recreation", "Financial supports for older adults" (→ EHSS + water utility deferral), "Home Support Services", confirming instruction #1's prediction that the curated disability page is not reachable by a naive crawl. |
| `ottawa.ca/en/city-hall/creating-equal-inclusive-and-diverse-city/accessibility-city` | browser | 200 LOADED-OK. **This is the real AODA hub.** Six children: Commitment/policies/plans/supports; Accessibility design standards; Accessibility news/events/awards; Accessibility Advisory Committee; Emergency plans for persons with disabilities; Community supports/healthcare/recreation; Transportation. |
| `.../accessibility-city/community-supports-healthcare-recreation` | browser | 200. Children: Recreational programs for persons with disabilities (stub → points to Inclusive Recreation), OPL Homebound Services, Finding health care (→ Ottawa Public Health), Financial supports for recreational programs (stub → points to registration terms page). |
| `.../recreational-programs-persons-disabilities` | browser | 200, thin stub pointing to Inclusive Recreation — not itself a candidate. |
| `.../ottawa-public-librarys-homebound-services` | browser | 200. OPL Homebound: 613-580-2944, Homebound@BiblioOttawaLibrary.ca — not independently deep-dived (OPL is arguably its own body, not core City; noted, not written as a full candidate block, flag for Phase B if OPL should be treated as in-scope). |
| `.../finding-health-care` | browser | 200, thin stub → Ottawa Public Health. Not pursued further (health-system routing, not a City program). |
| `ottawa.ca/en/recreation-and-parks/register-courses-and-camps/inclusive-recreation` | browser | 200, redirects to `.../specialized-programs-and-services`. Full chart read. Children: registration-information, video FAQ, summer-camp-districts (not read), financial-options, staff-roles-and-contact-information. |
| `.../inclusive-recreation/financial-options-inclusive-recreation` | browser | 200. Surfaced **Play Free** (universal, out of scope) alongside Hand in Hand. |
| `.../inclusive-recreation/registration-information-inclusive-recreation` | browser | 200. Two registration routes, forms list. |
| `.../inclusive-recreation/staff-roles-and-contact-information` | browser | 200. District coordinator extensions. |
| `.../inclusive-recreation/summer-camp-districts-inclusive-recreation` | NOT LOADED | named in nav, not opened — low marginal value (logistics, not eligibility). |
| `.../accessibility-city/transportation` | browser | 200. Children: Para Transpo (→ octranspo.com), Transit accessibility (→ octranspo.com), Taxi/Limousine/Private Transportation Companies (not read — licensing regime, not a disability program on its face; flag for Phase B if a wheelchair-accessible-taxi mandate is worth a row). |
| `octranspo.com/en/our-services/accessibility/` | browser | 200. a-card block (CNIB + support person) read directly. |
| `octranspo.com/en/our-services/accessibility/travel-training/` | browser | 200, full page read. |
| `octranspo.com/en/our-services/accessibility/support-persons/` | browser | 200, full page read — the professional-documentation route to the a-card. |
| `octranspo.com/en/fares/reduced-fares/` | browser | 200. **No closure banner visible on this hub page today** (2026-08-21) — lists Seniors, Students, Youth, Pre-teen, Children, "Persons who are blind or partially sighted" (→ a-card), "Persons receiving ODSP benefits" (→ Community pass), Para Transpo customers (→ Access pass), "Eligible persons on a low income" (→ EquiPass). |
| `octranspo.com/en/fares/reduced-fares/community-pass/` | browser | 200, full page re-read. Phone-only application, no CSC visit mentioned. Fares effective Jan 1 2026 confirmed live. |
| `octranspo.com/en/fares/reduced-fares/equipass/` | browser | 200, full page + FAQ list read. 2026 income thresholds table confirmed live. |
| `octranspo.com/en/fares/reduced-fares/access-pass/` | browser | 200, full page read INCLUDING the "Apply in-person" tab content via `find` + `read_page` on that specific ref (the tab needed a targeted read, not just get_page_text, which only grabs the default-visible pane). **This tab is the one place the CSC is referenced today: "Apply by telephone to avoid line ups at the Customer Service Centre. Apply in-person if you need to..."** — phrasing that presupposes the CSC is open (you don't queue at a closed location). |
| `octranspo.com/en/contact-us/` and `#general-info-cs` | browser | 200, full accessibility-tree read (get_page_text alone did not surface the accordion content — had to use `read_page filter:all` to pull the "Rideau OC Transpo Customer Service Centre" hours table). **Hours published: Monday–Saturday 9:30 am – 9:00 pm, Sunday 11:00 am – 6:00 pm.** Also surfaced the Para Transpo application contact = Lifemark Health Group (new finding, not in Phase A). |
| `ottawa.ca/en/city-hall/creating-equal-inclusive-and-diverse-city/accessibility-city/emergency-plans-persons-disabilities` | browser | 200 but **redirects to the Canada VRS page**, not an emergency-preparedness page. The hub's link label does not match its destination — flagged so the next agent doesn't waste a cycle assuming this link goes where it says. |
| `.../accessibility-city/commitment-policies-plans-and-supports/feedback-and-disability-related-service-inquiries` | browser | 200 (redirects to `.../accessible-feedback-and-service-inquiries`) — generic complaints/inquiries wizard, not a program. Out of scope, noted per the brief's one-line rule. |
| `.../accessibility-city/accessibility-advisory-committee` | NOT LOADED | governance/committee page, low yield for a program sweep — deprioritized under time constraints. |
| WebSearch `"Essential Health and Social Supports" ottawa.ca eligibility Ontario` | WebSearch | confirmed EHSS is real, gave the settlement.org/211 corroboration + the ottawa.ca URL. |
| `ottawa.ca/en/family-and-social-services/financial-and-social-assistance/apply-financial-assistance/essential-health-and-social-supports-ehss` | browser | 200. Intro pane read (item list + application-approval rule for OW/ODSP); the Eligibility/Cost panes are JS-driven and did not render new text on the pane-nav clicks I tried within time budget. |
| WebSearch `ottawa.ca "water utility" deferral program disability eligibility Ontario` | WebSearch | confirmed program + surfaced approximate eligibility numbers (not independently re-verified on the live JS eligibility pane — see caveat in the candidate block). |
| `ottawa.ca/en/living-ottawa/water-utility-bills/water-utility-deferral-program` | browser + r.jina.ai | 200 both ways, identical intro text. Tab-click to "Eligibility" did not render new content in two attempts (ref went stale across navigation; time-boxed, not exhausted). |
| `ottawa.ca/en/living-ottawa/taxes/property-tax-mitigation-programs` | r.jina.ai | 200, 2026-08-21. Confirmed Full + **Partial** property tax deferral both exist as siblings, plus "Tax Relief: Unable to pay due to sickness or extreme poverty" and the s.357/358 cancellation/reduction/refund program (not disability-gated on the section list; not pursued further). |
| `ottawa.ca/en/city-hall/city-news/newsroom/property-tax-and-water-utility-bill-deferral-program-expands-eligibility` | r.jina.ai | **404** — the news article a WebSearch result pointed to is gone (likely archived/renamed after a relaunch, per the brief's "404 means moved, not ended" rule; not chased further, low value). |
| WebSearch `ottawa.ca "Home Support Services" light housekeeping older adults disability Ontario` | WebSearch | confirmed program, eligibility language (OW/ODSP + medical need), application route (3-1-1). |
| `ottawa.ca/en/family-and-social-services/older-adults/services-and-supports/home-support-services` | browser | 200, short stub, links out to a fuller apply page I did NOT independently load (`.../financial-and-social-assistance/apply-financial-assistance/home-support-services`) — flagged in the candidate block as needing a Phase B follow-up read. |
| `ottawa.ca/en/family-and-social-services/older-adults/guide-services-and-programs-older-adults/help-around-home` | browser | **404** — real 404 page ("Sorry, the page you are looking for cannot be found"), a WebSearch-suggested URL that doesn't resolve. Not a program absence, just a bad/stale search-index URL. |

## Verified absences
None asserted at high confidence this pass. The Water utility deferral program's exact dollar
thresholds and the Home Support Services program's exact eligibility criteria are **gaps in my
own read**, not verified absences on the City's part — both programs demonstrably exist and
demonstrably have a disability hook; only the fine print is unconfirmed. Flagged in each
candidate block rather than either fabricated or silently dropped.

## Open question resolved: the OC Transpo Customer Service Centre closure banner
Phase A read (2026-08-21, earlier in the day) a banner on the reduced-fares page: "For the
health and safety of our customers and staff, Customer Service Centres are closed until further
notice starting April 8." **I read the reduced-fares hub page and both the Community Pass and
EquiPass and Access Pass sub-pages later the same day and saw NO such banner anywhere.** What I
did find, on the Access Pass page's "Apply in-person" tab specifically: "Apply by telephone to
avoid line ups at the Customer Service Centre. Apply in-person if you need to..." — and on the
octranspo.com Contact Us page, a live hours table for the "Rideau OC Transpo Customer Service
Centre": **Monday–Saturday 9:30 am – 9:00 pm, Sunday 11:00 am – 6:00 pm**, plus the
Support-Persons a-card page's instruction to "Bring photo ID... to the Rideau Centre OC Customer
Service Centre" to get a card issued in person, same day, with no closure caveat.

**Both sides, quoted, per the brief's correction rule:**
- Phase A's source (page not re-identified by exact URL in their log beyond "the reduced-fares
  page"; read 2026-08-21): "Customer Service Centres are closed until further notice starting
  April 8" — no year given.
- My source (`octranspo.com/en/contact-us/#general-info-cs`, read 2026-08-21, same day): a
  published hours table with no closure notice, plus an "Apply in-person" instruction that
  presupposes lineups (i.e., an open, busy location).

**My read: the banner Phase A saw is a stale artefact somewhere in the page (possibly cached,
possibly on a page variant I didn't land on) and the Customer Service Centre is in fact open.**
I could not find the banner myself to confirm it still exists anywhere on the live site, despite
checking the three fare-product pages and the hub page most likely to carry it. This is not a
clean refutation (I did not find Phase A's exact page to check it directly) but it is a same-day,
multiple-page, converging signal that the in-person channel is live. **Recommend Phase B treat
this as resolved in favour of "open" unless a fourth read turns up the banner again.**

## Sub-agents spawned
1. **"Ottawa A-Z services sweep for disability programs"** — Sonnet 5 (claude-sonnet-5),
   general-purpose, one level deep, no further sub-agents permitted. Briefed to cover housing
   registry/RGI/home-modification grants, child care fee subsidy + special needs resourcing,
   employment supports, water/utility relief (cross-check against my own water utility find),
   accessible parking permits, Home Support Services + EHSS (cross-check against my own finds),
   day programs, vulnerable-person/emergency registries, City-delivered respite. Writing to
   `findings/_subagent_az_sweep.md`. **Result: pending — running in background.**
2. **"Ottawa French-tree parity check"** — Sonnet 5 (claude-sonnet-5), general-purpose, one
   level deep, no further sub-agents permitted. Briefed to walk the French AODA-hub tree
   against the English one, per instruction #4, and check the French Language Services pages
   for anything not mirrored. Writing to `findings/_subagent_french_tree.md`.
   **Result: pending — running in background.**

### Sub-agent 2 result: FRENCH TREE — COMPLETE, no French-only content found
Full report in `findings/_subagent_french_tree.md` (161 lines). **Direct answer to instruction
#4: No.** The sub-agent walked the accessibility hub 2 levels deep (all 7 branches), the French
Language Services hub 2 levels deep (all 5 branches, including the complaint-process page), and
the Family & Social Services + Recreation & Parks hubs at top level (7 and 9 sections
respectively), always obtaining the French URL by clicking "Français" on the real English page
rather than guessing — and get_page_text'd both sides of every leaf page, not just titles. Result:
exact 1:1 structural and content parity everywhere checked; ottawa.ca is a professionally
maintained bilingual Drupal CMS with paired node translations, NOT the Snow Go-style pattern
(where a francophone-only *delivery channel* exists off-site, not an ottawa.ca *page*). Two
apparent asymmetries were chased down and both resolved as a `read_page`-after-`navigate` timing
artifact (stale DOM snapshot) rather than real gaps — logged as a tooling trap for later agents:
**a `read_page` immediately after `navigate`, especially across two tabs in one batch, can return
a stale pre-navigation snapshot even though the tab's URL/title already updated; always
double-check with a second read if the result looks suspiciously identical to the prior page.**
A supplementary `search.ottawa.ca` keyword-count comparison (969 EN "disability" vs 660 FR
"personnes handicapées") was explicitly flagged as inconclusive, not used as evidence either way.
Verified absence stated at its proper grain (see the sub-agent file for the exact wording) —
does not cover every leaf page under the large Family & Social Services / Recreation & Parks
trees, but does cover the accessibility- and French-language-specific hubs most likely to carry
a French-only disability-relevant page. ~60 tool calls, zero WebSearch, zero further sub-agents,
did not run out of search.

### Sub-agent 1 result: A-Z SWEEP — COMPLETE, 9 candidates (6 net-new after de-duplication)
Full report in `findings/_subagent_az_sweep.md` (551 lines). Sub-agent A worked from the
`family-and-social-services`, `living-ottawa`, and topic-specific hub trees plus WebSearch
(no literal `/a-z-services` page exists — confirmed 404), covering housing, child care,
employment, water/utility relief, parking, day programs, vulnerable-person registries and
respite, per its task brief's explicit list. It found 9 candidates, every one grep-checked
against `data/local_resources.csv` and `data/programs.csv` before being written up. Method:
`ottawa.ca` direct curl still Incapsula-blocked (confirmed again); `r.jina.ai` cleared every
page this session, including one retry after an interstitial. ~48 tool calls, ~14 WebSearch
(no ceiling concern), zero further sub-agents, did not run out of search.

**Three of the nine (water utility deferral, Home Support Services, EHSS) were independently
found by both agents** — sub-agent A's fetches went deeper (it reached the operative
eligibility pages with full asset/income tables that the primary agent's JS-tab clicks did not
render), so those three blocks in `01_municipal.md` have been UPGRADED with sub-agent A's
sourcing rather than duplicated. **Six are net-new**, folded into `01_municipal.md` under "New
candidates from sub-agent A": Ontario Renovates — Homeowner Program, the Social Housing
Registry of Ottawa (RGI), the Accessible Parking Permit (APP) municipal privileges, Children's
Inclusion Support Services (CISS, via Andrew Fleck Children's Services), the City's own
Employment Ontario delivery ("Employment and People with Disabilities"), and MedicAlert Connect
Protect via Ottawa Police.

**Three items the coordinator asked me to resolve, addressed:**
1. **Accessible Parking Permit / Ontario Renovates de-duplication.** `grep -n -i "parking
   permit\|ontario renovates"` against my own pre-merge `01_municipal.md` returned zero hits —
   I had not independently found or written either program myself, despite sub-agent A's
   caution flag that the APP URL sits under the `accessibility-city/transportation` branch I
   swept. My own Transportation-hub `read_page` only surfaced three children (Para Transpo,
   Transit accessibility, Taxi/Limousine/PTC) — the `parking-permits` child page exists but was
   never returned by that read, so this is a real gap in my own sweep, not a duplicate. Ontario
   Renovates similarly is sub-agent-A-only; its "mirrored under two URL trees" flag was an
   INTERNAL duplicate within the sub-agent's own two finds (a `family-and-social-services` URL
   and an `accessibility-city` URL for the same program), which I resolved by writing ONE
   candidate block noting both URLs as mirrors, not two rows. **Both are shipped as single,
   net-new candidates, correctly attributed to sub-agent A alone.**
2. **Employment page contact — cleared the six-test bar.** I directly fetched
   `https://ottawa.ca/en/family-and-social-services/employment-ontario/contact-us` via
   r.jina.ai myself (2026-08-21) and confirmed verbatim: 613-580-2424 ext. 14372,
   EOottawa@ottawa.ca, Bell Relay 7-1-1 / Canada VRS, hours 8am–4:30pm Mon–Fri — an exact match
   to sub-agent A's WebSearch-sourced numbers. The candidate block in `01_municipal.md` now
   cites this direct fetch as the primary source for contact, with the WebSearch convergence
   noted as corroboration, not as the sole evidence.
3. **MedicAlert Connect Protect cost.** The $129.99/yr paid-subscription fact is now the
   candidate block's own subsection heading ("Cost / value — THE LOAD-BEARING FACT OF THIS
   ROW") rather than a line buried in prose, with the free-vs-paid contrast against Toronto/
   Peel/York/Barrie/Mississauga's free registries and Hamilton's prior paid-shape precedent
   stated explicitly and up front.

**Verified absences carried forward from sub-agent A** (full grain/method/source in its own
file): no City-delivered/City-funded respite for the 0-65 population; no literal A-Z page.
Two "checked, not a fresh find" notes also folded in: Variety Adult Day Program (confirmed
already present in my own Inclusive Recreation block — no gap), and the Child Care Fee
Subsidy's local age-18 "severe handicap" extension (a depth-gap on an EXISTING carried
provincial program, not a new local entity — flagged for a future program-deepdive pass, not
authored as a candidate).

## Tool-call count (final, primary agent only — excludes sub-agent counts, which are reported
## separately in each sub-agent's own file and summarized above)
Approximately 60 tool calls total: ~2 ToolSearch, ~7 WebSearch, ~40 Chrome MCP (navigate /
get_page_text / read_page / find / browser_batch, several batched 2-3 actions per call), ~7
curl/Bash (grep checks + several r.jina.ai probes, including the direct fetch of the Employment
Ontario contact-us page used to resolve the coordinator's flag), ~10 file writes/edits (initial
scaffolds, incremental re-saves, and the final merge of both sub-agents' results). Did NOT run
out of WebSearch (used ~7 of the ~200 ceiling). Combined with sub-agent A's ~48 calls and
sub-agent B's ~60 calls, the full agent-tree total for this modality is approximately 168 tool
calls — well under the ~200-call-per-agent-tree WebSearch ceiling specifically (total WebSearch
across all three agents: ~7 primary + ~14 sub-agent A + 0 sub-agent B ≈ 21 of 200).

## FINAL STATUS: COMPLETE
Both sub-agents reported, their results were merged into `01_municipal.md` (three candidates
upgraded with richer sourcing, six net-new candidates added, verified absences folded in), the
coordinator's three flagged items were resolved and documented above, and both output files
were committed under their own named paths.
