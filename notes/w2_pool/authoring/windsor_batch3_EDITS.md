# Windsor batch 3 — EDITs to carried rows (and fold-ins to rows other batches author)

Author: claude-opus-5 · 2026-09-14 · source: `notes/w2_pool/windsor/verify_batches/batch_3_verdicts.md`
(verifier claude-sonnet-5). Nothing here touches `data/`; apply at merge.

## 1. W079 → EDIT `loc_regional_support_associates` (data/local_resources.csv)

**The change:** extend `serves_municipalities` — currently
`London|Adelaide-Metcalfe|Lucan Biddulph|Middlesex Centre|Newbury|North Middlesex|Southwest Middlesex|Strathroy-Caradoc|Thames Centre`
— by appending all nine Windsor-Essex municipalities:
`|Windsor|Amherstburg|Essex|Kingsville|LaSalle|Lakeshore|Leamington|Tecumseh|Pelee`.
Pelee is included because DSO South West is a designated provincial system (structural addenda
item 2) and RSA's access door is DSO; RSA's own catchment statement is regional, not municipal.

**Why:** the row's free text already says the catchment "reaches from Sarnia and Essex in the west"
and `service_system_region` already names "Essex ... and Windsor", but the structured field a query
actually joins on carries only London-area names — none of the nine Windsor-Essex spine
municipalities. This is the addendum's own flagged case ("carried rows this wave has already found
short of Windsor-Essex"), and RSA is named in that list.

**Source:** RSA's own site, `https://www.regionalsupport.on.ca/` (cited from the candidate block:
"RSA provides specialized services for adults who live with an intellectual/developmental disability
within RSA's catchment area – the Sarnia and Essex areas to the west, south to Haldimand County, and
north to Owen Sound and the Bruce Peninsula"). NOT independently re-fetched by the batch-3 verifier;
the carried row's own quoted text (already in `data/`) carries the same statement.

**No change to the routing answer:** the door remains DSO South West Region (1-855-437-6797, CSCN),
not RSA directly, exactly as the row already states. Do not add a Windsor office address or phone —
the row's notes already record the satellite-office contradiction (four vs two) and the candidate
block's Windsor office phone was only "medium"; nothing this batch verified changes that.

**Append to `notes`:** "CATCHMENT EXTENDED 2026-09-14 (W2 batch 3, W079): the nine Windsor-Essex
municipalities added to serves_municipalities on RSA's own 'Sarnia and Essex areas to the west'
statement; door unchanged (DSO SWR)."

**Orchestrator, please also consider:** `prog_rsa_enhanced_specialized_services` (data/programs.csv)
carries the same London-only `serves_municipalities`; it was not in this batch's verdicts, but if RSA
serves the area then ESS does too. Flagging, not asserting.

## 2. W151 → EDIT `loc_tvcc` (data/local_resources.csv) + one phone-ledger line

**The change (row):** append to `notes`, do NOT touch `serves_municipalities`, do NOT add a phone:
"WINDSOR-ESSEX CHECK 2026-09-14 (W2 batch 3, W151): TVCC's own site was independently re-fetched
three ways — /about (200), /services (200) and the full 283-URL sitemap.xml (200) — and grepped for
'Windsor' and 'Essex': zero hits in all three. /about states, verbatim, 'Many of our services are
provided in all ten counties in Southwestern Ontario' — a real self-description that never
enumerates the counties and never names Windsor or Essex. A third-party (Autism Services Inc.)
listing's 'Windsor direct line, 519.967.9214' is NOT corroborated by any first-party TVCC page; it
is on the phone ledger, not this row. The nine Windsor-Essex municipalities are NOT added to
serves_municipalities on this evidence."

Note the row's `service_system_region` already reads "org-wide TVCC describes all 10 counties of
South-Western Ontario" and its notes already list "Windsor" among NINE SITES — the batch-3 check
adds the negative result (no Windsor/Essex string anywhere on the site) so no later pass re-derives
a catchment from the site count alone.

**The change (phone ledger, `notes/phone_ledger.md`, Open table):**

| windsor | loc_tvcc — Thames Valley Children's Centre × Windsor-Essex | ⚠ **Whether TVCC runs a Windsor site/intake line and which programmes reach Windsor-Essex.** A third-party listing (Autism Services Inc.) gives a "Windsor direct line, 519.967.9214"; TVCC's own /about, /services and 283-URL sitemap contain no "Windsor" or "Essex" string (checked 2026-09-14). The province puts TVCC's autism arm at ten counties incl. Essex; TVCC itself says "all ten counties" without naming them. | "Is 519-967-9214 a TVCC line, and which TVCC services (autism/ABS, specialty clinics, dental funding) accept a child living in Windsor or Essex County?" | **519-967-9214** (unconfirmed) · TVCC intake **519-685-8716** / 1-866-590-8822 ext 58716 | 2026-09-14 | open (W2 batch_3) |

**Source:** `https://www.tvcc.on.ca/about`, `https://www.tvcc.on.ca/services`,
`https://www.tvcc.on.ca/sitemap.xml` — all loaded by the verifier 2026-09-14.

## 3. W111 (SHIP-THIN, per the verifier: NOT a standalone row) → fold-in to two rows other batches author

The primary-source fact (O. Reg. 398/93 under the French Language Services Act, read in full via
`https://www.ontario.ca/laws/api/v2/legislation/en/doc-search/regulation/930398`, loaded by the
verifier 2026-09-14) is exact and confirmed verbatim. The verifier's disposition — which this batch
follows rather than authoring a family-facing row for a regulation — is to attach it at authoring
time:

**(a) → the Community Support Centre of Essex County row (register W098/W125, batch 4).** Add to
`plain_language_summary` (served) and `notes`:
"French-language designation is PER PROGRAMME, not for the whole agency. O. Reg. 398/93 item 88.1,
verbatim: 'Community Support Centre of Essex County in respect of the North Shore meals on wheels
and North Shore friendly visiting programs, switchboard, reception and administration carried out on
behalf of the Ministry of Health.' The CareLink medical-transport service the same agency runs is
NOT covered by the designation. (Structural addenda item 5: designation is per programme, not per
body.)" Also link this batch's `prog_tecumseh_snow_angels` in that row's `administers_programs`
(the Town of Tecumseh routes Snow Angels to CSC as of 2026-09).

**(b) → whichever row carries the Windsor-Essex Bilingual Legal Clinic** (if any batch authors it;
none is in batch 3). O. Reg. 398/93 item 75, verbatim: "Clinique juridique bilingue
Windsor-Essex/Windsor-Essex Bilingual Legal Clinic in respect of the programs carried out on behalf
of the Ministry of the Attorney General." If no row exists, this is a lead for a legal-clinic row,
not a row of its own.

Reg. 398/93 itself is provincial law — per the addendum, not a local row.

## 4. Federal / provincial programmes touched by this batch — flagged, not authored

- **Canada-Ontario Housing Benefit.** Only the local delivery agent is authored
  (`prog_windsor_cohb`, matching the seven existing `prog_<area>_cohb` rows). The provincial COHB
  programme has no province-level row in `data/` today (grep: only the seven area rows) — flagging
  in case the orchestrator wants one; not this batch's to write.
- **Ontario Autism Program / SSAH / Passport** are referenced in `prog_windsor_frs_respite_training_parents_module`
  and `loc_therapeutic_learning_centre` summaries as routing context only; no provincial row is
  touched.
- **Municipal Act s.319 / s.357** are cited as `legislation_reference` on `prog_essex_county_tax_assistance`;
  no provincial row.

## 5. `service_system_role` — nothing set in this batch

Per the addendum: cmsm = the City of Windsor's Ontario Works row (batch 1); ctc_name = JMCC (another
batch); dso_region = EDIT `loc_cscn` (W039 is in **batch 5**, which should carry that EDIT — the
Windsor office is Unit 309, 3200 Deziel Drive, 519-945-3797 per structural addenda item 7, all nine
municipalities); oh_athome_region = Ontario Health atHome — Erie St. Clair (W178/W204, batch 4). No
batch-3 row is one of the four bodies, so every batch-3 row leaves the field blank. Note that
`prog_windsor_child_care_fee_subsidy` is the CMSM's child-care programme — it links to the City's
Children's Services, not to the OW row, and does not set the role.

## 6. Cross-batch links to resolve at merge (ids this batch could not know)

| Batch-3 row | Should link to (other batch's row) | Field |
|---|---|---|
| `prog_tecumseh_snow_angels` | CSC of Essex County (W098/W125, batch 4) | that row's `administers_programs` |
| `prog_windsor_frs_respite_training_parents_module` | Family Respite Services (W040, batch 4) | that row's `administers_programs` |
| `prog_lakeshore_camp_support_persons` | Family Respite Services (W040, batch 4); Windsor-Essex CAS if authored | summary already names them |
| `prog_windsor_in_honour_honourable_ninjas` | John McGivney Children's Centre (CTC row) — venue only | none (text) |
| `prog_windsor_bana_individual_therapy` | `loc_bana` (batch 2 staging); `prog_windsor_weiop` (batch 2) is the 16+ sibling | `loc_bana.administers_programs` |
| `prog_windsor_mhc_family_to_family`, `prog_windsor_mhc_healthy_body` | `loc_mental_health_connections` (batch 2 staging — already carries Windsor and Leamington) | `loc_mental_health_connections.administers_programs` |
| `prog_windsor_wechc_amani` | weCHC org row, if authored (Leamington site 33 Princess St Ste 450) | that row's `administers_programs` |
| `prog_windsor_hdgh_dual_diagnosis` | HDGH org row, if authored | that row's `administers_programs` |
| `prog_windsor_cohb` | Central Housing Registry – Windsor Essex County row (batch 1, W032-ish) | that row's `administers_programs` |
| `prog_windsor_child_care_fee_subsidy` | City of Windsor Children's Services / Inclusion Network rows (batch 1/2) | `gateway_program_id` on the inclusion rows, if authored |
| `loc_south_essex_community_council` | Erie Shore Community Transit (Phase A §7) — if any batch holds a cand_id for the ride, do not double-author; this batch carries it as routing text only | — |

## 7. Register hygiene flagged by the verifier (not batch-3 rows)

`batch_3_amendments.md` groups TEN unrelated Community Living Windsor programme finds (Respite,
Fee-for-Service, Employment Support, Remote Supports, Government Support, Personalized Service
Navigation, Family Support, Financial Planning, Bursaries, MyCommunityHub) under the W119 heading.
None is a correction to W119 and none carries a `cand_id`; they are real, dated 2026-09-14 finds
with no home in any batch. Not authored here.

## 8. Cross-batch check run 2026-09-14 (batch-3 author)

No id collisions and no duplicate bodies between batch-3 staging files and the batch 1, 2, 4, 5 and 6 staging files present at the time of the check. Related rows in other batches: `prog_windsor_snow_angels` and `prog_wps_vulnerable_persons_registry` (batch 1 — the Windsor-side siblings of `prog_tecumseh_snow_angels` and `prog_lasalle_vulnerable_persons_registry`); `loc_bana`, `loc_mental_health_connections`, `prog_windsor_weiop` (batch 2); `loc_chasing_hazel_foundation` (batch 4 — a different Down syndrome body from Up About Down); `prog_windsor_clec_enhanced_specialized_services` (batch 5 — the DSO-side dual-diagnosis programme; HDGH's is the hospital side).
