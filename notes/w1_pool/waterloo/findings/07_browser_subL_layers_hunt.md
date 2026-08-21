# waterloo — 07_browser subL — HUNT RECORD
Model: claude-opus-5. Run 2026-08-21, roughly 1 hour. Skeleton written before research; re-saved as work proceeded.
Sub-agents spawned: **NONE** (forbidden by my task, and none attempted).

## ⛔ 211 RECALL LOSS — MANDATORY STATEMENT
**I ran zero queries against any 211-family host** — not `211ontario.ca`, `211central.ca`,
`211centralsouth.ca`, `cneo-nceo.ca`, eMentalHealth or eSantéMentale — and I did not look for an
unprotected endpoint behind their gates. **What that cost this specific leg:**
1. **The Wellesley Hospice item was exactly the case the index is best at.** A directory record with a
   phone number and a *"currently between sessions"* status is the kind of thing 211's curated record
   carries and a website does not. I settled it another way (WCHC's own custom-taxonomy archive page), but
   **that route was luck of CMS structure, not method** — had WCHC not published an `event-type` archive I
   would have had no first-party surface at all, and would have returned it still unsettled.
2. **The WRFN housing list names ~35 organisations. I could not check any of them by NEED.** The
   index's value here would have been discovery of the bodies whose disability hook sits only in
   eligibility prose — measured at 37% of records in one area and 76% in another. Every body in my
   enumeration was reached because **WRFN happened to name it**; a body WRFN omitted is invisible to me.
   **My housing enumeration is therefore complete with respect to the DOCUMENT and NOT with respect to the
   REGION**, and no absence should be inferred from it.
3. `wwhealthline.ca` was the sanctioned replacement. **I did not use it** — my five items were all
   document/host-layer work and none of them was a "who provides X" question. **Flagging that as an
   un-run leg rather than pretending it was covered:** the ~35 bodies above want a healthline pass, and
   this agent did not give them one.

## I RAN OUT OF SEARCH? — **NO.**
**WebSearch calls used: 0 (ZERO).** I used none of the shared ~200-call agent-tree budget, against a
~25-call allowance. Every finding came from direct URL probing, DNS, Wayback CDX, sitemap/sitemap-index
enumeration, and in-browser same-origin fetch. **This sweep is converged on its five items, not truncated**
— with the two explicit exceptions named under OPEN below.

## Tool-call count
**~45 calls.** Roughly: 26 Bash (curl/dig/grep/python), 6 browser (tabs_create, tabs_close, tabs_context,
navigate, 4× javascript_tool), 4 Read, 2 file writes, remainder greps against `data/` and the pool.

---

## Item 1 — WRFN (`wrfn.info`)
| attempt | result | disposition |
|---|---|---|
| `curl --compressed` + Chrome UA + `Referer` on the housing PDF | **403, 6,057 b, `<title>Just a moment...</title>`** | Cloudflare JS challenge; body read, not status |
| `curl` `wrfn.info/wp-json/wp/v2/pages?per_page=100` | **403, 3,261 b, same interstitial** | **`wp-json` route FAILS on this host** — worth recording, it usually works |
| `curl` `wrfn.info/sitemap.xml` | **403, 3,240 b** | |
| `curl` `wrfn.info/robots.txt` | **403, 3,232 b** | even robots.txt is gated |
| `r.jina.ai` | not re-run — `06_snowball_hunt.md` line 141 already measured the 349-byte CAPTCHA body | per brief, `r.jina.ai` is not a general 403 workaround |
| **browser `navigate` → wait → same-origin `fetch(url,{credentials:'include'})`** | ⭐ **200, `application/pdf`, 229,903 b, magic `%PDF-1.6`** | **SOLVED** |
| **in-page `import()` of pdf.js 4.6.82 → `getTextContent()`** | ⭐ **9 pages, 22,383 chars** | **SOLVED, and ~14× cheaper than base64-to-disk** |
| Wayback CDX `wrfn.info/userContent*` | **200, 455 unique URLs, 258 PDFs, 2018–2025** | enumerated; 10 pulled |
| 10× Wayback `id_` PDF pulls | all **200**; **7 extracted OK, 3 truncated at exactly 1,048,576 bytes** | see the 1-MiB trap below |
| Wayback CDX `wrfn.info*` filtered `housing` | 1 archived housing list (2022-05-28) + 5 related | gave me the archival twin for the both-sides diff |

**⚠ NEW TRAP MEASURED — Wayback `id_` truncates at 1 MiB and the stub still looks like a valid PDF.**
Three files returned **exactly 1048576 bytes**; `file` reported *"PDF document, version 1.5, 23 pages"* for
one of them, and `pypdf` then failed with `PdfStreamError: Stream has ended unexpectedly`. **`file`'s page
count is read from the header and is not evidence the body arrived.** Check for the literal 1048576.

**Bot-block / blocked-200 tally for this item:** 4 hard 403s (all Cloudflare, all with real HTML bodies),
0 zero-byte bodies, 0 nav-only renders, 3 silent truncations. **Every one was caught by reading the body or
the byte count, none by the status code.**

## Item 2 — the `forms.*` hosts
- `dig +short` + `curl -L -D -` on all eight. Full table in the candidates file.
- **`forms.kitchener.ca` and `forms.cambridge.ca`: NXDOMAIN, `curl 000`.** Recorded as **verified
  non-existence at DNS grain** — this is one of the few absences that a probe *can* settle, because the
  claim is about a DNS record and DNS is the authority for DNS records.
- **All six resolving hosts 301/308 away from `/`.** Five to the main site (a 200 whose body is the
  homepage — the seductive blocked-200 variant); `forms.woolwich.ca` **308 → `form.woolwich.ca`** (singular).
- **No index, no REST endpoint:** `sitemap.xml` **404** on `forms.regionofwaterloo.ca` and
  `form.woolwich.ca`; the parent path `forms.regionofwaterloo.ca/Waste-Management` **404** even though its
  child 200s. **I looked for and did not find a `/api/`, `/svc/`, `connector.aspx` or `admin-ajax.php`
  surface on any of them.** Form URLs are reachable only by being linked from the main site.
- **Premise refuted:** `grep` shows the pool already names all eight hosts and `01_municipal.md` already
  worked a `forms.wilmot.ca` form. **I did not re-do that work.** What is new is the DNS/redirect map and
  the shared-server fact (three lower tiers on 20.116.156.90).
- **0 of 6,431 sitemap `<loc>` entries across the eight municipal sitemaps is a `forms.*` URL.** Confirms
  the brief's "absent from every sitemap" premise even though the hosts were known.

## Item 3 — GovStack accordions
- 8 sitemaps fetched (all **200**): regionofwaterloo 1,249 · kitchener 2,021 · waterloo 1,539 · cambridge
  653 · woolwich 337 · wilmot 252 · northdumfries 225 · wellesley 155 = **6,431 URLs**.
- Filtered to tax/relief/assistance/snow/water/accessibility/recreation/transit; **20 township + Region
  pages fetched, all 200**, then chrome-subtracted and keyword-scanned.
- **GovStack accordions are SERVER-RENDERED.** The collapsed content is present in the delivered HTML.
  ⚑ **So the prior agent's "hidden in a collapsed JavaScript accordion" finding is real but the mechanism is
  not JavaScript — it is that readability-style extractors and `get_page_text` drop non-visible panels.
  `curl` plus a tag-stripper that ignores visibility beats a browser here, and is far cheaper.**
- **Result: overlap, not new ground.** Cross-checked every candidate against the pool before writing;
  Wilmot's income table, the $2,500 cap, Woolwich's Adult Accessing Recreation and PAL, Cambridge's Snow
  Removal Assistance and support-accommodations pages are **all already in `01_municipal*.md`**. Reported as
  a confirmed overlap. **The four-township accordion layer should be treated as CLOSED.**
- Genuine addition: the **Kiwanis Transit eligibility list on Wellesley's *Accessibility* page** (a URL a
  verifier will not guess), and two verified empties (`help-corner` = *"coming soon!"*; Wellesley's grants
  page routes all tax relief to the Region).

## Item 4 — Wellesley Hospice → **"Woolwich and Wellesley Hospice"**
| attempt | result |
|---|---|
| `wchc.on.ca/wp-json/wp/v2/pages?search=hospice` | **401** — `{"code":"itsec_rest_api_access_restricted", … "Access to REST API requests is restricted by Kadence Security settings."}` ⚑ **a NEW `wp-json` failure mode: an explicit plugin-level 401, not a WAF.** Not a workaround target; it is a deliberate site setting. |
| **Wayback CDX `wchc.on.ca*`, 6,000 rows** | ⭐ **5 hospice/grief URLs, and the real name.** `/event-type/woolwich-and-wellesley-hospice/` 200 in 2022 **and** 2024; `/events/hospice-101/` 200 Feb 2024; `/events/managing-grief/` 200 Dec 2021; `/events/navigating-holiday-stress-grief/` 200 Dec 2023; the brochure page 301 in 2024 |
| CDX `wellesleyhospice.ca` (domain) | **empty** — no such domain has ever been archived. It has no site of its own. |
| **`wchc.on.ca/sitemap_index.xml`** | ⭐ **8 sitemaps, and NONE is an `event-` or `event-type-` sitemap.** This is why the sibling's 58-page `page-sitemap.xml` enumeration could not reach it. |
| **live `wchc.on.ca/event-type/woolwich-and-wellesley-hospice/`** | ⭐ **200, 13,431 b** — `<title>` *"Woolwich and Wellesley Hospice Archives"*, still a selectable current event category, and *"We have not set the next date for this program."* |
| live `/events/hospice-101/` · live brochure page | **404 · 404** — moved/removed, but the taxonomy term outranks them as evidence |
| Hospice Palliative Care Ontario / OPCN member register | **NOT RUN** — the first-party route settled existence and catchment before I needed a registry. See OPEN. |
| phone 519-664-3794 | **NOT DONE** |

**Method named, per the brief:** Wayback CDX + sitemap-index structural analysis + live first-party fetch.
**Not** a domain probe. **Grain of the disposition:** WCHC's own live events taxonomy on 2026-08-21.
**What remains unsettled:** whether a session is *scheduled to resume*. That needs the phone call, and the
site's own words (*"check back in the coming weeks"*) are the reason it needs one.

## Item 5
No new disability-gated municipal programme. See the candidates file for the negative stated at its grain.

---

## ⚠ FLAGGED, NOT ASSERTED — a possible correction I deliberately did NOT write up as one
The WRFN list states: *"**you can't be on an affordable housing waitlist while receiving COHB**, and
**COHB will end in March of 2029**."* Our `data/programs.csv` carries **5 COHB rows** (`grep -ic
'Canada-Ontario Housing Benefit'` → 1/5) and **none of them carries a March 2029 sunset**; the only
end-related prose in them is about individual eligibility ending, not programme sunset.
**Both sides are quoted — but I am NOT calling this a correction**, because WRFN is a parent-written
community list and is not an authority on a provincial benefit's sunset date. **This needs one check against
Ontario's own COHB page before anyone touches those rows.** Recording it so it is not lost, and so nobody
ships a 2029 end date on a volunteer newsletter's say-so.
Same treatment for **Secondary Suites $30,000 → $25,000**: the 2021 and 2026 WRFN copies disagree with each
other, `data/` carries no Region-of-Waterloo Secondary Suites row (the one `grep` hit is Simcoe's Ontario
Renovates), so there is nothing to correct — only a number to get right at authoring time, from the Region.

## OPEN / not converged — named so a truncated leg is distinguishable
1. **`DSO_Housing_Forum_ROW_Housing_Services_and_CHAC_Presentation.pdf`** (23 pp, Wayback 2023-10-05) —
   truncated at 1 MiB, not extracted. **Highest-value unread document I found.** A ranged re-pull would get it.
   Two more truncated the same way: `Waterloo Forum Presentation - 2023.pdf`, `Family Pulse Feb 2025`.
2. **248 of the 258 archived WRFN PDFs are unread.** Mostly ~55 *Family Pulse* newsletter issues and event
   posters — dated ephemera, which is why I stopped at ten. **A newsletter sweep is a genuine seam, but a
   low-yield-per-token one, and it is archival so it yields leads, never currency.**
3. **The ~35 bodies in the housing list have had no healthline pass and no first-party pass.** Each is a
   lead with a name and a role, not a find. **They meet none of the six tests yet** — I have WRFN's word
   for their existence, which is test 1 only.
4. **Wellesley Hospice liveness of the current session** — needs 519-664-3794.
5. **WCHC's site count disagrees with itself** (nav says 3 sites, footer says 4 incl. New Hamburg) — a
   verifier should ask which is current.

## Housekeeping
- **Tab discipline:** `tabs_create` initially failed (*"Tab cap reached"*) with 9 tabs open. I did **not**
  reuse another agent's tab. I closed **`tab-3` (`sandyhillchc.on.ca`)** — an **Ottawa** tab, i.e. from a
  prior wave and not one of this wave's areas — then created **`tab-11`** and used **only** `tab-11` on
  every subsequent browser call. Recording the close so it is attributable.
- **Scratch files** all namespaced `waterloo_subL_*` under the session scratchpad. No bare `/tmp`. Helper
  scripts: `waterloo_subL_grab.sh`, `waterloo_subL_ext.py`, `waterloo_subL_txt.py`, `waterloo_subL_body.py`.
- **Nothing committed** — parent commits named paths.

---

## SECOND PASS — OPEN item 1 CLOSED
After the first save I spent remaining budget (still **0 WebSearch**) on the truncated decks.
- Same-origin browser `fetch` on `wrfn.info` for both: **DSO Housing Forum 200, 2,073,846 b** ·
  **Waterloo Forum 2023 200, 1,373,187 b**. **Both are LIVE on wrfn.info, not merely archived.**
- ⚠⚠ **Wayback had served exactly 1,048,576 bytes for BOTH.** The 1-MiB truncation is now measured against
  known true sizes (2.07 MB and 1.37 MB) — **confirmed as a Wayback `id_` limit, not a source defect.**
- pdf.js in-page extraction: 23 pp / 10,564 chars and 20 pp / 4,787 chars. Both written up.
- ⚑ **Revised OPEN list:** item 1 is now **closed**; the *Family Pulse Feb 2025* stub remains truncated and
  unread (low value — a newsletter). Items 2–5 of the OPEN list stand unchanged.
- **Revised tool-call count: ~52.** **WebSearch still 0.**
