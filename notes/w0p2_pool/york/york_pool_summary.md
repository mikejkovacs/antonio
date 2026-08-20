# York candidate register — CONSOLIDATED (`york_pool.csv`)

**353 candidates, Y001–Y353.** The orchestrator's 24 browser-derived candidates (Y001–Y024, ids and
dispositions preserved untouched) plus **329 appended rows, Y025–Y353**, folding in **every finder
family on disk**.

Unlike Toronto, this register is **complete on its sources** — no modality was left unreached. It was
built and committed **one modality at a time** precisely so that an interruption would cost one
family rather than the whole job; the Toronto consolidation was killed four-of-seven through and had
to ship as `toronto_pool_PARTIAL.csv`.

**65 cross-family merges were made rather than new rows.** Every merge appends the rediscovering
finder to the `modality` column with `+` and appends its evidence and rationale in place. Independent
rediscovery is a confidence signal and is never destroyed. Where two finders disagreed on a fact,
**both readings are kept in `rationale`** rather than one being picked.

---

## Counts by proposed disposition

| disposition | n | of which orchestrator originals (Y001–Y024) |
|---|---:|---:|
| NEEDS-VERIFICATION | 127 | 3 |
| SHIP | 98 | 14 |
| ABSENCE | 56 | 3 |
| DEPTH | 38 | 3 |
| OUT-OF-SCOPE | 20 | 0 |
| PHONE | 14 | 1 |
| **total** | **353** | **24** |

---

## ⭐ NO-ELIGIBILITY-PROSE: **54 of 353**

**54 records carry the `NO-ELIGIBILITY-PROSE` flag at the very start of their `disability_hook`
cell.** That is the verification queue: every one of them is an entity or program that is real and
current but whose **disability eligibility is not stated by any source that was loaded**. They are
mechanically greppable —

```
python3 -c "import csv;print(sum(1 for r in csv.reader(open('york_pool.csv')) if r[5].strip().startswith('NO-ELIGIBILITY-PROSE')))"
```

**15.3% of this register is flagged, against 69.5% (508 of 731) of Toronto's extract records.** The
difference is not a York advantage — it is a difference in what was consolidated. Toronto's number
counted raw extract records including large directory tails; this register consolidates those tails
into single aggregate rows (the OAP long tail, the CIF recipient index, the YRDSB directory batch,
the meal out-of-scope register), each of which is one flagged row standing for dozens of unverified
names. **Read 54 as "54 verification threads", not "54 entities".**

A further 7 rows mention the flag mid-cell. Those are **partial** cases — the record has quoted prose
at one level and none at another (page-level but not program-level, organisation-level but not
service-level). They are deliberately not counted, because the flag is a queue and a partial is not
the same job. Two of them (Y008, Y009) begin `⚠ NO-ELIGIBILITY-PROSE` and would qualify, but they are
orchestrator originals and **rule 1 forbids altering Y001–Y024**, so they were left exactly as
written.

---

## Found by two or more modalities: **65 of 353**

| found by | n |
|---|---:|
| 1 modality | 288 |
| 2 modalities | 48 |
| 3 modalities | 6 |
| 4 modalities | 4 |
| 5 modalities | 5 |
| 6 modalities | 2 |

The two six-way rows are **Y104 Krasman Centre** and **Y133 CMHA York Region and South Simcoe** —
both peer-run or community mental-health bodies that every lane in the sweep hit from a different
direction. The five-way rows include **Y088 York Hills**, **Y114 Mackenzie Health CBHS** and
**Y166 the home-repair verify-or-remove**, which is doubted by five independent modalities and is the
most-corroborated *problem* in the register.

---

## Counts by modality

A row is counted once per finder named in its `modality` cell, so the tally (455) exceeds the row
count (353) by exactly the merge weight.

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

Row-id ranges by fold-in batch: 00 `Y001–Y024` · 01 `Y025–Y075` · 02 `Y076–Y133` · 03 `Y134–Y166` ·
04 `Y167–Y190` · 05 `Y191–Y202` · 06 `Y203–Y217` · 07 `Y218–Y237` · 08 `Y238–Y242` ·
10 `Y243–Y283` · 11 `Y284–Y318` · 12 `Y319–Y349` · 09 `Y350–Y353`.

---

## What IS and is NOT folded in — checkable

### Folded in — all thirteen families

Every finder family that exists on disk is in the register:

- **`00_orchestrator_browser`** — pre-existing as Y001–Y024, untouched, and now carrying merges.
- **`01_municipal`** — ⚠ **has no extract file**; its finder was killed mid-sweep. Records were derived
  **directly from the two candidate files**: `01_municipal.md` (Markham only — the lead covered one
  municipality before it died) and `01_municipal_subA.md` (Vaughan, Richmond Hill, Newmarket,
  complete, 616 lines). Because those files carry **no `SUGGESTED_DISPOSITION` field**, dispositions
  were derived from their own section structure — VERIFIED ABSENCES → `ABSENCE`, PHONE-ONLY →
  `PHONE`, CORRECTIONS → `DEPTH`, explicit "out of scope" notes → `OUT-OF-SCOPE` — and **everything
  else defaulted to `NEEDS-VERIFICATION` with that fact stated in its own `rationale`**, per the
  consolidation rule.
- **`02`–`08`** — from their `_extract.md` files.
- **`09_critic`** — see below.
- **`10`, `11`** — from their `_extract.md` files **plus their sub-agent files, which the extracts
  explicitly defer to and do not restate**. `10_axes_a1a2_extract.md` ends: *"Both files are to be
  read as part of this extract… their records are NOT restated here."* Both were read in full.
- **`12_axes_a6a7`** — ⚠ **has no extract file**; derived from `12_axes_a6a7.md` and its sub-agent
  file, same method as modality 01.

### `09_critic` was not on the fold-in list and was folded in anyway

The adversarial critic is not a finder modality and was not in the consolidation brief. It was folded
in as `Y350–Y353` **plus 17 merges** because its findings **resolve six contradictions this register
was otherwise carrying open**, and shipping those unresolved would have made the register worse:

| open item | resolved by |
|---|---|
| O. Reg. 398/93 York entries "blocked, not absent" (Y217) | three FLSA-**designated** agencies *do* deliver into York — the scan was right, the inference wrong |
| four-vs-five public-health dental clinics (Y078) | **five** is correct; the fifth is in Sutton, and it was sitting **unjoined in finder 02's own record list** — ⚠ **subsequently REOPENED by critic #2, see below** |
| Vaughan snow "absence" (Y062) and the 8-of-9 network (Y077) | Vaughan clears **every** driveway free and automatically — the absence is literally true and produces the wrong caregiver answer; the network is **9 of 9** |
| home-repair verify-or-remove (Y166) | york.ca's Solr search defeated (`?search=`, not the decoy `?keys=`) — the program exists only in 2014–2016 council paper |
| Krasman ODSP application-support worker (Y239) | **alive**, gated by Ontario Works referral |
| Langar Seva's missing contact (Y225) | filled, and the live site is richer than the registry record |

It also carries a **Passport-agency inversion in finder 08** that would have damaged a correct carried
row (`loc_yssn_passport`), and the **seven zero-coverage axes** that generated modalities 10/11/12.

⚠ **One of those six resolutions did not survive.** Critic #2 audited C-CRIT-6 on first-party sources
and broke it: york.ca's **children's** 0–17 clinic page says "five" and lists **four**, with Sutton
appearing nowhere, and the Region's own page for The Link (20849 Dalton Rd, Sutton) names **only the
Ontario Seniors Dental Care Program** among dental offerings. The site *count* of five may be right,
but the fact a V1 family needs — **does the Sutton clinic serve children 0–17?** — rests on a single
registry record and is contradicted by silence on two of the Region's own pages. **Y078 carries both
readings and stays at NEEDS-VERIFICATION; the phone item is open, not confirmatory.** (It was already
there from the orchestrator's re-marking for weak currency — C2-1 is a *second, independent* reason,
an unsupported in-population claim.) That is the
registry-currency lesson applied to a *critic's* resolution, and it is why the merge chain on that row
now runs six modalities deep.

### Not folded in — and why

- **`13_critic2.md` (critic #2) is NOT folded in.** It is complete, but **the orchestrator owns it and
  is working it live** — three commits already act on it (`be0d030` the 29-row re-marking, `8cb7a48`
  a phone-ledger sharpening, `13defce` annotating one of its findings as refuted by disk). Folding it
  here would duplicate or collide with in-flight work. **One exception was made**: its **C2-1
  directly refutes a merge this consolidation made**, so Y078 carries that annotation and was moved
  SHIP → NEEDS-VERIFICATION (see below). Everything else in critic #2 is the orchestrator's to route.
- **Modality `14_axes_n1n3` is NOT folded in — it is mid-flight.** Three files exist
  (`14_axes_n1n3_hunt.md`, `14_sub_a_n2.md`, `14_sub_b_n3.md`); **all three say "in progress"**, there
  is **no `14_axes_n1n3.md` findings file and no extract**, and `14_sub_b_n3.md` is 15 lines whose
  candidate section reads `(pending)`. Folding it would repeat the measured error the first critic
  named — finder 08's file **doubled in size between two reads**. Its axes (N1 attendant services /
  physical-disability supportive housing · N2 board-mediated transition-to-employment, including
  Project SEARCH York · N3 disability camps by facility geography) are **known to be productive** and
  should be folded once its findings file lands.
- **Everything else is folded.** Every `*_extract.md`, every finder candidate file, every declared
  sub-agent file, and `09_critic.md` has been read and folded.
- **The `00_corrections_*.md` files were used as cross-references, not as a source of rows.** They are
  per-modality correction write-ups that restate findings already carried in the extracts; their
  section ids (`C1`, `C-CRIT-3`, and so on) are cited in the relevant rows so a verifier can jump to
  them. No row exists *only* because of a corrections file.
- **`00_inventory_york.md` drove the `already_carried` column** (15 programs, 10 organisations) and is
  not itself a source of candidates.

---

## Four things to read before trusting the SHIP column

**0. 29 SHIP rows were re-marked NEEDS-VERIFICATION mid-consolidation, by the orchestrator, and that
is why the SHIP count is 98 rather than 127.** This happened between the modality-12 and
`09_critic` fold-ins (commit `be0d030`), applying critic #2's S2-1 lesson backward. The reason is
appended verbatim to each of the 29 rows and is worth restating, because it is a standing rule about
evidence quality:

> *currency_evidence is a third-party registry date only. A registry is strong for EXISTENCE and
> CATCHMENT and weak for CURRENCY — it updates on the registry's schedule, not the provider's, and
> outlives closures by months (measured: a Kinark record listed 30 clinicians at a site that closed
> March 2026). Needs ONE first-party dated signal before it ships.*

The 29 are concentrated in `02_211index`, which is exactly where registry-only evidence would
concentrate. **The re-marking is not re-verification** — the rows say so — and a few have since
gained a first-party signal from later merges (Y081 Community Living Georgina now also sits on a
school-board SEAC roster dated 2026-08-10). Those were **left as the orchestrator set them**; upgrading
them is build work, not consolidation work.

**1. Two modalities had no extract file and were derived from raw finder output.** Modality 01 and
modality 12 (88 rows between them, 25% of the register) were built from candidate and hunt files
directly. Their evidence is as good as any other — in modality 12's case, better than most, since it
established all 54 cells of a 6×9 municipal coverage table — but **their dispositions are the
consolidator's mapping of the finders' own shape labels**, not a disposition the finder wrote. Every
such row says so in its `rationale`.

**2. Deliberate non-merges.** Three probable-duplicate pairs were **kept as separate rows with
explicit cross-references** rather than merged, because merging would have destroyed the discrepancy
a verifier needs to settle:

- **Y102** *Learning Disabilities Association of York-**Simcoe*** vs **Y146** *…of York **Region***
  — subsequently **resolved by modality 10** in favour of Y102 (current legal name **LDAYS**,
  `ldays.org`); Y146 is now the alias record. ⚠ And the old domain **`ldayr.org` is
  domain-squatted** — it returns HTTP 200 with a Turkish casino page, and **both school boards still
  link it**.
- **Y112** *Autism Ontario — Central East Region office* vs **Y181** *— York Region Chapter* — same
  address and phone, three organisational labels, two broken URLs. Still open.
- **Y093** *York-Simcoe Brain Injury Services* is **a stream inside Mackenzie Health CBHS (Y114), not
  a separate agency** — corrected by modality 06, kept as its own row because four modalities found
  it that way.

**3. `ABSENCE` at 56 rows is a real output, not padding.** These are recorded rejections and verified
negatives, each with its **method named** — sitemap enumerations, by-laws read end to end (Markham's
121-page consolidated parking by-law; Aurora's 100-page; King's 46-page), a 51-page Standards of Care
PDF regexed for every dollar figure, full taxonomy enumerations. Several are the most useful facts in
the register: seven of nine York municipalities grant **no** municipal accessible-parking privilege;
five of nine publish **no** medical-waste exemption; there is **no** CICE-type inclusive
post-secondary program anywhere in York Region.

Two absences are explicitly **not closed** and say so: the hospice axis (that sub-agent's exclusion
list and hunt record were still in progress) and the paediatric-epilepsy-clinic absence, which its
own finder graded `ABSENCE-PROVISIONAL — do NOT close the cell on this`.

---

## Verification

Every commit was gated on this passing:

```
python3 -c "import csv;rows=list(csv.reader(open('york_pool.csv')));print(len(rows)-1,'rows',[i for i,r in enumerate(rows) if len(r)!=17])"
→ 353 rows []
```

All 354 lines (header + 353 records) parse to **exactly 17 fields**. `cand_id`s are unique,
sequential `Y001`–`Y353`, and **append-only** — no row was renumbered at any point.
