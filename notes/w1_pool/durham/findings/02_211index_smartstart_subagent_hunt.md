# Durham W1 — HUNT RECORD: SmartStart Hub / Grandview children's-layer roster × 211 index
Sub-agent: FINDER (Opus, claude-opus-5). Lane: Grandview/SmartStart roster + one-by-one 211central.ca check.
NOT touched: centraleasthealthline.ca (sibling), 211 taxonomy enumeration (orchestrator).
Status: IN PROGRESS — file written early and re-saved as work proceeds.

## Method that worked
- grandviewkids.ca is WordPress. `https://grandviewkids.ca/wp-sitemap-posts-page-1.xml` returned HTTP 200 with the
  **complete page inventory (~250 URLs)** under a browser UA. This replaced all site-search and all guessing.
  Zero WebSearch spent on enumeration.
- Extraction: `curl -s --compressed -A "<Chrome UA>"` then a local HTML→text script. Every page below is
  verified BY ITS BODY (quoted), not by status code.

## Pages loaded (all HTTP 200, browser UA, body verified)
| URL | Result | What it gave |
|---|---|---|
| https://grandviewkids.ca/wp-sitemap-posts-page-1.xml | LOADED-OK | full page inventory + lastmod dates |
| https://grandviewkids.ca/wp-sitemap-posts-foundational-service-1.xml | LOADED-OK | 8 OAP Foundational Family Service workshop posts |
| https://grandviewkids.ca/smartstarthub/ | LOADED-OK | **THE FORMAL PARTNER ROSTER** (quoted below) + eligibility |
| https://grandviewkids.ca/smartstart-hub-partners/ | LOADED-OK | partner *process* (Ocean eReferral, About My Child) — names NO partners |
| https://grandviewkids.ca/smartstart-hub-frequently-asked-questions/ | LOADED-OK | cost/age/no-referral rules; Service Nav ext. 2468 |
| https://grandviewkids.ca/resources/service-navigation/ | LOADED-OK | intake route, phones, fax, transfer-of-service |
| https://grandviewkids.ca/resources/community/ | LOADED-OK | ~250-line curated Durham community resource roster |
| https://grandviewkids.ca/a-z-list-of-grandview-programs-and-services/ | LOADED-OK | A–Z program list |
| https://grandviewkids.ca/resources/family-resources/ | LOADED-OK | family resources |

## THE FIND: MCCSS's own formal-partner roster for Durham
From `https://grandviewkids.ca/smartstarthub/`, verbatim:

> "Formal partners are identified by the Ministry of Children, Community and Social Services for all Hubs.
> Our partners, which require formal partnership agreements, were identified as: **Oak Valley Health, Lakeridge
> Health, Healthy Baby, Healthy Child and Infant and Child Development, Resources for Exceptional Children
> (Service Coordination), Access OAP, Kinark Child and Family Services and the Durham Preschool Speech and
> Language program.** Some agreements are still in development."

That is **8 MCCSS-designated formal partners + Grandview Kids itself as the Hub = 9 core bodies.**

## Repo baseline (established before any 211 work)
`grep -i` over `data/local_resources.csv` + `data/programs.csv` from repo root:
- **"Grandview" → 0 hits in both files.** Grandview Kids appears in the repo ONLY in `data/geography_crosswalk.csv`
  and in W1 pool notes. **Durham's Children's Treatment Centre / SmartStart Hub is not carried as a row.**
- "SmartStart" → 14 hits, but ALL are other areas: `prog_erinoak_smartstart_hub` (Peel),
  `prog_hamilton_smartstart_hub` (Hamilton). **No Durham SmartStart row exists.**
- Consequence: for this lane essentially every body is a NEW candidate, not an EDIT.

## 211 index check — status
IN PROGRESS. Recipe in use (full mandatory parameter set; omitting sd/ss/l manufactures a false absence):
`ajax-results.php?sa=area&searchLocation=Oshawa&latitude=43.8970929&longitude=-78.8657912&sd=0&ss=Name&l=&lang=en&dpid=1&searchTerms=<NAME>&p=0`

## ⚠ RECIPE CORRECTION — TWO NEW TRAPS IN THE 211central.ca ENDPOINT (measured, not inferred)

The recipe I was handed guards against omitting `sd`/`ss`/`l`. That guard is necessary but **not sufficient.**
Two further failure modes, each measured against a control:

### TRAP A — a MULTI-WORD `searchTerms` manufactures a FALSE ABSENCE.
`ss=Name` does not do phrase matching. A two-or-more-word term silently fails to match and the endpoint
falls through to generic results. Four paired controls, same municipality (Oshawa), same full parameter set,
only the term length varied:

| multi-word term | verdict | single-token term | verdict |
|---|---|---|---|
| `Lakeridge Health` | NOT FOUND | `Lakeridge` | **17 records**, all "Serving Durham Region" |
| `Resources for Exceptional Children` | NOT FOUND | `Exceptional` | **3 records**, "Resources for Exceptional Children and Youth - Durham Region" |
| `Infant and Child Development` | NOT FOUND | `Infant` | **found** "Durham (Region of). Health Department \| Infant and Child Development" |
| `Access OAP` | NOT FOUND | `AccessOAP` | **found** "AccessOAP \| Intake Services for Autism" |

**Every "not in the index" verdict in this file was re-run with a single distinctive token.** Any Durham
absence recorded from a multi-word query elsewhere in this wave should be treated as unverified.

### TRAP B — a bogus term does NOT return "No Resources Found"; it returns plausible fallback records.
Control: `searchTerms=ZZZQQNOTAREALNAME` returned **5 real records** (Neighbourhood Information Post,
Real Estate Council of Ontario, three ServiceOntario records) with HTTP 200 and no "No Resources Found" div.
So **the presence of results is not evidence of a match.** A verdict is only valid by checking whether the
target name appears in a returned *record name*. This is the false-PRESENCE mirror of the documented
false-absence trap, and it is the easier of the two to fall for.

### TRAP C — page 0 is not the index.
`searchTerms=Living` page 0 → no Community Living record. **Community Living Oshawa/Clarington appeared only on
page 4.** Likewise the Durham Association record appeared only on page 1. Every absence recorded below was
scanned across pages 0–4 or deeper and the **number of records scanned is stated**, so the grain of each
absence is checkable. Pages ran 5–20 records each, not a fixed 20.

## FULL NAMED-BODY ROSTER — carried / NOT-carried verdict per body
Method for every row: single distinctive token, full mandatory parameter set, Oshawa centroid unless noted,
paged until exhausted or hit; verdict decided by whether the token appears in a returned **record name**.

### A. MCCSS-designated SmartStart formal partners (the roster that matters most)
| Body | Query token | Records scanned | Verdict |
|---|---|---|---|
| Grandview Kids (the Hub itself) | `Grandview` | 15 | ✅ CARRIED — "Serving Durham Region" |
| Oak Valley Health | `Oak` | 20 | ❌ **NOT under this name.** Carried only as legacy "Markham Stouffville Hospital. Uxbridge Site" / "\| Community Health Clinic - Uxbridge" (found via `Uxbridge`, Uxbridge centroid), "Serving Uxbridge" |
| Lakeridge Health | `Lakeridge` | 20 | ✅ CARRIED — 17 records, all "Serving Durham Region" |
| Healthy Baby, Healthy Child | `Healthy` / `Babies` | 105 | ❌ **NOT IN INDEX.** Only "Métis Nation of Ontario \| Métis Healthy Babies, Healthy Children" exists. Durham Region's own HBHC home-visiting programme (live at durham.ca/health-and-wellness/babies-and-toddlers/healthy-babies-healthy-children-home-visiting-program/) has no record |
| Infant and Child Development | `Infant` | 20 | ✅ CARRIED — "Durham (Region of). Health Department \| Infant and Child Development", "Serving Durham Region" |
| Resources for Exceptional Children (Service Coordination) | `Exceptional` | 14 | ✅ CARRIED — 3 records, "Serving Durham Region" |
| Access OAP | `AccessOAP` | 13 | ✅ CARRIED — "AccessOAP \| Intake Services for Autism", "Serving Ontario" |
| Kinark Child and Family Services | `Kinark` | 2 | ✅ CARRIED — "Kinark Child and Family Services. Durham Region", "Serving Durham Region" |
| Durham Preschool Speech and Language program | `Preschool` / `Speech` / `Language` | 20 + 43 + 120 | ❌ **NOT IN INDEX.** 183 records scanned across three tokens; only colleges, professional associations, the Toronto-area Speech and Stuttering Institute, and unrelated ESL/settlement "language" services |

**3 of 9 missing: Oak Valley Health (name), Healthy Baby Healthy Child, Durham Preschool Speech and Language.**

### B. Durham children's-layer bodies from Grandview's Community Supports page
| Body | Token | Scanned | Verdict |
|---|---|---|---|
| Lake Ridge Community Support Services | `Lake` | 49 | ✅ CARRIED — "\| Behaviour Therapy Services", Serving Durham Region |
| Durham Behaviour Management Services → renamed **CDBS** | `Behaviour`, `Developmental`, `Durham` | 86 + 100 + 180 | ❌ **VERIFIED ABSENT** under old and new name; not among the Region's own 21 records |
| Durham Association for Family Respite Services | `Respite` | p0–1 | ✅ CARRIED but **under a different name** — "Durham Association for Family **Resources and Support** \| Caregiver Support", Serving Durham Region |
| Kerry's Place Autism Services | `Kerry` | 2 | ✅ CARRIED — Durham, Serving Durham Region |
| Autism Ontario | `Autism` | 20 | ✅ CARRIED — plus "Autism Ontario, **Central East Region**", Serving Durham Region |
| Abilities Centre (Whitby) | `Abilities` | 20 | ✅ CARRIED — Serving Durham Region |
| WindReach Farm | `WindReach` | 4 | ✅ CARRIED — "\| Therapeutic Programs", Serving Durham Region, GTA |
| Footprints 4 Autism | `Footprints` | 5 | ✅ CARRIED — Serving Durham Region |
| Ontario Shores | `Shores` | 6 | ✅ CARRIED — 4 records |
| Distress Centre Durham | `Distress` | 20 | ✅ CARRIED — Serving Durham Region |
| Bereaved Families of Ontario (Durham) | `Bereaved` | 20 | ✅ CARRIED — Serving Durham Region |
| Jennifer Ashleigh Children's Charity | `Ashleigh` | 1 | ✅ CARRIED — Financial Support, Serving Ontario |
| Community Living Oshawa/Clarington | `Living` | p0–4 | ✅ CARRIED — 2 records, Serving Durham Region (**page 4 only**) |
| Surrey Place (Blind-Low Vision, TRE-ADD) | `Surrey` | 11 | ✅ CARRIED — 10 records "Serving Durham Region" |
| Empowered Kids Ontario | `Empowered` | 3 | ❌ NOT IN INDEX (provincial CTC association — low value as a family-facing row) |
| Wake Robin Farm (Uxbridge) | `Robin` | 6 | ❌ NOT FOUND — unresolved, see below |
| Durham Rowing Club (adaptive, Port Perry) | `Rowing` | 10 | ❌ NOT FOUND — unresolved |
| Challenge League Sports | `Challenge` | 20 | ❌ NOT FOUND — unresolved (common word, page-0 only) |
| Variety Village (Scarborough) | `Variety` | 20 | ❌ NOT FOUND — unresolved (common word) |
| Their Opportunity | `Opportunity` | 20 | ❌ NOT FOUND — unresolved (common word) |
| Durham College CICE | `CICE` | 9 | ❌ NOT FOUND as CICE — but "Durham College \| Integrated Employment Services, Uxbridge" IS carried |
| The PLAY Project (OAP-D, Region-delivered) | `Play` | 50 | ❌ NOT IN INDEX |

### C. In the 211 index but NOT on Grandview's roster (index-side finds)
Autism Home Base Durham · Autism Ontario Central East Region · Geneva Centre for Autism · Durham Deaf Services ·
Canadian Hearing Services – Durham Region · March of Dimes Canada Durham Region (Aphasia and Communication
Disabilities Program) · Learning Network of Durham Region (Get SET) · Community Living Oshawa/Clarington ·
Surrey Place (10 Durham-serving records) — all with their own "Serving Durham Region" line.

## Verified absences — grain, method, source
1. **Durham Behaviour Management Services / CDBS** — absent from 211. Grain: three tokens (`Behaviour` 86 recs,
   `Developmental` 100 recs, `Durham` 180 recs incl. a full enumeration of all 21 "Durham (Region of)" records).
   Source side confirmed live at durham.ca (PDFs dated 2026-08-10).
2. **Healthy Babies Healthy Children (Durham Region)** — absent from 211. Grain: `Healthy`/`Babies`, 105 records.
   Source side live at durham.ca/health-and-wellness/babies-and-toddlers/…
3. **Durham Preschool Speech and Language program** — absent from 211. Grain: 183 records over three tokens.
   **This one I could not confirm on the source side either** — see unresolved.
4. **Oak Valley Health** — absent *under that name*; present under the pre-merger name Markham Stouffville Hospital.
5. **The PLAY Project** — absent from 211. Grain: `Play`, 50 records. Live on durham.ca and grandviewkids.ca.

## Blocks encountered and how I got round them
- `https://www.durham.ca/en/living-here/children-with-special-needs-and-concerns.aspx` (the URL **Grandview
  itself links to**) → **301 then a 404 page** reading "This is most likely because we've launched our new
  website." Applied the relaunch rule — treated as MOVED, not ended. Recovered the successor via
  `https://www.durham.ca/sitemap/` (HTTP 200, 213KB): the page is now at
  `/living-here/child-care-and-early-years/children-with-special-concerns-and-needs/` and the service inside it
  has been **renamed**. Grandview's community page therefore carries a stale link AND a stale service name.
- `grandviewkids.ca/contact-us/` 404s (known); `/contact/` and `/about-us/contact/` both 200.
- No host blocked me. Browser UA + `--compressed` was sufficient throughout; `r.jina.ai` was never needed.

## Unresolved / could not settle
- **Durham Preschool Speech and Language program** — named by MCCSS as a formal Hub partner, but I could find
  it in neither the 211 index nor under an obvious Durham brand. It may be delivered inside Grandview's own
  Speech-Language Pathology service, or under a separate name I did not guess. **Needs one targeted lookup.**
- Wake Robin Farm, Durham Rowing Club, Challenge League, Variety Village, Their Opportunity — "not found" on
  page-0-only or shallow scans with common-word tokens. **Treat as UNRESOLVED, not as verified absences.**
- Whether "Durham Association for Family Resources and Support" (211's name) and "Durham Association for Family
  Respite Services" / dafrs.com (Grandview's name) are the same legal body under a rename, or two bodies.

## Budget
- **WebSearch calls used: 0 of my 15 cap.** I did not run out of search. Enumeration was done entirely by
  WordPress sitemap, the Govstack sitemap, and direct URL probing, so the shared tree budget is untouched.
- Bash tool calls: 17. Total tool calls this session: 19.
