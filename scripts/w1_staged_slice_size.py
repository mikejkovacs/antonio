#!/usr/bin/env python3
"""
w1_staged_slice_size.py — 2026-08-28.

Projects each area's slice size from the AUTHORING STAGING files, before they are merged.

**Run it through the renderer's own rules or it lies.** A first pass at this measured raw CSV
field lengths and reported Durham at 117% and Waterloo at 122% of the ceiling. Both were wrong:
`COMPACT_TRUNCATE` cuts four program fields at render, `COMPACT_TRUNCATE_LOCAL` cuts
`plain_language_summary` to 400 characters on local resources, and repeated URLs are emitted
once. Applying those three brought the same data to 96% and 101% — the difference between
"re-open the budget decision" and "drop a row".

    python3 scripts/w1_staged_slice_size.py
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build_alpha_context as b  # noqa: E402
import validate_data as V  # noqa: E402

import os as _os
STAGE = ROOT / _os.environ.get("W_STAGE", "notes/w1_pool/authoring")
AREAS = _os.environ.get("W_AREAS", "ottawa,durham,waterloo,london,niagara").split(",")
TRUNC = {"programs": b.COMPACT_TRUNCATE, "local_resources": b.COMPACT_TRUNCATE_LOCAL}


def area_tokens(area):
    chars = rows = 0
    for table in ("programs", "local_resources"):
        fields, trunc = b.COMPACT_FIELDS[table], TRUNC[table]
        for f in sorted(STAGE.glob(f"{area}_batch*_{table}.csv")):
            for r in csv.DictReader(f.open(encoding="utf-8")):
                rows += 1
                n = len(f"--- x ({r.get('name', '')})") + 2
                seen_url = set()
                for c in fields:
                    v = (r.get(c) or "").strip()
                    if not v:
                        continue
                    if c in trunc:
                        v = b.truncate_field(v, trunc[c])
                    if c.endswith(("_url", "_urls")):
                        if v in seen_url:
                            continue
                        seen_url.add(v)
                    n += len(c) + len(v) + 5
                chars += n
    return rows, int(chars * b.TOKENS_PER_CHAR["slice"])


def main():
    core = b.real_tokens(b.build_core(), "core")
    cap = min(V.SIZE_FAIL_SLICE_TOKENS, V.SIZE_FAIL_PREFIX_TOKENS - core)
    warn = V.SIZE_WARN_SLICE_TOKENS
    print(f"core {core:,} · slice budget: warn {warn:,} / fail {cap:,}\n")
    print(f"  {'area':<9}{'rows':>6}{'tokens':>10}{'% fail':>8}  status")
    over = []
    for a in AREAS:
        rows, tok = area_tokens(a)
        if not rows:
            print(f"  {a:<9}{'—':>6}{'—':>10}{'—':>8}  no staging files yet")
            continue
        if tok > cap:
            st = f"OVER by {tok - cap:,} (~{(tok - cap) // max(1, tok // rows)} rows)"
            over.append(a)
        elif tok > warn:
            st = "over the warn line"
        else:
            st = "fits"
        print(f"  {a:<9}{rows:>6}{tok:>10,}{100 * tok / cap:>7.0f}%  {st}")
    print("\n  Measured through the renderer's own truncation and URL de-duplication — raw field "
          "lengths overstate by ~20 points and would reopen a decision that does not need it.")
    if over:
        print(f"  ⚠ {', '.join(over)} exceed the fail budget. Collision resolution will drop some "
              f"duplicate rows; re-run after that before treating it as a real overshoot.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
