# York candidate register — CONSOLIDATED AND CLOSED (`york_pool.csv`)

**428 candidates, Y001–Y428.** The orchestrator's 24 browser-derived candidates (Y001–Y024, ids and
dispositions preserved untouched), the 329 appended in the main consolidation (Y025–Y353), and a
**final fold of 75 rows (Y354–Y428)** covering the three modalities that were still in flight when
that consolidation closed, plus the two critics' finds.

**Every finder family on disk is now folded.** No modality was left unreached. It was built and
committed **one modality at a time** precisely so that an interruption would cost one family rather
than the whole job; the Toronto consolidation was killed four-of-seven through and had to ship as
`toronto_pool_PARTIAL.csv`. That discipline paid twice on York: the main consolidation stopped
cleanly at 353 with modality 14 mid-flight and modality 16 not yet written, and this final fold
resumed from exactly there without re-reading or re-numbering anything.

**79 cross-family merges were made rather than new rows** (65 in the main consolidation, 14 in the
final fold). Every merge appends the rediscovering finder to the `modality` column with `+` and
appends its evidence and rationale in place. Independent rediscovery is a confidence signal and is
never destroyed. Where two finders disagreed on a fact, **both readings are kept in `rationale`**
rather than one being picked.

---

## Counts by proposed disposition

| disposition | n | of which added by the final fold (Y354–Y428) |
|---|---:|---:|
| NEEDS-VERIFICATION | 143 | 16 |
| SHIP | 120 | 22 |
| ABSENCE | 75 | 19 |
| DEPTH | 50 | 12 |
| OUT-OF-SCOPE | 24 | 4 |
| PHONE | 16 | 2 |
| **total** | **428** | **75** |

---

## ⭐ NO-ELIGIBILITY-PROSE: **69 of 428**

**69 records carry the `NO-ELIGIBILITY-PROSE` flag at the very start of their `disability_hook`
cell** (54 before the final fold, 15 added by it). That is the verification queue: every one of them
is an entity or program that is real and current but whose **disability eligibility is not stated by
any source that was loaded**. They are mechanically greppable —

```
python3 -c "import csv;print(sum(1 for r in csv.reader(open('york_pool.csv')) if r[5].strip().startswith('NO-ELIGIBILITY-PROSE')))"
```

**16.1% of this register is flagged, against 69.5% (508 of 731) of Toronto's extract records.** The
difference is not a York advantage — it is a difference in what was consolidated. Toronto's number
counted raw extract records including large directory tails; this register consolidates those tails
into single aggregate rows (the OAP long tail, the CIF recipient index, the YRDSB directory batch,
the meal out-of-scope register, the 19 mainstream camps that merely declare accommodation), each of
which is one flagged row standing for dozens of unverified names. **Read 69 as "69 verification
threads", not "69 entities".**

**Three conventions inside that number, stated so the count is checkable rather than merely
reported:**

1. **A further 11 rows mention the flag mid-cell.** Those are **partial** cases — the record has
   quoted prose at one level and none at another (page-level but not program-level, purpose
   statement but no admission criteria). They are deliberately not counted, because the flag is a
   queue and a partial is not the same job. Project SEARCH (Y367) and the Markham Public Library
   Work Experience Program (Y399) are the clearest of these: both quote a population and neither
   publishes admission criteria. Two older ones (Y008, Y009) begin `⚠ NO-ELIGIBILITY-PROSE` and
   would qualify, but they are orchestrator originals and **rule 1 forbids altering Y001–Y024**.
2. **97 rows carry `n/a` rather than the flag.** These are absence records, method/runbook records
   and coverage statements — a programme that does not exist has no eligibility prose to quote, and
   putting it in a verification queue would corrupt the queue. This follows the convention the
   register already used at Y005, Y012, Y015, Y062 and elsewhere; the final fold matched it rather
   than diverging.
3. ⚠ **One flag is now known to be wrong and was left standing.** **Y268** (YCDSB Pathways to
   EmployABILITY) opens `NO-ELIGIBILITY-PROSE`, and the final fold merged into its rationale the
   eligibility prose quoted verbatim from a `javascript:void(0)` accordion — *"Ideal student
   candidates for the PEP are: at least 16 years old; typically participating in non-credit
   programs; identified with a Mild Intellectual Disability (MID), Developmental Disability (DD) or
   Autism Spectrum Disorder (ASD)…"* **Clearing the flag is a build edit, not a consolidation edit**,
   so the cell was left exactly as written and the contradiction is recorded here instead of being
   quietly resolved.

---

## Found by two or more modalities: **83 of 428**

| found by | n |
|---|---:|
| 1 modality | 345 |
| 2 modalities | 65 |
| 3 modalities | 6 |
| 4 modalities | 5 |
| 5 modalities | 4 |
| 6 modalities | 2 |
| 7 modalities | 1 |

The seven-way row is **Y088 York Hills Centre for Children, Youth and Families**, which every lane
in the sweep reached from a different direction and which critic #2 then extended with the walk-in
door behind it. The two six-way rows are **Y104 Krasman Centre** and **Y133 CMHA York Region and
South Simcoe**. **Y078** (public-health dental) is the most-corroborated *problem* in the register
rather than the most-corroborated find — six modalities deep and still at NEEDS-VERIFICATION.

Of the 18 rows that became multi-modality in the final fold, **11 are merges into existing rows** and
**7 were born multi-modality** because two sources found them independently before either was folded
— the March of Dimes attendant arm, its supportive-housing sites, Project SEARCH, Shadow Lake and
the York U–Seneca out-of-area record (`14_axes_n1n3+13_critic2`), and the Vaughan fire registry plus
the Richmond Hill fire absence (`15_critic3+16_axes_z1z2`).

---

## Counts by modality

A row is counted once per finder named in its `modality` cell, so the tally (552) exceeds the row
count (428) by exactly the merge weight.

| modality | rows | folded in from |
|---|---:|---|
| `00_orchestrator_browser` | 26 | pre-existing Y001–Y024 + merges |
| `01_municipal` | 51 | ⚠ **no extract file** — derived from `01_municipal.md` + `01_municipal_subA.md` |
| `02_211index` | 60 | `02_211index_extract.md` |
| `03_cmsm` | 39 | `03_cmsm_extract.md` |
| `04_provlocal` | 35 | `04_provlocal_extract.md` |
| `05_news` | 32 | `05_news_extract.md` |
| `06_snowball` | 23 | `06_snowball_extract.md` |
| `07_blindspots` | 26 | `07_blindspots_extract.md` (+ its two sub-agent files) |
| `08_gapfill` | 15 | `08_gapfill_extract.md` |
| `09_critic` | 22 | `09_critic.md` |
| `10_axes_a1a2` | 52 | `10_axes_a1a2_extract.md` **+ `10_sub_a_boards.md` + `10_sub_b_conditions.md`** |
| `11_axes_a3a5` | 37 | `11_axes_a3a5_extract.md` (+ its two sub-agent files) |
| `12_axes_a6a7` | 37 | ⚠ **no extract file** — derived from `12_axes_a6a7.md` + `12_sub_a_markham_aurora_king.md` |
| `13_critic2` | 10 | `13_critic2.md` §3 only — its three finds (as merges) + its two below-the-bar leads |
| `14_axes_n1n3` | 46 | `14_axes_n1n3_extract.md` (+ `14_sub_a_n2.md`, `14_sub_b_n3.md`) |
| `15_critic3` | 6 | `15_critic3.md` §3 NEW SHIPPABLE FINDS |
| `16_axes_z1z2` | 35 | `16_axes_z1z2_extract.md` (+ `16_sub_a_z1_fire.md`, `16_sub_b_z2_ow.md`) |

Row-id ranges by fold-in batch: 00 `Y001–Y024` · 01 `Y025–Y075` · 02 `Y076–Y133` · 03 `Y134–Y166` ·
04 `Y167–Y190` · 05 `Y191–Y202` · 06 `Y203–Y217` · 07 `Y218–Y237` · 08 `Y238–Y242` ·
10 `Y243–Y283` · 11 `Y284–Y318` · 12 `Y319–Y349` · 09 `Y350–Y353` · **14 `Y354–Y394` ·
16 `Y395–Y420` · 15_critic3 `Y421–Y426` · 13_critic2 leads `Y427–Y428`**.

---

## What IS and is NOT folded in — checkable

### Folded in — all seventeen families, with nothing left in flight

- **`00_orchestrator_browser`** — pre-existing as Y001–Y024, untouched, and carrying merges.
- **`01_municipal`** — ⚠ **has no extract file**; its finder was killed mid-sweep. Records were derived
  **directly from the two candidate files**: `01_municipal.md` (Markham only) and
  `01_municipal_subA.md` (Vaughan, Richmond Hill, Newmarket, complete, 616 lines). Because those
  files carry **no `SUGGESTED_DISPOSITION` field**, dispositions were derived from their own section
  structure — VERIFIED ABSENCES → `ABSENCE`, PHONE-ONLY → `PHONE`, CORRECTIONS → `DEPTH`, explicit
  "out of scope" notes → `OUT-OF-SCOPE` — and **everything else defaulted to `NEEDS-VERIFICATION`
  with that fact stated in its own `rationale`**.
- **`02`–`08`** — from their `_extract.md` files.
- **`09_critic`** — folded as Y350–Y353 plus 17 merges (it was not on the original fold-in list; the
  reasoning is below).
- **`10`, `11`** — from their `_extract.md` files **plus their sub-agent files, which the extracts
  explicitly defer to and do not restate**. Both were read in full.
- **`12_axes_a6a7`** — ⚠ **has no extract file**; derived from `12_axes_a6a7.md` and its sub-agent
  file, same method as modality 01.
- **`14_axes_n1n3`** — **NOW FOLDED (Y354–Y394, 41 rows + 5 merges).** It was explicitly excluded
  from the main consolidation as mid-flight, and correctly so: at that moment all three of its files
  said "in progress", there was no findings file and no extract, and `14_sub_b_n3.md` was 15 lines
  reading `(pending)`. Its extract has since landed, 33 records across three axes, and both
  sub-agent files are complete (792 and 696 lines). **The decision to wait was validated by what
  arrived** — the finished N3 file carries the CWELCC camp-fee cap and the Shadow Lake fee ladder,
  neither of which existed in the file as it stood when the earlier fold looked at it.
- **`15_critic3`** — **§3 NEW SHIPPABLE FINDS folded (Y421–Y426, 6 rows).** All four finds were
  absent from the register, which is why the count is four new rows and zero merges.
- **`16_axes_z1z2`** — **NOW FOLDED (Y395–Y420, 26 rows + 7 merges).** It did not exist when the main
  consolidation ran.
- **`13_critic2` §3** — **NOW FOLDED, as merges and two rows.** Its three finds (Project SEARCH,
  Shadow Lake, the March of Dimes York attendant arm) were each folded **into the `14_axes_n1n3` row
  for the same entity, with `13_critic2` joined to the modality with `+`** — never as duplicates,
  because the axis sweep carried the fuller first-party evidence and the critic carried the registry
  leg. Its two below-the-bar leads are Y427–Y428.

### `09_critic` was not on the fold-in list and was folded in anyway

The adversarial critic is not a finder modality and was not in the consolidation brief. It was folded
in as `Y350–Y353` **plus 17 merges** because its findings **resolve six contradictions this register
was otherwise carrying open**, and shipping those unresolved would have made the register worse:

| open item | resolved by |
|---|---|
| O. Reg. 398/93 York entries "blocked, not absent" (Y217) | three FLSA-**designated** agencies *do* deliver into York — the scan was right, the inference wrong |
| four-vs-five public-health dental clinics (Y078) | **five** is correct; the fifth is in Sutton — ⚠ **REOPENED by critic #2, then settled by critic #3's C3-1** |
| Vaughan snow "absence" (Y062) and the 8-of-9 network (Y077) | Vaughan clears **every** driveway free and automatically; the network is **9 of 9** |
| home-repair verify-or-remove (Y166) | york.ca's Solr search defeated — the program exists only in 2014–2016 council paper |
| Krasman ODSP application-support worker (Y239) | **alive**, gated by Ontario Works referral |
| Langar Seva's missing contact (Y225) | filled, and the live site is richer than the registry record |

It also carries a **Passport-agency inversion in finder 08** that would have damaged a correct carried
row (`loc_yssn_passport`), and the **seven zero-coverage axes** that generated modalities 10/11/12.

### Not folded in — and why

- **`13_critic2.md` outside §3, and `15_critic3.md` outside §3, are NOT folded as rows.** Their
  §2 CORRECTIONS and §4 STRUCTURAL CRITICISMS are **the orchestrator's to route**, and several are
  already acted on in `00_corrections.md` and in commits. They are cited from rows where relevant so
  a verifier can jump to them, but **no row exists only because of a corrections section**.
- **The `00_corrections_*.md` files were used as cross-references, not as a source of rows.** Their
  section ids (`C1`, `C-CRIT-3`, `C-16-5`, `C3-2`) are cited in the relevant rows.
- **`00_inventory_york.md` drove the `already_carried` column** (15 programs, 10 organisations) and is
  not itself a source of candidates.
- **Nothing is in flight.** At the close of this fold there is no finder file on disk whose records
  are absent from the register.

---

## Four things to read before trusting the SHIP column

**0. 36 rows carry the registry-currency re-marking, and that is why SHIP is 120 rather than ~156.**
Thirty-five predate this fold — the orchestrator's backward application of critic #2's S2-1 lesson
(commit `be0d030` re-marked 29; six more rows were written or re-marked with the same reason in the
folds that followed). **The final fold added exactly one: Y424, Vision Loss Rehabilitation Canada.**
The reason is appended verbatim to each row and is a standing rule about evidence quality:

> *currency_evidence is a third-party registry date only. A registry is strong for EXISTENCE and
> CATCHMENT and weak for CURRENCY — it updates on the registry's schedule, not the provider's, and
> outlives closures by months (measured: a Kinark record listed 30 clinicians at a site that closed
> March 2026). Needs ONE first-party dated signal before it ships.*

They are concentrated in `02_211index`, which is exactly where registry-only evidence would
concentrate. **The re-marking is not re-verification** — the rows say so.

⚠ **The Y424 re-mark was a judgement call and is flagged as one.** Critic #3 graded that record
evidence-complete and counted two currency legs; the second leg is the operator's own locations page,
which carries **no date**. Since the finder brief's test 6 is explicit that *a page that exists is not
evidence that a program runs*, the only dated evidence of current operation is the registry, and the
rule was applied. **The substantive finding survives the re-mark and is the point:** critic #2 closed
York's adult vision-loss cell as "no York office — routing row only", and it is a York office.

⚠ **The reverse also happened, and it is worth more than the re-mark.** Two rows re-marked for
registry-only currency have since gained exactly what the rule asked for. **Y094 (Kayla's Children
Centre)** now carries **five independently dated first-party artefacts** from `14_axes_n1n3`, and
**Y082 (Participation House Markham)** now carries a first-party sitemap with five dated `lastmod`
values, four dated news items and a live booking calendar. **Both were left at NEEDS-VERIFICATION as
the orchestrator set them** — upgrading them is build work, not consolidation work — but a builder
should look at those two first.

**1. Two modalities had no extract file and were derived from raw finder output.** Modality 01 and
modality 12 (88 rows between them) were built from candidate and hunt files directly. Their evidence
is as good as any other — in modality 12's case better than most, since it established all 54 cells
of a 6×9 municipal coverage table — but **their dispositions are the consolidator's mapping of the
finders' own shape labels**, not a disposition the finder wrote. Every such row says so in its
`rationale`. The final fold added a small number of the same kind: where a source gave a disposition
outside this register's six values (`UNRESOLVED`, `ABSENCE-OF-PUBLICATION`, "record as routing
knowledge, not a row"), the mapping is named in the row's own rationale.

**2. Deliberate non-merges.** Probable-duplicate pairs were **kept as separate rows with explicit
cross-references** rather than merged, because merging would have destroyed the discrepancy a
verifier needs to settle:

- **Y102** *Learning Disabilities Association of York-**Simcoe*** vs **Y146** *…of York **Region***
  — resolved by modality 10 in favour of Y102 (current legal name **LDAYS**, `ldays.org`); Y146 is
  the alias record. ⚠ The old domain **`ldayr.org` is domain-squatted** — HTTP 200 with a Turkish
  casino page — and **both school boards still link it**.
- **Y112** *Autism Ontario — Central East Region office* vs **Y181** *— York Region Chapter* — same
  address and phone, three organisational labels, two broken URLs. Still open, and now with a third
  record attached to it: **Y386**, Autism Ontario's Kids Camp and Adult Summer Program, which fail
  the street-address test (postal-only "L4S 1L2", facility unconfirmed).
- **Y093** *York-Simcoe Brain Injury Services* is **a stream inside Mackenzie Health CBHS (Y114), not
  a separate agency** — kept as its own row because four modalities found it that way.
- **The two YSSN crisis-bed sites (Y401 Aurora, Y402 Newmarket) were deliberately not merged**, even
  though they are one program. Newmarket publishes a 16+/mental-disorder eligibility gate and Aurora
  publishes none; one row would have hidden that, and the Aurora record would have inherited a gate
  its own source does not state.

**3. `ABSENCE` at 75 rows is a real output, not padding.** These are recorded rejections and verified
negatives, each with its **method named** — sitemap enumerations, by-laws read end to end (Markham's
121-page consolidated parking by-law; Aurora's 100-page; King's 46-page), a 51-page Standards of Care
PDF regexed for every dollar figure, a complete 468-record camp-directory download, all 22 pages of a
geography-labelled attendant-services guide, and the fare-and-passes section of yrt.ca enumerated
child page by child page. Several are the most useful facts in the register: seven of nine York
municipalities grant **no** municipal accessible-parking privilege; **eight of nine** publish no fire
vulnerable-persons registry; **eight of nine** library systems lend no sensory kit; there is **no**
disability fare on YRT at all; there is **no** CICE-type inclusive post-secondary program anywhere in
York Region; and the OW **Full-Time Employment Benefit ended 2025-03-01** while York still offers it
in a handbook it links today.

⚠ **Four absences are explicitly not closed and say so**: the hospice axis, the paediatric-epilepsy
clinic (`ABSENCE-PROVISIONAL — do NOT close the cell on this`), **Aurora's library Library-of-Things**
(BiblioCommons-rendered and possibly paginated — recorded as *not found*, not as absent) and
**playground AAC communication boards** (nine parks departments not individually enumerated; a
physical installation municipalities frequently do not web-publish). ⚠ And one absence is qualified
region-wide by a method finding: **york.ca's on-site search does not index PDF text**, measured three
ways, so **every York absence established by on-site search is an absence from the HTML estate only**.

---

## Verification

Every commit was gated on this passing:

```
python3 -c "import csv;rows=list(csv.reader(open('york_pool.csv')));print(len(rows)-1,'rows',[i for i,r in enumerate(rows) if len(r)!=17])"
→ 428 rows []
```

All 429 lines (header + 428 records) parse to **exactly 17 fields**. `cand_id`s are unique,
sequential `Y001`–`Y428`, and **append-only** — no row was renumbered at any point, and no existing
row's `proposed_disposition`, `name`, `kind` or evidence cells were altered. The only edits to
existing rows are **merges**: a finder appended to `modality` with `+`, its evidence appended to
`rationale`, its source file appended to `provenance`.
