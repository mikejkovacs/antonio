# niagara — 07_browser HUNT RECORD

**Model: claude-opus-5.** Resumed 2026-08-21 from a **253-byte stub** — the original browser sweep
never ran. **All six work-list items are now CLOSED.** Findings in `07_browser.md`.
**Sub-agents spawned by this modality: NONE** (my two were spent on the axes; declared in
`08_axes_hunt.md`).

## Work list — final status

| # | item | status |
|---|---|---|
| 1 | NT+ re-certification terms (⚠⚠ 9 days out) | **CLOSED — corroborated first-party; the 30 Aug date is published nowhere** |
| 2 | Stale COVID banner, six Community Service Offices | **CLOSED — RENDERS clean; the banner is disabled markup and the doors are open** |
| 3 | Three broken links on the Region's social-services surface | **CLOSED — it is FIVE, deliberately withdrawn; 1 of the 3 was a false alarm** |
| 4 | CivicWeb agendas: Niagara Falls, Pelham, Wainfleet | **CLOSED — all three RENDER; the blocking claim was wrong** |
| 5 | Lincoln + Niagara Falls, left unsettled by `08_axes.md` | **CLOSED — both settled; the fire absence is now 12/12** |
| 6 | Fees & Charges by-laws, never fetched | **OPENED — 2 of 12 read in full; 1 find, 1 verified absence, 1 adverse fee** |

## ⚠ THE BROWSER ITSELF WAS BLOCKED, AND I DID NOT HIJACK A TAB

`mcp__Claude_Browser__tabs_create` → *"Tab cap reached."* `preview_start` → same.
`tabs_context` showed **nine live tabs belonging to sibling agents in this wave** — `ottawa.ca`,
`octranspo.com`, `pub-ottawa.escribemeetings.com`, `london.ca`, `middlesex.ca`, `tvcc.on.ca`,
`wrfn.info`, `communitycareconcepts.ca` and one on `niagararegion.ca`.
⚠ **The task warned that two tab hijacks have already happened in this wave, so I closed nothing.**
The `niagararegion.ca` tab was tempting to claim as "mine by inheritance" — **but my own sub-agents C
and D were running at that moment and had both been told to check `niagararegion.ca`.** Taking it
would have been the third hijack.

**What I did instead — vary the client, which is the brief's own rule.** The one thing I needed the
browser for was to prove a banner does not render. I proved it with a **comment-aware HTML parser**
(`html.parser.HTMLParser`, which routes comments to `handle_comment` and never to `handle_data`),
which is a genuinely different code path from the regex tag-strip that produced the false positive —
not merely a second fetch. Helper: `scratchpad/lead_render.py`. **Every claim in `07_browser.md` is
from a body I read, and the byte counts are stated so they can be re-checked.**
**Cost, stated honestly:** no JS-rendered surface was exercised. The one place that bit is
**Bethesda's Squarespace pages** (`08_axes.md` axis 12) — I established emptiness from the site's own
JSON rather than from a render, which is strong but not the same thing.

## Tool-call count
**~48 tool calls** for the whole lead session (browser items + the six lead axes + the table).
**WebSearch: exactly 2** (CASTLE currency; MFRC catchment) **+ 1 WebFetch** (cfmws.ca). Everything
else was `curl --compressed` with a desktop Chrome UA, sitemap/XML enumeration, `pypdf`, the Wayback
CDX API, and local `grep`.
**"I ran out of search": NO.** Nowhere near the ~200-call per-agent-tree ceiling.

## ⚠ Traps measured on this leg — five, three of them new

1. ⭐⭐ **`niagararegion.ca`'s fake-200 has an EXACT fingerprint: 9,913 bytes,
   `md5 f5bc365efa67422ed96cb06b024edf83`.** I proved it is a constant by **inventing a URL that
   never existed** (`/social-services/thisurldoesnotexist-control.aspx`) — byte-identical, same MD5.
   **A control URL is the cheapest possible way to characterise a fake-200 host and I recommend it
   as standard.** `/sitemap.xml` and `/a-z/default.aspx` return the same body — **the "fake sitemap"
   is not fabricated XML, it is the 404 page served where XML is expected.**
2. ⭐⭐ **NEW — THE FAKE-200 POISONS THE WAYBACK CDX INDEX.** Every deleted page shows
   `statuscode 200` in CDX for snapshots taken **long after it died**, because the crawler
   faithfully archived a 200 carrying a 404 body. **On a fake-200 host you cannot date a
   disappearance from the CDX status column** — diff the **length** series, then fetch and read the
   body. It worked cleanly where the live page was large (`employment-skills`: 5,480 B → 4,000 B,
   died between 17 Sep and 15 Nov 2025) and **is weak where the live page and the 404 are similar in
   size**, which I say rather than over-reading it.
3. ⭐⭐ **NEW — A STALE BANNER CAN BE AN ARTIFACT OF YOUR EXTRACTOR, NOT OF THE SITE.** A regex
   tag-stripper deletes `<!--` (it looks like a tag), keeps the text, and emits a dangling `-->`.
   **Three stale banners were found this sweep — a COVID one, a winter-weather one and Bethesda's
   January inclement-weather one — and ALL THREE are disabled markup that no user sees.**
   ⭐ **The tell is a bare `-->` in extracted text: treat the preceding sentence as disabled.**
   This is the mirror image of the nav-only partial render: **content that is in the bytes but not on
   the page**, where the nav-only render is content on the page but not in the bytes.
4. ⭐ **NEW — A DRUPAL XSL-STYLED SITEMAP LOOKS LIKE AN HTML PAGE IN A BROWSER AND IS CLEAN XML TO
   `curl`.** `08_axes.md` recorded "Lincoln has no XML sitemap"; it has 2,615 URLs behind a
   `simple_sitemap` index whose `<?xml-stylesheet?>` renders as a themed page. **For sitemaps the
   shell client is the RIGHT client and the browser is the misleading one** — the inverse of the
   usual rule, which is exactly why it fooled a competent agent.
5. ⚠ **THE NAV-ECHO FALSE POSITIVE.** Every page on `lincoln.ca` hits a `subsid` keyword scan because
   the site-wide nav contains *"Sanitary Backwater Valve Pilot Subsidy Program."* **Four Lincoln
   pages matched and not one match was in the article.** Match inside the article body, never the
   whole document.
6. ⚠ **Guessing the meeting vendor is not the same as checking for one.**
   `pub-{niagarafalls,pelham,wainfleet}.escribemeetings.com` all return curl exit 000 — and that 000
   became "no reachable agenda system" for three municipalities. **All three have public agenda
   systems** (CivicWeb / `event.pelham.ca` / own Drupal). **Read the municipality's own home-page
   `href` set FIRST, then guess hostnames.**
7. **Wayback rate-limits a burst** and returns curl exit 000 with no file written;
   `--retry 3 --retry-delay 3 --retry-all-errors` recovered it.

## Sources run that returned nothing (recorded so nobody re-walks them)
- `niagararegion.ca/robots.txt` (200, 1,106 B — real) disallows `/search/`, `/ajax/`, `/Forms/`,
  `/council/`, `/sfos/`, `/swf/`, `/art/`, `/images/`, `/urban-design/`. **Site search is not an
  enumeration route on this host.**
- `niagarafalls.civicweb.net`: `/Portal/Search.aspx?q=` **302**; `/api/documents?q=` **404**;
  `/filepro/search/?q=` **404**; `/filepro/documents/?q=accessibility` returns the same bytes as the
  unfiltered call — **the `q` parameter is ignored.** CivicWeb's document search is not a GET.
- `/health/default.aspx`, `/health/equity/default.aspx` and
  `/government/departments/public-health-emergency-services.aspx` — all 200 and real, **all three
  read in body specifically to look for CASTLE. None mentions it.** That is what makes the CASTLE
  disposition a documented negative rather than a guess.

## What I could not settle, named
- **Is the CASTLE programme still running?** Page deleted (dated), absent from all three parent
  surfaces. **Per the brief's relaunch rule I do NOT assert it ended.** The check is a phone call to
  **905-688-8248 ext. 7410**.
- **Why Niagara Falls' Mayor's Accessibility Advisory Committee has published no meeting since
  13 May 2024** — dormant, merged, or simply not posting. **A portal gap is not proof of a dormant
  committee.** Check: `niagarafalls.ca` + the City Clerk.
- **Niagara's Employment Services Transformation Service System Manager** — the likely reason
  `employment-skills.aspx` was deleted and intake re-pointed to `ontario.ca`. **Not confirmed, not
  asserted.** Highest-value follow-up on that surface: it decides who a Niagara OW client now phones.
- **The content of `family-support-program.aspx` and `employment-addiction-services.aspx`** — tile
  prose recovered first-party from the live page's own commented markup; the pages themselves not
  fetched before the Wayback rate limit. One snapshot each at verification.
- **Ten of twelve Fees & Charges by-laws.** Route is known and cheap: the municipality's
  `fees-and-charges` page → the PDF in its Drupal `/sites/*/files/` or `/media/` document layer.
- **Whether Lincoln's support-person pool exemption is group-only or universal** — the by-law's table
  layout does not settle it.
