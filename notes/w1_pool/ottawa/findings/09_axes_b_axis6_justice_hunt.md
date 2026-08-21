# Axis 6 (Justice involvement) — Ottawa — Hunt record

Sweep run 2026-08-21. Sub-agent for City of Ottawa AXIS 6: justice involvement for people with disabilities (court diversion, DD justice programs, police vulnerable-person liaison, victim services with disability stream, legal supports for accused-with-disability, victim supports).

STIGMATISED CLASS axis — index null results are EXPECTED, not evidence of absence. Own-site read of enumerated provider set required before any absence claim.

## Pre-check

- `grep -ic ottawa data/local_resources.csv` → 5 hits (none are actually Ottawa rows — false-positive substring matches on "Ottawa" elsewhere, e.g. "Ottawasaga"/etc; confirmed via `grep -io 'ottawa[a-z]*' ... | sort -u` → only literal "Ottawa" and "ottawasaga"). Ottawa is effectively unmodelled in Layer 1 today.
- `grep -ic ottawa data/programs.csv` → 4 hits, same caveat.
- No pre-existing Ottawa justice-axis rows to build on.

## Search / fetch log (chronological)

1. WebFetch `ottawapolice.ca/en/in-your-neighbourhood/vulnerable-persons-registry.aspx` → 404 (stale bookmarked path).
2. WebSearch "Ottawa Police Service Blue Envelope program autism disability Ontario" → only U.S. jurisdictions found (Ontario CA, Naperville, Kettering, Indiana BMV); no Canadian/Ottawa hit. → contributes to verified absence on Blue Envelope specifically.
3. WebSearch "ottawapolice.ca vulnerable persons registry" → surfaced MedicAlert Connect Protect as OPS's actual vulnerable-persons program (not a Blue-Envelope-style card).
4. WebSearch "Ottawa Police Service community development diversity race relations mental health unit" → surfaced Diversity Resource and Relations (DRR) unit, Mental Health Unit, Mental Health C.H.A.N.G.E. Initiative, EDI/DRIVE2 strategy — none disability-specific enough on their own except MHU (pursued further).
5. WebFetch `ottawapolice.ca/.../connect-protect.aspx` → 404 (stale path).
6. WebFetch `ottawapolice.ca/.../mental-health-change-initiative.aspx` → 404 (stale path).
7. WebFetch via `r.jina.ai` proxy on both dead URLs above → confirmed genuine 404 ("we've launched our new website"), not a bot-block — OPS relaunched its site and old paths are gone.
8. WebFetch (jina proxy) `ottawapolice.ca/.../community-safety-and-well-being/` → LOADED-OK, listed the live URL set: Mental Health Unit, Connect Protect, Operation Access, Adult Pre-Charge Diversion, Community Youth Unit.
9. WebFetch (jina proxy) `ottawapolice.ca` homepage → LOADED-OK, confirmed nav structure incl. Victim Support, Diversity Resource and Relations, Community Equity Council, Accessibility contact (613-236-1222 non-emerg / TTY 613-232-1123).
10. WebFetch `ottawapolice.ca/.../connect-protect/` (current path) → LOADED-OK. Full extract captured in findings file.
11. WebFetch `ottawapolice.ca/.../mental-health/` (current path, MHU/MCRT) → LOADED-OK. Full extract captured.
12. WebFetch `ottawapolice.ca/.../adult-pre-charge-diversion-unit/` → LOADED-OK. No disability hook found — excluded.
13. WebSearch "'victim support' ottawapolice.ca disability" → surfaced Victim Support Unit / V-WAP pages and Ottawa Victim Services (OVS) partnership.
14. WebSearch "John Howard Society Ottawa mental health court diversion developmental disability" → surfaced Red Maple Supportive Residence (Justice Transition Home) and Services in Court & Detention pages — strong hit.
15. WebSearch "Elizabeth Fry Society Ottawa services women justice" → surfaced programs (court support, diversion, in-reach) but no disability hook in the summary; pursued own-site check.
16. WebSearch "Community Legal Services Ottawa Carleton disability justice" → CLSO confirmed general legal clinic (housing/immigration/employment); no disability-specific criminal-justice program surfaced.
17. WebFetch `johnhoward.on.ca/ottawa/services/services-court-detention/` → LOADED-OK. Bail Verification, Direct Accountability Program (general, no disability hook), Ottawa-Carleton Reintegration Services (custody outreach + Ottawa Mental Health Court support) — captured.
18. WebFetch `johnhoward.on.ca/ottawa/services/residences/` → LOADED-OK. Red Maple Supportive Residence / Justice Transition Home — explicit developmental-disability quote captured.
19. WebSearch "ARCH Disability Law Centre criminal justice services Ottawa" → confirmed ARCH is Toronto-based/Ontario-wide but no criminal-justice-specific service surfaced; pursued own-site check (#31 below).
20. WebSearch "VCARS Victim Crisis Assistance Ontario Ottawa" → surfaced Ottawa Victim Services (OVS) as the local VCARS delivery org, address/phone captured.
21. WebFetch `ovs-svo.com/support-programs-for-victims-of-crime-and-tragedy/` → LOADED-OK. Full program list (VCARS, VQRP+, VSCP, OVS-VSU Partnership) — no dedicated disability stream found beyond a generic non-discrimination clause. Excluded.
22. WebSearch "'Ottawa Mental Health Court' Ontario Court of Justice program eligibility" → surfaced Youth Mental Health Court guide (HSJCC PDF), Ontario Court of Justice specialized-courts page, champlainhealthline.ca MH-courts-and-diversion listing for Ottawa.
23. WebSearch "DSO Eastern Region scsonline.ca justice involvement developmental disability referral" → surfaced DSOER/SCS org info and a first mention of "Court outreach" as a named SCS service.
24. WebSearch "Ottawa-Carleton Association for Persons with Developmental Disabilities OCAPDD justice dual diagnosis" → org overview + dual-diagnosis framing found; no justice-specific program surfaced in search results. Own-site NOT independently fetched this pass — logged as an open lead, not a verified absence.
25. WebFetch `champlainhealthline.ca/listServices.aspx?id=11237&region=Ottawa` (Mental Health Courts and Diversion Programs — Ottawa) → LOADED-OK. Single listing: The Royal — Integrated Forensic Program.
26. WebSearch "scsonline.ca 'court outreach' OR 'justice' developmental disability Ottawa" → confirmed "Court outreach provides support to divert individuals from the justice system toward mental health court and services in the community" plus SCS's Brokerage Service (bilingual dual-diagnosis service) and office address.
27. WebSearch (French) "'programme de déjudiciarisation' déficience intellectuelle Ottawa tribunal santé mentale" → surfaced The Royal's Integrated Forensic Program (French-language directory listing, esantementale.ca), a Quebec MOJ program (out of scope — Quebec not Ontario), and LaRessource's justice toolkit for professionals (Ontario-wide, francophone).
28. WebSearch "Royal Ottawa Integrated Forensic Program court support case management site:theroyal.ca" → confirmed theroyal.ca URL directly, plus FITT-DD (developmental disability stream) mention and family-peer-support page.
29. WebSearch "LaRessource Ottawa déficience intellectuelle justice organisme francophone" → confirmed LaRessource is professional/agency-facing (capacity-building + justice-sector toolkit for professionals), not a direct service to individuals/caregivers.
30. WebFetch `hsjcc.on.ca/wp-content/uploads/Ottawa-Youth-Mental-Health-Court-Guide-English-2017-02.pdf` → FAILED (binary/PDF not parseable by direct WebFetch).
31. WebFetch (jina proxy) same PDF URL → LOADED-OK this time (jina's PDF-to-text conversion worked). Full YMHC eligibility, referral process, and contacts captured (Feb 2017 document — later superseded by direct ysb.ca page, see #34).
32. WebFetch `laressource.ca/fr/a-propos` → LOADED-OK. Confirmed professional-facing scope, Ontario-wide catchment, no direct justice service. Excluded per scope rule (not a direct service).
33. WebFetch `theroyal.ca/programs-clinics-services-directory/integrated-forensic-program/` → LOADED-OK. Full IFP + FITT-DD extract captured (see findings file) — this is the authoritative current source, superseding the champlainhealthline.ca listing.
34. WebFetch `scsonline.ca/services/dsoer/` → LOADED-OK. DSOER eligibility ("You live in the Eastern Region, have a developmental disability, and are 18 years old"), catchment (Ottawa + SDG + Prescott-Russell + Renfrew), contact captured. No court-outreach detail on this specific page.
35. WebSearch "scsonline.ca 'court' OR 'justice' service page Ottawa developmental disability" → confirmed the Service Definitions page as the location of the Court Outreach definition, plus a note that SCS resources reference access-to-justice for linguistic/disability communication barriers generally.
36. WebFetch `efryottawa.com/programs-and-services/` → LOADED-OK. Full program list (Court Support, Pre/Post-Charge Diversion, In-Reach, residences) captured — explicitly checked for disability language, none found. Excluded per "stated not inferred" rule.
37. WebFetch `ottawapolice.ca/en/reports-and-services/support/victim-support/` → LOADED-OK. Victim Support Unit / V-WAP captured — "victims with special needs" phrase noted but not expanded into a disability eligibility criterion. Excluded.
38. WebFetch `scsonline.ca/intake/application-dsoer/service-definitions-dso/` → LOADED-OK. Confirmed the exact one-line Court Outreach ("Justice Brokerage") definition; no other justice/victim/forensic service definitions found on that page.
39. WebFetch `scsonline.ca/about-us/` → LOADED-OK. SCS mailing address, phone, email, Strategic Plan 2023-2028 reference (currency evidence) captured.
40. WebSearch (French) "'agent de liaison' personnes vulnérables police Ottawa autisme" → no Ottawa-specific francophone police-liaison program found; only generic/Quebec/international results. Contributes to a verified absence (no separate francophone-specific liaison program beyond general bilingual service delivery).
41. WebSearch (French) "'aide juridique' personnes handicapées justice Ottawa clinique juridique" → surfaced Clinique Juridique Francophone d'Ottawa (general legal aid incl. ODSP/income-maintenance, not criminal-justice-specific) and CAJDP (Indigenous + disability accommodation language support, general legal aid). Neither is a criminal-justice-with-disability-hook program — out of scope for this axis.
42. WebSearch "Youth Services Bureau Ottawa 'Youth Mental Health Court Worker' program page" → found the live ysb.ca page directly, superseding the 2017 HSJCC PDF as the current authoritative source.
43. WebSearch "Ottawa Community Youth Diversion Program disability developmental Ottawa Ontario" → confirmed BGC Ottawa runs this (general EJM/EJS diversion, no disability hook found in search results; bgcottawa.org NOT independently fetched — open lead).
44. WebFetch `ysb.ca/services/youth-justice-services/youth-mental-health-court-worker/` → LOADED-OK. Full YMHC worker program, eligibility quote, named current contact (Michelle Pasztor), dated referral form (Feb 2025) / pamphlet (Jan 2024) captured.
45. WebFetch `ysb.ca/contact-us/` → LOADED-OK. YSB main address/phone/email/crisis line captured.
46. WebFetch `archdisabilitylaw.ca/services/` → LOADED-OK. Confirmed Ontario-wide (not Ottawa-specific) reach and confirmed NO criminal-justice/accused-with-disability service offered — excluded, not a verified absence of Ottawa reach (ARCH doesn't do this type of service anywhere).
47. Bash grep duplicate checks against `data/local_resources.csv` and `data/programs.csv` for every candidate name/alias — see individual "Already carried?" fields in the findings file. None of the 7 candidates found were already carried. Confirmed `prog_tps_vulnerable_person_registry` (Toronto) already exists as a structurally analogous program in another city, validating the Connect Protect find's program archetype.

## Tool-call count

Approximately 47 WebSearch/WebFetch calls plus ~5 Bash grep calls = ~52 tool calls total this sweep.

## Blocked / bot-blocked URLs and how handled

- `ottawapolice.ca` old bookmarked paths (2 URLs) → genuine 404s (site relaunch), NOT bot-blocking — confirmed via r.jina.ai proxy read showing the site's own "new website" 404 message rather than a stub. Resolved by re-searching for the current URL structure.
- `hsjcc.on.ca` PDF → direct WebFetch failed to parse binary PDF; r.jina.ai proxy successfully converted it to text. Superseded anyway by a live ysb.ca HTML page found later (#42/44), which is now the primary source.
- No ottawa.ca (municipal) URLs were needed this pass — axis 6 providers are almost entirely police/provincial/charity, not City-of-Ottawa-department pages, so the documented Incapsula bot-block workaround was not required.

## Budget status

Did not run out of search budget. Stopped after reaching diminishing returns (7 solid candidates + several explicit exclusions + 3 flagged-but-unresolved leads for a possible follow-up pass: OCAPDD's own site, BGC Ottawa's own site, and MedicAlert's own registration child URL).

## Open leads for a possible follow-up pass (not verified absences — own-site check not completed)

1. `ocapdd.on.ca` — never directly navigated; only reached via search-result summaries. Should be checked directly (including site search/sitemap) before concluding OCAPDD has no justice/dual-diagnosis-with-justice program.
2. `bgcottawa.org` — never directly navigated for the Ottawa Community Youth Diversion Program's intake criteria; should be checked for any disability-specific accommodation or stream.
3. `medicalert.ca/subscription-plans` — the Connect Protect registration child URL was cited from OPS's own page but not independently loaded/verified this pass.
