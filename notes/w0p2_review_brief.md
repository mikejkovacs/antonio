# W0 Part 2 — review brief, written to be read COLD

**For a frontier-model reviewer, before W0 Part 2 continues.** Self-contained: you should not need
the repo open, though every claim names where it lives. **Every claim is tagged MEASURED or
ASSUMED.** Written 2026-08-18 by the executing session, which is also the session under review —
see §7 for the places that matters most.

---

## 1. What this session was asked to do, and what it actually did

**Asked (the W0 Part 2 block):** add one grounding canary; retro-sweep **five** covered areas
(Toronto, Hamilton, Peel, York, Simcoe) on six measured modalities plus an adversarial critic;
verify and build rows; disposition the coverage grid; gate and ship all five as one batched deploy.

**Did:** the canary; a full retro sweep of **Toronto only**; shipped Toronto's *corrections* as
their own gated deploy; committed the pool and dossier. **Did not** build any rows, and **did not
start Hamilton, Peel, York or Simcoe.**

**Why it stopped:** the account's monthly agent spend limit, mid-build. **Not** the circuit breaker,
which never came close (§3.1), and **not** a finding.

**The one deliberate deviation from the block, owner-approved mid-session:** the block says the five
research areas ship as one batched deploy. Toronto's corrections shipped alone instead. The argument
was that they fix live wrongness, are independently verified, and do not depend on the row build —
so holding them behind four unstarted areas serves nobody. **This is a sequencing change a reviewer
should sanity-check**, because it sets a precedent: correction passes and row builds become separately
shippable units.

---

## 2. What is now LIVE (deployed via `main` → Vercel)

Five verified row corrections, gate-passed at $3.34, plus the test-side canary. Core stayed
byte-identical throughout, so this was a narrow gate.

| row | correction | why it mattered |
|---|---|---|
| `prog_toronto_fair_pass` | monthly pass ends 2026-08-31; **fare capping at 47 paid trips** from 09-01; eligibility review restarted 2026-08-01; LIM-AT $22,691 / $32,090 | we told families "21% off the monthly pass" |
| `prog_toronto_cohb` | allocation cut **~80%**: $38M (2024) → $19.75M (2025) → **$7.95M (2026)**, ~40 further households to March 2026; referral-only | we presented an open door; a caregiver would have spent effort on a committed allocation |
| `prog_toronto_public_health_dental` | **TPH now enrols adults 18–64 under the Canadian Dental Care Plan**, free under $70,000; repointed off a child page (mod. 2024-07-12, pre-CDCP) to the parent (mod. 2026-02-12) | **the City's own two pages contradict each other and we were reading the wrong half** |
| `prog_toronto_rent_bank` | URL repoint — toronto.ca moved its entire housing IA | stored URL no longer canonical |
| `prog_toronto_property_tax_relief` | 2026 cap $62,000; deadline 2026-11-02 | — |
| `loc_lumenus_griffin` | renamed to Lumenus Community Support Network (LCSN); "Griffin" kept in the name | families and referring clinicians say Griffin |
| `loc_rygiel_supports` | **an error of ours**: respiteservices.com was hosted by **Geneva Centre**, not Rygiel | Rygiel is the surviving *Hamilton* host — which is exactly why Hamilton families still have a respite route and Toronto families do not |

Also live: **scenario 61**, a permanent out-of-province grounding canary (a Vancouver family), with
four paired negative probes and a satisfiability answer; and a harness guard that fails the build if
**any scenario stops producing a machine verdict** (Part 1 finding 4, which had been left as a
recommendation after a splice silently deleted seven assertion entries).

---

## 3. MEASUREMENTS — the numbers this session bought

### 3.1 Retro cost: the plan's estimate was PESSIMISTIC
**MEASURED: ~800 tool calls for a full Toronto retro = ~29% of E0c's full-area 2,715.**
The plan ASSUMED 40–50%. Circuit breaker (>2×) never approached.
**⚠ Caveat, stated rather than buried:** partly a BOUND, not an efficiency — four finders hit the
WebSearch 200-call ceiling and named work they never reached. The load-bearing evidence that the
sweep was complete on breadth is the **critic's convergence verdict**, not the tool-call count.

### 3.2 The WebSearch ceiling is per AGENT-TREE, not session-wide
**MEASURED — E0d explicitly could not settle this.** Four finders reported 200/200 exhaustion; the
orchestrator searched successfully afterwards; a freshly-launched agent had a full budget.
**An agent shares its budget with its own sub-agents**, so a finder spawning two sub-agents splits
one budget three ways. Operational consequence: sub-agent fan-out is not free — it is *drawn from
the parent's search budget*, which is the opposite of how E0c/E0d reasoned about fan-out cost.

### 3.3 Convergence
**MEASURED: the Fable critic surfaced 0 evidence-complete new shippable rows against a ≤2 bar.**
What it *did* produce was a correction pass, including two reversals of a finder (§4.1, §4.2).

### 3.4 The gate
**MEASURED: 0 regressions, 0 improvements, 15 scenarios, $3.34** (arm A $1.66 · arm B $1.13 ·
arm B2 after a fix $0.55). Cache hit 93–99%. **A narrow gate on a completed area is cheap**, which
matters for the plan's forecast: W0 total ≈$23 against a $20–30 estimate.
Scenario set **computed, not guessed** — the production matcher was run over all 60 scenarios and
the 15 that actually attach `toronto` or `hamilton` were taken.

### 3.5 The pool
**MEASURED: 731 extract records + a 198-row register. 166 SHIP — and 508 records carry
`NO-ELIGIBILITY-PROSE`.** Read those two together: **the sweep found a great deal and verified a
fraction of it.** That ratio, not the SHIP count, is what a build session inherits.

---

## 4. FINDINGS — what a reviewer should carry into W1/W2

### 4.1 ⚑ The critic reversed a finder on ODSP Employment Supports, and it was about to propagate
Toronto's finder said Halton's "the four-provider ODSP-ES model is retired" does not hold, because
the MCCSS ODSP-ES directives are live and were updated 2026-03-10 — and recommended re-opening
Halton's row. **The critic found the scope banner the finder never captured:** *"These directives
are only for First Nations sites providing ODSP employment supports. If you are a person with a
disability looking for a job or to develop new skills, contact Employment Ontario."*
**Both areas were half right; Halton's row stands.** MEASURED.
**Runbook rule this produces:** when citing a directive, capture the **collection/landing page's
scope and audience statements**, not just the directive body.
**⚠ NOT YET APPLIED:** the precise encoding ("ODSP-ES continues only at First Nations delivery
sites; everyone else → Employment Ontario") touches `prog_odsp_employment`, a provincial row that
renders into CORE — which converts a narrow gate into a full one. Deferred deliberately.

### 4.2 ⚑ A "these figures are stale" warning was INVERTED
A finder flagged the City's Mandatory/Discretionary and Temporary Care Assistance directives as
dated October 2018 and said every dollar figure was "almost certainly superseded". **Spot-checked:
$274/$224 Temporary Care Assistance and $84/month per guide dog are CURRENT.** The pages are old
because **OW rates have been frozen since 2018**, not because the figures drifted. MEASURED.
**Verification posture for the build: check per figure, but expect confirmation, not correction.**

### 4.3 Verification cuts BOTH ways — the mirror image of Part 1's finding 2
Part 1 measured ~25% of a backlog refuted on contact. Toronto adds: **a finder's "correction" can be
a correction to the world, not to us.** Three flagged corrections did not apply — the Welcome Policy
amounts we carry were already current; our TTC card URLs return 200 with no redirect (the rot is on
TTC's own index page); the "correct" Lumenus URL 301s **to** the one we already store. **Applying
them blind would have damaged correct rows.** MEASURED.

### 4.4 ⚑ A municipality's own disability tag is not a scope filter
**MEASURED in a browser:** the City of Toronto's benefits picker enumerates **41 programmes**; its
own "People with a Disability" filter returns **6**. Excluded by the City's own tag: Fair Pass
(which has an explicit ODSP stream), the Hardship Fund, the Special Diet Allowance, Medical
Transportation, property-tax relief, the Welcome Policy.
This is the **third instance of one lesson**: the runbook already says eligibility prose beats the
programme TITLE; this session added that it also beats the **URL path** (three real in-scope
programmes sit under `/seniors-services/` and are 18+ with disability clauses) and the **source's
own tag**. A caregiver using the City's own tool correctly sees about a third of what applies.

### 4.5 The 145-record CIOC cap in runbook v1.11 is stated too generally
**MEASURED:** Toronto's index is **not CIOC** — `211toronto.ca` 301s to `211central.ca`, WordPress
running a `dataportal` plugin over Findhelp data; `?STerms=` is ignored; **the cap is 500, not 145**,
and a node returning exactly 146 was a coincidence. **Rule should become: identify the platform,
then establish ITS cap empirically by looking for a round number repeating across unrelated queries.**
Also MEASURED: **OR-matched keyword enumeration under-recalls invisibly** — the Brain Injury Society
of Toronto appears in no OR-matched result set and only under exact-phrase. Drive the taxonomy.

### 4.6 A website relaunch requires re-verifying EVERY stored URL for that org
**MEASURED:** Surrey Place and Community Living Toronto both relaunched inside the window, both with
**partial** breakage — some old paths 404, some resolve. A one-URL spot-check falsely clears the org.
**And the near-miss that names the rule:** `cltoronto.ca/myjobmatch/` 404s after the relaunch, which
reads as a terminated programme; MyJobMatch is **live**. **After a relaunch, a 404 means "URL moved"
until proven otherwise.**

### 4.7 The four blind spots — a sweep can converge on breadth and still be systematically blind
**MEASURED (critic §3.5): zero coverage across all 23 finder files** for **Indigenous-specific
services**, the **francophone axis**, **EarlyON specialized developmental streams**, and the
**fee-for-service agency layer**. Convergence was measured on the modalities that ran. W1/W2 should
assign these explicitly rather than trusting a dry-pass count. **This is the finding I would most
want challenged**, because it implies the ≤2-critic-finds bar can certify a sweep that never looked.

### 4.8 No finder had a browser, and the "NEEDS BROWSER" debt was partly imaginary
**MEASURED:** ~19 items were deferred as JS-only. The critic's browser pass showed one headline item
was a **deleted** article (the 311 Toronto Renovates page, which renders the generic parent) and
another a **mislabelled id** (the garbage-collection article is actually "Report Missed Waste
Collection"). **Give ONE agent browser access during the sweep**, and require a "JS-only" claim to
distinguish "renders elsewhere in a browser" from "gone".

### 4.9 Delegated work outlives the agent waiting for it
**MEASURED, three times this run:** sub-agent output landed hours after the parent had given up and
been restarted, and **every late arrival was FULLER than the version it replaced** (`01_municipal`
32 → 111 records; `02_211index` 164 → 196). **"My sub-agent returned nothing" must be re-checked on
disk before it is believed.** Also: a host sleep destroyed six finders' unsaved work; only the one
that had already written its files kept it. **Make early-write-and-re-save a standing brief item.**

### 4.10 A row can be right and still be wrong on the day it is read
**MEASURED at the gate, by hand.** The executor wrote "the Fair Pass monthly pass **ENDED** on
August 31, 2026". The model faithfully told a family *in August* that a still-existing pass had
ended — correct from September 1, wrong for the 13 days before. Rewritten to "runs until August 31,
2026 and is not being renewed". **The machine graded both versions PASS.** Only the hand read caught
it. Generalises: **any correction written ahead of its effective date needs tense that is true in
both windows.**

---

## 5. Two scope questions answered FROM THE SCHEMA, not by judgment

A cluster of candidates was blocked on each. Both were resolved from `data/diagnoses.csv`, which a
reviewer should confirm is the right authority.

1. **Serious mental illness IS a hook** — `dx_severe_mental_illness` exists and is defined as
   *"psychiatric conditions reaching the level of substantial functional impairment in work and
   self-care. Distinct from common mental health conditions in functional severity."* So the test
   for Habitat, LOFT, A-Way, Fresh Start and four Broadview streams is not "is mental health in
   scope" but "does this programme's eligibility require impairment at that level".
2. **Chronic/life-threatening childhood illness is NOT a hook on its own** — no such diagnosis
   exists; the nearest, `dx_mfdt_general`, is deliberately a *status* (24/7 care + technology
   dependence), not a diagnosis. **This puts the Chai Lifeline cluster out on SCOPE, not on
   quality** — flagged for the owner rather than closed silently.

---

## 6. What is left, precisely

- **Toronto's rows are NOT built.** 166 SHIP candidates against a **508-record no-eligibility-prose
  verification queue**. Dossier §5 lists the candidate layers with evidence.
- **Hamilton, Peel, York, Simcoe were never swept.** Inventories and area-specific briefs are
  written and ready to paste (they were prepared before the stop).
- **The ODSP-ES core encoding is deferred** (§4.1) — it needs a full gate.
- **The post-deploy live grounding probe was not run.** It belongs with the next deploy.
- **The symmetry audit stands at 9 open flags**, all in the four unswept areas plus Hamilton's 211
  body, plus Halton's honest `phone-pending` for HARP. **Toronto now reads "(nothing to
  disposition)"** — the second area after Halton to clear.
- **`notes/w0p2_runbook_items.md`** holds 10 measured method findings awaiting ONE versioned edit.

---

## 7. Where a reviewer should be most sceptical

1. **The executor authored the correction, the gate scope, and the assertion set, and then graded
   its own work.** This has been flagged before in this project (S1). The tense bug in §4.10 is
   direct evidence the machine layer does not catch executor errors of this class.
2. **"Converged" is doing a lot of work.** The critic found ≤2 new shippable rows — but 508 records
   lack eligibility prose and four whole categories were never swept (§4.7). **Convergence on
   breadth is not completeness**, and the dossier says so; a reviewer should decide whether the bar
   as written is measuring what the plan intends.
3. **The narrow-gate scope was 15 matcher-selected scenarios.** Defensible — only two slices moved —
   but **no grounding canary rode this gate** (53–56, 60, 61 do not attach toronto/hamilton). If
   canaries are meant to ride *every* gate, this one did not, and the rule should say so explicitly.
4. **~29% retro cost is a real measurement of a BOUNDED run.** A sweep that had not hit the search
   ceiling might cost more. Do not plan four more areas on 29% without saying it is a floor.
5. **The deviation in §1** — shipping a correction pass separately from a row build — is a precedent,
   not a one-off, and should be ratified or rejected explicitly.
6. **The scope rulings in §5** were made by the executor from the schema. They gate whole clusters.
