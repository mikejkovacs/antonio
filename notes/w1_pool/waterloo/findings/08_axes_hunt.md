# Waterloo — 08_axes — hunt record

**STATUS: COMPLETE.** Parent model **Opus (claude-opus-5)**.
This modality was interrupted by a host usage limit mid-run. `08_axes.md`, `08_axes_subA.md` and
`08_axes_subB.md` survived because of the unconditional write-early rule. The resumed run (also
**Opus**) folded both sub-agent files into the parent, ran the parent's own remaining axes, picked
up the four axes sub-agent A declared but never reached, and produced the eighteen-axis table.

## Sub-agents — DECLARED. Three across the two runs, all **Opus**, all one level deep, none allowed to spawn.

| # | run | model named on the spawn | scope asked | returned | tool calls | files |
|---|---|---|---|---|---|---|
| **A** | first | **Opus (claude-opus-5)** | EarlyON specialized streams · fee-for-service layer · condition associations · home-delivered meals · DTC/RDSP help · food security | ⚠ **PARTIAL — killed by the same usage limit.** Reached axes 2 and 3 of its six (fee-for-service, condition associations) and produced the area's best absence table. **Axes 1, 4, 5, 6 never started.** | not reported (interrupted) | `08_axes_subA.md` (52 KB), `08_axes_subA_hunt.md` (stub) |
| **B** | first | **Opus (claude-opus-5)** | SEAC rosters · volunteer transport · adapted sport · hospice under 65 · service dogs · institutions | ⚠ **PARTIAL — killed by the same usage limit.** Reached adapted sport only (Special Olympics ×3, footprint bounded by subdomain probing). | not reported (interrupted) | `08_axes_subB.md` (9 KB), `08_axes_subB_hunt.md` (stub) |
| **C** | resumed | **Opus (claude-opus-5)**, named explicitly on the spawn | sub-agent B's five unreached axes **plus** the francophone axis, with the hospice axis flagged as a measured failure and the two-Mennonite-populations trap written into the brief | ✅ **COMPLETE.** 11 candidates (9 high / 2 medium), 4 verified absences, 4 corrections. | **≈78**, **0 WebSearch of ~40 budgeted** | `08_axes_subC.md` (70 KB), `08_axes_subC_hunt.md` (21 KB) |

⚠ **The resumed run used its 2-sub-agent allowance across BOTH modalities it was finishing** — one
on `07_browser` (sub-agent L, Opus) and one here (sub-agent C, Opus). **Two, one level deep, both
declared, both with the model named explicitly on the spawn.** Neither was permitted to spawn.

## ⛔ THE 211 STOP — what it cost this modality

No 211-family host was touched by the parent or by any sub-agent: not `211ontario.ca`,
`211central.ca`, `211centralsouth.ca`, `cneo-nceo.ca`, eMentalHealth or eSantéMentale, and no
attempt was made to find an unprotected endpoint behind their gates.

**The cost here is larger than in any other modality, and it is concentrated in exactly the axes
this checklist exists for.** The index's value was **discovery BY NEED** — it reached bodies whose
disability hook lives only in eligibility prose. That is the definition of a category axis.
Measured instances from this run:
- **Sub-agent C measured it live:** Community Support Connections' own transport page carries **no
  disability keyword at all**; the hook — *"adults 18 years and over with disabilities"* — exists
  **only in an index record**. **Three of sub-agent C's six axes are made of that class of body.**
- **The stigmatised classes are worst.** The axes file states that for sexuality, abuse prevention
  and justice the indexes structurally under-recall — but a null there was still *testable* against
  the index. It no longer is. **The parent's sexuality and abuse-prevention finds came entirely
  from an own-site read of EAFWR's `/training/` tree**, which is the required leg and which no
  index would have surfaced either. So on these two axes the loss is small; **on axis 13
  (emergency registries) it is real**, because a vulnerable-person registry is frequently
  documented *only* in a community-index record.
- **Sickle cell** is recorded by sub-agent A as **UNSETTLED rather than absent** for precisely this
  reason, and that is the right call.

**Replacements actually used:** `wwhealthline.ca` driven by **taxonomy** (not keyword), Ontario
**e-Laws** (O. Reg. 398/93 enumerated to all 340 entries), **Drupal core search** at
`/search/node?keys=`, **`wp-json`** on six organisations, **XML sitemaps** (nine enumerated),
**Wayback CDX**, and provider own-sites.

## INSTRUMENTS AND MEASURED TRAPS (parent's own legs; the sub-agents' are in their files)

### ⭐ Drupal core search answers `curl` and costs no WebSearch budget
`https://<host>/search/node?keys=<terms>` returns real server-rendered results. It was the whole
enumeration instrument for the Waterloo Regional Police Service. **It ANDs its keywords**, so probe
narrow AND broad. Empty results say *"Your search yielded no results."* verbatim, which is
distinguishable from a block.

### ⚠⚠ A DRUPAL SITEMAP CAN HIDE THE ENTIRE SITE, not merely the document layer
`https://wrps.ca/sitemap.xml` → **HTTP 200, 506 bytes, exactly ONE `<loc>`: the homepage.**
`?page=1…5` all return the identical 506 bytes. **A sitemap-only agent concludes this police
service has one page.** The finder brief warns that a Drupal sitemap omits *files*; **this one omits
everything.** Recovery: scrape every `href` off the rendered home page (**112 distinct paths**), then
drive core search. ⚠ Also: `www.wrps.on.ca` is a live alias whose own sitemap points at the
canonical `wrps.ca` — following that pointer is what got me to the real host.

### ⚠⚠ A SIXTH `r.jina.ai` FAILURE MODE — add it to the brief's five
`https://r.jina.ai/https://wrfn.info/CommunityNewsAndUpdates/free-tax-clinics.htm` →
**HTTP 200, 326 bytes**, body: *"Title: Just a moment… **Performing security verification** — This
website uses a security service to protect against malicious bots."* **Correct status, tidy
markdown, zero content.** It even prints its own warning — *"This page maybe requiring CAPTCHA"* —
which is easy to skim past. The direct fetch was an honest **403**; the proxy converted an honest
failure into a plausible success. **Vary the client, and read the body.**

### ⚠ A 404 SERVED AS A FULL, NORMAL-LOOKING PAGE — the inverse of the blocked-200
`regionofwaterloo.ca` returns **HTTP 404 with 61,773–61,774 bytes** of ordinary site chrome, on
`/en/sitemap.aspx` and on the retired tax-clinic PDF path. **Here the body is reassuring and the
status is the truth** — the opposite of the trap the brief describes. **Read both, every time.**

### ⚠ A WAYBACK CDX 504 IS A TIMEOUT, NOT AN ABSENCE — fired twice
One `filter=original:` query returned an nginx **504 Gateway Time-out**; the next returned real
data. ⚠ **And `curl` needs `-g`** on any CDX filter containing a character class — `[Dd]` is parsed
as a URL globbing range and dies with `curl: (3) bad range in URL`, which reads like a malformed
query rather than a shell-quoting problem.

### ⚠ ON A SHORT NAME, GREP THE MATCHED STRING — NEVER THE COUNT
`grep -ic 'IMPACT' data/*.csv` → **6 / 7, and every one is a false positive**: they are the autism
caregiver-mediated intervention **"ImPACT"** (Halton, Woodview, York and Simcoe) plus the common
noun ("Impact Report", "impacted by Down syndrome"). CMHA WW's **IMPACT = Integrated Mobile Police
And Crisis Team** scores **0 / 0** under its full name. `grep -io 'IMPACT[^,"]\{0,60\}' | sort -u`
costs one call and settles it.

### The instrument that produced the parent's best find
**`wp-json` page enumeration with `_fields=link,title,modified`**, then reading `content.rendered`
rather than scraping HTML. It gave: EAFWR's 100 pages (the `/training/` tree), SHORE Centre's 28
pages **with `modified` dates that exposed the pause-vs-live contradiction**, CJI's 37 pages (all
`modified` 2026-08-18), CMHA WW's 100 pages (**where the "They live in Guelph Wellington" exclusion
sits in the content field, not on any landing page**). **Zero WebSearch spent on any of it.**

## PARENT'S SOURCES AND QUERIES, INCLUDING THE EMPTY ONES

**WRPS (`wrps.ca`)** — `sitemap.xml` (200, 506 b, 1 URL) · `/robots.txt` (200) · `/jsonapi` **404** ·
`/jsonapi/node/page` **404** · `/search?search_api_fulltext=` **403** · `/search/node?keys=` **200**
(the working one). Search terms run: `vulnerable person` (2 hits, both Vulnerable **Sector** record
checks) · `vulnerable person registry` **0** · `autism` **0** · `Project Lifesaver` **0** ·
`wander` **0** · `crisis outreach` **0** · `disability` (2, both generic prose) · `registry`
(security-camera registry + Sex Offender Registry policy) · `special needs` (3, all irrelevant) ·
`developmental` (1, a staff-training sentence) · `mental health` (5) · `accessibility` (7 pages).
Pages read in full: `/programs-and-initiatives/accessibility` · `/about-us/programs-and-initiatives`
(the complete 10-item list) · `/victim-services` · `/learn/mental-health-assistance`.

**Region of Waterloo** — `sitemap.xml` 200, 37,863 b, **1,249 URLs**, 187 of them `/media-manager/`.
Pages read: the whole `emergency-services-and-preparedness` branch (11 URLs enumerated,
`/emergency-preparedness/` read in full) · `/employment-and-financial-supports/canada-learning-bond/`.
**Only "registry" on the entire site: the LOBBYIST registry.**

**Seven lower-tier sitemaps enumerated** — kitchener.ca **2,021** · waterloo.ca **1,539** ·
cambridge.ca **653** · woolwich.ca **337** · wilmot.ca **252** · northdumfries.ca **225** ·
wellesley.ca **155**. `grep -iE 'vulnerab|registr|autis|disabilit|special-need|dement|wander'` over
all seven → only dog licensing, election registration, recreation registration, a conflict-of-
interest registry and AODA pages.

**Organisation own-sites** — `shorecentre.ca` (home, `/dd/`, `/sexual-health/sexual-health-education/`,
`wp-json` 28 pages, and the **Service Update PDF, 203,848 b, 2 pages, `pypdf`**) · `eafwr.on.ca`
(`wp-json` 100 pages, `/training/`, `/training/sex-talks/`, `/training/talking-sexuality/`,
`/training/looking-out-for-me/`) · `cjiwr.com` (`wp-json` 37 pages + `content.rendered` for four
programmes) · `cmhaww.ca` (`wp-json` 100 pages + the two youth-justice pages' content) ·
`soahac.on.ca` (four pages; ⚠ its `sitemap.xml` returns **EMPTY** — Webflow — so the href scrape off
`/locations` is the enumeration method).

**Blocked and recorded** — `wrfn.info/CommunityNewsAndUpdates/free-tax-clinics.htm` **403 Cloudflare**,
and its `r.jina.ai` proxy **200-but-empty** (above). `regionofwaterloo.ca/en/…/Income-Tax-Clinics-Information…pdf`
**404**, recovered from Wayback.

**Wayback CDX** — `…/en/living-here/resources/Employment-and-Income-Support/*` → **37 files**
enumerated (a document layer nobody had opened, including the OW/ODSP **internal-review appeal
form**). The 2025 tax-clinic sheet retrieved at 188,609 b and read in full.

## VERIFIED ABSENCES ASSERTED BY THE PARENT
1. **No police / fire / paramedic / municipal vulnerable-person registry anywhere in Waterloo
   Region.** Grain, three-surface method and the *"a universal service is not an absence"*
   treatment of Alert WR are written out in full in `08_axes.md` axis 13. ⚠ Weakened one leg by the
   211 stop, and it says so.
2. **No CAF base, wing, station or MFRC in Waterloo Region** — 6,431 municipal + regional sitemap
   URLs, zero military pages. ⚠ The external-MFRC-catchment question is left OPEN, not absorbed.
3. **CMHA Waterloo Wellington's youth mental-health-and-justice services do not serve Waterloo** —
   asserted from the source's own eligibility sentence, both services, quoted.
4. **CJI has no disability-gated stream** — asserted after enumerating all 37 pages and reading the
   eligibility prose of every substantial programme, not from a landing page.

## WHAT I COULD NOT SETTLE (handed forward)
1. **Axes 3, 6 and 15** — EarlyON specialized streams, the meals seniors-only test, and food
   security. **Gaps, explicitly named, not absences.**
2. **A DTC/RDSP application-help service in Waterloo Region** — the tax clinic is a different
   service. Provider set named; WRFN's tax page still blocked (sub-agent A's in-page pdf.js route
   is the instrument).
3. **Whether any external MFRC names Waterloo Region in catchment.**
4. **Victim Services of Waterloo Region's disability hook** — WRPS hosts only its volunteer page,
   which carries no client eligibility and **no outbound link to its own domain**.
5. **SOAHAC's FASD availability at Cambridge** — the org's own two pages contradict each other.
   Phone 226-476-3672.
6. **Sub-agent C's open items** — Lions Foundation Dog Guides catchment · K-9 Country Inn ·
   CCFC Cambridge · ACFO · WRHN + CMH programme lists · **University of Waterloo and Wilfrid
   Laurier entirely unswept, with Laurier at zero mentions anywhere in the pool.**

## Tool-call count, runtime, search budget
- **Parent: ≈70 tool calls** in the resumed run — ~40 `curl` batches, 3 `pypdf` extractions, ~10
  extractor/grep passes, 2 sub-agent spawns, the file writes and four commits.
- **Parent WebSearch: 3.** Sub-agent L: **0**. Sub-agent C: **0 of ~40 budgeted**.
  **Tree total for the resumed run: 3 WebSearch calls.**
- **I did NOT run out of search.** ⚠ **Search was never the constraint in this modality — the
  constraint was the host usage limit that killed the first run, and before that the concurrent-
  subagent ceiling that killed `05_news`'s two spawns outright.** Nearly all of this work was done
  with sitemap enumeration, `wp-json`, Drupal core search, e-Laws, Wayback CDX and local PDF
  extraction, none of which touches the WebSearch budget.
