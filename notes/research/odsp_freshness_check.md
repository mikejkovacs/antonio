# Freshness check — ODSP figures (2026-06-15)

**Trigger:** the Pooran/CLTO deck cited ODSP single = $1,408/mo etc.; verify against ontario.ca, don't
treat the deck as truth.

## Result — Layer 1 is accurate as of 2026-06-15
Our `programs.csv` ODSP row (last_verified 2026-05-27, confidence high) matches the authoritative
ontario.ca figures:
- **Single rate $1,408/mo** = **$809 basic needs + $599 shelter** = $16,896/yr ✓
- **Asset limit $40,000 single / $50,000 couple** (+ $500/dependant) ✓
- **Earnings exemption $1,000/mo, then 75% deducted** ✓
- RDSP / primary home / one vehicle / prepaid funeral ≤$15k / Henson exempt ✓

The deck and our data agree; no correction needed today.

## Known upcoming change — EVENT TRIGGER for [[layer-one-freshness-commitment]]
- **ODSP rates increase 1.9% effective July 1, 2026** (publicly announced; same 1.9% already noted on
  our ACSD row). After that date the $1,408 single figure (and shelter/basic components) will be stale
  → new single ≈ **$1,435/mo** (exact published amounts from ontario.ca on/after July 1).
- **✅ APPLIED 2026-06-15** (owner go-ahead): added `int_odsp_july_2026_rate_increase`
  (kind=`re_verification_trigger`) + annotated the ODSP row `notes` with the July 1 2026 +1.9% and the
  re-verify-on/after-2026-07-01 trigger, so it surfaces in the freshness cadence. Current figures
  unchanged (they're correct until July 1).

## Sources
- ODSP eligibility / amounts: https://www.ontario.ca/page/ontario-disability-support-program-eligibility-income-support
- Basic needs directive 6.1: https://www.ontario.ca/document/ontario-disability-support-program-policy-directives-income-support/61-basic-needs
- July 2026 1.9% increase (announced): https://www.donvalleylegal.ca/blog/ontario-is-increasing-odsp-rates-by-1-9-effective-july-2026/
