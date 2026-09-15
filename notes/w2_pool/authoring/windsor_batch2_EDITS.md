# W2 Windsor — batch 2 EDITS (fold into carried rows; not new rows)

Author: claude-opus-5, 2026-09-14. Batch 2 carried no `EDIT` verdicts (40/40 SHIP-class), so every item
below is a **structural** edit the addendum or a batch-2 row requires of an already-carried row.

## 1. `loc_cscn` — extend to Windsor-Essex with the Windsor DSO office (REQUIRED by the W2 addendum)

- **Target:** `data/local_resources.csv` → `loc_cscn` (DSO South West Region / Passport agency / Children's Services).
- **Change (serves_municipalities):** append the nine Windsor-area spellings —
  `Windsor|Amherstburg|Essex|Kingsville|LaSalle|Lakeshore|Leamington|Tecumseh|Pelee` (DSO is a designated
  provincial system; the crosswalk's `dso_region` for all nine is "South West Region (DSO SWR, operated by CSCN)").
- **Change (address / notes):** add the real Windsor office — **Unit 309, 3200 Deziel Drive, Windsor;
  519-945-3797** — and state that Phase A's "no DSO office in Windsor" line is superseded. Keep the London HQ
  (171 Queens Avenue, Suite 750) as the corporate address; the Windsor office is the counter a Windsor-Essex family uses.
- **Change (plain_language_summary):** a one-sentence addition that a Windsor-Essex family applies to the same
  DSO South West Region through its Windsor office, and that Passport for Windsor-Essex is also CSCN.
- **Keep** `service_system_role = dso_region` on this one row; do NOT author a Windsor DSO row (addendum rule).
- **Source:** `notes/w2_structural_addenda.md` item 7 (from W039, batch 1's DSO candidate) — the batch-1 author
  holding W039 should carry the verbatim quote; this batch's `prog_fswe_apsw` (W145) depends on the edit because
  its referral route is DSO.

## 2. `prog_direct_funding` — name the Windsor-Essex intake point

- **Target:** `data/programs.csv` → `prog_direct_funding`.
- **Change (notes, and one clause in plain_language_summary):** Windsor-Essex has NO local Independent Living
  Resource Centre; Direct Funding applicants from all nine municipalities apply through the Independent Living Centre
  London & Area (ILCLA), 500 South Street Unit 6, London, 519-660-4667, ed@ilcla.ca — new row `loc_ilcla`
  (batch 2, W122), which lists `administers_programs = prog_direct_funding`.
- **Source:** https://www.dfontario.ca/contact/london.html (200, verifier and author), verbatim: "Covers the regions of
  Elgin, Huron, Middlesex, Oxford, Perth, Essex, Kent and Lambton."

## 3. `prog_apsw` — optional cross-link (low priority)

- **Target:** `data/programs.csv` → `prog_apsw` (province-wide APSW row).
- **Change (notes only):** add "Windsor-Essex delivery agent: Family Services Windsor-Essex — `prog_fswe_apsw`
  (batch 2, W145)", alongside the existing Simcoe (`prog_catulpa_apsw`) and Niagara (`prog_fcc_niagara_apsw`) agents.
- **Source:** https://fswe.ca/programs-2/apsw-protective-service/ (200): "Referrals are required from the
  Developmental Services Ontario (DSO)."

## Federal / provincial rows touched by batch 2 (flag only — nothing to edit)

- `prog_rdsp` / `prog_dtc` — `prog_windsor_wfcu_rdsp` (W196) is a local ISSUER row and sets `gateway_program_id =
  prog_dtc`; the federal figures it quotes ($3,500 CDSG, $1,000 CDSB, age-49 cut-off, $200,000 lifetime, age 59) are
  the carried row's — no change.
- `prog_oap_core` — `prog_windsor_rcc_oap_urgent_response` (W167) uses it as gateway; no change.
- `prog_passport_baseline` — `prog_windsor_avenues_support_services` (W144) uses it as gateway; no change.
- Ontario Health atHome (provincial agency) — the Erie St. Clair REGION row `loc_oh_athome_erie_st_clair` (W178) is
  authored here with `service_system_role = oh_athome_region`, following the six carried regional rows; batch 4's
  W204 sub-programmes should set `administering_body` to "Ontario Health atHome — Erie St. Clair" and can be added
  to this row's `administers_programs` at merge (currently empty; `prog_windsor_athome_mh_addictions_nursing` is the
  one sub-programme authored in this batch and is NOT listed in `administers_programs` because the field is an FK
  and both rows land in the same merge — the merger may fill it).

## Cross-batch id dependencies (for the merger)

- `loc_wechc.administers_programs` → `prog_windsor_wechc_general_counselling|prog_windsor_wechc_eating_disorder_counselling|prog_windsor_wechc_youth_addictions_counselling` (all batch 2).
- `loc_rcc_hdgh.administers_programs` → six batch-2 programme rows (walk-in, ACT-C, day treatment, YMC, developmental services, OAP URS).
- `loc_bana.administers_programs` → `prog_windsor_weiop` (batch 2). Batches 3 (W215) and 5 (W216) author further BANA programme rows.
- `loc_wrh_sickle_cell_program.administers_programs` → `prog_windsor_wrh_scd_patient_assistance_fund` (batch 2).
- `loc_ilcla.administers_programs` → `prog_direct_funding` (carried).
- Parent orgs referenced BY NAME, not id, because their rows are in other batches: Community Living Essex County
  (batch 5, W041), Community Living Windsor (batch 5, W042 — NOT a partner of APEX), Family Services Windsor-Essex
  (batch 5, W043), CMHA Windsor-Essex (batch 4, W141), JMCC (batch 4, W046).
