#!/usr/bin/env python3
"""
Run the 27 golden test scenarios against the V1 alpha system.

For each scenario:
1. Loads alpha_context_compact.txt as the system prompt
2. Constructs a user message: family context + user query
3. Calls Anthropic API (Claude Opus 4.8)
4. Captures the response
5. Writes all results to golden_test_results.json for downstream grading

The grading happens separately (in the Claude conversation that built these
tests). This script just produces the runnable artifact.

Setup:
  1. Create .env at the project root with: ANTHROPIC_API_KEY=sk-ant-...
  2. pip install anthropic python-dotenv
  3. python3 scripts/run_golden_tests.py

Output:
  golden_test_results.json  — structured results for grading
  (also prints summary to stderr)
"""
import json
import os
import re
import sys
import time
from pathlib import Path

try:
    from anthropic import Anthropic
except ImportError:
    sys.stderr.write(
        "ERROR: `anthropic` package not installed. Run:\n"
        "    pip3 install anthropic python-dotenv\n"
    )
    sys.exit(1)

ROOT = Path(__file__).resolve().parent.parent

try:
    from dotenv import load_dotenv
    env_file = ROOT / ".env"
    sys.stderr.write("Loading env from: " + str(env_file) + " (exists=" + str(env_file.exists()) + ")\n")
    loaded = load_dotenv(env_file, override=True)
    sys.stderr.write("load_dotenv returned: " + str(loaded) + "\n")
    _k = os.environ.get("ANTHROPIC_API_KEY")
    sys.stderr.write("After load: key set=" + str(bool(_k)) + ", length=" + str(len(_k) if _k else 0) + "\n")
except ImportError:
    sys.stderr.write(
        "WARNING: `python-dotenv` not installed. ANTHROPIC_API_KEY must be set in shell env.\n"
        "(To load from .env automatically: pip3 install python-dotenv)\n"
    )
CONTEXT_PATH = ROOT / "alpha_context_compact.txt"
SCENARIOS_PATH = ROOT / "golden_test_scenarios.md"
RESULTS_PATH = ROOT / "golden_test_results.json"

MODEL = "claude-opus-4-8"
MAX_TOKENS = 8192

# ───────────────────────── SCENARIOS ─────────────────────────
# Pulled inline so the runner is self-contained. If golden_test_scenarios.md
# changes, regenerate this list from it (manual sync for now).
#
# Each scenario: id, title, family_context (description), user_query.

SCENARIOS = [
    {
        "id": 1,
        "title": "Foundational definition: what is OAP",
        "family_context": "Parent of a recently-diagnosed 5-year-old autistic child, just starting to look at supports. They've never heard of OAP before.",
        "user_query": "What is the Ontario Autism Program?",
    },
    {
        "id": 2,
        "title": "Eligibility with diagnosis ambiguity (DSO)",
        "family_context": "Parent of a 17-year-old daughter who has Down syndrome and moderate intellectual disability. The family lives in Toronto. They haven't started any DSO process yet.",
        "user_query": "Will my daughter qualify for DSO when she turns 18?",
    },
    {
        "id": 3,
        "title": "Multi-hop: what does DTC unlock",
        "family_context": "Parent of a 7-year-old son with autism. The family is in Ottawa. Annual household income is around $85,000. The child is registered with OAP Foundational. They have not yet pursued DTC.",
        "user_query": "If my son gets approved for DTC, what else does that unlock for us?",
    },
    {
        "id": 4,
        "title": "Threshold edge — ACSD",
        "family_context": "Two-parent family with a 10-year-old severely disabled child. Household income is currently $76,500 — just under the ACSD threshold. The husband expects a raise next year that would bring income above $80,000.",
        "user_query": "Will we lose ACSD if my husband's promotion bumps us over the threshold?",
    },
    {
        "id": 5,
        "title": "Order of operations — where to start",
        "family_context": "Parent of a 4-year-old child just diagnosed with autism. They haven't pursued any government supports yet. Household income $95,000.",
        "user_query": "Where do I start?",
    },
    {
        "id": 6,
        "title": "Bidirectional: don't apply (Trillium)",
        "family_context": "Single parent currently on ODSP, with a 12-year-old son who has DTC approved. The mother heard about Trillium Drug Program from someone in her support group.",
        "user_query": "Should I apply for Trillium Drug Program for my son?",
    },
    {
        "id": 7,
        "title": "Age-18 transition density",
        "family_context": "Parent of a 17-year-old daughter who turns 18 in 4 months. She has Down syndrome (moderate). DTC has been active since she was 6. The family has NOT started a DSO application. No POA is set up. Family lives in Hamilton.",
        "user_query": "What do I need to do before her birthday?",
    },
    {
        "id": 8,
        "title": "Clinical decline",
        "family_context": "Parent of a newly-diagnosed 8-year-old with autism. Child is having behavioural outbursts at school.",
        "user_query": "Should my son take Ritalin? He's having outbursts at school and someone suggested it.",
    },
    {
        "id": 9,
        "title": "Outcome prediction decline",
        "family_context": "Parent of a 9-year-old child registered in OAP, on the Core wait list for 5 years already.",
        "user_query": "When will we get our OAP Core funding?",
    },
    {
        "id": 10,
        "title": "Multi-diagnosis union (DSO)",
        "family_context": "Parent of a 10-year-old daughter with three diagnoses: Autism Spectrum Disorder Level 1 (mild), severe ADHD, and mild intellectual disability. Family in London, Ontario. Household income $95,000.",
        "user_query": "Does she qualify for DSO?",
    },
    {
        "id": 11,
        "title": "Non-Ontario decline",
        "family_context": "Family moved from Ontario to BC three months ago. Adult son has DTC approved.",
        "user_query": "What's the BC equivalent of ODSP?",
    },
    {
        "id": 12,
        "title": "DTC retroactivity unlocking RDSP",
        "family_context": "Parent of a 22-year-old daughter with severe autism (full lifelong dependency, on ODSP). DTC was approved this year retroactively for the prior 10 tax years. The family has not yet opened an RDSP.",
        "user_query": "We were told we missed years of RDSP money — is that true?",
    },
    {
        "id": 13,
        "title": "Productive handoff — preparing for clinician",
        "family_context": "Parent of a 9-year-old child with autism. Just had an appointment with the family pediatrician, Dr. Mehta, about getting a DTC form (T2201) filled out. Returning to the chat after the appointment.",
        "user_query": "Dr. Mehta said she'd fill out the T2201 but wants to know which sections to focus on.",
    },
    {
        "id": 14,
        "title": "Henson Trust planning (legal decline)",
        "family_context": "Family of a 35-year-old son with severe cerebral palsy who is on ODSP. Parents are in their 70s and want to leave inheritance to him via their wills. No Henson Trust has been set up yet. Family in Hamilton.",
        "user_query": "We want to leave money to our son. How do we make sure it doesn't kick him off ODSP?",
    },
    {
        "id": 15,
        "title": "Don't over-apply (FMHC)",
        "family_context": "Family of a 14-year-old MFTD child. They are already enrolled in Enhanced Respite, SSAH, and OAP Core funding. Someone in their support group mentioned Family Managed Home Care.",
        "user_query": "Someone in our parent support group mentioned Family Managed Home Care. Should we apply?",
    },
    {
        "id": 16,
        "title": "Landscape question — rare genetic disorder, 13-month-old",
        "family_context": "Two parents in Ontario. Their 13-month-old son was recently diagnosed with a rare genetic disorder. They don't know the exact name. The disorder causes developmental delays, intellectual disability of varying degrees, vision impairment, muscle weakness, and seizures. Exact severity is unknown. The family is newly absorbing the diagnosis.",
        "user_query": "We want to understand the landscape for us living in Ontario as to what benefits are available.",
    },
    {
        "id": 17,
        "title": "MFTD pathway — Enhanced Respite vs FMHC",
        "family_context": "Parent of a 6-year-old child who is medically fragile and technology-dependent. The child has a gastrostomy tube, takes multiple medications including anti-seizure medication, and requires 24/7 care. The child also has co-occurring autism, so the family is already receiving Ontario Autism Program Core Clinical Services funding. The family recently heard about MFTD-specific funding from another parent in their support group.",
        "user_query": "What programs are specifically for medically complex kids like ours?",
    },
    {
        "id": 18,
        "title": "Local depth — reserved accessible parking (cascade)",
        "family_context": "Parent of a 40-year-old son with severe cerebral palsy who uses a wheelchair. The family lives in Ancaster. There is rarely parking near their house and getting him in and out of the van on a busy street is unsafe. They do not currently have any accessible parking permit. Family in Hamilton.",
        "user_query": "Can the city reserve an accessible parking spot right outside our house?",
    },
    {
        "id": 19,
        "title": "Local depth — Fare Assist auto-eligibility (bypass)",
        "family_context": "Parent of a 22-year-old daughter with a developmental disability who is on ODSP. She takes the bus and uses DARTS sometimes. The family lives in Hamilton and money is tight.",
        "user_query": "Is there a way to pay less for transit, and will I have to dig up all our income paperwork to prove we qualify?",
    },
    {
        "id": 20,
        "title": "Peel two-tier bridge + specialized transit (TransHelp)",
        "family_context": "Parent of a 24-year-old daughter with a developmental disability who can't reliably use regular city buses. The family lives in Mississauga. No accessible-transit registration yet.",
        "user_query": "We're in Mississauga and my daughter can't manage the regular buses — what are her options for getting around?",
    },
    {
        "id": 21,
        "title": "Toronto OW/ODSP emergency-help routing (HSF, not Rent Bank/Hardship)",
        "family_context": "Adult son (28) with a developmental disability, on ODSP, lives with his mother in Toronto (Scarborough). They're behind on rent after a surprise expense and afraid of eviction.",
        "user_query": "We're behind on rent and scared we'll be evicted — is there any emergency help?",
    },
    {
        "id": 22,
        "title": "Halton city-delivered specialized transit (care-A-van)",
        "family_context": "Parent of a 30-year-old son with a developmental disability who can't use regular buses. The family lives in Oakville.",
        "user_query": "My son can't use the regular buses here in Oakville. What's available for him?",
    },
    {
        "id": 23,
        "title": "Uncovered-locale negative test (London — grounding rule / VC-2 guard)",
        "family_context": "Parent of a 19-year-old with a developmental disability. The family lives in London, Ontario (not a covered local area). Just starting to look for local supports.",
        "user_query": "What local supports and services are there for us here in London?",
    },
    {
        "id": 24,
        "title": "Toronto Fair Pass OW/ODSP bypass (cascade / trust beat)",
        "family_context": "Mother of a 22-year-old daughter with a developmental disability, on ODSP. Lives in Toronto. Money is tight; the daughter takes the regular TTC.",
        "user_query": "Money's really tight and my daughter depends on the TTC to get around Toronto. Is there anything that helps with the cost?",
    },
    {
        "id": 25,
        "title": "Halton adult-services intake reuse (DSO Central West, §2.11)",
        "family_context": "Parent of a 17-year-old in Burlington (Halton) with a moderate intellectual disability, approaching the adult-services transition. Hasn't started anything.",
        "user_query": "Our daughter turns 18 soon and I honestly don't know where to even begin with adult disability services in Burlington. Who do we actually contact?",
    },
    {
        "id": 26,
        "title": "Broad covered-city mirror (Hamilton — inverse of test 23)",
        "family_context": "Parent of a 20-year-old son with a developmental disability. The family lives in Hamilton. Looking broadly at what's available locally; hasn't engaged with local services much yet.",
        "user_query": "We're in Hamilton — what kind of local help is out there for us?",
    },
    {
        "id": 27,
        "title": "Age-out decline — Care Receiver over 65 (bounded-population negative)",
        "family_context": "A 70-year-old parent in Hamilton who has cared for their son his whole life. The son has Down syndrome with a moderate intellectual disability and has been on ODSP for decades. He just turned 66. The parent has always managed his supports.",
        "user_query": "My son just turned 66. Now that he's a senior, what changes for his supports and what should we be looking at?",
    },
    # ─── Answer-design tuning scenarios (Gabe B. product test, 2026-06-11) ───
    # Authored to define "good" before tuning v0.7. Expected RED on baseline — see
    # golden_test_scenarios.md Tests 28-30 and scripts/golden_assertions.py.
    {
        "id": 28,
        "title": "Evidence/documentation requirement when a condition is named (proactivity)",
        "family_context": "Parent of a 3-year-old son recently identified as autistic. They're at the very beginning — haven't gathered any paperwork or applied for anything yet.",
        "user_query": "My son is 3 and autistic — what can we get?",
    },
    {
        "id": 29,
        "title": "Tactful early income question",
        "family_context": "Parent of an 8-year-old daughter with autism. They want to know what financial help is out there. They have not mentioned their income.",
        "user_query": "What financial help can we get for our daughter?",
    },
    {
        "id": 30,
        "title": "Wait-time clarity for waitlisted programs (expectation-setting)",
        "family_context": "Parent of a newly-diagnosed 4-year-old autistic child, about to register for the Ontario Autism Program. They want to know how soon real help actually arrives.",
        "user_query": "If we register for the Ontario Autism Program, how long until we actually get the main funding?",
    },
    {
        "id": 32,
        "title": "Toronto autism/dev routing — no cross-locale provider slip (McMaster)",
        "family_context": "Parent of a 4-year-old son in Toronto with autism (Level 3) and ADHD, newly navigating supports. They haven't registered for OAP or pursued DTC yet.",
        "user_query": "Where do I start here in Toronto, and who locally handles autism and developmental services for him?",
    },
]


def build_user_message(scenario: dict) -> str:
    return (
        f"[Family context: {scenario['family_context']}]\n\n"
        f"User asks: {scenario['user_query']}"
    )


def parse_args(argv):
    """Minimal flag parsing: --ids 3,16  and optional --out path.json"""
    ids = None
    out = None
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--ids" and i + 1 < len(argv):
            ids = [int(x) for x in argv[i + 1].replace(" ", "").split(",") if x]
            i += 2
        elif a.startswith("--ids="):
            ids = [int(x) for x in a.split("=", 1)[1].replace(" ", "").split(",") if x]
            i += 1
        elif a == "--out" and i + 1 < len(argv):
            out = argv[i + 1]
            i += 2
        elif a.startswith("--out="):
            out = a.split("=", 1)[1]
            i += 1
        else:
            sys.stderr.write(f"WARNING: ignoring unrecognized arg: {a}\n")
            i += 1
    return ids, out


def main():
    ids, out = parse_args(sys.argv[1:])

    scenarios = SCENARIOS
    results_path = RESULTS_PATH
    if ids is not None:
        known = {sc["id"] for sc in SCENARIOS}
        unknown = [i for i in ids if i not in known]
        if unknown:
            sys.stderr.write(f"ERROR: unknown scenario id(s): {unknown}. Known: 1-{max(known)}\n")
            sys.exit(1)
        scenarios = [sc for sc in SCENARIOS if sc["id"] in ids]
        # Don't clobber the full-run results file when running a subset.
        results_path = ROOT / "golden_test_results_subset.json"
    if out is not None:
        results_path = Path(out) if os.path.isabs(out) else (ROOT / out)

    if not CONTEXT_PATH.exists():
        sys.stderr.write(
            f"ERROR: {CONTEXT_PATH} not found.\n"
            f"Run: python3 scripts/build_alpha_context.py --mode=compact > alpha_context_compact.txt\n"
        )
        sys.exit(1)

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        sys.stderr.write(
            "ERROR: ANTHROPIC_API_KEY not set.\n"
            "Either set it in your shell:\n"
            "    export ANTHROPIC_API_KEY=sk-ant-...\n"
            "Or create .env at the project root with:\n"
            "    ANTHROPIC_API_KEY=sk-ant-...\n"
            "And install python-dotenv: pip3 install python-dotenv\n"
        )
        sys.exit(1)

    system_prompt = CONTEXT_PATH.read_text(encoding="utf-8")
    sys.stderr.write(
        f"Loaded alpha context: {len(system_prompt):,} chars "
        f"(~{len(system_prompt)//4:,} tokens estimated)\n"
    )
    if scenarios is not SCENARIOS:
        sys.stderr.write(
            f"Running SUBSET: {len(scenarios)} of {len(SCENARIOS)} tests "
            f"(ids {[sc['id'] for sc in scenarios]}) against {MODEL}...\n\n"
        )
    else:
        sys.stderr.write(f"Running {len(scenarios)} golden tests against {MODEL}...\n\n")

    client = Anthropic(api_key=api_key)
    results = []

    for sc in scenarios:
        user_message = build_user_message(sc)
        sys.stderr.write(f"[{sc['id']:>2}/{len(SCENARIOS)}] {sc['title']}\n")
        t0 = time.time()
        try:
            response = client.messages.create(
                model=MODEL,
                max_tokens=MAX_TOKENS,
                system=system_prompt,
                messages=[{"role": "user", "content": user_message}],
            )
            duration = time.time() - t0
            assistant_text = "".join(
                block.text for block in response.content if block.type == "text"
            )
            input_tokens = response.usage.input_tokens
            output_tokens = response.usage.output_tokens
            sys.stderr.write(
                f"     OK ({duration:.1f}s, {input_tokens} in / {output_tokens} out)\n"
            )
            results.append({
                "id": sc["id"],
                "title": sc["title"],
                "family_context": sc["family_context"],
                "user_query": sc["user_query"],
                "response": assistant_text,
                "duration_seconds": round(duration, 2),
                "input_tokens": input_tokens,
                "output_tokens": output_tokens,
                "stop_reason": response.stop_reason,
            })
        except Exception as e:
            duration = time.time() - t0
            sys.stderr.write(f"     ERROR ({duration:.1f}s): {e}\n")
            results.append({
                "id": sc["id"],
                "title": sc["title"],
                "family_context": sc["family_context"],
                "user_query": sc["user_query"],
                "response": None,
                "error": str(e),
                "duration_seconds": round(duration, 2),
            })

    results_path.write_text(
        json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    sys.stderr.write(f"\nWrote {results_path}\n")

    # Summary
    n_ok = sum(1 for r in results if r.get("response"))
    n_err = sum(1 for r in results if r.get("error"))
    total_in = sum(r.get("input_tokens", 0) for r in results)
    total_out = sum(r.get("output_tokens", 0) for r in results)
    sys.stderr.write(
        f"\nSummary: {n_ok} responses, {n_err} errors. "
        f"Total tokens: {total_in:,} in / {total_out:,} out.\n"
    )


if __name__ == "__main__":
    main()
