# london — `07_browser` hunt record
Started 2026-08-21 by the browser finder (Opus); **continued and completed by the FINISHER agent
(Opus) the same evening after a usage limit killed the original.**

## Original leg (browser finder) — what it established
- Read `00_finder_brief.md` in full.
- ⭐ **`london.ca` opened**: HTTP 200 in a real browser, title `Home | City of London`.
  Platform **Drupal** (Simple XML Sitemap). `/sitemap.xml` is an INDEX with 2 pages →
  **3,568 URLs enumerated** (the brief predicted ~3,570 ✅). `/robots.txt` 200, 2,515 b.
- ⚠ `/wp-json/` → **403 Akamai "Access Denied", 375 b** — expected; it is not WordPress.
- ⚠ `/media/1/download` → **404 carrying 198,514 bytes of Drupal chrome** — a live instance of the
  brief's big-bodied-404 trap. **A byte-floor check would have passed it.**
- Three candidates written up in `07_browser.md`: **Ontario Renovates** (London **and** Middlesex),
  **Financial Assistance for Program Activity Fees** (council policy CPOL.-140(b)-200), and the
  **Income Related Transit Pass Program**. Plus a "pending read" list off the sitemap.
- **Sub-agent spawned: 1 — `07_browser_sub_tvcc.md`, model Opus, one level deep.** It confirmed
  TVCC's Strathroy site from `/maps-and-directions`, recovered the **Feb-2024 temporary move** from
  Wayback, established that **`tyketalk.com` 302s to `tvcc.on.ca/tyketalk`**, distinguished
  **Drupal's unpublished-node 403** from bot-blocking, and enumerated **1,632 sitemap `<loc>`s with
  ZERO containing "strathroy"**. ⚠ **It died holding a live lead: ~346 ARCHIVED PDFs it was about
  to download and grep.**

## Finisher leg — what I added
- ⚠⚠ **METHOD CORRECTION, both sides quoted (see `07_browser.md` addendum):** london.ca is
  **UA-gated, not browser-only.** A plain `curl --compressed -A '<Chrome UA>'` returns **200 /
  37,558 bytes of real policy text**. The original file's "user-agent gated" diagnosis was right;
  the task brief's hardening of it into "effectively browser-only" was not.
- ⭐⭐ **Closed clause 4.11** — *"Applicants currently receiving Ontario Works (OW) or Ontario
  Disability Support Program (ODSP) benefits are **automatically eligible**."* This is the row's
  strongest disability hook and it was the file's largest ⏳.
- ⭐ **Closed the appeal terms (4.18–4.19)**, including *"**Appeal decisions will be considered
  final**"* and the *"first-come, first-served… until it is exhausted"* funding rule (4.14).
  Currency: **Last modified 2024-04-09.**
- ⭐ **Read the one URL in 3,568 containing "disab"** — recovered a **City-published, dated
  disability statistic (102,650 / 26.8% of Londoners 15+)** ⚠ **with a mis-cited source the City
  itself got wrong ("2017 Canadian Census" — it is the 2017 Canadian Survey on Disability)** — and
  surfaced **AboutFace** and **ATN**, of which **AboutFace is new to this entire sweep** (lead, not
  candidate; no own-site leg done).
- ⚠ **EMPTY:** `/living-london/transportation/transit-subsidy-program` → **404 with 198,711 bytes**,
  and ⚠⚠ **the 404 template stamps its own "Last modified: Tuesday, October 06, 2020"** — any
  scraper harvesting dates from london.ca would record that date for every dead URL. **New trap,
  handed to the wave.**
- ⏳ **Still open:** whether ODSP auto-qualifies for the **Income Related Transit Pass**. Same
  administering desk (519-661-5910) as the recreation policy, **different instrument — not
  generalised.**

## Sub-agent A of the finisher run — DECLARED
**`07_browser_sub_tvcc2.md`, model named `opus` explicitly, one level deep, forbidden to spawn.**
Asked to resume the dead TVCC sub-agent **exactly at its live lead** — rebuild the archived-PDF
set by BOTH routes (Drupal `/media/<N>/download` HEAD-scan **and** Wayback CDX), grep every PDF for
`strathroy` / `Albert St` / `N7G` / `245-0999`, recover the Drupal-403 unpublished node
`/resource/abs-locations` (**ABS = Autism & Behavioural Services**) from Wayback, and fall back to
annual reports, board minutes, OAP/AccessOAP provider lists and the **old standalone `tyketalk.com`
Wayback site**. Instructed: if it is still unpublished, write a **verified absence at a stated
grain** and say the closing move is a call to **519-245-0999** — **do not manufacture a service
list by inference.** **It wrote its file early and re-saved throughout** (confirmed on disk during
the run). **Its return is recorded at the end of `08_axes_hunt.md`.**

## "I ran out of search"
**NO.** The finisher leg on this modality used **zero WebSearch** — everything was direct URL
probing with a browser UA plus the already-enumerated Drupal sitemap.

## Tool-call count
Original leg: not recorded before it died (its file was written early, which is why any of it
survives). Finisher leg on this modality: **~8 calls.**
