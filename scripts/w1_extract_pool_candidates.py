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


CONF_ENUM = ("medium-high", "medium-low", "high", "medium", "low")


def norm_confidence(raw):
    """Map the finder's free-text confidence onto the enum, keeping the qualification.

    Finders write "high — two independent first-party confirmations", which is better than the
    bare word and must not be thrown away; but `low` = does not ship is a GATE, and a gate
    cannot read prose. Returns (enum_value, note_to_preserve_or_None).
    """
    t = re.sub(r'[*_]', '', raw).strip().lower()
    # ⚠ Order matters, and the reversed spellings matter more. Finders write "low-medium" as
    # often as "medium-low"; a plain prefix scan sends "low-medium" to `low`, which is the value
    # that means DOES NOT SHIP. That silently dropped 21 real Ottawa candidates on the first run.
    # A normalisation that can only err should err toward keeping a row in the verification pile.
    for a, bmap in (("low-medium", "medium-low"), ("high-medium", "medium-high")):
        if t.startswith(a):
            return bmap, raw
    for k in CONF_ENUM:
        if t.startswith(k):
            return k, (raw if len(raw) > len(k) + 2 else None)
    if t.startswith("lead"):
        # A lead is not a confidence. It triages as `low`, which does not ship.
        return "low", raw
    return "medium", (raw or None)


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
    head = re.split(r'\s+[—–]\s+|\s+-\s+(?=[a-z])|\s{2,}', head)[0]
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


# ---------------------------------------------------------------- matcher self-test
# The four bugs this script shipped, frozen as probes against a FIXED FIXTURE.
#
# ⚠ The first version of this self-test ran against the LIVE register, and it passed until the
# moment the recovered rows were appended — at which point the confirmed misses were, correctly,
# present, and the test began failing on its own success. A test whose expected answer changes
# when the data changes is measuring the data, not the code. The fixture below reproduces both
# masking traps in eight rows and never moves.
FIXTURE_ROWS = [
    "cheo access team single coordinated door for children's rehab",   # masks "AccessMHA" on
    "cheo extensive needs service integrated coordinated access pathway",  # generic co-occurrence
    "social housing registry of ottawa rent-geared-to-income assistance",  # owns the rare token
    "city of ottawa inclusive recreation fee support and 1:1 staffing",
    "ontario renovates homeowner program city of ottawa delivery",
    "medicalert connect protect ottawa police service",
    "ottawa rotary home parent relief children's respite adult respite",
    "essential health and social supports ehss discretionary benefits",
]
# grep-confirmed ABSENT from that fixture — each was suppressed by one of the four bugs.
SELFTEST_MISSING = ["AccessMHA (Regional Coordinated Access)",   # bug 3: flat-blob co-occurrence
                    "City of Ottawa Tenant Support Registry",    # bug 4: rare-token shortcut
                    "Roberts/Smart Centre", "Parents' Lifeline of Eastern Ontario (PLEO)",
                    "Ottawa-Carleton Lifeskills Inc. (OCL)"]
# present in that fixture — bug 1 re-reported all of these as missing.
SELFTEST_PRESENT = ["City of Ottawa Inclusive Recreation", "Ontario Renovates — Homeowner Program",
                    "MedicAlert Connect Protect", "Ottawa Rotary Home",
                    "Social Housing Registry of Ottawa"]


def selftest():
    bad = []
    for n in SELFTEST_MISSING:
        if already_present(n, FIXTURE_ROWS):
            bad.append(f"SUPPRESSED a candidate absent from the fixture: {n}")
    for n in SELFTEST_PRESENT:
        if not already_present(n, FIXTURE_ROWS):
            bad.append(f"RE-REPORTED a candidate present in the fixture: {n}")
    for line in bad:
        print("  selftest FAIL:", line, file=sys.stderr)
    if bad:
        raise SystemExit(f"matcher self-test failed on {len(bad)} probe(s) — do NOT trust the output")
    print(f"  selftest OK: {len(SELFTEST_MISSING)} absent surfaced, "
          f"{len(SELFTEST_PRESENT)} present suppressed")


# The bite-proof: each historical bug re-introduced, and the self-test must reject it. Run with
# --prove. Recorded honestly — bug 3 (flat blob) in ISOLATION is no longer detectable, because
# the lead-token anchor added for bug 3b already saves AccessMHA whether the register is read
# per-row or flattened. Per-row matching is kept anyway: it is the semantically correct question
# ("is there a row that IS this thing"), and it stops carrying the anchor alone as a single
# point of failure. Claiming this fixture isolates four independent bugs would be the same
# phrasing-vs-behaviour overclaim the golden suite keeps measuring.
def prove():
    orig = already_present
    def strong_of(n):
        return [w for w in tokens(n) if len(w) >= 5] or tokens(n)
    variants = {
        "bug 1 — normalise away program/services/centre before comparing":
            lambda n, rt: (lambda k: bool(k) and any(k in r.replace(" ", "") for r in rt))(
                re.sub(r'[^a-z0-9]+', '', re.sub(
                    r'\b(the|inc|of|and|program|services?|centre|association)\b', ' ', ascii_lower(n)))),
        "bug 2 — keep the whole heading, descriptive tail and all":
            lambda n, rt: orig(n + " a regional coordinated access service centre for ottawa", rt),
        "bug 3b — drop the lead-token anchor":
            lambda n, rt: any(sum(1 for w in strong_of(n) if w in r) >= 2 for r in rt),
        "bug 4 — treat a rare token as decisive":
            lambda n, rt: (any(0 < sum(1 for r in rt if w in r) <= 2
                               for w in strong_of(n) if len(w) >= 6) or orig(n, rt)),
    }
    ok = True
    for label, fn in variants.items():
        globals()["already_present"] = fn
        try:
            selftest()
            print(f"  NOT CAUGHT: {label}", file=sys.stderr)
            ok = False
        except SystemExit:
            print(f"  caught: {label}")
    globals()["already_present"] = orig
    if not ok:
        raise SystemExit("the self-test does not bite on every historical bug")
    print("  all historical bugs rejected by the self-test")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--area", required=False, default="ottawa")
    ap.add_argument("--append", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--prove", action="store_true",
                    help="re-introduce each historical bug and require the self-test to reject it")
    a = ap.parse_args()
    if a.prove:
        import io, contextlib
        with contextlib.redirect_stdout(io.StringIO()):
            pass
        prove()
        return 0

    fdir = ROOT / "notes" / "w1_pool" / a.area / "findings"
    reg = ROOT / "notes" / "w1_pool" / a.area / f"{a.area}_pool_v2.csv"
    if not reg.exists():
        alt = ROOT / "notes" / "w1_pool" / a.area / f"{a.area}_pool.csv"
        reg = alt if alt.exists() else reg
    # BOOTSTRAP. Ottawa is the only area whose sweeps were ever consolidated; the other four ran
    # their finder passes and produced no register at all. Building the first one here is the
    # right call rather than a fifth delegated consolidation — three attempts at Ottawa's are
    # what proved that job is parsing wearing a judgement costume.
    bootstrap = not reg.exists()
    rows = [] if bootstrap else list(csv.DictReader(reg.open(encoding="utf-8")))
    if bootstrap:
        print(f"{a.area}: NO REGISTER — bootstrapping {reg.name} from {len(list(fdir.glob('*.md')))} finder files")
    row_texts = [ascii_lower(r["name"] + " " + r.get("rationale", "") + " "
                             + r.get("provenance", "") + " " + r.get("urls", "")) for r in rows]
    seen = []
    selftest()   # fixture-based, so it runs for every area and never depends on register state

    prefix = a.area[0].upper()
    nxt = max((int(r["cand_id"][1:]) for r in rows), default=0) + 1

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
            conf, note = norm_confidence(row["confidence"])
            row["confidence"] = conf
            if note:
                row["rationale"] = (row["rationale"] + f" [finder's confidence note: {note}]").strip()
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
        exists = reg.exists()
        with reg.open("a" if exists else "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=COLS, lineterminator="\n")
            if not exists:
                w.writeheader()
            w.writerows(new)
        print(f"\nappended {len(new)} rows to {reg.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
