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

---

# ══ SUB-AGENT A — RETURN, DECLARED ══
**`07_browser_sub_tvcc2.md`. Model named `opus` explicitly. One level deep, no children.
⭐ IT ANSWERED THE QUESTION.** Findings written up in `07_browser.md` above; this is the method
record and the corrections it produced.

## Scale of the leg
**272 live sitemap URLs fetched and bodies read → 142 distinct document links → 134 first-party
`tvcc.on.ca` PDFs, ALL downloaded and full-text-grepped**, plus **423 archived PDF captures** from
Wayback CDX. Grep terms went well beyond the obvious: `strathroy | albert st | n7g | 245-0999 |
middlesex | caradoc | glencoe | mount brydges | parkhill | ailsa craig | newbury | wardsville |
melbourne | komoka | delaware | lucan | thorndale | dorchester`. **24 of 134 carried a hit.**

## ⚠⚠ A CORRECTION TO THE FINDER BRIEF'S OWN ⭐ RULE — the media-layer scan is NOT universal
The brief says: *"⭐ DRUPAL MUNICIPAL SITEMAPS HIDE THE ENTIRE DOCUMENT LAYER… HEAD-scanning
`/media/<N>/download` indexed 2,460 files including 485 PDFs in about two minutes."* My task brief
repeated it as the primary technique for this job. **It FAILED here, and the failure is instructive:**
- `/media/<N>` scanned **N = 1…2,600**: only **151 media entities exist**, all N ≤ 151, and
  **`/media/<N>/download` is not enabled on this site — 404 for every N.**
- Of the 151, **only 3 are PDFs** (two org charts and the QIP); the rest are photos and YouTube
  oEmbeds.
- **On THIS Drupal site the documents are legacy `/sites/default/files/…` paths linked from page
  BODIES** — which is why the sitemap-plus-body-scrape found all 134 and the media scan found 3.
- `/node/<N>` scanned **N = 1…1,500**: only 5 resolve (path aliases enforced); **no unpublished node
  recovered that way** — the ABS page came from Wayback instead.
⭐ **The generalised rule, which is what should propagate:** *the document layer is invisible to the
sitemap on Drupal — but WHERE it lives varies by site. Run the media scan AND scrape document links
out of page bodies; on this site only the second worked, and it produced the entire answer.*

## ⭐ `familyinfo.ca` IS NOT A 211 HOST — and this matters for the owner's decision
Established first-party rather than assumed: its own `<head>` and footer read **"author:
thehealthline.ca"** and **"© thehealthline.ca Information Network"**, and its records **share an ID
space with `southwesthealthline.ca`** (TVCC = id 14803 on both). It is the **London & Middlesex
instance of the healthline family** — i.e. **exactly the replacement class the finder brief
approves**, not a banned host. Its `robots.txt` carries **no `User-agent: *` rule and no ClaudeBot
rule**; only ~30 named SEO/scraper bots are denied. ⚠ Sub-agent B independently reached the same
conclusion about `familyinfo.ca` on the community-guide leg. **Two agents, same finding, different
routes — worth propagating to the wave, because "it has a 211-ish shape" is not the test.**

## Blocks, and how they were handled
- **`/resource/abs-locations`** — live **Drupal 403 unpublished node** (the predecessor's outstanding
  item). **Recovered in full** from Wayback `20250906032657id_`. ⭐ **This was the single highest-value
  recovery of the leg** and it produced the negative answer on Autism & Behavioural Services.
- ⚠ **The Internet Archive REPLAY layer intermittently returned a 503 "Internet Archive services are
  temporarily offline" page during this run, while the CDX API stayed up throughout.** The key record
  loaded on the **third** attempt. **A single 503 from `web.archive.org/web/…` is not evidence the
  capture does not exist — re-try, and check CDX separately.** New trap for the shared list.
- **`southwesthealthline.ca`** — alphaListing enumerated in full, **84 records, single alphabetical
  run** (⚠ the brief's two-alphabetical-runs trap was checked for and is **not** present here).
  **Exactly one TVCC record**, London address, *"Area Served: Southwestern Ontario"*, **no Strathroy
  site record.** So the index leg could not have supplied the answer either.
- ⚠ **A live-data discrepancy that settles which TVCC source is newer:** `/maps-and-directions` gives
  **Stratford 59 Lorne Ave E**; the recovered ABS page gives **two different Stratford addresses**
  (240 Graff Ave; 35 Waterloo St N). **`/maps-and-directions` is the newer surface**, which
  strengthens it as the current source for the Strathroy address.

## The honest residue
The **per-site clinic schedule for 114 Albert St remains unpublished** — now confirmed across
**four** independent surfaces (TVCC's sitemap · TVCC's own site search · the healthline family ·
TVCC's seven live careers postings, **every one of which states "The designated office for this
position is/will be London"**). ⚠ The careers finding is **not** evidence of absence of service; it
is recorded because it is the fourth surface checked and it came up empty. **The closing move is a
call to 519-245-0999. Not made.**

⚠ Per the brief's rule that **delegated work outlives the agent waiting for it**: this return was
**read off the file on disk**, which the sub-agent had been writing and re-saving throughout, rather
than waited on. That is the whole reason the early-write rule exists, and it is the second time in
this area it has paid for itself.
