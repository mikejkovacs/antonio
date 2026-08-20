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

# §0. The two both-directions-unsettled disputes — both settled

The sweep left two items that "must not ship either way". Both are now settled from primary sources
loaded 2026-08-20. Neither settles the way the critic guessed.

## Dispute 1 — the live Hamilton income tables

**The pool framed this as "two live LIM tables". It is four LIM-labelled tables and two further
income tests that are not LIM at all.** Every hamilton.ca page in the batch that publishes an income
test, loaded today with a desktop-Chrome UA:

| page | its own Date modified | what it publishes | 1-person figure |
|---|---|---|---|
| Special Supports Program | **2026-08-12** | "Statistics Canada Low-Income Measurement (LIM)", 10 rows | **$31,317** |
| Snow Clearing Subsidy | **2026-07-02** | LIM, 10 rows — **identical to Special Supports, byte for byte** | **$31,317** |
| Housing Emergency Fund | **2026-07-24** | LIM, 10 rows — **identical to Special Supports** | **$31,317** |
| HSR Fare Assist | **2026-05-25** | "current Statistics Canada Low-Income Measurement (LIM)", 10 rows | **$30,255** |
| Home Management Program | **2026-03-18** | a table labelled only "Income (after taxes)" — **the words LIM / Low-Income Measure appear nowhere on the page** | **$24,600** |
| Ontario Renovates PWD | **2025-08-13** | no table — a flat cap, "maximum total household gross annual income at or below $60,000" | n/a |
| Tax Assistance Programs | **2026-06-11** | no LIM — a CRA **line 15000 (Total Income)** test | **$44,568** |

And a fifth threshold sits outside the City entirely: Flamborough Connects' Snow Angels publishes
*"annual income of $40,000 or less for an individual or $50,000 or less for a couple"*, which
matches none of the above.

**The City tells us the mechanism on its own page.** The Housing Emergency Fund page says verbatim
*"income threshold is based on the **2022** Statistics Canada Low Income Measure (LIM) as follows:"*
and the table heading immediately beneath it reads *"**2023** Statistics Canada Low Income Measure
(LIM)"* — two vintages, one table, one page, modified 2026-07-24, citing StatCan table
11-10-0232-01. The City is publishing different LIM vintages on different pages and mislabelling at
least one of them.

### ⚖ Ruling (coordinator, 2026-08-20): do not choose a vintage

**Store each programme's income table against its own page and its own Date modified. Do not
normalise. No single "Hamilton LIM" may exist anywhere in this build.** A single value would be
wrong for at least three of the four programmes no matter which one you picked.

Concretely, the build does four things:

1. **`CORRECTION-EDIT prog_hamilton_special_supports`.** Our row is carrying **the wrong page's
   numbers**, and this is the reverse of what the critic guessed.
   - **our side today**, `notes`, `last_verified_date` 2026-06-02: *"Income table (1-person ~$30,255
     to 4-person ~$60,510) read from the site 2026-06-02"* — that is **Fare Assist's** table stored
     against the **Special Supports** row.
   - **the source side**, `https://www.hamilton.ca/people-programs/financial-stability-supports/support-programs/special-supports-program`,
     **200 LOADED-OK**, Date modified **2026-08-12**: $31,317 · $44,289 · $54,243 · $62,634 ·
     $70,027 · $76,711 · $82,857 · $88,578 · $93,951 · $99,033, under *"Have a total family income
     below the current Statistics Canada Low-Income Measurement (LIM) for your family size"*.
2. **`prog_hsr_fare_assist` keeps its own published table** — $30,255 · $42,787 · $52,403 · $60,510 ·
   $67,652 · $74,109 · $80,047 · $85,574 · $90,765 · $95,675 — **noted as the oldest page
   (2026-05-25) and the lone outlier**, ~3.5% below the other three, consistent with it still
   publishing the prior year's LIM. It is 3-against-1, not 1-against-1.
   ⚠ The City's page renders the 6-person figure as **`$74.109`** — a period, not a comma. That is
   the City's typo, not ours. Ship the corrected `$74,109` and record that the source is malformed.
3. **Every affected row's `notes` carries one shared sentence, verbatim:**
   > "Hamilton publishes different LIM vintages on different pages (its HEF page cites 2022 LIM above
   > a table headed 2023 LIM) — this row stores its OWN page's figures; do not normalise across
   > programmes."
   Affected: `prog_hamilton_special_supports` · `prog_hsr_fare_assist` ·
   `prog_hamilton_snow_clearing_subsidy` · `prog_hamilton_housing_emergency_fund` ·
   `prog_hamilton_home_management` · `prog_hamilton_rap` (RAP was out of batch scope and must be
   re-read at build time before its table is touched).
4. **One new phone-ledger line to the City** — see §P: which LIM vintage is authoritative going
   forward, and flag the `$74.109` typo on the Fare Assist page.

**Refresh trigger:** Fare Assist is the stale page — re-read it whenever Special Supports moves, and
re-read all three each **July** (both newer pages were touched in July/August 2026).

## Dispute 2 — the $200 property-tax application fee — **our row is right; the sweep's browser pass missed the accordion**

`https://www.hamilton.ca/home-neighbourhood/property-taxes/property-tax-billing/tax-assistance-programs`
— **200 LOADED-OK** with a desktop-Chrome UA, 1,023,741 bytes of raw Drupal HTML, Date modified
**2026-06-11**, every accordion body present in the raw HTML.

| our side (`prog_hamilton_property_tax_deferral`, verified 2026-06-02) | the City's side today |
|---|---|
| "…full deferral carries interest (4.45% in 2026) plus **a $200 application fee and an annual renewal fee**." | > "A non-refundable application fee of **$200 (plus HST)** must be paid at the time of application (**annual renewal fee of $100 plus HST** thereafter)." |
| "Income thresholds (~**$43,704** increase / ~$44,568 full) read from the site accordion 2026-06-02" | **Both** streams now test at **$44,568** — CRA 2025 Notice of Assessment, **line 15000 (Total Income)**, adjusted for pension-income splitting (T1032). **The $43,704 figure is no longer on the page.** |

Corroborated in the linked form:
`https://www.hamilton.ca/sites/default/files/2026-03/propertytaxes-full-deferral-of-tax-application-2026.pdf`
— **200 `application/pdf`**, 615,555 bytes, 2 pages, text extracted; the identical sentence appears
in the form's IMPORTANT INFORMATION checklist.

**The negative is honest about its method:** the raw HTML (not `innerText`) was searched for `200`,
`fee`, `renewal` and `HST`, plus the full extracted page text and the extracted text of both
deferral PDFs.

### ⚖ Ruling: the fee is present, and our row is right — but incomplete in three ways

`CORRECTION-EDIT prog_hamilton_property_tax_deferral` (spec at `H246`, §A): add **"(plus HST)" on
both figures**, name the **$100 + HST** renewal amount, and replace the stale **$43,704**
increase-stream threshold with **$44,568 on both streams**.

This is the second time in this area that a correction ran opposite to the truth — C6 said "add
clinics" to a dental row that needs one removed, and the browser pass said "the fee may be gone"
about a fee that is on the page and in the PDF. **The rule both produce is the same one: a
correction must quote both sides.**

## A third item ruled with the disputes — H049's mutual exclusion

Not one of the two assigned disputes, but the same shape and it must not be smoothed over. The
pool's build instruction was **backwards**.

- **The pool said:** *"DO NOT merge with the City subsidy — a Waterdown caregiver should get both."*
- **Flamborough Connects' own live eligibility list says, verbatim:** *"**Not be receiving the City
  of Hamilton Snow Clearing Subsidy**"* (`https://flamboroughconnects.ca/our-services/snow-angels/`,
  **200 LOADED-OK** — the own-site leg the sweep never load-checked).

**A family cannot hold both.** Building on the pool's instruction would send a Waterdown family to
apply for two things that disqualify each other. The honest answer is a **choice**: $450 cash from
the City versus free volunteer labour from Flamborough Connects — and for a household that cannot
find or manage a contractor, the labour may be worth more than the money.

**Ship instruction:** quote the exclusion clause on **both** rows —
`prog_hamilton_snow_clearing_subsidy` and the new `prog_flamborough_snow_angels` — and write **one
`program_interactions` candidate row covering both directions**. It is a single exclusion that Snow
Angels publishes from its side; the City's row must carry it too, because the family reading the
City's page is the one who will not otherwise see it.

---

<!-- BATCHES APPENDED BELOW -->

---

# §P. PHONE — the three register items stay PHONE

None of these was talked into a row. Each is one call.

| id | item | the exact question | number |
|---|---|---|---|
| `H080` | Xperience Annex Youth Navigator | Which age band is right, **14–29** or **16–29** — the City's own two pages disagree — and does the navigator actually serve youth with disabilities? The eligibility prose names only stress, goal-setting and self-esteem. | **905-973-5636** (Erin Goetz, Youth Navigator) |
| `H216` | School Advocacy Hamilton | Is the organisation operating? The 503/403 pair would normally read as bot-blocking; **only the browser distinguished a real server failure.** Do not store the URL until the body is confirmed live. | see §D entry — number to be taken from the body's own listing |
| **new** | **City of Hamilton — which LIM vintage is authoritative?** (opened by §0 Dispute 1) | Four City pages publish LIM tables and **three agree on $31,317 while Fare Assist alone publishes $30,255**; the Housing Emergency Fund page cites the **2022** LIM in prose above a table headed **2023** LIM. Which vintage is current for each programme, and when does Fare Assist update? ⚠ **Also flag their typo**: the Fare Assist 6-person figure renders as `$74.109` — a period, not a comma. | Special Supports **905-546-2590** · HSR Customer Service **905-528-4200** |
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
