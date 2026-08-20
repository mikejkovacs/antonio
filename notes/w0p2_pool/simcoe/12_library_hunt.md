# Finder 12 — Public-library disability services — HUNT RECORD (Simcoe, W0P2)

**ran out of search: no** — 3 WebSearch calls used out of budget. Everything else was curl / WordPress REST
API / a real browser. The `wp-json` route the brief prescribed carried this sweep almost entirely and cost
zero search budget.

---

## 0. Register check (done first)
Grepped `notes/w0p2_pool/simcoe/simcoe_pool.csv` (308 records) for `librar|CELA|sensory|NNELS|DAISY`.
Six hits, only one library-related: **S165 Human Services Navigators (library-based)** — a County
homelessness-funded navigator *hosted in* Barrie / Innisfil / Collingwood / Midland / Orillia libraries,
`NO-ELIGIBILITY-PROSE`, no disability gate, disposition NEEDS-VERIFICATION. **Dedup by entity: that is a
County navigator programme, not a library service. No candidate below collides with it.**
The other five hits were incidental word matches (Breaking Down Barriers' "sensory" disabilities, DSASC's
"lending library", CNIB, the DTC/RDSP absence which mentions Midland and Orillia library tax clinics).
⚠ The DTC/RDSP absence record (S300) cites "CVITP clinic listings, Midland and Orillia libraries" — **a
different service class again** (volunteer tax clinics), no overlap.

---

## 1. Domain discovery — method and the wrong guesses (recorded so the next pass doesn't repeat them)
**Method:** bulk `curl -sL --compressed -m 12 -o /dev/null -w "%{http_code} %{url_effective}"` with a desktop
Chrome UA, over a guessed-name list, then a second round of alternates, then two WebSearches, then township
websites for the ones with no standalone domain.

**Resolved (13 library web hosts):**
| System | Host | First probe |
|---|---|---|
| Barrie | `www.barrielibrary.ca` | 200 |
| Orillia | `www.orilliapubliclibrary.ca` | 200 |
| Midland | `midlandlibrary.com` | **403 to curl** (Cloudflare) |
| Collingwood | `collingwoodpubliclibrary.ca` | 200 |
| Innisfil | `www.innisfilidealab.ca` | 200 |
| Wasaga Beach | `wasagabeachpubliclibrary.ca` | 200 (2nd round, from search) |
| Bradford West Gwillimbury | `bradford.library.on.ca` | 200 (from search) — **Iguana ILS, JS-only** |
| New Tecumseth | `ntpl.ca` | 200 (2nd round) |
| Springwater | `springwaterlibrary.ca` | 200 (2nd round) |
| Essa | `essalibrary.ca` | 200 (2nd round) |
| Clearview | `clearviewpubliclibrary.ca` | 200 (2nd round) |
| Severn | `severnlibrary.ca` | 200 |
| Tay | `taylibrary.ca` | 200 |
| Penetanguishene | `penetanguishenepl.ca` | found via the township site |
| Ramara | `www.ramarapubliclibrary.org` | found via WebSearch only |

**DNS-fail guesses (22), so the next pass can skip them:** `penetanguishenelibrary.ca` · `.com` ·
`penetanglibrary.ca` · `wasagabeachlibrary.ca` · `.com` · `wasagalibrary.ca` · `bwglibrary.ca` · `.com` ·
`bwgpl.ca` · `newtecumsethpl.ca` · `newtecumsethlibrary.ca` · `springwaterlibrary.com` ·
`essapubliclibrary.ca` · `essalibrary.com` · `clearviewlibrary.ca` · `.on.ca` · `oromedontelibrary.ca` ·
`.com` · `oromedontepl.ca` · `ramaralibrary.ca` · `.com` · `ramara.library.on.ca` ·
`ramaratownshiplibrary.ca` · `ramarapl.ca` · `tinylibrary.ca` · `.on.ca` · `tinytownshiplibrary.ca` ·
`tinypubliclibrary.ca` · `adjtoslibrary.ca` · `adjalalibrary.ca` · `midlandlibrary.ca`.
⚠ **`atpl.ca` resolves to `flighttrainers.ca` — an unrelated business.** A near-miss of exactly the kind
the brief's dedup warning describes.

---

## 2. Tooling — what worked, what silently failed
- **WordPress REST API carried the sweep.** `?search=accessib&per_page=30&_fields=id,title,link,modified`
  then `?slug=<slug>&_fields=title,modified,content`. The `modified` field gave test 6 (currency) free on
  10 systems. **Three finds would have been missed by an accessibility-page-only sweep** (Innisfil's Sensory
  Room and Cognitive Care Kits, found by `?search=sensory`; Clearview's whole disability offer, which lives
  in `/how-do-i/collections/` with no accessibility page at all).
- **⚠ MEASURED SILENT FAILURE #1 — `midlandlibrary.com`.** `curl` with a browser UA → **403**.
  `https://r.jina.ai/https://midlandlibrary.com/` → **200 but a Cloudflare "Just a moment… Performing
  security verification" interstitial**, i.e. a *fake* 200 that reads like content. **The brief's prescribed
  escalation worked exactly as written:** opened the site in a real browser, then ran the *same* `wp-json`
  fetch **same-origin** from inside the page (`fetch(..., {credentials:'same-origin'})`) → **200 with JSON**.
  Midland is the single richest accessibility page in the area (KultureCity). **A curl-only sweep would have
  reported Midland as blocked and moved on.**
- **⚠ MEASURED SILENT FAILURE #2 — `bradford.library.on.ca`.** curl returns a page whose body is literally
  `JavaScript has been disabled. This site cannot function properly without JavaScript support.` — an Iguana
  ILS front end. Read via browser `document.body.textContent`. **Its Library-of-Things pages are not in any
  sitemap and are reachable only by GUID query strings pulled out of the live DOM** — that is how the BWG
  Sensory Support Kit was found.
- **⚠ MEASURED SILENT FAILURE #3 — Divi shortcodes.** `ntpl.ca`'s `wp-json` `content.rendered` returns raw
  `[et_pb_section][et_pb_row]…` shortcodes, not prose. **The REST API returned 200 and looked like a
  successful read while carrying almost no content.** Fixed by fetching the *rendered* HTML page instead.
  Midland's page has the same Visual-Composer problem (`[vc_row][vc_column_text]`) but the prose survives
  between the shortcodes, so it was readable with a shortcode strip.
- **Orillia: a site relaunch, exactly as the brief predicted.** Every `/en/*.aspx` path 404s with the page
  saying "This is most likely because **we've launched our new website**". The live paths are bare
  (`/services/visiting-library-service/`). **Treated as "URL moved", not "service ended"** — and the service
  is very much alive.
- **`--compressed` was used on every call.** Not needed in the end but cost nothing.
- **Barrie is not WordPress** (a custom .NET CMS with `GetSiteFile` asset paths); `wp-json` 404s into a full
  HTML page — another 404-that-looks-like-a-200-body. Read by plain HTML fetch + tag strip.
- **Collingwood is not WordPress** (Ibexa CMS + SirsiDynix catalogue); `wp-json` → Apache 404. Its nav was
  enumerated by grepping `href=` out of the home page, which is how `/services/books-on-wheels` was found.
- **`penetanguishene.library.on.ca` is the SirsiDynix CATALOGUE, not the website.** It links out to the real
  site `penetanguishenepl.ca`. ⚠ A sweep that stopped at the township's first library link would have
  concluded Penetanguishene publishes nothing.

---

## 3. PER-SYSTEM RESULT — all 18 municipalities, including the ones that published nothing

### Libraries that published a named disability SERVICE (12 of 15 systems)

**1. Barrie Public Library — RICH.** Visiting Library Service (6-condition eligibility list, two conditions
explicitly disability/caregiver, no age gate, dedicated `vls@barrielibrary.ca`); CELA registration route with
staff assistance by phone; DAISY discs + borrowable DAISY Disc Players; **Sensory Support Kits (Autism
Canada)**; C-PEN ReaderPens; Cognitive Care Kits; Light Therapy Lamps; Morphic / Helperbird / OpenDyslexia /
NVDA on public PCs; document + hand magnifiers; ASL interpretation on notice. Fine-free.
*Method: plain HTML fetch of `/about-bpl/accessibility`, `/services/visiting-library-service`,
`/get-a-card`, `/borrow/library-of-things`, `/borrow/library-of-things/sensory-support-kits` — all 200.*

**2. Orillia Public Library — RICH.** Visiting Library Service (4-condition eligibility, 3 explicitly
disability, no age gate); CELA "**eligible patrons of all ages**"; three borrowable DAISY players (4-week
loan); speech-to-text, NVDA, Google TTS, headsets, ZoomText large-print keyboard, trackball mouse;
BrowseAloud on the website; alternate-format publications with the CEO named; **free Digital Membership for
people "currently unable to visit the Library"**. Catchment includes **Chippewas of Rama First Nation**.
*Method: plain HTML fetch of the post-relaunch paths, after the old `/en/*.aspx` paths 404'd.*

**3. Midland Public Library — RICH, and the hardest to reach.** **KultureCity sensory bags** (noise-cancelling
headphones, fidget tools, verbal cue cards, weighted lap pads; staff trained annually; app-published sensory
map and **Social Story**); **Books on Wheels**; **C-Pen readers**; **3D-printed reading bars**; nine
**Cognitive Care Kits** ("dementia **or other cognitive disabilities**", Government of Ontario funded); two
DAISY disc readers; CELA; Optelec desktop magnifier; large-print keyboard. Catchment names **Christian Island
(Beausoleil FN)** and Oro-Medonte.
*Method: browser same-origin `wp-json` after curl 403 and a jina Cloudflare interstitial.*

**4. Collingwood Public Library — RICH.** Books on Wheels (named staff contact, second-Thursday schedule);
**CELA *and* NNELS — the only NNELS in the area**; seven DAISY players; electronic desktop video magnifiers;
**infrared assistive listening system**, reservable with a meeting room; hands-free bookstands; large-font
keyboards, trackball mice; wheelchair for in-library use; braille signage.
*Method: home-page `href` enumeration → `/about/accessibility`, `/services/books-on-wheels`, `/about/get-a-card`.*

**5. Innisfil ideaLAB & Library — RICH.** **Bookable Sensory Room** (Fri/Sat, 45-min slots, calm and
stimulating set-ups, "dependent adult" contemplated); **Home Library Service** (monthly, contact-free,
"mobility, disability, or illness"); CELA with the fullest print-disability explainer in the area; nine
**Cognitive Care Kits** (Age Friendly Simcoe County funded).
*Method: `?search=accessib`, then `?search=home library`, then `?search=sensory` — the third query is what
surfaced the Sensory Room and the Cognitive Care Kits. Neither is linked from the accessibility page.*

**6. Wasaga Beach Public Library — GOOD.** **Books on Wheels** ("**due to disabilities, illness or mobility
challenges**" — the cleanest hook of the six delivery services); CELA ("visual, **cognitive** or physical
disabilities"); **Decodable Dyslexia-Friendly Books**; Wonderbooks; Playaways; large print 16/18pt; staff
alternate-format route. *Method: `wp-json` `?slug=accessibility`.*

**7. Bradford West Gwillimbury Public Library — GOOD.** **Sensory Support Kit (Autism Canada)** with richer
contents than Barrie's (adds fleece blanket, plush bear, sensory book, backpack), 3 weeks + 5 renewals;
**Reader Pens** (dyslexia named), 7 days; **Light Therapy Lamps** with an explicit "does not make medical
claims" caveat; **two VictorReader DAISY devices** (Friends-funded, 6-week loan, holdable); CELA deposit
collection; **Literacy Collection**; large-format keyboard; magnifying glass at the 1st-floor desk;
three-channel accessible-feedback route including a PureChat accessibility link.
*Method: browser only — curl gets a JS-disabled stub. The kit pages were reached by pulling GUID hrefs out
of the live DOM.*

**8. New Tecumseth Public Library — GOOD.** CELA; **two Victor Reader DAISY devices**, borrowable at any
branch on request; BrowseAloud Plus with screen masking and a pronunciation modifier; **Virtual Membership**
explicitly framed for "your living room, **hospital bed**, cottage"; fine-free. **No home delivery** —
`?search=home delivery`, `?search=outreach`, `?search=sensory` (`[]`).
*Method: `wp-json` for the index, then rendered HTML because Divi shortcodes made the REST content unusable.*

**9. Essa Public Library — THIN BUT REAL.** CELA route ("**when print material is inadequate due to visual,
physical, or learning disabilities**"); "accessible formats and communication support… **upon request in a
timely manner**"; **OpenDyslexic** e-book font; adjustable eAudiobook pacing; Playaways; Talking Books on CD.
No home delivery, no sensory kit. *Method: `wp-json` `?slug=accessibility`.*

**10. Clearview Public Library — REAL, BUT HIDDEN.** **Dyslexia Collection and Decodables**; **CELA discs and
Daisy Reader units**; Wonderbooks & Vox; Playaways; large print.
⚠ **Clearview publishes NO accessibility page at all** — the entire disability offer sits inside
`/how-do-i/collections/`. *Method: full page-index enumeration (`?per_page=100` → **29 pages**), then reading
the collections page. An accessibility-page sweep would have scored Clearview as empty.*

**11. Severn Township Public Library — REAL, BUT HIDDEN.** **Dyslexia Collection and Decodables, "developed by
receiving an IDA grant"**, searchable in the catalogue under "Dyslexia"; Daisy reader collections;
Wonderbooks (adult **and** children's); Adult/Child Read Together books; Playaways.
Its accessibility page itself is a commitment statement plus a closed-captioning note plus an outbound
referral list (Access Guide Canada, Making Ontario Accessible, AODA, township and County accessibility) —
**routing knowledge, not a service.** No CELA named, no home delivery (`?search=home library` → nothing).
*Method: `wp-json` `?slug=accessibility` then `?slug=collections`.*

**12. Ramara Public Library — REAL.** CELA with the print-disability definition quoted; **ReachDeck**
(read-aloud, magnification, **screen masking**, text-to-MP3, dyslexia named); alternate formats "provided
upon request · at no additional cost · in a timely manner · **arranged in consultation with the individual**".
*Method: the township page names the library but **does not link its website in the HTML**; the live host
`ramarapubliclibrary.org` was recoverable only by WebSearch. Four domain guesses DNS-failed first.*

### Libraries that published only accessible FORMATS, no named disability service (2 of 15)

**13. Penetanguishene Public Library — THIN.** Accessible lift, wheelchair accessible, audio books, tablets
with preloaded books, Playaways, books on CD, large print, and **magnifying glasses / sheet magnifiers to
borrow at the Front Desk for in-library use**. **No CELA, no DAISY, no home delivery, no sensory kit.**
*Method: full page-index enumeration — **32 pages**, listed by `modified` date; the accessibility page
(2026-02-11) was read in full and is short.*
⚠ Its `/community-services/` page shows the library is also the municipal counter for garbage tags, dog tags,
**open-air burning permits**, and **Link + transit bus passes with staff help choosing one** — worth flagging
against the carried Simcoe transit rows.

**14. Tay Township Public Library — THIN.** Opens with a **policy pointer, not a service** ("follows the
accessibility policy… set out by the Township of Tay"); then closed captioning "for people with hearing
loss", large print 13pt+ at three branches, cloudLibrary downloadable audio, Playaways. **No CELA, no DAISY,
no home delivery, no sensory kit.** *Method: `wp-json` `?slug=accessibility` + `?search=home` over the index.*

### The library that published NOTHING (1 of 15)

**15. Springwater Township Public Library — VERIFIED ABSENCE.**
**METHOD NAMED — not a fetch-only "not found".** The complete WordPress page index was enumerated
(`?per_page=100` returned **all 41 pages**). There is **no accessibility page, no home-delivery page, no CELA
page**. Two confirmatory reads:
- `/borrow/library-of-things/` (modified 2025-08-28) read in full — Activity Kits · Board Games · Parenting
  Packs · Park Passes · Play Kits · Seed Library · S.T.E.M Kits. **No disability item.**
- `/borrow/collections/` (modified 2026-07-31) read — it is a TD Summer Reading Club booklist, nothing else.
The site is actively maintained (home page modified 2026-08-14, five pages modified 2026-08-12/13), so this
is **a current, deliberate absence, not a stale site.**
⚠ **Consequence: Springwater is one of the four libraries Tiny Township routes its residents to.**

### Municipalities with NO library of their own (3 of 18)

**16. Oro-Medonte.** No library. Free memberships at **Barrie, Orillia and Midland** — confirmed three times
from the seller side (each library's own membership page names Oro-Medonte). *Method: WebSearch surfaced the
township page; the three seller-side confirmations were read directly and carry the finding.*

**17. Tiny.** No library. Reimbursed non-resident memberships at **Midland, Springwater, Penetanguishene or
Wasaga Beach — one library per household, Council-directed.** Township pays the first three directly; Wasaga
Beach is pay-then-claim to `taxdepartment@tiny.ca`. Corroborated from Penetanguishene's own "Township of Tiny
Service Contract" page (a **2026** agreement) and Midland's membership page. *Method: `tiny.ca/libraryservices`
read directly, plus two seller-side pages.*

**18. Adjala-Tosorontio.** No library. Agreements with **New Tecumseth (3 branches), Clearview (3 branches)
and Essa (2 branches)** — the township page publishes all eight branch addresses and phone numbers.
Corroborated from the seller side by NTPL's membership page ("the contracting municipalities of
Adjala-Tosorontio, Mono and Mulmur"). *Method: `adjtos.ca/en/living-in-our-community/library.aspx` read directly.*

---

## 4. Cross-cutting counts
- **6 home-delivery services**: Barrie VLS · Orillia VLS · Innisfil Home Library · Collingwood Books on
  Wheels · Wasaga Beach Books on Wheels · Midland Books on Wheels.
  **None of the six has an age gate.** Two (Barrie, Orillia) list disability conditions explicitly; two
  (Wasaga, Innisfil) name disability first in a single sentence; Midland names seniors as an *example*;
  Collingwood alone carries no eligibility prose on its service page.
- **4 sensory offers**: Barrie kits · BWG kits (both Autism Canada) · Midland KultureCity bags (a venue
  certification, not a kit) · Innisfil bookable Sensory Room.
- **11 CELA routes**; **1 NNELS** (Collingwood only).
- **3 dyslexia/decodable collections**: Severn (IDA grant), Clearview, Wasaga Beach; plus **Essa's
  OpenDyslexic** font provision and **BWG + Midland Reader/C-Pens** naming dyslexia.
- **3 Cognitive Care Kit programmes**: Barrie, Innisfil (Age Friendly Simcoe County), Midland (Government of
  Ontario). ⚠ All dementia-framed; Midland's is the only one that says "**or other cognitive disabilities**".
- **2 First Nations named in library membership rules**: Chippewas of Rama (Orillia) and Christian Island /
  Beausoleil (Midland). Barrie's rule is generic ("Live on a First Nations Reserve").

## 5. What I could not settle
- **Innisfil Home Library Service has no published phone or email.** The accessibility page describes the
  service and gives no contact for it. Route is "contact the library". → phone ledger.
- **Wasaga Beach's accessibility page carries no phone/email** — an on-page "Contact Us" link only.
- **Oro-Medonte's own township library page was not read directly** (only via a search-result summary); the
  finding rests on three seller-side confirmations, which is stronger evidence but a different source.
- **Whether Springwater's absence is a website gap or a genuine service gap.** The page index is complete and
  the site is current, so the *publication* absence is verified; whether staff would arrange a home delivery
  on request is unknowable from the web. → phone ledger.
- **Whether Barrie / Orillia / Midland / Collingwood / Wasaga home-delivery services accept a caregiver
  applying on behalf of a care receiver** — only Barrie's form makes the caregiver route explicit.
