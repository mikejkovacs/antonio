# Ottawa — adversarial critic pass 1 (16_critic)

Freeze hash `ec08e011cc86` verified at start AND at end of pass (2026-08-21). Pool did not move.

## Verdict

Shippable finds: **2 by root cause, 4–5 at row grain** (one new service + one designation
correction-set touching O075, O299 and the O282 EDIT text; the ESDC-navigation staleness trigger
is amendment-grade on O394). Leads (real but not yet evidenced): **4**.
Acceptance threshold (≤2 shippable): **NOT MET at strict row counting — and the row count is not
the binding problem.** The binding problem is the loop audit: the v2 register is not a faithful
record of the sweep (two whole pass-2/3 files invisible, incl. 17 ratified SHIP-row corrections),
so any subset selection or verification run on it today operates on corrupted inputs. Reconcile
the register against the pass-2/3 corpus BEFORE dispositioning my finds — several of them the
loop already paid to find once.

## Shippable finds

### ABLE2 — Funding Brokerage (service missing from both carried ABLE2 rows O175/O457)
- **What it is:** administration of a family's individualized-funding contracts — quoted:
  "Administering Individualized Funding Contracts (ex. Special Services at Home, Passport
  funding, Autism Grant)" — expense claims, receipt tracking, government filings, accounting
  guidance, so families avoid direct funder audits.
- **Who runs it:** ABLE2 (formerly Citizen Advocacy Ottawa), charity. Ottawa + Champlain region
  (per pool O110's quoted catchment for ABLE2 programs).
- **Disability hook:** eligibility runs through holding SSAH / Passport / OAP funding — the
  in-population funding streams by definition.
- **Cost:** quoted: "A 10% administrative fee is charged for the Funding Brokerage service."
- **How to apply:** info@able2.org / 613-761-9522.
- **URLs:** https://able2.org/ (LOADED-OK; homepage nav lists "Funding Brokerage");
  https://able2.org/programs/funding-brokerage/ (LOADED-OK via WebFetch; quotes above from body).
  Note https://able2.org/programs-services/ → 404 (wrong guessed path, recorded).
- **Currency evidence:** live page read 2026-08-21; program named in current site nav.
- **Confidence:** high on existence/terms; a verifier should confirm the exact page path serves
  the same body to a second client.
- **Modality + provenance:** critic pass — surfaced by testing O394's provider set for the
  "wrong-kind-of-body" refutation class; found on ABLE2's own nav.
- **Already carried?** `grep -i brokerage` on pool → only CMHA (O072) and SCS justice (O338);
  neither ABLE2 row (O175/O457) mentions it. `grep -i "funding brokerage" data/*.csv` → 0.
- **Why it matters beyond the row:** with O072 and O338 this is the THIRD fiscal-intermediary
  service in one area — see the proposed new axis in 16_critic_hunt.md.

### Correction-set — FLSA designation facts missing from SHIP rows (O. Reg. 398/93, verified IN FORCE today via e-Laws REST)
The pool's designated-agency enumeration (08_axes_a → O282) claimed a complete set of six, was
refuted once by the v2 backend (item 7, Andrew Fleck), and **is refuted again by this pass**:
- **O075 (SHIP), Personal Choice Independent Living.** Regulation, quoted: item 168 — "Personal
  Choice Independent Living/Choix personnel Vie autonome in Ottawa, but only in respect of
  supportive housing services, attendant care services and case co-ordination programs at the
  Bronson Avenue site, carried out on behalf of the Ministry of Health and Long-Term Care."
  Pool O075 carries **no designation mention** (grep FLSA/designat/398 → 0 on the row). The
  designated scope is exactly the services the row ships, at the address the row carries
  (520 Bronson Ave) — a francophone family has a statutory right to French service there.
- **O299 (SHIP), Meals on Wheels Ottawa.** Regulation, quoted: item 148.1 — "Meals on Wheels /
  La Popote Roulante Ottawa in respect of the programs carried out on behalf of the Ministry of
  Health." Pool O299 carries no designation mention.
- **O282 (EDIT) text is still wrong as amended**: "the complete set … is exactly [seven]" —
  my enumeration of the full regulation (all Ottawa-token items, method in hunt record) shows at
  minimum items 168 and 148.1 also carry disability-programmatic hooks, and ~15+ pool-carried
  bodies appear in the regulation with scoped designations (CAS O228 item 68, YSB O229 item 215,
  EORC O018 item 98.1, WOCRC O019/O313 item 213 (scoped, excludes Chrysalis House shelter),
  CSC Vanier O109 item 44, Royal Ottawa O232/O280 item 180 incl. the St-Bonaventure youth
  day-treatment MCSS scope, Montfort item 131, TOH item 164 General Campus only…).
  **The fix is structural, not another completeness claim** — see Structural criticism S-2.

### Amendment-grade — O394 (DTC/RDSP absence) gains a dated staleness trigger
O394 SURVIVED three adversarial probes this pass (ABLE2, EBO-francophone side, VPR — details in
hunt record); the absence is genuinely well-founded today. But ESDC's **Disability Benefits
Navigation** funding call (Social Development Partnerships Program – Disability) has an
application period **2026-08-19 → 2026-10-08**, funding "not-for-profit organizations that have
an established disability benefits navigation service" up to $1M/2yr, explicitly for DTC/CDB and
other benefits navigation (canada.ca page read via r.jina.ai 2026-08-21). Funded navigators will
exist within months, possibly Ottawa-serving. **Attach an event trigger to O394: re-check when
DBN grants are announced (~late 2026).** This is the Layer-1 freshness-commitment shape, recorded
at authoring time instead of being discovered stale.

## Leads

1. **Roberts/Smart Centre (O429) may be O. Reg. 398/93 item 161** — "Ottawa-Carleton Regional
   Residential Treatment Centre in respect of the programs carried out on behalf of the Ministry
   of Community and Social Services." Identity plausible (Ottawa's regional children's
   residential treatment centre) but NOT established this pass. Settle by corporate-name check
   (CRA charity register / the children's-residence licence register already enumerated by
   `_subagent_p2_registers_institutions.md`, which carries Roberts/Smart's $1,207,800 MCCSS line).
2. **Interprovincial funding portability** — the pool carries a Gatineau-based provider serving
   Ottawa (Coeur Ouvert, 13_pass2) and MFS-NCR serves both sides of the river, but nothing in
   the pool answers "can an Ottawa family spend Passport/SSAH/OAP money at a Gatineau provider,
   and what does OHIP cover there?" For the largest bilingual border city this WILL come up in
   real conversations; a wrong plausible answer ("use the closer francophone provider in Hull")
   is exactly the failure class the critic brief names. Needs a policy read (Passport admissible
   expenses, OAP provider rules), not a provider sweep. Not evidenced as a row; flagged as a
   structural lead + proposed axis.
3. **Item 95.1, "Counselling and Family Service Ottawa … Community Integration Program"** — FSO's
   current site (85-page sitemap + support-programs page, enumerated 2026-08-21) lists NO such
   program; this looks like designation-lag (the OCTC class), not a live find. Recorded so nobody
   re-finds it as a candidate; also note FSO's services page currently exposes "Test education" /
   "Testing New Program" stub entries — a currency caution for anything read from that surface.
4. **The pass-2/3 dropped candidates** (Ottawa Share Community Program; Ancoura; QCH Mental
   Health Program incl. the crisis-line digit conflict; Locomotor/TOHRC; St Mary's Home; Terrace
   Youth; PSO; CAPSA; SCS Summer Camps List 2026 with ~20 un-registered camp names) — these are
   NOT my finds; they are finished finder work the register lost. Counted under Loop audit; they
   must be recovered by reconciliation, not re-found by another sweep.

## Structural criticisms

### S-1 🔴 The register-ingest layer is STILL dropping finished work after the method-125 fix — and under a budget-breach subset this is the costliest possible place to lose it
Evidence in Loop audit LA-1..LA-4: `_subagent_p13a_corroborate.md` (88 KB, 17/17 SHIP proposals
CORROBORATED-WITH-CORRECTION) contributed zero register content beyond its one cross-cutting
finding; `_subagent_p3b_earlyon_esante.md` (18 KB, Opus) contributed zero rows. Ship-changing
corrections are absent from the exact SHIP rows they correct (O107 "current clients only", O102
dead .ca domain, O172 SmartStart naming). Because Ottawa will ship a SUBSET (~212 of ~430
shippable), the subset SELECTION itself will be made from rows missing their corrections — a
structural error that survives subsetting by construction. **Re-run register↔corpus
reconciliation over the pass-2/3 heading shapes before the verify step prices anything.**

### S-2 FLSA designation is a per-row FIELD, not a six-row set — and the enumeration methodology guarantees under-counting
Two refutations of the same "complete set" claim, by two different actors, from the same document
the first finder read in full, prove the failure is methodological: filtering ~215 items by
"disability-programmatic hook" at read time silently drops agencies whose hook is only visible to
someone holding the pool (PCIL was already a pool SHIP row when the axis pass ran). The durable
fix, which transfers to every future francophone-designated area: **when authoring any row for an
area under O. Reg. 272/25, run the row's organisation against O. Reg. 398/93 via the e-Laws REST
endpoint (two calls, zero search) and record designation + its program scope as a field.**
Designation-lag cuts the other way too (item 162 OCTC, item 95.1 FSO): a designation hit is a
claim about a legal name at designation time, not proof the program still runs.

### S-3 Subset selection needs a spine-first rule the budget projection cannot see
`w1_slice_budget_projection.md` prices rows as fungible at ~763 tok/row. They are not: the pool
contains a small, cheap spine whose loss corrupts every surviving row — kind=correction (36),
interaction (3), absence (43), and the routing/alias rows (O002's three-names-one-door alias set,
O153 "613-748-5899 MUST NOT SHIP", O194 designation instrument, O172+SmartStart naming, AccessMHA
/ 1Call1Click doors, the two-hop Passport route in O001). **Rule: corrections, interactions,
absences, and routing-door rows ship unconditionally; the row cut falls only on leaf providers.**
Otherwise the subset optimises tokens by deleting exactly the knowledge that makes the remaining
rows safe.

### S-4 The interprovincial boundary is the one Ottawa-specific axis nobody swept
Detailed as Lead 2. Ottawa is the only current or planned area where a provincial border runs
through the service landscape; the pool's only Quebec-aware rows are incidental (NCR-named orgs,
one Gatineau-based provider). Propose exporting a **borderland axis** to `00_category_axes.md`
(also bites future Cornwall/Akwesasne-adjacent and Manitoba-border areas).

### S-5 Reassurances, stated so they are not re-litigated
- **The francophone axis IS treated as a parallel system, not French-labelled rows**: ~65
  francophone-flavoured rows with NO adverse disposition/confidence skew vs the pool (SHIP 23%
  vs 18%, high-conf 52% vs 46%); the designation instrument itself is a row (O194); both French
  boards' SEACs swept; designation checked against the regulation, not inferred from French pages.
  I verified BOTH instruments live via e-Laws REST 2026-08-21: O. Reg. 272/25 Table item 2 =
  "City of Ottawa / All", and O. Reg. 398/93 in force with amendments through O. Reg. 533/24.
- **The dsontario.ca "Ottawa Area" two-line grain weakness contaminated nothing**: zero of the 43
  absence rows cite dsontario as a leg (checked programmatically).
- **The 211-skins single-witness problem DID land in v2** (re-scored corroborations, e.g. O002) —
  the one part of p13a the backend ingested.
- **Ottawa's vulnerable-person registry situation is real, not a sweep artifact**: I checked the
  Waterloo-refutation route — vulnerablepersonsregistry.ca partner communities are Bradford West
  Gwillimbury/Innisfil, Brantford, Guelph, Stratford, Waterloo Region; Ottawa is NOT one. The
  only Ottawa registry is the PAID MedicAlert Connect Protect ($129.99/yr + $75 activation),
  already carried with first-party pricing.

## Loop audit

Method: counted register rows attributable (modality+provenance) to each of the 31 finder files,
then read the zero- and low-contribution files and grepped their named candidates against the
frozen v2 register. This is the method-item-125 failure mode, and **it is still happening after
the extractor fix** — the fix caught pass-1 shapes; the pass-2/3 sub-agent files have new shapes.

### LA-1 🔴 `_subagent_p13a_corroborate.md` (88 KB) is INVISIBLE in the v2 register — 17 ratified corrections never landed
The file's verdict table: **17/17 = CORROBORATED-WITH-CORRECTION**, 0 clean. The register carries
ZERO rows or annotations from it (grep `p13a` → 0). Its cross-cutting finding (211 skins = one
dataset) DID reach v2 (quoted in O002's rationale), which will make the file look ingested to a
spot-check — but the per-row payloads did not:
- **O107 (SHIP)**: p13a measured the Horizons camp is **"for current clients" only** (two dated
  witnesses). Register row carries no trace (`current client` → 0 hits). Ships a closed door.
- **O102 (SHIP)**: p13a measured `miracleleagueofottawa.ca` lapsed ~Oct 2023 and now serves an
  unrelated home-decor site behind a 200; live domain is `.com`. Register row: `urls = "not
  stated"`, no correction. Ships a wrong-or-empty URL on a SHIP row.
- **O172 (SHIP)**: p13a measured CHEO Access Team **is Ottawa's SmartStart Hub** (its own H1),
  and `data/` carries SmartStart rows for Peel + Hamilton. Register: `smartstart` → **0 hits in
  the whole 504-row pool**. Ottawa would ship as the only covered area whose hub is not findable
  under the name the project uses everywhere else.
- Same class for the other 14 (O075 O076 O085 O154 O162 O174 O210 O247 O260 O283 O285 O299 O313
  O322): e.g. O299 lacks p13a's five-operator Meals-on-Wheels set incl. Kosher MOW (JFS Ottawa).
- p13a's "genuinely new" tail also never landed: **SCS Summer Camps List 2026** (dated 2026-02-27,
  ~30 specialised camps, ~20 names absent from the register — Learn2ABA, CORE Learning Centre,
  Destiny's Way grep 0-or-mention-only), **caredove.com/champlaincss** booking front-end (1
  incidental mention only), **Groupe Action attendant care** (excluded later by 13_pass2 on
  eligibility — that one is fine).

### LA-2 🔴 `_subagent_p3b_earlyon_esante.md` (18 KB, an Opus pass-3 sub-agent) contributed ZERO register rows
It contains: the ⭐ provincial EarlyON ArcGIS feature service (first-party TBS-owned,
`lastEditDate` 2026-08-21 — the EarlyON source of record superseding the uOttawa layer), four
first-party data defects (incl. the Province's official map 404ing Inuuqatigiit's URL), a
register upgrade recommendation (O205 → SHIP-eligible; the frozen O205 is still LEAD — the
separate AMEND-O205 row O490 came from p13b, not from this evidence), the two-closures
hypothesis (OCSB Jeanne d'Arc + Charlemagne), and four verified absences. None of it is in the
register. The infrastructure finding also matters beyond Ottawa (every future area's EarlyON
currency) and will be lost with the file.

### LA-3 Named NEW candidates written up in full block format and absent from the v2 register
- **Ottawa Share Community Program** (13_pass2 — full block: 18+ DD day programme + vocational
  placements, ASL, Manotick/S River Dr, record verified 2026-08-06). grep → 0.
- **Ancoura Residential Mental Health Program** (13_pass2 — full block with the long exclusionary
  eligibility quoted). grep → 0.
- **QCH Mental Health Program** (p2_registers_institutions — complete finder-format block, NEW
  after de-dup, incl. the crisis-line one-digit discrepancy vs Montfort: QCH publishes
  1-866-**966**-0991, Montfort 1-866-**996**-0991 — a flagged safety-relevant conflict now
  recorded nowhere). grep Queensway → 0 relevant rows.
- **Locomotor Outpatient Services (TOHRC)** + its enumerated sibling specialty services
  (p2_registers_institutions, medium confidence). grep → 0.
- Lead-grade names recorded for the verifier and also absent: Terrace Youth Residential Services
  (HTTP 526 unresolved), St Mary's Home (hook unestablished, $1,026,311 MCCSS line), PSO, CAPSA,
  Storey Homes / Camey / Kom's Kids Kare. The register ingests leads as rows (99 lead rows), so
  these are drops, not filtering.
- **NEADS** (13_pass2) — national grain, finder itself said not an Ottawa-local row; not a drop.

### LA-4 The v2 "rebuilt" register's coverage of pass-2/3 files is systematically thinner
Rows attributable: pass-1 files 18–84 rows each; pass-2/3: 11_pass2_gapfill **2**, 12_pass2_angles
**7**, 13_pass2_index_snowball **13** (from a 90 KB file whose own summary names 12 bodies from
the 211north diff), 14_pass3_named_gaps **7**, p13a **0**, p3b **0**, p2_snippets **4** (60 KB).
Some of this is legitimately corroboration-not-candidates, but LA-1/2/3 prove at least part of it
is drop, not judgment. **The register-vs-corpus reconciliation should be re-run with the
pass-2/3 heading shapes before anything ships.**

### LA-5 Amendment-row check (the transposed-ids class): PASS
All 9 AMEND-* dispositions (O423→O060, O484→O013, O485→O091, O486→O209, O487→O214, O488→O256,
O489→O243, O490→O205, O491→O257) point at existing targets whose names match the amendment's
subject. No transposition found.

## Category-axis coverage

Every axis in `00_category_axes.md` was checked against BOTH the finder corpus (assigned section)
and the v2 register (row representation). **Zero-coverage axes: NONE.**

| axis | finder file | rows in pool |
|---|---|---|
| Indigenous-specific | 08_axes_a Axis 1 (+ _subagent_p2_oac_earlyon full own-site depth) | candidates + grained absences (O260, O263–O274) |
| Francophone | 08_axes_a Axis 2 (+ _subagent_p2_catalogue_french, _subagent_french_tree) | ~65 rows, O194 instrument row |
| EarlyON developmental streams | 08_axes_a Axis 3 (+ p3b — but p3b unregistered, see LA-2) | 18 rows |
| Fee-for-service layer | 08_axes_a Axis 4 | 12 rows |
| Epilepsy / condition assoc. | 08_axes_a Axis 5 | 2 rows |
| Home-delivered meals | 08_axes_a Axis 6 | 8 rows incl. O299 + O302 absence |
| SEAC rosters | 09_axes_b Axis 1 — all four boards (OCDSB, OCSB, CEPEO, CECCE) | 25 rows |
| Volunteer transport | 09_axes_b Axis 2 | 10 rows |
| Adapted sport & rec | 09_axes_b Axis 3 | 12 rows |
| Hospice-palliative <65 | 09_axes_b Axis 4 | 10 rows |
| Sexuality & relationships | 09_axes_b Axis 5 + dedicated sub-file (own-site leg per stigmatised rule) | 9 rows incl. O334/O335 |
| Justice involvement | 09_axes_b Axis 6 + dedicated sub-file | 35 rows |
| Emergency-services registries | 10_axes_c Axis 1 | Connect Protect + O393 absence |
| DTC / RDSP help | 10_axes_c Axis 2 | O394 absence (survived 3 critic probes) |
| Food security w/ hook | 10_axes_c Axis 3 | 4 rows |
| Service-dog orgs | 10_axes_c Axis 4 | 2 rows |
| Military-family / MFRC | 10_axes_c Axis 5 + _subagent_axis5_military | 12 rows incl. O358 |
| Institutions as provider surfaces | 10_axes_c Axis 6 + _subagent_axis6_institutions | 19+ rows (post-sec singletons unconverged, flagged by 13_pass2) |

**Two NEW axes proposed for export to `00_category_axes.md`** (rationale in hunt record):
1. **Funding-brokerage / fiscal-intermediary layer** — who holds and accounts for a family's
   Passport/SSAH/OAP dollars. Ottawa measured three (CMHA O072, SCS justice O338, ABLE2 —
   missed); it appears in no government index and the sweep only found instances by accident.
2. **Borderland / interprovincial bodies** — out-of-province providers serving the area, and the
   funding-portability rules that decide whether naming them helps or harms.
