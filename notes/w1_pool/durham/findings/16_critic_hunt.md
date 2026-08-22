# Durham — adversarial critic pass 1 — HUNT RECORD (16_critic)

Status: IN PROGRESS — written as I go per working rules. Verdict at end.
Freeze hash at start: ec08e011cc86 (verified before first read).

## Plan
1. Loop audit (highest value per addendum): extractor over-ingestion artifacts; membership check of largest finder files vs pool; duplicate rows.
2. Category-axis enumeration (all 18 axes vs finder files).
3. Structural hunts: Durham-wide claims that thin at Brock/Scugog/Uxbridge; Grandview phantom-agency check; DSO CER geometry; child/youth mental-health lead-agency geometry; Brock CHC operator.
4. Row hunts: Indigenous (Bawaajigewin, MSIFN), Autism Ontario chapter, Canadian Hearing Services, Kerry's Place, respite brokerage.

## Queries and checks (appended as run)

## LOOP AUDIT — run first, per the W1 addendum (this is the measured-failure area)

Method: parsed durham_pool_v2.csv provenance (`file :: heading`), extracted every heading in
findings/0*.md + 15_pass2_thin_axes.md whose following 18 lines contain `**What it is:**` or
`**Who runs it:**` (= a candidate block), and diffed. Then targeted greps for named entities.

### LA-1. The extractor is STILL dropping finished candidate blocks, and the signature is heading depth
Candidate-block ingest rate by heading depth (candidate blocks only, meta excluded by the
What-it-is filter): **depth-3: 183/305 ingested · depth-2: 13/63 ingested · depth-4: 1/4.**
A depth-2 candidate block has a ~79% chance of being invisible. Concrete dropped candidates
(file :: line :: heading), each verified ABSENT from the pool by entity-grep:
- 03_cmsm.md:1136 :: "⭐⭐ Homemakers Program — Region of Durham Social Services" (grep Homemaker → 0)
- 03_cmsm.md:178 :: "Durham Affordable Housing Rent (DAHR) Program — currently open, NOT RGI" (grep DAHR → 0)
- 03_cmsm.md:887 :: "⭐⭐ Rent-Geared-to-Income (RGI) in Durham — FOUR disability provisions" (as a row: absent; 'RGI' appears only inside other rows' prose)
- 03_cmsm.md:977 :: "⭐ Beaverton Heights — operator is BLUE DOOR, terms NOT a tenancy" (grep 'Blue Door' → 0)
- 03_cmsm.md:475 :: "Respite Care — Region-operated short-stay LTC, ONE bed" (absent)
- 01_municipal.md:333 :: "⭐ Ajax Inclusion Services — free 1:1 support, and it covers ADULTS" (grep 'Ajax Inclusion' → 0; D010/D177 are different programs)
- 01_municipal.md:401 :: "⭐⭐ Pickering — 50% fee reduction for PERSONS WITH DISABILITIES — PHASE A'S UNRESOLVED RATE" (rate absent from D007's row text)
- 01_municipal_clarosh_subagent.md:221 :: "Recreation Fee Assistance Program (R.F.A.P.) — City of Oshawa" + the R.A.M.P./R.F.A.P. no-stacking rule (grep R.F.A.P → 0; D184 carries RAMP only)
- 01_municipal_clarosh_subagent.md:71 :: "Camp readiness gate — Clarington" (absent)
- 01_municipal_clarosh_subagent.md:464 :: "⚠ CORRECTION — Clarington DOES have a s.357(1)(d.1) route, delegated away" (absent)
- 02_211index_ceh_subagent.md:240 :: "Aja Support Services" (respite provider; grep → 0)
- 06_snowball_sub_seac.md:181 :: "My Place Day Program" (adults-with-special-needs day program; grep → 0)
- 04_provlocal_sub1.md :: "Durham Region Employment Services Consortium" + the 4 Durham College itinerant sites (grep → 0)
- 07_browser.md:65 :: "Grandview Kids — Saturday Respite Services (MAY HAVE QUIETLY ENDED)" (grep 'Saturday Respite' → 0 — a quietly-ended-programme flag, lost)
- 07_browser_sub_rec.md:148 :: "⭐ TR in Summer — CONFIRMED RUNNING, WITH DATES" (## depth-2; the file's self-declared single highest-value item; grep → 0)
- 07_browser_sub_rec.md :: "⭐ Membership Assistance Program — THE ODSP PROOF RULE" (Abilities Centre; grep → 0)
- 15_pass2_thin_axes.md:501 :: "⚠ Canadian Guide Dogs for the Blind — unsettled Durham catchment [RECOVERED]" — marked RECOVERED by pass 2 and STILL not in the pool (grep 'Guide Dogs' → 0)
- 15_pass2_thin_axes.md:511 :: "⚠ Durham's OW page omits a MANDATORY disability benefit — guide/service-dog allowance [RECOVERED]" — same: marked RECOVERED, absent
- 15_pass2_thin_axes.md:829 :: "⚠ Sex Trade Housing Support Program (STHS) — may have quietly ended" (stigmatised class; grep STHS/'Sex Trade' → 0)
- 08_axes_sub_stigma2.md :: "Durham Region Health Department — Sexual Health Clinics (Oshawa + Pickering)" (grep 'Sexual Health' → 0)

### LA-2. The extractor also mutilates names and promotes non-candidates
- **A verbatim duplicate pair:** D225 = D277 ("And it corrects my own eSCRIBE absence"), same
  provenance, same content, two cand_ids.
- **Em-dash truncation destroys entity names:** D218 "PERMANENT CLOSURE" (is: DRT Guest Services
  counter closure), D214 "B4. SUCCESSOR TRACED" (is: Lakeridge/DMHS supportive housing), D171
  "(b) AGENCY designation" (is: CFSD, Durham's ONLY designated FLS agency), D121/D122/D123
  (names are rhetorical fragments; content is CCD transportation / Abilities Centre / Region
  poverty grants + Grandview dental), D166 "A4. EDIT candidate", D278 "Non-uniformity".
  A verifier triaging the register by name cannot see what these rows are.
- **VERIFIED ABSENCES ingested as candidates:** D279 "Leak forgiveness / bill adjustment" and
  D281 "AREA designation" are absence findings now sitting in the pool as VERIFY-FIRST rows —
  the inverse of method item 125's "gap record read as proof of presence".
- **The disposition column carries zero information:** 281/281 rows are VERIFY-FIRST, including
  the absences and the duplicate — dispositions claimed by finder files (e.g. "recorded as
  landscape, not a row") did not survive ingest.
- **D174 duplicates D002** (Whitby Inclusion Services) because a decorated re-visit heading was
  ingested as a new entity.

### LA-3. Grandview phantom-agency check (task-specific): PASS
D261 "Grandview Kids Preschool Speech and Language Program" correctly models preschool speech as
a Grandview programme; no separate "Durham Preschool Speech and Language" phantom agency row
exists. D060/D085 ("Grandview Kids" / "Grandview Children's Centre") ARE a same-entity duplicate
pair from different modalities, plus D086 (Grandview School Authority — genuinely distinct).

### LA-4. Freeze integrity
Content hash ec08e011cc86 verified at start (and re-verified at end — see bottom).

## CATEGORY-AXIS COVERAGE TABLE (00_category_axes.md — all 18, by name)

| axis | finder coverage | pool-level state |
|---|---|---|
| Indigenous-specific | 08_axes AXIS 1 (MNO Whitby office, ELCC DRC, DSSP; Friendship-centre absence VERIFIED at its grain; MSIFN OW question UNSETTLED, recorded honestly) + 06_snowball_sub_seac (Binnoojiiyag/Scugog Island CONFIRMED) | MNO rows in pool (D165/D244/D245); Binnoojiiyag EDIT DROPPED; Bawaajigewin never swept (critic lead) |
| Francophone | 08_axes_sub_franco: AREA designation VERIFIED ABSENT (no Durham FLSA area), AGENCY designation = CFSD (exactly one); French boards touched via seac/franco files; D268 Viola-Léger | D171 name mutilated; D281 absence sits as a candidate row |
| EarlyON specialized developmental | 02_211index_smartstart (SmartStart hub, KEyON REST API instrument), D248 ICD | covered |
| Fee-for-service agency layer | 08_axes B-section (Sunshine Learning D167, ABA Kids D168, Nexus ABA D169) | covered |
| Epilepsy / condition associations | 02_211index + 08_axes (Epilepsy Durham D058, Ostomy D170, Parkinson D251) | covered |
| Home-delivered meals | 08_axes F2 (CCD MoW hot+frozen, 16+, no-gate finding, BROCK WEDNESDAYS-ONLY) + 15_pass2 | block DROPPED; D263 lacks the Brock fact |
| SEAC rosters | 06_snowball_sub_seac (DDSB + DCDSB enumerated; French boards checked via franco leg) | covered; cross-board finding block dropped |
| Volunteer transport | 08_axes F1 + 05_news (CCD Transportation, hardship fee cap) | content survives only inside mangled D121 |
| Adapted sport & recreation | 06_snowball BATCH 2 (ParaSport registry FULL 231-club enumeration) + 07_browser_sub_rec | covered (DRCB D125, Steelhawks D126, Pickering FC D127); Abilities Centre TR-in-Summer + MAP blocks dropped |
| Hospice-palliative under 65 | 08_axes_sub_stigma (VON D172/D253; Oak Ridges D173/D254 the only open residential hospice) | covered |
| Sexuality & relationships (stigmatised) | 08_axes_sub_stigma2 + 15_pass2: LRCSS S.A.F.E. Hub (own-site leg run) | S.A.F.E. Hub ABSENT from pool — axis effectively empty at register level |
| Justice involvement (stigmatised) | stigma2 (DMHS Court Support), 02_211index (CJAD D045, JHS D270), seac (DFCC rebrand traced) | covered; Court Support block dropped |
| Emergency-services registries | 08_axes (Autism Registry D246, Vulnerable Person Registry D247) | covered |
| DTC / RDSP help | 08_axes + stigma2 (CVITP clinics D265, ID & Benefits Hubs D212/D264) | covered-thin; no RDSP-specific body found by anyone — absence not formally grain-named |
| Food security with disability hook | 15_pass2 (Columbus delivery-only D256, St. Andrew's home delivery D258, CCD Food Box D271, CMHA Hub D272) | covered |
| Service-dog organisations | 15_pass2 (Lions Foundation D259/D266; Canadian Guide Dogs BOTH-SIDES catchment question) | Canadian Guide Dogs block DROPPED |
| Military-family / MFRC | 08_axes (Toronto MFRC area-of-responsibility names Durham D249; SOT D250/D267; CAF domain-relocation instrument note) | covered |
| Institutions as provider surfaces | 06_snowball_sub_inst (Ontario Shores, Lakeridge sitemap, Durham College clinics; Ontario Tech/Trent in hunt) + 07_browser_sub_lakeridge | covered; several depth-2 rollup blocks dropped |

**ZERO-coverage axes: NONE** — every inherited axis has an assigned sweep in the corpus. The
exit-condition risk in Durham is not unswept axes; it is that the REGISTER does not reflect the
sweep (S1).

## HUNT RECORD — sources, angles, queries (including empties)

Local corpus/pool analysis (Bash/python, no search cost):
1. Freeze hash before: ec08e011cc86 ✅ (and after — below).
2. Pool enumeration: 281 rows, all VERIFY-FIRST; name/disposition/duplicate scans.
3. Provenance diff: every `###`-level candidate block in 24 finder files vs ingested set —
   the LA-1 drop list; ingest-rate-by-heading-depth measurement.
4. Entity greps against pool (empties that MATTER): Autism Ontario 0 · Bawaajigewin 0 ·
   Canadian Hearing 0 · Kerry('s Place) 0 · Children's Aid 0 · Homemaker 0 · DAHR 0 ·
   Blue Door 0 · S.A.F.E. (literal) 0 · Saturday Respite 0 · STHS 0 · Guide Dogs 0 ·
   R.F.A.P. 0 · Ajax Inclusion 0 · My Place 0 · Aja Support 0 · Employment Services
   Consortium 0 · Binnoojiiyag 0 · Jordan('s Principle) 0 · wednesday (MoW context) 0.
5. Corpus greps (to distinguish "sweep missed" from "ingest dropped"): Autism Ontario,
   Kerry's Place, CHS, CNIB, DeafBlind, Surrey Place, Markham Stouffville → all PRESENT in
   02_211index.md's 78-row wider-base table → loop items, not world-misses. Bawaajigewin →
   0 hits corpus-wide → genuine sweep miss (lead). MSIFN → swept properly by 08_axes.
6. Region-wide-claim scan: 60/281 rows claim region-wide catchment with zero northern-town
   token (list in my working notes; examples in S2).
7. repo greps: data/local_resources.csv + programs.csv for Binnoojiiyag/Jordan's Principle →
   carried under SIMCOE only (verbatim rows quoted in session; catchment omits Scugog Island,
   exactly as 06_snowball_sub_seac measured).

Web checks (WebSearch ×2, WebFetch ×4):
8. WebSearch "Bawaajigewin Aboriginal Community Circle Durham Oshawa Ontario" → live org,
   bawaajigewin.ca; RFECY 2025 Indigenous PDF surfaced.
9. WebSearch "Kinark lead agency child youth mental health Durham Region Ontario" → Kinark =
   MCCSS Lead Agency for Durham CYMH (kinark.on.ca/about-us/lead-agency, leadagency.kinark.on.ca).
10. WebFetch bawaajigewin.ca (home) → Durham Region catchment, Oshawa address, no disability
    hook published. WebFetch /programs → cultural programming, 2025 dates; hook still absent →
    LEAD not find.
11. WebFetch rfecydurham.com 2025-Indigenous-Supports-Resources.pdf → names Bawaajigewin,
    Binnoojiiyag, Hope for Wellness, MNO, ONWA for Durham.
12. WebFetch scugogfirstnation.com/departments/ → Health & Social Services dept (Health
    Programs · Family Services · Youth · Education); NO OW mention → finder's UNSETTLED stands.
    WebFetch scugogfirstnation.com/health-programs/ → 404 (my guessed path; recorded so nobody
    reads a failed guess as an absence).

**I did NOT run out of WebSearch** — 2 WebSearch calls used, ~200-call tree ceiling nowhere
near. The critic pass deliberately spent its budget on the corpus-vs-register diff per the W1
addendum; world-hunting was targeted at corpus holes only (Indigenous axis, lead-agency tier).
Sub-agents spawned: NONE. Total tool calls this pass: ~28. Runtime: single session.

## Freeze verification at finish
ec08e011cc86
Content hash at finish: ec08e011cc86 — MATCHES the freeze (ec08e011cc86). The pool did not move under me.
