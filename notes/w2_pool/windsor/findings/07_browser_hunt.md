# W2 Windsor — modality 07_browser hunt record

Scope: the JS-gated / accordion / interstitial / bot-walled layer, real browser only. Own tab
(tabId `seed`), serverId `preview-local_379c3ba7-f5c2-4984-a884-0f9441125acb`. Scratch dir
`.../scratchpad/w2_07_browser/`. No sub-agents spawned (task budget did not warrant it — every
target was a single-host, few-page investigation better done directly).

## Sources checked, in order, with results

1. **`carelink.ca`** — real browser navigate → "carelink.ca - Coming Soon" (parked domain, NOT
   bot-walled as the task brief hypothesized). `read_page`/`get_page_text` both confirm. Tried
   `carelinkhealthtransit.ca` as a guessed alternate — navigation denied (DNS-negative). No
   further guessing (brief rule: never reach an org domain from a guessed name).

2. **`essexcountylibrary.ca`** — real browser navigate → interstitial "Checking your connection"
   (title), cleared after a 3s `wait` to a fully rendered library homepage (title "HOME"). This
   confirms the modality brief's 403-to-two-clients note is a client property, not a permanent
   host property — a real browser is the fourth rotation step and it worked. Harvested all `<a>`
   hrefs via `javascript_tool`. Navigated in-site to "Using the Library" (`?rm=USING+THE+LIBR...`)
   → sub-nav Services / Special Collections / Accessibility / Policies. Loaded Accessibility page
   (full AODA plan text read, quoted in findings) and Services page (Extension Services /
   Children's / Microfilm / Print / Programs sections, quoted in findings). `find` for "home
   delivery" → 0 matches (the actual term used is "Visits to Shut-ins", not "home delivery" —
   confirms the value of reading full page text, not just keyword `find`). `find` for "accessib"
   → 3 matches including an "Enable Accessibility Mode" toggle link (BiblioCommons feature, not
   itself a candidate).

3. **`citywindsor.ca` transit pages** — `/residents/transit-windsor/` LOADED-OK. `find` for
   "accessib" → Accessibility Reporting page (LOADED-OK; states Transit Windsor left federal
   ACA reporting as of 2026-01-01). `find` for "Handi" on the transit landing page → 0 matches.
   `/residents/transit-windsor/special-services` LOADED-OK but thin (one placeholder sentence).
   `outerHTML.match(/handi[- ]?transit/gi)` on that page → `null` (checked HTML comments too, per
   the addendum's rule that text extraction reads comments a browser DOM cannot — here confirming
   a TRUE absence, not a hidden-but-present case).

4. **WebSearch** (loaded via ToolSearch, `select:WebSearch,WebFetch`) — one query: "Transit
   Windsor Handi-Transit accessibility plan PDF Ontario" → surfaced the exact Accessibility Plan
   PDF filename/path on citywindsor.ca, which was not discoverable from the visible nav. This is
   the modality's only WebSearch call for the Accessibility Plan; a second WebSearch located the
   Tax Deferral Program's exact filename pattern ("citywindsor.ca Tax Deferral Program Low Income
   Seniors Persons Disabilities application PDF").

5. **PDF harvest via curl** (per the task's explicit instruction: "where a WAF blocks page routes
   but not uploads, harvest the PDF hrefs in the browser and fetch the files with curl" — in
   practice the citywindsor.ca document host did not block plain `curl` at all for any PDF in
   this sweep; recorded as unblocked, not assumed blocked):
   - Transit Windsor Accessibility Plan PDF — 200, 446,499 bytes, 14 pages, `pypdf`-extracted;
     grepped for "handi", "lasalle", "curb", "3737 walker" etc. Handi-Transit content = exactly
     two paragraphs, matching Phase A's quote (independently re-derived from the primary
     document, not copied from Phase A).
   - Tax Deferral Program application PDFs — probed years 2024/2025/2026 by pattern; 2026 → 404
     (not yet published, expected — 2026 cycle applications aren't due until Feb 2027); 2025 →
     200, 569,898 bytes; 2024 → 200, 507,043 bytes. Extracted the 2025 form in full (2 pages,
     8,295 chars) — found the exact ODSP-receipt-qualifies checkbox language quoted in findings.

6. **`eriestclairhealthline.ca/displayservice.aspx?id=40609`** (Handi-Transit record) — real
   browser LOADED-OK. `get_page_text` captured the full record (hours, address, eligibility,
   area served, "last completely updated on July 30, 2025"). `javascript_tool` query for
   `a[href^="tel:"]` → empty array — **confirmed no clickable tel: link anywhere on the page**,
   despite a printed phone number 519-966-0930 (this is the addendum's "read the tel: href as
   well as the printed number" rule; here the finding is the tel: href's ABSENCE, not a
   mismatch).

7. **`communitysupportcentre.ca`** — real browser navigate → rendered DOM is literally
   "MAINTENANCE MODE / We are working hard to bring you a new experience! / WordPress Appliance -
   Powered by TurnKey Linux" (confirmed via `get_page_text`, this is the actual painted page, not
   a comment). Then tried the WordPress REST API directly with `curl`:
   `wp-json/wp/v2/pages?per_page=100` → 200, full JSON, 44 pages enumerated including
   `carelink-health-transit` (modified 2026-09-10T16:48:04), `carelink-fillable-form` (modified
   2026-09-10T14:29:37), `day-services`, `in-home-support`, `foot-care-2`, `visiting-social`,
   `congregrate-dining`, `contact-us`, `firstresponse`, `compassion-care-community-program`,
   `meal-on-wheels`. Fetched content for 11 of these slugs individually
   (`?slug=<slug>&_fields=id,slug,link,modified,content`), wrote each to its own JSON file in
   scratch, then stripped Divi (`et_pb_*`) shortcodes and HTML tags with a small Python script to
   get clean readable text. This is the sweep's strongest "renders elsewhere, not gone" find —
   the task brief explicitly asked for this distinction and this is the clearest instance of it.
   Wrote up CareLink Health Transit and Day Services as candidates; read but declined to write up
   Foot Care, Congregate Dining, Visiting & Social, In-Home Support, Community Navigation Support
   (`firstresponse`) as candidates — all read as generic seniors/social programming without a
   disability-specific hook clearing the six-test bar (recorded in "what I could not settle").
   `meal-on-wheels` and `compassion-care-community-program` were fetched (JSON on disk in scratch)
   but not read/summarized — self-imposed cap, ran out of time budget on this host.

8. **`caldwellfirstnation.ca`** — real browser navigate to both
   `/medical-transportation.html` and `/caldwell-medical-enhancement-program.html` → both
   resolve to the SAME Weebly member login page (title "Log In", body "Log In | Register / Reset
   password / Log in"). No content beyond the login form on either URL — genuinely gated,
   confirmed by a real browser (upgrades Phase A's curl-based "Reset password stub" finding to a
   browser-confirmed absence).

9. **`kingsville.ca/resident-services/community-grants-and-subsidies/rec-for-all/`** — real
   browser LOADED-OK. `get_page_text` (innerText-based) captured the visible page including FAQ
   QUESTION text but NOT the answer text (collapsed accordion). `javascript_tool` scan for leaf
   DOM nodes containing "ODSP|disab|income|eligib" (bypassing visibility via `textContent`)
   surfaced the hidden FAQ answers, including "Proof of Ontario Works (OW) or Ontario Disability
   Support Program (ODSP) benefits" as an accepted income document, and the 10%/50% co-pay
   split by program. This is a direct demonstration of the accordion gap between `get_page_text`
   (respects CSS visibility) and `textContent` harvesting (does not) — worth generalizing: **any
   time `get_page_text` shows a FAQ/accordion QUESTION with no answer, re-query with
   `textContent` before concluding the answer isn't published.** Also harvested the "Rec for All"
   PDF form link (govstack CDN) via `javascript_tool` href scan, fetched with `curl` (200,
   221,115 bytes, 4 pages), extracted with `pypdf` — found the $600/child/year cap, the
   documentation list (NOA, CCB notice, GST/HST notice, Trillium notice, OW/ODSP proof), and the
   in-person/online submission steps. Not written up as a separate candidate (near-duplicate of
   Phase A's already-summarized Kingsville program) — facts recorded here for the eventual
   author.

10. **Pelee fees by-law** — `pelee.org/wp-json/wp/v2/search?search=fees` → 10 results, none the
    by-law itself (mostly unrelated pages). `?search=by-law` → 19 results, surfaced the By-laws
    page (`/municipality/by-laws/`). Real browser navigate there; `javascript_tool` href scan
    filtered for `/fee|2026-10|10-2026/i` → found `Bylaw-2026-10.pdf`, `2026-10_Consolidated.pdf`
    (the consolidated 2026 fees schedule), and an amending `2026-35.pdf`. Fetched both the
    original by-law and the consolidated schedule with `curl` (200/200, ~278KB each), extracted
    with `pypdf` (6 pages each), grepped case-sensitively for "disab|odsp|assist|subsid|waiv|
    senior|reduced|exempt|recreation" — only hit was the generic Council-discretion waiver clause
    (§3) and one "Recreational Services" section header with no disability/income clause anywhere
    near it. **Verified absence, full-document grain** (see findings).

11. **`jmccentre.ca/get-help/`** — real browser LOADED-OK, `get_page_text` captured a complete,
    un-gated enumeration of JMCC's service list (Learning & Behaviour, Autism Services, Moving
    Around, Physiotherapy, Occupational Therapy, Speech & Language, Audiology, Augmentative
    Communication, Seating and Mobility, Service Coordination & Counselling, Specialized Clinics,
    Therapeutic Recreation, Transition Services) with NO accordion gate encountered — checked for
    hidden DOM content via `[aria-expanded="false"], [hidden], .collapse:not(.show)` selectors
    and found only navigation-menu submenus (Get Information / Get Involved / Who We Are), not
    additional service content. Not written up as a new candidate — this confirms/completes
    Phase A's existing JMCC entry rather than adding a new one; no separate candidate block
    written to avoid duplicating the crosswalk's `ctc_name` row.

12. **`hdgh.org`** — `/programs-services` (guessed) → "HDGH - Error" title (404-style). `/`
    LOADED-OK; href-scanned for program/service links → found `/programsservices` (no hyphen).
    That page LOADED-OK, "View All Services" link → `/programsservices` again (same page,
    redundant nav) → actual A-Z directory is a DIFFERENT page reached via the "A-Z Listing"-style
    pattern used on the WRH sister site; on HDGH the full A-Z list rendered directly on
    `/programsservices` itself (get_page_text captured ~45 programs with one-line descriptions
    and area-of-care tags, no gate). Opened `/acquiredbraininjury` (LOADED-OK, full detail).
    Opened `/MHOutpatientPrograms` for Dual Diagnosis — here the `get_page_text` render showed
    ONLY the program title in a list, not its detail (the page uses a tab/accordion component
    where only one program's panel is "active" in the visible-text sense). Used `find` (which
    searches the accessibility tree, broader than plain visible text) to locate 5 "Dual Diagnosis"
    matches, then `javascript_tool` leaf-node `textContent` harvesting (matching
    `/Dual Diagnosis|pre-existing Developmental/i`) to pull the full eligibility/referral/cost
    paragraphs — this is the sweep's clearest accordion-trap recovery. Also harvested
    phone/fax/address leaf nodes on the same page but could NOT cleanly attribute a single
    extension to the Dual Diagnosis program specifically (multiple programs' contact blocks share
    the page and the harvesting regex was too broad) — flagged as unresolved in findings.

13. **`weharthub.org`** (linked from HDGH's A-Z listing as "HART Hub") — real browser LOADED-OK,
    full site rendered directly via `get_page_text`, no gate.

14. **`wrh.on.ca`** (Windsor Regional Hospital, the sister acute-care hospital) —
    `/Site_Published/wrh_internet/default.aspx` (guessed) → "Error" title. `/` LOADED-OK.
    `/programsservices` LOADED-OK (thin landing page) → "A-Z Listing" link → `/services`
    LOADED-OK, full A-Z directory rendered (Allied Health through Windsor-Essex District Stroke
    Centre). Read but NOT deep-dived — the list reads as acute/clinical hospital departments
    (Emergency, Cardiology, Surgery, Diagnostic Imaging) rather than disability-specific
    community programs; "Windsor-Essex District Stroke Centre" is a plausible lead, not chased
    (self-imposed time cap — recorded in "what I could not settle").

## Verified absences (grain + method, consolidated)

- `carelink.ca` — parked domain, not the CareLink Health Transit network's site. Grain: this one
  hostname. Method: real browser render, 2026-09-14.
- Pelee's 2026 Fees and Charges by-law (2026-10, consolidated + amending 2026-35) — no
  disability/income-tested recreation fee-assistance clause anywhere in the full 6-page
  document. Grain: the full by-law text as published on `pelee.org/municipality/by-laws/`.
  Method: browser href harvest → curl fetch → full-document pypdf extraction + grep, 2026-09-14.
- Caldwell First Nation's two members-portal URLs (`/medical-transportation.html`,
  `/caldwell-medical-enhancement-program.html`) — genuinely access-gated (Weebly member login),
  confirmed by real browser render, not merely a curl-level block. Grain: these two URLs only.
  Method: real browser, 2026-09-14.
- `citywindsor.ca/residents/transit-windsor/special-services` — no mention of Handi-Transit
  anywhere in the DOM including HTML comments (`outerHTML` regex scan). Grain: this one page.
  Method: real browser + `javascript_tool` full-source regex, 2026-09-14.
- Handi-Transit's healthline record (`id=40609`) has NO `tel:` href for its printed phone number
  (checked `a[href^="tel:"]` — empty array). Grain: this one record. Method: real browser +
  `javascript_tool`, 2026-09-14.

## Tooling notes worth recording for future modality agents on this area

- **`get_page_text` (innerText-based) silently drops accordion/tab panel content that is present
  in the DOM but not the "active" panel.** Two independent confirmations this sweep: Kingsville's
  Rec for All FAQ (questions rendered, answers didn't) and HDGH's Dual Diagnosis program (title
  rendered in a list, full detail didn't). The fix used both times: `find` to locate the node
  (searches the full accessibility tree) or a targeted `javascript_tool` `textContent` harvest
  keyed on distinctive phrase matches — NOT clicking through UI, which is slower and was not
  needed either time.
- **A "MAINTENANCE MODE" splash on a WordPress site does not mean the REST API is gated.**
  `communitysupportcentre.ca`'s public face is a maintenance placeholder but `/wp-json/wp/v2/
  pages` returns full, currently-edited content (modified timestamps within days of this sweep).
  This is the single highest-value technique used this sweep — always try `wp-json` before
  concluding a WordPress site's content is inaccessible, maintenance mode included.
- **`carelink.ca` being a parked "coming soon" domain, not a bot-wall, is a correction to this
  task's own host hypothesis** — worth flagging back: the modality brief characterized it as
  "bot-walled"; a real browser shows it is simply an unregistered/unused domain unrelated to the
  three real CareLink agencies.

## Tool-call count and timing

Approximately 70–80 tool calls this session: ~25 browser tool calls (navigate/get_page_text/
find/javascript_tool/read_page/computer), ~30 Bash calls (curl fetches, pypdf extraction, grep),
2 WebSearch calls, 1 ToolSearch call (to load WebSearch/WebFetch), plus the initial file reads.
No sub-agents spawned — the task did not warrant splitting (every target was a small, single-host
investigation better done directly by the lead than coordinated across agents). Ran for roughly
the equivalent of a full investigative session; did not hit any host-level block requiring a
client rotation beyond "curl → browser" (no host needed `r.jina.ai` or `curl --http1.1` in this
modality's sweep — the interstitial-clearing browser wait was sufficient every time a plain
fetch would have failed).

**I did not run out of search** — 2 WebSearch calls total, well under any per-agent-tree budget
concern; most of this modality's work used direct browser navigation, `javascript_tool` DOM
harvesting, and `curl`+`pypdf` for PDFs, none of which consume WebSearch budget.

## Self-imposed caps / truncations

- Did not fetch/summarize CSC's `meal-on-wheels` or `compassion-care-community-program` REST
  content (JSON saved to scratch, not read).
- Did not fetch CSC's `carelink-fillable-form` page content (linked PDF/form embed, not chased).
- Did not independently re-verify Windsor's s.357(1)(d.1) "Extreme Poverty or Sickness" relief
  (Phase A's finding, not re-sourced by this modality).
- Did not deep-dive Windsor Regional Hospital's A-Z service list beyond skimming it (acute/
  clinical, lower expected yield than HDGH's community-outpatient list).
- Did not reach Viamonde's zone-de-fréquentation page or Providence's county school-list
  enumeration (still open from Phase A).
- Did not phone Handi-Transit (519-966-0930) to resolve the LaSalle eligibility contradiction —
  out of scope for a browser-only modality.
- Did not click into the Caldwell Weebly login form to test any recovery/guest-access path
  (would be a fair-use/security boundary question, not attempted).
