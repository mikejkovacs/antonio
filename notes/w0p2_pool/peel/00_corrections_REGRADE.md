# Peel corrections — RE-GRADE against `data/` as it actually stands (2026-08-19)

**Why this file exists.** Hamilton's corrections file failed a row-diff re-grade: **5 of 15 claims
were refuted by the carried row.** The coordinator required every Peel claim to be diffed against
`data/programs.csv` and `data/local_resources.csv` before the corrections are treated as actionable.
This is that diff, done by reading all 38 columns of each carried Peel row.

**Verdict labels:** `APPLIES` (the row is wrong or silent and the claim fixes it) ·
`ALREADY-CARRIED` (the row already says this — no edit) · `REFUTED-BY-ROW` (the claim asserts the row
says something it does not, or asserts a defect the row does not have).

**Headline: of 24 discrete claims checked, 11 APPLY, 9 are ALREADY-CARRIED, and 4 are
REFUTED-BY-ROW — a 54% no-edit rate.** That is worse than W0 Part 1's ~25% refutation expectation and
consistent with Hamilton's. **Three of the four refutations are of the orchestrator's own dossier
framing, not of the finders' work.** The finders were mostly careful; the summarising was not.

---

## 1. `prog_peel_property_tax_rebate_pwd`

| # | claim | verdict |
|---|---|---|
| 1.1 | "Our regional row **names a body that does not take the application**" — dossier §2a, `00_orchestrator_browser.md` §9 | **⚑ REFUTED-BY-ROW** |
| 1.2 | Delivery is municipal, not regional | **ALREADY-CARRIED** |
| 1.3 | Brampton's programme **replaces** the City's and the Region's previous programmes | **APPLIES** |
| 1.4 | Amounts: Caledon **$1,050**, Brampton **$590** (2026) | **APPLIES** |
| 1.5 | Annual reapplication, December 31 deadline | **ALREADY-CARRIED** |

**⚑ 1.1 is the most important refutation in this file, and it is mine.** The row already reads
`administering_body: **Region of Peel (administered via the three lower-tier tax departments)**` and
its notes already carry **"Administered via Brampton 905-874-2200 / Mississauga 905-615-4311 /
Caledon 905-584-2272."** So the row does *not* send a family to a body that will not take their
application — **it already routes them to their municipality, with the phone number.** My §9
correction-of-my-own-correction over-corrected: I went from "they stack" (wrong) to "dead-end error"
(also wrong) when the row was closer to right than either framing.
**What genuinely survives is 1.3 and 1.4**, and 1.3 is the substantive one: if Brampton's programme
*replaces* rather than *delivers* the regional one, then this is **three municipal programmes with
different amounts, not one regional programme with three counters** — which changes the row's shape,
not just its notes. The row's `typical_annual_value_notes` ("The amount is set by Council each year
(no fixed published figure)") is now **improvable to two published figures and one gap**.
1.5 is already exact: `application_lifecycle: annual`, `renewal_interval_years: 1`,
`retroactive_window: Current tax year only — apply before Dec 31`.

## 2. `prog_peel_renovates`

| # | claim | verdict |
|---|---|---|
| 2.1 | The row "must not assert a live application route or point at `peelregion.ca/peelrenovates`" | **⚑ REFUTED-BY-ROW** |
| 2.2 | The programme is not findable; four evidentiary legs | **ALREADY-CARRIED in substance, APPLIES as evidence** |

**2.1 refuted.** The row **already** carries `confidence: low`, a plain-language summary that tells the
family *"Confirm current details by phone, as the Region's web page for this program is currently
offline"*, notes reading **"DATA GAP — live Region paths … 404 … DO NOT serve as verified.
Phone-verify 905-793-9200 before ship; layer1-refresh trigger"**, and it stores **no `apply_url` and
no `overview_url` at all** — only `contact_url: /housing-social-support`. Whoever authored this row
did the right thing and said so.
**2.2 still adds real value, but as evidence rather than as a correction:** the Wayback CDX timeline
(a 301 vanity redirect with **no 200 in the record**), the absence from a complete 3,349-URL sitemap
and the A–Z, the **zero site-wide hits for `"Ontario Renovates"`**, and the successor housing index
enumerating no repair programme. That converts a cautious row into a **documented** one and gives the
phone call a precise question. **It does not change what a family is told today.**

## 3. `prog_peel_housing_stability`

| # | claim | verdict |
|---|---|---|
| 3.1 | "Name and route are **stale**"; the live equivalent is "Keep housing and avoid eviction" (finder 03 C2) | **⚑ REFUTED-BY-ROW (route)** |
| 3.2 | Peel's own two pages contradict each other on the **housing screening tool** | **APPLIES** |
| 3.3 | No published dollar cap; need-determined | **ALREADY-CARRIED** |

**3.1 refuted on the load-bearing half.** The row's `overview_url` and `eligibility_url` are **already**
`https://peelregion.ca/housing-social-support/financial-social-support/keep-housing-avoid-eviction`
and its `apply_url` is already `/housing-social-support/help-housing`. **We already point at the live
pages.** "Peel Housing Stability" is *our* row label, not a claim about the Region's naming, so a
rename is a presentation choice rather than a correction — worth doing for searchability, not because
anything is wrong.
**3.2 genuinely applies and is the real find in this cluster:** `/services/disability-additional-benefits`
still instructs ODSP recipients to complete the **housing support screening tool** for moving
expenses and first/last month's rent, while `/housing-social-support/help-housing` states the tool
**"is no longer available."** That is a live dead end **inside a different carried row** (see §4) —
so the fix belongs to `prog_peel_disability_additional_benefits`, not here.
3.3 is already exact: `typical_annual_value_notes: No dollar amounts published… eligibility is based
on need.`

## 4. `prog_peel_disability_additional_benefits`

| # | claim | verdict |
|---|---|---|
| 4.1 | ODSP-only eligibility | **ALREADY-CARRIED** (`gateway_program_id: prog_odsp`; gate stated in `diagnosis_gate_notes`) |
| 4.2 | No published dollar caps | **ALREADY-CARRIED** (`No dollar limits disclosed`) |
| 4.3 | Email route `zzg-odspdiscretionary@peelregion.ca` | **ALREADY-CARRIED** (in notes) |
| 4.4 | The application form's **four-item menu** | **APPLIES** |
| 4.5 | Vision restriction for **"ODSP dependent adults"** | **APPLIES** |
| 4.6 | **No-reimbursement rule** (pre-approval required) | **PARTLY ALREADY-CARRIED** — `retroactive_window: Pre-approval expected` already says it; the explicit no-reimbursement wording sharpens it |
| 4.7 | OW dental/denture/emergency eye care runs through **Accerta**, not this programme | **APPLIES** |
| 4.8 | The **dead screening-tool instruction** on this page (from §3.2) | **APPLIES — and it is the highest-priority edit in this file** |
| 4.9 | "Peel publishes **no** item-by-item discretionary menu with dollar caps, unlike Toronto's ~12-item menu" | **ALREADY-CARRIED as a negative** — the row already carries the verified item list *and* "No dollar limits disclosed"; the Toronto comparison is new context, not a correction |

**4.8 is the one to act on first.** It is not a missing detail — it is a live instruction, inside a row
we serve, sending ODSP recipients to a tool the Region has withdrawn.

## 5. `prog_peel_housing_subsidy`

| # | claim | verdict |
|---|---|---|
| 5.1 | "**No** modified-unit / accessible-unit / special-priority disability stream is named" (finder 03 C4) | **⚑ REFUTED-BY-ROW** |
| 5.2 | One row over **five** subsidy types, including **portable subsidies** | **APPLIES** |
| 5.3 | 2026 income limits now available | **APPLIES** |
| 5.4 | 16+ and "able to live independently with or without support services" | **ALREADY-CARRIED** (`age_min: 16`; the clause is quoted in `diagnosis_gate_notes`) |

**5.1 refuted.** The row's `diagnosis_gate_notes` **already** ends *"**Modified/accessible units exist
for applicants who need them**"* and its notes already say *"Accessible/modified-unit stream relevant
to DD applicants."* The finder looked at one page, found it silent, and wrote a negative finding
against a row that already carries the positive. **This is precisely the failure mode the re-grade
exists to catch: a page-level absence reported as a data-level gap.**
**5.2 is the genuine structural improvement** — portable subsidies that move with the person are a
materially different product from unit-linked RGI and we describe only the latter.

## 6. `prog_peel_affordable_transit`

| # | claim | verdict |
|---|---|---|
| 6.1 | Expanded to **Caledon** on 2026-04-01 | **ALREADY-CARRIED** — the row already covers all three municipalities and names Caledon transit |
| 6.2 | Expanded to **single fares** on 2026-04-01 (previously monthly-pass only) | **APPLIES** |
| 6.3 | Adult age floor **20**; youth 13–19 on a separate single-fare discount | **PARTLY ALREADY-CARRIED** — `age_min: 20` is carried; the youth 13–19 stream is not |
| 6.4 | ODSP/OW auto-qualification | **ALREADY-CARRIED** (and modelled as `int_peel_odsp_ow_affordable_transit`) |
| 6.5 | **GO Transit affordability pilot** auto-enrolment for adult monthly-pass holders | **APPLIES** |
| 6.6 | **20-business-day** decision SLA | **APPLIES** |
| 6.7 | Registered PRESTO card required | **ALREADY-CARRIED** ("applied to PRESTO") |

## 7. `prog_mississauga_activeassist` / `prog_brampton_activeassist`

| # | claim | verdict |
|---|---|---|
| 7.1 | Both **$275 per eligible family member** | **ALREADY-CARRIED** (both rows, `typical_annual_value_low/high: 275`) |
| 7.2 | Mississauga **1 year**, Brampton **2 years** | **ALREADY-CARRIED** (`renewal_interval_years` 1 and 2) |
| 7.3 | Brampton family of four = **$1,100** | **ALREADY-CARRIED** (verbatim in the row) |
| 7.4 | Mississauga LICO ~$26,440 single | **ALREADY-CARRIED** (verbatim) |
| 7.5 | Mississauga thresholds labelled **"Effective May 1, 2026"** | **APPLIES** — the row cites "2026 figures from site" with `last_verified_date: 2026-06-03`; the effective-date label is new and makes the annual re-verify trigger precise |
| 7.6 | Brampton accepts an **ODSP drug benefit card as sole proof of income** | **APPLIES — and it is the single most useful line here**, because it is the disability route into an otherwise purely income-tested programme and removes the Notice-of-Assessment barrier |
| 7.7 | Brampton live notice: application backlog / longer wait times | **APPLIES** (currency, and a real expectation-setter) |

**Note on 7.1–7.4:** the finders flagged these as things to "check", not as asserted errors, and the
check came back clean. **That is a correct and valuable outcome, and it should not be scored as a
miss** — W0 Part 1's expectation is precisely that a large share of a backlog confirms rather than
corrects.

## 8. `prog_caledon_support_inclusion`

| # | claim | verdict |
|---|---|---|
| 8.1 | "**Large depth gap**" (dossier §2a, `00_orchestrator_browser.md` §16) | **⚑ REFUTED-BY-ROW as stated** |
| 8.2 | Inclusion staff do **no** medical, therapeutic or 1:1 behavioural support | **ALREADY-CARRIED** (verbatim in `diagnosis_gate_notes`) |
| 8.3 | External support worker free, must be **16+** | **ALREADY-CARRIED** (verbatim in notes) |
| 8.4 | **Two weeks'** notice for support | **ALREADY-CARRIED** (`funding_period_rules`) |
| 8.5 | Caledon runs **no** fee subsidy and routes out | **ALREADY-CARRIED** (verbatim, with the three named routes) |
| 8.6 | **Adapted vs integrated** are two distinct products with different routes | **APPLIES** |
| 8.7 | Ongoing support rationed to **one course per season** | **APPLIES** |
| 8.8 | **No internal support at all for drop-in / single-day** programmes | **APPLIES** |
| 8.9 | Participant Profile deadlines — courses 2 weeks, seasonal camps 1 week, **summer camps by the start of June**; late or incomplete = entry denied | **APPLIES — the most actionable single fact in the Peel material** |

**⚑ 8.1 refuted as stated.** This row is one of the better-authored in `data/` — five of nine claims
were already carried, several verbatim. **Calling it a "large depth gap" was wrong**; it is a
well-modelled row with four specific additions. Four of the nine still apply and 8.9 is genuinely
important, so the *work* was worthwhile — but the *framing* overstated it, and this dossier's §2a
line has been corrected accordingly.

---

## What this re-grade changes about how the sweep should be read

1. **The refutation rate is 4/24 outright plus 9/24 already-carried — 54% no-edit.** Anyone reading
   "20+ corrections found" as "20+ edits pending" would be wrong by half.
2. **Three of the four outright refutations are of MY summarising, not of finder work.** The finders
   generally reported what a page said; the dossier prose escalated "the page is silent" into "the row
   is wrong". **A page-level absence is not a data-level gap**, and that is the single lesson to carry
   into W1/W2.
3. **The genuinely high-value residue is small and specific**: the dead screening-tool instruction
   (4.8), the Caledon summer-camp June deadline (8.9), Brampton's ODSP-drug-card income proof (7.6),
   the five housing-subsidy types incl. portable (5.2), Brampton's replaces-the-regional claim (1.3),
   and the two published rebate amounts (1.4).
4. **The `local_resources.csv` side is not re-graded here** — Peel carries only 7 of its 10 named
   organisations in that file under Peel-matching ids (CWSDS, DSOCWR and ErinoakKids resolve under
   region-level ids), and the resource-side corrections (office addresses, the CWSDS age-5 respite
   gate, the OH atHome two-region split) are additive rather than contradictory. **Flagged as not
   done rather than claimed as clean.**
