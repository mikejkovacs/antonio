# Simcoe W0P2 — orchestrator adjudications between finders

Where two finders reached different conclusions about the same thing, or where a finder's
disposition needs re-scoping before a build session can act on it. Each entry names both sources
and settles it, or says explicitly that it is unsettled.

---

## ADJ-01 — `homemaking_support`: finder 02 says FILLED, finder 03 says VERIFIED ABSENCE. **Both are right, and the grid's own tier assumption is what is wrong.**

**Finder 02 (community index)** found **ILS Simcoe County — Homemaking Program** and proposed SHIP,
with a clean disability route quoted from the agency's own eligibility list:
> *"To be eligible for Homemaking Services, you must meet the following requirements: **be an adult
> with a physical disability or 55 years of age or older**; receive services only within their
> personal living space, not live in a Retirement Home or Long Term Care Home; have a safe home
> environment as determined through an in home risk assessment; **live within the Barrie and Area
> region**."*
Cost *"Subsidized rate based on income."* Intake 705-817-8300. Service detail: light housekeeping,
laundry, meal prep, shopping; minimum 1-hour visit, **maximum 4 hours per month**, Mon–Fri 9–5;
personal care NOT included; client provides cleaning supplies. Record last updated **2026-05-12**.

**Finder 03 (CMSM)** proposed ABSENCE, with the method named and it is a good method: the
simcoe.ca WordPress REST API — which indexes full page and post **body** text — returned **zero**
hits for "homemaking" across all 466 pages and 667 posts; and the County's Social & Community
Services division page enumerates its departments exhaustively (*"Social Housing · Children's
Services · Homelessness Services · Ontario Works · Local Immigration Partnership"*) with homemaking
absent.

### The adjudication

**Neither finder is wrong. They answered two different questions, because the coverage grid assumes
an answer that does not hold in this area.** The grid lists `homemaking_support` at tier **`cmsm`**
— an assumption imported from areas where it IS a service-manager function (Toronto delivers
Homemakers and Nurses Services as a City programme, 416-392-8579). **In Simcoe it is not a municipal
function at all.** So:

- **Finder 03's finding stands, re-labelled:** not "Simcoe has no homemaking support" but **"the
  County of Simcoe does not deliver homemaking as a CMSM programme."** That is a true, useful,
  method-backed statement, and finder 03's own rationale already says exactly this. The word
  "absence" is what needs changing, not the finding.
- **Finder 02's finding fills the cell** — the service exists and has a quoted disability gate with
  no age floor on the disability route.
- **⚠ But it does NOT fill it county-wide, and this is the part a build session must not lose.**
  ILS's homemaking programme is scoped to *"the Barrie and Area region"*. For the other 17
  municipalities the honest answer is the provincial route — Ontario Health atHome, North Simcoe
  Muskoka or Central depending on which side of Highway 89 the family lives (see
  `00_corrections.md` ORCHESTRATOR-02 and -05).

**DISPOSITION: the cell is FILLED, with a geographic qualifier.** Ship the ILS row with its Barrie
and Area catchment stated plainly, plus the routing sentence for everyone else. Do **not** ship it
as a county-wide programme, and do **not** record the cell as an absence.

### Why this is worth more than the cell it settles

**A grid cell carries a tier, and the tier is a hypothesis about how the landscape is organised.**
When an area answers a cell at a different tier than the grid expects, the grid is what learns
something. Two consequences worth carrying out of this sweep:

1. **`scripts/audit_coverage_symmetry.py` flags a cell as undispositioned by comparing across areas
   — "filled in 4/6 areas · cmsm".** That comparison is exactly right as a prompt to go look, and
   exactly wrong as a description of what you should find. An area can legitimately answer at
   another tier, or not at all. **The symmetry audit generates questions, never expected answers**,
   and a finder briefed with "this is a cmsm cell" will hunt the CMSM and stop.
2. **This is the same shape as the Toronto lesson one layer up:** never use a municipality's own
   disability tag as a scope filter, because the City's own tool showed a caregiver a third of the
   benefits that applied to them. Here it is our own tag, on our own grid. **The instruction that
   survives both: read the landscape, not the label — including when the label is ours.**

**→ For the runbook, and flagged to the owner rather than acted on:** the grid's `tier` column
should be advisory in the finder brief, not a search instruction, and a cell answered at an
unexpected tier deserves its own recorded disposition rather than being forced into "filled" or
"absent".

---

## ADJ-02 — Barrie Property Tax Deferral: found INDEPENDENTLY by the orchestrator and finder 03

Not a conflict — a **confirmation**, and it is recorded because independent rediscovery is a
confidence signal and dedup is where that signal usually gets destroyed (the Toronto pool kept the
`modality` column for exactly this reason: 36 of its 198 candidates were found by two or more
modalities).

The orchestrator found it in a browser off the barrie.ca sitemap; finder 03 found it while sweeping
the property-tax silo from the CMSM side. **Same quoted eligibility sentence, transcribed
identically by both** — *"available to any property owner aged 65 or older and/or any individual who
is currently receiving benefits under the Ontario Disability Support Program"* — and the same annual
**August 31** deadline.

**Finder 03 adds what the orchestrator did not have: the page's own currency stamp, "Updated:
February 12, 2026."** Merge that into the record; it upgrades the currency evidence from "live
application route" to a dated page.

Same pattern, same page family: finder 03 also surfaced **Barrie Low-Income Household
Water/Wastewater Relief** (40% of the bill to a maximum $60 per billing cycle, annual application,
income-tested with a published table). **NO disability hook** — purely income-tested — so by the
standing rule it is routing knowledge, not a row. Recorded, not shipped.

---

## ADJ-03 — Orillia OWLS: found independently by the orchestrator and finder 03

Both surfaced the Orillia Wheelchair Limousine Service as an uncarried specialized-transit system.
The orchestrator has the full operational read (eligibility, booking line 705-327-0411, hours, the
support-person-free / companion-pays split, the TOK Transit operator) in
`00_orchestrator_browser.md` §5. Finder 03 named it from the CMSM side. **Merge into one record;
the orchestrator's is the fuller one.**

---

## ADJ-04 — the s.319 property-tax by-laws are UNRESOLVED, and both finders said so honestly

The orchestrator (from orillia.ca's tax page) and finder 03 (from simcoe.ca) independently reached
the same place: **Barrie's programme is in hand; the County of Simcoe's and Orillia's are not
found.** Finder 03 logged the reason precisely — Orillia's site search is JS-only, its sitemap is a
partial 183 URLs, and pre-relaunch `.aspx` URLs 404.

**Both correctly refused to call it an absence, and that refusal is the right call.** Municipal Act
s.319 obliges upper-tier and single-tier municipalities to pass a tax-relief by-law for low-income
seniors **and low-income persons with disabilities**. The County is upper-tier; Orillia is
single-tier. The programmes almost certainly exist and are simply not surfaced.

**DISPOSITION: UNRESOLVED, carried forward — not an absence, and not a hedge in a row.** The answer
we give a family in the 16 member municipalities or in Orillia must be *"the County/City runs one,
ask for it"*, never *"there is none"*. → phone ledger. Finder 05 (news/council) now owns the
council-report lane where a tax-policy by-law would surface.

---

## ADJ-05 — the sub-agent concurrency refusal is a MEASUREMENT, not an incident

**Both finder 02 and finder 03 had ALL FOUR of their sub-agent requests refused by a session-wide
concurrency limiter (20 max, shared across every area orchestrator running in parallel).** Neither
declined to delegate; both were blocked, and both said so explicitly, which is what makes this
usable.

**Named as unswept because of it, NOT as empty:**
- `centralhealthline.ca` (live, unswept) — and the county splits into two health regions, so the
  Central-side healthline is a real surface, not a duplicate.
- The South Georgian Bay OHT directory.
- The county A–Z and the Barrie/Orillia municipal sweeps from the index side.
- **The entire council staff-report lane on the CMSM side** — where finder 03 says the OW item-level
  caps, the domiciliary care per diem, the HPP allocation and the SCIF recipient list live. *(Now
  partly covered: finder 05 was launched into the news/council lane afterwards.)*

**Why this belongs in the dossier and not just here.** The runbook records that fan-out was 25% of
the Halton run's cost and that its yield was uneven but real. This sweep is the first to hit a hard
**ceiling** on it. So Simcoe's tool-call count and its convergence curve are both measured **under a
delegation cap the earlier areas did not have**, and a low number here means "bounded", not
"efficient" — the same caveat the Toronto dossier attaches to its ~800, for a different reason.
**Do not compare Simcoe's cost to Halton's 2,715 without this line attached.**

---

## ADJ-06 — ⚑ Do income-only municipal recreation subsidies ship? **YES. Settled from our own rows, not from judgement — and finder 01's self-reversal was right.**

**The question, as finder 01 raised it.** It first dispositioned Orillia's recreation subsidy
OUT-OF-SCOPE under the standing rule *"generic low-income programs with no disability hook — that
is routing knowledge, not a row."* Then it checked `data/` and reversed itself, on the ground that
**all four carried Simcoe recreation-subsidy rows are equally income-only.** It flagged that either
the category ships or four carried rows become removal candidates, and asked for one explicit
decision. That was exactly the right way to raise it.

**Settled by reading the rows, which is this project's standing discipline for a scope question
(the Toronto README settled two whole clusters the same way — read the model, don't guess at the
label).** All four carried rows state the reasoning verbatim in `diagnosis_gate_notes`:

| row | its own words |
|---|---|
| `prog_collingwood_affordable_rec` | *"No diagnosis gate; income/financial-need based… **Disability relevance is the recreation-affordability lever for families of children/adults with disabilities.**"* |
| `prog_tiny_affordable_rec` | *"No diagnosis gate; income/financial-need based… Disability relevance = recreation-affordability lever…"* |
| `prog_innisfil_fair` | *"No diagnosis gate; Innisfil resident with demonstrated financial need… Disability relevance = recreation-affordability lever…"* |
| `prog_oro_medonte_rec_assist` | *"No diagnosis gate; income/financial-need based… Disability relevance = recreation-affordability lever."* |

**This is not an inconsistency that crept in. It is a documented, deliberate, four-times-applied
precedent**, and it holds outside Simcoe too: Toronto's Welcome Policy is income-tested with no
disability gate, is carried, and its camp provision is what closed Toronto's `camp_subsidy` cell.

**DECISION: the category SHIPS. The four carried rows are the precedent, not removal candidates.
Municipal recreation fee assistance is in scope for this project whether or not it has a disability
stream.** Build sessions should apply this to Orillia's and to any other town's.

**The reasoning, stated once so it does not have to be re-litigated:** recreation is the specific
place where a family raising a disabled child hits a cost wall — adapted programmes, one-to-one
support, camps — and the fee-assistance programme is the instrument that unlocks the adapted
programming we DO carry as disability-specific. Barrie makes the dependency literal: its inclusion
one-to-one support carries *"an additional cost"*, so the fee-assistance question and the
disability question are the same question there.

**⚠ What actually needs fixing is the BRIEF, not the data.** The shared finder brief and the
`disability-relevance-inclusion-rule` memory both state the general rule without naming this
exception, which is why a competent finder spent budget on it and nearly dropped a valid candidate.
**→ Flagged to the owner: add municipal recreation fee assistance to the inclusion rule as a named
in-scope class.** Cheap, and it stops the next five areas re-deriving it.

---

## ADJ-07 — `accessible_parking_municipal` cannot be one row: six municipalities, five answers

Finder 01's finding, accepted. The municipal accessible-parking answer is **not uniform across the
service area**, and a single row would be wrong for most families reading it:

| municipality | the rule |
|---|---|
| Barrie | permit holders may park in **any paid space** |
| Collingwood | free |
| Innisfil | free |
| Orillia | **marked accessible spaces only** |
| Oro-Medonte | **no exemption** |
| Bradford West Gwillimbury | **no exemption** |

**DISPOSITION: this cell needs per-municipality encoding, or one row whose body states the
variation explicitly.** It must not be flattened. "You can park free with a permit" is true in
Collingwood and false in Oro-Medonte, and a family gets ticketed on the difference.

**This is the Halton lesson repeating** — specialized transit there turned out to be four municipal
fiefdoms rather than a regional system. **In a two-tier county, assume municipal variation until
shown otherwise**; the county tier is not the answering tier for anything the towns run.

---

## ADJ-08 — three source conflicts NOT resolved, and deliberately not shipped either way

Finder 01 surfaced these and correctly declined to pick a side. Recorded so a build session does not
quietly choose one.

1. **South Georgian Bay TransitPLUS companion fares — the two partner municipalities contradict each
   other.** Collingwood says companions ride free; Wasaga Beach says they pay. We carry
   `prog_sgb_transitplus`. **Do not ship either.** → resolve with the operator (Landmark), phone
   ledger. Note this is the same free-support-person / paying-companion distinction that Orillia
   publishes cleanly (`00_orchestrator_browser.md` §5) — so the likeliest truth is that the two towns
   are describing two different roles with one word. **That hypothesis is not evidence; the call
   settles it.**
2. **"Snow Angels" is two unrelated things** — a national volunteer-matching platform where a
   resident **can request help**, and Bradford West Gwillimbury's **recognition scheme**, where they
   cannot. Either finding alone produces a misleading row: one promises a service that the local
   programme does not provide. `snow_or_yard_assistance` must name which one it means.
3. **The County and Orillia s.319 by-laws** — see ADJ-04. Finder 01 resolved the *structure*
   (one County row, ODSP-qualifying, any age, up to $250, with lower-tier intake, covering the 16
   members; Barrie separate as a single tier) — which is a real advance on where this started — but
   Orillia's own instrument is still unlocated.

---

## ADJ-09 — a false-absence trap that generalises: recreation on a SEPARATE DOMAIN

Finder 01's best structural finding, and it belongs in the runbook rather than in a row.

**Orillia's recreation service lives on `orilliarec.ca` — a different domain, absent from BOTH of
orillia.ca's sitemaps.** A fetch-only sweep of the municipal site would have recorded **three false
absences**. This is a new shape of the Halton collapsed-accordion failure: not hidden on the page,
hidden on another *host*.

Second, independent, and just as useful: **every town's `/accessibility/` page except one was AODA
policy only** — the actual programmes sat under `/recreation/`. Runbook v1.13 makes the accessibility
index the **first** municipal step because Toronto's most productive page hung off the corporate AODA
section. **Simcoe measures the opposite: in small municipalities the AODA page is a compliance
artefact and the programmes are in the recreation tree.** Both are true; the instruction that
survives is *check the AODA index first because it is cheap, then never stop there.*

**→ Runbook items, filed.**

---

## ADJ-10 — Breaking Down Barriers is a real find, but "local delivery agent" OVERSTATES its own quoted evidence

**The find stands and is excellent.** Breaking Down Barriers — Independent Living Resource Centre,
234 Ste. Marie St., Collingwood ON L9Y 3K5, (705) 445-1543 ext 301, toll free 1-800-843-6943,
charity #11881 7246 RR 0001 — is an accredited Independent Living Canada member serving *"across
Simcoe, Grey and Bruce Counties"*, corroborated independently by the Town of Wasaga Beach's own
accessibility page with matching numbers. Six tests passed. **It is a genuine uncarried
independent-living hub for South Georgian Bay and it ships.**

**The label needs fixing before a build session writes a row from it.** Finder 01's rationale calls
it *"the local delivery agent for Ontario's Direct Funding self-managed attendant services."* Its
own quoted source says something narrower:

> *"**BDB supports the Direct Funding Program** for Simcoe, Grey and Bruce Counties. **We work with
> individuals through the qualifying process.**"*

**Diffed against the carried row, per the binding diff rule.** `prog_direct_funding` states:
administering body *"Ontario Ministry of Health — administered by the **Centre for Independent
Living in Toronto (CILT), Inc.** with the Ontario Network of Independent Living Centres (ONILC)"*;
route *"a written self-assessment application completed BY THE APPLICANT in their own words, then an
eligibility interview with a Selection Panel"*; and the waitlist, verbatim, *"Complete applications
will be added to the **province-wide** waiting list."*

**So the encoding is: support and navigation through the qualifying process — NOT administration,
NOT an alternate application route, and NOT a separate local queue.** BDB is an ONILC member helping
applicants build a self-assessment application that still goes to CILT's provincial Selection Panel
and onto one province-wide list.

**Why the distinction is load-bearing rather than pedantic.** Direct Funding's gate is that the
applicant must demonstrate self-management, in their own words, to a panel. **Help writing that
application is plausibly the difference between qualifying and not** — which makes BDB genuinely
valuable to a Simcoe family, and makes it valuable *for the right reason*. Telling a family "your
local Direct Funding agent is in Collingwood" invites them to expect a local decision and a local
queue; both are wrong, and the disappointment lands after they have waited.

**DISPOSITION: SHIP as a `service_provider` / independent-living resource centre, with a Direct
Funding *support* relationship to `prog_direct_funding`, not an administering one.** Keep the
finder's quoted sentence in the row so the distinction survives whoever edits it next. The
scope-rule justification still holds — a provincial programme's local body is exactly the candidate
class modality 04 exists for — it is just a support body rather than a delivery agent.

**Method note, and this is the second time on this sweep:** the finder's *evidence* was right and
its *summary of its own evidence* drifted one notch stronger. Toronto's critic caught the identical
pattern (a finder recommending Halton re-open a row on a directives page whose scope banner it had
not captured). **Read the quote, not the rationale** — including when both were written by the same
competent agent in the same record.

---

## ADJ-11 — a THIRD cross-area axis assigned mid-sweep: SEAC membership lists (finder 08)

Cross-area alert from **York's critic**, actioned 2026-08-19 before the Simcoe critic runs. Logged
here so the critic can see the axis was assigned deliberately rather than reached by luck — and so
the next area inherits the reason, not just the task.

**The mechanism.** A Special Education Advisory Committee must by regulation seat representatives of
**local associations**, and every Ontario board publishes that membership as a single page. **That
page is a curated list of the condition-specific parent organisations that actually operate in the
area, compiled by people who know.** Measured twice now: York's critic got **5 uncarried bodies from
one page-load**, and E0c's Halton run found the area's Down syndrome association this way *after the
community index had reported it did not exist* — i.e. it beat a false absence produced by the
highest-recall modality we have.

**Simcoe has five boards, one of which exists nowhere else in the province:** SCDSB · SMCDSB ·
CSC MonAvenir · CS Viamonde · **the Penetanguishene Protestant Separate School Board**, Ontario's
only Protestant separate board. **No area sweep has ever encountered one**, so there is no prior
method for it and its result — finding or absence — is new information either way.

Finder 08 also carries two axes that ride along cheaply on the same hunt: **condition-specific parent
associations** generally (Learning Disabilities Association and Down syndrome chapters are the two
classes most often present locally and most often missed), and **volunteer/community transport**
(York's "Routes Connecting Communities" class — we carry only Community Reach for north Simcoe and
New Tecumseth's own programme, leaving eleven rural townships unaccounted for).

**A standing instruction given to finder 08, worth keeping for every area:** a SEAC list naming an
association is evidence it existed when the list was written, **not** evidence it runs today —
parent associations are volunteer-run and go dormant quietly. Each name must be dated separately
against the association's own presence, or recorded honestly as NEEDS-VERIFICATION.

**And a live test of a standing fact:** finder 02 established **epilepsy as a verified absence** for
Simcoe (the York branch's catchment page lists nine York municipalities, none in Simcoe; the Barrie
office has closed). **If any board's SEAC seats an epilepsy association, that refutes it** — which
is exactly how Halton's false absence was caught. Finder 08 has been told to report it as a
correction if so.

### The running tally of cross-area axes folded into this sweep
| axis | source | assigned to |
|---|---|---|
| Indigenous · francophone · EarlyON specialized · fee-for-service DS | Toronto critic | finder 07 |
| epilepsy · home-delivered meals | Hamilton critic | finders 02 and 06 |
| SEAC membership · condition-specific parent associations · community transport | **York critic** | **finder 08** |

**Three of the six covered areas have now exported an axis into this sweep**, which is a result about
the method rather than about Simcoe: **the critic step is functioning as a shared, accumulating
checklist across areas, not just as a per-area gate.** Worth stating in the plan — it is the
strongest argument yet for running the critic on every area rather than treating it as optional.

---

## ADJ-12 — the Barrie/Orillia defect, stated PRECISELY: matching works, row CONTENT under-claims. And the count is not 10 — it is 17, of which not all should be edited.

**Mechanism, corrected and verified in the code.** Finder 06's SNOWBALL-06-A framed this as a
matching failure. It is not. Measured:

```
scripts/locale_match.py → areas_in_text("I live in Barrie")  → ['simcoe']
                          areas_in_text("I live in Orillia") → ['simcoe']
scripts/build_locale_matcher.py, lines 24-25, in its own words:
  "the separated cities Barrie and Orillia, which reach the data only through
   shard_classify.SEPARATED_CITY_SERVICE_AREA and group into the Simcoe slice."
```

**A Barrie caregiver reaches the Simcoe slice today.** The routing is carried by
`SEPARATED_CITY_SERVICE_AREA`, a mapping that deliberately bypasses the crosswalk — which is
precisely why the empty crosswalk rows in ORCHESTRATOR-03 have gone unnoticed: **nothing routes
through them, so nothing breaks when they are blank.** The defect is what the family then *reads*.

### The measured count, and why "10" understates it

Rows whose `serves_municipalities` names Simcoe members but omits both separated cities:

**16 rows carry the complete 16-member list and omit Barrie and Orillia:**
`loc_karis` · `loc_dso_central_east` · `loc_ctn_simcoe_york` · `loc_ysan` · `loc_catulpa_passport` ·
`loc_empower_simcoe` · `loc_simcoe_legal_clinic` · `loc_county_simcoe_social` ·
`loc_cnsc_central_east` · `loc_kinark_central_east` · `loc_rvh_childrens` · `prog_simcoe_linx_plus` ·
`prog_simcoe_subsidized_housing` · `prog_simcoe_ontario_renovates` ·
`prog_simcoe_discretionary_benefits` · `prog_simcoe_linx_support_person`

**Plus `loc_oh_athome_nsm`** (13 members — correctly excluding the three Central-side ones, and
still wrongly omitting Barrie and Orillia; ORCHESTRATOR-01). **= 17.**

**⚠ AND FIVE MORE ROWS THAT MUST NOT BE TOUCHED.** `loc_class_south_simcoe` (5) ·
`loc_clh_dss` (7) · `loc_e3_community` (3) · `loc_community_reach` (4) · `prog_sgb_transitplus` (3)
are genuinely sub-county agencies. Their omission of Barrie and Orillia is **correct**, and a
blanket "add the separated cities to every Simcoe row" pass would corrupt all five.

### The per-row rule, because this is not one edit

**Finder 05 independently reached the same caution and it is the right one:** *"Do not blanket-edit
all five — the two LINX rows may be correctly excluded."* That is a live question, not a formality:
**Barrie and Orillia both run their own specialized transit** (Barrie Specialized; Orillia's OWLS,
`00_orchestrator_browser.md` §5), so LINX PLUS+ may deliberately not serve door-to-door *within*
those cities even though LINX conventional routes 1, 2, 3 and 6 terminate in them. **Ship the wrong
answer here and a family in Barrie books a service that will not come.**

**So the disposition is: 17 candidate rows, each verified against its own body's published catchment
before editing — not one sweep.** Three tiers:
- **Settled already:** `loc_oh_athome_nsm` — evidence in ORCHESTRATOR-01 (the body's own postal-code
  API returns North Simcoe Muskoka for L4M, L4N, L3V).
- **Near-certain, still worth one source each:** the County-delivered rows, because the County *is*
  the CMSM for both separated cities — `loc_county_simcoe_social`,
  `prog_simcoe_discretionary_benefits`, `prog_simcoe_subsidized_housing`,
  `prog_simcoe_ontario_renovates`. ⚠ Finder 05 flagged that **simcoe.ca states no catchment on these
  pages**, and correctly declined to assert it unsourced. The slice prose already says it —
  *"the County of Simcoe still delivers their social services"* — so the fact is carried; what is
  missing is a citable source. → one call to Service Simcoe settles all four.
- **Genuinely open:** the two LINX rows, and the regional bodies (DSO, CTNSY, Catulpa, Kinark, CNSC,
  RVH, YSAN, Karis, the legal clinic) — each of which publishes its own catchment and should be read.

**This is the Karis lesson running in reverse.** Runbook item 6 says area-by-area onboarding creates
catchment errors on rows we already carry — Karis was scoped Hamilton-only while serving eleven
in-scope areas. Here the same mechanism produced the opposite error class: **rows scoped to the
county's member list when the service area is the county PLUS two cities.** Same cause — a catchment
written from the area being onboarded rather than from the body's own published reach — and it is
**~18% of one provider sample there, 17 of ~22 Simcoe-scoped rows here.**

**→ The per-row diff is build-batch gold and is kept in full.** The dossier states the mechanism as:
*matching works; the served prose under-claims; and the fix is 17 individually-sourced edits, not
one.*

---

## ADJ-13 — ⚑ SCOPE RULING: hospice / palliative care for under-65s. **Illness alone is NOT a disability hook.**

**Ruled by the coordinator, 2026-08-19, applying the settled Toronto pattern** (`notes/w0p2_pool/README.md`,
scope-question 2). Recorded here so five finders across five areas do not re-derive it, the same way
ADJ-06 fixed the recreation-subsidy question once.

### The rule
A hospice or palliative programme **ships only where its own eligibility prose names**:
- **disability**, or
- **medical fragility / technology dependence**, or
- **a disability-shaped population** — ALS, MS and neurological-disease programmes qualify;
  **adult-cancer-palliative alone does not**; a **children's hospice qualifies**, because its
  population *is* the medically-fragile one.

**Grief and caregiver-support streams open to non-clients follow the same test on their own prose**
(York's Hope House precedent: its caregiver programme names disability → IN).

**Apply per programme, quote the prose, and flag borderline calls to the owner rather than closing
them silently.**

### Why this is the right line, and it is not new
It is `dx_mfdt_general` restated. Our own model carries that as a **status, not a diagnosis** —
*"requires 24/7 care + dependence on medical technology (ventilator / tracheostomy / feeding tubes /
continuous IV)… May overlay any other diagnosis."* Toronto used exactly this to rule the Chai
Lifeline cluster out: **a child who is medically fragile is in population; a child with a serious
illness who is not disabled by it is not.** Hospice is the adult mirror of that question.

**And we have already behaved this way once, which is the strongest evidence the rule is right.**
Layer 1 carries exactly one hospice entity — `loc_darling_home_for_kids`, *"Paediatric respite,
hospice and residential care for chi…"* — a **children's** hospice. Zero adult hospices, in any of
the six areas. That was not an oversight; it is this rule, applied implicitly. ADJ-13 makes it
explicit.

### Applied to Simcoe's five, on the prose the critic actually captured

| body | its own gate, as quoted | ruling |
|---|---|---|
| **Mariposa House** (Orillia/Severn/Oro-Medonte/Ramara/Rama FN) | *"life expectancy of less than three months"*, no age gate | **OUT.** Prognosis only. The purest instance of the rule: a terminal-illness gate that names nothing about disability or fragility. |
| **Matthews House** (Alliston) | *"PPS score is 50% or less"* AND *"**Requires assistance with Activities of Daily Living**"* | **BORDERLINE → OWNER.** The ADL clause is a stated functional-impairment requirement, which is the closest thing in the cluster to a disability hook — and functional impairment is how our own `dx_severe_mental_illness` definition draws its line. **Do not close silently. Flagged.** |
| **Hospice Simcoe** (county-wide; **Seasons Centre merged into it 2024-04-01 — do not model separately**), incl. Children & Teen Bereavement | catchment *"lives in Simcoe County"*; **programme-level eligibility prose NOT captured** | **NEEDS-VERIFICATION.** ⚠ And a caution: *bereavement* support for a child is grief support for a **grieving** child, not a service to a **disabled** one. It ships only if its own prose names disability. Do not let the words "Children & Teen" carry it over the line — that is the title-vs-eligibility trap wearing a sympathetic face. |
| **Hospice Georgian Triangle** (Collingwood) | not captured | **NEEDS-VERIFICATION** |
| **Hospice Huronia** (Penetanguishene) | not captured | **NEEDS-VERIFICATION** |

**Net: 0 SHIP, 1 OUT, 1 owner-flagged, 3 NEEDS-VERIFICATION.** The axis is no longer zero-coverage —
it is dispositioned, with the three unresolved ones named rather than silent.

**⚠ One thing this ruling does NOT do, stated plainly because it is a real cost:** it excludes a set
of good, real, locally-important services that a dying person's family in Simcoe will need. It
excludes them **on scope, not on quality** — the same caveat Toronto attached to Chai Lifeline. If
the owner wants palliative care in the landscape it is a deliberate expansion of the population
definition, not a gap to be quietly filled by finders one hospice at a time.

---

## ADJ-14 — the `NO-ELIGIBILITY-PROSE` count OVER-STATES the verification queue, and the honest number is much smaller

Measured by the orchestrator, 2026-08-19, pre-empting critic #2's audit item.

**The raw metric: 82 of 308 records (27%) carry the `NO-ELIGIBILITY-PROSE` token, and 14 of those are
dispositioned SHIP.** A SHIP without quoted eligibility is the exact failure this project has
measured twice (the "Developmental Disabilities Employment Skills" and "Independent Living"
programmes), so 14 looks alarming. **It is mostly an artefact of the metric.**

**All 82, by record kind:** resource 22 · provider 18 · **absence 17** · program 14 · correction 11.

**The 14 SHIP records, by kind:** correction 5 · program 3 · resource 3 · provider 3.

**Eligibility prose is not the right test for most of these kinds:**
- An **absence** (17 records) has no eligibility prose *by definition* — it is the record of a thing
  that does not exist. Flagging it as a verification gap is a category error.
- A **correction** (5 of the 14 SHIPs) amends a fact on a row we already carry — a URL repoint, a
  renamed intake body, a confirmed-live status. It inherits the carried row's eligibility.
- A **resource** that is an intake or routing body (Community Connection 211, SMDHU as an
  organisation, the EO Service System Manager) has a *catchment* and a *function*, not an eligibility
  gate. The gate lives on the programmes it routes to.

**The genuinely load-bearing subset is SIX records**, where the kind is `program` or `provider` and
prose is the right test:

| id | record | assessment |
|---|---|---|
| **S012** Orillia Recreation Financial Assistance | **NOT a defect.** Income-tested municipal recreation subsidy — **ADJ-06 rules these ship precisely because they have no disability gate.** "NO-ELIGIBILITY-PROSE" is the *expected* value here. |
| **S030** Penetanguishene Access to Affordable Recreation | **NOT a defect.** Same — ADJ-06. |
| **S095** Temporary Care Assistance (County of Simcoe) | ⚠ **REAL GAP.** A genuine OW benefit with a real eligibility test that was not captured. Must not ship without it. |
| **S122** EmployNext (EO Service System Manager) | Routing body, not a service — prose not the right test, but its **catchment** must be quoted before it ships. |
| **S136** SMDHU (the body, eight offices) | Same — an organisation record. Its *programmes* (HBHC, dental) carry the gates and are separate records. |
| **S277** CHIGAMIK Community Health Centre (Midland) | ⚠ **REAL GAP.** A community health centre ships on a *service* with published eligibility, not on existing. Needs its prose. |

**So the honest verification queue on the SHIP pile is TWO records (S095, S277) plus two
catchment-not-eligibility items (S122, S136)** — not 14, and not 82.

**⚠ Do not read this as the metric being useless.** Toronto's 508-of-731 was the single most useful
number in that pool, and the same token still marks the 68 NEEDS-VERIFICATION records that genuinely
need prose before anyone can act on them. **The fix is to report it BY KIND rather than as a bare
count** — a flat percentage compares an absence, a correction and an unverified provider as though
they were the same debt, and they are not.

**→ Runbook/tooling item: `build_simcoe_register.py` should break the `NO-ELIGIBILITY-PROSE` count
down by `kind` and by disposition, so the number that reaches a dossier is the actionable one.**
Cheap to add; it changes a headline figure from alarming-and-misleading to small-and-true.

---

## ADJ-15 — S277 Chigamik CHC: **KEEP AS SHIP.** Coordinator's ruling on a scope call critic #2 refuted.

**The challenge.** Critic #2 flagged S277 (Centre de santé communautaire **CHIGAMIK**, Midland) as
*"the first service-provider SHIP with no disability hook"* — a finder-level scope call made without
a ruling behind it. That is a fair catch: a community health centre serving a francophone population
is not, on its face, a disability service, and ADJ-14 had just separately identified S277 as one of
only two genuine gaps in the actionable verification queue.

**The ruling (coordinator, 2026-08-19): KEEP AS SHIP**, with the hook stated precisely as
**FLSA-designated French Language System Navigation** for a population our francophone-axis families
belong to.

**The reasoning, and it is a class rule rather than a one-off.** *Navigation and access are the
service; the disability hook is the population navigated FOR.* This is the same class as the 211 /
community-information bodies we already carry — `loc_community_reach`, Community Connection (211
Central East), the DSO offices. None of those delivers a disability service either; each one is the
door through which a disabled person reaches services in a language and a system they can use. A
francophone family in Penetanguishene or Lafontaine with a disabled child faces **two** access
barriers, and this body exists to remove one of them.

**⚠ The condition attached to the ruling, and it is not optional: the regulation paragraph must be
quoted in the record's rationale so a build session can re-judge it.** The designation is a dated
administrative fact under the French Language Services Act, and it is what carries the row — not the
organisation's existence, and not its francophone character alone. **A build session that cannot see
the designation prose should treat this as unresolved rather than inherit the ruling.**

**Recorded as a ruling rather than a finder judgement precisely because critic #2 was right that it
was under-argued.** The disposition does not change; its justification now exists.

---

## ADJ-16 — Matthews House RESOLVES IN, and the owner flag can close — but stays in the final report

**ADJ-13 flagged Matthews House as borderline and sent it to the owner.** Critic #2 read all five
hospices' own pages and **the flag resolves — not on the clause I flagged, but on a programme
nobody had found.**

**What I flagged** was the Hospice@Home eligibility pair, now confirmed on the org's own site rather
than only in a 211 record: *"Client has a life-limiting illness (PPS score is 50% or less)"* AND
*"Client requires assistance with Activities of Daily Living"* — free, 4 hrs/week PSW support,
reassessed every 3 months.

**What actually settles it** is the **Memory Care & Dementia Day Program**, which is *not* a
palliative service at all: *"Mild-Moderate dementia or cognitive impairment (**open to those with
Parkinson's Disease, Stroke, etc. with cognitive changes**)"*, *"Requires assistance with
Instrumental Activities of Daily Living (IADLs), cueing for ADLs"*, one-person-transfer maximum,
**$30/day**, Mon–Fri 9:30–3, Recreational-Therapist-led. **No age gate published.**

**Under ADJ-13's own rule this is IN on two independent legs** — a **disability-shaped population**
(named neurological conditions: Parkinson's, stroke) and a **stated functional-impairment
requirement** (IADL assistance, ADL cueing). It is exactly the ALS/MS/neurological branch the ruling
carved out, and it needed no stretching to get there.

**The consequence is a real service gap we are currently silent on:** a family in New Tecumseth with
a **under-65 stroke or Parkinson's** diagnosis gets nothing from us here today.

**DISPOSITION: SHIP the Memory Care & Dementia Day Program as a programme-level row.** Matthews House
enters Layer 1 through this door, not through its hospice door. ⚠ **Store the canonical domain:**
`matthewshospice.ca` 301s to **`matthews.house`**.

**The ruling itself is unchanged and the other four still fall where ADJ-13 put them** — critic #2
read all their prose and **two of the three NEEDS-VERIFICATION hospices resolve OUT**:
- **Mariposa House — OUT, confirmed** on its own five-criterion admission list, with *"no ALS/
  neurological/disability language on any page"* established by a verified-empty search. The purest
  prognosis gate, exactly as ruled. *(Currency nit for the row: its FAQ still routes referrals via
  "the LHIN… 705-310-2222" — a body dissolved years ago, live on the page.)*
- **Hospice Simcoe — OUT** on its own prose. Day programs gate on *"individuals diagnosed with a
  life limiting illness"*; residence on prognosis <3 months. **And the Children & Teen Bereavement
  stream gates on *"any child and/or teen who is anticipating or has already experienced the loss of
  a loved one due to death within the last five years and lives in Simcoe County"* — grief-only,
  precisely the title-vs-eligibility trap ADJ-13 predicted in advance.** The merger is also confirmed
  live on its homepage (*"the 2024 merger of Hospice Simcoe and Seasons Centre for Grieving Children
  (now Hospice Simcoe-Seasons Centre)"*) — do not model Seasons Centre separately.
- **Hospice Georgian Triangle — OUT** on its own prose.

**Net for the hospice axis: 1 SHIP (Matthews House Memory Care), 4 OUT, 0 unresolved.** An axis that
was zero-coverage two loops ago is now fully dispositioned with every organisation's own prose read.

**⚠ The owner flag stays in the final report even though it resolved.** The ruling excluded four real
hospices **on scope, not on quality**, and that is a judgement the owner should see stated rather
than discover in a disposition table.
