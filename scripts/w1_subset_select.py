#!/usr/bin/env python3
"""
w1_subset_select.py — session W1, 2026-08-22.

Chooses WHICH Ottawa rows to verify, given that Ottawa cannot ship all of them.

**The budget, computed not assumed.** Ottawa's slice is capped at 120,000 real tokens (fail) and
its served prefix at 400,000. With core at ~240K the prefix allows ~209 rows, but the SLICE caps
it at ~157 — the slice is the binding constraint, and an earlier pass of this analysis quoted the
prefix allowance by mistake. `--rate` and the live core size are both read at run time so the
number moves with the data instead of being copied forward.

**The spine-first rule** (from the Ottawa adversarial critic): corrections, amendments,
interactions and verified absences ship **unconditionally**; the token cut falls only on leaf
providers. A correction dropped to save tokens leaves a row shipping WRONG, which is strictly
worse than the row being absent — and an absence is often the most useful thing we can say.

**Verify with a margin.** Waterloo measured 10.9% rejection, so verifying exactly the budget
would land short. The default verifies the budget plus a rejection allowance, and the surplus is
ranked so the cut falls in a defensible order rather than alphabetically.

    python3 scripts/w1_subset_select.py --area ottawa
"""
import argparse
import collections
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

SPINE_KINDS = {"correction", "amendment", "interaction", "absence"}
LEAF_KINDS = {"resource", "program"}
NEVER_SHIP_DISPOSITION = {"LEAD", "OUT-OF-SCOPE", "RECORD", "DUPLICATE-OF"}
CONF_RANK = {"high": 0, "medium-high": 1, "medium": 2, "medium-low": 3}
EVIDENCE = ["catchment", "disability_hook", "urls", "contact", "route", "cost", "ages",
            "currency_evidence"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--area", required=True)
    ap.add_argument("--pool-dir", default="notes/w1_pool")
    ap.add_argument("--rate", type=int, default=763,
                    help="real tokens per shipped row (measured across the six live areas)")
    ap.add_argument("--rejection", type=float, default=0.11,
                    help="rejection rate to allow for (Waterloo measured 10.9%%)")
    a = ap.parse_args()

    import validate_data as V
    import build_alpha_context as b
    core = b.real_tokens(b.build_core(), "core")
    cap_tokens = min(V.SIZE_FAIL_SLICE_TOKENS, V.SIZE_FAIL_PREFIX_TOKENS - core)
    cap_rows = cap_tokens // a.rate
    verify_rows = int(cap_rows / (1 - a.rejection))
    which = "slice" if V.SIZE_FAIL_SLICE_TOKENS <= V.SIZE_FAIL_PREFIX_TOKENS - core else "prefix"
    print(f"core {core:,} · binding budget = {which} at {cap_tokens:,} tokens")
    print(f"→ ships {cap_rows} rows at {a.rate} tok/row; verify {verify_rows} "
          f"to allow {a.rejection:.0%} rejection\n")

    reg = ROOT / a.pool_dir / a.area / f"{a.area}_pool_v2.csv"
    rows = list(csv.DictReader(reg.open(encoding="utf-8")))

    # The other four areas were bootstrapped by the extractor, which stamps every row
    # `kind=resource` — so spine-first has nothing to work with there unless the spine kinds are
    # recovered. Ottawa's richer kinds came from its hand-built v1 consolidation. Recover the two
    # that are detectable from the row's own text; corrections and interactions are NOT guessed,
    # because a wrong spine tag ships a row unconditionally and that is the expensive direction.
    import re as _re
    ABSENCE = _re.compile(r'verified absence|no such|does not exist (in|here)|'
                          r'nothing (found|exists) (in|for)|absence (confirmed|verified)', _re.I)
    AMEND = _re.compile(r'^(amend|upgrade|correction|supersed)', _re.I)
    recovered = 0
    for r in rows:
        if r["kind"] != "resource":
            continue
        blob = r["name"] + " " + (r.get("rationale") or "")
        if ABSENCE.search(blob):
            r["kind"] = "absence"; recovered += 1
        elif AMEND.search(r["name"]) or r["proposed_disposition"].upper().startswith("AMEND"):
            r["kind"] = "amendment"; recovered += 1
    if recovered:
        print(f"  recovered {recovered} spine row(s) from row text (kind was 'resource')")

    def eligible(r):
        if r["confidence"] == "low":
            return False                      # `low` does not ship — standing rule
        if r["proposed_disposition"].strip().upper().split()[0] in NEVER_SHIP_DISPOSITION if r["proposed_disposition"].strip() else False:
            return False
        return r["kind"] in SPINE_KINDS | LEAF_KINDS

    elig = [r for r in rows if eligible(r)]
    spine = [r for r in elig if r["kind"] in SPINE_KINDS]
    leaf = [r for r in elig if r["kind"] in LEAF_KINDS]

    def rank(r):
        """Leaf ordering for the cut. Confidence first, then how much evidence the row already
        carries — a row with a catchment, a hook and a contact is closer to shippable and cheaper
        to verify than one with a name and a URL."""
        ev = sum(1 for c in EVIDENCE if (r.get(c) or "").strip())
        return (CONF_RANK.get(r["confidence"], 9),
                0 if r["proposed_disposition"].strip().upper() == "SHIP" else 1,
                -ev, r["cand_id"])

    leaf.sort(key=rank)
    room = max(0, verify_rows - len(spine))
    chosen = spine + leaf[:room]
    deferred = leaf[room:]

    print(f"  eligible          {len(elig):>4}  (of {len(rows)} rows; excludes low confidence, "
          f"LEAD and OUT-OF-SCOPE)")
    print(f"  SPINE — always    {len(spine):>4}  "
          + ", ".join(f"{k} {n}" for k, n in
                      sorted(collections.Counter(r['kind'] for r in spine).items())))
    print(f"  LEAF — selected   {len(leaf[:room]):>4}  of {len(leaf)}")
    print(f"  DEFERRED          {len(deferred):>4}\n")
    if len(spine) > cap_rows:
        print(f"  ⚠ SPINE ALONE ({len(spine)}) EXCEEDS THE BUDGET ({cap_rows}). The cut cannot "
              f"fall only on leaves; this needs a judgement call, not a script.\n")

    conf = collections.Counter(r["confidence"] for r in leaf[:room])
    print(f"  selected leaf by confidence: {dict(conf)}")
    if deferred:
        dconf = collections.Counter(r["confidence"] for r in deferred)
        print(f"  deferred by confidence:      {dict(dconf)}")

    d = ROOT / a.pool_dir / a.area
    for name, sel in (("verify_selected", chosen), ("verify_deferred", deferred)):
        p = d / f"{a.area}_{name}.csv"
        with p.open("w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), lineterminator="\n")
            w.writeheader(); w.writerows(sel)
        print(f"  wrote {len(sel):>4} -> {p.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
