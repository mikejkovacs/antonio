# Ottawa — modality 07_browser — hunt record

Status: COMPLETE (first pass).

## Plan
Per task brief, priority order: (1) ottawa.ca JS/accordion content, (2) octranspo.com, (3) Snow
Go zone map + agency phones, (4) e-Laws, (5) every other finder's deferred/blocked item.

## Pre-read of concurrent finder files (before starting my own sweep)
Read in full: `01_municipal.md` + `_hunt.md`, `02_211index.md` + `_hunt.md`, `04_provlocal_hunt.md`
(the "could not settle" and tool-call sections), `05_news.md` (grep-scanned for blocked/JS-only),
`06_snowball.md` (the "Blocked/unresolved" section, sub-agent 2's findings), and the two
`_subagent_*.md` files (grep-scanned).

**Key discovery: 01_municipal ALSO used real browser tools this pass** — its hunt log tags
"browser" as method throughout and it had already deep-read octranspo.com's
fares/accessibility/contact pages and several ottawa.ca accessibility-hub pages, contradicting
my task brief's framing that I am "the ONE finder in this area with a real browser." I did not
narrow my sweep to avoid them (per the brief's blind-to-other-modalities instruction) but did
avoid re-writing full duplicate candidate blocks for programs they'd already based-described —
my findings file frames those as ADDITIONS on top of theirs (new fields, resolved open
questions, corrected URLs), not fresh discoveries.

Deferred-item roster collected from other finders' files, triaged one by one below:
- 06_snowball "Blocked/unresolved": Sandy Hill CHC, Orléans-Cumberland CRC, Rideau-Rockcliffe CRC
  / Overbrook-Forbes CRC merger question, Glebe Centre, CNIB VLRO Ottawa, cscvanier.com legal
  services.
- 04_provlocal_hunt "could not settle": DSOER direct Ottawa phone line (613-748-5899 vs the
  1-855 line), MCCSS/ODSP office postal code (K1S 2T7 vs K1S 3H8), pub-ottawa.escribemeetings.com
  DocumentId 158734 (403).
- 01_municipal: EHSS Eligibility/Cost panes unrendered; water-utility-deferral Eligibility pane
  unrendered; OC Transpo CSC closure-banner discrepancy vs Phase A.
- 02_211index: 211ontario.ca itself is Cloudflare-Turnstile-CAPTCHA-gated — OUT OF SCOPE
  (CAPTCHA bypass is a prohibited action; not attempted).
- My own brief's named targets: Snow Go zone map (JS-widget-or-not + agency phones), Para
  Transpo appeal/review route, Presto-in-practice, e-Laws FLSA Schedule.

## Sources checked — running log

### ottawa.ca
| URL | method | result |
|---|---|---|
| `.../get-help-clearing-snow` | browser, all 5 tabs clicked via `read_page` refs | 200. Tab 3 ("Apply") carries the full 9-agency contact table + a live "applications closed 2025/2026" banner, invisible to a plain fetch — see findings. |
| `.../essential-health-and-social-supports-ehss` | browser, all 6 tabs clicked | 200. Eligibility tab carries full asset+LICO income tables 01_municipal could not render. |
| `.../water-utility-deferral-program` | browser, Eligibility anchor-tab clicked | 200. Full eligibility criteria, previously unrendered by 01_municipal. |
| `.../accessibility-city` (root) | browser | 200, confirmed reachable (not independently re-swept past what 01_municipal already did). |
| `ottawa.ca` root, first navigation of the session | browser | Served an **Imperva "Additional security check is required" interstitial with a checkbox** on my FIRST request of the day. Did NOT click it (prohibited action). Waited 3s, retried navigation to a different ottawa.ca URL, and it cleared on its own — every ottawa.ca request afterward this session was a clean 200. Recorded as measured, not glossed over: **the first hit of a fresh session can draw a challenge page; it is not durable and does not require bypassing.** |

### octranspo.com
| URL | method | result |
|---|---|---|
| `octranspo.com/en/*` (several paths, 2 tabs, 5+ retries over several minutes) | browser | **Persistent 403, `Microsoft-Azure-Application-Gateway/v2`**, every single attempt, both tabs. |
| Same URLs | curl bare, `curl -A <chrome-UA>`, `r.jina.ai` proxy | **All three succeeded**, immediately after the browser failures, real content verified (75,179-byte reduced-fares page containing "EquiPass"/"Community pass"/"Access pass", not a blocked-200 shape). |
| `octranspo.com/en/sitemap-en.xml` | curl | 200, 18,031 bytes — used to find the real Para Transpo URL paths after two guessed ones (`en/our-services/para-transpo/`, `en/our-services/para-transpo/eligibility/`) 404'd. |
| `.../en/para-transpo/`, `/para-registration/`, `/para-fares/`, `/taxi-coupons/`, `/my-para-transpo/` | curl --compressed | All 200, full content extracted via a small Python HTML-stripper (script/style/comment-stripped, tags stripped, entities unescaped). |
| `.../en/fares/payment/parapay/` | curl --compressed | 200. Surfaced the Presto/O-Payment-now-available note. |
| **Disposition: octranspo.com is "still blocked" for my browser tool specifically this session, "renders fine" via curl.** Both true simultaneously — recorded per the brief's instruction to name the method precisely rather than picking one. This is itself worth a flag: **the WAF block is inconsistent across identical requests within the same day and even within the same tool category** (01_municipal's browser succeeded earlier; mine did not, on the same domain, hours later). |

### e-Laws (ontario.ca)
| URL | method | result |
|---|---|---|
| `ontario.ca/laws/statute/90f32` (French Language Services Act) | browser | 200, but `get_page_text` returned ONLY the word "Current" — same trap-5 shape as Phase A's e-Laws experience. **`read_page filter:all` (full accessibility tree) DID surface real content** — this is the tooling fix: e-Laws' body text is not in the `<article>` element `get_page_text` targets by default. |
| `ontario.ca/laws/regulation/250272` (O. Reg. 272/25, Designation of Areas) | browser, `read_page filter:all` | 200. Full designated-areas table extracted, including "City of Ottawa — All." See findings for the resolved Phase A open question. |

### CNIB / Vision Loss Rehabilitation
| URL | method | result |
|---|---|---|
| `cnib.ca/en/contact/vision-loss-rehabilitation-ontario-ottawa` | browser | Title "Access denied" — confirms 06_snowball's 403, but establishes it's the WRONG DOMAIN, not a live-blocked page. |
| `visionlossrehab.ca/find-a-clinic/` | browser | 404 (guessed URL wrong). |
| `visionlossrehab.ca/` | browser | 200 — live, independent, CARF-accredited VLRC site, CNIB listed only as a "Partner Site." |
| `visionlossrehab.ca/en/locations` | browser | 200, full cross-Canada location table incl. Ottawa: 1385 Bank St, Suite 315, K1H 8N4. |
| `visionlossrehab.ca/en/disability-benefits-navigation` | browser | 200, full GAIN Program page + FAQ accordion (server-rendered, no extra clicks needed). |

### CSC Vanier
| URL | method | result |
|---|---|---|
| `cscvanier.com/en/legal-services/` | browser | Real 404 page — confirms 04_provlocal's original 404 was correct, not a block. |
| `cscvanier.com/en/` | browser | 200. Nav card names the program "Clinique juridique francophone d'Ottawa." |
| `cscvanier.com/en/legal-clinic/` | browser (guess) | 404. |
| `cscvanier.com/sitemap_index.xml` | curl (301 first, then `-L`) | 200 via redirect-follow, 357 bytes, lists 6 sub-sitemaps. |
| `cscvanier.com/page-sitemap1.xml` | curl | 200, grepped for "legal\|juridique" → found the 3 real URLs (current, "-old", and a French-only twin). |
| `cscvanier.com/en/our-services/clinique-juridique/` | curl | 200, 54,151 bytes, full mandate/areas-of-law/helpline content extracted via the same Python stripper. |

### Glebe Centre
| URL | method | result |
|---|---|---|
| `glebecentre.ca/` (curl, `/sitemap.xml`) | curl | **403, Cloudflare block page** (meta-refresh, noindex/nofollow) — genuinely blocked to curl. |
| `glebecentre.ca/` | browser | Served a Cloudflare "Checking your browser before accessing. Just a moment..." interstitial on first load — **NOT a click-required CAPTCHA**, a JS-verification challenge; waited 4s, it auto-cleared with no click, landed on a real 200 homepage. |
| `glebecentre.ca/community-support-services/` (guess) | browser | Real 404 ("Page Not Found... try using the menu or search"). |
| `glebecentre.ca/?s=community+support+services` | browser | Search param ignored, redirected to homepage — this WordPress-ish site's search does not appear to be a plain GET-param search, or the theme intercepts it client-side. |
| Top-nav "Glebe Centre Community Programs at Abbotsford" mega-menu item | browser click | Click registered (no error) but did not navigate — likely a hover-triggered dropdown, not a direct link; `read_page` returned empty on this domain every time I tried it (see Tooling issues below), so I could not enumerate the menu's actual sub-links within the time I gave this lead. |
| **Disposition: genuinely unresolved, not a verified absence.** The org and its seniors-facing site are clearly live; the specific "Community Support Services" program 06_snowball flagged (with the "older adults AND adults with disabilities" hook) was not re-located this pass. Time-boxed, not exhausted — a later agent should try the site's actual search box via UI interaction (not a guessed query-string) or a `wp-json` REST probe if the site turns out to be WordPress (glebecentre.ca's Cloudflare 403 body did not confirm the CMS). |

### Other deferred items
| Item | method | result |
|---|---|---|
| **Overbrook-Forbes CRC (ofcrc.org)** | Wayback CDX API (`web.archive.org/cdx/search/cdx?url=ofcrc.org*`) | First attempt: 504 Gateway Timeout (transient IA outage). Retried once, succeeded: last organisational capture 2002-2003, all 2022+ captures are unrelated SEO/spam squatter content. **Verified: the domain has not been a legitimate org site in over two decades.** See findings for the full disposition and its limits (settles the domain, not definitively the org's fate). |
| **Sandy Hill CHC (sandyhillchc.ca)** | curl (`-w "%{http_code}"`) | `000` — genuine DNS failure, not a JS-shell as 06_snowball described (their 2,154-byte read was likely from a redirect stub or a now-fully-dead intermediate host). |
| **Sandy Hill CHC (sandyhillchc.on.ca)** — the correct domain | curl then browser | curl 200; browser 200, full relaunched (July 2026) site read. "Community & Social Services" sub-page not reached — nav-click did not navigate on two attempts within time budget; genuinely unresolved sub-question, not an absence. |
| **pub-ottawa.escribemeetings.com/filestream.ashx?DocumentId=158734** | browser | Tool message: "responded with a file download instead of a page... Do not retry this URL." **Confirms the document is genuinely live (a real file, not a dead link)** — the earlier curl 403 was bot-blocking on datacenter egress, not death. Did not force a retry per the tool's own instruction; did not chase further given this item traced back to sub-agent 2's Employment Ontario background research (not a core disability program), low marginal value against remaining time budget. |
| **Community Navigation of Eastern Ontario (cneo-nceo.ca)** | browser | 200, full homepage read. Answers 02_211index's open "what is Ottawa's 211 brand" question (see findings) — found incidentally while chasing the DSOER phone-number lead below, which itself was NOT resolved (wrong org — cneo-nceo.ca is the 211 agency, not DSO Eastern Region's operator, which remains Service Coordination Support / scsonline.ca per Phase A). |
| **DSOER direct Ottawa phone line (613-748-5899 vs 1-855-376-3737)** | browser (misdirected to cneo-nceo.ca) | **NOT resolved.** My guess at the likely source URL was wrong (I assumed cneo-nceo.ca hosted a DSO agency page; it does not — it's the 211 delivery agency, unrelated to DSO). Did not re-attempt with a corrected URL given time budget; still open for a later pass. |
| **Orléans-Cumberland CRC (crcoc.ca)** | not attempted this pass | Deprioritized under time triage — lower apparent stakes than the items above (06_snowball's own note says it's a JS/WordPress-boilerplate block, likely resolvable the same way Glebe Centre and CSC Vanier were, via sitemap enumeration, but I ran out of allocated time before reaching it). **Named here explicitly per the brief's requirement to flag what was not chased, not silently drop it.** |
| **211ontario.ca CAPTCHA** | not attempted | Out of scope — CAPTCHA bypass is a prohibited action regardless of research value. |

## Verified absences
1. **Overbrook-Forbes CRC's website (ofcrc.org)** — see above. Grain: the domain specifically,
   not the organisation as a legal entity. Method: Wayback CDX API, dated captures spanning
   2002-2025.

No other absences asserted this pass — everything else either resolved to a live source, or is
recorded as genuinely still-unresolved (Glebe Centre's specific program, DSOER's direct line,
Orléans-Cumberland CRC), which per the brief is explicitly NOT the same thing as a verified
absence and is not written up as one.

## Tooling notes worth carrying forward
- **`read_page` (interactive-filter) returned an empty tree on several domains this session**
  (glebecentre.ca, sandyhillchc.on.ca, cscvanier.com, and intermittently ottawa.ca) even when
  `get_page_text` and screenshots confirmed real content was on screen. Workaround used
  throughout: `get_page_text` for prose, and `read_page filter:all` (not the default
  interactive-only filter) when I needed clickable refs or e-Laws' article body — filter:all
  succeeded where the interactive filter returned nothing, on ontario.ca at least. Not fully
  root-caused; flagged for whoever runs this browser tool next.
- **`computer` scroll actions timed out ("Browser pane is currently hidden") repeatedly** on the
  water-utility-deferral page and a couple of others, while `get_page_text` kept working fine
  through the same period — treated as a rendering/compositing hiccup, not a navigation failure;
  worked around by not depending on scroll position (get_page_text doesn't need the target
  on-screen).
- **`read_page`-ref clicking (`computer left_click` with a `ref` instead of `coordinate`) was
  reliable where coordinate-clicking on a JS tab widget was not** — used throughout for the
  Snow Go / EHSS tab wizards. Recommended default for any future tab/accordion work on
  ottawa.ca's CMS, which reuses this exact tabbed-wizard pattern across many program pages
  (worth assuming any `ottawa.ca` "steps" page has hidden tab content until proven otherwise).
- **e-Laws' body text lives outside the `<article>` element `get_page_text` targets** — use
  `read_page filter:all` there instead. This differs from Phase A's diagnosis (which called
  e-Laws unreadable by curl/jina and readable "in Chrome" without specifying which tool call);
  the refinement here is that even a real browser needs the right EXTRACTION call, not just
  browser rendering.
- **Cloudflare "Checking your browser" and Imperva's checkbox interstitial are different
  things** — the former auto-clears with a wait, no click; a checkbox interstitial (ottawa.ca's
  Imperva page, seen once) would require an actual click and was NOT clicked, per the
  CAPTCHA/bot-detection-bypass prohibition. In this instance it cleared on its own on retry
  without needing the checkbox, but if it had not, the correct move was to stop and fall back
  to curl/r.jina.ai, not to click through.

## Sub-agents
**ZERO spawned.** Everything in this file and the findings file is first-hand browser/curl work.
The task allowed up to 2, one level deep; I judged the remaining deferred-item list (Glebe
Centre's exact sub-page, Orléans-Cumberland CRC, the DSOER phone line) as individually
low-stakes enough not to warrant delegating, especially given the browser-tool flakiness noted
above would have made briefing a sub-agent unreliable without first-hand debugging.

## Tool-call count and time
Approximate: **~85 tool calls** — ~30 browser tool calls (navigate/get_page_text/read_page/
computer/screenshot across ~6 tabs), ~35 Bash/curl calls (including the Python HTML-stripper
invocations and the two Wayback CDX attempts), 2 file writes/re-saves of this pair of files
(this being the third), a handful of Read calls over other finders' files. **I did NOT run out
of WebSearch** — in fact I used zero WebSearch calls this pass; sitemap enumeration, direct
curl, and browser navigation carried the entire sweep, consistent with the brief's "lead with
direct probing" guidance. Wall-clock: roughly 45-55 minutes of active work.
