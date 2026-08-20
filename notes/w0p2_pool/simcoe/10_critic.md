# Simcoe W0P2 — ADVERSARIAL CRITIC report (10_critic)

**Status: IN PROGRESS — being re-saved as work completes. If this line is still here, the critic was killed mid-run; trust only sections marked DONE.**

## §1 — VERDICT
(pending)

## §2 — ZERO-COVERAGE AXES
Preliminary register greps (2026-08-19):
- **hospice / palliative under-65: ZERO hits in simcoe_pool.csv** ("hospice|palliative" matched nothing across 276 candidates). Candidate EMPTY axis.
- sexuality/relationships: only SMDHU body row (S136). Candidate EMPTY (stigmatised-class rule applies).
- emergency vulnerable-person registries: only Tay AFNR (S029). No police/paramedic registry, no Project Lifesaver. Candidate THIN/EMPTY.
- DTC/RDSP application help: no dedicated candidate. Candidate EMPTY.
- adapted sport: THIN — CADS Huronia (S065), SCI Ontario Barrie (S063); Special Olympics community programmes not enumerated.
- justice: CNSC Dual Diagnosis Justice Case Management (S197) + Waypoint dual diagnosis (S256) — likely COVERED/THIN.
- food security w/ hook: Meals-on-Wheels axis swept (S072-S076) — COVERED pending gate check.
- Toronto four (Indigenous/francophone/EarlyON/fee-for-service): modality 07 exists; 09_francophone_gapfill stub (514 bytes) — check.
- Hamilton two: epilepsy = claimed absence, corroborated twice (S077, S273) — being tested; meals = covered.
- York three: SEAC (modality 08) · parent associations · community transport — check.

## §3 — STRUCTURAL CRITICISMS
(pending)

## §4 — CLAIMS AUDITED
DRAFT NOTES (being expanded):
- **S267 NAME COLLISION, HIGH STAKES:** register says `already_carried: yes — inventory carries "F.A.I.R. Innisfil"` and dispositions the **Innisfil Fair Transit Program** as DEPTH. But `prog_innisfil_fair` is the RECREATION fee-assistance programme; the Fair Transit Program is a different, UNCARRIED income-tested TRANSIT fare product (50% off all rides, 30-ride-cap exemption, 2 free food-bank return trips/month). Two programmes, near-identical names, one town. → S267 must be re-dispositioned NEW CANDIDATE (NEEDS-VERIFICATION — eligibility prose lives in the application PDF at online.innisfil.ca/Transit). Its URL is also the legacy `.aspx` path FINDER-05-D says is one config change from dead.
- **CONSEQUENCE — the `low_income_transit_fare` VERIFIED ABSENCE (browser §13, S017, S018) is REFUTED at AREA level.** The three-system enumeration (Barrie/Orillia/LINX) is sound for those three systems, but the service area has at least six municipal transit systems (Barrie, Orillia/OWLS, LINX, BWG Transit, Innisfil Transit, Mid-Pen; plus Colltrans/Wasaga), and Innisfil Transit publishes an income-tested fare product — recorded by the sweep itself at S267 without anyone noticing it contradicts the §13 headline. Write the cell as: absent on Barrie/Orillia/LINX, FILLED in Innisfil, unswept elsewhere.
- **ADJ-06's Barrie illustration is INVERTED by S013:** the adjudication argues fee assistance "unlocks" the paid 1:1 inclusion support in Barrie — but S013 quotes recACCESS listing "1:1 Inclusion Support Services" under INELIGIBLE uses. The precedent decision stands; the Barrie rationale is backwards, and the answer-level fact (recACCESS cannot pay for 1:1 support) must ship.
- ADJ-12 counts VERIFIED against data/: 16 rows named all lack Barrie+Orillia in serves_municipalities (measured myself) + loc_oh_athome_nsm = 17 ✓; the 5 must-not-touch sub-county rows verified sub-county ✓. Wording quibble: 4 of the 17 (karis 34, dso/ctn/ysan 25) carry multi-area lists, not "the complete 16-member list".
- Orillia OW office address conflict WITHIN the pool, unflagged: C03-5 (simcoe.ca live) says 250 West St N Unit 6; SNOWBALL-06-A (legal clinic page, wp-json modified 2018) says 50 Andrew St S 2nd Floor. Also "seven offices" (C03-5) vs "six offices" (legal clinic). 06 marked addresses NV; the conflict itself was never adjudicated.

## §5 — HUNT RECORD
- Register greps: hospice/palliative, sexuality, justice, registry, DTC/RDSP, food, sport, epilepsy across simcoe_pool.csv (276 rows confirmed; disposition counts re-derived: 124 SHIP-family, 59 NV-family, 39 DEPTH, 29 ABSENCE, ... matches header within grouping).
- (web hunts pending)
