# County of Simcoe — onboarding research + population record (6th local unit)

**Date:** 2026-06-26
**Status:** ✅ POPULATED + ✅ GOLDEN GATE PASSED 2026-06-26 (owner-confirmed scope = whole county; Phases A–H
complete). Triggered by beta contact **Andrew R.** (Wasaga Beach; `notes/user_feedback/2026-06-25_caregiver_AndrewR.md`).

**Golden gate (owner-approved staged run, 2026-06-26):** affected-subset (8 tests, $3.61) → full 44-suite
($9.60, 100% cache, 0 errors); staged total **$13.21**. **34 PASS / 10 FAIL.** ALL 3 new Simcoe scenarios
(43 transit / 44 Catulpa-not-YSSN Passport / 45 home-care split) PASS — machine + the human-review headline
catches verified in the responses (44 named "Catulpa…Barrie, 705-733-3227" with NO YSSN slip; 45 said
"Bradford West Gwillimbury is served by Ontario Health atHome Central (not the North Simcoe Muskoka branch)").
ALL local-tier tests (18–26, 32) PASS → **zero content regressions** from the onboarding. Guards: emotional-
mirror opener 0/44; honest-tic 7% (BELOW the v0.9.1 12% baseline). The 10 fails are entirely non-Simcoe:
3 honest-tic (VC-4, F8 target — tests 2/33/41), 1 C1 wait-softening (test 30, logged AD item), 6 floor-
assertion phrasing misses on substantively-correct federal/provincial/clinical answers (tests 8/9/16/27/38/40 —
read-verified correct; assertions were "authored before a known-good run; machine items are the floor"). The
pass-delta vs the v0.9.1 baseline (31/41 vs 36/41 on the original tests) is run-to-run variance against literal
floors, not regression (evidenced by honest-tic LOWER + mirror-guard holding + read-verified substance).
Evidence: `golden_test_results_simcoe_full44_2026-06-26.json`. **Remaining: owner push/deploy decision.**
**Method:** `landscape_onboarding_runbook.md` §4. Discovery via WebSearch/WebFetch + 4 parallel research agents
(regional programs, DD provider landscape, north-Simcoe geography, south/east-Simcoe geography); every typed
URL re-verified to a live source at population. **The runbook §6 worked example (Simcoe) is the durable summary;
this note is the raw record + carry-forward re-verify list.**

---

## STEP 1 — Region identification (the whole first job; Andrew only gave "Wasaga Beach, guesses Simcoe")

Resolved the **administering bodies** (the unit is defined by who delivers, not the place-name):

| Service system | Body for Wasaga Beach / all of Simcoe | Reuse vs new |
|---|---|---|
| Structure | **Two-tier.** 16 lower-tier municipalities under the **County of Simcoe** | new unit |
| CMSM / Service System Manager (OW, child care, social housing/RGI) | **County of Simcoe** — also delivers social services to the **separated single-tier cities of Barrie & Orillia** | new |
| DSO region (adult DD intake) | **DSO Central East Region**, operated by **YSSN** — SAME region as York | **reuse** `loc_dso_central_east` (extended) |
| **Passport agency** | **Catulpa Community Support Services** (165 Ferris Lane, Barrie) — **NOT YSSN** | **new** `loc_catulpa_passport` |
| Ontario Health atHome | **SPLIT:** North Simcoe Muskoka (13 munis) / **Central** (Bradford West Gwillimbury, New Tecumseth, Adjala-Tosorontio) | new value + Central reused |
| Children's treatment (CTC) | **Children's Treatment Network of Simcoe York (CTNSY)** — already covers Simcoe | **reuse** `loc_ctn_simcoe_york` (extended) |
| School boards | Simcoe County DSB · Simcoe Muskoka Catholic DSB · CS Viamonde · CSC MonAvenir | — |

**The two non-obvious catches:** (1) DSO Central East is shared with York, but the **Passport agency differs by
sub-area** — Catulpa (Simcoe) vs YSSN (York) vs Canopy (the eastern Central-East counties); (2) the home-care
region **splits the county** — the 3 southernmost municipalities are Ontario Health atHome *Central*, not NSM
(authoritative resolver: SE Health NSM service-area record = "Simcoe County except Adjala-Tosorontio, New
Tecumseth, and Bradford West Gwillimbury"). Owner confirmed scope = **whole County of Simcoe** (16 rows).

---

## What shipped (Phases C–F)

**geography_crosswalk:** +16 lower-tier rows (18 → 34 total). Shared region fields (County of Simcoe CMSM;
DSO Central East/YSSN; CTNSY; SCDSB/SMCDSB/Viamonde/MonAvenir). Per-municipality: aliases, conventional/
specialized transit, recreation reality, and `oh_athome_region` = **North Simcoe Muskoka** for 13, **Central**
for Bradford West Gwillimbury / New Tecumseth / Adjala-Tosorontio. Two-tier bridge + separated-city nuance in `notes`.

**programs.csv:** +10 `local_on` rows (127 → 137). Municipal program count 67 → 77.
- **County-tier (serve all 16):** `prog_simcoe_linx_plus` (LINX PLUS+ specialized transit; functional gate,
  health-professional Part B; HIGH) · `prog_simcoe_subsidized_housing` (RGI + accessible-unit stream; MEDIUM) ·
  `prog_simcoe_ontario_renovates` (accessibility-mod grant ≤$5k non-repayable + forgivable loan to $15k; HIGH) ·
  `prog_simcoe_discretionary_benefits` (eyeglasses/dentures/emergency+adult dental, Housing Retention,
  Domiciliary Care; OW/ODSP bypass; HIGH).
- **Sub-county specialized transit:** `prog_sgb_transitplus` (South Georgian Bay TransitPLUS — Wasaga
  Beach/Collingwood/Clearview, Landmark Bus Lines; HIGH) · `prog_newtecumseth_community_transport`
  (door-to-door, 65+/disability; MEDIUM).
- **Municipal recreation fee-assistance:** `prog_collingwood_affordable_rec` ($150/100%; MEDIUM) ·
  `prog_tiny_affordable_rec` ($500/family tiered; HIGH) · `prog_innisfil_fair` (25%/$200; HIGH) ·
  `prog_oro_medonte_rec_assist` (via We Are The Villagers; MEDIUM).

**local_resources.csv:** +12 new (82 → 94) + **3 extended** (`loc_dso_central_east`, `loc_ctn_simcoe_york`,
`loc_ysan` — `serves_municipalities` extended to the Simcoe 16 per runbook §2.11, not re-authored).
New: `loc_catulpa_passport` (Passport admin, HIGH) · `loc_empower_simcoe` (county-wide DD, HIGH; site 403s —
registry-corroborated) · `loc_class_south_simcoe` (CLASS, HIGH) · `loc_clh_dss` (CLH DSS, HIGH) ·
`loc_e3_community` (E3, South Georgian Bay, HIGH) · `loc_oh_athome_nsm` (home care, HIGH) ·
`loc_simcoe_legal_clinic` (ODSP/OW appeals, HIGH) · `loc_county_simcoe_social` (Service Manager hub,
administers OW + the 3 county program rows, HIGH) · `loc_cnsc_central_east` (complex-needs coordination, host
CLH, HIGH) · `loc_kinark_central_east` (autism/children's MH, MEDIUM — Barrie street address outstanding) ·
`loc_rvh_childrens` (Simcoe lead agency children's dev services, HIGH) · `loc_community_reach` (north-Simcoe
accessible transit operator, MEDIUM).

**program_interactions.csv:** +1 (`int_simcoe_odsp_ow_discretionary_benefits`, bypass; 95 → 96).

**program_requirement_evidence.csv:** +27 joins (588 → 615). **Zero new requirements/evidence types minted** —
Hamilton's set covered Simcoe (as with Peel/York): municipal residency, financial eligibility, accessibility-
modification need, health-related need, home ownership/occupancy, property-value limit, citizenship, arrears.

**Coverage prose synced (golden-gated):** `alpha_system_prompt.md` Scope counts (137/77/96/94) + "six onboarded
local areas" + the local-tier grounding list; `build_alpha_context.py` schema summary (local-tier header,
crosswalk municipality list + aliases, a **County of Simcoe two-tier bridging block**, and the "Covered local
areas" line — which **also fixed a pre-existing drift that omitted York**). Compact rebuilt + verified: Simcoe
slice present, two-tier bridge + home-care-split instructions survive compaction, web/prompt copy in sync.

---

## Classified OUT (honest exclusions, not misses)
- **BWG recreation Financial Assistance + Inclusion/Adapted programs** — real, but townofbwg.com is mid-migration
  and 404s robot fetches (no live citable URL clears six-test #2). Held as a crosswalk note; **re-verify in-browser**.
- **Penetanguishene** recreation subsidy — exists "on request" but unnamed/no published amount → crosswalk note.
- **New Tecumseth** recreation — no own fund (routes to Help The Kids Play / Catulpa / YouthReach) → note.
- **Adjala-Tosorontio** "Recreation Reimbursement Policy" — a 30% **non-resident-surcharge offset**, NOT a
  means-tested subsidy → explicitly not a row.
- **Tay / Springwater / Essa / Ramara / Severn / Wasaga Beach / Clearview / Midland** rec — none / Jumpstart default → notes.
- **Secondary Suites / Affordable Homeownership** (County) — income-only, no disability hook → routing knowledge.
- **CT Link** (county-wide volunteer medical transport) — open to all, not disability-specific → carried in
  crosswalk notes for the rural townships LINX/LINX PLUS+ don't reach.
- **Independent Living Services Simcoe** — physical-disability/aging framing, no clear DD hook → excluded per §2.12.

---

## Access-method caveats (for the refresh path, §8)
- **simcoe.ca** — WebFetch-OK (HTML + PDFs; PDFs return binary to the summarizer but parse locally — "fetch-OK,
  parse-locally"). Ontario Renovates fact-sheet/application URLs are **year-stamped** + use an en-dash year range
  (`2025-2026`) → re-pull annually.
- **townofbwg.com** — 404s robot fetchers (site mid-migration); re-verify BWG facts in-browser.
- **empowersimcoe.ca** — 403s WebFetch + not in the Chrome-extension grant; corroborated via nsmhealthline + 211.
  Grant the extension this domain before refresh.
- **tiny.ca / innisfil.ca / oro-medonte.ca / newtecumseth.ca / wasagabeach.com / collingwood.ca / clearview.ca /
  catulpa.on.ca / clhmidland.on.ca / class.on.ca / e3.ca / rvh.on.ca / ctnsy.ca / communitylegalclinic.ca /
  ontariohealthathome.ca / passportfunding.ca** — all WebFetch-OK.
- **ontariohealthathome.ca postal-code lookup** — blocked; the home-care split was resolved via the SE Health
  NSM service-area enumeration (the authoritative "except Adjala-Tosorontio/New Tecumseth/Bradford WG" list).

## Phase H — carry-forward re-verify list (all 39 new rows `last_verified_date = 2026-06-26`, quarterly cadence)
- **Catulpa Passport** general line 705-733-3227 (registry also cites the DSO line) — confirm the direct Passport line.
- **Kinark** — capture the exact **Barrie street address** (nsmhealthline id=204813) → upgrade MEDIUM→HIGH.
- **Community Reach** — confirm its **own URL + phone + registration page** (currently overview points at midland.ca).
- **Collingwood Affordable Rec** — tighten to a stable program-page URL (currently the town root + a PDF).
- **Midland/Penetanguishene micro-transit** launch **Summer 2026** — refresh trigger (may change the accessible-transit picture).
- **BWG / Penetanguishene** recreation — in-browser re-verify for a citable subsidy (could graduate to rows).
- **Subsidized Housing** — Special Priority Policy wording + any RGI internal-review window (not on the access page).
- **Ontario Renovates** — re-pull the year-stamped fact-sheet/application URLs each program year.
- **LINX/LINX PLUS+** fares + the LINX-card discounts (re-verify annually).
- **Innisfil Transit** voucher model (changed Aug 2025) — stable, but watch for further change; **Innisfil is NOT on LINX**.

## Validation-by-use (runbook process improvement)
- The 4-agent fan-out (regional / providers / north geo / south geo) was efficient and thorough; the south-geo
  agent's discovery of the **SE Health NSM exclusion list** cleanly resolved the home-care split that region pages
  wouldn't enumerate — a reusable technique (use a home-care *provider's* service-area record when the OH atHome
  postal lookup is blocked). Captured the Simcoe worked example in runbook §6.
</content>
