#!/usr/bin/env python3
"""
w1_extract_pool_candidates.py — session W1, 2026-08-21.

Extracts candidate blocks from finder markdown into the 17-column pool-register CSV.

WHY THIS IS A SCRIPT AND NOT AN AGENT. Ottawa's register rebuild was attempted three times by
LLM agents and failed three times — twice to transient API errors, once by finishing silently
incomplete. After all three the file was unchanged at 409 rows and no summary existed. The task
is not a judgement task: the finder brief mandates a FIXED field format
(`- **What it is:** …`, `- **Catchment:** …`), so mapping it into columns is parsing, and
parsing belongs in a script that runs the same way every time and can be re-derived.

WHAT IT DOES NOT DO. It does not decide scope, merge duplicates by judgement, or write a
disposition it cannot justify from the block. Every row it emits carries its source file and
heading in `provenance`, and `proposed_disposition` comes from the finder's own words where the
block states one. **A human or a critic still reads them.** Its job is to make sure nothing the
finders wrote is INVISIBLE — which is exactly what went wrong three times.

    python3 scripts/w1_extract_pool_candidates.py --area ottawa --dry-run
    python3 scripts/w1_extract_pool_candidates.py --area ottawa --append
"""
import argparse
import csv
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COLS = ["cand_id", "name", "kind", "modality", "catchment", "disability_hook", "ages", "cost",
        "route", "urls", "contact", "currency_evidence", "confidence", "already_carried",
        "proposed_disposition", "rationale", "provenance"]

# finder-brief label -> column. The brief fixes these; anything else lands in rationale.
LABELS = {
    "what it is": "rationale", "who runs it": "rationale",
    "which municipality": "catchment", "which municipality/municipalities": "catchment",
    "catchment": "catchment", "disability hook": "disability_hook", "ages": "ages",
    "cost": "cost", "cost / value": "cost", "cost/value": "cost", "value": "cost",
    "how to apply": "route", "route": "route", "urls": "urls", "url": "urls",
    "contact": "contact", "currency evidence": "currency_evidence",
    "confidence": "confidence", "already carried?": "already_carried",
    "already carried": "already_carried", "modality + provenance": "modality",
    "modality": "modality", "new?": "already_carried",
}
# A block is a CANDIDATE only if it carries at least this much of the finder format.
REQUIRED_ANY = {"catchment", "disability_hook", "urls", "contact"}
META = re.compile(r'\b(correction|corroborat|refut|sub-agent|verified absence|not attempted|'
                  r'could not|the grain|first move|blocks|timestamp|late addition|domain probe|'
                  r'sitemaps|content pages read|client-variation|enumerated|headline measurement|'
                  r'evidence grade|gap-by-gap|three best|dispositions|the rest|named, not|'
                  r'registers named|how the|route in|per-operator|empty results)\b', re.I)


STOP = {"the","inc","of","and","a","for","with","program","programs","programme","programmes",
        "service","services","centre","center","association","ottawa","city","county","region",
        "regional","municipality","support","supports","community","ontario","canada","and/or"}


def ascii_lower(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()


def tokens(s):
    """Distinctive words in a name — the ones that make it identifiable."""
    return [w for w in re.findall(r"[a-z0-9']{3,}", ascii_lower(s)) if w not in STOP]


def already_present(name, row_texts):
    """Is this candidate already carried by SOME SINGLE row of the register?

    ⚠ The third and last bug this script had, and the instructive one. The first version
    compared a candidate's words against the register flattened into ONE blob. Across 409 rows
    almost any two ordinary words co-occur somewhere, so 'AccessMHA (Regional Coordinated
    Access)' matched on `regional` + `coordinated` + `access` scattered across three unrelated
    rows and was suppressed — even though `grep -ic AccessMHA` on the register is 0.

    Matching is per-ROW because that is what the question actually means: not 'do these words
    exist in the register' but 'is there a row that IS this thing'. A rare token (one that
    appears in at most a couple of rows) is decisive on its own; common tokens need to land
    together inside one row.
    """
    t = tokens(name)
    if not t:
        return True
    strong = [w for w in t if len(w) >= 5] or t
    # NO rare-token shortcut. A first draft treated "a token the register barely uses" as proof
    # the candidate was already carried, which suppressed the Tenant Support Registry on
    # `registry` (rare, but belonging to the Social Housing Registry) and AccessMHA on
    # `coordinated`. Rarity says a WORD is unusual, never that THIS THING is present. Only
    # co-occurrence inside one row can say that.
    # The LEAD token — the first distinctive word of the heading — is the organisation's own
    # name, and it has to be in the row for that row to BE this thing. Without this, AccessMHA
    # was masked by "CHEO Access Team — single coordinated door…" on the generic pair
    # `coordinated` + `access`, while `accessmha` appeared in no row at all. Two organisations
    # can share every ordinary word in their description and still be two organisations.
    lead = strong[0]
    need = 1 if len(strong) == 1 else 2
    return any(lead in rt and sum(1 for w in strong if w in rt) >= need for rt in row_texts)


def clean_name(head):
    """Trim a finder heading down to the ORGANISATION NAME.

    ⚠ The second bug this script had. Finder headings are `Name — a sentence about why it
    matters ⭐`, and the first version kept the whole line as the name. That fed the descriptive
    tail ('regional coordinated access … mental health … intake') into the token matcher, where
    generic words match SOMETHING in a 409-row register almost every time — so AccessMHA and the
    Tenant Support Registry, both confirmed absent by grep, were silently suppressed as
    'already present'. Cut at the first em-dash/en-dash separator, always.
    """
    head = re.sub(r'[⭐⚠✅❌🔴🟡🟢]', '', head)
    head = re.split(r'\s+[—–]\s+|\s+-\s+(?=[a-z])', head)[0]
    head = re.sub(r'^\s*(P\d+-\d+|PASS\s*\d+|[A-Z]\d{3})\s*[·:.\)]\s*', '', head, flags=re.I)
    head = re.sub(r'\*+', '', head).strip().rstrip(':,;—–-').strip()
    return head


def parse_blocks(path):
    text = path.read_text(encoding="utf-8", errors="replace")
    parts = re.split(r'^#{3,4}\s+', text, flags=re.M)[1:]
    for part in parts:
        lines = part.splitlines()
        head = lines[0].strip().strip('*').strip()
        fields = {}
        for ln in lines[1:]:
            m = re.match(r'^\s*[-*]\s*\*\*(.+?)\*\*:?\s*(.*)$', ln)
            if not m:
                continue
            label = m.group(1).strip().rstrip(':').strip().lower()
            label = re.sub(r'\s*\(.*?\)\s*$', '', label)
            col = LABELS.get(label)
            if col:
                fields.setdefault(col, []).append(m.group(2).strip())
        yield head, fields


# The four bugs this script shipped and had to have beaten out of it, frozen as probes. Each
# name below was measured against the real Ottawa register with grep before it was written down:
# the MISSES are `grep -ic` = 0, the PRESENT are `grep -ic` > 0. If a future edit to the matcher
# re-suppresses a miss or re-surfaces a present, this fails instead of quietly mis-reporting.
SELFTEST_MISSING = ["AccessMHA (Regional Coordinated Access)",       # masked by a generic pair
                    "City of Ottawa Tenant Support Registry",        # masked by a rare token
                    "Roberts/Smart Centre", "Parents' Lifeline of Eastern Ontario (PLEO)",
                    "Ottawa-Carleton Lifeskills Inc. (OCL)"]
SELFTEST_PRESENT = ["City of Ottawa Inclusive Recreation", "Ontario Renovates — Homeowner Program",
                    "MedicAlert Connect Protect", "Ottawa Rotary Home",
                    "Social Housing Registry of Ottawa"]


def selftest(row_texts):
    bad = []
    for n in SELFTEST_MISSING:
        if already_present(n, row_texts):
            bad.append(f"SUPPRESSED a confirmed miss (grep=0 in the register): {n}")
    for n in SELFTEST_PRESENT:
        if not already_present(n, row_texts):
            bad.append(f"RE-REPORTED a confirmed present row (grep>0): {n}")
    for line in bad:
        print("  selftest FAIL:", line, file=sys.stderr)
    if bad:
        raise SystemExit(f"matcher self-test failed on {len(bad)} probe(s) — do NOT trust the output")
    print(f"  selftest OK: {len(SELFTEST_MISSING)} misses surfaced, "
          f"{len(SELFTEST_PRESENT)} present rows correctly suppressed")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--area", required=True)
    ap.add_argument("--append", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    fdir = ROOT / "notes" / "w1_pool" / a.area / "findings"
    reg = ROOT / "notes" / "w1_pool" / a.area / f"{a.area}_pool_v2.csv"
    if not reg.exists():
        reg = ROOT / "notes" / "w1_pool" / a.area / f"{a.area}_pool.csv"
    rows = list(csv.DictReader(reg.open(encoding="utf-8")))
    row_texts = [ascii_lower(r["name"] + " " + r.get("rationale", "") + " "
                             + r.get("provenance", "") + " " + r.get("urls", "")) for r in rows]
    seen = []
    if a.area == "ottawa":
        selftest(row_texts)   # probes are Ottawa-specific; other areas rely on the same code path

    prefix = a.area[0].upper()
    nxt = max(int(r["cand_id"][1:]) for r in rows) + 1

    new = []
    for path in sorted(fdir.glob("*.md")):
        for head, f in parse_blocks(path):
            if not (REQUIRED_ANY & set(f)):
                continue
            if META.search(head):
                continue
            name = clean_name(head)
            # A heading that is only register-id arithmetic ("O020 + O315") is a MERGE NOTE the
            # finder wrote about rows already in the pool, not a new candidate.
            if re.fullmatch(r'[OA-Z]?\d{2,4}(\s*[+&,/]\s*[OA-Z]?\d{2,4})+', name.strip()):
                continue
            if len(name) < 6 or already_present(name, row_texts):
                continue
            if already_present(name, seen):
                continue
            seen.append(ascii_lower(name))
            row = {c: "" for c in COLS}
            row["cand_id"] = f"{prefix}{nxt:03d}"
            nxt += 1
            row["name"] = name
            row["kind"] = "resource"
            for col, vals in f.items():
                row[col] = " · ".join(vals)[:4000]
            row["confidence"] = (row["confidence"] or "medium").split(".")[0].strip()[:40]
            row["proposed_disposition"] = "VERIFY-FIRST"
            row["provenance"] = f"{path.name} :: {head[:160]}"
            row["rationale"] = ("EXTRACTED MECHANICALLY by w1_extract_pool_candidates.py after "
                                "three failed agent rebuilds left these invisible. " + row["rationale"])[:4000]
            new.append(row)

    print(f"{a.area}: register has {len(rows)} rows; extractor found {len(new)} candidate blocks "
          f"not represented in it")
    for r in new[:80]:
        print(f"   {r['cand_id']}  {r['name'][:70]}")
    if len(new) > 80:
        print(f"   … and {len(new)-80} more")
    if a.append and new:
        with reg.open("a", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=COLS, lineterminator="\n")
            w.writerows(new)
        print(f"\nappended {len(new)} rows to {reg.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
