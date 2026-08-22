# Ottawa — adversarial critic pass 1 — HUNT RECORD (16_critic)

Freeze hash `ec08e011cc86` verified at START and at END. Pool = 504 rows.
Findings file: `16_critic.md` (same directory). Both files written incrementally during the pass.

Pool profile at start:
- kinds: resource 245 · lead 99 · program 71 · absence 41 (43 by disposition) · correction 36 ·
  amendment 9 · interaction 3
- dispositions: VERIFY-FIRST 182 · LEAD 108 · SHIP 90 · OUT-OF-SCOPE 71 · ABSENCE 34 · EDIT 8 ·
  PHONE 2 · AMEND-* 9
- confidence: high 233 · medium 144 · low 71 · medium-high 31 · medium-low 25

## What I read in full before starting
00_critic_brief.md (incl. W1 addendum) · 00_finder_brief.md · 00_category_axes.md ·
w1_pass2_cross_cutting.md · w1_slice_budget_projection.md (head) · 08_axes_a.md (axes 1–2 in
full) · 10_axes_c.md (axes 1–2 in full) · _subagent_p3b_earlyon_esante.md (in full) ·
_subagent_p13a_corroborate.md (verdict summary + "genuinely new" tail + structure) · targeted
blocks of 13_pass2_index_snowball.md, _subagent_p2_registers_institutions.md,
_subagent_p2_catalogue_french.md.

## Loop-audit method (the largest time share of this pass, per the addendum)
1. Extracted all 629 `###` headings across the 31 finder files; fuzzy-matched normalized heading
   cores against the full pool text. (Noisy — used only to point at files, not as evidence.)
2. Counted rows attributable to each finder file via modality+provenance substring match.
   Result table is in 16_critic.md LA-4. The two zero-contribution files (p13a 88 KB, p3b 18 KB)
   were then read and every named candidate/correction grepped against the pool individually.
3. Verified the three ship-changing p13a corrections are absent from their target rows by direct
   field reads (O107: no "current client"; O102: `urls="not stated"`; O172 + whole pool:
   `smartstart` → 0).
4. AMEND-* integrity: all 9 amendment rows' targets exist and names match (list in LA-5). PASS.
5. Confirmed the one p13a item the backend DID ingest (211-skins → re-scored corroboration,
   quoted in O002) — which is what makes the drop easy to miss on a spot-check.

## Axis enumeration method
- Mapped all 18 axes of 00_category_axes.md to their assigned finder sections (grep of `^##`
  headings across 08/09/10_axes_* + the four axis sub-agent files). All 18 assigned. Table in
  16_critic.md.
- Verified each axis has ROWS in the register (keyword greps: epilepsy 2 · service/guide dog 2 ·
  volunteer transport 10 · adapted sport 12 · food security 4 · fee-for-service/ABA 12 ·
  hospice/palliative 10 · SEAC 25 · EarlyON 18 · military/MFRC 12 · MOW 8 · DTC/RDSP 2 ·
  registry 28 · justice 35 · sexuality/relationships 9). No axis is file-only.
- Stigmatised-class rule spot-check: axis 5 sexuality has a dedicated own-site sub-file
  (09_axes_b_axis5_sexuality.md) and the pool carries the PPO discontinued-program record (O335)
  — the required own-site leg happened.

## Sources, queries and probes (including the empty ones)

### Repo / local (no search cost)
- `shasum` freeze check ×2 (start `ec08e011cc86`, end identical).
- Pool profiling scripts (kinds/dispositions/confidence/modality; francophone-skew measurement:
  ~65 fr-flavoured rows, SHIP 23% vs pool 18%, high-conf 52% vs 46% — NO adverse skew).
- Absence-dependence check: 0 of 43 absence rows cite dsontario.ca (the projected weak register
  contaminated nothing).
- Greps for dropped candidates (Ottawa Share, Ancoura, NEADS, QCH, Locomotor, St Mary's, Terrace
  Youth, PSO, CAPSA, Storey/Camey/Kom's, Samaritan (correctly out-of-scope), Portia (present via
  15_pass2 row), Coeur Ouvert (present), camps names: Learn2ABA 0 · CORE Learning 0 ·
  Destiny's Way 1 (mention) · Tamir 2 · caredove 1 · smartstart 0).
- O194 located (O. Reg. 272/25 already carried); OCTC continuity flag present (O003/O025/O282).

### e-Laws REST (zero search cost) — the designation leg
- `GET /laws/api/v2/legislation/en/doc-search/regulation/930398` → O. Reg. 398/93 **in force**,
  active items, amendments visible through O. Reg. 533/24. Full-text pulled to scratchpad
  (`reg39893.json`), split into items, enumerated all items matching Ottawa-area tokens
  (Ottawa|Carleton|Nepean|Gloucester|Vanier|Kanata|Orléans|Eastern Ontario|Prescott|Renfrew|
  Stormont) → **63 items**, each read. Yielded: item 168 (PCIL — pool O075 SHIP, designation
  unrecorded), item 148.1 (MOW Ottawa — pool O299 SHIP, unrecorded), item 161 (OCRRTC — possible
  Roberts/Smart identity, lead), item 95.1 (FSO Community Integration Program — legacy, see
  below), plus ~15 pool-carried bodies with scoped designations (list in 16_critic.md).
  ⚠ Token-scan caveat, stated per the brief's own rule: a name-token scan of a register
  under-recalls by construction; the 63 are a floor. The finder's full-document read plus my
  token pass together still found new items, which is the point of S-2.
- `GET .../regulation/250272` → O. Reg. 272/25 Table item 2 = "City of Ottawa / All". Confirms
  pool O194 against the current instrument.

### Web probes (WebSearch ×3, WebFetch ×6, curl ~10 — did NOT approach the budget)
- WebSearch "ABLE2 Ottawa Disability Tax Credit OR RDSP help Ontario" → no ABLE2 DTC/RDSP
  service; surfaced the ESDC navigation-funding thread.
- WebSearch "ESDC funded navigation organizations Canada Disability Benefit DTC RDSP help Ottawa
  Ontario 2026" → the SDPP-D Disability Benefits Navigation page.
- r.jina.ai fetch of the canada.ca DBN page (WebFetch 403'd on canada.ca — known behaviour;
  r.jina.ai cleared it): application period 2026-08-19 → 2026-10-08, up to $1M/2yr. → O394
  staleness trigger, NOT a refutation (no funded Ottawa navigator exists today).
- WebFetch vulnerablepersonsregistry.ca → partner communities verbatim: "Bradford West
  Gwillimbury/Innisfil, Brantford, Guelph, Stratford, Waterloo Region" — **Ottawa NOT a partner**;
  the Waterloo-refutation shape does not transfer.
- WebFetch able2.org (LOADED-OK, nav lists Funding Brokerage) · able2.org/programs-services/
  (**404**, guessed path, recorded) · able2.org/programs/funding-brokerage/ (LOADED-OK: SSAH/
  Passport/Autism contracts, 10% fee, info@able2.org, 613-761-9522) → shippable find.
- EBO (centre-ebo.com) francophone side, probing O394 from the French surface the axis pass read
  only in English: homepage text scan → no REEI/RDSP hit; sitemap → services-dimpot only;
  wp-json search REEI → 1 hit (PUBLICATIONS), RDSP → 0, handicap → 3 pages; read pages 13108 +
  14070 via wp-json — the REEI appears only in a resource-LINKS list (CELI/REEE/REEI/BEC row) and
  "Saviez-vous que" is tax-facts prose. **No hands-on DTC/RDSP service. O394 holds from the
  French side too.**
- familyservicesottawa.org: /services-and-programs/ (WebFetch; page exposes "Test education" /
  "Testing New Program" stubs — currency caution) · wp-json search "integration" → only a staff
  profile · sitemap_index → page-sitemap (85 URLs, all listed, none integration/disability) ·
  /services/support-programs/ (9 programs, none DD). **Item 95.1's "Community Integration
  Program" is designation-lag, not a live find.**

### Probes that returned nothing (recorded as required)
- FSO wp-json unauthenticated default-UA call → empty (browser UA succeeded — the UA-gate form).
- EBO homepage disability-term scan → 0 matches.
- WebSearch #1's result set contained zero ABLE2 pages (its DTC/RDSP absence was settled on
  ABLE2's own site instead).

## Verified absences asserted by THIS pass
1. **ABLE2 offers no DTC/RDSP navigation service.** Grain: able2.org current program set (nav +
   funding-brokerage page). Method: own-site read, 2026-08-21. (Supports O394.)
2. **EBO's francophone surface carries no REEI/RDSP or DTC hands-on service.** Grain: full
   wp-json search + sitemap of centre-ebo.com. Method: REST enumeration + page reads, 2026-08-21.
   (Supports O394; closes the "the axis read only the English page" hole.)
3. **Ottawa is not a vulnerablepersonsregistry.ca partner community.** Grain: the registry's own
   partner list. Method: page read, 2026-08-21. (Closes the Waterloo-refutation transfer risk.)
4. **FSO's current site carries no Community Integration Program.** Grain: 85-URL page sitemap +
   support-programs page. Method: sitemap enumeration + page reads, 2026-08-21.

## Sub-agents spawned
NONE. All work in this single agent.

## Search budget — MANDATORY LINE
**I did NOT run out of WebSearch.** 3 WebSearch calls total (per-agent-tree ceiling ~200);
everything else was direct URL probing, REST endpoints and repo work, per the brief's ordering.

## Tool-call count and duration
~35 tool calls (2 file reads at start, ~20 Bash, 6 WebFetch, 3 WebSearch, 1 ToolSearch, writes).
Single session, roughly 1.5–2 hours of wall time.

## Verdict (mirror of 16_critic.md)
Shippable finds 2 by root cause (ABLE2 Funding Brokerage; FLSA designation correction-set
O075/O299/O282-edit), 4–5 at row grain; +1 amendment-grade staleness trigger on O394. Leads 4.
≤2 bar: NOT MET at row grain — but the binding blocker is the loop, not the landscape: the v2
register is not a faithful record of the pass-2/3 sweep (LA-1/LA-2), and reconciliation must
precede pricing, subset selection, or another finder loop.
