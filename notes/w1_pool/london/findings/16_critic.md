# London — adversarial critic pass 1 (16_critic)

Critic: fresh agent, 2026-08-21. Pool: `london_pool_v2.csv`, 175 rows, freeze `ec08e011cc86`
verified at start. Hunt record, loop audit and axis table: `16_critic_hunt.md`.

## Verdict

**Shippable finds: 4 net-new (critic-found) + 10 recovered-from-dropped-finder-work = 14.**
Leads (real but not yet evidenced): 6.
**Acceptance threshold (≤2 shippable): NOT MET — said plainly.** Per the W1 addendum this was
expected and is reported as a measurement, not as the news. The news is the structural section
and the loop audit.

---

## Shippable finds — net-new (critic modality: adversarial re-read of "absent" and "blocked")

### Meals on Wheels London — MEAL DELIVERY (the arm the pool does not carry)
- **What it is:** Hot fresh meals ($8.95) and frozen meal bundles (from $46) delivered to the
  door 7 days/week including weekends, each delivery including a wellness check; income-based
  meal subsidies.
- **Who runs it:** Meals on Wheels London (charity; United Way-funded).
- **Which municipality/municipalities:** City of London AND the eight Middlesex municipalities.
- **Catchment (source's words):** *"Meals on Wheels London serves adults 18 and older with
  disabilities, and seniors 55 and older, living in London, Ontario **and the surrounding
  Middlesex County region**."* (`https://mowl.ca/programs/meals-on-wheels/`)
- **Disability hook (quoted):** *"adults 18 and older with disabilities"* — an explicit under-65
  disability door. *"You don't need to be housebound."*
- **Ages:** 18+ (disability stream); 55+ (seniors stream).
- **Cost / value:** $8.95/fresh meal; frozen bundles from $46; *"Income-based subsidies are
  available — new rates took effect January 1, 2026."* No registration fee, no contract.
- **How to apply:** meal registration page `https://mowl.ca/meal-registration/`; Cash & Carry /
  Last Minute Meals needs no registration.
- **URLs:** `https://www.mowl.ca/` — LOADED-OK (200, 51,951 b, body read). Child
  `https://mowl.ca/programs/meals-on-wheels/` — LOADED-OK, eligibility prose quoted above.
  2026 Service Brochure PDF linked (`/wp-content/uploads/2026/07/2026-Service-Brochure-2.pdf`).
- **Contact:** via site; 519-660-1430 (from the CSS Network listing already in the corpus).
- **Currency evidence:** "new rates took effect January 1, 2026"; 2026-07 service brochure;
  "Copyright © 2026".
- **Confidence:** high.
- **Modality + provenance:** critic pass — direct own-site read after noticing the pool's only
  MOWL row (L040) is the *Wheels for Wellness transport* arm stamped "CITY OF LONDON ONLY".
- **Already carried?** `grep -i 'meals on wheels' data/programs.csv data/local_resources.csv`
  → no London row. Pool: L040 is the transport arm only.
- ⚠ **This is also a CORRECTION-shaped finding against the pool, both sides quoted.** Pool L040
  catchment: *"⚠ CITY OF LONDON ONLY. Both eligibility lines say 'and live in'"* (truncated).
  The organisation's meals arm says *"London, Ontario and the surrounding Middlesex County
  region."* Both are right — for different arms. One row per organisation flattens it.

### Special Olympics Ontario — London community
- **What it is:** Year-round sport training and competition for people with an intellectual
  disability — the London community club of Special Olympics Ontario.
- **Who runs it:** Special Olympics Ontario / London community council (charity tier).
- **Which municipality/municipalities:** City of London (community club).
- **Catchment:** the London community; publishes its own sport calendar.
- **Disability hook:** Special Olympics' population — intellectual disability (per SOO).
- **Ages:** athletes from childhood through adult (per athlete-profile application).
- **Cost / value:** club sport registration; not read in full.
- **How to apply:** "Become an Athlete" / Athlete Profile PDF from the site.
- **URLs:** `https://www.soolondon.com/` — **renders via r.jina.ai** (title "Welcome",
  Published 2026-07-01); `/sport-schedule` — **LOADED-OK via r.jina.ai**, carries
  **"2025-2026 Sport Calendar - Full schedule"** PDF.
- **Contact:** 519-455-3323 (from TVCC's recreation list, already in `06_snowball.md`).
- **Currency evidence:** 2025–2026 sport calendar posted; page published 2026-07-01.
- **Confidence:** medium-high (existence/currency high; fees/ages not fully read).
- **Modality + provenance:** critic pass — this was a DECLARED HANDOFF from `06_snowball.md`
  ("needs a browser") that no later file took. r.jina.ai renders it; a browser was not even
  needed.
- **Already carried?** `data/local_resources.csv` carries Hamilton/Halton/York community rows
  (`loc_special_olympics_hamilton` etc.) — the per-community row is the established convention;
  no London row exists.

### Merrymount Family Support and Crisis Centre — crisis support & respite (beyond All Kids Belong)
- **What it is:** London's family support and crisis centre: Child Mental Wellness Program with
  **Sunrise** (Mon–Fri 7 a.m.–4 p.m., ages 0–5) and **Skyscrapers** (**24/7**, ages 4–12),
  plus parenting and children's groups; self-referral.
- **Who runs it:** Merrymount Family Support and Crisis Centre (charity).
- **Which municipality/municipalities:** London; families from surrounding communities.
- **Catchment (source's words):** *"Families throughout London and the surrounding communities"*
  (own site); the community-index record in `02_211index.md` says "London, Middlesex, Elgin and
  Oxford", children 13 and younger.
- **Disability hook:** child MENTAL WELLNESS / crisis (the pool already ships this population:
  Reach Out 24/7, Vanier); its All Kids Belong arm (special-needs resourcing) is
  disability-explicit and already pooled as L110.
- **Ages:** 0–5 (Sunrise), 4–12 (Skyscrapers); ≤13 per the index record.
- **Cost / value:** not stated on pages read.
- **How to apply:** **self-referral: Intake 519-434-6848 ext. 253**, or referral by shelter,
  school, doctor, lawyer.
- **URLs:** `https://www.merrymount.on.ca/` — LOADED-OK (200, 39,777 b);
  `/programs-services`, `/how-to-access-our-services`, `/child-mental-wellness-program` — all
  LOADED-OK, prose quoted.
- **Contact:** 1064 Colborne St, London; 519-434-6848 ext. 253.
- **Currency evidence:** `/news/2026-agm` on the live nav; 2026 AODA compliance report PDF.
- **Confidence:** medium-high (entity/route high; disability hook is mental-wellness-shaped
  rather than disability-explicit — a verifier should scope it the way Vanier was scoped).
- **Modality + provenance:** critic pass. Merrymount appears in NINE finder files as a mention
  and in the pool only as the AKB program (L110, with empty catchment/hook fields).
- **Already carried?** `grep -i merrymount data/*.csv` → 0.

### Easter Seals Camp Woodeden
- **What it is:** Easter Seals Ontario's fully accessible residential camp for children and
  youth with physical disabilities — 107 acres with an accessible high-ropes course (one of the
  largest in North America), accessible treehouse, pool, climbing wall.
- **Who runs it:** Easter Seals Ontario (provincial charity) — but the camp is a PHYSICAL LOCAL
  INSTITUTION on the outskirts of London (2311 Oxford St W, London N6K 4P1).
- **Which municipality/municipalities:** sited at London's western edge; serves Easter Seals
  families province-wide — the LOCAL fact is that London-area families have it on their doorstep.
- **Catchment:** Ontario (Easter Seals Ontario camping programs).
- **Disability hook:** Easter Seals' population — children/youth with physical disabilities.
- **Ages:** children and youth (Individual Overnight Camp, LIT, Voyager, Family Camp streams).
- **Cost / value:** "Camp Schedule and Fee Chart 2026" published; camps are 100% donor-funded
  per easterseals.org.
- **How to apply:** CampBrain online registration portal, linked from the site.
- **URLs:** `https://www.eastersealscamps.org/about/camp-woodeden/` — LOADED-OK (200, 14,172 b,
  body read: "opened 1946… Overlooking the Thames River on the outskirts of London… 107 acres").
  Parent `https://www.eastersealscamps.org/` — live; "Summer 2026 Camp Information" in nav.
- **Contact:** 2311 Oxford St W, London ON N6K 4P1; (519) 471-6640.
- **Currency evidence:** Summer 2026 camp information + 2026 fee chart in the live nav.
- **Confidence:** high.
- **Modality + provenance:** critic pass — swept because "camps-geography" is an axis the shared
  checklist's own preamble claims (York's addition) but its table omits; no finder file in this
  area mentions Woodeden (`grep -rci woodeden notes/w1_pool/london/` → 0 everywhere).
- **Already carried?** `grep -i 'easter seals' data/programs.csv` → equipment funding and
  Access 2 only; `grep -i woodeden data/*.csv` → 0. Not carried.

---

## Shippable finds — recovered from DROPPED finder work (evidence already in the corpus)

These ten are finished, evidenced finder candidates that never became pool rows (mechanisms in
the hunt record's loop audit). They are listed by name; the evidence lives in the named file
and does not need re-authoring:

From `03_cmsm_sub_city.md` (whole file contributed ZERO rows):
1. **Housing Access Centre (London & Middlesex)** — the both-catchment RGI front door.
2. **Canada-Ontario Housing Benefit — London delivery** (carried pattern: one row per service
   manager; Toronto/Peel/Hamilton analogues exist).
3. **Housing Stability Bank (Salvation Army Centre of Hope / City of London)**.
4. **London & Middlesex Community Housing (LMCH)**.
5. **Participation House London** (ASD supportive housing, 193 Clarke Rd — distinct from the
   carried Toronto/Markham bodies; the file says "do not merge").
6. **Indwell — London** (Embassy Commons etc.; Indwell known via Hamilton, London instance new).
7. **Dearness Home** (City-owned LTC; only its Adult Day Program is pooled, L011).
8. **City of London Discretionary Benefits** — settled: ODSP recipients YES, Middlesex residents
   NO. ⚠ The pool currently carries ONLY the County's discretionary benefits (L007/L111) — the
   City half of the two-body answer was in the dropped file.
9. **Psycho-vocational assessment → ODSP pathway (City OW)** — the file's own top-ranked find
   (67% ODSP conversion on the City's 2023 numbers).

From `08_axes.md` (blocks dropped by the dedup, mechanism in hunt record):
10. **Autism Dog Services (ADS)** and **Community Living London Fee For Service** — both full
    `### ⭐ CANDIDATE` blocks, both absent from the pool, present only as prose mentions inside
    L154/L156. (Counted as one item since both are single-step recoveries.)

## Leads (real but not yet evidenced to the six-test bar)

1. **CMHA Thames Valley** (`cmhatv.ca`) — 403s curl with a 3,209-byte challenge body AND defeats
   r.jina.ai ("Performing security verification") — the pass-2 CDN-block class, landing on a
   mental-health body, as predicted. Its London Crisis Centre + Housing Services (Strathroy,
   Exeter locations) records are in `02_211index.md`. Needs a real browser; not an absence.
2. **Alzheimer Society Southwest Partners — Middlesex office** (435 Windermere Rd, London,
   519-680-2404, "London and Middlesex County, Elgin and Oxford") — index-evidenced
   (`02_211index.md`), first-party leg not run. Under-65 relevance: young-onset dementia.
3. **McCormick Dementia Services** (2022 Kains Rd, London; day program + weekend respite;
   "support services are free") — same status as 2.
4. **Childreach** (London child-development/parenting centre) — named in `03_cmsm.md` only as a
   grep term; own site never read.
5. **Victim Services of Middlesex County** + **London Family Court Clinic** — carried forward
   from `08_axes.md` as leads with unproven disability hooks; still unproven.
6. **WOTCH Community Mental Health Services** and **Craigwood Youth Services** — London-area
   mental-health providers, single corpus mentions, no own-site leg, not carried in data/.

## Structural criticisms (the point of this pass — each changes how rows must be written)

**S1. The City/Middlesex split is the NORM in this pool, not the exception — and the pool's
catchment field cannot carry it.** Measured over the frozen pool: of the 121 rows whose
catchment field is non-empty, **45 are true only for the City of London** and **23 only for
Middlesex County or a subset** — i.e. **56% of catchment-stated rows are NOT area-uniform**.
Meanwhile **54 rows (31%) have an EMPTY catchment** and **39 (22%) have a catchment truncated
mid-sentence** by the extractor. In the one area whose Phase A headline was "the designation and
the counter are different bodies", the pool's catchment column is unusable or wrong for roughly
half its rows. Any Layer-1 authoring from this pool must go back to the finder blocks for
catchment, row by row.

**S2. For every one of the four split SOCIAL-SERVICES, the pool carries only ONE side of the
two-body answer.** Ontario Works: County row (L113) present, City side absent. Child-care fee
subsidy: CITY row (L012) present, the **County of Middlesex Childcare Fee Subsidy Program is
not in the pool at all** (Phase A documents it: 519-434-7321 ext. 2289, shared OneHSN
waitlist). Discretionary benefits: County rows (L007/L111) present — *"London residents
explicitly excluded"* — City program dropped with `03_cmsm_sub_city.md`. Housing: the ONLY
both-catchment body (Housing Access Centre) dropped with the same file. **A pool that encodes
one body per split service will generate confidently wrong answers for whichever tier the row
happens to cover.** The safe City-side rule, from the dropped file itself: **housing = both;
money-for-things = City only.**

**S3. Catchment is a PER-ARM fact, and this area now has it measured FOUR times inside single
organisations:** St. Joseph's Hospice (residence takes Middlesex; home-visiting arm publishes
"live in London" — pool rows L147/L148 do split this, correctly); **Meals on Wheels London
(meals arm = London + surrounding Middlesex; Wheels for Wellness transport arm = City of London
only — pool carries ONLY the transport arm, flattened to the org name)**; VON Middlesex-Elgin
(county-wide transport, but the wheelchair-accessible van exists only for Strathroy-Caradoc and
Thames Centre); Middlesex County Connect (county service touching only 4 of 8 lower tiers).
Layer-1 authoring rule: one row per SERVICE ARM with its own catchment, never one per
organisation.

**S4. The Newbury / Erie St. Clair home-care split is encoded NOWHERE in the pool.** The OH
atHome postal router (re-probed this pass, first-party: `N0L1Z0` → `Erie St. Clair`; `N0L1M0`
and `N6B1Z2` → `South West`) says a Newbury family's home care runs to Chatham, not London.
The pool's 175 rows contain ZERO occurrences of "Erie" (`grep` = substring noise only) and
Newbury appears in only 3 rows. Every home-care-adjacent row (VON, CSS Network, hospices,
anything OH-atHome-routed) is written as if South West were uniform. A slice built from this
pool answers a Newbury home-care question wrong. Carry the split as a routing note on every
OH-atHome-routed row, or at the area level.

**S5. First Nations rows change the SOCIAL-ASSISTANCE answer, not just the services list —
and the pool's own delivery rows don't cross-reference it.** 08_axes measured that all three
adjacent First Nations administer their own Ontario Works. L113 ("Ontario Works
(County-delivered)") carries no exclusion for Chippewas of the Thames / Oneida / Munsee-Delaware
members. Rows for tier-delivered services need a "First Nations members: see own-administration
row" cross-reference or the Middlesex OW row is wrong for those residents.

## Loop audit (full mechanisms in 16_critic_hunt.md)

- **A ninth ingest-discard shape:** `03_cmsm_sub_city.md` (131 KB, 35 headings, its own
  CANDIDATE ROLL-UP table) contributed **zero** pool rows — narrative-style report, zero
  `**Catchment:**` fielded lines, so the extractor's `REQUIRED_ANY` gate never fires.
- **A tenth shape:** `already_present()` containment dedup with a ≥4-char token filter deletes
  candidates whose distinguishing token is short — "Autism Dog Services (ADS)" reduces to
  {autism, services} and is swallowed by any row mentioning both; "CLL Fee For Service" is
  swallowed by L156.
- **Field truncation:** 39 rows' catchment cut mid-sentence; 54 empty (S1).
- **Artifact rows:** ~18 pool rows are section headings, not entities (L052, L055, L062, L076,
  L077, L081–L083, L085, L093–L097, L114, L119, L121, L143); L076/L077 still carry the literal
  names "CANDIDATE 1"/"CANDIDATE 15 (completed)".
- **Duplicate pairs:** L001/L108 · L109/L169 · L044/L167 · L045/L168 · L008/L106 · L100/L132 ·
  L037/L116 · L082/L121 · L007/L111.
- **A dropped declared handoff:** `06_snowball.md` handed Special Olympics London to a browser
  pass; `07_browser.md` and `15_pass2` never touched it (resolved by this pass).
- **Wave-level checklist defect:** `00_category_axes.md`'s preamble says York added "SEAC
  rosters, attendant services and camps-geography"; its table carries SEAC and NOT the other
  two. Every W1 area ran a checklist missing two accumulated axes. The camps axis, run by this
  pass, immediately produced Camp Woodeden — absent from all 20 finder files.
- **Claims that CHECKED OUT (audited, not assumed):** the axis-13 platform-grain absence
  (vulnerablepersonsregistry.ca participant list re-read this pass: Bradford WG/Innisfil,
  Brantford, Guelph, Stratford, Waterloo Region — no London/Middlesex — VERIFIED); the OH
  atHome router results for Newbury/Glencoe/London (re-probed — VERIFIED); Phase A's freeze
  hash discipline (hash identical at start and end of this pass).

## Category-axis coverage

See the table in `16_critic_hunt.md`. Summary: **all 18 listed axes have named coverage in this
area's corpus — zero-coverage axes among the 18: NONE.** The finisher's own eighteen-axis table
in `08_axes.md` is honest about its residuals (OPP leg unswept for the seven OPP-policed
municipalities — resolved DIRECTIONALLY this pass: OPP has no own registry; the route is
MedicAlert Connect Protect, which OPP accesses 24/7; county food banks unswept; axis-16 local
funding/handler support unswept; axis-4 under-enumeration from the 211 ban). **But the LIST
itself was short by two axes** (attendant services, camps-geography — see loop audit), of which
camps-geography had zero deliberate sweep anywhere and one concrete miss now recovered.
