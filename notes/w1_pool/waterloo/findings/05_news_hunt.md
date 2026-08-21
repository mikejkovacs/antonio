# Waterloo — 05_news hunt record
AGENT: **Opus (claude-opus-5)**. STARTED 2026-08-21. **STATUS: COMPLETE.**
(This modality was interrupted by a host usage limit mid-run; `05_news.md` survived because of the
write-early rule. This record was completed in the resumed run, also **Opus**, which finished
Thread 4 and closed the file.)

## Sub-agents — DECLARED, and BOTH FAILED TO LAUNCH
I attempted **2 sub-agents, one level deep, model named explicitly as Opus on BOTH spawns**, in a
single parallel block:
- **Sub-agent A (Opus)** — the seven lower-tier municipalities' councils via the eSCRIBE POST
  search (script handed over verbatim), tasked to settle the Woolwich Elmira sidewalk
  discontinuation and the North Dumfries/Woolwich tax-deferral front-door divergence, plus
  lower-tier grant-recipient lists and AAC business. Output file
  `findings/05_news_subA_lowertier.md`.
- **Sub-agent B (Opus)** — the local press + provider-own news surfaces, tasked to recover the
  404'd "Ontario Works benefits will be changing" item from Wayback CDX, re-verify CWSDS
  post-strike, and sweep The Record / CBC KW / Woolwich Observer / township papers. Output file
  `findings/05_news_subB_press.md`.

**BOTH RETURNED THE SAME HARNESS ERROR, immediately and identically:**
`Concurrent subagent limit reached. You can run 20 subagents at once. Do not retry.`

This is a **tree-wide resource ceiling** (other W1 finders were running concurrently), not a
refusal and not a failure of the briefs. Per the error's own instruction I did not retry. **No
sub-agent ever started, so there is nothing of theirs on disk** — I checked
`findings/05_news_subA_lowertier.md` and `findings/05_news_subB_press.md`: neither exists.
**I did their scope myself, solo.** Coverage consequences are stated at the end of this record.

---

## ⛔ THE 211 STOP — what it cost this modality, stated rather than absorbed

I did not touch `211ontario.ca`, `211central.ca`, `211centralsouth.ca`, `cneo-nceo.ca`,
eMentalHealth or eSantéMentale, and I did not look for an unprotected endpoint behind their gates.

**What it cost, specifically for a NEWS/what-changed modality:** the 211 family is the only index
that carries a **`last updated` date per record**, so it was the cheap way to notice that a body
had gone quiet. Without it, every currency judgement in this file had to be made from a
first-party dated artifact — a council report, a by-law passage clause, a `wp-json` `modified`
field, a Wayback content digest. **That is a better standard and a much more expensive one**, and
it is why this modality leaned so heavily on eSCRIBE and `wp-json`. **Nothing in this file rests on
a 211 record.** The recall loss is real but it is smallest here of any modality: news is
event-shaped, and events surface in council business and press, not in a directory.

---

## THE INSTRUMENTS THAT DID THE WORK

### ⭐ eSCRIBE hidden POST full-text search — the single highest-yield instrument in this modality
`https://pub-<host>.escribemeetings.com/GetSearchData.asmx/GetSearchMeetingData`.
⚠⚠ **The brief says the GET form returns a convincing `iTotalRecords:0` while a hidden POST
full-text search returns real results. Confirmed, and here is the exact shape**, because the brief
did not carry it and the wrong shape returns **HTTP 500**, which reads like a dead endpoint:

- It is **NOT** a JSON body. It is a **legacy DataTables 1.9 server-side POST**,
  `Content-Type: application/x-www-form-urlencoded`. A JSON payload 500s every time.
- Required fields: `sEcho=1`, `iColumns=1`, `sColumns=`, `iDisplayStart=<n>`,
  `iDisplayLength=<n>`, `mDataProp_0=`, `sSearch=`, `bRegex=false`, `sSearch_0=`, `bRegex_0=false`,
  `bSearchable_0=true`, then the custom params **`searchText=<phrase>`**,
  `filterbyMeetingTypeIds=`, `filterbyMeetingTypeNames=`, `filterByDate=`,
  `filterByMeetingDocumentTypes=`, `filterByExtensions=`, `filterByLanguage=`,
  `includeConflicts=false`, `includeComments=false`.
- Headers: `X-Requested-With: XMLHttpRequest`, a browser `User-Agent`, and a `Referer` on the
  portal host.
- **How I recovered the shape** (worth reusing): fetch the portal home page, `grep -n
  'GetSearchMeetingData'` → **exactly one hit, line 4316**, inside a `$('#searchTable').dataTable({…})`
  config with `"sServerMethod": "post"` and an `fnServerParams` callback that `aoData.push`es the
  nine custom names verbatim. **The parameter list is readable off the delivered HTML; no browser
  and no search budget needed.**
- Script written to `scratchpad/wl_parent/wl_parent_escribe.py` (**namespaced per agent**, per the
  brief — a sibling silently overwrote another agent's helper this wave).

### ⭐ Wayback CDX with a URL-substring filter — how the retired documents came back
`https://web.archive.org/cdx/search/cdx?url=<domain>&matchType=domain&output=text&collapse=urlkey&limit=40000&fl=timestamp,original,statuscode&filter=original:.*<substring>.*`
⚠ **`curl` MUST be given `-g`.** A character class such as `[Dd]` inside the filter is parsed by
curl as a URL globbing range and the call dies with `curl: (3) bad range in URL position 173` —
which looks like a malformed query, not a quoting problem. Use `.*iscretionary.*` and `-g`.
⚠ **A narrower CDX query returned an nginx `504 Gateway Time-out`** earlier in this run. **A 504 is
a timeout, not an absence.** Had I read it as "no snapshots", Thread 2 would still be unread.

### `pypdf` on eSCRIBE `FileStream.ashx` packages
Every merged agenda package extracted cleanly. Largest handled: **DocumentId 18227 at 25,193,414
bytes / 42 pages**, and **DocumentId 13152 at 377 pages / 645,335 chars**. `WebFetch` reports these
as corrupted binary; `curl -sL --compressed` + local `pypdf` is the route.
⚠ **`FileStream.ashx?DocumentId=2328` returned HTTP 404 with a 913-byte HTML body** while its
sibling `2508` from the same meeting returned the real 2.6 MB PDF. **Document IDs listed in a
search result are not all live** — check each, and do not read one 404 as the meeting being absent.

---

## SOURCES AND QUERIES — INCLUDING THE EMPTY ONES

### eSCRIBE, `pub-regionofwaterloo` (corpus bound established empirically: **2022-05-10 → 2026-08-26**, by paging `"Land Acknowledgement"` to 849 document hits across 229 distinct meetings)
| phrase | iTotalRecords | outcome |
|---|---|---|
| `"discretionary benefits"` | **6** (4 meetings) | all four read; SPBC 11 Dec 2024, SPB Sub-cttee 11 Sep 2024, SPBC 8 Nov 2023, CHS 7 Feb 2023 |
| `"discretionary benefit"` | **7** (2 meetings) | SPBC 18 Nov 2025, SPBC 11 Dec 2024 |
| `"Adult Emergency Dental"` | **10** (3 meetings) | ⭐ surfaced **CHS 11 Aug 2026** — the current report |
| `"Denture and Discretionary"` | **3** (2 meetings) | same |
| `"Emergency Assistance"` | **2** (1 meeting) | CHS 7 Feb 2023 |
| `"dentures"` | **0** | — |
| `"eyeglasses"` | **0** | — |
| `"vision care"` | **0** | — |
| `"prosthetic"` | **0** | — |
| `"hearing aids"` | **0** | — |
| `"funeral and burial"` | **0** | — |
| `"maximum of $"` | **0** | — |
| `"98-048"` | **0** | and **0** at Kitchener, Cambridge, Wellesley, Wilmot, Woolwich |
| `"tax relief"` | 3 (2 meetings) | both the optional **small-business** subclass; nothing disability-gated |
| `"low income disabled"` / `"Low Income Disabled"` / `"tax relief program"` / `"deferral of taxes"` / `"Section 319"` / `"reassessment cycle"` / `"postponed the reassessment"` | **0** each | — |
| `"tax deferral"` | 2 (1 meeting) | April 2025, DC-deferral/tariff context, not the programme |

### eSCRIBE, lower tiers
- `pub-woolwich`: `"sidewalk snow"` → **83 document hits / 35 meeting groups**; `"snow clearing"` →
  **94 / 40**; ⚠ **`"sidewalk plowing"` → 0.** The term of art is "sidewalk snow clearing" and a
  single-phrase probe would have missed the Elmira decision entirely.
- `pub-cambridge`: `"tax deferral"` → 2; `"25-019-CRS"` → 8 hits / 3 meetings.
- `pub-kitchener`: the Aug 2024 Finance and Corporate Services package (DocumentId 19542, 72 pages).

### `regionofwaterloo.ca` (Umbraco / uSkinned, **not** GovStack — note `/umbraco/` in the delivered JS)
- `sitemap.xml` → **HTTP 200, 37,863 bytes, 1,249 URLs**, `lastmod` on the root **2026-06-16**.
  **187 of the 1,249 are `/media-manager/media-pages/…`** — a document layer the sitemap *does*
  list here, unlike the Drupal case in the brief.
- **No slug anywhere in the sitemap contains "discretionary".**
- Loaded and read in full: `/programs-and-services/employment-and-financial-supports/` (200,
  35,315 b) · `/…/ontario-works/` (200, 36,868 b) · `/…/ontario-works/after-applying-for-ontario-works/`
  (200, 37,012 b) · `/programs-and-services/public-health/dental-health/` (200, 35,420 b) ·
  `/…/dental-health/access-dental-care/` (200, 39,746 b) · `/…/dental-health/public-health-dental-clinics/`
  (200, 35,782 b).
- ⚠ **`/en/…aspx` URLs 301; `/en/sitemap.aspx` returns HTTP 404 with a 61,773-byte body that looks
  like a perfectly normal page.** The **inverse** of the blocked-200 trap: here the *body* is
  reassuring and the *status* is the truth. Read both.
- **Site search is Cludo**, `customerId 868` / `engineId 9788` (off `data-cludo-customer-id` /
  `data-cludo-engine-id` on `/search`), config in `/scripts/GOV/cludo-search.js`. The REST endpoint
  `https://api.cludo.com/api/v3/868/9788/search` **401s** on `Basic base64(868:9788)` —
  **the engine KEY is not the engine ID.** ⚠ **Left as a live lead for a browser-capable agent:
  read the real `Authorization` header off the network panel once and the whole site becomes
  enumerable at zero WebSearch cost.**

### Retired Region hosts
- `http://communityservices.regionofwaterloo.ca/…` → **301** (alive, redirects; no longer serves).
- `http://socialservices.regionofwaterloo.ca/…` → **301** (same).
- Wayback CDX `filter=original:.*iscretionary.*` over the whole `regionofwaterloo.ca` domain →
  **200, 385 bytes, exactly 10 rows.** Ten `discretionary` URLs in the domain's entire history.
  Best of them retrieved and read in full: `2016-ODSP_Discretionary_List_for_Website.pdf`
  (**200, 43,770 b, 1 page**).
- Wayback CDX on the retired news module `regionofwaterloo.ca/Modules/News*` → **1,500 rows,
  1,430 `newsId` URLs, 1,425 status 200**; the pool's dead `newsId=02a718dc…` had exactly one
  snapshot, `20240126200626`, status 200, **112,631 bytes** — Thread 2.

### Provider / press surfaces
`eafwr.on.ca` (`wp-json`, several posts + the `dspac` tag archive) · `sunbeamcommunity.ca` ·
`kwhab.ca` · `woolwich.ca` news · `cambridgetoday.ca` (**403 to WebFetch, LOADED-OK through
`r.jina.ai`**) · `cbc.ca/news/canada/kitchener-waterloo` · CWSDS own News page.

---

## VERIFIED ABSENCES ASSERTED IN THIS FILE — each with grain, method and source

1. **No per-item maximum for Waterloo Region discretionary benefits is published on the open web.**
   *Grain:* the Region as CMSM, i.e. all seven municipalities, in the present tense.
   *Method:* (a) eSCRIBE POST full-text enumeration of Regional Council business over a corpus
   bounded empirically at 2022-05-10 → 2026-08-26 — all four `"discretionary benefits"` meetings
   retrieved and read, and seven item-name probes returning 0; (b) full `sitemap.xml` enumeration
   of the live site, 1,249 URLs, no `discretionary` slug, and the three prose pages that name the
   benefit family read in full; (c) Wayback CDX over the entire domain history, 10 URLs, all
   inspected. *Source's own words:* the Region's 2016 list says **"Maximum amounts and limits
   apply"** and then does not state them.
   ⚠ **This is "no programme SCHEDULE is published", NOT "no help is available"** — the benefit
   demonstrably runs, at $1.115M in 2026. **The distinction is the whole point.**
   ⚠ **Weakened, and I say so:** the eSCRIBE corpus starts in 2022 and cannot speak to 2001–2022,
   and the Cludo endpoint remains unenumerated.
2. **Regional Council has not discussed By-law 98-048 or the low-income senior / low-income
   disabled tax relief programme at any public meeting on its eSCRIBE portal between 10 May 2022
   and 26 August 2026** — more than four years of silence on the Region's only region-wide,
   disability-gated municipal benefit. Also **0 hits at each of Kitchener, Cambridge, Wellesley,
   Wilmot and Woolwich.** *Method:* POST full-text enumeration, corpus bound established first.
   ⚠ **Silence in council is not dormancy in administration** — a programme run by five area
   treasurers under a standing regional policy generates no Council business while running
   normally. This absence is about the RECORD, not about the programme.
3. **The Region of Waterloo runs no disability-specific grant stream and no grant stream that pays
   an individual** — asserted in the body of `05_news.md` with its own grain and method.

---

## THE FIVE OPEN THREADS THIS MODALITY INHERITED — DISPOSITION

| # | thread | verdict |
|---|---|---|
| 1 | Is the tax deferral dormant because Ontario's reassessment has been postponed since 2016? | ⚠ **HALF-SETTLED.** The freeze is REAL, CURRENT and INDEFINITE (first-party, `COR-CFN-26-002`, 7 Apr 2026). Whether a deferrable amount arises is a **genuine contradiction between two live documents** — the policy is reassessment-anchored, the live application forms are previous-year-anchored. **NOT resolvable from the web. Needs one phone call to an area-municipal treasurer.** Row-writing instruction given in the body. |
| 2 | The 404'd *"Ontario Works benefits will be changing"* item | ✅ **CLOSED.** Recovered via Wayback CDX, read in full: it is dated **13 November 2012**. It is **not** a current change. Its residual value is that it names four discretionary-benefit ITEMS and a delivery partner. **Recommend the pool retire this lead.** |
| 3 | Are By-law 98-048's 1998/2001 thresholds still administered as written? | ✅ **SETTLED AS A NEGATIVE** on the council record (zero hits, six portals, four years) — which **corroborates** the sibling file's finding that the operative text self-dates to 27 June 2001 and three municipalities serve it identically. **The administration question is the same phone call as thread 1.** |
| 4 | The current discretionary-benefit schedule WITH AMOUNTS | ⚠ **IMPROVED, NOT CLOSED.** Item list recovered first-party (2016, better-grained than the 2019 KPMG report); envelope dated twice and it has **more than halved** ($2.360M 2023 → $1.115M 2026, ⚠ non-identical line scope); a **live dollar income table** and a **dated 1 Jan 2026 eligibility change** found on the Public Health dental pages. **Per-item maximums are not published.** Verified absence recorded above. |
| 5 | Woolwich has discontinued Elmira sidewalk clearing from winter 2026-27 | ✅ **CLOSED AND CORRECTED.** Not "will be discontinued" — **already discontinued in law**: report **IS18-2026**, **By-law 39-2026**, *"FINALLY PASSED AND ENACTED this 23rd day of June, 2026."* Recovered with the surviving exemptions, the levy amounts ($310,000 + $150,550 deficit; $133.68/household average), the reason (405 complaints vs 14), and the successor contractor. ⚠ **Plus an UNFILLED PROMISE** — the Mayor has publicly committed to identifying supports for residents who cannot clear their own sidewalk, and the Township has not yet published what they are. **And a live Council direction to engage ALL settlements on sidewalk snow clearing** → a row needs a re-verification trigger at the Spring 2027 tender. |

---

## WHAT I COULD NOT SETTLE (handed forward)
1. **Per-item discretionary-benefit maximums.** Phone 519-883-2100 — option 1 (adult
   dental/discretionary), option 3 (ODSP discretionary list).
2. **Whether the $2.360M → $1.115M fall is a real cut or a line-scope change** (the 2023 line also
   included Adult Emergency Assistance; the 2026 line does not). **Do not present it as a cut.**
3. **The Cludo `Authorization` key** for `api.cludo.com/api/v3/868/9788/search`. One browser call.
4. **Whether the 2016 ODSP list's three most perishable lines still hold** — the `$100 mobility-aid
   deductible`, the Lutherwood last-month's-rent referral, the Empower Cleaning bed-bug contact.
5. **Golf Fore Life's age bounds** (dementia programme, no age floor or ceiling published — the
   0–65 population bound is untested).

## Tool-call count, runtime, search budget
- **Approximately 95 tool calls across both runs** — ~55 `curl` fetch/probe batches, ~14 eSCRIBE
  POST queries, 8 local `pypdf` extractions, ~12 extractor/grep passes, 2 failed sub-agent spawns,
  and the file writes.
- **I did NOT run out of search.** ⚠ Notably, **I used ZERO WebSearch calls in the resumed run** —
  Thread 4 was closed entirely on `sitemap.xml` enumeration, the eSCRIBE POST endpoint, Wayback
  CDX and local PDF extraction. The earlier run's WebSearch use was modest and is folded into the
  tree total. **Search was never the limiting factor in this modality; the limiting factor was the
  host usage limit that killed the first run.**
- **Coverage consequence of the two sub-agents never starting:** the **local press leg is thin**.
  The Woolwich Observer, the New Hamburg Independent, the Ayr News and the Wellesley/North
  Dumfries township papers were **not swept**, and CBC KW / The Record were reached only where a
  provider-side lead pointed at them. **A news sweep of the four township papers is the single
  biggest unworked surface in this modality**, and it is exactly where a small township programme
  change would be announced and nowhere else.
