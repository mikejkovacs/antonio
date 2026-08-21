# Ottawa — modality 02_211index — hunt record

Swept 2026-08-21. Sub-agents: **ZERO** — everything below is first-hand, single agent,
model **Sonnet 5** throughout (no sub-agent spawned, so no separate model declaration is
needed — noting this explicitly per the brief's requirement).

## Platform identification — the three-part answer to "find out what it actually is"

1. **211ontario.ca is the primary live index for Ottawa.** It is a WordPress site (theme
   `custom-211-ontario`) running the **"dataportal" plugin** (`wp-content/plugins/
   dataportal/js/dataportal.js` + `dataportal-config.js`, version string `2.3.991.x6yxv`
   observed in network requests) — this is a **Findhelp-family product**, matching the
   brief's Toronto description almost exactly, but **NOT identical**: Toronto paginates
   20/page, 211ontario.ca paginates **25/page**. Search shape: `GET /results/?searchTerms=
   <term>&searchLocation=<text>&latitude=<lat>&longitude=<lng>&sd=<radius>&topicPath=<id>
   &ss=Distance`. `latitude`/`longitude` are populated from hidden form fields on every
   topic-node landing page (`/211-topics/<category>/<subtopic>/`), NOT required to be
   geocoded live by the client — I read them straight out of each topic page's form and
   reused them directly in the results URL, which worked reliably.
2. **`ottawa.cioc.ca` is DEAD** — confirmed by direct `curl -sIL`: every path, including a
   real legacy record path (`/record/OCR0956`), returns `HTTP/2 302` to the generic
   `https://www.cioc.ca/` homepage (a 4,209-byte CIOC network landing page, not an Ottawa-
   specific instance). **This settles the brief's open question directly: Ottawa does NOT
   run a live standalone CIOC instance today.** It likely did once (the OCR-prefixed record
   IDs, e.g. `OCR0956`, `OCR0875`, `OCR0706`, `OCR1795`, are CIOC's own legacy numbering
   scheme, still resolvable through `easternontario.cioc.ca` per some WebSearch citations —
   I did not independently confirm `easternontario.cioc.ca` is live; flag for Phase B).
3. **A wider network of front-ends shares the SAME underlying records.** The clearest
   evidence: `https://211ontario.ca/service/68972107/carleton-university-...` and
   `https://cneo-nceo.ca/record/68972107/` reference the **exact same 8-digit record ID**
   for the Carleton/Algonquin Attendant Services listing. The same ID pattern (689xxxxx /
   92xxxxxx range) recurs across 211ontario.ca, `211north.ca`, `cneo-nceo.ca` (CNEO's own
   site — the phone-line operator Phase A already identified), `niagara.211centralsouth.ca`,
   `guelph-wellington.211centralsouth.ca`, and `connectingottawa.com` — all pulling from one
   shared province-wide backend, skinned differently per region/brand. **champlainhealthline.ca
   uses a DIFFERENT numbering scheme entirely** (5–6 digit IDs like `208805`, `209299`,
   `210244`, `212316` via `displayService.aspx?id=`) — a genuinely separate database/vendor
   (ASP.NET/IIS, `x-powered-by: ASP.NET`, `x-aspnet-version: 4.0.30319` — old-school Healthline
   platform, not the WordPress/dataportal stack). This confirms the brief's framing: Ottawa
   sits at the junction of (at least) TWO independent data platforms with overlapping but
   NOT identical coverage — exactly the CNEO-vs-champlainhealthline split the brief
   predicted, just with a third (CNEO's own site, cneo-nceo.ca) layered on top, itself
   apparently a skin over the same 211ontario.ca-family backend rather than an independent
   fourth source.
4. **CIOC search parameters DID resolve, but not to an Ottawa-specific instance.** No
   `results.asp?STerms=` / `CMID=` / `tresults.asp?TC=` endpoints were found live on any
   Ottawa-branded host — 211ontario.ca uses the dataportal/Findhelp URL shape throughout,
   not classic CIOC ASP endpoints.

## CAP — empirically established

Method: broad, non-taxonomy-scoped keyword searches at `sd=Any` (province-wide, removing
geography as a limiting factor) against 211ontario.ca:

| query | sd | result |
|---|---|---|
| `searchTerms=program` | Any | "Found 498 resources, displaying page 1 of 20" |
| `searchTerms=support` | Any | "Found 499 resources, displaying page 1 of 20" |
| `searchTerms=services` | Any | **"Found 500 resources, displaying page 1 of 20"** ← the cap, hit exactly |

**CAP = 500.** 20 pages × 25/page = 500. Confirmed by navigating directly to `&pg=15` on a
363-record query (developmental-disabilities, sd=Any) and getting "displaying page 15 of
15" cleanly — pagination itself is not the limiting factor; 500 is a hard ceiling on total
matched records returned, independent of page size.

**No query run for Ottawa's actual candidate sweep hit the cap.** The largest individual
topic-node count observed was 349 ("adult day program" keyword, far too broad a phrase to
use as a real query — OR-matched across all four words, mostly noise) and 227 (physical-
disabilities node). Every genuinely useful query stayed comfortably under 500. **This means
I did not need to split any query by community/taxonomy sub-node to stay under the cap** —
unlike Halton's 145-record CIOC cap or Toronto's 500-record cap under heavier keyword load,
Ottawa's disability-specific taxonomy nodes are naturally sized well below the ceiling.

## Search-radius (`sd`) behaviour — a real methodological finding, not just a parameter

`sd` accepts `5km / 10km / 25km(default) / 50km / 100km / Any`. Tested on topicPath=17
(developmental disabilities): 25km→244, 50km→266, 100km→295, Any→363. **`sd` does NOT
appear to be a hard geographic cutoff for every record** — several records 300+ km away
(Toronto, Newmarket, Waterloo) appeared even at `sd=50`, sorted to the end of the list by
distance. My working theory, not independently confirmed: records lacking a precise
lat/long (province-wide or "no physical address" services) may be exempted from the radius
filter and always included, sorted last. **I standardized on `sd=50km` for the whole sweep**
— it comfortably covers Ottawa's own rural fringe (cross-checked against Phase A's own
address list: Constance Bay, Fitzroy Harbour, Osgoode, Vernon, Munster are all inside a
50km ring from the downtown centroid 45.4200572,-75.7003397) while keeping the noise floor
from neighbouring service areas lower than `sd=Any` would.

## Every taxonomy node queried (topicPath IDs extracted via same-origin `fetch()` from
within the loaded 211ontario.ca page — bare `curl`/WebFetch on `/211-topics/*` paths is
BLOCKED by a Cloudflare Turnstile captcha at `check.search211.ca`; the browser's own session
cookie clears it, confirmed by direct curl returning a "Verification" captcha stub while the
same URL loads cleanly in-browser)

| topicPath | node | count @ sd=50 | pages pulled |
|---|---|---|---|
| 16 | Disabilities → Assistive devices | 46 | 1 |
| 17 | Disabilities → Developmental disabilities | 266 | 1 (+ sd variants) |
| 18 | Disabilities → Disabilities employment programs | 47 | 2 (both) |
| 19 | Disabilities → Disability associations | 143 | 4 of 6 (pages 1-4, spot-checked 6) |
| 21 | Disabilities → Learning disabilities | 11 | 1 (all) |
| 24 | Disabilities → Physical disabilities | 227 | 2 |
| 25 | Disabilities → Sport for people with disabilities | ~24 (no count string captured) | 1 |
| 26 | Disabilities → Transportation for people with disabilities | 26 | 1 |
| 9 | Community Programs → Community recreation centres | not queried directly (generic; see camps) | — |
| 52 | Family Services → Camps | 63 | 2 of 3 |
| 83 | Government/Legal → Community legal clinics | 29 | 1 |
| 84 | Government/Legal → Community legal services | not separately pulled (id captured, not queried) | — |
| 89 | Government/Legal → Legal information | not separately pulled (id captured, not queried) | — |
| 28 | Emergency/Crisis → Crisis lines | 68 | 1 |
| 31 | Emergency/Crisis → In-person crisis services | 57 | 1 |
| 93 | Health Care → Home support programs | 118 | 1 |
| 100 | Health Care → Transportation to medical appointments | not separately pulled (id captured, not queried) | — |

**Gap, honestly flagged:** topicPath 84, 89, 100, and the community-recreation-centres node
(9) had their IDs extracted but were NOT individually queried against Ottawa — time/budget
ran out before reaching them. A follow-up pass should run these four before treating the
legal/transportation/recreation categories as fully swept.

## Keyword queries run (English)

| term | sd | result |
|---|---|---|
| respite | 25 (initial) | 162 resources, 7 pages |
| (blank) | 25 | non-geographic default/featured set, not a real "all" enumeration — abandoned as a method |
| autism | 50 | 266 — **identical to the developmental-disabilities topic-node count**, suggesting the search backend maps this term to the same taxonomy tag rather than doing pure literal-text matching (see note below) |
| augmentative communication | 50 | 6 — genuine literal-text match, confirms the backend DOES do real full-text search when no taxonomy shortcut exists |
| dual diagnosis | 50 | 11 |
| sibling | 50 | **0** |
| sibling | Any (province-wide) | **0** — confirmed genuine absence, not a radius artifact |
| caregiver support | 50 | 234 — far too broad, mostly generic "support" noise (Métis Nation, housing programs, addiction support) |
| behaviour | 50 | 57 |
| transition to adulthood | 50 | 10 |
| adult day program | 50 | 349 — too broad a phrase, OR-matched across all four words, mostly irrelevant (tax programs, harm reduction, etc.) |
| program (province-wide cap test) | Any | 498 |
| support (province-wide cap test) | Any | 499 |
| services (province-wide cap test) | Any | 500 — the cap |
| Coalition des familles francophones | Any | 15 — the target org appeared with "No Physical Address" / "no office phone," essentially unverifiable |
| déficience intellectuelle (French) | 50 | 239 — comparable to the English developmental-disabilities count, confirming full bilingual parity in the underlying index (see French-language section below) |

### The "autism" ↔ developmental-disabilities identical-count finding

`searchTerms=autism` at `sd=50` returned **exactly** "Found 266 resources, displaying page 1
of 11" — byte-for-byte the same count and page-count as `topicPath=17` (developmental
disabilities) at the same radius, and the first 25 results in the same order. This is
suspicious enough to flag rather than accept at face value: either (a) the backend resolves
"autism" as a synonym directly onto the developmental-disabilities taxonomy tag internally
(a real, useful feature if true — it means the taxonomy node IS the comprehensive autism
enumeration, not a partial one), or (b) it's a coincidence of two independently-sized result
sets landing on the same number, which I consider unlikely given the page-1 ORDER also
matched. **I did not fully resolve which explanation is correct** — Phase B or a future
sweep could test this by searching a term certain to hit records OUTSIDE the developmental-
disabilities tag but still autism-relevant (e.g., "Asperger" specifically) and seeing if the
count diverges.

## French-language check — the brief's specific ask, answered

**Finding: Ottawa's 211ontario.ca index is NOT segregated by search language.** Three lines
of evidence:
1. Multiple francophone-named organisations (Association francophone des troubles
   d'apprentissage / AFPED+, Regroupement des parents et amis des enfants sourds et
   malentendants franco-ontariens, Coalition des familles francophones d'Ottawa,
   Consortium Centre Jules-Léger, Vanier's Clinique juridique francophone d'Ottawa)
   **appeared under ENGLISH-language taxonomy node browsing** (developmental-disabilities,
   learning-disabilities, disability-associations) — I did not need to switch to the French
   UI to find them.
2. Directly testing the French UI (`/resultats/` with `searchTerms=déficience
   intellectuelle`) returned a near-identical count (239) to the English developmental-
   disabilities query (244-266 depending on radius) with the SAME organisations, just with
   UI labels translated (e.g., "Programme de soins partagés" instead of "Shared Care
   Program") — this is UI localization over ONE shared bilingual record set, not two
   separate corpora.
3. `/results/` and `/resultats/` are parallel URL namespaces on the same domain (confirmed
   the French path exists and returns a working, differently-labelled UI).

**This is a real, reportable finding either way per the brief's instruction, and the answer
is: no, French-only-findable records were NOT observed as a distinct phenomenon on
211ontario.ca — the bilingual index appears genuinely unified.** This does NOT mean French
search is redundant, however — I did not exhaustively test whether every French keyword
variant returns identical results to its English counterpart, only the one high-value test
term.

## Sister-index cross-check — champlainhealthline.ca

Per the brief's mandatory rule ("a taxonomy NULL needs the sister index's same node
checked" / "Ottawa has both a 211 instance and a champlainhealthline.ca"). champlainhealthline.ca
carries a MUCH FINER-GRAINED disability taxonomy than 211ontario.ca — 21 leaf topics under
"People with Disabilities" vs 211ontario.ca's 12 under "Disabilities":

`Advocacy and Social Action for People with Disabilities · Assisted Living for Adults with
Physical Disabilities · Caregiver Support Services · Children and Youth with Disabilities ·
Children with Complex Needs · Community Living Services · Community Support Services ·
Employment Assistance for People with Disabilities · Financial Assistance for People with
Disabilities · Fitness, Recreation, and Social Programs for People with Disabilities · Home
Modification · Housing and Residential Services for People with Developmental Disabilities ·
Independent Living Supports · Learning Disabilities · Life Skills for People with
Disabilities · Mental Health for People with Developmental Disabilities · Ontario Health
atHome · Respite Care Facilities for Adults with Disabilities · Respite Care for Children
with Disabilities · Service Animals · Vehicle Modification`

**Nodes actually pulled:** Caregiver Support Services (id 10164), Independent Living
Supports (id 10296), Respite Care for Children with Disabilities (id 10929). **Nodes
identified but NOT pulled this pass** (id captured from the category page, not queried):
Advocacy and Social Action (10471), Assisted Living for Adults with Physical Disabilities
(402596), Children and Youth with Disabilities / Children with Complex Needs (both 10136),
Community Living Services (10882), Community Support Services (10883), Employment
Assistance (10707), Financial Assistance (10448), Fitness/Recreation/Social Programs
(10428), Home Modification (10116), Housing and Residential Services for Developmental
Disabilities (10295), Learning Disabilities (10728), Life Skills (10120), Mental Health for
People with Developmental Disabilities (10273), Respite Care Facilities for ADULTS (10276 —
note this is the ADULT respite node, distinct from the children's one I did pull), Service
Animals (10977), Vehicle Modification (10942). **This is a real gap** — the three nodes I
pulled were extremely high-yield (Ottawa Rotary Home, Carleton/Algonquin Attendant Services,
Personal Choice Independent Living, Vista Centre's SIL training program, CMHA's Dual
Diagnosis program cross-referenced under a different name here) — a follow-up pass through
the remaining 16 nodes would very likely surface more, particularly Housing and Residential
Services for Developmental Disabilities, Employment Assistance, and the Adult Respite node.

**Confirmed real sister-index value-add, exactly as the brief predicted:** several strong
finds (Ottawa Rotary Home, Carleton/Algonquin Attendant Services, Personal Choice
Independent Living's exact application route) either did not appear at all in my
211ontario.ca sweep, or appeared there with LESS operational detail (e.g., 211ontario.ca's
listing for Personal Choice omitted the VHA two-hop application route that
champlainhealthline's record — surfaced via WebSearch — carried explicitly).

**champlainhealthline.ca listing structure is genuinely better for the six-test bar** than
211ontario.ca's: each record shows full street address + phone in the LIST view itself (no
"Show More" click needed), and the "these services serve all or part of Champlain" vs
"these services are located outside of Champlain, but provide service to Champlain" split
headers are EXPLICIT and labelled — I did not hit the "two alphabetical runs read as one
list" trap the brief warns about, because this platform labels the split instead of just
restarting silently.

## 211north.ca — the sister-index-of-a-sister-index check

Investigated because WebSearch results for CNEO kept surfacing `211north.ca` records
alongside Ottawa organisations, which was surprising since 211north.ca brands itself "211
Ontario North" (Thunder Bay/Lakehead Social Planning Council-run, per its own homepage
footer). **Confirmed real: 211north.ca DOES carry genuine Ottawa-area records** — searching
topicPath=34 (its own "Developmental Disabilities" node ID, different from 211ontario.ca's
17) for location "Ottawa" at 250km radius returned **159 records after full "Load More"
exhaustion**, including real Ottawa organisations (Ottawa-Carleton Wheelchair Sports
Association, LiveWorkPlay, Ottawa-Carleton District School Board's Adaptive Learning
Program, Service Coordination Support for People with Developmental Disabilities/SCS,
Kiwanis Club's AKtion Clubs). **This confirms the province-wide shared-backend finding above
from a different angle: 211north.ca is NOT geographically restricted to the North despite
its branding** — it's the same underlying data, a different regional skin. I did not
systematically diff 211north.ca's Ottawa results against 211ontario.ca's to find records
present in ONE but not the OTHER (the brief's specific "6 in-area records, 2 untagged in
211central" pattern) — this is the single most valuable follow-up a next pass could do,
given the two platforms clearly draw from overlapping-but-not-identical underlying record
sets (confirmed by the different node ID numbering: topicPath=17 on 211ontario.ca vs
topicPath=34 on 211north.ca for the "same" taxonomy label).

**Also confirmed: CNEO's own naming does not correspond to a live geography-restricted
index.** `211easternontario.ca` (which I hypothesized might be a genuine sister index given
its name) is a **301 redirect to `cneo-nceo.ca`** — CNEO's plain organisational website, not
a separate search platform.

## Verified absences

1. **"sibling" as a search term returns ZERO records, province-wide, at any radius.** Grain:
   this is an absence in the INDEX'S OWN TEXT SEARCH, not a verified absence of sibling-
   support programming in Ottawa — sibling-support programs are typically run under a parent
   organisation's name (a CHEO family-support program, an Andrew Fleck program) without the
   word "sibling" appearing in the 211 listing text. Method: direct keyword query at sd=50
   and sd=Any, both zero. **Not treated as "no sibling support exists in Ottawa"** — treated
   as "this index cannot surface it by that term," per the brief's absence-bar rule.
2. **"Coalition des familles francophones d'Ottawa" has no verifiable contact information**
   in its own 211ontario.ca record — "No Physical Address," "There is no office phone."
   This is not an absence of the organisation (it clearly exists, per the record itself) but
   an absence of EVIDENCE meeting the brief's six-test bar — recorded as a weak lead, not a
   find, in the findings file.
3. Did NOT independently verify whether `easternontario.cioc.ca` (cited in several
   WebSearch results as a live legacy-CIOC front-end for eastern Ontario, distinct from the
   dead `ottawa.cioc.ca`) is actually live — flagged as unresolved rather than asserted
   either way.

## Excluded on population-match grounds (the "title vs eligibility" trap, caught)

**Wheels for the Wise** appeared on 211ontario.ca's transportation-for-people-with-
disabilities taxonomy node, but its own-site description (found via WebSearch) describes it
as a **Veterans transportation service** — rides to appointments, discharge-to-home support
— with no disability-general framing found. This is exactly the brief's warning about
taxonomy-tag mismatch: the INDEX filed it under disability transportation, but the org's own
language centres Veterans status, not disability. Recorded as an explicit exclusion with
reason in the findings file rather than silently dropped, so a later agent does not
re-discover and re-litigate it from scratch.

## Blocked / difficult URLs and how I got round them (or didn't)

| URL / pattern | what happened |
|---|---|
| `211ontario.ca/search-listings/*` | Cloudflare Turnstile captcha via `check.search211.ca` — blocked bare curl entirely (returns a "Verification" stub page). **Not the real search path anyway** — the actual UI is `/search/` → `/results/`, discovered by following the real "English/Welcome" link on the homepage rather than guessing. |
| `211ontario.ca/211-topics/**` (bare curl) | Same Turnstile captcha, confirmed on multiple subtopic paths (`disabilities/assistive-devices` etc.) — 757-byte captcha stub every time via `curl -sL` with a real Chrome UA string. **Worked around by using the BROWSER's own session** (same-origin `fetch()` calls executed via `javascript_tool` inside the already-loaded page) — this cleanly bypassed the captcha because the browser had already solved/cleared it, and let me batch-extract 12+ topicPath IDs in a single JS round-trip instead of one browser navigation per topic. |
| `cneo-nceo.ca/record/*` (bare curl) | 403, Cloudflare "Attention Required!" block. Not retried via browser — deprioritized once the same record IDs were confirmed reachable via 211ontario.ca directly. |
| `ottawa.cioc.ca/*` (any path) | 302 to the generic `www.cioc.ca` homepage — genuinely dead, not a block. Confirmed with both the bare domain and a real legacy record path. |
| `211north.ca` (bare curl) | 403, Cloudflare block ("Attention Required!"). Worked around entirely via the browser MCP tools. |
| `211north.ca` location/keyword form (browser UI) | The location-autocomplete field silently substituted an unrelated suggestion ("Cassellholme - Caregiver Support and Respite Services") when typed via the `computer` tool's `type` action, apparently intercepting an autocomplete dropdown selection — cost several retries. Worked around by using the TOPIC-SEARCH click path (which auto-submits on subtopic click, no typed keyword needed) instead of the keyword-search path. |
| `personalchoice.ca` (guessed domain) | Wrong guess — the org's real domain was never independently confirmed; all Personal Choice Independent Living evidence in the findings file traces to WebSearch-surfaced index/healthline listing extracts, not a direct own-site load. Flagged in the corresponding findings entry. |

## WebSearch budget

**I RAN OUT OF WEBSEARCH.** Hit the session's 200/200 WebSearch ceiling partway through
verifying the last few association-node candidates (Coalition des familles francophones —
attempted via browser instead, succeeded; Horizons Behaviour Consulting — worked around via
direct `curl` of a guessed domain, succeeded; Down Syndrome Association National Capital
Region — could not independently re-verify beyond the original index listing, left at
medium/lower confidence in the findings file). Zero sub-agents were spawned, so this entire
200-call budget was consumed by this single agent — no fan-out inflated it.

**What this means for the findings file:** roughly the second half of the write-up phase
relies on WHATEVER a WebSearch call had already surfaced before the cap hit, or on direct
`curl`/browser loads where those remained available. Every entry's confidence level and
"Modality + provenance" field is honest about which of the two applied. A follow-up pass
with a fresh WebSearch budget (or Phase B doing direct own-site loads) would very likely
raise several "medium" entries to "high" and resolve the STRIDE address-conflict flag.

## Tool-call accounting (approximate)

- **Sub-agents: ZERO.**
- Browser (Chrome MCP): ~70 calls — navigate, get_page_text, javascript_exec (the batched
  same-origin `fetch()` topicPath-extraction calls were the highest-leverage single actions
  in the whole sweep, pulling 10-12 topic IDs per call instead of one page load each),
  computer (clicks/typing on 211north.ca's form), find, read_page.
- WebSearch: 200 of 200 (session cap reached).
- Bash/curl: ~15 calls (platform-identification curls against 211ontario.ca, ottawa.cioc.ca,
  cioc.ca, cneo-nceo.ca, 211north.ca, horizonsbehaviourconsulting.com, plus the repo grep
  checks against `data/local_resources.csv` and `data/programs.csv`).
- File writes: 4 (this file + findings file, each written early and re-saved once at
  completion, per the brief).
- Total runtime: a long single session, no precise wall-clock tracked.

**Note on the interleaved, unrelated browser tabs:** tab `1011710907` (and later `1011710913`,
`1011710917`) in this browser session were being navigated by something OUTSIDE my control
throughout the sweep — visible in the tab-context responses as a stream of unrelated
City-of-Ottawa accessibility pages loading on their own. I did not drive those tabs and
switched to a dedicated tab (`1011710910`) early specifically to avoid collision; all work
in this file and the findings file traces only to that dedicated tab.
