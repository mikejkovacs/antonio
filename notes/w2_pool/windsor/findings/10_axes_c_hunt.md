# W2 Windsor — Modality 10 hunt record (category-axis sweep C)

Assigned axes (10_axes_c): 1 sexuality/relationships · 2 abuse prevention · 3 justice involvement ·
4 hospice-palliative under 65 · 5 DTC/RDSP help · 6 fee-for-service agency layer · 7 EarlyON
specialized developmental streams · 8 agency training/workshop layer · 9 interprovincial/borderland
portability. Model: claude-sonnet-5 throughout (lead only — see "Sub-agents" below).

## ⚠ Sub-agents: NONE SPAWNED — concurrency limit, not a choice

I attempted to spawn 2 sub-agents (one for axes 1+2, one for axes 3+4+5), each pre-briefed with
the full finder brief + addendum + evidence bar + absence bar + tooling rules + output format,
model declared as claude-sonnet-5. **Both calls failed immediately: "Concurrent subagent limit
reached. You can run 20 subagents at once."** This is a session-wide cap, not mine alone — other
W2 Windsor finder modalities (06_snowball, 07_browser, 08_axes_a, 09_axes_b, etc.) were running
concurrently and had exhausted the slot pool. Per the tool's own instruction ("Do not retry") I
did not hammer retries; I did all nine axes myself, directly, with Bash/curl, WebFetch and
WebSearch. This means: (a) no sub-agent declarations below — there are none — and (b) I likely
covered LESS ground per axis than a two-sub-agent fan-out would have, which I've tried to flag
honestly per axis below rather than paper over with false confidence.

## ⚠ I RAN OUT OF SEARCH

**The WebSearch budget (200 calls) was exhausted mid-sweep** — not by me alone; the tool reported
"this session has used its web search budget (200 of 200 WebSearch calls)" after roughly 20 of my
own WebSearch calls, confirming the finder brief's warning that the ~200-call ceiling is **PER
AGENT-TREE**, shared with sibling finder modalities running in the same W2 Windsor wave. This hit
partway through axis 7 (EarlyON) and cut off axis 5 (DTC/RDSP) and axis 8 (training/workshops)
before they could get a full own-site sweep. Everything after that point in this record was done
with curl/WebFetch/direct-URL-probing only — no new WebSearch queries were possible. **This is the
single largest limiting factor on this modality's coverage; axes 5, 7 and 8 are the weakest as a
direct result and should be re-swept with a fresh WebSearch budget before any absence is shipped
for them.**

## Self-imposed caps / truncations
- Stopped chasing `familyrespite.org` sub-pages after the sitemap.xml path returned a Drupal
  "Page not found" body at 200 and one guessed path (`/training`) 404'd — did not do the
  brief's recommended `/media/<N>/download` HEAD-scan or a body-link harvest on this Drupal site.
  **Truncation, not a verified absence of a training portal there.**
- Did not locate the Sexual Assault Crisis Centre of Essex County's own domain (four guessed
  hostnames all failed to resolve/connect) within budget — the stigmatised-class own-site leg for
  this specific named provider in axis 2 is **NOT DONE**.
- Did not individually sweep 5 of 7 named EarlyON operators (Connections Early Years Family
  Centre, Drouillard Place Early Years Centre, Franco-Sol, Great Beginnings Child Center, Ska-na
  Family Learning Centre) for axis 7 — only the aggregate citywindsor.ca EarlyON page and JMCC
  were read.
- Did not check CRA's CVITP clinic/partner locator, Plan Institute's partner list, or any
  Windsor-Essex credit union's RDSP-desk page for axis 5 — WebSearch ran out first.
- Did not open the CMHA "Final-672-Court-Brochure" 2024 PDF found in search results — cited but
  unread.
- Did not do a browser-rendered check of any host in this sweep — no JS-only walls were hit that
  required one.

## Per-axis record

### Axis 1 — Sexuality and relationships (stigmatised class)
**Own-site leg completed** for: Community Living Windsor (clwindsor.org — home page + `/get-support`
page fetched), Community Living Essex County (communitylivingessex.org — home + `/services`),
Autism Services Inc. of Windsor and Essex County (autismservicesinc.com/services/), Windsor-Essex
County Health Unit sexual health clinic (wechu.org/your-health/sexual-health, via WebSearch
synthesis — not directly re-fetched), John McGivney Children's Centre transition services
(jmccentre.ca/get-help/transition-services/).
**Result: none of the five publish a named, disability-specific sexuality-education or
relationships programme.** CLW's closest offering is "MyCommunityHub," a general activity-
registration portal, not a sexuality/relationships curriculum. JMCC's Transition to Adulthood
service mentions "greater independence" but no relationships/sexuality content in what I read.
WECHU's sexual health clinic is wheelchair-accessible and open to anyone without referral, but no
DD-tailored stream was found — **this is "no programme keyed to disability," NOT "no help
available"** (the universal clinic remains open to a person with a disability) — stated per the
absence rule, not conflated.
**NOT checked:** a Windsor-Essex Planned Parenthood/sexual-health agency by that specific name
(none surfaced independently of the WECHU clinic itself); a comparable already-carried programme
exists elsewhere (`prog_eafwr_sex_talks`, Waterloo Region; `prog_pbs_sexual_health_education`,
Peel) confirming this category is real and has shipped before — its absence here is a genuine
finding, not a category error, but the sweep of 5 providers out of the 6+ named in the task is
**incomplete, not exhaustive** — grain: "the five providers I actually read, own-site, as of
2026-09-14." Method: browser-rendered WebFetch throughout; no blocks encountered.
**Verdict: a partial verified absence at the stated grain — do not ship as a full-category
absence without also sweeping a local Planned Parenthood-type agency and Family Respite Services'
own workshop calendar (see axis 8).**

### Axis 2 — Abuse prevention (stigmatised class)
**Own-site leg completed** for: Hiatus House (hiatushouse.com), Welcome Centre Shelter for Women
& Families (welcomecentreshelter.com), Windsor Police vulnerable-persons programming
(windsorpolice.ca). **NOT completed** for Sexual Assault Crisis Centre of Essex County (domain
not located) or Victim Services of Windsor-Essex's DISABILITY clause specifically (see candidate
notes — the VQRP+ disability-aids claim is WebSearch-only, not re-confirmed on vswec.ca itself).
**Findings:**
- Neither Hiatus House nor Welcome Centre Shelter states an explicit DD/cognitive-disability
  accommodation OR exclusion on the pages read — this is the AMBIGUOUS case the brief warned
  about (contrast the brief's cited trap: a shelter that explicitly EXCLUDES "significant
  cognitive/intellectual impairment as a primary diagnosis" — neither Windsor shelter states
  either an inclusion or an exclusion in what I read). **This is NOT a verified absence of
  accommodation, and NOT evidence of inclusion — it is an unresolved question that needs a
  phone call or a deeper page (intake policy / accessibility statement) neither shelter
  surfaced on its home page.**
- Windsor Police Vulnerable Persons Registry (candidate, above) is a genuine abuse/safety-
  adjacent finding, Windsor + Amherstburg only.
- Victim Services of Windsor and Essex County VQRP+ (candidate, above) — disability-hook clause
  unconfirmed first-party.
**Grain of what was checked:** the four named providers' own home/programme pages, 2026-09-14,
via curl/WebFetch, no blocks. **Method:** browser-rendered fetch.
**Verdict: no verified absence written for this axis — the leg is incomplete (SACC's site
un-located) and the two shelters' accommodation status is genuinely unresolved, not absent.**

### Axis 3 — Justice involvement (stigmatised class)
**Own-site leg completed** for: CMHA Windsor-Essex (windsoressex.cmha.ca/programs/justice-
support-services/), Legal Assistance of Windsor (legalassistanceofwindsor.com). **Confirmed
already-carried, catchment-checked (not re-filed):**
- **Regional Support Associates (RSA) / Dual Diagnosis Justice Case Management** —
  `loc_regional_support_associates` / `prog_rsa_ddjcm` already in `data/local_resources.csv` and
  `data/programs.csv`. RSA's own carried catchment text explicitly reads "from Sarnia and Essex
  in the west, south to Haldimand County and north to Owen Sound" — **Essex is already named**,
  confirming DDJCM already covers this area. No action needed; re-verified by reading the
  existing row, not by a new fetch.
- **ARCH Disability Law Centre** — `loc_arch`, province-wide (`serves = Ontario`), confirmed by
  reading the existing row. Applies to Windsor-Essex by its province-wide scope; no new row
  needed.
**Findings not otherwise carried:** CMHA Windsor-Essex's Justice Program Services (four
sub-programs — candidate, above) and Legal Assistance of Windsor (candidate, above; disability
hook unconfirmed). **Did not check:** Windsor youth-justice programmes with a DD stream
specifically (ran out of WebSearch before this sub-topic); "Community Legal Aid" as separately
named in the task turned out, on inspection, to be a generic descriptor — the actual clinic name
in Windsor-Essex is "Legal Assistance of Windsor" (covered) plus a "Windsor-Essex Bilingual Legal
Clinic" surfaced in one search result but not independently fetched — **unconfirmed, a lead
only.**
**Verdict: no verified absence written — genuine candidates found; youth-justice DD stream and
the bilingual legal clinic remain open, un-swept threads, explicitly flagged rather than silently
dropped.**

### Axis 4 — Hospice-palliative under 65
**Own-site leg completed** for The Hospice of Windsor and Essex County (thehospice.ca). Found:
two campuses (Windsor, Erie Shores/Leamington), explicit "adults, children" language clearing the
illness-vs-disability scope test in principle. **Did not check** Windsor Regional Hospital's
paediatric palliative programming (named in the task) — ran out of budget before this sub-topic;
**this is an incomplete sweep, not a verified absence** — the task specifically asked for this
second source and it was not reached.
**Verdict: strong candidate (Hospice), one named sub-topic (WRH paediatric palliative) unswept.**

### Axis 5 — DTC / RDSP help
**WebSearch ran out mid-axis.** Own-site checks completed only for: Unemployed Help Centre
(uhc.ca — homepage showed NO tax-clinic or DTC/RDSP content, though a CBC news search snippet
found earlier said UHC runs free tax clinics generally — **contradiction between a news source and
the org's own current homepage, unresolved**), Family Services Windsor-Essex (fswe.ca —
Income Tax Completion Service found and read verbatim; **no DTC or RDSP mention, and no disability
eligibility clause** — this is a generic low-income tax-prep service, likely OUT OF SCOPE per the
"generic low-income programs with no disability hook" exclusion, so NOT written up as a candidate).
**Not reached at all:** CRA CVITP clinic locator for a Windsor-Essex disability stream, Plan
Institute's local partner list, any Windsor-Essex credit union's RDSP desk.
**Verdict: NO verified absence — this axis is the most under-swept of the nine, purely on budget,
and should be the first re-swept if this modality is re-run.**

### Axis 6 — The fee-for-service agency layer
Strongest axis of the sweep. Found via a genuinely useful secondary route: `planyourtransition.com`
(a Windsor-Essex transition-planning collaborative site) named twelve local bodies; I independently
verified each name against `data/` (none duplicated) and against its OWN domain where the domain
could be found. Confirmed, own-site:
- **Family Respite Services Windsor-Essex** (familyrespite.org) — candidate, above.
- **Avenues Support Services / Family Services Windsor-Essex** (fswe.ca) — candidate, above.
- **Adult Protective Service Worker — FSWE** (fswe.ca) — candidate, above (bonus find, not a
  strictly-assigned axis but directly in scope).
**Checked and REJECTED (not shipped):**
- **Kids Country Club** — planyourtransition.com links it as a Windsor-Essex family resource, but
  its own site (kidscountryclub.org) states it is based in London, Ontario (Byron neighbourhood)
  and does NOT name Windsor or Essex anywhere in its own text (`grep -i "windsor\|essex"` on the
  fetched HTML → zero hits). **Does not meet the six-test bar's "documented catchment... in the
  source's own words" for this area.** Not written up as a candidate; noted here so a future
  sweep doesn't waste time re-discovering it without also re-checking this exact gap.
- **`supportyourway.ca`** — cited by planyourtransition.com as where FSWE's Avenues program
  recruits Direct Support Providers. **This host has NO WORKING TLS on ANY client tried**: plain
  curl → `LibreSSL: TLSV1_ALERT_INTERNAL_ERROR`; WebFetch → same underlying TLS error; r.jina.ai →
  `net::ERR_SSL_PROTOCOL_ERROR`. Per the addendum's rule ("a host with no working TLS is alive on
  http"), I retried on `http://` — it DOES return a 200 (40KB body), but the body is a
  Beefree-email-builder template fragment ("everybody needs respite" / "direct support") with an
  empty `<title>`, not a normal marketing site — i.e. **this is very likely a mis-published
  newsletter export, not FSWE's real recruitment page.** Recorded as a client/host anomaly, not
  used as evidence for or against Avenues.
**Not independently checked:** Christian Horizons (now Karis Disability Services, already carried
as `loc_karis` — its committed catchment list does NOT include Windsor-Essex, confirmed by reading
the existing row directly; correctly excluded, no conflict); Enhanced Respite — Erie St. Clair
LHIN (named on planyourtransition.com; `prog_enhanced_respite` already exists as a generic MCCSS
program row and Erie St. Clair's local administration of it was not independently verified —
**a gap**, likely already covered by the generic row and not a new local body).
**Method:** all curl/WebFetch, `--compressed`, browser UA where curl alone failed; no WebSearch
used past the initial discovery searches (Family Respite Services, Christian Horizons check).

### Axis 7 — EarlyON specialized developmental streams
**Thin. WebSearch ran out partway into this axis.** Found via curl/WebFetch only: the City of
Windsor's EarlyON page (citywindsor.ca) names **seven operating agencies** across Windsor-Essex —
City of Windsor (municipal), Connections Early Years Family Centre, Drouillard Place Early Years
Centre, Franco-Sol, Great Beginnings Child Center, Greater Essex County District School Board,
Ska-na Family Learning Centre (this last name reads as Indigenous-specific — worth a cross-check
against the Indigenous-services axis, not mine to file). The page mentions "specialized and
virtual programming that requires registration" but gives NO further detail on what the
specialized stream actually is. JMCC's own Speech & Language Therapy page names no distinct
"Preschool Speech and Language" sub-brand (unlike, e.g., London's "tykeTALK" comparator named in
the task). Tried `eriestclairhealthline.ca`'s keyword search for "infant development" and
"preschool speech" (permitted, non-211 platform) — both returned well-formed pages with ZERO
matching text, consistent with Phase A's finding that this platform's keyword search
(`listServices.aspx?keyword=`) "returns NO results for any keyword (not the search endpoint; do
not use)" — **so this null is NOT treated as evidence of absence; the search mechanism itself is
known-unreliable.**
**Verdict: NOT a verified absence.** The provider set (7 operators) was only 2/7 individually
swept (citywindsor.ca's aggregate page + JMCC). This axis needs a re-sweep of the other five named
operators' own sites, specifically for an infant-development or preschool-speech-and-language
sub-programme, before any absence can be written.

### Axis 8 — The agency training / workshop layer
**Thin, WebSearch-exhausted.** Checked FSWE's own "FSWE Training Institute"
(fswe.ca/programs-2/fswe-training-institute/) directly: this is a **professional continuing-
education offering** (a 4-day, $1,100/ticket Emotion-Focused Therapy certification for
psychotherapists) — explicitly NOT a family-facing workshop. **This is a genuine, own-site-sourced
negative for FSWE specifically** — FSWE does not run family workshops under this brand, only
clinician CE. Family Respite Services' homepage passingly mentioned a "Respite Training Portal /
Respite Services Training Certificate," but I could not reach the actual sub-page (see
truncations above) to determine whether this is FOR FAMILIES or FOR its own Direct Support
Providers (more likely the latter, based on the phrase "certificate," which reads like a worker-
credentialing programme, not a family workshop) — **unresolved, not shipped either way.** Did not
reach Community Living Windsor's or Community Living Essex County's event/workshop calendars
specifically (only their top-level program lists, which name no discrete family workshops).
**Verdict: NOT a verified absence.** One real negative (FSWE Training Institute is not
family-facing); everything else in this axis remains unswept.

### Axis 9 — Interprovincial / borderland funding portability
**NOT APPLICABLE**, confirmed and inherited from Phase A rather than re-derived: "Windsor–Detroit
is an international border (Canada–US), not a provincial one; no Ontario benefit ports across it
and no neighbouring province touches this area." (`notes/w2_pool/windsor/00_phase_a.md`, "What I
could not settle" / "Bottom line" sections; also stated explicitly in the W2 addendum, §"The
area": "The border: Windsor–Detroit is an international border, not a provincial one. The
interprovincial-portability axis is NOT APPLICABLE here.") I did not re-derive this myself beyond
confirming Phase A's own reasoning is sound (Ontario-benefit portability rules apply between
Ontario and another CANADIAN province, and no Canadian provincial border touches this service
area) — no new check performed, no new tool calls spent, per the addendum's own instruction that
this axis is already settled for Windsor.

## Already-carried confirmations (not new candidates, recorded for the register)
- `loc_regional_support_associates` / `prog_rsa_ddjcm` — catchment re-read, confirms Essex is
  already covered ("from Sarnia and Essex in the west").
- `loc_arch` — province-wide, re-read, confirms it applies here without a new row.
- `loc_karis` (Christian Horizons) — catchment re-read, confirms Windsor-Essex is NOT in its list
  (Barrie/Orillia/Hamilton/Toronto/Vaughan/Markham/Richmond Hill/Newmarket/Aurora/King/East
  Gwillimbury/Georgina) — correctly excluded from this area's candidates.
- `prog_apsw` (generic) + `prog_catulpa_apsw` (Simcoe) + `prog_fcc_niagara_apsw` (Niagara) — the
  established per-area row pattern that FSWE's APSW candidate above follows.

## Tool-call accounting
Approximately 20 WebSearch calls (consumed the shared agent-tree budget before axis 5/7/8 were
fully swept), ~35 WebFetch calls, ~15 Bash/curl calls (including sitemap fetches, r.jina.ai
fallback, http-fallback on the broken-TLS host, and `data/` grep checks). No browser (Chrome MCP)
needed — no JS-only wall was hit that curl/WebFetch/r.jina.ai couldn't clear. Ran for the
equivalent of a single long session (~1.5–2 hours of tool-call time). **Sub-agents: 0 spawned (2
attempted, both blocked by the session's concurrent-subagent cap — see above).**

## Extractor check
Run before reporting: `python3 scripts/w1_extract_pool_candidates.py --area windsor --pool-dir
notes/w2_pool --dry-run` — see terminal output in the orchestrator report. Headings in
`10_axes_c.md` use exactly `### <Name>` with no label prefixes or ids, per the brief.
