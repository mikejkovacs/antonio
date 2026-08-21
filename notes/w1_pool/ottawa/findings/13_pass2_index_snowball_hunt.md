# Hunt record — `13_pass2_index_snowball` (Ottawa, pass 2)

**Model: Opus (claude-opus-5).** Fresh WebSearch budget. Started 2026-08-21.

STATUS: IN PROGRESS — written early, re-saved as work proceeds.

## Ran out of search?
NOT YET — will be stated definitively at close. (Mandatory line.)

## Log
- Read `00_finder_brief.md`, `00_pool_schema.md`, `00_scope_rulings.md`,
  `ottawa_pool_summary.md`, and derived the 34 single-witness SHIP list from
  `ottawa_pool.csv` by script (modality field, `_hunt` suffix normalised).

## Job 1 — champlainhealthline taxonomy driven node-by-node (COMPLETE for the disability tree)

**Method, and it cost ZERO WebSearch.** `champlainhealthline.ca` serves plain `curl --compressed`
with a browser UA (default curl also works; no proxy needed). Platform = ASP.NET WebForms.

- `https://www.champlainhealthline.ca/listCategories.aspx?id=10014` (LOADED-OK 200, 12,683b)
  = the "People with Disabilities" category page. It enumerates **22 leaf links / 21 distinct
  node ids** (`Children and Youth with Disabilities` and `Children with Complex Needs` share
  id 10136). Pass 1 pulled THREE (10164, 10296, 10929). **I pulled all 20 distinct ids.**
- `listServices.aspx?id=<node>` returns the node's **full, unpaginated** list. No cap observed.

**⚠ The two-alphabetical-runs trap is mechanically solvable on this platform and I solved it
mechanically, not by eye.** The in-region run is rendered by the ASP.NET repeater
`ctl00_ContentPlaceHolder1_rptRegionalServices_*` under the label `lblServicesIn` ("These
services serve all or part of Champlain"); the second run is `rptOtherServices` under
`lblServicesOutside`. My extractor keys off the repeater id in each row's element id, so the
boundary is read from the markup, never from where the alphabet restarts.

**Node yield (IN-region / OUT-of-region-but-serving):**

| node id | node | IN | OUT |
|---|---|---:|---:|
| 10471 | Advocacy and Social Action for People with Disabilities | 26 | 15 |
| 402596 | Assisted Living for Adults with Physical Disabilities | 12 | 2 |
| 10164 | Caregiver Support Services *(pass 1 pulled)* | 20 | 5 |
| 10136 | Children and Youth with Disabilities / Children with Complex Needs | 46 | 18 |
| 10882 | Community Living Services | 9 | 1 |
| 10883 | Community Support Services | 58 | 2 |
| 10707 | Employment Assistance for People with Disabilities | 25 | 4 |
| 10448 | Financial Assistance for People with Disabilities | 22 | 21 |
| 10428 | Fitness, Recreation, and Social Programs for People with Disabilities | 47 | 12 |
| 10116 | Home Modification | 8 | 4 |
| 10295 | Housing and Residential Services for People with Developmental Disabilities | 36 | 2 |
| 10296 | Independent Living Supports *(pass 1 pulled)* | 18 | 0 |
| 10728 | Learning Disabilities | 5 | 4 |
| 10120 | Life Skills for People with Disabilities | 34 | 4 |
| 10273 | Mental Health for People with Developmental Disabilities | 7 | 3 |
| 10121 | Ontario Health atHome | 5 | 0 |
| 10276 | Respite Care Facilities for Adults with Disabilities | 41 | 2 |
| 10929 | Respite Care for Children with Disabilities *(pass 1 pulled)* | 17 | 3 |
| 10977 | Service Animals | 1 | 3 |
| 10942 | Vehicle Modification | 2 | 3 |

**Totals: 439 in-region + 108 out-of-region rows → 381 DISTINCT record ids** (records appear
under several nodes). **177 of the 381 carry an Ottawa-area postal address.** Scripted diff of
those 177 against every name/rationale/url/provenance string in `ottawa_pool.csv` left **73
Ottawa records with no name match anywhere in the frozen register** — the unconverged tail pass 1
predicted. Those are then read record-by-record for eligibility (below), because the index both
under-includes and over-includes.

## The taxonomy sweep extended past the disability category

Pulled the leaf lists of four adjacent categories (all `listCategories.aspx?id=`, all LOADED-OK
200 via curl+browser-UA):

| id | category | leaf nodes enumerated |
|---|---|---:|
| 402553 | Respite Care | 9 |
| 11474 | Rehabilitative Care | 30 |
| 10960 | Indigenous Communities | 8 |
| 10029 | Legal Services | 10 |

Then pulled eleven of their nodes the disability tree does not reach: 10347 Adult Day Programs
(44 IN / 2 OUT) · 11481 Developmental Disabilities Rehabilitation (1/0) · 11475 Acquired Brain
Injury Rehabilitation (4/0) · 11476 Amputee Rehabilitation (1/0) · 11485 Neurological
Rehabilitation (4/1) · 11486 Pediatric Rehabilitation (8/0) · 11499 Spinal Cord Injury
Rehabilitation (3/0) · 10639 Consent/Capacity/Substitute Decision Making (**0**/2) · 402568
Patient Rights (**0**/4) · 402616 Indigenous Friendship Centres (**0/0**) · 10071 Health Centres
and Programs for Indigenous Peoples (20/12).

**Grand total enumerated across all 31 nodes: 470 distinct records.**

## Cap testing — is `listServices.aspx` capped?

The brief's rule is that a community-index keyword search silently caps and the cap is
instance-specific. **This platform's taxonomy listings show no cap.** Evidence: node sizes are
irregular and non-round across unrelated queries — 86, 64, 59, 60, 45, 43, 38, 29, 21, 12, 9, 5,
2, 1, 0. A cap announces itself as a round number repeating; nothing repeats here and nothing is
round. `listServices.aspx?id=<node>` renders the whole node in one unpaginated page with no
"load more" control in the markup. **The 500-result cap pass 1 measured belongs to
`211ontario.ca`'s Findhelp keyword search, and does not transfer to this platform.**

## French-language listings — checked, and a clean negative

The platform exposes `listFrenchServices.aspx?id=<node>` (the link is present but
`display:none` in the markup, behind a stale comment reading *"'View French Services' Link
Hidden - Delete If they haven't changed their mind by Sept 2019"* — the endpoint still works).
Pulled two of the largest nodes and diffed record ids by script:

- node 10428 — **24 French-flagged vs 59 English; French-only records: 0**
- node 10136 — **26 French-flagged vs 64 English; French-only records: 0**

**Verified negative, at a named grain and method:** on champlainhealthline the French listing is
a strict SUBSET flag on the same records, not a separate record set. No record is findable only
in French. This independently corroborates, on the *other* platform, pass 1's same conclusion
about `211ontario.ca`. It does not mean French search is redundant for other purposes.

## Blocked / difficult clients, and which one worked

| target | what happened |
|---|---|
| `champlainhealthline.ca` (all paths) | **No block at all.** Plain `curl --compressed` with a browser User-Agent returned full bodies on every one of ~50 requests. No proxy, no browser, no WebSearch. This is the cheapest high-yield surface in the Ottawa sweep and pass 1 used 3/21 of it. |
| `211ontario.ca` | default curl **200 / 5,224b**; curl with full browser headers **200 / 5,224b — byte-identical**. A 200 that is not a read: the thin JS/CAPTCHA shell the register already holds as O206. **Two clients varied, same result** — consistent with pass 1. |
| `https://r.jina.ai/https://211ontario.ca/` | **429 `RateLimitTriggeredError: Per IP rate limit exceeded`.** ⚠ Recorded precisely because this is a **client-side rate limit, not a host block** — a later agent must not read this as "211ontario blocks proxies." Retry from a different egress or after a wait. |
| `daneo-raipheo.ca` (DANEO's published domain) | **curl exit 000 — does not resolve**, apex and `www`, TLS and plain. The healthline record for DANEO is real and dated 2025-10-14; the domain is not. Registry-vs-domain split, flagged for a phone/registry check rather than asserted as dead. |
| `ottawaspecialhockeystars.ca` (Special Hockey Heroes' published site) | **curl exit 000 over TLS; 301 with an empty body over plain HTTP.** The healthline record is the freshest in my pile (updated 2026-07-10) and the web surface is dead — record fresh, site not. |
| `stridewheelchairsplus.ca` | 200 / 32,520b but only ~3.5 KB of extractable text — JS-heavy. Enough to confirm liveness, **not** enough to read programme prose from. Flagged rather than treated as read. |
| `socialnetwork.cfsites.org` | 200 / **1,210 bytes** — a near-empty free-host page. A 200 that is not evidence of an operating web presence. |
| `propellerdance.com`, `ottawafoyerspartage.org`, `ocl.ca`, `sonshinefamilies.ca`, `carefor.ca`, `coalitionottawa.ca` | all **301 on the first form I tried**; all resolved LOADED-OK 200 on `curl -sL` with the redirect followed. Logged so a later agent does not read the bare 301 as a dead site. |

## Verified absences and non-absences

1. **`Indigenous Friendship Centres` (node 402616) is EMPTY — 0 in-region, 0 out-of-region.**
   **This is NOT an absence.** Odawa Native Friendship Centre is in Ottawa and is already
   register row O260; the Indigenous bodies are filed under node 10071 instead. Grain: an empty
   taxonomy node on one index. Method: full node pull plus a cross-read of node 10071 (20
   in-region records). Recorded so a later agent does not write the absence.
2. **`Consent, Capacity, and Substitute Decision Making` (node 10639): 0 in-region records.**
   Its only entries are the province-wide Consent and Capacity Board (Toronto) and the
   Psychiatric Patient Advocate Office (North York), both under `rptOtherServices`. **Grain: an
   absence in champlainhealthline's SDM node, NOT a verified absence of guardianship/SDM help in
   Ottawa** — the four legal-clinic rows already in the register may do this work unfiled.
   Method: full node pull. Flagged for the verifier; not asserted as a service absence.
   `Patient Rights` (402568) is identical in shape: 0 in-region, 4 Toronto bodies.
3. **SWAM Ottawa (register O321) has no champlainhealthline record**, and neither does **Miracle
   League of Ottawa (O102)**. Grain: absent from *this index's disability taxonomy*, across all
   381 distinct records in the 20 disability nodes. Method: full node enumeration, name-matched
   by script rather than by keyword search (a keyword search would have been the weaker test).
   **Not an absence of the organisations** — small volunteer bodies often never register.

## Sub-agents — declared

Two, both **Opus (claude-opus-5) named explicitly on the spawn**, both one level deep, both told
they may not spawn any of their own, both told to write their files EARLY and re-save, both
capped at 40 WebSearch calls because the ~200 ceiling is per AGENT-TREE and fan-out is not free
search capacity.

- **Sub-agent A — `_subagent_p13a_corroborate.md` / `_hunt.md`.** Asked to put an independent
  second witness on **17 of the 34** single-witness SHIP proposals (O075, O076, O085, O102,
  O107, O154, O162, O172, O174, O210, O247, O260, O283, O285, O299, O313, O322), told what
  counts as a second witness, and handed the champlainhealthline access recipe including the
  `rptRegionalServices` / `rptOtherServices` repeater rule so it could not fall into the
  two-alphabetical-runs trap.
- **Sub-agent B — `_subagent_p13b_leadpile.md` / `_hunt.md`.** Asked to walk **20 LEAD-pile
  organisations' own sites** and clear or reject each with evidence, with the ROSSS 65+ conflict
  and the Glebe/Good-Companions age question called out as load-bearing, and with
  **Overbrook-Forbes CRC explicitly excluded as already-resolved-dead so it would not be
  re-opened**.

What each returned is recorded at the bottom of this file.

## Tool-call count and runtime

Approximately **45 tool calls** by me directly at this point (the great majority `curl`/`python`
inside `Bash`, batched — the 31 node pulls and ~40 record pulls were 6 Bash calls, not 70), plus
the two sub-agent trees. **WebSearch calls by me: ZERO.** The entire Part 1 and Part 4 sweep —
470 records across 31 taxonomy nodes, ~40 record-detail reads, ~28 own-site probes — was done
with direct URL probing, which is exactly the order the brief prescribes.

## Helper files

Namespaced to `/tmp/p13/` (never bare `/tmp`), per the shared-sibling rule: `fetch.sh`,
`extract.py` (listing parser, repeater-aware), `rec.py` (record-detail parser), `nodes.json`,
`recs.json`, `records.json`, `ship34.txt`, `leadpile.txt`, and the raw `n_*.html` / `n2_*.html` /
`d_*.html` / `s_*.html` captures.

## One named pass-1 budget casualty, re-checked — and it turns out it was ALREADY resolved

`02_211index` named three casualties of hitting the 200/200 ceiling, the third being **Down
Syndrome Association – National Capital Region**, which it *"could not independently re-verify
beyond the original index listing, left at medium/lower confidence."* I re-checked it, and then
checked the register before claiming anything:

- `https://dsancr.com/` **LOADED-OK 200, 14,870b** (curl -L + browser UA). Body carries a live
  bilingual events calendar: **GO21 Walk, Saturday September 19 2026, Andrew Haydon Park, 3127
  Carling Ave** and **AGM, Wednesday September 23 2026, at Andrew Fleck Child Care Services** —
  a dated first-party artifact, and it also names a **Play Group / Groupe de jeu** programme.
- `https://www.dsancr.ca/` and `https://www.downsyndromeottawa.ca/` — **curl exit 000, neither
  resolves.** The live domain is the **`.com`**.
- ⚠ `https://dsancr.com/wp-json/wp/v2/pages` returned **HTTP 200 with 14,871 bytes of HTML**, not
  JSON — the site is not WordPress and the REST path silently serves the front page. Another
  variant of the misleading-200 worth logging: a `wp-json` 200 that is simply the site's own
  index page.

**But the register already had this**, and I checked before writing a claim about it: **O118's
`urls` field already carries `https://dsancr.com/` with "Sept 2026 events listed live", its
`currency_evidence` already reads "Live events calendar shows AGM dated 2026-09-23 at a named
venue", and its `confidence` is already `high` with disposition `SHIP`** — because
`06_snowball`'s SEAC sub-agent reached it independently and found it on **four** separate
SEAC/CCES rosters. So `02_211index`'s self-reported casualty was covered by another modality and
the consolidation captured it. **Recorded as a third-time re-confirmation, not as a new find** —
the cheap check came first, not last.

## 211north.ca — the client-variation test, and the recipe pass 1 could not find

Pass 1 recorded `211north.ca` as *"403, Cloudflare block. Worked around entirely via the browser
MCP tools."* **The browser was never necessary**, and the brief's own rule found it:

| client | result |
|---|---|
| default `curl --compressed` | **403**, 1,851b |
| `curl` + browser UA + `Accept` / `Accept-Language` / `Sec-Fetch-Mode: navigate` / `Upgrade-Insecure-Requests` | **200, 10,993b — full body** |
| `https://r.jina.ai/https://211north.ca/` | **200 carrying `Warning: Target URL returned error 403: Forbidden`** — a proxy 200 wrapping an upstream failure. **A seventh measured misleading-200 variant for the register's list.** |
| `https://r.jina.ai/https://211ontario.ca/` (earlier, unrelated) | **429 `RateLimitTriggeredError: Per IP rate limit exceeded`** — a CLIENT-side rate limit, not a host block. Do not record 211ontario as proxy-blocked on this evidence. |

**The search is a plain GET, so the autocomplete widget that defeated pass 1 never has to be
touched.** Parameters read off the homepage form markup: `sa` · `searchLocation` · `latitude` ·
`longitude` · `topicPath` · `sd` · `ss` · `exct` · `l` · **`pg`**.

⚠ **`pg` is the page parameter and it is the ONLY one.** I tested `p=2`, `page=2`, `start=25` and
`from=25`: **all four return HTTP 200 with a full-looking 25-record page that is silently page 1
again.** Only `pg=2` advances (verified by the first record's name changing). That is a textbook
silent-failure bug — four wrong guesses all look like success — and it is why this is written
down rather than left as tacit knowledge.

Working call for reuse:
`https://211north.ca/results/?sa=in&searchLocation=Ottawa%2C+ON&latitude=45.4215&longitude=-75.6972&topicPath=<TP>&sd=25&ss=string&exct=0&l=en&pg=<N>`

**Node ids are published nowhere.** I recovered them by iterating `topicPath` 25–52 and reading
each response's `<title>`, which names the node. **The Disabilities branch is topicPath 33–42**
(33 Employment · 34 Developmental · 35 Assistive Devices · 36 Home Repairs · 37 Associations ·
38 ODSP · 39 Learning Disabilities · 40 Physical · 41 Parking Permits · 42 Transportation).
Record markup is `<div class="record-list-row" data-id="<8-digit id>">`, and **the ids are the
same 8-digit space as 211ontario.ca** — the shared-backend finding re-confirmed from a third
angle. Record pages are `211north.ca/record/<id>/` and carry Description, **Eligibility**,
Application Process, Documents Required, Fees, Service Area(s), Languages, Hours and a dated
**"Last Verified On"**.

**Cap testing:** every one of the ten nodes terminated naturally — a short final page, then zero.
Page counts 1,3,2,1,3,1,1,7,1,1; record counts 21, 58, 48, 6, 59, 10, 0, 154, 6, 17. Nothing
round, nothing repeating. **No cap was hit on this platform's topic search at sd=25.**

## Additional verified non-absences

4. **211north node 39 (Learning Disabilities) returns ZERO Ottawa records.** **NOT an absence.**
   Checked the sister index's same node first, per the rule: **champlainhealthline node 10728
   carries 5 in-region records**, and the register already holds **LDAO-C (O119) at three
   modalities**. Filing artifact on this skin. Same shape as the empty Indigenous Friendship
   Centres node in Part 4 — **two independent instances of an empty node that means nothing**,
   which is itself worth carrying forward as a pattern.

## Revised tool-call count and runtime

Approximately **70 tool calls** by me directly, almost all `curl`/`python` batched inside `Bash`
(the 41 taxonomy-node pulls, ~50 record-detail reads, ~28 own-site probes and the 28-value
`topicPath` scan were roughly a dozen Bash calls, not two hundred). Plus the two sub-agent trees.
**WebSearch calls by me: ZERO.**

## I ran out of search — NO.

**I did not run out of search, because I did not use it.** Zero WebSearch calls. The mandatory
line, stated affirmatively: a fresh 200-call budget was granted for this pass and **none of it
was spent by the parent agent**; both indexes yielded entirely to direct URL probing and taxonomy
enumeration. My two sub-agents were each capped at 40 calls and report their own counts and their
own ran-out lines in their hunt records.

---

## Sub-agent returns — declared

### Sub-agent B (Opus, `claude-opus-5`, named explicitly) — the LEAD-pile walk
**Files on disk: `_subagent_p13b_leadpile.md` (76,721b) and `_subagent_p13b_leadpile_hunt.md`
(15,436b).** Reported **~57 tool calls, 2 WebSearch calls against a 40 cap, and explicitly NOT
out of search — "the sweep is converged, not truncated."** Nothing committed or staged by it.

**Verdicts on 20 assigned ids (18 blocks; O020+O315 and O017+O316 are paired):
17 CLEARED-TO-CANDIDATE · 2 REJECTED · 1 STILL-UNSETTLED.**

- **CLEARED:** O170 Tamir · O087 Causeway · O079 OILRC · O091 Neil Squire · O208 CCRW ·
  O020+O315 ROSSS · O017+O316 The Good Companions · O013 The Glebe Centre · O212 Pathways to
  Independence · O209 CNIB Ottawa Hub · O214 DEEN · O256 ACCESSCSS · O243 Le P'tit Bonheur ·
  O205 Orleans-Cumberland CRC · O259 VHA Health & Home Support.
- **REJECTED:** O213 Autism Ontario Ottawa CLC · O258 Parkinson Canada Eastern Ontario.
- **STILL-UNSETTLED:** O257 DANEO — **which independently matches my own result**: the
  organisation is real and named on a dated registry record, and its published domain does not
  resolve. Two agents, two methods, same answer.

**Both load-bearing age questions came back IN SCOPE, and both refute a listing:**
- **O315 ROSSS — there is NO 65 floor.** Found via `page-sitemap.xml` (modified 2026-07-15), from
  ROSSS's own "Are You Eligible?" heading: *"Services are available to seniors 55+, and adults
  with disabilities."* **The 211 record's "minimum age 65 years" is refuted** — the disability
  route is an OR with no age floor. The real gate is functional, not age: drivers *"are not
  permitted to lift or transfer clients."* This settles scope ruling #4 in
  `00_scope_rulings.md`, which had been filed PHONE.
- **O013 Glebe / O017 Good Companions — NEITHER is seniors-only.** Good Companions publishes it
  in one line: *"Community Support Services are available to seniors aged 55+ **and adults with a
  physical disability age 18 or older**."* The Glebe Centre's own relaunched site: *"These
  community programs are available to older adults **and adults with physical disabilities**"*,
  with four streams naming disability or 18+, including LTC admission at 18+.

**Its three most consequential dispositions:**
1. **O259 VHA Health & Home Support — nearly lost to a title.** Its one index record reads
   "…for Seniors" with eligibility "Older adults"; its own site (**`vhaottawa.ca` — NOT `vha.ca`,
   which is a different Toronto organisation**) says it is *"the only provider of subsidized
   Attendant Outreach Services in the greater Ottawa area"*, free, for adults and seniors with
   irreversible physical challenges — plus **RITE**, a free 18+ health-and-benefits **navigation**
   service with self-referral. A navigation service is the closest thing in this pool to what
   this project itself does.
2. **O013 Glebe — pass 1's "unresolved" was a CLIENT problem, and one worth recording:**
   Cloudflare blocks curl **and `r.jina.ai`** — the challenge page names `cZone: 'r.jina.ai'`, so
   the proxy is unusable against this host — but it clears in Chrome. The site had also
   relaunched, so old URLs 404 as *moved*, per the brief's rule.
3. **O256 ACCESSCSS — not a service organisation but the single front door for Community Support
   Services across Ottawa and Eastern Ontario**, with published self-referral and caregiver-
   referral rules. Three agencies in its own pile route their intake through it.

**Two namesake traps it caught, both of which would have produced a wrong row:**
`pathwaystoindependence.org` is a **California** charity — Pathways to Independence is
`pathwaysind.com`; and a **different** "Le P'tit Bonheur" (Patro d'Ottawa's camp) **closed in
January 2024** per Radio-Canada and must not be merged with the live City programme.

**Independent convergence with my own work, unprompted:** B reached the same
champlainhealthline record for **O087 Causeway**, dated 2026-06-03, and quoted the same
eligibility sentence I did in Part 8 — arriving at it through a Chrome render of the SPA while I
came through the index. Two modalities, one answer.

**Spin-off leads it hands on:** EORC · SFOA · AISO · Shepherds of Good Hope · Autism Ontario
East Region.

### Sub-agent A (Opus, `claude-opus-5`, named explicitly) — second witnesses on 17 of the 34
**Files on disk: `_subagent_p13a_corroborate.md` (88,346b) and `_subagent_p13a_corroborate_hunt.md`
(15,083b).** Reported **~46 tool calls, 4 WebSearch calls against a 40 cap (~2% of the shared
tree ceiling), and explicitly NOT out of search.** No sub-agents of its own.

**Verdicts: 17/17 CORROBORATED-WITH-CORRECTION. Zero could-not-corroborate, zero refuted — and
zero clean.** Every id got a second witness of a *different kind* from the pass-1 modality
(index find → the org's own live site; own-site find → an index/registry record), and **every one
carried a correction or a material addition.** That "none was clean" result is the single most
useful number either of us produced: it says the register's single-witness rows are not wrong so
much as **systematically incomplete**.

**Its three most consequential findings:**
1. **O107 Horizons summer camp is "for current clients" only** — independently stated by Service
   Coordination Support's dated camps list (2026-02-27) and by Horizons' own `/group/` page
   (*"our camp is offered only to current clients"*), a page pass 1 never reached. Plus **$800/week,
   covered by the Ontario Autism Program**, ages ~5–10. **The register's row as written sends
   families to a closed door.**
2. **O102 Miracle League — the `.ca` domain is dead AND hijacked.** `miracleleagueofottawa.ca`
   returns a healthy **HTTP 200** that redirects to `thehomeshare.com`, a home-decor content farm;
   Wayback CDX dates the death to **between June and October 2023**. The organisation is alive at
   **`miracleleagueofottawa.com`**. A 211 record (Last Verified 2026-04-15) gives 613-601-1414 and
   a **postal-code conflict** (register K4B 1H9 vs 211's K1C 7G4). ⚠ **This also independently
   completes my own Part 2 verdict**: I recorded O102 as absent from all 381 healthline
   disability-node records; A found why the org is hard to see and where it actually lives.
   And it is an eighth misleading-200 variant — **a 200 that is a hijacked domain**.
3. **O172 CHEO Access Team IS Ottawa's SmartStart Hub** — its own H1 reads *"Access Team —
   delivering SmartStart Hub services."* `grep -i smartstart data/` → **14 hits**, including
   `prog_erinoak_smartstart_hub` (Peel) and `prog_hamilton_smartstart_hub` (Hamilton), and
   **catchment-checked: neither covers Ottawa.** Shipping the register as-is would leave Ottawa
   the only covered area with no findable SmartStart Hub. Also: the register's quoted
   self-referral sentence **is not on the page**, and the address is 395 Smyth Rd **K1H 8L1**.

**Other corrections it lands:** O154's flagged postal code **resolves to K1S 3H8** (ontario.ca +
healthline 212548), with **K1S 2T7 belonging to 351 Preston** — ⚠ **which means my own Part 8
re-read of healthline 212545 pinned the right code to the wrong building, and A's two-sided read
supersedes it. Recorded rather than quietly dropped.** Plus the ministry's **age-17 SSAH → DSO /
ODSP / Passport cliff**; O174 ILSO is open **Tuesdays and Thursdays only**, and family and
immigration law are **not** clinic-gated (only ODSP and evictions are); O285's respite programme
has an **explicitly wider catchment** than OWCS's general one, answering the register's own open
question; **O299's disability clause does have an 18 floor, contradicting the register's headline
claim**; O076 has hard deadlines (May 1 / May 15 / March 1) and annual re-application; O210 should
be named **"Ottawa", not "Champlain"**, with `ottawa@sciontario.org`.

**Genuinely new from A:** SCS's dated **"Summer Camps List 2026"** (~30 specialised Ottawa camps
with per-camp qualifiers — a better camps source than any taxonomy node) · **Groupe Action
Outreach Attendant Care** and **The Portia Learning Centre** · `caredove.com/champlaincss` as a
Champlain-wide booking front end · five distinct Ottawa Meals-on-Wheels operators.

## ⚠ A cross-cutting method warning from sub-agent A, and what it does and does not hit

A's finding: **`211central.ca`, `211north.ca`, `211ontario.ca` and `cneo-nceo.ca` are regional
skins over ONE 211 dataset** — shared record ids, verbatim prose — so **several register rows
(O075 and O076 explicitly) claim "two-index corroboration" that is one witness published twice.**
That is a real defect in the register and the verifier must apply it.

**Applied honestly to my own Parts 9 and 10, because the rule cuts both ways:**
- My 211north sweep was used as a **diff against `champlainhealthline.ca`**, which is a genuinely
  separate ASP.NET platform with its own taxonomy and its own record ids, **and** against the
  frozen register. **That diff is valid** — it is two different datasets, and the 8-digit-vs-
  6-digit id spaces confirm it.
- **Where it would NOT be valid** is using 211north to corroborate anything pass 1 found on
  211ontario. I did that **once**, for the **Para Transpo / Lifemark** correction in Part 10 —
  but O008 was found by `00_phase_a`, `07_browser` and `05_news`, none of them a 211 skin, so the
  Lifemark route still has two genuinely independent witnesses. **Checked rather than assumed.**
- **Everything I labelled "NEW" in Parts 9–10 is new against the register and against
  champlainhealthline both**, so the one-witness-twice problem does not reach it.

## ⚠ A live instance of the `git add -A` hazard the brief names — verified, not just reported

Sub-agent A reported that it never staged or committed anything, but that another agent's commit
swept its findings file in. **I checked before recording it**, per the timestamp rule:

`git show --name-only 028e025` → **contains
`notes/w1_pool/ottawa/findings/_subagent_p13a_corroborate.md`.** The commit is
**028e025, "W1 method items 46-48, and nine phone-ledger lines for the new areas", 14:32:02**,
authored by a different agent working the shared tree — its subject matter (method items and a
phone ledger) has nothing to do with this file.

**Content landed intact this time, so there is no loss to repair.** It is recorded because the
brief's rule exists precisely for the time it is not intact: an unrelated agent's `-A` once swept
gate-arm artifacts into a commit and a deploy published old bytes over new data. **Every commit I
made in this pass named its paths explicitly.**
