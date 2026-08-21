# Durham — `08_axes` — HUNT RECORD

Agent: **Opus (claude-opus-5)**, parent of the category-axis modality. Started 2026-08-21;
**RESUMED 2026-08-21 after a usage limit terminated the first parent and both first-round
sub-agents mid-run.** This file is the merged hunt record for the whole `08_axes` tree.

## Sub-agents declared (all four, both rounds)

| sub-agent | model, named on the spawn | axes asked for | what came back |
|---|---|---|---|
| `08_axes_sub_stigma` (round 1) | **claude-opus-5 (Opus)** | sexuality · justice · DTC/RDSP · food security · service dogs · hospice<65 | **TERMINATED mid-run.** Delivered **hospice only** (3 candidates + 2 not-open leads + a paediatric-palliative reading). Its healthline node list and domain-probe table survived in its hunt record and were handed to the round-2 agent rather than re-run. |
| `08_axes_sub_franco` (round 1) | **claude-opus-5 (Opus)** | francophone · EarlyON specialized · condition associations · meals · volunteer transport · adapted sport | **TERMINATED mid-run.** Delivered **francophone only** — but delivered it to an unusually high bar (full enumeration of O. Reg. 272/25 and O. Reg. 398/93). Its five unwritten axes were re-assigned to me. |
| `08_axes_sub_stigma2` (round 2) | **claude-opus-5 (Opus)** | the five axes round 1 never reached: sexuality · justice · DTC/RDSP · food security · service dogs | see §R2 below |
| `07_browser_sub_rec` (round 2, browser tree) | **claude-opus-5 (Opus)** | Oshawa Kicks · Pickering FC · Born This Way Dance · Abilities Centre programme layer | see `07_browser.md` §R2 — its Abilities Centre leg is also the **adapted sport and recreation** axis's main new evidence |

**Sub-agent budget honoured: at most 2 live at a time, ONE level deep, none permitted to spawn
further, model named explicitly on every spawn.**

## The 211 ban — where it costs this modality (stated, not absorbed)
Owner decision 2026-08-21: no automated enumeration of any 211 host and no hunting for an
endpoint behind their gates. Measured in THIS area: **76% of index records carried their
disability hook only in eligibility prose**, i.e. they were reachable by NEED and by nothing
else. Per-axis cost is recorded in each axis's row of the eighteen-axis table in `08_axes.md`.
The three axes it hurts most here are **food security**, **home-delivered meals** and
**volunteer transport** — in all three the disability hook is *structurally* an eligibility
clause ("unable to leave the home", "unable to use conventional transit") and never a name, a
classification or a tag. Every absence on those three axes is explicitly downgraded for it.

## Known, recorded recall losses for this area
- **`durhamregion.com` is unreachable by this user agent.** It is the dominant local-news corpus
  for all eight municipalities. Not retried at length.
- **MSIFN's `msifn.ca` is unreachable from datacentre egress** (two independent fetchers fail at
  the origin). The live site is a different domain, `scugogfirstnation.com`.
- The 211 ban, above.

## Log

### §R1 — what round 1 left (read from disk before any new work, per the task)
- `08_axes.md` (36 KB) held axes **1, 4, 13** only, and self-flagged its own open items.
- `08_axes_sub_franco.md` (16 KB) held the **francophone** axis only — but to an unusually high
  bar (full enumeration of **O. Reg. 272/25**, 25 items, and **O. Reg. 398/93**, 296 items / 251
  live). Its five other axes were unwritten.
- `08_axes_sub_stigma.md` (12 KB) held **hospice-palliative** only. Its healthline node list and
  domain-probe table survived in its hunt record and were **handed to the round-2 agent rather
  than re-run** — that reuse is the single biggest budget saving in this round.
- **Nothing in round 1 was redone.** Where a sibling file had already met the bar (SEAC rosters,
  institutions, EarlyON's Special Needs Resourcing layer, epilepsy) I re-read it, said so, and
  added only what was missing.

### §R2 — round-2 sub-agents: what came back
- **`07_browser_sub_rec` (Opus, claude-opus-5)** — **all four work-list items CLOSED.**
  Pickering FC **RENDERS** · Oshawa Kicks **RENDERS** · Born This Way **RENDERS** · Abilities
  Centre **RENDERS**. **59 tool calls, 0 sub-agents, ZERO WebSearch calls — the entire search
  allocation returned unspent.** It also produced the round's best instrument finding (below) and
  **8 corrections to `06_snowball`, all with both sides quoted**.
- **`08_axes_sub_stigma2` (Opus, claude-opus-5)** — **all five axes closed**: candidates on
  sexuality, justice, food security; **verified absences** on DTC/RDSP form help and on a
  Durham-based service-dog body; 1 candidate on DTC via the Region's Benefits Access Hubs.
  **94 tool calls, 0 sub-agents, 4 WebSearch calls — did not run out of search.**

## ⭐ INSTRUMENTS THIS MODALITY FOUND, all at ZERO WebSearch cost
1. ⭐⭐ **`centraleasthealthline.ca/alphaListing.aspx?filter=<A-Z>&region=<slug>` is an UNCAPPED
   full enumeration.** 26 letters × 2 Durham slugs = **52 fetches, all HTTP 200 except `filter=X`
   which is legitimately empty in both → 1,914 distinct organisation/service names.** The brief's
   "identify the platform, then establish ITS cap" problem does not arise — there is no cap. This
   is how **Parkinson Canada – Durham Region** was found after six modalities missed it.
   **Recommend this become a standing instrument for every healthline area.**
2. ⭐ **A WAF that blocks page routes leaves `wp-content/uploads/` open** — confirmed on
   `communitycaredurham.on.ca`: page routes **403**, a 1,451,599-byte PDF under `/wp-content/uploads/`
   **200 to plain curl**. The whole document layer is reachable when the site is not.
3. ⭐ **`durham.ca` is Umbraco and its document layer lives at `/media/<hash>/<file>` — which the
   2,409-URL sitemap does not list.** The ICD flyer and referral form (both with real `/ModDate`
   metadata) came from there, not from the sitemap.
4. ⭐ **SportsEngine sites are `sitemap.xml`-enumerable to plain `curl`**, and
   **`parasportontario.ca/clubs` is a fully enumerable province-wide adapted-sport club
   directory** (~460 rows; Durham enumerated). **This retires the "SportsEngine needs a browser"
   blocker recorded by `06_snowball`.** — `07_browser_sub_rec`
5. ⭐ **A GraphQL endpoint behind Feed the Need in Durham's Vue single-page app enumerated all 63
   member agencies** with per-record `modifiedUtc`. The brief's *"a JS-only search box is a REST
   endpoint you have not found yet"*, paying off again. — `08_axes_sub_stigma2`
6. **`drps.ca/sitemap.xml` = 886 `<loc>`**, and `drps.ca/search/?q=…` is a JS shell returning
   **8,724 bytes for every query including a nonsense one** — so the sitemap IS the enumeration.

## ⚠ BLOCKED-200 VARIANTS MEASURED HERE — two of them are NOT in the brief's list of four
| variant | measured on | why it fools a check |
|---|---|---|
| ⭐ **NEW — Imperva/Incapsula challenge as a 200 with an EMPTY `<body>`** | `www.marchofdimes.ca` (**212 bytes**, root 953 b, `sitemap.xml` **also 212 b**) | passes status; **no "Access Denied", no "Just a moment", no Cloudflare marker**; not zero bytes. Sitemap enumeration is unavailable. `r.jina.ai` clears it. |
| ⭐ **NEW — a VENDOR-BOILERPLATE sitemap** | `victimservicesdurham.ca/sitemap.xml` — 21 URLs, **all pointing at `smartdeskcrm.com`** | a 200, well-formed XML, plausible size — and **zero of the org's real pages**. An enumeration built on it is empty and looks complete. — `08_axes_sub_stigma2` |
| **platform SIGN-IN page at a programme's vanity URL** | Oshawa Kicks `/allabilities` (**200, 3,298 b**) | the programme ENDED, and the URL still 200s. — `07_browser_sub_rec` |
| **full-chrome 404** | `ostomycanada.ca/chapters/` (**404 at 77,066 bytes**), `lh.ca` 404s at ~37 KB, `marchofdimes.ca` 404 rendered in French | clears any byte-floor. **Verify by `<title>`, never by size.** |
| **`wp-json` 200 returning raw shortcodes** (brief-listed, confirmed live) | `communitycaredurham.on.ca/wp-json/wp/v2/pages?slug=transportation` | `content.rendered` is pure WPBakery `[vc_row …][nectar_btn …]` — **a 200 with no prose at all.** The REST layer is right for `modified` dates and useless for content. |
| **soft-404 serving the homepage at `/sitemap.xml`** (round 1) | `scugogfirstnation.com/sitemap.xml` | a 200 "sitemap" that is the homepage. |

## ⚠ A TOOL FAILURE THAT READS AS AN ABSENCE — recorded because I hit it too
The system `grep` is **ugrep**, and it throws **`error: … exceeds complexity limits`** on
`.{0,120}`-style patterns over UTF-8 municipal HTML. **It exits with an error and NO matches — which
in a pipeline reads exactly like "nothing found."** I hit it twice; `08_axes_sub_stigma2` hit it
independently and found the fix (**`LC_ALL=C`**, or use Python). **An empty result from such a
pattern is a tool failure, not an absence.** Worth adding to the shared brief.

## ⚠ NAMESAKE TRAP THAT "APPEND ONTARIO" DOES NOT DEFEND AGAINST
**"Durham and District Food Bank" is in GREY COUNTY, Ontario** — not Durham Region. The brief's
rule (append "Ontario") is aimed at UK/US namesakes; **Ontario has its own internal namesake for
this area**, and appending "Ontario" makes the wrong result *more* plausible, not less.
— `08_axes_sub_stigma2`

## URLs that blocked me, and how it went
| URL / host | result | got round it? |
|---|---|---|
| `communitycaredurham.on.ca` (all page routes) | **403 Cloudflare** | ✅ `r.jina.ai` for prose; **direct curl for `/wp-content/uploads/`**; `wp-json` for `modified` dates |
| `www.marchofdimes.ca` | **200 / 212 b Incapsula challenge** | ✅ `r.jina.ai` |
| `drps.ca/search/` | JS shell, constant 8,724 b | ✅ the 886-URL sitemap is the enumeration instead |
| `ostomycanada.ca/chapters/` | **404** — **my guessed path**, recorded as a failed guess, not an absence | ❌ chapter's own page not reached; logged as an open leg |
| `vlrehab.ca` | **DNS failure — my guess** (the real domain is `visionlossrehab.ca`) | ❌ VLRC Whitby left as a LEAD, not a find |
| `marchofdimes.ca/en-ca/programs/aphasia` | genuine **"Page not found"** — **my guessed path** | ✅ the healthline gives the real one, `marchofdimes.ca/acdp` |
| `ontarioregiment.ca` | **DNS failure — my guess** | ✅ `ontr.ca` → `tankmuseum.ca` (200) corroborates the Oshawa link |
| `durhamregion.com` | **unreachable by this user agent** — the dominant local-news corpus for all eight municipalities | ❌ **known, recorded recall loss.** Not retried at length, per the task. |
| `msifn.ca` (round 1) | **HTTP 000 from two independent fetchers** | ✅ live site is `scugogfirstnation.com` |
| `dafrs.com` / Durham Family Resources | **Cloudflare-blocked to BOTH `curl` and `r.jina.ai`** | ❌ unsettled — `08_axes_sub_stigma2` |

## Verified absences asserted by this modality — the full list, each with its grain
See the **eighteen-axis table** in `08_axes.md` for the per-axis wording. **Eleven** absences, and
**three are explicitly self-downgraded**: the Friendship Centre one (the OFIFC roster renders from
a JS map, so the grain is "OFIFC publishes no Durham page", not "I enumerated all ~29 centres"),
the second-meals-provider one (grain is one letter of an A–Z listing), and every absence on axes
6, 8, 14 and 15 (the 211-ban class).

## Items left UNSETTLED and NOT closed — each with the one call that settles it
1. **Does MSIFN administer its own social assistance?** → MSIFN admin **905-985-3337** or the
   Ogemawahj Tribal Council. **Blocks shipping "Durham Region delivers OW to everyone in Durham."**
2. **The DRPS Coplogic routing defect** — both registries point at one report-type id and the
   destination is a generic incident-report page. → one browser minute, or **1-888-579-1520 press 0**.
3. **Did CCD's Assisted Transportation formally reopen?** → **1-888-255-6680**.
4. **Is Durham's PSAP T9-1-1-enabled?** — native NG9-1-1 texting is confirmed NOT live
   (DRPS, 2026-06-25); legacy T9-1-1 unconfirmed either way at the PSAP grain. → **1-888-579-1520**.
5. **Does Durham OW pay the mandatory guide-dog benefit** (O. Reg. 134/98 s.55, $84/mo on our
   Toronto row) that its own benefits page omits? → the Region's OW line.
6. **ICD's trunk phone and postal code** — three numbers, two postal codes, all first-party.
7. **The Oshawa Ostomy Association's venue** — its own record names two.
8. **Parkinson Canada – Durham's meeting locations and whether the group still meets.**
9. Plus the eight `08_axes_sub_stigma2` lists (DAFRS block · JHSD's STHS funding · DCLC "Your Way
   Forward" · CGDB catchment conflict · CNSC accountability agency · DDCC portal shell · Durham OW
   guide-dog benefit · CCD food-box eligibility).

## Budget and honesty lines
- **Tool calls: ~55 by me (this parent), plus 59 (`07_browser_sub_rec`) and 94
  (`08_axes_sub_stigma2`) — ≈ 208 across the `08_axes`/browser round-2 tree.**
- **WebSearch: I spent 1. My sub-agents spent 0 and 4. ≈ 5 across the round-2 tree.**
  Everything else was direct URL probing, sitemap/REST/`alphaListing` enumeration and PDF
  extraction. **Per-agent-tree ceiling: nowhere near it.**
- ⭐ **"I ran out of search": NO. I did not run out of search, and neither did either sub-agent.**
  This sweep is **converged on its assigned axes, not truncated.** The limits on it are the named
  unsettled items above and the two recorded recall losses (`durhamregion.com`; the 211 ban), not
  budget.
- **Runtime: roughly one session-hour for this round**, after a usage limit ended round 1.
