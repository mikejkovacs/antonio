#!/usr/bin/env python3
"""
w1_extract_table_leads.py — session W1, 2026-08-21.

Finders write some of their findings as MARKDOWN TABLES, and `w1_extract_pool_candidates.py`
reads only `### Name` + `- **Field:**` blocks. So a table of bodies is invisible to ingest —
the ninth distinct way this wave has found for finished work to vanish, and the one an
adversarial critic caught rather than a self-test.

**These go to a LEADS file, never to the register.** A table row carries a name and a column or
two; it does not carry the six-test evidence a candidate row asserts. Promoting table rows to
`VERIFY-FIRST` candidates would inflate the pool with entries that look like findings and are
not. The register stays a record of evidenced blocks; this makes the rest VISIBLE, which is the
whole complaint.

The highest-value case is the SEAC roster. The standing axis checklist says every school board's
Special Education Advisory Committee publishes its MEMBER ASSOCIATIONS — "a curated list of the
area's real disability organisations that no directory reproduces" — and finders in at least two
areas wrote those rosters as tables, where none of them reached the pool.

    python3 scripts/w1_extract_table_leads.py --area waterloo
"""
import argparse
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import w1_extract_pool_candidates as X  # noqa: E402

# A header naming an ENTITY column. Without one, the first cell is not a body's name.
ENTITY_HDR = re.compile(r'\b(organisation|organization|agency|body|bodies|programme|program|'
                        r'provider|entity|name|service|site)\b', re.I)
# Probe logs, verdict tables and contact rosters: real content, but not a list of candidates.
# `verdict` is the important one — Ottawa's lead-triage tables are DISPOSITIONS, and ingesting
# them would re-add every lead the triage had just ruled out.
NOT_CANDIDATES = re.compile(r'\b(url|http|bytes|status|query|probe|result|node|page|modified|'
                            r'entries|verdict|claim|grain|method|role|ext\.?|email|token|'
                            r'scanned|hits in|grep)\b', re.I)


def tables(path):
    txt = path.read_text(encoding="utf-8", errors="replace")
    for m in re.finditer(r'((?:^\|.*\|\s*$\n){4,})', txt, re.M):
        lines = m.group(1).strip().splitlines()
        if len(lines) < 3 or not re.match(r'^\|[\s:|-]+\|$', lines[1].strip()):
            continue
        hdr = lines[0]
        if NOT_CANDIDATES.search(hdr) or not ENTITY_HDR.search(hdr):
            continue
        cols = [c.strip() for c in hdr.strip('|').split('|')]
        for row in lines[2:]:
            cells = [re.sub(r'[*`\[\]]', '', c).strip() for c in row.strip('|').split('|')]
            if not cells or len(cells[0]) < 6:
                continue
            yield hdr, cols, cells


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--area", required=True)
    a = ap.parse_args()
    reg = ROOT / "notes" / "w1_pool" / a.area / f"{a.area}_pool_v2.csv"
    rows = list(csv.DictReader(reg.open(encoding="utf-8")))
    hay = [X.ascii_lower(r["name"] + " " + r.get("urls", "")) for r in rows
           if not X.GAP_ROW.search(r["name"])]

    out, seen = [], []
    # CLASS 2 — NAMED BLOCKS THAT CARRY NO REQUIRED FIELD.
    # The register requires a block to carry catchment / hook / urls / contact, which is what
    # keeps section headings out of it. But finders also describe real bodies in PROSE under a
    # heading, with only a stray labelled field: Hotel Dieu Shaver, Pathstone Walk-In Clinic,
    # Fedcap, SmartStart Hub, Niagara Gatekeepers, Work Link and BICR are all like this, and
    # London's 131 KB narrative file contributed zero rows for the same reason.
    # They are not candidate rows — nobody has attached six-test evidence to them — but they are
    # certainly not nothing. Same treatment as tables: visible, and honestly labelled as leads.
    ORGISH = re.compile(r'\b(Centre|Center|Services?|Society|Association|Foundation|Clinic|'
                        r'Hospital|Network|Alliance|Council|House|Home|Institute|Agency|Program|'
                        r'Inc\.?|Hub|Team|Living|Support|College|School|Board|Ontario|Canada)\b')
    SECTIONISH = re.compile(r'^(headline|summary|counts?|log|scope|method|the |what |why |how |'
                            r'three most|top |results?|verdicts?|dispositions?|notes?|appendix|'
                            r'coverage|findings?|new-row|corrections?)\b', re.I)
    for p in sorted((ROOT / "notes" / "w1_pool" / a.area / "findings").glob("*.md")):
        for head, f in X.parse_blocks(p):
            if X.REQUIRED_ANY & set(f):
                continue                        # a real candidate; the register handles it
            name = X.clean_name(head)
            if len(name) < 8 or SECTIONISH.match(name) or not ORGISH.search(name):
                continue
            if X.already_present(name, hay) or X.already_present(name, seen):
                continue
            seen.append(X.ascii_lower(name))
            out.append({"name": name, "detail": "narrative block, no candidate fields · "
                        + " · ".join(f"{k}: {v}" for k, v in f.items())[:400],
                        "source_file": p.name, "table_header": "(narrative block, not a table)"})

    for p in sorted((ROOT / "notes" / "w1_pool" / a.area / "findings").glob("*.md")):
        for hdr, cols, cells in tables(p):
            name = cells[0]
            # A lead must LOOK LIKE A BODY. The first cut returned record ids ("176331"),
            # category headings ("Sport, recreation and arts") and service-type labels
            # ("Group Home") — real content, but not organisations, and a lead pile full of
            # them is as useless as no lead pile.
            if not re.search(r'[A-Za-z]', name) or re.fullmatch(r'[\d\s/,&-]+', name):
                continue
            detail = " ".join(cells[1:])
            has_evidence = bool(re.search(r'https?://|\b\d{3}[-.\s]\d{3}[-.\s]\d{4}\b|'
                                          r'\b[A-Z]\d[A-Z]\s?\d[A-Z]\d\b|\bwww\.', detail))
            proper = len(re.findall(r'\b[A-Z][a-z]{2,}', name)) >= 2
            if not (has_evidence or proper):
                continue
            if X.already_present(name, hay) or X.already_present(name, seen):
                continue
            seen.append(X.ascii_lower(name))
            out.append({"name": name,
                        "detail": " · ".join(f"{c}: {v}" for c, v in zip(cols[1:], cells[1:]) if v)[:600],
                        "source_file": p.name, "table_header": hdr.strip()[:200]})
    dest = ROOT / "notes" / "w1_pool" / a.area / f"{a.area}_table_leads.csv"
    with dest.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["name", "detail", "source_file", "table_header"],
                           lineterminator="\n")
        w.writeheader(); w.writerows(out)
    print(f"{a.area}: {len(out)} table leads not represented in the {len(rows)}-row register "
          f"-> {dest.relative_to(ROOT)}")
    for r in out[:8]:
        print(f"   {r['name'][:64]:<66} {r['source_file']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
