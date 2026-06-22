# Phase 2.5b — Federal deep-dive block (DTC / CDB / RDSP + federal census-found)

**Status:** in progress, 2026-06-22. Running `layer1-program-deepdive` over the federal Tier-1 keystone
programs via Chrome-MCP (canada.ca) in an owner-in-the-loop block. **Store-only findings collected here and
applied as ONE batch at the end** (regen-once, avoid the mid-stream regen trap — [[data-integrity-guard]]).
**Served findings → exact-content queue appended to `phase2.5_validation_findings.md`** (golden-gated, Phase 3).

Gate discipline: [[store-only-vs-served-gate]] · [[gated-opus-run-approval]]. No golden run in 2.5b.

---

## 1. DTC (`prog_dtc`) — DONE

### Sources read (all Chrome-MCP, canada.ca; verified 2026-06-22)
- DTC landing + **5 sub-pages**: What-is / Who-is-eligible (`eligible-dtc.html`) / How-to-apply
  (`how-apply-dtc.html`) / CRA's-decision (`cra-decision-dtc.html`) / Claiming (`claiming-dtc.html`).
- **Income Tax Folio S1-F1-C2, Disability Tax Credit** (governing interpretive doc; effective 2024-02-08) —
  read end to end. Real path: `.../folio-1-health-medical/income-tax-folio-s1-f1-c2-disability-tax-credit.html`
  (note: `folio-1-health-medical`, NOT `-expenses`; the `-expenses` slug 404s — fix any stale ref).
- Eligibility-criteria detail renders as JS accordions (`get_page_text` can't read them) → the **Folio is the
  text source of record** for every statutory definition.

### Verdict: our DTC data is STRONG (near gold-standard). Diff is precision + a few real gaps.

### Diff vs source
**CONFIRMED correct (keep):** functional eligibility model; "markedly restricted" = ≥90% of the time;
"prolonged" = ≥12 continuous months; certifier matrix (in `et_t2201_part_b`); 90-day Notice of Objection
(`appeal_window`); 10-yr retroactive (`retroactive_window`); transfer-to-supporting-family + relative list
(`int_dtc_unused_credit_transferable`); under-18 supplement + the $10,138/$5,914 figures
(`int_dtc_drives_under_18_supplement`); gateway cascade (`int_dtc_unlocks_federal_cascade`); tax-filing
prerequisite; HATC linkage; permanent-vs-temporary approval (notes); supplement reduced by child-care/
attendant-care claims (already noted).

**WRONG / STALE → SERVED queue:**
- 🔴 **`req_functional_impact_description.notes` says marked restriction = "takes 3x longer."** Folio ¶2.13
  defines "inordinate amount of time" as **"significantly more time than is usually required… a question of
  fact"** — CRA does NOT publish a fixed 3× multiplier (it's stale/old-guide language). Soften to the
  question-of-fact wording. *(Same "3x" phrasing may recur — grep on apply.)*
- ⚠ **`typical_annual_value_notes` + `notes` label $10,138 / $5,914 as "2026."** canada.ca `claiming-dtc.html`
  (mod. 2025-09-16) states these are the **2025 tax-year** amounts. 2026 indexed amounts not yet published.
  Re-label to "2025 tax year" + "2026 indexed TBD." (Federal value ≈ 15% × $10,138 ≈ $1,521 adult; 15% ×
  $16,052 ≈ $2,408 under-18 — those derivations are fine.)
- `int_dtc_re_verification_at_18.source_url` uses the **stale `who-eligible-disability-tax-credit.html`** slug
  → update to `eligible-dtc.html`.

**MISSING → SERVED queue (eligibility facts live in served fields):**
- 🟢 **Type 1 diabetes is DEEMED to meet life-sustaining therapy** (Folio ¶2.15.3, s.118.3(1.2)), 2021+ /
  T2201 filed after 2022-06-23. Whole-population auto-qualify on the LST stream — high salience. Add to
  `diagnosis_gate_notes`.
- 🟢 **LST thresholds (2021+): ≥2×/week, avg ≥14 hrs/week** (¶2.14.1; was 3×/week pre-2021). Children: a
  caregiver's time administering/supervising **counts** toward the 14 hrs (¶2.15.1(c)). Add to
  `diagnosis_gate_notes` / a `program_interactions` eligibility row.
- 🟢 **Blind = deemed markedly restricted** (vision), condition itself qualifies (¶2.5, ¶2.16). Add to
  `diagnosis_gate_notes` alongside type-1 diabetes as the two "condition-deems-eligibility" exceptions.
- 🟢 **Expanded mental-functions list (2021+)** (¶2.9.1): attention, concentration, memory, judgement,
  perception of reality, problem solving, goal setting, regulation of behaviour & emotions, verbal & non-verbal
  comprehension, adaptive functioning. (Pre-2021 was only memory / problem-solving-goal-setting-judgement /
  adaptive functioning.) Matters for autism / ADHD / mental-health claims. Expand `diagnosis_gate_notes`.
- 🟡 **CPP-D / WCB / private-insurance disability ≠ automatic DTC** (¶2.17) — common misconception; a real
  snag. Add as a `notes` heads-up or a `program_interactions` row (DTC ↔ CPP-D: "approval for one does not
  grant the other").
- 🟡 **DTC ↔ attendant-care/nursing-home METC mutual exclusion** (¶2.24): in a year, you generally cannot
  claim BOTH the DTC and a METC for attendant/nursing-home care for the same person — sole exception is
  attendant care claimed under 118.2(2)(b.1) (capped $10k/$20k-deceased). A real planning trap. New
  `program_interactions` row (DTC ↔ METC).

**MISSING → STORE-ONLY (apply now in `program_mechanics`; #6 operational layer):**
- **Application logistics:** digital form vs paper — both Part A (applicant) & Part B (practitioner) must use
  the **same** method; the practitioner can complete Part B digitally using the applicant's **reference
  number**, which **auto-submits** to CRA; **as of 2025-07-14 the "submit documents" channel is retired** for
  DTC (digital auto-submit or mail only); paper goes to **Jonquière / Sudbury / Winnipeg** tax centres.
- **Apply anytime; submit the T2201 BEFORE filing the return** to avoid the return being held while DTC is
  adjudicated.
- **Supplement-reduction mechanics** (¶2.28): under-18 supplement reduced dollar-for-dollar by child-care
  (s.63) / disability-supports (s.64) / attendant-care METC (s.118.2) claimed for the child above the indexed
  threshold; zero if those claims ≥ threshold + supplement.
- **Practitioner-fee reality** ($50–$300 to complete the form; recoverable via METC lines 33099/33199) — already
  in `et_t2201_part_b`; cross-note in mechanics.

### Residual honest N/As (don't re-chase)
- No published processing-time SLA (CRA "targeted processing time" is a live lookup, not a fixed number).
- 2026 indexed disability/supplement amounts — not yet published by CRA (use 2025 + note pending).

### Census-found federal rows touching DTC (model in task #4, queue as Phase-3 rows)
- **MHRTC** — Folio ¶2.50 confirms: refundable, DTC-eligible adult (18+) qualifies as the "qualifying
  individual." **Home Buyers' Amount** — DTC waives the first-time-buyer requirement. **HATC already carried**
  (`prog_hatc`) — no new row.

---

## 2. CDB (`prog_cdb`) — DONE

### Sources read (Chrome-MCP, canada.ca; verified 2026-06-22)
- CDB landing + 3 sub-pages: `eligibility.html`, `amount.html`, `apply.html`.

### Verdict: STRONG + FRESH (last_verified 2026-05-27). Our row already carries the current numbers.

### Diff vs source
**CONFIRMED correct:** max $204.20/mo (Jul 2026–Jun 2027) / $200 (2025–26); AFNI income-test; working-income
exemption $10,210 single / $14,294 couple (2026–27); 24-month back-pay, none before June 2025; DTC-gated;
18–64; **CDB not clawed back from ODSP/OW/ACSD** (`int_cdb_no_clawback_from_provincial_assistance`); 180-day
reconsideration → Social Security Tribunal (`appeal_window`); full phase-out math in `typical_annual_value_notes`.

**MISSING → STORE-ONLY (`program_mechanics`):**
- **Apply channels:** online (recommended) / phone (TTY, VRS) / in-person Service Canada office / printed form
  mailed to **CDB Processing Centre, P.O. Box 60, Boucherville, QC J4B 5E6**. Two paths: applicant received a
  **Service Canada letter with a unique application code** vs. did not; plus a separate **legal-representative**
  application form.
- **Annual reevaluation:** entitlement re-set each July on prior-year AFNI; inflation-indexed; **payment will
  not decrease if cost of living drops**; a 2025 income change first shows in July-2026 payments.
- **AFNI computation:** family net income (line 23600 ×2 if spouse) **minus UCCB & RDSP income** (lines
  11700/12500) plus UCCB/RDSP repaid — i.e. **RDSP withdrawals are excluded from the CDB income test.**

**MISSING → SERVED queue (low priority):**
- Eligibility nuances not in our row: must be **Canadian resident for tax purposes**; status = citizen / PR /
  registered (or entitled) under the Indian Act / protected person / temp resident present ≥18 months;
  **incarceration ≥2 yrs in a federal penitentiary → ineligible except first & last month** (re-apply on
  release). Add to `notes`. (Niche; residency/status mostly generic.)
- 🟡 New `program_interactions` row **RDSP ↔ CDB: RDSP income excluded from CDB's AFNI** — withdrawals don't
  reduce CDB. Modest planning value (mirrors RDSP-not-counted-by-ODSP).
- `action_url` (store-only column, currently blank): the direct online-apply link — grab on a later pass.

### Residual N/As
- Phase-out thresholds already in `typical_annual_value_notes` (live amount page shows max only; thresholds
  are in the estimator/regs — our row sourced them previously). No published processing-time SLA.

---

## 3. RDSP (`prog_rdsp`) — DONE

### Sources read (Chrome-MCP, canada.ca; verified 2026-06-22)
- RDSP hub + 4 sub-pages: `how-much.html` (grants/bonds), `withdraw.html`, `dtc-approval.html` (lose-DTC),
  `transfer-close.html`. (Pages mod. 2026-06-18.)

### Verdict: STRONG + comprehensive. Our `typical_annual_value_notes` already carries grant/bond tiers,
carry-forward, AHA. Net-new is the **lose-DTC handling** + the withdrawal operational layer.

### Diff vs source
**CONFIRMED correct:** CDSG max $3,500/yr → $70k lifetime, to Dec 31 of year turning 49; CDSB max $1,000/yr →
$20k; $200k contribution lifetime, no annual cap; grant tiers ($3/$1 first $500, $2/$1 next $1,000 if income
≤ threshold; $1/$1 above); bond tiers; carry-forward 10 yr ($10,500 grant / $11,000 bond) to age 49; family
income from 2 years prior; AHA 10-yr clawback (`int_rdsp_10_year_clawback`); RDSP balances exempt from ODSP
asset test (`int_rdsp_balances_exempt_odsp_specifically`); DTC-retroactivity unlocks RDSP catch-up.

**MISSING → SERVED queue (high value):**
- 🟢 New `program_interactions` row **DTC loss → RDSP (rules since 2021)** (`prog_rdsp|prog_dtc`): if the
  beneficiary loses DTC approval, the holder may **keep the plan open or close it**; if kept open →
  **no contributions, no new grants/bonds**, RRSP/RRIF rollover from a deceased parent/grandparent only within
  **4 years** of losing DTC; **grants/bonds are NOT repaid solely because DTC was lost**; if DTC is regained the
  plan resumes normally. **Directly answers the documented caregiver fear** quoted in `int_dtc_re_verification_at_18`
  ("I fear opening an RDSP because of complicated consequences if they are later deemed no longer disabled
  enough"). Pre-2021 the plan had to be closed — this is the post-2021 relief. HIGH value; top of the RDSP
  served batch.
- 🟡 Strengthen the ODSP-exemption story: **RDSP withdrawals do not reduce ODSP in Ontario** (the live
  `withdraw.html` lists only QC/NB/PEI as provinces where withdrawals affect benefits — Ontario is not among
  them). Today we model the *asset* exemption; add the *withdrawal-as-income* exemption note.

**MISSING → STORE-ONLY (`program_mechanics`; #6/#8 operational layer):**
- **Withdrawals:** two types — **recurring (LDAP)** must begin by Dec 31 of the year the beneficiary turns 60
  and continue ≥ annually; **single (DAP)** any time if the issuer allows. Each payment is a proportional mix of
  contributions / grant / bond / interest; **only grant & bond paid in >10 years are included**.
- **No-repayment-on-withdrawal conditions:** beneficiary turned 60; OR last grant/bond was >10 years ago; OR
  reduced life expectancy ≤5 years (SDSP). Otherwise early withdrawal triggers AHA repayment.
- **Tax treatment:** RDSP is tax-sheltered; on withdrawal **grants, bonds, and investment growth are taxable**
  to the beneficiary; **original contributions are not**.
- **Matching grant paid within 6–8 weeks** of an eligible contribution. **Unassisted contributions** (above the
  amount that attracts grant) cannot be withdrawn without triggering grant/bond repayment.
- **Transfer between issuers:** full amount only (no partials); holder initiates; both institutions complete the
  form; issuer fees may apply. **Holder can be changed.**
- **Death of beneficiary:** grant/bond paid in the 10 years before death is repaid (AHA); remainder to the
  estate, which must be paid out **by Dec 31 of the year after death**. (Partly in `int_cr_death_clawback_stack`.)

### Residual N/As
- The exact **$3-of-AHA-repaid-per-$1-withdrawn** proportional-repayment formula is not stated on the public
  pages (they describe the 10-yr rule qualitatively); it lives in the issuer user guide / CRA. Leave qualitative;
  flag for a deeper issuer-guide pass if a caregiver scenario needs the precise number.

---

## 4. Census-found federal programs (5) — SOURCED → NEW ROWS → SERVED queue (Phase 3)

All five are **new `programs` rows** (served, golden-gated). Modeled to thin-but-real row depth from the live
sources below. Exact row content drafted in `phase2.5_validation_findings.md`.

### 4a. CPP Children's Benefit (`prog_cpp_childrens_benefit`) — source `cpp-childrens-benefit.html` (mod 2026-06-03)
- **Disability-relevant type:** the **disabled contributor's child's benefit** — a monthly payment for a
  dependent child of a CPP-**Disability** recipient. (The page also covers the surviving-child's benefit — out
  of our disability scope.) Gateway = `prog_cpp_d`.
- **Eligibility:** child **under 18**, OR **18–25 in full/part-time attendance** at a recognized school/
  university. Natural/adopted/in-fact child (under 21). Max **two** children's benefits per child.
- **Value:** **flat-rate monthly, indexed annually** (under-18 & 18–25 full-time = full flat rate; 18–25
  part-time = half). *(Confirm current flat rate from the CPP payment-amounts table — ~$300/mo range; mark
  TBD-precise.)*
- **Apply:** with the parent's CPP-D application (don't wait for approval); via **MSCA**; students 18–25 use
  **ISP1402** + proof of enrolment (renew each year/semester). **Back-pay max 12 months** (11 + month of app).
- **Who's paid:** to the disabled contributor if child <18 & lives with them; **directly to the child** if
  18–25. Stops month after 18 (if not in school) / 25 / death.
- Gate/age: `age_min 0`, `age_max 25`; `acquisition_model entitlement`; means-tested: no (flat rate).

### 4b. Refundable Medical Expense Supplement (`prog_rmes`) — source CRA **line 45200** (2025 tax year, mod 2026-01-20)
- **What:** a **refundable** credit topping up the METC for **lower-income working** people with
  medical/disability expenses (real cash even with no tax owing). Disability hook = built on the disability-
  supports deduction (line 21500) / medical expenses (line 33200).
- **Eligibility (2025):** claimed line 21500 **or** 33200; Canadian resident all year; **18+**; **AFNI <
  $63,374**; **employment + self-employment income ≥ $4,390**.
- **Value:** max **~$1,500 (2025)**, computed on the Federal Worksheet as the lesser of $1,500 and 25% of the
  eligible expenses, reduced by 5% of AFNI over the threshold. *(Max figure from the worksheet, not the line
  page — mark "confirm $1,500/2025 on the Federal Worksheet.")*
- Gate/age: `age_min 18`; `is_means_tested true / family`; `acquisition_model entitlement`; `program_type tax_credit` (refundable).

### 4c. MHRTC (`prog_mhrtc`) — source CRA **line 45355** (2025; via canada.ca search result snippets + Folio ¶2.50)
- **What:** **refundable** credit, up to **$7,500** (= 15% × **$50,000** max qualifying expenses) for building a
  **self-contained secondary unit** for a qualifying individual. Sits beside HATC/HVMP/HATC.
- **Qualifying individual:** **65+ OR 18–64 and DTC-eligible** (Folio ¶2.50 confirms). Claimant = the
  "eligible individual" relative. **Schedule 12**; 2023+ tax years.
- **Snag/interaction:** expenses already claimed under **METC or HATC cannot be double-claimed** here.
- Gate/age: `age_min 18` (DTC-eligible path); `program_type tax_credit` (refundable); thin-where-real.

### 4d. Home Buyers' Amount (`prog_home_buyers_amount`) — source CRA **line 31270** (2025, mod 2026-01-20)
- **What:** **non-refundable** credit, up to **$10,000** (2025) → ~$1,500 federal. Helps with home-purchase costs.
- **Disability hook:** the **first-time-buyer requirement is WAIVED for a person with a disability** (DTC-
  eligible) — or for someone buying a more-accessible home for a **related DTC-eligible person** who'll occupy
  it as principal residence within 1 year. Links Form T2201.
- Splittable among eligible co-purchasers. Gate/age: tied to DTC eligibility; `program_type tax_credit`; thin.
- **Decision (deep-dive):** lean **row** (parallels HATC/MHRTC in the DTC home cluster) rather than a bare
  DTC-interaction note — but small; owner can collapse to an interaction at Phase-3 if preferred.

### 4e. Excise Gasoline Tax Refund (`prog_excise_gas_refund`) — source CRA **Form XE8** page (mod 2026-04-20)
- **What:** refund of part of the **federal excise tax on gasoline** for an **individual with a permanent
  mobility impairment** (the form also serves charities/amateur-athletic associations — out of scope).
  Disability-**specific**; front-and-centre on the federal disability hub. Apply via **Form XE8**.
- **Value:** small (per-litre refund; exact rate on the form — niche). `program_type tax_credit`/refund;
  `acquisition_model entitlement`; thin-where-real. Gate = permanent mobility impairment (census note: "cannot
  safely use public transit").

### Federal block — session summary
Deep-dived to gold-standard: **DTC, CDB, RDSP** (all 3 STRONG; precise diffs + store-only mechanics + a handful
of high-value served additions). Sourced 5 census-found federal rows. **Store-only writes batch next** (DTC/CDB/
RDSP `program_mechanics`); **served findings queued** in `phase2.5_validation_findings.md` for the Phase-3 gate.
**Tier-1 federal core: COMPLETE.**
