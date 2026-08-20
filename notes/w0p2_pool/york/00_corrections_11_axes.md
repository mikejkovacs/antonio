# York — CORRECTIONS proposed by FINDER 11 (axes A3 / A4 / A5)
House rule: every claim diffed against the row as it stands in `data/`, carried field quoted
beside the claim, or marked UNVERIFIED-AGAINST-ROW. I did not edit anything under `data/`.
STATUS: COMPLETE (2026-08-19).

---

## PART A — CORRECTIONS AGAINST `data/` (diffed, carried field quoted)

### A-1. `prog_york_mobility_on_request` — the carried fare figures are STALE as of July 1, 2026
**What the row carries today** (`data/programs.csv`, `last_verified_date` **2026-06-15**,
`confidence` **high**), field `typical_annual_value_notes`, quoted verbatim:
> *"Fare is the same as a regular YRT trip (**$4.12 PRESTO / $4.50 cash** adult, as of 2026; **YRT fares
> increase July 1, 2026**). No separate registration fee. There is no standalone fare page for paratransit
> — the fare lives on the general YRT fare chart."*

**The claim:** the row names the increase but still publishes the **pre-increase** numbers, and the
increase took effect **seven weeks ago** (today is 2026-08-19). The post-increase figures are
**PRESTO $4.24 · cash/credit/debit $4.65** (a 3% increase effective 2026-07-01).
**Status: ALREADY ESTABLISHED — this is NOT a new finding.** The fresh critic sourced these exact
figures in **C-CRIT-7** (`yrt.ca/en/news/yrt-fare-changes-coming-july-1-2026.aspx` +
`york.ca/newsroom/news/yrt-fare-changes-coming-july-1-2026`) and the corrections file's C1c already
tells the build to apply them. **I am not re-opening it — I am recording that it is still unapplied and
that it lands on MY axis's carried row**, so the row build does not treat C-CRIT-7 as a fares-page-only
edit. Also per C-CRIT-7: the row does not carry a fare URL, but if one is added it must be
`/en/fares-and-passes/fare-chart.aspx` — `yrt.ca/en/fares/fare-prices.aspx` is 404.
**Severity: medium** (a wrong price, not a wrong program). **Action: apply C-CRIT-7 to this row too.**

### A-2. `prog_york_mobility_on_request` — ENRICHMENT, not a defect: the row is correct and incomplete in a way that costs a family
**What the row carries today**, `diagnosis_gate_notes`, quoted verbatim:
> *"No diagnosis gate and no income test. Eligibility is functional — decided case by case on whether a
> disability prevents you from using conventional YRT transit for some or all of a trip… Three
> eligibility categories: unconditional, conditional, temporary."*

**Nothing here is wrong.** The gap is that **the row is the only thing Antonio carries for York
transportation**, so a family whose functional assessment comes back as *ineligible* — or who is
**conditional** and therefore unserved for some trips — falls off the end of our knowledge. That family's
actual next step is the community-support layer this finder just enumerated, and **two of those bodies
name that exact situation in their own eligibility prose**:
- CHATS iRIDEplus: *"persons over the age of 18 with a physical or cognitive condition who find it
  physically/financially difficult to use taxis, **or are ineligible for municipal accessible transit**"*,
  and *"Service priority is given to individuals who are **not eligible for municipal transportation
  services**"*.
- Routes CC: *"residents of York Region who **cannot, because of their financial, physical or mental
  challenges, travel by conventional transit or taxi**"*.
**Action:** ship A3-1/A3-2/A3-3 as rows; consider a `program_interactions` edge from
`prog_york_mobility_on_request` (denied / conditional) → the community-transportation rows.
**⚠ One thing a row MUST carry if CHATS ships:** *"CHATS is unable to provide wheelchair-accessible
transportation to residents of York Region"* — recommending CHATS to a York wheelchair user is a wrong
answer, and the organisation's name and its 18+ disability eligibility both invite exactly that error.
**Severity: medium-high** (a correct row producing a dead end). **Not a correction to the row's facts.**

### A-3. UNVERIFIED-AGAINST-ROW — nothing else in my three axes touches a carried row
`data/` contains **no** row for CHATS, Routes Connecting Communities, ADAPT of Ontario, the Arthritis
Society, or any York hospice (`grep -ril` over the whole of `data/` returns only an unrelated
`geography_crosswalk.csv` hit on the place-name "Chatsworth"). Every other finding in this file family is
a **new entity**, so there is no carried field to diff it against. Stated explicitly rather than left silent.

## PART B — CORRECTIONS TO POOL FILES (not to `data/`)

### B-1 ⭐ `09_critic.md` §2 F1 — the Routes CC age claim is understated, and the correct version is stronger
**The critic wrote:** *"a functional-limitation gate with **no age restriction stated**"* and
*"**Ages:** none published (NOT seniors-gated on its own prose)."*
**Sourced from the org's own 2026 Client Handbook (p.4, "Eligibility *Updated 2026"), which the critic did
not have:** eligibility is a **four-limb OR gate**, and age is only one limb:
> *"Must be at least one of the following: o **55+ years old** · o Living in a group home, domiciliary or
> housing with support · o **Living with a physical disability or mental health condition** · o Income at
> or below the most recent Low-Income Measure (LIM) for your family size…"*
**Why the difference matters:** "no age restriction stated" is an *absence of evidence* and a verifier
could reasonably discount it. The handbook gives *positive evidence*: an under-65 person with a physical
disability or a mental health condition **qualifies on a named limb that carries no age floor at all**.
The critic's reading is right; **the evidence is much better than the critic knew**. Not a defect — an upgrade.

### B-2 `09_critic.md` §2 F1 and §5 — the `https`→`http` 301 warning on `routescc.org` DID NOT REPRODUCE
**The critic wrote:** *"`http://www.routescc.org/` — LOADED-OK (**https 301s to http**; note for the
fetcher)"*, and again in §5 *"Failed/redirect fetches: … routescc.org https → 301 http."*
**What I measured (2026-08-19, `curl -sSL` + browser UA, 10 consecutive fetches):** every request to
`https://www.routescc.org/…` returned **HTTP 200 with `url_effective` still on `https`**. No scheme
downgrade on the root or on any of six child paths.
**Action: strike the warning.** It would push the next fetcher onto plain `http` unnecessarily — and the
brief's own `r.jina.ai` rule depends on the inner scheme staying `https`, so a wrong "use http here" note
is actively harmful. (I cannot say whether the critic mis-observed or the site has since been fixed;
either way the current behaviour is clean https.)

### B-3 `02_211index` — its TAX1216 zero is CORRECT but must never be read as an absence
Finder 02's query log records *"TAX1216:Transportation for people with disabilities → **0 records**"*.
**I re-ran it and confirm the zero.** But `centralhealthline.ca`'s equivalent node returns **six in-York
records**, and 211central itself **holds** records for Routes CC and ADAPT of Ontario — they are simply
not tagged to that topic. **The zero measures 211central's tagging practice, not York's service layer.**
Full method and the runbook rule in `11_axes_a3a5_hunt.md` §4(a). The same caveat applies to
**TAX1221 "Sport for people with disabilities" → 0**, which bears directly on axis A4.
**No correction to finder 02's number — a correction to what may be concluded from it.**

### B-4 ⭐ A NEW TRAP for the runbook: `centralhealthline.ca` listing pages render TWO alphabetical runs under ONE heading
`listServices.aspx?id=<id>&region=YorkRegion` shows a single heading ("… - York Region"), then the
in-region records A→Z, then **restarts at A** with the adjacent/other-region records. **There is no
separator in the extracted text.** A finder who reads the page as one list will report Brampton,
Etobicoke, Barrie and Ottawa bodies as York services — on node 10109 that would have turned **6** in-York
records into **27**. **The alphabetical restart IS the region boundary.** Not in the runbook; should be.

### B-5 ⚠ `yorkinfo.ca` record URLs are DEAD — which touches one of the fresh critic's own citations
Sub-agent A established (method: domain probe both schemes) that `yorkinfo.ca` returns 200 at the root
but **its record layer is gone** — `yorkinfo.ca/record/NKT1039` **404s on both http and https**, and the
surviving site is a thin rebuilt community page with no record IDs.
**Where this lands:** the fresh critic's **C-CRIT-9** cites *"yorkinfo.ca record NKT0968"* as evidence
that older directories still list the Blue Hills name. **That URL is almost certainly dead too.**
⚠ **The FACT C-CRIT-9 asserts is not affected** — the Blue Hills → York Hills rename is independently
established by the `bluehillscentre.ca` → `yorkhills.ca` 301, which the critic also verified. **Only the
yorkinfo citation needs dropping or replacing.**
Per the brief's relaunch rule this is recorded as *"the record URLs moved or were retired"*, **NOT**
*"the index ended"* — sub-agent A could not find where they went.
**Also a HANDOFF:** if any stored Layer 1 URL anywhere points at `yorkinfo.ca/record/...`, it is dead.
I did not grep `data/` for this — **UNVERIFIED-AGAINST-ROW**, flagged for URL freshness.

### B-6 Domain guesses that must NOT be stored (measured, both axes)
- **Evergreen Hospice:** `evergreenhospice.ca` **times out**; `evergreenhospice.com` is a **parked
  lander**. The real domain is **`evgcares.org`**. Neither guess is the organisation.
- **Doane House Hospice:** the real domain is **`doanehospice.org`**. `doanehousehospice.ca`,
  `doanehousehospice.com`, `doanehouse.com`, `doanehouse.ca` are **all DNS NXDOMAIN**;
  `doanehospice.com` **403s to curl AND to r.jina.ai**.
- Also NXDOMAIN: `hillhousehospice.ca` · `hospicegeorgina.ca` · `margaretbahenhospice.ca/.com` ·
  `hopehousehospice.ca` · `newmarketnighthawks.ca/.com` · `nighthawksspecialhockey.ca`.
- `hopehouse.ca` returns **200 but is an UNRELATED site** — the sharpest trap in this set, because it
  resolves and looks plausible. Hope House Community Hospice is **`hopehousehospice.com`**.
- `betterlivinghealth.ca` (Margaret Bahen's operator) — 200 but **redirects to `/password`**: gated.

### B-7 Two status codes that LOOK like blocks and are not (measured on this run)
- **`parasportontario.ca` returns HTTP 406 on every path while serving the full body** (326 KB on the
  club directory). Sub-agent A's words: *"the most dangerous status code I hit today."* **Parse the
  body; ignore the status.** Anyone reading status codes only would record the province's parasport
  club registry as dead.
- **`211central.ca` record pages 403 to a bare `curl` and load fine with a browser `User-Agent`.**
  A UA gate, **not** a robots block — `r.jina.ai` is not needed.
Neither is in the runbook. Both belong there alongside the eSCRIBE and york.ca `?search=` items.
