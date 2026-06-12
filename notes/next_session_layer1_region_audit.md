# Next session — Layer 1 geographic STRUCTURE audit

> **✅ DONE / OBSOLETE (2026-06-11). Do not re-run.** This audit was run to conclusion: the multi-axis
> geography model was **affirmed** (data sound as-is); minor wording/structure updates implemented
> (R1–R5, commit `5996ae8`; R6 deferred). Outcome + findings: `notes/region_structure_audit.md`;
> summary in memory `region-structure-audit`. This prompt is kept for history only.

---

*Copy this **entire document** and paste it as your first message in a fresh session — that's the whole
prompt, nothing else needed. It is a focused audit of how Antonio's Layer 1 models **geography /
regions** — a structural question, NOT a content-correctness pass and NOT about adding programs.*

---

## What this session is

Audit the **geographic / region structure** of Layer 1. The question is whether the way we model
geography today (province → local regions / municipalities) is the *best structure*, given a new
understanding of how Ontario is actually administratively divided. **Structure, not content.**

**Read first:** `memory/MEMORY.md` index, then especially [[cmsm-city-program-split]],
[[landscape-onboarding-runbook-plan]], [[model-programs-full-depth]],
[[layer-one-freshness-commitment]], [[v1-population-bounds]], [[chrome-mcp-for-canada-ca]]. In the
repo: `schema.md` (Layer 1 geography tables), `data/geography_crosswalk.csv`, `data/programs.csv`
(`jurisdiction` / `serves_municipalities` / `administering_body`), `data/local_resources.csv`
(`service_system_region`), `landscape_onboarding_runbook.md` (esp. Appendix A — storage / crosswalk),
and the call that triggered this: `notes/user_feedback/2026-06-10_adjacent_LynnA.md`.

## Where the data stands

We model geography as **federal / provincial_on / local_on**, with local programs tagged to municipal
units, resolved via `geography_crosswalk.csv`. Four local areas onboarded to depth: **Hamilton, Peel,
Toronto, Halton.** Current working municipal model: Ontario **two-tier** (region delivers OW / housing
/ childcare / some disability supports; lower-tier city delivers transit / rec) vs **single-tier**
(Toronto, Hamilton do both) — see [[cmsm-city-program-split]].

## The new input (what triggered this)

On a beta call, **Lynn A.** (a former de-facto DTC navigator) described Ontario as divided into **six
Ontario Health administrative regions**, with a federal → provincial → regional funding flow for
health care. Owner's light research, verbatim:

> Ontario's public health care system is managed by **Ontario Health**, which divides the province
> into six administrative health regions. These regional teams plan and manage health-care delivery,
> working alongside Ontario Health Teams to provide coordinated patient care. The regions are:
> Ontario Health **Toronto, Central, East, West, Northeast, Northwest**.

**Reference URLs that surfaced this (NOT definitive — starting points to confirm via your own
research):**
- *Primary* — **Ontario Health regions** (the 6 administrative health regions):
  https://www.ontariohealth.ca/system/regions
- *Secondary* — **Ontario Health atHome** (home care; Lynn referenced it as related, and it's plausibly
  an input to the landscape — understand whether/how it bears on geography):
  https://ontariohealthathome.ca/

**Important framing:** these two resources are simply what *surfaced* as a **potential** conflict with
our current municipal-region model. Treat them as leads to verify, not as the answer. Do additional
research — these URLs **and beyond** (Ontario Health, MCCSS/DSO, Ontario MMAH, etc.) — before
concluding anything about the structure.

## The central question

**Is the geographic structure we have the best one given this new understanding — and if not, how
should we change it?** Concretely: is our single municipal-region layer in tension with the health
regions? Should there be an **intermediate or parallel layer** — Province (Ontario) → [some regional
layer] → local regions (Peel, Halton, …)?

## The analytical trap to investigate (do NOT assume the answer)

Ontario has **several different, non-aligned regionalization schemes**, each tied to a different
service system. The 6 Ontario Health regions govern **health-care delivery** — but most of Layer 1 is
NOT health care. Before recommending any structure, map the administrative geographies that actually
matter to our programs, e.g.:

- **Federal** — national (DTC, CDB, RDSP, CPP-D…).
- **Provincial, Ontario-wide** — ODSP, ADP, OAP, Trillium, DSO eligibility.
- **Developmental services (DSO / MCCSS)** — its own set of regional offices (~9) — a different map.
- **Ontario Health regions (6)** + **Ontario Health atHome** (home care; formerly LHIN / HCCSS, ~14
  areas) — the health-delivery geography Lynn referenced.
- **Municipal service managers (CMSM / DSSAB)** — OW, social housing, childcare; the two-tier vs
  single-tier map we already use.

**The likely finding to test:** a program's relevant geography depends on **which service system
delivers it**, so a single nested hierarchy may not fit. The crosswalk may need to resolve a user's
location into *multiple overlapping* region memberships (their municipal service manager, their DSO
region, their Ontario Health region…). Verify against sources rather than assuming the 6 health
regions are the answer — they may be the right layer only for the *health* slice.

## How to run it (order matters)

1. **Confirm the conceptual model FIRST**, source-grounded (Ontario Health, MCCSS/DSO, Ontario MMAH;
   Canada.ca needs Chrome MCP per [[chrome-mcp-for-canada-ca]]). Produce a clear map of which
   administrative geographies exist and which Layer 1 program families key off each.
2. **Audit current Layer 1 against it** — does `jurisdiction` / `serves_municipalities` / the
   crosswalk represent each program's geography correctly? Where does it break or oversimplify (e.g. a
   health-delivered program tagged municipally that's actually an Ontario Health region's remit)?
3. **Write a findings + recommendation doc FIRST** (e.g. `notes/region_structure_audit.md`): the
   geographies, the conflicts, structure options (single hierarchy vs multi-axis crosswalk), migration
   cost, and a recommendation. **Do NOT edit `schema.md` or data until the owner approves the
   recommended structure.**
4. Only then, if approved, reconcile `schema.md` + `geography_crosswalk.csv` + affected rows in a
   focused change, bumping `last_verified_date`.

## Scope guardrails

- This is **structure**, not content correctness or new programs.
- Other call-surfaced items (SIS / "ADDS" assessment acronyms; the 16–18 transition being more
  seamless than expected; monthly-vs-annual dollar framing) are logged in
  `notes/user_feedback/_themes.md` as **separate** future threads — out of scope here.
- Ontario-only, care receiver ≤ 65 ([[v1-population-bounds]]). **Do not touch the v0.7 prompt.**
- Consider proposing a structured multi-agent pass (one agent per administrative geography, findings
  adversarially checked) — but only with owner opt-in.
