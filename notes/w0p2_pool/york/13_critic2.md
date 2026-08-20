# York W0P2 — SECOND FRESH ADVERSARIAL CRITIC (convergence test)

STATUS: IN PROGRESS (2026-08-19, started ~20:40). Re-saving as I go.

## 1. VERDICT
(pending — 2 evidence-complete new finds so far: Project SEARCH York Region · Shadow Lake Centre. At the bar exactly; still hunting.)

## 2. CORRECTIONS

### C2-1 (draft) `prog_york_property_tax_deferral_pwd` — the row's DTC-eligibility test is ONE of three divergent published formulations, and the corrections register's deadline instruction is now stale
- Carried row (`data/programs.csv`, read 2026-08-19 ~20:50): `diagnosis_gate_notes` = "Eligibility = a person with a disability eligible to claim the disability amount under the Income Tax Act (DTC-eligible); ODSP payment slip accepted as proof."
- Finder 12 established from the towns' own pages: East Gwillimbury and Georgina publish a RECEIPT test (ODSP / SARA / GAINS receipt), Whitchurch-Stouffville publishes a CONJUNCTIVE test (ODSP/GAINS receipt AND DTC-eligible). Three formulations of one regional by-law (A-0399-2004-026).
- The consolidated register (00_corrections.md) instructs: "the Region publishes no deadline at all… scope the date to the municipalities where it is verified, or drop the date." That instruction predates finder 12, which established Sept 30 on EIGHT of nine towns' own pages, anchored to the regional by-law; the sole outlier is Georgina (publishes none). Dropping the date would now be wrong; the right fix is "Sept 30 (all towns except Georgina, which publishes no deadline — phone)."
- ROUTING DEFECT: finder 12 says "See `00_corrections_12_axes.md`" — THAT FILE DOES NOT EXIST. None of finder 12's row-level corrections are in any corrections register.

## 3. NEW SHIPPABLE FINDS

### F2-1 ⭐ Project SEARCH — York Region (YRDSB × March of Dimes Canada × Markham YMCA)
Direct analogue of the CARRIED `prog_halton_project_search` — the category ships in another area and is missing for York.
- What: one-year school-to-work transition program for "young adults with intellectual and developmental disabilities" (quoted); classroom employability/life-skills instruction + three internship rotations in Markham YMCA departments + YRDSB on-site job coaching + March of Dimes Canada career/employment coaching.
- Catchment: YRDSB students (York Region).
- URLs: https://www2.yrdsb.ca/project-search — LOADED-OK · https://www2.yrdsb.ca/york-region-students-gain-pathway-employment-through-project-search — LOADED-OK · educationnewscanada.com republication (article id 1167333) — LOADED-OK, dated 2025-10-30.
- Currency: first cohort signed internship agreements 2025-10-22; follow-up article dated 2026-01-20 (educationnewscanada id 1180026) with intern testimonies + a Board of Trustees Applause Award. Program live in the 2025-26 year.
- Contact/route: school-mediated; no direct contact published → route via YRDSB Student Services / Special.Ed@yrdsb.ca · 905-727-0022 (contact block already evidenced by finder 10). Intake mechanics → PHONE.
- Six tests: entity ✓ (board + independent republisher) · URLs ✓ · catchment ✓ · in-population quoted ✓ · contact ✓ (board-level; program-level is the PHONE item) · currency ✓ (two dated articles spanning the current school year).
- Why the sweep missed it: finder 10 swept YRDSB's special-education tree and community directory but not the board's newsroom; "transition-to-work" sat outside every axis (A1 was special-ed structures, employment was finder 04/08's EO layer).

### F2-2 ⭐ Shadow Lake Centre (Community Living Toronto) — overnight + year-round camp for people with intellectual disabilities, IN Whitchurch-Stouffville
- What: overnight summer camp (June–Aug, 500+ campers) + Sept–May weekend/week programs, operating since 1965 on 15041 Ninth Line, Stouffville L4A 3E4 (in York Region).
- Eligibility, quoted from centralhealthline record 131581: "Ages 7 years of age and older and have an intellectual disability". Area Served field: "York Region".
- Registration: "Register on mycommunityhub.ca for Camp Programs" — the same platform candidate Y229 documents.
- URLs: centralhealthline.ca/displayservice.aspx?id=131581 — LOADED-OK, Last Updated June 15, 2026 · shadowlakecentre.ca/welcome-to-shadow-lake-centre — LOADED-OK (own site, references 2026 camp fees page).
- Contact: 905-640-6432 · shadowlake.office@cltoronto.ca · 15041 Ninth Line, Stouffville L4A 3E4.
- Currency: registry re-verified 2026-06-15 + own live site with 2026 fees — two legs, one of them first-party.
- Six tests: all six pass. Residual: fee schedule → mycommunityhub/phone.
- Why the sweep missed it: operator is a TORONTO agency (Community Living Toronto) — the M-postal/Toronto-operator reflex filters it, but the FACILITY and its healthline Area Served are York. First critic noted "Shadow Lake (zero — noted, not pursued)". Also reachable via the MyCommunityHub platform finder 07 enumerated.

## 4. STRUCTURAL CRITICISMS

### S2-1 (draft) The Y080 registry-currency lesson was recorded but never applied backward: 20+ SHIP rows rest on registry-date-only currency
Systematic scan of york_pool.csv (2026-08-19): ~20-25 SHIP-disposition candidates' `currency_evidence` is solely a 211central/centralhealthline "Last Updated" date or an OAP provider-list presence (Y081, Y083, Y084, Y085, Y086, Y087, Y091, Y092, Y093, Y095, Y096, Y097, Y098, Y100, Y102, Y103, Y109 among them). The corrections register itself says a third-party registry "is updated on the registry's schedule, not the provider's" and demands first-party re-verification for Y080 — but no equivalent pass was run on the rest of the pool.

### S2-2 (draft) Finder 12's corrections register was never written (see C2-1) — axis-12 row corrections have no path to the build.

## 5. ZERO-COVERAGE AXES — second pass
(pending)

## 6. WHERE I HUNTED
(pending — running log: pool greps; data/ row reads; WebSearch Project SEARCH/Shadow Lake/Vaughan windrow/Giant Steps; fetches: yrdsb project-search + news, educationnewscanada ×2, centralhealthline 131581, shadowlakecentre.ca, r.jina.ai vaughan windrow [BLOCKED — nav chrome only].)

## 7. TOOL-CALL COUNT
(pending)
