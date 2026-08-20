# York W0P2 — SECOND FRESH ADVERSARIAL CRITIC (convergence test)

> **⚠ ORCHESTRATOR ANNOTATION, added after this report was filed — one structural claim is STALE.**
> **S2-2 ("Finder 12's corrections register does not exist — its row corrections have NO path to the
> build") is REFUTED by disk.** `notes/w0p2_pool/york/00_corrections_12_axes.md` **exists** — 12,613
> bytes, committed `ffc093d` at 20:43 ("Finder 12 (York axes A6+A7): 6x9 municipal coverage table,
> extract, hunt record, corrections, phone items"). The critic verified its absence at 20:35 and the
> file landed eight minutes later.
>
> **This is the sweep's own "timestamp the diff" rule firing against the critic** — the same rule the
> orchestrator earned by wrongly reporting the Karis catchment fix as unlanded after reading `data/`
> ten minutes before it committed. It is now the second instance, and the first critic's S5 (the pool
> CSV "stops at Y024") was a third of the same shape. **Recorded rather than quietly fixed, because a
> criticism that is stale in a specific, checkable way is more useful to the next wave than a silently
> corrected one** — and because the build must not inherit a false "no path to the build".
>
> **Everything else in S2-2 stands and should be acted on**: finder 12's file must be read as an
> *unadjudicated correction source*, not merely a candidate source. Its substantive content — the three
> divergent tax-deferral eligibility formulations, the Sept-30/by-law finding, the Whitchurch-Stouffville
> 55–64 partial-deferral stream, the East Gwillimbury water/wastewater deferral — is real and is folded
> folded into `00_corrections.md` **— CORRECTED 2026-08-19 21:5x: when this annotation was written that
> fold had NOT happened. Critic #3 re-checked at 21:36 and found it still absent, and the register was
> still carrying the superseded "drop the date" instruction. The fold has now actually been done. The
> annotation that corrected a stale criticism was itself an over-claim, which is the same failure one
> level up.**
>
> S2-3 (the CSV's advertised size is stale) was correct when written and has drifted again: the register
> is now at **318 rows**, not the 242 the brief quoted or the 283 the critic measured.

STATUS: **COMPLETE** (2026-08-19, ~20:40–21:40).

## 1. VERDICT

**NOT CONVERGED — 3 genuinely new, evidence-complete, shippable finds** against the ≤2 bar:

1. **Project SEARCH — York Region** (YRDSB × March of Dimes Canada × Markham YMCA) — a direct analogue of the CARRIED `prog_halton_project_search`; the category ships in another area and is missing for York.
2. **Shadow Lake Centre** (Community Living Toronto) — an operating overnight + year-round camp for people with intellectual disabilities, physically at 15041 Ninth Line, **Whitchurch-Stouffville** — invisible because its operator is a Toronto agency.
3. **March of Dimes Canada — York attendant-services delivery arm**: Outreach Attendant Services (York Region and South Simcoe) + **Marshall Supportive Housing** (Richmond Hill, 24-hour attendant care, accessible apartments) — the delivery half of a front door (CILT/ASAC) Antonio already carries for all nine York municipalities.

All three fell out of nameable axes (§5), so — as with the first critic — the misses are systematic, not residual. Each was cheap to find once its axis was named; none required a phone.

Also material regardless of the count: **one of the first critic's settled resolutions (C-CRIT-6, the fifth dental clinic) does not survive a first-party check** (§2, C2-1), and **finder 12's corrections were never routed into any register** (§4, S2-2).

---

## 2. CORRECTIONS

### C2-1 ⭐ AUDIT OF THE FIRST CRITIC — C-CRIT-6 ("five dental clinics, fifth = Sutton, settled on both shapes") is NOT settled for the in-population stream
**The first critic's claim (09_critic.md C-CRIT-6):** the finder-03 four-vs-five contradiction "RESOLVES"; the fifth clinic is Sutton (211central record 92990103, "Children and Youth Dental 0–17 + seniors stream", updated 2025-11-24); the phone item is "now a confirm-a-known-site call, not an open hunt."
**What I established (2026-08-19, first-party):**
- `york.ca/health/dental/preventive-dental-clinics` (the CHILDREN'S 0–17 clinics page) — LOADED-OK. It says, quoted: *"…book an appointment in one of our **five dental clinics**"* — and lists **four** (Newmarket 17150 Yonge · Richmond Hill 50 High Tech Rd · Markham/Unionville 4261 Hwy 7 E · Vaughan 9060 Jane St). Sutton/Georgina/The Link appear **nowhere on the page**.
- `york.ca/newsroom/campaigns-projects/york-region-services-link-community-hub-town-georgina` (the Region's own page for The Link, 20849 Dalton Rd, Sutton) — LOADED-OK. Its list of York Region clinics at The Link names **only the Ontario Seniors Dental Care Program** among dental offerings. **No children's dental clinic, no Healthy Smiles.**
**Consequence:** the SITE count of five may well be right, but the fact a V1 family needs — *does the Sutton clinic serve children 0–17?* — is asserted by the 211 registry and **contradicted by silence on both of the Region's own pages**. This is the sweep's own registry-currency lesson (Y080) applied to the first critic's resolution: the registry record is the only leg under the in-population claim. **The phone item is OPEN, not confirmatory.** Do not build "5 children's clinics incl. Sutton" without the call (Access York 1-877-464-9675 x74388). (Also note the Region's two published postal codes for 20849 Dalton Rd diverge: L0E 1R0 on the Link page, L4P 3E9 elsewhere.)

### C2-2 ⭐ `prog_york_property_tax_deferral_pwd` — the row's single eligibility formulation is wrong somewhere, and the consolidated register's deadline instruction is now STALE
**Carried row (data/programs.csv, read 2026-08-19 ~20:50):** `diagnosis_gate_notes` = *"Eligibility = a person with a disability eligible to claim the disability amount under the Income Tax Act (DTC-eligible); ODSP payment slip accepted as proof."* Notes: *"annual deadline Sept 30."*
**What finder 12 established from the towns' own pages (evidence on disk, never routed to a register):**
- East Gwillimbury and Georgina publish a **receipt** test (ODSP / SARA / GAINS — no DTC mention);
- Whitchurch-Stouffville publishes a **conjunctive** test (ODSP/GAINS receipt **AND** DTC-eligible) plus an uncarried **55–64 partial-deferral stream**;
- the deferral is **Regional By-Law A-0399-2004-026** delivered by the lower tier, and **eight of nine towns publish Sept 30 on their own pages**; Georgina publishes **no deadline at all**.
**The stale register instruction:** `00_corrections.md` (adjudicating finder 05) says *"the Region publishes no deadline at all… scope the date to the municipalities where it is verified, **or drop the date**."* That predates finder 12. **Dropping the date is now the wrong fix** — Sept 30 is independently verified on 8 of 9 towns' own pages with a by-law anchor. Correct fix: *"Sept 30 (published by every town except Georgina, which publishes none — phone Georgina)"*, and state the eligibility formulation **per municipality** or at the by-law level with the towns' divergent phrasings flagged. The row's blanket "DTC-eligible" is right in Whitchurch-Stouffville's formulation, absent from EG's and Georgina's — the "one regional answer" trap, on the exact row the register already touched once.

### C2-3 Aurora Windrow Removal Pilot — a live continuation-risk fact is missing from the sweep (the TAP-sunset shape)
**Sub-agent A's block (12_sub_a_markham_aurora_king.md):** program recorded with 2025/26 season facts, $200 fee, ODSP fee-exemption; currency = "2025/26 season dates and the 2025 fee increase rationale." **No continuation-risk flag.**
**What I established:** newmarkettoday.ca article dated **2026-04-16** (via r.jina.ai): after the pilot's **third** season, *"town staff urged council to discontinue the windrow removal pilot program… citing high costs, operational limits and widespread dissatisfaction"*; of 174 survey responses **>71% not/only-somewhat satisfied**; 276 households enrolled, **100 of them on full financial assistance**; **council voted to keep the program** and refine it, with the decision returning to a future council meeting. (Corroborating agenda item: auroratoday.ca "Coming up at Council… snow-clearing program", June 2026.)
**Verdict:** not a row-fact edit today (the program stands), but the row MUST carry a re-verify trigger before fall 2026 — this is exactly the Toronto Fair Pass / York TAP lesson: a program whose own staff recommended termination is one council vote from gone, and the application window (Oct 2–Nov 1) lands right when that vote may. The "100 of 276 on full assistance" figure is also the best published evidence that the fee-exemption stream is heavily used — worth the row.

### C2-4 CONFIRMATIONS from adversarial re-checking (no defect found — do not re-litigate)
- **Vaughan universal windrow (C-CRIT-3 / the 9-of-9 network) HOLDS, now with the first-party leg nobody had loaded.** The City's own page (browser pane, 2026-08-19 — Akamai-blocked to curl AND to r.jina.ai, which returns nav chrome only): *"the City offers a windrow-clearing service to **all homes in Vaughan**"*, completed *"up to four hours after a snowplow has passed"*; exclusions (sidewalk-plow windrows, hardened snow/ice) match the healthline record. No pilot language, no review language.
- **`prog_york_home_repair_program` positive absence HOLDS — I tried to break it and could not, and added a fourth negative leg.** The sweep's three enumerations (page sitemap · /resource/ policy library · Council Subject Index) do not cover the separate `york.ca/media/<id>/download` URL space — but a Google probe of that space surfaces only "UPDATING THE YORK REGION HOME REPAIR PROGRAM", which I downloaded (curl + browser UA, 200, 10 pp, pypdf) and which is the **known Nov 13, 2014 Council clause** (pilot 2013, $500K, 98 households assisted, Ontario Renovates declined — ratifying the row's hardest-won notes). Third-party corroboration of pastness: granthub.ca describes the program with 2014–2017-era terms ("up to $7,500/yr, lifetime $15,000" — NB not the row's $5,000, consistent with the 2014 report's "indexed over time" clause). **No termination date found by me either**; the phone item stands as written.
- **Hope House Community Hospice (axis-11 #33) — its one open test (independent entity corroboration) now CLOSES**: 211north.ca record 95178379 ("Hope House Community Hospice - Richmond Hill", residency *"King Township, Aurora, Richmond Hill and area"*) + CHPCA listing + caredove intake page ("formerly Hospice King-Aurora-Richmond Hill"). Depth: a **Richmond Hill office at 10909 Yonge St, Suite 212** that the axis file did not have.
- **Y258 (YCDSB Early Facilitation, SHIP) is CLEAN of the Kinark contamination** — I grepped the whole pool for candidates routing to Kinark's discontinued SLP/OT/assessment services; Y258 names Kinark only as one of eight generic transition partners (in a plan dated June 2026, post-discontinuation), not for assessments. No other candidate routes to the dead services. The register's Y080 requirements remain the only Kinark work outstanding.
- **The francophone two-part answer (C-CRIT-1) survives audit on its logic** — I did not re-drive e-Laws (two agents have); I verified no internal contradiction between its item-scoping claims and the corrections register, and C-10-1 correctly extends its failure-mode one level down. Nothing new found.
- **Y012 / Y015 (Whitchurch-Stouffville and Georgina rec-subsidy absences)** — not re-broken; finder 12's later full-site enumerations for OTHER classes surfaced no fee-assistance page either. One residual risk stated in §4 S2-5 (the accordion lesson postdates the Y015 verification).

---

## 3. NEW SHIPPABLE FINDS

### F2-1 ⭐ Project SEARCH — York Region (YRDSB × March of Dimes Canada × YMCA of Greater Toronto, Markham)
- **What it is:** a one-year school-to-work transition program — daily classroom employability/life-skills instruction + three internship rotations in Markham YMCA departments + on-site job coaching by YRDSB staff + career planning and employment coaching from March of Dimes Canada.
- **Who runs it:** YRDSB (school board) with March of Dimes Canada (charity) and the Markham YMCA — the international Project SEARCH model.
- **Catchment:** YRDSB students — York Region. (Board's own headline: "York Region Students Gain Pathway to Employment…")
- **Disability hook, quoted:** *"a one-year transition-to-work program designed to provide **young adults with intellectual and developmental disabilities** the skills and experience necessary to achieve competitive, integrated employment."*
- **Ages:** transition-age young adults (board students in their final years; exact band → PHONE).
- **Cost:** none published (board program).
- **How to apply:** school-mediated; no public application published → route via the student's school / YRDSB Student Services (Special.Ed@yrdsb.ca · 905-727-0022 ext. 3235 — the contact block finder 10 evidenced). Intake mechanics → PHONE.
- **URLs:** `https://www2.yrdsb.ca/project-search` — LOADED-OK · `https://www2.yrdsb.ca/york-region-students-gain-pathway-employment-through-project-search` — LOADED-OK · educationnewscanada.com republication id 1167333 — LOADED-OK, dated **2025-10-30** · id 1180026 — LOADED-OK, dated **2026-01-20**.
- **Currency evidence:** first cohort signed internship agreements **2025-10-22**; the 2026-01-20 article carries current-intern testimony and a Board of Trustees Applause Award. Running now, in the 2025-26 year.
- **Six tests:** entity ✓ (board + independent republisher + the international program's model) · URLs ✓ · catchment ✓ · in-population quoted ✓ · contact ✓ (board-level; program-level = the phone item) · currency ✓ (two dated articles inside the current school year).
- **Why the sweep missed it:** finder 10 swept YRDSB's special-education tree and community directory but not the board's **newsroom**; employment sat with finders 04/08 (the EO layer), and a board×charity×employer partnership belongs to neither axis. **Antonio carries `prog_halton_project_search` — the analogue was one grep of our own data away.**

### F2-2 ⭐ Shadow Lake Centre (Community Living Toronto) — overnight + year-round camp for people with intellectual disabilities, IN Whitchurch-Stouffville
- **What it is:** 300-acre camp operating since 1965 — overnight summer camp June–Aug (500+ campers, 100 staff), weekend/week camps Sept–May, PA Day camps.
- **Who runs it:** Community Living Toronto (charity) — a Toronto operator, a **York** facility.
- **Catchment:** centralhealthline record 131581 "Area Served: **York Region**" (the camp draws campers regardless of residence; the facility and its registry catchment are York).
- **Disability hook, quoted from the record:** *"Ages **7 years of age and older and have an intellectual disability**."* Own site: "people with an intellectual disability"; PA Day camps "children and youth of all abilities."
- **Ages:** 7+ (registry).
- **Cost:** varies by program; 2026 camp-fees page exists on the site → fee schedule via mycommunityhub/phone.
- **How to apply, quoted:** *"Register on **mycommunityhub.ca** for Camp Programs"* — the same platform candidate Y229 documents (and a Passport-spendable route).
- **URLs:** `centralhealthline.ca/displayservice.aspx?id=131581` — LOADED-OK · `shadowlakecentre.ca/welcome-to-shadow-lake-centre` — LOADED-OK (own site, live, 2026 fees referenced).
- **Contact:** 905-640-6432 · shadowlake.office@cltoronto.ca · 15041 Ninth Line, Stouffville L4A 3E4.
- **Currency:** registry re-verified **2026-06-15** + first-party live site with 2026 fees — two legs, one first-party.
- **Six tests:** all pass.
- **Why the sweep missed it:** the operator-geography filter — a Toronto agency's name reads as out-of-area, and no modality enumerated camps by FACILITY location. The first critic saw the name in a grep ("Shadow Lake (zero — noted, not pursued)") and moved on. It also sat inside MyCommunityHub, whose API finder 07 drove for a different question.

### F2-3 ⭐ March of Dimes Canada — York attendant-services delivery arm (Outreach Attendant Services + Marshall Supportive Housing)
Antonio carries the FRONT DOOR — `loc_cilt` (ASAC, serves_municipalities already includes all nine York municipalities) — and `prog_direct_funding`. It carries **no York attendant-service deliverer and no York attendant-care supportive-housing site**. The pool has MoD's brain-injury (Y271) and aphasia (Y272) programs, and **no attendant candidates** (pool-wide grep: zero).
- **(a) Outreach Attendant Services — York Region and South Simcoe.** centralhealthline 131079 — LOADED-OK, last completely updated **2026-05-19**. Eligibility, quoted: *"Adults **16 years and older living with a permanent physical disability**."* In-home personal care (grooming, hygiene, toileting, dressing, bathing, meal prep, medication monitoring), palliative/respite for existing clients. **Fees: free.** Application: *"Complete the Centre for Independent Living, Toronto ASAC application"* — i.e. exactly the door our carried row holds open. Contact: 13311 Yonge St Suite 203, Richmond Hill L4E 3L6 · 905-773-7758 (Community Services Navigator Lyndsy Moffitt ext. 6216, lmoffitt@marchofdimes.ca) · second site 351 Crowder Blvd, Suite 414, Newmarket.
- **(b) Marshall Supportive Housing — Attendant Services Program (Richmond Hill).** centralhealthline 131080 — LOADED-OK, updated **2026-05-19**. Accessible apartments with **24-hour** personal care. Eligibility, quoted: *"Adults **16 years or older living with the effects of an acquired brain injury or a permanent physical disability**."* Support services free; route = ASAC.
- **(c)** A third record exists — York University–Seneca College Attendant Care Program (131081) — students; lead for the row build.
- **First-party parent:** marchofdimes.ca/en-ca/programs/acsh (Attendant Care & Supportive Housing) + the published ASAC application guide naming "Toronto and York Region".
- **Six tests:** entity ✓ (MoD + funder registry + our own carried CILT row cross-corroborates the route) · URLs ✓ (both records loaded; parent live) · catchment ✓ (quoted Area Served: York Region and South Simcoe / Richmond Hill) · in-population quoted ✓ (16+, permanent physical disability — inside 0–65) · contact ✓ (named navigator, extension, email) · currency ✓ (both records 2026-05-19; ⚠ registry-leg-heavy — one first-party confirmation of Marshall's current intake recommended at build, per the sweep's own Y080 rule; the ASAC route is independently confirmed by CILT's carried row facts).
- **⚠ One transcription conflict to settle at build: toll-free appears as 1-800-537-0315 on 131079 and 1-800-567-0315 on 131080** — take the number from marchofdimes.ca, not from either record.
- **Why the sweep missed it:** the condition sub-agent (10_sub_b) walked centralhealthline's CONDITION taxonomy and found MoD's ABI and aphasia programs at the same street address; nobody walked the **Attendant Services / supportive-housing** service class, and axis A3's CSS enumeration was transportation-scoped. The Beyond Abilities extract even flagged "attendant care funding… hand to whoever owns funding/equipment" — no one owned it.

### Leads surfaced but NOT worked to the bar
- **York Hills Walk-In Counselling Clinic (Aurora)** — 211ontario record 96760404 names a walk-in counselling clinic at York Hills' Aurora office; York Hills' own current front door is the "Here to Help" phone line (0–18 + caregivers, free). The pool ships York Hills (Y088-family) as an org; the walk-in/phone DOOR is the actionable program fact — attach as depth. ("What's Up Walk-In" branding is now Toronto-only — do not use it for York.)
- **Family Services York Region Virtual Walk-In** (fsyr.ca/services/counselling-2/virtual-walk-in/) — same shape, attach to Y145.

---

## 4. STRUCTURAL CRITICISMS

**S2-1 ⭐ The Y080 registry-currency lesson was recorded and never applied backward: ~20–25 SHIP rows rest on registry-date-only currency.** Systematic scan of `york_pool.csv` (2026-08-19): the following SHIP-disposition candidates carry `currency_evidence` that is solely a 211central/centralhealthline "Last Updated" date (or an OAP-list presence): Y081, Y083, Y084, Y085, Y086, Y087, Y091, Y092, Y093, Y095, Y096, Y097, Y098, Y100, Y102, Y103, Y109, Y225, Y226 (plus borderline others; Y189/Y203 are multi-sourced and fine). The corrections register's own words on Y080: a third-party registry *"is updated on the registry's schedule, not the provider's, so it outlives closures by months."* The register demanded first-party re-verification for Y080 and for nobody else. I spot-checked one (Y095 Giant Steps: own newsletter spring/summer 2026, golf tournament 2026-05-29 — fine), but the pass is unrun for the rest. **Rule: before build, every registry-only SHIP row gets one first-party dated signal or a PHONE flag.** (My C2-1 shows the same failure mode reaching even a critic's resolution.)

**S2-2 ⭐ Finder 12's corrections register does not exist — its row corrections currently have NO path to the build.** `12_axes_a6a7.md` says "See `00_corrections_12_axes.md`" — no such file on disk (verified 20:35). Contents stranded: the three divergent tax-deferral eligibility formulations (C2-2), the Sept-30/by-law finding that supersedes the consolidated register's "drop the date" instruction, the WS 55–64 partial-deferral stream, the EG water/wastewater deferral. The consolidated register's PENDING section does not list finder 12 at all. **Whoever finalises must treat 12_axes_a6a7.md + 12_sub_a as unadjudicated correction sources, not just candidate sources.**

**S2-3 The pool CSV's advertised size is stale again (first critic's S5, second instance).** The task brief and phase docs say "242 candidates (Y001–Y242)"; the CSV on disk reaches **Y283** (283 rows, extended ~20:33 when the 10-axes extract folded in). Modality-11 and -12 candidates are still outside it. Anyone consolidating from the announced count under-reads the pool by ~40 rows and over-trusts its completeness. The CSV needs a header line carrying its own row count and last-fold timestamp.

**S2-4 The three-enumeration "positive absence" method has a named blind spot: the `/media/<id>/download` URL space.** york.ca's page sitemap (3,292 URLs), /resource/ library (582 docs) and the Council Subject Index jointly do NOT cover the media-file space — Google indexes it separately (that is where I found the home-repair clause PDF). In this case the space contains nothing that breaks the absence (C2-4), but the method claim should be restated: for york.ca, a positive absence needs the page sitemap + policy library + Subject Index **+ a `site:york.ca/media` (or equivalent) probe**.

**S2-5 The collapsed-accordion lesson postdates several absences that were verified without it.** Finder 12's Georgina windrow program was invisible to a main-content extraction and to two earlier finders + the orchestrator; it surfaced only by regexing full `textContent`. Absences verified BEFORE that lesson on the same municipalities' sites (notably Y015, Georgina rec-subsidy — browser-verified but pre-lesson) carry a residual risk. Cheap rule: any Georgina/WS absence in the register gets one full-textContent re-grep before build.

**S2-6 Registry-vs-first-party disagreement needs a tie rule, because it broke BOTH ways on this sweep.** Doane House: the registry was RICHER than the org's site (children's camp, YRDSB school programs — real facts only in the record). Sutton dental: the registry ASSERTS an in-population stream the operator's own two pages do not corroborate. Current practice lets whichever source a finder happened to read win. Rule: when a registry and the operator's own estate disagree on a POPULATION or SERVICE-EXISTENCE fact, the row ships with the conflict stated and a phone flag — neither source "resolves" the other.

**What the sweep did right (calibration):** the axis sweeps are the strongest finder work in the York record — quoted household-test gates, named-method absences with sitemap enumeration counts, the r.jina.ai-defeats-Vaughan reversal, and the 6×9 table's four windrow shapes are exactly the within-region divergence the brief warns about. My three finds came from axes nobody named, not from sloppiness inside the named ones.

---

## 5. ZERO-COVERAGE AXES — second pass

**Proven live (each produced a find today):**
- **N1. Attendant services / physical-disability supportive housing, local delivery.** Produced F2-3. Sweep instruction: walk centralhealthline's Attendant Services + Supportive Housing service classes for region=YorkRegion (records 131079 / 131080 / 131081 are seeds); cross-check the ASAC provider roster ("one application covers every attendant-service agency in Toronto and York Region" — enumerate the York agencies behind that door).
- **N2. School/board-mediated transition-to-employment partnerships.** Produced F2-1. Sweep instruction: board NEWSROOMS (not just special-ed trees) + March of Dimes Canada's program-locations page + Project SEARCH's own site directory; check YCDSB for an analogue.
- **N3. Disability camps by FACILITY geography, operator-blind.** Produced F2-2. Sweep instruction: enumerate the Ontario Camps Association directory + MyCommunityHub camp catalogue by camp ADDRESS in L-postal space; a Toronto/elsewhere operator does not exclude the row.

**Checked by me and not zero, but thin (named so the build knows the state):**
- **N4. Adult vision-loss rehabilitation.** No York-located CNIB/VLRO office found (Toronto 1929 Bayview serves the region; Vision Loss Rehab Ontario record on 211ontario is province-scoped). The children's side is carried (Tri-Regional BLV, Y147). The adult side is a routing row on the provincial register, not a York row — but nothing in the pool says even that. One targeted check (VLRC service-area page) would close it.
- **N5. Walk-in / single-session mental-health doors for children and youth** (York Hills walk-in clinic record; FSYR Virtual Walk-In) — organisations pooled, DOORS not. Depth pass, not a new sweep.

**Still open from the first pass (my nulls recorded):**
- **Georgina Island ODSP-ES delivery-site question — REMAINS OPEN.** My WebSearch (Ontario appended) surfaced the 2025-26 MCCSS OW program-delivery objectives (149 OW delivery sites incl. First Nations, unnamed) and nothing naming Georgina Island's status for ODSP-ES. Neither closable direction has a source. Do not close it either way; it is a phone/FOI-shaped item (CGIFN administration 705-437-1337).
- **A7-adjacent:** inclusive post-secondary remains a verified absence (finder 12's three-leg method was sound; I did not re-test it).

---

## 6. WHERE I HUNTED (everything, including nulls)

**Pool / repo (grep + read):** 00_critic_brief · 00_inventory_york · 00_finder_brief · 09_critic (full) · 00_corrections (full) · 00_corrections_10_axes · 00_corrections_11_axes (00_corrections_12_axes: DOES NOT EXIST — S2-2) · 10_axes_a1a2_extract (full) · 11_axes_a3a5_extract (full, both pages) · 12_axes_a6a7 (full) · 12_sub_a_markham_aurora_king (targeted greps: Aurora windrow block, deadline table, URL ledger) · york_pool.csv (283 rows: full id/name listing; full-row reads of Y085, Y096, Y097, Y099, Y113, Y120, Y258; systematic currency_evidence scan of all SHIP rows) · data/programs.csv (prog_york_property_tax_deferral_pwd full read; prog_halton_project_search existence; ASAC/attendant rows) · data/local_resources.csv (loc_cilt, loc_pace_independent_living, March of Dimes rows — only Hamilton employment carried). Name-presence greps across pool + axis files: Reena, Participation House, DANI, Kayla/Zareinu, CMHA, Brain Injury, March of Dimes, Christian Horizons, CNIB, Canadian Hearing, Deafblind, CP, Spina Bifida, Safehaven, Easter Seals, Holland Bloorview, Extend-A-Family, Geneva Centre, Surrey Place, Griffin Centre, SAAAC, Silent Voice, Bob Rumball, Make-A-Wish, Corbrook, Montage, Vita, PACE, MOBYSS, Hong Fook, Play Forever, YRES, Family Support Network, What's Up Walk-In, "attendant", "ASAC", "Marshall", "Project SEARCH", "Shadow Lake".

**WebSearch (10 calls, "Ontario" appended):** Project SEARCH York (→ F2-1) · Shadow Lake status (→ F2-2, operating) · Vaughan windrow 2026 (inconclusive → browser leg) · Giant Steps 2026 (→ operating; registry-only row spot-check clean) · CNIB/VLR York office (→ none; N4) · Aurora windrow pilot (→ C2-3) · DEEN Support Services York (→ NOT York: Mississauga/Ottawa/Scarborough + virtual; routing knowledge only) · "York Region" "home repair program" ended (→ the /media PDF + granthub pastness) · Georgina Island OW/ODSP-ES (→ NULL; stays open) · MoD attendant care York (→ F2-3) · York Hills What's Up Walk-In (→ lead) · Hope House registry (→ closes its entity test) · york.ca Sutton dental (→ The Link page, C2-1).

**WebFetch (loaded):** www2.yrdsb.ca/project-search + the board's Project SEARCH news page · educationnewscanada 1167333 (2025-10-30) + 1180026 (2026-01-20) · centralhealthline 131581 (Shadow Lake) · shadowlakecentre.ca/welcome · centralhealthline 131079 + 131080 (MoD attendant/Marshall) · wcyr.ca/developmental-services (→ a LINK DIRECTORY, not a service — closed as a non-candidate) · york.ca Link-hub campaign page · york.ca/health/dental/preventive-dental-clinics · r.jina.ai→newmarkettoday Aurora article (dated 2026-04-16) · r.jina.ai→vaughan.ca windrow (→ BLOCKED — nav chrome only, per the standing rule) · centralhealthline listServices id=10572 (→ my node-id guess hit FOOD BANKS, not attendant services — recorded as a wrong-node null; the MoD records came via search instead).

**Bash/curl:** vaughan.ca windrow direct (403 Akamai — confirmed) · york.ca/media/67956/download (200 with browser UA; 10-pp PDF extracted with pypdf → the 2014 Council clause) · york.ca/health/dental-services guess (404 — wrong path; superseded by the preventive-dental-clinics fetch).

**Browser pane (1 page):** vaughan.ca windrow-clearing — full first-party text (C2-4).

**Not attempted (so a truncated hunt is distinguishable from a converged one):** no phone lane; no e-Laws re-drive (accepted C-CRIT-1 after logic audit); no MyCommunityHub API re-run; no re-attack on Y012 beyond the record above; Wayback CDX not needed for any claim I made (not tested for availability); the four SOO community sites, hospice domains and 10_sub_a boards' evidence taken as-filed after spot-reads.

## 7. TOOL-CALL COUNT
**~48 tool calls**: 9 Read · 12 Bash · 1 ToolSearch · 13 WebFetch · 10 WebSearch · 3 Write/Edit on this file · 2 browser-pane calls. ~60 minutes.
