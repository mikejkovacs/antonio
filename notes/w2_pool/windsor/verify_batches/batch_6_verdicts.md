# Batch 6 verdicts — Windsor W2, language axis (W232–W236)

Verifier: claude-sonnet-5, solo (no sub-agents — 5 rows, directly enumerable, a spawn was not
needed). `batch_6_amendments.md` is empty (header only) — no later-pass corrections exist for
this batch; the finder file `notes/w2_pool/windsor/findings/17_axis_language.md` is the sole
evidence source, read in full, and every claim in it was independently re-fetched below rather
than trusted.

## Fetch-pass header

- **Client used:** `curl` with a full desktop-Chrome UA string (`Mozilla/5.0 ... Chrome/128 ...`),
  no `Accept-Encoding` set by hand, redirects followed (`-sL`). This client alone, with **no
  browser leg required**, returned full readable prose on every page fetched — **correcting the
  finder's method note for two rows**: W235 (NCCE) and W236 (W5) both stated a browser DOM read
  was required because the WordPress **REST** `content.rendered` field returned Visual-Composer/
  Elementor shortcode soup. That is true of the REST endpoint specifically — but a plain `curl`
  of the **rendered page itself** (not its REST JSON) returned the real, complete prose on both
  sites on the first attempt. Same finding for W233 (MWCP, Wix): the finder's note that "`curl`
  alone returns only a JS shell" did not reproduce — `curl` with a browser UA returned full
  server-rendered prose (2,329 lines / 1,232,485 bytes on the homepage) including the exact
  catchment sentence quoted below. No zero-byte 200s encountered. No host needed `--http1.1` or
  `r.jina.ai`. The Browser pane (tab-8, always passed by id) was used only for the two sites that
  needed interactive search (eriestclairhealthline.ca, canadahelps.org) and for confirming the CMS
  handling of `tel:` hrefs, which a text fetch does not expose.
- **Registry corroboration:** `eriestclairhealthline.ca`'s own search box (not a URL-guessed
  endpoint — the site's ASP.NET postback search, confirmed working) was run once per organisation
  (W232, W234, W235, W236) and each organisation's `displayService.aspx?id=…` record was opened
  and read in full. **W233 (MWCP) is the one org in this batch NOT found there** — see its row.
- **Soft-404 / zero-byte:** none.

---

### W232 CMHA Focused Recovery Program (Low German-speaking Mennonite Program)

- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Real entity — PASS. `windsoressex.cmha.ca` (org-owned domain, national CMHA federation) +
     independently corroborated on `eriestclairhealthline.ca` (`displayService.aspx?id=40242`,
     a second, differently-formatted record — not a skin of the same page).
  2. URLs — PASS. Parent program page: `https://windsoressex.cmha.ca/programs/focused-recovery-program-low-german-speaking-mennonite-program/`
     — HTTP 200, 78,683 bytes, full eligibility prose present verbatim. Confirmed a second way via
     the site's own `wp-json/wp/v2/program/26367` REST record (HTTP 200).
  3. Catchment — PASS, documented. Own page: "Windsor-Essex County." Healthline's own **Area
     Served** field independently says the same: "Windsor and Essex County." Per structural
     addenda rule 2, neither statement names Pelee — **write without Pelee.** Per-municipality:
     Windsor, Amherstburg, Essex, Kingsville, LaSalle, Lakeshore, Leamington, Tecumseh = yes;
     Pelee = not named, do not ship.
  4. In-population match — PASS. Eligibility, confirmed verbatim on BOTH sources: "People 16 years
     and older with mental illness who belong [to] the Low German-speaking Mennonite community."
     Mental illness is in-scope; no upper age bound.
  5. Verifiable contact — **CORRECTION.** The finder's page quoted **(519) 255-7440**, labeled
     "CMHA-WECB" (the branch's general line) — confirmed present on the page. But
     `eriestclairhealthline.ca`'s own record for **this specific program** gives a different,
     program-direct number: **519-257-5111 ext 72621**, plus a fax (519-255-7817) and a referral
     email (info-referral@cmha-wecb.on.ca) not in the finder's find. Both numbers reach the same
     branch; the extension is the more specific routing for this program. Ship both, labeled: the
     branch's general intake (519-255-7440) and the program's direct extension
     (519-257-5111 ext 72621, per the healthline record).
  6. Currency — PASS, strongly. Own site: WP `modified` 2024-04-02 (published 2021-11-02).
     Healthline: "last completely updated **June 29, 2026**" — current at the sweep date
     (2026-09-14) with a two-and-a-half-month margin.
- **What moved:** the phone number is a correction (two valid numbers, program-direct one added);
  address (1400 Windsor Ave, Windsor) and hours (Mon–Fri 8:30–4:30, evenings by appt Mon–Thu to
  8pm) are new operational detail from the healthline record, not in the finder's find — add them.
  Everything else the finder wrote was confirmed as written by an independent second source.
- **Catchment, per municipality:** Windsor / Amherstburg / Essex / Kingsville / LaSalle /
  Lakeshore / Leamington / Tecumseh = yes (county-wide, own-text + healthline agree). Pelee = not
  named by the source — do not ship.
- **Dated facts:** none future/past-dated; no dual-window phrasing required.
- **Served-summary sentence:** "CMHA's Focused Recovery Program gives Low German-speaking
  Mennonite adults (16+) in Windsor-Essex mental-illness support — outreach, case management,
  counselling, medication support — delivered in Low German; free; self-refer or ask a doctor to
  refer at 519-257-5111 ext 72621 (or the branch's general line, 519-255-7440)."
- **already_carried:** Not carried. `grep -i "CMHA"` against `data/` returns no hit. CMHA
  Windsor-Essex Branch is already a **pool** candidate (W141, Justice Support Services cluster —
  Court Support, Release From Custody, Justice Case Management, Homelessness Initiative Program),
  a different programme of the same body per addendum rule 7 — confirmed by reading W141's row in
  full; it does not mention this program. This is a genuinely new candidate, not a duplicate.

---

### W233 Migrant Worker Community Program (MWCP)

- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. Real entity — **THIN, flag explicitly.** `mwcp.ca` (org-owned domain, live, Wix) is confirmed.
     But this is the one organisation in the batch that did **not** turn up on
     `eriestclairhealthline.ca` — a direct search for "Migrant Worker Community Program" on the
     healthline returned zero organisation-name hits (only unrelated keyword matches: a Métis
     wellness-worker program, an Adult Protective Service Worker program, etc.). No CRA
     charity-registration number, "BN," or "charitable registration" string appears anywhere on
     `mwcp.ca`'s home, services, who-we-are, or contact pages (checked by direct grep of the raw
     HTML on all four). I attempted a CRA charities-search and an Ontario business-registry lookup
     and neither tool resolved from a direct URL within this session (no WebSearch permitted to
     find the right form). **This is a genuine single-witness gap on test 1**, not a refusal —
     name it rather than paper over it. The organisation's own operational evidence (a real
     Leamington street address, two working phone numbers, stated hours, and a multi-year,
     specifically-dated event history) is strong circumstantial evidence of a real, operating
     charity, but it is not the independent second witness the bar asks for.
  2. URLs — PASS. `https://www.mwcp.ca/` (200, 1,232,485 bytes), `/services` (200, 749,975 bytes),
     `/who-we-are` (200, 736,193 bytes) — all loaded with real prose, not a JS shell (see fetch-pass
     header). `/contact-4` also 200.
  3. Catchment — PASS, documented, matches finder verbatim: "Leamington and surrounding areas like
     Kingsville, Wheatley, Essex, and more" (own text, confirmed by direct fetch). **Windsor city
     is not named** — do not extend this row to Windsor. Wheatley is part of the Municipality of
     Leamington (not Chatham-Kent, unlike SECC's Wheatley), so it is in-spine.
  4. In-population match — MEDIUM, matches finder's own caution. "Mental health support" is
     confirmed present, verbatim, in the Who We Are page's service list: "helps them navigate the
     Canadian system by providing various services such as mental health support, connecting them
     to health services, legal services, insurance, translation and interpretation services..." —
     it is one line in a general facilitation list, not described as a clinical or licensed
     service, and no eligibility clause narrows or confirms who can access it. Mental illness is
     an in-scope disability category, but the service's clinical substance is unconfirmed — this
     is exactly the gap the finder flagged and I could not close it without a phone call, which is
     outside this pass's tools.
  5. Contact — PASS. Address (75 Erie St. South, Unit #102, Leamington, ON N8H 3B2) and both
     phone numbers ((519) 992-1677 / (519) 999-6277) confirmed present in the fetched HTML. No
     `tel:` href found on any of the four fetched pages (Wix site; numbers appear to be plain text,
     not clickable links) — nothing to cross-check a label against, but noting the absence per the
     brief's instruction to always check.
  6. Currency — PASS, though not as strongly dated as the finder's claim. The finder cited
     "2026-dated activity" on an events page I did not separately re-fetch; what I confirmed
     directly is asset/build timestamps of **2025-11-06** embedded in the homepage HTML, and the
     live catchment sentence itself ("Events... around Leamington and surrounding areas... and
     more") reads as an evergreen, currently-maintained page. Within the freshness window at
     2026-09-14, but say what was actually checked rather than repeat the finder's stronger claim
     unverified.
- **What moved:** confidence downgraded from the finder's "high" to **medium** specifically on
  test 1 (corroboration) — the finder's confidence note already flagged the clinical-substance
  question; this pass adds the healthline-absence finding, which the finder did not check.
  Catchment and disability-hook wording otherwise confirmed as written.
- **Catchment, per municipality:** Leamington = yes (office). Kingsville, Essex (town) = yes (own
  text). Wheatley (part of Leamington) = yes. Windsor, Amherstburg, LaSalle, Lakeshore, Tecumseh,
  Pelee = not stated — do not ship.
- **Dated facts:** none requiring dual-window phrasing.
- **Served-summary sentence:** "For a Spanish- or Tagalog-speaking migrant agricultural worker in
  Leamington, Kingsville or the surrounding area, MWCP (519-992-1677, 75 Erie St. South Unit #102,
  Leamington) offers free interpretation, health-system navigation and mental-health support and
  referral — the scope and clinical depth of the mental-health piece is not confirmed beyond the
  organisation's own general description; call before assuming it substitutes for a clinical
  referral."
- **already_carried:** Not carried. No hit in `data/local_resources.csv`, `data/programs.csv`, or
  the pool register for "migrant worker" or "mwcp."

---

### W234 Multicultural Council of Windsor and Essex County (MCC) — Language Services

- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Real entity — PASS, strongly. `themcc.com` (own domain) + **two** independent
     `eriestclairhealthline.ca` records (`id=189580` Downtown Office, `id=40881` East End Office),
     both giving the same phone (519-255-1127) — confirmed. VAWP stream is IRCC-funded (a federal
     government funding relationship, stated on the org's own page), a further governmental leg.
  2. URLs — PASS. `https://www.themcc.com/translation-and-interpretation/` — 200, 124,137 bytes,
     "deaf victims" clause present verbatim, phone present. Confirmed a second way via
     `wp-json/wp/v2/pages?search=interpretation` (200, 202,580 bytes), which also surfaced a
     **second, newer page not in the finder's find**: `/translation-interpretation-draft/`,
     WordPress `modified` **2026-07-08** — twelve months newer than the live page (2025-07-28).
     Its visible heading reads "Certified Translation & Interpretation Services in Windsor-Essex
     since 1973." This is an unpublished/unlinked draft (not reachable from site navigation in
     this pass) — do not ship its content, but flag it: MCC may be about to replace the live page,
     and a near-term freshness re-check is warranted before this axis is next refreshed.
  3. Catchment — PASS, documented. General service: "Windsor-Essex and Chatham-Kent" (own text,
     confirmed) — **Chatham-Kent is out of this spine; do not ship it as an in-spine catchment
     claim.** VAWP stream specifically: "Windsor and Essex County" (confirmed verbatim). Per rule
     2, neither phrase names Pelee — write without Pelee for both streams.
  4. In-population match — PASS, the strongest hook in this batch. VAWP stream explicitly names
     "**deaf victims**" (confirmed verbatim: "...funded... to provide free interpretation for
     service providers working with victims of domestic violence, sexual violence and human
     trafficking, and deaf victims") — Deaf/hard-of-hearing is squarely in-scope. The general
     service is genuinely the DOOR, not routing knowledge: it is not gated to newcomer/IRCC
     status ("individuals, organizations and businesses"), unlike every other candidate in this
     batch, so it is the one service here that actually reaches a long-settled Low German
     Mennonite family (Canadian citizens, not IRCC-tracked) as well as a newcomer.
  5. Verifiable contact — PASS, matches exactly across both sources: (519) 255-1127; Translation
     ext #140; Interpretation ext #135; After-Hours Emergency Line 1-866-518-9289. No `tel:` href
     found in the fetched HTML (numbers are plain text) — nothing to cross-check, noted per brief.
  6. Currency — PASS. WP `modified` 2025-07-28 — well within the freshness window; the newer draft
     page (above) only strengthens this.
- **What moved:** two additions, not corrections to a wrong fact — (a) the Chatham-Kent exclusion
  must be stated explicitly so an author doesn't silently widen the catchment out-of-spine; (b) the
  draft page is new information the finder did not have. The core claims (deaf-victims clause,
  contact numbers, fee structure) were all confirmed exactly as written — this is the one row in
  the batch that comes closest to "right as written," and the correction is additive, not
  contradictory.
- **Catchment, per municipality:** Windsor / Amherstburg / Essex / Kingsville / LaSalle /
  Lakeshore / Leamington / Tecumseh = yes for both streams (county-wide language). Pelee = not
  named — do not ship. Chatham-Kent (general stream only) = real but out-of-spine, do not carry.
- **Dated facts:** none requiring dual-window phrasing.
- **Served-summary sentence:** "MCC's Language Services (519-255-1127) provide interpretation and
  translation in 75+ languages across Windsor-Essex — for a deaf victim of domestic or sexual
  violence or human trafficking, a dedicated federally-funded interpretation stream is free
  through this same number; for everyone else, general interpretation is available for a fee, and
  unlike most language services in this area it is not restricted to newcomers."
- **already_carried:** Not carried. No hit anywhere in `data/` or the pool register for "themcc"
  or "multicultural council."

---

### W235 New Canadians' Centre of Excellence Inc. (NCCE) — Translation & Interpretation

- **VERDICT:** REJECT-AS-ROUTING
- **Six tests:**
  1. Real entity — PASS on existence. `ncceinc.org` (own domain) + `eriestclairhealthline.ca`
     record `id=40893`, phone 519-258-4076, address 660 Ouellette Ave, Windsor — matches the
     finder's Windsor address exactly (a second source the finder did not have; the finder's
     Windsor address came only from a Facebook-embed inference).
  2. URLs — PASS. `https://www.ncceinc.org/translation-interpretation/` — 200, 421,330 bytes.
     **Correction to the finder's method note:** a plain `curl` (not the REST endpoint) returned
     the real prose directly — "Newcomers are provided with translation services...",
     "Out-of-Office Appointments"... "Doctor's Offices," "Children's Aid Society" — all confirmed
     verbatim; a browser DOM read was not actually required for this specific page (only for the
     WP REST JSON, which the finder correctly found unusable).
  3. Catchment — RESOLVED, correcting the finder's uncertainty. The finder could not confirm a
     defined geography on the translation page. `eriestclairhealthline.ca`'s own **Area Served**
     field for this organisation states plainly: "**Windsor and Essex County**" (county-wide, per
     rule 2 without Pelee) — this is now a documented catchment, not an open question.
  4. In-population / disability match — **FAILS, this is the reason for the routing verdict.**
     Neither the org's own page nor the healthline record states any disability-specific
     eligibility. The healthline's own **Eligibility / Target Population** field, sourced
     independently of the finder, states: "**Permanent Residents and Convention Refugees**" — a
     harder and more specific version of the finder's own inferred "Newcomers" gate. This
     eligibility class is IRCC-immigration-status-coded, not disability-coded, and it structurally
     **excludes** the two populations this axis exists to serve: a Low German-speaking Mennonite
     family that is Canadian-citizen or long-settled (not IRCC-tracked), and a migrant
     agricultural worker on a temporary SAWP/TFWP visa (neither a Permanent Resident nor a
     Convention Refugee). "Doctor's Offices" and "Children's Aid Society" in the accompaniment
     list are generic destinations, asserted nowhere as disability-specific.
  5. Verifiable contact — PASS at the org level (519-258-4076, healthline-confirmed); not repeated
     on the specific translation page itself (matches finder's note).
  6. Currency — the org is current (healthline: "last completely updated **August 11, 2025**," a
     year fresher than the finder's page-specific WP `modified` date of 2019-09-03). The
     **specific translation page's own content** is the stale artifact, not the organisation.
- **What moved:** the catchment and the eligibility gate both moved from "not stated / inferred"
  (finder) to **confirmed and quoted** (this pass, via the healthline's structured fields) — and
  the confirmed eligibility gate is what moves the verdict from the finder's "ship but flag" to
  REJECT-AS-ROUTING. This is corroboration sharpening a real routing risk, not a refutation of the
  organisation's existence.
- **Catchment, per municipality:** Windsor / Amherstburg / Essex / Kingsville / LaSalle /
  Lakeshore / Leamington / Tecumseh = yes per the healthline's Area Served field. Pelee = not
  named — moot given the reject.
- **If REJECT:** NCCE's Translation & Interpretation service is real, operating, and reaches all
  eight non-Pelee municipalities — but it is gated to Permanent Resident/Convention Refugee status
  with no disability-specific eligibility or program anywhere in its own description or the
  healthline's independent record of it. For this axis's inclusion rule ("a language service ships
  only where it has a disability hook or is the door a disabled person's family in that language
  actually uses"), this is routing knowledge, not a row. **Routing sentence a family should be
  told:** "NCCE (519-258-4076, 660 Ouellette Ave, Windsor) offers free interpretation and
  appointment accompaniment — including to doctors' offices and Children's Aid — but only if you
  hold Permanent Resident or Convention Refugee status; it has no disability-specific program. A
  non-status or temporary-visa migrant worker isn't eligible here, and neither is a long-settled
  family who isn't IRCC-tracked. For a disability-relevant door that isn't status-gated, see MCC's
  Language Services (519-255-1127) instead."
- **already_carried:** Not carried. No hit in `data/` or the pool register.

---

### W236 Windsor Women Working With Immigrant Women (W5) — Mental Wellness Program

- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Real entity — PASS. `wwwwiw.org` (own domain) + `eriestclairhealthline.ca` record
     `id=41322`, address 1368 Ouellette Ave / N8X 1J9 matches exactly.
  2. URLs — PASS. `https://www.wwwwiw.org/mental-wellness/` — 200, 124,938 bytes, real prose
     confirmed by direct `curl` (browser DOM was not actually required — same method correction as
     W235; only the WP REST field would have been unusable).
  3. Catchment — **CORRECTION.** The finder could not confirm a defined geography on this specific
     page and noted W5's Seniors page "claims to serve the Windsor-Essex community" as an
     unconfirmed inference. The healthline's own **Area Served** field for this organisation states
     plainly: "**Windsor**" — Windsor city only, not Windsor-Essex. Quoting both sides: finder's
     inferred claim was "Windsor-Essex community" (from a different program's page); the
     authoritative, org-wide healthline record says "Windsor." **Ship as Windsor-only** — a
     Leamington or Amherstburg family should not be told this program reaches them without
     confirming by phone first.
  4. In-population match — PASS, with a gate. Explicit, standing "Settlement Services – Mental
     Wellness" program (nine staff, peer-based mental-wellness groups, training/consultation for
     hospitals and law enforcement) — mental illness is in-scope. Own subpage's stated
     **Eligibility**: "Permanent Resident, Convention Refugees" (confirmed verbatim) — narrower
     than the org-wide healthline eligibility field ("Newcomers to Windsor"). Ship the
     program-specific (narrower) gate since it is literally this candidate's own page. This
     excludes temporary-status migrant workers, as the finder's own confidence note anticipated.
     Not specific to Low German or the three named axis communities, but the healthline's own
     **Languages** field for W5 lists Spanish (also Arabic, Chinese, Hindi, Polish, Albanian,
     Persian, Urdu, Afgani) — no German — so it is a real door for a Spanish-speaking
     status-eligible woman, not for the Mennonite community, and not for a non-status migrant
     worker.
  5. Verifiable contact — **CORRECTION, a genuine tel:-href trap.** The visible page text reads:
     "call **519-915-5588 ext. 701**" for Mental Wellness Services — confirmed present verbatim.
     But the underlying `<a href="tel:...">` behind that exact sentence is **`tel:519-973-5588`**
     — a different number entirely (not a truncated extension; the exchange digits themselves
     differ, 915 vs 973), and 973-5588 matches the healthline's listed **general** organisational
     number exactly. A caregiver tapping the link on a phone reaches the switchboard, not the
     labeled Mental Wellness extension. Ship the printed number (519-915-5588 ext. 701) as the
     one to dial, and flag this href mismatch for whoever owns the served-field author pass, since
     it is invisible to any URL/status check and only a human reading the label (and the link
     behind it) would catch it — exactly the class of defect the brief warns about.
  6. Currency — PASS at the org grain, flagged at the page grain. Own subpage: WP `modified`
     2023-03-24 (stale, 3+ years). Healthline, independently: "last completely updated **March 26,
     2026**" for the organisation as a whole — current. The organisation is confirmed operating;
     this specific program page's own content currency remains unconfirmed beyond the org grain.
- **What moved:** catchment narrowed (Windsor-Essex inference → Windsor-only, confirmed);
  eligibility gate confirmed and sharpened (adult/no-upper-bound → Permanent
  Resident/Convention Refugee, confirmed on two sources); contact number correction (tel: href
  points to a different number than the printed, labeled one). All three are corrections in the
  brief's sense — completions/sharpenings of a real, existing program, not refutations.
- **Catchment, per municipality:** Windsor = yes (only municipality the authoritative source
  names). Amherstburg, Essex, Kingsville, LaSalle, Lakeshore, Leamington, Tecumseh, Pelee = not
  stated by any source checked — do not ship beyond Windsor without a further check.
- **Dated facts:** none requiring dual-window phrasing.
- **Served-summary sentence:** "W5's Mental Wellness program (1368 Ouellette Ave, Windsor;
  519-915-5588 ext. 701 — dial that number directly, the on-page link goes to the switchboard
  instead) offers peer-based mental-wellness support and system navigation for immigrant women who
  hold Permanent Resident or Convention Refugee status, in several languages including Spanish;
  it serves Windsor city and is not confirmed to reach the county towns."
- **already_carried:** Not carried. No hit in `data/` or the pool register.

---

## Not a verdict — noted in passing, out of my batch's scope

The finder file's closing "Amendment note" (SECC, candidate **W231**) and its "Verified absence"
(healthline's Ethnocultural Groups and Services taxonomy leaf) both concern rows/claims outside
this batch (W231 is in a different batch; the taxonomy note is general background, not a
candidate). `batch_6_amendments.md` carries no block targeting W232–W236, so nothing here amends
my batch — flagging the SECC note's existence for the orchestrator in case W231's verifier hasn't
seen it yet.

## Closing tally

- **SHIP:** 0
- **SHIP-WITH-CORRECTION:** 3 (W232, W234, W236)
- **SHIP-THIN:** 1 (W233)
- **REJECT-AS-ROUTING:** 1 (W235)
- **REJECT (non-existence):** 0
- **EDIT to a carried row:** 0
- **Rows refuted as non-existent:** 0 of 5 — every candidate is a real, currently-operating
  organisation; the reject is about eligibility/routing fit for this axis, not existence.
- **What-moved categories:** 4 of 5 rows moved — 3 by correction (contact-number precision on
  W232, catchment correction on W236, tel-href mismatch on W236, catchment/eligibility
  confirmation-and-sharpening on W235's routing case), 1 by confirmation-with-thin-flag (W233's
  corroboration gap), 1 (W234) came closest to right-as-written but still picked up two additive
  corrections (Chatham-Kent exclusion, a newer unpublished draft page). 100% of the pile moved in
  some way; 0% was a clean, unqualified pass.
- **Single-backend corroboration check:** not applicable this batch — no candidate's evidence
  rested on 211/CIOC-family duplicate records; the second-witness source used throughout
  (`eriestclairhealthline.ca`) is Ontario Health atHome's own regional service, structurally
  distinct from each organisation's own domain, and gave differently-formatted, independently
  sourced fields (not a copy of the org's own page text) on every row checked.
- **Could not settle:** W233's test-1 corroboration (no CRA/OBR record found; not indexed on the
  healthline) — shipped thin rather than rejected, since the organisation's own operational
  evidence (address, two phones, dated activity) is strong even though a second institutional
  witness was not found within this session's tools (no WebSearch; CRA/OBR direct-URL lookups did
  not resolve).
