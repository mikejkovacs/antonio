# Layer 1 geographic-structure audit

**Date:** 2026-06-11
**Trigger:** Beta call with Lynn A. (2026-06-10) describing Ontario as "six Ontario Health
administrative regions" with a federal → provincial → regional health-funding flow. The question:
**is the way Layer 1 models geography the best structure given this, and if not, how should it change?**
**Scope:** structure only — *not* content correctness, *not* adding programs. Ontario-only, Care
Receiver ≤ 65, physical or developmental disability ([[v1-population-bounds]]).
**Method:** source-grounded multi-agent pass — one agent per administrative geography, each finding
adversarially verified against authoritative `.ca` sources (run `wf_0254e99f-81a`, 14 agents).
**Status:** ✅ **DONE (2026-06-11).** Recommendation accepted; **R1–R5 wording/structure updates
implemented** (commit `5996ae8`, incl. `administering_tier`), **R6 deferred**. The underlying **data
was sound as-is** — no data-value corrections were needed.

---

## TL;DR

1. **The multi-axis crosswalk is the right structure, and we already have it.** The going-in worry —
   that we run a *single* municipal-region layer in tension with health regions — is not what the data
   shows. `geography_crosswalk.csv` already resolves each municipality into **five non-coincident
   service geographies in parallel** (`cmsm`, `dso_region`, `oh_athome_region`, `ctc_name`,
   `school_boards`), and all five reach the runtime (`build_alpha_context.py` surfaces them in compact
   mode). Ontario genuinely has ~7 different, non-aligned regionalization schemes; a single nested
   hierarchy *cannot* represent it. Our model already embodies the correct answer. **Affirm it; don't
   rebuild it.**

2. **The six Ontario Health regions should NOT become an axis.** Verified: they are a health-system
   **planning / funding / governance** layer (province → Ontario Health → 6 regional offices →
   Ontario Health Teams / hospitals / providers). They take no individual applications and gate no
   benefit. **No Layer 1 program for our population keys off them.** Lynn accurately described the
   *funding flow* but conflated a planning layer with an eligibility layer. Adding a 7th column would
   add maintenance surface with zero routing value.

3. **`oh_athome_region` is NOT stale — this corrects our going-in hypothesis.** The legacy-LHIN branch
   names (HNHB, Mississauga Halton, Central West, Toronto Central, Central East) are still the
   **operative** home-care intake branches in 2026. The 14 Home and Community Care Support Services
   consolidated into one Crown agency (Ontario Health atHome) on **2024-06-28**, but the *geography did
   not collapse* — a family is still routed by postal code into one of 14 named branches. Fix is
   **wording, not data**.

4. **One genuine structural gap: the region-vs-city administering *tier* for `local_on` programs is
   unstructured.** Whether a local program is delivered region-wide (Peel TransHelp → all of Peel) or
   city-only (Mississauga ActiveAssist → Mississauga) is recoverable only by parsing
   `serves_municipalities` cardinality + `administering_body` prose. Peel and Halton *invert* which
   services sit at which tier. Recommend a structured `administering_tier` enum on `local_on` program
   rows. This is the only change that materially improves routing — and it's a **program-table field,
   not a crosswalk axis**.

---

## The administrative geographies that actually exist (verified)

Ontario layers several **non-aligned** regionalization schemes, each tied to a different service
system. They are deliberately non-coincident — a single family overlaps ~5–7 of them at once.

| # | Geography | Units | Governs | Current? | In our model |
|---|---|---|---|---|---|
| 1 | **Federal** | 1 (national) | DTC, CDB, RDSP, CPP-D, CCC, CDCP… | Current (CDB added 2025, additive) | `jurisdiction=federal` enum |
| 2 | **Provincial, Ontario-wide** | 1 (province) | ODSP, ADP, ODB, OHIP+, Trillium, OAP, Passport, SSAH, ACSD… | Current (AccessOAP centralized 2023) | `jurisdiction=provincial_on`, empty `serves_municipalities` |
| 3 | **DSO regions** | 9 | Adult-DD eligibility front door (SIPDDA) → Passport, residential, APSW | Current (since 2011; unaffected by LHIN dissolution) | `dso_region` column |
| 4 | **Ontario Health regions** | 6 | Health-system planning / funding / OHT coordination | Current (borders re-aligned 2023-04-01) | **Absent — correctly** |
| 5 | **Ontario Health atHome (home care)** | 14 branches | Home-care + respite intake (care-coordinator assessment) | Current (1 agency since 2024-06-28; **14-branch geography intact**) | `oh_athome_region` column |
| 6 | **Municipal Service-System Managers** (CMSM/DSSAB) | 47 (37 + 10) | OW, social housing/RGI, childcare subsidy; region-delivered local programs | Current (rebranded "SSM" late 2023, child-care-scoped) | `cmsm` column |
| 7 | **Children's Treatment Centres** | 21 (in 5 MCCSS regions) | Pediatric rehab/dev provider; referral routing | Current (SmartStart Hubs front access) | `ctc_name` column (+ `local_resources`) |
| 8 | **School boards** | 72 (31 Eng-pub / 29 Eng-Cath / 4 Fr-pub / 8 Fr-Cath) | K-12 special ed delivery (IPRC, IEP) | Current | `school_boards` column |

**The load-bearing insight:** geographies #4, #5, and #3 all spawn similar-looking names ("Central",
"East", "Toronto", "Central West", "Hamilton Niagara"…) but are **different partitions of the
province**. The 6 OH regions are *not* the 14 atHome areas are *not* the 9 DSO regions. A maintainer
must never cross-wire them by label.

---

## Which geographies actually *bind* — the three-tier frame

The right question is not "what regions exist" but "**does which unit you live in change the answer
Antonio gives?**" Three distinct kinds of binding, plus a non-binding layer:

**Tier A — Eligibility / amount geography** (changes *whether you qualify* or *how much*):
**effectively none in scope.** Every federal and provincial program in Layer 1 sets eligibility and
dollar amounts uniformly. The lone exception surfaced by adversarial verification — ODSP's **Remote
Communities Allowance** (a graduated top-up north of the 50th parallel without year-round road
access) — is a real amount-binding geography but sits hundreds of km north of the entire launch
footprint and plausible V1 geography. **Out of scope; do not model.**

**Tier B — Application-routing geography** (changes *which office / waitlist / front door*, not the
answer):
- `cmsm` — where you apply for OW, social housing/RGI, childcare subsidy (OW Directive 2.1: "made in
  the geographic area where the applicant ordinarily resides").
- `dso_region` — which DSO office confirms adult-DD eligibility and which local Passport agency you're
  connected to (distinct per-region intake lines; **DD subset of the population only**).
- `oh_athome_region` — which home-care branch/care-coordinator handles Family-Managed Home Care and
  Enhanced Respite intake (postal-code routing into 14 branches).

**Tier C — Provider geography** (changes *which local provider/institution*, not eligibility):
- `ctc_name` — which Children's Treatment Centre a referral routes to (provider, lives in
  `local_resources`).
- `school_boards` — which board delivers IEP/special-ed. Resolved by **enrolment choice** among four
  parallel boards, not geographic assignment. IEP itself is province-uniform (Reg 181/98) — the board
  is *delivery*, not a gate.

**Tier D — Planning geography** (invisible to applicants, binds nothing): the **6 Ontario Health
regions**. Correctly absent from the model.

> This frame is the real answer to the central question. Our crosswalk already separates Tiers B and C
> cleanly (routing axes vs provider axes). The audit's job was to confirm nothing in Tier A is being
> missed, and that the triggering input (6 OH regions) is Tier D, not a missing Tier A/B axis. Both
> confirmed.

---

## Per-geography findings (source-grounded + adversarially verified)

### 1. Federal — FINE, no change
National; no sub-national geography changes eligibility/routing for an Ontario resident. Verified
near-exceptions all collapse: CDCP's provincial *fee grid* is a back-office payment detail invisible
to applicants; Canada Student Grants (disability/services) are federal money delivered **through
OSAP** for Ontario applicants — a province-level delivery fact already covered by `provincial_on`
uniformity, not a sub-provincial geography. **`jurisdiction=federal` with no crosswalk axis is
correct.** (confidence: high)

### 2. Provincial, Ontario-wide — FINE, one phrasing precision
No provincial program regionalizes eligibility or amount for the bounded population. Non-binding
*administrative* sub-axes exist but govern only logistics: **MCCSS 5 regional offices** (East / West /
North / Central / Toronto) route SSAH & ACSD applications; **OAP 9 service areas** hold local
waitlists; Passport runs through DSO-region agencies (already modeled). Verifier correction: the claim
"NONE keyed to sub-provincial geography" is technically overstated because of the Remote Communities
Allowance (Tier A above) — but that is out of scope, so `provincial_on` + empty `serves_municipalities`
stays correct. (confidence: high)

### 3. DSO regions (9) — FINE, correctly modeled, NOT stale
Central East, Central West, Eastern, Hamilton-Niagara, North East, Northern, South East, South West,
Toronto. Binds application routing for the adult-DD cluster (DSO eligibility, Passport, residential
supports, APSW) — distinct per-region front-door offices and intake lines — but the program set and
entitlement (Passport ~$5,500 baseline / ~$44,275 ceiling, SIPDDA criteria) are MCCSS-set and
province-uniform. Applies only to the **DD subset** of the population (a physically-disabled CR with
no DD doesn't route through DSO at all). Established 2011; **unaffected by the LHIN dissolution**
(different ministry/statute). The dedicated `dso_region` column is the right treatment. (confidence:
high)

### 4. Ontario Health 6 regions — DO NOT ADD (the triggering input, resolved)
Confirmed verbatim at `ontariohealth.ca/system/regions`: North East, North West, East, Central,
Toronto, West (matches Lynn's reported set). Described as "health care planners and financial experts"
— system planning, funding allocation, performance monitoring, OHT integration. **No individual
intake, no benefit eligibility.** They are a strict **upstream rollup above** the 14 atHome home-care
areas. No Layer 1 program for the population keys off them. Borders re-aligned 2023-04-01 to follow
the City of Toronto boundary. **Recommendation: keep only as a background documentation note** (so the
6-vs-14-vs-9 distinction is explicit and a future maintainer doesn't cross-wire the lexically-similar
labels); **do not add a 7th crosswalk column.** (confidence: high)

### 5. Ontario Health atHome / home care (14 branches) — KEEP DATA, FIX WORDING
**This corrects our going-in "staleness" hypothesis.** Restructuring trace: 14 CCACs → 14 LHINs → 14
HCCSS (2021) → **one Crown agency, Ontario Health atHome, 2024-06-28** (Convenient Care at Home Act).
The legal entity consolidated; the **geography did not** — `ontariohealthathome.ca/find-my-local-office`
still lists all 14 legacy-LHIN-named branches with live postal-code routing in 2026, and one province
line (1-833-515-1234) auto-routes to the nearest branch. So `oh_athome_region`'s legacy-LHIN values are
the **current operative branch names**, not stale data. Keys exactly two Layer 1 programs: **Enhanced
Respite** (verifier correction: a *joint* atHome + MCCSS assessment, scoped to medically-fragile /
technology-dependent children < 18 — so this binding is real but **narrow**) and **Family-Managed Home
Care**. The real-world Toronto 4-way split and Peel split (Mississauga → Mississauga Halton;
Brampton/Caledon → Central West) are correctly represented. **Recommendation: keep the column and its
values; tighten the crosswalk `notes` from "still on legacy LHIN boundaries / Ontario Health atHome
HNHB" (which reads as stale and as 14 separate orgs) to "one agency, 14 branches; branch name is the
routing key; family calls one number and is auto-routed." Bump `last_verified_date`.** (confidence:
high)

### 6. Municipal Service-System Managers (47 = 37 CMSM + 10 DSSAB) — ONE REAL GAP
The `cmsm` axis is correctly modeled (dual "Consolidated Municipal Service Manager / Service System
Manager" naming aligns with the late-2023 child-care-scoped "SSM" rebrand; single-tier vs two-tier
captured). Binds routing for OW, social housing/RGI, childcare subsidy, and region-delivered local
programs.

**The gap:** the **region-vs-city administering tier** for `local_on` programs lives only in free-text
`administering_body` + `serves_municipalities` cardinality. A routing engine can't deterministically
tell that `prog_peel_transhelp` (serves Mississauga|Brampton|Caledon) is a **regional** program while
`prog_mississauga_activeassist` is a **city** program — and **Peel and Halton invert** which services
sit where (Peel keeps specialized transit *regional*; Halton keeps it *municipal*). This matters for
the bounded population today: a Mississauga family asking about specialized transit must be routed to a
regional program; asking about recreation fee-assistance, a city program.

**Recommendation: add a structured `administering_tier` enum — `region` | `city` | `single_tier` — to
each `local_on` program row** (program table, not the crosswalk; the `cmsm` column is already
adequate). Robustness note for future expansion: a CMSM is **not** always 1:1 with one upper-tier
municipality (London = CMSM for Middlesex; Simcoe = CMSM for itself + Orillia + Barrie), so source the
`cmsm` value per-municipality from the official list, never infer it from the region name. (confidence:
high)

### 7. CTC catchments (21) + school boards (72) — FINE, add two clarifying notes
Both current. **Neither binds eligibility.** IEP is province-uniform (Reg 181/98) — the board is the
delivery institution, not a gate; CTCs are providers whose services (OAP, ACSD, SSAH, ADP equipment)
are province-wide entitlements. `school_boards` (four parallel boards per municipality, region-wide
French boards repeating across rows) and `ctc_name` (single provider pointer) are structurally right —
they do **provider/institution** work, not eligibility-routing work, which matches reality. These are
the 6th/7th non-coincident geographies but **should not become eligibility axes.** SmartStart Hubs (22
= 21 CTCs + Surrey Place) increasingly front CTC access — an access wrapper over the 21 catchments,
not a replacement. **Recommendation: add a one-line data note that (i) IEP is province-uniform (board =
delivery, not gate) and (ii) `ctc_name` = local-provider pointer fronted by SmartStart Hub, not an
eligibility boundary.** (confidence: high)

---

## Structure options considered

**Option A — single nested hierarchy** (Province → some regional layer → local regions). **Rejected.**
Ontario's service systems are non-aligned partitions; no single parent-region cleanly contains the
others (DSO Central West ≠ atHome Mississauga Halton ≠ any one CMSM). Forcing a hierarchy would
misrepresent reality and break exactly the multi-hop routing we need. The handoff floated this as the
possible fix; the evidence says it's the wrong shape.

**Option B — multi-axis crosswalk (status quo), affirmed + minor refinements.** **Recommended.** The
crosswalk already resolves a location into parallel, non-coincident memberships — the correct model for
a province with ~7 overlapping schemes. The refinements below are small and additive; none is a
re-architecture.

**Option C — add the 6 OH regions as a new axis.** **Rejected** (binds nothing; see #4).

---

## Recommendations (for owner approval — nothing edited yet)

| # | Change | Type | Where | Priority |
|---|---|---|---|---|
| R1 | **Affirm the multi-axis crosswalk as the deliberate model** (vs single hierarchy); state the three-tier binding frame as a design principle | doc | `schema.md` geography section | should |
| R2 | **Do NOT add the 6 OH regions as an axis.** Add a background note documenting the 6-region planning layer, that it rolls up the 14 atHome areas, and the label-collision warning | doc/data note | `schema.md` + crosswalk `notes` | should |
| R3 | **`oh_athome_region` is current, not stale** — keep values; reword crosswalk `notes` to "one agency, 14 branches, branch = routing key"; bump `last_verified_date` | data (notes only) | `geography_crosswalk.csv` + renderer schema summary | should |
| R4 | **Add `administering_tier` enum (`region`/`city`/`single_tier`) to `local_on` program rows** — the one real structural gap | schema + data | `programs.csv`, `schema.md`, `COMPACT_FIELDS` | **recommend** |
| R5 | Add clarifying data notes: IEP province-uniform (board = delivery); `ctc_name` = provider pointer + SmartStart wrapper | data note | crosswalk / program `notes` | nice-to-have |
| R6 | **Future, not now:** if a "where exactly do I send the form / who do I call" feature is built, record the MCCSS-5 office axis (SSAH/ACSD) and OAP-9 service-area axis as **program metadata** (not eligibility axes) | deferred | — | defer |

**Net:** the structure is sound. The only substantive change is **R4** (`administering_tier`); the rest
are documentation/wording corrections. The triggering input (6 OH regions) results in a **documentation
note, not a new axis** — and the audit *disproved* the staleness worry about `oh_athome_region`.

---

## Migration cost

Bounded by the runbook's quarantine ([[landscape-onboarding-runbook-plan]], Appendix A): geography
lives in `geography_crosswalk.csv` + the renderer's schema summary, and **the v0.7 voice prompt is not
touched** by any of this (`alpha_system_prompt.md` stays frozen).

- **R2/R3/R5 (wording/notes):** edit `geography_crosswalk.csv` `notes` + `schema_compact_summary` in
  `build_alpha_context.py`, rebuild compact, grep to confirm. Note the compact-survival caveat —
  crosswalk `notes` are **dropped** in compact mode, so any behavioral instruction must live in the
  renderer's schema summary, not only in `notes`. Bump `last_verified_date`.
- **R4 (`administering_tier`):** new column on `programs.csv` (populate ~39 `local_on` rows; leave
  empty/`single_tier` as appropriate), add to `schema.md` Table 1, add to `COMPACT_FIELDS["programs"]`
  so it reaches the runtime. ~1 focused change; no new table, no crosswalk change, no voice change.
- **No data-correctness pass triggered** — every geography's *values* verified current; only `local_on`
  tier-labeling is added and `oh_athome_region` wording clarified.

---

## Out of scope (logged elsewhere, not addressed here)

Per `notes/user_feedback/_themes.md`, separate future threads: SIS / "ADDS" assessment acronyms; the
16–18 transition being more seamless than expected; monthly-vs-annual dollar framing. Lynn's
positioning insights (awareness-precedes-navigation, disease-specific orgs as discovery channel, CCC
under-discussed) belong to the beta-themes and answer-design threads, not this structural audit.

---

## Sources (authoritative, consulted during verification)

- Ontario Health regions: `ontariohealth.ca/system/regions`; `data.ontario.ca` health-region geographic
  data (2023-04-01 re-alignment)
- Ontario Health atHome: `ontariohealthathome.ca/find-my-local-office`; `ontario.ca` Connected Care
  Update (atHome formed 2024-06-28 from 14 HCCSS)
- DSO: `dsontario.ca/find-your-dso` (9 regions); SIPDDA 2008 / O. Reg. 299/10
- MCCSS: `ontario.ca/page/service-system-managers-child-care-and-early-years-programs` (47 = 37 + 10);
  `ontario.ca` OW Policy Directive 2.1; MCCSS regional-offices page (5 offices)
- OAP: `accessoap.ca`; `ontario.ca/page/ontario-autism-program` (centralized intake 2023, 9 service
  areas)
- ODSP: `ontario.ca` policy directive 6.1 (basic needs / Remote Communities Allowance)
- CTC / school boards: `data.ontario.ca` Children's Treatment Centre boundaries (21 centres);
  `ontario.ca/page/education-funding-school-boards-2025-2026` (72 boards); `ontario.ca` SmartStart Hubs
  guidelines
- Federal: `canada.ca` DTC / CDB / CDCP / Canada Student Grants pages; `osap.gov.on.ca`
- Repo ground-truth: `data/programs.csv`, `data/geography_crosswalk.csv`, `data/local_resources.csv`,
  `scripts/build_alpha_context.py`
