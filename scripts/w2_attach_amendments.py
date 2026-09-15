#!/usr/bin/env python3
"""
w2_attach_amendments.py — session W2, 2026-09-14.

**The Windsor critic's loop-audit finding L1: nine of nine pass-2/3 corrections were written
correctly, quoted both sides, named an existing row — and NONE landed.** The extractor's
`clean_name` strips the "— CORRECTION to Wnnn" tail and `already_present` then suppresses the
block as a duplicate of the row it was meant to amend. So the frozen register, and the verify
batches cut from it, carried pass-1 values: an APP fee of $63.00 where the council schedule says
$60.18; a Kingsville office nobody was told about; "private-pay" on a service that direct-bills
ODSP.

This script does not change the register (the schema is fixed and frozen). It attaches every
amending block to the row it amends and writes, per verify batch, an appendix the verifier
must read before any verdict: `verify_batches/batch_N_amendments.md`. A block AMENDS a row when
(a) its heading or first lines cite the row's `Wnnn` id, or (b) its cleaned heading names the
same organisation and it comes from a pass-2/3 file (11–15) or the critic (16).

    python3 scripts/w2_attach_amendments.py --area windsor --pool-dir notes/w2_pool
"""
import argparse
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import w1_extract_pool_candidates as X  # noqa: E402

AMEND_WORDS = re.compile(r"correction|amend|enrich|resolved|update|refut|programme list|program list|"
                         r"catchment|contact completion|reconcil", re.I)


def blocks(path):
    text = path.read_text(encoding="utf-8")
    parts = re.split(r"^(?=#{2,4} )", text, flags=re.M)
    for p in parts:
        m = re.match(r"^(#{2,4}) (.+?)\s*$", p, flags=re.M)
        if not m:
            continue
        head = m.group(2).strip()
        body = p[m.end():].strip()
        if len(body) < 60:
            continue
        yield head, body


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--area", required=True)
    ap.add_argument("--pool-dir", default="notes/w2_pool")
    a = ap.parse_args()
    d = ROOT / a.pool_dir / a.area
    rows = list(csv.DictReader((d / f"{a.area}_pool_v2.csv").open(encoding="utf-8")))
    by_id = {r["cand_id"]: r for r in rows}
    texts = [(r["cand_id"], X.ascii_lower(r["name"] + " " + r.get("urls", ""))) for r in rows]

    amendments = {}   # cand_id -> list of (source, heading, body)
    n_blocks = 0
    for path in sorted((d / "findings").glob("*.md")):
        late = bool(re.match(r"^(1[1-9]|2\d)_", path.name))
        for head, body in blocks(path):
            n_blocks += 1
            targets = set(re.findall(r"\bW\d{3}\b", head + " " + body[:400]))
            # the block's own provenance id, if this is the block that CREATED a row, is not a target
            own = {r["cand_id"] for r in rows if r["provenance"].startswith(path.name + " :: " + head[:160])}
            targets -= own
            if not targets and (late or AMEND_WORDS.search(head)):
                cn = X.clean_name(head)
                toks = [w for w in X.tokens(cn) if len(w) >= 2]
                if toks and not all(w in X.GENERIC for w in toks):
                    for cid, t in texts:
                        if cid in own:
                            continue
                        if all((re.search(r"\b" + re.escape(w) + r"\b", t) if len(w) <= 3 else w in t) for w in toks):
                            targets.add(cid)
            if not targets:
                continue
            if not (late or AMEND_WORDS.search(head) or re.search(r"\bW\d{3}\b", head)):
                continue
            for cid in targets:
                if cid in by_id:
                    amendments.setdefault(cid, []).append((path.name, head, body))

    # A row marked DUPLICATE-OF Wnnn attaches its own fields to the canonical row, so nothing
    # the duplicate carried is lost when only the canonical is verified.
    for r in rows:
        m = re.match(r"DUPLICATE-OF\s+(W\d{3})", r.get("proposed_disposition", ""))
        if m and m.group(1) in by_id:
            body = "\n".join(f"{k}: {v}" for k, v in r.items() if v and k not in ("rationale",))
            amendments.setdefault(m.group(1), []).append(
                (f"register row {r['cand_id']} (duplicate)", r["name"], body))

    out = d / f"{a.area}_amendments.csv"
    with out.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["cand_id", "name", "source", "heading", "text"])
        for cid in sorted(amendments):
            for src, head, body in amendments[cid]:
                w.writerow([cid, by_id[cid]["name"], src, head, body[:6000]])
    n = sum(len(v) for v in amendments.values())
    print(f"{a.area}: {n_blocks} blocks read; {n} amending blocks attached to {len(amendments)} rows → {out.relative_to(ROOT)}")

    vb = d / "verify_batches"
    for bpath in sorted(vb.glob("batch_*.csv")):
        if "amend" in bpath.name:
            continue
        ids = [r["cand_id"] for r in csv.DictReader(bpath.open(encoding="utf-8"))]
        hit = [i for i in ids if i in amendments]
        lines = [f"# {bpath.stem} — AMENDMENTS from passes 2–3 and the critic, per row",
                 "",
                 "**Read this before any verdict.** The batch CSV carries each row's PASS-1 values. Every block",
                 "below was written later, against that row, and quotes both sides. Where the two disagree,",
                 "the LATER block is the claim to test — and your 'what moved' line says which of the two the",
                 "source actually supports.", ""]
        for cid in ids:
            if cid not in amendments:
                continue
            lines.append(f"## {cid} — {by_id[cid]['name']}")
            for src, head, body in amendments[cid]:
                lines.append(f"### from `{src}` — {head}")
                lines.append(body[:4000]); lines.append("")
        (vb / f"{bpath.stem}_amendments.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"  {bpath.stem}: {len(hit)}/{len(ids)} rows carry amendments")
    return 0


if __name__ == "__main__":
    sys.exit(main())
