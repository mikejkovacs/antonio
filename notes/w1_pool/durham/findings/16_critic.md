# Durham — adversarial critic pass 1 (16_critic)

## Verdict
Shippable finds (rows/facts the SWEEP missed in the world): **1**. Leads (real but not yet
evidenced): **3**.
Acceptance threshold (<=2 shippable): **MET on world-recall** — but that number is NOT the
headline and must not be read as convergence. The register is not a faithful record of the
sweep: my loop audit found **~20 named candidate blocks plus a 77-row second-priority table of
finished finder work absent from the frozen pool**, including the wave's flagship rural fact
(Brock hot-meals-Wednesdays-only) and a finder-confirmed catchment fix (Binnoojiiyag serves
Scugog Island). The area's convergence label must be judged against the CORPUS, not this
register, and the pool must be re-extracted before verification is planned from it.

Freeze: ec08e011cc86 verified before and after this pass. The pool did not move under me.

## Shippable finds

### Kinark Child and Family Services — the MCCSS LEAD AGENCY for child & youth mental health in Durham (a designation the pool does not carry)
- **What it is:** the ministry-appointed Lead Agency for Children and Youth Mental Health for
  the Durham service area (also York and Haliburton/Kawartha Lakes/Peterborough) — the
  coordinating tier over Durham's CYMH providers, not merely one provider among them.
- **Who runs it:** Kinark Child and Family Services — provincial-delivered-locally
  (MCCSS-appointed under the Roadmap to Wellness).
- **Which municipality/municipalities:** all eight (service-area designation).
- **Catchment:** in the source's words: Kinark "is the Lead Agency for Children and Youth
  Mental Health (CYMH) service providers in Durham region, York region, and Haliburton,
  Kawartha Lakes and Peterborough region, supporting the coordination of service delivery
  across community partners."
- **Disability hook:** children/youth with complex mental health needs; coordination of the
  CYMH sector the pool's D059 (Frontenac) and D063 (Kinark record) sit inside.
- **Ages:** children and youth (the pool's D063 211-record says "Up to 12 years of age" — the
  lead-agency role is not age-capped like that record).
- **Cost / value:** publicly funded services.
- **How to apply:** Durham office, Oshawa Centre, 419 King St W Suite 3550A, Oshawa; 905-668-2411.
- **URLs:** `https://www.kinark.on.ca/about-us/lead-agency/` — surfaced by WebSearch, not
  separately body-verified this pass · `https://leadagency.kinark.on.ca/` — same status.
  ⚠ Verifier: load both bodies (six-test bar); this find is the designation, which is stated on
  Kinark's own estate.
- **Contact:** 905-668-2411 (Durham office; matches the carried 211 record).
- **Currency evidence:** lead-agency pages live on Kinark's current estate (2026); verifier to
  capture a dated artifact.
- **Confidence:** high on the designation (Kinark's own site + the ministry lead-agency model);
  medium on operational detail.
- **Modality + provenance:** critic web check — "Kinark lead agency child youth mental health
  Durham" (Ontario appended).
- **Already carried?** repo carries `loc_kinark_central_east` (catchment-edit flagged by
  04_provlocal); the POOL carries D063 as a bare under-12 211 record and D059 Frontenac as a
  parallel provider. **The coordinating-tier designation appears nowhere in pool or repo notes
  for Durham.** It changes how every Durham CYMH answer routes (start at the lead agency's
  coordinated intake, not at whichever provider an index surfaces).

## Leads

1. **Bawaajigewin Aboriginal Community Circle** — Indigenous-led non-profit "for all Indigenous
   people in Durham Region"; incorporated 2015 out of Durham Community Health Centre
   consultations; 863 Glen St, Oshawa; info@bawaajigewin.ca; bawaajigewin.ca live with 2025
   programming. **Zero hits anywhere in the 47-file finder corpus.** Why not yet a find: its
   published programming is cultural (drumming, crafts, youth focus groups) — **no disability
   hook published** on the pages I could read; RFECY's 2025 "Indigenous Supports & Resources"
   PDF files it under child-and-family services. What settles it: read its full program/services
   pages or call — if it does benefits navigation, health access or child/family service
   navigation for Indigenous families, it ships under the axis; otherwise routing knowledge.
   Either way the axis-1 absence ("no Friendship Centre in Durham") was read against a provider
   set that did not include the body actually filling that role.
2. **MSIFN Health & Social Services department** (scugogfirstnation.com/departments/ — Health
   Programs · Family Services · Youth Programs · Education). The finder's UNSETTLED on
   own-administration of social assistance STANDS (my /departments/ read found no OW mention;
   my /health-programs/ path guess 404'd). The department list itself is a member-grain provider
   surface the pool does not carry. What settles it: a phone call, or the band's annual
   report/newsletter PDFs.
3. **RFECY "Indigenous Supports & Resources" PDF (2025)** —
   `rfecydurham.com/wp-content/uploads/2025/04/2025-Indigenous-Supports-Resources.pdf` — a
   carried agency's curated Indigenous provider list for Durham (Bawaajigewin, Binnoojiiyag,
   Hope for Wellness, MNO, ONWA). The "agency that exists only on a bigger agency's resource
   page" surface, unswept; cheap to enumerate on the next pass.

## Structural criticisms

### S1 — THE REGISTER IS NOT THE SWEEP (highest value; changes what "verify the pool" means)
The frozen 281-row register systematically under-represents the finished finder corpus. Measured
this pass (full detail + line numbers in 16_critic_hunt.md, LA-1/LA-2):
- Candidate blocks (blocks carrying `**What it is:**`/`**Who runs it:**`) ingest at **183/305
  for depth-3 headings but 13/63 for depth-2** — the heading-depth defect of method item 125 is
  still losing work after the fix.
- **An entire 78-row table** in 02_211index.md ("Bodies serving Durham from a WIDER base" — 77
  disability-hooked records incl. Autism Ontario Central East, Kerry's Place Autism Services
  Durham, Canadian Hearing Services Durham, CNIB, Surrey Place, Centre for Independent Living,
  Aptus, DANI, Markham Stouffville child/adolescent services for North Durham) **contributed
  zero pool rows** — tables are invisible to the extractor.
- **The EDIT class is dropped**: ~15 EDIT blocks in the corpus, ~none survive as usable rows —
  including the finder-CONFIRMED `loc_dnaagdawenmag_binnoojiiyag` catchment fix (its own
  member-community page names **Scugog Island**) that puts Jordan's Principle representation in
  front of Durham First-Nation families. The one EDIT that did ingest (D166) has the name
  truncated to "A4. EDIT candidate".
- **The task's own flagship fact is missing**: 08_axes.md:894 "Brock Township delivers hot
  meals on Wednesdays only" — found first-party by the finder; the pool's D263 Meals-on-Wheels
  row does not carry it ("wednesday" appears nowhere in that row).
Consequence: the ≤2-critic-finds bar, the verification plan, and the convergence label are all
currently being computed against the wrong denominator.

### S2 — The Durham-wide claim thins at Brock/Scugog/Uxbridge, and the register can't see it
**60 of 281 rows (21%) assert a region-wide catchment while containing not a single
northern-municipality token** (Uxbridge, Scugog, Brock, Port Perry, Beaverton, Cannington,
Sunderland) anywhere in the row. The two ground-truths we have both show the pattern is real,
not cosmetic: CCD's hot meals reach Brock one day a week; and **the entire north-Durham adult
day-program footprint is Precious Minds — fee-for-service, NOT government funded, four
day-sessions a week split between Port Perry and Uxbridge** (06_snowball). Worst offenders are
index-copied catchments that contradict the org's own name: **D203 CLAPW ("Ajax, Pickering,
Whitby" AND "Durham Region") and D204 CLOC ("Oshawa, Clarington" AND "Durham Region")** — the
north is CL Durham North (D047). Rule for the verifier: an index "Service Area: Durham Region"
is a claim about listing scope, not delivery; every region-wide service row needs a
northern-delivery statement or an honest "sites are lakeshore-only" note.

### S3 — North-west Durham runs on YORK-region health infrastructure
Uxbridge (and North Durham generally) sit on the far side of several health boundaries from the
Lakeridge-centred sweep: child/adolescent mental-health day treatment for "Eastern York Region
and North Durham" is **Markham Stouffville Hospital (Oak Valley Health)** (record 69802913 — in
the dropped 77-table); the **Infant Hearing lead agency for Durham is Oak Valley Health** and
**Blind-Low Vision delivery carries a live two-source discrepancy (Oak Valley vs Surrey Place)
that 04_provlocal quoted both sides of and the pool does not carry**. The browser leg was scoped
to Lakeridge (07_browser_sub_lakeridge), so the Uxbridge-facing hospital estate was never read
as a provider surface. Any "hospital services in Durham" answer written from Lakeridge is thin
for Uxbridge the way the brief's Simcoe example was thin for its boundary town.

### S4 — Scugog Island First Nation services flow by MEMBER-COMMUNITY, not municipality
MSIFN is inside Scugog Township, but its families' service routes are member-grain:
Binnoojiiyag (Jordan's Principle + special-ed advocacy — carried under SIMCOE, catchment
missing Scugog Island), possible own-administration of social assistance (UNSETTLED, twice),
and a live web estate at **scugogfirstnation.com** while the indexes point at unreachable
msifn.ca. Region-scoped answers ("Durham delivers OW"; "apply via DASH") are unverified for
MSIFN members and must say so.

### S5 — CYMH has a coordinating tier the pool flattens
Kinark is the MCCSS Lead Agency for Durham's child/youth mental health (see Shippable find);
the pool models Kinark as one under-12 provider record beside Frontenac. Answers should route
through the lead agency's coordinated access, and D063's "up to 12" age line must not be read
as Kinark's Durham scope.

## Loop audit (summary — full enumeration in 16_critic_hunt.md)
1. **Extractor still drops finished work**: ~20 named candidate blocks verified absent from the
   pool (incl. Homemakers Program, DAHR, RGI's four disability provisions, Ajax Inclusion
   Services (adults), Oshawa R.F.A.P. + no-stacking rule, Aja Support Services, My Place Day
   Program, TR in Summer, Abilities Centre Membership Assistance/ODSP proof rule, Grandview
   Saturday Respite (may have quietly ended), STHS (stigmatised class), Sexual Health Clinics,
   Canadian Guide Dogs, the OW guide-dog-benefit publication gap — the last two marked
   [RECOVERED] by pass 2 and STILL absent).
2. **Tables and EDIT blocks are invisible** (78-row wider-base table → 0 rows; ~15 EDITs → ~0).
3. **Name mutilation at em-dashes**: D218 "PERMANENT CLOSURE", D214 "B4. SUCCESSOR TRACED",
   D171 "(b) AGENCY designation", D121/D122/D123, D278 "Non-uniformity" — a verifier triaging
   by name cannot see what these are.
4. **Absences promoted to candidates**: D279, D281 are verified-absence findings sitting as
   VERIFY-FIRST rows.
5. **Dispositions flattened**: 281/281 rows are VERIFY-FIRST — finder dispositions ("routing
   knowledge, not a row"; "landscape, not a candidate") did not survive ingest.
6. **Duplicate pairs to merge**: D225=D277 (verbatim), D002=D174, D060=D085, D046=D203,
   D048=D204=D257, D050=D239, D172=D253, D173=D254, D108=D213, D212=D264, D217=D233,
   D193=D205, D117≈D201.
7. **Grandview phantom-agency check: PASS** — preschool speech is correctly a Grandview
   programme (D261); no phantom agency row.

## Category-axis coverage
See the table in 16_critic_hunt.md. **Zero-coverage axes at the FINDER-FILE level: NONE — all
18 inherited axes have an assigned sweep in the corpus.** But three axes are materially thinner
at the POOL level than the corpus level because of ingest drops: home-delivered meals (Brock
fact lost), sexuality (LRCSS S.A.F.E. Hub — "Durham's only sexuality-and-relationships service"
— absent from the pool despite two finder passes), service dogs (Canadian Guide Dogs
unsettled-catchment block lost).
