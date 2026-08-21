# Niagara — modality `01_municipal` — HUNT RECORD

Agent model: **Opus (claude-opus-5)**, named explicitly on the run.
Ran 2026-08-21. This file records MY OWN leg (the regional-brand-delivered-per-municipality layer,
the property-tax instrument, the CMSM counters and the police registries). **The twelve municipal
site sweeps were delegated to two declared sub-agents whose own hunt records are inside their files.**

---

## Sub-agents — declared

**Both spawned on `general-purpose` with `model: opus` NAMED EXPLICITLY on the spawn call**
(an unstated model is inherited and silently invalidates the arm). **Neither was permitted to spawn
any sub-agent of its own, and that prohibition was written into both prompts.** Two, one level deep.
Both were instructed — in capitals, unconditionally — to **write their output file early and re-save
as they go**, and explicitly NOT to hold findings for their final message. Both complied: their files
appeared on disk within ~10 minutes of spawn and grew across the run.

| | sub-west | sub-east |
|---|---|---|
| model | **Opus (claude-opus-5)**, named on spawn | **Opus (claude-opus-5)**, named on spawn |
| scope | Grimsby · Lincoln · West Lincoln · Wainfleet · Pelham · Niagara-on-the-Lake | Fort Erie · Niagara Falls · Port Colborne · St. Catharines · Thorold · Welland |
| hosts | grimsby.ca · lincoln.ca · westlincoln.ca · wainfleet.ca · pelham.ca · notl.com | forterie.ca · niagarafalls.ca · portcolborne.ca · stcatharines.ca · thorold.ca · welland.ca |
| output file | `findings/01_municipal_sub_west.md` | `findings/01_municipal_sub_east.md` |

**What I asked each for** (identical structure, different municipalities):
1. **Recreation fee assistance** — sub-east to confirm the three real ones to full depth (Niagara Falls
   Municipal Fee Assistance + Activity Subsidy Fund/policy RCF-RC-1, St. Catharines FAIR, Welland
   Wellness for All) with amounts, income tests, disability hooks, deadlines, exclusions and routes;
   both to hit the **full absence bar** on the nine with none — grain named, own-site leg **including
   the sitemap**, method named, and the *"no programme keyed to disability" vs "no help available"*
   distinction forced (fee-waiver clauses in a Fees & Charges by-law, a financial-assistance line in a
   recreation guide PDF, named charity referrals). Both were given the measured **collapsed-JavaScript-
   accordion** trap explicitly and told to read hidden panel contents out of the raw DOM.
2. **Snow assistance** — capture Grimsby's and West Lincoln's **explicit refusals verbatim** (the
   strongest kind of verified absence); confirm Fort Erie windrow, Niagara Falls windrow+sidewalk,
   St. Catharines sidewalk-only and NOTL's volunteer matching; date Lincoln's discontinued pilot;
   settle Pelham, Wainfleet, Port Colborne, Thorold, Welland; and in every case ask whether the town
   clears windrows for **everyone** (a universal service is not an absence).
3. **Property-tax relief** — the **municipal counter** for each: tax office phone/email/address, the
   page (or the fact the town does not mention the programme at all), the form, and town-specific
   extras (Niagara Falls' mutually-exclusive City deferral and the $102 GIS/ODSP **tenant** water
   rebate; Lincoln's Compassionate Relief; Fort Erie SURF; Welland's water rebate and Hope Centre route).
4. **Specialized transit in each town's own words**, including the stale pages, with an explicit
   do-not-ingest instruction and the requirement to check last-modified before carrying any figure.
5. The extra sweep: **adapted/inclusive recreation · camp subsidy and 1:1 camp inclusion support ·
   accessible parking beyond the provincial permit · water/utility relief · home-accessibility and
   building-permit-fee-waiver grants · vulnerable-person / special-needs registries run by the town or
   its FIRE service** (I told both that these registries almost always live on the fire service's
   pages, not the accessibility page — the NRPS leg I kept for myself).
Both were given, in full: the "Ontario" search-suffix rule with their own namesake list; the
**body-not-status** rule with Niagara's three measured local false-200 variants; `curl --compressed`;
the `r.jina.ai` https-inner-scheme rule and its 422/iframe-warning failure modes; the sitemap and
`wp-json` routes; the **shared per-agent-tree WebSearch ceiling** and the mandatory
"I ran out of search" line; the required `grep` against `data/local_resources.csv` and
`data/programs.csv` before flagging any organisation as new; a **self-namespaced scratch prefix**
(`…/scratchpad/mun01/west_`, `…/east_`); and an instruction **not to commit and never to run
`git add`**.

**What came back:** merged into `01_municipal.md`; their own files are the primary record and carry
their per-agent tool-call counts, WebSearch counts and hunt records. **Their files were re-checked on
disk before anything was said about them** (delegated work outlives the agent waiting for it).

---

## My own sources — every URL I loaded, with what it returned

### Method note applied throughout: **a 200 is verified by its BODY**
I ran a **standing false-200 control** on `niagararegion.ca`:
`https://www.niagararegion.ca/zzz-not-a-real-path-control.aspx` → **HTTP 200, 9,913 bytes,
`<title>Page not Found - 404 Error</title>`.** This reproduces Phase A's measurement to the byte.
I then `cmp`-ed every `niagararegion.ca` fetch against that control file; all were DIFFERENT, so every
regional read below is a real body. **This is a cheap, reliable detector and every Niagara agent
should carry it.** I also read `<title>` on every fetch and recorded byte counts.

### Niagara Transit — `nrtransit.ca`
| URL | result |
|---|---|
| `/specialized-transit/` | **200, 28,260 B, REAL** — twelve municipality blocks, the seven exclusion sentences, rider rules, apply/appeals |
| `/about-niagara-transit/policies-and-by-laws/` | **200, 46,603 B, REAL** — ⭐ the **full Specialized Transit Eligibility Policy inline in a collapsed accordion**, plus NTC By-law 2022-02 and the children's-travel policy |
| `/rider-information/accessibility/` | **200, 11,532 B, REAL** — the Universal Support Person Pass wording; application URL recovered from raw HTML |
| `/fares/` | **200, 11,329 B, REAL** — the dated fare table "As of July 1, 2025", the fare-exemption list |
| `/fares/fares-and-passes/` | **404, 34,474 B of full site chrome** — a true 404 that looks like a page. Real path is `/fares/` |
| `/fares/transit-benefit-pass/` | **200, 10,334 B, REAL** — $50 pass, OW/ODSP auto-qualify, the two-terminal in-person verification |
| `/microtransit/` | **200, 14,952 B, REAL** — and the **iframe pointer that broke the area open** |
| `/microtransit/rider-guide/` | **200, 19,340 B, REAL** — booking-limitation formula, winter access, scooter size |
| `/news/` | **200, 11,854 B, REAL** — 78 items, 9 per page; newest **31 July 2026** |
| `/service-alerts/` | **200, 8,467 B, REAL** — 3 alerts, newest 31 July 2026, **nothing in August** |
| `/spring-2026/` | **200, 15,467 B, REAL** — "specialized transit is not being replaced" |
| `/news/grimsby-connected-podcast/` | **200, 8,580 B, REAL** — dated **31 July 2026**; *"Grimsby hasn't had fixed bus service before. Riders currently rely on Niagara Transit Plus, a pre-booked service"*; a St. Catharines→Winona GO line planned **for 2027** (a plan, not a service — do not publish it as available) |
| `/news/the-future-of-transit-in-grimsby/` (guessed slug) | **404, 34,474 B chrome.** Real slug found by grepping the news index HTML: `/news/grimsby-connected-podcast/`. **A guessed slug 404 here means "wrong slug", not "no article".** |
| `/about-niagara-transit/nt-board/` | **404, 34,474 B chrome** — not chased |

### ⭐ The iframe that settled the area's #1 open question
`https://niagaratransit.tempurl.host/l/wp-content/uploads/umbraco-transit-schedules/microtransit-zones.html?v=2`
— **HTTP 200, 50,215 B compressed / 204,531 B on disk, REAL**, `<title>Niagara Transit Plus -
Microtransit Zones</title>`. Found as `src="…"` inside `/microtransit/`. A Leaflet map whose
`zoneData` object carries **every zone's hours, permitted destinations and "not available" notices**.
- **How I found it:** grepped the microtransit page's raw HTML for `(src|href|data-*)=".*(zone|geojson|json|svg|map)"`. One line. The map is not readable as rendered text; the data is.
- **How I made it safe to read:** I did **not** guess what `canTravelTo` and `notice` mean — I read the
  page's own `createPopupContent()` function and quoted the branch that filters the own-zone out when a
  `notice` exists. The semantics are the source's, not mine.
- **Provenance honesty:** the host looks like staging (`tempurl.host`), and the finder brief says
  staging hosts are archives, never sources. **This one is embedded by the live production page**, so
  it is first-party by reference — recorded that way in the findings, with confidence marked
  medium-high rather than high for that reason alone. Its `startDate` strings ("Monday, April 27",
  "Sunday, April 26") independently match Phase A's dated April 2026 notices.
- **Handling:** I stripped the coordinate arrays with a regex before printing, or the polygon data
  would have buried the config (204 KB → 56 KB).

### Niagara Region — `niagararegion.ca`
| URL | result |
|---|---|
| `/zzz-not-a-real-path-control.aspx` | **200, 9,913 B, FAKE — the control** |
| `/government/budget-taxes/default.aspx` | **200, 23,074 B, REAL** — the deferral, the 10% disability-home exemption, charitable rebate, heritage |
| `/government/budget-taxes/pdf/property-tax-deferral-senior-and-low-income-form.pdf` | **200, 157,351 B, REAL PDF**, 4 pages, extracted with `pypdf`. `Last-Modified: Tue, 25 Jun 2024`; footer "July 2024"; `/CreationDate D:20240625160454`. ⭐ **The eleven-municipality address list that refutes Phase A on Thorold** |
| `/social-services/work-locations.aspx?q=Community+Service+Office` | **200, 13,908 B, REAL** — the five CSOs, identical to Phase A |
| `/social-services/default.aspx` | **200, 15,008 B, REAL** |
| `/social-services/ontario-works.aspx` | **200, 24,129 B, REAL** — enumerated, not mined |
| `/social-services/discretionary-benefits/default.aspx` | **200, 13,192 B, REAL** — the five benefit streams |
| `/social-services/discretionary-benefits/health.aspx` | **200, 14,221 B, REAL** — ⭐ the disability-equipment list and the ADP-first rule |
| `/social-services/discretionary-benefits/utilities.aspx` | **200, 16,680 B, REAL** — ⭐ LEAP / Emergency Energy Fund / water disconnection, **and the commented-out Niagara Kids Benefit notice** |

### Niagara Regional Police — `niagarapolice.ca`
| URL | result |
|---|---|
| `/en/index.aspx` | **301** (47,776 B) — the `/en/` path shape is wrong for this site |
| `/en/sitemap.aspx` | **404** (47,776 B chrome) |
| `/sitemap.xml` | **200, 70,158 B, REAL XML, 296 URLs with `<lastmod>` dates** (root `2026-08-10`) — **this is the way in**; I enumerated it rather than keyword-searching it |
| `/what-we-do/communications-unit/vulnerable-persons-registry-medicalert/` | **200, 83,068 B, REAL** |
| `/community/project-lifesaver/` | **200, 64,645 B, REAL** |
| `/what-we-do/community-safety/coast/` | **200, 81,081 B, REAL** |

### Other
- `https://pub-ntc.escribemeetings.com/?Year=2026` — **200, 42,581 B, REAL.** Reports **3 NTC meetings
  in 2026** (vs 12 in 2025, 14 in 2024). **Could not enumerate agenda items**: the list renders via
  ASP.NET `__doPostBack` and `meetingscalendarview.aspx?Year=2026&Expanded=…` (**200, 42,867 B**)
  returned **no agenda or `filestream.ashx` links** to a plain GET.
- `https://niagararegion.bidsandtenders.ca/Module/Tenders/en` via WebFetch — the bid table is a dynamic
  element that does not render to a fetch. **A failed read, not a negative result.** Recorded as such.
- `https://www.ontario.ca/laws/statute/01m25` — **200, 19,554 B, but a JavaScript shell yielding only
  425 characters of extractable text.** I could not quote the Municipal Act. The s. 319 attribution in
  the findings is therefore marked **MEDIUM** and sourced to secondary Ontario municipal documents.

### Repo de-duplication greps (required before flagging anything new) — run 2026-08-21
`grep -i '<term>' data/local_resources.csv data/programs.csv`:
- "Niagara Transit" · "nrtransit" · "Benefit Pass" · "Voyago" · "microtransit" · "Chair-A-Van" → **0 hits each**
- "Pathstone" · "Search and Rescue Niagara" → **0 hits**
- "niagara" → 15 rows in each file, **all Hamilton-based bodies whose catchment reaches Niagara**
  (`loc_dsohnr`, `loc_passport_hn`, `loc_oh_athome_hnhb`, `loc_bethesda`, `loc_karis`,
  `loc_211_central_south`, `loc_cschn_hamilton`, `loc_ascy`, `loc_epilepsy_sco`, `loc_hiro`,
  `loc_sciontario_hamilton`, `loc_autism_ontario`, `loc_mch_autism_program`,
  `loc_cscmonavenir_specialed`, plus Hamilton programme rows).
  **=> No municipal or regional Niagara programme of any kind is carried today. Everything in this
  modality is new.**
- ⚠ **Pattern-carried-elsewhere hits, which is the de-dup case the brief actually warns about:**
  `prog_tps_vulnerable_person_registry` (Toronto), `prog_hrps_vulnerable_person_registry` (Halton),
  `prog_yrp_vulnerable_person_registry` (York), `prog_yrp_project_lifesaver` (York),
  `loc_coast_halton`. **The Niagara instances are new rows of an existing shape** — author them to
  match those, and expect the **$60 MedicAlert fee** to be the field that differs.

### WebSearch log — all with "Ontario" appended, per the rule
1. `Niagara Transit Commission Voyago specialized transit contract extension 2026 Ontario` — returned
   the **May 2024 award only**. No extension.
2. `"Niagara Transit" specialized transit contract award 2026 September Ontario procurement report` —
   same 2024 award; surfaced `nrtransit.ca/spring-2026` (useful). No extension.
3. `Niagara Region bids tenders RFP specialized transit microtransit operations 2026 Voyago renewal
   Ontario` — same 2024 award; surfaced the bidsandtenders portal. No extension.
4. `Municipal Act 2001 section 319 deferral cancellation taxes low-income seniors low-income persons
   with disabilities Ontario` — confirmed s. 319 as the mandatory instrument and s. 319(4)/349(3) as
   the lien provisions, **from other municipalities' documents, not from e-Laws**.
**My own WebSearch count: 4.** Plus 2 WebFetch. Sub-agent counts are in their own files.
**I did NOT run out of search.** The area was resolved almost entirely by direct URL probing, sitemap
enumeration, raw-HTML/iframe extraction and one PDF.

---

## VERIFIED ABSENCES asserted in this leg

**1. Niagara Transit publishes no per-municipality specialized-transit provider or hours.**
- **Grain:** the twelve municipality blocks on `nrtransit.ca/specialized-transit/` — the only page
  that claims per-area variation.
- **Method:** raw-HTML read of all twelve blocks (not rendered text), plus a link inventory of the page.
- **Finding:** the page states *"A unique provider serves each area with varying operating hours and
  features"* and then publishes, per municipality, **only** a Direct Service Zones list and (for seven)
  the exclusion sentence. **No provider name. No hours. No per-municipality booking line.**
- **This is an absence of PUBLISHED INFORMATION, not an absence of providers.** Phase A's open item #2
  stands. **Do not infer twelve named providers from that sentence.**

**2. No microtransit in Thorold.**
- **Grain:** the live microtransit zone table for the whole region.
- **Method:** `zoneData` read from the production-embedded zone map; `Thorold: { active: false, hours:
  'No service at this time', canTravelTo: [], transitHubs: [] }`.
- **Not a hardship finding** — Thorold has the St. Catharines fixed-route network and in-town
  specialized transit. **But telling a Thorold resident to "use microtransit" would be wrong.**

**3. No in-town public transport of any kind in Wainfleet or West Lincoln.**
- **Grain:** both NT products, region-wide, from their two authoritative surfaces.
- **Method:** the specialized page's exclusion sentences (*"You cannot travel within Wainfleet."* /
  *"…within West Lincoln."*) **AND** the zone data's `notice: 'Travel within Wainfleet is not
  available.'` / `'Travel within West Lincoln is not available.'`, cross-read against the map's own
  rendering function. Neither municipality has a fixed route (Phase A).
- **Two independent first-party surfaces agreeing.** This is the strongest absence in the sweep, and
  it is the "no help available" kind, not the "no programme keyed to disability" kind — so it must be
  said plainly to a family rather than left as silence.

**4. No microtransit anywhere in Niagara on Sundays or holidays, except Niagara Falls.**
- **Grain:** all seventeen zones in the live zone table.
- **Method:** every zone's `hours` string reads `Sun/Holidays: No Service` except Niagara Falls
  (`Sun/Holidays: 7am-9pm`).

**5. Niagara Region publishes no by-law number or Municipal Act section for its property-tax deferral.**
- **Grain:** the Region's tax page and its 4-page application PDF — the two documents a resident is
  pointed at.
- **Method:** full read of both, including PDF text extraction.
- **Note:** an absence of a CITATION, not of the programme. Phase A's "By-law 87-2001" is unconfirmed
  first-party from the Region.

**6. The City of Thorold is not listed on the Region's tax-deferral application form.**
- **Grain:** page 4, "Area Municipal Addresses", of the July 2024 form.
- **Method:** `pypdf` text extraction of all 4 pages; the list enumerates **eleven** municipalities.
- **Refutes Phase A's "all four are named on the Region's application form."** Both sides quoted in
  the findings file.

**7. No published cost for Project Lifesaver Niagara.**
- **Grain:** the NRPS Project Lifesaver page.
- **Method:** full main-content read. The page routes to SARN for registration and prints no fee.
- **An absence of a published figure. Do not infer "free"** — the sibling MedicAlert registry on the
  same site charges $60/yr, so silence here is not evidence of no charge.

**8. No Niagara Transit notice of any change to specialized transit before the 31 Aug 2026 contract
   expiry.** Grain: `nrtransit.ca` news (78 items) and service alerts. Method: both indexes read; newest
   item on either is **31 July 2026**. Four further methods (eScribe 2026 portal, bidsandtenders,
   3 WebSearches) found no extension or re-award. **Absence of a notice is not a notice** — recorded as
   *not settled*, with the both-windows phrasing rule written into the findings file.

---

## Blocks hit, and how I got round them (or didn't)

| block | route round it |
|---|---|
| `nrtransit.ca` fare page path wrong (`/fares/fares-and-passes/` 404 w/ 34 KB chrome) | grepped the nav for `href=".*fare"` → `/fares/` |
| Specialized eligibility policy only referenced, never shown | it is **inline in a collapsed accordion**; plain `curl --compressed` of the policies page returns the whole text — no browser needed |
| Support-person application route not in prose | recovered from raw HTML `href="https://forms.nrtransit.ca/Support-Person-Application"` |
| Microtransit zone map unreadable as text | it is an **iframe**; found the `src` by regex, fetched the child document with a `Referer`, stripped coordinate arrays, read the config **and the rendering function** |
| Grimsby news slug guessed wrong (404) | grepped the news index for `href="/news/…"` → real slug `grimsby-connected-podcast` |
| eScribe NTC meeting list is `__doPostBack` | **NOT SOLVED.** Would need a browser to drive the widget. Recorded as a failed read |
| bidsandtenders table is dynamic | **NOT SOLVED** by WebFetch. Recorded as a failed read, not as "no tender exists" |
| `ontario.ca/laws` is a JS shell (425 chars of text) | **NOT SOLVED.** s. 319 attribution downgraded to MEDIUM and sourced secondarily rather than asserted |
| `niagarapolice.ca/en/…` 301s and 404s | `/sitemap.xml` is real (296 URLs + lastmod) — enumerated it |

---

## ⚠ A NEW measured trap this leg produced — propagate it to the other W1 areas
**HTML COMMENTS RENDER AS BODY TEXT IN A TAG-STRIPPING EXTRACTOR, AND THEY MANUFACTURE FALSE
STALENESS FINDINGS.**

Niagara Region's CMS leaves retired banners in the served HTML as `<!-- … -->`. My extractor stripped
tags but not comments, so **three retired banners surfaced as live page copy** in one session:
- *"Learn about our closures and service disruptions due to COVID-19"* (on the CSO page, in August 2026)
- *"Due to winter weather, some programs and services may be closed or cancelled"* (in August)
- *"The Niagara Kids Benefit ends Dec. 31, 2023."* (on the Utility Benefits page)

I was one step from writing "the Region's social-services pages are stale." **They are not** — those
banners are correctly commented out and invisible to users. Checking the surrounding bytes
(`repr(h[i-700:i+400])`) showed `<!--` in every case.

This is the **mirror image of the accordion trap** and it is more dangerous, because the accordion trap
*hides a real programme* whereas this one *invents a defect*. Two rules follow:
1. **Strip `<!--.*?-->` before extracting text**, or you will publish false staleness claims.
2. **Then go back and read the comments deliberately** — because the third one was the single most
   valuable artifact of the day: the Region's own dated wind-down notice for the Niagara Kids Benefit,
   which settles Phase A's open item #6 and which nobody found precisely because it is invisible.

Adds to Niagara's trap catalogue (Phase A contributed variants 5–7):
**8. A tag-stripping extractor reads commented-out HTML as live copy** — both a false-staleness
generator and, read deliberately, a source of retired first-party notices.
Also re-confirmed this leg: the `niagararegion.ca` **9,913-byte false-200** (byte-identical control
reproduced exactly), and **true 404s carrying 34–48 KB of usable site chrome** on `nrtransit.ca`
(34,474 B) and `niagarapolice.ca` (47,776 B).

---

## Counts
- **My own tool calls: ~40** (curl probes, python extraction, PDF extraction, greps, file writes,
  1 ToolSearch, 4 WebSearch, 2 WebFetch). **Ran roughly one hour** alongside the two sub-agents.
- **My own WebSearch: 4 of the ~200 per-agent-tree ceiling.** **I did NOT run out of search.**
  Sub-agent WebSearch counts are recorded in their own files; the tree total is well under the cap.
- Sub-agents spawned: **2, both Opus named explicitly, one level deep, neither allowed to spawn.**

---

# ADDENDUM — sub-agent completion, declared

Both sub-agents completed and returned final reports. **Both files were re-checked on disk before
anything was said about them**, per the rule that delegated work outlives the agent waiting for it.

| | sub-west | sub-east |
|---|---|---|
| model named on spawn | **Opus (claude-opus-5)** | **Opus (claude-opus-5)** |
| final file size | **171,615 bytes** | **201,217 bytes** |
| tool calls reported | **63** | **~64** |
| **WebSearch reported** | **0** | **0** |
| "I ran out of search" | **Not applicable — did not use any** | **Not applicable — "I did not start"** |
| sub-agents of its own | **none** (prohibited, and complied) | **none** (prohibited, and complied) |
| candidate blocks | 24 high · 9 medium · 3 low · **48 verified absences** | 23 high · 5 medium · 4 low/unsettled |
| enumeration volume | 137-URL nav enumeration on notl.com; sitemaps on the other five | **2,546 URLs enumerated**, 59 HTML pages, 9 PDFs, 6 sitemaps |

**Agent-tree WebSearch total: 4 (all mine) of the ~200 ceiling. NOBODY RAN OUT OF SEARCH.**
Tree tool calls: ~40 (me) + 63 + 64 = **~167**.

### Two process findings worth propagating
1. **A stable file size is not a finished file.** Both agents wrote early as instructed, but both left
   their final sections as **`_pending_` / `_(pending)_` placeholders** — NOTL in the west, Port
   Colborne and Thorold in the east. Both files then went *stable in size for over two minutes*, which
   is indistinguishable from completion by any size-based check. I grepped for the placeholder tokens,
   found three unfinished municipalities, and sent each agent a targeted follow-up naming the missing
   municipalities and the specific questions. **Both then produced their richest work** — Thorold and
   NOTL ended up among the four most valuable municipalities in the modality. **Check CONTENT for
   placeholder tokens, not size, before believing a sub-agent is done.**
2. **Both agents tried and failed to reach me by name.** Sub-west: *"I attempted to message the
   orchestrator via `SendMessage` but no agent named `general-purpose` was reachable."* Sub-east said
   the same. Neither lost work — both had written their files, exactly as the brief's write-early rule
   is designed to guarantee — but **a sub-agent that had held its findings for its final message and
   also failed to address the orchestrator would have lost everything.** The write-early rule is what
   made the addressing failure harmless. **When briefing sub-agents, tell them the file is the
   deliverable and do not rely on agent-to-agent addressing working.**

### The correction I made against a sub-agent
Sub-west reported the West Lincoln in-town transit question as *"SETTLED 3-to-1 against West Lincoln"*,
concluding the town's own page was *"almost certainly wrong and is steering disabled residents away
from the one service that works."* **I overturned it in Part 9.1.** Its supporting quote (Grimsby's
"travel anywhere within Grimsby, Lincoln, Pelham, Wainfleet, and West Lincoln") is a list of
destinations reachable **from** Grimsby, not a statement about in-town service **inside** West Lincoln.
My regional zone data carries West Lincoln with an explicit `notice: 'Travel within West Lincoln is
not available.'`, and the map's own render function strips the own-zone entry when a notice exists.
**Three first-party sources agree with West Lincoln's page, including West Lincoln's page. The town is
telling the truth.** Acting on the sub-agent's version would have sent a disabled resident to book a
trip that does not exist. **This was catchable only because the legs were run separately and merged
against each other.**
