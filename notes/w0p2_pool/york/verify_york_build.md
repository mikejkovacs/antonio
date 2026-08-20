# York Region — BUILD VERIFICATION (W0 Part 2)

**Verified live 2026-08-20.** Every URL recorded below was loaded on 2026-08-20 by the agent that
records it; the status is today's status, not the sweep's. Where a fact moved between the sweep
(2026-08-19) and today, the move is stated, not smoothed over.

Scope: every `SHIP` candidate in `notes/w0p2_pool/york/york_pool.csv` plus every candidate re-marked
`SHIP → NEEDS-VERIFICATION` on registry-only currency, taken to the six-test bar; the correction
specs the build applies to carried rows; and York's four undispositioned grid cells.

**This file does not edit `data/`, prompts or scripts.** It is a build-ready spec.

---

## 0. Register state as read (timestamped — the standing rule)

**The register moved THREE times while this file was being written. Every state is recorded, because
a verification file that hides its own staleness is the exact defect this wave keeps measuring.**

| fact | **08:52** (batch 1 launch) | **09:01:24** (`9b4a967`) | **09:08:23** — FINAL |
|---|---|---|---|
| `york_pool.csv` rows | **353** (Y001–Y353) | **394** | **428** (Y001–Y428) |
| what landed | — | `14_axes_n1n3` | `16_axes_z1z2` + `15_critic3` §3 + `13_critic2` leads |
| SHIP | **98** | 112 | **120** |
| NEEDS-VERIFICATION | 127 | 133 | **143** |
| ABSENCE · DEPTH · OUT-OF-SCOPE · PHONE | 56 · 38 · 20 · 14 | 65 · 45 · 24 · 15 | **75 · 50 · 24 · 16** |
| re-marked registry-currency rows | **35** | 35 | **35** |

**Verification batches were launched against the 353-row subset and extended twice.** Nothing in
either fold overwrote an earlier row — the register is append-only and no id was renumbered — so no
verified item had to be re-done. That property is what made a moving target workable, and it is
worth carrying to the next area.

**⚠ The append-only rule has one build-relevant side effect, and the fold names it itself: a row's
DISPOSITION and FLAGS stay frozen while its `rationale` gains the very evidence that should move
them.** Three known instances, all resolved in this file: **Y082** and **Y094** gained the
first-party dated signal their re-mark demanded and both return to SHIP; **Y268** still opens
`NO-ELIGIBILITY-PROSE` while its rationale carries the eligibility prose verbatim. **Clearing those
is build work by design — but a builder reading only the disposition column will get all three
wrong.**

**Two count corrections to the brief, both re-derived from disk, neither inherited.** The brief
said *96 SHIP* and *29 registry-currency re-marks*; the register held **98** and **35** at batch-1
launch. The 35-vs-29 gap is not new — critic #3's C3-7 measured it and called the 29 *"already
folklore"*: six later fold-ins applied the rule prospectively. **State the rule by evidence CLASS —
"registry-date-only ⇒ NEEDS-VERIFICATION, no exceptions, count irrelevant" — or the next agent
reconciles numbers instead of evidence.**

### The interim hand-off was ahead of disk by seven minutes — checked, not repeated

A hand-off mid-run described the register as *"complete at Y394"* with the tail already including
*"the 15/16 Z1-Z2 records incl. CTN Family Fund and the FTEB-gone correction."* **Re-derived on disk
at 09:04:04 rather than repeated, that was not yet true**: all 41 tail rows carried modality
`14_axes_n1n3`, no row anywhere carried a `15_` or `16_` modality, and greps for *"Vaughan Fire"*,
*"Vision Loss"*, *"VLRC"* and *"FTEB"* returned **0**; the only *"Vulnerable Person"* hit was
**Y269's rationale** — the unworked lead critic #3 named, not a record. **The consolidator's second
fold then landed at 09:08:23 and made it true**, and a corrected hand-off followed.

**Both halves are worth keeping.** The check cost one Bash call and would have caught a real gap had
the fold not landed — which is the whole argument for re-deriving inherited disk claims rather than
repeating them (*"a grep citation is not a grep"*). And the direction matters: a claim that
something is **present** when it is not is the worse kind, **because it tells a reader they may skip
the source file** — critic #3's C3-6 named exactly that shape. Here the claim was simply early, and
the residue it described now has ids: **Y421** YRP Vulnerable Person Registry · **Y422** YRP Project
Lifesaver · **Y423** Vaughan Fire and Rescue VPR · **Y424** VLRC Newmarket · **Y425** YRP Remote
Care Monitoring · **Y426** the Richmond Hill Fire absence · **Y415** the quietly-ended FTEB ·
**Y395** CTN Family Fund. All are verified in the providers section below.

*(sections filled in per batch below — early-write, commit per batch)*

## Verdict summary

*(pending — written when the last batch lands)*

---

## ⛔ Corrections to the briefs this verification wave was given — including my own

**Three instructions handed to the verifiers were wrong, and each was caught by the "quote both
sides" discipline rather than by luck. Recorded rather than quietly fixed**, because a brief error
that survives into a build is more expensive than one that is logged.

### 1. ⭐ THE BY-LAW NUMBER IN MY OWN BRIEF WAS WRONG — and it would have shipped a bad statutory citation
I instructed V2 to carry the property-tax deferral's legal anchor as **`A-0399-2004-026`**, quoting
East Gwillimbury's page (via the corrections register, which quoted it correctly *as East
Gwillimbury writes it*). **V2 loaded all nine towns and found the number is `A-0339`**, published
that way on **Richmond Hill's form (Rev. 2026-01-07)** and **twice on King's form**, the latter also
naming amending by-law **2008-17**.

**A statutory citation is exactly the kind of fact a reader cannot check and a caregiver cannot
recover from.** The error's shape is instructive: I inherited a quotation from a corrections
register, and the register was faithfully reproducing **one town's typo**. *"Quote both sides"*
protects against a wrong claim; it does not protect against a **correctly-quoted wrong source**.
**The defence is what V2 did — read the same fact at several publishers and compare.** For a
by-law, a statute or a regulation number, one publisher is never enough.

### 2. ⛔ THE `r.jina.ai`-BEATS-VAUGHAN METHOD NOTE IS NOW WRONG AGAIN — the rule has flipped twice in two days
The standing note said *"vaughan.ca is browser-lane-only"*; finder 12's **C-12-8** overturned it
(*"the rule is wrong; finder 12 got it another way"* — via `r.jina.ai`); critic #3 reconfirmed the
jina route on 2026-08-19. **V2 measured today that `r.jina.ai` now returns its own Cloudflare
challenge on `vaughan.ca`, alongside 403s to curl and WebFetch. Vaughan is browser-lane-only
again.** I measured the same class independently on `cilt.ca`: **`r.jina.ai` returned a 403 today
where the sweep recorded a 200 of 482 bytes** — *the same block, a different status code, one day
apart*.

**The general finding is worth more than the Vaughan fact: a bot-blocking result is not a stable
property of a host.** It changes with the edge provider's configuration, and it changes what it
returns — status code included. **Method notes of the form "host X is reachable via lane Y" have a
short half-life and must carry the date they were measured.** Neither direction of this rule should
be written into the runbook as settled.

### 3. ⚠ THE 2016 COUNCIL PDF DOES NOT RATIFY WHAT THE REGISTER SAYS IT RATIFIES
The corrections register says the recovered Home Repair council report *"ratifies two of the row's
hardest-won notes — York **declined** Ontario Renovates for homeowners, and the $50,000 forgivable
loan is the housing-**provider** stream."* **V2 fetched the PDF and searched it: it contains neither
"Renovates" nor "forgivable".** The two notes may well be true — they came from the **2014** report,
not the 2016 one. **Keep the notes; change their citation.** A correct fact attached to the wrong
document is a citation that fails silently the first time anyone checks it.

### 4. The Sutton dental instruction — a conflict inside the brief, flagged for resolution on evidence
My brief stated *"the Sutton dental item is OPEN-PHONE"*, which is **critic #2's C2-1**. **Critic
#3's C3-1 then broke C2-1** with a first-party Region publication. That supersession is exactly the
evidence standard this wave enforces everywhere else — **a first-party dated artifact beats an
argument from silence on two web pages** — so the brief's instruction is the stale half. It is
resolved on the evidence in the regional cluster below, and the resolution is stated explicitly
rather than assumed.

---

## How this file is organised

Four verification clusters ran against the register. **Each cluster's full per-item six-test detail
lives in its own part file**; this file carries the integrated build spec — verdicts, the correction
specs, the grid dispositions, the phone ledger and the residue.

| cluster | scope | part file |
|---|---|---|
| **V1** | regional / CMSM — dental, Housing with Supports, EIS-adjacent, provincial→local, OW benefits | `_verify_york_part_V1.md` |
| **V2** | municipal — the 6×9 table, windrow, tax deferral, home repair, fares, PLAY, libraries, transit, fire | `_verify_york_part_V2.md` |
| **V3** | providers — Kinark, LDAYS, attendant services, transport, camps, the registry-currency rows, Z1/Z2 | `_verify_york_part_V3.md` |
| **V4** | boards · EIS · francophone · community annex (hospice / adapted sport / meals) | `_verify_york_part_V4.md` |

**⚠ V3 was not a sub-agent.** Its spawn was refused — **`Concurrent subagent limit reached`,
2026-08-20 08:57** — which is the constraint the York sweep itself measured as binding (*"at wave
scale, parallelism — not search — is what rations a sweep"*), firing again one wave later. **The
orchestrator executed that cluster's scope itself**, per the pattern finder 08 established, and its
coverage is correspondingly narrower; the gaps are named in `_verify_york_part_V3.md` §G rather than
hidden. **Twenty SHIP provider rows in that cluster were not individually re-driven and remain at
the register's disposition, unverified by this pass.**

---

# York's four grid cells — disposition lines

York carried **four undispositioned coverage cells** at sweep start. All four now have evidence, and
all four are dispositioned here. **Each line states what a family gets, not what a sweep found.**

## 1. `discretionary_health_benefits` — **PRESENT · and York's door is OPEN where Toronto's is CLOSED**

**The inversion is the disposition.** Toronto's directive is a closed door:
> *"Discretionary benefits **can only be granted to persons in receipt of** OW or Ontario Disability
> Support Program."*

York's OW Adult Dental Program Handbook says the opposite:
> *"**Low-income residents not receiving social assistance** who are ineligible or waiting to be
> deemed eligible for CDCP **may apply** for coverage through the York Region Ontario Works Adult
> Dental Program."*

**"You must be on OW or ODSP to get municipal dental help" is TRUE in Toronto and FALSE in York.**
This is the sharpest cross-area divergence the wave produced and it is invisible from either area
alone. The funerals benefit admits non-recipients on the same shape (an **estate test**). ODSP
dependent adults 18+ are covered explicitly.

**Anchored on first-party dated documents, re-verified today** — the **Adult Dental Program Handbook**
(`/CreationDate` 2025-11-28, `/ModDate` 2025-12-03, p.1 *"December 2025"*, 15 pp) and the **Funerals,
Burials and Cremations handbook** (`/CreationDate` 2025-05-19, p.1 *"MAY 2025"*, 11 pp). Both are
reachable **only** by `curl` + browser UA + `pypdf`; WebFetch cannot see them.

**The appeal rule that decides whether a refusal is worth fighting**, in the Region's own words:
> *"You cannot appeal an eligibility decision for a benefit that is **discretionary**."*
…with a 30-day internal review. **So the mandatory/discretionary split is not bookkeeping — it is
the difference between a refusal you can challenge and one you cannot.**

**⚠ Two traps in the funerals benefit that cost a family money:** signing a contract first **voids**
the benefit, and claiming the **CPP death benefit delays or reduces** it.

**⛔ The cell ships with a standing freshness caveat, and this is the one thing the build must not
skip.** **A benefit inside this cell quietly ended and York still offers it.** The **Full-Time
Employment Benefit** ended **2025-03-01** per MCCSS Directive 7.1 (*"Updated: May 20, 2026"*) —
*"the Full-time Employment Benefit is no longer available in Integrated Employment Services (IES)
sites"* — while York's own Job Search Handbook, **linked today from a live York OW page**, still
offers it. **That handbook is from 2014.** **First-party is not automatically current: a document is
only as fresh as the last time someone re-read it.** Every fact drawn from a York handbook needs its
own check against the current directive — **do not ship handbook facts as a block.**

**And keep two kinds of "no" apart**, because they are different answers to a family: **absence of
PUBLICATION** (the OW Guide Dog Benefit and Medical Transportation — mandatory benefits York almost
certainly provides and simply does not publish → *"it exists, ask for it"*) versus **outright
absence** (no Toronto-style Hardship Fund → *"York doesn't have this"*). Toronto ships all three, so
this is a **coverage asymmetry, not a gap in the landscape**.

## 2. `public_health_dental` — **PRESENT ON BOTH SHAPES · and the two must never be merged**

York has **two different things** under this cell, and collapsing them produces a wrong answer:
- **(a) A Region-administered BENEFIT** — adjudicated by **Accerta** (policy code **YOR**, BIN
  **311140**) and delivered by **private dental practitioners**. Not a clinic. Its operational layer
  exists only in the December 2025 practitioner handbook: a **60-day deadline** to begin treatment
  after the approval letter · **five-year denture replacement** with prior approval to replace early
  · lab caps **$250 / $150 / $30** · a **no-balance-billing** rule · **CDCP primary, York secondary,
  top-up only on codes York covers** · and — the fact that matters most to our population —
  **general anaesthetic, deep sedation and IV sedation are NOT covered**, which is often the only
  way a person with a developmental disability can be treated at all.
- **(b) Public-health CLINIC SITES** — **five locations: Markham, Newmarket, Richmond Hill, Sutton
  and Vaughan**, serving children 0–17, fees none, with Healthy Smiles Ontario and **ACSD
  auto-enrolment**.

**⭐ The Sutton question is SETTLED, and the brief this wave inherited was on the losing side.** My
brief carried critic #2's C2-1 (*"the Sutton dental item is OPEN-PHONE"* — the children's stream
*"contradicted by silence"* on two york.ca pages). **Critic #3's C3-1 broke it and V1 upheld C3-1
first-party today**: York Region Public Health's own children's fact sheet **26-PH2-060**, *"ORAL
HEALTH FOR BABIES AND CHILDREN"*, `/CreationDate` **2026-04-15**, `/ModDate` **2026-05-12**, states:
> *"Clinic locations include **Markham, Newmarket, Richmond Hill, Sutton and Vaughan**."*

**An argument from silence loses to a dated first-party artifact.** That is the standard this wave
enforces everywhere else, and it applies to a critic's resolution exactly as to a finder's.
**Build the five-clinic row with Sutton included for children 0–17; the phone item downgrades from
an open question to an optional availability confirm** (Access York 1-877-464-9675 x74388).

**⚠ Carry the Region's own inconsistency as a fact, rather than withholding the row for it:**
york.ca's clinic pages still say *"five"* in prose and list **four** in their Locations block, with
Sutton absent. **The count is right and the web estate is wrong** — a family checking the page will
not find the clinic nearest to northern York. (Two published postal codes for 20849 Dalton Rd also
diverge: **L0E 1R0** on one page, **L4P 3E9** elsewhere.)

**⚠ A method note that governs every york.ca currency claim: `york.ca` returns `Last-Modified: <now>`
on every HTML page** — the header is the fetch time, not the edit time. **No york.ca HTML page can
supply a currency date from its headers.** York currency must come from the `/media/` PDFs, whose
`/CreationDate` and `/ModDate` are real.

## 3. `residential_care_subsidy` — **PRESENT · "Housing with Supports" · 21 homes, and the number was wrong everywhere**

**21 homes**, counted mechanically on the Region's own page **2026-08-20** (21 `Telephone:`
occurrences, 21 name blocks). **The dossier said 22 and a finder said 24; both are transcription
artefacts, because the Region publishes a LIST and no number at all.** Ship **21 as listed
2026-08-20**, with a note that the count is derived from the list and can move without notice.

**⭐ The geographic fact is the answer, not the count.** The homes are in **Aurora (1), East
Gwillimbury (7), Georgina (6), Newmarket (7)** — and **there is no Housing with Supports home in
Markham, Vaughan, Richmond Hill, King or Whitchurch-Stouffville.** A family in Markham is placed
**40–60 km from home**. That is the sentence a caregiver needs before they start.

**The intake contradiction is STATED, not resolved** (critic #2's S2-6 tie rule, and the row must not
pick a side either). **Three doors are published and no single source names all three**: the Region
says *"Contact the home you are interested in"*; Heritage Lodge's record says apply via **Community
Homes for Opportunity (CHO), 905-686-0159, or directly to the home**; Halsey Lodge's record names
neither, and says *"Hospitals and agencies"*. The honest row sentence: *"Three doors are published —
the home itself, CHO for the mental-health homes, and a hospital or agency referral. Which one
applies depends on the home. Call the home first and ask which route it takes."* **Spec the row on
the operator records with the contradiction carried in prose. Phone flag filed.**

**⭐ The eligibility rules exist nowhere public.** The Region's 51-page standards document (served
`/CreationDate` 2022-07-05, appendices **EDOCS#9024697, December 2021**) carries what the public
page's *"Require financial help\*"* footnote actually means:
> *"**Not have assets valued at greater than TEN THOUSAND DOLLARS ($10,000.00)**"* · *"Not have an
> income that is greater than … **Per Diem Rate × Number of Days in Month + Personal Allowance**"* ·
> *"Have a physical, and/or developmental disability, and/or mental health diagnosis, **documented by
> a medical doctor using the Medical Report (Appendix B-10)**"*

**A family with $10,001 in savings is ineligible and nothing public says so.** ⚠ **Ship the $10,000
with its date attached** — *"the Region's 2021–22 standards say $10,000"* — never as a bare current
number; and **never ship a per-diem or personal-allowance figure**, because neither is published
anywhere and the income test is defined in terms of both.

**⛔ And the sentence that decides a placement, which appears nowhere on york.ca**, from CMHA York
Region and South Simcoe's CHO page: *"**Ambulate independently; homes are not fully accessible and
cannot support wheelchairs.** Use of walkers will be assessed on a case-by-case basis"* — alongside
*"We ARE accepting referrals at this time."* **Carry both.**

## 4. `oh_athome_branch` — **CONFIRMED: Central, single · with the headline catchment quote DEMOTED**

The inventory header *"OH atHome: Central"* is **correct**. The rename is proven first-party —
`healthcareathome.ca` **301s to `ontariohealthathome.ca`** — and the body is constituted under
**O. Reg. 187/22, *Connecting Care Act, 2019***.

**⛔ But the cell's most-quoted sentence does NOT ship, and this is critic #3's C3-7 applied as
written.** The catchment quote — *"Residency Requirements: York Region, South Simcoe County, and
parts of North Toronto and Etobicoke"* — rests **only** on `centralhealthline.ca` records **Last
Updated 2025-09-02**: a third-party registry, **11½ months old, outside any trust window**. C3-7
named Y079 as *"the one missed demotion by the rule's own letter"*; **it is demoted here.** The
branch facts ship on first-party pages; **the quoted catchment does not ship as a quote.** Applying
the rule to a Crown agency's row, where the substantive risk is low, is the point — **the rule is
stated by evidence CLASS, not by how plausible the fact feels.**

**⭐ And one fact changes how this row reads for a francophone family: Ontario Health atHome is a
designated public service agency under the French Language Services Act — O. Reg. 398/93, item 158,
with NO scoping clause at all.** Every other designated agency serving York is scoped to named
ministries or a named program. This one is not. **It is also the very body we ship for York's
`oh_athome_branch` cell**, so the designation and the cell are the same row.
