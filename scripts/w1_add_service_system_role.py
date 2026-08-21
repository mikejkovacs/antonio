#!/usr/bin/env python3
"""
w1_add_service_system_role.py — session W1, step 0, 2026-08-21. One-shot, idempotent.

Adds `service_system_role` to `data/local_resources.csv` and tags the rows that ARE the
delivery body for one of `geography_crosswalk`'s service-system columns.

WHY A COLUMN AND NOT A MAP IN THE VALIDATOR. The cross-surface check needs to know which
resource is the DSO office, which is the home-care branch, which is the CTC. Deriving that
from names is string matching over prose — the thing the check exists to avoid. Holding it
as a hand-maintained id list inside `validate_data.py` drifts the moment a wave onboards an
area and forgets to add its rows, which is a silent failure of exactly the kind R1's
Burlington defect was. As a column it sits next to the row it describes, and X3
(completeness) fires when a covered municipality names a service system that no tagged row
serves — so forgetting to tag is loud, not quiet.

STORE-ONLY. `service_system_role` is not in `build_alpha_context.COMPACT_FIELDS`, which is a
render allowlist, so core and every slice stay byte-identical. Verified by regenerating and
diffing.

The tags below are read off the rows themselves — each row's own name states the body it is,
and its `serves_municipalities` is the catchment the crosswalk column must agree with. No
new facts are asserted here.
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATH = ROOT / "data" / "local_resources.csv"
COL = "service_system_role"

ROLES = {
    # ── cmsm: the Service System Manager's own social-services front door ──────────────
    # Hamilton deliberately has none: W0 recoded hamilton/cmsm_social_services_office
    # `not-applicable` on 2026-08-20 because no standalone row was authored on purpose.
    "loc_toronto_employment_social_services": "cmsm",
    "loc_peel_human_services": "cmsm",
    "loc_halton_social_services": "cmsm",
    "loc_york_community_health_services": "cmsm",
    "loc_county_simcoe_social": "cmsm",
    # ── dso_region: the adult developmental-services front door ────────────────────────
    "loc_dsohnr": "dso_region",
    "loc_dsocwr": "dso_region",
    "loc_dso_toronto": "dso_region",
    "loc_dso_central_east": "dso_region",
    # ── oh_athome_region: the home-care branch ─────────────────────────────────────────
    "loc_oh_athome_hnhb": "oh_athome_region",
    "loc_oh_athome_peel_halton": "oh_athome_region",
    "loc_oh_athome_toronto": "oh_athome_region",
    "loc_oh_athome_york": "oh_athome_region",
    "loc_oh_athome_nsm": "oh_athome_region",
    # ── ctc_name: the children's treatment centre / its host ───────────────────────────
    "loc_rjchc": "ctc_name",
    "loc_erinoakkids": "ctc_name",
    "loc_holland_bloorview": "ctc_name",
    "loc_ctn_simcoe_york": "ctc_name",
}


def main():
    rows = list(csv.DictReader(PATH.open(encoding="utf-8")))
    header = list(rows[0].keys())
    if COL not in header:
        header.append(COL)
    ids = {r["resource_id"] for r in rows}
    unknown = sorted(set(ROLES) - ids)
    if unknown:
        print(f"ERROR: unknown resource_id(s): {', '.join(unknown)}", file=sys.stderr)
        return 1
    for r in rows:
        r[COL] = ROLES.get(r["resource_id"], r.get(COL) or "")
    with PATH.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=header, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"tagged {sum(1 for r in rows if r[COL])} of {len(rows)} local resources")
    return 0


if __name__ == "__main__":
    sys.exit(main())
