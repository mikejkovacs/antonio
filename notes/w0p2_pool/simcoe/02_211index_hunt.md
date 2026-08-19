# FINDER 02 — COMMUNITY INDEX / 211 MODALITY — County of Simcoe — HUNT RECORD
Run date: 2026-08-19. Finder: 02 (community index / 211).

## ran out of search: no
I used **ZERO WebSearch calls** this run. The entire sweep was done by direct URL probing, DNS,
and bulk HTTP enumeration of the index's own sitemap. The full WebSearch budget is intact for
sibling finders.

## PLATFORM IDENTIFICATION (Step 1) — the headline result

**The platform hypothesis list in my brief was STALE. The CIOC instance for Simcoe is a relaunch stub.**

Probed, in order (all with a real browser UA):

| host | result |
|---|---|
| `simcoecounty.cioc.ca` | **200 — but it is a RELAUNCH STUB, not an index** |
| `simcoe.cioc.ca` | 301 → `simcoecounty.cioc.ca` (same stub) |
| `211ontario.cioc.ca` | 302 → `www.cioc.ca` (vendor site — NOT a Simcoe instance) |
| `csc.cioc.ca` | 302 → `www.cioc.ca` (not an instance) |
| `simcoemuskoka.cioc.ca` | 302 → `www.cioc.ca` (not an instance) |
| `cscsimcoe.cioc.ca` | 302 → `www.cioc.ca` (not an instance) |
| `211central.ca` | 200 — live, but serves Toronto/York/Peel territory, NOT the Simcoe directory |
| `211ontario.ca` | 200 — provincial router |
| `northsimcoemuskokahealthline.ca` | **DNS resolves (216.254.158.73) but ALL connections time out** — see absences |
| `centralhealthline.ca` | 200 — live |
| `simcoe.ca` | 200 |

`simcoecounty.cioc.ca` served `<title>Organization / Program Search</title>` and this notice
**verbatim**:

> "211 Central East Ontario has transitioned its community directories to a new location.
> Search for Community Services in Central East Ontario at **cc.search211.ca**, or visit one of
> our regional / speciality directories: Bruce Grey Community Information Directory ·
> Information Bruce Grey Community Directory · Peterborough Community Directory · Peterborough
> Ontario Health Team – Health Directory · Peterborough Seniors Directory · **South Georgian Bay
> Ontario Health Team Community Directory**"
> … "© 2026 Community Connection. This database runs on the OpenCIOC Platform"

**→ THE COMMUNITY INDEX FOR SIMCOE IS `cc.search211.ca`**, operated by **Community Connection**
(the 211 Central East Ontario contact centre). Platform = **WordPress + a `dataportal` plugin**
fed by the 211 Ontario human-services database — NOT OpenCIOC, and NOT the `211central.ca`
Findhelp platform my brief predicted. Every CIOC-specific technique in my brief
(`tresults.asp?TC=`, `/pages/search-widgets`) is therefore inapplicable; `/pages/search-widgets`
returned 404 and `topics.asp` returned 404, consistent with the relaunch.

**Brief-rule applied:** "after a site RELAUNCH, a 404 means URL moved until proven otherwise."
The four 404s above are relaunch artefacts, NOT evidence of anything ending.

## MEASURED CAP: **NO CAP** — and a near-miss silent failure worth recording

This instance behaves like Peel's (no cap), not Halton's (145) or 211central's (500).

**I first measured the cap WRONG and caught it.** Recording the trap because it is exactly the
silent-failure class the brief warns about:

1. I ran 8 unrelated broad queries as `results/?q=<term>` and every single one returned
   `Found 60 resources, displaying page 1 of 3`. A round number repeating across unrelated
   queries is the textbook cap signature, and I was about to report **cap = 60**.
2. Before reporting it I tested whether the parameter was honoured: I diffed the record IDs
   returned for `q=autism` vs `q=food`. **Overlap was 25 of 25 — identical result sets.**
   `q=` is IGNORED by this platform. The "60" was a DEFAULT result set, not a search at all.
3. The honoured parameter is **`searchTerms`**. Re-measured:

| searchTerms | Found | pages |
|---|---|---|
| autism | 138 | 6 |
| respite | 433 | 18 |
| disability | 1,425 | 57 |
| food | 1,217 | 49 |
| housing | 1,447 | 58 |
| employment | 1,552 | 63 |
| children | 1,844 | 74 |
| service | 2,289 | 92 |
| health | 4,918 | 197 |
| the | 5,686 | 228 |
| support | 5,356 | 215 |
| community | 6,643 | 266 |

No round number repeats; totals vary freely and the largest (6,643) is close to the whole
database (2,046 agencies + 4,672 programs = 6,718 records). **Verdict: no result cap.**
Pagination is `?pg=N` at 25 records/page.

**The real trap on this instance is geographic, not numeric.** Every search silently applies
`Located near Collingwood — Distance: 100km`. There is no cap to split around, but an unwary
agent gets a radius-filtered result and reads it as an enumeration. Single-character queries
(`a`, `e`, `of`) return NO count block at all (below a minimum term length), so they are useless
as cap probes on this platform.

## THE ENUMERATION METHOD I ACTUALLY USED (Step 3 — taxonomy over keywords)

Rather than keyword search (which the brief correctly says under-recalls invisibly), I drove the
index's own **A–Z agency sitemap**, which is a full, unpaginated, uncapped enumeration and costs
no search budget:

`https://cc.search211.ca/sitemap/?l=<LETTER>&agency=1` for all 26 letters — all returned 200.

Parsed result: **2,046 unique agency records and 4,672 unique program records** for the whole of
Central East Ontario. Record URLs take two forms, both recovered:
- program: `/record/<ID>/<slug>/`
- agency:  `/record/<ID>/agency/<slug>/?mode=agency`

I then applied a disability/in-scope keyword filter over agency+program names (~40 patterns:
disab, autis, respite, deaf, blind, ABI, attendant, homemak, assistive, adapted, dual diagnos,
supported living/employment, etc.) → **369 flagged records**, and bulk-fetched all 369 record
pages (python ThreadPoolExecutor, 8 workers, real UA) — **369/369 fetched OK, 0 errors.**

I then filtered those 369 by `Service Area(s)` / address against a 40-pattern Simcoe geography
regex (all 16 member municipalities + their historic and hamlet names + Barrie + Orillia +
Huronia / Georgian Bay / Nottawasaga) → **149 Simcoe-relevant records**, which I parsed into
structured fields.

**Why this modality was worth running:** record pages on this platform carry
`Eligibility` as literal published prose, plus `Service Area(s)`, `Fees`, `Application Process`,
contact, AND a `Last Updated On` date. That directly answers the brief's warning that "the index
modality is the worst offender" for missing eligibility prose — on THIS platform it is the
opposite: eligibility prose is a first-class field. Of the records I propose as SHIP, **every one
has quoted eligibility prose taken from the record page**, and most carry a 2026 update date as
currency evidence.

## EVERY SOURCE / QUERY RUN

- 11 host probes (table above).
- `simcoecounty.cioc.ca/` — 200, stub, full text extracted.
- `simcoecounty.cioc.ca/robots.txt` — 200. `/sitemap.xml` — 404. `/pages/search-widgets` — 404.
  `/topics.asp` — 404. `/results.asp?...` — 200 but stub shell.
- `cc.search211.ca/` — 200. `/robots.txt` — 200. `/sitemap.xml` — 200 (→ `wp-sitemap.xml`).
- `cc.search211.ca/sitemap/?l=A..Z&agency=1` — 26 requests, all 200. **Primary enumeration.**
- 369 record-page fetches — all 200.
- ~30 `results/` probes for the cap measurement (8 with `q=`, 15 with `searchTerms=`, 5 param-name probes).
- `cc.search211.ca/about/` — 200.
- `communityconnection.ca/` — 200. `/about-us/` — 200. `/help/` — 200. `/orillia-cc-hub/` — 200.
- `communityconnection.ca/about-us/211-in-ontario-canada/` — **404** (nav link is stale; the page
  is linked from their own menu). Non-blocking, noted only.
- DNS: `dig` on the 4 index/healthline hosts.

**Nothing 403'd me.** I never needed `r.jina.ai`. No WAF, no JS-only wall on the record pages —
the `dataportal` plugin renders server-side, which is why bulk curl worked.

## BLOCKED / UNAVAILABLE

- **Internet Archive / Wayback CDX API was DOWN for this entire run** — `web.archive.org` returned
  an HTML page titled "Internet Archive: Temporarily Offline" for every CDX query. **The
  verified-absence-by-disappearance-dating method in my brief was therefore UNAVAILABLE to me.**
  This is why the healthline finding below is left open rather than closed.
- **Sub-agents: 0 spawned, and NOT by choice.** I attempted to spawn both permitted sub-agents
  (model `opus`, one level deep) in a single parallel call — one for the healthline instances +
  the OH atHome NSM/Central split, one for the South Georgian Bay OHT directory + the county A–Z
  + specialist directories. **Both were refused with "Concurrent subagent limit reached (20)"**
  because the orchestrator is running many finders at once. I did not retry (the error says not
  to). Their two workstreams are consequently UNSWEPT by me — see gaps below.

## VERIFIED ABSENCES vs OPEN QUESTIONS — stated honestly

**Verified absence (method: the source states it).**
- **There is no longer a CIOC/OpenCIOC community directory for Simcoe County.** Method: the
  former instance's own page states the transition and names the successor. This is a
  source-stated absence, not a fetch-only inference.

**NOT a verified absence — left open (I am flagging these rather than asserting):**
- **`northsimcoemuskokahealthline.ca`**: DNS resolves to 216.254.158.73 but https, http, www and a
  deep path ALL time out (curl 000). Per my brief a fetch-only "not found" is NOT a verified
  absence, and Wayback was down so I could not date any disappearance. **I do NOT assert this
  healthline instance is dead.** It needs a browser drive or a successor confirmation. This was
  sub-agent A's job and sub-agent A could not be spawned.
- **`centralhealthline.ca` is live (200) and was NOT enumerated** — it is a separate index from
  211 and per measured finding 4 is not a subset of it. Unswept.
- **The OH atHome NSM / Central split across Simcoe is UNSETTLED.** I did not establish which
  municipalities route to which branch. Unswept (sub-agent A).
- **The South Georgian Bay OHT Community Directory is UNSWEPT** (sub-agent B), as are the county's
  own A–Z and the Barrie/Orillia municipal sweeps. Note the general index DOES carry South
  Georgian Bay bodies, but per measured finding 4 a specialist directory is not a subset of the
  general one, so this remains a real gap.

## GRID CELLS SETTLED BY THIS MODALITY

- **`community_info_211` — SETTLED.** Community Connection / 211 Central East Ontario,
  199 Campbell Street, Collingwood ON L9Y 4J9, 705-444-0040, alternate 1-877-330-3213,
  call/text 2-1-1 24/7. Founded 1969, internationally accredited. Record 01 in the extract.
- **`homemaking_support` — SETTLED.** Independent Living Services Simcoe County runs a
  **Homemaking Program** with an explicit disability hook and an income-based subsidy
  ("Subsidized rate based on income"). Records 03–05. March of Dimes and BANAC also deliver
  homemaking in Simcoe but both gate on 55+ (records 21–22, out of population).
- **`respite_provider` — SETTLED, several.** Catulpa Children's Respite Services (funding, free,
  IQ<70, to 18); E3 Respite Care ($50/day, Clearview/Collingwood/Wasaga); plus two private
  fee-for-service agencies flagged OUT-OF-SCOPE (records 23–24).
- **`developmental_services_agency` — one new nonprofit-shaped candidate** (Aspire, record 16)
  plus confirmation that the carried five are correctly listed. The index does not reveal a sixth
  transfer-payment agency for Simcoe.
- **`adapted_inclusive_recreation` — SETTLED, two.** CADS Huronia Region (records 14) and Barrie
  Integrated Baseball Association (record 15).
- **`family_hub` — PARTIAL.** The Orillia CC Hub exists (record 26) but is scoped to opioid /
  complex mental health, not a general family hub. Flagged NEEDS-VERIFICATION.

## TOOL-CALL COUNT AND RUNTIME

Approximately **21 assistant tool calls**, which issued roughly **450 HTTP requests** (26 sitemap
pages + 369 record pages + ~45 probes/cap tests + ~10 org pages). **0 WebSearch calls.**
**0 sub-agents (both refused by the concurrency limiter).** Wall time roughly 25 minutes.

---

# ADDENDUM — TWO ASSIGNED TAXONOMY AXES (orchestrator, mid-run 2026-08-19)

Both axes were assigned to me after my main sweep. Both were run against the **already-cached
full enumeration** (2,046 agencies / 4,672 programs), so neither required re-crawling the index
and neither cost any WebSearch budget. Per-axis effort recorded below so an empty result is
distinguishable from a lazy one.

## AXIS 1 — EPILEPSY-SPECIFIC SERVICES — RESULT: VERIFIED ABSENCE

**How hard I hunted:** the enumeration contained exactly **2** epilepsy records for the whole of
Central East Ontario, both under the "Epilepsy Ontario [Central East]" agency umbrella:
- `71088777` York Region Branch — `Service Area(s): Simcoe County | York Region`
- `71088780` Epilepsy Peterborough & Area — Kawartha Lakes / Northumberland / Peterborough

I did NOT stop at the 211 record, because the orchestrator's instruction was explicit that
"Epilepsy Ontario" is a federation and that the agency's own catchment page governs. So:

1. Fetched `epilepsyyork.org` — thin site, footer "© 2019", address given as **Markham**, which
   conflicts with the 211 record's Whitchurch-Stouffville. Initially read as possible dormancy.
2. Checked currency before concluding anything: the site advertises the **"2026 Glimmer of Hope
   Golf Tournament"** and states current office hours "Monday to Thursday from 10am to 4pm" with
   the same phone (905-640-8000) as the 211 record. **The agency is operating; the © 2019 footer
   is stale.** Recording this because "stale footer" nearly became a false "defunct" call.
3. `epilepsyyork.org/wp-json/wp/v2/search?search=Simcoe` — not a WordPress site, no REST API.
4. `epilepsyontario.org/agencies/` — 200, but it is a **2014 blog post about Purple Day**, not the
   directory. The real directory is `/agency/?region=ontario`.
   `epilepsyontario.org/find-your-local-agency/` — **404**.
5. Enumerated the federation's **complete** directory at `/agency/?region=ontario` — **12 agencies
   province-wide**: Canadian Epilepsy Alliance, CLAE, Durham Region, Niagara, North Bay, Ottawa,
   Sault Ste Marie, South Eastern Ontario, South Central Ontario, Sudbury, York Region, and the
   Seizure & Brain Injury Centre. **There is no Simcoe, Barrie, Orillia, Muskoka, Huronia or
   "Central East" chapter.**
6. Read the `AREAS SERVED` block on the two geographically nearest chapters:
   - **York Region**: "Aurora, East Gwillumbury [sic], Georgina, King Township, Markham, Newmarket,
     Richmond Hill, Vaughan, Whitchurch-Stouffville" — **no Simcoe municipality**; About text scopes
     it to "people with epilepsy and their families **in York Region**".
   - **Durham Region**: Ajax, Clarington, Pickering, Whitby, Oshawa, Uxbridge, Scugog, Brock — no Simcoe.

**ABSENCE METHOD (named, as required):** enumeration of the federation's own complete agency
directory plus direct reading of the AREAS SERVED block on the nearest chapters' own pages. This is
a **source-stated absence**, not a fetch-only inference. It is independently corroborated by the
211 record's own comment: "**Barrie office has closed.** Most services can be provided by the York
Region office. Other areas served by Epilepsy Ontario."

**Verdict:** Simcoe County, Barrie and Orillia have **no epilepsy agency claiming them in its own
catchment**. There WAS a Barrie office; it closed. 211 carries Simcoe against the York branch as a
soft legacy fallback that the York branch does not itself publish. Contact for the fallback:
Epilepsy York Region, 6356 Main St, Stouffville ON L4A 1G9, 905-640-8000, info@epilepsyyork.org.
Full record: #26 in `02_211index_extract.md`. Correction C02-4.

**Side observation, outside Simcoe:** "Epilepsy Peterborough & Area" has a live 211 record updated
**August 18, 2026** but does NOT appear in the federation's current 12-agency directory. Possible
second closure; flagged for whoever owns Peterborough, not chased by me.

## AXIS 2 — HOME-DELIVERED MEALS WITH A DISABILITY GATE — RESULT: 3 IN-SCOPE + 1 BONUS

**How hard I hunted:** my original disability keyword filter would have **missed this axis almost
entirely** — the orchestrator's warning was well founded. Only the Red Cross record was in my
369 because "Red Cross" happened to be in my agency keyword list; "Meals on Wheels" matches none of
my ~40 disability patterns. So I ran a **second independent pass** over the full 4,672-record
enumeration with a meals-specific pattern (meal, meals on wheels, MOW, diner, dining, food deliver,
congregate, lunch, nutrition, frozen food, wheels) → **51 records across Central East Ontario**.
I then fetched every Simcoe-plausible one and read its eligibility prose.

**The in-scope three — each with the gate quoted, each a different operator and territory:**

| operator | territory | quoted gate | age floor |
|---|---|---|---|
| Canadian Red Cross Simcoe Muskoka | Angus, Barrie, Borden CFB, Clearview, Collingwood, Essa, Innisfil, Midland, Penetanguishene, Wasaga Beach (+Muskoka) | "65 years and older **OR** a person convalescing from hospital **OR** terminally or chronically ill **OR Mental health or developmental disability** OR Indigenous 55+" | **none on the disability branch** |
| Helping Hands (Orillia) | Orillia, Oro-Medonte, Rama, Ramara, Severn | "**Seniors or individuals living with physical disabilities.**" | **none** |
| CHATS (Aurora) | "York Region and **South Simcoe**" | "Older adults 55 years and older **and adults with disabilities**" | **none on the disability branch** |

The orchestrator's expectation that "Simcoe's rural townships likely have several separate
operators — this is not one county-wide programme" is **confirmed**, and the three operators
partition the county almost cleanly: Red Cross takes the west/north (north of Hwy 89), Helping
Hands takes the Orillia/Ramara/Severn east, CHATS takes South Simcoe. Together they approach
county-wide coverage with three different intake numbers.

**Seniors-gated, ruled OUT (recorded so nobody re-hunts them):**
- Wendat Community Programs congregate dining (Midland/Penetanguishene) — "Individuals **65 years
  and older** … (emphasis is on Individuals 75 years and older)".
- Grove Park Home Senior Encounter Adult Day Program; Doane House Hospice Oasis; Peaceful Hearts
  Georgina; Matthews House memory care — all seniors/dementia framed.

**Not disability-gated, marginal:** RVH Frozen Meals To Go (Simcoe County, "No restrictions",
$6.95/meal — a hospital retail service, not a benefit). Heart to Home Meals — private company, out.

**Resource, no gate:** Community Connection's "Free and Low Cost Meals, Central East Ontario" —
a continually-updated per-county calendar including a Simcoe County calendar, free or under $6.
Routing knowledge; record #25, dispositioned DEPTH not SHIP because it has no disability hook.

**Bonus find from this pass:** `Huronia Seniors Volunteer Care Team — Wheels 4 Wheels` was caught by
the "wheels" pattern and is not a meal program at all — it is **donation-based wheelchair-accessible
transport** across Midland, Penetanguishene, Tay, Tiny, Springwater and Christian Island, gating on
"**Clients must be reliant on a wheelchair or scooter for mobility**" with no age floor despite
"Seniors" in the operator's name. Updated July 22 2026. Record #24, SHIP. **Same trap as the meals
axis, in a different service category** — which suggests the seniors-labelled-but-disability-gated
pattern is worth a dedicated pass in every area, not just on meals.

**Also surfaced by this axis:** the Red Cross residency rule "must live **north of Hwy 89** for all
programs, **consistent with the Ontario Health atHome boundary**" — the single most useful sentence
I found for the unsettled NSM/Central home-care split. Logged as correction C02-3 at medium
confidence (it is Red Cross citing the boundary, not OH atHome stating it).

## Addendum tool cost

~8 additional assistant tool calls, ~25 HTTP requests, **0 WebSearch calls**. Both axes were
answered from the cached enumeration plus targeted fetches of the epilepsy federation's own site.

## ran out of search: no  (0 WebSearch calls used across the entire run, including both axes)
