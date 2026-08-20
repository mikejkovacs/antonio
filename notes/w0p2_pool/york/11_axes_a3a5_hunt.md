# FINDER 11 — HUNT RECORD (axes A3 / A4 / A5)
STATUS: COMPLETE (2026-08-19).

## 0. HEADLINE — how the axes landed

- **A3 (community-support transportation): CLOSED BY ENUMERATION, not by keyword search.** I walked
  `centralhealthline.ca`'s taxonomy to a complete in-region list and worked every in-York record.
- **A4 / A5:** delegated to two declared sub-agents (see §6); I fed both mid-flight leads I turned up
  from the A3 method.
- **⭐ The single most important methodological result of this run is in §4: `211central.ca`'s
  disability-transportation taxonomy node returns ZERO for York while `centralhealthline.ca` returns
  six in-York records. That is critic structural point S2 again, and far larger than the Vaughan
  windrow instance that produced it.**

## 1. TOOLING — what worked, what the next person should copy

**`centralhealthline.ca` returns plain HTML to `curl` with a browser UA. No browser lane needed.**
Three-level walk, all GET:
| level | URL shape |
|---|---|
| categories | `https://www.centralhealthline.ca/listCategories.aspx?id=<catid>&region=YorkRegion` |
| services in a subcategory | `https://www.centralhealthline.ca/listServices.aspx?id=<subcatid>&region=YorkRegion` |
| the record | `https://www.centralhealthline.ca/displayService.aspx?id=<recordid>` |

Records carry named fields — **Eligibility / Target Population · Fees · Application · Area Served ·
Address · Phone · "This information was last completely updated on <date>"** — which is *precisely* the
six-test bar in machine-readable form. **Eligibility and currency come free with the fetch.**

⚠ **A LISTING PAGE RENDERS TWO ALPHABETICAL RUNS UNDER ONE HEADING.** `listServices.aspx?…&region=YorkRegion`
shows a single `<h*>` "…- York Region", then **run 1 = the in-region records (A→Z), then run 1 restarts
at A = run 2, the adjacent/other-region records.** There is no visible separator in the extracted text.
**The run boundary — an alphabetical restart — is the region boundary.** Anyone who reads the list as one
block will report Brampton, Etobicoke and Ottawa bodies as York services. This is a new trap; it is not in
the runbook.

**`211central.ca`** (WordPress `dataportal` plugin over Findhelp/CIOC data) — also plain HTML to `curl`:
- results: `GET https://211central.ca/wp-content/plugins/dataportal/ajax-results.php` with
  `searchTerms · searchLocation=Newmarket, ON · latitude=44.0592 · longitude=-79.4613 · sa=in ·
  sd=0 (0 = any radius) · ss=Best Match · topicPath · exct=1 · lang=en · dpid=0 · p=<page>`
- records: `https://211central.ca/record/<id>/` — fields **Description · Eligibility · Application
  Process · Fees · Topic(s) · Service Area(s) · Last Updated On**
- **`exct=1` is load-bearing.** With `exct=0`, "volunteer transportation" OR-matched to **60+** records
  (every record containing *either* word); with `exct=1` the same phrase behaves. This is the brief's
  "OR-matched keyword enumeration under-recalls invisibly" failure running in the *over*-recall direction,
  and it is just as misleading.

**Image-only artefacts — two of my best facts were invisible to text extraction:**
1. Routes CC's **entire fee schedule** is a PNG (`NEWFEES2026-1920w.png`) embedded in the page. Text
   extraction of `/transportation` yields exactly one dollar figure ("$2 each" for extra stops) and no
   table. I downloaded the PNG and **read it as an image**.
2. CHATS's **base-rate card** is a 1-page PDF from which `pypdf` extracts **zero characters** — an
   image-only PDF. I recovered it with `pypdf`'s `page.images` (one embedded PNG, `Image9.png`) and read
   that as an image.
**Rule for the runbook: a page or PDF that yields no prices is not a page without prices.** Check for an
image before recording "cost not published" — that field is where this layer hides its rate cards.

**PDFs beat pages for eligibility.** Routes CC's *2026 Client Handbook* (19 pp) and CHATS's
*Transportation Fact Sheet (Revised April 2026)* each carried eligibility, fees, limits, referral route
and a date in one artefact — all richer and more current than the HTML pages that link them.

**A stale link in a registry is not a dead program.** The centralhealthline record for CHATS points at
`chats.on.ca/transportation-services/`, which **404s**. The live page is `/community-transportation/`.
I recovered it from the nav links inside the 404 page itself rather than concluding anything.

## 2. EVERY QUERY AND URL I RAN — INCLUDING THE EMPTY ONES

**WebSearch calls: ZERO.** I did not spend a single search on axis A3. Every entity came from registry
taxonomy walks and direct URL probing. (Budget note per the brief: the ~200-call WebSearch ceiling is per
agent-tree and I share it with my sub-agents; leaving the whole allowance to them was deliberate.)
**I did NOT run out of WebSearch budget.**

### routescc.org (10 fetches, all 200)
`/` · `/transportation` · `/book` · `/intake` · `/handbooks` · `/accessibility-vehicle` · `/services` ·
`…/2026+Client+Handbook.pdf` · `…/NEWFEES2026-1920w.png` — **all LOADED-OK**.
⚠ **A CORRECTION TO THE CRITIC'S OWN TOOLING NOTE:** the critic recorded *"https 301s to http on this
domain"*. **It did not reproduce.** `curl -sSL https://www.routescc.org/` returned **200 with
`url_effective` still `https://www.routescc.org/`** — no scheme downgrade, on 10 consecutive fetches.
Either the site fixed its redirect, or the original observation was a client artefact. **Do not warn the
next fetcher off https on this domain.**

### centralhealthline.ca (13 fetches, all 200)
| URL | result |
|---|---|
| `listCategories.aspx?id=10012&region=YorkRegion` | 200 — **63 subcategories enumerated**; four are transport-related (10109, 10320, 10321, 10322) plus 11248 Patient Transfer and 10288 Ambulances |
| `listServices.aspx?id=10109&region=YorkRegion` (**Transportation - Accessible**) | 200 — 27 records, of which **6 in-York** by the run boundary |
| `listServices.aspx?id=10321&region=YorkRegion` (**Transportation - Non-Accessible and Volunteer**) | 200 — 9 records, of which **2 in-York** |
| `listServices.aspx?id=10320&region=YorkRegion` (**Driving Assessments**) | 200 — 4 records; **in-York: DriveLab Woodbridge, Novo Healthnet Vaughan, SE Health Markham** — all private rehab providers, out of scope, **not swept** (noted so the node is not re-walked) |
| `listServices.aspx?id=10322&region=YorkRegion` (**Accessible Parking Permits**) | 200 — **exactly 1 record: "Ontario. Ministry of Transportation - Accessible Parking Permit"**. ⚠ Relevant to the `accessible_parking_municipal` checklist cell and to critic axis A6: **this index knows of no MUNICIPAL accessible-parking program in any of the nine York municipalities** — only the provincial APP. Handed on, not claimed. |
| `displayService.aspx?id=220845` (ADAPT of Ontario) | 200 — **A3-2** |
| `displayService.aspx?id=130408` (CHATS iRIDE Plus) | 200 — **A3-3** |
| `displayService.aspx?id=131930` (Wheelchair Accessible Transit) | 200 — A3-4 |
| `displayService.aspx?id=222502` (York Simcoe Transfer Service) | 200 — A3-6 + the A5 hospice lead |
| `displayService.aspx?id=50702` (GTA Accessible Transportation) | 200 — A3-5 |
| `displayService.aspx?id=50254` (Carefirst Transportation) | 200 — **OUT, seniors-only** |
| `displayService.aspx?id=166523` (Canadian Cancer Society / Wheels of Hope) | 200 — OUT, disease-gated |
| `listServices.aspx?id=10883&region=YorkRegion` (**Community Support Services**) | 200 — 14 records, **5 in-York**: Arthritis Society AREP · CHATS · Elizz by SE Health · Social Services Network · SSN Seniors Program |
| `displayService.aspx?id=131660` (Social Services Network) | 200 — **OUT, seniors-only, and runs no transportation** |
| `displayService.aspx?id=176486` (Arthritis Society Canada — York Region AREP) | 200 — **⭐ bonus find, out of my axes, handed to A2** |

### 211central.ca (via `ajax-results.php` + record pages)
| query | params | result |
|---|---|---|
| `topicPath=TAX1216` (**Transportation for people with disabilities**) | Newmarket anchor, sa=in, sd=40 | **200, ZERO records** — see §4 |
| `topicPath=TAX1221` (**Sport for people with disabilities**) | same | **200, ZERO records** — see §4 |
| `searchTerms=transportation` | exct=0, sd=40 | 200, 20 ids on page 1 (OR-matched, not enumerated) |
| `searchTerms=accessible transportation` | exct=0, sd=40 | 200, **6 unique** — I opened 3: **Daisy A Day Home Care (Barrie L4N)**, **Better Living Health (Toronto)**, **Scarborough Centre for Healthy Communities (Toronto M1H)** — **all OUT-OF-YORK.** Note SCHC's eligibility is a near-perfect analogue of what York lacks: *"People with disabilities and older adults who are not eligible for Wheel Trans"*, `Residency Requirements: Toronto (Scarborough)` |
| `searchTerms=volunteer transportation` | exct=0, sd=40 | 200, **60+ ids — OR-match blowout, discarded**; re-run with `exct=1` |
| exact-phrase probes (`exct=1`, `sd=0`) | — | **Routes Connecting Communities → 1 · ADAPT of Ontario → 1 · CHATS → 11 · iRIDE → 4 · Special Olympics → 3 · Hill House Hospice → 1 · Doane House → 7 · Evergreen Hospice → 9 · Hospice Georgina → 1 · Hospice Vaughan → 1 · Margaret Bahen → 1 · Horses at Heart → 0** |
| `record/69803472/` (ADAPT of Ontario) | — | 200 — cross-index corroboration + *"No public phone number"* |
| `record/69797877/` (Variety Village) | — | 200 — relayed to sub-agent A |
| `record/97170972/` (Special Olympics Ontario) | — | 200 — relayed to sub-agent A |
| `record/72753090/`, `record/69799833/`, `record/97616494/` | — | 200 each — all out-of-York, discarded |

### chats.on.ca
| URL | result |
|---|---|
| `https://chats.on.ca/transportation-services/` | **404** (the path published in the centralhealthline record — stale) |
| `https://chats.on.ca/community-transportation/` | **200** — recovered from the 404 page's own nav |
| `…/uploads/2026/05/Transportation-Fact-Sheet-May-2026-2.pdf` | **200**, 1 p., pypdf → full text, *"(Revised April 2026)"* |
| `…/uploads/2026/05/TR-Base-Rates-Effective-May-1-2026.pdf` | **200** but **pypdf → 0 characters**; recovered the embedded PNG via `page.images` and read it as an image |

### adaptofontario.com
`https://www.adaptofontario.com/` — **200**, 279 KB. Charity/lottery registrations, mandate, van capacity,
"caregiver always travels for free". **Undated throughout** — the registry is carrying its currency.

## 3. BLOCKS AND WORKAROUNDS
- **`chats.on.ca/transportation-services/` 404.** → Parsed the 404 page's nav for the live path. Not a
  dead program; a stale registry field.
- **`TR-Base-Rates…pdf` extracted zero text.** → `pypdf` `page.images` → embedded PNG → read as image.
  **Not** recorded as "rates not published."
- **Routes CC's fee table absent from the page text.** → Located `NEWFEES2026-1920w.png` in the `<img>`
  srcs → read as image.
- **211central OR-match blowout on `exct=0`.** → `exct=1`.
- **No block I could not clear. I hit no 403, no WAF, no JS-only page, and needed neither `r.jina.ai`
  nor the browser lane on this axis.** Wayback CDX was never required, so I have no evidence either way
  on whether the Internet Archive's earlier outage has cleared — **stated so it is not read as a negative.**

## 4. ⭐ VERIFIED ABSENCES AND CROSS-INDEX FINDINGS, EACH WITH ITS METHOD

**(a) `211central.ca` carries NO York-located record under its own disability-transportation node —
while `centralhealthline.ca` carries six.**
*Method:* the `dataportal` taxonomy endpoint, `topicPath=TAX1216` ("Transportation for people with
disabilities"), Newmarket anchor (44.0592,-79.4613), `sa=in`, `sd=40` → **HTTP 200, zero records.**
I ran this myself to confirm finder 02's earlier identical result, so it is two independent runs.
**This is NOT "there is no disability transportation in York."** Records *are* tagged TAX1216 in this
index — Scarborough Centre for Healthy Communities and Daisy A Day both carry the topic — they are simply
**outside the geography**. The zero is a *geography × taxonomy intersection* zero: **211central does not
classify a single York-located transportation service under the disability-transportation topic**, even
though it holds records for Routes CC and ADAPT of Ontario (I confirmed both by exact-phrase search).
**So the node is mis-tagged, not empty.**
**Significance — this is critic structural point S2 at much larger scale.** S2 was raised over ONE missing
record (the Vaughan windrow). Here an entire taxonomy node disagrees between the two indexes for the whole
region. **A finder who drove 211central's taxonomy — the brief's own recommended method — would have
concluded York has no disability transportation layer and closed axis A3 as an absence.** The layer is
real, it has at least three shippable bodies, and it is visible only in the sibling index.
**Runbook rule this earns:** *for York the index pair is `211central.ca` × `centralhealthline.ca`, and a
TAXONOMY-node zero must be cross-checked in the sibling before it is written down — a taxonomy zero is
weaker evidence than a keyword zero, because it can be produced by tagging practice alone.*

**(b) The same defect hits axis A4.** `topicPath=TAX1221` ("Sport for people with disabilities"),
same anchor → **200, zero records.** Given (a), **this must not be read as "York has no adapted sport."**
Relayed to sub-agent A with that warning attached.

**(c) The transportation taxonomy in `centralhealthline.ca` is now COMPLETELY enumerated for York.**
*Method:* all 63 subcategories of "Home Health and Community Supports" listed; the four transport nodes
walked with `region=YorkRegion`; both run-boundaries read. **In-York total: 6 accessible + 2 volunteer
(CHATS appears in both) = 7 distinct services.** Of those, one is already carried (YRT Mobility
On-Request) and six are written up above. **A3 is enumerated, not sampled.**

**(d) No MUNICIPAL accessible-parking program appears in this index for any of the nine York
municipalities** — node 10322 with `region=YorkRegion` returns **exactly one record**, the provincial MTO
Accessible Parking Permit. *Method:* full taxonomy-node walk. ⚠ **Handed to critic axis A6, NOT claimed as
an absence** — municipal parking privileges routinely live only on municipal pages, and the brief's
measured rule is that a registry/fetch-only "not found" is not a verified absence.

**(e) Carefirst's transportation program is seniors-only — settled, with the quote, so it is not
re-litigated.** The critic named it as an open A3 target. *Method:* its own registry record's Eligibility
field, *"Older adults"*, corroborated by its service description. It also fails the postal rule as a
York body (Toronto **M1V**).

## 5. WHAT I DID NOT DO (so a truncated hunt is distinguishable from a converged one)
- **Phoned nothing** (no phone lane). Three residuals are queued to `notes/phone_ledger.md`.
- **Did not probe `gtaaccessible.com` or `wheelchairtransit.com`** — both private businesses, disposition
  OUT; the registry record was enough to record and exclude them.
- **Did not sweep the Driving Assessments node's three in-York private rehab providers** — out of scope.
- **Did not verify ADAPT of Ontario's CRA charity registration is still current.** Its self-published
  number is in the pre-2000 format (`#0900522/11`) and the CRA charity listing is a JS app I chose not to
  drive. Two registries list it as operating and one updated it 2026-07-07; that is the basis for HIGH.
- **Did not open `arthritis.ca`'s own AREP page** — the bonus find is out of my axes and belongs to A2.
- **Did not use Wayback CDX at all** — no claim of mine needed it. **I therefore cannot say whether the
  Internet Archive outage reported earlier today has cleared.**

## 6. SUB-AGENTS — DECLARED

**Attempted: 2. Spawned: 2. Neither was refused. Both were `opus`, both ONE level deep, and both were
instructed in writing that they may not spawn any sub-agents of their own. Neither did.**

| | Sub-agent A | Sub-agent B |
|---|---|---|
| Axis | **A4** — adapted sport / therapeutic recreation charities | **A5** — hospice / palliative / bereavement, under-65 relevance |
| Output file | `notes/w0p2_pool/york/11_sub_a_adaptedsport.md` (366 lines) | `notes/w0p2_pool/york/11_sub_b_hospice.md` (626 lines) |
| Tool calls reported | **~32** (3 WebSearch, 4 WebFetch, ~23 Bash, 2 writes) | not stated in its file (killed mid-write) |
| WebSearch used | **3 of its 30 cap — cap NOT hit** | **1 of its 30 cap at last log — cap NOT hit** |
| Completeness | **COMPLETE** — §1, §2 and §3 all finished, including a tool-call count and a declared not-reached list | ⚠ **PARTIAL** — 9 candidate blocks complete and fully sourced, but **§2 (out-of-scope) and §3 (hunt record) are both marked "in progress"** |

**I read both files back off disk myself** (per the brief's rule not to assume sub-agent output arrives)
and folded them into `11_axes_a3a5_extract.md` as records 13–27 (A4) and 28–36 (A5).

**Mid-flight direction I sent (both delivered and both acted on):**
- **To A:** the `211central.ca` `dataportal` endpoint recipe and the `centralhealthline.ca` three-level
  walk; the measured **TAX1221 = 0** result **with an explicit warning not to read it as an absence**;
  and the Variety Village record id with the M-postal caution. A used the endpoint, re-fetched the
  Variety Village record itself rather than accepting my summary, read the Service Area field directly,
  and **found Beyond Abilities Centre through that endpoint** on an exact-phrase search for
  *"horseback riding"* — a body that surfaced under no other term it tried.
- **To B:** **Hospice Vaughan and Margaret Bahen Hospice — two York hospices that are NOT among the
  critic's four** — which I turned up from the York Simcoe Transfer Service record's About text
  (A3-6), plus the same two endpoint recipes and the exact-phrase record counts I had measured.
  B worked both to the bar (extract records 29 and 34), and Margaret Bahen resolved the Doane House
  relationship: **both are Better Living Health and Community Services bodies**, not independents.

**⚠ What the partial B file means for convergence:** its **candidate evidence is usable** — nine blocks,
each with quoted eligibility prose, dated currency and probed URLs. Its **absence picture is not
closed**: the seniors-only null on A5 is NOT established the way A4's is (A4's is explicit and closed —
see extract #27). **A5 should not be recorded as converged.**

## 7. HOW THE THREE AXES LANDED

| Axis | Verdict | New entities | Notes |
|---|---|---|---|
| **A3** volunteer / community-support transportation | **CLOSED BY ENUMERATION** | **3 shippable** (Routes CC, ADAPT of Ontario, CHATS iRIDEplus) + 3 recorded-and-excluded private operators + 3 out-of-scope with quotes | The critic's F1 gap is closed; its third named target (Carefirst) is settled in the negative with the excluding quote |
| **A4** adapted sport / therapeutic recreation charities | **From ZERO to 9 candidates + 2 verified absences** | 8 shippable-or-near (Horses at Heart, SOO York South / York North / Aurora, Islanders Sledge, Beyond Abilities Centre, RH Budokan, Variety Village) + 1 lead (Newmarket Nighthawks) | The critic's named target (Horses at Heart) confirmed and NOT a CARD duplicate |
| **A5** hospice / palliative / bereavement | **All four assigned bodies read — plus THREE the critic did not name** | 8 shippable (Hospice Georgina, Hospice Vaughan, Doane House, Hill House, Evergreen, **Hope House**, Margaret Bahen, BFOYR) | ⚠ candidates complete, absence picture NOT closed |

**The axis brief's central prediction was borne out.** It said: *"Bereavement and caregiver-support
programs are often age-open and open to non-clients, which is where the shippable rows usually are.
Read the eligibility, not the label."* Every one of the eight A5 bodies is **free**; seven of eight are
**age-open**; and the single best find — Hope House — ships on its **caregiver-support and children's
grief** programs, which name **disability** in their own eligibility prose and are **explicitly open to
people whose family member is not a hospice client**. Only Hill House is adults-only, and that fact
appears **nowhere on its own website** — only in the funder's registry.

## 8. TOOL-CALL COUNT AND WEBSEARCH BUDGET

**My own tool calls: ~40** (≈6 Read, ~22 Bash — most batching several curl fetches and a parse each —
2 Agent spawns, 2 SendMessage, 2 ToolSearch, 2 image Reads, ~6 Write/Edit). Roughly 75 minutes across a
limit interruption.

**⭐ WebSearch: I personally used ZERO.** Axis A3 was closed entirely on registry taxonomy walks and
direct URL probing. Across the whole agent tree the total was **4** (3 by sub-agent A, ≥1 by sub-agent B).

**I did NOT run out of WebSearch budget** — the mandatory line, stated in the negative so a truncated
sweep stays distinguishable from a converged one. The tree used roughly **4 of ~200**.

**What DID truncate this run:** a limit interruption mid-write, and sub-agent B being killed before it
finished §2 and §3. Neither cost any candidate evidence — every file was written incrementally per the
brief's write-early rule, and B's nine candidate blocks all survived on disk. **The write-early rule
worked exactly as advertised, for the second sweep running.**
