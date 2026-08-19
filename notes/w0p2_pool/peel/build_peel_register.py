#!/usr/bin/env python3
"""Assemble notes/w0p2_pool/peel/peel_pool.csv from the per-modality *_extract.md files.

Header is EXACTLY that of notes/w0p2_pool/toronto_pool_PARTIAL.csv.
Records that the same-named candidate surfaced in several modalities are merged, and the
`modality` column keeps EVERY finder that surfaced it — independent rediscovery is a
confidence signal and dedup is where it usually gets destroyed (Toronto README).
"""
import csv, re, os, sys, glob, unicodedata

ROOT = "/Users/michaelkovacs/Developer/Antonio"
POOL = os.path.join(ROOT, "notes/w0p2_pool/peel")
OUT = os.path.join(POOL, "peel_pool.csv")

HEADER = ["cand_id","name","kind","modality","catchment","disability_hook","ages","cost",
          "route","urls","contact","currency_evidence","confidence","already_carried",
          "proposed_disposition","rationale","provenance"]

FIELD_MAP = {
    "KIND": "kind", "CATCHMENT": "catchment", "DISABILITY_HOOK": "disability_hook",
    "AGES": "ages", "COST": "cost", "ROUTE": "route", "URLS": "urls", "CONTACT": "contact",
    "CURRENCY_EVIDENCE": "currency_evidence", "FINDER_CONFIDENCE": "confidence",
    "ALREADY_CARRIED": "already_carried", "SUGGESTED_DISPOSITION": "proposed_disposition",
    "RATIONALE": "rationale", "SOURCE_SECTION": "provenance",
}

MODALITY = {
    "00_orchestrator_browser_extract.md": "00 orchestrator-browser",
    "01_municipal_extract.md": "01 municipal",
    "02_211index_extract.md": "02 211index",
    "03_cmsm_extract.md": "03 cmsm",
    "04_provlocal_extract.md": "04 provlocal",
    "05_news_extract.md": "05 news",
    "06_snowball_extract.md": "06 snowball",
    "07_gapfill_extract.md": "07 gapfill",
    "08_critic_extract.md": "08 critic",
    "09_axes_extract.md": "09 axes",
    "10_axes345_extract.md": "10 axes345",
}

FIELD_RE = re.compile(r"^([A-Z_]+):\s*(.*)$")
HEAD_RE = re.compile(r"^###\s+(?:\d+[.)]\s*)?(.+?)\s*$")


def norm(name):
    """Normalisation for dedup only — deliberately conservative."""
    s = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    s = s.lower()
    s = re.sub(r"\(.*?\)", " ", s)          # drop parentheticals
    s = re.sub(r"[^a-z0-9]+", " ", s)
    s = re.sub(r"\b(the|of|and|a|an|inc|program|programme|services?|city|town|region|regional|ontario|peel)\b", " ", s)
    toks = sorted(set(t for t in s.split() if t))
    return " ".join(toks)


# Eye-verified same-entity groups whose normalised names are too short (<3 tokens) for the
# subset rule to catch safely. Kept explicit and reviewable rather than loosening the rule,
# because loosening it falsely merged Mississauga's NSTAL adult day program into the Region
# of Peel's Adult Day Services (token sets {adult,day} vs a superset).
ALIASES = [
    # Peel Respite Services (CDRCP) — one body, four names across four modalities.
    # "private respite transport operators..." is deliberately NOT in this group: it is a
    # list of operators the registry names, not the registry.
    {"registry respite", "respite", "registry respite worker"},
    # Region of Peel Adult Day Services — the orchestrator's programme record and finder 05's
    # SENIORS scope-flag are the SAME programme under contradictory dispositions. Found by the
    # adversarial critic (08_critic.md §1.3). They must merge so the disagreement is visible in
    # one row rather than silently duplicated. NB "Next Step to Active Living", "Luso" and
    # "Applewood" are DIFFERENT adult day programmes and are deliberately not in this group.
    {"adult day", "ads adult day including is s seniors virtual"},
    # Sai Dham Food Bank — the orchestrator's record (named for its two disability streams) and
    # finder 10's (named for the org) are the same body under different dispositions. Found by
    # the collision report, which is what it exists for.
    {"bank dham disabled food for physically sai seniors taaza", "bank canada dham food sai"},
]


def alias_key(key):
    for grp in ALIASES:
        if key in grp:
            return sorted(grp)[0]
    return key


def parse(path):
    recs, cur = [], None
    for raw in open(path, encoding="utf-8"):
        line = raw.rstrip("\n")
        h = HEAD_RE.match(line)
        if h:
            if cur:
                recs.append(cur)
            cur = {"name": h.group(1).strip(), "_last": None}
            continue
        if cur is None:
            continue
        m = FIELD_RE.match(line)
        if m and m.group(1) in FIELD_MAP:
            key = FIELD_MAP[m.group(1)]
            cur[key] = m.group(2).strip()
            cur["_last"] = key
        elif line.strip() and cur.get("_last"):
            cur[cur["_last"]] = (cur[cur["_last"]] + " " + line.strip()).strip()
    if cur:
        recs.append(cur)
    # a heading with no fields at all is a section header, not a record
    return [r for r in recs if any(k in r for k in ("kind", "proposed_disposition", "disability_hook"))]


def main():
    merged = {}
    order = []
    for fname, modality in MODALITY.items():
        path = os.path.join(POOL, fname)
        if not os.path.exists(path):
            continue
        for r in parse(path):
            r.pop("_last", None)
            key = alias_key(norm(r["name"]))
            if not key:
                key = r["name"].lower()
            if key not in merged:
                # SUBSET MERGE: one name's token set wholly contained in another's is the same
                # entity described at different lengths ("Peel Respite Services (CDRCP)" vs
                # "Peel Respite Services (CDRCP) - the respite registry"). Two names that merely
                # SHARE a prefix are NOT ("CCS - Specialized Transportation" vs "CCS - Respite
                # Companionship"), so a prefix rule would over-merge and a subset rule does not.
                ts = set(key.split())
                for k2 in order:
                    t2 = set(k2.split())
                    if not ts or not t2:
                        continue
                    if (ts <= t2 or t2 <= ts) and min(len(ts), len(t2)) >= 3:
                        key = k2
                        break
            if key in merged:
                tgt = merged[key]
                if modality not in tgt["modality"]:
                    tgt["modality"].append(modality)
                # fill only genuinely empty fields; never overwrite an earlier finder's evidence
                for k, v in r.items():
                    if k in ("name", "modality"):
                        continue
                    if v and not tgt.get(k):
                        tgt[k] = v
                tgt["provenance"] = (tgt.get("provenance", "") + " || " + r.get("provenance", "")).strip(" |")
            else:
                r["modality"] = [modality]
                merged[key] = r
                order.append(key)

    rows = []
    for i, key in enumerate(order, 1):
        r = merged[key]
        row = {h: "" for h in HEADER}
        row["cand_id"] = "P%03d" % i
        row["name"] = r.get("name", "")
        row["modality"] = " | ".join(r["modality"])
        for h in HEADER:
            if h in ("cand_id", "name", "modality"):
                continue
            row[h] = re.sub(r"\s+", " ", r.get(h, "") or "").strip()
        # Some extracts write a disposition with a qualifier appended ("SHIP (as a correction
        # to the carried row)"). Keep the column a clean enum so it can be counted and filtered,
        # and push the qualifier into the rationale rather than discarding it.
        disp = row["proposed_disposition"]
        m = re.match(r"^\s*(SHIP|NEEDS-VERIFICATION|DEPTH|OUT-OF-SCOPE|ABSENCE|PHONE|ALREADY-SHIPPED)\b(.*)$",
                     disp, re.I)
        if m:
            row["proposed_disposition"] = m.group(1).upper()
            tail = m.group(2).strip(" -—:;")
            if tail:
                row["rationale"] = (tail + " || " + row["rationale"]).strip(" |")
        rows.append(row)

    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=HEADER, quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(rows)

    # report
    from collections import Counter
    disp = Counter(r["proposed_disposition"].upper().split()[0] if r["proposed_disposition"] else "(blank)" for r in rows)
    multi = sum(1 for r in rows if "|" in r["modality"])
    noelig = sum(1 for r in rows if "NO-ELIGIBILITY-PROSE" in r["disability_hook"].upper())
    print("rows:", len(rows))
    print("found by >1 modality:", multi)
    print("NO-ELIGIBILITY-PROSE:", noelig)
    for k, v in disp.most_common():
        print("  %-22s %d" % (k, v))
    # Collision report: near-identical names that did NOT merge but carry different
    # dispositions. The critic found one of these (P022/P213) by reading; the script
    # should surface them rather than leave them to be read.
    print("possible unmerged duplicates (shared distinctive token, differing disposition):")
    from itertools import combinations
    STOP = {"peel", "region", "regional", "ontario", "services", "service", "program",
            "programme", "city", "town", "the", "of", "and", "a", "an", "for", "with"}
    flagged = 0
    for a, b in combinations(rows, 2):
        ta = {t for t in norm(a["name"]).split()} - STOP
        tb = {t for t in norm(b["name"]).split()} - STOP
        shared = ta & tb
        if len(shared) >= 3 and a["proposed_disposition"] != b["proposed_disposition"]:
            small = min(len(ta), len(tb))
            if small and len(shared) / small >= 0.8:
                print("  %s(%s) ~ %s(%s): %s" % (a["cand_id"], a["proposed_disposition"],
                                                 b["cand_id"], b["proposed_disposition"],
                                                 " ".join(sorted(shared))))
                flagged += 1
    if not flagged:
        print("  none")

    per = Counter()
    for r in rows:
        for m in r["modality"].split(" | "):
            per[m] += 1
    print("per-modality (a candidate counts once per finder that surfaced it):")
    for k, v in sorted(per.items()):
        print("  %-26s %d" % (k, v))


if __name__ == "__main__":
    main()
