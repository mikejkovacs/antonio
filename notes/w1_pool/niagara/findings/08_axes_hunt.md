# 08_axes — HUNT RECORD (Niagara)

**Model: claude-opus-5** (lead). **STATUS: complete for the lead's own six axes; the eighteen-axis
table in `08_axes.md` is the deliverable.** This run RESUMED an interrupted sweep — a usage limit
killed the first lead and its two sub-agents mid-run, leaving `08_axes.md` at 13 KB with only axis 13
written, and `07_browser.md` at a 253-byte stub.

## Sub-agents — DECLARED IN FULL (4 across two waves; ≤2 per lead, one level deep)

**Wave 1 (spawned by the interrupted lead; their files survived on disk and I folded them in):**
| agent | model | file | what came back |
|---|---|---|---|
| **A — identity** | `claude-opus-5` | `08_axes_subA_identity.md` (36 KB) | **Axis 1 (Indigenous) ONLY** — its other five axes (francophone, EarlyON, SEAC, condition associations, institutions) were never reached. Delivered 4 agencies and ~60 enumerated programmes. |
| **B — daily life** | `claude-opus-5` | `08_axes_subB_daily.md` (24 KB) | **Axes 1–2 of its brief (fee-for-service, meals) ONLY** — volunteer transport, adapted rec, hospice, food security never reached. |

⚠ **This is why the brief's early-write rule exists, and it is now measured twice.** Both A and B
died mid-run; **both files were on disk and both were complete for the axes they had reached.** The
lead's own file was also on disk. **Nothing that had been written was lost; everything not yet
written was.**

**Wave 2 (spawned by me, model named explicitly on each spawn, neither permitted to spawn its own):**
| agent | model | file | asked | returned |
|---|---|---|---|---|
| **C — identity part 2** | **`claude-opus-5`** | `08_axes_subC_identity2.md` (**1,150 lines**) | finish A's brief: francophone · EarlyON specialized · SEAC (all four boards + school authority) · condition associations · institutions as provider surfaces | **ALL 5 CLOSED** (2 of them explicitly PARTIAL, naming their remainder). **~132 tool calls, 3 WebSearch. Did NOT run out of search — ran out of CALLS, truncation declared in place. 0 sub-agents.** Counts: HIGH 11 · MEDIUM 4 · LOW/OPEN 6. |
| **D — daily life part 2** | **`claude-opus-5`** | `08_axes_subD_daily2.md` (99 KB, 1,168 lines) | finish B's brief: volunteer transport · adapted rec · hospice under 65 · food security · **+ the `noht-eson.ca` 24-page sweep** | **ALL 5 CLOSED. ~55 tool calls (its own count), 77 tool uses recorded. ZERO WebSearch calls. Did NOT run out of search.** |

**Both wave-2 files were re-read FROM DISK before I folded them in** — per the rule that delegated
work outlives the agent waiting for it and "my sub-agent returned nothing" is re-checked on disk.

## Tool-call count and budget

- **Lead (me), this session: ~48 tool calls**, of which **exactly 2 were WebSearch** (MFRC catchment;
  service dogs) and 1 a WebFetch. Everything else was `curl --compressed`, sitemap/XML enumeration,
  `pypdf`, Wayback CDX, and local greps.
- **Sub-agent D: ~55 calls, 0 WebSearch.** **Sub-agent C: ~132 calls, 3 WebSearch.**
- **Tree total: ~235 tool calls, 5 WebSearch + 1 WebFetch.**
- **"I RAN OUT OF SEARCH": NO.** The ~200-call per-AGENT-TREE ceiling was never approached — the
  tree spent single-digit WebSearch calls in total. **Every axis above was closed by direct URL
  probing, sitemap enumeration and first-party document reads**, which is what the brief asks for.
  A truncated sweep would be visible here; **this one was not truncated by search budget.** It WAS
  truncated in one place by a different limit: **sub-agent C ran out of tool CALLS**, and its
  unfinished legs (O. Reg. 398/93's ~250 designated agencies · "Bonjour Niagara" · Niagara College ·
  Niagara Health · Niagara Parks) **are declared in place rather than absorbed.**

## ⛔ The 211 recall loss — stated per axis, not absorbed

The 211 family (`211ontario.ca`, **`niagara.211centralsouth.ca`**, eMentalHealth) was NOT used, per
the owner decision of 2026-08-21. No 211 host was enumerated and no unprotected endpoint was sought.
⚠ It surfaced unbidden twice — in my CASTLE WebSearch and in the MFRC WebSearch, where
`niagara.211centralsouth.ca` records appeared in the result list. **I did not follow either.**

**Where it costs most, ranked:**
1. **Axis 14 (DTC/RDSP help)** — worst hit. A body that helps with a DTC form almost never says so in
   its name, classification or tag; the hook is in eligibility prose, which is exactly the
   **37%-of-records** band the index reached and a taxonomy sweep does not. My NCIL find came from a
   *provider-own-site* read, not from discovery — meaning **I found the one I already knew about.**
2. **Axis 16 (service dogs)** — discovery-by-need would have been the natural instrument for
   "who helps a family get a service dog."
3. **Axis 11 (sexuality)** — *structurally* under-recalled by indexes anyway (the stigmatised-class
   rule), so the marginal loss is smaller than it looks; the own-site leg was always the real leg.
4. **Axis 12 (justice)** — DDJCM was found on a provider's own site. An index would likely have
   carried it too, so this is a genuine but modest loss.
- **The partial replacement worked.** `noht-eson.ca` (sub-agent D, all 24 category pages + a 53-body
  partner list) and the **`hnhbhealthline.ca` disability taxonomy** carried real weight — D's best
  find is that node **`listCategories.aspx?id=10014` is a top-level "People with Disabilities"
  category with 20 child nodes**, uncapped and free, **of which 19 remain unswept × 2 region values.**
  **That is the single best hand-off out of this area.**

## ⚠ Traps measured or confirmed on the axes leg (see `07_browser_hunt.md` for the browser ones)

1. ⭐⭐ **THE NAV-ONLY PARTIAL RENDER, CAUGHT LIVE ON BETHESDA.** Two justice pages return **200 with
   185,593 and 232,465 bytes** — perfect nav, contact block, footer, **and no article at all.** Any
   byte-floor check passes; there is no block string. **Squarespace's own `?format=json-pretty`
   settles it: `mainContent` = `<div class="sqs-layout … empty" …></div>`.**
2. ⚠⚠ **AND ITS INVERSE, which I walked into and caught before writing it.** I then tested three
   *other* adult pages the same way, got `mainContent` length 0 on all three, and was one step from
   asserting "every Bethesda adult service page is empty." **False.** **Squarespace 7.1 stores real
   content in page SECTIONS, not `mainContent`** — those three pages render 3,763 / 1,896 / 2,696
   chars of genuine service prose from the HTML. **An empty `mainContent` on 7.1 proves nothing.**
3. ⚠ **A 000 ON A GUESSED DOMAIN IS A FAILED GUESS, NOT AN ABSENCE.** Six of my provider-set domain
   guesses returned curl exit 000 (`clniagara.ca`, `communitylivingstcatharines.ca`,
   `communitylivingportcolborne.ca`, `pathstone.ca`, `victimservicesniagara.ca`,
   `niagaracommunitylegalclinic.ca`). Per the brief the next step is a **registry**
   (`dsontario.ca/funded-services` by county), not another domain probe. **I did not run it, so the
   axis-11 absence is explicitly NOT claimed at the full bar.**
4. ⭐ **THE "QUOTE BOTH SIDES" RULE REFUTED MY OWN CORRECTION BEFORE I WROTE IT.** I was about to file
   "Bethesda is carried as a Hamilton body and it is Niagara-HQ'd." **The structured fields already
   say `Hamilton|Niagara|Brant|Haldimand|Norfolk`, geography "Niagara/Hamilton region", notes
   "Niagara-HQ'd."** The catchment is correct; only the prose summary reads Hamilton-first. **The
   real defect was SCOPE (the entire adult stream missing), not catchment.** One `grep` turned a
   would-be false correction into a true and more useful finding.
5. ⚠ **A CATCHMENT HIT IS NOT ALWAYS A CLIENT CATCHMENT.** Autism Dog Services names Niagara — in its
   **puppy-raiser volunteer** catchment. The client catchment is not on that page. Recorded as a
   lead, not shipped.
6. ⚠ **A "SENIORS" TITLE CAN BE IN SCOPE AND A DISABILITY TITLE CAN BE OUT.** Sub-agent A's Ska-Be
   (*"Seniors **&** Those with a Disability"*, eligibility a disjunction) is IN; the axis rule points
   both ways and the eligibility prose is the filter, never the title.
7. ⭐⭐ **NEW, AND IT COST A SUB-AGENT REAL TIME — in `zsh`, `path` is TIED TO `PATH`.** Sub-agent C
   used `path` as a loop variable and **destroyed its own `PATH` mid-run**, producing
   `command not found: python3`. **That reads as a broken environment, not as a bug in your own
   script**, which is what makes it expensive. Never use `path` (or `PATH`) as a shell variable name
   in zsh. **Export this one to the shared list — it is environment-wide, not site-specific.**
8. ⭐ **THE BROWSER WAS DECISIVE EXACTLY ONCE, AND IT WAS NOT FOR ME.** `brocku.ca`'s Cloudflare
   defeated **four** of sub-agent D's clients — `curl`, `r.jina.ai`, `wp-json` and WebFetch — and
   **cleared with a real browser** for sub-agent C, yielding the Brock Niagara Penguins ParaSport
   club. ⚠ **Read against my own tab-cap block (`07_browser_hunt.md`): the browser is not
   interchangeable with a varied client. Where a WAF fingerprints the client it is the only
   answer**, and this sweep has now measured both directions — a case where only the browser worked,
   and a case (Drupal XSL sitemaps) where only the shell client worked.
9. ⛔ **A REFERRAL NOTICE IS NOT A SERVICE CLAIM** — sub-agent A caught NRNC *pointing at* CASON under
   its justice heading, the non-French form of the francophone axis's stated trap. I hit the same
   shape on Lincoln's fire page (*"Visit the Canadian Hearing Service's website"*).

## Sources run that returned nothing useful (recorded so nobody re-walks them)
- `niagarafalls.civicweb.net/Portal/Search.aspx?q=…` → **302**, not a search endpoint.
  `/api/documents?q=` → 404. `/filepro/search/?q=` → 404. `/filepro/documents/?q=accessibility`
  returns the same 80 KB as the unfiltered call — **the `q` parameter is ignored**; CivicWeb's
  document search is not a GET.
- `bethesdaservices.com` `/en/adult/group-based-services` → renders **Lorem ipsum placeholder text**
  under a live nav item. A live page with unwritten content; the DSO registration block on it is
  real and was kept.
- Bethesda's **announcement bar** carries a stale *"BETHESDA INCLEMENT WEATHER UPDATE… January 26,
  2026: Niagara Family Centre is closed today"* in `websiteSettings` — **it does NOT render** (not in
  the visible text, not in the comments). **Third stale banner found this sweep; all three disabled.**
- `pub-{niagarafalls,pelham,wainfleet}.escribemeetings.com` → curl exit 000 on all three. Not a
  finding about the municipalities — a finding about guessing the vendor (see `07_browser.md` Item 4).

## What I could not settle, named
- **`O. Reg. 398/93`** — the ~250 designated FLSA agencies. e-Laws serves a **React shell (200,
  54,247 B, ELEVEN extractable characters)**; `canlii.org` 403s; `r.jina.ai` 403s. **Sub-agent C
  proved the browser route works and ran out of calls before spending it — one call finishes it.
  This is the single largest unfinished item on the axes leg.**
- **"Bonjour Niagara"** — a 35+ agency Niagara francophone roster, named but not resolved.
  **The biggest single 211-replacement available in this area.**
- **Spina bifida (`sbhao.on.ca` DNS failure) and cerebral palsy (OFCP 404)** — left **OPEN, and
  deliberately NOT written as absences.** ALS, arthritis and diabetes associations **NOT SWEPT.**
- **Niagara College · Niagara Health · Niagara Parks · Brock Student Accessibility** — NOT SWEPT;
  all `robots.txt`-open and **`niagarahealth.on.ca` declares a sitemap (one-call enumeration).**
- **Axis 11's provider-set absence** — the registry leg was not run (item 3 above).
- **Axis 16's client catchment** for Autism Dog Services; and Lions Foundation / National Service
  Dogs were never read first-party.
- **Axis 17's disability hook and contact** for the SWO MFRC, and the scope of the 1 MFRC-shaped row
  already in `data/`.
- **Whether Bethesda's justice handbook and DDJCM manual exist as documents anywhere** — the pages
  are titled and empty.
