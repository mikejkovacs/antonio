# Simcoe W0P2 — ADVERSARIAL CRITIC report (10_critic)

Critic run 2026-08-19. Fresh agent, no access to finder reasoning. Two sub-agents spawned
(opus, declared, both ACCEPTED — the concurrency limiter did not fire on this tree): sub-agent A
hunted the five unassigned axes; sub-agent B attacked four claimed absences/claims. Every
sub-agent "find" below was DEDUPED against `simcoe_pool.csv` by me before counting — three of
its headline finds (ILS Simcoe = S053-S056, DSASC = S207/S260-S262, Red Cross Meals on Wheels =
S072) turned out to be re-discoveries of pooled records and are NOT counted.

---

## §1 — VERDICT: **NOT CONVERGED.** Five evidence-complete, shippable, NEW entities (bar: more than two ⇒ re-sweep).

Counted conservatively — every one below passes all six tests with quoted eligibility prose and
exists NOWHERE in the 276-candidate register under any name:

**1. Special Olympics South Simcoe** (adapted sport — axis never assigned).
Catchment, own words: *"a very broad service area which includes: The Township of
Adjala-Tosorontio · The Township of Essa · The Town of New Tecumseth · Cookstown (Town of
Innisfill), and · CFB Borden"*. Eligibility (SOO athlete criteria, quoted): *"be eight years of
age or older"* and *"have an intellectual disability."* Contact: Hellaina Rothenburg,
1-888-333-5515 ext. 276, HellainaR@specialolympicsontario.com. Currency: **"2026 Softball
Season… Season starts May 21 2026. We play at Alliston Union Public School, 211 Church Street
North, Alliston on Thursday evenings 6:30–8 pm"** + 2026 bocce season posted. URLs:
southsimcoe.specialolympicsontario.ca 200; district roster
www1.specialolympicsontario.com/districts/central-ontario/ 200 (independent verification).

**2. Special Olympics Orillia** (adapted sport). Own words: *"129 registered community based
athletes and 58 registered school based athletes. We accommodate athletes ages 8 to 65 + years…
In Orillia we have 12 sports to offer."* Contact orillia.coordinator@specialolympicsontario.ca;
live registration/cancellation/news pages; same district-page independent leg.
(Four more SO communities — Barrie, Collingwood, Bradford, Huronia — are real but carry
COVID-era page bodies or undated seasons → NEEDS-VERIFICATION, listed in §2. ⚠ TRAP:
`simcoe.specialolympicsontario.ca` is Simcoe-the-town in **Norfolk County**, not Simcoe County.
OUT — do not let a build session add it.)

**3. Barrie Police Service — Vulnerable Person Registry** (emergency registries — pool held ONLY
Tay's AFNR). Definition quoted: *"A Vulnerable Person is defined as a person who due to a
medical, mental health or physical condition may exhibit patterns of behaviour that may pose a
danger to that person"* — examples on the page: *"Alzheimer's Disease · Autism Spectrum Disorder
· an Acquired Brain Injury · a Mental Health condition."* Catchment quoted: *"the vulnerable
person must live in Barrie."* Route: live Rubicon portal + 2023 PDF form; annual re-registration
required (quoted). Contact: Crime Prevention Unit, 110 Fairview Rd, 705-725-7025.
`barriepolice.ca/safety/vulnerable-person-registry/` — 403 to WebFetch, **200 to curl-with-UA
and jina** (the known bot-block false-negative pattern; method named).

**4. Project Lifesaver Simcoe** (operated by Alzheimer Society of Simcoe County — but the
eligibility prose is NOT dementia-only): *"Individuals with conditions such as Alzheimer's
Disease, Dementia, Autism Spectrum Disorder, acquired Brain Injuries, or Mental Health
challenges"*; Barrie Police adds *"Be living with a cognitive impairment such as… autism…"* and
*"Reside with a caregiver."* Coverage quoted: *"Available through the Barrie Police, South
Simcoe Police, and the Collingwood and Blue Mountains O.P.P."* / *"Currently serving Barrie,
Innisfil, and Bradford."* Cost: $500 one-time incl. transmitter; annual battery/band supply free.
Contacts: 705-722-1066 ext. 234, PLS@alzheimersociety.ca; booking 1-249-888-0249.
alzheimer.ca/simcoecounty/en/node/3783 200; barriepolice.ca/safety/project-lifesaver/ 200.
⚠ Its own advertised domain `projectlifesaversimcoe.ca` 301s to an EMPTY akaraisin page — flag
in the row. Prerequisite stated: participant must also be on the Barrie/South Simcoe VPR.

**5. CMHA Simcoe County Branch — Court Support & Diversion + Release from Custody** (justice —
an axis NO finder was assigned; found by me one click behind a name the pool holds only as a
bare NEEDS-VERIFICATION lead, S206, off a COVID-era partner list). Eligibility quoted:
*"Individuals, 16 years of age and older, residents of Simcoe County, with a mental health
problem who become involved with the criminal justice system"*; youth stream *"12 to 17 years of
age… attending Court in Barrie, Orillia, Midland and Collingwood"*; Release from Custody:
*"…16 years of age or older and have a mental illness/mental disorder (e.g. psychiatric illness,
**intellectual disability, acquired brain injury, FASD**, etc.)"* — inmates at *"Central North
Correctional Centre (CNCC) Penetanguishene"* + at-risk persons in North Simcoe Muskoka.
Contacts as published: Court office (705) 739-6577; Release (705) 733-2113; self-referral,
Mon–Fri 9–5. URLs (method: same-origin-equivalent wp-json reads, content returned in full):
cmhastarttalking.ca/adult-services/ (modified 2026-03-31 — roster also names **Community Justice
Program (CJP)** and **Dual Diagnosis Case Management**, both unenumerated) and
/adult-services/court-support-and-diversion/ (**modified 2026-08-12**, seven days before the
sweep). Same page carries a Transitional Rehabilitation Housing Program (TRHP) — unread tail.

**Not counted but material:** (a) the **Innisfil Fair Transit Program** — an income-tested
transit fare product the sweep itself captured at S267 and then LOST to a name collision (see
§4-A); (b) the **hospice axis** — five real organisations with zero pool presence, pending a
scope ruling (§2); (c) South Simcoe Police VPR, Empower×Mackenzie "Let's Socialize" sexuality
content — NEEDS-VERIFICATION.

**Consequence:** Simcoe fails the ≤2 bar on adapted sport + registries + justice alone. The
re-sweep is narrow and cheap: the axes in §2 marked MUST-SWEEP, not another full pass.

---

## §2 — ZERO-COVERAGE AXES (every axis in the brief, with what I checked)

Method for "pool" column: keyword + name greps across all 17 columns of `simcoe_pool.csv`
(patterns listed in §5), then record-level reads of every hit.

| axis | pool | world (this run's evidence) | disposition |
|---|---|---|---|
| **hospice / palliative <65** | **EMPTY — zero hits for "hospice" or "palliative" in 276 records** | RICH: Hospice Simcoe–Seasons (Barrie+, incl. Children & Teen Bereavement, county-wide, *"lives in Simcoe County"*), Mariposa House (Orillia/Severn/Oro-Medonte/Ramara/Rama FN, *"life expectancy of less than three months"*, no age gate), Hospice Georgian Triangle (Collingwood), Matthews House (Alliston; *"PPS score is 50% or less"*, *"Requires assistance with Activities of Daily Living"*; 211north record updated 2026-03-16), Hospice Huronia (Penetanguishene). **Seasons Centre is NOT a separate entity since 2024-04-01** — merged into Hospice Simcoe (do not model separately). | **MUST-SWEEP + a SCOPE RULING for the owner**: every hospice gates on illness/prognosis, not "disability". Matthews House's ADL-assistance clause is the closest to a stated disability hook. Decide the class once (ADJ-06-style) — do not let five finders re-derive it. |
| **adapted sport** | THIN: CADS Huronia (S065 SHIP), SCI Ontario Barrie (S063); sledge/SO leads buried in S201's NV pile | 6 Special Olympics community councils (2 evidence-complete, §1; Barrie/Collingwood/Bradford/Huronia NV — COVID-era page bodies). No sledge/para-hockey or adaptive swim club found beyond S201's unverified names. | **MUST-SWEEP (mostly done here — disposition the 6 SO records + the S201 sport names)** |
| **sexuality & relationships (DD)** | **EMPTY as an axis** — "Let's Socialize" exists inside S232's Family Support record but WITHOUT its sexuality content | ONE youth programme: Empower Simcoe × Mackenzie Health "Let's Socialize" — *"diagnosis from the DSM related to neuro diversity such as ASD, FASD, or Intellectual Disability"*, ages 12-16, *"understanding of healthy sexuality"*, Sept–Dec/Jan–Apr cycles; only dated instance found is 2024 → NV (empowersimcoe.ca Cloudflare-blocks all fetch; needs a browser/phone). **Nothing for adults anywhere in the county** — searched Empower, CLH, CLASS, Catulpa, E3, SMDHU by name (stigmatised-class rule applied: agency sites direct, not the index). | **Record the youth programme (NV) + record the ADULT absence with the hunt named.** Not a re-sweep — a disposition + one phone call. |
| **justice / criminal-legal** | Accidental partials: CNSC DD Justice Case Management (S197), Enaahtig Gladue stream (S249/S258), Waypoint dual-diagnosis (S256), S146 absence | CMHA SCB Court Support & Diversion / Release from Custody / CJP / Dual Diagnosis Case Management (§1 find 5) — first-order, current, DD/ABI/FASD-explicit. John Howard Society Simcoe-Muskoka etc. never probed by anyone. | **MUST-SWEEP (CMHA settled here; one short pass for JHS/Elizabeth Fry-class bodies)** |
| **emergency vulnerable-person registries** | Tay AFNR only (S029) | Barrie PS VPR (§1), Project Lifesaver Simcoe (§1), South Simcoe PS VPR (NV — platform pages weak on tests 4/6; South Simcoe Police's own site has NO VPR page). **Real-world hole, stated by the hunt: NO OPP-run registry for the OPP-policed majority of the county** (Orillia, Nottawasaga, Huronia West, Southern Georgian Bay detachments) and no County paramedic special-needs registry (Community Paramedicine gates on CHF/COPD/diabetes — no disability hook). MedicAlert Connect Protect names only Barrie Fire in Simcoe. | **Ship the three finds; write the OPP-area absence explicitly** — a family in Orillia must be told the registry option is Project Lifesaver's paid device or nothing. |
| **DTC / RDSP application help** | EMPTY | **EMPTY IN THE WORLD TOO** (hunted, not assumed): DSASC finances page is informational-only; Empower's RDSP piece is an article (403-blocked, title-level); CVITP clinics (Midland/Orillia libraries) exclude DTC form completion and have no disability stream; the only "help" is private fee-per-refund consultants — OUT by scope. | **Record as a VERIFIED-BY-HUNT absence with routing knowledge.** Note this axis interacts with the psychoeducational-assessment wedge: nobody local fills this gap. |
| **food security w/ disability hook** | COVERED: S072-S076 meals axis; S081 records the seniors-gated negatives; Innisfil food-bank trips inside S267 | Sub-agent A's "find" here = S072 re-discovered. Barrie Food Bank fails test 4 on its own prose (confirmed). | COVERED |
| **Toronto 4: Indigenous** | COVERED, richly (07 + 07_sub_indigenous: 32 candidates, 5 with verbatim prose; Dnaagdawenmag York-only exclusion caught) | — | covered |
| **Toronto 4: francophone** | COVERED-BUT-INCOMPLETE: 07(b) rich; sub-agent killed mid-run; Viamonde elementary enumeration incomplete; **09_francophone_gapfill.md is a 13-line stub ("populating")** — judged on its absence per the brief, not against it | — | **finish 09 before calling the axis done** |
| **Toronto 4: EarlyON specialized** | COVERED (07(c): 15 numbered items incl. Indigenous + francophone EarlyON streams) | — | covered |
| **Toronto 4: fee-for-service DS** | COVERED (07(d) + S241 absence of a public directory + S234 Empower catalogue) | — | covered |
| **Hamilton: epilepsy** | ABSENCE, corroborated twice (S077 directory method + S273 four SEAC rosters) | **TESTED, NOT ACCEPTED — and it HOLDS, with two corrections** (§4-B): no operating local agency; but the fallback must be Epilepsy Ontario provincial (905-738-9431 / 1-888-984-2324), NOT the York branch; and epilepsyontario.org/local-agencies/ still carries a stale "Simcoe County" link that 404s — a future refresher trap. | covered (fix fallback) |
| **Hamilton: home-delivered meals w/ gate** | COVERED (S072-S074 SHIP; S081 deliberate negatives) | — | covered |
| **York: SEAC lists** | COVERED — all 5 boards incl. the province-unique Penetanguishene Protestant board (S271: SEAC exists, names no association — a legitimate document-read absence) | — | covered |
| **York: parent associations** | COVERED (LDAYS, DSASC, FASD ONE Barrie; MS/MD/SB&H/CP/Tourette negatives with methods stated — the search-only ones honestly flagged as not-verified-absences) | — | covered |
| **York: community transport** | COVERED (CT Link closed 03's verification gap; catchment reaches the rural townships; 08's honest "partially swept" on 5 townships) | — | covered |

---

## §3 — STRUCTURAL CRITICISMS (facts that change how rows must be written)

1. **The service area runs SIX-plus separately-governed transit systems, and the sweep's own
headline absence was declared at the wrong grain.** Browser §13 settles `low_income_transit_fare`
"for the County of Simcoe service area" off THREE systems (Barrie, Orillia, LINX). The pool
itself holds at least six: those three PLUS BWG Transit (S037), Innisfil Transit (S039/S267),
Mid-Pen Transit (S024) — plus SGB TransitPLUS. Halton's four-fiefdom lesson, one layer deeper:
every transit cell must be answered PER SYSTEM, and the Innisfil Fair Transit Program refutes
the area-wide fare absence outright (§4-A). Related row-level trap already measured by finder
01: LINX PLUS+ caps combined passenger+device weight at 600 lbs, Barrie Specialized at 800 lbs —
same family, two answers, neither page names the other.

2. **The county's child respite is BISECTED between two host agencies along a road-level
boundary, and the SHIP-grade record is silent about it.** C03-7 (County's own table: Catulpa =
Orillia/Midland/Collingwood/Alliston; Empower = Barrie/Innisfil/Bradford/Angus) + finder 07 item
9 (Family Relief geographic area quoted as a metes-and-bounds polygon: *"bounded by Elmvale with
Horseshoe Valley Road to the north, 9th line of Oro to the east…"*) vs `00_orchestrator_browser.md`
§10, which ships Family Relief with NO catchment stated — it reads county-wide. A build session
working from §10 alone sends a Midland family to the wrong host agency. Three records hold the
pieces; none states the bisection. **The Family Relief row must carry the polygon AND the
Catulpa-side alternative.**

3. **Name collision is a measured, recurring hazard in this area — dedup by name is unsafe.**
(a) "F.A.I.R." (recreation) vs "Fair Transit Program" (transit) collided INSIDE the register
(S267 marked `already_carried: yes`); (b) "Snow Angels" = two unrelated things (ADJ-08);
(c) S201's "uncarried" handoff list contains THREE legacy names of carried rows — "Simcoe
Community Services" (= Empower Simcoe), "Community Living Huronia" (= CLH DSS), and "Christian
Horizons" (= `loc_karis`, renamed 2023); (d) `simcoe.specialolympicsontario.ca` is Simcoe,
Norfolk County. Annotate S201 and the register before verification budget is spent re-finding
carried rows or shipping the wrong town.

4. **In Barrie, the income lever and the disability cost are explicitly DISCONNECTED — the
inverse of ADJ-06's illustrative rationale.** recACCESS (S013) lists "1:1 Inclusion Support
Services" among INELIGIBLE uses, and Barrie's Camp Access Program was CLOSED for 2026. ADJ-06
argued the Barrie case makes fee assistance and the disability question "the same question";
Barrie's own instrument severs them. The ADJ-06 precedent (income-only rec subsidies ship)
survives untouched — but the Barrie rows/answers must say the subsidy CANNOT buy the 1:1
support, and the unpriced "Summer camp one-to-one support subsidy" (browser §3, → PHONE) becomes
the load-bearing fact for camp affordability in Barrie.

5. **The OPP two-thirds of the county has no vulnerable-person registry at all** (§2, registries
row). The registry answer is city-shaped in an area that is mostly not city: Barrie PS and South
Simcoe PS run registries; the four OPP detachment areas do not, and Project Lifeliner-class
coverage there is a $500 device via the Alzheimer Society. This is a real asymmetry to write,
not an artifact of the hunt.

Confirmed-not-new (already stated in the pool, verified by me): the two-"Central" trap (MCCSS
Central vs DSO Central East, C04-7); the Hwy-89 home-care line (ORCH-02/05, re-measured live via
the FindMyRegion API); recreation on separate domains (ADJ-09); the bare Barrie/Orillia crosswalk
spine rows (ORCH-03 — re-read from `data/geography_crosswalk.csv`, exactly as described).

---

## §4 — CLAIMS AUDITED

### A. Absences tested

**`low_income_transit_fare` (browser §13, S017, S018) — three-system enumeration CONFIRMED;
AREA-level claim REFUTED, by the sweep's own S267.**
- Sub-agent B independently re-read all three fare tables (correct LINX path is
  `/fare-information/`) and confirmed: no income-tested product on Barrie Transit, Orillia
  Transit, or County LINX. The quotes in §2/§6/§13 are accurate.
- BUT the **Innisfil Transit Fair Transit Program** — 50% off ALL rides, income-tested,
  30-ride-cap exemption, 2 free food-bank return trips/month — is an income-tested fare product
  inside the service area. The sweep captured it (S267, modality 08) and **mis-filed it as
  `already_carried: yes — inventory carries "F.A.I.R. Innisfil"` → DEPTH**. `prog_innisfil_fair`
  is the RECREATION subsidy; this is a different programme. Re-disposition S267: NEW CANDIDATE,
  NEEDS-VERIFICATION (eligibility lives inside the application PDF at online.innisfil.ca/Transit;
  the town page is also a legacy `.aspx` URL — FINDER-05-D's relaunch warning applies).
- Rewrite the cell: **absent on Barrie/Orillia/LINX (method: complete published fare tables);
  FILLED in Innisfil (NV); unswept on BWG/Mid-Pen/Colltrans/Wasaga.**
- Title hygiene: S017/S018 say "no low-income **or disability** fare". The disability provisions
  exist and are pooled (CNIB free ×2, attendant/support-person ×3). Drop "or disability" from the
  absence titles or a build session will contradict the pool's own SHIP records.

**EPILEPSY (S077, S273, C02-4) — CONFIRMED in substance; fallback CORRECTED; one trap added.**
- No operating local agency: `epilepsysimcoecounty.ca` DNS is gone;
  `epilepsyontario.org/agency/epilepsy-simcoe-county/` 404s; CanadaHelps lists "EPILEPSY
  (ONTARIO) SIMCOE COUNTY INC." (BN 107307001RR0001) as not accepting donations; the wound-down
  agency's own farewell text: *"Our office is closed but we continue to serve virtually. As we
  transition, please contact our partners at Epilepsy Ontario by calling (905) 738-9431."*
  SEAC corroboration (S273) stands. **Not a false absence.**
- **Correction 1:** the live fallback is **Epilepsy Ontario provincial** (905-738-9431 /
  1-888-984-2324, Concord), NOT the York Region branch the pool's fallback framing points at —
  EYR's live site claims only "across York Region".
- **Correction 2 (refresher trap):** `epilepsyontario.org/local-agencies/` STILL lists "Simcoe
  County" behind a stale link that 404s. Record the rot or a future freshness pass will "find" a
  local agency.
- Not re-verified: C02-4's nine-municipality AREAS SERVED list (sub-agent read epilepsyyork.org,
  not the cited federation page). Citation left standing, unre-verified.

**HOMEMAKING (ADJ-01, S114) — CONFIRMED, both legs.** Fresh end-to-end read of the County OW
programs page: no HMNS programme (and a NEW tool fact: `simcoe.ca/wp-json/wp/v2/search` returns
IDENTICAL results for any query — never use that endpoint as absence evidence; S114's
pages+posts body enumeration is a different, sound method). ILS re-verified verbatim at
ilssimcoe.ca (*"Barrie & area only at this time"*; 55+/physical-disability adult route; income-
subsidized, Ontario Health-funded). Sub-agent B proposed March of Dimes Collingwood homemaking
as a refutation of "only local homemaking" — **the pool already holds it (S081, OUT-OF-SCOPE,
55+ eligibility gate) and already records the exact fees-vs-eligibility tension** (*"fee
assistance available for… adults with physical disabilities"* vs eligibility *"Older adults with
age related conditions"*). No false absence; ADJ-01 should cross-reference S081 and the tension
→ one phone call.

### B. The orchestrator's browser work (the previously-unreviewed pool)

- **FindMyRegion API (ORCH-01/-02): CONFIRMED live and correct** — independently re-queried:
  L4N1A1 Barrie → "North Simcoe Muskoka"; L3Z2A6 Bradford → "Central"; L3V1A1 Orillia → NSM;
  space-tolerant. The 13/3 split and Barrie/Orillia-in-NSM stand. Recommend recording the
  endpoint as a durable verification method.
- **Family Relief psych-assessment gate (§10): SUPPORTED, WITH A CURRENCY CAVEAT.** §10's quote
  came from `/family-services/family-relief-funding-2/` via same-origin wp-json (modified
  2025-06-25); that URL now REDIRECTS to `/family-services/`, whose live wording is a diagnosis
  gate + *"upload the supporting diagnostic documentation"* — "Psychological Assessment" does not
  appear on the live hub page. Consistent (the documentation IS the assessment), but quote the
  live page in the row and keep §10's capture as application-level detail. Third-party
  corroboration (centralhealthline id=206198, updated 2025-10-23) states the ID gate and adds
  "**and/or a physical disability**" for children — a discrepancy with the agency's own page →
  phone ledger.
- **NEW, unpooled, flagged NOT verified: a possible INCOME TEST on Family Relief** (1-person
  ≤$38,000 … 5+ $65,001–$71,000) surfaced only in a search-index snapshot of the retired funding
  page. If real it changes who we tell to apply. → phone ledger (705-726-9082 x2261).
- **§10's catchment silence** — see §3 item 2. Must be fixed before the row ships.
- **Fare tables (§2/§6/§13): quotes verified** (see A). **SEPARATED_CITY_SERVICE_AREA +
  locale_match (ADJ-12 mechanism): measured live myself** — both cities → `simcoe`.
  **ORCH-03 spine rows: read from data/ — exactly as described** (all regional columns empty,
  covered=false, in the two largest population centres).

### C. Corrections diffed against data/ (by me, row-first)

- **FINDER-07-A CONFIRMED:** `loc_csviamonde_specialed` and `loc_cscmonavenir_specialed` both
  carry `serves_municipalities = Hamilton` only. The cross-area scope warning is right and
  should escalate beyond Simcoe.
- **SNOWBALL-06-A CONFIRMED:** all 15 Simcoe local_resources rows lack both "Barrie" and
  "Orillia" in `serves_municipalities` (re-measured); the 10-defective/4-correct split is right.
- **ADJ-12 CONFIRMED in both halves:** 17 candidate rows (16 + `loc_oh_athome_nsm`) and the 5
  untouchable sub-county rows — all re-measured. One wording defect: four of the 17 (`loc_karis`
  34 munis; DSO/CTN/YSAN 25) do NOT "carry the complete 16-member list" — they carry longer
  multi-area lists that omit the cities. Count survives; fix the sentence.
- **ORCHESTRATOR-04 CONFIRMED:** greps re-run — 0 epilepsy rows, 1 false-positive "meal" hit,
  province-wide.
- **ADJ-06 quotes CONFIRMED** in all four rows' `diagnosis_gate_notes`. (S012's rationale
  renders the phrase as "Disability hook via recreation/camp affordability" — a paraphrase; the
  rows say "Disability relevance … recreation-affordability lever." Same substance.) **But see
  §3 item 4: the Barrie illustration inside ADJ-06 is inverted by S013.**
- **ADJ-10 diff basis CONFIRMED:** `prog_direct_funding` carries CILT, the Selection Panel and
  the province-wide waitlist verbatim; the support-not-administration encoding is right.
- **ADJ-01/02/03/04/05/07/08/09/11 CONFIRMED as written.** ADJ-04's refusal to call the s.319
  instruments absent is vindicated by S023 (County framework found via Midland's publication,
  ODSP-any-age hook verbatim, 3 URLs incl. the form PDF); Orillia's instrument correctly PHONE.
- **Unflagged internal conflict, needs one adjudication line:** Orillia OW office address —
  C03-5 (simcoe.ca, live) says 250 West St N Unit 6 and SEVEN offices; SNOWBALL-06-A (legal
  clinic referral page, wp-json modified 2018) says 50 Andrew St S 2nd Floor and six. Prefer
  C03-5; record the legal clinic page as stale.
- **Register spot-audit:** 276 rows confirmed; 72 NO-ELIGIBILITY-PROSE flags re-counted exactly;
  disposition families re-derived (124 SHIP-shaped / 59 NV-shaped / 39 DEPTH / 29 ABSENCE / …)
  matching the header. 12 SHIP-family rows have NO-ELIGIBILITY-PROSE in `disability_hook`
  (S012, S026, S027, S030, S049, S052, S095, S099, S122, S136, S139, S172) — all are either
  ADJ-06-precedent recreation rows or infrastructure/interaction rows where the flag is
  expected; none is a scope smuggle. Clean.

### D. Cannot settle (named honestly)

C02-4's nine-municipality EYR list (not re-read at its cited URL) · the cc.search211.ca
"no result cap" measurement (I did not enumerate through it; per the brief, re-establish before
trusting) · S168's three 200→404 housing pages (not re-walked) · Kerry's Place Simcoe presence
(centralhealthline id=130925 says "throughout Ontario" — neither proves nor disproves a local
site; C04's caution stands) · Empower Simcoe income thresholds (search-snapshot only) ·
March of Dimes Midland + BANAC Rama homemaking CIOC records (restricted; phone).

---

## §5 — HUNT RECORD

**My own (orchestrating critic):** ~45 tool calls (file reads of the full orchestrator layer +
both 00_corrections sweeps + hunt records + modality 07/08 bodies; ~15 bash/python passes over
`simcoe_pool.csv` and `data/`; 2 spawns; report writes). **WebSearch: 0 by me.**
- Register greps (all case-insensitive, all 17 columns): hospice|palliative · sexuality|sexual
  health|relationship · justice|court|diversion|police · vulnerable person|registry|lifesaver|
  wandering|medicalert · DTC|RDSP|disability tax credit|tax clinic · food bank|meals on wheels|
  good food · special olympics|parasport|sledge|adaptive · epilep · aphasia|brain injury ·
  ~20 named-org probes (Wendat, Seasons Centre, John Howard, L'Arche, Gilbert, Big Brothers,
  march of dimes, CNIB, salvation army, hospice names…). Empties that mattered: hospice 0 ·
  palliative 0 · special olympics 0 · lifesaver 0 · seasons centre 0 · john howard 0.
- data/ measurements: ADJ-12 both halves; ORCH-03 spine rows; ORCH-04 greps; ADJ-06 gate notes;
  ADJ-10 Direct Funding fields; 07-A board rows; locale_match + SEPARATED_CITY_SERVICE_AREA live.
- **Named-unswept lane walked: centralhealthline.ca** (ADJ-05 listed it unswept). Enumerated the
  "People with Disabilities" tree (20 categories), read 4 category listings (10428, 10929,
  10448, 10276) + 3 records (131074 MODC ABI York/Simcoe — corroborates S144, DEPTH not new;
  130925 Kerry's Place — "throughout Ontario", settles nothing; 161159 CanDo — Durham/GTA
  private-pay, OUT). Yielded no new Simcoe entity — recorded as a genuine near-empty lane.
- CMHA probe (the §1 find 5 chain): cmhastarttalking.ca wp-json searches "court", "justice";
  pages read: adult-services, court-support-and-diversion, youth court-support. All 200 with
  full bodies and modified dates.

**Sub-agent A (axes hunt): 80 tool calls, 28 WebSearch queries (8 empty, named in its record),
~60 URL fetches with per-URL method+status (kept in its §5; highlights: 5 hospice orgs walked
parent+child; 7 SO subdomains live + 6 DNS-dead SO guesses; barriepolice.ca bot-block beaten
with curl-UA; empowersimcoe.ca unreadable to all fetchers — flagged, not asserted).
ran out of search: NO.**

**Sub-agent B (absence attack): 65 tool calls, 20 WebSearch queries (5 empty, named), ~30
fetches + 3 browser reads; FindMyRegion API queried directly; dead-infrastructure list recorded
(epilepsysimcoecounty.ca DNS-gone, Wayback "Temporarily Offline" this session, CRA charity
search JS-only, simcoe.ca search endpoint returns constant results). ran out of search: NO.**

**Sub-agents spawned: 2 of 2 allowed, both opus, both declared, both ACCEPTED — the session-wide
concurrency limiter did NOT fire on this tree** (unlike finders 02/03). Nothing in this critique
went unswept for spawn reasons. What I deliberately did not do: re-enumerate cc.search211.ca;
walk the South Georgian Bay OHT directory (still unswept, inherited from ADJ-05 — name it in the
re-sweep); re-walk S168's housing 404s.

**ran out of search: NO** (whole tree). I stopped because the verdict was settled in both
directions — the ≤2 bar was breached with finds to spare, and every tested absence either held
or was corrected with evidence.
