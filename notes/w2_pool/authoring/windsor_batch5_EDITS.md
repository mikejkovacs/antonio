# Windsor batch 5 — EDITS to carried rows, fold-ins, and cross-batch links

Author: claude-opus-5, 2026-09-14. Source for every item: `notes/w2_pool/windsor/verify_batches/batch_5_verdicts.md`
(+ `batch_5_amendments.md`). Nothing here has been applied to `data/`.

## A. EDIT verdicts (2)

### 1. `loc_cscn` — add the Windsor DSO office, the nine Windsor-Essex municipalities, and the `dso_region` role for this area (W039)

- **Target:** `data/local_resources.csv` → `loc_cscn`.
- **Source:** `https://www.cscn.ca/developmental-services-ontario-1`, loaded twice by the finder (WebFetch + raw `curl`,
  740,502 b, self-grepped for "Deziel"); the verifier accepted on that redundancy. Verbatim, directly under the
  region-definition paragraph: *"DSO South West Region includes London/Middlesex, Windsor/Essex, Chatham/Kent... Windsor
  Unit 309, 3200 Deziel Drive Windsor ON, N8W 5K8 Phone: 519-945-3797"*.
- **Both sides:** Phase A (`00_phase_a.md`) said *"No Windsor office of CSCN is listed; the London address is the only
  one."* — REFUTED by CSCN's own page. `dsontario.ca/agencies/dso-southwest` shows only "Main Office" — read as a
  templated under-listing, not a contradiction. The verifier independently confirmed the carried row has ZERO
  Windsor-Essex municipalities and a London-only `address`.
- **Changes:**
  1. `serves_municipalities`: APPEND `|Windsor|Amherstburg|Essex|Kingsville|LaSalle|Lakeshore|Leamington|Tecumseh|Pelee`
     (all nine — DSO is a designated/provincial system; "Windsor/Essex" is stated without a Pelee carve-out; addenda item 2).
     Do not remove the existing London/Middlesex/First Nation entries.
  2. `address`: change to `171 Queens Avenue, Suite 750, London ON (DSO South West main office); Windsor office: Unit 309,
     3200 Deziel Drive, Windsor ON N8W 5K8`.
  3. `phone`: change to `1-855-437-6797 (DSO South West toll-free); Windsor office 519-945-3797`.
  4. `service_system_role`: set to `dso_region` (the one body per system for this area; the X2 partition check groups
     all nine Windsor-Essex municipalities under "South West Region (DSO SWR, operated by CSCN)"). ⚠ Check the validator's
     X2 rule when merging: this row already carries the London-area group; adding the Windsor-Essex group to the same row
     is the intended shape (one row may cover more than one crosswalk group).
  5. `plain_language_summary`: the current text says "One office at 171 Queens Avenue... serves everyone" and "no county
     satellite" — true for Middlesex, FALSE for Windsor-Essex. Insert, after the first sentence: *"For Windsor and Essex
     County there IS a local DSO office — Unit 309, 3200 Deziel Drive, Windsor, 519-945-3797 — so a Windsor-Essex family
     does not deal with London for DSO eligibility, though Passport money is still held by CSCN."* Keep the Middlesex
     "no satellite" sentence scoped to Middlesex.
  6. `notes`: append `W2 W039 (2026-09-14): Windsor office added from cscn.ca's own DSO page; Phase A's absence claim
     refuted; dsontario.ca under-lists. Windsor-Essex added as DSO SWR (all nine).`
  7. `last_verified_date` → `2026-09-14`.

### 2. `loc_epilepsy_swo` — add Windsor-Essex to `serves_municipalities` (W128)

- **Target:** `data/local_resources.csv` → `loc_epilepsy_swo`.
- **Source:** `https://epilepsyswo.ca/about-us/` (finder: `curl` with a browser UA after WebFetch 403'd), dated and
  verbatim: *"2011 As of 2011, Epilepsy London & Area expanded to include Windsor Essex."* The catchment sentence already
  quoted in the row's own notes names "Windsor, Essex". Corroborated by `https://epilepsyontario.org/agency/epilepsyswo-2/`.
  The verifier independently confirmed the carried row's `serves_municipalities` has ZERO Windsor-Essex municipalities.
- **Changes:**
  1. `serves_municipalities`: APPEND `|Windsor|Amherstburg|Essex|Kingsville|LaSalle|Lakeshore|Leamington|Tecumseh`
     (EIGHT — ESWO is not one of the addenda's Pelee-naming bodies; ship without Pelee unless a future check finds it named).
  2. `plain_language_summary`: the opening "The epilepsy organisation for London and Middlesex" should become "The epilepsy
     organisation for London, Middlesex and — since 2011 — Windsor-Essex"; keep the "office is in St. Thomas, not a
     walk-in, served by phone and virtual programmes" warning, which is exactly as true for a Leamington family. The
     `epilepsyswo.ca/contact/` page (finder, LOADED-OK) shows NO Windsor office — say so: "There is no Windsor office
     either; Windsor-Essex is served by phone and online, and by the annual Seize the Day Windsor event."
  3. `notes`: append `W2 W128 (2026-09-14): Windsor-Essex added on ESWO's own dated 2011-expansion history; no Windsor
     office (contact page); Pelee not named.`
  4. `last_verified_date` → `2026-09-14`.

## B. Fold-ins — verifier disposition "not a standalone row" (2 SHIP-THIN rows NOT authored as rows)

### 3. W216 BANA Recovery Support Program → fold into the BANA body row (batch 2, W180)

- The verifier: "fold as a detail under BANA's general intake row (W180), not a standalone row... a self-guided
  assessment module, not a discrete clinical programme." I concur; no row authored.
- **Text to fold into W180's `plain_language_summary` or `program_mechanics`:** *"If you are over 16, BANA's front door is
  online: its Recovery Support Program gives immediate access to low-barrier eating-disorder recovery tools, starting with
  a Level of Care Self-Assessment that routes you to the right service. Everything BANA offers is free to Ontario residents
  with a valid OHIP card. If the online route does not work for you, or you have no primary-care provider, call
  519-969-2112."* Source: `https://bana.ca/intakeservices/` (finder LOADED-OK, 12,826 b; page metadata dated 2025-07-15 —
  not re-verified). 1500 Ouellette Avenue #100, Windsor N8X 1K7.

### 4. W222 Play McGivney (accessible playground) → fold into the JMCC body row (batch 4, W046) and/or In Honour (batch 3, W187)

- The verifier: "fold as a detail under the JMCC parent row or the In Honour funder row... a capital amenity/physical
  space, not an intake-based service." No row authored.
- **Text to fold:** *"Play McGivney, on JMCC's own grounds at 3945 Matchette Road, is a fully accessible and inclusive
  playground built with In Honour of the Ones We Love — open to children and youth with special needs, their siblings and
  friends; no registration."* Source: `https://www.inhonour.ca/programs-19/play-mcgivney` (finder LOADED-OK, 4,615 b;
  not re-fetched by the verifier).

## C. Cross-batch links the merge must make (this batch authored programmes whose parent bodies sit in other batches)

| This batch's row | Parent body (other batch) | Action at merge |
|---|---|---|
| `prog_windsor_jmcc_entry_to_school` | JMCC — batch 4's `loc_jmcc` (W046; NOT yet in `data/`) | add to `loc_jmcc.administers_programs`; that row carries `service_system_role = ctc_name` |
| `prog_windsor_wechc_black_health` | weCHC — batch 2's `loc_wechc` (W156) | add to `loc_wechc.administers_programs` |
| `prog_windsor_wehb` | Central Housing Registry – Windsor Essex County — batch 1's `loc_chr_wec` (W030) | add to `administers_programs` (alongside batch 3's `prog_windsor_cohb`) |
| `loc_fswe` (body) | Avenues — batch 2's `prog_windsor_avenues_support_services` (W144) and `prog_fswe_apsw` | set `loc_fswe.administers_programs = prog_windsor_avenues_support_services|prog_fswe_apsw`; do NOT author Avenues twice (this batch authored the BODY only; its W043 verdict was about Avenues, live URL `fswe.ca/programs-2/avenues-support-services/`) |
| `loc_cmha_windsor_essex` (body) | batch 4's `loc_cmha_windsor_essex_justice` (W141) and batch 6's `loc_cmha_windsor_essex_focused_recovery` | three CMHA Windsor-Essex rows now exist across batches — orchestrator's call whether to keep the branch body (this row: two sites, no dual-diagnosis stream) plus the two programme-scoped rows, or fold; catchment differs (batch 4 all nine, this batch eight — Pelee not named) |
| `prog_windsor_clec_enhanced_specialized_services` | Regional Support Associates — batch 3, W079 EDIT | this programme depends on `loc_regional_support_associates` gaining Windsor-Essex |
| `loc_wechu_healthy_smiles` | `prog_healthy_smiles` (provincial, carried) | already linked via `administers_programs` |
| `loc_odsp_windsor_office` | `prog_odsp` (provincial, carried) | already linked |

## C2. Duplicate dropped after the sibling staging files landed

- **W059 (COHB — WECHC Housing Benefit Team)** was authored as `prog_windsor_cohb`, then DROPPED: batch 3 had already
  authored the same programme from W033 as `prog_windsor_cohb` (richer — it also carries the CHC Essex office, 35 Victoria
  Avenue Unit 6, 519-776-4631). Nothing in W059's verdict is missing from batch 3's row except one sentence worth adding
  to its `diagnosis_gate_notes`: *"approved COHB applicants must consent to be REMOVED from the social housing wait list"*
  (chrwec.com/cohb.php, both passes). W059's phone-reconciliation flag (x4005 vs WEHB's x3232) is carried on
  `prog_windsor_wehb`.

## D. Provincial/federal rows flagged, not authored (not this batch's to author)

- **Ontario Electricity Support Program (OESP)** — `data/programs.csv` has NO provincial OESP row (only mentions inside
  `prog_waterloo_wreap`, `loc_hamilton_housing_help_centre`, `loc_cdcd`, `loc_west_lincoln_community_care`). This batch's
  `loc_windsor_essex_electricity_distributors` is routing knowledge that would normally hang off such a row. Flag for the
  provincial-row pass: OESP is a monthly on-bill credit administered by the Ontario Energy Board, higher tier for
  households with electrically powered medical devices — a real disability hook at the provincial level.

## E. Rejected in the verdicts (5) — not authored, listed so nothing is silently dropped

W032 CHR-WEC Special Priority Policy (no disability hook — context only) · W116 Parents for Children's Mental Health
Windsor-Essex (no reachable contact) · W095 Miracle League of Riverside (lead, JS shell only) · W142 Legal Assistance of
Windsor (ODSP practice area not stated on its own site — one fetch could flip it) · W159 Essex County Diversion Program
(no domain, no contact; MCCSS-funded 2023-24 and 2024-25).

## F. Phone-ledger items (numbers carried with an explicit "not first-party" flag in the row)

- `loc_odsp_windsor_office`: 270 Erie St E; 519-254-1651 / 1-800-387-7327 — four secondary listings + the ACSD mailing
  address; `officelocator.mcss.gov.on.ca` unreachable (DNS) from this environment.
- `loc_autism_ontario_windsor_essex`: 1168 Drouillard Rd; 519-250-9410 — three low-authority sources; autismontario.com
  chapter finder is JS-rendered.
- `loc_cnib_windsor`: Suite 200, 519-253-1900 — last confirmed live 2023-09-30 (three Wayback snapshots); page removed.
- `loc_speqtra`, `loc_ensemble_windsor_essex`: phones from Autism Services Inc.'s community listings only.
- `prog_windsor_cohb` vs `prog_windsor_wehb`: two different numbers for "the Housing Benefit Team at WECHC"
  (519-776-4631 x4005 vs 519-254-1681 x3232) — both as published on their own pages; reconciliation call recommended.
- Note: batch 5's verdict file contains no `tel:` note; phones were taken from each verdict's "(5) Contact" line.
