#!/usr/bin/env python3
"""
Generate golden_test_scenarios.md from the single source (scripts/golden_scenarios.py).

The .md is a GENERATED artifact — do not hand-edit it. Edit scenarios in
golden_scenarios.py and run this to regenerate. Keeps the human-readable doc in lockstep
with the data the runner/grader actually use (resolves the F14 single-source debt).

Usage:
  python3 scripts/gen_scenarios_doc.py            # writes golden_test_scenarios.md
  python3 scripts/gen_scenarios_doc.py --check     # exit 1 if the file is stale (CI)
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from golden_scenarios import SCENARIOS, DOC_PREAMBLE, DOC_TAIL  # noqa: E402

OUT = ROOT / "golden_test_scenarios.md"


def render_bullets(items):
    return "\n".join(f"- {it}" for it in items) if items else "- _(none)_"


def render_turns(turns):
    """Render a multi-turn scenario's turn sequence."""
    out = []
    for i, t in enumerate(turns):
        out.append(f"**Turn {i} — user:** \"{t['user_query']}\"")
        if t.get("must_have"):
            out.append("\n*Must have (this turn):*\n" + render_bullets(t["must_have"]))
        if t.get("must_not"):
            out.append("\n*Must not (this turn):*\n" + render_bullets(t["must_not"]))
        out.append("")
    return "\n".join(out).rstrip()


def render_scenario(sc):
    parts = []
    if sc.get("section_intro"):
        parts.append(sc["section_intro"].strip())
        parts.append("---\n")
    title = sc.get("doc_title") or sc["title"]
    parts.append(f"## Test {sc['id']} — {title}")
    if sc.get("doc_note"):
        parts.append(sc["doc_note"])
    parts.append("")
    parts.append(f"**Context:** {sc['family_context']}")
    # The slice the sharded arm attaches (run_golden_tests.py --context-mode=sharded).
    # Rendered because "which local rows could this answer possibly have seen" is now part
    # of reading the scenario, not an implementation detail of the runner.
    area = sc.get("area", "—")
    parts.append(
        "**Area slice:** " + (
            "_none — core only (no locale, or an uncovered one)_" if area is None else
            "_auto — the production locale matcher decides (the matcher is what this test checks)_"
            if area == "auto" else f"`{area}`"))
    if "turns" in sc:
        parts.append("")
        parts.append(render_turns(sc["turns"]))
    else:
        parts.append(f"**Query:** \"{sc['user_query']}\"")
        parts.append("")
        parts.append("**Must have:**")
        parts.append(render_bullets(sc.get("must_have", [])))
        parts.append("")
        parts.append("**Must not:**")
        parts.append(render_bullets(sc.get("must_not", [])))
    parts.append("")
    parts.append(f"**Why hard:** {sc.get('why_hard', '')}")
    return "\n".join(parts).rstrip()


def build():
    blocks = [render_scenario(sc) for sc in SCENARIOS]
    body = "\n\n---\n\n".join(blocks)
    return DOC_PREAMBLE.rstrip() + "\n\n" + body + "\n\n---\n\n" + DOC_TAIL.rstrip() + "\n"


def main():
    text = build()
    if "--check" in sys.argv:
        cur = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        if cur != text:
            sys.stderr.write("STALE: golden_test_scenarios.md is out of sync with golden_scenarios.py.\n"
                             "Run: python3 scripts/gen_scenarios_doc.py\n")
            sys.exit(1)
        sys.stderr.write("OK: golden_test_scenarios.md is in sync.\n")
        return
    OUT.write_text(text, encoding="utf-8")
    sys.stderr.write(f"Wrote {OUT} ({len(SCENARIOS)} scenarios, {len(text):,} chars).\n")


if __name__ == "__main__":
    main()
