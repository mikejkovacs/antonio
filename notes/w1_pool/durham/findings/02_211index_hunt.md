# Durham — modality `02_211index` — HUNT RECORD

**Area:** Durham Region (Ajax · Brock · Clarington · Oshawa · Pickering · Scugog · Uxbridge · Whitby)
**Modality:** the community index, searched BY NEED not by name.
**Model:** Opus (`claude-opus-5`), named explicitly on this agent and on both sub-agents.
**Run date:** 2026-08-21.

Status: IN PROGRESS — written early and re-saved per the finder brief.

---

## 1. PLATFORM vs BACKEND — identified separately, cap measured empirically

### 1a. `durham.cioc.ca` — a LIVE CIOC that is a DECOMMISSIONED SHELL (new failure mode)

Ottawa's `ottawa.cioc.ca` was DEAD (every path 302s to a generic homepage). **Durham's is a third
variant, and it is more dangerous than Ottawa's** because it looks completely healthy:

- `https://durham.cioc.ca/` → **HTTP 200, 6,393 bytes, real body**, full CIOC chrome, a working
  left-hand municipality list (all eight named), footer "This database runs on the OpenCIOC
  Platform", "© 2020 Information Durham".
- Its search endpoints are LIVE and return CIOC's own result markup:
  - `results.asp?STerms=respite` → 200, renders the "Search Results" page.
  - `tresults.asp?TC=RD-3000` → 200, and the body reads verbatim:
    **"There are no records that match your criteria. Please modify your search to be less
    restrictive and try again."**
- **The database is empty.** The site carries its own retirement notice, verbatim:
  > "United Way Durham Region announces transition from Information Durham to
  > durham.211central.ca … To search for services in the Durham Region visit
  > durham.211central.ca. To search for volunteer opportunities in the Durham Region visit
  > volunteerdurham.net"
- Legacy owner still published on it: **Information Durham, a Program of United Way Durham
  Region, 345 Simcoe St S, Oshawa, ON L1H 4J2 · 905-434-4636 · 905-436-7377 ·
  toll-free 1-866-463-6910 · informationdurham@unitedwaydr.com**.

⚠ **The silent failure this creates:** an agent applying Halton's CIOC recipe
(`results.asp?STerms=` / `tresults.asp?TC=`) to Durham gets HTTP 200s and empty result sets on
every query, and would write a verified-looking ABSENCE for the whole region. The "no records
match your criteria" string is CIOC's *empty-query* message, not a *no-such-service* finding.
**Three CIOC states now measured: alive (Halton) · dead-redirect (Ottawa) · live-shell-empty-DB
(Durham).**

- `https://volunteerdurham.net/` → **curl exit 6 / HTTP 000, could not resolve host.** Not
  re-checked from a second client; recorded as unresolved, not as dead.

### 1b. `211central.ca` — the live Durham index. WordPress + Findhelp `dataportal` plugin

- `https://durham.211central.ca/` → **HTTP/2 301 → `https://211central.ca/durham-region/`** (200,
  17,438 bytes). So the Durham 211 surface is a *section of* 211 Central, not its own instance.
- Platform: WordPress running **`/wp-content/plugins/dataportal/`** — same plugin family as
  Ottawa's `211ontario.ca`. Confirmed from the page's own script tags:
  `/wp-content/plugins/dataportal/js/dataportal.js?ver=2.3.991.4fwjb` and
  `dataportal-config-1.js` (config dated in its first line `// 2026-07-27 13:51:10`, `var dpid = 1`).
- Vendor/backend domain: **`search211.ca`** — its root is titled
  *"Data Portal & QueryApp – Release Notes & Reference"*, i.e. Findhelp's own platform docs site.
  `cc.search211.ca` (Community Connection / Simcoe) and `check.search211.ca` (211ontario.ca's
  CAPTCHA gate) are subdomains of it.

**Working endpoints (all cost zero WebSearch budget):**
| purpose | endpoint |
|---|---|
| taxonomy children | `POST /wp-content/plugins/dataportal/ajax-topics.php` body `id=<topicid>&dpid=1&lang=en&module_map=0` |
| results page 0 (server-rendered) | `GET /durham-region-search-results/?searchLocation=&latitude=&longitude=&searchTerms=&topicPath=&l=&sd=0&ss=Name&sa=area` |
| results pages 1..n | `GET /wp-content/plugins/dataportal/ajax-results.php?sa=area&searchLocation=&latitude=&longitude=&sd=0&ss=Name&l=&lang=en&dpid=1&topicPath=&p=<n>` |
| record detail | `GET /durham-region-agency-detail-page/?id=<8-digit id>` |

⚠ **`ajax-results.php` returns `<div class="message">No Resources Found</div>` — a 200 with a
plausible empty-result body — if `sd`, `ss` or `l` is omitted.** It is not a cookie/session
problem (a cookie jar stays empty; the site sets none). Dropping one parameter manufactures a
false absence on every page. The full parameter set above is mandatory.

Results are **server-side rendered including the full Eligibility / Application / Fees prose**,
20 records per page — so rule 3 (read eligibility on every record) is satisfiable in bulk
without a browser.

### 1c. THE CAP — measured, and it is NOT the 500 the other instances gave

Four unrelated keyword queries were paged to exhaustion (`sa=area`, `searchLocation=Oshawa`):

| query | records | last page |
|---|---|---|
| `service` | **2,113** | 105 |
| `support` | **1,727** | 86 |
| `program` | >1,200 (not re-run to exhaustion) | |
| `health` | >1,200 (not re-run to exhaustion) | |
| `durham` | **244** | 12 |

⚠ **A first pass reported "exactly 1200" for four unrelated queries — the classic round-number
cap signature — and it was MY OWN `maxpages=60` limit, not the server's** (60 pages × 20 = 1200).
Re-run at `maxpages=200`, `service` went to 2,113. **A repeating round number is only a cap if the
harvester's own ceiling is above it.** Recording this because it would have shipped as a measured
platform fact.

Instance caps now measured across four community indexes: Halton CIOC **145** · Toronto/211ontario
**500** · Ottawa 211ontario **500** · **Durham 211central: NO CAP OBSERVED.** Two unrelated queries exhausted at two
different non-round numbers (2,113 and 1,727), which is the signature of *no cap*, not of a cap.
Every taxonomy-node query in this sweep finished well under that, so **no query in this sweep hit
a cap** — this modality's usual "a capped search is not an enumeration" caveat does not apply to
the Durham 211 arm.

### 1d. SKIN vs PLATFORM — probed by record id, and they ARE skins

Decisive test: take a record id that appears only in the **Community Connection (Simcoe)** index
and resolve it on the **Durham** portal's detail endpoint.

- `https://cc.search211.ca/results/?searchLocation=Collingwood&…&searchTerms=respite` → 200,
  ids `92752441`, `71077344`, `68978833` — 8-digit, same numeric range as Durham's
  (`69794503`, `93081918`, `97657350`).
- `https://211central.ca/durham-region-agency-detail-page/?id=92752441` → **200, and it renders
  that Simcoe-index record in full** (Absolute Care Solutions, office 647-864-3267,
  "Last Updated On January 5, 2026").
- Second, sharper demonstration: `…/durham-region-agency-detail-page/?id=69794645` renders a
  record whose own eligibility prose says **"Residency Requirements: Toronto, in a postal code
  beginning with 'M'"**.

**Conclusion — two things, and the second is a verifier trap:**
1. `211central.ca`, `cc.search211.ca` (and `211ontario.ca` / `211north.ca`, same plugin) are
   **skins over one Findhelp record store**. Corroboration between any two of them is an artifact.
2. **A `durham-region-agency-detail-page/?id=` URL is NOT evidence that the record serves Durham.**
   The detail endpoint is not portal-scoped. Only the *search* is scoped, by
   `sa=area` + `searchLocation` + the record's own "Service Area(s)" field. Any citation of a
   Durham detail URL must carry the record's own Service Area line with it.

⚠ `211ontario.ca` itself is now **behind a Cloudflare Turnstile CAPTCHA**: `/search/` returns
**HTTP 200, 757 bytes, `<title>Verification</title>`**, loading `https://check.search211.ca`.
That is trap-5's blocked-200 in its second variant. I did not attempt to solve it (out of bounds),
and it was not needed — 211central.ca is the Durham surface and is ungated.

### 1e. Taxonomy pulled (rule 2 — drive the taxonomy, not keywords)

`ajax-topics.php` yields **18 top-level topics → 151 leaf subtopics** for `dpid=1`. Full list
harvested. The nodes driven for this sweep (disability-relevant, plus the "no disability keyword"
nodes rule 3 requires):

854 Health and physical disabilities · 911 Health and developmental disabilities · 957 Youth with
disabilities · 888 Disabilities employment programs · 801/939 Food access for seniors/people with
disabilities · 822 Home improvement/renovation/accessibility · 828 Supportive (semi-independent)
housing · 947 Community ride programs · 948 Public transportation · 858 Camps · 866 Recreation for
children/families · 950 Recreation for youth · 944 Recreation for older adults · 869
Community/Recreation centres · 912/940 Home support programs · 834 Community mental health
services · 836 In-person crisis services · 835 Distress lines/Warmlines · 837 Justice/mental health
programs · 838 Mental health employment programs · 841 Support groups · 842 Youth mental health ·
861 Child mental health · 864 Parent/child programs · 860 Child care · 901 Community legal services
· 904 Human rights · 905 Legal education/information · 925 Social assistance · 922 Emergency
financial assistance · 868 Community information · 871 Public libraries · 872 Volunteer centres ·
909 Community health centres · 910 Finding a medical professional · 914 Hospice/palliative care ·
918 Long term care homes · 819/821/825/826/827/829 housing nodes · 884/885/887/892/898 employment
nodes · 953 Youth advocacy/legal help · 955 Youth health services · 865/919 Pregnancy/Postnatal.

Each node was run **once per municipality** (rule: "areas served" ≠ "located in"; a Beaverton
family needs the first), using the portal's own published community centroids from
`dataportal-config-1.js`:
Ajax 43.8508553,-79.0203732 · Brock 44.3375690,-79.0954100 · Clarington 43.9345347,-78.6000336 ·
Oshawa 43.8970929,-78.8657912 · Pickering 43.8384117,-79.0867579 · Scugog 44.1701150,-78.8944570 ·
Uxbridge 44.1094028,-79.1204998 · Whitby 43.8975446,-78.9429329.
⚠ The portal's own `locations` array is **`["Ajax","Bowmanville","Brock","Brooklin","Clarington",
"Oshawa","Pickering","Scugog","Uxbridge","Whitby"]`** — it offers a resident NO autocomplete entry
for **Beaverton, Cannington, Sunderland, Port Perry, Courtice or Newcastle**. A Beaverton family
typing its own town name gets no suggestion.

---

## 2. Sub-agents (declared)

1. **`02_211index_ceh_subagent`** — model named explicitly: **Opus (claude-opus-5)**. Tasked with
   `centraleasthealthline.ca` only (the genuinely separate ASP.NET platform), regions `DurhamWest`
   and `DurhamNorthEast`, under the same four rules, capped at 15 WebSearch calls, told to write
   `findings/02_211index_ceh_subagent.md` + `_hunt.md` **early and re-save**. Result: recorded below.
2. (second sub-agent, if spawned, recorded below)

---

## 3. Queries run — including the empty ones

(appended as the sweep completes)

## 4. Verified absences

(appended as the sweep completes)

## 5. Did I run out of search?

(recorded at the end — mandatory line)

## 6. Tool-call count

(recorded at the end)

---

## 7. The carried-row check that has to happen BEFORE anything is flagged new

`grep`ped `data/local_resources.csv` + `data/programs.csv` (752 rows) and read the CATCHMENT
column, not just the presence of the row. **Four carried rows name Durham in their own
`service_system_region` text while their `serves_municipalities` filter omits all eight Durham
municipalities.** All four are quoted both-sides below; the first is this modality's EDIT.

| row | `service_system_region` we carry (their own words on our side) | `serves_municipalities` we carry |
|---|---|---|
| `loc_findhelp_211_central` | "211 Central Region" | `Toronto\|Mississauga\|Brampton\|Caledon` |
| `loc_dso_central_east` | "Central East (York, **Durham**, Simcoe, Kawartha Lakes, Peterborough, Northumberland, Haliburton)" | Simcoe + York towns only — **no Durham municipality** |
| `loc_cnsc_central_east` | "Central East (Simcoe, York, **Durham**, Haliburton, Kawartha, Pine Ridge)" | Simcoe towns only — **no Durham municipality** |
| `loc_kinark_central_east` | "Central East (Simcoe, York, **Durham**)" | Simcoe towns only — **no Durham municipality** |

Timestamp guard on the negative claim (finder-brief rule):
`git log --oneline -- data/local_resources.csv` — checked at the time of writing, 2026-08-21.

## 8. THE EDIT — `loc_findhelp_211_central`, catchment omits Durham

**Their side (the source, loaded 2026-08-21):**
1. `https://durham.cioc.ca/` — HTTP 200, real body. United Way Durham Region's own retirement
   notice, verbatim: *"United Way Durham Region announces transition from Information Durham to
   durham.211central.ca … To search for services in the Durham Region visit
   durham.211central.ca."*
2. `https://durham.211central.ca/` → **HTTP/2 301** → `https://211central.ca/durham-region/`
   (200, 17,438 bytes).
3. The masthead of that page, verbatim: **"211 Central — Serving Toronto and Durham, Peel and
   York Regions."**
4. Its own search page says, verbatim: *"Use the search below to look for the services in the
   Durham-region and the GTA. Communities include **Ajax, Brock, Clarington, Oshawa, Pickering,
   Scugog, Uxbridge and Whitby**."*

**Our side (what we carry, verified 2026-08-20):**
`serves_municipalities = Toronto|Mississauga|Brampton|Caledon`.

**The row already wrote its own trigger.** Its `notes` field says verbatim: *"CATCHMENT IS BROADER
THAN THIS ROW: 211 Central also serves Durham, Peel and York — extend serves_municipalities when
those areas' retro passes disposition their community_info_211 cells, rather than authoring
duplicates."* Peel was added on 2026-08-20 under exactly that trigger. Durham is the same case.

**EDIT (not a new row):** extend `serves_municipalities` to add
`Ajax|Brock|Clarington|Oshawa|Pickering|Scugog|Uxbridge|Whitby`, and record in `notes` that the
Durham entry point is `durham.211central.ca` (301 → `/durham-region/`), that the predecessor
index was **Information Durham (United Way Durham Region)** on `durham.cioc.ca` — still live,
database emptied — and that **Durham's 211 body is NOT Community Connection**
(`loc_community_connection_211`, Simcoe): Phase A's open question 13 is hereby settled, and
authoring a Durham row against Community Connection would have been a duplicate pointing at the
wrong operator.

⚠ Do **not** extend `loc_community_connection_211` to Durham. Its own index (`cc.search211.ca`) is
a different portal over the same store; the Durham portal is `211central.ca`.

---

## 3. Queries run — all 704, including the empty ones

The sweep is **88 distinct probes × 8 municipalities = 704 queries** against
`ajax-results.php` with the mandatory full parameter set (`sa=area&searchLocation=&latitude=&
longitude=&sd=0&ss=Name&l=&lang=en&dpid=1&topicPath=|searchTerms=&p=<n>`), paged to exhaustion
each time. **2,034 unique records** returned. **No probe returned zero across all eight
municipalities** and **no probe hit a cap.**

51 taxonomy nodes (the coverage driver) and 37 need-terms (the supplement). Full per-municipality
result counts:

| kind | node / term | Ajax | Brock | Clarington | Oshawa | Pickering | Scugog | Uxbridge | Whitby |
|---|---|---|---|---|---|---|---|---|---|
| node | Academic upgrading | 67 | 65 | 66 | 67 | 67 | 65 | 65 | 67 |
| node | Adult literacy | 58 | 57 | 57 | 59 | 58 | 57 | 57 | 58 |
| node | Camps | 57 | 58 | 59 | 59 | 57 | 58 | 58 | 58 |
| node | Career counselling | 42 | 41 | 41 | 42 | 42 | 42 | 41 | 43 |
| node | Child care | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 31 |
| node | Child mental health | 59 | 58 | 58 | 58 | 59 | 58 | 59 | 58 |
| node | Community health centres | 8 | 12 | 8 | 8 | 8 | 8 | 10 | 8 |
| node | Community information | 12 | 14 | 12 | 12 | 12 | 12 | 12 | 12 |
| node | Community legal services | 119 | 120 | 119 | 119 | 119 | 120 | 120 | 119 |
| node | Community mental health services | 135 | 134 | 134 | 135 | 135 | 134 | 134 | 134 |
| node | Community ride programs | 19 | 20 | 20 | 19 | 19 | 20 | 20 | 19 |
| node | Community/Recreation centres | 120 | 120 | 123 | 121 | 120 | 119 | 120 | 121 |
| node | Disabilities employment programs | 68 | 68 | 67 | 67 | 68 | 68 | 68 | 68 |
| node | Distress lines / Warmlines | 49 | 49 | 49 | 49 | 49 | 49 | 49 | 49 |
| node | Emergency financial assistance | 46 | 47 | 46 | 46 | 46 | 47 | 47 | 46 |
| node | Finding a medical professional | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| node | Food access seniors/disab (OA) | 19 | 19 | 19 | 19 | 20 | 19 | 19 | 21 |
| node | Food access seniors/people w disabilities | 19 | 19 | 19 | 19 | 20 | 19 | 19 | 21 |
| node | Health and developmental disabilities | 60 | 61 | 59 | 59 | 60 | 61 | 61 | 60 |
| node | Health and physical disabilities | 42 | 42 | 42 | 42 | 42 | 42 | 43 | 42 |
| node | Help to find housing | 71 | 72 | 71 | 71 | 72 | 72 | 72 | 71 |
| node | Home improvement/renovation/accessibility | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| node | Home support programs | 71 | 70 | 70 | 71 | 72 | 70 | 70 | 73 |
| node | Home support programs (OA) | 71 | 70 | 70 | 71 | 72 | 70 | 70 | 73 |
| node | Hospice/palliative care | 27 | 27 | 27 | 27 | 27 | 27 | 28 | 27 |
| node | Human rights | 17 | 17 | 17 | 17 | 17 | 17 | 17 | 17 |
| node | In-person crisis services | 48 | 48 | 48 | 48 | 48 | 48 | 49 | 48 |
| node | Job search support/training | 155 | 156 | 157 | 159 | 155 | 157 | 156 | 156 |
| node | Justice/mental health programs | 19 | 19 | 19 | 19 | 19 | 19 | 19 | 19 |
| node | Legal education/information | 44 | 44 | 44 | 44 | 44 | 44 | 44 | 44 |
| node | Long term care homes | 20 | 20 | 20 | 21 | 20 | 20 | 20 | 20 |
| node | Mental health employment programs | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 |
| node | Other housing related services | 44 | 45 | 44 | 44 | 44 | 45 | 45 | 44 |
| node | Parent/child programs | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 32 |
| node | Pregnancy/Postnatal | 57 | 61 | 57 | 57 | 57 | 57 | 60 | 57 |
| node | Public libraries | 5 | 5 | 4 | 5 | 5 | 5 | 5 | 5 |
| node | Public transportation | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 |
| node | Recreation for children/families | 45 | 45 | 46 | 47 | 45 | 45 | 45 | 45 |
| node | Recreation for older adults | 69 | 69 | 70 | 70 | 71 | 69 | 70 | 70 |
| node | Recreation for youth | 63 | 63 | 66 | 64 | 63 | 63 | 64 | 65 |
| node | Rental housing | 31 | 30 | 30 | 31 | 30 | 30 | 30 | 30 |
| node | Social assistance | 44 | 44 | 44 | 44 | 45 | 44 | 44 | 44 |
| node | Support groups | 238 | 238 | 237 | 239 | 238 | 237 | 237 | 237 |
| node | Supportive (semi-independent) housing | 83 | 83 | 82 | 82 | 83 | 83 | 83 | 83 |
| node | Transitional housing | 62 | 62 | 62 | 62 | 62 | 62 | 62 | 62 |
| node | Volunteer centres | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 |
| node | Work experience | 50 | 49 | 49 | 51 | 50 | 50 | 49 | 51 |
| node | Youth advocacy/legal help | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
| node | Youth health services | 24 | 24 | 24 | 24 | 24 | 24 | 25 | 24 |
| node | Youth mental health | 106 | 105 | 105 | 106 | 106 | 105 | 106 | 105 |
| node | Youth with disabilities | 61 | 62 | 60 | 61 | 61 | 62 | 62 | 61 |
| term | Down syndrome | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| term | ODSP | 38 | 37 | 38 | 39 | 40 | 38 | 40 | 37 |
| term | Passport | 52 | 51 | 51 | 51 | 52 | 51 | 52 | 51 |
| term | Special Services at Home | 579 | 577 | 578 | 584 | 577 | 577 | 581 | 583 |
| term | accessible transportation | 23 | 23 | 23 | 22 | 22 | 23 | 23 | 23 |
| term | acquired brain injury | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |
| term | adult protective | 65 | 63 | 65 | 65 | 65 | 63 | 64 | 66 |
| term | advocacy | 316 | 317 | 315 | 317 | 317 | 316 | 317 | 316 |
| term | assistive devices | 21 | 21 | 21 | 21 | 21 | 21 | 21 | 21 |
| term | attendant care | 79 | 80 | 77 | 79 | 79 | 78 | 79 | 79 |
| term | augmentative | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| term | autism | 32 | 32 | 32 | 32 | 32 | 32 | 33 | 32 |
| term | behaviour | 107 | 107 | 106 | 106 | 107 | 106 | 107 | 106 |
| term | blind | 26 | 26 | 26 | 26 | 26 | 26 | 26 | 26 |
| term | caregiver | 164 | 167 | 165 | 164 | 164 | 166 | 166 | 165 |
| term | cerebral palsy | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| term | crisis | 235 | 234 | 234 | 234 | 235 | 234 | 236 | 235 |
| term | day program | 324 | 325 | 319 | 323 | 321 | 322 | 322 | 321 |
| term | deaf | 37 | 37 | 37 | 37 | 37 | 37 | 37 | 37 |
| term | developmental disability | 28 | 28 | 28 | 28 | 28 | 28 | 28 | 28 |
| term | dual diagnosis | 10 | 9 | 9 | 9 | 10 | 9 | 9 | 10 |
| term | epilepsy | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 |
| term | equipment loan | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| term | group home | 66 | 66 | 66 | 67 | 66 | 66 | 66 | 66 |
| term | inclusion | 41 | 41 | 41 | 41 | 41 | 41 | 41 | 41 |
| term | legal clinic | 80 | 79 | 79 | 79 | 81 | 79 | 81 | 79 |
| term | life skills | 189 | 190 | 188 | 190 | 189 | 188 | 189 | 189 |
| term | residential | 153 | 153 | 154 | 153 | 152 | 153 | 153 | 152 |
| term | respite | 69 | 71 | 69 | 69 | 69 | 71 | 71 | 69 |
| term | sibling | 46 | 45 | 45 | 45 | 46 | 45 | 45 | 45 |
| term | special needs | 52 | 52 | 52 | 52 | 52 | 52 | 52 | 52 |
| term | speech language | 69 | 69 | 69 | 69 | 69 | 69 | 69 | 69 |
| term | summer camp | 65 | 65 | 66 | 67 | 65 | 65 | 66 | 66 |
| term | supported employment | 159 | 160 | 160 | 162 | 159 | 161 | 160 | 160 |
| term | supported independent living | 90 | 90 | 89 | 89 | 90 | 90 | 90 | 90 |
| term | transition to adulthood | 162 | 161 | 161 | 162 | 162 | 161 | 161 | 161 |
| term | wheelchair | 30 | 31 | 31 | 30 | 30 | 31 | 31 | 30 |
### What blocked me, and how I got round it

| URL | what happened | resolution |
|---|---|---|
| `https://211ontario.ca/search/` and `/results/` | **HTTP 200, 757 bytes, `<title>Verification</title>`**, loading `https://check.search211.ca` — a Cloudflare Turnstile gate | **Not solved** (out of bounds, and not attempted). Not needed: `211central.ca` is Durham's own surface and is ungated. A sibling agent measured 211ontario's cap at **500** (25/page × 20 pages) — recorded here as *sibling-measured*, not as my own measurement. |
| `https://211central.ca/wp-content/plugins/dataportal/ajax-results.php?…` without `sd`/`ss`/`l` | **HTTP 200** with `<div class="message">No Resources Found</div>` on every page — a manufactured empty result set | Added the full parameter set. Ruled out a session/cookie cause: a cookie jar stays empty, the site sets none. |
| `POST ajax-topics.php` with `id=0` | 200, **zero bytes** | The tree root is rendered server-side into `/durham-region/` as `getSubTopics(<id>)` calls; scraped the 18 top ids from the page, then POSTed each. |
| `https://volunteerdurham.net/` | curl exit 6 / HTTP 000 — could not resolve host | **Not re-checked from a second client. Recorded as unresolved, NOT as dead** (rule: a block is a property of the client). Out of scope anyway — volunteering, not a disability service. |
| `https://durham.cioc.ca/tresults.asp?TC=…` | 200 with "There are no records that match your criteria" | Correctly read as an **empty database**, not an absence — see §1a. |

**No 403s and no bot-blocking encountered on `211central.ca`.** Every request in the sweep
succeeded with a plain Chrome User-Agent and `curl --compressed`. `r.jina.ai` was never needed.

### Two false leads I nearly recorded as facts

1. **"The cap is exactly 1200."** Four unrelated queries returned exactly 1,200 — the textbook
   round-number cap signature. It was my own `maxpages=60` ceiling. Re-run at 200 pages,
   `service` → 2,113 and `support` → 1,727. **A repeating round number is a cap only if the
   harvester's own ceiling is above it.**
2. **"Community Connection's ids are 9-digit, so it is a different id space."** The `id=100071270`
   I first grabbed off `cc.search211.ca` was a **Facebook profile id in a social-media link**, not
   a record id. Re-pulled from an actual result set: 8-digit, same range as Durham's, and the
   cross-portal resolution test in §1d then settled it the other way.

---

## 4. Verified absences

Stated at the grain the source covers, with the method.

- **There is no Durham-run CIOC community index any more.** *Grain:* the whole region.
  *Method:* browser-equivalent `curl` against `durham.cioc.ca` root + `results.asp` + `tresults.asp`,
  each returning a real body; the site's **own** published retirement notice names the successor.
  *Not* inferred from a failed fetch.
- **Durham's 211 operator is NOT Community Connection (211 Central East Ontario).** *Grain:* the
  eight municipalities. *Method:* `durham.211central.ca` 301 → `211central.ca/durham-region/`; the
  Durham search page's own community list; United Way Durham Region's own notice. Settles Phase A
  open question 13.
- **The portal offers no location autocomplete for Beaverton, Cannington, Sunderland, Port Perry,
  Courtice or Newcastle.** *Grain:* the search UI, not the data. *Method:* read the portal's own
  `locations` array out of `dataportal-config-1.js`. **This is a findability absence, not a service
  absence** — records for those places exist and are reachable by the township name.

**Absences I explicitly do NOT assert:** anything about whether a programme exists in Durham. An
index is not the network — 41% of the Durham records carry no taxonomy tag at all, and the
sister-index sub-agent found in-region bodies this index does not carry (and vice versa). Every
"not in the index" line in the findings file is written as *not in this index*, never as
*does not exist*.

⚠ **Caveat on my own supplement.** A sibling sub-agent measured that **multi-word `searchTerms`
manufactures false absences on this platform** (`Lakeridge Health` → nothing, `Lakeridge` → 17
records) and that a nonsense token still returns ~5 plausible records — i.e. the keyword matcher
is fuzzy and OR-ish, exactly as rule 2 says. **14 of my 37 need-terms are multi-word** ("supported
independent living", "attendant care", "Special Services at Home", "acquired brain injury",
"transition to adulthood", "accessible transportation", "developmental disability", "special
needs", "Down syndrome", "speech language", "summer camp", "legal clinic", "adult protective",
"day program"). Those may have under-recalled. **They were a supplement, not the driver** — the 51
taxonomy nodes plus the per-municipality location sweep carry the coverage claim — but no absence
in this modality rests on a multi-word term.

---

## 5. Did I run out of search?

**NO. I used ZERO WebSearch calls, and so did both sub-agents — 0 of the ~200 shared agent-tree
budget was spent by this modality.** The entire sweep ran on `curl --compressed` against the
portal's own `ajax-topics.php` / `ajax-results.php` / detail endpoints plus local parsing.
This is the modality that burned 200/200 in Ottawa; the difference is that Durham's index is
**ungated and server-side rendered**, so taxonomy enumeration replaces search entirely. **This
sweep is CONVERGED on the 211 arm, not truncated.**

The reusable rule, restated with Durham's evidence: **probe for an open sibling surface before
spending budget on the gated one.** `211ontario.ca` is behind Turnstile; `211central.ca` — the
portal that actually owns Durham's records — is open, and `centraleasthealthline.ca` is a second
open platform with a finer taxonomy.

---

## 6. Tool-call count and run time

~85 tool calls in this agent (the great majority `Bash`, driving batched `curl`/Python harvesters
rather than one call per URL — the 704 index queries and 695 detail fetches are ~1,900 HTTP
requests inside a handful of tool calls). Roughly 2 hours wall-clock, most of it waiting on the
two background harvests and the two sub-agents.

**Sub-agents:** 2, one level deep, neither permitted to spawn its own. Model **Opus
(claude-opus-5)** named explicitly on both spawns.
- `02_211index_ceh_subagent` — `centraleasthealthline.ca`. Returned: separate backend confirmed
  (5–6 digit ids vs 211's 8-digit, zero collisions); **no cap**; 1,081 unique records, 403
  in-region, ~40 live candidates; 35 candidate blocks (high 17 · med-high 4 · med 8 · low-med 2);
  3 EDITs; **34 tool calls; 0 WebSearch.**
- `02_211index_smartstart_subagent` — the Grandview/SmartStart children's-layer roster
  cross-checked record-by-record against this index. Returned: 31 bodies with a verdict, **6
  missing from the 211 index by name**; 1 EDIT (`loc_kerrys_place`); the three recipe corrections
  quoted in §4 above; **21 tool calls; 0 WebSearch.**
Both wrote their two files to `notes/w1_pool/durham/findings/` before returning; both files
verified on disk.
