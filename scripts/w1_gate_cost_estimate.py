#!/usr/bin/env python3
"""
w1_gate_cost_estimate.py — session W1, 2026-08-21.

Estimates what a golden gate costs, from MEASURED per-test token usage in the banked arm files
plus the CURRENT context sizes computed from data/. Re-run it at the gate: the context sizes
come from the live build, so the estimate sharpens as rows land.

The owner's standing rule is that a paid run needs a spend estimate before go-ahead
([[gated-opus-run-approval]]). This makes that estimate a measurement rather than a guess.

Prices are the published Sonnet rates and are stated as an ASSUMPTION, not read from anywhere:
    input $3.00/MTok · output $15.00/MTok · cache write $3.75/MTok · cache read $0.30/MTok
If they have moved, change PRICES — every number below scales linearly.
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

PRICES = {"input": 3.00, "output": 15.00, "cache_write": 3.75, "cache_read": 0.30}
BANKED = {"sharded": ROOT / "golden_arm_sharded.json", "full": ROOT / "golden_arm_full.json"}


def cost(cache_read, cache_write, inp, out):
    return (cache_read * PRICES["cache_read"] + cache_write * PRICES["cache_write"]
            + inp * PRICES["input"] + out * PRICES["output"]) / 1_000_000


def banked_rates():
    """Per-test token rates from the last two-arm run that was actually paid for."""
    out = {}
    for name, path in BANKED.items():
        if not path.exists():
            continue
        d = json.loads(path.read_text(encoding="utf-8"))
        n = len(d)
        out[name] = {
            "tests": n,
            "cache_read": sum(r.get("cache_read_input_tokens", 0) for r in d) / n,
            "cache_write": sum(r.get("cache_creation_input_tokens", 0) for r in d) / n,
            "input": sum(r.get("input_tokens", 0) for r in d) / n,
            "output": sum(r.get("output_tokens", 0) for r in d) / n,
            "total": cost(sum(r.get("cache_read_input_tokens", 0) for r in d),
                          sum(r.get("cache_creation_input_tokens", 0) for r in d),
                          sum(r.get("input_tokens", 0) for r in d),
                          sum(r.get("output_tokens", 0) for r in d)),
        }
    return out


def live_sizes():
    import build_alpha_context as bac
    import shard_classify
    core = bac.real_tokens(bac.build_core(), "core")
    return core, {s: bac.real_tokens(bac.build_slice(s), "slice")
                  for s in shard_classify.area_slugs()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tests", type=int, default=70, help="scenarios in the suite")
    a = ap.parse_args()

    rates = banked_rates()
    print("MEASURED per-test rates, from the last paid two-arm run (2026-08-11, 49 tests):\n")
    for name, r in rates.items():
        print(f"  {name:<8} cache_read {r['cache_read']:>9,.0f} · cache_write {r['cache_write']:>7,.0f} "
              f"· in {r['input']:>5,.0f} · out {r['output']:>6,.0f}  →  "
              f"${r['total'] / r['tests']:.3f}/test  (${r['total']:.2f} for {r['tests']})")

    core, slices = live_sizes()
    print(f"\nLIVE context, computed from data/ right now: core {core:,} real tokens")
    prefixes = {s: core + n for s, n in slices.items()}
    for s, p in sorted(prefixes.items(), key=lambda kv: -kv[1]):
        print(f"  prefix {s:<9} {p:>9,}")

    # The sharded arm's cost tracks the prefix it reads. Scale the measured rate by how much
    # bigger today's mean prefix is than the one that was actually measured.
    measured_prefix = rates["sharded"]["cache_read"] if "sharded" in rates else None
    mean_prefix = sum(prefixes.values()) / len(prefixes)
    print(f"\n  mean live prefix {mean_prefix:,.0f} vs {measured_prefix:,.0f} measured "
          f"→ scale {mean_prefix / measured_prefix:.2f}x")

    print(f"\nPROJECTED for a {a.tests}-scenario suite:\n")
    total = 0.0
    for name, r in rates.items():
        scale = (mean_prefix / measured_prefix) if name == "sharded" else 1.0
        per = (r["total"] / r["tests"]) * scale
        arm = per * a.tests
        total += arm
        note = "" if name == "sharded" else "  (control rate NOT scaled — see caveat)"
        print(f"  {name:<8} ${per:.3f}/test × {a.tests} = ${arm:>6.2f}{note}")
    print(f"  {'TOTAL':<8} {'':>21}${total:>6.2f}   for ONE two-arm gate")
    print(f"\n  Two gates (owner decision: split by area, full coverage): ~${total * 2:.2f}")

    # What the gate will ACTUALLY cost, once the W1 areas hold rows. Today four of the five
    # W1 prefixes are ~240K because their slices are geography-only stubs; that is not the
    # system being gated. Project them at the same 763 tok/row the six live areas measure.
    TOK_PER_ROW = 763
    projected_rows = {"ottawa": 244, "durham": 106, "waterloo": 86, "london": 68, "niagara": 75}
    proj = dict(prefixes)
    for slug, rows in projected_rows.items():
        if slug in proj:
            proj[slug] = core + rows * TOK_PER_ROW
    mean_proj = sum(proj.values()) / len(proj)
    per_sharded = (rates["sharded"]["total"] / rates["sharded"]["tests"]) * (mean_proj / measured_prefix)
    per_full = rates["full"]["total"] / rates["full"]["tests"]
    gate_after = (per_sharded + per_full) * a.tests
    print(f"\nAFTER W1 LANDS — the same suite once the five areas hold rows (64% ship rate,\n"
          f"{TOK_PER_ROW} tok/row, the rate measured across the six live areas):\n")
    for s_, v in sorted(proj.items(), key=lambda kv: -kv[1])[:5]:
        print(f"  prefix {s_:<9} {v:>9,}" + ("  ⚠ over the 400,000 served-prefix budget"
                                             if v > 400_000 else ""))
    print(f"\n  mean projected prefix {mean_proj:,.0f} → scale {mean_proj / measured_prefix:.2f}x")
    print(f"  ONE two-arm gate ${gate_after:.2f} · TWO gates ~${gate_after * 2:.2f}")

    print("""
CAVEATS, stated because an estimate that hides them is worse than none:
  · The control arm's rate is NOT scaled. Its cost depends on how the two gates split the
    areas, which fixes how thick each control is — and the whole reason for two gates is that
    one wave-wide control does not fit. Treat the control number as a FLOOR.
  · Cache behaviour dominates (~96% of spend is input; caching is the ~90% lever). A cold run
    costs several times a warm one, and every prefix-changing deploy forces a rewrite. Batch.
  · Output tokens are ~5% of cost and are ignored in the scaling.
  · These are Sonnet list prices, hardcoded above. Verify before quoting to the owner.
""")
    return 0


if __name__ == "__main__":
    sys.exit(main())
