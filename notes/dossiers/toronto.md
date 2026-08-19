# Toronto — evidence dossier (W0 Part 2 retro sweep, 2026-08-18; row build 2026-08-19)

**Status: SWEPT, CONVERGED, CORRECTIONS LIVE, and the ROW BUILD IS COMMITTED (2026-08-19,
`291dae1`) — awaiting its golden gate.** §8 below records what the build shipped and what it
deliberately deferred. The original 2026-08-18 status text is kept beneath for provenance:
the sweep session hit its monthly API spend limit partway through the build; the build was
completed the next day from the committed pool.

Pool: `notes/w0p2_pool/` (1.1 MB, uncurated, with hunt records).

---

## 0. The headline

| | |
|---|---|
| Modalities run | **6 measured + 1 gap-fill + adversarial critic** |
| Agents | 8 finders + 12 declared sub-agents + 1 Fable critic = **21** |
| Tool calls (self-reported, comparable to E0c/E0d) | **~800** |
| Candidates surfaced | **150+** across the seven files (not consolidated into a register — see §6) |
| Row corrections shipped | **5** (`9717b93`), core byte-identical |
| New rows built | **0** — the build was cut off by the spend limit |
| Critic verdict | **CONVERGED on breadth: 0 evidence-complete new shippable rows, against a ≤2 bar** |
| Coverage cells settled | `home_accessibility_repair` (absence) · `homemaking_support` · `residential_care_subsidy` · `community_info_211` · `discretionary_health_benefits` · `smartstart_or_child_access` · `respite_provider` (absence) · `cmsm_social_services_office` · `snow_or_yard_assistance` (absence) |

**Toronto had 37 local rows against Halton's 83 at the bar.** This sweep found the gap is real and
large — but its most valuable output is not the new rows. It is what was WRONG in the rows we ship.

---

## 1. ⏰ The finding with a date on it

**`prog_toronto_fair_pass` was 13 days from being wrong**, and our own row had predicted it.

The Fair Pass TTC Monthly Pass is discontinued **2026-08-31**; from **2026-09-01** monthly fare
capping replaces it — free rides after **47 paid trips** in a calendar month on the same PRESTO
card, mobile wallet, Interac debit or credit card. Verified directly at ttc.ca by the orchestrator
and independently re-verified by the critic. Our row told families "about 36% off single rides and
**21% off the monthly pass**". The single-fare discount survives.

**The row's own notes already read "Sept 2026 TTC fare-capping change."** Someone recorded the
trigger; it never reached the served prose. That is the argument for E2's scheduled refresh
triggers reduced to one example: **a note in a field nobody serves is not a plan.**

**The knock-on nobody else caught (critic §1.6):** TESS Medical Transportation caps reimbursement
at "the Cost of TTC Monthly Pass" — a fare product that ceases to exist on 2026-08-31. The cap's
denominator is being retired and the City will have to re-denominate it. Refresh trigger, Sept 2026.

---

## 2. What verification changed — in BOTH directions

W0 Part 1's finding 2 says expect ~25% of a backlog to be refuted. Toronto shows the mirror image
is just as real: **a finder's "correction" can be a correction to the world, not to us**, and
applying it blind damages a correct row.

### 2a. Corrections that were REAL and shipped (`9717b93`)
| row | what changed |
|---|---|
| `prog_toronto_fair_pass` | monthly pass gone 2026-08-31 → fare capping at 47 trips; eligibility review restarted 2026-08-01; LIM-AT thresholds $22,691 / $32,090 |
| `prog_toronto_cohb` | **allocation cut ~80%** — $38M (2024) → $19.75M (2025) → **$7.95M (2026)**, ~40 more households to March 2026. We were presenting an open door; it is referral-only and largely committed |
| `prog_toronto_public_health_dental` | repointed off a child page (mod. 2024-07-12, pre-CDCP) onto the parent (mod. 2026-02-12): **TPH now accepts adults 18–64 under the Canadian Dental Care Plan**, free under $70,000. The City's own two pages contradict each other |
| `prog_toronto_rent_bank` | URL repoint — toronto.ca moved its entire housing IA |
| `prog_toronto_property_tax_relief` | 2026 cap $62,000 confirmed; deadline 2026-11-02 |
| `loc_lumenus_griffin` | renamed to Lumenus Community Support Network (LCSN); Griffin kept in the name because families and clinicians will say Griffin for years |
| `loc_rygiel_supports` | **a flat error of ours**: respiteservices.com was hosted by **Geneva Centre**, not Rygiel. Rygiel is the surviving HAMILTON host — which is exactly why Hamilton families still have a respite route and Toronto families do not |

### 2b. "Corrections" that did NOT apply — our row was already right
- **Welcome Policy amounts.** Flagged as risen to $683.04 / $314.60. We already carry ~$683 / ~$314. No edit.
- **TTC Support Person Card link rot.** Our stored URL returns **200, no redirect**; so does the
  stored application PDF. The rot is on TTC's own index page. No edit.
- **Lumenus URL.** The "correct" URL offered 301s **to** the one we already store. No edit.
- **Christian Horizons → Karis rename.** Already carried, with the former name in `short_name`.
- **respiteservices.com wind-down.** Already in our notes since June — with the wrong host attributed.

### 2c. Corrections OF corrections — the critic reversing a finder
- **⚑ ODSP Employment Supports (critic §1.1).** Toronto's finder said Halton's "the four-provider
  ODSP-ES model is retired" does not hold, because the MCCSS ODSP-ES directives are live and were
  updated 2026-03-10, and recommended re-opening Halton's row. **The critic settled it and the
  finder was over-reading**: the directives collection page carries a scope banner the finder never
  captured — *"These directives are only for First Nations sites providing ODSP employment
  supports. If you are a person with a disability looking for a job or to develop new skills,
  contact Employment Ontario."* Both areas were half right. **Halton's row stands.** The precise
  encoding is: ODSP-ES continues only at First Nations delivery sites; everyone else → Employment
  Ontario (WCG Services SSM in Toronto, 1-888-353-8140). ⚠ Not yet applied — `prog_odsp_employment`
  is a provincial row and renders into CORE, so editing it converts this batch from a narrow gate
  to a full one. Deliberately deferred to the build session that runs the gate.
- **⚑ The stale-directive warning was INVERTED (critic §1.4).** A finder warned that the City's
  Mandatory/Discretionary and Temporary Care Assistance directives date from October 2018 and that
  "every dollar figure must be re-verified" as almost certainly superseded. Spot-checked against
  the provincial directives: **$274 first child / $224 each additional (TCA) and $84/month per
  guide dog are CURRENT.** The 2018 dates reflect the OW rate freeze the same finder quoted — the
  pages are old because the rates are frozen, not because the figures drifted. Verification posture
  for the build: check per figure, but **expect confirmation, not correction**.
- **The Toronto Renovates evidence needed re-labelling (critic §1.2).** Three finders deferred the
  City's 311 article as "JS-only, NEEDS BROWSER". In a real browser it renders a complete page —
  the generic homeowners page. **The article is deleted, not blocked**, and the router falls back.
  The absence still stands on four independent legs, but the strongest sentence ("…not expected to
  be reactivated") **must ship as a dated archival statement**, not as a live City quote.

---

## 3. Verified absences (each a grid disposition, with the method named)

1. **`home_accessibility_repair` — Toronto has NO municipal home-modification programme.**
   Toronto Renovates was Toronto's Ontario Renovates delivery; intake was suspended January 2019
   and the programme was discontinued c. March 2024 for insufficient provincial funding. Four legs:
   a live 301 off the programme URL · a **Wayback CDX timeline** (200 through 2023-06-14 → 302 on
   2024-02-04 → 301 from 2024-09-27) · the successor page (mod. 2026-03-23) enumerating homeowner
   supports with no repair programme · the City's own 311 wording, now archival.
   **⚠ This is a live failure moment: third-party directories still list it, so a Toronto family is
   currently being sent to a dead programme by everyone except us.** The honest answer routes to
   March of Dimes' provincial HVMP, Housing Help Centres, and the Hardship Fund / TESS device route.
   **Cross-jurisdiction asymmetry worth carrying explicitly:** Halton and Hamilton DO still run
   Ontario Renovates. "Your municipality has a renovation grant" is wrong in Toronto specifically.
2. **`respite_provider` — Toronto's respite-matching registry has no successor host.**
   respiteservices.com ceased **2025-04-01** when Geneva Centre gave up the owner-host role. The
   closure notice names **17 surviving regional hosts and Toronto is not among them** — the one
   city whose host quit is the one city with no fallback. `supportyourway.ca` fails TLS even in a
   real browser. **Surrey Place's own current referral list (dated 2025-10-01) still sends Toronto
   families to CHAP via respiteservices.com, 416-322-6317 ext. 1** — dead since April 2025.
   **Phrasing requirement (critic §1.7):** the notice says "alternative solutions are being
   explored", so ship this as "no successor host **as of 2026-08**" with a refresh trigger, not as
   a permanent state. The funded respite capacity that survives is agency-by-agency — the DSO's own
   Respite/Caregiver Support category names 12 agencies, four of which we do not carry.
3. **`snow_or_yard_assistance` — the separate assistance programme no longer exists**, replaced by
   universal citywide clearing: *"…without the need for a separate assistance program"* (mod.
   2026-07-16). ~98% of sidewalks now cleared by City operations.
4. **Sedation dentistry** — an exact-phrase query across the whole community index returns zero
   records region-wide. Stated precisely as an absence *in the index*.

---

## 4. The best structural fact the sweep produced

**The City of Toronto's own benefits picker enumerates 41 programmes, and its own "People with a
Disability" filter returns 6.** Read in a browser by the orchestrator; the listings are
client-rendered and invisible to every fetch-only agent.

Excluded by the City's own tag: Fair Pass (which has an explicit ODSP stream), the Hardship Fund,
the Special Diet Allowance, Medical Transportation, property-tax relief (which has a disability
route), and the Welcome Policy.

Two consequences: **never use a municipality's own disability tag as a scope filter** — it is the
title-vs-eligibility trap one layer up, at the tag; and a caregiver using the City's own tool,
correctly, is shown roughly a third of the City benefits that apply to them. That is the product
thesis stated by the source itself.

---

## 5. The candidate layers found, not yet built

Not rows yet. Listed so the build session starts from evidence, not from a search.

- **The City's discretionary-benefit menu is ~12 items and we carry it as one row.** Guide Dog
  Benefit · Special Diet Allowance · Medical Transportation · dental and dentures · eyeglasses ·
  medication · health-related supports from other sources · extended health on leaving OW ·
  funeral and burial (Halton ships the equivalent — a straight symmetry gap) · a **free portable
  air conditioner**, installed, once per four years, intake **May 1 – July 31** (⚠ closed today;
  reopens ~May 2027 — critic §1.8) · plus item-level caps and named exclusions. Governing quote:
  *"Discretionary benefits extend to both Ontario Works and ODSP recipients."*
  **Depth on the Guide Dog Benefit (critic §1.5, nobody else caught it):** the "certified by an
  accredited training facility" gate was **ruled discriminatory by the HRTO and upheld by the
  Divisional Court on 2024-07-18**, and is still enforced. An owner-trained service dog is common
  in our population; the honest answer is two-layered.
- **The DSO Toronto Region agency list — 37 agencies with the DSO's own service categorisation,
  23 not carried.** Recovered from a 2021 Wayback capture after `dsotoronto.ca` began 303-ing into
  a Surrey Place 404. ⚠ A lead list, not a 2026 roster: a liveness sweep found Goodwill Toronto and
  Participation House Toronto not resolving and Surex's domain now a squatter's page.
- **Municipal programmes with quoted eligibility**: Homemakers and Nurses Services (18+, *"physical
  disability or mental condition that a physician confirms, in writing, is not expected to
  improve"*, 416-392-8579 — fills `homemaking_support`, and it sits under a `/seniors-services/`
  URL, which is why every disability-shaped crawl misses it) · Every Child Belongs · Wheel-Trans
  Travel Training · Toronto Community Crisis Service (16+, 24/7, dial 211, city-wide since
  2024-09-26) · Habitat Services (settles `residential_care_subsidy`; ODSP tenants $543.30/mo).
- **The AIS operational layer we do not carry**: annual membership renewal, a **four-week lead time
  before registration**, inclusive-support-worker caps (two weeks per child for camp, one activity
  per season, unavailable where 1:1 personal/behavioural/medical support is needed).
- **Providers**: ARCH Disability Law Centre (we carry six general legal clinics and not the
  province's disability specialty clinic) · Cota · WoodGreen · JVS Toronto · SAAAC · Strides
  Toronto · Bob Rumball (no Deaf-serving org is carried at all) · CILT/Direct Funding/ASAC ·
  Canadian Helen Keller Centre · Variety Village · PACE Independent Living.
- **Benefit rows found only inside a hospital resource guide**: Easter Seals Incontinence Supplies
  Grant (quoted eligibility, ages 3–18, $400/$900/$500 by level) · SMILE Canada Accessibility Fund
  (household income ≤$70,000, age ≤30) · Holland Bloorview Family Support Fund.

---

## 6. What is NOT done, and why

- **No new rows were built.** The session hit its monthly API spend limit during the build.
- **The consolidated candidate register is PARTIAL** — `notes/w0p2_pool/toronto_pool_PARTIAL.csv`,
  **198 candidates** with proposed dispositions (60 SHIP · 53 NEEDS-VERIFICATION · 42 DEPTH ·
  24 OUT-OF-SCOPE · 16 ABSENCE · 3 PHONE), of which **36 were found independently by two or more
  modalities**. It covers modalities 01–04 only; **05 news, 06 snowball, 07 gapfill and 08 critic
  are not folded in yet.** The full pool is committed alongside it, so the remainder is
  re-derivable — which is the property runbook v1.12 exists to guarantee.
- **No golden gate was run** — it is a paid stop point and needs owner approval and budget.
- **Four categories have zero coverage across every file** and W1/W2 should assign them explicitly
  (critic §3.5): **Indigenous-specific services** (nothing on Native Child and Family Services,
  Anishnawbe Health, 2-Spirits beyond a TCCS partner mention), the **francophone axis**, **EarlyON
  specialized developmental streams**, and the fee-for-service DS agency MyMaps layer.
- **SickKids and CAMH family-resource guides remain formally unswept.** Holland Bloorview's
  equivalent alone produced two shippable benefit rows, so these are the highest-yield remaining
  surface.
- **Still unlocated:** the Front/Side Door garbage collection eligibility prose — the KB id every
  finder carried renders a *different* article ("Report Missed Waste Collection"). One 311 call
  closes it. → phone ledger.

---

## 7. Timings and cost (input to E2's capacity model and to the plan's retro estimate)

| | |
|---|---|
| Wall clock, sweep start → critic verdict | ~2h15m |
| Tool calls, self-reported across all agents | **~800** |
| Against E0c's full-area baseline (2,715 tool calls) | **~29%** |
| The plan's ASSUMED retro cost | 40–50% of an area |
| Circuit breaker (>2× the assumption) | not tripped — **measured cost is BELOW the assumption** |

**⚠ Read that number with its caveat.** It is partly a BOUND, not an efficiency: four finders hit
the WebSearch 200-call ceiling and named work they never reached. The gap-filler recovered most of
that list on a fresh budget, but "cheap" here partly means "truncated". The critic's convergence
verdict is the load-bearing evidence that the sweep was nonetheless complete on breadth — not the
tool-call count.

**Measured, and it settles a question E0d could not:** the WebSearch 200 ceiling is **per
agent-tree, not session-wide**. Four finders reported exhaustion; the orchestrator searched
successfully afterwards and a freshly-launched agent had a full budget. **An agent shares its
budget with its own sub-agents** — so a finder spawning two sub-agents splits one budget three ways.

---

## 8. The row build (2026-08-19, commit `291dae1`) — what shipped and what moved

**37 local rows → 58** (13 programs → 26; 24 resources → 31), plus one CORE row (SMILE Canada,
federal), 9 depth edits, Toronto's grid written 1/28 → **28/28**, scenarios 62–63, and 4 phone-ledger
lines. Toronto slice 24,692 → **39,384 tokens** (49% of the 80K trigger); core +935 (SMILE).

**Verification moved facts AGAIN — Part 1 finding 2 held at every layer** (full record:
`notes/w0p2_pool/verify_toronto_V1.md` / `verify_toronto_V3.md`):
- The governing discretionary-benefits quote **is not on the page**. The real sentence is a closed
  door ("can only be granted to persons in receipt of OW or ODSP") — non-recipients route to the
  Hardship Fund. Guide Dog and Medical Transportation are **mandatory** benefits, not discretion,
  so refusals are appealable (416-397-0292).
- The air-conditioner conflict was **two different programmes**: TESS Cooling Devices (medical,
  shipped) vs the Air Conditioner Assistance Program (65+/pregnancy, rejected).
- The Snoezelen room has been **closed since August 2025**; the sweep had it bookable.
- Broadview's ODSP-gated streams are **developmental-disability streams** — the README's
  serious-mental-illness framing conflated two ladders. The Access Point's published gate
  ("serious and persistent mental health concerns") settles the cluster: Neighbours and LOFT in,
  **A-Way and Fresh Start rejected on scope** (owner check flagged in V3 §D4/D5).
- SMILE Canada is **Canada-wide by its own prose** → core/federal, not a Toronto slice row.
- `camp_subsidy` closed as predicted: the Welcome Policy credit **explicitly covers camps**
  (verified live; page mod. 2026-06-24) — the subsidy is Welcome Policy, the support is AIS.
- Surrey Place relaunched its site; old deep links 404 with a "page may have moved" banner. The
  SmartStart-Hub-is-Surrey-Place mapping is now **confirmed on a loaded surreyplace.ca page**;
  `loc_dso_toronto`'s URL repointed to the new location.

**Deliberately deferred to the follow-on batch** (the V2 providers verifier was cut off by the
monthly spend limit; its partial file is committed):
- The provider cluster: ARCH, Cota, WoodGreen, JVS, SAAAC, Strides, Bob Rumball, CILT (+ the
  Direct Funding program question), Canadian Helen Keller Centre, Variety Village, PACE.
- The DSO 2021 list's 23-agency liveness triage and the 4 uncarried DSO respite agencies.
- The three specialized child-care settings not carried (Centennial · Silver Creek · Yes I Can —
  CORRECTED 2026-08-19: they are Specialized Child Care Programs, not ECB deliverers; the City
  publishes no ECB deliverer list, and the per-centre registry page names each centre's assigned
  ECB consultant with a direct phone).
- The SickKids and CAMH family-resource guides (3-for-3 shippable rate on Bloorview's guide makes
  these the highest-yield remaining Toronto surface).

**Gate consequence:** the batch contains CORE edits (the deferred ODSP-ES encoding `1498e4e`,
the SMILE row, a Special Diet depth note) → **FULL gate**, batched exactly as V3 recommended so
one full gate covers all core work. Not yet run — paid stop point.
