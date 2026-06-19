# Planning Network teardown — decision register

**Status:** **RESOLVED 2026-06-18** — all 29 decisions ruled by the owner; resolutions + sequencing in the
new section directly below. Companion to [`planning_network_teardown.md`](planning_network_teardown.md). The
sections A–F below are the original **menu** (kept intact for traceability of source + rationale); the
**Resolutions & sequencing** section is the authoritative record of what was decided and where it goes.

**Legend (my recommendation, owner overrides):** ⭐ recommend YES · 🔸 recommend yes, lower confidence ·
❓ flagged-uncertain, worth a ruling · ⏸ recommend defer/park · ✅ already owner-decided (listed for
completeness/traceability).

---

## Resolutions & sequencing (owner rulings, 2026-06-18)

**Buckets:** **P2** = worked into the in-flight action-source plan *now*, Phase 2 (Layer 1 data) · **P3** =
in-flight plan Phase 3 (answer design — runs *after* the data) · **FUT** = future / roadmap (beyond this
chain) · **POS** = positioning pass · **STR** = strategy / early standalone. Rationale (owner): data- and
Layer-1-understanding-centric decisions come in now because the in-flight plan *is* about improving Layer 1;
answer-design improvements are downstream of better data, and **Phase 3 of the in-flight plan is answer
design** — so the AD decisions are folded there.

| # | Resolution | Nuance to preserve | Bucket |
|---|---|---|---|
| **D1** | YES — generate steps from requirements + apply-flow + LLM (option **a**) | Mostly grounded (requirements/apply data are real); only step *ordering* is LLM. **D26 lowered the bar:** the Compass "steps" are a *yes/no progress-checklist wizard*, not rich prose — so the target is a **personalized progress checklist**, cheaper than first framed. Validate our Layer 1 RDSP dependency graph against their 12-step sequence. Still roadmap-sized. | **FUT** |
| **D2** | YES — **structured** eligible/excluded spend catalog | Flexible funds (Passport, SSAH, Enhanced Respite, FMHC). Close the empty-SSAH gap. Representation decided at the P2 schema gate (M2.2). | **P2** |
| **D3** | YES — be the triage layer to free human help | Depends on D-data-2 (navigator orgs, P2). | **P3** |
| **D4** | YES — but as a **guardrail**, not info-gating | **Antonio is an education tool: answer an explicit ask regardless of applicability** (the guardianship/POA asker may be asking for a friend, to learn, or on a longer timescale — never deflect). "Guide elsewhere/not now" applies only to: (a) gentle *relevance/timing* framing, no judgment ("the DTC won't help with X **right now**" — not "the DTC isn't the right move"); (b) factual eligibility from *user-stated* facts ("based on the income you shared, you wouldn't be eligible for this one"); (c) genuine crisis-routing — **needs-validation** (uncertain the model navigates the nuance reliably). | **P3** |
| **D5** | YES — "Impact on Other Benefits" module | Data exists (`program_interactions`, `means_test_rules`). | **P3** |
| **D6** | YES — effects-not-diagnosis reframe | | **P3** |
| **D7** | YES — proactive appeal/objection-window | Data dep: D-data-6 (P2). | **P3** |
| **D8** | YES — retroactive/carry-forward window | Data dep: D-data-6 (P2). | **P3** |
| **D9** | YES — eligible-vs-excluded contrast | Pairs with D2 (P2 data). | **P3** |
| **D10** | YES — wait/processing-time honesty | Structural-yes (`acquisition_model` → "waitlisted, expect a long wait"); precise-number-**no**, flag honestly where absent, never fabricate. CRA publishes *targeted processing times* (updated monthly) → a **research-pass deliverable** for the top 5–10 programs; **the CRA/DTC URL is one example — find the equivalent source per program**. **Readability/runbook: SPIKE DONE (2026-06-18).** CRA page is WebFetch-403 + interactive, but the **Chrome-MCP interactive path works end-to-end** — captured live: *T2201 → "up to 8 weeks"; "Last updated 2026-06-12, updated monthly."* Confirmed recipe (dropdown-1 `+ Benefits…` → dropdown-2 `Form T2201…` → click visible "Show targeted processing time" → read Result) is in the Phase 2 kickoff. Per-program caveat: CRA's tool covers DTC but not CDB/RDSP/provincial — each top-5–10 needs its own source hunt; several will have none (flag, don't fabricate) ([[chrome-mcp-for-canada-ca]]; runbook §8 Refresh, roadmap F3). Sharper regional waits later = roadmap **F5**. | **P2** (data) + **P3** (surfacing) |
| **D11** | YES — plain-language jargon glosses | "Government grants/bonds become fully the beneficiary's after 10 years in the plan → open early, avoid early withdrawals, keep every dollar" (positive/timing, not clawback-threat). | **P3** |
| **D12** | YES — grounded ranges in-answer now; precise personalized **deferred to F19** | **Merge into the AD v1.1 Value Preview** (firm floor + conditional ceiling, tier-by-certainty). Narrow the band as user facts are learned; never compute a phased/means-tested number in-answer (banned-arithmetic). | **P2** (range-data readiness) + **P3/AD v1.1** (surfacing) |
| **D13** | YES — "challenges you may encounter" | Conditioned on the user's situation (vs Compass boilerplate). May need a "common challenges" knowledge field — flag for P2 sizing. | **P3** (+ poss. P2 data) |
| **D14** | **SKIP** | F-Words framing — sector branding, low stakes. | — |
| **D15** | YES — surface ODSP Determination Package | Data already present. | **P3** |
| **D16** | **SKIP** | Peer-example vignettes — sourcing/authenticity risk. | — |
| **D17** | YES — "what you do / what they do" two-list | For services. | **P3** |
| **D18** | YES to gov source · **NO** last-verified date in-answer | Keep `last_verified_date` internal (drives quarterly freshness; not shown to user). | **P3** |
| **D19** | YES — own the action-guide slot via *service-holds-the-list* + a **"Generate Action Guide" affordance** | Resolves the to-do-list tension: we hold the ordered plan in the background, surface the one-next-thing + the full guide *on request* — available & visibly managed, not imposed. Both positioning *and* a UI affordance. | **FUT** (UI) + **POS** |
| **D20** | CONFIRM — light **inline linked source**; date internal-only | Hyperlinked program/source title (Christine A. "knew why I was clicking"), not a date stamp / footnote wall. (Settled jointly with D18.) | **P3** |
| **D21** | CONFIRM — caregiver/disability framing = **communicated table-stakes, not the differentiator** | Differentiate on **speed · care/quality · ease of use · unmatched comprehensiveness + depth + reasoning**. | **POS** |
| **D22** | CONFIRM — simplify to **"free help exists, and you can get it here"** | Drop "don't pay a cut" (assumes the user knows DTC mills; faintly negative). Surface only when the need arises. | **POS** |
| **D23** | YES — F19 two-tier estimator + **clawback-penalty** | Reegan "killer feature" = year-by-year *what you forfeit if you withdraw early* ("$3 clawed back per $1"). | **FUT (F19)** |
| **D24** | CONFIRM — **ask-age discovery rule**, not a child/adult UI gate | Age is the highest-leverage ask-early fact (gates ODSP 18+, ACSD/SSAH <18, DSO 18+, transition cliff). Add age alongside income in the "core upfront questions." Moves out of UI, into answer design. | **P3** |
| **D25** | DEFER but logged — guided next-step tiles | Added evidence for a future guided-next-step affordance. | **FUT (logged)** |
| **D-data-1** | YES — Independent Facilitation (via OIFN) | Program-row vs routing decided in P2. | **P2** |
| **D-data-2** | YES — free-help navigator orgs (verify ON catchment) | | **P2** |
| **D-data-3** | YES — action-source URLs per program (`action_url`) | Already core P2. | **P2** |
| **D-data-4** | YES — re-verify our URLs on legacy hosts | | **P2** |
| **D-data-5** | YES — LHIN → Ontario Health atHome naming check | | **P2** |
| **D-data-6** | YES — audit/fill appeal + retroactive windows | Backs D7/D8. | **P2** |
| **D-data-7** | YES — Determination-Package coverage spot-check | Backs D15. | **P2** |
| **D26** | YES — hands-on Compass teardown, **do early** | Standalone near-term research (parallel to P2); informs later decisions. | **STR (early)** |
| **D27** | FLAG strategic — log as a distribution channel | Home: [`roadmap.md`](roadmap.md) idea-bank, tied to the professional-facing direction ([[antonio-wedge-and-longterm-roadmap]]). | **FUT (idea-bank)** |
| **D28** | NO to "par via per-annotation" — refined: **par is the floor; win by reasoning more accurately over the data** | A guiding principle for P3 answer design, not a task. | principle → **P3** |
| **D29** | DEFER but logged — revisit shareable-link bet | Revisit post-beta with real awareness/discovery signal. | **FUT (logged)** |

**Sequencing summary**
- **Into the in-flight plan NOW — Phase 2 (Layer 1 data):** D2, D10 (processing-time research pass), D12
  (range-data readiness), D-data-1…7. *(Already folded into the Phase 2 kickoff —
  [`next_session_phase2_layer1_audit.md`](next_session_phase2_layer1_audit.md).)*
- **In-flight plan — Phase 3 (answer design), candidates to fold into its kickoff (written at end of P2):**
  D3, D4, D5, D6, D7, D8, D9, D10 (surfacing), D11, D12 (Value Preview), D13, D15, D17, D18, D20, D24;
  guided by the D28 principle.
- **Future / roadmap:** D1 (step-walkthrough capability), D19 (action-guide affordance/UI), D23 (F19),
  D25, D27, D29.
- **Positioning pass:** D19 (positioning facet), D21, D22. ✅ **applied** to [`positioning.md`](positioning.md) §12 (2026-06-18).
- **Strategy / early standalone:** D26 (do early, parallel to P2). ✅ **done** — hands-on Compass teardown
  in [`planning_network_teardown.md`](planning_network_teardown.md) §A3.1 (2026-06-18).
- **Closed-no:** D14, D16.

---

## A. Capability / product (the big ones — what Antonio can *do*)

**D1. Step-by-step application walkthrough fidelity.** *(Source: Compass headline; owner Q.)* The Compass
guides granularly through a specific application ("ensure family present → collect info → enter personal
info → submit"). Today we carry **what you need** (rich requirement→evidence joins, incl. the ODSP
Disability Determination Package) and **where to apply** (`apply_url`), plus *inconsistent* procedural prose
(Passport has post-allocation steps in `notes`; ODSP has none). We do **not** carry ordered granular steps as
structured data (`application_lifecycle` is a renewal-cadence enum, not steps).
**Decision:** Should Antonio be able to walk a user step-by-step through a named application (e.g. "guide me
through ODSP")? If yes, *how* — (a) generate from requirements + apply flow + LLM general knowledge
(fast, but the step sequence is ungrounded), (b) add a structured **application-steps** representation to
Layer 1 (grounded, verifiable, but a real data-modeling + freshness effort), or (c) hybrid — structured for
the top-N highest-traffic programs, generated-with-caveat elsewhere.
*Rec: 🔸 YES to the capability; (c) hybrid — structured steps for the ~5-8 highest-traffic applications
(DTC, ODSP, DSO/Passport, CDB, RDSP), generated-with-caveat for the long tail. Big enough to be its own
roadmap item; flag for sizing.*

**D2. Post-allocation utilization — eligible/excluded spend catalog.** *(Source: A0#5, A5.)* The "I have
Passport/SSAH dollars, now what can I spend on?" job. Today: broad categories in prose for Passport; SSAH
`notes` empty; no granular eligible-vs-excluded structured catalog.
**Decision:** Do we model where flexible funds (Passport, SSAH, Enhanced Respite, FMHC) can/cannot be spent —
as a structured catalog, as enriched prose, or not at all (leave to the gov source)?
*Rec: 🔸 YES as enriched, dated prose first (cheap; close the empty-SSAH gap), structured catalog only if the
utilization job proves high-frequency in usage logs. Borrow the SSAH F-Words framing (D14).*

**D3. Be the triage layer for free-help navigators.** *(Source: Free-DTC-Support page.)* That page lists
free 1:1 DTC/benefits navigators but punts the triage (no Ontario filter, no per-org wait/language/catchment).
**Decision:** Should Antonio actively triage + route users to the right free human helper (filtered to
Ontario-≤65, annotated) when the situation calls for human help — i.e. own the triage that page lacks?
*Rec: ⭐ YES — directly maps to the help-maturity ladder (F15) and is a concrete differentiator. Depends on
the navigator-org data (✅ D-data-2). Scope the routing logic as an answer-design item.*

**D4. Honest disqualifier — tell users when a path is NOT right / not now.** *(Source: Independent
Facilitation crisis caveat.)* "If you're in crisis, this is not the time to start facilitation."
**Decision:** Should Antonio proactively tell a caregiver when a program/path is *not* appropriate for their
moment (wrong life-stage, in-crisis, better option first) — not just what they qualify for?
*Rec: ⭐ YES — fits don't-over-apply + reliability-over-polish + builds Trust. Answer-design rule + golden
scenario. (Pairs with the existing precision/proactivity reconciliation.)*

---

## B. Answer-design patterns to borrow *(each → a candidate rule + golden scenario in `answer_design.md`)*

**D5. "Impact on Other Benefits" module.** *(Source: CDB page — the single most borrow-worthy pattern.)*
Proactively answer "will claiming this hurt what I already get?" before asked (Ontario = no-clawback on CDB;
CDB doesn't reduce CCB/CWB/GST).
**Decision:** Make a clawback/interaction "impact on other benefits" block a *standard component* of any
benefit answer where an interaction exists?
*Rec: ⭐ YES — the bidirectional value prop made concrete; data exists (`program_interactions`,
`means_test_rules`). High priority.*

**D6. "Effects, not diagnosis" reframe.** *(Source: DTC how-to-apply.)* Caregivers self-disqualify on
diagnosis severity; eligibility is about functional effects on daily living.
**Decision:** Bake the effects-not-diagnosis reframe into DTC/ODSP eligibility answers when a user doubts they
qualify?
*Rec: ⭐ YES — cheap, high-impact, fixes a real Discovery blocker.*

**D7. Proactive appeal-window mention on denial.** *(Source: DTC page — "90 days to object.")*
**Decision:** When a program can be denied + appealed, proactively surface the appeal/objection window (don't
wait for the user to ask)?
*Rec: ⭐ YES — most users don't know a denial isn't final. Needs the appeal-window data per program (Layer 1
check — likely partial today).*

**D8. Surface the retroactive/carry-forward window.** *(Source: DTC up-to-10-yrs; RDSP carry-forward.)* A
major unclaimed-money motivator the explainers bury.
**Decision:** Proactively surface retroactive-claim / carry-forward windows where they exist (DTC, RDSP,
ACSD, etc.)?
*Rec: ⭐ YES — pure upside, motivating, ties to the benefit-gap thesis. Verify the windows per program.*

**D9. Eligible-vs-excluded expense contrast.** *(Source: SSAH page.)* "Will this expense be reimbursed?" —
show what's in and what's out.
**Decision:** Adopt the eligible-vs-excluded contrast as a standard shape for utilization/reimbursement
answers? *(Depends on D2 data.)*
*Rec: 🔸 YES (paired with D2).*

**D10. Honest numbered timeline / wait-time clarity.** *(Source: DSO — "two 3-hr meetings, two references,
months.")* Already a queued F7 item; the teardown gives a voice to copy.
**Decision:** Confirm wait-time/timeline honesty as a standard element for waitlisted/allocated programs, and
adopt the DSO expectation-setting voice?
*Rec: ⭐ YES — already in flight (F7); this reinforces + supplies exemplar phrasing. Needs `acquisition_model`
+ wait data (largely present).*

**D11. "Doesn't belong to you yet" clawback gloss.** *(Source: After-Opening-RDSP.)* Clearer than "clawback"
for the RDSP 10-year rule.
**Decision:** Adopt plain-language glosses like this for jargon-heavy rules (clawback, attribution, etc.)?
*Rec: ⭐ YES — fits plain-words-first; low risk.*

**D12. Inline max-dollar amount per benefit.** *(Source: Compass — shows program max next to each.)* Concrete
+ motivating; the Compass does this and we should at least match.
**Decision:** Show the program's dollar value (range/max, monthly where apt) inline on each surfaced benefit?
*Rec: ⭐ YES — data exists (`typical_annual_value_low/high`); aligns with the AD v1.1 Value Preview. Must
respect the banned-arithmetic discipline (ranges, not summed totals).*

**D13. "Challenges you may encounter" per program.** *(Source: Compass.)* Candid heads-up (fees, waits,
likely denial points).
**Decision:** Add a per-program "what to watch out for / common snags" element, conditioned on the user's
situation (vs the Compass's static boilerplate)?
*Rec: 🔸 YES — high trust value; needs a new "common challenges" knowledge field or careful LLM grounding.
Flag for data sizing.*

**D14. SSAH "F-Words" utilization framing.** *(Source: SSAH page — Function/Family/Friends/Fun/Fitness/
Future.)* A memorable lens for "what can this money do?"
**Decision:** Borrow the F-Words (or a similar bucket) as a framing device for flexible-fund utilization
answers?
*Rec: ❓ MARGINAL — memorable but it's PLAN/sector branding; consider whether to adopt, adapt, or skip. Low
stakes.*

**D15. Surface the ODSP Disability Determination Package proactively.** *(Source: ODSP page omits it; we
carry it.)* The real medical-eligibility bottleneck.
**Decision:** When ODSP is in play, proactively name the Disability Determination Package (Health Status
Report + ADL + Self-Report) as the gating medical step?
*Rec: ⭐ YES — we already hold the data; it's a concrete "we know the thing the famous guide forgot" win.*

**D16. Peer/advocate examples.** *(Source: Compass.)* Short real-person vignettes showing how someone
navigated a program.
**Decision:** Use anonymized peer/example vignettes in answers (e.g. a worked "how the Singh family did the
RDSP")?
*Rec: ❓ FLAG — powerful for trust but raises sourcing/authenticity + tone risk (must be real or clearly
illustrative). Decide whether to pursue; if yes, where the vignettes come from.*

**D17. Symmetric "what you do / what they do" two-list.** *(Source: Independent Facilitation page.)* Sets
expectations both ways for a service.
**Decision:** Adopt this two-column expectation-setter when surfacing a *service* (vs a cash benefit)?
*Rec: 🔸 YES — clean, low risk; useful for services (facilitation, APSW, home care).*

**D18. Cite the gov source precisely where the trusted explainer doesn't.** *(Source: Henson page asserts
ODSP rules uncited.)*
**Decision:** Treat "load-bearing rule → cite the authoritative gov source + last-verified date" as a hard
answer rule (esp. for legal/financial claims)?
*Rec: ⭐ YES — core to reliability-over-polish + the freshness commitment; reinforces existing cite-lightly
principle but makes it mandatory for high-stakes claims.*

---

## C. Positioning *(→ `positioning.md`; §12 pointer already added)*

**D19. Own the literal "action guide" slot.** *(Source: A0#2.)* Their "Action Guides" are reflective essays;
the ordered, current, do-this-next artifact doesn't exist.
**Decision:** Make "the action guide that's actually ordered, current, and personal" a core positioning
pillar / tagline candidate?
*Rec: ⭐ YES — strongest single positioning takeaway. (Captured in positioning §12; confirm as a pillar.)*

**D20. Be the live + dated + cited source.** *(Source: A0#4 — LHIN still listed, uncited dollars.)*
**Decision:** Make demonstrable freshness (dated/cited, vs competitors' staleness) an explicit, *surfaced*
trust pillar — i.e. show last-verified dates to users, not just hold them internally?
*Rec: ⭐ YES on positioning; 🔸 on surfacing dates in-answer (calibrate so it builds trust without clutter —
ties to the cite-lightly tension).*

**D21. Do NOT position on "disability benefits" or "for caregivers."** *(Source: A3 — Compass owns both.)*
**Decision:** Accept that caregiver/disability framing is table-stakes (not differentiation), and position
instead on reasoning + local depth + don't-over-apply + continuity?
*Rec: ⭐ YES — important guardrail against a weak claim. (In positioning §12.)*

**D22. "Free help exists — you don't pay a cut" trust message.** *(Source: Free-DTC-Support.)*
**Decision:** Adopt this as a trust/messaging building block?
*Rec: 🔸 YES — pairs with D3; good trust copy. Low stakes.*

---

## D. UI affordances *(→ roadmap F18 / F19)*

**D23. F19 estimator = two-tier calculator + clawback-penalty.** *(Source: RDSP Calculator page.)* Tier-1
fast lifetime estimate; tier-2 year-by-year with an **early-withdrawal clawback penalty** calc (the Reegan
killer feature). Lead with the input model as an honest-expectations preamble.
**Decision:** Adopt the two-tier + clawback-penalty shape as the F19 spec, and prioritize the clawback-
penalty answer ("if I withdraw $X in year N, what do I lose?")?
*Rec: ⭐ YES — concrete F19 spec; the clawback-penalty is the differentiated, high-trust feature.*

**D24. Segment-first (Children vs Adults / life-phase) entry.** *(Source: Funding & Support guide + Compass
four-mode menu.)* A low-cognitive-load router matching the newly-diagnosed-orientation query shape.
**Decision:** Offer a "start here by life-phase / child-vs-adult" entry affordance for low-context users?
*Rec: 🔸 YES — fits the dominant live query shape; front-end question, log to F18.*

**D25. Guided next-step tiles / "where to from here?"** *(Source: prior Gemini affordance + Compass step
guides; reinforced here.)* Already an open answer-design question; the teardown adds weight.
**Decision:** Pursue guided next-step affordances (tappable tiles) as a discovery + progressive-disclosure
mechanism?
*Rec: ⏸ DEFER — already logged as a front-end open question; revisit when building the surface.*

---

## E. Data / Layer 1 *(mostly → Phase 2; verify-to-source, never import)*

**D-data-1. Independent Facilitation.** *(✅ owner-decided IN — source via OIFN.)* Decide in Phase 2:
program-row vs routing knowledge. *Rec: routing knowledge + a thin service representation; confirm in P2.*

**D-data-2. Free-help navigator orgs (Ontario).** *(✅ owner-decided IN.)* Plan Institute, Inclusion Canada,
benefitspathway.ca, Prosper Canada as candidate `local_resources` — verify Ontario catchment first.

**D-data-3. Action-source URLs per program.** *(✅ in Phase 2 plan.)* The §B1 lead-list (T2201, CDB apply +
estimator, SSAH Form 006-1915E, DSO finder, Passport eClaim, etc.) → new `action_url` column, store-only.

**D-data-4. Re-verify our URLs on legacy hosts.** *(Source: B1.)* `children.gov.on.ca`, `mcss.gov.on.ca`,
`health.gov.on.ca`, `officelocator.mcss.gov.on.ca`, `hub.partnersforplanning.ca` are legacy/redirecting.
**Decision:** Add a Phase 2 sub-pass to re-verify any of OUR rows pointing at these hosts?
*Rec: ⭐ YES — cheap freshness win; fold into Phase 2 M2.3.*

**D-data-5. LHIN → Ontario Health atHome naming check.** *(Source: B1.)* Confirm our rows use current naming.
*Rec: ⭐ YES — fold into Phase 2 (we already model OH atHome; just confirm no stale "LHIN").*

**D-data-6. Appeal-window + retroactive-window coverage.** *(Source: D7, D8.)* Do we carry per-program
appeal windows and retroactive/carry-forward windows as structured fields?
**Decision:** Audit + fill these fields (they back D7/D8) in Phase 2?
*Rec: 🔸 YES — likely partial today; needed to ground the proactive surfacing rules. Flag for Phase 2 scope
add.*

**D-data-7. Disability Determination Package coverage beyond ODSP.** *(Source: D15.)* Confirm we carry the
gating medical artifact for each program that needs one. *Rec: ⭐ likely already done (model-programs-full-
depth); spot-check in Phase 2.*

---

## F. Competitive / strategy / distribution

**D26. Deeper hands-on teardown of the Disability Benefits Compass.** *(Source: A3 — it's the real
precursor.)* This teardown studied it from the outside; a hands-on walkthrough (actually completing a Compass
flow) would sharpen the differentiation.
**Decision:** Commission a hands-on Compass walkthrough (Chrome MCP / manual) as a focused follow-up?
*Rec: 🔸 YES — worth it given it's the entrenched incumbent; small scoped task. Flag.*

**D27. Frontline-worker co-pilot distribution channel.** *(Source: A3 — Prosper trained 4,419 staff / 911
orgs.)* They solved "awareness precedes navigation" by embedding in trusted intermediaries, not the tool
alone — and essentially conceded the tool alone doesn't drive awareness.
**Decision:** Should Antonio pursue a professional/frontline-worker distribution channel (case workers,
settlement workers, school staff, clinics) alongside the shareable-link consumer bet?
*Rec: ❓ FLAG / STRATEGIC — significant GTM decision beyond V1; the professional-facing direction is already
in the roadmap idea-bank. Worth an explicit ruling on whether to elevate it. Note it pairs with the
professional persona (Chris C., Sophie P.) we already see.*

**D28. Match the Compass on the basics, win on the deltas.** *(Source: A3/A4 — net.)* Don't re-fight
enumeration; ensure we *at least* match inline max-dollar + official-link-per-benefit + plain language, and
invest the edge in reasoning + local depth + continuity + don't-over-apply.
**Decision:** Adopt "par on enumeration basics, differentiate on reasoning/local/continuity" as the explicit
competitive stance?
*Rec: ⭐ YES — the strategic synthesis; orients which of the above to prioritize.*

**D29. Distribution: shareable-link vs intermediary — is the bet still right?** *(Source: A3.)* The Compass's
agency-training success is a data point that the tool-alone consumer bet may under-drive awareness.
**Decision:** Revisit/affirm the shareable-hosted-link distribution bet ([[shareability-as-design-driver]]) in
light of the Compass evidence?
*Rec: ⏸ DEFER but LOG — keep the current bet for V1; revisit post-beta with real awareness/discovery signal.*

---

## How to use this register

Suggested routing once the owner rules on each:
- **Answer-design (D4–D18):** accepted ones → rules + golden scenarios in [`answer_design.md`](answer_design.md)
  (most are answer-behavior, several gated on the frozen prompt → golden re-validation later).
- **Positioning (D19–D22):** → [`positioning.md`](positioning.md) (pillars/messaging).
- **Capability + UI (D1–D3, D23–D25):** → [`roadmap.md`](roadmap.md) (size D1 + D2 + D23 as roadmap items).
- **Data (D-data-1…7):** → Phase 2 scope ([`next_session_phase2_layer1_audit.md`](next_session_phase2_layer1_audit.md)).
- **Strategy (D26–D29):** → owner-level GTM/strategy calls; D27/D29 may belong in the roadmap idea-bank.
