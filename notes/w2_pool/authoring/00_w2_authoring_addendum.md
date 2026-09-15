# W2 authoring addendum — read AFTER `notes/w1_pool/authoring/00_authoring_brief.md`

Paths: `notes/w1_pool/…` → `notes/w2_pool/…`; your input is
`notes/w2_pool/authoring/windsor_batch<N>_INPUT.csv` (register rows + `verdict` · `what_moved` ·
`verify_notes`), and the verdict file `notes/w2_pool/windsor/verify_batches/batch_<N>_verdicts.md`
— READ THE VERDICT FILE for every row; the INPUT's `what_moved` is a digest and the verdict carries
the per-municipality catchment and the served-summary sentence the verifier wrote.

## The served shape (runbook v1.15 Phase D2) — this is what W1 got wrong

- **`notes` is NEVER served.** A wrong-door refutation, a "closed to new requests since <date>",
  a "the Township's page says X and it is wrong" goes in `plain_language_summary`, FIRST.
- **Caps** (characters, hard, the renderer cuts silently past them — write under): program
  `plain_language_summary` is not capped but keep it under ~1,200; `diagnosis_gate_notes` 1,600;
  `typical_annual_value_notes` 1,200; `funding_period_rules` 1,000; `program_mechanics` 4,000;
  local-resource `plain_language_summary` **1,600**.
- **`service_system_role`** is an enum — `cmsm` · `ctc_name` · `dso_region` · `oh_athome_region` —
  ONE body per system for the area, never prose. Windsor's are: cmsm = the City of Windsor's
  Employment and Social Services (Ontario Works) row; ctc_name = John McGivney Children's Centre;
  dso_region = **EDIT `loc_cscn`** (do not author a new DSO row — extend the carried one with the
  Windsor office and all nine municipalities, in your EDITS file); oh_athome_region = Ontario
  Health atHome — Erie St. Clair (author it; W178/W204). Everything else: leave the field blank.
- **Federal and provincial rows are NOT yours to author** — flag them in EDITS. Only the local
  delivery agent is a row.

## The area's rules (`notes/w2_structural_addenda.md` — read it in full)

- **`serves_municipalities` uses the nine exact spellings**: Windsor, Amherstburg, Essex,
  Kingsville, LaSalle, Lakeshore, Leamington, Tecumseh, Pelee. **Pelee only where the body names
  it or is a designated/provincial system** (addendum item 2) — otherwise omit it and say why in
  `notes`. "Windsor-Essex" in a source is eight municipalities, not nine.
- **Per operator, per site** (items 3–4): community-support rows are per operator with that
  operator's catchment; a Windsor-HQ body with a Leamington counter carries both addresses.
- **Verdict precedence**: `what_moved` wins over the finder fields; where the verifier REFUTED an
  amendment (W002's fare figure; W117's self-referral), author the verifier's reading.
- **Duplicates**: rows marked `DUPLICATE-OF Wnnn` are not in your batch; their content is in the
  canonical row's verdict. Do not author both halves of a pair.
- **Rows with no cand_id that verifiers asked for**: the City of Windsor's s.357(1)(d.1) Extreme
  Poverty/Sickness tax relief (batch 1, W007's verdict) → author it in the batch that holds W007;
  Ontario Health atHome — Erie St. Clair's sub-programmes (Adult Day Programs, Supportive Housing,
  School Health Support Services; batch 4, W204's finder file) → author as programmes under the
  atHome row in the batch that holds W204.
- **Domain traps** (addendum "for verifiers"): never ship `autismservicesinc.com` without the
  spam warning in the summary; `wetra.ca` not `.org`; `webps.ca` not the `.com`.
- **Dated facts survive their date**: the Leamington–Windsor line "ended 2026-04-30"; Project
  Lifesaver "was waitlisting new clients as of September 2026 — ask"; Dog Guides "six of seven
  streams closed as of September 2026".

## Ids

`prog_windsor_<slug>` for programmes delivered by the City or a Windsor-based body area-wide;
`prog_<municipality>_<slug>` (e.g. `prog_essex_care`, `prog_kingsville_rec_for_all`) for a single
town's programme; `loc_<slug>` for bodies. Check `data/` for the id before using it.

## Output

```
notes/w2_pool/authoring/windsor_batch<N>_programs.csv
notes/w2_pool/authoring/windsor_batch<N>_local_resources.csv
notes/w2_pool/authoring/windsor_batch<N>_EDITS.md
```
Same columns as `data/programs.csv` / `data/local_resources.csv` (read the headers). Write EARLY
and re-save after every few rows. Run `python3 scripts/validate_data.py` is NOT possible on a
staging file — instead confirm every `serves_municipalities` token is one of the nine, every id
is unique in your file and absent from `data/`, and every URL is one the verifier loaded. Do not
commit; do not touch `data/`.
