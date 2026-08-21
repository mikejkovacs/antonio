# durham — 07_browser HUNT RECORD

Model: **Opus (claude-opus-5)**. Modality: real browser (`mcp__Claude_Browser__*`) plus the
fetch instruments that turned out to beat it.
Started 2026-08-21; **round 1 terminated by a usage limit**; **RESUMED and CLOSED** the same day.

## Sub-agents (both **Opus / claude-opus-5**, model named explicitly on the spawn, one level deep,
## neither permitted to spawn further)
| sub-agent | asked for | returned | tool calls | WebSearch |
|---|---|---|---|---|
| `07_browser_sub_lakeridge` (round 1) | the `lh.ca` relaunch + the `durham.ca` document layer | **Section 1 COMPLETE** — the repoint table, 4 repointed / 0 gone / 0 blocked, 20 legacy `/en/ourservices/*.asp` paths mapped, ~19 candidates. **Section 2 (`durham.ca` document layer) still says PENDING.** | not reported (terminated) | 0 |
| `07_browser_sub_rec` (round 2) | Oshawa Kicks · Pickering FC · Born This Way · Abilities Centre programme layer | **all four CLOSED**, ~11 candidates, 8 corrections to `06_snowball` | **59** | **0** |

## THE WORK LIST — final disposition of every named item
| # | item | CLASSIFICATION | closed? |
|---|---|---|---|
| 1 | **Grandview Kids `/inclusive-recreation/`** | ⛔ **STILL BLOCKED — a genuine WordPress password gate**, browser-verified: the `<article>`'s entire text is *"This content is password-protected."* **NOT a render failure and not abandoned** — `wp-json` gives `"protected":true`, `modified: 2026-08-18`, three days before the sweep; Wayback CDX returns `[]`, so it has **never** been public. | ✅ **classified**; the programme itself was confirmed and **dated** by another route (a 2026-02-23 job posting proving it is staffed **March–September 2026**). The page's own contents remain unread and are recorded as unread. |
| 2 | **Oshawa Kicks** | ✅ **RENDERS** | ✅ **CLOSED — and the answer is a quiet ending.** "All Abilities" ran **May 26 – Aug 15 2025** ($145, Wed 7pm Sherwood, "SOLD OUT") and is **absent from the 2026 offering**, on three first-party legs. ⚠ **`/allabilities` still returns HTTP 200 — a SportsEngine SIGN-IN page.** Club migrating to PlayMetrics (announced 2026-07-02). |
| 3 | **Pickering FC** | ✅ **RENDERS** | ✅ **CLOSED — the largest adapted-soccer programme in the whole Durham sweep**: 5 streams incl. **B1/B2/B3-classified blind football**, 12 dated 2026 sessions, $140/$140/$165/$145, `allabilities@pickeringfc.ca` x801. |
| 4 | **Born This Way Dance** | ✅ **RENDERS** | ✅ **CLOSED** — class list recovered (**4 levels, $80 each**, incl. *"Teen and Adult Movement"*; the FAQ's "three levels" is stale). ⚠ **The schedule was NOT obtained because it is NOT PUBLISHED — an absence of data, not a render failure.** Its host studio `hoofersperformingarts` is an **unswept surface** and may carry it (the *"sweep the HOSTS as well as the owners"* rule, flagged not walked). |
| 5 | ⚠ **Lakeridge Health `lh.ca` relaunch — repoint every deep link** | ✅ **RENDERS** | ✅ **CLOSED.** `lakeridgehealth.on.ca` **301s to `www.lh.ca` preserving the path verbatim, with NO per-page redirect map** — so every legacy `/en/ourservices/*.asp` 404s **at the new site**. Per the relaunch rule that is **"URL moved", never "programme ended"** — and it held **in every case: 4 repointed · 0 gone · 0 blocked · 1 legacy domain (`dmhs.ca`) confirmed alive.** ⭐ Best single catch: `/Intensive-Ambulatory-Program.asp` was **not ended — it was ABSORBED** into the CYFP page; a path-only check would have called it dead. ⚠ **Still UNSETTLED: the "Centre for Complex Diabetes Care" has no successor page of that name** — flagged, explicitly **not** recorded as ended. |
| 6 | **Abilities Centre programme layer** | ✅ **RENDERS** | ✅ **CLOSED** — ~25 programmes enumerated first-party. **TR in Summer: 4 blocks, Jun 29 → Aug 21 2026, M–F 9–3, FREE for DDSB/DCDSB students.** **MAP's ODSP rule, verbatim:** *"Income verification may include a Notice of Assessment, three recent pay stubs, **an ODSP Statement**, proof of CPP, or any additional proof of income."* ⚠⚠ **It is a list of ALTERNATIVES followed by *"a completed application for review"* — an ODSP Statement does NOT auto-qualify.** In person at the Welcome Desk only; **re-apply annually.** ⚠ **The assisted rate is genuinely unpublished** — MAP says only *"reduced membership fees"* against full annual **Senior $504 / General $619 / Family from $972**. |

## Still open on this modality (named, not hidden)
- **`07_browser_sub_lakeridge.md` Section 2 — the `durham.ca` document layer — says PENDING.**
  ⚠ **Partially superseded:** `08_axes` independently enumerated `durham.ca/sitemap.xml` (**2,409
  `<loc>`**) and worked its `/media/<hash>/` document layer for the ICD flyer and referral form.
  A systematic `/media/` HEAD-scan of the kind the brief describes for Drupal was **not** run.
- **`abilitiescentre.org/news`** — **JS-only: HTTP 200, 82,600 bytes, ZERO articles. NOT SOLVED.**
- Born This Way's days/times · non-DDSB/DCDSB price for TR in Summer · Abilities Centre camp fees ·
  Oshawa Kicks × Special Olympics Ontario · a Sport Durham first-party page for the Legacy Fund.

## Tooling notes
- **Tab discipline held: the browser instance was owned by ONE agent at a time and a self-created
  `tabId` was passed on every call.** No tab hijack occurred in this round. `07_browser_sub_rec`
  used **no browser at all** — `curl`, sitemaps and REST beat it on every one of its four items.
- **The 211 ban** cost this modality most on Born This Way's schedule and on the two website-less
  clubs (Durham Steelhawks Sledge Hockey, Durham Attack) — bodies reachable by NEED and by nothing
  else. **Stated, not absorbed.**
- **`durhamregion.com` remains unreachable by this user agent.** Recorded recall loss.
- **I did NOT run out of search.** Round 2 of this modality spent **ZERO WebSearch calls**.
