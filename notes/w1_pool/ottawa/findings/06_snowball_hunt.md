# Ottawa — modality 06_snowball — hunt record

Written early, re-saved as research proceeds.

## Pre-flight: grep against existing data

`grep -i ottawa data/local_resources.csv data/programs.csv data/geography_crosswalk.csv` —
no Ottawa-specific rows exist yet in local_resources.csv or programs.csv (only coincidental
"Ottawa Street" Hamilton addresses and geography_crosswalk placeholder). This is a true
onboarding — no existing Ottawa inventory to de-duplicate against, per the finder brief.

**Exception found before any snowball walk began — `loc_karis` (Karis Disability Services,
formerly Christian Horizons):** already carried, province-wide agency. Its own catchment note
(verbatim, 2026-08-20) already states its East District covers **"Ottawa & Kingston"** but the
row's `serves_municipalities` column is explicitly scoped to only the six areas covered so far
and says it "must be extended as Durham, Peterborough, Ottawa, Niagara and Waterloo are
onboarded — do NOT re-research it then." **This is an EDIT to an existing row, not a new
candidate** — see the Karis block in findings.md for the East District contact info this pass
adds (613-225-5900, edo@karis.org, 1950 Merivale Rd Unit 3, Ottawa K2G 5T5 — sourced from
southeasthealthline.ca, LOADED-OK, last-updated 2026-04-28).

## Sub-agents spawned (declare per brief — model named explicitly)

Both spawned via the Agent tool with `model: sonnet` (claude-sonnet-5) explicitly declared,
`subagent_type: general-purpose`, run in background, one level deep (briefed not to spawn
further sub-agents). Both told to write nothing to disk themselves (their only handoff is
their final report text) — accepted risk since they are the leaf level and their return text
is captured directly into this findings set by the parent.

1. **SEAC rosters — OCDSB/OCSB/CEPEO/CECCE.** Asked to find each board's Special Education
   Advisory Committee member-organisation roster (and Catholic-board transition-planning
   guides), verify each named org's own site, run the grep check, and report back with URLs +
   load status. **RETURNED: ~50 tool calls, ~417s.** Reached primary-source documents for
   OCDSB (governance Policy P.019.GOV, found by curl after WebFetch 403'd it), CEPEO (dated
   CCES meeting-minutes PDF via Google Drive, parsed with Read since WebFetch couldn't handle
   the binary), and CECCE (`ecolecatholique.ca/education-specialisee`, combining roster +
   transition resources on one page). **OCSB roster could not be reached as a primary
   document** — the sub-agent explicitly reports "I ran out of useful search results" for a
   complete OCSB SEAC roster or transition guide; three org names were corroborated only via
   repeated WebSearch snippets. 10 new organisations surfaced (Down Syndrome Association –
   NCR, Learning Disabilities Association of Ottawa-Carleton, FASD ONE, VOICE for Deaf/HoH
   Children – Ottawa Chapter, OPVIC, SFOA, AFPED+, RESO, Collège La Cité's ICEC/CICE program,
   CFFO, Le P'tit Bonheur), all merged into findings.md with full six-test detail where
   available.
2. **Francophone hub + CHRC network + Snow Go agencies' other programs.** Asked to walk
   Montfort Renaissance/Centre de services Guigues, ACFO, CECCE family-services pages (Workstream
   1), and the 10-ish CHRC network sites plus the nine Snow Go agencies' own sites for programs
   beyond snow clearing (Workstream 2). **RETURNED: ~39 tool calls, ~454s.** Workstream 1
   independently found CFFO (converging with Sub-agent 1 — strong corroboration) and confirmed
   ACFO/CECCE's family pages/MIFO have no disability program (out of scope, one line each per
   the brief). Workstream 2 found the CHRC/Snow-Go "seniors + adults with a physical
   disability" bundle pattern across 6 agencies (SEOCHC, WOCRC, ROSSS, Good Companions, EORC,
   OWCS, plus Glebe Centre) with SEOCHC's page fully first-party-quoted and the rest pending a
   direct load; flagged Overbrook-Forbes CRC as a genuine unresolved gap (dead domain, no
   confirmed successor); did not exhaust `r.jina.ai` fallback on 3 blocked CHRC sites (Sandy
   Hill, Orléans-Cumberland, OWCS's Adult Day Program page) — self-reported as "incomplete, not
   exhausted."

## Sources walked directly (main agent, not sub-agents)

### Confirmed working / used
| URL | result |
|---|---|
| `https://www.cheo.on.ca/en/about-us/partners.aspx` | WebFetch 200. Rich curated partner list — CTCTC, Crossroads, S.D.&G. Developmental Services Centre, Rideauwood, The Royal, Valoris, Hopewell, Citizen Advocacy Ottawa (FASD support), Ottawa Service Coordination, PLEO, several CHCs, and many non-disability partners (Indigenous, immigrant, faith, hospital) |
| `https://www.cheo.on.ca/en/clinics-services-programs/next-steps-ottawa.aspx` | WebFetch 200. A post-diagnosis resource guide — names Service Coordination, Children at Risk, Children's Inclusion Support Services, Crossroads Children's Centre, ACSD, SSAH, DTC, Easter Seals incontinence grant |
| `https://www.cheo.on.ca/en/resources-and-support/community-supports.aspx` | WebFetch 200. Very rich curated list by category (accommodations, coordination, Indigenous, LGBTQ2S, mental health, crisis, hematology/oncology camps) — most disability-relevant names already covered by the two pages above; the rest (camps, mental-health-only bodies) triaged out of scope |
| `https://www.ottawadisability.com/members` | WebFetch 200. **The single richest hub found this pass** — 19 named member orgs, several never before seen: ABLE2, CNIB/VLRO, Council on Aging (out — 65+), CCRW/CCRT, ACCESSCSS, DANEO, DEEN, Guillain-Barré/CIDP Foundation, Huntington Society, March of Dimes (already known), MS Society, Neil Squire Society, OCAPDD, OILRC, Parkinson Canada Eastern Ontario, Pathways to Independence, Spinal Cord Injury Ontario, VHA Health & Home Support, Vista Centre |
| `https://www.ocapdd.on.ca/` | curl 200 (~20.7 KB) + WebFetch 200. No phone/email in raw HTML (likely JS-injected) |
| `https://www.able2.org/about-us/` | WebFetch 200 |
| `https://liveworkplay.ca/about/` | WebFetch 200 |
| `https://tceottawa.org/` | WebFetch 200 |
| `https://vistacentre.ca/` and `/contact/` | both WebFetch 200 |
| `https://rotaryhome.ca/respite-overview/childrens-respite/` | WebFetch 200 |
| `https://www.champlainhealthline.ca/displayService.aspx?id=210302` (Children at Risk) | WebFetch 200. Last-updated field read "2026-10-29" — **later than today's date (2026-08-21)**. Flagged as a currency-evidence anomaly in findings.md, not trusted at face value. |
| `https://www.champlainhealthline.ca/displayService.aspx?id=211414` (VLRO Ottawa) | WebFetch 200, last-updated 2026-01-29. Service-area field notably does NOT list Ottawa among its named counties despite the office being located in Ottawa — unresolved, flagged in findings.md |
| `https://www.champlainhealthline.ca/displayService.aspx?id=211657` (SCIO Champlain) | WebFetch 200, last-updated 2026-02-09 |
| `https://www.southeasthealthline.ca/displayService.aspx?id=211292` (Karis East District) | WebFetch 200, last-updated 2026-04-28 |

### Blocked / failed
| URL | what happened |
|---|---|
| `https://www.cheo.on.ca/en/patients-and-families/community-resources.aspx` | curl 404 |
| `https://www.cheo.on.ca/en/programs-and-services/community-resources.aspx` | curl 404 (guessed path; real page found via search instead — the two CHEO pages above) |
| `https://daneo-raipheo.ca/voices-of-advocacy/partners/` | WebFetch 503, twice, on two separate attempts. DANEO's partner list was NOT independently read; the Ottawa Disability Coalition members page substituted as the primary hub instead. |
| `https://www.ocapdd.on.ca/contact-us/` and `/contact/` | both 404. Contact info for OCAPDD sourced from third-party aggregation instead — flagged as not first-party-confirmed in findings.md |
| `https://causewayworkcentre.org/employment-programs/`, `/about`, `/find-work` | all WebFetch 200 but returned **navigation chrome only, no body text** — the trap-5 "blocked 200" shape the finder brief warns about. Causeway is a LEAD, not a candidate, pending a browser-rendered read |
| `https://tamirfoundation.ca/` (guessed wrong domain) | DNS failure (`ENOTFOUND`). Correct domain `tamir.ca` identified via WebSearch but not re-fetched before time ran out on that block — flagged in findings.md |
| `https://cnib.ca/en/contact/vision-loss-rehabilitation-ontario-ottawa` | WebFetch 403. Retried via `https://r.jina.ai/https://cnib.ca/en/contact/vision-loss-rehabilitation-ontario-ottawa` (curl, `--compressed`) — got HTTP 200 but the page content itself was a redirect stub to `cnib.ca/en/system/403`, i.e. genuinely blocked, not a proxy artefact. This is why the VLRO Ottawa catchment question (does it cover Ottawa proper?) is unresolved. |
| `https://www.ocapdd.on.ca/contact-us/` (OCAPDD name variant check) | 404 as above |

### Searches run (WebSearch), roughly in order
CHEO family resource guide / community resources partners Ottawa Ontario · OCAPDD Ontario ·
Citizen Advocacy Ottawa disability Ontario community partners · Causeway Work Centre Ottawa
Ontario employment disability · LiveWorkPlay Ottawa Ontario intellectual disability · Total
Communication Environment Ottawa Ontario · Vista Centre Ottawa Ontario disability services ·
Tamir Foundation Ottawa Ontario developmental disability · Ottawa Rotary Home Ontario disability
children · "Children at Risk" Ottawa Ontario disability · Autism Ontario Ottawa chapter · Tamir
Ottawa website (domain correction) · Ottawa Independent Living Resource Centre disability
Ontario · Neil Squire Society Ottawa disability employment technology · CNIB Ottawa office
Vision Loss Rehabilitation Ontario Ottawa · CCRW/Canadian Council on Rehabilitation and Work
Ottawa disability employment · Multiple Sclerosis Society Ottawa chapter Ontario programs ·
Spinal Cord Injury Ontario Ottawa Eastern region office · Pathways to Independence Ottawa
Ontario disability employment · Karis Disability Services East District Ottawa Kingston office
phone.

Every search except one ("Karis Disability Services East District...") already had "Ontario"
or "Ottawa" embedded per the brief's poisoned-search-namesake warning; none of these queries
hit a namesake-place false-positive (Ottawa, Ontario has no strong non-Canadian namesake
confusion the way Cambridge/London/Windsor do, but the discipline was kept anyway).

## Verified absences

None asserted this pass. Everything flagged as uncertain above (VLRO catchment, Causeway
eligibility text, Autism Ontario chapter currency) is left as an open question for Phase B
rather than written up as an absence — per the brief, a fetch-only non-result is not a verified
absence, and none of these blocks reached the bar of "enumerated the full provider set and
swept each one's own surface."

## Tool-call count / budget

**Main agent:** approximately 55 tool calls: ~20 WebSearch, ~18 WebFetch, ~6 Bash/curl, ~8
file writes/reads (findings + hunt files, re-saved several times as instructed), plus the
pre-flight greps. **Did not run out of WebSearch** — nowhere close to the ~200-call
per-agent-tree ceiling.

**Sub-agent 1:** ~50 tool calls, ~417s runtime. Ran out of useful search specifically for the
OCSB roster (explicitly self-reported); did not exhaust search overall.

**Sub-agent 2:** ~39 tool calls, ~454s runtime. Did not report running out of search; self-
reported leaving 3 blocked URLs "incomplete, not exhausted" due to time triage rather than a
search-budget limit.

**Approximate tree total: ~144 tool calls** (55 + 50 + 39), well under the ~200-call
per-agent-tree ceiling, though the two sub-agents' WebSearch usage was not separately itemised
against the shared budget — flagging for awareness rather than as a problem, since the total is
comfortably under the ceiling even under a worst-case all-WebSearch assumption.

## What a Phase B / verifier pass should do first (collected from the flags above)

1. Load `tamir.ca` directly (wrong domain guessed this pass).
2. Get a browser-rendered read of `causewayworkcentre.org`'s programs/eligibility pages (WebFetch
   only returned navigation chrome — a trap-5 blocked-200 shape).
3. Resolve whether VLRO's Ottawa clinical office (1385 Bank St) actually serves the City of
   Ottawa itself, given its Champlain Healthline service-area list omits Ottawa from its named
   counties.
4. Re-pull the Children at Risk, Ottawa healthline record and check its own Facebook/site for a
   genuinely dated post — the "2026-10-29" last-updated field is later than today's date
   (2026-08-21) and should not be trusted as currency evidence at face value.
5. Direct-load OILRC, Neil Squire (Ottawa page), CCRW (Ottawa page), MS Society Ottawa chapter,
   Pathways to Independence, ROSSS, The Good Companions, Glebe Centre, CFFO's own site, and the
   Montfort Renaissance Guigues page — all currently sourced from WebSearch summaries only,
   not first-party page loads.
6. Reconcile EORC's two pages' inconsistent eligibility framing ("adults with a physical
   disability" vs. "Adults 55+ and caregivers").
7. Retry OCSB's SEAC roster via its eSCRIBE meetings portal or by phone — the only board of
   four with no primary-source roster this pass.
8. Resolve the Overbrook-Forbes CRC gap (dead domain, no confirmed successor or dissolution).
9. Confirm the OCAPDD phone/address first-party (its own contact pages 404'd this pass).
