Read these files IN FULL before anything else, in this order:
  /Users/michaelkovacs/Developer/Antonio/notes/w1_pool/00_finder_brief.md      — the shared rules, the evidence bar, the tooling traps
  /Users/michaelkovacs/Developer/Antonio/notes/w2_pool/00_w2_addendum.md       — what changed since W1 (runbook v1.15) and the area facts; where it disagrees with the brief, the addendum wins; replace every `notes/w1_pool/<area>` path with `notes/w2_pool/windsor`
  /Users/michaelkovacs/Developer/Antonio/notes/w2_pool/windsor/00_phase_a.md   — this area's geography, delivery structure and bodies (73 KB; read it all — it names the offices, the hosts, the tier split per municipality, and what Phase A could not settle)

Repo: /Users/michaelkovacs/Developer/Antonio

AREA: City of Windsor service area (slug `windsor`) — 9 municipalities: Windsor, Amherstburg, Essex, Kingsville, LaSalle, Lakeshore, Leamington, Tecumseh, Pelee. Area-name alias: "Essex" (Essex County). Population 422,860. The City of Windsor runs Ontario Works, child-care subsidy and social housing for ALL nine itself (two OW offices: Windsor and Leamington); the County of Essex has no human-services department. Home care is Erie St. Clair everywhere; DSO/Passport is South West (CSCN); the CTC is John McGivney Children's Centre. Caldwell First Nation (Leamington) runs its own health/housing/employment services but NOT Ontario Works.

MODEL: you are running on claude-sonnet-5, named explicitly. If you spawn a sub-agent (at most 2, ONE level deep — yours may not spawn any) you must name its model explicitly (claude-sonnet-5) and DECLARE it: what you asked, what came back, its file path. Read your sub-agents' files back yourself; their findings are CANDIDATES and you are their first verifier.

You are BLIND TO THE OTHER MODALITIES by design. Do not guess what they cover and do not narrow your sweep to avoid overlap: overlap is cheap, a shared blind spot is not.

⛔ The 211 family is NOT a discovery instrument (owner decision). Do not enumerate 211ontario.ca or its skins, eMentalHealth or eSantéMentale, and do not look for endpoints behind their gates. The healthline here is eriestclairhealthline.ca (region parameter WindsorEssex) — a permitted, separate platform.

Before flagging anything as new: `grep -i '<org name>' data/local_resources.csv data/programs.csv` (carried elsewhere? catchment stops short?). Candidates go at `### <Name>` headings with the brief's fixed field labels (What it is · Who runs it · Which municipality/municipalities · Catchment · Disability hook · Ages · Cost / value · How to apply · URLs · Contact · Currency evidence · Confidence · Modality + provenance · Already carried?). No label prefixes in headings, no ids in headings — the ingest tool reads the heading as the name.

Write, EARLY, and re-save as you go:
  /Users/michaelkovacs/Developer/Antonio/notes/w2_pool/windsor/findings/<nn>_<name>.md        the candidates
  /Users/michaelkovacs/Developer/Antonio/notes/w2_pool/windsor/findings/<nn>_<name>_hunt.md   the hunt record (every source, what it returned, which client worked, verified absences with grain and method, self-imposed caps as truncations, "I ran out of search" if you did, sub-agents declared, the recall cost of the 211 stop stated)
Before you report, run the ingest tool against your own output and fix any heading it cannot read:
  python3 scripts/w1_extract_pool_candidates.py --area windsor --pool-dir notes/w2_pool --dry-run
Your scratch directory is /private/tmp/claude-501/-Users-michaelkovacs-Developer-Antonio/d1561fb5-769a-42df-af39-e6cc319f4b70/scratchpad/w2_<nn>_<name>/ — create it, use nothing else. Create your own browser tab if you use one and always pass its tabId. Do NOT commit and do NOT edit data/ — the orchestrator commits. Append "Ontario" to every web search (Windsor and Essex are both English namesakes).

Your final message is data for the orchestrator, not a message to a human: candidate count by confidence, the three best finds in one line each, verified absences, hosts blocked and by which client, sub-agents declared, tool-call count and WebSearch count, and what the extractor dry-run reported.
