# W1 Ottawa batch 1 — EDITs deferred to carried rows, and rows not authored

Authored from `notes/w1_pool/authoring/ottawa_batch1_INPUT.csv` (64 verified rows) into
`ottawa_batch1_programs.csv` (27 rows) and `ottawa_batch1_local_resources.csv` (33 rows).
Everything below is a pool row that did **not** become a new row of its own.

---

## A. EDITs to a carried row — `data/geography_crosswalk.csv`, the `Ottawa` row

All three are corrections/completions to the single carried Ottawa crosswalk row. None is a new
entity. Apply to `notes` (and check the `school_boards` column) — the column values themselves
are already correct.

### A1 — O024 · French school boards: the acronyms are right, the DOMAINS are the trap

`school_boards` already reads `OCDSB|OCSB|CEPEO|CECCE`, so the substantive correction (Ottawa's
French pair is **CEPEO** and **CECCE**, *not* CS Viamonde / CSC MonAvenir) is already applied and
is **CONFIRMED both sides**. The City's school-board-zones page names Ottawa's four boards as
"Ottawa Catholic School Board · Ottawa-Carleton District School Board · Conseil des écoles
catholiques du Centre-Est · Conseil des écoles publiques de l'Est de l'Ontario"; neither Viamonde
nor MonAvenir appears anywhere on it.

**What is still missing is the field that matters most, and it is the parked-domain trap:**

- CEPEO → `cepeo.on.ca`
- **CECCE → `ecolecatholique.ca`, NOT `cecce.on.ca`.** Anyone resolving "CECCE" to a domain by
  pattern-matching off the acronym gets the wrong host.
- OCSB → `ocsb.ca` · OCDSB → `ocdsb.ca`

**ADD those four domains to the crosswalk row's `notes`.**

**AND DELETE one claim:** the finder wrote that both French boards are "HEADQUARTERED in Ottawa".
That is **not** on the source page — the page establishes only that they hold trustee elections
conducted by the City. Downgrade or source it elsewhere; do not carry it.

Source: `https://ottawa.ca/en/city-hall/elections/ward-maps-and-school-board-zones/school-board-zones`
(read 2026-08-21, re-read in verification 2026-08-22). Boards are resolved by trustee zone against
the 24-ward map.

> ⚠ **This correction generalises.** Any rule, prompt line or later onboarding that defaults the
> French pair to Viamonde/MonAvenir is wrong for Ottawa **and for every eastern-Ontario area added
> after it**.

### A2 — O194 · The FLSA instrument for Ottawa, with two date corrections

**ADD to the Ottawa crosswalk row's `notes`:**

> Ottawa's French-language-services **area** designation is **O. Reg. 272/25 ("Designation of
> Areas"), Table to s.1, item 2 — "City of Ottawa — All"**, i.e. the entire city. Operative
> provision, verbatim: *"1. The areas listed in the following Table are designated for the
> purposes of clause 5 (1) (b) of the Act."* In force since **28 November 2025**; the current
> consolidation runs from **1 January 2026** and is current to the e-Laws currency date of
> **19 August 2026**, with no amendments. **Scheduled changes take effect 1 January 2029 and do
> NOT affect Ottawa** — the 2029 revocations hit items 1, 8, 9, 12, 15, 24 (substituted) and
> 11, 17 (revoked); Ottawa is item 2 and is in neither list.

Two corrections to the finder, both load-bearing for a freshness pass:

1. **Currency date was off by one day** — the page reads *(August 19, 2026)*, not August 18.
2. **The coming-into-force date was wrong.** The finder said "filed 2025, came into force
   2026-01-01". The page's own version list shows a prior consolidation
   *"November 28, 2025 – December 31, 2025"*. **The instrument has been in force since
   2025-11-28**; 2026-01-01 is when the *current consolidation* begins.

Ottawa's "All" is the unusual, unqualified case — for contrast the same Table gives Hamilton
*"All of the City of Hamilton as it exists on December 31, 2000"* and Niagara only
*"Cities of: Port Colborne and Welland"*.

**Tooling note that belongs with it** (confirmed from both sides this pass): `get_page_text` on
e-Laws returns only the status word "Current"; use `read_page filter:all`. Plain `curl` is worse
than unhelpful — it returns a clean 200 with a body containing no regulation at all.

> ⚠ Per the Ottawa addendum, the **area** designation above is settled, but **agency** designation
> under O. Reg. 398/93 remains **per-programme**, and this batch measured three different scopes
> in one regulation: CHEO item 63.1 (broad — all MoH *and* MCCSS programmes), WOCRC item 213
> (narrow — Program Against Woman Abuse + Carleton-Ontario Early Years Centre only, so **not**
> its transportation arm), Andrew Fleck item 7 (scoped to a ministry that is not plainly the
> funder of the programme our row describes). Those are carried on the individual rows.

### A3 — O026 · Ottawa has no home-care split, and the router's 404 is uninformative

`oh_athome_region` already reads `Champlain` and is **CONFIRMED correct for the whole city,
urban and rural**. **ADD to `notes` so a later verifier does not re-spend on it:**

> Re-probed 2026-08-22: rural `K0A 1L0` and urban `K1S 5B6` both return `Champlain` from the
> Ontario Health atHome FindMyRegion endpoint. **Ottawa has no Waterloo-style home-care split —
> an Ottawa row MAY assert a home-care region**, unlike a Wellesley/Wilmot row.

**And the tooling correction, which is stronger than the finder stated and belongs in the shared
brief rather than only here:** `?postalCode=K1S` (bare FSA) → HTTP/2 **404, content-length 0**;
`?postalCode=K1S5B6` → **200**, body `"Champlain"`; `?postalCode=K1S%205B6` → **200** (the space
is tolerated, so the rule is "6 characters, space optional"); `?postalCode=Z9Z9Z9` — syntactically
valid but not a real code → **404, content-length 0, identical response shape**.

> The endpoint returns the *same* zero-body 404 for malformed input and for well-formed-but-unknown
> input. **A 404 from it carries no information at all about coverage.** The finder's phrasing
> ("a 404 means bad/unknown postal code, NOT no region") is right as far as it goes; the shippable
> rule is: **a 404 from this endpoint is uninformative — re-probe with a full 6-character code
> before drawing any conclusion, and never record an absence from it.** Any area's Phase A that
> read *any* 404 here as "no region" is wrong, not only the bare-FSA ones.
> The **Waterloo** addendum is unaffected: it was measured with full 6-character codes
> (N3A 1G1 vs N3A 4G4), i.e. valid input.

---

## B. Rows folded into a row this batch authored (no separate row, nothing lost)

| Pool row | Folded into | Why |
|---|---|---|
| **O022** — Passport two-hop routing (DSOER → March of Dimes) | `loc_modc_passport_eastern` | An `interaction`-kind row; `program_interactions.csv` is not an output of this batch. The two-hop route, the "Passport agencies will contact people who are eligible" rule, and the **third hop the finder omitted** (DSOER holds the registry, MoDC holds the allocation — two different answers to "where am I on the list") are all carried in the resource row's summary and notes. |
| **O058** — OC Transpo Customer Service Centre closure banner | `prog_ottawa_a_card` (and reflected in `prog_ottawa_priority_seating_card`) | A correction to a stale Phase A claim, not an entity. Resolved **in favour of open** on a fourth read: Rideau CSC, **Level 3 of the Rideau Centre**, Mon–Sat 9:30–21:00, Sun 11:00–18:00, no closure notice. The finder's own framing was also wrong — the carried claim said "Centres", plural; **only one is published**. Two non-counter in-person channels added (ticket-machine video chat 06:00–24:00 daily; yellow phone box with a blue button at all O-Train and major stations). |
| **O149** — third Champlain intake number | `loc_oh_athome_champlain` | A phone-ledger correction. All three numbers survive with corrected roles; **310-2222 is a province-wide legacy auto-router, not a Champlain door**, and is no longer published first-party. **→ phone ledger: the Glebe Centre's live page publishes `613-741-5525` for the Ontario Health atHome referral it is instructing you to make; the correct number is `613-745-5525`.** |
| **O185** — Edgewood Care Centre closing 2026-09-30 | `prog_ottawa_residential_services_homes` | The finder's own note: "It was never carried, so this is *do not add it as live*." Carried as tense-safe context on the programme it sits inside, with the population corrected (**"significant mental health or cognitive issues"** — "physical" is in no source) and the **stale-live `edgewoodcare.ca`** warning. |
| **O192** — CHEO Integrated Treatment Centre, 2028 | `loc_cheo` | A facility fact about a body this batch authors. Size corrected to **220,000 sq ft** (current ITC page) from the finder's 200,000 (groundbreaking-day estimate); "expected to be **completed** in 2028", not open. |
| **O247** — SEOCHC Community Support Services bundle | `loc_seochc` (merged with **O016**) | O016 and O247 describe **one body**. One resource row; the Snow Go programme content from O016 became `prog_ottawa_snow_go` + `prog_ottawa_snow_go_assist`. |
| **O360** — Veteran Family Program | `loc_mfs_ncr` | VFP is a **national federal** programme and we carry no federal VFP row to attach a local-delivery fact to; authoring it as `local_on` would put a false value in `jurisdiction`, and a `federal` row with a populated `serves_municipalities` is off-spec for the sharding layer. Folded in full — including the correction that **there is no non-medical-release route into VFP**, the 24/7 bilingual Family Information Line (1-800-866-4546), and the five components the finder did not list. |
| **O016** — SEOCHC Snow Go row | `loc_seochc` + `prog_ottawa_snow_go` + `prog_ottawa_snow_go_assist` | The finder's catchment was **correct to the word** (recorded as such). Its real content was the Snow Go programme layer, which the verifier split: **two programmes, only one means-tested.** |

---

## C. Not authored

### C1 — O226 · Huntington Society of Canada, Ottawa & Area Chapter — **NOT SHIPPED**

Verdict was SHIP-WITH-CORRECTION, but what survives verification is a **method ruling, not Layer 1
data**, and the entity itself fails the six-test bar.

**The principle is confirmed and is the most transferable thing in the batch:**

> *"An out-of-scope ruling built on a null search is a lead wearing a verdict's clothes."*

Pass 1 ruled this out as "a Waterloo-headquartered national body with no independently confirmed
local Ottawa office" while its own `urls`, `contact` and `currency_evidence` fields all read
**"not stated"** — i.e. nothing was loaded. The chapter *is* published on the Society's own site.

**→ ACTION FOR THE ORCHESTRATOR: re-check every OUT-OF-SCOPE row in the register whose stated
reason is "no confirmed local delivery" and whose `urls` field is empty.** (Same class flagged
independently at `loc_cnib_ottawa_hub`, where two guessed-path 404s were read as "Ottawa has no
contact page" and the address was on the event record all along.)

**But the correction over-claims its own evidence and that half does not survive.** It says the
chapter is published "with a **named president** and a **local phone number**". Reading the full
chapters page: **neither exists.** Every chapter in the list carries the same two affordances —
a **Volunteer Email** and a Facebook link. **The published address is a "Volunteer Email", not an
intake address**; sending a family in crisis to a volunteer-recruitment mailbox is the
wrong-door defect in a different costume.

**Why not shipped:** no verifiable intake contact (six-test #5), no documented catchment
("Ottawa & Area", undefined by the Society, six-test #3), no evidence of current local operation
(six-test #6). **Next check that would let it ship:** the Society's **Resource Centre /
social-worker** model, which is a different national structure and is where the actual client
service lives — do not conflate it with the chapter.

### C2 — `dso_region` body still unrepresented for Ottawa

Three of the four service-system roles are now tagged in this batch — `cmsm`
(`loc_ottawa_community_social_services`), `oh_athome_region` (`loc_oh_athome_champlain`),
`ctc_name` (`loc_cheo`). **`dso_region` (Eastern Region / DSOER) has no body row**, because DSOER
was not among the 64 rows in this batch. Ottawa will trip the X3 cross-surface asymmetry warning
until batch 2 lands it. DSOER is named as the mandatory front door on four rows in this batch
(`loc_modc_passport_eastern`, `loc_tce_ottawa`, `loc_tamir`, `loc_aiso`) with phone
`1-855-376-3737` — carried as text, not as a row.

### C3 — Leads recorded, deliberately not shipped

- **Mothercraft Ottawa EarlyON** as a second CHEO-embedded playgroup site — rested on a Macaroni
  Kid listing that 403'd and was not re-tested. `prog_ottawa_cheo_play_and_learn` ships the
  **WOCRC instance only**.
- **The five Francophone Active Living Centres in Ottawa** — a named, bounded francophone provider
  set the pool has never enumerated, found on Centre de services Guigues' own page via the
  *PORTAIL VIE ACTIVE 50+ FRANCO OTTAWA*. Guigues is one of the five.
- **ReportON** (1-800-575-2222, TTY 1-844-309-1025) — the provincial reporting line for adults
  with developmental disabilities experiencing abuse or neglect, answered by CNEO and routed
  straight to MCCSS. Dead-centre in this project's population and **found first-party, not through
  a 211 search**. Carried inside `loc_cneo`; escalated as a candidate in its own right.
- **The remaining six of the nine Snow Go agencies** — three of the nine were checked and produced
  **three different service models** (EORC full bundle · Glebe Centre referral-directory · Olde
  Forge catchment-unrestricted-except-snow-and-transport). **Do not ship the other six on the
  generalisation.**
- **ACSD and EHSS** — surfaced on the City's own ODSP page alongside programmes this batch ships;
  both in-population and neither checked against the pool.
- **The Social Assistance Office Finder URL** — quoted by the verifier, but its exact `ontario.ca`
  path was not captured and `ontario.ca/page/find-social-assistance-office` **404s on re-check
  (2026-08-28)**. `loc_odsp_ottawa` stores the City's ODSP page and ontario.ca's ODSP landing page
  instead; the router is the correct answer for that row and its URL must be found.

---

## D. Phone-ledger items raised by this batch

1. **Para Transpo application fax** — two first-party OC Transpo pages publish different numbers.
   Ship **613-721-2151** (the Registration & eligibility page, i.e. the how-to-apply page);
   **613-218-8417 is phone and TTY only.** A family faxing a signed application to a voice line
   loses it silently.
2. **Ontario Health atHome referral on the Glebe Centre's own live page** — published as
   `613-741-5525`; **correct number `613-745-5525`.** A transposed digit on a first-party page,
   for the exact referral the page instructs you to make. No link check, status check or freshness
   pass catches this; it fails only against reading the number.
3. **ODSP Ottawa** — call **613-787-3951** (the City's published number) and confirm (a) the
   street address `351 Preston St, 2nd Floor, K1S 2T7`, which rests on **one 211 record** and no
   governmental source, (b) whether `613-234-1188` is a live ODSP line at all (it is the MCCSS East
   region switchboard), (c) counter hours.
4. **City of Ottawa Inclusive Recreation** — the four district extensions (East x29300, Central
   x29292, South x28482, West x41226) and `RCFSAccessibilityServices@ottawa.ca` appear **nowhere**
   in the cited page's text. Row graded `medium` for it; re-source before quoting to a family.

---

## E. Cross-batch duplicate ids with Ottawa batch 2 — **dedupe, do NOT rename**

Scanned all sibling staging files. Batch 1 collides with **`ottawa_batch2_*`** on three ids and
with nothing else in the wave:

| id | table |
|---|---|
| `loc_oh_athome_champlain` | local_resources |
| `prog_ottawa_snow_go` | programs |
| `prog_ottawa_snow_go_assist` | programs |

**These are the SAME entity authored twice inside one area, not two entities sharing an id.** The
two versions agree on every structured field checked — the Snow Go / Snow Go Assist split, both
`is_means_tested` values, the $250 urban / $450 rural seasonal caps, and `613-745-5525`. So the
resolver must **merge to one row per id, not mint a suffixed second id**; a renamed duplicate would
ship the same programme twice.

**Suggested merge:** take **batch 1's `notes`** as the base (longer, and it carries the
phone-ledger and routing corrections — the 310-2222 legacy-router finding, the Glebe Centre's
transposed `613-741-5525`, the nine named Snow Go agency contacts and the city-wide francophone
override), then union in batch 2's additions — its Ontario Health atHome service list, and its
"screened, insured contractors, you hire and pay them yourself" wording on Snow Go. Either
`plain_language_summary` reads correctly; batch 2's Snow Go Assist summary states the $250/$450
split more crisply.
