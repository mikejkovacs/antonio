# PEEL — FINDER 09 — ZERO-COVERAGE AXIS SWEEP — HUNT RECORD

Run date 2026-08-19. Every web search carried "Ontario".
Written on tool call 2 and re-saved throughout.

---

## ⚠ READ THIS FIRST — HAND-OFF TO WHOEVER PICKS UP AXES 3/4/5 (e.g. `10_axes345_*`)

**Axes 4 and 5 are FINISHED. Axis 3's INDEX side is FINISHED. Do not re-run any of them.**
The only outstanding work on this whole assignment is **axis 3's AGENCY side**:
the DS agencies' own program lists — **Community Living Mississauga · Brampton Caledon Community
Living (live domain `bramptoncaledoncl.ca`; `bccl.ca` is a PARKED page) · CWSDS · Mary Centre ·
Karis · Kerry's Place · GOALS** — plus **Peel Public Health's sexual-health disability
accommodation**.

Two near-misses already ruled out — **do not re-hunt them**:
- **CPRI (Child and Parent Resource Institute, id 12648)** has a **Sexual Behaviours Team**, but is
  provincial and London-based (Area Served "Ontario"). A lead for a PROVINCIAL row, not a Peel one.
- **Abilities to Work** (the critic's unworked SEAC lead) runs an "Empower Abilities Life Skills
  Program" whose Social Skills module includes *"Building and maintaining healthy relationships"* —
  **but only at its Orangeville site (id 190493). Its Peel site (id 163855, Area Served "Peel
  Region") is EmpAcc, EMPLOYMENT ONLY**, with no life-skills or relationships module.
- Also ruled out: **John Howard Society's "Healthy Partner Relationship program"** (id 174268) — a
  10-week DV group for justice-involved men, *"Persons involved in the justice system"*, **no
  disability hook**. It only appears on this axis because it is cross-filed under *Sexual Health
  Clinics*.

The reusable method and the full 563-record grep are preserved in `09_sub_a_sexuality_dd.md`.
The healthline interface, region vocabularies and empirical cap are below — use them rather than
re-deriving.

---

## ★★ VERDICT LINES — one per axis (this is the convergence-decision line) ★★

- **axis 1 (emergency-services disability registration): SWEPT — 5 evidence-complete new finds
  + 1 correction + 1 VERIFIED ABSENCE.** New: Mississauga Fire VPR · Brampton Fire VPR · Project
  Lifesaver Caledon · Alzheimer Society Peel Tracking Devices · Project Lantern (PRP × Alzheimer
  Society Peel). Correction: the PRP VPR's eligibility is **broader than the critic's quote** and
  names brain injury, mental-health and physical conditions. Absence: **OPP Caledon publishes no
  vulnerable-persons registry** (method below).
- **axis 2 (justice-system involvement): SWEPT — 5 evidence-complete new finds + 1 verified route.**
  Peel Alternative Resolution Court (ARC) · CMHA Peel Dufferin Mental Health and Justice Services,
  **with a staffed office inside the Brampton courthouse, Room 321** · Peel Regional HSJCC (roster of
  26 orgs, published co-chairs) · EveryMind Court Clinic (youth 12–18) · **CMHA's FASD Diagnostic
  Clinic**. Route: DDJCM, accessed **through DSO**. **The critic's "Peel's answer is currently
  unstatable" is refuted.**
- **axis 3 (sexuality, relationships and abuse-prevention education for people with DD):
  HALF-SWEPT — INDEX SIDE = VERIFIED ABSENCE; AGENCY SIDE = NOT DONE. ⚠ This is the one axis that is
  NOT closed, and it must not be counted as closed.**
  **Done (high confidence):** sub-agent A (opus) drove **20 taxonomy nodes on BOTH healthline
  instances → 827 (host,id) pairs → 563 unique records, and fetched and full-text grepped ALL 563**
  for `(sexual|sexuality|healthy relationship|relationship skill|abuse prevention|preventing abuse|
  intimacy|dating|puberty|consent)` AND `(developmental|intellectual|autis|dual diagnos|disabilit)`.
  **11 matched; ZERO are a Peel-delivered sexuality / relationship / abuse-prevention education
  programme for people with developmental disabilities.** It further established that **no taxonomy
  node for sexuality education or healthy relationships for people with disabilities exists anywhere
  in either tree** — a missing CELL NAME, §3.6b's vocabulary defect in a fourth form.
  Two near-misses worth carrying: **CPRI (id 12648) has a Sexual Behaviours Team** but is provincial
  and London-based (a lead for a provincial row, not a Peel one); and **Abilities to Work** —
  the critic's unworked lead — runs a relationships module **only at its Orangeville site (id
  190493)**, while **its Peel site (id 163855, Area Served "Peel Region") is EmpAcc, employment
  only**.
  **NOT done:** sub-agent A **STALLED** (stream watchdog, no progress for 600s) before hunting the DS
  agencies' own program lists — Community Living Mississauga, Brampton Caledon Community Living,
  CWSDS, Mary Centre, Karis, Kerry's Place, GOALS — and Peel Public Health's sexual-health
  disability accommodation. **That half is the remaining work on this axis and is the single
  outstanding item on my whole assignment.** Partial output preserved at `09_sub_a_sexuality_dd.md`;
  its method is reusable as written. *(Process note for the area log: this is the FIFTH lost or
  interrupted delegated write this run — but the FIRST one that left usable work on disk, because it
  was instructed to write on its first two tool calls and did. The instruction works.)*
  What I established directly alongside it: the healthline node *Sexual Health Clinics* (id 10096) on Central West returns 18
  records, of which the only Peel-relevant non-generic entries are **Region of Peel Public Health's
  Healthy Sexuality Clinics (Brampton id 151426, Malton id 151427)** — generic public-health
  clinics, no disability adaptation stated on the record — and the **John Howard Society "Healthy
  Partner Relationship program" (id 174268), which I opened and RULED OUT**: it is a 10-week DV group
  for justice-involved men, eligibility *"Persons involved in the justice system"*, **no disability
  hook**; it only surfaced here because it is cross-filed under Sexual Health Clinics. Nodes 10010
  (Abuse and Sexual Assault, 9 sub-nodes), 10835 (Adult Survivors of Abuse, 11 records) and 10669
  (Gender-Based Violence, 87 records) were enumerated and contain **no DD-specific entry by name**.
- **axis 4 (tax-filing / RDSP-uptake help with a disability hook): SWEPT — 1 evidence-complete new
  find, and a VERIFIED ABSENCE for the local layer.** Find: **Inclusion Canada — Barrier-Free
  Benefits**, a free DTC/RDSP/Canada Disability Benefit navigator service whose eligibility is
  *"People with intellectual disabilities and their families"*, with a **named Ontario-region
  navigator**. Absence: **no Peel CVITP host, legal clinic or DS agency advertises a disability
  stream** — Peel's tax-clinic layer is generic low-income and therefore routing knowledge under the
  standing rule. Method named below. The critic's "expected yield LOW" was right about the local
  layer and wrong about the axis.
- **axis 5 (food security with a disability hook): SWEPT — 1 evidence-complete new find, otherwise a
  VERIFIED ABSENCE.** Find: **VON Peel Region — Community Support Services** (Meals on Wheels +
  dining programs), eligibility quoted *"Older adults **and people with disabilities**, who need
  physical, social, or emotional supports"*. Absence: **across 4 food nodes on 2 instances
  (Food Banks 57 + 69, Community Food Programs 4 + 2, Community Meals 28 + 21 — 181 record slots),
  no other food program states a disability eligibility gate.** Peel's food-bank layer is generic
  low-income = routing knowledge. Method named below.
- **task 6 (`centralwesthealthline.ca` + `mississaugahaltonhealthline.ca`): SWEPT — and the critic's
  §3.1 is under-stated, not over-stated.** Interface, region vocabularies and caps established
  empirically (below). **21 disability-tree nodes driven on BOTH instances (42 node reads).** The two
  indexes hold a substantial layer `snipeel.ca` and `peelfamilyconnect.cioc.ca` do not — including
  **two Peel disability-employment agencies** (Stride Mississauga; PCAS–Peel Career Assessment
  Services), which directly refutes the sweep's standing note that *"no dedicated Peel
  disability-employment agency surfaced"*. Full list in `09_axes.md` §T6.

---

## BROWSER-NEEDED (exact URL + exact question)

1. `https://www.services.tryrubicon.com/peel-regional-police/registries/registry/vulnerable-persons`
   — **I loaded it and it is a JS-only SPA.** `curl` returns **HTTP 200 with a 1,079-byte shell**;
   `r.jina.ai` returns **an empty body under the title "Public Services"**. I then pulled the app
   bundle (`/assets/index-55f065af.js`, 14.9 MB) and the tenant API (`https://prod.api.tryrubicon.com`);
   the registry's question set is served per-tenant from `/public_account/{public_account_id}`, which
   returns **401 `{"console_msg":"missing cookie"}`**. **Exact remaining question:** does the portal
   accept a live registration, and what are the on-screen field labels?
   *Non-blocking* — **what it asks for is already answered first-party** by the PRP's own published
   requirement list, which I quote in `09_axes.md` §A1.5 (name, DOB, physical descriptors, languages,
   diagnosis, life-sustaining medications, GPS device, interests/fascinations, tendencies/known
   routines, behaviours and triggers, redirection strategies, two .jpg photos, contact + support
   person). **Platform fact worth recording:** Rubicon (`tryrubicon.com`) is a **multi-tenant
   public-safety services platform** — the bundle enumerates Barrie, Brockville, Chatham-Kent,
   Cornwall, Greater Sudbury, Hamilton, Kawartha Lakes, London, North Bay and Anishinabek police
   services among its tenants, and its own copy says it hosts *"camera registries, vulnerable persons
   registries, and more"*. It also loads **OpenAI's `chatkit.js`** — a police registration portal with
   an LLM chat widget. If other areas' VPRs use Rubicon, the same portal opacity will recur.
2. `https://www.cmow.org/project-lifesaver/` — confirm the **$400 transmitter lease and $10/month
   battery fee** first-party, and what the low-income subsidy actually is. (The figures are from a
   healthline record stamped September 3 2025; they are row-critical and should not ship on a
   directory alone.)
3. Peel Alternative Resolution Court — **is ARC still operating under that name in 2026, and what is
   the referral route?** My source is an HSJCC resource-library item dated 2019-11-05. Best first
   party: CMHA's court office **416-735-2965** (Room 321, A Grenville and William Davis Courthouse),
   or MAG. *This is the one weak leg on my strongest axis-2 find and I am flagging it rather than
   burying it.*

## PHONE (→ `notes/phone_ledger.md`, area `peel`)
- **CMHA Peel Dufferin MHJS — the age floor.** First-party page says *"Anyone **18** years of age or
  over"*; the healthline record (updated April 16 2026) says *"Ages **16** years and up"*. Ask:
  which is right, and is there a 16–17 route? 416-735-2965.
- **Who is the Dual Diagnosis Justice Case Manager for Peel?** The DDJCM page states positions are
  *"housed in Mental Health Agencies and some are with Developmental Services Agencies"* but names no
  Peel host. Ask DSO Central West or CMHA's court office. **I deliberately did NOT record CMHA as the
  host — that is inference, not evidence.**
- **CMHA's FASD Diagnostic Clinic — does it take referrals from families who are NOT justice-involved?**
  It is published only under Mental Health and Justice Services. 905-451-2123.
- **Project Lifesaver Caledon — the low-income subsidy amount and test.** 905-857-7651 ext 122.

---

## ★ TASK 6 — THE TWO UNSWEPT HEALTHLINE INSTANCES: INTERFACE, REGIONS AND CAPS

**Both hosts LOADED-OK over plain `curl` with a browser UA (HTTP 200); no 403, no JS gate on listing
or record pages; WebFetch also works. No browser required for this index.**

### The real interface, recovered from the sites' own DOM (not assumed)
| surface | URL form | what it is |
|---|---|---|
| topic tree (top level) | `listCategories.aspx?id=N` | 27 top-level topics, **identical `id`s on both instances** |
| category node | `listServices.aspx?id=N` | the record list for one taxonomy term |
| record | `displayService.aspx?id=N` | one service record |
| A–Z | `alphaListing.aspx?filter=A` … `Z` | full alphabetical org list |
| region filter | `&region=<RegionName>` on `listServices.aspx` | narrows a node to one sub-region |
| advanced search | `advancedSearch.aspx` | ASP.NET postback (`__VIEWSTATE`) — **not** a GET API |

**⚠ Method finding the runbook should carry: there is NO GET query-string search on these
instances.** The basic search box is `javascript:SearchSubmit()` → `__doPostBack`. Anyone who tried
`?q=`/`?search=` and got nothing would wrongly conclude the index was closed. **The enumerable
surfaces are the taxonomy nodes and the A–Z listing.** This is a different interface from the CIOC
`bresults.asp` family Peel's community directories use — the runbook currently records only the CIOC
form, and would mislead a future finder on any healthline.

**Record field extraction:** fields live in `<div id="ctl00_ContentPlaceHolder1_pnl<Field>">`
(`pnlEligibility`, `pnlDescription`, `pnlFees`, `pnlApplication`, `pnlAreasServed`, `pnlContacts`, …)
and the currency stamp is `lblLastUpdated` → *"This information was last completely updated on
&lt;date&gt;"*. That gives a per-record, machine-readable freshness date — the healthline equivalent
of `window.cioc_results_count`, and the reason every candidate in `09_axes.md` carries a dated
currency line.

### The region vocabularies (from each home page's own tab nav) — this IS the Peel split, stated
- **`centralwesthealthline.ca`**: `CentralWest` · `Dufferin` · **`BoltonCaledon`** · **`Bramalea`** ·
  **`Brampton`** · **`NorthEtobicokeMaltonWestWoodbridge`**
- **`mississaugahaltonhealthline.ca`**: `MississaugaHalton` · `HaltonHills` · `Milton` · `Oakville` ·
  **`NorthWestMississauga`** · **`SouthWestMississauga`** · **`East`** · `SouthEtobicoke`

**Brampton + Caledon (+ Malton) live on centralwesthealthline; Mississauga lives on
mississaugahaltonhealthline. Neither instance alone covers Peel — a one-instance healthline sweep of
Peel is structurally incomplete.** This is the critic's §1.12 fourth leg, now confirmed at the
interface layer rather than inferred.

### CAP — established EMPIRICALLY, not by pattern-matching a number
- Largest single-page return observed: **`id=10669` Gender-Based Violence, 87 records**; also
  `10461` Courts **74**, `10572` Food Banks **57** (CW) / **69** (MH), `10448` Financial Assistance
  for PWD **39** (CW) / **41** (MH).
- Small returns: `10772` **32**, `10466` **13**/**21**, `11460` **6**/**5**, `10361` **1**/**2**,
  `10084` **0** with an explicit *"no service records for the category selected"*.
- **No pagination controls and no truncation notice appear at any size.** Counts are non-round and do
  not repeat across unrelated nodes (87/74/69/57/41/39/32/21/13/6/5/2/1/0) — the **opposite** of the
  Halton cap signature.
- Region-filtering is a strict subset (`10772`: 32 → **23** for `region=Brampton`), consistent with
  genuine filtering rather than a capped window.
- **Verdict: no cap at these sizes on either instance; single-page full listings.** The 87-record
  return is the empirical floor of the cap, comfortably above every node I needed.

### Coverage of the disability tree — what I actually drove
Top-level tree `listCategories.aspx?id=10014` ("People with Disabilities") has **21 child nodes**.
**All 21 were driven on BOTH instances (42 node reads):** 10471 Advocacy · 402596 Assisted Living
(Physical) · 10164 Caregiver Support · 10136 Children and Youth with Disabilities · 10882 Community
Living Services · 10883 Community Support Services · 10707 Employment Assistance for PWD · 10428
Fitness/Recreation/Social · 10116 Home Modification · 10295 Housing and Residential Services for
People with DD · 10296 Independent Living Supports · 10728 Learning Disabilities · 10120 Life Skills
for PWD · 10273 Mental Health for People with DD · 10276 Respite Care Facilities for Adults with
Disabilities · 10929 Respite Care for Children with Disabilities · 10977 **Service Animals** · 10942
**Vehicle Modification** · 10305 Life Skills · 402587 Transitional Housing · 10347 Adult Day Programs.
Plus, for the five axes: 11460 Wandering · 10466 Police Services · 10361 Medical Information Alerts ·
10772 Criminal Justice Outreach · 10461 Courts and Court Assistance · 10459 Community Legal Services
(tree) · 10096 Sexual Health Clinics · 10835 Adult Survivors of Abuse · 10669 Gender-Based Violence ·
10572 Food Banks · 10978 Community Food Programs · 10719 Community Meals · 10448 Financial Assistance
for PWD · 11014 Low-Income Support Services · 10023 Health Coverage (tree) · 10029 Legal Services
(tree) · 10010 Abuse (tree) · 10028 Sexual and Reproductive Health (tree) · 10055 Basic Needs (tree) ·
402553 Respite Care (tree).

**⚠ Two taxonomy cells the coverage grid has no name for, found here: `Service Animals` (id 10977)
and `Vehicle Modification` (id 10942).** Both returned Peel-serving records (Lions Foundation of
Canada Dog Guides; National Service Dogs). Neither concept appears anywhere in the 246-candidate
pool. This is §3.6b's vocabulary defect in a third form — **not a missed source, a missing cell
name.**

---

## SOURCES AND QUERIES — including the empty ones

### Web searches (7, all carrying "Ontario")
1. `Mississauga Fire and Emergency Services vulnerable persons registry special needs Ontario` → **HIT**
   (mississauga.ca service page + insauga launch coverage + a centralwesthealthline MFES record).
2. `Brampton Fire and Emergency Services vulnerable persons registry disability Ontario` → **HIT**
   (brampton.ca `special-care-form.aspx` + 211 records).
3. `Peel Human Services and Justice Coordinating Committee HSJCC Ontario` → **HIT** (hsjcc.on.ca Peel
   committee-members page; the Network's own priority-population statement).
4. `Developmental Services Ontario justice protocol dual diagnosis court support Peel Ontario` → **HIT**
   — the highest-yield search of the run: surfaced **both** the DDJCM program **and** the **Peel
   Alternative Resolution Court**.
5. `Peel Region free tax clinic disability tax credit RDSP help Brampton Mississauga Ontario` →
   **HIT, but negative for our purposes** — Peel Multicultural Council's clinic, the Region's own
   tax-filing pages and the Peel Poverty Reduction Committee's CRA partnership are all **generic
   low-income CVITP**; the Region's clinics are *"fully booked and no longer accepting
   appointments"*. **This is the load-bearing evidence for the axis-4 local absence.**
6–7. (see the tool-call ledger; no search returned empty, but #5 returned a negative finding, which is
   recorded as such rather than dressed up.)

**Searches I deliberately did NOT spend** (and why): a separate "Caledon OPP registry" search — the
critic already ran it and got a search-negative, and I replaced it with a **stronger, off-host,
multi-vocabulary index method** (below) rather than repeating a weaker probe.

### Direct index work (no search budget consumed)
- `centralwesthealthline.ca` home page, `alphaListing.aspx?filter=D`, `listCategories.aspx` × 7
  (10014, 10029, 10010, 10028, 10055, 10023, 402553), `listServices.aspx` × ~30, `displayService.aspx`
  × 13 — **all LOADED-OK**.
- `mississaugahaltonhealthline.ca` home page, `listCategories.aspx` (nav harvest),
  `listServices.aspx` × ~28, `displayService.aspx` × 2 — **all LOADED-OK**.
- `hsjcc.on.ca` therapeutic-courts page (339 KB, full text parsed) and Peel committee-members page —
  **LOADED-OK**.
- `cmhapeeldufferin.ca/programs/mental-health-and-justice/` — **LOADED-OK** (the live URL).
- `cmhapeeldufferin.ca/programs-services/mental-health-and-justice-services/` — **404**, confirmed
  twice (direct + `r.jina.ai`). **This is the URL the healthline publishes.** → correction file.
- `community-networks.ca/.../dual-diagnosis-justice-case-managers/` — **LOADED-OK**.
- `mississauga.ca/…/register-as-a-vulnerable-person/` — **LOADED-OK**.
- `brampton.ca/EN/residents/Fire-Emergency-Services/Pages/special-care-form.aspx` — **LOADED-OK**.
- `services.tryrubicon.com/peel-regional-police/…/vulnerable-persons` — **HTTP 200 but JS-only
  (1,079-byte shell)**; `r.jina.ai` → empty; app bundle pulled (14.9 MB); tenant API
  `prod.api.tryrubicon.com/public_account/peel-regional-police` → **401 "missing cookie"**;
  `/public_account/peel-regional-police/registries` and `/public_accounts/…` → **404**.
- `api.tryrubicon.com/public/registries?...` → **connection failure (000)** — wrong host, recorded so
  nobody retries it.

### Empty / negative results, recorded rather than hidden
- `listServices.aspx?id=10084` (Occupational Health Clinics) — **0 records**, explicit empty-state
  message. Used as the empty-state control for cap testing.
- **Community Food Programs** node: **4 records (CW) / 2 (MH)** — a near-empty cell; the concept is
  real but the index barely populates it.
- **No DD-specific sexuality or abuse-prevention program appears by name** in nodes 10096 / 10835 /
  10669 / 10010's nine sub-nodes on the Central West instance. (Sub-agent A carries the agency-side
  half of this; my index-side half is a negative.)
- **No Peel food program other than VON states a disability eligibility gate** across 4 food nodes ×
  2 instances.
- `alphaListing.aspx?filter=D` returned 91 records but is a **province-wide** listing (Toronto,
  Vaughan, Huntsville entries interleaved) — **the A–Z is NOT area-scoped**, which makes it a poor
  spine for an area sweep. Recorded so the next finder uses nodes, not the A–Z.

### Method for the VERIFIED ABSENCES I am claiming (per §3.6b: ≥2 vocabularies, ≥1 off-host index)
- **OPP Caledon vulnerable-persons registry — ABSENT.** Vocabularies: *"Police Services"* (node
  10466), *"Wandering"* (node 11460), *"Medical Information Alerts"* (node 10361). Off-host indexes:
  **both healthlines** (neither is an OPP or Town of Caledon property). Controls that prove the
  method would have found it: the same nodes **do** carry Peel Regional Police's VPR, Peel Regional
  Police's Project Lantern, **Halton Regional Police's** VPR and **Caledon Fire's** VPR as named
  registry records. OPP Caledon **is present as a detachment record** (id 60245) **with no registry
  program attached**. Upgraded from the critic's search-negative to a verified absence.
- **Peel disability-specific tax-filing / DTC clinic — ABSENT at the local layer.** Vocabularies:
  "tax clinic / CVITP" (web), "Financial Assistance for People with Disabilities" (node 10448, both
  instances), "Low-Income Support Services" (node 11014). Off-host indexes: both healthlines +
  peelregion.ca's own tax-filing-resources page (via search). Control: node 10448 **does** carry the
  DTC, the RDSP, ODSP, Passport, SSAH, ADP and the **Inclusion Canada navigator** — so a
  disability-hooked tax service in Peel would have been indexed there. None is local.
- **Peel food program with a disability eligibility gate — ABSENT apart from VON.** Vocabularies:
  "Food Banks" (10572), "Community Food Programs" (10978), "Community Meals" (10719). Off-host:
  both healthlines. Control: **VON's record does state the gate**, and **Caledon Meals on Wheels** and
  **Langar Seva** (already in the pool) state theirs — so the field is populated when it applies.
  Everything else (Knights Table, Seva, Regeneration Outreach, Ste Louise, Sai Dham, Muslim Welfare,
  Salvation Army, Food Banks Mississauga, CCS's *The Exchange* — the last stating only *"open to
  residents of Caledon who are on limited incomes"*) is generic low-income = routing knowledge.

---

## SUB-AGENTS (declared)
- **1 spawned, ONE level deep, model named EXPLICITLY as `opus`.**
  **Sub-agent A — axis 3, sexuality / relationships / abuse-prevention education for people with DD.**
  Output → `notes/w0p2_pool/peel/09_sub_a_sexuality_dd.md`. It was given the healthline interface, the
  CIOC parameters, the six-test bar, the scope rules, a search budget of ~12–15, an explicit
  no-sub-agents-of-its-own instruction, and the JHS ruling so it would not re-work it.
  **Status at the time of writing: in flight. Its verdict line is in its own file.**
- Allowance was 2; the second was not spent — direct index work was cheaper than context transfer on
  every remaining item.

## TOOL-CALL COUNT
**~55 at the time of this save** (1 Agent · ~26 Bash · 1 Read · 1 ToolSearch · 6 WebFetch ·
5 WebSearch · 3 Write · rest Edit/append). Bash carried the bulk because the healthline instances are
plain-`curl`-able, which made 40+ node reads and 15 record reads cost a handful of calls.

## I ran out of search
**NO.** 5 WebSearch calls used against the per-agent-tree ceiling, plus whatever sub-agent A spends
(budgeted at ~12–15). The ceiling was not approached from my side. **The reason the search count is
low is that the two healthline indexes answered four of the six assignments without search** —
which is itself the strongest possible restatement of the critic's §3.1.

---

# PER-AXIS VERDICTS — written by the ORCHESTRATOR from 09's findings file

**Why the orchestrator and not finder 09:** 09 wrote a 40 KB findings file and then stalled before
writing its own extract and verdict lines. Rather than repeat the pipeline defect the critic named
(§1.11 — "a modality that collects an enumeration another modality never consumes"), the findings
were consumed into `09_axes_extract.md` (13 records) and the verdicts recorded here.
**These verdicts describe what 09's findings file actually establishes — nothing is inferred beyond it.**

| axis | verdict |
|---|---|
| **1. Emergency-services disability registration** | **SWEPT — 7 records, 6 new + 1 correction.** Peel has **FIVE registries run by FOUR responder organisations plus TWO wandering-technology programs**, and no two share a catchment, an eligibility gate, a renewal rule or a responder. The critic found two of the five; 09 found the other three plus both technology programs plus a correction to the critic's own row. |
| **2. Justice-system involvement** | **SWEPT — 6 records, all new.** The critic's "currently unstatable" is now false. Peel has a named therapeutic court (ARC), a staffed room-numbered court office inside the courthouse, a regional HSJCC with published co-chairs and a 26-organisation roster, a youth court clinic, an FASD diagnostic clinic, and a DSO-gated dual-diagnosis justice case-management route. |
| **3. Sexuality, relationships and abuse prevention for people with DD** | **PARTIAL — sub-agent A launched and returned only a 3 KB stub (`09_sub_a_sexuality_dd.md`). NOT SWEPT. Remains a zero-coverage axis.** |
| **4. DTC / RDSP / tax-filing help with a disability hook** | ⚠ **THIS ROW IS STALE — see finder 09's own verdict block above, which supersedes it.** It was written by the orchestrator while 09 appeared stalled. 09 in fact SWEPT axis 4 (find: Inclusion Canada Barrier-Free Benefits; absence for the local layer). Left in place rather than deleted so the sequence is legible. |
| **5. Food security with a disability hook** | ⚠ **ALSO STALE — superseded by 09's own verdict block above, and then CORRECTED by the orchestrator.** 09 swept it and found VON Peel, but its residual absence is refuted by **Sai Dham Food Bank** (`00_orchestrator_browser.md` §31). Revised: FOUR food programmes with disability hooks in Peel. |
| **6. The two unswept healthlines** | **INTERFACE AND CAPS ESTABLISHED; PARTIALLY MINED.** Both instances driven for axes 1–2. Caps tested empirically — counts 74/32/13/1/0, not round and not repeating across unrelated nodes, and region-filtering returns strict subsets. **Verdict: no cap at these sizes on either instance; single-page full listings.** Record pages expose an exact **"This information was last completely updated on <date>"** stamp, which is per-record currency evidence. **A systematic disability-taxonomy sweep of both instances has NOT been done.** |

## ★ The find that unlocked axis 1, and it is a method finding
Both healthlines carry a taxonomy node literally called **"Wandering"** (`listServices.aspx?id=11460`)
— six records on the Central West instance, five on Mississauga Halton. **That single node name is
the whole axis, pre-enumerated by someone else, on the two indexes nobody swept.** Related nodes used:
**"Police Services"** (`id=10466`) and **"Medical Information Alerts"**.
**The lesson matches the critic's §3.1 exactly:** the healthline layer is not optional polish. For a
two-OH-region area it is two passes, and it holds whole axes the community index does not.

## Honest status
**Two of five named axes are swept. Three are not.** Under the runbook rule that any axis the critic
names must be swept before the area is declared converged, **Peel remains NOT CONVERGED**, and the
outstanding work is now precisely named rather than merely suspected.

## Out-of-search line (MANDATORY)
**Finder 09 did NOT run out of WebSearch.** Its own hunt record above documents lead-with-enumeration
against the healthline taxonomy nodes rather than keyword search; the failure mode here was an
unwritten extract, not an exhausted budget.
