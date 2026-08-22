#!/usr/bin/env python3
"""
w1_extract_corrections.py — session W1, 2026-08-22.

Harvests CORRECTIONS to existing register rows into `<area>_corrections.csv`.

**The eleventh ingest defect, and the one that mattered most.** Every earlier fix was about
surfacing new BODIES. But the corroboration passes do not produce bodies — they produce EDITS:
a second witness, a fee the first source omitted, a dead domain, a wrong extension. Ottawa's
`_subagent_p13a_corroborate.md` is 88 KB in which **17 SHIP proposals returned 17
corroborated-WITH-CORRECTION and ZERO clean**, and none of it reached the pool, because a
correction block carries no `catchment`/`urls`/`contact` and so failed the candidate gate.

The consequence is worse than a missing row. A missing body is absent; a missed correction means
a row **ships wrong** — O172 asserts the CHEO Access Team without recording that it *is* Ottawa's
SmartStart Hub, a term appearing in 0 of 508 register rows.

A correction is identified by its heading naming a register id (`### O075 — Name`), which is how
the corroboration brief asks for them. Corrections are NOT candidates and never get a `cand_id`:
they are edits, and verification consumes them beside the register.

    python3 scripts/w1_extract_corrections.py --area ottawa
"""
import argparse
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import w1_extract_pool_candidates as X  # noqa: E402

# The corroboration brief's own field names, plus the variants finders actually write.
FIELDS = [
    ("second_witness", r"second witness|corroborat|independent (source|witness)|other source"),
    ("what_changed",   r"what it adds or changes|what changed|correction|adds or changes|"
                       r"what moved|discrepanc"),
    ("currency",       r"currency|last verified|as of\b|dated"),
    ("verdict",        r"^verdict|^disposition|^outcome"),
    ("verifier_notes", r"notes for the verifier|verifier|^notes?\b|caveat"),
]
ID_HEAD = re.compile(r'^\s*([A-Z]\d{3})\s*[—–-]\s*(\S.*)$')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--area", required=True)
    a = ap.parse_args()
    reg = ROOT / "notes" / "w1_pool" / a.area / f"{a.area}_pool_v2.csv"
    rows = list(csv.DictReader(reg.open(encoding="utf-8")))
    ids = {r["cand_id"] for r in rows}
    by_id = {r["cand_id"]: r["name"] for r in rows}

    out, orphans = [], []
    for p in sorted((ROOT / "notes" / "w1_pool" / a.area / "findings").glob("*.md")):
        txt = p.read_text(encoding="utf-8", errors="replace")
        parts = re.split(r'^#{2,4}\s+', txt, flags=re.M)[1:]
        for part in parts:
            lines = part.splitlines()
            m = ID_HEAD.match(re.sub(r'[⭐⚠✅❌🔴🟡🟢]', ' ', lines[0]).strip())
            if not m:
                continue
            target, name = m.group(1), m.group(2).strip()
            rec = {"target_id": target, "target_name_in_register": by_id.get(target, ""),
                   "name_in_block": name[:200], "source_file": p.name}
            for col, _ in FIELDS:
                rec[col] = ""
            # ⚠ FIELD VALUES ARE MULTI-LINE. The corroboration brief asks for reasoning, so
            # finders write `- **What it adds or changes:**` and then a numbered list BELOW it.
            # Reading only the label's own line captured an empty string for the single most
            # important field — 17 corrections came back with a verdict and no change recorded.
            # Accumulate until the next labelled bullet.
            cur = None
            for ln in lines[1:]:
                fm = re.match(r'^\s*[-*]\s*\*\*(.+?)\*\*:?\s*(.*)$', ln)
                if fm:
                    label = fm.group(1).strip().lower()
                    cur = None
                    for col, pat in FIELDS:
                        if re.search(pat, label):
                            cur = col
                            rec[col] = (rec[col] + " · " + fm.group(2).strip()).strip(" ·")
                            break
                elif cur and ln.strip():
                    rec[cur] = (rec[cur] + " " + ln.strip()).strip()
            for col, _ in FIELDS:
                rec[col] = re.sub(r'\s+', ' ', rec[col])[:2000]
            if not any(rec[c] for c, _ in FIELDS):
                continue          # a bare cross-reference, not a correction
            if target not in ids:
                orphans.append((target, p.name))
            out.append(rec)

    dest = ROOT / "notes" / "w1_pool" / a.area / f"{a.area}_corrections.csv"
    cols = (["target_id", "target_name_in_register", "name_in_block"]
            + [c for c, _ in FIELDS] + ["source_file"])
    with dest.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\n")
        w.writeheader(); w.writerows(out)
    changed = sum(1 for r in out if r["what_changed"])
    print(f"{a.area}: {len(out)} correction(s) to register rows, {changed} carrying an explicit "
          f"change -> {dest.relative_to(ROOT)}")
    if orphans:
        print(f"  ⚠ {len(orphans)} correction(s) name a row id NOT in the register — the target "
              f"was itself dropped, so the correction has nothing to attach to:")
        for t, f in orphans[:6]:
            print(f"      {t}  ({f})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
