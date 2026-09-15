# W2 Windsor — batch 4 EDITS (folds into carried rows; not new rows)

Author: claude-opus-5, 2026-09-14. Source verdicts: `notes/w2_pool/windsor/verify_batches/batch_4_verdicts.md`.
Nothing here touches `data/` — the orchestrator applies these at merge.

## 1. `loc_one_stop_talk` — add Windsor-Essex as a second regional delivery (W206, verdict: EDIT)

**Target:** `data/local_resources.csv` → `loc_one_stop_talk` (currently "One Stop Talk (Halton delivery: ROCK and Woodview)", `serves_municipalities` = Oakville|Burlington|Milton|Halton Hills).

**The change:**
- `name` → `One Stop Talk (Halton delivery: ROCK and Woodview; Windsor-Essex delivery: WEConnectKids / Hôtel-Dieu Grace Healthcare — Regional Children's Centre)`
- `serves_municipalities` → append `Windsor|Amherstburg|Essex|Kingsville|LaSalle|Lakeshore|Leamington|Tecumseh` (Pelee omitted — WEConnectKids' route says "Windsor-Essex"; the service itself is province-wide, so a Pelee family calls the same number; area rule 2).
- `plain_language_summary` → after "In Halton it is delivered and promoted by ROCK and Woodview." add: "In Windsor-Essex the local access route is WEConnectKids, the single point of access for child and youth mental health run through Hôtel-Dieu Grace Healthcare's Regional Children's Centre — same service, same number, 1-855-416-8255, Monday to Friday 12 to 8 and Saturday 12 to 4." Keep the rest.
- `intake_url` stays `https://onestoptalk.ca/`; add to `notes`: "W2 WINDSOR batch 4 (W206): onestoptalk.ca now loads 200 OK (53,393 b, footer '© 2026 One Stop Talk', verifier re-fetch 2026-09-14) — the W0 TLS error is resolved. Windsor-Essex access route per weconnectkids.org (LOADED-OK, pass 3) → onestoptalk.ca. Charity Registration No. 87040 9489 RR0001; communications@onestoptalk.ca. Ages under 18, free, 'Currently, our services are available only to those living in Ontario.' Second regional delivery partner added alongside Halton's ROCK/Woodview — do NOT author a Windsor duplicate. The W0 modelling note (promote to core as a province-wide service) still stands; this edit widens the slice, it does not promote."
- `geography_type`: `region` → `custom` (two regions on one row).

**Source:** verdict W206 — `grep -i "one_stop_talk\|onestoptalk" data/local_resources.csv data/programs.csv` confirmed the carried Halton-framed row; `https://onestoptalk.ca/` re-fetched 200 by the verifier; `https://www.weconnectkids.org/` loaded in pass 3 (`14_pass3_thin_axes.md :: One Stop Talk`). Also raised as an enrichment in `14_pass3_thin_axes_hunt.md`.

**Gate note:** this changes a carried row's catchment across two areas — per the store-only-vs-served rule it is served/golden-gated (row edit in a served field); batch with the wave's gate.

## 2. `prog_soahac_jordans_principle` — SUGGESTED: extend to the Windsor site (from W050; not a verdict EDIT)

**Target:** `data/programs.csv` → `prog_soahac_jordans_principle` ("Jordan's Principle navigation and family support - SOAHAC (Waterloo Wellington)", `serves_municipalities` = the seven Waterloo municipalities).

**Why:** the verifier's W050 verdict ships the Windsor SITE as a new local_resources row (`loc_soahac_windsor`, this batch) and did not verdict the programme row. But SOAHAC's own Jordan's Principle page — `https://www.soahac.on.ca/services/jordans-principle`, re-fetched 200 by the verifier 2026-09-14 with "Windsor" present in the live location-picker/service-area content — names Windsor as one of four JP delivery sites (London, Waterloo Wellington, Owen Sound, Windsor). A Windsor-Essex First Nations family asking "who helps with a Jordan's Principle application" should see this programme row, not only the site row.

**The change (if the orchestrator agrees):** append `Windsor|Leamington` to `serves_municipalities` (the Windsor clinic plus explicit outreach to Caldwell First Nation in Leamington — verdict W050's per-municipality catchment; NOT all nine), and add to `notes`: "W2 WINDSOR batch 4 (W050): Windsor site added — 1405 Tecumseh Rd W Unit 2, 519-916-1755, JordansPrinciple@soahac.on.ca; see loc_soahac_windsor." Rename to drop "(Waterloo Wellington)" or make it "(Waterloo Wellington and Windsor sites)". Alternatively leave the programme row alone and rely on `loc_soahac_windsor`, which carries the JP route in its summary.

## 3. Flags on provincial rows (not ours to author — brief rule: "Federal and provincial rows are NOT yours to author — flag them")

- `prog_enhanced_respite` (provincial): FRS's local page (`https://www.familyrespite.org/enhanced-respite`, verifier re-fetch 2026-09-14) states "up to $3,500 per child, per year"; the carried provincial row says up to $4,130. Both sides recorded on `prog_windsor_frs_enhanced_respite`. A local agency page may lag the provincial figure — a `layer1-refresh` check of the provincial amount, not an edit from this page.
- `prog_ssah` / `prog_acsd` (provincial): no change. Windsor-Essex local administration is `prog_windsor_frs_ssah_acsd_administration` (this batch); FRS's page states SSAH here is delivered by three agencies (FRS, Community Living Essex County, Community Living Windsor).
- `prog_ow` (provincial): no change; the Windsor cmsm row `loc_windsor_employment_social_services` (batch 1, W022; batch 4 W048 folds into it — §4a) lists it in `administers_programs`.

## 4. Fold-ins to rows OTHER BATCHES have already staged (same body — NOT authored twice in batch 4)

The batch-4 file was checked against `windsor_batch{1,2,3,5,6}_*.csv` before reporting. Four bodies in this batch were
already staged by another batch; batch 4 does NOT carry them as rows (the ~18% duplicate defect). The batch-4 verdict
content that the other batch's row lacks is folded here, against the other batch's staged id.

### 4a. `loc_windsor_employment_social_services` (batch 1, W022; cmsm role) ← batch 4 W048 (SHIP, "nothing moved")
- Same id, same body, batch 1's row is richer (adds `prog_windsor_ow_discretionary_benefits`). **No change needed.** Batch 4's
  verifier independently re-fetched the OW page 2026-09-14 ("Ontario Works", "255-5200", "Leamington", "socserv@citywindsor.ca"
  present) — add to its `notes`: "Re-confirmed by the batch-4 verifier (W048), 2026-09-14."

### 4b. `loc_oh_athome_erie_st_clair` (batch 2, W178; oh_athome_region role, all nine) ← batch 4 W204 parent
- Same id, same body; batch 2's row carries the street address (5415 Tecumseh Road East) and the role. **Change:** set
  `administers_programs` = `prog_oh_athome_esc_school_health|prog_oh_athome_esc_adult_day_programs|prog_oh_athome_esc_supportive_housing`
  (the three sub-programmes authored in `windsor_batch4_programs.csv`; batch 2's `prog_windsor_athome_mh_addictions_nursing`
  (W205) belongs on the same list). Add to `notes`: "Sub-programmes authored in batch 4 (W204 + the two no-cand_id rows from
  13_pass2_index_snowball.md: Adult Day Programs, Supportive Housing)."

### 4c. `loc_children_first` (batch 1, W026) ← batch 4 W049 (SHIP-WITH-CORRECTION — the critic's L1 Kingsville correction)
- Batch 1's row ships with `address` EMPTY ("NO STREET ADDRESS SHIPPED"). The batch-4 verifier re-fetched `https://www.children-first.ca/`
  2026-09-14 and confirmed verbatim: "Our main office is located at 2565 Ouellette Avenue in Windsor, and we are also located at
  1620 Jasperson Drive in Kingsville by appointment only." **Changes:**
  - `address` → `105-2565 Ouellette Avenue, Windsor, ON N8X 1L9; satellite (by appointment only): 1620 Jasperson Drive, Kingsville, ON`
  - `plain_language_summary` → append: "Two locations, which the Contact page does not tell you: the main office at 2565 Ouellette
    Avenue, Windsor, and — by appointment only — 1620 Jasperson Drive, Kingsville. A south-county family should ask for the
    Kingsville appointment rather than drive to Windsor." And: "It is also the area's Infant and Child Development Program agency
    (named as such by the Ontario Association for Infant and Child Development's directory)."
  - `overview_url` → `https://www.children-first.ca/` (verifier-loaded; the citywindsor Inclusion page can stay as `intake_url` or
    move to `notes`). `administers_programs` → append `prog_icdp`.
  - `notes` → append: "W049 (batch 4): Kingsville satellite landed — home page 'Meet You Where You Are' section, verbatim above;
    /contact/ genuinely lists only Windsor (both sides). Fax 519-250-1477; info@children-first.ca. healthline 40409 last updated
    2026-09-14. Pelee omitted (area rule 2)."

### 4d. `loc_community_support_centre_essex` (batch 1, W097 body half) ← batch 4 W098 (+ W125 folded)
- Batch 1's row carries CareLink only and says "Meals, friendly visiting, day programmes ... are per-operator rows for other batches" —
  this is that fold. **Changes:**
  - `name` → `Community Support Centre of Essex County (CSC) — CareLink Health Transit, Meals on Wheels, Day Services and Snow Angels for Lakeshore, Tecumseh and Essex`
  - `phone` → `519-728-1435 / 1-855-728-1433` (toll-free from healthline 40484, W125).
  - `plain_language_summary` → append: "It also runs Meals on Wheels, and Day Services — a supervised adult day programme for people 55
    and over living with cognitive changes or mobility challenges, with social activities, cognitive stimulation and help with daily
    routines; a real day for them and a real day for you. Tecumseh residents: the Town's Snow Angels programme (volunteer snow clearing
    for seniors and people with physical disabilities) is moving to CSC to coordinate — as of September 2026 the details were still
    being finalised, so call CSC and ask. Fees are not published for any of these; book in advance and ask. There is also a Town of
    Essex site." (Keeps the row under the 1,600 cap only if batch 1's text is trimmed by ~250 chars — the orchestrator's call; the
    Snow Angels sentence is the one to keep if space is short.)
  - `notes` → append: "W098/W125 (batch 4): Day Services page via wp-json (modified 2026-09-10T16:39:58), verbatim 'Whether someone is
    living with cognitive changes, mobility challenges, or simply benefits from social connection, our program provides meaningful
    activities, companionship, and supervised care'; '55+', no upper bound — seniors-framed with disability-relevant design, in scope for
    the 55–65 band, not disability-gated. healthline 40484 verbatim: 'Older adults and adults with disabilities, who need physical,
    social, or emotional supports' (clears the seniors-only exclusion; last updated 2026-04-08). SNOW ANGELS (15_pass3_records):
    tecumseh.ca snow-angels-program-update page, 'voluntary snow removal assistance to eligible seniors and persons with physical
    disabilities', transitioning to CSC, mechanics not finalised 2026-09-14, Tecumseh-specific — EARLY FRESHNESS RE-CHECK. Essex site
    per Phase A: 32 Russell St."

## 5. Cross-batch merge notes (same body, different batch — for the orchestrator's dedup pass)

- `loc_jmcc` (this batch, ctc_name): JMCC's Entry to School is batch 5's `prog_windsor_jmcc_entry_to_school` (W047) and Play McGivney is W222 (batch 5) — add their ids to `administers_programs` on merge.
- `loc_autism_services_windsor_essex` (this batch): the Bruce Awad Summer Program is W064 (batch 1) — add its id to `administers_programs` on merge.
- `prog_clec_new_day` (this batch): Community Living Essex County is batch 5's `loc_community_living_essex_county` (W041) — add this id to that row's `administers_programs` on merge.
- RCC sub-programme rows (this batch: `prog_windsor_rcc_in_home_child_family`, `prog_windsor_rcc_counselling_6_12`, `prog_windsor_rcc_developmental_disability_services`): the RCC body is batch 2's `loc_rcc_hdgh` (W165) — add these three ids to its `administers_programs`. Note batch 2 also stages `prog_windsor_rcc_developmental_services` (W166: Coordinated Service Planning / FASD / ASD / psychological assessment) — a DIFFERENT line from batch 4's W203 Developmental Disability Services (6–17), which the verifier confirmed distinct from the ASD line by reading the page.
