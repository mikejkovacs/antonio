# Ottawa — modality 07_browser — findings

Status: COMPLETE (first pass). Primary agent: Sonnet 5 (claude-sonnet-5). Sub-agents: NONE spawned
(everything below is first-hand browser/curl work; budget was at most 2, one level deep, and I
did not need to use it).

Read in full before starting: `00_finder_brief.md`, `ottawa/00_phase_a.md`, and every existing
file in `ottawa/findings/` (01_municipal, 02_211index, 04_provlocal, 05_news, 06_snowball, and
the two sub-agent files) — see `07_browser_hunt.md` for what that pre-read surfaced.

**Framing note:** several of the candidates below (Snow Go, Para Transpo, EHSS, water utility
deferral) already have a primary candidate block authored by 01_municipal, which also had real
browser access this pass. My blocks here are the BROWSER-ONLY additions/corrections on top of
theirs — new agency contact details, JS-tab content they flagged as unrendered, and one
resolved open question — not a claim that these are undiscovered programs. Cross-reference
01_municipal.md for the base program description.

---

### Snow Go / Snow Go Assist — full agency contact table + currency status (addition to 01_municipal / Phase A)
- **What it is:** Snow Go (matching service) and Snow Go Assist (subsidy, up to 50% of snow
  clearing cost per event, seasonal max $250, or $450 in a rural zone with excessive cost) —
  City-funded, delivered by nine community agencies on a postal-code (FSA) zone map, plus one
  city-wide francophone channel. Base program description already in Phase A / 01_municipal.
- **Who runs it:** City of Ottawa (funder) + nine contracted community-support agencies
  (delivery).
- **Which municipality/municipalities:** City of Ottawa, zoned by FSA (see Phase A's table for
  the FSA lists; unchanged and reconfirmed here).
- **NEW finding — the agency table sits inside a hidden JS tab, not the default-visible panel.**
  The page `ottawa.ca/.../get-help-clearing-snow` is a 5-tab wizard (Eligibility / Cost / Apply
  / What's next / Contact). A plain fetch (curl or WebFetch) lands on tab 1 ("Eligibility")
  only — Phase A's own citation (4,019 bytes) is exactly that tab's text. The nine-agency
  contact table — names, emails, phone extensions — lives in tab 3 ("Apply") and is invisible
  to any non-JS read. This is the accordion-trap pattern the brief predicted, confirmed on the
  exact program it named as a target.
- **NEW finding — currency: "Applications for the 2025/2026 winter season are currently
  closed. For more information contact your local community support agency."** (read verbatim
  from the Apply tab, 2026-08-21). This is a live, in-season operational fact absent from
  Phase A's version.
- **Full agency table (name / contact name+email / phone), verbatim from the Apply tab:**
  | Agency | Contact | Phone |
  |---|---|---|
  | Montfort Renaissance – Centre de service Guigues (city-wide, Francophone) | Guillaume Gervais, ggervais@mri.ca | 613-241-1266 ext. 457 |
  | The Glebe Centre | Kirsten O'Brien, KOBrien@glebecentre.ca | 613-230-5730 ext. 327 |
  | The Olde Forge CRC | Ray Brisebois (Snow Go), r.brisebois@oldeforge.ca; Elizabeth Parcher (Snow Go Assist), e.parcher@oldeforge.ca | 613-829-9777 |
  | Ottawa West Community Support (OWCS) | Robert Mizobuchi, Robert@owcs.ca | 613-728-6016 ext. 280 |
  | South-East Ottawa Community Health Centre (SEOCHC) | Minh-Chau Truong, Minh-ChauT@seochc.on.ca | 613-737-5115 ext. 2316 |
  | The Good Companions | Brenda Packer, bpacker@thegoodcompanions.ca | 613-236-0428 ext. 2250 |
  | Eastern Ottawa Resource Centre (EORC) | Stephanie McKeown, css@eorc-creo.ca | 613-741-6025 ext. 300 |
  | Western Ottawa Community Resource Centre (WOCRC) | Dee Machum, machum@wocrc.ca | 613-591-3686 ext. 315 |
  | Rural Ottawa South Support Services (ROSSS) | Lyn Rorke, lyn.rorke@rosss.ca | 613-692-4697 ext. 224 |
- **Cost/value, from the Cost tab:** Snow Go itself is referral-only (client pays contractor
  directly at negotiated rate). Snow Go Assist pays up to 50% per event, seasonal max $250
  (urban) / $450 (rural, high-cost).
- **What's next tab:** the agency gives out the application, screens income/contract proof, and
  reimburses per the cost schedule above.
- **URLs:** `ottawa.ca/en/family-and-social-services/financial-and-social-assistance/other-supports-and-community-resources/get-help-clearing-snow` — LOADED-OK, browser, all 5 tabs clicked and read individually, 2026-08-21.
- **Currency evidence:** live "applications closed for 2025/2026" banner inside the Apply tab, read 2026-08-21.
- **Confidence:** high — first-party, directly read, every field quoted from the live page.
- **Modality + provenance:** 07_browser. Direct navigation + tab-click-through of a page Phase A
  and 01_municipal both cited but did not expand past the default tab.
- **Already carried?** `grep -i "snow go"` — no hits. New (pending, alongside 01_municipal's block).

---

### Para Transpo — refusal/appeal route, Presto-in-practice, and a service expansion (addition to 01_municipal / Phase A)
- **What it is:** addition to the already-written Para Transpo candidate. Three items my
  brief specifically asked for that neither Phase A nor 01_municipal's blocks contain:
- **Appeal/review route on refusal, quoted verbatim** (from `octranspo.com/en/para-transpo/para-registration/`,
  the "Determining eligibility" section): "If the applicant is denied eligibility, they have
  the right to appeal. Information on the appeal process will be sent with the eligibility
  notification letter." The appeal PROCESS ITSELF is not published online — it is disclosed
  only in the denial letter. This is itself a usable fact for a caregiver (there IS a right to
  appeal; the how-to is not public) and should be carried as such, not glossed over.
- **The three eligibility categories, quoted:** Unconditional (disability prevents conventional
  transit use), Temporary (time-limited), Conditional (barrier-specific — Seasonal, Physical
  barriers, Variable health conditions, Special/Ticketed events) — aligned to IASR O. Reg.
  191/11 and the AODA.
- **Decision timeline:** Lifemark Health Services decides within 14 calendar days of a complete
  application; if no decision by day 14, the applicant is granted TEMPORARY eligibility until
  one is made. Lifemark may request an in-person functional assessment.
  **Emergency/compassionate/visitor provisions:** temporary access in under 14 days is
  available for emergencies, compassionate grounds, and visitors (eligible for specialized
  transit in their home community, visiting Ottawa under 4 weeks/year).
- **Presto-in-practice — a genuine currency correction to Phase A, both sides quoted:**
  - Phase A (2026-08-21, earlier the same day): "ParaPay/ParaPass is a distinct ticket-free
    payment system that cannot be used on conventional buses or the O-Train, and conversely
    Presto works on Para Transpo... All discounted fares require a Presto card."
  - My source, `octranspo.com/en/fares/payment/parapay/`, read later the same day: "**Note:
    PRESTO and O-Payment are now available on Para Transpo and may be a more convenient option
    for most customers.**" ParaPay (card-free, ParaPurse pay-per-trip / ParaPass monthly) remains
    usable ONLY on Para Transpo, not on buses/O-Train. In the other direction, a Presto-loaded
    discounted monthly pass (Community/EquiPass/Access) still cannot be used as a ParaPass — "You
    must load your Presto-based monthly pass onto a Presto card" to use it on conventional
    transit. **Net: both statements are compatible, but Phase A's snapshot is from before this
    page's Presto/O-Payment note was live, or the note is very recent — the practical upshot for
    a caregiver is that Para Transpo now has THREE payment tracks (ParaPay, Presto, O-Payment)
    rather than the one Phase A described.**
- **NEW, not in any prior file — a mid-2026 service expansion:** `octranspo.com/en/para-transpo/`
  homepage banner, read 2026-08-21: "**New! Para Transpo service runs until 2 am on Friday and
  Saturday nights.** Call 613-560-5000 to book your trip the service day in advance." — a real,
  dated operational change (worth a currency-evidence line in any row built from this).
- **How to apply (confirmed, not new):** application dropped off, mailed or faxed to Lifemark
  Health Group, 2121 Carling Ave Unit 12, Ottawa ON K2A 1S3, fax 613-721-2151, signed by
  applicant/guardian AND a healthcare professional; Lifemark also has an office at 105 – 2249
  Carling Ave, Ottawa ON K2B 7E9, phone/TTY 613-218-8417, "only able to provide information on
  applications — for other questions, contact Para Transpo."
- **URLs:** `octranspo.com/en/para-transpo/` — LOADED-OK (curl, see note below); `.../para-transpo/para-registration/` — LOADED-OK (curl); `.../fares/payment/parapay/` — LOADED-OK (curl); `.../para-transpo/para-fares/`, `.../para-transpo/taxi-coupons/` — LOADED-OK (curl). Method note: my REAL browser session got a persistent 403 (`Microsoft-Azure-Application-Gateway/v2`) on every octranspo.com URL tried across two tabs and several retries this pass, even though 01_municipal's browser succeeded on this same domain earlier the same day, AND a plain `curl --compressed` from the same host succeeded immediately after the browser failed (75,179-byte real page, verified by grepping for "EquiPass"/"Community pass"/"Access pass" in the body — not a blocked-200). I am recording this exactly as measured: **octranspo.com's WAF block is inconsistent within the same day and even within the same session type** — a "still blocked" disposition for my own browser attempts, resolved via curl instead, both dispositions logged rather than picked silently.
- **Contact:** Lifemark 613-218-8417 (application info only); OC Transpo Para Transpo line 613-560-5000.
- **Currency evidence:** live pages read 2026-08-21; the late-night-service banner and fares
  "effective Jan. 1, 2026" are both dated.
- **Confidence:** high on all quoted text (curl-verified body content, cross-checked against
  01_municipal's independently browser-verified reads of the same domain for the parts that
  overlap — no conflicts found).
- **Modality + provenance:** 07_browser, curl (browser blocked this session — see above), sitemap-driven URL discovery (`octranspo.com/en/sitemap-en.xml`, per Phase A's method).
- **Already carried?** `grep -i "para transpo\|lifemark"` — no hits (consistent with 01_municipal's own check).

---

### RESOLVED — the OC Transpo Customer Service Centre "closed since April 8" banner is dead HTML-comment code, not a live notice
This directly settles the open question in both Phase A ("What I could not settle" #1) and
01_municipal (same-day discrepancy, unresolved by them).

**Mechanism, found in the raw page source of `octranspo.com/en/fares/reduced-fares/`** (curl,
`--compressed`, 75,179 bytes, 2026-08-21): the banner text sits inside an HTML comment:
```html
<!--<div id="covid-19-closure">
<p>For the health and safety of our customers and staff, Customer Service Centres are closed
until further notice starting April 8.</p>
...
</div>-->
```
The `#covid-19-closure` id and the associated CSS block (still present, unused) confirm this is
leftover COVID-19-era markup that the site's maintainers commented out rather than deleted. **It
cannot render in any browser** — a DOM-based read (01_municipal's browser, and my own attempted
browser reads) will never see it; a text-extraction tool that does not respect HTML comments
(evidently what produced Phase A's read) will surface it as plain text. Both Phase A's read and
01_municipal's non-read are explained by the SAME artifact, not by page drift or a stale cache.
**Verdict: the Customer Service Centre closure banner is not live. The CSC is open**, consistent
with 01_municipal's contact-page hours table and the live "Apply in-person" copy on the Access
Pass page.
- **Confidence:** high — the comment delimiters are visible in the raw HTTP response body, not
  inferred.
- **Modality + provenance:** 07_browser, curl + manual source inspection, 2026-08-21.

---

### Essential Health and Social Supports (EHSS) — full eligibility tables + application route (addition to 01_municipal)
01_municipal flagged the Eligibility/Cost panes as JS-driven and unrendered within their time
budget. Browser tab-click (via `read_page` refs, not coordinate guessing) opened them cleanly.
- **What it is:** a City discretionary fund for people who cannot afford items/services needed
  for housing or health that no other program covers — urgent dental/dentures, eye
  exams/glasses, fuel/hydro arrears and reconnection, rent arrears/deposits, **ADP 25% consumer
  contribution**, bathroom aids, surgical/diabetic supplies, cremations/burials, extreme-heat
  supports.
- **Who runs it:** City of Ottawa, Employment and Social Services (case-worker-mediated for OW/ODSP recipients).
- **Disability hook:** explicit line items (ADP 25% top-up, bathroom aids, surgical/diabetic
  supplies) plus the general low-income gate; OW/ODSP recipients go through their case worker
  who must approve first.
- **Eligibility (Step 1, assets — full table, by family size, applicant / applicant+spouse):**
  0 dependants $5,000/$7,500; 1 $5,500/$8,000; 2 $6,000/$8,500; 3 $6,500/$9,000; 4
  $7,000/$9,500; 5 $7,500/$10,000; 6 $8,000/$10,500; 7 $8,500/$11,000.
- **Eligibility (Step 2, income — LICO-based, monthly/annual net, by family size):** 1 person
  $2,159.08 / $25,909; 2 $2,627.75 / $31,533; 3 $3,272.08 / $39,265; 4 $4,082.17 / $48,986; 5
  $4,648.42 / $55,781; 6 $5,155.17 / $61,862; 7+ $5,662 / $67,944. Quoted: "Currently, the 2022
  threshold is used to determine eligibility" (LICO is a Government of Canada figure, not
  updated annually by the City despite the "changes yearly" framing in the intro text — a real
  internal inconsistency on the City's own page, worth flagging rather than silently resolving).
- **What you need:** ID, asset statements, income verification (incl. CPP-D, WSIB, private
  disability insurance), proof of Ottawa residency, life insurance/prepaid funeral docs.
- **How to apply:** Phone 3-1-1, Mon-Fri 8:30am-4pm, language then "4" for Community and Social
  Services; Bell Relay 7-1-1 or Canada VRS for Deaf/hard of hearing/speech disabilities; explain
  a crisis for a priority appointment.
- **URLs:** `ottawa.ca/en/family-and-social-services/financial-and-social-assistance/apply-financial-assistance/essential-health-and-social-supports-ehss` — LOADED-OK, browser, all 6 tabs (Before you begin / Eligibility / What you need / Apply / What's next / Contact) clicked and read, 2026-08-21.
- **Currency evidence:** live page, 2026-08-21; note the LICO figure is explicitly dated 2022 on a page read in 2026 — flag for whoever ships this that the number may be stale by the City's own admission structure (yearly-adjustment language contradicted by a 4-year-old base year).
- **Confidence:** high on the quoted tables; medium on whether the 2022 LICO figures are still the operative ones today (the page itself says so, but a 4-year gap is unusual for a "changes yearly" instrument — worth a Phase B currency check).
- **Modality + provenance:** 07_browser, JS tab-click via `read_page` interactive refs (get_page_text alone only surfaces the default-visible tab, same accordion-trap shape as Snow Go).
- **Already carried?** `grep -i "essential health and social supports\|EHSS"` — no hits. New (pending, alongside 01_municipal's existing EHSS mention).

---

### Water utility deferral program — full eligibility criteria (addition to 01_municipal)
- **What it is:** the City defers water utility bill payment at a reduced interest rate for
  low-income seniors and low-income people with disabilities who own their home.
- **Eligibility, quoted verbatim from the (previously JS-blocked) Eligibility tab:**
  "Applicants must be an owner of the property and not a tenant... must have continuously owned
  the property within the City of Ottawa for at least one year... must be the applicant(s)'
  principal residence. Current value assessment may not exceed $498,000 (2026)... The
  applicant(s)' total gross household income from all sources is $59,397.64 (2026) or less...
  adjusted annually based on... CPI." Then one of: 65+; 60-64 on an OAS Allowance/Spouse's
  Allowance; 55+ on a pension/annuity under the Income Tax Act; **OR "A person living with a
  disability and receiving disability benefits"** — this last gate carries NO age floor, unlike
  the other three.
- **Disability hook:** the quoted clause above — distinct disability-eligibility path, same
  income/asset caps as the property tax deferral (Phase A already had the property tax program;
  this is its sibling, same numbers, confirmed independently).
- **Real constraint worth carrying:** this is an OWNER-occupier program. A renter with a
  disability does not qualify regardless of income — worth being explicit about in any row, so
  the answer doesn't imply broader coverage than exists.
- **URLs:** `ottawa.ca/en/living-ottawa/water-utility-bills/water-utility-deferral-program` — LOADED-OK, browser, Eligibility tab clicked and read (anchor-link style tabs, not button-tabs like Snow Go/EHSS), 2026-08-21.
- **Currency evidence:** live page, dollar figures explicitly tagged "(2026)", 2026-08-21.
- **Confidence:** high — verbatim, dated figures.
- **Modality + provenance:** 07_browser, browser click via `read_page` ref on the Eligibility anchor link.
- **Already carried?** `grep -i "water utility deferral"` — no hits. New (pending, alongside 01_municipal's mention).

---

### French Language Services Act — the designation instrument, resolved (Phase A "could not settle" #2)
- **What it is:** the actual FLSA designation regulation naming Ottawa as a designated area —
  Phase A found the legal SHAPE (a municipal by-law recital citing FLSA s.14) but explicitly
  flagged that they never loaded the Schedule/regulation itself because e-Laws defeated them.
- **Finding: the FLSA framework was recently overhauled.** The current Act
  (`ontario.ca/laws/statute/90f32`) now has a "Directives to government agencies" section (2.1)
  that did not exist in the version Phase A worked from indirectly, and its Table of Contents
  lists just 3 substantive sections — a much shorter Act than a caregiver-facing summary might
  assume.
- **The designation instrument is O. Reg. 272/25, "DESIGNATION OF AREAS"** — filed 2025, in
  force **January 1, 2026**, e-Laws currency date August 18, 2026, "No amendments." This
  replaces whatever schedule existed before. Quoted: "The areas listed in the following Table
  are designated for the purposes of clause 5(1)(b) of the Act." **Item: "City of Ottawa" —
  Column 2 Area: "All."** (i.e., the entire City of Ottawa is FLSA-designated, matching what
  Phase A inferred from the municipal by-law, now confirmed at the provincial-instrument level.)
- **Practical note for downstream use:** this regulation is genuinely current (in force less
  than 8 months as of this read) — a good candidate for the "recently changed" bucket rather
  than treated as long-settled law.
- **URLs:** `ontario.ca/laws/statute/90f32` — LOADED-OK, browser (get_page_text failed to
  extract body text repeatedly on this JS SPA; `read_page filter:all` succeeded where
  `get_page_text` returned only the status word "Current" — same trap-5 shape Phase A
  described, but readable with the right tool). `ontario.ca/laws/regulation/250272` — LOADED-OK, browser, same method, full Table extracted via `read_page filter:all`, 2026-08-21.
- **Currency evidence:** e-Laws "currency date (August 18, 2026)" shown on the live page — as
  fresh as the platform gets.
- **Confidence:** high — first-party, current, exact clause citation.
- **Modality + provenance:** 07_browser. `get_page_text` alone was NOT sufficient on
  ontario.ca's e-Laws SPA — it returns only the "Current"/status label, not the article body.
  `read_page filter:all` (the full accessibility tree, not just interactive elements) was what
  actually surfaced the table content. This is a genuinely new tooling note for any later
  finder hitting e-Laws.

---

### Vision Loss Rehabilitation Canada (VLRC) — Ottawa clinic — NEW local resource
- **What it is:** the CLINICAL vision-rehabilitation arm now operating under its own brand,
  separate from CNIB (which remains a partner/referral organisation, not the service provider).
  Orientation & mobility training, independent living skills, low-vision assessment for people
  with vision loss, by appointment.
- **Who runs it:** Vision Loss Rehabilitation Canada (VLRC), a CARF-accredited national charity
  — NOT CNIB (CNIB is listed only as a "Partner Site" in VLRC's own footer).
  **Rebrand note:** the org was "Vision Loss Rehabilitation Ontario" as recently as the last
  onboarded area (Halton/Peel, carried as `loc_vlro_halton_peel`); Ottawa's equivalent should
  be modelled under the current national brand and domain, not the old provincial one.
- **Which municipality/municipalities:** City of Ottawa (clinic address below); VLRC also
  states it serves clients "anywhere in Canada by phone, online, in their homes or within
  community locations" beyond the clinic footprint.
- **Catchment, quoted:** the Ontario section of the locations page lists "Ottawa" as one of 21
  Ontario clinic cities; no narrower catchment statement is given (consistent with the
  Halton/Peel row's own framing — clinic-based, not strictly municipal-bounded).
- **Disability hook:** vision loss / blindness services by definition; intake via referral form,
  open to self-referral and professional referral.
- **Ages:** not age-gated on the locations/services pages I read (services page not deep-dived
  this pass — flag for Phase B if an age floor exists for a specific service line).
- **Cost/value:** not stated on the pages read (no explicit "free" language on the locations
  page; the Hamilton row already carried elsewhere states VLRC clinical services are free —
  consistent branding, not independently re-confirmed for Ottawa specifically this pass).
- **How to apply:** "Make a referral" form (`/en/referrals`) or call 1-844-887-8572 (national
  intake line, routes to the Contact Centre, which then connects to the Ottawa clinic as
  needed) or the clinic's own number below.
- **Contact — Ottawa clinic:** **1385 Bank St, Suite 315, Ottawa ON K1H 8N4**. Telephone
  1-844-887-8572, Fax 613-563-1898. Hours: Services by Appointment, Monday to Friday, 8:30-4:30.
- **URLs:** `visionlossrehab.ca/en/locations` — LOADED-OK, browser, full table read, 2026-08-21.
  `cnib.ca/en/contact/vision-loss-rehabilitation-ontario-ottawa` — **genuinely dead as a live
  route to this org**: title "Access denied" in-browser, matching 06_snowball's earlier 403 —
  the org simply isn't hosted there anymore (confirmed by the fact `visionlossrehab.ca` is a
  fully independent, live, non-CNIB-branded site with its own domain).
- **Currency evidence:** live site, "Important Updates" banner referencing current
  programs/services updates, read 2026-08-21.
- **Confidence:** high on existence/address/contact; medium on cost (not independently
  re-confirmed as free for Ottawa this pass, though the brand-wide pattern from Hamilton's
  already-carried row says free).
- **Modality + provenance:** 07_browser. Directly resolves 06_snowball's "Blocked/unresolved"
  item ("CNIB VLRO Ottawa... genuinely blocked, not just a proxy quirk... catchment question
  unresolved") — the block was the WRONG DOMAIN (cnib.ca no longer hosts this content), not a
  live-but-inaccessible page. `visionlossrehab.ca` itself was never tried by 06_snowball or
  anyone else in this sweep and is fully open.
- **Already carried?** `grep -i "vision loss rehabilitation canada\|VLRC"` — hits only in
  `prog_vlrc_hamilton` (Hamilton-specific) and the CNIB Card program's org-name mention; **no
  Ottawa row exists.** New.

---

### GAIN Program (Guidance & Assistance in Navigating Disability Support) — NEW, national program delivered locally via VLRC Ottawa
- **What it is:** free, one-on-one help applying for the federal Disability Tax Credit (DTC)
  and Canada Disability Benefit (CDB), including **filing appeals on denied applications** —
  delivered by "Disability Benefit Navigators." Explicitly **not vision-loss-gated**: "I do not
  have vision loss; can I still access the GAIN Program? Yes. Our team is here to assist
  everyone with any federal, provincial or territorial disability benefit resource."
- **Who runs it:** Vision Loss Rehabilitation Canada, funded by Employment and Social
  Development Canada (a federal program run through a non-federal delivery agent — the exact
  shape the project's scope rules treat as carryable: "local delivery agent" of an otherwise
  federal program, here delivered by phone/referral rather than in a physical Ottawa office,
  but reachable through the Ottawa VLRC clinic listed above).
- **Which municipality/municipalities:** national intake (phone/referral form/email), not
  Ottawa-exclusive — flagging this explicitly since it is a borderline case against the scope
  rule's "local delivery agent" test. Recommend the verifier decide whether this belongs as an
  Ottawa-tagged row (via the local VLRC clinic) or as a province/nation-wide program row; I am
  not deciding it unilaterally.
- **Disability hook:** entire program is disability-benefit-specific by definition.
- **Ages:** DTC — "of all ages"; CDB — 18-64 (VLRC's FAQ says "aged 16 to 64" in one place and
  "Between the ages of 18 and 64" in another on the SAME page — an internal inconsistency in
  their own FAQ, quoted both ways rather than silently resolved).
- **Cost/value:** free; "The Program is funded by Employment and Social Development Canada."
- **How to apply:** VLRC "Disability Benefits Assistance Referral Form"; email gain@vlrehab.ca;
  fax 1-800-939-3846 (toll-free).
- **Appeal route, quoted:** "My application for DTC was denied. Is it possible to appeal the
  decision? Yes. You have 90 days to file an appeal. By completing the VLRC Disability Benefits
  Assistance Referral Form, our Disability Benefit Navigators can assist with the appeal
  process."
- **URLs:** `visionlossrehab.ca/en/disability-benefits-navigation` — LOADED-OK, browser, full
  page + FAQ accordion content read via get_page_text (all FAQ answers rendered without needing
  individual clicks — a rare case where the accordion content was server-rendered, not
  JS-gated), 2026-08-21.
- **Currency evidence:** "the new GAIN Program" language on the VLRC homepage, live 2026-08-21.
- **Confidence:** medium-high — program and eligibility fully sourced and quoted; the
  Ottawa-vs-national tagging question is a genuine open call, noted above rather than hidden.
- **Modality + provenance:** 07_browser. Found while resolving the CNIB VLRO Ottawa block
  above — not something any prior finder file mentioned or searched for.
- **Already carried?** `grep -i "GAIN Program"` — no hits. New.

---

### Clinique juridique francophone d'Ottawa (CSC Vanier) — resolves 04_provlocal's "LEAD — needs a direct browse" item
- **What it is:** free legal services and legal-education workshops in French, run out of the
  Vanier Community Service Centre (CSC Vanier). 04_provlocal had found this as a WebSearch-only
  lead under the old URL guess `cscvanier.com/en/legal-services/`, which 404s; the program's
  real name and URL are different.
- **Who runs it:** CSC Vanier (Vanier Community Service Centre), a charity.
- **Which municipality/municipalities:** City of Ottawa; catchment quoted below is broader than
  Vanier itself.
- **Catchment, quoted verbatim ("Our mandate"):** "Provide legal services in French... Serve
  the residents of Ottawa... Assist low-income individuals." The phone helpline's own text
  broadens this further: "Are you a French-speaking resident of **Eastern Ontario**? You can
  receive free and confidential legal advice by phone..." — so in-person/appointment service is
  Ottawa-scoped, but the phone helpline serves a wider Eastern Ontario catchment.
- **Disability hook, quoted:** under "Prestations gouvernementales" (government benefits), the
  clinic advises on "Rights and responsibilities related to Ontario Works, the **Ontario
  Disability Support Program (ODSP)**, Employment Insurance, the Canada Pension Plan, Old Age
  Security, or the Guaranteed Income Supplement; **Benefit denials, reductions, and
  overpayments**" — i.e., ODSP appeal/denial legal representation, a genuine disability-benefits
  legal-aid hook, not generic poverty law.
- **Other areas of law:** Housing (tenant-side only), Immigration, Elder Law (Francophone
  seniors 60+ only — noting the age floor so it isn't mis-read as all-ages), Notary services.
- **Ages:** not stated for the ODSP/benefits stream specifically (Elder Law explicitly 60+;
  other streams appear all-ages).
- **Cost/value:** free ("low-income individuals," by appointment).
- **How to apply:** by appointment (intake route not detailed on this page — likely via the
  general CSC Vanier phone line, 613-744-2892, per 04_provlocal's earlier WebSearch-sourced
  number, NOT independently re-confirmed on this specific page this pass); **Legal information
  helpline (advice only, not full representation): 1-877-500-4508.**
- **URLs:** `cscvanier.com/en/legal-services/` — **404, real 404 page, confirming 04_provlocal's
  read** (the URL guess was simply wrong, not a block). `cscvanier.com/en/our-services/clinique-juridique/`
  — LOADED-OK, browser+curl (curl succeeded once the correct URL was found via
  `cscvanier.com/page-sitemap1.xml`, itself found via `cscvanier.com/sitemap_index.xml`), full
  page read, 2026-08-21. Note the sitemap also lists a stale sibling,
  `.../clinique-juridique-old/`, and a French-only twin, `cscvanier.com/services/clinique-juridique-francophone/` — not independently diffed against the English page this pass.
- **Currency evidence:** live page, sitemap-driven discovery, 2026-08-21; page carries an
  active events-calendar widget (0 events found at read time — not itself evidence either way).
- **Confidence:** high on mandate/hook/helpline; medium on the direct intake phone number
  (carried over from 04_provlocal's WebSearch snippet, not independently re-confirmed on this
  specific page).
- **Modality + provenance:** 07_browser. Sitemap enumeration (per the brief's WordPress
  `wp-json`/sitemap-first rule) after the guessed URL 404'd — resolves a LEAD flagged by
  04_provlocal as needing exactly this treatment.
- **Already carried?** `grep -i "vanier"` — no hits. New.

---

### Correction — Ottawa's 211 delivery agent is Community Navigation of Eastern Ontario (CNEO), not an unbranded instance
02_211index's hunt file recorded, as a genuine finding: "no such named platform surfaced as
Ottawa's 211 brand. 211ontario.ca appears to be the single province-wide instance; Ottawa is
served by it directly, not by a separately-branded regional... instance." I did not set out to
check this (it is 02_211index's own modality question, not mine), but tripped over the answer
while chasing the DSOER phone-number discrepancy.

- **Both sides, quoted:**
  - 02_211index (2026-08-21): "no such named platform surfaced as Ottawa's 211 brand."
  - My source, `cneo-nceo.ca` (2026-08-21), the org's own homepage: "**We're here for you.
    We're Community Navigation of Eastern Ontario**... learn how the 211 helpline can help you
    navigate many of life's challenges... Phone 211 / Email gethelp@211ontario.ca." A second
    post on the same page: "211 Day / Journée du 211... When people contact 211 in Eastern
    Ontario, **CNEO navigators** help connect people to community programs... Dial 2-1-1 or
    visit **211easternontario.ca**."
- **My read:** 211ontario.ca is genuinely the shared province-wide SEARCH DATABASE/frontend (as
  02_211index correctly identified), but the humans answering the Ottawa-area 211 PHONE LINE
  are a distinct local charity, Community Navigation of Eastern Ontario (CNEO/NCEO), operating
  its own site (`cneo-nceo.ca`) and its own regional portal (`211easternontario.ca`, not
  independently loaded this pass). This is not a contradiction of 02_211index's platform
  finding, but it does answer the specific "who/what is Ottawa's 211 brand" question they left
  open — the brand is CNEO, one layer behind the shared database.
- **Bonus, tripped over on the same page — not independently chased further:** CNEO's own
  Community Information Bulletin (a live, dated post feed, "Posted: August 21, 2026" etc.) names
  several disability-adjacent Ottawa orgs currently posting there — Epilepsy Ottawa (support
  groups, contact via their own site), and the **ANCHOR program** (Alternate Neighbourhood
  Crisis Response — a non-police mental-health/substance-use crisis response, expanding June
  2026 into Sandy Hill/Vanier/Byward Market/Lowertown/Overbrook). ANCHOR is general
  crisis-response, not disability-gated on its face — flagged as a LEAD for whoever does a
  mental-health-specific pass, not written up as a candidate here (out of my scope this pass,
  per the brief's one-line rule for things tripped over but not pursued).
- **URLs:** `cneo-nceo.ca` — LOADED-OK, browser, full homepage read, 2026-08-21.
- **Confidence:** high (first-party, dated).
- **Modality + provenance:** 07_browser, found incidentally while chasing 04_provlocal's DSOER
  phone-number lead (which itself remains unresolved — see hunt file).

---

## Verified absences / resolved dispositions (not new candidates, but settle prior items)

### Overbrook-Forbes CRC (ofcrc.org) — GENUINELY GONE, verified via Wayback CDX
06_snowball flagged this as "**does not resolve at all (DNS failure)**... neither 'OFCRC still
exists' nor 'OFCRC merged into RRCRC' is independently confirmed... genuine gap."

**Method: Wayback CDX API** (`web.archive.org/cdx/search/cdx?url=ofcrc.org*&output=json`), per
the brief's explicit guidance that this is the correct tool for a dead-domain question (not
another domain probe). Result: the domain's **last recognisably organisational capture is from
2002-2003** (an "Annual Report" page, a French-language "Aider" page, FrontPage server
counters). Every capture from **2022 onward is unrelated SEO/spam content** — keyword-stuffed
pages about "eToro trading," "BetterHelp/Talkspace therapist near me," and similar — the
signature of an EXPIRED DOMAIN THAT WAS RE-REGISTERED BY A SQUATTER, not a live or dormant
organisational site. **Grain: the domain ofcrc.org specifically, not the organisation as a
legal entity** — I cannot independently confirm from this evidence alone whether Overbrook-
Forbes CRC formally dissolved, merged into Rideau-Rockcliffe CRC, or continues under an
unlisted name; what IS now settled is that ofcrc.org has not been a legitimate organisational
web presence since roughly 2002-2003, over two decades, which is strong (though not conclusive)
corroboration for 06_snowball's "merged into RRCRC" theory over "still independently operating."
- **Confidence:** high on the domain-squatting finding; medium on what it implies for the org.
- **Modality + provenance:** 07_browser (curl to the Wayback CDX API, not a domain probe).

### Sandy Hill CHC — resolved: wrong TLD, not a JS-shell block
06_snowball recorded: "Sandy Hill CHC — homepage 200 but only 2,154 bytes (JS-shell),
`/community-supports` 404s. Not resolved."

**Finding: the correct live domain is `sandyhillchc.on.ca`, not `sandyhillchc.ca`.**
`sandyhillchc.ca` genuinely fails DNS resolution (curl: exit 000 / "denied or failed" in
browser) — it is not a JS-shell, it simply does not resolve; 06_snowball's 2,154-byte read must
have come from an intermediate redirect stub or a different, now-dead host. The `.on.ca` site
is a full, current (relaunched July 1, 2026 per its own "Welcome to Our New Website" post),
content-rich site. Its "Programs and Services" nav lists exactly three categories: Primary
Care; Substance Use, Addictions & Mental Health; **Community & Social Services** ("Practical
supports, identification help, food access, neighbourhood programs, and community-building
services that strengthen social well-being" — general low-income/settlement routing language,
no disability-specific term). I was not able to click through into the Community & Social
Services sub-page itself within this pass's time budget (menu interactions on this Next.js site
were inconsistent — see hunt file); the sub-page therefore remains genuinely unread, not a
verified absence of a disability program at Sandy Hill CHC — only a correction of the DOMAIN
block 06_snowball hit, plus a confirmation that no disability-specific program headlines their
top-level nav (consistent with, not contradicting, 06_snowball's original CHC-sweep finding
that none of the four CHCs they DID load had a distinct disability program).
- **Confidence:** high on the domain correction; the underlying disability-program question is
  unresolved, not disproven.
- **Modality + provenance:** 07_browser, curl (domain discovery) + browser (site content).

## Out of scope, tripped over
- **ANCHOR (Alternate Neighbourhood Crisis Response)** — see CNEO section above. General
  mental-health/substance-use crisis response, not disability-gated on its face. Not pursued.
- **Sandy Hill CHC's "Consumption and Treatment Services" closure** (defunded, closed June 15,
  2026) — a harm-reduction program, not disability-hooked. Noted only because it dominates the
  site's current news feed; not a candidate.
