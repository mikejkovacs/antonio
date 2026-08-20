# Simcoe W0P2 — STRUCTURED EXTRACT of CRITIC #2's findings (11_critic2.md)
Folded in APPEND-ONLY as S309+ so S001–S308 keep their ids. Every record deduped against all 308
prior register records **by entity, not by name string** — this area has a measured name-collision
hazard and critic #2 caught one inside its own find list (record 1 below).

---

### 1. Challenger Baseball — Barrie Minor Baseball
KIND: program
CATCHMENT: Barrie Minor Baseball (Barrie); independent leg via the playoba.ca / challengerbaseball.ca network listings
DISABILITY_HOOK: "Challenger Baseball is an adaptive baseball program specifically designed to empower **children, youth and adults living with physical and/or cognitive disabilities**."
AGES: 5–18
COST: "There is **no cost to players in 2026** thanks to the Jays Care Foundation."
ROUTE: register through Barrie Minor Baseball
URLS: https://barriebaseball.com/challenger-baseball-2/ — LOADED-OK (curl-UA) · playoba.ca / challengerbaseball.ca network listings — independent verification leg
CONTACT: Barrie Minor Baseball, PO Box 28074, Barrie · info@barriebaseball.com
CURRENCY_EVIDENCE: explicit and dated — "**July 8 – August 26, 2026**, Wednesdays at 5:30pm OR 7:00pm at Painswick C"
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Evidence-complete adapted-sport programme, free, with a dated 2026 season. ⚠ **DEDUP NOTE — this is NOT S066.** S066 is the **Barrie Integrated Baseball Association**: **adults 18+, $100/season**, barrieintegratedbaseball.com. **Two different organisations playing at the same Painswick diamonds, with complementary age bands (5–18 free vs 18+ paid).** A build session must ship BOTH and must not merge them — this is the area's name-collision hazard appearing inside a critic's own find list.
SOURCE_SECTION: 11_critic2.md §1 find 1

---

### 2. Georgian College CICE — Community Integration through Co-operative Education (Barrie campus)
KIND: program
CATCHMENT: Georgian College, **Barrie campus only** within Simcoe
DISABILITY_HOOK: "This program is designed for **students with diverse learning challenges who require academic accommodations and modifications**"; admission requires the applicant to "demonstrate academic needs which require **curriculum modification, accommodation, and learning facilitator support** in order to succeed" and to "demonstrate a level of independence that does not require constant supervision"
AGES: OSSD/OSSC **or 19+**
COST: not captured
ROUTE: application + third-party **Advocate Reference Form** + in-person interview; 2-year certificate with 3 field placements
URLS: Georgian College CICE programme page — LOADED-OK · 2026-2027 programme outline PDF — LOADED-OK
CONTACT: CICE@georgiancollege.ca · 705-722-1563
CURRENCY_EVIDENCE: **Intake Fall 2026**; live 2026-2027 outline PDF
FINDER_CONFIDENCE: high (with a stated test-4 caveat)
ALREADY_CARRIED: no — zero register hits for "CICE"; Georgian appears in the pool only as EO employment delivery and a transit pass
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Opens **post-secondary transition** — an axis nobody named in this area's pool and **no prior area's critic has exported**. ⚠ **Test-4 caveat, stated honestly by the critic rather than glossed:** the gate is *functional* (accommodation/modification need), not a named diagnosis — it is the college pathway built for students with intellectual/developmental disability, and the gate is disability-instrument-based. **Flag if the owner reads test 4 more strictly.** ⏰ **DATED FACT, and it must be phrased true in both windows: Georgian's ORILLIA campus closes summer 2026** (consolidating into Barrie), so record this as **Barrie campus only** — a COVID-era partner list's Orillia assumption is dead.
SOURCE_SECTION: 11_critic2.md §1 find 2

---

### 3. Wasaga Beach Transit — free fare for CNIB cardholders
KIND: program
CATCHMENT: Wasaga Beach Transit
DISABILITY_HOOK: complete live fare table, quoted: one-way "**Visually Impaired (CNIB Card) FREE**" and monthly pass "**Visually Impaired (CNIB Card) FREE**"
AGES: not gated
COST: free with a valid CNIB card
ROUTE: present the CNIB card on boarding
URLS: https://wasagabeach.com/programs-services/transit/ — LOADED-OK
CONTACT: Town of Wasaga Beach
CURRENCY_EVIDENCE: current published fare table
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The **third** CNIB-free system in the service area, matching the shape of S004 (Barrie) and S009/S158 (Orillia), both SHIP. ⚑ **This is an EXTRACTION miss, not a search miss** — finder 01 loaded this very page for the TransitPLUS companion-fare conflict (S043), and "visually impaired" appears exactly **once** in the whole 308-record register. **A page can be read by the sweep and still lose a row on it**; worth a runbook line.
SOURCE_SECTION: 11_critic2.md §1 find 3

---

### 4. Matthews House Hospice — Memory Care & Dementia Day Program ⚑ RESOLVES THE ADJ-13 OWNER FLAG
KIND: program
CATCHMENT: Alliston / New Tecumseth area
DISABILITY_HOOK: "**Mild-Moderate dementia or cognitive impairment (open to those with Parkinson's Disease, Stroke, etc. with cognitive changes)**" AND "**Requires assistance with Instrumental Activities of Daily Living (IADLs), cueing for ADLs**"; one-person-transfer maximum
AGES: **no age gate published**
COST: **$30/day**
ROUTE: referral to Matthews House; Mon–Fri 9:30–3, Recreational-Therapist-led
URLS: matthews.house — LOADED-OK ⚠ **`matthewshospice.ca` 301s to `matthews.house` — store the canonical**
CONTACT: per the organisation's site
CURRENCY_EVIDENCE: live programme page with current fee and schedule
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: **This is NOT a palliative service**, which is why it clears ADJ-13 where the four hospices do not — it is IN on **two independent legs of the ruling's own text**: a *disability-shaped population* (named neurological conditions — Parkinson's, stroke) and a *stated functional-impairment requirement* (IADL assistance, ADL cueing). **Matthews House enters Layer 1 through this door, not its hospice door.** Consequence worth stating: a family in New Tecumseth with an **under-65 stroke or Parkinson's** diagnosis currently gets silence from us. See ADJ-16.
SOURCE_SECTION: 11_critic2.md §4 (ADJ-13 audit)

---

### 5. MERGE DIRECTIVE — CMHA Simcoe County Branch is THREE register records for ONE entity
KIND: correction
CATCHMENT: "residents of Simcoe County"
DISABILITY_HOOK: see **S297** (corrected from S287) — "…16 years of age or older and have a mental illness/mental disorder (e.g. psychiatric illness, **intellectual disability, acquired brain injury, FASD**, etc.)"
AGES: 12–17 (youth stream) · 16+ (adult streams)
COST: free; self-referral
ROUTE: Court office (705) 739-6577 · Release from Custody (705) 733-2113 · Mon–Fri 9–5
URLS: https://cmhastarttalking.ca/adult-services/ — LOADED-OK (modified 2026-03-31) · /adult-services/court-support-and-diversion/ — LOADED-OK (modified **2026-08-12**)
CONTACT: as above
CURRENCY_EVIDENCE: page modified 2026-08-12 — the freshest source in the pool
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: ⚑ **TRIPLE MERGE for the build: S206 · S287 · S297 are the same body.** ⚠ **ID DESCRIPTIONS CORRECTED 2026-08-19 — the original had S287 and S297 REVERSED.** Correctly: **S206** (06_snowball) is a NEEDS-VERIFICATION record that in fact holds **four programmes with quoted eligibility plus a branch-boundary caution** — it is NOT "the name only", and that mis-description was itself part of the error; **S287** (09_francophone) is the **francophone-navigator NV record**, carrying a SECOND dual-diagnosis front door; **S297** (10_critic) is the **evidence-complete justice SHIP** (Court Support & Diversion / Release from Custody). The `disability_hook` field above cites the 16+ Release-from-Custody quote, which belongs to **S297**, not S287. **Merge to ONE entity — and KEEP ALL THREE MODALITY TOKENS on the merged record.** Independent rediscovery across three modalities is a confidence signal, and dedup is exactly where that signal normally gets destroyed (the Toronto register kept its `modality` column for this reason: 36 of 198 candidates were multi-modality). **Do not let the merge erase the corroboration.**
SOURCE_SECTION: 11_critic2.md §4 · register S206/S287/S297

---

### 6. Innisfil Snowdogs — special hockey (MARGINAL, not counted)
KIND: program
CATCHMENT: Innisfil
DISABILITY_HOOK: Special Hockey International member listing — "**Hockey for the Developmentally Challenged**", 2 teams (Jr & Int). ⚠ **NOT sledge hockey — the S201 premise was wrong.**
AGES: not established
COST: not established
ROUTE: live Spordle "Register Now"
URLS: Special Hockey International listing — LOADED-OK · Spordle registration — **JS-only**
CONTACT: innisfilsnowdogshockey@gmail.com · 705-238-9420
CURRENCY_EVIDENCE: news dated **2025-09-12** + live registration
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: **Fails the bar only on own-page eligibility prose** (the Spordle page is JS-only) — one browser page-read or one call from SHIP. Deliberately NOT counted toward the convergence bar, which is the right discipline: a near-miss is residue, not a hole.
SOURCE_SECTION: 11_critic2.md §1 marginals

---

### 7. John Howard Society of Simcoe & Muskoka — Mental Health and Wellness Program (MARGINAL, not counted)
KIND: program
CATCHMENT: Simcoe & Muskoka
DISABILITY_HOOK: "a psycho-educational program providing access to **cognitive behavioural therapy for individuals living with depression and/or anxiety**"
AGES: not captured
COST: not captured
ROUTE: not captured
URLS: https://johnhoward.on.ca/muskoka/services/ — LOADED-OK
CONTACT: offices listed
CURRENCY_EVIDENCE: live services page
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: ⚠ **Scope caution, and it is the recurring trap:** depression and/or anxiety alone do **not** meet our `dx_severe_mental_illness` bar, which requires *"substantial functional impairment in work and self-care… Distinct from common mental health conditions in functional severity."* This record needs its own eligibility prose read against that line before it can ship — **the programme title reaches our population; the quoted gate may not.** Closes the "JHS never probed" gap critic #1 named.
SOURCE_SECTION: 11_critic2.md §1 marginals · §2 justice
