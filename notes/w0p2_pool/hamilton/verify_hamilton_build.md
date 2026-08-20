# Hamilton — build verification (W0 Part 2)

**Verified live 2026-08-20.** Every URL recorded below was loaded on that date; the status recorded
is today's status, not the sweep's. Where a fact moved between the sweep and today, the move is
stated, not smoothed over.

This is the stage between the completed retro sweep (`notes/dossiers/hamilton.md`, register
`hamilton_pool.csv`, 284 candidates H001–H284) and the row build. Nothing here has been written to
`data/`. This file is the build session's input: a verdict per item, the six tests with evidence,
and field-ready facts.

## What was verified, and what was not

| input | n | treatment |
|---|---:|---|
| `SHIP` in the register | 141 | **all verified** to the six-test bar, live |
| `10_sub_a_conditions.md` (late file, NOT in the register) | 6 evidence blocks | **all verified** — E1–E6, folded in as H-late items |
| `NEEDS-VERIFICATION` | 53 | **16 verified** — those whose absence would leave a coverage cell or a dossier headline unbacked. **37 declared as backlog** (§B) |
| `PHONE` | 3 | **stay PHONE** (§P). Not talked into rows |
| `DEPTH` / `OUT-OF-SCOPE` / `ABSENCE` | 49 / 25 / 13 | not re-verified as candidates; the ABSENCE set feeds the grid lines in §G |

Verification ran as four parallel batches, each against the same bar:

- **§A — municipal / CMSM**: the City of Hamilton's own programme layer, the corrections to it, the
  former-municipality community-support bodies, and the two both-directions-unsettled disputes.
- **§B — provincial-programme local agents**: ASCY, RJCHC, OAP, ADP, the hospital layer, MCCSS, and
  the uncarried mental-health system.
- **§C — providers and DS agencies**: Community Living Hamilton's programme layer, AbleLiving, VON,
  the adult day layer, respite, supportive housing, employment.
- **§D — health and condition organisations**: the condition-specific axis (including the late
  file), sensory and deaf-serving, adapted recreation and sport, Indigenous bodies, community
  transport, and the directory layer that settles `community_info_211`.

## The bar every item was held to

1. **Entity** — the body exists under the name we would print, corroborated where possible on a
   source that is not itself.
2. **Every URL, parent and child** — loaded today, status recorded. A stored URL that was never
   loaded is not evidence.
3. **Catchment — quoted** in the source's own words.
4. **In-population — quoted eligibility prose.** The title is not the eligibility; this project's
   most-repeated trap is a programme whose name implies our population while its eligibility
   excludes it.
5. **Contact** — first-party, usable.
6. **Dated currency** — a first-party dated artifact. **Registries prove existence and catchment,
   never currency.**

And the standing rules, each of which was earned by a failure on this wave:

- A 200 is verified by its body. Cloudflare interstitials, `r.jina.ai` fake-200s and login walls
  return 200 and are not loads.
- Own-site leg over named-and-checked lists.
- **A correction quotes both sides** — the carried row's current value and the new value with its
  source. A difference cannot be evidenced from one side. (Six of this sweep's fifteen corrections
  were refuted for exactly this reason; one of them, C6, pointed the opposite way to the truth.)
- Any negative disk claim is timestamped.
- Strikes never hedge a row. Dissolutions and renames do.
- Future-dated facts are phrased true in both windows, with a refresh trigger named.
- Low confidence does not ship.

---

<!-- BATCHES APPENDED BELOW -->

---

# §P. PHONE — the three register items stay PHONE

None of these was talked into a row. Each is one call.

| id | item | the exact question | number |
|---|---|---|---|
| `H080` | Xperience Annex Youth Navigator | Which age band is right, **14–29** or **16–29** — the City's own two pages disagree — and does the navigator actually serve youth with disabilities? The eligibility prose names only stress, goal-setting and self-esteem. | **905-973-5636** (Erin Goetz, Youth Navigator) |
| `H216` | School Advocacy Hamilton | Is the organisation operating? The 503/403 pair would normally read as bot-blocking; **only the browser distinguished a real server failure.** Do not store the URL until the body is confirmed live. | see §D entry — number to be taken from the body's own listing |
| `H224` | Red Book of Community Information — export completeness | Does the live index hold ~4,000 records (HPL's 2018 figure) against the export's 1,563? Rygiel Supports is in the live index (`node/36466`) and absent from the export, and legacy `…/redbook/record/HAM####` URLs still serve. **This decides whether an absence measured against the export counts as a verified absence at all.** | **redbook@hpl.ca** · 211 |

`H080` and `H224` are already open on the ledger as **H2** and **H1** (`notes/phone_ledger.md`,
Hamilton block, 2026-08-19). **`H216` needs a new ledger line** — the build session should add it.
Ledger items **H3** (the City's public name for special-needs resourcing) and **H4** (Home Management
hands-on vs teaching) are unchanged by this pass except as noted in §A and §C.

---

# §B. Declared backlog — 37 `NEEDS-VERIFICATION` candidates not verified in this pass

**This is a declaration, not a silence.** Each of these is a real lead recorded with evidence in
`hamilton_pool.csv`. None of them leaves a coverage cell or a dossier headline unbacked, which is the
rule that selected the 16 that *were* verified. They are cheap to settle later because the register
already holds the URL and the reason.

| id | candidate | why it is backlog, not a row |
|---|---|---|
| `H005` | Trans-Cab (shared-ride taxi extension into Glanbrook and Stoney Creek) | Meets five of six tests; fails only dated evidence of operation. One page re-read converts it. `specialized_transit` is already filled by `prog_hamilton_ats_darts` |
| `H007` | HSR myRide expansion + the voluntary co-mingled option | Future-dated. Today myRide runs only in the Waterdown zone |
| `H013` | Accessible Taxi Financial Incentive Program | Collapsing, not ended (~45 accessible taxis pre-pandemic → ~12 at Dec 2025). Belongs as a caveat on Taxi Scrip, not a row |
| `H017` | Compassionate Appeal (property tax reduction) | Eligibility names "extreme sickness", not disability — an undefined discretionary test decided by a third-party tribunal |
| `H033` | Gwen Lee Supportive Housing Community Program | Quoted disability eligibility and a current dated page, but **no verifiable contact and no published intake route** — two tests fail |
| `H050` | Snow Angels Canada | Named by the City alongside its subsidy but never loaded; no eligibility, ages or cost |
| `H051` | Stoney Creek Seniors Outreach | The org itself is verified in §A as `H272`; this narrower record is likely 65+-only and out of population |
| `H057` | Teen Connections (13–21) | No eligibility prose, no published cost. One email to `inclusion@hamilton.ca` settles it |
| `H059` | The Centre: Youth Recreation | A general youth brand with no eligibility prose; its value is per-site accessibility ratings, which is depth on recreation rows |
| `H062` | Red Hill Family Centre | The failure shape in miniature — a title and a philosophy statement implying our population, no eligibility prose |
| `H063` | EarlyON "Ask A Professional" specialist sessions | **Sources disagree and the conflict is recorded rather than resolved** — finder 03 said SHIP, finders 01 and 04 capped it. `family_hub` is filled by `loc_extend_a_family` |
| `H065` | Niwasa Kendaaswin Teg / Kanetskare EarlyON | Indigenous-led EarlyON hosts; Niwasa also runs SLP/Resource Consultant sessions. Real, unevidenced to the bar |
| `H066` | "ON y va" francophone EarlyON (CSCHN) | Cross-references the CSCHN org row verified in §B |
| `H067` | BGC Hamilton-Halton (EarlyON operator) | Multi-site operator, no eligibility prose, no first-party fetch |
| `H068` | Special Needs Resourcing not published by the City | **Deliberately not dispositioned as an absence** (runbook v1.9 — a not-found is not a verified absence). The substantive question is answered from the other side by `H208` in §C: Community Living Hamilton holds the contract. The City's publishing gap stands as a real failure |
| `H070` | Mental Health Street Outreach Program | Quoted in-population eligibility and a live phone, but the page is four years stale — currency genuinely fails |
| `H071` | ConnexOntario | A lead, not a record. The two bodies named beside it (COAST, Barrett Centre) are both verified in §B |
| `H072` | Healthy Babies Healthy Children — Hamilton delivery | No eligibility prose; the in-scope claim rests on developmental screening alone |
| `H074` | Medical Emergency Information Program (Paramedic Service) | No eligibility prose, no contact. ⚠ **This is NOT a vulnerable persons registry** — both sources say so, and conflating them would be worse than omitting it |
| `H081` | Hamilton youth-services index (YSAN, Child and Youth Network) | Names carried forward so a later sweep does not re-derive them |
| `H115` | Canada Disability Benefit outreach (Hamilton Roundtable for Poverty Reduction) | The highest-leverage remaining lead — the CDB is the newest thing our whole population is trying to claim — but outreach capacity is not a programme row. **Recommend it be the first item off this backlog** |
| `H140` | Goldie's Place Adult Day Program (Shalom Village) | OH atHome-gated; the age mix needs checking against the ≤65 bound |
| `H145` | Capability Support Services — Burlington/Hamilton/Dunnville Relay | Catchment-field vs name conflict unresolved |
| `H166` | Mental Health Rights Coalition | A consumer-run peer drop-in is a distinctive door; the dead website is the weak link |
| `H182` | Hamilton Aquatic Club "HAC Para Ready" | **Deliberately not upgraded** — the club's own description does not survive the title |
| `H183` | Flamborough Dundas Soccer Club "Sport & Active Lifestyles" | Flagged, not claimed |
| `H187` | Centre for Diverse Learners | Precise neurodiversity eligibility, but the "no fee" field looks wrong and a paid tutoring business is out of scope |
| `H201` | Hamilton FASD Collaborative | Hamilton carries no FASD entity, but `H197` (HRIC FASD and Nutrition) ships in §D and covers the cell-level need |
| `H203` | FASD Diagnostic and Assessment Service (De dwa da dehs nye>s × MCH) | A named diagnostic route at the Indigenous × disability intersection; currency is the only weakness. **Second off the backlog** |
| `H212` | Hamilton ACT Teams 1 and 2 (St. Joseph's) | The most intensive community mental-health service tier; not carried. Real, and a strong later add |
| `H213` | YWCA Hamilton — The Opportunities Program | A "self-disclosed disability" gate is unusually generous, but the page is gone |
| `H218` | Compass Community Health | A CHC earns a row only with a disability-specific stream; unexamined |
| `H226` | Connect Mental Health and Addiction Outpatient Programs | A live Red Book record absent from the export — and therefore also evidence for phone item `H224` |
| `H227` | Regional Rehabilitation Centre | Same shape as `H226`; squarely in population, so worth settling |
| `H228` | Ontario Aboriginal Housing Services | Indigenous-axis lead present in the live index, absent from the export |
| `H263` | Glanbrook Community Services — Foot Care Clinic | **The disability-keyword regex missed it and the manual read caught it** — "physical, mental, or financial limitations" contains no disability keyword. A standing argument for the full-service-list walk |
| `H277` | PAWS — Vet Care Subsidies | ODSP auto-qualification is an explicit in-scope pattern; the body's evidence is thin |

**Two backlog items are recommended first off the queue**: `H115` (Canada Disability Benefit
outreach) and `H203` (the FASD diagnostic route).
