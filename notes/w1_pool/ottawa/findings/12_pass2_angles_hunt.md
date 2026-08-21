# Ottawa — 12_pass2_angles — HUNT RECORD

Status: IN PROGRESS (written early per brief).

## Angle allocation
1. By-law + policy layer + APPLICATION FORMS — main agent
2. Procurement / contract awards as a provider index — main agent
3. City service catalogue enumerated (not searched) — sub-agent A (Opus)
4. MCCSS transfer-payment agency lists, enumerated — main agent + sub-agent B (Opus)
5. Hospital / post-secondary surfaces — sub-agent B (Opus)
6. French as a primary route — sub-agent A (Opus)

## What I did, in order (main agent)

Read `00_finder_brief.md` and `ottawa/00_phase_a.md` in full, then the **frozen 396-row register**
`ottawa/ottawa_pool.csv` (enumerated the whole `name` column, plus targeted `grep` of the full CSV
before each claim of novelty). Wrote both output files before starting the hunt and re-saved after
each angle.

### First move: proving the two angles were structurally open
- `grep -ril "by-law|bylaw" findings/` → 3 files, all incidental. Crucially,
  `_subagent_az_sweep.md` line 474 says the by-law index "is a by-law index, **not a services
  index**" and the sweeper worked from keyword SEARCH instead. **ANGLE 1 was never run.**
- `grep -ril "procure|tender|contract award|vendor of record" findings/` → **one** file
  (`04_provlocal_hunt.md`), and only a provincial Employment-Ontario procurement doc.
  **ANGLE 2 was never run.**
- `grep -ric escribe` → used heavily in pass 1 (council minutes), so eSCRIBE itself is not new;
  the **procurement disclosure PDFs on `documents.ottawa.ca` are.**

### ANGLE 1 — by-law and policy layer
| # | source / query | result |
|---|---|---|
| 1 | `r.jina.ai` `ottawa.ca/…/laws/laws-z-0` | 200, 6,919 b — the *short* index; it links a "Complete list of by-law A to Z" |
| 2 | `r.jina.ai` `…/laws/laws-z` | 200, 22,122 b — **full index, 101 by-laws enumerated by title + slug** (not searched) |
| 3 | Read in full: Access 2026-139 (36,222 b), Solid Waste Services 2024-453 (111,707 b), Transit 2007-268 (22,220 b), Parks and Facilities 2025-251 (47,057 b) | Solid Waste → **Schedule "J" → P2-01**. Access → driveways, a name trap. Transit → "disabled vehicle" only, no fare/eligibility content. Parks → assistive-device + service-animal definitions, no support-person rule |
| 4 | Licensing By-law 2002-189 | **iframe-only**; r.jina.ai returns 240 b twice. Not settled |
| 5 | WebSearch, `site:ottawa.ca` special-considerations | found both City pages; **both LOADED-OK and quoted** |
| 6 | WebSearch `site:ottawa.ca "assisted collection"` | nothing; by-law text confirms the absence at the by-law grain |
| 7 | WebSearch, Ottawa corporate policy register | administrative policies are governance-only (Accountability, Bilingualism, Employee Code of Conduct…); no family-facing benefit policies |
| 8 | `r.jina.ai` on the policies index + administrative-policies index | **240-byte iframe stub, both** |
| 9 | WebFetch on the administrative-policies index | returned empty content — a THIRD client refused |
| 10 | WebSearch Snow Go Assist application/eligibility | subsidy amounts and the Oct→Dec application window; **all already in pool O011** — not new |
| 11 | WebSearch My Rec Pass / Hand in Hand policy | surfaced `oldeforge.ca/images/forms/Rec-Fee-Support-Program-information-and-application-form.pdf` → **P2-07, the highest-value find of the pass** |
| 12 | `wp-sitemap.xml` enumeration of 8 community agencies | thegoodcompanions.ca 96 URLs · wocrc.ca 400 · rosss.ca 656 · eorc-creo.ca 109 · owcs.ca 47 · seochc.on.ca 0 resolvable · **glebecentre.ca and mri.ca: no sitemap at any of three paths** |
| 13 | Domain-scoped WebSearch across those 8 domains for fee assistance | → **WOCRC CSS brochure (May 2025) → P2-08**; EORC's parallel subsidy sentence |
| 14 | Browser walk of `…/accessibility-city` (7 sections) | signpost layer only; one guessed child 404'd; emergency page corroborates O393 |

### ANGLE 2 — procurement as a provider index
| # | source | result |
|---|---|---|
| 15 | WebSearch for Ottawa delegation-of-authority contract reports | found `ottawa.ca/en/business/procurement/contracts-awarded` |
| 16 | `r.jina.ai` on that index | 200, 8,324 b — every report URL back to 2021, and the fact that **Jan–Jun 2025 is the newest** |
| 17 | `curl` + `pypdf`: Jan–Jun 2025 (1,629,499 b, 51 pp, 259,088 chars) | **P2-02** (six home-support agencies), **P2-04** (Para Logistics extension) |
| 18 | `curl` + `pypdf`: Jul–Dec 2024 (905,412 b, 49 pp, 243,344 chars) | **P2-04** (Para Logistics, $6.65M, "until 31 January 2026"), OPH Centrum dental fit-up |
| 19 | `curl` + `pypdf`: Jan–Jun 2024 (751,267 b, 28 pp, 235,000 chars) | **P2-03** (Vezina Opticians), **P2-05** (Cultural Interpretation Services), 40 Cobourg dental fit-up |
| 20 | Method note | I read the **Community and Social Services** and **Transit Services** rows as an enumeration (20 C&SS rows in the 2025 report) rather than keyword-searching. Two of the five finds sit on lines whose only disability signal is the department name |
| 21 | WebSearch + browser-UA curl: Ottawa Public Health dental | **P2-06**, incl. the ODSP wrong-door routing |

### Blocks, and how the client was varied (all recorded, none treated as absence)
- **`r.jina.ai` on `ottawa.ca` DEGRADED MID-SESSION — a measured blocked-200 variant with a control.**
  Early in the run r.jina.ai returned full ottawa.ca bodies (22,122 b, 111,707 b, 85,974 b…). Later
  it returned a uniform **242-byte** body carrying `Warning: This page contains iframe that are
  currently hidden` for every ottawa.ca URL. **I re-fetched a page it had already served in full
  (`…/garbage/special-considerations-program`) as a control: it too returned 242 bytes.** So the
  242-byte stub is a property of the CLIENT'S STATE, not of the page — and a later agent that only
  ever sees the stub will read every ottawa.ca page as empty. Note this is a *different* signature
  from Phase A's 212-byte Incapsula stub on bare curl.
- **`ottawa.ca` to a browser-UA `curl`:** `Request unsuccessful. Incapsula incident ID: 10230000524268`.
- **What DID work on ottawa.ca:** the **claude-in-chrome browser** (full text every time).
- **What worked where jina failed elsewhere:** plain `curl --compressed` **with a desktop browser
  User-Agent** got `ottawapublichealth.ca` in full (46,540 b) after r.jina.ai returned 242 b —
  a different host, opposite result. Vary the client, and say which one worked.
- `documents.ottawa.ca` PDFs: plain `curl -sL --compressed` → HTTP 200, real bytes, every time. No proxy needed.
- `oldeforge.ca`, `wocrc.ca`: browser-UA `curl` → 200.
- `glebecentre.ca`, `mri.ca`: no sitemap at `wp-sitemap.xml`, `sitemap_index.xml` or `sitemap.xml`. **Not swept.**

### Timestamped repo checks
- `grep -i` run against `data/local_resources.csv` + `data/programs.csv` for: special
  consideration/incontinence (0 local, 9 programs — **none Ottawa**; the shape ships as
  `prog_halton_healthcare_bag_tags`, `prog_vaughan_medical_waste_exemption`,
  `prog_aurora_assisted_collection`), Vezina 0, Comfort Keepers 0, Alternacare 0, GEM Health 0,
  Second Family 0, **ParaMed 5 — carried for OTHER areas, catchment not Ottawa**, Para Logistics 0,
  Cultural Interpretation 0, Olde Forge 0, WOCRC 0, Access 2 **4 — already carried, so NOT reported**.

### Verified absences asserted this pass
See the "ABSENCES AND NEGATIVES" section of `12_pass2_angles.md` — six, each with its grain and
method. The two strongest (no assisted collection; no support-person admission rule) are asserted
**at the by-law grain only** and are explicitly marked as not settled at the city grain.

### Sub-agents (both **Opus**, model named explicitly on the spawn; both declared)
1. **Sub-agent A — angles 3 + 6** (City service catalogue ENUMERATED, not searched; French as a
   primary route). Asked for: a real nav-tree/sitemap/JSON enumeration of ottawa.ca with eligibility
   read per entry, plus a French-first sweep going PAST the 18 francophone bodies pass 1 already
   holds. Files: `findings/_subagent_p2_catalogue_french{,_hunt}.md`.
2. **Sub-agent B — angles 4 + 5** (MCCSS transfer-payment registers ENUMERATED not grepped, treated
   as a seed set; hospital and post-secondary surfaces with the community-access test per
   institution, going past CHEO/Perley/Algonquin/La Cité/Carleton/uOttawa). Files:
   `findings/_subagent_p2_registers_institutions{,_hunt}.md`.
Both were told, verbatim, to write their files EARLY and re-save, and NOT to return findings only
in a final message. **Both had begun writing to disk while I was still working** — confirmed by
`grep` hits in `_subagent_p2_registers_institutions.md` and `_subagent_p2_catalogue_french_hunt.md`
during my own greps. Their results are reported in their own files and in the orchestrator summary;
per the brief, anything reporting "my sub-agent returned nothing" must be re-checked on disk.
⚠ **Concurrency defect I caused and am recording:** my first `navigate` call omitted `tabId` and
landed on an existing shared Chrome tab (1011710907) that a sibling agent was using for
`esantementale.ca`, navigating it away. I created my own tab (1011710947) immediately afterwards and
did all further browser work there. A sibling's French-tree fetch may have been interrupted.

### Budget
- **I did NOT run out of WebSearch.** ~8 WebSearch calls used by me personally, of a ~200-call
  per-AGENT-TREE ceiling shared with both sub-agents.
- **Tool calls (main agent): ~70.** Roughly 35 Bash (each running 1–20 curls; ~90 individual HTTP
  requests and 5 PDF extractions totalling 131 pages), 8 WebSearch, 1 WebFetch (refused), 8
  claude-in-chrome, 2 ToolSearch, 2 Agent spawns, ~10 file writes/reads.
- Wall time: roughly one working session, main agent running concurrently with both sub-agents.

### Late addition — the one item I had left unsettled, settled
`licensing-law-no-2002-189` defeated `r.jina.ai` twice (240 b, iframe). Reopened in the
**claude-in-chrome browser** and enumerated its full schedule list (36 classes) via `find`.
Result recorded as absence #7 in `12_pass2_angles.md`: **Ottawa licenses rooming houses, not group
homes** — and the by-law's own definition of "rooming house" explicitly carves out group homes,
retirement homes and converted retirement homes, so the omission is deliberate rather than a gap.
This is the third client tried on that URL and the first that worked; it is also further evidence
for the "vary the client before recording a host as blocked" rule.
