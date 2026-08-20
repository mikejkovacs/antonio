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

## Verdict summary — all four clusters

**~147 items verified live on 2026-08-20** against the six-test bar (some rows carry more than one
verdict, and three Catulpa rows are counted once).

| verdict | n | where |
|---|---:|---|
| **BUILD-PROGRAM** | **53** | incl. Y077 counted as **nine** municipal snow rows, not one |
| **BUILD-PROGRAM (+ provider row)** | 6 | Y134 Housing with Supports (+21 homes) · Y154 · Y186 · Y348 · MoD attendant arm · Participation House Markham |
| **BUILD-PROVIDER** | 12 | Y001 · Y007 · Y079 · Y189 · Y403 · Y421 · Y422 · Y423 · Y424 and the boards cluster's five |
| **BUILD (new row, uncarried sibling)** | 2 | East Gwillimbury water/wastewater deferral · YRT Support Person Assistance Card |
| **BUILD (routing knowledge / must-carry fact)** | 9 | incl. Y411 Personal Medical Information Kit · Y412 the green-bin instruction |
| **DEPTH-EDIT** | 15 | named carried-row targets throughout |
| **ABSENCE — confirmed with its method** | 11 | incl. Y415 FTEB · Y416 Hardship Fund · Y417/Y418 *of publication* |
| **⛔ ABSENCE — REFUTED** | **2** | **Y407** sensory kits (two of the eight have one) · **Y405** narrowed |
| **REJECT** | 7 | incl. Y164d FTEB (ended) · ABC Ontario (giftedness, no York chapter) · Y322 · Y200 |
| **PHONE** | **20** | consolidated ledger at the end |
| **NV-HOLD** | 12 | each says precisely what is missing |

**Movement rate: ~76 of ~147 = 52%** — **double the ~25% expected**, and the per-cluster rates rise
with how operational the cluster is: regional/CMSM **65% then 82%**, boards/EIS **44% then 50%**,
providers ~54%, municipal **35% then 45%**. **The second batch moved more than the first in every
cluster that ran two.** That is not fatigue in the sweep; it is the tail rows being newer and less
re-read.

**Registry-currency recovery: of the 35 re-marked rows, 25 were worked and 12 returned to SHIP** —
Y078 · Y082 · Y094 · Y095 · Y100 · Y101 · Y102 · Y104 · Y189 · Y226 · Y302 · Y312. **Y169 was
worked and became a DEPTH-EDIT instead** (the service is already carried on another row).
**Ten were never reached** — Y081, Y083–Y088, Y091, Y092, Y093 — because the providers cluster's
sub-agent spawn was refused; that is a stated coverage gap, not a pass.

**⭐ And one row went the OTHER way: `Y079` (Ontario Health atHome) was not on the re-mark list and
took the demotion anyway.** Critic #3's C3-7 had named it *"the one missed demotion by the rule's own
letter"*. Applying the rule to a Crown agency's row — where the substantive risk is low and the
temptation to make an exception is high — is the whole point: **the rule is stated by evidence
CLASS, not by how plausible the fact feels.**

---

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

---

# The correction specs — both sides quoted

**Six were commissioned. Five are resolved here; the sixth (the French school-board rows) sits in
the boards cluster.** Two of the six went a different way than the brief expected, and both are
called out.

## CS-1. `prog_york_home_repair_program` — **POSITIVE ABSENCE on six legs · EMPTY THE URLs**

**The required edit is NOT a confidence downgrade.** *A wrong URL on a dead program is worse than no
URL, because it looks like verification.*

**Carried row:** `overview_url`, `eligibility_url` and `apply_url` all resolve to
`https://www.york.ca/support/housing/` — a hub page which, loaded today (**200, 223 KB**), names
**16 programs and contains ZERO occurrences of "repair"**. The row meanwhile asserts *"Council-set
grants up to $5,000 for accessibility modifications or critical home repairs"* with a home-value cap
and an income threshold that **no live URL supports**.

**Six negative legs, each with its method named; four re-verified today:**
1. the Region's own **sitemap** (3,292 URLs) does not contain it;
2. the **582-document `/resource/` policy library** does not contain it;
3. **Council's Subject Index under "H"**, Nov 2022 – Jun 2026, does not contain it; an exact-phrase
   eSCRIBE search finds it in **one** document, the Committee of the Whole package of **2023-04-13**,
   and nothing after;
4. york.ca's Solr search (`?search=` — **not** the decoy `?keys=`) returns **5 results, all
   council/committee records dated April 2016 and November 2014, and zero live pages**;
5. `centralhealthline.ca` "Home Maintenance and Repair — York Region" lists Mr. Fix Senior, the
   nine-municipality Snow Removal Assistance Network, CANES, CHATS, Snow Angels and Tarion — **and
   no York Region home-repair grant**;
6. the **Housing Solutions 2022 Progress Report and 2023 Action Plan** contains **zero occurrences
   of "home repair"** — a live homeowner grant is absent from its own programme's annual accounting.
**Two new legs added today:** **york.ca's entire global navigation contains zero occurrences of
"repair"**, and the healthline "See Also" cross-link space is likewise empty.

**⭐ A SEPARATE DEFECT THAT IS TRUE EITHER WAY: the row's "$5,000" has been wrong since NOVEMBER
2014.** `york.ca/media/62766/download` — *"15 Update on the York Region Home Repair Program"*,
Council-adopted **April 21, 2016**, fetched and quoted today — records that the November 2014 update
*"raised the single-grant limit **from $5,000 to $7,500**, and introduced a life-time maximum of
**$15,000**"*; 2015 activity 54 grants / $282,897 of a $300,000 budget; income limit $77,269;
home-value limit $424,175, indexed annually. **Even on the most generous reading — that the program
still runs — our figure is twelve years stale.**

**⚠ HONESTY FLAG on the register's own claim:** the corrections register says that PDF *"ratifies"*
the row's Ontario Renovates and $50,000-forgivable-loan notes. **It contains neither "Renovates" nor
"forgivable".** Those notes came from the **2014** report. **Keep the notes; change the citation.**

**No termination date was found by anyone**, and the delegated-authority clause explains why — *"the
Commissioner… approves all projects and allocations"* — so a quiet wind-down leaves no paper.
**Absence of records is not cancellation. The PHONE item stands and stays PHONE.**

## CS-2. `prog_york_mobility_on_request` — the fares, and a phrase that was true only in the past

**Carried:** *"$4.12 PRESTO / $4.50 cash adult, as of 2026; **YRT fares increase July 1, 2026**"* —
a forward-looking sentence, seven weeks after the event.
**Live from `yrt.ca` today:** **adult PRESTO $4.24, cash/credit/debit $4.65** — a 3% increase, and
the page's own wording is now past tense: ***"Fares increased on July 1, 2026."***
**Also repoint the URL:** `yrt.ca/en/fares/fare-prices.aspx` **404s**; the tree moved to
`/en/fares-and-passes/`. The programme **name is correct** — do not rename; add the legacy alias.
**Write the replacement so it is true in BOTH windows** — no "will increase".

**⭐ And a finding worth more than the fare itself: YRT's own chart defines "Adult" as 20–64.** V1
serves care receivers **≤65**, so **a large share of our population pays the youth fare $3.29 or the
child fare $2.60, not the adult fare.** Quoting the adult fare over-states the cost of a trip for
much of the population we exist to serve. **Carry the band, not just the number.**

## CS-3. ⚠ `prog_york_housing_stability` — **THE CORRECTION CLAIM IS 80% REFUTED BY THE CARRIED ROW**

**This is the spec that went the other way, and it is the most instructive one in the batch.**

The claim (`00_corrections_03_cmsm.md` §2) was that the row is *"scoped too WIDE"* and needs five
things: the recipient gate, the two-year lockout, the correct phone number, and **a new row for the
Homelessness Prevention Program sibling**.

**Four of the five asserted defects are false, and the row is quoted to prove it** (read
`2026-08-20 09:00:57 EDT`, re-read `09:12:08`):
> `diagnosis_gate_notes`: *"REQUIRES the applicant be receiving Ontario Works or ODSP in York Region
> … Must be homeless or at risk of homelessness, a York resident, and **not have received the benefit
> within the prior two years**. **People NOT on OW/ODSP use the Homelessness Prevention Program
> instead (income-tested, generic — deliberately not modelled).**"*
> `renewal_interval_years`: **"2"** · `notes`: *"…Apply via a Housing Stability Worker (**toll-free
> 1-888-256-1112**…). Once every two years… The non-assistance sibling (Homelessness Prevention
> Program) is **generic low-income and deliberately NOT modelled per the disability-relevance
> inclusion rule.**"*

The recipient gate is there. The lockout is there **twice** — in prose and in a structured field.
The phone number is there. **And HPP is not merely mentioned: it is named, characterised, and its
exclusion recorded as a deliberate decision under our standing disability-relevance inclusion rule.**
**"The missing HPP sibling" is not missing — it was deliberately excluded, and the row says so.**

**This is the Hamilton pattern reproducing itself** — a correction written from memory of the
landscape rather than from a diff of the row. **It is the fifth such instance on this pool and the
second filed by a modality lead.** The brief this wave inherited passed the claim through as
established; it is not.

**What IS wrong, and it is real:** **all four URL fields resolve to a 301.**
`york.ca/support/financial-assistance/rent-and-utility-assistance` → **301** →
`york.ca/support/housing/rent-and-utility-assistance`. **Fix: repoint the URLs.** The live page
carries the sibling distinction in the Region's own words — *"The Homelessness Prevention Program
helps eligible York Region residents, who are homeless or at risk of homelessness **not receiving**
Ontario Works or Ontario Disability Program benefits"* — which **corroborates the carried row's
framing rather than correcting it**. **HPP is an EDIT to this row's prose, not a new row.**

## CS-4. `loc_reena` — a York provider carried as Toronto-only (**§4A full gate**)

**Carried row, read `2026-08-20 09:00:49 EDT`:** `serves_municipalities` = **`Toronto`**;
`plain_language_summary` = *"…**It serves Toronto residents from a hub just north of the city.**"*;
**`address` = `927 Clark Avenue West, Thornhill, ON L4J 8G6`** — an **`L` postal, i.e. Vaughan,
inside York Region**; `notes` = *"catchment GTA-wide"*.

**The row contradicts itself in three fields.** Reena's own Family Handbook gives catchment
**"Toronto and York Region"**, with programmes published in Vaughan, Markham, Richmond Hill and
Thornhill. **A geography-matched retrieval for a York family misses the region's largest Jewish
developmental-services provider whose buildings are in York** — with the added absurdity that the
organisation's HQ municipality is one we serve.

**⚠ And the pool's `already_carried` column is FALSE here.** Y209 says *"no — finder 02's UNVERIFIED
list mentions 'Reena (York presence)' only"*. `loc_reena` predates the sweep. **The Hamilton lesson
has a consolidation-side variant: the carried row refutes the pool's `already_carried` column, not
just its correction claims.** **Extend and annotate `loc_reena`; do not author a duplicate.**
Attach in the same edit: the ASAC guide places a March-of-Dimes attendant-service allocation inside
Reena's **Lou Fruitman Residence, 919 Clark Ave W** (Y356) — a `program_interaction`, not a row.

## CS-5. `ldayr.org` — **SAFETY · never store it**

Re-measured **2026-08-20 09:00:52** and independently by the boards cluster at **09:01**:
`https://ldayr.org/` → **HTTP 200, 11,338 bytes, `<html lang="tr-TR">`, `<title>Abebet Casino</title>`.**
The live organisation is **`ldays.org`** → 200, 100,937 bytes, *"Learning Disabilities Association of
York-Simcoe"*.

**Disk check, timestamped 2026-08-20 09:01:18:** `grep -rin "ldayr\|yorkworks\|ldays\.org" data/` →
**zero hits.** **Neither the poisoned domain nor the good one is in `data/` today. There is nothing
to fix — there is something not to introduce.** If an LDAYS row ships it must carry `ldays.org`
**plus the LDAYR alias**, so old referral lists resolve (the Blue Hills → York Hills treatment).

**⚠ The live failure moment is the school boards', and it is current: YCDSB publishes `http://ldayr.org/`
as a live link on its SEAC page today**, and YRDSB's directory publishes `info@ldayr.org`. **A
caregiver following their own school board's index reaches a Turkish casino. Flagging this to the
boards is not ours to do** — recorded as an external defect, no action.

**Two sibling domains in the same class, both confirmed today:** **`dani.org`** → 200, 7,460 bytes,
a travel blog (the live org is `dani-toronto.com`); **`yorkworks.ca`** → a dead employment service
still returning 200 and still linked from every live YRDSB page. **Three dead-or-hijacked domains
returning 200 in one area sweep.** The standing rule should harden from a caution to a procedure:
**for any organisation whose only evidence is a domain, read the page BODY before recording the
domain at all.**

---

# ⛔ Absences that did NOT survive verification

**The single most useful thing this pass did was verify absence METHODS rather than absence
conclusions.** A verified absence is an answer we give families; a false one is an answer that is
wrong and confident. Two failed.

## Y407 — "no borrowable sensory/disability kit in EIGHT of nine York library systems" — **REFUTED. Do not ship at any count.**

**Two of the eight have one.**
- **Whitchurch-Stouffville**: `wsplibrary.ca/lendery/` links a catalogue collection literally named
  `collection:"Sensory Kit"`, labelled **"Sensory Collections"** in the page's own sidebar.
- **Georgina**: its Lendery lends **C-Pens** — *"particularly helpful for individuals with dyslexia,
  vision impairments, or other reading challenges"*, and holdable left- and right-handed. (Y398
  records C-Pens as Vaughan-only; that is also wrong.)

**⭐ THE FLAW IS THE FINDING, AND IT GENERALISES TO EVERY MULTI-SITE ABSENCE WE WRITE.** The nine
systems **were not checked the same way** — an accessibility page for four, a Library-of-Things page
for two. **Both false absences are in the accessibility-page group; both real collections live in the
Lendery.** *The error correlates exactly with which page was read.*

**Rule earned: an N-site absence is only as good as its WORST site's method, and a mixed-method
enumeration is not an enumeration.** Before any "N of M have none" claim ships, every site must have
been checked by the same method, and the method must be named. This is the sibling of the rule the
sweep already had — *"a blanket sentence across N municipalities is a claim about N things"* — with
the sharper edge: **it is a claim about N things checked the SAME way.**

Two further defects in the same record: **Richmond Hill's enumeration is not reproducible** (8,974
characters of static text out of a 191,602-byte response — the 13 categories are JS-rendered), and
**King, Newmarket and Markham were never tested by anyone.** Aurora's *"not found, not absent"*
qualifier is correct and stands — **it is the only one of the nine written to the right standard.**

## Y405 — "no disability fare on York Region Transit" — **TRUE AS WRITTEN, FALSE AS READ. Narrow it.**

**A new row the fares sweep structurally could not find: the YRT Support Person Assistance Card.**
A support person travels **free**; it is **disability-gated with medical certification** and **valid
ten years**. It lives under `/en/schedules-and-maps/`, so Y405's method — *"enumerate all 16
`/en/fares-and-passes/` children"* — **could not reach it by construction.**

**Y405 ships, but narrowed.** *"No disability fare on YRT"* reads to a caregiver as *"being disabled
gets you nothing on the bus"*, **and that is false**: it gets the second seat free. The absence is
about a *discounted rider fare*; say that, and say what does exist.

**The method lesson pairs with Y407's:** an enumeration is bounded by the URL subtree it walks, and
a benefit filed under the wrong subtree is invisible to it. **A negative from a subtree walk must
name the subtree it walked** — otherwise it reads as a claim about the whole service.

## The two rulings requested of the municipal cluster

- **Y404 (Vaughan accessible taxis at meter rate) → `NV-HOLD` + `PHONE`, not "routing knowledge".**
  It passes the disability-relevance inclusion rule but **fails tests 5 and 6** — the rendered page
  was regexed for any broker or booking number and there is **no match** — and the sentence is
  **historical**: *"was the **first** municipality… to provide"*. **It asserts a three-municipality
  catchment with nothing to call.** Given Y405 and Y406 (no scrip), a wheelchair user is the worst
  possible family to hand a dead end.
- **The fire axis is NOT a seventh class on the 6×9 table → model it as a TWO-TIER axis.** All six
  existing classes share a property fire does not: **the lower tier is the sole provider.** Fire has
  a **regional substitute** — YRP's registry covers all nine municipalities — so a seventh row would
  render as *"7 of 9 have nothing"*, **which is false in seven municipalities**: those families have
  the regional registry. The caregiver-facing facts survive either way: **Vaughan requires DOUBLE
  registration** (its own page says the City registry *"is separate from York Regional Police's
  registry"*) and **Vaughan's list silently expires after one year**.

## Y400 — a currency claim that cites the wrong thing

Newmarket Public Library's content is fine; **the cited *"Updated: August 12, 2026"* is a site-wide
alert about painting a staircase**, not a date on the accessibility content. **Ship at medium
currency.** This is the third distinct way a "date on the page" has misled on this run, after
`york.ca`'s `Last-Modified: <now>` header and the Islanders' league-calendar-vs-club-date confusion.
**A date is evidence of currency only when it is attached to the CONTENT being cited.**

## CS-6. The French school-board rows — **APPLY as NEW YORK ROWS · do NOT widen (§4A)**

**Carried, read today:** `loc_csviamonde_specialed` and `loc_cscmonavenir_specialed` both have
`serves_municipalities` = **`Hamilton`** — while their own fields say otherwise:
`service_system_region` = *"Region-wide (Ontario peninsula / Greater Golden Horseshoe)"* and
*"Region-wide (Niagara to Peterborough)"*, and both `notes` say Hamilton is **within** the territory
rather than being it. **York sits inside both descriptions on the rows' own words**, so a
geography-matched retrieval for a York francophone family misses them.

**Both boards' York pages were loaded first-party today** — the step the finder flagged as not done:
- **CS Viamonde: 2 York schools**, both in **Richmond Hill**, addresses and phones captured.
- **CSC MonAvenir: 7 York schools across 5 municipalities.** ⚠ **The register's Y264 lists only 6 —
  it misses École secondaire de l'Ascension, Vaughan.**

**⭐ And the decisive evidence for NEW ROWS rather than widening is the boards' own office lists.**
MonAvenir publishes *"Toronto Siège social / Hamilton Point de service"* — **no York office.** So
the Hamilton row's address, phone and satellite-office facts are **locally true and would be
falsified by a catchment widening**. Widening is also a **reclassifying edit and a full §4A gate**
(precedent: `loc_centre_diverse_learners`). **Two reasons, independent, both pointing the same way.**

**⚠ A transcription defect that proves the point: Y264's stored contact `905-524-2503` IS the
carried Hamilton row's phone number** — a Hamilton number already transcribed into a York candidate.
**That is the widening failure happening in miniature, before anyone widened anything.**

**⛔ The one thing the build must not get wrong here:** fixing these by widening the Hamilton rows
**trips a full §4A gate *and* ships a Hamilton address and phone to a family in Georgina.**

**And do not flatten York's francophone answer** — the two boards are **not symmetric**. Y375
records MonAvenir delivering a **Classe d'apprentissage alternatif (CAA)** at a named York school;
**Y378 records that Conseil scolaire Viamonde publishes no disability-specific transition
programming at all.** A single blanket francophone sentence is wrong for one of them.

---

# The francophone axis — re-driven in the browser, and it holds

**Re-driven first-party today** (e-Laws is a JavaScript application: a fetch returns a shell, not a
page — the browser lane is mandatory here and was used).

**O. Reg. 272/25 (Designation of Areas), Table item 6: "Regional Municipality of York — City of
Markham."** Markham is York's **only** FLSA-designated area. **⭐ And the "true in both windows" test
was executed, not assumed: section 2's 2029 amendments touch items 1, 8, 9, 11, 12, 15, 17 and 24 —
NOT item 6.** So the statement is true today and after 2029-01-01, and the row can say so without
hedging.

**O. Reg. 398/93 (Designation of Public Service Agencies) — the sweep's most instructive error, and
it survives audit.** A place-name scan found three "York" hits (two *North York* garderies and
*York University* — all Toronto) and concluded no designated agency serves York. **A place-name scan
answers "is any York-NAMED agency designated?" It cannot answer "does any designated agency SERVE
York?", because a designation names the AGENCY, not its service area.** Enumerating the schedule
instead surfaces **three designated agencies delivering into York**:
- **Ontario Health atHome** — item **158**, **with no scoping clause at all** (verified verbatim);
- **Centre francophone du Grand Toronto** — item **49**, scoped to four ministries;
- **Autism Society Ontario** — item **16**, scoped to the Ontario Autism Service Navigation Program,
  delivered locally from its Richmond Hill office.

**What survives from the original scan and is correct:** run against **agency names** — Blue Hills,
New Leaf, Kinark, Kerry's Place, YSSN, the three Community Livings, Cedar Centre, Krasman, Reena,
Southlake, Mackenzie, Oak Valley — the scan returns **zero for all thirteen**. So **"no
York-headquartered agency is designated" is right.**

**Two corrections to the register's own version, both measured today:**
- **Item 217 is "Revoked", so there are 216 LIVE items**, not 216 items.
- **⚠ The e-Laws currency date is now `August 17, 2026`** — both the brief and the register carry
  **2026-08-14**. A three-day drift on a consolidation date is minor in substance and exactly the
  kind of stored fact that ages silently.

**⛔ A refuted lead that must not be resurrected:** New Leaf is **not** a designated French-language
provider serving York. Its *"Parlez-vous français ?"* button opens a hidden popup that **refers
French speakers to DSO Toronto**, and the independent healthline record lists **Languages: English**.
**Method rule, and it generalises well beyond francophone work: a French-language REFERRAL NOTICE on
an agency's site reads, to a keyword sweep, exactly like a French-language SERVICE claim.
Designation is a legal status — check it against the regulation, never against the presence of
French on the page.**

**The corrected answer a York francophone family needs:** an area right in **Markham**, **no
designated agency based in the region**, and **three designated agencies serving into it**, plus
non-designated local routes (AFRY) and DSO Central East. ⚠ One caveat that must survive into the
row: CFGT runs York's two French EarlyON sites, but **EarlyON is Ministry of Education funded and
Education is not in item 49's ministry list** — so the "On y va" provision may sit **outside** the
designation even though CFGT's MCCSS and MOH services sit inside it. **Encode that as a stated
uncertainty, not as a resolved fact.**

---

# Boards, Early Intervention, and the community annex — what moved

## The counts in the briefs were wrong in both directions
- **YCDSB SEAC member associations: the live page names NINE.** The 2023 flyer prints **eight**.
  **My brief said seven.** All three numbers circulate; **the live page is the one to build from.**
  One entry is a **REJECT**: *ABC Ontario* is a **giftedness** association with **no York chapter** —
  it fails the disability-relevance rule and has no local presence.
- **CS Viamonde 2 / CSC MonAvenir 7 York schools** — the register's Y264 has six (CS-6 above).

## York Region Early Intervention Services — **all six offices and all three neonatal clinics verified first-party today, exactly**
The office layer is what turns an umbrella into an answer, and it is now established rather than
asserted. ⚠ **Three different Newmarket addresses circulate for EIS; york.ca's `17150 Yonge St` is
the one to use.** The KIDS Line **1-888-703-KIDS (5437)** is confirmed as the single front door, and
it is **the same number Oak Valley Health publishes for its three Child Development Programs** — so
Y142 and Y101 are **one door, not two**, and the build must not create two.

## YRDSB CTEP — **the brief and the register are each HALF right**
The register's parent-self-referral quote **is** on the page. **But so is a school-mediated default
that runs on a staff-only internal form, and admission is always the agency's decision.** A row
carrying only the self-referral sentence tells a parent they can apply directly, which is true on
the page and misleading in practice; a row carrying only the school route tells them they cannot,
which is false. **Carry both, and say which is the default.** ⚠ Also: **"York Academy" is the school
REGISTER, not a set of classes** — the register's framing mislabels the entity.

## ⛔ A depth fact that did NOT survive: Hope House's Richmond Hill office
Critic #2 added *"a Richmond Hill office at 10909 Yonge St, Suite 212"* as depth the axis file
lacked. **The organisation's own contact page publishes Aurora ONLY — zero hits for "Richmond
Hill".** **Do not store it.** A critic's added depth is subject to the same bar as a finder's find.

## The Kinark contamination question — **DISCHARGED, and one brief claim corrected**
**`loc_kinark_central_east` IS carried** — contrary to my brief, which told V4 that we carry neither
Kinark nor York Hills. It is **scoped to Simcoe only** and offers **no assessment services**, so the
2026-02-18 discontinuation does not reach it. **"Kinark" returns 0 hits in 49,514 characters of the
EIS page.** It appears in two board rows **as a transition collaborator only**. **No carried or
specced row in the boards/EIS cluster routes a family to Kinark for an assessment.** That is the
question that mattered, and it is closed.

## The registry-currency rows in this cluster — 2 of 4 recovered, and the two failures are instructive
- **Y226 Circle of Care → SHIP** (own news post dated **2026-08-17** — three days old).
- **Y312 Hill House Hospice → SHIP** (its own *"Fall 2025 Newsletter"*). ⭐ **And the reason it was
  ever in doubt: the register never loaded `hillhousehospice.com` — only the `.ca`, which is
  NXDOMAIN. The organisation's real site was one character away.** A TLD guess produced a
  false doubt, exactly as `ontariocamps.ca` would have produced a false absence for the whole camp
  axis.
- **Y225 Langar Seva → stays NV.** Newest first-party content is a **March 2024** newsletter; the
  critic's *"Aug 30 event"* is a day-and-month with **no year**; and — the decisive signal — **the
  site's contact bar still carries unedited template placeholders: `(+91)-1231231231` and
  `info@website99.net`.** **A live site is not a maintained site**, and template placeholders in the
  contact block are the cheapest possible test of which one you are looking at.
- **Y311 Doane House Hospice → stays NV.** Sitemap generated **2012**, Events page empty, **no
  2024-or-later date anywhere.**

## Y305 — the Vaughan Special Olympics gap is REAL, and its evidence needed a qualifier
**Verified live:** the catchment sentence names **five municipalities and zero occurrences of
"Vaughan"**, while York South runs Vaughan Bocce at Maple Community Centre. ⚠ **But that entry's
schedule line reads *"starting Thursday September 12, 2024"*** — a qualifier the register lacks.
**A gap asserted from a stale roster is worse than no gap**, so the row must carry the date of the
evidence it rests on.

## A fifth costume for the "200 is not a fetch" class, on a host already in the class
`marchofdimes.ca` returned an **HTTP 200 of 212 bytes** with an **empty `<body>`** (Imperva
challenge) to the boards cluster, and an **HTTP 200 of 847 bytes** carrying an iframe to the
providers cluster — **the same host, the same block, two different byte counts, minutes apart.**
Together with `cilt.ca` returning a **403 today where the sweep measured a 200 of 482 bytes**, the
conclusion is firm: **block responses vary in size AND in status code, so neither can be used as a
detector. Only the body content can.**

---

# ⭐ The one thing the build must not get wrong

## FIRST-PARTY IS NOT CURRENT

The sweep's hardest-won rule was *registries are weak for currency; get a first-party dated
artifact*. **That rule is right and it is not sufficient.** York links **three first-party documents
as live guidance, with three different vintages, and one of them is actively wrong:**

| document | vintage | status |
|---|---|---|
| **Job Search Handbook** — still offers the **Full-Time Employment Benefit** | **2014** (`/CreationDate` 2014-01-27) | **The FTEB ENDED 2025-03-01** for IES sites, and York is one. **REJECT.** |
| **Vision care fee schedule** — a **2014 MCSS schedule inside a 2016 PDF** | 2014 / 2016 | the sweep called it *"currently published… current"*. **Ship the caps dated.** |
| **Housing with Supports standards** — the unpublished **$10,000 asset limit** | 2021–22 | ship the figure **with its date attached**, never as a bare current number |

Add to that: `york.ca` returns **`Last-Modified: <now>` on every HTML page** — the header is the
fetch time, not the edit time, so **no york.ca HTML page can supply a currency date at all**. And
CHATS's wheelchair rule, quoted on a live path, is a **2021** document.

**The rule the build must carry: DATE EVERY YORK FACT TO ITS OWN DOCUMENT, AND NEVER SHIP A YORK PDF
AS A BLOCK.** A document is only as fresh as the last time someone re-read it. **This is the exact
inverse of the Kinark case** — there, a third-party registry outlived a closure; here, a service
manager's own live-linked document outlives the province's rule change. **Both directions are live in
York simultaneously, which is why neither "it's a registry" nor "it's first-party" settles anything
on its own.**

---

# Residue — what this pass did NOT do

**Named, so a truncated pass is distinguishable from a converged one.**

1. **⛔ Ten registry-currency rows were never reached** — **Y081, Y083, Y084, Y085, Y086, Y087,
   Y088, Y091, Y092, Y093.** They remain `NEEDS-VERIFICATION` on registry-only currency. **Cause:
   the providers cluster's sub-agent spawn was refused (`Concurrent subagent limit reached`,
   08:57), so that cluster ran at orchestrator capacity alongside assembly.**
2. **Twenty SHIP provider rows were not individually re-driven** — Y002 Y004 Y090 Y106 Y108 Y110
   Y111 Y115 Y203 Y204 Y205 Y209 Y220 Y222 Y229 Y234 Y251 Y270 Y284 Y285 (Y284/Y285 were later
   driven; the other 18 were not). Same cause.
3. **Mackenzie Health's five OAP stream pages were not walked**, and correction C4 — *"York-Simcoe
   Brain Injury Services is a stream inside Mackenzie Health's CBHS, not a free-standing agency"* —
   stands verified by V1 but its OAP siblings are unswept.
4. **The YSAN 10-vs-11 membership count is unresolved and must stay so** until YSAN's **own**
   membership page is read. One member's number against another's is not decisive.
5. **The Shadow Lake fee ladder and the paused-fund contradiction were not re-verified today** —
   they stand on finder 14's 2026-08-19 work and are flagged as such rather than restated as
   verified. My guessed `/camp-fees` path 404s.
6. **Georgina Island's ODSP Employment Supports delivery-site status remains OPEN** — four
   independent nulls now. **Do not close it in either direction without a source.** Phone/FOI-shaped
   (CGIFN 705-437-1337).
7. **Library systems King, Newmarket and Markham were never tested by anyone** for sensory
   collections, and **Richmond Hill's enumeration is not reproducible** (JS-rendered).
8. **`marchofdimes.ca` could not be read by any fetch lane** — so Y271/Y272 hold as
   **blocked, not negative**, and the MoD toll-free conflict stays PHONE.

---

# Phone ledger — 20 items

**No calls were made.** The full ranked ledgers live in the cluster files
(`_verify_york_part_V1.md` §PHONE LEDGER, 12 items · `_verify_york_part_V2.md`, 6 items · plus the
providers items below). **The four that block the most answers:**

1. **Home Repair — Access York 1-877-464-9675 → Housing Services.** Does it still run? Is the cap
   still **$7,500 / $15,000 lifetime**? What are the current indexed thresholds? Is there a live
   URL? *Six negative legs and no termination record; the Commissioner holds delegated approval, so
   a wind-down leaves no paper. **Absence of records is not cancellation.***
2. **Housing with Supports — which door, and is the home accessible?** Call each of the 21 homes.
   *Three doors are published and no source names all three; and CMHA says the CHO homes **cannot
   support wheelchairs**, which york.ca never mentions.* Second call, Access York: **the per diem
   and personal allowance** — the income test is *defined* in terms of two numbers published
   nowhere.
3. **Georgina Revenue — revenue@georgina.ca · 905-476-4301.** Is there a tax-deferral deadline?
   **Eight towns publish Sept 30 and Georgina publishes none, on its page or its 2026-07 form.**
   ⚠ **Sept 30 is 41 days out.** *A deadline cannot be inferred from neighbours.*
4. **Employment Ontario SSM — EOWorks 1-888-353-8140.** Who holds the York SSM contract today? *The
   only dated artefact gives "April 2022 – March 2024 + 2 years extension", which expired March
   2026; WCG's own page claims the role in the present tense and is undated.* **Three agents have
   now hit the same wall on the same document. Do not infer.**

**Providers-cluster phone items:** the **MoD York toll-free** (1-800-**537**-0315 vs
1-800-**567**-0315 — the conflict is inside CILT's own 2026 guide, not a registry typo; dial both) ·
**YRP Project Lifesaver's fee** (published only as *"set fees"*; the battery obligation is what the
question is really about) · **YRP VPR's fee** (not stated anywhere — Halton's is free; do not infer)
· **Wayne's Cup** (age gate 18-64 vs *"over the age of twenty-one"*; site untouched since 2020) ·
**Clarico Place** (is the $76/day still current on a © 2024 page?) · **CHATS** (is the Mobility Plus
carve-out still the rule? — the document is 2021) · **Tony Wong Place** (55+ → 30+ between guide
editions) · **Home on the Hill** (supportive housing shows *"currently full"*).

---

# Standing lessons this verification earned

1. **First-party is not current** (above). Date every fact to its own document.
2. **An N-site absence is only as good as its WORST site's method.** Y407's two false absences
   correlate *exactly* with which page was read. **A mixed-method enumeration is not an
   enumeration.**
3. **A negative from a subtree walk must name the subtree it walked.** The YRT Support Person
   Assistance Card was invisible to a `/fares-and-passes/` enumeration because it lives under
   `/schedules-and-maps/`.
4. **A block response varies in size AND status code — only the BODY is a detector.** Measured this
   run: `marchofdimes.ca` returned a 212-byte 200 to one agent and an 847-byte 200 to another,
   minutes apart; `cilt.ca` returned a 403 today where the sweep measured a 200 of 482 bytes;
   `r.jina.ai` beat `vaughan.ca` yesterday and does not today. **Method notes of the form "host X is
   reachable via lane Y" need the date they were measured, and neither direction belongs in the
   runbook as settled.**
5. **A date is currency evidence only when it is attached to the CONTENT being cited.** Three
   failures this run: `york.ca`'s `Last-Modified: <now>`, a library's site-wide alert about painting
   a staircase, and a sledge-hockey club dated from its *league's* calendar.
6. **Read the quoted source text, not a summary of it, whenever geography is what is being
   decided.** A summarising layer inside this very run reported *"Vaughan and Markham … are not York
   Region municipalities"*. Both are.
7. **Template placeholders in a contact block are the cheapest test of a live-but-unmaintained
   site.** Langar Seva still publishes `(+91)-1231231231` and `info@website99.net`.
8. **Enumerate by FACILITY, not by operator.** 40% of York-facility programmes have an out-of-York
   operator; Community Living Toronto's `M5R` record hides a York camp. The `camp_subsidy` and
   `respite_provider` cells were assessed against a systematically incomplete set.
9. **A TLD or path guess produces false absences and false doubts.** Measured: `hillhousehospice.ca`
   (NXDOMAIN) hid the live `.com`; `ontariocamps.ca` would have falsified the entire camp axis;
   `alzheimeryork.com`, `giantstepstoronto.org`, `homeonthehill.ca` and two `huntingtonsociety.ca`
   paths all failed as guesses in this pass alone.
10. **The carried row refutes the pool's `already_carried` column, not just its correction claims.**
    Y209 says Reena is not carried; `loc_reena` predates the sweep.
11. **Shipping a row can ARM a dormant defect in another area's row.** Y422 (York Project Lifesaver)
    makes the carried Halton row's *"Project Lifesaver … is VERIFIED ABSENT"* sentence reachable and
    wrong. **Bind the fix to the edit that arms it.**
12. **Append-only consolidation freezes dispositions while rationales gain the evidence that should
    move them.** Y082, Y094 and Y268 all read wrong in the disposition column and right in the
    rationale cell.

---

*Assembled 2026-08-20 from four verification clusters. Every URL status is that day's, loaded by the
agent that records it. Every disk claim carries the clock time it was read and was re-derived rather
than inherited. **No files under `data/`, no prompts and no scripts were edited by this pass.***

---

# CS-7. `prog_hrps_vulnerable_person_registry` — PRECISION EDIT, shipped in the SAME COMMIT as York's Project Lifesaver row

**Coordinator ruling, 2026-08-20: ship the York row, and scope the Halton absence in the same
commit. Halton's four-leg verification stands untouched; what changes is only the phrasing that
would otherwise read as programme-dead-everywhere.** This is the Toronto-Renovates
cross-jurisdiction-asymmetry pattern — *"your municipality has X"* being wrong in one place
specifically — **applied in reverse: a correct local negative that reads as a global one.**

## Both sides, quoted

**(a) The carried row — `data/programs.csv`, `prog_hrps_vulnerable_person_registry`, `notes` field,
read `2026-08-20 09:29:59 EDT` and re-read for this spec, verbatim:**

> "Victim Services Unit Coordinator 905-825-4777 ext. 5239 / VictimServices@haltonpolice.ca.
> Registration is an online portal: name, address, contacts, medical conditions, de-escalation
> strategies, tendencies and routines, optional photo. W0 verification: **Project Lifesaver Halton
> (the radio-tracking bracelet in the E0c backlog) is VERIFIED ABSENT — its halton.ca URL dissolves
> into the parent page, its HRPS URL 404s, it is missing from the fully-enumerated HRPS services
> menu, and its community-index record carries the directory's retirement disclaimer. This registry
> is what a family should be pointed to instead.** Verified live 2026-08-17 (W0)."

**(b) The live sources that make the sentence's *reading* false, both loaded by me today:**

> **York Regional Police**, `yrp.ca/reports-and-services/registration-services/project-lifesaver` —
> **200 LOADED-OK 2026-08-20 09:12**, © 2026 footer, live authorization form at
> `event.yrp.ca/PLS/authorizationform`: *"Be living with a **cognitive, physical, intellectual or
> developmental disability, or other condition which may place them at an increased risk of
> wandering**."* Catchment: *"Reside in York Region."*

> **Caledon Meals on Wheels**, `cmow.org/project-lifesaver/` — **200 LOADED-OK 2026-08-20 09:30**,
> footer *"Caledon Meals on Wheels © 2026 All Rights Reserved"*, present tense: *"**Project Lifesaver
> is a partnership between Caledon Meals on Wheels and Caledon and Dufferin OPP.**"* ·
> *"**Participants must live in Caledon or Dufferin County.**"* · *"The system operates 24/7, 365
> days a year."*

## ⛔ The finding that makes this more than a phrasing fix

**Disk check, timestamped `2026-08-20 09:30:41 EDT`:** `grep -rin "lifesaver\|caledon meals\|cmow" data/`
returns **exactly one hit — the Halton `notes` field above.**

**So our entire dataset's only statement about Project Lifesaver is a negative one, written about
Halton.** And **Caledon is in Peel Region, which we cover.** The sentence therefore mis-answers in
**two** covered areas, not one — and in Caledon's case there is no competing row at all to correct
the impression.

## The edit, ready to apply mechanically

**Replace**, inside `notes`, exactly this span:

> "W0 verification: Project Lifesaver Halton (the radio-tracking bracelet in the E0c backlog) is
> VERIFIED ABSENT — its halton.ca URL dissolves into the parent page, its HRPS URL 404s, it is
> missing from the fully-enumerated HRPS services menu, and its community-index record carries the
> directory's retirement disclaimer. This registry is what a family should be pointed to instead."

**with:**

> "W0 verification: **Project Lifesaver has no HALTON delivery** — verified absent on four legs
> 2026-08: its halton.ca URL dissolves into the parent page, its HRPS URL 404s, it is missing from
> the fully-enumerated HRPS services menu, and its community-index record carries the directory's
> retirement disclaimer. **In Halton, this registry is what a family should be pointed to instead.**
> ⚠ **DO NOT READ THIS AS PROGRAMME-DEAD: Project Lifesaver operates elsewhere in Ontario**, including
> **York Region (York Regional Police, verified live 2026-08-20)** and **Caledon and Dufferin County
> (Caledon Meals on Wheels with Caledon and Dufferin OPP, verified live 2026-08-20)**. The absence
> is a fact about **Halton delivery**, not about the programme."

**Nothing else in the row changes.** `serves_municipalities`, the four-leg evidence, the
`last_verified_date` of the Halton verification, the annual-expiry rule and the contact block are
all untouched. **The four legs were correct when written and are correct now; only their scope was
implicit.**

## Two things the authoring pass must NOT do

1. **⛔ Do not import Caledon's fee into the York row.** CMOW publishes *"$400 to purchase the
   transmitter; however, a **subsidy may be available for low-income participants**"* and a *"$10
   monthly fee for transmitter batteries"*. **That is a different operator (CMOW with the OPP) from
   York's (YRP).** York's page publishes **no fee at all**, and its registry record says only *"set
   fees"*. **The Caledon figures are calibration for the phone call — "is York's fee this shape?" —
   and must not appear as a York fact.** Note the shape is why the York fee question matters: the
   recurring **$10/month battery cost** is the part a family has to sustain, and York's own page
   already makes battery upkeep the caregiver's obligation.
2. **⛔ Do not widen the Halton row's catchment to cover Caledon.** Caledon is a **separate
   programme with a separate operator and a separate catchment** (*"Caledon or Dufferin County"*,
   which straddles Peel and a county we do not cover). It is a **new Peel row**, not an extension —
   the same §4A reasoning as the French school boards.

## → Handed to Peel as a lead, not built here

**`prog_peel_project_lifesaver`-shaped row: Caledon Meals on Wheels × Caledon and Dufferin OPP**,
905-857-7651 / info@cmow.org, catchment *"Caledon or Dufferin County"*, gate *"a history of wandering
or … deemed by a health care provider as someone that may wander due to cognitive disability or
impairment"*, $400 transmitter + $10/month batteries with a low-income subsidy, three-step intake,
24/7 operation, © 2026.

**⚠ Scope caveat for whoever builds it:** the catchment is **wider than Peel** and **narrower than
Caledon-plus-Peel** — it is Caledon **and** Dufferin County, and **Dufferin is not one of our twelve
areas**. Model it as a Caledon-scoped row with the Dufferin extension stated, not as a Peel-wide
programme. **Brampton and Mississauga are not in it.**

**This is critic #3's S3-1 firing for the third time.** S3-1 said: *a category Antonio already ships
in a sibling area, absent in the area under sweep, discoverable by grepping our own `data/`* — and it
asked directly, *"does any of Hamilton/Peel/Simcoe lack a VPR row where its police service runs
one?"* **Project SEARCH was the first miss, York's VPR the second, and Caledon's Project Lifesaver
is the third — found by a grep of our own data taking eleven seconds.** The sibling-analogue pass
remains the highest-yield unrun sweep in the wave, and it should now be run against Hamilton, Peel
and Simcoe rather than named again.
