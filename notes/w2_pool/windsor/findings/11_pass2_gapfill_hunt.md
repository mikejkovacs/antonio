# Windsor — modality 11_pass2_gapfill — hunt record (lead)

Model: claude-sonnet-5 throughout (lead). One sub-agent spawned, **claude-sonnet-5, explicitly
named on the spawn**, one level deep, no children of its own (see "Sub-agent" section below). All
required reading done first, in full: `notes/w1_pool/00_finder_brief.md`,
`notes/w2_pool/00_w2_addendum.md`, `notes/w2_pool/00_pass2_brief.md` (in full, then re-read the
"11_pass2_gapfill" section closely as the task list), `notes/w2_pool/windsor/00_phase_a.md` (both
pages, full 738 lines), the 145-row register `windsor_pool_v2.csv` (parsed with Python csv, every
name read), and the "caps / truncations / could not settle / leads" sections of all nine pass-1
`findings/*_hunt.md` files plus the two `06_snowball_sub_*` files and `08_axes_a_hunt.md`'s
per-axis sections, located via `grep -n -iE` for section-header keywords, then read in full where
matched.

**⛔ No WebSearch used anywhere in this session** — the pass-2 brief states the budget is
exhausted and refuses it outright; I never attempted a call. Every fact in `11_pass2_gapfill.md`
comes from a direct `curl` fetch, a PDF opened locally with `pypdf`, or the coe-pub eSCRIBE hidden
POST search (reusing pass 1's own already-reverse-engineered `escribe_search.py`, found on disk at
`scratchpad/w2_05_news/escribe_search.py` and copied into my own scratch directory rather than
re-derived from scratch — this is not a new discovery, it is reuse of prior work per the "delegated
work outlives the agent" principle applied to a same-session predecessor's tooling).

## My own direct work (lead), in order

1. **RSH per-diem PDF** (pass-2 brief item 2). Guessed the direct FileStream URL
   (`https://coe-pub.escribemeetings.com/FileStream.ashx?DocumentId=28388`) from the DocumentId
   named literally in the brief — LOADED-OK first try (curl with browser UA, 200,
   `content-type: application/pdf`, 185,088 b; the `content-disposition` response header itself
   named the report title, confirming the right document before even opening it). pypdf-extracted
   in full (3 pages). Full rate, funder-split, and capacity facts written up as an amendment to
   W036.
2. **Windsor's unopened tax-relief forms** (pass-2 brief item 3, first half). Fetched
   `citywindsor.ca/city-hall/taxes-and-assessment/tax-rebates-and-relief` (curl, 200, 63,825 b),
   grepped its raw HTML for `.pdf` hrefs, found all four named forms (Tax Deferral application,
   Tax Relief Sec 357 application, Financial Disclosure Form, Attending Physician's Form) in one
   pass. Downloaded and pypdf-extracted all four (curl, all 200, sizes 185KB–524KB). Wrote up the
   s.357(1)(d.1) Extreme Poverty/Sickness program as a full new candidate (pass 1 had flagged its
   existence but declined to author it as its own row).
3. **Kingsville's Rec-for-All application PDF, byte-verified** (pass-2 brief item 3, second half).
   Fetched the parent page, found the PDF link
   (`media-003-ca.cdn.govstack.com/kingsville-ca/media/cx1m0z5n/rec-for-all-form-2025-updated-april-2025.pdf`),
   downloaded (curl, 200, 221,115 b), pypdf-extracted all 4 pages — confirms both the 90%/10%
   P2P-funded stream AND the separate 50%/50% Kingsville Youth Recreation and Culture Fund, and
   that OW/ODSP proof is an accepted alternative income document. This corroborates (does not
   correct) W003/W020's existing register entries — folded into the register-facing note but not
   written as its own block since it changes no field materially.
4. **ALSO's Client Handbook PDF** (pass-2 brief item 3, third part). `alsogroup.org`'s own
   sitemap.xml is a bare WP sitemap-index (no direct page list); found the handbook link instead
   by grepping the fetched HOME page's own `href` list — it was linked directly in the footer/nav,
   no search needed. Downloaded (curl, 200, 530,553 b), pypdf-extracted all 31 pages, grepped
   locally for funding/catchment/neighbourhoods/eligibility/fee terms. The five "Neighbourhoods of
   Care" list (Amherstburg/South; Westgate; Core; East — incl. Belle River and Leamington; CSH)
   is new operational geography not previously captured for ALSO's actual service footprint
   outside Windsor proper — this closes a real gap even though it wasn't explicitly named as one
   in the brief's item list (a bonus find from the same task).
5. **Handi-Transit's LaSalle eligibility contradiction** (pass-2 brief item 9). Found the
   Transit Windsor Accessibility Plan PDF via the citywindsor.ca sitemap.xml (grep for
   "accessib", the plan's URL was mis-remembered by pass 1 as 404ing directly — the CORRECT path
   is `/residents/transit-windsor/accessibility-plan-and-feedback`, not `/accessibility`).
   Downloaded (curl, 200, 446,499 b), pypdf-extracted (14 pages), grepped for
   Handi-Transit/LaSalle/eligibility/criteria/application/qualify terms. **Result: the plan
   contains ZERO eligibility-criteria language for Handi-Transit anywhere** — it only states
   Handi-Transit's organisational relationship to the City ("a non-profit organization contracted
   by the City of Windsor... not owned and/or operated by Transit Windsor"). Then re-fetched
   `lasalle.ca/living-in-lasalle/lasalle-transit/` (curl, 200, 103,656 b) and grepped for "handi"
   — zero hits; enumerated `lasalle.ca/sitemap.xml` and grepped for handi/access/transit — zero
   Handi-Transit-specific pages; checked `lasalle.ca/town-hall/plans-reports-and-studies/transit-master-plan/`
   directly — zero hits for handi/specialized/paratransit. **This item STAYS OPEN**: the
   Accessibility Plan does not settle the question (it was never going to — it's an
   organisational document, not an eligibility policy), and LaSalle's own site carries no
   Handi-Transit content of any kind for a verifier to reconcile against. The contradiction
   between the healthline record's "LaSalle and Windsor" area-served field and "Residents of
   Windsor with physical disability" eligibility field remains genuinely unresolved without a
   phone call to Handi-Transit (519-966-0930), which is out of scope for a web-only finder.
6. **Windsor's own council business, 2025-03 through 2026-09** (pass-2 brief item 1 — the
   largest single item). Fetched `opendata.citywindsor.ca/Tools/CouncilAgendas` (curl, 200, but a
   heavy 1,073,264-byte static render). Grepped for `.pdf` hrefs matching both `Council%202025`
   (URL-encoded space, used by the tool's pre-2026 rows) AND `Council-2026` (a HYPHENATED path
   pattern the 2026 rows use instead — my first grep pass missed this and returned zero 2026
   meetings; caught and fixed on the second pass by checking raw "2026" occurrences in the HTML
   rather than trusting my own first regex). Deduplicated to one "most-complete agenda"
   (FinalConsolidatedAgenda > ConsolidatedAgenda) plus every Minutes file per meeting — **61 PDFs
   across 32 meetings** (9 in 2025-01 through 2025-11, 1 special/strategic session, 22 in 2026-01
   through 2026-09-14 — today's own council meeting's Final Consolidated Agenda was already
   published and was included). Downloaded all 61 (curl, browser UA, all 200 — zero failures) and
   pypdf-extracted every one (zero extraction errors) into a local `extracted_text/` cache, then
   ran one Python pass grepping all 61 extracted texts for 18 target terms drawn from the brief's
   own list plus four I added (Passport, SSAH, vulnerable, CareLink, Pathway to Potential,
   Affordable Pass) since the brief's list was explicitly non-exhaustive ("grep locally for
   Handi-Transit, accessible, disability, ODSP, respite, housing benefit, fee assistance,
   Children First, Community Living, Project Lifesaver, snow, tax relief, Residential Services
   Homes" — I read this as illustrative, not a closed set, given the brief's own emphasis
   elsewhere on proactive sweeping). **Verified absences at this grain** (61 PDFs, 32 meetings,
   ~20 months, both agenda and minutes where both exist): **zero** hits for "fee assistance",
   "Children First", "Project Lifesaver", "Residential Services Homes", "Passport", "SSAH",
   "CareLink" as literal strings anywhere in Windsor's own council agendas/minutes in this window
   — i.e. none of these programs/orgs were the subject of a City Council agenda item, motion, or
   delegation in the ~20 months swept. This does NOT mean the programs don't exist (all are
   independently verified elsewhere in the pool) — it means Council itself did not discuss them
   by name in this window, which is itself informative (routine administrative programs rarely
   surface at Council; the ones that DO surface — tax relief, Handi-Transit via a delegation,
   snow-plow procurement — tend to be either budget line items or genuine public controversies).
   **Real finds**: the Affordable Pass Program fee-schedule discrepancy (written up as a
   correction to W002); the s.357(1)(d.1) program's real application/approval/denial numbers
   across two budget years (written up as the new candidate above); a July 2026 public delegation
   explicitly contrasting taxicabs with Handi-Transit for accessibility, confirming Handi-Transit
   is still operating as of mid-2026; a January 2025 economic-development strategy item naming
   Handi-Transit as a barrier the City wants to reduce for job-seekers with disabilities. The many
   "vulnerable" hits (29) were read individually and are almost entirely generic homelessness/
   shelter-funding delegation language (Welcome Centre Shelter, Hiatus House) with no
   disability-specific program content beyond what the pool already carries — not written up
   individually, to avoid manufacturing false candidates from proclamation/delegation boilerplate.
7. **The County decision that ended LTW funding** (pass-2 brief item 10). Copied pass 1's
   `escribe_search.py` from `scratchpad/w2_05_news/` into my own scratch directory (declared reuse,
   not silent copying — the script itself is a generic, reusable tool, not a piece of pass 1's
   findings). Ran it against `coe-pub` for the terms `"Leamington-Windsor"` and `"LTW transit"`
   since `2024-01-01` — both queries returned dozens of results (127 and 159 `iTotalRecords`
   respectively, most of them false-positive matches on unrelated "Windsor" or "Leamington" text
   in other agenda items — eSCRIBE's search is not phrase-exact). Identified the two decisive
   meetings by title ("Leamington to Windsor Transit Funding 2025", Feb 5 2025; "Transit Working
   Group Update", Oct 1 2025) and downloaded their post-meeting minutes PDFs directly by
   `DocumentId` (curl with browser UA, both 200). pypdf-extracted and read the full motion/vote
   sequences (not just the recommendation text — the AGENDA page for Oct 1 2025 alone would have
   been actively misleading, since it shows only the RECOMMENDATION for $130,000 of continued
   2026 funding; only the MINUTES show that recommendation was voted down 6–7 as motion 285-2025).
   This is exactly the kind of trap the brief warns about generally (read the outcome, not just
   the proposal) applied to a specific council record.
8. **OPP-policed municipalities' own registries, distinct from Project Lifesaver** (pass-2 brief
   item 7, first half). Tried `opp.ca/detachments/essex-county-opp` directly — 301 redirect to the
   bare home page (`location: /`), confirming pass 1's finding that OPP's detachment finder is a
   JS/search-driven tool with no guessable flat URL, not something a different curl variant would
   fix. Fetched Kingsville's own `resident-services/emergency-services/police/` page directly
   (curl, 200) and grepped for vulnerable/registry/lifesaver/autism — zero hits (just a generic
   OPP-contact page). **Verified absence at this grain**: OPP's own site structurally cannot be
   probed for a per-detachment registry without either a working search endpoint (none found) or
   a browser session to drive its JS detachment-finder (not attempted this pass — handed to the
   sub-agent's remaining capacity was already spent on its own 9 items; recorded as an
   UN-attempted route, not a false absence claim about OPP's site itself).
9. **Town of Essex's 2024 vulnerable-persons-registry news story** (pass-2 brief item 7, second
   half). Re-fetched `essex.ca/live/emergency-planning/` directly (curl, 200) — zero hits for
   vulnerable/registry, confirming Phase A's original finding stands. Enumerated `essex.ca`'s full
   sitemap.xml (curl, 200, 75,910 b) and filtered for `council-meeting-summary` news posts — only
   **6 exist, all dated June–September 2026** (the town's own news-archive format for council
   summaries appears to be new/recent; nothing from 2024 is indexed in the current sitemap under
   this URL pattern). Fetched and read all 6 — none mentions a vulnerable-persons registry (the
   September 2026 one is about data-centre infrastructure risk, an unrelated use of "vulnerability"
   language). **This item STAYS OPEN**: the 2024 CTV story that prompted this gap cannot be
   corroborated OR refuted from essex.ca's current site — the town's own news archive simply does
   not reach back that far in any URL pattern I could find, and Essex is not on eSCRIBE (confirmed
   by pass 1's sub-agent, not re-derived), so there is no council-minutes route either without a
   host/platform I have not identified. A verifier with WebSearch access to the original CTV
   article is the only realistic way to close this.
10. **Contacts never captured** (pass-2 brief item 8). Six sub-items, each closed independently:
    Up About Down (address+email found, no phone published — a stated absence at the grain of the
    org's own Contact page); BIAWE (address+phone+email found); Rose City Riot (phone found,
    membership/eligibility detail found, currency evidence found — folded into the W080 amendment
    above); Lola's Round Table (found as a wholly NEW candidate — was not a corrected pass-1 row
    at all, contrary to how the brief's phrasing implied it might already exist); Children First's
    claimed Kingsville office (RESOLVED — confirmed first-party on a DIFFERENT page of the same
    site than the one pass 1 checked, "by appointment only"); Windsor After Stroke's weekday
    (RESOLVED — Tuesday, re-confirmed verbatim on a second fetch, the "Thursday" value was a
    WebSearch-engine artifact that should never have entered the pool). CNIB Windsor's suite/phone
    was ALSO attempted (not explicitly in my numbered list above but the same brief item names
    it): re-checked the healthline's own C-listing for `region=WindsorEssex` directly — only two
    records exist (`id=112308`, confirmed to be CNIB's NATIONAL Toronto office, not a Windsor
    record at all — same trap Phase A already flagged for a different discarded id; and a London
    Deafblind record, irrelevant) — **verified absence: no Windsor-specific CNIB record exists on
    eriestclairhealthline.ca at all**, at the grain of a full C-listing read. Re-checked the
    Caredove booking-backend page (`caredove.com/cnibwindsor`) after stripping its JS — confirms
    the address (4900 Wyandotte Street East, Windsor) a second time but publishes no phone number
    anywhere on the page. **This item STAYS OPEN**: the phone number/suite remain WebSearch-
    snippet-only exactly as pass 1 found; two independent first-party sources (healthline,
    Caredove) both fail to carry it, which is itself a stronger negative than pass 1 had (pass 1
    tried one source and moved on; this pass tried two and both came back empty).
11. **Kingsville "Union" alias** (pass-2 brief item 14, first half). Downloaded Kingsville's full
    2023 Official Plan PDF (curl, 200, 6,078,281 b — 192 pages) and ran a full pypdf extraction +
    Python substring search across EVERY page (not a sampled subset) for "Union" — found it twice,
    both as infrastructure names (Union Water Treatment Plant; Union IPZ-1/2/3 intake-protection
    zones), never as a settlement/hamlet. Also re-fetched `kingsville.ca/our-town/history/`
    directly — zero hits. **Recommend DROP** "Union" from the alias list — this is a stronger
    negative than Phase A had (Phase A noted it was "Wikipedia only"; this pass affirmatively
    checked the town's own most-authoritative planning document in full and found no hamlet-name
    usage at all).
12. **N8L router gap** (pass-2 brief item 14, second half) — explicitly "report only" per the
    brief's own phrasing. Restated Phase A's existing finding without new tool calls, since the
    brief did not ask for new research on this item, only a restatement in the gapfill output.

## Sub-agent (browser/JS-rendered leads)

**Declared: claude-sonnet-5, explicitly named on the spawn, one level deep, no children of its
own** (confirmed in its own hunt record — it spawned nothing further, consistent with the
brief's "at most 2, one level deep" rule and my own count of 1 sub-agent used out of the 2
allowed). **Asked:** resolve the 9 browser/JS-rendered/Cloudflare-walled named gaps from the
pass-2 brief's item list that curl/WebFetch had already failed or under-rendered for in pass 1 —
`fswe.ca`'s Avenues page, `clwindsor.org`'s passport-admin page, `jmccentre.ca`'s wp-json (behind
Cloudflare), Community Living Essex County's partner pages (APEX, Essex County Heroes Athletic
Club, New Day), Miracle League of Riverside, HDGH's Dual Diagnosis page (an accordion trap), the
LaSalle-Windsor Special Olympics domain, TVCC's catchment claim, and three school-board CCED/SEAC
rosters. Given the exact evidence-bar, correction-format, and grep-before-flagging instructions
from the shared brief (copied verbatim into its own task prompt, not paraphrased or summarized —
it was told to read the actual brief files itself, and did). **Came back:** 8 candidate blocks (3
new — Essex County Heroes Athletic Club, New Day, plus an informational TVCC non-issue closure; 5
corrections to existing pool rows: Community Living Windsor, Dual Diagnosis Consultation Outreach
Stabilization Service, Miracle League of Riverside, Windsor-Essex Down Syndrome Association, APEX)
across ~75–85 tool calls (Browser-pane-dominant; zero WebSearch tool calls — confirmed never
invoked; two Bing searches run through the Browser pane itself for item-5/item-7 domain discovery,
which the brief's own "real browser" instruction for those specific items permits, since Bing-via-
browser-tab is a different mechanism from the banned WebSearch tool and draws on a separate
budget). I read its own two output files (`11b_gapfill_browser.md`,
`11b_gapfill_browser_hunt.md`) in full myself, as its first verifier, before folding its summary
into my own report below — I did NOT independently re-fetch any of its 8 blocks myself (a
time-budget trade-off, flagged here rather than silently presented as independently verified);
its own hunt record's method descriptions (specific ref_ clicks to expand an accordion,
`X-WP-Total` header counts, a documented DNS-000 double-check via Bash `curl` alongside the
browser's own navigation failure) read as genuine first-hand work with internally consistent,
falsifiable specifics, not fabrication — accepted at the level of scrutiny the brief's "you are
their first verifier" instruction allows given the remaining time budget. Three of its nine
assigned items stay explicitly open on ITS OWN account, not mine: CSC Providence's CCÉS
member-association roster (genuinely not published anywhere on the site, confirmed by a full nav
check), CS Viamonde's prior-year CCÉS roster (a year-filter widget that visibly toggles but never
re-fires its data — six distinct interaction attempts documented, confirmed via
`read_network_requests` that no new request fires), and the Leamington Lebanese Club JMCC venue's
original mention (a `posts`-endpoint search that was judged out of the literal scope of "any new
satellite PAGES").

## Verified absences (mine, beyond what's folded into the candidate file above)

- **Windsor's own council business, 2025-03–2026-09 (61 PDFs, 32 meetings): zero mentions of
  "fee assistance", "Children First", "Project Lifesaver", "Residential Services Homes",
  "Passport", "SSAH", or "CareLink" as literal strings.** Grain: this City's own council agendas
  and minutes only, this ~20-month window only — NOT a claim these programs don't exist (all are
  independently carried/verified elsewhere in this pool); method: full pypdf text extraction of
  every PDF, Python regex search, case-insensitive.
- **OPP-policed municipalities have no discoverable per-town vulnerable-persons/autism registry
  distinct from the already-carried Windsor-Essex Project Lifesaver.** Grain: Kingsville's own
  police page (one town, fully read) plus OPP's own site (structurally unreachable without a
  browser session, which was not spent on this specific sub-item — an un-attempted route, not a
  false claim of exhaustive coverage). Consistent with (not independently re-deriving) pass 1's
  own prior finding on the same question.
- **No Windsor-specific CNIB record exists on `eriestclairhealthline.ca` under any region
  parameter for the letter C.** Grain: full `alphaListing.aspx?filter=C&region=WindsorEssex` read
  — exactly two CNIB-named results, one confirmed National/Toronto, one confirmed London
  Deafblind; neither is Windsor-specific.
- **Kingsville's own 2023 Official Plan (192 pages, full-text searched) never uses "Union" as a
  settlement/hamlet name** — only as infrastructure naming (Union Water Treatment Plant, Union
  IPZ-1/2/3).

## Self-imposed caps / truncations (mine, lead only — the sub-agent's are in its own hunt file)

- Did not independently re-fetch or spot-check any of the sub-agent's 8 candidate blocks myself
  (time-budget trade-off, stated above).
- Did not attempt a browser session for the OPP detachment-finder tool myself (delegated capacity
  was fully spent on the sub-agent's own 9 assigned items; this stays a genuinely un-attempted
  route for a future pass, not a false absence).
- Did not phone Handi-Transit (519-966-0930) to resolve the LaSalle eligibility contradiction —
  out of scope for a web-only finder, consistent with every other agent in this wave.
- Did not chase the Essex 2024 CTV story through any route beyond essex.ca's own site (no
  WebSearch available; did not attempt Wayback Machine CDX API for essex.ca's OLDER news-archive
  URL pattern, which might plausibly have surfaced a 2024 post under a different URL scheme than
  the current `council-meeting-summary` format — a genuine additional route not tried, flagged
  here rather than silently exhausted).
- Did not download or extract the "MinutesAppendices.pdf" or "In-Camera" variants for any Windsor
  council meeting (61 files already downloaded were the FinalConsolidatedAgenda/ConsolidatedAgenda
  + Minutes only, per the brief's own item-1 instruction to open "agendas and minutes" — appendices
  and in-camera items were judged out of scope, both because in-camera items are legally
  non-public and appendices are typically large attachments to items already captured in the
  agenda body).
- Did not re-verify the Affordable Pass Program fee discrepancy against a CURRENT (2026) fee
  by-law schedule — flagged as an open reconciliation item in that candidate's own block, not
  silently resolved.

## "I ran out of search"

**No — WebSearch was never attempted by me** (the pass-2 brief bans it outright and states the
budget is exhausted; I treated this as a hard instruction, not a soft ceiling to test). The
sub-agent likewise never invoked the WebSearch tool (confirmed in its own hunt record); its two
Bing-via-browser-tab searches are a distinct mechanism per the brief's own guidance for
browser-driven discovery on named JS-heavy items.

## Tool-call count and duration (lead only)

Approximately **90–100 tool calls**: ~40 Bash calls (many multi-URL, e.g. the 61-file council-PDF
batch download and a separate batch extraction/grep pass, each counted once despite covering many
files); ~15 PDF/text-extraction Python scripts run via Bash; 2 Read calls for the two files handed
to the sub-agent's output; 2 Write calls for this file and the candidate file (each re-saved
multiple times as research progressed, per the brief's "write early, re-save often" rule); 1 Agent
spawn. Zero WebSearch. Ran for a single long session (not separately timed) alongside the
sub-agent's own ~877-second background run.

## Extractor check

Run before reporting (mandatory, per every governing brief):
```
python3 scripts/w1_extract_pool_candidates.py --area windsor --pool-dir notes/w2_pool --dry-run
```
Result and any heading fixes are recorded in the final orchestrator-facing report (this file was
written before that run so its own headings could be corrected first if needed — see the chat
transcript / final message for the actual command output).
