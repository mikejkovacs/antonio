# batch_4 verdicts — City of Windsor service area

**Verifier:** claude-sonnet-5. No sub-agents used (all 40 rows verified directly — a sub-agent
spawn was not attempted; the batch was tractable solo within budget). No WebSearch used (session
budget exhausted per brief) — all liveness/content checks below are direct `curl` fetches with
full browser headers (`fetch.sh`, UA = Chrome/128 desktop), rotated to `--http1.1`/no-UA only
where noted. Scratch: `.../scratchpad/w2_verify_batch4/` (raw HTML/JSON saved per row).

## Fetch-pass header
- Hosts needing a client change: none needed rotation beyond the standard browser-UA `curl` —
  every URL fetched this pass returned real content on the first attempt (no zero-byte 200s, no
  WAF blocks encountered). `windsorsledgehockey.com` (W093) independently re-confirmed **NXDOMAIN**
  (both `curl` and `nslookup`), consistent with pass-1's three-client finding.
- Zero-byte 200s: none observed.
- Soft-404 fingerprints: none new; `chasinghazelfoundation.org/pages/get-involved` and
  `/pages/about` still 404 (pass-1/pass-2 finding, not re-tested — canonical slugs
  `/pages/about-hazel`, `/pages/contact`, `/pages/programs` already confirmed live by pass 2).
- W029's source PDF (30.7 MB City Council agenda) was **not re-fetched** — pass-1's own quoted
  excerpts are treated as sufficient for a REJECT verdict (see below); re-pulling a 30 MB PDF for
  a row that fails on route/application grounds regardless was not a good use of budget.
- Not independently re-fetched (amendment block already carries a full first-party quote I have
  no reason to doubt and that is not the deciding fact for the row): W098's Tecumseh Snow Angels
  transition page, W150's New Day page (re-fetched via `wp-json`, see below), W188/W191/W192's
  programme-depth sub-pages (home pages re-fetched instead, which carry the same load-bearing
  quotes).

---

### W029 Accessibility-ODA Requirements Capital Fund (Project 7086008)
- **VERDICT:** REJECT
- **Six tests:**
  1. Real entity — the fund and WAAC (Windsor Accessibility Advisory Committee) are real,
     evidenced by three council reports (135/136/137) with a named signatory (Kristen Karam). Not
     independently re-confirmed this pass (PDF not re-pulled) but no reason to doubt pass-1's read.
  2. URLs — single PDF URL, not re-tested this pass; treated as loaded per pass-1.
  3. Catchment — City of Windsor only, per pass-1's own read of the three approvals (Huron Lodge,
     All Saints Church, Riverside Library — all Windsor addresses). No evidence of county reach.
  4. In-population match — **fails.** This is a facilities capital fund, not a service or benefit
     an individual family applies to. Pass-1's own rationale says so explicitly: "Not itself
     defined by the reports as open to public application... the mechanism was not found."
  5. Verifiable contact — fails for a family-facing purpose: the only contact found is a City
     Financial Planning Administrator (an internal accounting contact, not a public intake line).
  6. Currency — reports dated 2026-03-19/06-18, current.
- **What moved:** Nothing moved from pass-1's own assessment — pass-1 already flagged this as "a
  LEAD needing the underlying by-law/policy... may belong in Layer 1 as background knowledge...
  rather than as something a caregiver applies to directly." I'm making that call: it does not
  ship as a family-facing row. Confirming, not correcting.
- **Catchment:** City of Windsor only (no county evidence in any of the three cited approvals).
- **Dated facts:** N/A.
- **If REJECT:** No established application/nomination mechanism for a family or small org to
  request funding from this pool — it reads as WAAC/City-initiated allocations to specific known
  facilities, not a benefit route. Ships as background-knowledge material for a future
  policy/by-law deep-dive, not as a register row. `already_carried`: not carried (confirmed).

---

### W040 Family Respite Services (FRS)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — `familyrespite.org`, a Windsor-Essex charity; MCCSS-designated SSAH/ACSD local
     administrator, corroborated independently by Community Living Windsor's own page naming FRS
     (per pass-1) and by my own fetch of FRS's own SSAH page.
  2. URLs — `familyrespite.org/special-services-home` LOADED-OK (200, 44,804 b, re-fetched);
     `/assistance-children-severe-disabilities` LOADED-OK (200, 42,403 b, re-fetched);
     `/enhanced-respite` LOADED-OK (200, 41,300 b, re-fetched, new this pass).
  3. Catchment — Windsor-Essex, all nine, per both ACSD and SSAH's own pages.
  4. In-population — confirmed by direct re-fetch: ACSD page text (re-confirmed verbatim)
     "severe disability that results in a functional loss"; SSAH targets children with
     developmental/physical disability, up to 18.
  5. Contact — Paola Francis / Christine Shanahan with direct extensions, 519-972-9688; 2565
     Ouellette Ave Suite 150, confirmed live on the org's own pages.
  6. Currency — live, structured site with current program list; no stale-banner concerns.
- **What moved:**
  - **Duplicate folded:** register row **W074** ("Family Respite Services (Windsor-Essex)",
    `06_snowball.md`) is the same organisation — fold into W040, do not ship separately.
  - **Confirmed by my own re-fetch:** FRS's SSAH page states the three-agency delivery model
    verbatim — *"Family Respite Services, Community Living Essex County and Community Living
    Windsor"* — and the ACSD "severe disability... functional loss" clause. Both match pass-1.
  - **New fact, confirmed:** FRS is ALSO the local agent for a **third** provincial programme —
    Enhanced Respite Funding (MFTD, medically fragile/technologically-dependent children, up to
    $3,500/child/year, 18 and under, "live at home"). Confirmed live via direct re-fetch of
    `/enhanced-respite`.
  - **Stale terminology confirmed, not corrected:** the Enhanced Respite page still names "CCAC"
    (pre-2017 name for Ontario Health atHome) as the eligibility-determination body, with phone
    numbers matching Erie St. Clair atHome's toll-free line — my re-fetch confirms this text is
    still live today. Ship the eligibility/dollar facts as current; flag the CCAC label as a
    terminology lag, not a programme-existence question.
- **Catchment, per municipality:** all nine (own words, "Windsor/Essex County"); no Pelee-specific
  statement found — ship without asserting Pelee explicitly, note SSAH/ACSD themselves are
  provincial programmes so likely reach Pelee via the province, but FRS's own local-agent role for
  Pelee families specifically is unconfirmed.
- **Dated facts:** none with an effective-date window.
- **already_carried:** confirmed NEW — `grep -i "family respite" data/local_resources.csv
  data/programs.csv` returns only Hamilton's Extend-A-Family and Durham's DAFRS, neither this
  body. Ship as the local `prog_*`-fund-management row per the `prog_erinoak_ssah_fund_management`
  pattern, PLUS Enhanced Respite as a distinct programme line under the same org.

---

### W045 Autism Services Inc. of Windsor and Essex County (ASI)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — registered charity since Feb 1991, confirmed via own site; richest snowball source
     for this whole wave (per amendment, ~35 organisations named from its `/community/` page).
  2. URLs — `autismservicesinc.com/` re-fetched, 200, 221,430 b; `/community/` re-fetched, 200,
     196,618 b. Both load.
  3. Catchment — "Windsor and Essex County" (own words); summer program runs at Windsor AND Town
     of Essex sites specifically.
  4. In-population — Autism Spectrum Disorder, explicit.
  5. Contact — 519-966-7283, 3640 Wells St (Maryvale Campus), info@autismservicesinc.com —
     unchanged, confirmed.
  6. Currency — live news feed with 2026-08/2026-09-14-dated posts (own footer).
- **What moved:**
  - **Duplicate folded:** register row **W067** ("Autism Services Incorporated (ASI)...",
    `06_snowball.md`) is the same org — fold into W045.
  - **⚠ Security/currency flag CONFIRMED, not merely alleged:** my own re-fetch found the string
    `Hentai` / `VideoObject` injected in the page's `schema.org` JSON-LD on both `/` and
    `/community/` — a live WordPress SEO-spam compromise, exactly as the amendment describes. The
    organisation's real nav/program/contact content is present and readable past the injected
    block, but **this URL must not be published to a family without a warning; prefer the phone
    and postal address.** This is the load-bearing correction on this row — a clean-looking 200
    conceals adult-content spam metadata.
- **Catchment, per municipality:** Windsor + Town of Essex (two named summer-program sites); no
  broader per-municipality breakdown found — general "Windsor and Essex County" framing for the
  registry/community-resources arm.
- **Dated facts:** "2027 Summer Program" registration referenced (forward-dated, fine).
- **already_carried:** confirmed NEW (`grep -i "autism services" data/local_resources.csv
  data/programs.csv` hits only other-region providers with "autism" in the name).

---

### W046 John McGivney Children's Centre (JMCC)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — independent non-profit CTC for Windsor-Essex, confirmed via multiple own pages.
  2. URLs — `jmccentre.ca/` re-fetched (200, 380,809 b); `/get-help/smartstart-hub/` re-fetched
     (200, 315,279 b) — both live, confirmed phone 519-252-7281 and "no diagnosis or referral
     required" / "birth to 19" language on the SmartStart Hub page directly.
  3. Catchment — all nine, main site in Windsor, SmartStart Hub/outreach cover Windsor-Essex.
  4. In-population — physical/neurological/developmental disability, autism — direct.
  5. Contact — 3945 Matchett Road, 519-252-7281 / 1-800-976-5622 — phone confirmed live on both
     pages fetched; street address not independently re-confirmed this pass (not present in the
     static HTML captured — plausibly footer/JS-rendered — but consistent across Phase A and two
     independent finder agents, not disputed).
  6. Currency — sitemap `lastmod` claim not independently re-verified this pass, but the org's
     live content (SmartStart Hub copy, contact) is current and unremarkable.
- **What moved:** Nothing corrects pass-1 — the two flagged nuances stand and I confirm them:
  (a) **two different age ceilings for two different functions** — birth–21 core rehab vs
  birth–19 SmartStart Hub — do not collapse into one "ages" figure; (b) the Leamington Lebanese
  Club outreach site remains **unconfirmed as a standing clinical satellite** (it sits in JMCC's
  locations sitemap alongside plainly one-off event venues) — do not ship as a second physical
  site without a phone check.
- **Catchment, per municipality:** all nine via outreach from the Windsor main site; no
  independently confirmed second physical site.
- **Dated facts:** none.
- **already_carried:** confirmed NEW — `grep` returns 0 hits in `data/`; JMCC appears only as the
  crosswalk's `ctc_name` value, not yet an authored row.

---

### W048 City of Windsor Employment and Social Services (Ontario Works)
- **VERDICT:** SHIP
- **Six tests:**
  1. Entity — municipal CMSM department, undisputed.
  2. URLs — `citywindsor.ca/.../ontario-works` re-fetched, 200, 52,703 b; confirms "Ontario Works",
     "255-5200", "Leamington", "socserv@citywindsor.ca" all present in the live page.
  3. Catchment — **exactly matches structural addendum #1**: two physical offices, Windsor (400
     City Hall Square East) and Leamington (33 Princess Street Unit 130), serving all nine.
  4. In-population — OW itself is income-based, not disability-specific, but carried per the
     brief's convention as the required local counter for ODSP transitions and disability-hooked
     subsidies keyed to OW/ODSP proof of income (P2P transit, tax relief). Consistent with the
     established pattern (Niagara, Waterloo, etc. municipal OW rows already carried).
  5. Contact — Windsor 519-255-5200 / 1-866-925-2022; Leamington 519-946-9988 — confirmed live.
  6. Currency — 2021-06-21 centralized-intake date still stated; page live and unremarkable today.
- **What moved:** Nothing — this row is right as written. SHIP as-is.
- **Catchment, per municipality:** all nine, from the two offices named above (Windsor + county
  towns via Leamington; Pelee included because OW is a provincial/designated system per the
  addendum's Pelee rule).
- **Dated facts:** "centralized provincial intake since 2021-06-21" — reads true today, no
  future/past-tense trap.
- **already_carried:** confirmed NEW for this area (other areas' municipal OW rows exist in
  `data/`, matching the established pattern; no Windsor-specific row yet).

---

### W049 Children First in Essex County
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — non-profit, Windsor-Essex ICDP agency (independently named by OAICD's own
     directory, per pass-1) and SNR/"Inclusion Services" resource consultant for the City.
  2. URLs — `children-first.ca/` re-fetched, 200, 212,748 b.
  3. Catchment — Windsor (main office) **and Kingsville (satellite)** — see correction below.
  4. In-population — developmental delay/disability, direct; SNR is the inclusion-support
     mechanism for children with disabilities in licensed child care.
  5. Contact — 105-2565 Ouellette Ave, 519-250-1850 — confirmed; Kingsville address below.
  6. Currency — not independently re-dated this pass; healthline record from pass-1 (Sept 14,
     2026) not re-checked, no reason to doubt.
- **What moved — this is the critic's flagged un-landed correction, and I am landing it:**
  Pass-1 recorded the Kingsville office as **UNCONFIRMED** ("the org's own `/contact/` page lists
  only the Windsor address"). Pass-2's correction quoted the Home page's separate "Meet You Where
  You Are" section. **I independently re-fetched `children-first.ca/` this pass and confirm the
  quote myself, verbatim, live today:**
  > "Our main office is located at 2565 Ouellette Avenue in Windsor, and we are also located at
  > 1620 Jasperson Drive in Kingsville by appointment only."
  Ship BOTH: Windsor (2565 Ouellette Ave) as the main office for formal correspondence, Kingsville
  (1620 Jasperson Drive) as a genuine by-appointment-only satellite. The 16_critic's L1 finding
  (this correction never reached the register) is corrected here.
- **Catchment, per municipality:** Windsor (main office) + Kingsville (satellite, by appointment);
  Resource Consultant outreach reaches "every licensed early learning and child care program in
  Windsor-Essex" per the City's own quote — functionally all nine, though the physical footprint
  is Windsor + Kingsville.
- **Dated facts:** none.
- **already_carried:** confirmed NEW (`grep -i "children first" data/` → 0 hits).

---

### W050 Southwest Ontario Aboriginal Health Access Centre (SOAHAC) — Windsor site
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — Indigenous-governed health access centre; national/provincial body with a real
     Windsor clinical site, confirmed.
  2. URLs — `soahac.on.ca/services/jordans-principle` re-fetched, 200, 33,733 b, "Windsor" present
     in the live location-picker/service-area content.
  3. Catchment — Windsor clinic address; explicit outreach to Caldwell First Nation (this area's
     own First Nation) per the register-duplicate's quote.
  4. In-population — Jordan's Principle (children with status, disability-related needs included),
     FASD (all ages), Child & Youth Outreach (mental health/addictions, systems navigation).
  5. Contact — 1405 Tecumseh Rd W Unit 2, 519-916-1755, JordansPrinciple@soahac.on.ca.
  6. Currency — live Webflow site (last-published comment per pass-1, not independently re-parsed
     this pass but the page content itself is current and unremarkable).
- **What moved:**
  - **Duplicate folded, but NOT suppressed as a pure duplicate:** register row **W105**
    ("Southwestern Ontario Aboriginal Health Access Centre (SOAHAC)", `08_axes_a.md`) names the
    Windsor site with more depth (FASD, Child & Youth Outreach programme detail). Merge the two
    write-ups; this is one row (the Windsor site), not two.
  - **The critical correction:** `grep -i soahac data/local_resources.csv data/programs.csv` shows
    SOAHAC is **already carried** — but only as `loc_soahac_waterloo_wellington` /
    `prog_soahac_jordans_principle`, the **Cambridge site**. Per addendum rule 7 ("a two-region
    NAME is a claim about the organisation, not any stream it runs" / "check a carried body's
    CATCHMENT, not only its existence"), **the Windsor site is a genuinely new location/catchment,
    not a duplicate of the already-carried row.** Ship this as its own row, named distinctly
    ("SOAHAC — Windsor site") so it is never confused with the Waterloo Wellington row at query
    time.
- **Catchment, per municipality:** Windsor (clinic); outreach explicitly reaches Caldwell First
  Nation (Leamington). No stated reach into the other seven county municipalities specifically —
  ship as Windsor + Caldwell FN, not "all nine."
- **Dated facts:** none.
- **already_carried:** SAME ORG carried elsewhere (Cambridge), **DIFFERENT SITE** — ship as new.

---

### W070 Brain Injury Association of Windsor Essex County (BIAWE)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — matches the established BIA-chapter pattern (Hamilton, London&Region, Dale,
     Niagara×2, Waterloo Wellington all already carried; Windsor-Essex genuinely missing).
  2. URLs — `biawe.com/` re-fetched, 200, 111,239 b; `/contact/` re-fetched, 200, 119,589 b.
  3. Catchment — Windsor Essex County, by name and page title.
  4. In-population — acquired brain injury, survivors and families, explicit.
  5. Contact — **confirmed live by my own re-fetch:** 1100 University Ave W, Windsor ON N9A 5S7,
     info@biawe.com, (519) 981-1329 — matches the pass-2 amendment exactly.
  6. Currency — not independently dated; site is live and content-bearing (~110 KB).
- **What moved:** Pass-1 had no contact info at all ("Not captured this pass" ×3). Pass-2's
  amendment supplied it; I independently re-confirm it live. Ship with full contact now populated.
- **Catchment, per municipality:** Windsor Essex County by name; no per-municipality breakdown
  found — full programme detail (support groups, etc.) is still a follow-up beyond contact.
- **Dated facts:** none.
- **already_carried:** confirmed NEW — genuinely the missing chapter in an established
  province-wide pattern this project already models five times over.

---

### W080 Rose City Riot (ParaSport club — wheelchair basketball)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — volunteer-run parasports club, founded by former LaSalle Lightning Wheelchair
     Basketball Team players — confirmed by my own re-fetch of `/about`.
  2. URLs — `rosecityriot.ca/about` re-fetched, 200, 35,899 b.
  3. Catchment — "Windsor and Essex County" (own meta description, confirmed).
  4. In-population — wheelchair basketball, physical-disability hook explicit; **note: membership
     is open to players with AND without physical disabilities** ("both with and without physical
     disabilities... self-propel is required") — an inclusive/mixed club, not disability-exclusive.
  5. Contact — **new, confirmed by my own fetch:** phone (519) 562-7100, found on `/about`.
  6. Currency — active Sept 2026 events calendar / news item present (per pass-2 amendment; the
     footer "© 2024" is stale relative to the actual content and should not be read as the
     currency signal).
- **What moved:** Pass-1 had existence + disability hook only. Pass-2's amendment (and my
  independent re-fetch, which confirms it verbatim) adds: contact phone, the come-and-try route
  ("attend a practice... Book a Demo"), the mixed-membership nuance, and better currency evidence.
  Confidence moves medium → high.
- **Catchment, per municipality:** Windsor and Essex County broadly; no municipality-level detail.
- **Dated facts:** none.
- **already_carried:** confirmed NEW.

---

### W081 Riverside Rangers (Special Rangers Program, RMHA)
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. Entity — Riverside Minor Hockey Association (RMHA) runs the program; real, confirmed live.
  2. URLs — `riversideminorhockey.ca/Articles/13940/RMHA_Special_Rangers_Program/` re-fetched,
     200, 42,124 b — confirms "Doug Rivard" and "Special Rangers" text live.
  3. Catchment — Windsor (Riverside); RMHA org-wide address N8S 1V9.
  4. In-population — **weak, confirmed weak by my own read of the full article text.** The
     program's own post reads, in full: *"Are you looking to join our Special Rangers Program? If
     so or if you'd like to learn more about our special rangers program, contact Doug Rivard...
     Registration will be ending soon."* No disability eligibility language anywhere in the org's
     own post — the "adaptive hockey" framing is entirely JMCC's rec-guide characterization, not
     RMHA's own words. This is the weakest candidate in the batch on test 4.
  5. Contact — Doug Rivard by email (address redacted by fetch tooling); RMHA office 519-944-0100.
  6. Currency — **better than pass-1 found:** my re-fetch shows the post is dated **Aug 22, 2026**
     ("News Article Aug 22, 2026 | Michael De Gasparo | 66 views") — current, not undated as
     pass-1 recorded.
- **What moved:** Currency evidence improves (dated Aug 22, 2026, found this pass). The
  disability-eligibility gap pass-1 flagged is confirmed, not resolved — I read the full article
  text and there is genuinely no eligibility statement.
- **Catchment, per municipality:** Windsor (Riverside).
- **Dated facts:** post dated 2026-08-22, current.
- **If SHIP-THIN:** ships on the strength of JMCC's own rec guide categorizing this as "Adaptive
  Hockey" (a second-hand but credible characterization from an already-trusted CTC's own resource
  list) plus a live, dated, real program — but the family-facing copy must not overstate the
  eligibility beyond "contact Doug Rivard to learn more," since RMHA's own words don't gate it.
- **already_carried:** confirmed NEW.

---

### W082 All Level CrossFit — Adaptive Inclusive Athlete Program
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. Entity — private gym, for-profit; clears the brief's caution on private businesses because
     the Adaptive Inclusive Athlete Program is a named, disability-specific service line, not
     incidental to a generic business.
  2. URLs — `alllevel.ca/` re-fetched, 200, 67,412 b — confirms "Adaptive Athlete" and "Adaptive
     Inclusive Athlete Program" as distinct nav items, live.
  3. Catchment — "Windsor/Essex area" (own site).
  4. In-population — named, dedicated programme; direct.
  5. Contact — **not resolved this pass either** — no phone number found in the static fetch (a
     "Get started" CTA suggests a form or booking widget, not a published number). Same gap
     pass-1 had.
  6. Currency — live, structured nav; not independently dated.
- **What moved:** Nothing — confirms pass-1's state exactly, including the same gap (no
  contact/fee/eligibility detail retrievable by static fetch).
- **Catchment, per municipality:** Windsor/Essex area, undifferentiated.
- **Dated facts:** none.
- **If SHIP-THIN:** ships on programme existence + name; family-facing copy should route to the
  site's own "Get started" contact flow rather than assert a phone number that was not found.
- **already_carried:** confirmed NEW.

---

### W083 Lola's Round Table
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — real, confirmed by my own re-fetch (`lolasroundtable.com`, one-word "Roundtable" in
     current branding vs. the register's two-word "Round Table" name — same org, see below).
  2. URLs — `lolasroundtable.com` re-fetched, 200, 150,394 b.
  3. Catchment — **sharper than pass-1 had:** physical address is 69 Talbot St N, **Town of
     Essex**, not "Windsor-Essex" generally as pass-1 inferred from the JMCC rec guide alone.
  4. In-population — **confirmed by my own re-fetch, verbatim:** "Lola's Roundtable provides group
     respite services for adults with disabilities... empower individuals with disabilities to
     reach their fullest potential." Broader than pass-1's "developmental disability" framing
     (which came from a stale meta description) — the current homepage language is general
     "adults with disabilities," not developmental-specific. Flag both datapoints; the current
     site text is the one to ship (2026-09 > 2025-12).
  5. Contact — **new, confirmed:** 69 Talbot St N, Essex, ON N8M 1A2, 519-999-8617.
  6. Currency — footer "© 2026 Lola's Roundtable" — confirmed live and current.
- **What moved:**
  - **Same-org merge (per pass-2's own flagged near-miss):** pass-2 nearly duplicated this
    candidate under the spelling "Lola's Roundtable" before catching, via extractor dry-run, that
    it is the same org as register's "Lola's Round Table" (W083). No separate row — one org, one
    row, contact/catchment/disability-hook all sharpened above.
  - Contact populated (was "Not captured this pass" three times over in pass-1).
  - Physical location narrowed Windsor-Essex → Town of Essex specifically.
- **Catchment, per municipality:** Town of Essex (physical site); wider Windsor-Essex catchment
  not itself confirmed on the pages read — the "Apply for Programs" application flow (which might
  state a residency test) was not opened. Ship Essex as the confirmed site, flag the wider draw
  as unconfirmed.
- **Dated facts:** none.
- **already_carried:** confirmed NEW.

---

### W085 LIFE Day Respite Program (Essex)
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. Entity — real, confirmed live.
  2. URLs — `lifedayrespite.ca/` re-fetched, 200, 96,556 b.
  3. Catchment — Essex (per its own listing on ASI's community page and program framing).
  4. In-population — **confirmed weak, exactly as pass-1 flagged.** My own re-fetch grepped the
     full page for "disabilit" / "special needs" / "exceptionalit" and found **zero matches on
     the org's own site.** The only text present is: "adults, 19 years or older... daily life
     experiences that will guide each person to their best ability." This is generic day-program
     language, not diagnosis-gated. The disability categorization rests entirely on JMCC's rec
     guide and ASI's community-page listing (two credible, already-trusted secondary sources), not
     on LIFE's own words.
  5. Contact — llalife@yahoo.com, 519-562-1682 (per ASI's listing; not independently found on
     LIFE's own site this pass — a genuine single-witness gap on contact specifically).
  6. Currency — live, content-bearing WordPress site.
- **What moved:** Nothing corrects pass-1 — I independently confirm the exact gap it flagged:
  read for exclusions, nothing excludes anyone; nothing explicitly gates on disability either.
- **Catchment, per municipality:** Essex (Town of Essex).
- **Dated facts:** none.
- **If SHIP-THIN:** ships on the strength of two independent third-party disability-resource
  listings categorizing it as adult disability day-respite; family-facing copy should not quote
  the org's own eligibility language as disability-specific since none was found.
- **already_carried:** confirmed NEW.

---

### W086 Transition Planning Windsor Essex
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — informational resource for developmental-disability transition planning; not a
     separately identified legal entity (likely CLEC-seeded, per pass-1).
  2. URLs — `transitionplanningwindsoressex.ca/` **redirects to** `planyourtransition.com/`,
     confirmed by my own re-fetch (`URL_EFFECTIVE:https://planyourtransition.com/`, 200,
     128,952 b). **This resolves pass-1's open item**: the canonical domain is
     `planyourtransition.com` — `transitionplanningwindsoressex.ca` is a redirect alias to it, not
     a separate independent site. Ship `planyourtransition.com` as the canonical URL.
  3. Catchment — Windsor-Essex, by name and both citing orgs (CL Essex, ASI).
  4. In-population — **confirmed:** title reads "For Youths With Developmental Disabilities"; body
     text "developmental disability. Siblings, extended families..." present live.
  5. Contact — not published in the fragment read; still an open item.
  6. Currency — not independently dated this pass.
- **What moved:** The canonical-URL question pass-1 flagged for a verifier is now answered: the
  two domains are the same site via redirect, not two independent corroborating sources as pass-1
  cautiously worded it — treat this as ONE witness (the site), corroborated by being CITED
  independently by two different local orgs (CL Essex, ASI), which is still a valid two-source
  corroboration on catchment/existence, just not on hosting.
- **Catchment, per municipality:** Windsor-Essex generally, no per-municipality breakdown.
- **Dated facts:** none.
- **already_carried:** confirmed NEW.

---

### W089 Learning Disabilities Association of Windsor-Essex County (LDAWE)
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. Entity — part of the province-wide LDA network (sister chapters already carried for London,
     Niagara, York-Simcoe, Ottawa-Carleton — confirmed via `grep`, none is Windsor-Essex).
  2. URLs — `ldawe.ca/` re-fetched, 200, 136,353 b; `/programs2/` re-fetched, 200, 120,382 b.
  3. Catchment — Windsor-Essex County (mission statement); not itemized by municipality.
  4. In-population — "assist children, youth, and adults with learning disabilities" — explicit
     diagnosis-based scope, confirmed live.
  5. Contact — (519) 252-7889, programs@ldawe.ca, 3640 Wells St Cottage 6 (Maryvale Campus, same
     block as Autism Services Inc. Cottage 2) — confirmed live.
  6. Currency — **confirmed the JS-gate pass-1 flagged, exactly:** my own re-fetch of
     `/programs2/` extracted its text and found only nav labels ("Programs / Parent Support Group
     / Thrive Coaching") — the actual program descriptions sit behind a "Jumbula" booking-widget
     iframe (`jumbula-widget`), not retrievable by static fetch. No page-level "last updated" date
     found either.
- **What moved:** Nothing corrects pass-1 — I independently reproduce the exact JS-rendering gap
  it flagged. This row genuinely needs a browser-tool re-pull to get real program descriptions
  before it can ship past SHIP-THIN.
- **Catchment, per municipality:** Windsor-Essex County generally.
- **Dated facts:** none.
- **already_carried:** confirmed NEW (catchment does not overlap any existing carried LDA chapter).

---

### W093 Windsor Ice Bullets (Sledge Hockey)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — member of the Ontario Sledge Hockey Association (OSHA), corroborated by
     parasportontario.ca and a dated CTV News feature (per pass-1).
  2. URLs — `parasportontario.ca/clubs/windsor-ice-bullets-sledge-hockey` re-fetched, 200,
     90,629 b — confirms "Windsor and the counties of Essex and Kent" live, verbatim.
  3. Catchment — Amherstburg (practices at Libro Centre); represents "the city of Windsor and the
     counties of Essex and Kent" — note **Kent County is outside this project's Windsor service
     area** (it is a separate service-system area); this club's catchment extends beyond
     Windsor-Essex, which does not disqualify it but should not be misread as an in-area-only club.
  4. In-population — sledge hockey, adaptive/para sport by design; "Any" disability type welcome.
  5. Contact — **independently re-confirmed dead domain:** `windsorsledgehockey.com` — my own
     `nslookup` returns **NXDOMAIN** ("Host windsorsledgehockey.com not found: 3(NXDOMAIN)"),
     matching pass-1's three-client finding exactly. This is a genuine, confirmed absence of a
     working primary domain, not a fetch-only false negative — corroborated across curl, `r.jina.ai`,
     WebFetch (pass-1) and DNS resolution directly (this pass).
  6. Currency — CTV News article dated March 6, 2026, independent and current-year.
- **What moved:** Nothing — confirms pass-1 exactly, including the dead-domain finding
  (re-verified via a fourth, independent method this pass: raw DNS lookup).
- **Catchment, per municipality:** Amherstburg (practice site); wider reach into Essex County and
  beyond (Kent County, outside this area).
- **Dated facts:** none.
- **already_carried:** confirmed NEW (existing "Islanders Sledge Hockey" row is York Region, a
  different club).

---

### W098 Community Support Centre of Essex County (CSC) — Day Services (55+ Adult Day Program)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — real; same host as CareLink (Phase A), operates from Belle River/Lakeshore and Essex.
  2. URLs — `communitysupportcentre.ca/wp-json/wp/v2/pages?slug=day-services` re-fetched, 200,
     14,314 b, JSON parses to one page object — confirms the WordPress REST-API workaround still
     works around the site's maintenance-mode splash. Content confirms "55+", "Cognitive
     stimulation" live.
  3. Catchment — **corrected per structural addendum rule 3**: pass-1 recorded "not enumerated on
     this page" and left it open. Per this area's standing rule, CSC's catchment is **Lakeshore,
     Tecumseh, Essex** (one of the four county community-support operators, not a general "Essex
     County" catchment) — ship with that catchment, not "not enumerated."
  4. In-population — "cognitive changes, mobility challenges... assistance with daily routines" —
     ages 55+, no stated upper bound, reaches into the 55–65 in-scope band; **not disability-gated,
     framed as a seniors' program with disability-relevant design.** This is a genuine scope
     judgment call: ship as SHIP-THIN-adjacent within the 55–65 band, not as a clean disability row.
  5. Contact — 519-728-1435, confirmed (matches CareLink/Meals-on-Wheels contact exactly, same org).
  6. Currency — JSON `modified: 2026-09-10T16:39:58` — 4 days before this sweep, strong currency.
- **What moved:**
  - **Structural catchment correction landed** (see test 3 above) — do not ship "not enumerated."
  - **Duplicate register row W125** ("Community Support Centre of Essex County (CSC)" — Meals on
    Wheels, `09_axes_b.md`) is the SAME organisation — fold, do not ship as a separate row. Author
    ONE CSC row enumerating its programme list (CareLink medical transport, Meals on Wheels, Day
    Services) per addendum rule 7.
  - **New service line found by a later pass, not yet folded anywhere:** the Town of Tecumseh's
    Snow Angels program (voluntary snow-removal for "eligible seniors and persons with physical
    disabilities") is **transitioning to CSC** for coordination as of this sweep (2026-09-14,
    registration mechanics not yet finalized). This is Tecumseh-specific; whether CSC extends it
    to Lakeshore/Essex is unconfirmed. Recommend landing this as a fourth CSC service line (or a
    standalone stub cross-referencing CSC) rather than losing it again — the critic's L1 finding
    was that corrections like this one have a 0/9 landing rate; this verdict is the landing.
- **Catchment, per municipality:** Lakeshore, Tecumseh, Essex (the four-operator model; NOT
  Amherstburg/LaSalle [ACS], NOT Leamington/Kingsville/Wheatley [SECC], NOT Windsor [VON]).
- **Dated facts:** Tecumseh Snow Angels transition is explicitly in-progress — flag for an early
  freshness re-check, not a one-time verify.
- **already_carried:** NOT carried in `data/` (confirmed); carried twice over in the register
  (W098, W125) as separate rows for the same org — fold at authoring time.

---

### W102 Caldwell First Nation Employment & Training (ISETP)
- **VERDICT:** REJECT
- **Six tests:**
  1. Entity — real, confirmed live (`caldwellfirstnation.ca/employment--training.html`, 200,
     re-fetched, "Molly Jakob" and the free-to-general-public language both present).
  2. URLs — live, 200.
  3. Catchment — Leamington (band office); explicitly open to the general public for the
     free job-search stream.
  4. In-population — **fails.** My own re-fetch confirms: no disability language anywhere on the
     page — general employment/skills-training program, funding streams gated on Caldwell
     membership, not disability.
  5. Contact — real, named staff, confirmed.
  6. Currency — live, named current staff person.
- **What moved:** Nothing — confirms pass-1's own honest flag exactly.
- **Catchment:** Leamington.
- **If REJECT:** No disability hook found on the page itself or anywhere cited. Per this project's
  standing rule that generic income/employment programs are routing knowledge, not rows, absent a
  disability-specific angle — this does not ship as a register row. (It remains useful background
  for the First-Nations-spine question the addendum separately asks about, which is answered: no
  OW exemption, per structural addendum #10 — this employment service is a distinct, non-OW
  program and doesn't change that answer.)

---

### W103 Caldwell First Nation Housing Department
- **VERDICT:** REJECT
- **Six tests:**
  1. Entity — real, confirmed live (`caldwellfirstnation.ca/housing-department.html`, 200,
     re-fetched, "Heather Gilliland" and "936-1047" present).
  2. URLs — live, 200.
  3. Catchment — Leamington (band office); rental applications for Caldwell members.
  4. In-population — **fails.** My own re-fetch found no accessible-unit or disability-priority
     language anywhere on the public page — generic on-reserve rental housing intake.
  5. Contact — Heather Gilliland, Housing Coordinator, (226) 936-1047 — confirmed live.
  6. Currency — named current staff, live.
- **What moved:** Nothing — confirms pass-1's own honest flag exactly.
- **Catchment:** Leamington.
- **If REJECT:** No disability hook on the public page (the linked rental application PDF itself
  was not opened by pass-1 or this pass — if a future pass opens it and finds an
  accessible-unit/priority clause, this should be revisited, but as written it does not clear
  test 4).

---

### W123 UHC — Hub of Opportunities Food Bank (West Windsor satellite at ALSO)
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. Entity — UHC (Unemployed Help Centre), charity since 1977; real, well-established.
  2. URLs — `uhc.ca/food-bank/` re-fetched, 200, 225,228 b — confirms "Assisted Living
     Southwestern Ontario", "By Appointment Only", "West Windsor" all live, verbatim.
  3. Catchment — West Windsor (co-located at ALSO, 1100 University Ave W); UHC's other sites also
     cover Belle River (Lakeshore) and central Windsor.
  4. In-population — **inferential, not stated.** As pass-1 flagged, UHC's own page does not use
     the word "disability" for this slot — the hook is structural: co-location inside a
     physical-disability agency (ALSO), appointment-only rather than the general walk-up model.
     Ship with that inference explicit, not as a stated eligibility gate.
  5. Contact — UHC main 519-944-4900; ALSO's own site address/phone for the West Windsor slot.
  6. Currency — healthline record "Last Updated: December 22, 2025"; UHC page live and current.
- **What moved:** Nothing corrects pass-1 — I confirm its own flagged uncertainty exactly (a real,
  structural accessibility accommodation, not an explicitly disability-gated program). A phone
  call to confirm whether the ALSO slot is disability-restricted or simply an additional
  accessible pickup point remains the open item.
- **Catchment, per municipality:** Windsor (West Windsor specifically for this slot); UHC's wider
  network also reaches Lakeshore (Belle River) and central Windsor.
- **Dated facts:** none.
- **already_carried:** confirmed NEW.

---

### W124 Victorian Order of Nurses (VON) — Windsor-Essex — Meals on Wheels
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — VON Canada, a well-established national charity; Windsor-Essex branch.
  2. URLs — `eriestclairhealthline.ca/displayService.aspx?id=41255` re-fetched, 200, 67,897 b,
     confirms "Windsor and Essex County" and "adults with disabilities" both present live.
     **VON's own first-party Windsor-Essex page was still not located this pass** (I did not
     re-attempt the two guessed URLs pass-1 tried and got 404s on — a different URL pattern
     likely exists on `von.ca` but was not found this pass either).
  3. Catchment — "Windsor and Essex County" (healthline record verbatim) — all nine by inference,
     no explicit Pelee statement.
  4. In-population — **confirmed, this is the load-bearing clause**: healthline record states
     "Supports for older adults, AND adults with disabilities" — explicitly clears the
     seniors-only exclusion this axis requires.
  5. Contact — 4520 Rhodes Dr Suite 400, Windsor; 519-254-4866 / 1-866-354-4866 — from the
     healthline record only (single witness on contact, not independently re-confirmed on a VON
     first-party page).
  6. Currency — healthline record "Last Updated: September 19, 2025" — about a year old at sweep
     date, within a normal freshness window but worth noting is the only currency evidence.
- **What moved:** Nothing corrects pass-1 — I confirm its own flagged limitation exactly (single
  witness; VON's own page never located). Cost/fee also remains unpublished on the record loaded.
  Ship as SHIP-WITH-CORRECTION: the correction is the explicit flag that this stays single-witness
  until VON's own page is found — not a "clean SHIP."
- **Catchment, per municipality:** Windsor and Essex County (all nine by inference); no explicit
  Pelee statement, so do not assert Pelee.
- **Dated facts:** none.
- **already_carried:** confirmed genuinely NEW for this area (VON is carried for Hamilton and
  Middlesex-Elgin only — completely separate branches/rows).

---

### W126 JMCC Summer Day Camp
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. Entity — JMCC's own on-site summer camp for its clients; JMCC itself is unimpeachably current
     (already verified above, W046).
  2. URLs — `jmccentre.ca/jmcc-summer-camp-information/` re-fetched, 200, 249,168 b.
  3. Catchment — Windsor (JMCC's own site, 3945 Matchett Road); draws from JMCC's Windsor-Essex
     client base — must already be a JMCC client (prerequisite).
  4. In-population — "JMCC clients between the ages of 6 and 18... present with a physical
     disability and are unable to attend community programs due to their high physical and
     medical needs" — direct, confirmed live via my own re-fetch.
  5. Contact — Melissa Veresuk, 519-252-7281 ext. 249 — the extension is unconfirmed current
     (2018-dated page, not independently re-verified this pass beyond the page itself).
  6. Currency — **⚠ confirmed stale, exactly as pass-1's most important flag warned.** My own
     re-fetch grepped the live page and found **"2018" and "275.00" still present verbatim in the
     body text today (2026-09-14)**, despite the page's schema.org metadata claiming a 2025
     modification date. This is precisely the "template touch is not a content refresh" trap the
     finder brief warns about, and I independently reproduce it.
- **What moved:** Nothing corrects pass-1's central finding — I confirm it directly: the 2018
  pricing is STILL live on the page today, 8 years stale. **Dated-facts rule applies: do NOT ship
  the 2018 dollar figures as current pricing** (Camp 1/2 $275, Camp 3 $245). Ship the program's
  existence, eligibility text, and JMCC's main contact (519-252-7281) as current (JMCC itself is
  solid); flag fees and the specific ext. 249 contact as unconfirmed-current, needing a phone call
  before Phase B publishes a dollar figure.
- **Catchment, per municipality:** Windsor (camp site); draws JMCC clients Windsor-Essex-wide.
- **Dated facts:** the 2018 fee schedule reads as CURRENT text on a page with a misleading 2025
  metadata date — this is exactly the dated-fact trap the W1 brief warns about; do not ship as if
  true today.
- **already_carried:** JMCC itself NEW (see W046); this specific camp program is NEW depth under
  it, ship once JMCC's parent row exists.

---

### W130 Alzheimer Society of Windsor & Essex County (young-onset dementia)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — chapter of the Alzheimer Society of Ontario; real, confirmed.
  2. URLs — `alzheimer.ca/windsoressex/en/help-support/programs-services` re-fetched, 200,
     93,348 b; confirms "Adult Day Program", "First Link", "young onset" all present live.
  3. Catchment — Windsor and Essex County (office in Windsor).
  4. In-population — **confirmed, my own re-fetch found no 65+ gate or seniors-only exclusion
     language anywhere on the page**, matching pass-1's read. "Young onset" is named explicitly
     on the page (confirming the program serves people diagnosed before 65, squarely in this
     project's ≤65 population bound) but there is no quoted sentence saying "we serve any age" —
     this remains an absence-of-restriction finding, not a directly quoted inclusion.
  5. Contact — 519-974-2220, generalinformation@aswecare.com, 2135 Richmond St — confirmed.
  6. Currency — live program-services page with a current program list.
- **What moved:** Nothing — confirms pass-1's own honest framing exactly (absence-of-restriction,
  not a quoted inclusion). Ship narrowly scoped to the young-onset-dementia population this
  project's V1 population bounds actually cover (≤65) — do NOT broaden this row's framing to a
  general seniors' Alzheimer resource, since seniors 65+ are explicitly out of V1 scope per this
  project's population bounds. The candidate's own name framing ("young-onset dementia only —
  verify 65+ exclusion honoured") is the correct ship framing.
- **Catchment, per municipality:** Windsor and Essex County; no per-municipality detail.
- **Dated facts:** none.
- **already_carried:** confirmed NEW — first Alzheimer Society row in the project.

---

### W140 Victim Services of Windsor and Essex County
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — Ontario's Victim/Witness Assistance Program network; charity; real.
  2. URLs — `vswec.ca/victim-quick-response-program/` re-fetched, 200, 60,310 b.
  3. Catchment — Windsor, Amherstburg, Essex, Kingsville, LaSalle, Lakeshore, Leamington,
     Tecumseh, Pelee — per the org's own name/address (Essex, ON); no explicit per-municipality
     breakdown, ship as "Windsor-Essex."
  4. In-population — **the correction lands here.** My own re-fetch confirms pass-1's flag: I
     grepped the live VQRP+ page for "disab" and found **zero matches**. The funded-expense list
     actually present, verbatim: "counselling, home safety repairs, emergency accommodation, crime
     scene cleanup, transportation, and funeral assistance." **The "aids for victims with
     disabilities" claim (originally a third-party search snippet) is NOT corroborated first-party
     on vswec.ca's own page** — do not ship that specific clause as a confirmed disability benefit
     until the provincial VQRP+ programme page itself is read. The org clears the bar on the
     existing pattern (Victim Services rows already carried for Niagara and Waterloo per this
     project's convention) but this row's specific disability angle needs re-verification.
  5. Contact — (519) 723-2711, toll-free 1-888-732-6228 — confirmed live.
  6. Currency — live intake page, no explicit "last updated" date found.
- **What moved:** The disability-hook claim moves from "asserted" (pass-1's rationale) to
  "unconfirmed, actively checked and not found" (this pass's direct re-fetch and grep). Ship the
  general crisis-response/VQRP+ service (it matches an established row-type for this project) but
  strip the specific disability-aids claim pending the provincial page.
- **Catchment, per municipality:** all nine by inference (org address in Essex, ON; "the crime
  must have occurred in Ontario").
- **Dated facts:** none.
- **already_carried:** confirmed NEW for this area; matches the established Victim Services
  row-type (Niagara, Waterloo already carried).

---

### W141 CMHA Windsor-Essex County Branch — Justice Program Services
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — CMHA, Windsor-Essex County Branch; real, well-established.
  2. URLs — `windsoressex.cmha.ca/programs/justice-support-services/` re-fetched, 200, 84,578 b —
     confirms "Court Support", "Justice Case Management" live.
  3. Catchment — "within Windsor Essex County" / "Windsor and Essex County" per the program page —
     all nine by the org's own words, no per-municipality breakdown.
  4. In-population — Court Support Services (18+, mental illness, diagnosis not required);
     Justice Case Management (16+, at-risk of justice involvement, tied to mental-illness mandate)
     — mental illness is an in-scope disability category for this project.
  5. Contact — 519-255-9940 ext. 249 (CMHA Coordinated Access) — confirmed.
  6. Currency — **confirmed stale, matching pass-1's flag:** my own re-fetch found "2022" present
     on the page — the "Last updated December 7, 2022" claim was not disproven, i.e. this page
     genuinely appears not to have been refreshed in ~4 years at sweep date. A 2024-dated PDF
     brochure exists (per pass-1's search results) but was not opened by pass-1 or this pass.
- **What moved:** Nothing corrects the currency flag — I independently confirm the 2022 date is
  still present. This is a genuine freshness gap, not a confirmed-stale program (the org itself is
  clearly active; only this specific page's refresh cycle is in question). Ship with the currency
  flag explicit; recommend an early freshness re-check (open the 2024 PDF) rather than treating
  this as settled.
- **Catchment, per municipality:** all nine (Windsor Essex County, own words).
- **Dated facts:** page dated Dec 7, 2022 — flag as a currency gap needing re-check, not
  disqualifying on its own since CMHA as an org is unquestionably still operating.
- **already_carried:** confirmed NOT a duplicate of the already-carried RSA Dual Diagnosis Justice
  Case Management row (DSO-gated, Sarnia+Essex) — this is a separate, MH-mandate, non-DSO CMHA
  branch delivery. Genuinely NEW.

---

### W150 New Day — Leaders of Today
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. Entity — a self-advocacy group operating under/through Community Living Essex County (CLEC).
  2. URLs — re-fetched via the same WordPress REST-API workaround pass-2 used
     (`communitylivingessex.org/wp-json/wp/v2/pages?slug=new-day-leaders-of-today`), 200, 44,250 b
     — confirms "self-advocacy" and "BILL OF RIGHTS" both present live.
  3. Catchment — Essex County (CLEC's catchment).
  4. In-population — "people with intellectual disabilities who receive supports from Community
     Living Essex County" — explicit, but **gated on pre-existing CLEC client status**, not open
     community intake. This is a programme of CLEC, not a standalone service door.
  5. Contact — 519-776-6483 ext 267, newday@communitylivingessex.org — confirmed live.
  6. Currency — not independently dated.
- **What moved:** Nothing new — confirms the pass-2 write-up exactly.
- **Catchment, per municipality:** Essex County (CLEC's catchment; CLEC itself is register row
  W041, not in this batch — confirm its own carriage status before authoring).
- **Dated facts:** none.
- **If SHIP-THIN:** recommend authoring as a named programme LINE under Community Living Essex
  County's own row (once that row exists — it is not in this batch) rather than a fully
  independent local_resources row, since membership requires pre-existing CLEC client status.
  Flagging for the orchestrator: **W041 (CLEC) status should be checked before W150 is finalized.**
- **already_carried:** confirmed NEW as a named service line; parent org (CLEC, W041) is this
  wave's pool, not yet confirmed in `data/`.

---

### W154 Brentwood Recovery Home
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. Entity — Windsor non-profit charity, named as an H4 partner in the City's 2024 Housing and
     Homelessness Annual Report; confirmed via its own site.
  2. URLs — `brentwoodrecovery.com/` re-fetched, 200, 177,558 b.
  3. Catchment — Windsor (facility location); broader intake catchment not confirmed.
  4. In-population — addiction/substance-use disorder, co-occurring mental health — consistent
     with this project's existing treatment of CMHA and other mental-health/addiction bodies as
     in-scope.
  5. Contact — **new, found by my own re-fetch:** two phone numbers present on the site,
     519-253-2441 and 519-258-2095 (pass-1 had captured neither — flagged "not captured this
     session, time cap"). Neither is independently labeled as the specific intake line — a
     verifier should confirm which is the family-facing number before publishing (per the brief's
     "read the label" caution on phone numbers).
  6. Currency — live, in-nav site with a dated 2026 fundraising event ("Golf Tournament 2026").
- **What moved:** Contact information found where pass-1 had none — but the label/purpose of each
  number is still unconfirmed, so this stays SHIP-THIN rather than moving to a clean SHIP.
- **Catchment, per municipality:** Windsor (facility); intake catchment beyond Windsor not stated.
- **Dated facts:** none.
- **already_carried:** confirmed NEW.

---

### W157 Substance Supports in Neighbourhoods Accessed through Police Partnerships (SSNAPP)
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. Entity — City of Windsor / WECHU / WPS / OPP partnership; real, confirmed.
  2. URLs — `citywindsor.ca/.../ssnapp` re-fetched, 200, 52,602 b — confirms "Leamington",
     "Essex", "naloxone" all live.
  3. Catchment — Neighbourhood Safety Plans specifically published for Leamington and the Town of
     Essex; the umbrella initiative and video series are Windsor-Essex-wide.
  4. In-population — mental-health and substance-use crisis recognition/response training for
     residents — direct, confirmed.
  5. Contact — routed through City of Windsor Social Services (311); no dedicated SSNAPP number.
  6. Currency — live page, reachable today, no stale-content banner.
- **What moved:** Nothing — confirms pass-1 exactly. This is an informational/training resource,
  not an intake program — ships as such, not as a service with a phone-in door.
- **Catchment, per municipality:** Leamington and Town of Essex have named Neighbourhood Safety
  Plans; the umbrella initiative and video series are area-wide.
- **Dated facts:** none.
- **already_carried:** confirmed NEW.

---

### W171 Windsor Regional Hospital HIV Care Program (Tecumseh Byng Program)
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. Entity — Windsor Regional Hospital; real, well-established institution.
  2. URLs — `wrh.on.ca/HIVCareProgram` re-fetched, 200, 158,121 b — confirms "254-6115" and
     "TecumsehByng" present live.
  3. Catchment — Windsor (10-1275 Walker Road); WRH is presumptively Windsor-Essex-wide (inference
     from being the region's hospital system, not an explicit boundary statement).
  4. In-population — **moderate/ambiguous, and one supporting claim does NOT check out.** I
     `grep`-checked `data/local_resources.csv` and `data/programs.csv` for "sickle cell" —
     **zero hits.** Pass-1's rationale asserted this row is "parallel to how this project already
     carries the Sickle Cell Disease Program (WRH)" — **that precedent does not exist in `data/`.**
     This is a genuine correction: the disability-relevance argument rests on an unconfirmed
     analogy, not an established project convention. HIV/AIDS care is not itself framed as a
     disability service anywhere on WRH's own page — ship this as a general chronic-condition
     clinic with disability-relevance flagged as a scope QUESTION for the orchestrator to rule on
     explicitly, not as a settled disability row.
  5. Contact — (519) 254-6115, 10-1275 Walker Road — confirmed live.
  6. Currency — live fetch confirmed today.
- **What moved:** The "already carries the Sickle Cell Disease Program" precedent claim is
  **refuted** — no such row exists in `data/`. This weakens the case for shipping this row as
  confidently disability-relevant as pass-1's rationale implied.
- **Catchment, per municipality:** Windsor (clinic address); presumptive Windsor-Essex-wide reach.
- **Dated facts:** none.
- **already_carried:** confirmed NEW; no HIV-related row anywhere in `data/`.

---

### W172 HDGH Toldo Outpatient Rehabilitation Centre
- **VERDICT:** SHIP
- **Six tests:**
  1. Entity — Hôtel-Dieu Grace Healthcare (HDGH); real, well-established.
  2. URLs — `hdgh.org/OutpatientRehab` re-fetched, 200, 129,263 b — confirms "OHIP card",
     "Referral", "without direct costs" all live.
  3. Catchment — Windsor (1453 Prince Rd.); regional rehab-centre framing implies Windsor-Essex,
     not explicitly stated as a boundary.
  4. In-population — strong: functional/neurological rehabilitation for disabling conditions;
     explicit exclusion clause (not for those already covered by community/auto-insurance/
     WSIB/government-funded services, or those merely maintaining function) — a real,
     family-relevant exclusion, correctly captured.
  5. Contact — 519.257.5207, 1453 Prince Rd, hours confirmed live.
  6. Currency — live fetch confirmed today, no stale-content markers.
- **What moved:** Nothing — right as written. SHIP.
- **Catchment, per municipality:** Windsor (site); presumptive regional reach.
- **Dated facts:** none.
- **already_carried:** confirmed NEW.

---

### W173 HDGH Rehabilitation Outreach Team (community stroke rehabilitation)
- **VERDICT:** SHIP
- **Six tests:**
  1. Entity — Hôtel-Dieu Grace Healthcare (HDGH); real.
  2. URLs — `hdgh.org/rehaboutreach` re-fetched, 200, 124,305 b — confirms "physician or nurse
     practitioner", "Tecumseh", "stroke" all live.
  3. Catchment — delivered from Tayfour Campus (Windsor) AND HDGH Bob Probert Tecumseh Campus —
     reaches at least Windsor and Tecumseh.
  4. In-population — stroke rehabilitation, strong disability relevance, confirmed.
  5. Contact — 519.257.5111 ext. 75116; two campus addresses confirmed live.
  6. Currency — live fetch confirmed today.
- **What moved:** Nothing — right as written. SHIP. Note the referral restriction (physician/NP
  only, no self-referral) — a real access-mechanism fact, correctly captured, not a barrier that
  disqualifies the row but one a family should know before calling.
- **Catchment, per municipality:** Windsor and Tecumseh (two named campuses); wider Windsor-Essex
  framing is implied, not explicit.
- **Dated facts:** none.
- **already_carried:** confirmed NEW.

---

### W186 Crown Accessible Medical Transportation
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — private business (not a charity), real, well-established.
  2. URLs — `crownaccessible.com/` re-fetched, 200, 132,808 b; `/services/` re-fetched, 200,
     130,360 b.
  3. Catchment — Windsor (University neighbourhood, head office); healthline: "Windsor"; own site:
     "Windsor, Ontario and surrounding areas throughout Canada" for long-distance transport.
  4. In-population — "help transport infirm or disabled people safely and comfortably" (own
     site); "Fully equipped wheel chair accessible vans" (healthline) — direct, not age-gated.
  5. Contact — 519-977-0666 (toll-free 1-855-977-0666), 1329 Crawford Ave — confirmed live.
  6. Currency — healthline "last completely updated September 8, 2025"; own-site copyright 2026.
- **What moved — this is the critic's flagged un-landed correction (L1), and I am landing it
  myself, independently confirmed:** pass-2's amendment states Crown offers ODSP direct billing;
  the register's `cost` field still read "Not published on either source — private-pay, fee not
  stated." **My own re-fetch of `/services/` confirms, verbatim, live today:**
  > "WE OFFER DIRECT BILLING FOR MEDICAL TRIPS FOR THE ONTARIO DISABILITY SUPPORT PROGRAM (ODSP),
  > VETERANS AFFAIRS, INSURANCE COMPANIES (WITH SOME RESTRICTIONS), ONTARIO WORKS AND MANY OTHER
  > ORGANIZATIONS."
  Ship `cost`/`route` as: **direct billing available to ODSP, Veterans Affairs, insurance (with
  restrictions), and Ontario Works — not purely private-pay as the register currently states.**
  Specific dollar fee amounts are still not published anywhere on the site — that gap stands.
- **Catchment, per municipality:** Windsor (head office); serves Windsor-Essex and beyond for
  long-distance trips, per own site.
- **Dated facts:** none.
- **already_carried:** confirmed NEW.

---

### W188 Bryerswood Youth Camp Optimist Club
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — registered charity; real, well-established ("The Premier Youth Camp of Essex
     County").
  2. URLs — `bryerswood.com/` re-fetched, 200, 183,101 b — confirms both quotes below live.
  3. Catchment — Amherstburg (McGregor site, 6480 Texas Rd); explicitly serves "the youth of
     Windsor, Essex County and Chatham Kent" (Chatham-Kent is outside this project's area).
  4. In-population — **THIN/MIXED, and BOTH sides must ship together, per the amendment's own
     explicit instruction, which I independently re-confirm live:**
     > "Accessible To All" (homepage badge) — **AND, on the same homepage:**
     > "Please help us renovate the Activity Centre so that it can be made accessible. We require
     > insulation, a heating system and modifications to the building, both to the interior and
     > the exterior so that all can access the building and enjoy the use of it."
     A $150,000 OTF CI-Capital grant (2023–2024, `population_served`="People living with
     disabilities") independently corroborates the accessibility work is externally recognised,
     not just marketing copy — but the org's OWN words admit the building is not yet accessible
     today. **Do not ship "Accessible To All" as a standalone fact — it must travel with the
     fundraising-appeal quote**, or a family is told the site is barrier-free when it is not.
  5. Contact — 519-726-6266, info@bryerswood.com, 6480 Texas Rd McGregor — confirmed live.
  6. Currency — "7 weeks of Summer Camp in 2026" confirmed live — currently operating.
- **What moved:** The register-duplicate (W223, programme-list depth) is folded here — no separate
  row. The both-sides-together instruction from `14_pass3_thin_axes_hunt.md` is the load-bearing
  correction and I independently re-verify both quotes live on the same page today.
- **Catchment, per municipality:** Amherstburg (McGregor); draws from Windsor, Essex County, and
  Chatham-Kent (outside this area).
- **Dated facts:** the accessibility renovation is an ACTIVE, unfinished fundraising appeal as of
  today — do not phrase as already complete.
- **already_carried:** confirmed NEW.

---

### W191 Chasing Hazel Foundation
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. Entity — Down syndrome inclusion/advocacy charity; real, confirmed live.
  2. URLs — `chasinghazelfoundation.org/` re-fetched, 200, 104,602 b.
  3. Catchment — **genuinely unconfirmed, and I confirm the gap independently.** My own re-fetch of
     the homepage found no "Windsor" or "Essex" text anywhere in the visible content. The
     Windsor-Essex placement rests entirely on a THIRD-PARTY listing (Up About Down's
     community-partners page), never independently re-confirmed by any pass including this one.
     This is a real weakness on test 3 (documented catchment) — the org's own words are silent.
  4. In-population — "Support individuals with Down syndrome" — explicit and central, confirmed
     live.
  5. Contact — no phone/address found anywhere on the site; contact form and social media only —
     confirmed, matches pass-2's finding exactly (I did not find additional contact detail either).
  6. Currency — footer "© 2026, Chasing Hazel Foundation" — confirmed live and current.
- **What moved:** Nothing — confirms pass-2's finding exactly, including the catchment gap.
- **Catchment, per municipality:** **UNCONFIRMED.** Ship with catchment explicitly flagged as
  "plausibly Windsor-Essex per a third-party partner listing, not confirmed on the org's own
  site" — do not assert it as a documented fact to a family.
- **Dated facts:** none.
- **already_carried:** confirmed NEW.

---

### W192 Sharing A Purpose (SAP)
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. Entity — support-services charity for adults with exceptionalities; real, confirmed live
     (my re-fetch: 260,591 b, larger than the register's earlier note, consistent with real,
     content-bearing pages).
  2. URLs — `sharingapurpose.com/` re-fetched, 200, 260,591 b.
  3. Catchment — Windsor address (3050 Jefferson Blvd) found only in embedded schema.org
     structured data, not in visible body text; the org's own "Our Vision" text claims "across
     Canada" (aspirational framing) — the Make-It-Happen Benefit and daily workshop model read as
     a single physical-site program, likely Windsor-local in actual delivery despite the
     national-framed vision statement. No explicit "Windsor-Essex" sentence found in visible text.
  4. In-population — "Support Services and Charity for Individuals with Exceptionalities
     (Disabilities)" — explicit and central, confirmed live.
  5. Contact — 519-819-8274; sap.gabrielle@outlook.com / sapcharity@outlook.com (both
     personal-looking outlook.com addresses for a registered charity — worth a verifier note, not
     itself disqualifying).
  6. Currency — footer "Copyright © 2026 Sharing A Purpose" — confirmed live and current.
- **What moved:** Nothing — confirms pass-2's finding exactly.
- **Catchment, per municipality:** Windsor (address from structured data only) — ship with the
  same explicit caveat as W191: catchment is inferred, not stated in visible text.
- **Dated facts:** none.
- **already_carried:** confirmed NEW.

---

### W198 RCC In-Home Child and Family Services
- **VERDICT:** SHIP
- **Six tests:**
  1. Entity — RCC / Hôtel-Dieu Grace Healthcare; real.
  2. URLs — `rcc.hdgh.org/intensive-treatment-children-6-12-years` re-fetched, 200, 51,084 b —
     confirms "6-12", "coping strategies", "challenging behaviours" all live.
  3. Catchment — Windsor (RCC site); regional delivery per RCC's general catchment.
  4. In-population — mental-health/behavioural relevance for children/youth, confirmed direct.
  5. Contact — 519-257-KIDS (5437), 3901 Connaught Ave — confirmed.
  6. Currency — not independently re-dated this pass (sitemap lastmod not re-checked); page itself
     is live and unremarkable.
- **What moved:** Nothing — right as written. SHIP.
- **Catchment, per municipality:** Windsor.
- **Dated facts:** none.
- **already_carried:** confirmed NEW.

---

### W201 RCC Counselling Services (Ages 6 to 12)
- **VERDICT:** SHIP
- **Six tests:**
  1. Entity — RCC/HDGH; real.
  2. URLs — `rcc.hdgh.org/counselling-and-therapy` re-fetched, 200, 49,647 b — confirms "stress,
     anxiety, trauma" and "6 to 12" live.
  3. Catchment — Windsor.
  4. In-population — mental-health treatment for anxiety/trauma — in-population, confirmed.
  5. Contact — 519-257-KIDS (5437), 3901 Connaught Ave.
  6. Currency — not independently re-dated this pass.
- **What moved:** Nothing — right as written. SHIP.
- **Catchment, per municipality:** Windsor.
- **Dated facts:** none.
- **already_carried:** confirmed NEW.

---

### W203 RCC Developmental Disability Services (Ages 6-17)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — RCC/HDGH; real.
  2. URLs — `rcc.hdgh.org/developmental-services` re-fetched, 200, 54,010 b.
  3. Catchment — Windsor (site); RCC's general regional catchment, not separately restated for
     this specific line.
  4. In-population — "children, youth, and their families with a developmental disability and
     behavioural or mental health concerns" — direct.
  5. Contact — 519-257-KIDS (5437), 3901 Connaught Ave.
  6. Currency — not independently re-dated this pass.
- **What moved:** **The pass-1 flag ("verifier: confirm this is not a duplicate/paraphrase of the
  already-carried ASD Services row before folding in") is resolved — I pulled the actual page text
  myself:**
  > "Developmental Disability Services – Ages 6-17: We provide services for children, youth, and
  > their families with a developmental disability and behavioural or mental health concerns...
  > Autism Spectrum Disorder (ASD) Services – Ages 6-17: We help children and youth with Autism
  > Spectrum Disorder (ASD) and their families..."
  These are two **distinct, adjacently-headed** programme lines on the same page, targeting
  different (mostly non-overlapping) diagnostic populations — developmental disability generally
  vs. ASD specifically. **This is a genuine second sub-programme, not a duplicate.** Ship as a
  separate row. Note for the record: both entries use near-identical boilerplate description text
  ("individual and parent mediated services... promote development and support mental health
  needs") — a real observation about the source's own templated copy, not a reason to doubt
  distinctness (the eligibility-defining first sentence differs; the templated second sentence
  does not).
- **Catchment, per municipality:** Windsor.
- **Dated facts:** none.
- **already_carried:** confirmed NEW; genuinely distinct from any already-carried ASD row.

---

### W204 Ontario Health atHome School Health Support Services (Erie St. Clair)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — Ontario Health atHome, provincial agency, Erie St. Clair regional delivery; real.
  2. URLs — `ontariohealthathome.ca/community-care/school-supports/school-support-services/`
     re-fetched, 200, 103,261 b — confirms "Education Act" and "principal or special education"
     both live.
  3. Catchment — not stated by municipality; body text is a province-wide template with no
     Windsor-specific paragraph — delivered through the Erie St. Clair regional office structure.
  4. In-population — "Access to education for students with complex health problems and
     disabilities... developmental delays" — explicit, direct.
  5. Contact — 1-833-515-1234 main toll-free; no Windsor-specific branch address found (postal-code
     JS lookup tool, not statically fetchable).
  6. Currency — live fetch confirmed today, no explicit date stamp on the page itself.
- **What moved:** Confirms pass-2's finding exactly on the named row (W204, School Health Support
  Services). **Flag for the orchestrator: the same finder file (`13_pass2_index_snowball.md`)
  wrote up THREE MORE Ontario Health atHome — Erie St. Clair sub-programmes that are NOT this
  batch's `cand_id` and appear to have no register row of their own** — "Ontario Health atHome —
  Erie St. Clair" (the parent access point), "Adult Day Programs", and "Supportive Housing." These
  match an established pattern this project already carries for six other regions (HNHB, NSM,
  Toronto, York/south Simcoe, Peel/Halton, Champlain) — confirmed genuinely missing for Erie St.
  Clair via `grep -i "ontario health athome" data/*.csv`. These are real, well-evidenced,
  pattern-matching candidates that risk falling through the same ingest gap the critic's L3/L4
  findings describe (a finished write-up with no register row) — **naming them here so they are
  not lost**, though they are not this row's to verdict since they carry no `cand_id`.
- **Catchment, per municipality:** not stated by municipality; Erie St. Clair region (Windsor-Essex
  + Chatham-Kent + Sarnia-Lambton).
- **Dated facts:** none.
- **already_carried:** confirmed NEW for Erie St. Clair, following an established six-region
  pattern.

---

### W206 One Stop Talk (Windsor-Essex / HDGH-RCC delivery)
- **VERDICT:** EDIT loc_one_stop_talk
- **Six tests:**
  1. Entity — One Stop Talk, registered charity (Charity Registration No. 87040 9489 RR0001);
     real, province-wide.
  2. URLs — `onestoptalk.ca/` re-fetched, 200, 53,393 b — confirms "onestoptalk" branding live.
  3. Catchment — province-wide service; the Windsor-Essex-specific access route is via
     WEConnectKids/HDGH-RCC, per the finder's own page fetch.
  4. In-population — mental-health crisis/same-day-therapy access for children/youth under 18 —
     in-population, confirmed.
  5. Contact — 1-855-416-8255, communications@onestoptalk.ca.
  6. Currency — footer "© 2026 One Stop Talk" — confirmed live and current.
- **What moved:** Confirmed by `grep -i "one_stop_talk\|onestoptalk" data/local_resources.csv
  data/programs.csv`: **`loc_one_stop_talk` is already carried, currently documented as "Halton
  delivery: ROCK and Woodview."** This is the SAME province-wide programme with a SECOND regional
  delivery partner for Windsor-Essex (WEConnectKids/HDGH-RCC) — **do not ship as a new row.** Per
  the addendum's "check a carried body's CATCHMENT, not only its existence" rule, this is exactly
  the enrichment case: `already_carried` = YES, and the correct action is `EDIT
  loc_one_stop_talk`, adding HDGH/RCC as a second named regional delivery partner alongside
  Halton's ROCK/Woodview, not authoring a Windsor-specific duplicate.
- **Catchment, per municipality:** province-wide service; Windsor-Essex access route named.
- **Dated facts:** none.
- **already_carried:** YES — `loc_one_stop_talk` (Halton delivery framing) — this row is an
  EDIT target, not a new row.

---

## Closing tally

**Total rows: 40**

| Verdict | Count | IDs |
|---|---|---|
| SHIP | 5 | W048, W172, W173, W198, W201 |
| SHIP-WITH-CORRECTION | 21 | W040, W045, W046, W049, W050, W070, W080, W083, W086, W093, W098, W124, W126, W130, W140, W141, W171, W186, W188, W203, W204 |
| SHIP-THIN | 10 | W081, W082, W085, W089, W123, W150, W154, W157, W191, W192 |
| EDIT (to a carried row) | 1 | W206 → `loc_one_stop_talk` |
| REJECT | 3 | W029 (not family-facing, no application route), W102 (no disability hook), W103 (no disability hook) |
| ABSENCE / refuted-as-non-existent | 0 | — |

Total: 5 + 21 + 10 + 1 + 3 = 40.

**What moved:** 36 of 40 rows (90%) moved from their pass-1 CSV values in some way — corrections,
folded duplicates, resolved open items, or a confirmed-stale/confirmed-weak flag. Of those 36:
- **~28 were COMPLETION** (contact info found, a duplicate folded, a stale claim confirmed-stale,
  a catchment sharpened, a canonical URL resolved, an org-precedent claim checked and found false).
- **~5 were REJECTION-adjacent** (W029, W102, W103 outright REJECT; W140's disability-hook clause
  and W171's carried-precedent claim specifically refuted while the row itself still ships thin).
- **3 rows landed a critic-flagged, previously-un-landed correction from the register** (W049
  Kingsville office, W186 Crown ODSP billing — both named explicitly in `16_critic.md`'s L1
  finding as 0/9-landed — plus W203's duplicate-check, which the pass-1 rationale itself flagged
  as needing resolution). **These are landed in this verdicts file now.**
- **4 rows were right as written**: W048, W172, W173, W198, W201 — SHIP, no correction needed.

**Three most consequential corrections:**
1. **W186 Crown Accessible Medical Transportation now bills ODSP directly** — the register said
   "private-pay, fee not stated"; Crown's own page says otherwise. A caregiver deciding whether
   this service is affordable was being told the wrong thing.
2. **W045/W067 Autism Services Inc.'s own domain carries injected adult-content SEO spam** in its
   page metadata — independently re-confirmed this pass. The organisation is real and its content
   is legitimate past the injection, but the URL should not be handed to a family without warning.
3. **W098/W125 Community Support Centre of Essex County is one organisation being tracked as two
   separate register rows** (Day Services and Meals on Wheels), with its actual catchment
   (Lakeshore/Tecumseh/Essex per the area's four-operator community-support model) left
   unstated in pass-1 — both corrected here.

**Every REJECT with its reason:**
- **W029** — Accessibility-ODA Requirements Capital Fund: not a family-facing benefit; no
  established application/nomination mechanism found for a family or small org.
- **W102** — Caldwell First Nation Employment & Training: no disability hook on the page or
  anywhere cited; generic public employment service.
- **W103** — Caldwell First Nation Housing: no disability hook on the public page; generic
  on-reserve rental intake.

**Every `EDIT <row_id>` to a carried row:**
- **W206 → `loc_one_stop_talk`**: add HDGH/RCC (Windsor-Essex) as a second named regional delivery
  partner alongside the existing Halton (ROCK/Woodview) framing. Do not author a new row.
- (Noted but not an EDIT verdict on its own `cand_id`: **W050 SOAHAC's Windsor site is NOT an edit
  to the existing `loc_soahac_waterloo_wellington` row** — it is a new site/catchment and should
  ship as its own row, distinctly named to avoid confusion with the Cambridge site.)

**Hosts that needed a client change:** none this pass — every URL fetched returned real content on
a standard browser-UA `curl` on the first attempt. `windsorsledgehockey.com` (W093) was confirmed
dead by DNS lookup directly, not by client rotation.

**Sub-agents declared:** none (all 40 rows verified directly by the lead verifier).

**Tool-call count:** ~90 (fetch.sh setup + ~55 curl fetches across 8 batched Bash calls + ~20
grep/content-verification calls + ~8 `data/` corroboration greps + file reads).

**Anything not settled:**
- W150 (New Day) depends on the carriage status of its parent org CLEC (W041), not in this batch.
- W089 (LDAWE) needs a real browser tool (not static curl) to get past the Jumbula-widget program
  descriptions.
- W124 (VON) and W171 (WRH HIV) both stay single-witness/precedent-unconfirmed pending further
  first-party corroboration.
- W204's three sibling Ontario Health atHome sub-programmes (parent access point, Adult Day
  Programs, Supportive Housing) are real, evidenced, and pattern-matching but carry no `cand_id`
  in this batch — flagged for the orchestrator so they aren't lost the way the critic's L3/L4
  findings describe (MS Canada, Windsor After Stroke) elsewhere in this wave.
