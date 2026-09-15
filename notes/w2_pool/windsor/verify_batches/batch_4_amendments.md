# batch_4 — AMENDMENTS from passes 2–3 and the critic, per row

**Read this before any verdict.** The batch CSV carries each row's PASS-1 values. Every block
below was written later, against that row, and quotes both sides. Where the two disagree,
the LATER block is the claim to test — and your 'what moved' line says which of the two the
source actually supports.

## W040 — Family Respite Services (FRS)
### from `register row W074 (duplicate)` — Family Respite Services (Windsor-Essex)
cand_id: W074
name: Family Respite Services (Windsor-Essex)
kind: resource
modality: JMCC rec guide ("Respite Services for Children and Youth"); ASI community page (cited as the SSAH/ACSD local administrator FIVE separate times, for both children's respite AND the sibling support group).
catchment: Windsor-Essex (county-wide, per ASI's repeated citing as the local SSAH/ACSD administrator across multiple programme entries). · ASI: "For families caring for children under the age of 18 who have intellectual, physical and mental health disabilities."
disability_hook: Explicit — intellectual, physical, mental-health disability, under 18.
ages: 0–18.
cost: SSAH/ACSD facilitation (province-funded respite dollars); also runs a sibling support group directly.
route: Phone.
urls: `familyrespite.org/` — 200 LOADED-OK; own nav confirms "About Us," "Our Vision & Mission," "Board of Directors," "Annual Report," "Family Respite Services Multiyear [plan]" — an active, structured org site.
contact: 519-972-9688 (matches across every ASI citation and the org's own page title: "Home | Family Respite Services Windsor - Essex").
currency_evidence: Live, structured nav including a current Annual Report link.
confidence: high
already_carried: `grep -i "family respite" data/` → Hamilton's Extend-A-Family and Durham's DAFRS are respite bodies for OTHER areas; none is Windsor-Essex. NEW.
proposed_disposition: DUPLICATE-OF W040
provenance: 06_snowball.md :: Family Respite Services (Windsor-Essex)

## W045 — Autism Services Inc. of Windsor and Essex County
### from `register row W067 (duplicate)` — Autism Services Incorporated (ASI) of Windsor and Essex County
cand_id: W067
name: Autism Services Incorporated (ASI) of Windsor and Essex County
kind: resource
modality: JMCC rec guide (Autism Programs section) named it; its own `/community/` page is itself the richest single snowball source in this sweep (~35 further organisations named, several harvested below).
catchment: Windsor (office); serves Windsor and Essex County. · "We serve the needs of those in our community of Windsor and Essex County with Autism Spectrum Disorder and the people who are close to them."
disability_hook: Autism Spectrum Disorder, all ages; its flagship Bruce Awad Summer Program is for "children between 6 to 17 years who have a psychiatric diagnosis of autism."
ages: Summer program 6–17; community-resources index spans birth to adult.
cost: Summer program has a sliding family fee (Monday–Friday full-day); membership and most information services free.
route: Phone/email; summer program has a seasonal application window (2026 window closed by the time of this sweep).
urls: `autismservicesinc.com/` — 200 **BUT COMPROMISED**: the domain is live and returns 200 on every path tested (`/`, `/services/`, `/community/`, `/the-autism-registry/`, `/contact/`, `/bruce-awad-summer-program/`), but every page's `schema.org` JSON-LD block is polluted with injected adult-content ("hentai"/spam) `VideoObject` entries — a WordPress SEO-spam hack. The organisation's own real content (nav, program text, contact block) is still present further down each page, verified by extracting past the injected block, but **do not publish this URL to a family without a warning; prefer the phone/address below.**
contact: 519-966-7283; 3640 Wells Street, Windsor, ON N9C 1T9; French line via the same number. Source: `/contact/` and `/community/` page bodies (content read past the spam injection).
currency_evidence: Its Community Resources page footer states "Updated: November 2024"; its news feed has 2026-08 and 2026-09-14 posts ("2026 Alishia Liolli Leadership Award recipients").
confidence: high
already_carried: `grep -i "autism services" data/local_resources.csv data/programs.csv` — no Windsor-Essex row exists (only London/Hamilton/Toronto/Peel/Durham/Halton providers with "autism" in the name — none is this body).
proposed_disposition: DUPLICATE-OF W045
provenance: 06_snowball.md :: Autism Services Incorporated (ASI) of Windsor and Essex County

## W049 — Children First in Essex County
### from `11_pass2_gapfill.md` — Children First in Essex County — CORRECTION to W049 (Kingsville office)
**What pass 1 recorded (W049, `catchment` field):** "A passing 'Windsor and Kingsville'
reference on the org's own About page is UNCONFIRMED — the org's own /contact/ page lists ONLY
the Windsor address (105-2565 Ouellette Ave)... Kingsville office left UNCONFIRMED / flagged for
phone check" (the Kingsville-office WebSearch query that would have settled this hit the
tree-wide exhausted WebSearch budget last pass).

**What this pass found, first-party, quoted from the org's own HOME page (a different page from
the `/contact/` page pass 1 checked — this is the actual resolution, not a repeat of the same
dead end):**
> "Meet You Where You Are. Our main office is located at 2565 Ouellette Avenue in Windsor, and we
> are also located at 1620 Jasperson Drive in Kingsville by appointment only."

**Both sides reconciled:** the Contact page genuinely lists only the Windsor address (confirmed
again this pass) — but the Home page's separate "Meet You Where You Are" section confirms the
Kingsville location is real, current, and simply not duplicated onto the formal Contact page.
Ship BOTH: Windsor is the main office (all formal correspondence), Kingsville (1620 Jasperson
Drive) is a genuine by-appointment-only satellite.
- **URL:** `https://www.children-first.ca/` — LOADED-OK (curl, 200; the Kingsville sentence sits
  in the page body, not behind any JS gate — a plain fetch was sufficient).
- **Confidence:** high (up from "unconfirmed").
- **Modality + provenance:** 11_pass2_gapfill, pass-2 brief item 8 ("Children First's claimed
  Kingsville office").

---

### from `16_critic.md` — Loop audit — claims in the pool that do not check out
**L1. Pass-2 and pass-3 corrections were written correctly and never landed (W2 audit 1).** Sample of nine correction/amendment blocks — W002 (APP fee), W049 (Children First Kingsville office), W117 (PSRC self-referral), W008 (by-law 2021-05), W011 (Handi-Transit/LaSalle), W054 (CNIB suite/phone), W186 (Crown ODSP billing), W036 (RSH per-diem), W113 (CCÉS rosters): **9/9 quote both sides; 9/9 name a row that exists; 0/9 changed the named row.** The frozen register still says W002 "$63.00" (council schedule: "$60.18"), W049 contact "105-2565 Ouellette Ave" only (home page: "1620 Jasperson Drive in Kingsville"), W186 cost "private-pay, fee not stated" (Crown: "DIRECT BILLING … FOR THE ONTARIO DISABILITY SUPPORT PROGRAM"), W036 cost with no per-diem ($60→$65 from 2026-04-01), W054 contact still flagged "not independently corroborated" (pass 3 corroborated it three ways). `windsor_verify_selected.csv` (214 rows) inherits every stale value — the verifiers will re-verify pre-correction numbers. Mechanism: the extractor's `clean_name` drops the "— CORRECTION to Wnnn" tail and `already_present` then suppresses the block as a duplicate of the row it was meant to amend; no one folded corrections by hand. The commit message's "+44 → +36" counts blocks that survived that filter, so amendments are invisible to the curve too.

**L2. One correction is itself half-refuted.** 15_pass3_records says W008 "does not carry this amendment at all". W008's `rationale` reads "By-law 04-2004 as amended by By-law 2021-05", and Phase A line 114 already states "2021-05 removed the old rule that all arrears be paid first". What the register genuinely lacks is the arrears CLAUSE in `route`/`cost`. The correction's claim of difference is overstated — the brief's "a difference cannot be evidenced from one side" rule, in its mild form.

**L3. A finished, evidenced find was lost at ingest and the extractor reports nothing missing.** 09_axes_b `### MS Canada — Windsor office` (full six-field block, medium-high) is in no register row. Reproduced with the script's own functions: `clean_name("MS Canada — Windsor office")` → "MS Canada" → `tokens` → `['canada']` (the 2-letter "MS" is dropped) → `already_present` against the name+urls haystack (line 463) is True because "canada" occurs in "Kidney Foundation of Canada", "March of Dimes Canada", "Vision Loss Rehabilitation Canada". The dry run printed "extractor found 0 candidate blocks not represented" — a well-formed zero. Defect class: any name whose only ≥3-character non-stop token is a generic word is silently suppressed. Same rule suppressed 11's "Windsor After Stroke (March of Dimes Canada)" under W056.

**L4. Phase-A-named leads that no finder wrote.** Phase A's extractor note lists eleven Phase-B leads "to be written as `### <Name>` blocks by the finder". Written: P2P (W001), Snow Angels (W009), windrow (W010), County tax by-law (W008/W038), Sun Parlor (W163), community paramedicine (inside W035), RSH (W036), WEC CONNECT (W158), Caldwell health (W104), CSC CareLink (W097). **Not written: ACS CareLink and SECC Erie Shore transit (2 of "CareLink ×3") and Access County T.H.R.I.V.E.** I checked Access County (healthline id 41341, `accesscounty.ca`): youth outreach + transitional housing, "Children and youth", no disability hook — correctly droppable, but it was never dispositioned, and the other two are the finds above.

**L5. Register hygiene.** (a) `proposed_disposition` is `VERIFY-FIRST` for 228/228 rows — the finders' own dispositions (lead / scope-out / contrast / absence) were flattened; (b) non-candidate headings ingested as rows: W110 "Legal finding", W114 "Contrast", W115 "Lead, not evidenced as a fee-for-service FI" (the finder's disposition became the NAME), W113 "Csc Providence & Viamonde" (two boards, one row), W155 (flagged "likely scope-out") — W110 and W114 are in `windsor_verify_selected.csv`; (c) seven names truncated at an em-dash inside a parenthesis (W032, W080, W130, W135, W138, W156, W168); (

### from `16_critic_hunt.md` — Loop audit — method
- **Audit 1 (corrections quote both sides / row exists / landed):** located every "CORRECTION|amendment|enrichment" heading in files 11–15 by grep; read nine blocks in full (W002, W049, W117, W008, W011, W054, W186, W036, W113); checked each named id exists in the register (python); checked the named field for the corrected value by regex (`60\.18`, `Jasperson`, `2021-05|arrears`, `laserfiche`, `253-1900|Suite 200`, `ODSP|direct billing`, `\$65|per diem`, `self-referral`, `CCÉS|roster`). Result: 9/9 both-sided, 9/9 rows exist, 0/9 landed. Same regex on windsor_verify_selected.csv W002: stale.
- **Extractor:** ran `python3 scripts/w1_extract_pool_candidates.py --area windsor --pool-dir notes/w2_pool --dry-run` (flags as documented; output: "selftest OK … register has 228 rows; extractor found 0 candidate blocks not represented in it"). Imported the script as a module and called `clean_name` / `tokens` / `already_present` on "MS Canada — Windsor office", "Windsor After Stroke (March of Dimes Canada) — weekday RESOLVED", "Amherstburg Community Services", "South Essex Community Council", "Erie Shores HealthCare" against (a) register names, (b) name+urls haystack (script line 463). MS Canada: False vs names, True vs haystack → the suppression. Read lines 53–133, 163–210, 418–470, 560–575 of the script.
- **Heading-vs-register reconciliation:** my own python over every non-hunt finder file — every block with a `**What it is / Catchment / Disability hook**` field, name cleaned at the em-dash, token-matched to register names. Six unmatched: Karis edit (present as W115 under a label name), WEEG (unreachable lead), PSAP statement (scope fact), Windsor After Stroke, UWindsor SAS (students only — out of scope), IndustryMOVERS special-needs classes (present as W190). ⚠ My first version of this check treated an empty token set as present — the same bug as the extractor's; caught by grepping the register for "MS Canada" directly. MS Canada was then confirmed missing by three independent greps.
- **Duplicates:** Jaccard/containment over cleaned names → 9 exact-org pairs + 6 org/programme-list pairs (listed in the report). False pairs rejected by reading: COHB/WEHB, CLEC/CLW, WPS VPR/LaSalle VPR.
- **Audit 2 (absences after the search wall):** grep of all 24 hunt files for "ran out of search|budget|200 of 200|exhaust"; read the surrounding sections in 03, 04 (lines 170–200, 295–325, 555–575), 05, 06, 06_sub_seac, 06_sub_healthline, 08, 09, 10 (15–60, 200–260), 13, 14 (1–130). Traced each named post-wall absence to its later disposition (report L6).

## W050 — Southwest Ontario Aboriginal Health Access Centre (SOAHAC)
### from `register row W105 (duplicate)` — Southwestern Ontario Aboriginal Health Access Centre (SOAHAC)
cand_id: W105
name: Southwestern Ontario Aboriginal Health Access Centre (SOAHAC)
kind: resource
modality: WebSearch "Indigenous health access centre Windsor Essex Ontario" → eriestclairhealthline.ca listing → first-party soahac.on.ca confirmed directly (healthline record not used as the stored source, per the six-test bar).
catchment: Windsor (clinic address); quote: "We also provide outreach services to the communities of Caldwell First Nation, Eelũnaapéewi Lahkéewiit (Delaware Nation at Moraviantown), and Aamjiwnaang First Nation (Sarnia)" — i.e. explicit outreach into this area's Caldwell First Nation. · First Nations, Inuit and Métis people and their families, on- and off-reserve, urban Indigenous community in Windsor (per the org's general "who we serve" language and the Windsor location page).
disability_hook: Fetal Alcohol Spectrum Disorder (FASD) identification/diagnosis/support/education ("First Nations, Inuit and Métis people of all ages, from infant to adult... living with FASD – diagnosed or undiagnosed"); Child & Youth Outreach explicitly does mental-health/addictions and systems navigation for children/youth; Jordan's Principle (children with status/entitled-to-status needing public services, incl. disability-related) is offered at the Windsor site.
ages: FASD "all ages, from infant to adult"; Child & Youth Outreach = children/youth; Jordan's Principle = children.
cost: not stated as fee-based; health-centre model (free).
route: FASD — email FASD@soahac.on.ca or call 1-877-454-0753 x2125; Jordan's Principle — email JordansPrinciple@soahac.on.ca; general clinic — 519-916-1755.
urls: `https://www.soahac.on.ca/locations/windsor` — LOADED-OK (200, 10,908 b); `/services/jordans-principle` — LOADED-OK (200, 10,188 b); `/services/fetal-alcohol-spectrum-disorder-services` — LOADED-OK (200, 9,981 b); `/services/child-youth-outreach` — LOADED-OK (200, 9,740 b).
contact: 1405 Tecumseh Road West, Unit 2, Windsor, ON N9B 1T7 · Tel 519-916-1755 · Fax 519-253-6567.
currency_evidence: live Webflow site (`Last Published: Wed Jul 08 2026`, visible in page source comment), current hours of operation published, direct clinic phone/fax.
confidence: high
already_carried: `grep -i soahac data/local_resources.csv data/programs.csv` → the ORG is already carried as `loc_soahac_waterloo_wellington` / `prog_soahac_jordans_principle`, but that row is the **Waterloo Wellington (Cambridge) site only**. Per the addendum's rule 7 ("a two-region NAME is a claim about the organisation, not any stream it runs" / "check a carried body's CATCHMENT, not only its existence"), **the Windsor site is a NEW site/catchment, not a duplicate** — same org, different location, different municipality served, needs its own row(s) for Windsor's Jordan's Principle + FASD navigation + Child & Youth Outreach.
proposed_disposition: DUPLICATE-OF W050
provenance: 08_axes_a.md :: Southwestern Ontario Aboriginal Health Access Centre (SOAHAC) — Windsor Primary Care Clinic

## W070 — Brain Injury Association of Windsor Essex County (BIAWE)
### from `11_pass2_gapfill.md` — Brain Injury Association of Windsor Essex County (BIAWE) — AMENDMENT to W070 (contact)
**What pass 1 recorded:** "Contact: Not captured this pass."

**What this pass adds, first-party, quoted from the org's own Contact page:**
> "Mailing address only: 1100 University Ave W, Windsor ON N9A 5S7. info@biawe.com. Phone:
> (519) 981-1329."

- **URL:** `https://biawe.com/contact/` — LOADED-OK (curl, 200, 119,591 b).
- **Confidence:** high.
- **Modality + provenance:** 11_pass2_gapfill, pass-2 brief item 8.

---

## W080 — Rose City Riot (ParaSport club — wheelchair basketball)
### from `11_pass2_gapfill.md` — Rose City Riot (ParaSport club — wheelchair basketball) — AMENDMENT to W080
**What pass 1 recorded (W080):** existence and disability hook only, via the site's own meta
description; "contact/fee/eligibility detail is a follow-up before shi[pping]"; "Not captured
this pass" for ages, cost, route and contact; "Not independently dated this pass" for currency.

**What this pass adds, first-party, quoted:**
> "The Rose City Riot Parasports Club is a volunteer-run organization striving to bring
> accessible sports opportunities to Windsor and Essex County. Founded by players from the now
> defunct LaSalle Lightning Wheelchair Basketball Team, Rose City Riot membership is open to
> those both with and without physical disabilities. Our basketball program is open to
> individuals of all ages and levels of experience. A limited number of sports chairs are
> available for members to use. The ability to self-propel is required."

- **Contact (new):** phone (519) 562-7100, found on `/about` (no email published there; a
  "Contact Us" form/page exists in the nav but was not separately opened).
- **Ages (new):** "all ages and levels of experience" — no numeric band, membership open to
  non-disabled players too (an inclusive/mixed club, not disability-exclusive).
- **Route (new):** "Interested individuals are invited to attend a practice ... Book a Demo" — a
  come-and-try model, not a formal referral/application.
- **Currency evidence (new):** an active September 2026 events calendar and a current news item
  ("OCA Features Rose City Riot Coach") dated within this project's live window — the club is
  currently operating, not dormant (the footer copyright year "© 2024" is stale relative to the
  content and should not be read as the currency signal; the news/calendar dates are).
- **URLs:** `https://rosecityriot.ca` — LOADED-OK (curl, 200, 41,028 b); `https://rosecityriot.ca/about`
  — LOADED-OK (curl, 200).
- **Confidence:** high (up from medium).
- **Modality + provenance:** 11_pass2_gapfill, pass-2 brief item 13_pass2_index_snowball's named
  lead list.

---

## W083 — Lola's Round Table
### from `11_pass2_gapfill.md` — Lola's Round Table — CORRECTION to W083 (this is the SAME org as pass 1's "Lola's Round Table"; name-spelling caught by the extractor dry-run, not by reading)
⚠ Caught only by running the extractor dry-run, exactly as the brief warns: this pass initially
drafted the block below as a brand-new candidate under the org's own homepage spelling,
**"Lola's Roundtable"** (one word). The dry-run's `already_present` check found nothing — until a
manual `grep -i lola` against `windsor_pool_v2.csv` (not just `data/`) turned up **W083, "Lola's
Round Table"** (two words), already found by pass 1's `06_snowball.md` via the JMCC rec guide's
"Respite Services for Adults" listing. Same organisation, same URL family, two different spellings
in two different sources. Renamed to match W083's exact register spelling so this merges instead
of duplicating.

**What pass 1 recorded (W083):** catchment "Windsor-Essex (per the JMCC rec guide's 'Respite
Services for Adults' listing)... Own meta description: 'Developmental Services & Programs.'"
Disability hook: "Developmental disability (by name/meta description); exact eligibility text not
captured this pass." Ages/cost/route: "Not captured this pass" (all three). URL:
`lolasroundtable.com/` — 200 LOADED-OK; `dateModified: 2025-12-08`. Contact: "Not captured this
pass — follow-up." Confidence: medium.

**What this pass adds, first-party, quoted from the org's own current home page (real content,
not a meta tag):**
> "Lola's Roundtable provides group respite services for adults with disabilities, offering a
> supportive and engaging environment to foster friendships and build social connections beyond
> paid caregivers. Our program emphasizes independence, social skill development, and meaningful
> interactions with peers and the broader community... Lola's Roundtable is dedicated to creating
> and fostering meaningful experiences that empower individuals with disabilities to reach their
> fullest potential."

- **Contact (new):** 69 Talbot St N, Essex, ON N8M 1A2 · 519-999-8617 (pass 1 had none).
- **Which municipality (new/sharper):** Town of Essex (physical address) — pass 1 only had
  "Windsor-Essex" by inference from the JMCC guide's regional listing; the org's own site
  narrows the physical location to Essex specifically. Wider catchment is not itself enumerated
  on the pages read this pass — a follow-up should open "Apply for Programs" to check for a
  residency test.
- **Disability hook (sharper):** pass 1 had "developmental disability... exact eligibility text
  not captured"; the current site's own language is broader — "adults with disabilities"
  generally, not developmental-disability-specific — a genuine sharpening, not a contradiction
  (a 2025-12 meta description reading "Developmental Services" vs a 2026-09 homepage reading
  "adults with disabilities" is plausibly just narrower marketing copy at one point in time; flag
  for a verifier rather than silently picking one).
- **Ages (new):** Adults (no numeric band published).
- **Cost / value (new, partial):** Not fully captured — a "Payment Methods" footer note ("All
  prices are listed in Canadian dollars") implies a paid program, not free; the actual fee is
  still not captured, same gap pass 1 had.
- **How to apply (new):** "Apply for Programs" link in the site header; a password-protected
  "Let's Get Started" area also exists (likely for already-approved families) — the public
  application route itself was not opened this pass (time-boxed).
- **URLs:** `https://lolasroundtable.com` — LOADED-OK (curl, 200, 301-redirected from a
  bare-domain probe to itself; 150,394 b raw / 2,595 b after stripping script+style, WordPress) —
  same domain family as pass 1's `lolasroundtable.com/`, confirming this is the same org, not a
  coincidentally-similar name.
- **Currency evidence (sharper):** footer "© 2026 Lola's Roundtable" (up from pass 1's
  `dateModified: 2025-12-08`); live "Apply for Programs" and "Donate" calls to action; an Annual
  Golf Tournament event page with registration/sponsorship sub-pages in the nav.
- **Confidence:** medium-high (up from medium) — first-party existence, disabili

## W098 — Community Support Centre of Essex County
### from `15_pass3_records.md` — Tecumseh Snow Angels Program — now under Community Support Centre of Essex County — CORRECTION/amendment to W098 and W125
- **What it is:** a voluntary snow-removal-assistance program, explicitly for "eligible seniors
  and persons with physical disabilities" (verbatim), that the Town of Tecumseh ran directly and
  is **transitioning to the Community Support Centre of Essex County (CSC)** for coordination of
  residents and volunteers. Registration/eligibility/process details are stated as still being
  finalized as of this fetch (2026-09-14); the Town's page tells residents to contact CSC directly
  in the meantime.
- **Who runs it:** Town of Tecumseh (outgoing) → Community Support Centre of Essex County (CSC,
  incoming coordinator) — the same CSC already carried at register rows W098 and W125 for
  CareLink medical transport and Meals on Wheels. **This is a new service line for an
  already-known org, not previously captured on either existing row.**
- **Which municipality:** Tecumseh (the transition announcement is Tecumseh-specific; whether CSC
  will extend snow-removal coordination beyond Tecumseh to its other member municipalities —
  Lakeshore, Essex — was not stated on this page and is not confirmed).
- **Disability hook:** explicit and verbatim — "voluntary snow removal assistance to eligible
  seniors and persons with physical disabilities."
- **Ages:** not age-gated beyond the senior/disability dual criterion; no floor stated for the
  disability stream (same shape as Windsor's own separate Snow Angels program, W009).
- **Cost:** not stated on this page (Windsor's analogous program, W009, is free — likely but not
  confirmed to also be free here).
- **How to apply:** contact Community Support Centre of Essex County directly during the
  transition — phone 519-728-1435, `www.communitysupportcentre.ca`.
- **URLs:**
  `https://www.tecumseh.ca/live-work-and-explore/roads-traffic-and-sidewalks/snow-removal/snow-angels-program-update/`
  — LOADED-OK (plain curl, 200, 106,893 b).
- **Contact:** 519-728-1435 (CSC).
- **Currency evidence:** the page is explicitly framed as an in-progress transition notice, live
  as of 2026-09-14 — treat the "additional information... will be available as details are
  finalized" language as meaning this row needs a freshness re-check sooner than most (a natural
  F3/refresh trigger, not a one-time verify).
- **Confidence:** high on existence and the disability hook (verbatim, first-party, current
  transition notice); low on the eventual registration/eligibility mechanics, which are
  explicitly not yet finalized.
- **Already carried?** `grep -i "snow angel" notes/w2_pool/windsor/windsor_pool_v2.csv` →
  Windsor's own program (W009, Windsor-only) is the only hit; no Tecumseh-specific or CSC-run
  instance is carried anywhere in the 192-row register or in `data/local_resources.csv` /
  `data/programs.csv`. New service line — should land as either an amendment to W098/W125 (CSC's
  existing rows) or a small standalone row cross-referencing them; a verifier should decide which
  given the pool's own conventions for "org already carried, new service line."
- **Modality + provenance:** 15_pass3_records, item 8 (thinnest-municipality sweep, Tecumseh).

**Tecumseh — day-camps and financial-help pages checked, no further disability-specific content
found beyond what P2P (already carried, W001 etc.) already covers** — a verified absence at the
grain of these two pages' own text as fetched 2026-09-14 (no inclusion/support-person language of
the kind Lakeshore's and Amherstburg's pages carry).

---

### from `15_pass3_records_hunt.md` — My own direct work (lead)
1. **Register lookups** (W160, W184, W098, W125, W019, W021, W009, W036) via Python `csv.DictReader`
   — used to confirm what's already carried before treating anything as new, and to locate the
   reconciliation note pass 2 had already left on W184 pointing at W160.
2. **`grep -i` sweeps of `data/local_resources.csv` and `data/programs.csv`** for MHCSEA/Ten
   Friends/consumer-survivor, CNIB, CS Viamonde CCÉD/CCÉS, CSC Providence, snow angels, and
   Community Support Centre of Essex — all zero-hit or irrelevant-hit (confirmed genuinely new
   or already-register-only, never confused with a `data/` row).
3. **Item 9 (W160/W184 reconciliation)** — no new tool calls needed; both existing write-ups were
   read in full from the register CSV and merged into one candidate block per pass 2's own
   cross-modality note left on W184. See findings file.
4. **Item 8 (four thinnest municipalities), direct sitemap + page sweep, no WebSearch:**
   - **Pelee** (`pelee.org`): `page-sitemap.xml` fetched (curl, 200, 53,843 b, 102 URLs
     extracted with a Python regex against the CDATA-wrapped `<loc>` tags — a first attempt with
     a plain `<loc>...</loc>` regex returned zero matches because the real tags are
     `<loc><![CDATA[...]]></loc>`, caught and fixed). Note: `pelee.org/community/` (the URL Phase
     A/earlier passes might have guessed) 301-redirects to a JPEG image
     (`wp-content/uploads/2015/06/Community.jpg`) — a dead/repurposed slug, not a content page;
     the live page is `/community-2/`. Fetched `/community-2/`, `/community-2/accessibility/`,
     `/community-2/emergency-services/`, `/community-2/community-pride/`,
     `/community-2/community-improvement-plan/` (all curl, 200). The Emergency Services page
     names Footcare/Meals on Wheels/Mental Health Support/Mental Health Workshops at the Pelee
     Island Medical Clinic (Erie Shores Healthcare) as a one-line "Additional Services" list —
     written up as a new low-confidence candidate (the page gives no further detail; recorded at
     that grain deliberately, not inflated). The Accessibility page is pure ODA/AODA boilerplate,
     not a programme — not written up. **Verified absence: no library page or reference anywhere
     in Pelee's 102-URL page sitemap** — the Township appears to have no dedicated library branch
     (not independently cross-checked against Essex County Library's own branch list this
     session — flagged as a limitation, not a certainty).
   - **Lakeshore** (`lakeshore.ca`): `sitemap.xml` fetched (curl, 200, 163,085 b — a flat,
     non-indexed sitemap unlike Pelee's, all `<loc>` in plain, not CDATA-wrapped, tags),
     keyword-grepped for library/fire/recreation/inclusion/access/senior/vulnerable terms.
     Fetched `explore-and-play/activity-guide/accessible-recreation/` (curl, 200, 103,122 b) —
     confirmed this is already register row **W019** (Inclusive/Integrated Recreation Services,
     Windsor-Essex CAS + Family Respite Services support persons at Atlas Tube Recreation
     Centre), byte count and content verbatim-consistent with the existing row — no new
     write-up, corroboration only. Also fetched `explore-and-play/libraries/` and
     `living-here/fire-department/smoke-alarms/` (both curl, 200) — both nav-boilerplate only,
     no disability-specific content found (smoke-alarm page is generic install/test/replace
     guidance, no free-install-for-seniors-or-disabled program stated) — a verified absence at
     the grain of these two specific pages, not the whole site.
   - **Amherstburg** (`amherstburg.ca`): `sitemap.xml` fetched (curl, 200, 111,055 b),
     keyword-grepped, filtered out `/news/` posts for the recreation/library/inclusion path list.
     Fetched `recreation-and-culture/recreation-and-activities/day-camps/`,
     `recreation-and-culture/library/`, `recreation-and-culture/senior-active-living-centre/`
     (all curl, 200). Day-camps page's inclusion language ("we cannot provide one-on-one care...
     We

### from `register row W125 (duplicate)` — Community Support Centre of Essex County (CSC)
cand_id: W125
name: Community Support Centre of Essex County (CSC)
kind: resource
modality: Axis 6. Found via the healthline's "C" alphabetical listing, cross-checked against Phase A's existing CSC profile.
catchment: Essex County (its own record says "Essex County"; Phase A separately establishes it operates from an Essex site and a Lakeshore/Belle River site, i.e. covering Lakeshore, Tecumseh, Essex at minimum, possibly wider within the county). · healthline record verbatim: "Essex County."
disability_hook: healthline record verbatim: "Older adults and adults with disabilities, who need physical, social, or emotional supports." Passes the seniors-only exclusion test.
ages: not numerically bounded.
cost: not stated on the record loaded.
route: 519-728-1435 (toll-free 1-855-728-1433).
urls: eriestclairhealthline.ca/displayService.aspx?id=40484 — LOADED-OK (200). ⚠ Per Phase A, CSC's own site (community support centre of essex county) is IN MAINTENANCE MODE as of 2026-09-14 — I did not re-attempt it (Phase A already recorded this and flagged a re-fetch as needed before Phase B ships anything from CSC); this Meals on Wheels program rests on the same healthline record Phase A used for CareLink, dated 2026-04-08 — WAIT, the record I loaded shows "Last Updated: April 8, 2026" which is actually in the FUTURE relative to today (2026-09-14)... no, April 2026 is in the PAST relative to September 2026 — this is fine, just noting the date for the verifier.
contact: 962 Old Tecumseh Rd Unit 4, Belle River, ON N0R 1A0; 519-728-1435 / 1-855-728-1433 — from the healthline record (matches Phase A's CareLink contact exactly, confirming this is the same organisation Phase A already partially profiled).
currency_evidence: healthline record "Last Updated: April 8, 2026" (6 months old at report time — same currency caveat Phase A already flagged for this org's CareLink program; its own site being down makes this the only currency evidence available).
confidence: medium
already_carried: `grep -i "community support centre of essex" data/local_resources.csv data/programs.csv` → no hits (CSC is not yet carried by name in data/, only referenced in Phase A's own narrative notes, which are not yet authored rows). NEW — and should probably be authored as ONE local_resource row for CSC covering both CareLink (Phase A) and Meals on Wheels (this axis), since both are programs of the same body, per the addendum's rule "when a body has several sites/programmes, enumerate its programme list."
proposed_disposition: DUPLICATE-OF W098
provenance: 09_axes_b.md :: Community Support Centre of Essex County (CSC) — Meals on Wheels

## W150 — New Day — Leaders of Today
### from `13_pass2_index_snowball.md` — New Day — Leaders of Today
- **What it is:** A self-advocacy group of people with intellectual disabilities who receive
  supports from Community Living Essex County — members meet monthly, attend conferences/retreats/
  workshops, network with other self-advocacy groups across Canada, and work from a
  member-developed "Bill of Rights."
- **Who runs it:** Community Living Essex County (the self-advocacy group operates under/through
  CLEC).
- **Which municipality/municipalities:** Essex County (CLEC's catchment).
- **Catchment:** People with intellectual disabilities who receive supports from Community Living
  Essex County specifically (not a general open-membership group).
- **Disability hook:** Own page, quoted verbatim: "New Day is a self-advocacy group involving
  people with intellectual disabilities who receive supports from Community Living Essex
  County... informing and teaching others about rights, duties and how to advocate for
  themselves."
- **Ages:** Not stated (adult self-advocacy group).
- **Cost / value:** Not published — a member activity/programme of CLEC.
- **How to apply:** Phone 519-776-6483 ext 267, or email newday@communitylivingessex.org.
- **URLs:** `https://www.communitylivingessex.org/partners/new-day-leaders-of-today/` — recovered
  via `https://www.communitylivingessex.org/wp-json/wp/v2/pages?slug=new-day-leaders-of-today`
  (same JS-rendering workaround as Essex County Heroes above).
- **Contact:** 519-776-6483 ext 267; newday@communitylivingessex.org.
- **Currency evidence:** Not independently dated this pass.
- **Confidence:** High — first-party page (via API), explicit disability hook, named phone/email.
- **Modality + provenance:** 13_pass2_index_snowball — named as an unresolved LEAD in
  `06_snowball.md`; rotation completed via WordPress REST API.
- **Already carried?** `grep -i "new day" data/*.csv` → no hit. NEW. Consider whether this should
  ship as its own row or be folded into the Community Living Essex County row as a named
  self-advocacy sub-programme — verifier's call.

## W186 — Crown Accessible Medical Transportation
### from `14_pass3_thin_axes_hunt.md` — Enrichments to existing register rows (both sides quoted, per the correction rule)
- **W186 — Crown Accessible Medical Transportation, cost/payment correction.** Pass 2's row states
  cost/value as *"Not published on either source — private-pay, fee not stated."* This pass found,
  on Crown's own `/services/` page (25,204 b), the explicit statement: *"WE OFFER DIRECT BILLING
  FOR MEDICAL TRIPS FOR THE ONTARIO DISABILITY SUPPORT PROGRAM (ODSP), VETERANS AFFAIRS, INSURANCE
  COMPANIES (WITH SOME RESTRICTIONS), ONTARIO WORKS AND MANY OTHER ORGANIZATIONS."* Crown is NOT
  purely private-pay — it offers direct billing to ODSP specifically. Fee amounts themselves are
  still not published anywhere on the site.
- **W188 — Bryerswood Youth Camp, accessibility claim vs. accessibility fundraising appeal.** The
  homepage badge reads *"Accessible To All."* The SAME homepage's donations section reads *"Please
  help us renovate the Activity Centre so that it can be made accessible. We require insulation, a
  heating system and modifications to the building, both to the interior and the exterior so that
  all can access the building and enjoy the use of it."* Both quotes should travel into the
  register together so families aren't told the site is barrier-free today when the org's own
  fundraising appeal says otherwise.
- **W182 — Vision Loss Rehabilitation Canada, Windsor address/hours precision.** Adds the fax
  number (519-253-4440), exact hours ("Services by Appointment, Monday to Friday, 8:30-4:30"), and
  the national service-tier structure (Primary Services -> Specialized Services) the Windsor
  office delivers — recommended as enrichment to W182 rather than a new row, since the service
  content itself is national, not Windsor-unique.
- **`loc_one_stop_talk` — a second regional-delivery partner.** One Stop Talk's Windsor-Essex
  access route is via WEConnectKids/HDGH-RCC, distinct from the existing register row's
  "Halton delivery: ROCK and Woodview" framing. Recommend adding HDGH/RCC as a second named
  regional delivery partner on the existing province-wide row rather than creating a new
  Windsor-specific row.

### from `16_critic.md` — Loop audit — claims in the pool that do not check out
**L1. Pass-2 and pass-3 corrections were written correctly and never landed (W2 audit 1).** Sample of nine correction/amendment blocks — W002 (APP fee), W049 (Children First Kingsville office), W117 (PSRC self-referral), W008 (by-law 2021-05), W011 (Handi-Transit/LaSalle), W054 (CNIB suite/phone), W186 (Crown ODSP billing), W036 (RSH per-diem), W113 (CCÉS rosters): **9/9 quote both sides; 9/9 name a row that exists; 0/9 changed the named row.** The frozen register still says W002 "$63.00" (council schedule: "$60.18"), W049 contact "105-2565 Ouellette Ave" only (home page: "1620 Jasperson Drive in Kingsville"), W186 cost "private-pay, fee not stated" (Crown: "DIRECT BILLING … FOR THE ONTARIO DISABILITY SUPPORT PROGRAM"), W036 cost with no per-diem ($60→$65 from 2026-04-01), W054 contact still flagged "not independently corroborated" (pass 3 corroborated it three ways). `windsor_verify_selected.csv` (214 rows) inherits every stale value — the verifiers will re-verify pre-correction numbers. Mechanism: the extractor's `clean_name` drops the "— CORRECTION to Wnnn" tail and `already_present` then suppresses the block as a duplicate of the row it was meant to amend; no one folded corrections by hand. The commit message's "+44 → +36" counts blocks that survived that filter, so amendments are invisible to the curve too.

**L2. One correction is itself half-refuted.** 15_pass3_records says W008 "does not carry this amendment at all". W008's `rationale` reads "By-law 04-2004 as amended by By-law 2021-05", and Phase A line 114 already states "2021-05 removed the old rule that all arrears be paid first". What the register genuinely lacks is the arrears CLAUSE in `route`/`cost`. The correction's claim of difference is overstated — the brief's "a difference cannot be evidenced from one side" rule, in its mild form.

**L3. A finished, evidenced find was lost at ingest and the extractor reports nothing missing.** 09_axes_b `### MS Canada — Windsor office` (full six-field block, medium-high) is in no register row. Reproduced with the script's own functions: `clean_name("MS Canada — Windsor office")` → "MS Canada" → `tokens` → `['canada']` (the 2-letter "MS" is dropped) → `already_present` against the name+urls haystack (line 463) is True because "canada" occurs in "Kidney Foundation of Canada", "March of Dimes Canada", "Vision Loss Rehabilitation Canada". The dry run printed "extractor found 0 candidate blocks not represented" — a well-formed zero. Defect class: any name whose only ≥3-character non-stop token is a generic word is silently suppressed. Same rule suppressed 11's "Windsor After Stroke (March of Dimes Canada)" under W056.

**L4. Phase-A-named leads that no finder wrote.** Phase A's extractor note lists eleven Phase-B leads "to be written as `### <Name>` blocks by the finder". Written: P2P (W001), Snow Angels (W009), windrow (W010), County tax by-law (W008/W038), Sun Parlor (W163), community paramedicine (inside W035), RSH (W036), WEC CONNECT (W158), Caldwell health (W104), CSC CareLink (W097). **Not written: ACS CareLink and SECC Erie Shore transit (2 of "CareLink ×3") and Access County T.H.R.I.V.E.** I checked Access County (healthline id 41341, `accesscounty.ca`): youth outreach + transitional housing, "Children and youth", no disability hook — correctly droppable, but it was never dispositioned, and the other two are the finds above.

**L5. Register hygiene.** (a) `proposed_disposition` is `VERIFY-FIRST` for 228/228 rows — the finders' own dispositions (lead / scope-out / contrast / absence) were flattened; (b) non-candidate headings ingested as rows: W110 "Legal finding", W114 "Contrast", W115 "Lead, not evidenced as a fee-for-service FI" (the finder's disposition became the NAME), W113 "Csc Providence & Viamonde" (two boards, one row), W155 (flagged "likely scope-out") — W110 and W114 are in `windsor_verify_selected.csv`; (c) seven names truncated at an em-dash inside a parenthesis (W032, W080, W130, W135, W138, W156, W168); (

### from `16_critic_hunt.md` — Loop audit — method
- **Audit 1 (corrections quote both sides / row exists / landed):** located every "CORRECTION|amendment|enrichment" heading in files 11–15 by grep; read nine blocks in full (W002, W049, W117, W008, W011, W054, W186, W036, W113); checked each named id exists in the register (python); checked the named field for the corrected value by regex (`60\.18`, `Jasperson`, `2021-05|arrears`, `laserfiche`, `253-1900|Suite 200`, `ODSP|direct billing`, `\$65|per diem`, `self-referral`, `CCÉS|roster`). Result: 9/9 both-sided, 9/9 rows exist, 0/9 landed. Same regex on windsor_verify_selected.csv W002: stale.
- **Extractor:** ran `python3 scripts/w1_extract_pool_candidates.py --area windsor --pool-dir notes/w2_pool --dry-run` (flags as documented; output: "selftest OK … register has 228 rows; extractor found 0 candidate blocks not represented in it"). Imported the script as a module and called `clean_name` / `tokens` / `already_present` on "MS Canada — Windsor office", "Windsor After Stroke (March of Dimes Canada) — weekday RESOLVED", "Amherstburg Community Services", "South Essex Community Council", "Erie Shores HealthCare" against (a) register names, (b) name+urls haystack (script line 463). MS Canada: False vs names, True vs haystack → the suppression. Read lines 53–133, 163–210, 418–470, 560–575 of the script.
- **Heading-vs-register reconciliation:** my own python over every non-hunt finder file — every block with a `**What it is / Catchment / Disability hook**` field, name cleaned at the em-dash, token-matched to register names. Six unmatched: Karis edit (present as W115 under a label name), WEEG (unreachable lead), PSAP statement (scope fact), Windsor After Stroke, UWindsor SAS (students only — out of scope), IndustryMOVERS special-needs classes (present as W190). ⚠ My first version of this check treated an empty token set as present — the same bug as the extractor's; caught by grepping the register for "MS Canada" directly. MS Canada was then confirmed missing by three independent greps.
- **Duplicates:** Jaccard/containment over cleaned names → 9 exact-org pairs + 6 org/programme-list pairs (listed in the report). False pairs rejected by reading: COHB/WEHB, CLEC/CLW, WPS VPR/LaSalle VPR.
- **Audit 2 (absences after the search wall):** grep of all 24 hunt files for "ran out of search|budget|200 of 200|exhaust"; read the surrounding sections in 03, 04 (lines 170–200, 295–325, 555–575), 05, 06, 06_sub_seac, 06_sub_healthline, 08, 09, 10 (15–60, 200–260), 13, 14 (1–130). Traced each named post-wall absence to its later disposition (report L6).

## W188 — Bryerswood Youth Camp Optimist Club
### from `register row W223 (duplicate)` — Bryerswood Youth Camp -- programme list
cand_id: W223
name: Bryerswood Youth Camp -- programme list
kind: resource
modality: Task-brief URLs, read to full depth.
catchment: Amherstburg (McGregor) site; explicitly serves "the youth of Windsor, Essex County and Chatham Kent." · "Bryerswood Youth Camp Optimist Club was formed in May 2018 to purchase 25 acres on Texas Road in Amherstburg for a year round camp for the youth of Windsor, Essex County and Chatham Kent."
disability_hook: THIN/MIXED — homepage tagline claims "Accessible To All," but the SAME homepage is actively fundraising to make the Activity Centre physically accessible: "Please help us renovate the Activity Centre so that it can be made accessible. We require insulation, a heating system and modifications to the building, both to the interior and the exterior so that all can access the building and enjoy the use of it." No disability-specific programming or accommodation was found described anywhere on the about-us/programs content — this is a general youth camp asserting an accessibility aspiration that its own fundraising appeal admits is not yet achieved. **Both quotes must travel together — see Enrichments in the hunt record.**
ages: 4-18.
cost: Not stated in dollar figures anywhere on the site; only qualitative language ("small extra charge" for early drop-off/late pickup, "Costs will vary depending on the program and options chosen" for School Day Away Programs).
route: Via Reservations & Registrations (nav item, not independently fetched) or direct contact.
urls: https://bryerswood.com/ (LOADED-OK, 47,510 b) and https://bryerswood.com/about-us/ (LOADED-OK, 47,392 b).
contact: 6480 Texas Rd, McGregor, ON N0R 1J0; 519-726-6266; info@bryerswood.com.
currency_evidence: "There will be 7 weeks of Summer Camp in 2026" — forward-dated, currently operating.
confidence: medium-low
already_carried: parent org (W188) already carried; this is programme depth, and the accessibility caveat is the most important addition.
proposed_disposition: DUPLICATE-OF W188
provenance: 14_pass3_thin_axes.md :: Bryerswood Youth Camp -- programme list

## W191 — Chasing Hazel Foundation
### from `register row W225 (duplicate)` — Chasing Hazel Foundation -- programme list
cand_id: W225
name: Chasing Hazel Foundation -- programme list
kind: resource
modality: Task-brief URLs, corrected slugs found via nav-href grep.
catchment: NOT STATED anywhere on the org's own site — checked homepage, Programs, Contact, and About/Our-Story pages explicitly for "Windsor" and "Essex" (grepped across all four fetched pages) and found ZERO mentions. The org's Windsor-Essex identity in this register rests entirely on its listing on Up About Down's community-partners page (an external source, not independently re-confirmed here), not on Chasing Hazel's own content. · Not stated — see above. Genuine evidence gap.
disability_hook: "Support individuals with Down syndrome" — explicit and central to every program.
ages: Varies by program: Speech Therapy from age 2+; Play Group 0-12; Friendship Group teens/adults; CrossFit and Classroom Visits not age-gated.
cost: Not stated for any program (no fees or free-of-charge language found).
route: Via contact form or Facebook; no phone number anywhere on the site.
urls: https://chasinghazelfoundation.org/ (LOADED-OK, 28,925 b) -> https://chasinghazelfoundation.org/pages/programs (LOADED-OK, 28,745 b) -> https://chasinghazelfoundation.org/pages/contact (LOADED-OK, 25,446 b) -> https://chasinghazelfoundation.org/pages/about-hazel (LOADED-OK, 26,164 b; the register's prior "/pages/about" URL was the wrong slug — correct slug is "/pages/about-hazel", found via nav href grep, not "/pages/get-involved" which also 404'd).
contact: No phone or address found anywhere on the site; only a contact webform and social-media links.
currency_evidence: "COVID-19 restrictions" language on the Speech Therapy program is somewhat dated in framing, though the underlying program (individual in-person sessions) is described as the CURRENT operating mode, not a historical note.
confidence: medium
already_carried: grep clean for all six program names — new depth under an already-carried parent (W191).
proposed_disposition: DUPLICATE-OF W191
provenance: 14_pass3_thin_axes.md :: Chasing Hazel Foundation -- programme list

## W192 — Sharing A Purpose (SAP)
### from `register row W226 (duplicate)` — Sharing A Purpose (SAP) -- programme description
cand_id: W226
name: Sharing A Purpose (SAP) -- programme description
kind: resource
modality: Task-brief URLs, all three loaded successfully this time.
catchment: Windsor — address found ONLY in the page's embedded schema.org LocalBusiness JSON-LD structured data (not in visible body text): "streetAddress": "3050 Jefferson Blvd", with geo-coordinates resolving to Windsor, ON. · The org's own "Our Vision" text says "connect individuals with exceptionalities across Canada" (national aspiration), but the Make-It-Happen Benefit and daily workshop model read as a single physical-site program — likely Windsor-local in actual service delivery despite the national-framed vision statement. No explicit "Windsor-Essex" catchment sentence found in visible text.
disability_hook: "Support Services and Charity for Individuals with Exceptionalities (Disabilities)" — explicit and central.
ages: "youth and adults."
cost: Not stated as free or fee-based on these pages.
route: Via the Workshop Application page; phone 519-819-8274.
urls: https://sharingapurpose.com/ (LOADED-OK, 25,382 b) -> https://sharingapurpose.com/about-us (LOADED-OK, 20,980 b) -> https://sharingapurpose.com/workshop-application (LOADED-OK, 18,455 b; the register's prior note that this 404'd did not reproduce this session — loaded fine).
contact: 519-819-8274; Hours Mon-Fri 9:00am-3:00pm, Sat/Sun closed; emails sap.gabrielle@outlook.com (CEO) and sapcharity@outlook.com (donations); address 3050 Jefferson Blvd (Windsor) per structured data only.
currency_evidence: Site footer "Copyright © 2026 Sharing A Purpose" (fetched 2026-09-14).
confidence: medium-high
already_carried: grep clean for programme-level detail (Holistic Assessment, Make-It-Happen Benefit) — new depth under an already-carried parent (W192).
proposed_disposition: DUPLICATE-OF W192
provenance: 14_pass3_thin_axes.md :: Sharing A Purpose (SAP) -- programme description

## W204 — Ontario Health atHome School Health Support Services
### from `13_pass2_index_snowball.md` — Ontario Health atHome — Erie St. Clair
- **What it is:** The Erie St. Clair region's home-and-community-care access point (the former LHIN
  / Home and Community Care Support Services, rebranded "Ontario Health atHome" province-wide). A
  Windsor-Essex Ontario Health Team (WEOHT) partner. Assigns a Care Coordinator who assesses need
  and arranges in-home nursing/therapy, specialized community services, school health supports,
  adult day programs, and supportive housing placements — the parent access point for the three
  child programmes below.
- **Who runs it:** Ontario Health atHome (provincial agency), Erie St. Clair local office.
- **Which municipality/municipalities:** Serves all of Windsor-Essex (Erie St. Clair region also
  covers Chatham-Kent, Sarnia-Lambton).
- **Catchment:** Erie St. Clair LHIN-successor region.
- **Disability hook:** Core mandate is people with physical, cognitive, and complex health needs
  living at home; explicit intake stream for disability-related home/community care.
- **Ages:** All ages (a distinct Child & Youth Services stream — School Health Support Services
  below — plus adult/senior streams).
- **Cost / value:** Publicly funded; no fee for care-coordination or assessed services.
- **How to apply:** Self-referral, family referral, or referral from any health provider.
- **URLs:** `https://healthcareathome.ca/region/erie-st-clair/` ;
  `https://ontariohealthathome.ca/care-coordination/`
- **Contact:** Via regional office locator on site; no single phone number captured this pass.
- **Currency evidence:** Fetched live 2026-09-14, plain curl, no block.
- **Confidence:** High — matches an already-established, already-carried pattern exactly (Ontario
  Health atHome rows already exist for Hamilton Niagara Haldimand Brant, North Simcoe Muskoka,
  Toronto, York/south Simcoe, Peel/Halton, and Champlain — Erie St. Clair is a genuine gap in that
  pattern).
- **Modality + provenance:** 13_pass2_index_snowball — WEOHT partner-list snowball (sub-agent
  "Windsor OHT partners + CL child pages," claude-sonnet-5).
- **Already carried?** `grep -i "ontario health athome\|home and community care support" data/*.csv`
  → rows exist for six OTHER regions, none for Erie St. Clair / Windsor-Essex. NEW, following an
  established pattern.

### from `13_pass2_index_snowball.md` — Ontario Health atHome — Adult Day Programs
- **What it is:** Partial/full-day supervised community-based programming for adults living at
  home, explicitly including people with physical disabilities, those recovering from stroke or
  brain injury, and people with Alzheimer's/related dementias — recreational/social activities,
  meals, personal care, and caregiver respite.
- **Who runs it:** Ontario Health atHome, Erie St. Clair (delivered via contracted community
  agencies; specific Windsor-Essex delivery site(s) not named on the fetched page).
- **Which municipality/municipalities:** Windsor-Essex (exact site locations not listed).
- **Catchment:** Erie St. Clair region.
- **Disability hook:** Explicit — physical disabilities, stroke/brain injury recovery, dementia.
- **Ages:** Adults (no explicit bound stated).
- **Cost / value:** Not stated on the fetched page.
- **How to apply:** Through a Care Coordinator assessment (parent row).
- **URLs:** `https://ontariohealthathome.ca/supportive-living/adult-day-programs/`
- **Contact:** Via Care Coordination intake.
- **Currency evidence:** Fetched live 2026-09-14, plain curl.
- **Confidence:** High on existence/eligibility; medium on Windsor-Essex-specific site details (not
  named on page).
- **Modality + provenance:** 13_pass2_index_snowball — WEOHT partner-list snowball, child of
  Ontario Health atHome — Erie St. Clair.
- **Already carried?** No.

### from `13_pass2_index_snowball.md` — Ontario Health atHome — Supportive Housing
- **What it is:** Supported independent-living housing for people with physical or cognitive
  disabilities, mental health issues, HIV/AIDS, and other conditions, in shared or apartment-style
  accommodation with on-site personal support (24-hour staff response) arranged through Ontario
  Health atHome. Buildings are owned/operated by non-profits; rent is geared-to-income or
  subsidized.
- **Who runs it:** Ontario Health atHome (funder/coordinator of the personal-support component) +
  independent non-profit housing operators.
- **Which municipality/municipalities:** Windsor-Essex (specific buildings not named).
- **Catchment:** Erie St. Clair region.
- **Disability hook:** Explicit — physical/cognitive disabilities, mental health, HIV/AIDS.
- **Ages:** Adults (seniors also served).
- **Cost / value:** Rent income-geared or subsidized; personal support itself has no fee.
- **How to apply:** Care Coordinator determines eligibility and connects to a building/unit.
- **URLs:** `https://ontariohealthathome.ca/supportive-living/supportive-housing/`
- **Contact:** Via Care Coordination intake.
- **Currency evidence:** Fetched live 2026-09-14, plain curl.
- **Confidence:** High on programme existence; low on which specific Windsor-Essex buildings
  participate (essentially a routing layer over locally-carried supportive-housing buildings —
  **check for overlap with the already-carried "CHR-WEC Special Needs Housing" and "Windsor Essex
  Community Housing Corporation" rows** before finalizing, this may describe the same buildings
  from the coordination side).
- **Modality + provenance:** 13_pass2_index_snowball — WEOHT partner-list snowball.
- **Already carried?** No standalone row for this coordination layer.

### from `13_pass2_index_snowball.md` — Ontario Health atHome — School Health Support Services
- **What it is:** In-school medical and rehabilitative assistance for students with complex health
  problems and disabilities (public, private, and home-schooled students), enabling attendance and
  participation in school routines. Priority-needs basis; a Care Coordinator builds a supportive
  care plan per student.
- **Who runs it:** Ontario Health atHome, Erie St. Clair.
- **Which municipality/municipalities:** Windsor-Essex school boards (public/Catholic/private/
  home-school streams all referenced).
- **Catchment:** Erie St. Clair region.
- **Disability hook:** Explicit — "students with complex health problems and disabilities,"
  developmental delays.
- **Ages:** School-age (JK–12, home-school included).
- **Cost / value:** Publicly funded, no fee.
- **How to apply:** Referral/assessment process differs by stream.
- **URLs:** `https://ontariohealthathome.ca/community-care/school-supports/school-support-services/`
- **Contact:** Via Care Coordination intake.
- **Currency evidence:** Fetched live 2026-09-14, plain curl.
- **Confidence:** High — a well-documented, named provincial programme with a clear disability
  gate; fills a real query gap for caregivers of school-age kids with complex needs. Note the
  already-carried programme `prog_oh_athome_school_health` exists for **another region** (Hamilton
  Niagara Haldimand Brant) — this is the Erie St. Clair-specific equivalent, follow that row's
  schema.
- **Modality + provenance:** 13_pass2_index_snowball — WEOHT partner-list snowball.
- **Already carried?** `grep -i "school health support" data/programs.csv` → `prog_oh_athome_school_health`
  exists for HNHB only. NEW for Erie St. Clair, same programme pattern.

