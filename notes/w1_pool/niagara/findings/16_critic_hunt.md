# Niagara — adversarial critic pass 1 — HUNT RECORD

Freeze verified at start: `ec08e011cc86` (matches). Re-verified at end — see the last line.
Pool: `niagara_pool_v2.csv`, 214 rows N001–N214, all VERIFY-FIRST.

## Verdict
**Shippable finds: 2 new + 2 completions.** New-to-the-corpus: Niagara College CICE ·
Special Olympics Ontario's five Niagara communities. Completions of finder-surfaced items to
the six-test bar: VLRC St. Catharines (first-party leg) · MODC After Stroke/SOS Niagara
(currency leg). **Leads (real, not yet evidenced): 3** — Wellspring Niagara (403-blocked, needs
a browser; scope call), DeafBlind Ontario Services' Niagara presence (one 02_211index mention,
never chased), Positive Living Niagara (funder-corroborated, never own-site read; stigmatised
class, so its absence from the pool is currently unevidencable either way).
**Acceptance threshold (≤2 shippable): NOT MET — and per the W1 addendum this was known and
accepted; the count is reported as a measurement, not as news.**
⚠ The bigger number is in the loop audit: **~25 evidenced finder candidates exist in the
corpus and are NOT in the frozen pool** (dropped at ingest), and the pool holds **at least 7
intra-pool duplicate pairs**. The 214-row register both undercounts and overcounts the sweep.

## Hunt log (chronological, all sources and queries, including empties)
1. Read in full: `00_critic_brief.md` (+W1 addendum), `00_finder_brief.md`,
   `00_category_axes.md`, `w1_pass2_cross_cutting.md`. Freeze hash verified (matched).
2. Pool dumped via python/csv: 214 rows, names + dispositions + modality/provenance.
3. **Mechanical heading-vs-pool diff:** every `##/###/####` heading in all 15 finder files,
   normalized, fuzzy-matched against the 214 pool names → candidate drop list per file.
4. Confirmed each suspected drop by (a) name-field grep of the CSV and (b) reading the source
   block. Blocks read: 02_211index (BICR, CL four-corporation block, LDANR, I Can, Northend,
   lower-priority list), 04_provlocal (Hotel Dieu Shaver, SmartStart/NCC six-program list,
   Fedcap), 06_snowball §E (LDANR eight programmes), 06_snowball_subB (COAST, Pathstone
   Walk-In, Work Link), 03_cmsm (Gatekeepers, Supportive Housing), 05_news (HFACT, caregiver
   conference / Niagara Respite Care Study Group), 08_axes_subC (§1.5, §2.2, §2.3, §4.1, §4.2),
   15_pass2 (axes 4 and 5 in full), 08_axes_subB (DSO ten-agency seed table),
   08_axes_subD (adapted-sport residue).
5. Repo greps (`grep -E`, BSD grep trap noted below) over `data/local_resources.csv` +
   `data/programs.csv`: cschn · De dwa/ddn · SSAH · COHB · guide dog · Lions Foundation · Dog
   Guides · Autism Dog · National Service Dogs · SWOMFRC/Military Family · Wheels of Hope ·
   Red Cross · StopGap · CELA · T9-1-1 · vulnerable person · Project Lifesaver · MedicAlert ·
   Young Caregivers · VOICE · Best Buddies · Hospice · Autism Ontario · Down Syndrome · Brain
   Injury · Epilepsy · March of Dimes · CNIB/Vision Loss · Christian Horizons/Karis ·
   Willowbridge · Meals on Wheels · CICE.
6. Cross-pool duplicate grep over the other four W1 pools (see loop audit item L2b).
7. Pool-content spot reads: N061, N068, N109/N171, N115, N116, N147, N175/N206, N184,
   N198/N199, N208, N209, N210.
8. Corpus greps for bodies I suspected NO finder touched: Quest CHC, Special Olympics,
   Wellspring, Positive Living, AIDS Niagara (0 — the org is Positive Living), John Howard,
   Port Cares, Project SHARE, Hope Centre, Community Care of StC&T, Gateway Residential,
   Start Me Up, DeafBlind, Canadian Hearing, Easter Seals (0), Habitat for Humanity (0), MS
   Society, ALS, Parkinson, Cerebral Palsy, Spina Bifida, Muscular Dystrophy, Heart Niagara,
   Silver Spire (0), Salvation Army, St. Vincent de Paul, FACS, YWCA, BGC, CICE (0).
   Result: almost everything is mentioned SOMEWHERE — the corpus's breadth is genuinely good;
   the failures are ingest and depth, not discovery.
9. WebSearch #1: `Niagara College CICE "Community Integration through Co-operative Education"
   Ontario` → program page found. WebFetch `…/ceat/program/cice/` → **404** (moved);
   WebFetch `…/liberal/program/cice/` → LOADED-OK, eligibility + 2026–27 intakes quoted.
10. WebSearch #2: `Special Olympics Ontario St. Catharines Niagara community club programs` →
    community site + district page. WebFetch both → LOADED-OK; five Niagara communities
    enumerated on SOO's own district register.
11. WebSearch #3: MODC After Stroke Niagara 2026 → SOS Niagara peer group named in the
    afterstroke.ca directory. (Currency leg for the dropped funder finding.)
12. WebSearch #4: CCS "Wheels of Hope" Ontario discontinued? → **my suspicion was WRONG**:
    the Ontario program is live (BC's was cancelled). N116 stands; note for the verifier: a
    **$100 annual registration fee** appears in current records — check the row carries it.
13. WebFetch `visionlossrehab.ca/en/locations` → LOADED-OK, St. Catharines clinic address +
    phone (first-party completion of the dropped 02_211index item).
14. WebFetch `wellspring.ca/niagara/` → **403** (matches subB's Cloudflare finding). Lead.

**WebSearch used: 4. WebFetch used: 7. I did NOT run out of search.** Sub-agents spawned: 0.
Tool calls total: ~25. Runtime ≈ one session.

## Loop audit — the pool vs the corpus (the biggest result of this pass)

### L1. CONFIRMED INGEST DROPS — evidenced candidate blocks in finder files, absent from the frozen pool
The W1 addendum said to assume more work was invisible despite the "fixed and frozen" extractor.
Correct. Confirmed drops (source file → entity):
- **02_211index.md:** Brain Injury Community Re-Entry Niagara (BICR — 11 records, per-municipality
  residential footprint; only its "Rural Services" program made the pool, as N106) · Brain Injury
  Association of Fort Erie · **Community Living Fort Erie** (body) · **Community Living Welland
  Pelham** (body) · **Learning Disabilities Association of Niagara Region** · I Can Therapeutic
  Equestrian Riding Association · Northend Mobility (vendor/access point) · and its lower-priority
  in-scope list: Alzheimer Society of Niagara Region, Pathstone Mental Health – Intensive
  Services, CMHA Niagara **Real Work Program**, Head Injury Rehabilitation Ontario Kenny/Ravendale,
  **Vision Loss Rehabilitation Canada – St Catharines**, Métis Nation of Ontario – Thorold.
- **04_provlocal.md:** **Hotel Dieu Shaver Health and Rehabilitation Centre** (the region's adult
  rehab hospital, grep'd NEW, full template block — dropped anyway) · its **AAC Clinic (ADP
  expanded-level designated)** · Audiology & Hearing Aid Clinic · NCC's six delivered provincial
  programs incl. **SmartStart Hub**, Coordinated Service Planning, School-Based Rehabilitation
  Services, Home and Vehicle Program (four have no pool row; ICDP/IHP made it via 15_pass2) ·
  **ACSD served from a HAMILTON office** · **Fedcap (Employment Ontario SSM, Hamilton-Niagara)**.
- **06_snowball.md §E:** LDANR's **eight named programmes with fee table and subsidy route**
  (the §E heading is `##`-level — same failure class pass 2 documented for `## ⭐⭐ Bethesda`).
- **06_snowball_subB_health.md:** **COAST Niagara** (crisis outreach, 1-866-550-5205 — carried
  rows are Hamilton/Halton COAST only) · **Pathstone Walk-In Clinic** (with the Niagara Health
  eligibility list and the per-municipality walk-in map, `modified` 2026-08-20) · **Work Link
  Employment Services** (free, adults with disabilities, region-wide satellites).
- **03_cmsm.md:** **Niagara Gatekeepers** (905-684-0968, 365-days referral line) · **Supportive
  Housing Programs** (coordinated-access, disability-hooked permanent supportive housing) ·
  Assisted Living (no published age gate) · short-term specialized support funding (A2b).
- **05_news.md:** **HFACT** (Housing First ACT team, first clients Dec 2025) · **Niagara Respite
  Care Study Group** (caregiver body with Regional-Committee standing).
- **08_axes_subC_identity2.md:** **Epilepsy Niagara** (the condition-association axis's principal
  find, with its two-sided contact-details correction: own site stale COVID-era 411-3401
  Weinbrenner vs Epilepsy Ontario register 4635B Queen St + 289-296-3460) · **Bonjour Niagara**
  (35+ agency francophone roundtable) · **Niagara Parents** (public-health nurse line naming
  special needs) · Parent Direct Niagara · the two Viamonde CCÉS-roster bodies.
- **08_axes_subA_identity.md:** Indigenous Infant Child & Family Advocate Program · **Youth in
  Transition Worker (16–24)** · Circles of Care / Family Well-Being · N.I.C.E. (NCNW lead agency).
- **07_browser.md:** CASTLE Program (a deleted-from-web Public Health navigation service —
  recorded as recovered context; disposition needed).
Count: **~25 distinct entities/programs** with real evidence attached, invisible in the register.
Mechanism: NOT explained by the known `### `-heading rule alone — Hotel Dieu Shaver is a
fully-templated `###` block and still dropped. The extractor's actual acceptance test needs
re-probing against 02_211index.md and 04_provlocal.md specifically.

### L2. INTRA-POOL DUPLICATES (double extraction of pass-1 + pass-2 files)
(N109, N171) T9-1-1 · (N175, N206) SWOMFRC · (N018, N205) Snow Buddies · (N063, N122)
Discretionary Health Benefits · (N104, N201) NCIL Advocacy · (N113, N129) CSSN body ·
(N026, N140) Niagara Renovates homeowners. The register's 214 therefore overcounts distinct
candidates by ≥7 while undercounting the corpus by ~25.

### L2b. CROSS-POOL DUPLICATES (wave-level, at merge)
The same province-serving bodies are independently authored in multiple W1 pools:
**Support Our Troops (5 pools)** · Lions Foundation Dog Guides (Durham, Niagara, Waterloo) ·
SWOMFRC (London, Niagara, Waterloo) · National Service Dogs (Niagara, Waterloo) · Autism Dog
Services (London, Waterloo, Niagara). None is in data/ yet, so none is a duplicate TODAY — but
the merge step needs a cross-area dedup or this becomes the measured ~18% defect at wave scale.

### L3. INTRA-CORPUS CONTRADICTION about Niagara Health
`08_axes.md` axis-18 verdict says "NOT SWEPT: … Niagara Health … a ONE-CALL enumeration left on
the table" — but `06_snowball_subB_health.md` HAD already enumerated `/site/sitemap` (125,434 b,
2,994 URLs) and filtered it. The axes rollup is stale against its sibling file. Niagara College,
however, was genuinely unswept — proven by the CICE find.

### L4. THE SHARED AXES CHECKLIST HAS LOST TWO AXES
`00_category_axes.md`'s narrative says "York added SEAC rosters, **attendant services** and
**camps-geography**" — but the table itself carries neither an attendant-services row nor a
camps-geography row. Niagara happens to cover both anyway (N105 Direct Funding / NCIL; many camp
rows), but every other W1 area inherited a checklist that silently dropped two axes it claims to
accumulate. This is a wave-level fix, not a Niagara one.

### L5. Claims that CHECK OUT (audited, clean)
- **FLSA:** N183 correctly carries O. Reg. 272/25 = Port Colborne + Welland only; **zero pool
  rows cite the repealed FLSA Schedule** (the only "Schedule" string is unrelated, in N062).
- **nrh.ca:** zero pool URLs point at nrh.ca; N061's URLs are niagararegion.ca. Clean.
- **niagarahealthline.ca:** zero references (all healthline cites are hnhbhealthline.ca). Clean.
- **Sexuality no-self-referral-door:** N198 and N199 both quote their DSO gates verbatim. The
  pool reflects pass 2's finding. Clean.
- **Duplicate-authoring discipline vs Hamilton-shared bodies:** N184 (CSCHN) explicitly says
  "do not author a second CSCHN org row, add the Welland site" against carried
  `loc_cschn_hamilton`; N147 (SSAH) notes the programme is carried and only the Niagara
  administrator is new; N206 correctly distinguishes SWOMFRC from carried `loc_borden_mfrc`;
  N208 is the fix vehicle for the pass-2 guide-dog Layer-1 defect (prog_toronto_guide_dog_benefit
  confirmed Toronto-scoped in data/, ODSP limb confirmed absent). All clean.
- **N115 De dwa da dehs nye>s:** data/ carries `prog_ddn_*` program rows (Hamilton side); the
  pool row's already_carried field flags exactly this. Merge as site/catchment work, not a new org.
- **DSO ten-agency seed set vs pool:** 8 of 10 covered as rows; the two missing are the two
  dropped CL corporations (Fort Erie, Welland Pelham) — see L1. Karis (carried as `loc_karis`)
  and Willowbridge appear in corpus text; neither needs a new-org row, both need catchment
  verification at merge.

## Structural criticisms (the ones that change how rows are written)
1. **The register is not a faithful record of the sweep — in both directions.** ~25 evidenced
   candidates dropped; ≥7 duplicate pairs retained. Any convergence arithmetic run on
   `niagara_pool_v2.csv` (including my own ≤2 test) measures the extractor, not Niagara.
   **The verification pass must work from the FINDER FILES, not from the pool alone.**
2. **Niagara's DD front line is FIVE Community Living corporations plus region-wide bodies, and
   three municipalities (Niagara Falls, Thorold, NOTL) have NO town-specific CL agency** —
   they are served by region-wide agencies (Mainstream, NSS/NTEC, Bethesda). Rows must anchor
   to the five-corporation map (DSO register), not to "Community Living Niagara" phrasing, and
   never imply a local CL door in those three towns.
3. **FIVE systems are shared with Hamilton, not three:** DSO (DSOHNR) · Passport (no
   Niagara-side office) · home care (HNHB) · **ACSD (served from a Hamilton MCCSS office)** ·
   **Employment Ontario (Fedcap SSM, catchment "Hamilton-Niagara")**. The last two exist only
   in dropped finder blocks. Every income/employment row for Niagara routes through a
   Hamilton-addressed body; writing a Niagara-local door for these would be wrong.
4. **Province-wide entitlements keep getting authored as area rows** — the repo pattern
   (prog_toronto_guide_dog_benefit, prog_hamilton_t911) is being reproduced: N109/N171 authors
   T9-1-1 (a CRTC-mandated, province-wide service) as a Niagara candidate. N208 fixes the
   guide-dog instance; the class belongs in core, and the merge should route both there.
5. **The small-municipality worry cuts the other way here.** The municipal sweep DID reach all
   twelve (Wainfleet/West Lincoln/Pelham/Lincoln/NOTL all have rows), and the JAAC row (N032)
   carries the structural fact that seven small municipalities share ONE statutory accessibility
   advisory committee. What the small towns actually lack is the CITY-run programs — and the
   corpus states the inverse finding (Snow Buddies region-wide) correctly in N018/N205.
6. **Both sexuality services being DSO-gated is correctly in the pool** (N198/N199) — when rows
   are written, the "no self-referral door in Niagara" fact should be stated at region grain,
   not left implicit in two separate program rows.

## Category-axis coverage (exit-condition table)
Axis (per 00_category_axes.md) · finder coverage · status:
| axis | covered by | status |
|---|---|---|
| Indigenous-specific | 08_axes_subA (+subD hand-offs; N111, N120, N214; own-SA question answered) | COVERED |
| Francophone | 08_axes_subC §1 + 15_pass2 axis 1 (N183–N188, N193) | COVERED |
| EarlyON specialized dev. | 03_cmsm SILO 3 + 15_pass2 axis 2 (N145, N189–N192) | COVERED |
| Fee-for-service layer | 08_axes_subB axis 1 (DSO seed) + N151/N158 | COVERED (thin on private ABA/behaviour market — no dedicated sweep of paid providers) |
| Condition associations | 08_axes_subC §4 (two zero-cost registers; Epilepsy Niagara) | SWEPT — but its principal finds were INGEST-DROPPED (Epilepsy Niagara, BIAN made pool via a different file) |
| Home-delivered meals | 08_axes_subB axis 2 + 15_pass2 axis 9 (N112, N177, N178, N204) | COVERED |
| SEAC rosters | 06_snowball_subA leg 2 (DSBN+NCDSB) + subC §3 (French boards) | COVERED |
| Volunteer transport | 08_axes_subD axis 3 (N031, N114, N116) | COVERED (Métis Thorold record listed-unread) |
| Adapted sport & rec | subD axis 4 + subC (N182) + critic (SOO ×5 communities) | COVERED after this pass — SOO gap was declared and is now closed; nine healthline leads remain call-to-close |
| Hospice-palliative <65 | subD axis 5 (N117, N118, N052) | COVERED |
| Sexuality | 15_pass2 axis 3 + 08_axes axis 11 (N198, N199) | COVERED |
| Justice involvement | 08_axes + 15_pass2 axis 4 (N173, N194–N197, N203) | COVERED |
| Emergency-services registries | 01_municipal (N123, N124) + 08_axes (N109/N171) | COVERED |
| DTC / RDSP help | 15_pass2 axis 5 (N201/N202) — own-site leg over NCIL, legal clinic, Hope Centre, United Way | COVERED (residual: portcares.ca wp-json 404'd and no fallback read is recorded — Port Cares' own surface is the one un-read anti-poverty body) |
| Food security w/ hook | subD axis 6 + 15_pass2 axis 6 (N211, N212, N187) | COVERED (graded absence at NW grain, stated) |
| Service dogs | 15_pass2 axis 7 (N174, N208–N210) | COVERED |
| Military / MFRC | 08_axes + 15_pass2 axis 8 (N175/N206, N207) | COVERED |
| Institutions as provider surfaces | subC §5 (Brock cleared) + 06_snowball_subB (Niagara Health sitemap, contra 08_axes' stale "not swept") + critic (Niagara College CICE) | PARTIAL → improved; still unswept: **Niagara Parks, Brock Student Accessibility** |
| (checklist-lost) attendant services | N105 Direct Funding + NCIL; BICR Assisted Living dropped | COVERED de facto — but the AXIS IS MISSING FROM THE TABLE (L4) |
| (checklist-lost) camps-geography | N017, N028, N036, N050, N075, N083, N134, N154–N155 | COVERED de facto — axis missing from the table (L4) |

**ZERO-coverage axes, by name: NONE.** Every axis on the shared checklist has at least one
assigned sweep in this area's corpus. The two nearest-to-zero are **Institutions as provider
surfaces** (two institutions still unswept, and the axis produced my CICE find) and the two
axes the shared checklist itself lost (**attendant services**, **camps-geography**) — covered
here by accident, not by assignment.

## Tooling notes for the tree
- **BSD grep silently ignores `\|` alternation inside BRE** — my first repo-dup pass returned
  uniform zeros and read exactly like "nothing carried." Use `grep -E`. (Same silent-zero shape
  as the eSCRIBE GET trap.)
- `niagaracollege.ca` program URLs move between division prefixes (`/ceat/` → `/liberal/`);
  a 404 on a program path is "URL moved" first.
- `wellspring.ca` 403s WebFetch as well as curl — browser-only host, confirmed twice this wave.

## Mandatory lines
- **I ran out of search: NO.** (4 WebSearch calls of the ~200 budget; 7 WebFetch.)
- **Did the pool move under me: NO.** Freeze hash at start AND at end: `ec08e011cc86`.
