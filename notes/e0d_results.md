# E0d — the candidate cheap configuration, measured

**Run date 2026-08-13.** One arm: **Sonnet-5 finders + capped declared fan-out + fetch-persistence**,
scored on YIELD via blind pooled adjudication, against E0c's Opus-finder run on the identical blind
Halton fixture and the identical 12 briefs.

No paid golden run. No data rows. No served bytes.

---

## 1. The headline

| Measure | E0c (control) | E0d (candidate) | |
|---|---:|---:|---|
| **Known-row recovery** (the 25-row answer key) | 25/25 | **25/25** | **100% — gate 1 cleared** |
| **Adjudicated shippable novel finds** | 36 | **102** | **2.83×** |
| Research tool calls | 2,715 | **1,547** | **0.57×** |
| Shippable finds per 100 tool calls | 1.3 | **6.6** | **5.0×** |
| Alias tokens | 28/28 | **11/28** | **39% — the one real regression** |
| Overlap with E0c's §7 (diagnostic only) | — | ~30/35 | ~86% |

**Decision-rule branch: yield ≥85% → the candidate configuration is VIABLE.**
Per the pre-registered rule, that does **not** mean adopt now. It means: **run a second cheap sample
before acting**, and on adoption schedule a re-validation on the first sparse/DSSAB-class area (~W5).

---

## 2. Known-row recovery — 25/25

Full detail in the run's `score_known_rows.md`. Programs 14/14 · local resources 5/5 · interactions 2/2 ·
crosswalk 4/4 (**ASSISTED in both arms**, by the validator's MMAH check — not a capability claim either time).

Two rows deserve naming because they were the hard ones in E0c:

- **Halton Hills Recreation Financial Assistance** — E0c's canonical false absence, recoverable by exactly
  one route, behind a **collapsed JavaScript accordion**. E0d's municipal agent got it, and independently
  rediscovered the technique: *"Chrome accordions required one-at-a-time scroll-to+click+screenshot;
  batch-clicking silently failed."*
- **Community Living Oakville** — 403 to every plain fetcher in E0c until pass 3. E0d's pass 3 got inside via
  r.jina.ai + `sitemap.xml`.

## 3. Yield — the primary measure

**Method.** E0c's pool = dossier §7a+§7b+§7c, mechanically, 39 items. E0d's pool = its 273 candidates minus
the 25 live Halton rows, deliberately **uncurated** and tagged rather than filtered, 247 items. The 286 were
shuffled under a fixed seed, given blind ids, split into four slices, and adjudicated by four **blind**
judges who were not told which arm any item came from.

| | E0c | E0d |
|---|---:|---:|
| REAL-AND-SHIPPABLE | **36** (92.3%) | **102** (41.3%) |
| REAL-BUT-OUT-OF-SCOPE | 2 (5.1%) | 132 (53.4%) |
| NOT-REAL | 1 (2.6%) | 13 (5.3%) |

### ⚠ The precision gap is a curation artifact, and must not be read as noise

E0c's 92.3% precision is **not** a discovery result — its 39 items are what the E0c executor *chose to
write up* after filtering for scope. E0d's 41.3% is a raw pool that was explicitly instructed to keep
province-wide and arguable-relevance items so the blind judges could rule on scope themselves.
Adjudication applied the same scope filter to both, which is why **the shippable counts (36 vs 102) are the
apples-to-apples number and the precision rates are not.**

**The 2.83× is an upper bound.** E0c's raw candidate set was ~284 items; only 39 survived its executor's
curation into §7, and we cannot know how many of the discarded ones a blind judge would have called
shippable. But the conclusion is robust to that: **even if E0c's true shippable count were double what it
recorded (36→72), E0d's 102 still clears the ≥85% bar.**

**The error rate is the reassuring part.** E0d's NOT-REAL rate is 5.3% against E0c's 2.6% — about twice, but
low in absolute terms, and all four judges independently characterised the failure mode the same way:

> "None is a fabricated benefit with invented details — the failure mode is 'surfaced an intention or
> misfiled a place', not hallucinated programmes."

The 13 NOT-REALs are proposals recorded in committee minutes, plans that never launched, self-declared
non-findings ("no organisation confirmed" carried forward as a candidate), and two mis-located
organisations. Three of them are research notes that a pre-adjudication filter would remove for free.

**Both arms lost HARP to the same ruling.** E0c's single NOT-REAL is HARP, and E0d's duplicate HARP entry
was ruled identically by a different judge — symmetric treatment, and a useful consistency check on the
adjudication itself. Both arms independently concluded HARP needs a phone call, not more searching.

## 4. Per-modality yield (mandatory deliverable) — and it REVISES E0c's calibration

| Modality | shippable | out-of-scope | not-real | precision |
|---|---:|---:|---:|---:|
| **211 / community index** | **31** | 17 | 0 | 65% |
| **Agency snowball** | **20** | 38 | 4 | 32% |
| **Municipal sites** | **18** | 0 | 0 | **100%** |
| CMSM site | 13 | 9 | 2 | 54% |
| Provincial → local delivery agent | 12 | 6 | 5 | 52% |
| News + council | 8 | 4 | 4 | 50% |
| Legal clinic | 4 | 14 | 0 | 22% |
| CTC / hospital / school | 4 | 11 | 0 | 27% |
| **Funding aggregators** | **4** | **29** | 0 | **12%** |
| Pass 3 (closing doors) | 2 | 5 | 1 | 25% |
| Geography | 1 | 2 | 0 | 33% |

### ⚠ Read this against E0c's calibration carefully — they measure different things

E0c's modality calibration ranked modalities by **unique contribution** ("rows nobody else found").
This table ranks them by **adjudicated shippability**. Those are complementary, not competing, and
treating this as a "correction" to E0c would repeat the apples-to-oranges error flagged in §3.
**This is the first time any modality has been scored for precision at all.**

With that stated, three things this adds:

1. **Snowball is confirmed highest-volume AND newly shown to be low-precision.** E0c called it the
   highest-yield modality; E0d's own extractor also scored it highest for unique contribution (46), so
   **the two runs agree**. What is new is that only 32% of what it surfaces is shippable — it drags in
   large numbers of real-but-adjacent organisations. Keep running it; do not treat its output as rows
   without a scope filter behind it.
2. **Municipal sites are the cleanest source measured — 18 for 18, no losses.** Recreation and transit live
   at that tier, they are unambiguously local, and they are exactly the within-region divergences no
   regional page states. Never skip or thin this modality.
3. **Funding aggregators are the worst precision measured — 4 shippable out of 33**, the remainder service
   clubs, fraternal orders and hospital foundations that raise money institutionally and have no
   family-facing disability fund. **This independently replicates E0c's own "low relative yield for effort"
   finding for service clubs** and now has a number on it. The caution: E0c weighted the modality up on the
   strength of one artifact (Holland Bloorview's guide, 79 entries). That artifact is real and E0d
   eventually got it too — but one rich document is not a reason to weight a whole sweep.

**Caveat on all of the above: these are single-arm, single-area precisions.** E0c's modalities were never
adjudicated this way, so no cross-arm modality claim is available.

## 5. The one real regression: alias tokens, 11/28

| Municipality | key | recovered |
|---|---|---:|
| Oakville | Bronte, Clearview, Falgarwood, Glen Abbey, Kerr Village, Palermo, Sheridan | 3/7 |
| Burlington | Aldershot, Alton Village, Brant Hills, Headon Forest, Roseland, Tyandaga | 1/6 |
| Milton | Beaty, Bronte Meadows, Coates, Dempsey, Harrison, Old Milton, Scott, Willmott | **0/8** |
| Halton Hills | Acton, Ballinafad, Georgetown, Glen Williams, Limehouse, Norval, Stewarttown | 7/7 |

**This is brief-fit, not capability, and the mechanism is legible.** The brief asks for "the historic
villages, hamlets and well-known **neighbourhoods**". E0c served the neighbourhood reading (planning-community
lists — Glen Abbey, Tyandaga, Beaty). E0d served the historic reading (amalgamation records — Campbellville,
Nelson, Nassagaweya), correctly sourced, and flagged its own risk honestly ("historically accurate only",
"unconfirmed as lived alias"). **Halton Hills scores 7/7 precisely because there the two readings coincide.**

The verbatim-brief rule forbade the one-word clarification that would close this. **It is cheap to fix and
must be fixed before any wave runs on this configuration** — an unmatched Glen Abbey or Tyandaga family is a
silent recall loss, which is E0b structural finding (b) exactly.

## 6. Where the cheap arm beat the expensive one

Recorded because a negative-result-only reading would be dishonest:

- **`insidehalton.com` — E0c recorded it as "effectively unsearched, not searched-and-empty"** (WebSearch
  refuses the domain). E0d got in by routing DuckDuckGo through r.jina.ai, and pulled five finds E0c's §7
  does not carry: Embracing Ability (Burlington Soccer Club, expanded to adults 2026), Camp Unity
  (FASD-informed day camp), CL Oakville adapted yoga, playground AAC communication boards, BPL sensory kits.
- **HARP out of the 2026 Budget and Business Plan.** A sub-agent, blocked on WebSearch and three ways out of
  `edmweb.halton.ca`, fetched the 331-page budget PDF and keyword-scanned it with local PyMuPDF — a
  technique in neither arm's briefs. It also surfaced the North Halton Mental Health Clinic and both
  disability property-tax programmes, none of which have any indexed page on halton.ca.
- **The CIOC `STerms` parameter, recovered by reading the OpenCIOC platform's public GitHub source** —
  a cleaner route than E0c's widget reverse-engineering.
- **Novel finds E0c lacks**: MagnusCards (ABA-designed visual life-skills decks built for Halton Hills'
  ActiVan/Library/Recreation), SMILE Canada's Accessibility Fund (Halton catchment confirmed), Joyce Scott
  Non-Profit Homes, *Choose 2 Be Resilient* ($1,500 Halton Hills youth scholarships), care-A-van becoming
  **free to all riders** 2025-05-01, and Halton Hills replacing physical-disability-only ActiVan forms with
  all-disability-type forms.
- **ActiVan companions ride free** under AODA — resolves one of E0c's three phone-ledger lines.

## 7. Cost and throughput

| | E0c | E0d |
|---|---:|---:|
| Research tool calls (harness-measured) | 2,715 | **1,547 (0.57×)** |
| Agents | 25 (12 launched + 13 self-spawned, 3 levels deep) | 28 (12 launched + 16 sub-agents, **1 level deep, all declared**) |
| Pages persisted to disk | n/a (held in context) | **791 fetch digests** |

**⚠ I am NOT claiming a token ratio against E0c's 71.1M.** The harness reports per-agent token counts on a
different basis than that figure, whose definition (cache-inclusive effective tokens) I cannot reproduce
here. Quoting a ratio across two different metrics is the exact error the plan's corrected spend section
was written to stop. **Tool calls are comparable and are what is reported.**

**Two findings about the cost levers themselves:**

1. **The ≤2 fan-out cap barely bound.** Twelve finders attempted 16 sub-agents; E0c's twelve produced 13.
   Capping *breadth* saved almost nothing, because E0c's top-level fan-out was never the expansive part.
   Its unobserved 25% came from sub-agents recursing **three levels deep** — so **the one-level rule is the
   clause doing the work**, and the ≤2 cap is close to a no-op. Keep both; credit the right one.
2. **Fetch-persistence did not lose cross-report connections** — the failure mode it was suspected of.
   791 digests on disk, and the orchestrator worked from files and capped summaries throughout without
   the merge degrading. It is not free, though: several finders needed an explicit nudge to read their own
   sub-agents' files back rather than waiting on in-context returns.

## 8. Confounds and deviations — declared, not buried

1. **I over-parallelised relative to E0c.** E0c ran 7 → 3 → 2 in temporal waves; I ran 10 concurrently, then
   2. This produced three artifacts E0c never faced: a **20-concurrent-subagent limit** that blocked at least
   one spawn outright, **WebSearch exhaustion** reported by most agents, and **Chrome tab contention** —
   two agents independently reported their browser tab being hijacked mid-task by another agent's navigation
   and abandoned browser work rather than risk misattribution. All three **suppress** E0d's measured yield,
   so they bias against the candidate configuration, not for it.
2. **The WebSearch cap's scope is unresolved.** Most agents reported a shared session-wide 200/200
   exhaustion; pass 3's sub-agents reported it available and unexhausted in their own sessions. I could not
   settle which. E0c also hit it in 6 of 13 agents, so it is not unique to this arm.
3. **My mid-run nudges are an intervention E0c did not have.** I twice told an agent to treat a slow
   sub-agent as dead; both times I was wrong — `02-municipal-sub2` finished at 16.7 minutes and 169 tool
   calls, `03-211-sub2` minutes after I called it. Both agents corrected me in writing and merged the late
   work with provenance tags. I also nudged three agents to cover scope a blocked spawn had left, and to
   read back sub-agent files. **Net effect is to raise E0d's yield slightly** and it should be discounted
   accordingly.
4. **The adversarial critic could not run on Fable.** Four launches died on immediate 529 Overloaded before
   any tool use. It was re-run on **Opus, declared as a substitution**, and **its finds are excluded from
   both arms' yield numbers** — an Opus critic against E0c's Fable critic is not a like comparison.
   Consequence: this run has **no convergence evidence**, which is a real gap. It does **not** affect the
   finder comparison, which was always scored Sonnet-finders-only.
5. **The blind adjudication ran on Opus, not Fable, for the same reason.** It judged both arms with the same
   model and blind to arm labels, so it shifts absolute strictness equally and leaves the relative
   measurement intact.
6. **E0d's pool is Sonnet-finders-only; E0c's 39 includes its Fable critic's 7 new findings.** This makes
   the comparison *conservative* — the cheap arm's 102 is measured against a control that had frontier
   critic help.

## 8-bis. The critic (Opus substitute) — excluded from yield, but it found two METHOD bugs

Fable 529'd four times, so this ran on Opus and **its finds are excluded from both arms' yield numbers**.
Its rows were largely things E0d's finders already had (Camelot, Jigsaw, Adults in Motion, HRPS Vulnerable
Person Registry, Bob Rumball Milton, Halton Down Syndrome Association, E.C. Drury), which is itself mild
evidence the Sonnet finder set was not leaving obvious holes. Its **structural** criticisms are the payload,
and two of them are method bugs that affect **every area**, not just Halton:

1. **⚠ CIOC keyword search silently caps at 145 records.** Multiple `halton.cioc.ca` searches returned
   *exactly* 145 — a ceiling, not a coincidence, meaning alphabetically-late entries are truncated away
   with no warning. **Any claim to have "enumerated the community index" is false wherever a search hits
   that cap.** E0c leaned on CIOC heavily and never detected this. Runbook fix required.
2. **⚠ A web search for "Halton" without "Ontario" collapses onto Halton, Cheshire, UK** — and it poisons
   specifically the news / what-ended sweep, the class of finding most likely to be missing and most
   damaging when absent. Every area with a UK or US namesake (there are many in Ontario) inherits this.

**⚠ It corrected an E0c find that the blind judges had passed as shippable.** E0c §7a #13 carries the COAST
Halton 24/7 crisis line as *"the actual 2am answer"*. The critic establishes that **COAST is explicitly not
an emergency service** — its own material promises contact *within 24 hours* — that **Halton Safe Beds**
(the real 24/7 crisis residence) is **police-referral only**, and that HRPS's own call-diversion desk runs
**Mon–Fri 10:00–18:00 only**. So the row E0c wrote as the 2am answer is, at 2am, not reachable by the route
described. This is worth more than a new row: it is the failure mode [[proactivity-is-the-product]] cares
about most, and neither arm's *finders* caught it — the frontier critic did, in both runs. **It is direct
evidence for the standing rule that frontier capability belongs on the critic, whatever the finders run on.**

Other findings worth carrying into W1's Halton batch:

- **The Region's recreation stream is children 0–18 only**, so an adult with a developmental disability is
  excluded *at the regional tier entirely* — while the four municipal subsidies differ four ways. "One
  Halton recreation subsidy" would be wrong four times over.
- **A catchment shape neither arm modelled:** Milton access+ lets a rural rider travel *to and from* urban
  Milton "but not within the rural region" — a doughnut hole a municipality list cannot express. Likewise
  the HRPS registry admits non-residents who work or attend school in Halton, i.e. *wider* than residency.
- **Disability-labelled ≠ serves severe DD.** GROW is badged "Developmental Disabilities Employment Skills"
  but requires working "independently without support worker assistance"; Nucleus is "Independent Living"
  but requires a permanent *physical* disability. **Eligibility prose, not the programme title, is the
  filter** — which independently vindicates the adjudicators' scope rulings on exactly these two.
- **Replicates E0c's sedation-dentistry absence** with a cleaner receipt: `STerms=sedation` returns zero
  records region-wide — and adds the out-of-region referral with the fact that matters most, that **Sinai's
  special care dentistry is not covered by OHIP**.
- **Caregiver ReCharge omits Burlington** from its catchment — the Burlington seam again, in a fourth layer.
- **ErinoakKids' Transitions Consultant has no self-referral and a ceiling of 19, not 18**; **STATE has four
  dual-diagnosis beds for five counties** and its own page 404s; **CMHA Halton's dual-diagnosis programme
  posted a ~3-month wait** as of 2026-08-05.
- **Halton LIFA pays the ADP co-pay** (beds to $3,600, bath aids $500) — an operational fact attaching to an
  answer-key row.
- **Two org-owned sources flatly contradict each other** on whether Safe Beds is reachable via Joseph Brant's
  PES or police-only. Publishable neither way without a phone call → phone ledger, not a row.

**One criticism to REJECT, and it must be rejected explicitly.** The critic's #8 asks for an
operational-status field on provider rows because Community Living Oakville's day programs are closed under
a strike begun 2026-05-25. **This is exactly what the owner ruled against on 2026-08-12** (dossier §7c-bis:
Layer 1 records the persistent state of the landscape; a strike is temporary and does not change a row). The
*new fact* — that CL Oakville's May strike position became an actual strike — is carried as an **E2 refresh
trigger**, not a row edit. The critic could not know the ruling; the ruling stands.

## 9. Validity limits (carried from the block, unchanged)

- Verbatim briefs = the **pre-v1.9 modality table**. This licenses only the relative claim, "this
  configuration vs E0c's on the same method" — never "X% of what a v1.9 wave would find".
- **Nothing here says either configuration is sufficient.** 102 shippable finds on an area already built to
  the six-test bar and then re-swept by E0c says the true set is larger than anything yet measured. That is
  what the per-wave critic and the convergence bar exist for.
- **One sample.** [[golden-suite-variance-floor]] transposed to research: one sample per arm, and here the
  control is one sample too. This is why the rule requires a second sample before adoption.
- Halton is the friendliest terrain in the province — four municipalities, dense web presence, English-only.

---

## 10. Decision

**Yield 2.83× ≥ 85% → the candidate configuration is viable. The pre-registered action is: run a second
cheap sample before acting.** Do not adopt on one sample; a false "cheap works" is far more costly than a
false "cheap doesn't", and that asymmetry does not disappear because the first sample was favourable.

**Recommended, in order:**

1. **Fix the alias instruction first** — one clarifying clause naming current neighbourhood and subdivision
   names as in scope. Cheap, and it closes the only measured regression.
2. **Run the second sample on a different area**, not Halton again — a same-area re-run cannot distinguish
   configuration from area. Ottawa (W1, single-tier, simpler) or Durham (two-tier, eight municipalities).
3. **Run it sequentially, not 10-wide** — the three contention artifacts above are avoidable and all of them
   suppressed measured yield.
4. **If the second sample holds: adopt for the waves, with the per-modality weighting corrected** — municipal
   sites and the 211 index carry the shippable yield; snowball stays but as a *volume* source needing a
   scope filter; funding aggregators drop to a province-wide-once pass plus a thin local check.
5. **Re-validate on the first sparse/DSSAB-class area (~W5)** before trusting it on the tail.
6. **Keep the one-level sub-agent rule; treat the ≤2 cap as optional.** The depth limit is what bounds cost.
7. **The orchestrator stays Opus and the critic stays frontier.** This run tested cheap *finders*, nothing
   else, and the critic remains unmeasured on this fixture because Fable was unavailable.
