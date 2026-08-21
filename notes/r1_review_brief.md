# SESSION R1 — review brief

**For a frontier-model review before W1 runs.** Everything below is committed, shipped to
production and wire-verified. Written 2026-08-20/21.

**Read alongside:** `notes/r1_retrieval_decision_brief.md` (the architecture measurement) ·
`notes/retrieval_design.md` §11 (the design record) · `notes/gate_runs/r1_GATE_PLAN.md` (bars fixed
before the run) · `notes/gate_runs/r1_GATE_RECORD.md` (the result) ·
`notes/ontario_expansion_plan.md` (R1 DONE record + what W1 inherits).

---

## 1. What R1 was told to do, and what it did instead

**The pasted block said: build recall-first retrieval, then ship the tier-2 shelf behind it.** The
owner had decided that on 2026-08-20 because ~193 verified rows were unshippable against an 80K
slice ceiling.

The block also said *"the retrieval approach is genuinely open… decide it against the measured
constraint, not by preference."* R1 measured the build **before** starting it and brought three
numbers back:

1. **The upside is 27% of served bytes.** Anything surviving proactivity must keep the whole INDEX
   in context, so only operational DEPTH can move behind a fetch. Measured per area, an index-only
   slice is **0.59–0.67×** the full one; the deferrable core block (requirements + evidence_types +
   joins) is **59,014 tokens, 25% of core**. Best case 303K → ~220K.
2. **It costs MORE per warm turn — $0.088 vs $0.061** — because the second model pass re-reads the
   cached prefix, and that read ($0.044) is larger than everything the split removed ($0.017).
3. **The thing forcing the shelf was a constant we chose.** The 80K/350K budgets were W0's declared
   REASONED raise on a single measurement, carrying their own caveat that only a gate could test
   them. None ever had — while the golden suite's full-context arm serves **576K tokens** as
   designated ground-truth recall, larger than any prefix the shelf could produce.

**Owner chose: gate first, then ship.** So R1 raised the budgets as the declared change, shipped
the shelf, and put all three questions on one three-arm gate.

**→ REVIEW QUESTION 1: was reversing the owner's own decision on this evidence right, and is the
27%-and-cost-negative measurement sound?** The counter-argument R1 accepted: fork B ("raise the
budgets") was rightly rejected on 2026-08-20 *because it was proposed without evidence*, and this
is measure-then-raise, which R1 step 4 already contemplates. The counter-argument R1 may have
under-weighted: budgets that move whenever a batch does not fit are not budgets.

---

## 2. What shipped

**Layer 1: 337 → 508 programs · 192 → 244 local resources.**

| | |
|---|---|
| Tier-2 shelf | 218 rows + 1 interaction + 14 edits across hamilton/peel/york/simcoe |
| Budget raise | slice 60K/80K → **90K/120K** · prefix 320K/350K → **360K/400K** |
| Barrie + Orillia | `covered=true` — **both premises of the deferral were wrong** (below) |
| Sibling-analogue | 5 verified gap rows incl. the 9-municipality York accessible-parking roll-up |
| Corrections | Burlington's home-care region · Mississauga's Malton FSAs · Autism Ontario's served region |
| Grid | `peel/oh_athome_branch` CLOSED — audit down to 1 honest phone-pending (Halton HARP) |

**Gate PASS**, ≈$36. Probe wire-verified: `cw=354,040` against a local 354,047 — **7 tokens**.

---

## 3. The five findings worth a reviewer's attention

**(a) The full-context golden arm expires during W1.** Compact is 737,032 today and reaches
**~1,060,000 after W1's five areas — past Sonnet's 1M window.** `retrieval_design.md` §2.2 forecast
this for all-Ontario at 47 areas and the cut to 12 was supposed to retire it; what brings it back is
**depth, not coverage**. So R1's full-vs-sharded result is standing evidence every later gate
inherits, and W1 must use `--context-mode wave`.
**→ REVIEW QUESTION 2: is "inherit transitively" actually safe, or does W1 need a substitute
ground truth?** A per-scenario assembled full arm is possible but is a weaker claim — it can no
longer show that a slice's *absence* costs nothing, because the other slices are not there to be
absent.

**(b) Two premises of the Barrie/Orillia deferral were false, and both were checkable in minutes.**
The roadmap said "flipping them is a core edit + full gate and implies complete local coverage."
Measured: **core is byte-identical** (the separated-cities tail already named both cities), so it is
slice-only; and the Simcoe slice already attached for those families, with 27 programmes, 21
resources and 8 city-specific rows already reaching them. `covered=false` was withholding the Job-2
mapping every other municipality had.
**→ Worth asking how a deferral rationale went 4 months unchecked when the check was one `git diff`.**

**(c) A wrong value survived because two sources inside one system disagreed.** Burlington's
`oh_athome_region` said Mississauga Halton; Ontario Health atHome's own page lists a Burlington
office under HNHB, and its postal API returns HNHB for every Burlington FSA. **Our own
`coverage_grid_dispositions.csv` recorded the right answer on 2026-08-12** and `loc_oh_athome_hnhb`
already carried Burlington. The crosswalk was the only surface carrying the wrong value.
**Nothing flags a contradiction — both URLs are live, both rows look verified. Only a reader does.**
**→ REVIEW QUESTION 3: should there be a cross-surface consistency check?** R1 did not build one.

**(d) A correction was written to a field nobody serves.** The Hamilton build put the Autism Ontario
region correction in `notes` — store-only — while the disputed value lives in `service_system_region`,
which is served. That is verbatim the failure W0 named as E2's worked example: *"a note in a field
nobody serves is not a plan."* Fixed, and **not** by flipping Central West → South, because Autism
Ontario contradicts itself (event feed says "South – Hamilton –", `/region/south` lists Niagara,
Brant, Haldimand, Norfolk without Hamilton, a legacy path says Central West). PEAK's precedent —
both sides ship, neither wins.

**(e) The assertion defect is now the dominant eval debt: TEN measured instances.** New memory
`assertion-phrasing-vs-behaviour`. #71 alone had **four** broken items and its set was evidently
never probed against a correct answer. Three of the ten are the inverting kind — a `must_not`
matching the words inside a correct **refusal or denial**, failing the model for doing the right
thing. #71's fired on the model correctly refusing an unpublished 50% figure *exactly as its row
instructs*, and its low-income guard had an optional subject so it matched inside "you DON'T need
to prove low income."
**→ REVIEW QUESTION 4: is the paydown fix right, and should new scenarios be required to ship with
a paired probe the same day?**

---

## 4. Where R1 was wrong, or is unsure

**Two execution errors, both mine, both recorded rather than smoothed:**
- **Ran the gate arms concurrently.** 15 calls timed out; timed-out requests still bill and the
  interruptions forced repeated cold prefix writes (the control arm wrote 1.56M cache tokens against
  an expected ~590K). **≈$8–9 of the ≈$36 total.** Arm C alone came in at $13.54 against a $14.2
  estimate, so the forecasting was sound and the execution was not. **Run gate arms sequentially.**
- **Applied an agent's scripts on the strength of its report file appearing** rather than its
  completion notification, landing an intermediate version that put a dangling foreign key into
  `data/`. The validator caught it; reverted and re-applied cleanly. **File presence is not
  completion.**

**One thing R1 could not establish.** #40 passes 5/5 on full and 4/10 pooled across both sharded
builds, with control and treatment identical at 2/5. The obvious mechanism — local rows reinforcing
the payee rule — is refuted: 30 mentions in core, ~5 across all six slices combined. Across 70
scenarios that split is near what chance produces somewhere. **Recorded as an unexplained
asymmetry, not as evidence against sharding.** A reviewer may judge that differently.

**Two judgement calls a reviewer should second-guess:**
- **The batch and the ceiling were sized against each other.** Hamilton drafted at 125,484 and
  Simcoe at 123,573; both compressed to fit under 120,000, landing at 113,668 and 115,324. The
  compression was framing plus two lossless moves, and the decision-changing facts were spot-checked
  into *served* fields — but 120K was chosen knowing roughly what the batch would be.
- **Three changes in one treatment arm** (budget raise + shelf + Barrie/Orillia). Declared up front
  on the W0 precedent, because the shelf cannot ship without the raise so separate arms would each
  grade against a moving baseline. Zero sustained regressions meant attribution was never invoked.

---

## 5. What W1 inherits

1. **Budgets slice 90K/120K, prefix 360K/400K** — measured safe at +16.7% context. Hamilton and
   Simcoe have ~2K headroom each and are permanently amber; a further depth pass there needs a
   **tier-3 shelf, not another raise**.
2. **W1's gate CANNOT have a full arm.** Use `--context-mode wave`.
3. **Run `scripts/audit_sibling_analogues.py` per area.** It found 5 real gaps across six
   thoroughly-swept areas — and its own first version had a false-absence blind spot (5 of its
   first 14 flags were matcher defects pointing at rows that existed), now fixed by printing the
   nearest-named local rows under every flag. **A false absence invites authoring a second, thinner
   row on top of a good one.**
4. **~46 phone calls** are queued in `notes/phone_call_list_2026-08-20.md`, six time-critical.
5. **The assertion paydown is done for #11/#41/#71** but takes effect at W1's gate — unexercised.

## 6. Method findings W1 should not rediscover

- **The anti-gouging trap.** By-law snippets surface *"No fee shall be charged for the use of a
  designated accessible parking space"* with *"in excess of that fee charged to other members of the
  general public"* truncated off. Read whole it presumes the permit holder pays. **Quoting the
  snippet would have flipped two verified absences into false existences.**
- **Absence of a webpage is not absence of a programme.** Aurora publishes no accessible-parking
  privilege at all — only a $425 misuse penalty. The five designated spaces exist only in Schedule
  VI of the by-law. Fetch-only would have recorded a false absence.
- **`notes` is store-only; `program_interactions` serves every field including notes.** Family-facing
  caveats must live in `plain_language_summary` / `diagnosis_gate_notes` /
  `typical_annual_value_notes`.
- **URL de-duplication is lossless and material** — 49% of program URL bytes are repeats across
  `overview`/`eligibility`/`apply`/`contact`; Simcoe alone recovered 3,173 tokens.
- **A constant restated in a second place drifts silently.** Two found this session:
  `measure_context_tokens.py` mirrored the budget constants (now imports them) and
  `wire_check.mjs` printed its reference line from months-old token counts (now current). The only
  symptom in both cases is a human reading a number that no longer describes anything.
