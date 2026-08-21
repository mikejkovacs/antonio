# Ottawa — candidate register, read-out

`ottawa_pool.csv` · **396 rows, `O001`–`O396`, ids FROZEN** · consolidated 2026-08-21 from
**554 raw extracted records** across the ten finder modalities, their sub-agent files, and
`00_phase_a.md`.

This is a read-out of the register, not a second opinion on it. Nothing here was researched;
where a finder's evidence is thin, that is what `confidence` and `rationale` say.

## What was consolidated, and the freeze

**The tree was frozen twice, and the second freeze changed a headline answer.** The Ottawa
finders were still writing when consolidation began — `05_news.md` grew 5 KB → 43 KB and
`07_browser.md` 263 B → 38 KB during the first extraction pass. The tree was snapshotted once it
had been quiet for 150 seconds. But `10_axes_c` then resumed and finished after that snapshot,
so the register was **re-frozen at 13:14:26** and the four affected files re-extracted. An md5
manifest of the second freeze is held with the working files and matched the repo tree exactly
at consolidation. Files consolidated, at their frozen sizes:

| file | bytes | file | bytes |
|---|---|---|---|
| `00_phase_a.md` | 37,348 | `08_axes_a.md` / `_hunt` | 70,304 / 16,531 |
| `01_municipal.md` / `_hunt` | 73,635 / 22,355 | `09_axes_b.md` / `_hunt` | 69,964 / 19,308 |
| `02_211index.md` / `_hunt` | 63,994 / 25,790 | `09_axes_b_axis5_sexuality` (+`_hunt`) | 13,904 / 13,650 |
| `03_cmsm.md` / `_hunt` | 59,178 / 22,469 | `09_axes_b_axis6_justice` (+`_hunt`) | 27,777 / 13,560 |
| `04_provlocal.md` / `_hunt` | 47,419 / 23,614 | `10_axes_c.md` / `_hunt` | 37,985 / 18,116 |
| `05_news.md` / `_hunt` | 43,409 / 18,878 | `_subagent_az_sweep.md` | 48,935 |
| `06_snowball.md` / `_hunt` | 73,414 / 13,495 | `_subagent_children_ltc` (+`_hunt`) | 35,347 / 15,610 |
| `07_browser.md` / `_hunt` | 37,836 / 16,512 | `_subagent_housing` (+`_hunt`) | 26,053 / 12,852 |
| `_subagent_french_tree.md` | 13,169 | `_subagent_axis5_military` (+`_hunt`) | 27,508 / 9,641 |
| | | `_subagent_axis6_institutions` (+`_hunt`) | 59,512 / 21,522 |

**Two sub-agent files were never folded into any parent file** and would have been lost had the
register read the parent files rather than the directory: `_subagent_axis5_military.md` (Ottawa's
MFRC and the veterans' cluster) and `_subagent_axis6_institutions.md` (18 records, 59 KB). Both
belong to `10_axes_c`, whose own Axis 6 section is still a stub. That is the "delegated work
outlives the agent" rule paying for itself twice in one area.

`cand_id`s are append-only and locked to a merge-key map. Cite by id from here on.

## Counts

**By `kind`** — 396 rows

| kind | n | share |
|---|---:|---:|
| resource | 158 | 40% |
| lead | 96 | 24% |
| program | 64 | 16% |
| absence | 46 | 12% |
| correction | 29 | 7% |
| interaction | 3 | 1% |

**By `proposed_disposition`** — a proposal, never a shipping decision

| disposition | n | share |
|---|---:|---:|
| LEAD | 103 | 26% |
| VERIFY-FIRST | 87 | 22% |
| SHIP | 86 | 22% |
| OUT-OF-SCOPE | 72 | 18% |
| ABSENCE | 40 | 10% |
| EDIT | 5 | 1% |
| PHONE | 3 | 1% |

At the measured 32–64% verification attrition, **the 86-row SHIP pile should be budgeted to lose
28–55 rows**, not "a few."

**By `confidence`** — the finders' own words, not re-scored

| confidence | n |
|---|---:|
| high | 188 |
| low | 68 |
| medium | 67 |
| not stated | 45 |
| low-medium | 21 |
| medium-high | 6 |
| medium-low | 1 |

The 45 "not stated" are overwhelmingly list-derived rejections and out-of-scope notes, where the
finder gave a reason but never scored a confidence. That is correct behaviour, not a defect.

**Read by kind and disposition, never as one number** (the no-eligibility-prose rule): of the 46
`absence` rows, none has eligibility prose by definition; of the 72 `OUT-OF-SCOPE` rows, most are
named bodies a finder checked and rejected on the record so they are not re-found and
re-litigated. Neither block is missing evidence.

## The convergence signal

**282 of 396 candidates (71%) were found by exactly ONE modality.** Only 114 were found by two or
more, and only 14 by four or more. A find at one modality is a near-singular event here, and the
tail is where the misses live.

**Found by four or five modalities** — the hard core:

| n | id | candidate |
|---:|---|---|
| 5 | O033 | Essential Health and Social Supports (EHSS) |
| 5 | O048 | MedicAlert Connect Protect — Ottawa Police Service |
| 5 | O109 | Clinique juridique francophone d'Ottawa (CSC Vanier) |
| 5 | O169 | Ottawa-Carleton Association for Persons with Developmental Disabilities (OCAPDD) |
| 4 | O002 | DSO Eastern Region (DSOER) / Service Coordination Support |
| 4 | O018 | Eastern Ottawa Resource Centre (EORC) |
| 4 | O019 | Western Ottawa Community Resource Centre (WOCRC) |
| 4 | O034 | Water utility deferral program |
| 4 | O043 | Ontario Renovates — Homeowner stream |
| 4 | O044 | Social Housing Registry of Ottawa (RGI) |
| 4 | O046 | Children's Inclusion Support Services (CISS) |
| 4 | O056 | Ottawa Child Care Fee Subsidy — local delivery |
| 4 | O118 | Down Syndrome Association — National Capital Region |
| 4 | O137 | Red Maple Supportive Residence / Justice Transition Home |

**Found by three modalities** (19): O001 March of Dimes Eastern Passport · O008 Para Transpo ·
O011 Snow Go / Snow Go Assist · O013 The Glebe Centre · O027 the OC Transpo banner settlement ·
O047 City Employment & Social Services · O071 Spark Lifecare · O086 LiveWorkPlay · O108 Community
Legal Services Ottawa · O110 Reach Legal Services / ABLE2 · O111 the ARCH no-Ottawa-branch
absence · O119 LDAO-C · O120 AFPED+ · O121 RESO · O123 Coalition des familles francophones ·
O139 First Words · O140 ICDP · O144 Residential Services Homes · O171 L'Arche Ottawa.

**Where the singletons came from** — the tail is not evenly distributed:

| modality | singletons | | modality | singletons |
|---|---:|---|---|---:|
| 06_snowball | 43 | | 05_news | 10 |
| 08_axes_a | 41 | | 01_municipal | 9 |
| 02_211index | 39 | | 03_cmsm | 6 |
| 04_provlocal | 26 | | 01_municipal_hunt | 5 |
| 09_axes_b | 26 | | 03_cmsm_hunt | 5 |
| `_subagent_axis6_institutions` | 18 | | 08_axes_a_hunt | 5 |
| 10_axes_c | 11 | | the rest | ≤4 each |
| 00_phase_a | 10 | | | |

**34 of the 86 SHIP proposals (40%) rest on a single modality** — the rows where a verification
failure has no second witness. Among them: both hospices (O324 Roger Neilson House, O325 Hospice
Care Ottawa), Meals on Wheels Ottawa (O299), Odawa's Life Long Care programme (O260), SSAH's
Eastern regional office (O154), the CHEO Access Team (O172), the Aphasia Centre (O085), Special
Olympics Greater Ottawa (O322), Spinal Cord Injury Ontario Champlain (O210), the CGDB Autism
Service Dog pilot (O370), and all four institution-surface finds (O374, O377, O381, O383). Every
OC Transpo product except the three fare passes is also a singleton.

## Category-axis coverage (the ZERO-coverage check)

Checked against `notes/w1_pool/00_category_axes.md`, all eighteen axes, by grep across every
Ottawa finder file in the frozen snapshot.

**No axis has zero coverage. All eighteen were swept.** Toronto passed its critic bar with four
axes never swept by any finder file; Ottawa has none.

**That answer changed during consolidation, and the change is the point.** At the first freeze,
`10_axes_c.md` was a stub — all six axis sections read "(being written)" — and four axes were
blank: emergency-services registries and DTC/RDSP had only accidental coverage from unrelated
finders, and **food security and service dogs had nothing at all**; the string "dog" appeared
nowhere in the entire tree except that file's own unwritten heading. The finder then finished,
10_axes_c grew 1.3 KB → 38 KB, and those axes now carry real work. A consolidation that had not
re-checked its own snapshot would have handed the critic two blind axes that do not exist.

What the four late-written axes produced:

- **Emergency-services registries** (O048, O392, O393). Connect Protect re-verified first-hand
  from a corrected URL after OPS relaunched its site and the old `.aspx` path 404'd — a live
  instance of the rule that a 404 after a relaunch means the URL moved, not that the programme
  ended. It settles the cost question earlier finders left open: **$129.99/yr plus a $75 one-time
  activation fee**, quoted first-party, which makes Ottawa's registry **paid, unlike the Toronto,
  Peel, York, Barrie and Mississauga registries we already carry**. A caregiver routed on the
  strength of another area's row would be misled about cost. Plus one checked-and-excluded find
  (O392, OPS "Operation Access" — real, but eligibility runs through the landlord and there is no
  disability hook) and a **verified absence** (O393): no fire or 911 vulnerable-persons registry
  beyond Connect Protect, over Ottawa Fire Services' full page tree. The absence is correctly
  framed — Ottawa Fire's "Wake Up!" alarm service is universal, so this is "no programme keyed to
  disability", not "no help available" — and corroborated by contrast, since Hamilton Fire runs
  the targeted version Ottawa lacks.
- **DTC / RDSP help** (O394). Swept, and the result is a **verified absence** over an enumerated
  seven-body provider set — legal clinic, two financial-empowerment orgs, the City's umbrella
  page, the DSO/Passport chain, the largest local DD agency, and a private accountancy firm
  included deliberately as a negative control — with own-site reads on six of seven. The grain is
  stated precisely: an agency that *helps complete* a DTC application, as distinct from one that
  *mentions the programme exists*. The only thing that does exist is the GAIN Programme (O197),
  tripped over by `07_browser` on an unrelated thread, national rather than Ottawa-specific, and
  whose Ottawa-vs-national tagging the finder explicitly declined to decide.
- **Food security with a disability hook** (O367, O368, O369, O396). The headline find is exactly
  the quietly-ended pattern the brief points finders at: the Ottawa Food Bank's centralized Home
  Delivery Program **ended 2026-01-23** and delivery moved to its ~90-agency network, while older
  press releases still describe it as running. Plus Feed The City (O368 — volunteer last-mile
  delivery, explicitly *not* a direct-intake door) and the Canadian Red Cross Mobile Food Bank
  (O369), which has a strong first-party disability hook province-wide but whose **Ottawa
  availability could not be confirmed** — the finder fought the locator widget, the branch page
  and the branch API across two sessions and filed a lead (O396) rather than force it.
- **Service-dog organisations** (O370, O371). One is a genuine local-vs-national catch: Canadian
  Guide Dogs for the Blind is headquartered in **Manotick — inside the City of Ottawa, and one of
  Phase A's own `everyday_names`** — and while its guide-dog programme is national, its **Autism
  Service Dog Program is a pilot restricted to the greater Ottawa area**, quoted from its own
  page. Plus Ability Dogs Canada (O371, Carleton Place, serving Ottawa directly), flagged on
  currency: a 2021 footer copyright against otherwise-current content.

**One structural caveat the critic should still weigh.** `10_axes_c.md`'s **Axis 6 (institutions
as provider surfaces) section is STILL a stub** — it reads in full "(being written — sub-agent B,
plus cross-references above)". The axis is covered anyway, because sub-agent B's own file was
written to disk and carries 18 records. Recorded as **O395** so the gap in the parent file stays
visible.

**Per-axis row counts in the register** (from the `axis` field the axis finders carried):

| axis | rows | | axis | rows |
|---|---:|---|---|---:|
| SEAC rosters | 18 | | volunteer transport | 9 |
| justice involvement | 18 | | adapted sport and recreation | 8 |
| institutions as provider surfaces | 18 | | fee-for-service agency layer | 8 |
| military-family / MFRC | 17 | | EarlyON specialized streams | 5 |
| Indigenous-specific services | 16 | | home-delivered meals | 5 |
| francophone / FLSA | 12 | | food security | 4 |
| condition associations | 10 | | emergency-services registries | 3 |
| hospice-palliative under 65 | 9 | | sexuality and relationships | 3 |
| | | | service-dog organisations | 2 |
| | | | DTC / RDSP help | 1 |

**The thinnest swept axis is sexuality and relationships, at three rows** — one workshop (O333)
and two absences. That is a stigmatised class where the indexes are known to under-recall and
where an index null is the expected result, so three rows is a number to look at rather than be
reassured by. Its sub-agent stopped its own-site leg at the six highest-plausibility providers by
design, leaving four of ten enumerated providers at search-snippet depth — and said so.

## Finders who ran out of WebSearch

Only one, and it said so.

- **`02_211index` — RAN OUT, at the full 200/200 ceiling.** Zero sub-agents, so one agent consumed
  the whole budget; no fan-out inflated it. Its own account: the cap hit "partway through
  verifying the last few association-node candidates." Three named casualties — **Coalition des
  familles francophones** (worked around via browser, succeeded), **Horizons Behaviour
  Consulting** (worked around via a guessed-domain curl, succeeded), and **Down Syndrome
  Association National Capital Region**, which "could not independently re-verify beyond the
  original index listing, left at medium/lower confidence." It states that "roughly the second
  half of the write-up phase relies on WHATEVER a WebSearch call had already surfaced before the
  cap hit," and that a fresh budget "would very likely raise several 'medium' entries to 'high'
  and resolve the STRIDE address-conflict flag." **This modality contributed 39 single-modality
  candidates — the third-largest singleton block in the register — and roughly half its write-up
  is budget-truncated. Treat its tail as unconverged.**

Everyone else reported *not* running out, with figures: `01_municipal` ~21 of 200 across a
three-agent tree · `03_cmsm` 6 (plus 6 and 6 for its two sub-agents) · `04_provlocal` ~27 across
the tree · `05_news` ~38 across the tree · `06_snowball` well under · `07_browser` **zero
WebSearch calls** (sitemap enumeration, curl and browser carried the whole sweep) · `08_axes_a`
under half the ceiling · `09_axes_b` ~65–70 across three agents · `10_axes_c` ~14 plus 3 for its
military sub-agent.

Three partial or deliberate stops, all self-reported:

- **`06_snowball`'s SEAC sub-agent "ran out of useful search specifically for the OCSB roster"** —
  one of four school boards, on the axis that has previously produced a find no directory carried.
  It did not exhaust search overall.
- **`05_news` stopped a thread deliberately, not for budget**: the Community Funding Framework
  Sustainability / Project / Community-Safety recipient lists (**O202**). It called this "a THIN
  RESULT, not a verified absence." This matters because the two funding lists it *did* obtain
  yielded three otherwise-invisible candidates — GACSN (O105), NCASA (O100) and Lotus Music
  (O187). **The three unopened Social-portfolio streams, $34M across ~140 organisations, are the
  highest-yield unfinished thread in the sweep.**
- **`10_axes_c` could not make the Red Cross branch locator return Ottawa results** after three
  routes (widget, branch page, direct API — Cloudflare-challenged), and filed a lead (O396)
  rather than keep forcing it.

An access boundary rather than a budget one: **`211ontario.ca` itself is behind a CAPTCHA**
(**O206**) and was correctly not attempted. Any claim that a body is absent from 211 must be read
against that.

## Where two finders contradict each other

**Open — a verifier or the owner must settle these; they are not research questions:**

1. **O167 · PPRC (Performance Plus Rehabilitative Care).** `04_provlocal` lists it among six named
   Employment Ontario disability-stream providers at HIGH confidence. `05_news` recommends
   EXCLUDING it as a private for-profit business under the brief's own out-of-scope rule. The
   deciding question is narrow and factual: does PPRC hold an Employment Ontario service-provider
   contract? If it does, it is a publicly-contracted delivery agent like Lifemark; if not,
   `05_news` is right.
2. **O186 · ANCHOR.** `05_news` writes it up as a HIGH-confidence candidate (mental-health and
   substance-use crisis is in scope per the brief). `07_browser`, tripping over it independently,
   flags it as "general crisis-response, not disability-gated on its face." This is a **scope
   ruling**, not a research task. Note also that ANCHOR is ward-scoped (Somerset and
   Kitchissippi), so a city-wide answer about it would be wrong for most of Ottawa.
3. **O153 · DSOER's direct Ottawa phone line.** `scsonline.ca`'s own DSOER page states there is NO
   separate local line beyond 1-855-376-3737. A champlainhealthline record for L'Arche Ottawa
   (dated 2025-09-24) instructs callers to use **613-748-5899**. Both quoted, neither asserted.
   Filed PHONE.
4. **O315 · ROSSS Transportation, age floor.** A 211 record states eligibility as "minimum age 65
   years"; ROSSS's own framing does not gate on age. `09_axes_b` calls this "an internal
   contradiction I could NOT resolve this pass" and is explicit that a verifier must phone ROSSS
   or pull the registration form — **do not assume 65+ from the listing, and do not assume no
   floor from the home page.** If the 65 floor is real, the candidate leaves scope entirely.
5. **O184 · MCCSS Eastern Regional Office postal code** — K1S 2T7 on the healthline/211 records,
   K1S 3H8 on ontario.ca's regional-offices page. Both current, both dated, same building.
6. **O105 · GACSN ages** — the org's own site says 15–30; 211Ontario says 9–25 in one place and
   13–30 in another.
7. **O018 / O314 · EORC eligibility** — EORC's own two pages "disagree on the exact eligibility
   framing" (`06_snowball`), and it needs reconciling before shipping.
8. **O388, O389 · Perley Health's Adult Day Program and Guest House / Respite House** — recorded
   as BORDERLINE on the 65+ scope rule by the finder itself. Perley is predominantly a seniors'
   and veterans' institution; whether either programme serves anyone under 65 decides whether they
   ship or drop.

**Resolved during the sweep — recorded so the resolution is not re-litigated:**

9. **O027 · the OC Transpo Customer Service Centre closure banner.** Phase A read it as a live
   restriction; `07_browser` and `05_news` independently showed the text sits inside an HTML
   comment (`<!--<div id="covid-19-closure">…-->`) and cannot render, with a Wayback capture three
   weeks earlier showing the same inert markup. **The Centres are open.** A sixth measured variant
   of the misleading-200: a 200 whose body contains dead commented-out markup that reads exactly
   like live copy once tags are stripped naively.
10. **O008 · Para Transpo payment.** Phase A described one payment track; `07_browser` found the
    ParaPay page now reading "PRESTO and O-Payment are now available on Para Transpo." Compatible
    — there are now three tracks, not one. Currency, not error.
11. **O200 · Sandy Hill CHC.** `06_snowball` recorded a JS-shell 200 of 2,154 bytes; `07_browser`
    showed `sandyhillchc.ca` does not resolve at all and the live site is `sandyhillchc.on.ca`.
    The domain question is settled; **the disability-programme question underneath it is not** —
    the sub-page was never opened, so it stays a LEAD, not a cleared negative.
12. **O198 · Ottawa's 211 brand.** `02_211index` concluded no separately-branded regional instance
    exists; `07_browser` found Community Navigation of Eastern Ontario (CNEO) answering Ottawa's
    211 line and running `211easternontario.ca`. Not a contradiction of the platform finding —
    211ontario.ca genuinely is the shared province-wide database — but it answers the question 02
    left open.
13. **O076 · Carleton/Algonquin Attendant Services** reads as a conflict (SHIP vs OUT-OF-SCOPE)
    but is not one: the institutions sub-agent marked it out of scope only because it was already
    documented elsewhere in this pool, not on the merits.

**Within a single source, flagged rather than smoothed** — worth carrying because a caregiver
would hit them: EHSS's page says its LICO threshold "changes yearly" while also stating "the 2022
threshold is used" (O033); the GAIN Programme's own FAQ gives the Canada Disability Benefit age
band as "16 to 64" in one place and "18 and 64" in another on the same page (O197).

**Bookkeeping:** in **45 merged rows** two or more extractors proposed different dispositions.
Almost all are the same body seen at different confidence, and the best-evidenced record's
disposition stands; `EDIT` was allowed to win only where a record actually names a
`loc_*`/`prog_*` row in `data/`.

## `already_carried`, and the five EDITs

Ottawa is an onboarding, so almost everything is genuinely new — `data/` holds no Ottawa rows.
Five rows are not new:

| id | candidate | already_carried |
|---|---|---|
| **O078** | **Karis Disability Services — East District Office** | **yes, but the catchment stops short — EDIT `loc_karis`** |
| **O196** | **Vision Loss Rehabilitation, retired provincial brand** | **yes, but the catchment stops short — EDIT `loc_vlro_halton_peel`** |
| O056 | Ottawa Child Care Fee Subsidy — local delivery | yes — `prog_child_care_fee_subsidy` (provincial row, already carrying per-CMSM notes for Hamilton and York; no Ottawa note yet) |
| O140 | Infant and Child Development Program (ICDP) | yes — base `prog_icdp` only, no CMSM-specific note. Depth addition |
| O245 | Easter Seals Ontario | yes — `prog_easterseals_on_equipment` |

**The two catchment-stops-short EDITs are the valuable ones and both are invisible to a "do we
carry this body?" check.** `loc_karis`'s own notes already say the East District covers "Ottawa &
Kingston" per Karis's own site, while `serves_municipalities` deliberately excludes Ottawa pending
onboarding — onboarding is now. `loc_vlro_halton_peel` carries a double defect: its catchment is
Mississauga/Brampton/Caledon, and its NAME uses the retired provincial brand ("Vision Loss
Rehabilitation Ontario") for an organisation now operating nationally as VLRC on its own domain.

O245 is dispositioned EDIT only because **the schema's enum has no "carried, no action" value** —
several extractors independently hit that gap and had to force a fit. Worth fixing before the next
area: the register should be able to say "we already have this and nothing needs doing" without it
reading as a defect.

Bodies we carry province-wide that already reach Ottawa and need no edit: `loc_arch`,
`loc_autism_ontario`, `loc_special_olympics_on`, `loc_cela` (all `geography_type=province`).

## Known limits of this consolidation

- Every `### ` block in every finder file was cross-checked, name by name, against the extracted
  records. The only unmatched headings are list containers and hunt-log bookkeeping, whose
  contents are present as individual rows.
- **One group was extracted mechanically rather than by a reading agent** — the four re-frozen
  `10_axes_c` files — because its extractor stalled without writing. The finder's labelled-bullet
  blocks were parsed verbatim from its own fixed output format, and the prose-only sections (axes
  1 and 2, written as paragraphs rather than `### ` blocks) were transcribed by hand from the
  source. Field text is the finder's, unaltered. What is thinner there than elsewhere is *list
  expansion* — if those files name bodies inside prose rather than in blocks, they may be
  under-represented. Worth a spot-check by the critic. (`03_cmsm`'s extractor also stalled, but
  recovered, and its own output was used.)
- Anyone re-deriving this register should check the md5 manifest of the second freeze first. If
  the tree has moved again, **the axis conclusions are the part most likely to have moved with
  it** — they already did once.
- `proposed_disposition` and `kind` are the consolidator's or extractor's reading of the finder's
  own language. `catchment`, `disability_hook`, `ages`, `cost`, `route`, `urls`, `contact` and
  `currency_evidence` are the finder's words.
