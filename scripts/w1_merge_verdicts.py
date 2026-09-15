#!/usr/bin/env python3
"""
w1_merge_verdicts.py — session W1, 2026-08-22.

Attaches verifier verdicts to the candidate register.

⚠ **WHAT THIS DOES NOT DO: it does not rewrite the evidence fields.** A verdict's corrections are
prose — "the form is called X, not Y", "the page adds a 30-day cliff", "the citation is a staff
report, not the by-law" — and turning prose into a catchment or a cost is judgement, not parsing.
This wave has now measured twelve separate defects caused by a parser making a convenient
assumption about text it did not understand; auto-applying corrections would be the thirteenth
and the most damaging, because the whole point of those corrections is that they are subtle.

So the merge makes the verdict and the correction VISIBLE AND ATTACHED to the row, and the row
author decides. Four columns are added:

    verdict       SHIP · SHIP-WITH-CORRECTION · SHIP-THIN · EDIT · REJECT · ABSENCE · PHONE
    what_moved    the verifier's own words on what changed — the load-bearing field
    verify_notes  catchment-per-municipality, dated facts, phone-ledger items, reject evidence
    verified_in   which batch file, so any verdict can be read back in full

`low` confidence still does not ship, and a REJECT verdict overrides a finder's confidence.

    python3 scripts/w1_merge_verdicts.py --area waterloo --dry-run
"""
import argparse
import collections
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from w1_verdict_rollup import parse as parse_verdicts  # noqa: E402

NEW_COLS = ["verdict", "what_moved", "verify_notes", "verified_in"]
# ⚠ CONCEPT rules, not exact labels — the same defect that cost the extractor 37% of its field
# instances. Verifiers qualify their labels: `What moved (correction QUOTES BOTH SIDES):`,
# `Catchment, per municipality:`, `If REJECT:`. Exact matching dropped 81 of 193 `what moved`
# notes, the single most important column in the merge.
CAPTURE_RULES = [
    (r'^what\s+moved|^what\s+changed|^correction', "what_moved"),
    (r'^catchment|^dated\s+facts|^phone\s+ledger|^if\s+reject|^note\s+on\s+the\s+pool',
     "verify_notes"),
]


def capture_col(label):
    import re as _re
    t = _re.sub(r'\s+', ' ', label.strip().lower().rstrip(':'))
    for pat, col in CAPTURE_RULES:
        if _re.search(pat, t):
            return col
    return None


def blocks(path):
    """Yield (cand_id, {field: text}) for each verdict block, values multi-line."""
    text = path.read_text(encoding="utf-8", errors="replace")
    parts = re.split(r'^#{2,4}\s+', text, flags=re.M)[1:]
    for part in parts:
        lines = part.splitlines()
        m = re.match(r'^([A-Z]\d{3})\b', lines[0].strip())
        if not m:
            continue
        out, cur = collections.defaultdict(list), None
        for ln in lines[1:]:
            # ⚠ A NEW FIELD STARTS ONLY AT COLUMN 0. Verifiers write `- **What moved:**` with an
            # empty value and the substance as INDENTED SUB-BULLETS, each of which is itself
            # `  - **Bold lead-in.** prose`. Matching field labels at any indentation read those
            # sub-bullets as new (unknown) fields, reset the capture, and threw away the entire
            # body of the most important column — 81 of 193 rows lost their `what moved` note on
            # the first run. Indentation is the structure here; the label pattern is not.
            fm = re.match(r'^[-*]\s*\*\*(.+?):?\*\*:?\s*(.*)$', ln)
            if fm:
                cur = capture_col(fm.group(1))
                if cur and fm.group(2).strip():
                    out[cur].append(fm.group(2).strip())
            elif cur and ln.strip():
                out[cur].append(ln.strip().lstrip('-* '))
        yield m.group(1), {k: re.sub(r'\s+', ' ', " ".join(v))[:4000] for k, v in out.items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--area", required=True)
    ap.add_argument("--pool-dir", default="notes/w1_pool")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    d = ROOT / a.pool_dir / a.area / "verify_batches"
    verdicts, detail, source = {}, {}, {}
    for p in sorted(d.glob("*_verdicts.md")):
        for cid, v in parse_verdicts(p):
            verdicts[cid] = v; source[cid] = p.name
        for cid, f in blocks(p):
            detail[cid] = f

    reg = ROOT / a.pool_dir / a.area / f"{a.area}_pool_v2.csv"
    rows = list(csv.DictReader(reg.open(encoding="utf-8")))
    cols = [c for c in rows[0].keys()] + [c for c in NEW_COLS if c not in rows[0]]

    merged = moved = unverified = 0
    for r in rows:
        for c in NEW_COLS:
            r.setdefault(c, "")
        v = verdicts.get(r["cand_id"])
        if not v:
            if r["confidence"] != "low" and r.get("kind") != "amendment":
                unverified += 1
            continue
        r["verdict"] = v
        r["verified_in"] = source[r["cand_id"]]
        f = detail.get(r["cand_id"], {})
        r["what_moved"] = f.get("what_moved", "")
        r["verify_notes"] = f.get("verify_notes", "")
        # The verdict now governs the disposition. A finder's `high` does not survive a REJECT.
        r["proposed_disposition"] = v
        merged += 1
        if v != "SHIP":
            moved += 1

    c = collections.Counter(r["verdict"] for r in rows if r["verdict"])
    print(f"{a.area}: {merged} verdict(s) merged; {unverified} verifiable row(s) still unverified")
    for k, n in sorted(c.items(), key=lambda kv: -kv[1]):
        print(f"   {k:<22} {n:>4}")
    with_moved = sum(1 for r in rows if r.get("what_moved"))
    print(f"   rows carrying a 'what moved' note: {with_moved}")
    if a.dry_run:
        print("\n(dry run — nothing written)")
        return 0
    with reg.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\n")
        w.writeheader(); w.writerows(rows)
    print(f"\nwritten to {reg.relative_to(ROOT)} ({len(cols)} columns)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
