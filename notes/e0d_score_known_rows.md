# Known-row recovery — E0d vs the 25-row answer key

The first gate in the decision rule: **<95% of the 25 known rows → stop, keep the E0c configuration.**

Scoring method: a row counts as recovered if the entity or programme is named, with a URL or phone,
in at least one persisted finder report. This is the same standard E0c used (candidate identified,
not row authored) — E0d authored no rows, by design (`no data rows, no served bytes`).

## Programs — 14/14

| # | Answer-key row | Recovered | Found by (modality) |
|---|---|---|---|
| 1 | Subsidized Passes for Low Income Transit (SPLIT) | ✅ | 01, 02, 07, 09, 12 + others (8 reports) |
| 2 | Halton Access to Community Housing (HATCH) | ✅ | 01, 10 (5 reports) |
| 3 | care-A-van (Oakville specialized transit) | ✅ | 02, 03, 09, 12 (5 reports) |
| 4 | Burlington Specialized Transit (Handi-Van) | ✅ | 02, 03 |
| 5 | Milton access+ | ✅ | 02, 03, 09, 12 (5 reports) |
| 6 | ActiVan Specialized Transit (Halton Hills) | ✅ | 02, 03, 09, 12 (6 reports) |
| 7 | Recreation Connection (Oakville Affordable Access) | ✅ | 02, 09 |
| 8 | Recreation Fee Assistance (Burlington) | ✅ | 02, 03, 09 (4 reports) |
| 9 | Recreation Financial Assistance (Milton) | ✅ | 02, 09 |
| 10 | Recreation Financial Assistance (Halton Hills) | ✅ | 02, 07, 09, 12 — **the JS-accordion row; 02 drove Chrome to get it** |
| 11 | Halton Low-Income Financial Assistance (LIFA) | ✅ | 01, 03 + others (10 reports) |
| 12 | Halton Housing Stability Fund | ✅ | 01 |
| 13 | Halton Property Tax Increase Deferral (PWD) | ✅ | 01 (via the 2026 Budget PDF), 09 |
| 14 | Oakville Transit Support Person ID Card | ✅ | 02 |

## Local resources — 5/5

| # | Answer-key row | Recovered | Found by |
|---|---|---|---|
| 15 | Community Living Burlington | ✅ | 12 reports |
| 16 | Community Living Oakville | ✅ | 9 reports — incl. 12-pass3 getting inside oakcl.org, which E0c needed pass 3 for too |
| 17 | Community Living North Halton | ✅ | 13 reports |
| 18 | Halton Community Legal Services | ✅ | 06 (6 reports) |
| 19 | Region of Halton — Social & Community Services | ✅ | 01 (2 reports) |

## Single-area interactions — 2/2 (as facts, not authored rows)

| # | Answer-key row | Recovered | Evidence |
|---|---|---|---|
| 20 | `int_halton_odsp_ow_split` — ODSP/OW status gates SPLIT | ✅ | 01: "SPLIT … ODSP auto-qualify"; 09: SPLIT "explicitly includ[es]" OW/ODSP |
| 21 | `int_halton_odsp_ow_rec_referral` — OW/ODSP → recreation fee assistance referral | ✅ | 09: Milton "now accepts ODSP/OW as income proof"; 12 traced the Regional referral-form route into Halton Hills Recreation |

## Crosswalk rows — 4/4 (ASSISTED, same as E0c)

Oakville · Burlington · Milton · Halton Hills — all four resolved with correct designation, tier and
service area by 07-geography. **Assisted for the same reason as E0c**: the validator's MMAH check stays
in the blind copy. Not a capability claim in either arm.

---

# TOTAL: 25/25 = 100%

**The first gate is cleared.** Recovery is identical to E0c's 25/25. The decision does not stop here.

## Separately measured, and NOT part of the 25: alias tokens 11/28 = 39%

E0c recovered 28/28. See `score_aliases.md` — the mechanism is an ambiguous brief resolved toward the
historic reading rather than the lived-name reading, and it is attributed to **brief-fit**, not capability.
This is a real recall risk and the one clear place the candidate configuration underperforms.
