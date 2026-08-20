#!/usr/bin/env python3
"""Consolidate the Simcoe W0P2 per-modality *_extract.md files into simcoe_pool.csv.

Header matches notes/w0p2_pool/toronto_pool_PARTIAL.csv exactly, so the two registers are
directly comparable. cand_id is S001... assigned in modality order, then record order.

Deliberately does NOT dedup across modalities. Independent rediscovery by two finders is a
CONFIDENCE SIGNAL, and cross-family dedup is where that signal usually gets destroyed (the
Toronto register kept its `modality` column for exactly this reason: 36 of 198 candidates were
found by two or more modalities). The orchestrator's adjudications file records the overlaps
it has settled by hand.

Re-run any time; it is idempotent and reads only what is on disk.
    python3 notes/w0p2_pool/simcoe/build_simcoe_register.py
"""
import csv
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent

HEADER = [
    "cand_id", "name", "kind", "modality", "catchment", "disability_hook", "ages", "cost",
    "route", "urls", "contact", "currency_evidence", "confidence", "already_carried",
    "proposed_disposition", "rationale", "provenance",
]

# extract file -> modality label used in the `modality` column
MODALITIES = [
    ("01_municipal_extract.md", "01_municipal"),
    ("02_211index_extract.md", "02_211index"),
    ("03_cmsm_extract.md", "03_cmsm"),
    ("04_provlocal_extract.md", "04_provlocal"),
    ("05_news_extract.md", "05_news"),
    ("06_snowball_extract.md", "06_snowball"),
    ("07_blindspots_extract.md", "07_blindspots"),
    ("08_seac_assoc_extract.md", "08_seac_assoc"),
    ("09_francophone_gapfill_extract.md", "09_francophone"),
    ("10_critic_extract.md", "10_critic"),
    ("11_critic2_extract.md", "11_critic2"),
    ("12_library_extract.md", "12_library"),
    ("13_critic3_extract.md", "13_critic3"),
]

# extract field name -> csv column
FIELD_MAP = {
    "CATCHMENT": "catchment",
    "DISABILITY_HOOK": "disability_hook",
    "AGES": "ages",
    "COST": "cost",
    "ROUTE": "route",
    "URLS": "urls",
    "CONTACT": "contact",
    "CURRENCY_EVIDENCE": "currency_evidence",
    "FINDER_CONFIDENCE": "confidence",
    "ALREADY_CARRIED": "already_carried",
    "SUGGESTED_DISPOSITION": "proposed_disposition",
    "RATIONALE": "rationale",
    "KIND": "kind",
}

HEAD_RE = re.compile(r"^###\s+(?:(\d+)[.)]\s*)?(.+?)\s*$")
FIELD_RE = re.compile(r"^([A-Z][A-Z_]+):\s*(.*)$")


def parse(path: pathlib.Path, modality: str):
    """Yield one dict per '### ' record. Fields continue onto following lines."""
    records = []
    cur = None
    field = None
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.rstrip()
        m = HEAD_RE.match(line)
        if m:
            if cur:
                records.append(cur)
            cur = {"name": m.group(2).strip(), "modality": modality}
            field = None
            continue
        if cur is None:
            continue  # preamble before the first record
        if line.strip() in ("---", ""):
            field = None
            continue
        fm = FIELD_RE.match(line)
        if fm:
            key, val = fm.group(1), fm.group(2).strip()
            if key == "AXIS":  # only finder 07 emits this; fold it into provenance
                cur["provenance"] = f"axis={val}"
                field = None
                continue
            if key == "SOURCE_SECTION":
                prev = cur.get("provenance", "")
                cur["provenance"] = f"{prev}; {val}".strip("; ") if prev else val
                field = "provenance"
                continue
            col = FIELD_MAP.get(key)
            if col:
                cur[col] = val
                field = col
            else:
                field = None
            continue
        if field:  # continuation line
            cur[field] = (cur.get(field, "") + " " + line.strip()).strip()
    if cur:
        records.append(cur)
    return records


def main() -> int:
    rows, missing, counts = [], [], {}
    n = 0
    for fname, modality in MODALITIES:
        p = HERE / fname
        if not p.exists() or p.stat().st_size < 400:
            missing.append(f"{fname} ({'absent' if not p.exists() else 'stub'})")
            continue
        recs = parse(p, modality)
        counts[modality] = len(recs)
        for r in recs:
            n += 1
            r["cand_id"] = f"S{n:03d}"
            if not r.get("provenance"):
                r["provenance"] = modality
            rows.append({k: r.get(k, "") for k in HEADER})

    out = HERE / "simcoe_pool.csv"
    with out.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=HEADER)
        w.writeheader()
        w.writerows(rows)

    print(f"wrote {out} — {len(rows)} candidates")
    for m, c in counts.items():
        print(f"  {m:<16} {c:>4}")
    disp = {}
    for r in rows:
        d = (r["proposed_disposition"] or "UNSTATED").split()[0].strip("*` ")
        disp[d] = disp.get(d, 0) + 1
    print("  dispositions:", ", ".join(f"{k} {v}" for k, v in sorted(disp.items(), key=lambda x: -x[1])))
    # NO-ELIGIBILITY-PROSE, broken down by kind and disposition (ADJ-14).
    # A flat count misleads: an `absence` has no eligibility prose BY DEFINITION, and a
    # `correction` inherits the carried row's. Reporting the bare percentage compares an
    # absence, a correction and an unverified provider as though they were the same debt.
    nep = [r for r in rows if "NO-ELIGIBILITY-PROSE" in (r["disability_hook"] or "")]
    by_kind = {}
    for r in nep:
        k = (r["kind"] or "unstated").split()[0]
        by_kind[k] = by_kind.get(k, 0) + 1
    print(f"  NO-ELIGIBILITY-PROSE: {len(nep)}/{len(rows)} raw — by kind: "
          + ", ".join(f"{k} {v}" for k, v in sorted(by_kind.items(), key=lambda x: -x[1])))

    # The actionable queue: records where quoted eligibility is the RIGHT test and the
    # disposition asserts they are ready to ship.
    actionable = [
        r for r in nep
        if (r["proposed_disposition"] or "").upper().startswith("SHIP")
        and (r["kind"] or "").startswith(("program", "provider"))
    ]
    print(f"  -> SHIP + (program|provider) + no prose: {len(actionable)}  <- THE ACTIONABLE QUEUE")
    for r in actionable:
        print(f"       {r['cand_id']} [{r['kind']}] {r['name'][:66]}")
    pending = sum(1 for r in nep
                  if (r["proposed_disposition"] or "").upper().startswith("NEEDS-VERIFICATION"))
    print(f"  -> NEEDS-VERIFICATION + no prose: {pending}  (correctly flagged, not a defect)")
    if missing:
        print("  NOT YET FOLDED IN:", "; ".join(missing))
    return 0


if __name__ == "__main__":
    sys.exit(main())
