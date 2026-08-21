# `08_axes` — hunt record (London / Middlesex)
STATUS: IN PROGRESS. Written early per the brief.
Model: Opus (lead). Two Opus sub-agents, one level deep, declared below.

## ⚠ SUB-AGENT SPAWN REFUSED BY THE HARNESS — declared, not hidden

At ~17:29 on 2026-08-21 I issued **both** sub-agent spawns in a single message, each with the
model named **explicitly as `opus`**, each one level deep and each forbidden from spawning
children. **Both were refused by the harness**, verbatim:

> `Concurrent subagent limit reached. You can run 20 subagents at once. Do not retry.
> If the user wants more concurrent subagents, ask them to increase
> CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS.`

This is a WAVE-LEVEL saturation (other areas' finders hold the 20 slots), not a fault in the
spawn. The two briefs were fully written and are reproduced in this file so the split is
auditable and re-runnable. **I ran all eighteen axes myself.** A retry is attempted later in
the run and its outcome is recorded below.

---
---

# ══ PART 2 — THE FINISHER RUN (2026-08-21, ~18:00–19:00) ══
**Model: Opus (lead, named explicitly on this run).**
**Sub-agents: 2, both Opus, one level deep, both forbidden to spawn children — declared below.**

## What I inherited, and what the task brief got wrong about it

I was told `05_news.md` was thin with five open items. **It is not thin — it is 94 KB, and by the
time it died it had CLOSED three of the five and half-closed a fourth.** Reading the file before
re-running the work saved the whole news leg. Stated plainly because the next finisher will face
the same temptation:

| Task brief's open item | Actual state on disk | Where |
|---|---|---|
| 1. The Middlesex s.319 by-law NUMBER | ⭐⭐ **CLOSED — By-law No. 5576**, and it is a **COUNTY** by-law, which flips the answer for seven municipalities. **By-law No. 5577** (s.361 charity rebate) fell out of the same sentence. | `05_news.md:559–654` |
| 2. Did London enact an updated deferral after March 2025? | ⭐ **CLOSED — NO.** Council was asked to take no further action; only the mandatory s.319 deferral is in place, **and it still cannot pay out** (the assessment change it is keyed to is not occurring). It also **corrected Phase A's citation**: the "two people enrolled / $4,400" figures are **a member of the public's submission**, not the City's report. | `05_news.md:8–133` |
| 3. What runs at TVCC Strathroy | **STILL OPEN** — address/phone confirmed current, an **unpublished 2024 move recovered from Wayback**, and a verified absence at TVCC's own-site grain. **→ delegated to Opus sub-agent A this run.** | `05_news.md:844–917` |
| 4. London's appealable "eligibility for special needs housing" | ⭐⭐ **CLOSED** — found in the **Housing Division Notices**, with the reviewable-decision list, **the criteria (which live on a FORM, not a page)**, the appeal route and its timelines. ⚠ A **stale companion document sits beside it on the same page and will misdirect.** | `05_news.md:269–400` |
| 5. The psycho-vocational route for Middlesex residents | **PARTIALLY CLOSED, and it corrected the brief's own number**: the 13.7-year figure is **2023**; the current figures are **156 of 201 after 10.36 years**. ⚠ **Quoting 13.7 as the current state is now wrong.** Whether a *Middlesex* OW client can be referred is **unsettled** — the County's eScribe full-text POST search returns **one** record and it is the City's own report. | `05_news.md:202–268` |

**So my run did not re-do the news leg.** It did the two things nobody had: **the eighteen-axis
table** and **the axes no file in this area had ever touched.**

## Sub-agents — DECLARED (per the brief: what I asked, model named, what came back)

⚠ **Context:** the previous `08_axes` lead's two Opus spawns were **refused by the harness**
(*"Concurrent subagent limit reached… 20 subagents at once"*) — a wave-level saturation, recorded
honestly in Part 1 of this file. **My two spawns were accepted.**

1. **Sub-agent A — `07_browser_sub_tvcc2.md`, model named `opus`, one level deep, no children.**
   Asked: resume the dead TVCC sub-agent **exactly at its live lead** — rebuild the ~346 archived
   PDFs (Drupal `/media/<N>/download` HEAD-scan **and** Wayback CDX, both), download and grep every
   one for `strathroy`/`Albert St`/`N7G`/`245-0999`, recover the **Drupal-403 unpublished node
   `/resource/abs-locations`** (ABS = Autism & Behavioural Services) from Wayback, and fall back to
   annual reports, board minutes, OAP/AccessOAP provider lists and the **old standalone
   `tyketalk.com` Wayback site**. Told: if still unpublished, write a verified absence at a stated
   grain and say the closing move is a call to **519-245-0999** — **do not manufacture a service
   list by inference.**
2. **Sub-agent B — `08_axes_sub_b.md`, model named `opus`, one level deep, no children.**
   Asked: (a) read the **North Middlesex** and **Lucan Biddulph** Community Guides in full —
   ⭐ *"a community guide is exactly where an unpublished fee-assistance line hides"* — and
   establish whether either is a **Middlesex Supports** service provider and under what local name;
   (b) ⚠ **decode `middlesex.ca`'s ROT13-obfuscated emails in the live DOM** (a text scrape
   silently records `@email`), recovering the real Human Services / Middlesex Supports /
   accessibility addresses; (c) verify **Elgin-Oxford Legal Clinic's three-Nation catchment from
   the CLINIC'S side** — the one item Part 1 of this file explicitly declared unfinished.

**Both wrote their files early and re-saved, as instructed** — confirmed on disk during the run
(`07_browser_sub_tvcc2.md` and `08_axes_sub_b.md` both present and growing before either returned).
**Returns are recorded at the end of this file.** ⚠ Per the brief's rule, delegated work
**outlives the agent waiting for it**: if either return is thin, **the file on disk is the record**,
not the summary.

## My own leg — every source, including the empty ones

### ⭐ THE INSTRUMENT THIS RUN CONTRIBUTES TO THE WAVE — the e-Laws REST API
`ontario.ca/laws/...` is a **React shell**. `curl` returns **HTTP 200 / 19,557 bytes for the
French Language Services Act and 19,558 for a completely different regulation** — near-identical
bodies, no law in either, and a keyword grep against them returns a **false absence**. This is a
fifth measured variant of the blocked-200 and the most dangerous, because the surface is a
*primary legal source*.
**Solution, per the brief's "a JS-only search box is a REST endpoint you have not found yet":**
pulled `/laws/static/js/main.ff30c9b4.js` (1,633,955 bytes) and read the base out of the bundle —
`bi="https://www.ontario.ca/laws/api/v2/legislation"`.
- `…/en/doc-search/statute/<id>` → **full consolidated statute** + `comments.consolidationPeriod`
- `…/en/doc-search/regulation/<id>` → **full consolidated regulation**
- `…/en/act-reg/regulation?title=<act>&sort=title` → **every regulation made under an act**
⚠ **Shapes established EMPIRICALLY, as the brief requires for an undocumented endpoint:**
`/en/statute/<id>`, `/en/act/<id>`, `/en/doc/<id>`, `/en/doc-search/<id>/statute` and
`/en/doc-search/act/<id>` **all return well-formed 404 JSON**; only `/en/doc-search/statute/<id>`
works. `?volume=1|2` → 404 (the whole act is volume 0).
**Cost: zero WebSearch. This turned "check the regulation" from a blocked task into two calls.**

### Sources loaded, by axis
**Axis 2 (francophone).** `ontario.ca/laws/statute/90f32` and `/laws/regulation/930398` → **200,
JS shell, no content (recorded as a block, not an absence)** · e-Laws API: FLSA statute (30,370
chars of text, consolidation **2026-01-01**), **O. Reg. 272/25** (the operative designated-areas
table), **O. Reg. 407/94** (the pre-2026 route, still consolidated and agreeing), **O. Reg.
398/93** (63,850 chars, **enumerated, not grepped for the area name**), plus the regulations-under-
act listing that revealed 272/25 exists at all — ⚠ *nothing on the rendered page names it* ·
`carrefourfemmes.on.ca` **200/16,349 b** · `laribambelle.ca` **200/49,975 b** + `/sitemap.xml`
(32 URLs) + `/noncs-de-programme` + `/politique-daccessibilite`.
**EMPTY / FAILED:** `reseaufemmes.on.ca`, `www.reseaufemmes.on.ca`, `reseaufemmes.ca` — **DNS does
not resolve** (⚠ per the brief, *when a domain probe fails the next step is a REGISTRY, not another
domain probe* — I did the registry leg first, which is how the body is evidenced at all, but I did
**not** chase a successor and that is a named gap) · `alsupport.ca` / `www.alsupport.ca` — **DNS
does not resolve**; Assisted Living Southwestern Ontario's real domain is **not established** ·
`laribambelle.ca/enonces-de-programme` — **404 with 36,732 bytes of chrome** (the real slug is
`/noncs-de-programme`; **only the sitemap gives it**) · `/london`, `/centres/london`,
`/centres-on-y-va/london-sarnia` — **200 but JS-populated: static body is chrome + footer only, so
the nine centre addresses were NOT recovered.**

**Axis 17 (military).** `cafconnection.ca/London.aspx` → **200, 301s to
`cfmws.ca/southwestern-ontario/`** (⚠ *a carried `cafconnection.ca` URL is a legacy redirect*) ·
`cfmws.ca/sitemap.xml` → **8,636 URLs, the basis of the network-grain absence** ·
`…/military-family-resource-centre` and `/contact-us` → 200 · the National Child and Youth
Disability Reimbursement Program page → 200, read in full.
**EMPTY / FAILED:** `…/support-services/families/children-youth/families-with-children-youth-with-disabilities`
→ **404 with 24,664 bytes** (real slug is `…/families-with-special-needs`) ·
`…/southwestern-ontario/locations` → **404 with 24,627 bytes** ·
⚠⚠ `swomfrc.ca` and `www.swomfrc.ca` → **200 / 581 bytes, `<title>This site is under
development</title>`, body is an iframe to `searchvity.com`** — **a parked domain serving an ad
page. NEVER SHIP THIS URL.** (Its **email** `programs@swomfrc.ca` is published first-party on the
live CFMWS page and is good — the domain resolves for mail and not for web. Both halves ship.)

**Axis 16 (service dogs).** `autismdogservices.ca/services/` (**`modified` 2026-08-19 — two days
before this sweep**), `/about/` (35,281 b), `wp-json` (51 pages), `wp-sitemap.xml`
(*"dynamically generated on August 21, 2026"*) · `nsd.on.ca/programs/autism/` (21,447 b) +
`wp-json` (44 pages) · `dogguides.com/programs/autism-assistance/` (44,379 b) + `wp-json`.
**EMPTY / FAILED:** `autismdogservices.ca/apply/` → **404 carrying 115,906 bytes — the largest
chrome-bearing 404 measured in this wave** · `nsd.on.ca/how-to-apply/` → 404 (14,566 b) ·
`dogguides.com/programs/` → 404 (24,031 b). ⭐ **All three working paths came from `wp-json`,
exactly as the brief predicts.**

**Axis 13 (registries).** `vulnerablepersonsregistry.ca` → **200, partner list enumerated** ·
`opp.ca` → 200 (**not swept — named gap**) · `strathroy-caradoc.ca` → 200 (**not swept — named gap**).

**Axis 11 / 4 / 14 (own-site legs over an enumerated provider set).**
`cll.on.ca/sitemap.xml` → **125 URLs, complete Squarespace sitemap**; `/community-services` (52,900 b);
`/fee-for-service` (46,260 b) · `huttonhouse.com/sitemap.xml` → **38 URLs** ·
`healthunit.com/wp-json/wp/v2/pages` ×3 pages → **256 pages with `modified` dates**;
`/sexual-health/sexual-health-resources/` (*last updated July 14, 2026*) · `ilcla.ca` → whole site.
**EMPTY / FAILED:** `cll.on.ca/wp-json/...` → **404 (36,151 b)** — it is Squarespace, not
WordPress · `huttonhouse.com/wp-json/...` → **404 (185,032 b)** · `ilcla.ca/wp-json/...` → 404 ·
`www.ilclondon.ca`, `www.neighbourhoodlegal.ca` → **DNS does not resolve** (both were my guesses;
the real hosts are `ilcla.ca` and `nlslm.com`) ·
⚠⚠ **`communitylivinglondon.ca` → 200 but the body is `window.location.href="/lander?…"` — a
PARKED-DOMAIN LANDER.** The live org is at **`cll.on.ca`**. **Do not ship
`communitylivinglondon.ca`.** ·
⚠ **`ilcla.ca` → 200 but REDIRECTS to `ilcla-website.wixsite.com/ilcla`** — the org's own domain
forwards to a **Wix free-tier subdomain**. **Store `ilcla.ca`, never the `wixsite.com` URL.**

### WebSearch used: **ONE**
`service dog organization London Ontario Middlesex training autism assistance dog **Ontario**`
(the mandatory "Ontario" suffix applied). Used only to establish the **provider set**; every fact
shipped came from an own-site leg afterwards.
⚠ **A trap worth recording:** the search result that named **London** was a **HYDRO ONE BLOG**, not
the organisation. The first-party confirmation came from ADS's `/services/` page, and the two are
only *consistent*, not the same evidence. **Had I stopped at the search result I would have shipped
a third-party claim as a catchment.**

### **"I ran out of search": NO.** I used one WebSearch of the ~200-call agent-tree ceiling, deliberately, because every other route was direct URL probing, sitemap enumeration, `wp-json`, or a REST endpoint found by inspection. ⚠ **The ceiling is shared with my two sub-agents**, so the tree's total is theirs plus one.

## Repo pre-check — greps run against `data/` before anything was flagged
| grep | `local_resources.csv` | `programs.csv` | verdict |
|---|---|---|---|
| `ribambelle` | 0 | 0 | NEW |
| `swomfrc` / `Support Our Troops` / `Autism Dog` / `National Service Dogs` / `Dog Guides` / `Social Sexual` / `Community Living London` / `Hutton House` / `Assisted Living Southwestern` | 0 | 0 | NEW |
| `carrefour` | **1** | 0 | ⚠ **NOT a duplicate** — the hit is `loc_csviamonde_specialed` (Conseil scolaire Viamonde, **Hamilton territory**), matching on the word inside French prose. Different body entirely. |
| `CFMWS` / `military family` | **1** | 0 | ⚠ **NOT a duplicate, and it is the informative one** — `loc_borden_mfrc`, **"Borden Family Resource Centre (CFB Borden MFRC)"**, from the Simcoe onboarding. **Different corporation, different community.** ⭐ **But note the contrast that makes this run's absence sharper: Borden is one of the fourteen MFRC communities that DOES publish a `support-to-families-with-special-needs` page. The carried Borden row and a future London row would therefore differ in exactly the way the CFMWS sitemap predicts.** |
| `vulnerable person` | 0 | **9** | ⚠ carried as *programs* (York, Toronto, Tay). **London's is an AUTISM registry — do not flatten it into this pattern**, per `01_municipal.md`'s own caution. |
| `Independent Living Centre` | 0 | **1** | `prog_direct_funding` — the **provincial** Direct Funding programme is carried; **ILCLA is its LOCAL DOOR** and is a `loc_` row, not a duplicate. |
| `French Language Services` | **5** | 1 | ⚠ carried in other areas' rows. **No London/Middlesex FLSA row exists**, and **no row anywhere cites O. Reg. 272/25** — which, since the Act's Schedule was repealed 2026-01-01, means **any carried row citing "the Schedule to the FLSA" is now citing a repealed provision.** ⚠ **Flagged as a possible cross-area defect; NOT asserted as one — I did not read the five rows.** `git log --oneline -- data/local_resources.csv` is the guard a verifier should run first. |

## Verified absences I am asserting — each with GRAIN · METHOD · SOURCE
1. **SWOMFRC publishes no special-needs page.** *Grain:* the CFMWS platform, **whole network**.
   *Method:* full sitemap enumeration (8,636 URLs) + per-community comparison — **not** a keyword
   search for this area. *Source:* `cfmws.ca/sitemap.xml`, 2026-08-21. ⚠ **Absence of PUBLICATION,
   not of service** — I did not phone 519-660-5366.
2. **Neither London nor any Middlesex municipality participates in `vulnerablepersonsregistry.ca`.**
   *Grain:* **that platform**, not "this area". *Method:* the platform's own enumerated partner
   list. *Source:* `vulnerablepersonsregistry.ca`, 2026-08-21. ⚠ **Does not settle** an
   OPP-detachment or fire-service registry; those own-site legs were not run.
3. **The Middlesex-London Health Unit has no disability-keyed sexual-health service.**
   *Grain:* MLHU's own site, whole-site. *Method:* 256 pages enumerated via `wp-json`, then the
   sexual-health hub and resources page read. *Source:* `healthunit.com`, 2026-08-21.
   ⚠ **"No programme keyed to disability", NOT "no help available"** — its clinics are universal.
4. **No London/Middlesex body publishes DTC-form or RDSP-opening help.** *Grain:* the enumerated
   provider set (ILCLA whole site · NLSLM 35 pages · CLL 125 URLs · Hutton House 38 URLs · MLHU 256
   pages). *Method:* own-site leg, each enumerated. ⚠ **The DTC itself is federal and reachable;
   the gap is local human help with the form.** ⚠ **LDSA runs a therapy bursary and was NOT swept.**
5. **The eight Middlesex municipalities are outside the FLSA designated area.** *Grain:* statutory.
   *Method:* the operative regulation, read in full. *Source:* **O. Reg. 272/25, Table item 14**,
   consolidation period 2026-01-01. ⚠ **This is a RIGHT, not an availability** — a regional
   designated agency may serve them anyway, and Carrefour des Femmes explicitly names
   "London-Middlesex". **Both halves ship.**

⛔ ⚠ **THE RECALL LOSS, STATED RATHER THAN ABSORBED.** The 211 family is out of bounds by owner
decision. That instrument's measured value was **discovery BY NEED** — it reached bodies whose
disability hook sits only in eligibility prose (37% of records in one area, **76%** in another).
**Three of my axes are directly weakened by it and each says so in its own row: the
fee-for-service layer (4), sexuality and relationships (11), and DTC/RDSP help (14).** A private
ABA practice, a small agency's relationships class, or a seasonal DTC clinic is exactly the record
that index carried and that no register, sitemap or REST endpoint available to me will surface.

## Named gaps — ranked follow-up list (these are HOLES, not absences)
1. **SOAHAC** (`soahac.on.ca`) — a JS-shell 200 with zero extractable hrefs; `sitemap_index.xml`
   301s. An Aboriginal Health Access Centre with **London and Chippewa sites** — a certain provider
   surface for this population, **still blocked**. Ranked first by the previous lead and I agree.
2. **Assisted Living Southwestern Ontario** — FLSA-designated *"only in respect of the Central Y
   Supportive Housing program"*, i.e. **supportive housing for this population with a legal
   carve-out**, and its real domain is not established.
3. **London Down Syndrome Association** — runs a **therapy bursary**; the likeliest body in this
   area to also help with a DTC form (axis 14's best remaining lead).
4. **Middlesex OPP detachment + Strathroy-Caradoc Police Service** own-site legs (axis 13).
5. **Atlohsa's 21 relevant pages** — sitemap-enumerated, only three read (axis 1).
6. **La ribambelle's nine centre addresses** — JS-populated, not in the static HTML (axis 2).
7. **Local service-dog FUNDING and HANDLER SUPPORT** — the half of axis 16 I did not sweep.
8. **Eight axis-11 providers** not swept: Middlesex Community Living · Crest · Quad County ·
   ANOVA · Women's Rural Resource Centre of Strathroy & Area · Regional HIV/AIDS Connection ·
   London Family Court Clinic · Atlohsa.
9. **CFMWS's adjacent national programmes** — National Inclusion Support Process, Support to Sports
   Participation Grant, Assistive Equipment Grants, National Medical Travel Assistance, Soldier On.
10. **Réseau-femmes du Sud-Ouest de l'Ontario** — FLSA-designated, DNS dead, **no successor
    registry check done**.

## Tool-call count and duration
Approximately **45 tool calls** on my own leg (excluding the two sub-agent trees), over roughly
one hour. **1 WebSearch.** Helper files namespaced under the session scratchpad, never bare `/tmp`
for anything shared.

## Late additions — two of my own named gaps closed before hand-off
- **Axis 13, Strathroy-Caradoc:** `strathroy-caradoc.ca/sitemap.xml` **LOADED-OK, 456 URLs**;
  `/emergency-services/emergency-preparedness/` (97,482 b) and
  `/departments/strathroy-caradoc-police-service/` (94,176 b) both read in full. **No registry.**
  Only disability item is a link out to a **federal** preparedness guide. ⚠ **OPP leg still
  unswept** — `opp.ca/en/programs-and-services/` **redirects to the root**; no guessable
  detachment-level programme index. **EMPTY probes recorded:** `strathroy-caradoc.ca/en/sitemap.aspx`
  and `/Modules/Sitemap/Sitemap.aspx` → **404, each carrying 57,119 bytes of chrome.**
- **Axis 15, London Food Bank:** `londonfoodbank.ca/sitemap.xml` **LOADED-OK, 35 URLs**;
  `/get-help` and `/learn/faq` read in full → **no delivery, no homebound provision.**
  **EMPTY probes:** `sitemap_index.xml` → **404 / 32,979 b**; `wp-json/...` → **404 / 233,706 b**
  (Squarespace, not WordPress). ⚠ Both are fresh instances of the big-bodied-404 trap on a
  Squarespace host — **four measured in this run alone** (115,906 · 233,706 · 57,119 · 36,732 b).

---

# ══ SUB-AGENT B — RETURN, DECLARED IN FULL ══
**`08_axes_sub_b.md`, 651 lines. Model named `opus` explicitly on the spawn. One level deep, no
children (and it spawned none). ~60 tool calls · 83 tool uses reported · 1 WebSearch ·
"I did NOT run out of search."** Full evidence in its file; this is the audit trail, not a
substitute for it.

## What I asked, and what came back

### (1) The two unread Community Guides — ANSWER: **NO, for both**, on four independent legs
**Neither North Middlesex nor Lucan Biddulph runs a "Can I Play Too?"-style recreation fee
assistance programme. There is no local name because there is no local programme.** Not a
fetch-and-grep null — four legs:
- **NM's 2026 guide (32 pp, 75.4 MB)** and **LB's 2026 guide (28 pp)** read **page by page**,
  including **8 image-only pages read visually.**
- ⭐ **NM's own Recreation & Facilities Master Plan says it affirmatively:** *"financial assistance
  programs are provided through the Municipality's **community partners and others such as the
  YMCA and Canadian Tire Jumpstart**."* ⚠ **Found only via the Drupal media scan — it is NOT in the
  sitemap.** The brief's ⭐ document-layer rule earned its place again.
- **The County's own portal** (`familyinfo.ca`, healthline-fed, **not** a 211 host): *"This subsidy
  is available for residents of **Municipality of Southwest Middlesex and Municipality of
  Strathroy-Caradoc**."*
- **The County's media layer, exhaustively enumerated — 2,460 files** — holds a Can I Play Too form
  for **exactly those two municipalities and no others.**

**⚠⚠ THREE DIFFERENT SETS OF NUMBERS — IT IS NOT ONE UNIFORM COUNTY PROGRAMME.** Correction-class,
both sides quoted in its file:
- **Strathroy-Caradoc: its web page says 50%, its own FORM says 75%** — plus **$500/child,
  $1,000/family caps**, a **second programme ("Play It Forward")**, a **second funder (Dairy
  Farmers of Ontario)**, and a **drop-out clawback clause.**
- **Southwest Middlesex: 50% / $300 / $900**, and it **narrows to basketball, hockey and soccer.**
- ⭐ **The disability hook is in ONE of them and not the other: S-C's form names ODSP as proof of
  income; SWM's does not.**
- **Middlesex Centre runs a SEPARATE "Affordable Access to Recreation Program"** — **$300/yr credit,
  per household member, all ages** — ⚠ **with NO disability hook (LICO only, ODSP not named)**:
  correctly filed as **routing knowledge, not a row.**

⚠ **"Middlesex Supports Program" AS A NAME IS NOT CORROBORATED ANYWHERE** — 1,567-URL sitemap,
2,460-file media store, both forms and one WebSearch all return zero. The **mechanism** is
confirmed (*"with the assistance of the County of Middlesex"*). **Not refuted — the eSCRIBE POST
leg was unrun** (its parameter names 500'd) **and, correctly, it did NOT record a GET zero as
evidence**, per the brief's eSCRIBE trap. ⚠ **This bears directly on `05_news.md`'s "Middlesex
Supports Program Funding Agreement" find, which quotes the name from a County agreement.** Both
stand: the agreement uses the name; the public surfaces do not.

### (2) ROT13 emails — **25 addresses decoded, and the decoder is PROVEN by the source itself**
Mechanism: `data-mail-to="<rot13>"` with `/at/`→`@` and `/dot/`→`.`
⭐ **Ground truth, which is what makes this safe to ship:** one element carries **both**
`title="mailto:Communitynavigator@middlesex.ca"` **and** the encoded attribute — **the decode
matches exactly.** That is a positive control, not an assumption.
**The contacts I asked for, all `@middlesex.ca`:** `humanservices@` · `socialservices@` ·
⚠ `socialserves@` (**a second, differently-spelled address, as published** — not a typo I should
silently fix) · `benefits@` · `childcare@` · `outreach@` · `communitynavigator@` ·
**accessibility: `cfinn@` and `dmakrakos@`** · **transit: `countyconnect@`**. Plus 15 partner
addresses including **`info@nlslm.com`**.
⚠ One artefact recorded rather than smoothed: `administration@connexontario.ca&aofc;` — **the
publisher ROT13'd an `&nbsp;` along with the address.**
⚠ **Method caveat, declared:** `tabs_create` and `preview_start` both returned **"Tab cap
reached"** — the nine open browser tabs belong to sibling agents and **it did not hijack one**
(correct; that is shared state). It decoded locally from served HTML instead, and **the embedded
ground-truth `title` attribute substitutes for the live-DOM read.** ⚠ **This means every `@email`
value floating in this area's corpus is now correctable — that is a real defect class closed.**

### (3) Elgin-Oxford Legal Clinic — **CONFIRMED, and the finding is the SPLIT**
Written up in full in `08_axes.md` above. Headlines: **`eolc.ca`** is the real domain
(`elginoxfordlegalclinic.ca` is a **DNS failure**); the clinic names **all three Nations** in its
own catchment sentence **and commits to meeting clients on each reserve by appointment**; it has a
named **Indigenous Justice Coordinator (Sara George)**; **ODSP receipt = automatic financial
qualification**; it **excludes criminal, family and refugee** law. **Middlesex/London go to NLSLM
instead.** ⚠⚠ **LAO's own clinic register OMITS the three Nations from Elgin-Oxford's satellites
while listing a First Nation satellite for a different clinic — so the schema can express it and
this is a data gap in the funder's register, not a convention.** ⚠ **None of the three Nations'
own sites links to the clinic** (all three `wp-json`-searched, all 200 with real bodies) — **the
relationship is published by the clinic and by nobody else.**

## ⭐⭐ A GENUINELY NEW TRAP CLASS, AND IT BELONGS IN THE WAVE'S SHARED LIST
**⚠ THE NORTH MIDDLESEX GUIDE LETTER-SPACES ITS BODY TEXT** (a Canva export). The result is a
**200, a complete body, fully readable by a human — and every keyword grep returns 0, including
for words plainly visible on the page.** It is **not** a blocked 200, **not** a JS shell, and
**not** an encoding failure. **A fetch-and-grep agent reports the document as empty and moves on.**
Two companion traps from the same leg: **image-only PDF pages extract as an empty string**, and
**Lucan's embedded images are JPEG2000, which `sips -Z` silently passes through under a `.png`
name.** ⚠ **The countermeasure is the one the brief already implies and nobody had a reason to
apply: read the pages VISUALLY when the text layer disagrees with what the document obviously is.**

## Bonus corrections this leg produced (not asked for)
- ⚠ **County Connect: Lucan Biddulph's January-2026 guide is ALREADY STALE** against the County's
  **`Aug 17 new schedules and routes`** sheet — **Route 3 has DROPPED Southwold**; fares are **$5
  (Routes 1–3)** and **$5–20 distance-based (Route 4)**; **no service on statutory/civic holidays**;
  **two booking numbers (1-888-465-0783 for R1–3, 519-787-1055 for R4)**; and the Route 4 card/app
  is **still "coming soon"** though the guide promised it for early 2026. ⭐ **The support-person
  free fare is STRENGTHENED to "on all routes"** — which partially answers
  `01_municipal_sub_transport.md`'s **F3** (no application/card/issuing body published).
- ⚠ **Lucan Biddulph's LIVE `/community-guide` page still links `lucan-prod.middlesex.ca`, a
  DNS-dead staging host, and serves the 2023 guide.** The 2026 guide exists **only** on a news
  article. **Do not store the `/community-guide` URL as the guide.**
- ⚠ **Community Navigator (County of Middlesex): THREE DIFFERENT PHONE NUMBERS across two
  first-party pages.** Confidence HIGH on existence, **LOW on the number** — flagged, not resolved.

## Its counts
**HIGH ×6** — Can I Play Too's two-municipality scope · Middlesex Centre's programme **and its
absence of a hook** · County Connect's support-person free fare · the North Middlesex verified
absence · Elgin-Oxford's catchment · the clinic split.
**MEDIUM ×1** — Community Navigator (the three-phone-number problem).
**LEADS ×2** — Crest Support Services · Middlesex Family Connections.
⛔ **Recall loss stated:** *"NM devotes a full guide page to `211southwest.ca`, and Elgin-Oxford
lists it first on its Links page."* — i.e. **the municipality and the clinic both treat the banned
index as the primary directory**, which is the sharpest statement of that cost anyone in this area
has produced.

## Repo pre-check for sub-agent B's finds (run by me, the lead, before any of it is treated as new)
| grep | `local_resources.csv` | `programs.csv` | verdict |
|---|---|---|---|
| `Elgin-Oxford` / `Elgin Oxford` / `eolc` | 0 | 0 | **NEW** |
| `Can I Play` / `Affordable Access to Recreation` | 0 | 0 | **NEW** |
| `AboutFace` / `ATN` / `Autism Dog Services` | 0 | 0 | **NEW** |
| `Jumpstart` | 0 | **2** | ⚠ **NOT a duplicate, and it is load-bearing for the North Middlesex absence.** Both hits are **Simcoe** rows that name Canadian Tire Jumpstart as a *partner* to a municipal fund (*"a maximum funding allocation of $500 per family per year"*, URL repointed 2026-08-20). **Jumpstart is NATIONAL.** So when North Middlesex's Master Plan says its assistance comes *"through… the YMCA and Canadian Tire Jumpstart"*, that is the brief's **"a universal service is not an absence"** rule firing exactly: **there is no municipal programme, and there IS a route.** The honest sentence for a North Middlesex or Lucan Biddulph family is *"your municipality does not run one; apply to Jumpstart or the YMCA directly"* — **not** *"no help available."* ⚠ **We do not currently carry a Jumpstart row of its own**, only mentions inside two Simcoe rows. **Flagged as a probable Layer-1 breadth gap for the census skill, NOT asserted as a defect — I did not read the two rows.** |
