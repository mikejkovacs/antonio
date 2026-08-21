# Ottawa — modality 09_axes_b hunt record

Status: IN PROGRESS — writing early, re-saving as I go.

Model: Sonnet 5 (claude-sonnet-5), main agent. Sub-agents (if spawned): declared below with
model named explicitly.

## Sub-agents

Two spawned, both general-purpose, both model explicitly named **sonnet** (Sonnet 5, matching
the parent), one level deep, neither permitted to spawn further sub-agents. Both write their
own findings/hunt files (`09_axes_b_axis5_sexuality[.md/_hunt.md]` and
`09_axes_b_axis6_justice[.md/_hunt.md]`), to be folded into this file's Axis 5 / Axis 6
sections on completion.

1. **Axis 5 — sexuality and relationships.** Briefed with: full evidence bar, full absence bar,
   an enumerated provider set (OCAPDD/developmental-services agencies, Ottawa Public Health,
   Planned Parenthood Ottawa, CHEO, the four school boards, Sexual Assault Support Centre of
   Ottawa, DSO Eastern/SCS, Ottawa CHCs, francophone agencies), instruction to search English
   AND French, the required grep-before-flagging-new rule, and the r.jina.ai / Incapsula
   tooling note for ottawa.ca. Launched in background; awaiting completion.
2. **Axis 6 — justice involvement.** Briefed with: full evidence bar, full absence bar, an
   enumerated provider set (Ottawa Police Service vulnerable-person/diversion units, John
   Howard Society Ottawa, Elizabeth Fry Society Ottawa, Community Legal Services Ottawa
   Carleton, ARCH Disability Law Centre, VCARS Ottawa, DSO Eastern/SCS, OCAPDD, CHEO youth
   justice diversion, francophone equivalents), instruction to search English AND French, the
   grep rule, and the same tooling notes. Launched in background; awaiting completion.

Both completed and returned. Full hunt logs are in their own files
(`09_axes_b_axis5_sexuality_hunt.md`, `09_axes_b_axis6_justice_hunt.md`); summarized here:

- **Axis 5 sub-agent:** ~38-40 tool calls (12 WebSearch, 6 WebFetch, ~20 Bash/curl), ran
  405 seconds. Did NOT report running out of search budget — stopped the own-site leg at the
  six highest-plausibility providers by design (efficiency instruction), leaving four of ten
  enumerated providers at search-snippet depth only (flagged in its own file, not hidden).
- **Axis 6 sub-agent:** ~52 tool calls (47 WebSearch/WebFetch + ~5 grep), ran 434 seconds. Did
  NOT report running out of search budget — stopped at diminishing returns with three explicit
  open leads flagged for a possible follow-up pass (ocapdd.on.ca, bgcottawa.org,
  medicalert.ca/subscription-plans).
- Both sub-agents correctly applied the stigmatised-class rule: neither treated an index/search
  null as evidence of absence, and both completed a real own-site leg over an enumerated
  provider set before writing any absence.
- Both sub-agents independently hit the SAME failure mode — an old bookmarked/guessed URL
  404ing after a site relaunch — on ottawapolice.ca (axis 6) and oilrc.com (axis 5), and both
  correctly re-searched for the live URL rather than recording a false absence. Consistent with
  the finder brief's "after a relaunch, a 404 means URL moved until proven otherwise" rule.

## Sources/queries run (including empty ones)

### Axis 1 — SEAC rosters

- WebSearch "OCDSB Special Education Advisory Committee member associations Ontario" —
  returned useful links + an AI summary that I later found to be PARTLY WRONG/STALE (claimed
  Brain Injury Association Ottawa Valley, Canadian Dyslexia Association, CNIB Ottawa on the
  roster — none of these are on the live page as fetched). **Lesson: do not trust a WebSearch
  AI summary as the roster; always fetch the live page.**
- WebSearch "Ottawa Catholic School Board Special Education Advisory Committee member
  associations Ontario" — similarly thin/generic summary, live page fetch was far richer.
- `curl --compressed https://r.jina.ai/https://www.ocdsb.ca/programs-learning/special-
  education/seac-committee` — 125,069 b. Full membership list found at line ~1486 under
  "## Membership of the Special Education Advisory Committee": Autism Ontario - East Region,
  Association for Bright Children, Down Syndrome Association, VOICE for Deaf and Hard of
  Hearing Children, Learning Disabilities Association of Ottawa-Carleton, Ottawa-Carleton
  Assembly of School Councils, OCDSB Trustees, Easter Seals, FASD/ONE, Inclusion Action in
  Ontario.
- `curl --compressed https://r.jina.ai/https://www.ocsb.ca/our-schools/special-education/` —
  7,606 b. Full named 2022-2026 roster with individual reps: ABC, Autism Ontario, Down
  Syndrome Association – NCR, Easter Seals Ontario, Epilepsy Ottawa, FASD Group of Ottawa,
  Inclusion Action Ontario, LDAO-Ottawa Chapter, OPVIC, OCSB Catholic School Parents'
  Association, 2 trustees, 3 community members-at-large.
- WebSearch (French) x2 for CEPEO and CECCE CCES member lists — both returned only generic
  descriptions, no member names (as expected — these committees don't publish a standing
  roster page the way OCDSB/OCSB do).
- `curl --compressed https://r.jina.ai/https://cepeo.on.ca/comites/` — 36,567 b. Confirmed
  CCES eligibility criteria for member associations (incorporated, Ontario-active, serves
  children/adults with special needs) but no named roster.
- `curl --compressed https://r.jina.ai/https://cepeo.on.ca/a-propos/reunions-du-conseil-
  comites/` — 32,115 b. Found the CCES minutes archive AND, unexpectedly, that "Éducation
  spécialisée" in CEPEO's nav resolves to `letransit.cepeo.on.ca`, a whole separate school
  site (École Le Transit) rather than a program page.
- `curl -sL "https://drive.google.com/uc?export=download&id=..."` for the 2026-04-07 CCES
  minutes PDF — 422,724 b PDF, 4 pages, extracted with pypdf. Full named attendance list with
  associations: Association francophone de parents d'enfants dyslexique..., Société
  franco-ontarienne de l'autisme, Association des troubles d'apprentissage d'Ottawa-Carleton,
  Association du Syndrome de Down, regroupement des parents et amis des enfants sourds
  (absent that meeting), Programme d'intégration communautaire par l'éducation coopérative
  (absent). Also surfaced that CEPEO's own "Guide de transition" is STILL IN DEVELOPMENT as
  of this meeting (point 8.1) — recorded as a dated absence-of-a-published-guide, not chased
  further.
- `curl --compressed https://r.jina.ai/https://letransit.cepeo.on.ca/` — 5,765 b. Confirmed
  École Le Transit as a real day-treatment school partnership (CHEO, YSB, Le Royal, Centre le
  CAP) serving francophone students 4-18 in treatment placements.
- `curl --compressed https://r.jina.ai/https://www.ecolecatholique.ca/seances-et-comites` —
  21,099 b. CECCE names its "Comité consultatif pour l'éducation spécialisée" but points to a
  separate "Éducation spécialisée" page rather than listing members directly.
- `curl --compressed https://r.jina.ai/https://www.ecolecatholique.ca/education-specialisee` —
  56,565 b. THE RICHEST SINGLE SOURCE OF THE SWEEP: embeds multiple CCES meeting minutes
  directly in-page (not just links), naming Association du syndrome de Down, Association
  francophone de parents d'enfants dyslexiques..., Association Timbre de Pâques Ontario
  (resigned Nov 2025), plus a link to a downloadable "Guide à l'intention du parent" PDF, plus
  a description of a live SFOA board presentation (director + president named).
- `curl -sL "https://drive.google.com/uc?export=download&id=1JeLMiiFqpB8K..."` for CECCE's
  parent guide PDF — 17,187,720 b (17 MB), 48 pages, extracted with pypdf to 82,779 chars text.
  Annexe B ("Organismes et services d'aide aux parents...") is a full addressed/phoned
  community-resource list, Ottawa AND Kingston/Pembroke/Lanark-Leeds-Grenville regions (CECCE
  spans more than Ottawa) — I extracted only the Ottawa-region entries into candidates; the
  other-region entries are out of this area's scope and were not carried further.
- Direct curl (no proxy) HTTP-200 liveness checks for 11 org domains in one batch: dsancr.com,
  ldaottawa.com, voicefordeafkids.com, epilepsyottawa.ca, opvic.ca, fasdontario.ca,
  inclusionactionontario.ca, ocapdd.on.ca, resosurdite.com, afped.ca — all 200 except
  sfoautisme.org (503, recorded as a live-operation gap, not an absence, given corroborating
  first-party evidence elsewhere — see the candidate writeup).
- r.jina.ai fetches for About/Contact child pages of the above (dsancr, ldaottawa, epilepsy-
  ottawa, opvic, fasdontario/about, inclusionactionontario/about-us, voicefordeafkids/Chapters
  and /about-voice, resosurdite root, afped/qui-sommes-nous [404 — guessed path]).
  `r.jina.ai` TIMED OUT (422 AssertionFailureError) on `ocapdd.on.ca` both root and `/about-
  us/` — **new tooling note for future agents: ocapdd.on.ca must be read via direct curl, not
  r.jina.ai.**
- WebFetch tool used directly (not curl+jina) for `aiso.org`, because a direct curl there
  returned only a cookie-consent-banner shell (site is JS-rendered) and r.jina.ai's markdown
  render ALSO only captured the cookie-policy boilerplate, not the actual page body — WebFetch's
  own renderer got through where both other methods failed. **Tooling note: for aiso.org, use
  WebFetch directly, not curl or r.jina.ai.**
- Two WebSearches to disambiguate whether "Société franco-ontarienne de l'autisme" and
  "Association du Syndrome de Down" (seen on CEPEO/CECCE minutes) are DIFFERENT organisations
  from the English-named ones seen on OCDSB/OCSB (Autism Ontario, DSANCR) — confirmed
  Down Syndrome = the SAME bilingual org (DSANCR); SFOA confirmed to be a DISTINCT
  francophone-specific autism org, not simply Autism Ontario's French name.
- Deliberately did NOT re-fetch OCSB's separate Google-Sites family guide
  (`sites.google.com/ocsb.ca/guide-to-special-education/home`) — CECCE's guide already fully
  satisfied the brief's "transition guide with addresses" prediction and time was better spent
  on the two under-covered French boards. Recorded as an explicit gap, not hidden.



### Axis 2 — Volunteer transport

- WebSearch "volunteer driver program medical appointments Ottawa Ontario disability" —
  surfaced Volunteer Ottawa (inactive posting), WOCRC, Good Companions, Ottawa West Community
  Support, South East Ottawa CHC, and a champlainhealthline.ca list-services page.
- WebSearch "Rural Ottawa South Support Services volunteer transportation Osgoode Rideau
  Ontario" — surfaced ROSSS's own site plus 211Ontario/BSO/Champlain Healthline/Caredove
  listings; AI summary quoted a "minimum age 65" eligibility line NOT independently confirmed
  on rosss.ca itself — recorded as an unresolved contradiction in the candidate writeup.
- WebSearch "West Carleton Cumberland volunteer driver medical rides Ontario" — surfaced West
  Carleton CSS (a WOCRC sub-brand), Ottawa West Community Support, Good Companions (with an
  explicit "adults with physical disabilities" eligibility line in the AI summary), and
  Urban Rural Rides (not checked for Ottawa relevance — name suggests possibly a different
  province/region; not pursued).
- `curl --compressed r.jina.ai` batch fetch of 5 pages: wocrc.ca/program/transportation/
  (21,727 b, rich fee table + eligibility), rosss.ca/services/transportation/ (7,827 b — this
  URL did NOT resolve to a dedicated transportation page; landed on general home-page-style
  content instead), owcs.ca/services/transportation-to-medical-appointments (4,692 b, not
  written up — time budget), eorc-creo.ca/en/programs-services/transportation/ (2,099 b —
  **404**, correct nav path recovered from the 404 page's own menu), thegoodcompanions.ca/
  community-support-services/transportation/ (2,748 b, not written up — time budget).
- Re-fetched the corrected EORC URL
  (`eorc-creo.ca/programs/seniors-and-adults-with-physical-disabilities-support-services/`) —
  2,687 b, confirmed the disability-explicit eligibility quote.
- grep of `data/` for WOCRC, ROSSS, EORC full and short names — all clean misses, all three
  NEW to the repo.
- Did not chase: Good Companions, Ottawa West Community Support, South East Ottawa CHC,
  Urban Rural Rides, Community Support Connections (this last one is very likely Waterloo-area,
  not Ottawa — name recognized from other-area work, not independently disproven for Ottawa).
  None of these are claimed as absences — they are simply unswept, flagged as such in the
  findings file.

### Axis 3 — Adapted sport and recreation

- WebSearch "adapted sports disability Ottawa Ontario parasport club" — surfaced OCWSA (via
  ParaSport Ontario directory), Abilities Centre Ottawa, ParaSport Ontario itself, ONPARA.
- WebSearch "therapeutic riding disability Ottawa Ontario" — surfaced TROtt directly plus
  several third-party directory mirrors (LinkedIn, Doors Open Ontario, eMentalHealth,
  CanadaHelps, Facebook, Champlain Healthline) — used the org's own site as primary.
- WebSearch "inclusive swim skate program disability Ottawa Ontario" — surfaced the City of
  Ottawa's own Inclusive Recreation pages (two URL variants — used the "specialized programs
  and services" child page, the richer one), SWAM Ottawa, Special Olympics Ottawa.
- r.jina.ai batch fetch: parasportontario.ca/clubs/ottawa-carleton-wheelchair-sports-
  association (16,372 b — third-party directory hosting, not the club's own site — flagged),
  ottawatherapeuticriding.ca (4,892 b), swamottawa.ca (1,610 b, retried once after an initial
  shell-variable naming glitch produced an empty file), ottawa.ca's inclusive-recreation
  specialized-programs page (9,413 b, rich needs-by-age grid), ottawa.specialolympicsontario.ca
  (6,919 b, live Fall/Winter 2026-27 registration deadline).
- `abilitiescentreottawa.org/programs-and-services/` — **BLOCKED**, r.jina.ai returned a
  CAPTCHA/bot-check interstitial ("This page maybe requiring CAPTCHA"). Not retried via direct
  curl or Chrome MCP under the time budget — flagged as blocked, not absent.
- grep of `data/` for TROtt, SWAM Ottawa, Special Olympics Ottawa/Greater Ottawa, Wheelchair
  Basketball/OCWSA, Abilities Centre Ottawa, Inclusive Recreation Ottawa — all clean misses
  except confirming the PATTERN exists elsewhere (S.W.A.M. Hamilton IS carried at
  `prog_swam_hamilton`; Special Olympics has a province-wide row `loc_special_olympics_on` plus
  several other-area chapter rows) — all five Ottawa-specific finds are genuinely new.
- Did NOT exhaustively enumerate ParaSport Ontario's full Ottawa club list
  (`parasportontario.ca/clubs/alphaindex/o` or a filtered search) — time-budget cut, flagged as
  an incomplete enumeration in the findings file.

### Axis 4 — Hospice-palliative under 65

- WebSearch "Roger Neilson House Ottawa paediatric hospice Ontario" — ten-plus links, mostly
  third-party directory mirrors (Caredove, ICPCN, Benevity, CHPCA, Little Wings, Global News);
  used the org's own `/about/` page as primary source.
- WebSearch "hospice palliative care young adults life-limiting illness Ottawa Ontario" —
  surfaced Hospice Care Ottawa (own site + CHPCA mirrors for two of its named sites), Bruyère
  Health, Champlain Hospice Palliative Care Program, The Ottawa Hospital, and (unexpectedly)
  Ottawa Neuromuscular Centre's palliative-care page.
- r.jina.ai fetch batch: rogerneilsonchildrenshospice.ca/about/ (5,287 b),
  hospicecareottawa.ca/services/residential-hospice-care/ (4,140 b — carried an HTTP
  `Published Time` header dated the SAME DAY as this sweep, 2026-08-21, an unusually strong
  currency signal), ottawaneuromuscularcentre.com/copy-of-adaptive-living (11,266 b — turned
  out to be a link-out page to private commercial home-care companies, not a direct service;
  not written up), bruyere.org/en/palliative_admission (5,817 b — fetched but not deeply used;
  general hospital-affiliated palliative program, not a distinct under-65-specific body).
- grep of `data/` for Roger Neilson, Hospice Care Ottawa, May Court Hospice, Ruddy-Shenkman,
  Maison de l'Est — all clean misses, all NEW.
- Applied the illness-vs-disability scope test explicitly to both finds: Roger Neilson is
  paediatric by its own mission language (in scope, no seniors question); Hospice Care Ottawa
  was checked specifically for an age gate and NONE was found in its own admission language —
  recorded as the axis's positive "genuinely all-ages, not seniors-only" case.
- Excluded as out-of-scope: three private commercial home-care companies (Ottawa Homecare,
  Qualicare Ottawa, Assurance Homecare) surfaced via the Ottawa Neuromuscular Centre link-out
  page — private businesses, per the brief's scope rule.

## Verified absences

None asserted for axes 1-4 — all four produced genuine candidates clearing (or nearly
clearing) the evidence bar. See axes 5 and 6 below (sub-agent work) for this sweep's
stigmatised-class absence/near-absence findings, which DO include a verified-absence-adjacent
finding (Planned Parenthood Ottawa's lapsed Disability and Sexuality Program) and one full
verified absence (no Ottawa "Blue Envelope"-style police communication-card program).

## Tool-call count / budget

**Parent agent (Sonnet 5, this file's primary author, axes 1-4):** approximately 95-100 tool
calls — roughly 12 WebSearch, 3 WebFetch, ~75 Bash calls (mostly `curl --compressed
https://r.jina.ai/...` fetches plus grep/pypdf extraction), 2 Agent spawns, several
Read/Edit/Write for this file pair. **I did NOT run out of WebSearch** — the ~200-call
per-agent-tree ceiling is shared with the two sub-agents (axis 5 ~12 WebSearch, axis 6 ~40-47
WebSearch/WebFetch combined), and the tree's combined WebSearch usage is comfortably under the
cap. Direct URL probing, `r.jina.ai`, and PDF extraction (pypdf) carried most of axis 1's
depth, exactly as the brief recommends leading with.

**Sub-agents (declared, one level deep, neither permitted further sub-agents):**
- Axis 5 (sexuality/relationships): ~38-40 tool calls, Sonnet, did not run out of search.
- Axis 6 (justice involvement): ~52 tool calls, Sonnet, did not run out of search.

**Combined tree total: roughly 185-195 tool calls**, of which combined WebSearch calls across
all three agents is well under the ~200-per-tree ceiling (parent ~12 + axis5 ~12 + axis6 ~40-47
≈ 65-70 WebSearch calls total). **No agent in this tree ran out of search.**

**Approximate wall-clock:** parent agent ran roughly 45-55 minutes of active tool use across
the full six-axis sweep (axes 1-4 sequential, axes 5-6 concurrent in the background); the two
sub-agents ran concurrently with axes 2-4, adding no serial wall-clock time.

## Cross-file consistency note

Axis 1 surfaced one large agency (OCAPDD) that axis 6's sub-agent independently ALSO surfaced
and flagged as an unresolved lead (its own site not directly navigated for a justice program).
This is not a contradiction — axis 1 found OCAPDD via the CECCE SEAC guide (as a developmental-
services agency generally), axis 6 was checking specifically for a justice-program page on the
same org. Both entries point the same verifier to the same follow-up: read ocapdd.on.ca's own
site fully before this area ships, since it is referenced from two independent axes in this
file and neither fully completed the org's own site.
