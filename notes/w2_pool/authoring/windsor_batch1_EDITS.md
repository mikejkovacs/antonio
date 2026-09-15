# W2 Windsor — batch 1 EDITS (fold into carried rows; not new rows)

Author: claude-opus-5, 2026-09-14. Each block names the target id, the change, and the source.
Nothing here has been applied to `data/`.

## 1. `prog_hvmp` — W061 Home and Vehicle Modification Program (SHIP-THIN → EDIT, provincial row)

**Why an EDIT, not a row:** HVMP is the carried provincial programme (`prog_hvmp`, MSAA via March of
Dimes Canada) and the W2 addendum says provincial rows are not authored locally — only a local
delivery agent is a row. Windsor-Essex has NO local delivery agent, so the finding folds into the
provincial row's notes.

**Change — append to `notes`:**
> WINDSOR-ESSEX (W2, 2026-09-14): there is no March of Dimes office in Windsor-Essex and no local
> HVMP intake. MoDC's Southwest Regional Office (920 Commissioners Rd E, London) states its own
> catchment as "London and Middlesex, Oxford and Norfolk, Elgin, Huron and Perth, and Grey and
> Bruce" and its record says plainly: "Windsor-Essex is not included in this office's service
> territory" (southwesthealthline.ca id=14012, updated 2026-02-09). A Windsor-Essex family applies
> centrally — the London mailing address / hvmp@marchofdimes.ca / 1-877-369-4867 route already on
> this row — regardless of which of the nine municipalities they live in. Dollar caps reconfirmed
> verbatim on marchofdimes.ca/en-ca/programs/am/hvmp (via r.jina.ai; plain curl hits an Incapsula
> bot-wall, HTTP 200 with a challenge-iframe body): "Up to $15,000 lifetime maximum for home
> modifications... Up to $15,000 for vehicle modifications every 10 years." OPEN GAP, not a verified
> absence: whether MoDC's local Employment Services presence in Windsor handles HVMP intake was not
> checked by anyone.

**Optional URL note:** `marchofdimes.ca/en-ca/programs/am/hvmp` (the live programme page the
verifier loaded) could replace or sit beside the row's `contact_url` (`marchofdimes.ca/hvmp`).

**Source:** batch_1_verdicts.md §W061 (SHIP-THIN, confidence medium); §W056 for the office absence.

## 2. `loc_cscn` — DSO South West Region: add the Windsor office and the nine Windsor-Essex municipalities

**Why:** the W2 addendum names `loc_cscn` as the area's `dso_region` body and instructs authors NOT
to create a new DSO row but to extend the carried one. The row's `service_system_region` already
names "Windsor/Essex" but its `serves_municipalities` and `address` stop at London-Middlesex.

**Changes:**
- `serves_municipalities`: append `|Windsor|Amherstburg|Essex|Kingsville|LaSalle|Lakeshore|Leamington|Tecumseh|Pelee`
  (all nine — DSO is a designated provincial system; the addenda list it as a Pelee-by-inference
  system).
- `address`: append `; Windsor office: Unit 309, 3200 Deziel Drive, Windsor, ON`.
- `phone`: append `; 519-945-3797 (Windsor office)`.
- `notes` — append:
  > WINDSOR-ESSEX (W2, 2026-09-14): DSO South West has a REAL Windsor office — Unit 309, 3200
  > Deziel Drive, 519-945-3797 (W039). Phase A's "no DSO office in Windsor" line is superseded.
  > Passport for Windsor-Essex is CSCN; Direct Funding (attendant services) routes through
  > London's ILCLA — there is no local independent-living centre. CSCN Children's Services does
  > NOT cover Windsor-Essex (its five areas are Elgin, Huron, London-Middlesex, Oxford, Perth); the
  > Windsor-Essex CTC is John McGivney Children's Centre.

**Source:** `notes/w2_structural_addenda.md` item 7 and the W2 authoring addendum (W039 is not in
batch 1; the office facts are carried from the addenda as instructed, not re-verified here).

## 3. `prog_preschool_speech_language`, `prog_infant_hearing`, `prog_blind_low_vision_ei` — Windsor-Essex delivery agent (W027)

**Change — append to each row's `notes`:**
> WINDSOR-ESSEX DELIVERY (W2, 2026-09-14): delivered from Connections Early Years Family Centre,
> 795 Giles Blvd. E., Windsor N9A 4E5, 519-252-9696 — see `loc_connections_early_years` and, for
> the speech-language programme, `prog_windsor_talk_2_me` (Talk 2 Me: "no cost... a doctor's
> referral is not required... from birth until school entry"). Live pages:
> connectwithus.ca/talk-2-me-2/ · connectwithus.ca/infant-hearing-program/ ·
> connectwithus.ca/blind-low-vision-early-intervention-program/ (the old /talk-2-me-program/ slug
> is a password-gated retired post).

**Source:** batch_1_verdicts.md §W027 (SHIP-WITH-CORRECTION).

## 4. `prog_adp` — pointer to the Windsor-Essex vendor locator (W057)

**Change — append to `notes`:**
> WINDSOR-ESSEX VENDORS (W2, 2026-09-14): see `loc_adp_vendor_registry_windsor_essex` — as of the
> March 2026 open-data files, Lakeshore and Pelee have no registered ADP vendor in any device
> class (verifier re-checked the hearing-device class: Windsor 20 · Tecumseh 6 · Amherstburg 3 ·
> Kingsville 3 · Leamington 3 · Essex 2 · LaSalle 1 · Lakeshore 0 · Pelee 0).

**Source:** batch_1_verdicts.md §W057 (SHIP-THIN).

---

## Not EDITs — flags for the orchestrator

- **No `loc_fswe` (Family Services Windsor-Essex) authored.** `prog_windsor_voluntary_trusteeship`
  names FSWE as its administering body; FSWE runs many programmes and is likely to surface in
  another batch — author the body once, then link `administers_programs`.
- **No `loc_autism_services_inc` authored.** ASI is the operator of
  `prog_windsor_bruce_awad_summer_program` and the partner on `prog_wps_autism_registry`; any body
  row must carry the SEO-spam domain warning in its summary.
- **No generic `loc_hdgh` authored.** Three HDGH-run services ship as their own rows
  (`loc_hdgh_mhaucc`, `prog_hdgh_abi_program`, `loc_we_hart_hub`); a hospital umbrella row, if
  wanted, belongs to whichever batch holds the most HDGH services.
- **W066 shape decision:** the Essex Recreation Complex pool lifts ship as a facility row
  (`loc_essex_recreation_complex`, `administers_programs=prog_essex_care`), not a programme.
- **⚠ ID COLLISION WITH BATCH 4:** `loc_windsor_employment_social_services` is authored in BOTH
  `windsor_batch1_local_resources.csv` (W022, this batch) and `windsor_batch4_local_resources.csv`
  (W048). Same body, same nine municipalities, same `service_system_role=cmsm`. Merge to ONE row.
  Batch 1's version carries the two counters with their phones (Windsor 519-255-5200 /
  1-866-925-2022; Leamington 33 Princess St Unit 130, 519-946-9988), the intake URL, and
  `administers_programs=prog_ow|prog_windsor_ow_discretionary_benefits` — whichever version
  survives should keep the `prog_windsor_ow_discretionary_benefits` link (that programme row is in
  batch 1). No other batch-1 id collides with batches 2–6 (checked 2026-09-14).
