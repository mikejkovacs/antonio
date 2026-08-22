# W1 — session state (resume anchor)

**Purpose: a stopped session resumes from THIS FILE plus `data/`, not from anyone's context.**
W0's finding 3 in miniature — work product left in a stopped session's context is gone, and
the Toronto retro nearly did the same work twice off a stale "what is left" line. So this file
is updated as things land, and **anything it claims is checked against `data/` before being
acted on.**

Last updated: 2026-08-21. **Three owner decisions taken — see below. 81 method items.**

---

## ⚠ THREE OWNER DECISIONS TAKEN THIS SESSION — a resume must not re-litigate these

1. **THE GATE IS TWO RUNS, SPLIT BY AREA (owner, 2026-08-21).** A single control is
   arithmetically impossible: the standing suite attaches six covered areas, so a whole-suite
   wave control must hold all eleven = **1,065,260 tokens, past the 1M window**. Split:
   **gate A = the five new areas + hamilton + simcoe (778,301, 78% of window)**;
   **gate B = toronto + halton + peel + york (523,156, 52%)**. Every scenario runs in exactly
   one gate; nothing is dropped. Estimate **~$20–30 total** against the plan's ~$10–15 for one,
   with a fix re-gate an expected outcome. Reasoning and the rejected options:
   `notes/w1_gate_scope_fork.md`. Derive each gate's `--wave-areas` with
   `scripts/w1_derive_wave_areas.py` — never type it.
2. **`service_system_region` IS NO LONGER SERVED (owner, 2026-08-21).** Removed from
   `build_alpha_context.COMPACT_FIELDS`; still in the store as `audit_region_vs_catchment.py`'s
   input. The budget was the weaker half of the reason — the field **disagrees with the served
   filter on 22 rows**, so serving it is a grounding hazard. Measured recovery: simcoe
   118,436 → **117,527**, hamilton → 113,162, york → 96,285, peel → 85,585. Pure removal, 35
   deletions in the simcoe slice, zero additions.
3. **THE 211 FAMILY IS NOT A DISCOVERY INSTRUMENT (owner, 2026-08-21).** Full record:
   `notes/w1_robots_compliance.md`; memory: `source-compliance-211`. Binds every future wave.

## Where the wave is

| step | state |
|---|---|
| **Step 0 — cross-surface check** | ✅ DONE + committed (`8199bb6`). Four joins in `validate_data.py`, `service_system_role` column, 6 negative probes in `regenerate_artifacts.sh`. Store-only (core + all slices byte-identical). |
| **Local prep** | ✅ DONE. `ssm_city` area shape + `AREA_NAME_ALIASES` (`c57ecc1`) · Ajax short-name exemption + step-0 findings (`2fa1a1c`) · paired-probe harness guard (`0e15398`) · finder/critic/axis briefs (`43fdad1` and before). |
| **South Simcoe home-care gap** | ✅ FIXED (`268670f`) — the one real defect step 0 surfaced. |
| **Phase A — geography** | ✅ **DONE AND IN `data/`** (`4fce1c8`). 37 municipalities, `covered=true`, five slices rendering, coverage prose updated in three places, 11 aliases dropped with reasons, 9 ambiguous tokens dispositioned (6 resolved by declaration, 3 dropped at source) → **ambiguous drops nine → ZERO**. Fixtures 73 → 109. |
| **Phase B — finders** | ⚠ **Ottawa PASS 2 IS DONE AND WAS NOT DRY — a PASS 3 IS REQUIRED and the register must be REBUILT.** Pass 2 added ~124 new names on top of the frozen 396, closed nine of ten named gaps, resolved the FLSA contradiction, and corrected several register entries. The stopping rule is two consecutive dry passes; this was pass 2 and every angle produced. **Durham · Waterloo · London · Niagara: `01_municipal`, `04_provlocal` and `02_211index` done; `03_cmsm` running.** Still to run per area: `05_news` · `06_snowball` · `07_browser` · `08/09/10_axes`. |
| *(pass 1, for the record)* | **Ottawa PASS 1 COMPLETE** — all ten modalities landed (01 municipal · 02 211index · 03 cmsm · 04 provlocal · 05 news · 06 snowball · 07 browser · 08/09/10 axes), Sonnet-5 throughout, models named on every spawn. Register being built. **Durham · Waterloo · London · Niagara: `01_municipal` running on OPUS** (the comparison arm); their other nine modalities not started. |
| **Phase B2 — critics** | ⏳ not started (brief written). Gated on a FROZEN register per area. |
| **Phases C–H, grid, scenarios, gate, ship** | ⏳ not started |

## The gate is a STOP POINT and has not been requested

No paid run has been launched. **W1's gate cannot have a full arm** — compact measured at
**737,120 tokens** today and lands near 1.06M after five areas, past Sonnet's window. The
control is `--context-mode wave` with `--wave-areas` re-derived at run time.

## What Ottawa's pass 1 already changed, and must not be re-found

- **The OC Transpo "closed since April 8" banner is DEAD HTML inside an unrendered comment** —
  settled independently by two modalities, and the Rideau Centre service centre is open. That
  governed the only in-person channel for setting up a discounted transit pass.
- **Para Transpo's eligibility APPLICATION is contracted to Lifemark Health Group**, not handled
  by OC Transpo — a wrong-door the geography pass did not surface.
- **Ottawa's vulnerable-person registry is PAID** ($129.99/yr, MedicAlert Connect Protect via
  Ottawa Police) where Toronto, Peel, York, Barrie and Mississauga all run free ones. The cost
  difference is the whole value of the row.
- **Two EDIT candidates found, not new rows:** `loc_karis` explicitly defers Ottawa until
  onboarding; `loc_cwsds_passport`'s catchment omits Waterloo.
- **`ottawa.cioc.ca` is DEAD** and 211ontario.ca / 211north.ca / cneo-nceo.ca /
  connectingottawa.com are **skins over ONE backend** (identical 8-digit record ids), while
  `champlainhealthline.ca` is a genuinely separate platform with a finer taxonomy.
- **`02_211index` ran out of WebSearch at 200/200** and said so. That modality binds every time.
- **Ottawa's Residential Services Homes (domiciliary hostels) subsidy is not in Layer 1** even
  though Hamilton's equivalent is — a standing grid cell.
- ⚠ **Edgewood Care Centre closes 30 September 2026** — a 100+ resident licensed disability care
  home. Today is 21 August: it has NOT closed. Anything written must read true in both windows.

## ⚠ THREE THINGS THAT MUST HAPPEN BEFORE ANY REGISTER IS TRUSTED

1. **RE-SCORE EVERY REGISTER'S CORROBORATION.** `211ontario.ca` / `211north.ca` /
   `211central.ca` / `cneo-nceo.ca` are **skins over ONE dataset** (identical 8-digit record ids),
   and a detail endpoint is **not portal-scoped** — a Simcoe-only id resolves on Durham's URL.
   Ottawa's register claims "two-index corroboration" on at least two rows (O075, O076) that have
   **one witness published twice**. Corroboration is by BACKEND, not hostname; record-id shape is
   the cheap test (healthline 5–6 digits, 211 skins exactly 8).
2. **VERIFICATION IS EDITING, NOT TRIAGE.** A corroboration pass took 17 single-witness SHIP
   proposals and returned **17 corroborated-WITH-CORRECTION and ZERO clean** — none refuted, none
   right as written. W0's 32–64% "movement" reads as rejection; this says it is mostly
   COMPLETION. **`SHIP-WITH-CORRECTION` must be a first-class verdict**, and the verifier brief's
   "what moved" line is the load-bearing field, not the verdict.
3. **RUN THE SIBLING-ANALOGUE PASS ACROSS THE FINISHED REGISTERS, not just `data/`.** Two
   province-wide gaps are already visible and neither is an area finding: **no Alzheimer/Dementia
   Society row exists anywhere in Ontario**, and `prog_mno_community_support_services_simcoe` is
   carried, correct and **catchment-blind** while MNO runs an Ottawa office.

## Facts a resuming session must not re-derive

1. **The ODSP-ES core encoding is DONE** (`1498e4e`, live in core twice). The W1 block calls it
   deferred; the block is stale.
2. **The manifest lists ONE area-name alias for W1** — `Middlesex` → london. Not "several".
3. **Exact token counts** (not the validator's high-erring estimate), after the south Simcoe fix:
   core 236,197 · simcoe **118,436** · hamilton 113,668 · york 97,047 · peel **86,063**
   (below the 90K warn — that amber is an estimator artifact) · halton 52,923 · toronto 50,926.
   Deepest prefix simcoe 354,633. **Simcoe's 1,564 tokens of real headroom is the wave's
   binding budget constraint**, and Durham shares `loc_dso_central_east` with it.
4. **The home-care router needs a full six-character postal code**, is **suffix-sensitive**, and
   **its table has errors** (two Brock towns misrouted; triangulate, do not accept).
5. **The `"Niagara"` placeholder token** in `NON_MUNICIPALITY_CATCHMENT_TOKENS` must become the
   twelve real municipality names when Niagara flips `covered`. X3 will fire until it does.
6. **`loc_cwsds_passport` already exists and its catchment omits Waterloo** — an EDIT, not a new
   row. Same shape likely elsewhere: check the CATCHMENT of a carried body, not just that we
   carry it.

## Time-critical

### ✅ VOYAGO — SETTLED, and it is the opposite of what Phase A feared

**The contract is EXTENDED to 31 August 2027.** Source: Memorandum **NTC-C 14-2026**, "Commingled
Specialty Services Contract Extension", 16 June 2026, in the Niagara Transit Commission agenda
package (107 pp, pypdf-extracted) — *"the one-year extension … with the current service provider
947465 Ontario Ltd. o/a Voyago for the period of **September 1, 2026, to August 31, 2027** … the
extension will be approved and executed **administratively by the General Manager**."* It sits
under Consent Items for Information, under delegated authority, so **there is no vote to wait
for** and the unpublished minutes do not weaken it. $7,073,078.30 excl. tax.

⭐ **And a SERVICE EXPANSION was hidden in the same procurement memo: Sunday and holiday
specialized service, effective September 2026** ($592,946.78). Nobody was looking for that.

**Row phrasing:** *"runs to 31 August 2027; Sunday and holiday service added from September 2026;
next contract due 1 September 2027."* **Never "expires 31 August 2026."** Refresh trigger
2027-06-01. Phase A's reading is **superseded, not wrong**.

### ⚠⚠ A SECOND ITEM, AND ITS DEADLINE IS 30 AUGUST 2026 — NINE DAYS

**NT+ is re-certifying its ENTIRE specialized-transit user base.** Fort Erie Accessibility
Advisory Committee minutes, 30 June 2026, reported by the Chair — herself a user: riders must
reapply **with a new doctor's letter**, the form grades need as *"never, sometimes or only in
winter"*, and *"if you do not reapply by **August 30, 2026**, you are off the program."*

⚠ **`nrtransit.ca`'s public pages carry NO WARNING OF THIS.** HIGH confidence it is happening;
MEDIUM on the terms, because the minutes themselves say the letter still needs verifying.

**No current user is affected — Niagara is not served yet.** But it is the sharpest possible
worked example of what the local tier is *for*: a deadline that removes a family's transit,
announced in committee minutes and nowhere a family looks. **Row phrasing:** *"notices went out
with a 30 August return date — phone 1-833-678-5463 option 1"*, never *"you are off."*

## Open verification threads, carried not forgotten

- **Newbury's home-care region** (london): the router says Erie St. Clair for N0L 1Z0 — the only
  N0L code that does — while South West's own forms treat "London Middlesex" as one sub-area.
  Contradictory evidence, honestly flagged. One phone call closes it; the Phase A file names it.
- **Waterloo's rural home-care codes**: Linwood (N0B 2A0) and New Dundee (N0B 2E0) return South
  West while their neighbours stay Waterloo Wellington. True boundary or postal-centroid
  artifact — unresolved.
- **Ottawa's French-service legal shape**: the City owes French by its own by-law, provincial
  offices by statute. Do not conflate them downstream.
- **`05_news` (ottawa) stopped with two sub-agents still running.** Its files are on disk and
  partial. Re-check the disk and resume it rather than believing a "nothing returned" report —
  delegated work outlives the agent waiting for it.

## Method findings accumulate in ONE place

`notes/w1_runbook_items.md` — 17 items so far, landing as a single runbook version bump at
close-out. Do not make in-flight runbook edits.

---

## What is IN FLIGHT right now (session-bound — a NEW session cannot resume these)

Roughly 18 agents were running when this was written. **Their output files are on disk and
committed, so nothing is lost if they are abandoned** — but their completion notifications and
their `SendMessage` resume handles belong to THIS session. Several stopped mid-task waiting on
sub-agents and need a nudge to fold results in; a new session would have to re-read their files
instead.

In flight, by area: **ottawa** — pass-3 tail. **durham · waterloo · london · niagara** —
`03_cmsm` landed for all four; `05_news`, `06_snowball`, `07_browser` and the three axis sweeps
are NOT yet launched for any of them. See `notes/w1_pool/00_launch_queue.md`.

**⚠ The wave is THROUGHPUT-BOUND at 20 concurrent agents** — 5 areas × ~10 modalities plus
sub-agents against a ceiling of 20. Worth recording for E2's capacity model: W1's wall-clock is
set by the concurrency limit, not by how much there is to find.

## Golden scenarios — the shapes are fixed; the `must_include`s wait on the rows

Step 7 needs ≥2 per area with the `area` slug set, at least one local must-include, and **at
least one PROACTIVITY CANARY per new area** — a family who does not ask for the local programme
the answer should surface. (The expired full arm used to certify proactivity globally; the
review verdict of 2026-08-21 moves it per-new-area, where the corpus is newest.) Every new or
edited assertion ships in the same commit with a paired probe that must fail, and every
`must_not`'s probe set includes a correct refusal — now enforced by
`test_grounding_assertion_negatives.check_paired_probe_rule` from scenario 72 onward.

Each shape below is chosen to test the thing that area's Phase A found, not a generic query.

| area | scenario | what it actually tests |
|---|---|---|
| ottawa | **local recall** — an Orléans family, adult son, getting him to a day programme | Para Transpo · the Community Pass (ODSP) · the **two-hop** Passport route (DSO Eastern → March of Dimes), which is a fact a family needs stated rather than an implementation detail |
| ottawa | **canary** — a Barrhaven family asks ONLY about the Disability Tax Credit | does the local layer they did not ask for surface at all |
| durham | **local recall** — a Beaverton (Brock) family | the honest-absence test. Brock has **no** recreation subsidy, **no** snow programme, **no** municipal transit — and there IS regional help (DRT On Demand, the Transit Assistance Program). "No programme keyed to disability" and "no help available" are different findings and the second is what the family needs. |
| durham | **canary** — a Whitby family asks about ODSP only | Whitby's snow clearing is FREE and the regional fare subsidy exists; neither was asked for |
| waterloo | **local recall** — an Elmira (Woolwich) family asking about specialized transit | must reach **Kiwanis Transit**, not MobilityPLUS. The sharpest wrong-door test in the wave: applying to the regional service from Elmira is applying to the wrong body. |
| waterloo | **canary** — a Kitchener family asks about respite only | |
| london | **local recall** — a Strathroy-Caradoc family | the `ssm_city` test. Must NOT say they are "part of London"; must route Ontario Works and child-care subsidy to **Middlesex County** and social housing to the **City of London**. |
| london | **canary** — a London city family asks about the Ontario Autism Program only | |
| niagara | **local recall** — a Grimsby family asking about specialized transit | must state that you **cannot travel within Grimsby** on it. Without that sentence the answer books a ride that will not come. ⚠ Also the Voyago-contract tense test — the row must read true on both sides of 2026-08-31. |
| niagara | **canary** — a St. Catharines family asks about the DTC only | |

A Newbury (pop. ~450) scenario is worth adding if the rows support it — the point of the local
tier is reaching exactly those families, and a village of 450 is where a thin sweep shows.

---

## The grid work list, measured

`audit_coverage_symmetry.py` with eleven areas: **126 cells need a disposition** — the five new
areas × ~25 cells each. Every one is a row or a verified absence with a source and a date.

The convention the covered six established: **ONE CSV row per (area, cell)**, with `row_ids`
naming every backing row and the `note` enumerating the per-municipality answers. A
`municipal`-tier cell in a twelve-municipality area is still one row — but its note has to
answer twelve times, because Niagara has three recreation programmes across twelve towns and
four snow programmes that clear four different things.

Five cells are `municipal`-tier (snow · recreation fee subsidy · adapted/inclusive recreation ·
camp subsidy · municipal accessible parking) and four are `either`. Those nine are where the
per-municipality work concentrates: **37 municipalities × 9 = the real size of the grid job**,
against 25 area-level answers.


---

# RESUME ANCHOR — 2026-08-21 (supersedes the anchors above)

## Where W1 actually is

`python3 scripts/w1_convergence_report.py` is the live answer. As of this anchor:

**5 of 5 areas NOT converged.** 986 candidates on the shelves, all `VERIFY-FIRST`, none
dispositioned. Registers: ottawa 451 · durham 173 · waterloo 135 · london 107 · niagara 120.

- **ottawa** — three passes run, none dry (p3 gave 11 candidates, 4 `high`). 67 prose-only
  leads in `ottawa_prose_only_leads.csv` still untriaged.
- **durham / waterloo / london / niagara** — **pass 1 only**. Passes 2 and 3 not run.

## What changed at this anchor

1. `scripts/w1_extract_pool_candidates.py` — mechanical block->register parser, with a
   fixture-based self-test and `--prove` (re-introduces each historical bug, requires rejection).
2. Ottawa's register completed: 409 -> 451 (the append had dropped 42 of 55).
3. The other four registers **bootstrapped** — they had never been consolidated at all.
4. `scripts/w1_convergence_report.py` + `notes/w1_convergence_status.md`.
5. Method items 120 and 121.

## The open decision

The wave is **earlier than previously believed** and the remaining research is large: four areas
need pass 2 + pass 3 + two dry passes, and Ottawa needs at least one more pass. Given
`expansion-research-cost` (71M effective tokens measured for ONE area, research = 74% of spend),
this is a real spend fork and was put to the owner rather than absorbed silently.

**Nothing downstream should start until that is answered** — the critic, verification, the grid,
the scenarios and both gates all sit behind convergence.


---

# ANCHOR — pass 2 complete, 2026-08-21

`python3 scripts/w1_convergence_report.py` · `python3 scripts/w1_extract_pool_candidates.py --prove`

**Registers: ottawa 504 · durham 281 · waterloo 193 · london 175 · niagara 214 = 1,367 rows.**
All `VERIFY-FIRST`, none dispositioned. Extraction is idempotent (keyed on provenance) and eight
fixture-based probes guard the eight defects the tool has had.

**Owner decision in force:** one more pass, then verify; honest per-area convergence labels.
Pass 2 is that pass. **Next is the critic, then verification.**

**Carry into the critic and verification:**
- `notes/w1_pass2_cross_cutting.md` — the guide-dog benefit is a live Layer 1 defect affecting
  ALL six covered areas; two refuted absences and the provider-set rule; the CDN block biased
  against stigmatised-serving bodies; two new zero-cost enumeration instruments.
- `notes/w1_slice_budget_projection.md` — Ottawa breaches BOTH the 120K slice and the 400K
  served-prefix budgets; it fits under ~212 shipped rows.
- `notes/w1_symmetry_worklist.md` — 21 (area × service-system) cells, all unserved; plus
  Hamilton's missing CMSM row.
- `notes/w1_finding_rgi_additional_bedroom.md` — a request-only entitlement in 0 of 508 programs.
- Gate cost is **~$45–54 for two gates**, measured, against the brief's ~$10.
