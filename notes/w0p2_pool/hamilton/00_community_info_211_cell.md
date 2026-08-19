# Hamilton — the `community_info_211` coverage cell, SETTLED with evidence

This was Hamilton's one undispositioned grid cell at sweep time. Finder 02 established the platform;
the orchestrator ran the handback checks. **Disposition: the cell is filled, and the answer is
two-headed.**

---

## The answer

| | |
|---|---|
| **The local directory** | **The Red Book of Community Information**, `https://redbook.hpl.ca/` |
| **Who operates it TODAY** | **Hamilton Public Library** — a City of Hamilton library board. Not a United Way body, not Findhelp, not a 211 regional centre. |
| **Platform** | **Drupal 8 on Pantheon** with Acquia Search (Solr). `x-generator: Drupal 8`, `x-pantheon-styx-hostname`. **Neither OpenCIOC nor the Findhelp/WordPress stack** — both platform guesses in the finder brief were wrong for Hamilton, which is the v1.13 rule working as intended: identify the platform, never assume it. |
| **Record URL form** | `https://redbook.hpl.ca/node/<id>` — and the legacy `…/redbook/record/HAM####` form still resolves on the new host |
| **Search interface** | `GET /search?search=<terms>` (Drupal views exposed form, single input `search`) |
| **Published contact route** | *"You can call **211** or email **redbook@hpl.ca** for Community Information"* (HPL support article) |
| **The phone route** | **211 Central South, operated by INCommunities** (see below) — HPL itself points callers to 211 |
| **Currency** | Open-data mirror last modified **2026-08-17**, two days before this sweep. 1,005 records carry a 2026 `LAST_UPDATED`, 544 carry 2025, 14 carry 2020. |

### Lineage — a dissolution that already happened here, recorded
**Information Hamilton**, a non-profit based in the Central Library, *"has connected Hamilton residents
to community services since 1970"*. Its board **wound down operations in early 2019**; HPL took over
the Red Book, announced **2018-12-07**. Its Early Years Information Line was redirected to the City's
546-CITY line.
Source: `https://lha.hpl.ca/news/responsibility-red-book-transitions-hamilton-public-library-0` — LOADED-OK.
Legacy host `informationhamilton.ca` is **403 to every fetch (Sucuri WAF)** and still search-indexed.
**Treat it as legacy, never as the live route.**

### The United Way question the brief flagged — SETTLED
**The Red Book has no dependence on United Way today.** The dissolution of United Way Halton & Hamilton
(2026-04-01) does not touch it. Evidence from the dataset itself: 1,501 of the records' `MAINTAINED_BY`
field reads verbatim *"Data is maintained by the Red Book by Hamilton Public Library"*.

### Federation with 211 — measured from the data, not asserted
The Red Book carries records maintained by other Ontario information-and-referral bodies, so it is
**federated with the 211 network rather than replaced by it**. `MAINTAINED_BY` across the raw rows:
Red Book by HPL 1,501 · Findhelp Information Services 39 · Community Navigation of Eastern Ontario 16 ·
ON211 3 · Contact Brant 2 · Findhelp/FindHelp 2.

### The second head of the cell — the 211 body that actually answers a Hamilton call
**211 Central South, operated by INCommunities.**
> Catchment, verbatim: *"Niagara, Hamilton, Haldimand-Norfolk, Brantford-Brant, Guelph-Wellington,
> Halton and Waterloo Regions"*
Route: dial **2-1-1**; if you cannot dial 211, **905-682-6611** or **1-800-263-3695**. Free,
confidential, **24 hours a day, 365 days a year, 150+ languages**. Office: 235 Martindale Rd Unit 10,
St Catharines ON L2W 1A5.
URLs: `https://211centralsouth.ca/` LOADED-OK · `https://niagara.211centralsouth.ca/` LOADED-OK (an
**OpenCIOC** instance) · `https://211ontario.ca/` LOADED-OK · `hamilton.211centralsouth.ca` **DNS
NXDOMAIN — there is no Hamilton subsite, verified by DNS resolution failure**, which is why the HPL
Red Book is the local directory rather than a 211 Central South subsite.
Currency: 211centralsouth.ca names *"RedBook – Hamilton Public Library"* as a current data partner —
the two heads of this cell name each other. Site copyright stamps 2023–2024 (soft evidence only).
INCommunities also runs **"Interpreters Niagara/Hamilton"**, an access service worth a separate look.

⚠ **Cross-area fact worth carrying:** `211central.ca` — the Findhelp instance Toronto's build shipped
as `loc_findhelp_211_central` — serves **Toronto, Durham, Peel and York**, and **not Hamilton**.
Hamilton is 211 Central South. So the province has at least three distinct 211 regional operators in
our covered areas, on at least two different platforms, plus a local library-run directory that is not
211 at all. **A single "call 211" answer is fine; a single *directory* answer is wrong**, and naming
the wrong regional operator would send a Hamilton family to a body that does not hold their records.

---

## How the index was enumerated — and why there was no cap to measure

Finder 02 **bypassed keyword search entirely**. The Red Book publishes its whole database as open data:

- `https://services.arcgis.com/rYz782eMbySr2srL/arcgis/rest/services/Red_Book_of_Community_Information/FeatureServer/13` — LOADED-OK
- Hub landing page `https://open.hamilton.ca/datasets/red-book-of-community-information` — 200
- `returnCountOnly=true` → **5,508 raw rows**; `maxRecordCount` 2000, paged at offsets 0/2000/4000 → 2000/2000/1508. **Nothing truncated.**
- Rows are exploded on multi-valued fields → **1,564 distinct records**, node ids 401–41483
- Fields carry what the six-test bar needs: `ELIGIBILITY`, `DESCRIPTION`, `APPLICATION_INSTRUCTIONS`,
  `AREAS_SERVED_AREA`, `FEES_FEE`, `PHONE_NUMBERS_*`, `EMAILS_EMAIL`, `WEBSITES_URL`, `LAST_UPDATED`,
  `MAINTAINED_BY`, `CLASSIFICATIONS_TERM_NAME`/`_CODE` (AIRS/211 taxonomy), `CLASS_TARGET_POP_NAME`/`_CODE`

**So STEP 2 of the brief — "establish ITS cap empirically" — has no answer here, and that is the right
answer.** There is no cap to measure because the index was not searched; it was downloaded. Recorded as
a method finding: **before establishing a community index's search cap, check whether it publishes open
data.** A full export beats the best taxonomy dump, and it is the only route that is provably complete.

Taxonomy was still driven for selection, not recall: 1,221 distinct classification terms across the
1,564 records; **333 records (21%) are disability-relevant** on at least one of three nets —
classification term, AIRS target population, or eligibility/description prose.

---

## ⚠ THE ONE UNSETTLED THING, and it is now bounded rather than open

The 2018 HPL announcement said the Red Book *"consists of more than 4,000 records"*. The open dataset
holds **1,564**. Finder 02 could not distinguish "the collection shrank" from "the mirror is a subset",
and flagged two carried Hamilton disability agencies — **Rygiel Supports** and **Woodview Mental Health
and Autism Services** — that return **zero hits in the dump** despite plainly serving Hamilton.

**Orchestrator handback, run 2026-08-19 — it resolves toward "the mirror is a SUBSET":**
- A search-engine index of the live site returns **`https://redbook.hpl.ca/node/36466` — "Rygiel Supports
  for Community Living Location | Red Book by HPL"**. The agency **is** in the live Red Book while being
  absent from the open-data export. A substring search for "Rygiel" over the dump would have caught a
  record under that title, so this is not a name-matching artefact.
- The live site also serves **legacy `…/redbook/record/HAM####` record URLs** (e.g. `HAM1174`,
  `HAM0101` for two CMHA Hamilton records). Legacy-ID records surviving on the new host, outside the
  ArcGIS mirror, is a coherent explanation for 4,000+ live vs 1,564 exported.

**Method used, and its limit — stated plainly.** Every direct route to the live site is blocked from
this environment: `https://redbook.hpl.ca/search?...`, `/node/36466`, `/taxonomy/term/10531` and
`/redbook/record/HAM1174` each returned **403 from the Sucuri WAF** to `curl` with a desktop Chrome
User-Agent, to WebFetch, and to `r.jina.ai`. Loading the site in a real browser reaches a Sucuri
interstitial carrying a **human-verification button**. **I did not click it — bypassing bot-detection is
out of bounds**, and finder 02 declined it for the same reason. So the live record count is evidenced
by search-engine indexing, not by a page I loaded.

**Consequence the build must respect: treat the Red Book open-data export as NEAR-complete, not
complete.** An absence measured only against the export is not a verified absence in Hamilton's
community index. → phone ledger.

---

## Grid disposition

`community_info_211` — **FILLED.** Ship two facts, not one:
1. **The Red Book of Community Information, operated by Hamilton Public Library** (`redbook.hpl.ca`,
   `redbook@hpl.ca`) is Hamilton's local community-information directory, successor to Information
   Hamilton since 2019, current to 2026-08-17.
2. **211 Central South, operated by INCommunities**, is the 211 body that answers a Hamilton call —
   2-1-1, or 905-682-6611 / 1-800-263-3695, 24/7/365, 150+ languages. HPL directs callers to 211.
   Hamilton is **not** served by 211 Central (Toronto/Durham/Peel/York).

Refresh triggers: the 4,000-vs-1,564 question (a call to `redbook@hpl.ca` or 211 closes it); any change
in HPL's operation of the Red Book.

---

## Live-index leads surfaced by the handback checks (not yet dispositioned; for the critic / build)
Live Red Book records seen in the search index whose organisations are **not in the carried inventory**:
- `node/27911` **Canadian Mental Health Association, Hamilton** · `node/27921` CMHA Hamilton Office ·
  `record/HAM1174` CMHA Hamilton **Primary Health Care Clinic** · `record/HAM0101` CMHA Hamilton Branch,
  **Community Enrichment Services**
- `node/9741` **Connect Mental Health and Addiction Outpatient Programs**
- `node/9151` **Regional Rehabilitation Centre**
- `node/18146` **South Region, Autism Ontario** (Brant, Haldimand, Hamilton, Niagara, Norfolk)
- `node/7436` **Ontario Aboriginal Housing Services**
- `node/26161` Housing Emergency Fund · `node/31911` Recreation Assistance Program ·
  `node/24011` Ontario Works Central Office · `node/14551` Hamilton East Service Canada Centre and
  Passport Services · `node/8441` Contact Hamilton (these five corroborate carried rows)
None of these met the six-test bar here — the record pages are 403 — so they are **leads, not finds**.
