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
