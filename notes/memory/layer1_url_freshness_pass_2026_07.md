---
name: layer1_url_freshness_pass_2026_07
description: The 2026-07 Henson/seg-fund-triggered Layer 1 freshness pass — what shipped (ungated) + the three open follow-ups.
metadata:
  type: project
---

Triggered by an FPAC financial-planning forum thread on Henson Trusts + segregated funds (an ODSP recipient inheriting $200K). Validated Layer 1 against the live ODSP directives — **our data was substantially correct** (Henson uncapped-exempt; $100K combined cash-value/seg-fund/annuity/inheritance-trust cap; beneficiary-can't-self-settle-a-Henson; RDSP exempt), in places sharper than the forum. Fixed the gaps found, then swept all 399 URLs in `data/` (11 genuine breaks; the rest were bot-block false-negatives — see [[url-freshness-bot-block-false-negatives]]).

**Shipped + LIVE 2026-07-15** (commits `7938300` A+B, `55ab435` King CAP, `87e65f7` memory; all on `main`, pushed, Vercel-deployed). **Owner elected to ship this batch WITHOUT a golden gate** — a deliberate one-off for low-behavioral-risk factual/URL freshness corrections; the [[gated-opus-run-approval]] default still governs anything with model-behavior risk (voice/over-claiming/new reasoning).

What shipped:
- **Content (served, item B):** new interaction `int_odsp_trust_six_month_establishment_window` (ODSP's ~6-month window to place an inheritance into trust before it counts as a non-exempt asset — Directive 4.7); `prog_rdsp` now states plainly that grants/bonds stop at the end of the year the beneficiary turns 49 (it had been advertising "$4,500/yr matching" with no age caveat — misleading for older beneficiaries; the thread's inheritor was 58).
- **11 URL fixes (item A):** dead `/45-trusts` → the 3 real ODSP directives (`/47-funds-held-trust`, `/48-life-insurance`, `/58-gifts-and-voluntary`); OW apply→SADA; SNR→find-and-pay-child-care; Halton Hills ×2; Contact Hamilton→/our-services; HWDSB→/special-education; Lumenus→lcsn page; King CAP→enrichking.ca. Plus a `basis` fix on the cash-value rule (blank→`per_benefit_unit`, per Directive 4.8).
- **King CAP re-verified (item C)** via layer1-refresh — the whole program moved to the Township's **Enrich King** platform (`enrichking.ca/cap`); added the per-child **$600** annual max + toll-free number; the application form at `forms.king.ca` (FORM-COM-153) was KEPT — it's live, just bot-blocked to curl.
- **AccessOAP confirmed live** via real browser — no change.

**OPEN follow-ups (NOT yet done — captured here so they aren't lost):**
1. **Halton Hills rec assistance — content re-verify.** URL repointed to the live `/community-support`, but the dedicated page died in the town's site migration and the 50%-off / $300-per-activity / 3-week-camp figures were NOT re-confirmed; `last_verified_date` deliberately left at 2026-06-03. Small `layer1-refresh` job. Flagged in the row's store-only `notes`.
2. **Automated URL-health check — roadmap candidate (NOT in `roadmap.md` yet).** This sweep was MANUAL and found 11 dead URLs across the data; there is no automated link-checker in CI. Given the freshness commitment, a periodic, bot-block-aware link-health pass belongs near F3 (the refresh path). Consider adding to `roadmap.md`.
3. **Lumenus GCSN→LCSN name refresh.** GCSN is now officially "Lumenus Community Support Network (LCSN)"; the URL is fixed but the served `name`/`short_name` still say "Griffin/GCSN" — optional served-content follow-up, deferred.

Extends [[layer-one-freshness-commitment]] and [[layer1-comprehensiveness-model]]; gate-awareness per [[store-only-vs-served-gate]] and [[data-integrity-guard]].
