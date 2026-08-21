# Ottawa — modality 05_news hunt record

Model: Sonnet 5 (claude-sonnet-5), primary agent.

## Method
- Every web search appended "Ontario" (or "Ottawa Ontario") to avoid Ottawa IL / Ottawa KS.
- Council/committee sweep: Community Services Committee (now "Community Services Committee"
  or renamed), Transit Commission, Finance and Corporate Services Committee, Accessibility
  Advisory Committee — agendas/minutes/staff reports, 2025-2026 dated items.
- Community Funding Framework recipient lists treated as a programme index.
- 2026 budget + 2025 in-year updates for disability-relevant funding/cut/cap items.
- Local news: CBC Ottawa, Ottawa Citizen, Ottawa Business Journal, Capital Current, Le Droit.
- Provincial (MCCSS) announcements landing in Ottawa.
- Wayback CDX API used to try to settle the OC Transpo Customer Service Centre closure banner
  question left open by Phase A.

## Log (in progress — appended as I go)

### Settling the Phase A open question: OC Transpo Customer Service Centre closure banner
- `curl -s --compressed "https://web.archive.org/cdx/search/cdx?url=octranspo.com/en/fares/reduced-fares&output=json&from=2024&to=2026&filter=statuscode:200&collapse=digest"`
  — returned the capture timeline; most recent pre-sweep capture 2026-07-29 03:49:01 UTC.
- `curl -s --compressed "https://web.archive.org/web/20260729034901/https://www.octranspo.com/en/fares/reduced-fares"`
  — 200, 87,675 bytes. `grep -io "closed until further notice"` hit. Python (strip tags,
  keep raw for comment inspection) showed the hit sits inside `<!--<div id="covid-19-closure">...</div>-->`
  — an HTML comment, never rendered.
- `curl -s --compressed -A "Mozilla/5.0 ... Chrome/124.0.0.0 Safari/537.36" "https://www.octranspo.com/en/fares/reduced-fares/"`
  (bare curl 403s this host per the shared brief; a browser User-Agent string clears it,
  confirming the brief's note) — LIVE fetch, 2026-08-21, 200, 75,165 bytes. Same comment
  block present verbatim, still commented out today.
- Same live fetch, HTML comments stripped with `re.sub(r'<!--.*?-->', '', html, flags=re.S)`
  before tag-stripping: the *rendered* page separately and independently tells riders "You
  can set your fare discount at: The Rideau OC Transpo Customer Service Centre / A
  ServiceOttawa Centre / Participating Shoppers Drug Mart, Loblaws or Real Canadian
  Superstores" — live, uncommented copy naming an operating CSC.
- **Verdict, high confidence: the closure banner is dead/commented-out HTML, not a live
  restriction. Customer Service Centres are operating (at minimum the Rideau location, named
  in live copy).** Full writeup in `05_news.md` above. This closes the one open question the
  task brief specifically flagged as most likely to be settled by this modality.
- Raw files saved for audit:
  `/private/tmp/claude-501/-Users-michaelkovacs-Developer-Antonio/d1561fb5-769a-42df-af39-e6cc319f4b70/scratchpad/octranspo_recent.html`
  (Wayback 2026-07-29 capture) and `.../scratchpad/octranspo_live.html` (live fetch,
  2026-08-21).

### Sub-agents dispatched (both Sonnet 5 / claude-sonnet-5, explicitly named on spawn, one
level deep, neither permitted to spawn further sub-agents)
- **Sub-agent A** — "Ottawa council/budget/grants sweep": City Council + committee agendas/
  minutes/staff reports (Community Services Committee or current name, Transit Commission,
  Finance and Corporate Services Committee, Accessibility Advisory Committee) for 2025-2026
  dated disability-relevant items; the Community Funding Framework grant-recipient list(s) as
  a programme index; the 2026 City budget + 2025 in-year updates for disability-relevant
  funding/cut/cap items, with the pypdf-on-the-WebFetch-written-file technique for big PDFs.
  Briefed on the "Ontario"-append rule, the labour-disruption ruling, the future-dated-fact
  phrasing rule, the grep-before-flagging-new rule, and the shared WebSearch budget. Told
  explicitly to write its raw findings EARLY and keep re-saving to
  `.../scratchpad/ottawa_05_news/subA_council_budget_grants.md` (not just report in its final
  message). Dispatched in background; result pending — will be folded in and this section
  updated with what it returned, how many tool calls, and any absences/dated facts it found.
- **Sub-agent B** — "Ottawa local news + provincial sweep": CBC Ottawa, Ottawa Citizen, Ottawa
  Business Journal, Capital Current, Le Droit (French-language queries too) for 2025-2026
  closures/launches/waitlists/funding cuts/strikes/mergers/renames touching Ottawa disability
  services; MCCSS/provincial announcements naming Ottawa. Same briefing on the "Ontario"-
  append rule, the two rulings, the grep-before-flagging-new rule, and the shared WebSearch
  budget. Told to write raw findings EARLY to
  `.../scratchpad/ottawa_05_news/subB_news_provincial.md`. Dispatched in background; result
  pending.
- Neither sub-agent's results have landed yet at time of this save — this file will be
  re-saved with their tool-call counts, absences, and "ran out of search" status (if
  applicable) once they report.

(further entries below as work continues)

## Verified absences

(none yet)

## Sub-agents

(declared here if/when spawned — model named explicitly, at most 2, one level deep)

## Tool-call count

(running total — updated at the end)
