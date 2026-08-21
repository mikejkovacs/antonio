# Ottawa — Axis 5: Military-family / MFRC support — findings

Read 2026-08-21. All URLs `cfmws.ca` render only navigation chrome to a bare `curl` (a Kentico
JS-driven SPA shell) — every `cfmws.ca` body quote below was read via `https://r.jina.ai/https://…`,
which renders the page server-side and returns full text. Plain `curl -sL` against every
`cfmws.ca` URL below returns **200** (so "200" alone is not evidence of content — see the
brief's proxy-200 trap); I mark these **LOADED-OK (200, JS-shell to curl; full content
confirmed via r.jina.ai render)** throughout, and say exactly what the render contained.

**Corrected background fact:** there is no longer an active "CFB Ottawa." CFB Ottawa was formed
in 1972, its two halves informally CFB Ottawa (South) = the former CFB Uplands and CFB Ottawa
(North) = CFB Rockcliffe; the base was closed in the 1990s and most Uplands land went to the
airport. What DND currently operates on the ground is the **Carling Campus** (National Defence
Headquarters, at 60 Moodie Dr) and the **Canadian Forces Support Unit (Ottawa) – Uplands Site**
(where the family-support office below actually sits). So "CFB Uplands and Carling" in the task
brief is the right pair of places, but the current official name for the administrative body is
Canadian Forces Support Unit (Ottawa), not "CFB Ottawa." (WebSearch corroboration only — see hunt
file; not first-party-sourced beyond that.)

---

### Military Family Services – National Capital Region (MFS-NCR)

- **What it is:** The Military Family Resource Centre for Ottawa — CFMWS brands MFRCs by
  region rather than by base name here, so Ottawa's is "Military Family Services - NCR"
  (MFS-NCR), not "Ottawa MFRC." Functionally the same body type as `loc_borden_mfrc` already
  carried for Simcoe.
- **Who runs it:** Canadian Forces Morale and Welfare Services (CFMWS), a federal
  quasi-arm's-length organization under DND; MFS-NCR is its Ottawa/Gatineau regional unit.
  Tier: federal-delivered-locally.
- **Which municipality/municipalities:** Ottawa (the office itself); catchment explicitly spans
  **both the Ontario and Québec sides of the National Capital Region** — see catchment quote.
- **Catchment, in the source's words:** "Finding applicable resources and programs to suit your
  family can feel daunting in a large geographic area such as the National Capital Region
  (NCR)... we are here to listen to your family's unique situation, and work with you to
  determine applicable services within MFS-NCR and the community at large, **in both Ontario
  and Quebec**." No postal-code table published; this is a self-described free-text catchment.
- **Disability hook (quoted):** From the Family Navigation page: "Using a hybrid approach, we
  offer one-on-one navigational support; connectivity to community partners; **respite care
  reimbursement support**; and access to a Sensory Lending Library with **items for both
  children and adults with complex needs**." This is the direct analogue of Borden's "Special
  Needs & Inclusion Support" function — see the two child-finding blocks below for the
  operational detail.
- **Ages:** Not age-gated in the family-navigation prose ("children and adults"); MFS-NCR's own
  nav lists both "Children & Youth" and "Caregivers"/"Elder Care" as separate tracks, so the
  centre itself serves the whole family, not just minors.
- **Cost/value:** Not a fee-for-service body; free navigation/referral. Respite reimbursement
  amounts not published on this page (see Sensory Lending Library block for the one dollar
  figure that IS published, which is a different, national program).
- **How to apply:** Email intake, no form gate: `mfsncr@cfmws.com` (general); phone
  613-998-4888.
- **URLs:**
  - Parent: `https://cfmws.ca/national-capital-region/military-family-services` — LOADED-OK
    (200 to curl, JS-shell; full nav/landing content confirmed via r.jina.ai)
  - Child (Family Navigation): `https://cfmws.ca/national-capital-region/military-family-services/family-navigation`
    — LOADED-OK (same pattern; body quoted above)
  - Child (Connect/contacts): `https://cfmws.ca/national-capital-region/military-family-services/connect-with-mfs-ncr`
    — LOADED-OK; carries the address/phone/team below
  - Note: `https://cfmws.ca/national-capital-region/military-family-services/complex-needs` is a
    **redirect/alias that serves the same Family Navigation page** (identical body content
    confirmed byte-for-byte in the r.jina.ai render) — not a separate page.
- **Contact:** Phone **613-998-4888**; General email **mfsncr@cfmws.com**; in-person at the
  **Uplands Military Community Centre, 330 Croil Pvt, Bldg 471, Ottawa, ON K1V 1J1**, Mon–Fri
  8:00 AM–4:00 PM (closed statutory holidays). Facebook @mfsncr, Instagram @mfsncr_sfmrcn. MFRC
  Social Worker line (from the same page's crisis-contact table): 613-998-4885. All from
  `.../connect-with-mfs-ncr`, read 2026-08-21.
- **Currency evidence:** The page's crisis-resource table carries a live after-hours ops number
  (343-543-0853) and current staff names (Senior Manager PSP Maria Pierre-Noël, Deputy Managers
  Alain Gilbert and Deena Tannous) with direct emails — a staffing directory this granular is
  maintained, not abandoned. Footer copyright "© 2026 CFMWS."
- **Confidence: high.** Independently verifiable (CFMWS is a real, large federal body; MFS-NCR
  is its named regional unit with its own address, phone and staff); every URL loaded via
  r.jina.ai with real body text; catchment and disability hook are both quoted verbatim from the
  source, not inferred; contact verified; currency evidence present.
- **Modality + provenance:** Direct URL probing per the brief (cfmws.ca is the stated real
  domain), following the sitemap.xml to find the `/national-capital-region/` section, then the
  `military-family-services` sub-tree.
- **Already carried?** `grep -i` for "Military Family Services", "MFS-NCR", "Uplands" against
  `data/local_resources.csv` and `data/programs.csv`: **0 hits.** The only `cfmws` hit in the
  repo is the unrelated Borden MFRC row (`loc_borden_mfrc`, a different area's finding). NEW.

---

### MFS-NCR Sensory Lending Library

- **What it is:** A lending library of assistive/sensory devices, run out of MFS-NCR, for
  military-connected children and adults to try before buying.
- **Who runs it:** CFMWS / MFS-NCR (same parent body as above). Tier: federal-delivered-locally.
- **Which municipality/municipalities:** Ottawa (physical/administrative home is MFS-NCR;
  catalog appears to be lend-by-mail/pickup, not confirmed either way).
- **Catchment:** Same as parent MFS-NCR — "military families" in the NCR; not restated
  separately on this page.
- **Disability hook (quoted):** "The sensory lending library allows adults and children who are
  members of military families to **try out a variety of assistive devices**." Categories
  listed verbatim: "Fidget Items · Classroom · Focus · Homework Aids · **Deep Pressure
  Therapy** · **Sensory Processing** · Weighted Items · Gross and Fine Motor Aids · Sleeping
  Aids · Sensory Lights · Auditory Items · **Assistive Devices**." The MFS-NCR landing page
  separately bills it as "Over 100 items available to all Military families."
- **Ages:** Explicitly both — "adults and children."
- **Cost/value:** Not stated as free or paid on this page; framed as a lending library (implying
  no purchase cost), borrow limit is the operational detail: "Once a user is registered, they
  can reserve and sign-out **3 items at a time for a 2-week period**."
- **How to apply:** Register via a Microsoft Forms link (`https://forms.office.com/r/7JBdRvB2NZ`,
  not independently loaded — third-party form host, out of scope to verify further) or email
  `mfsncr-sensorylibrary@cfmws.com`; browse the live catalog at
  `https://www.librarycat.org/lib/MFS-NCR` (TinyCat platform).
- **URLs:**
  - `https://cfmws.ca/national-capital-region/military-family-services/family-navigation/sensory-lending-library`
    — LOADED-OK (200 to curl, JS-shell; body quoted above via r.jina.ai)
  - `https://www.librarycat.org/lib/MFS-NCR` — **403 to plain curl; 429 (rate-limited/CAPTCHA) to
    r.jina.ai**, page title returned before the block was `"MFS NCR library/bibliothèque |
    TinyCat"` — confirms the catalog exists and is named for MFS-NCR, but I could not read its
    contents. Marked **JS-only/blocked**, not verified further.
- **Contact:** `mfsncr-sensorylibrary@cfmws.com` (dedicated mailbox, distinct from the general
  MFS-NCR inbox).
- **Currency evidence:** Same page/site currency signals as the parent (© 2026 footer); the
  registration form and dedicated mailbox being separate from the general inbox suggests active
  administration, but I found no dated artifact specific to this sub-page.
- **Confidence: high** on existence/eligibility/contact; **medium** on "currently operating"
  specifically (no dated news item, just the site-wide 2026 footer and a live, separately-named
  TinyCat catalog).
- **Modality + provenance:** Found via the Family Navigation page's own "Sensory Lending
  Library" link.
- **Already carried?** `grep -i 'Sensory Lending Library'` against both CSVs: **0 hits.** NEW.

---

### Veteran Family Program (VFP) in the National Capital Region

- **What it is:** MFS-NCR's local delivery of the national Veteran Family Program — support for
  families navigating a member's transition out of the military, with a specific track for
  **medical release**.
- **Who runs it:** CFMWS / MFS-NCR. Tier: federal-delivered-locally.
- **Which municipality/municipalities:** Ottawa (NCR).
- **Catchment:** Not restated separately from the parent MFS-NCR catchment (NCR, both Ontario
  and Québec sides).
- **Disability hook (quoted):** The page routes explicitly by release type: "If you are
  navigating a **medical release process**, please connect with our Veteran Family Program
  Coordinator (VFPC). If you are navigating a **non-medical release**, please connect with the
  Family Transition Advisor." Under "Explore" it links **Care for the Caregiver** ("Operational
  Stress Injury education and self-care tools to support the caregiver role"), **Couples
  Overcoming PTSD Everyday (COPE)**, a monthly briefing on the **CAF Long Term Disability
  Vocational Rehabilitation Program**, the **Veteran Family Telemedicine Service (MAPLE)**,
  **Spousal Resiliency Program**, and **OSISS Family Peer Support** ("For CAF members, Veterans
  and their families experiencing an operational stress injury"). This is the disability/family
  axis this program covers — mental-health/OSI-anchored, not developmental disability.
- **Ages:** Not age-gated; adult-member/spouse-and-family oriented by nature (transition
  programming).
- **Cost/value:** Free; no fees stated anywhere on the page.
- **How to apply:** Email the coordinator directly: `mfsncr-vfp@cfmws.com`.
- **URLs:**
  - `https://cfmws.ca/national-capital-region/military-family-services/transition-support` —
    LOADED-OK (200 to curl, JS-shell; body quoted above via r.jina.ai). Note: this URL's
    on-page breadcrumb self-identifies as `.../military-family-services/veterans`, i.e. the
    site's internal routing has two live paths to the same content.
  - `https://cfmws.ca/national-capital-region/military-family-services/veterans/care-for-the-caregiver`
    — LOADED-OK (200 to curl; content confirmed present via the transition-support page's own
    embedded summary, not separately re-rendered).
- **Contact:** `mfsncr-vfp@cfmws.com`. Same physical office/phone as MFS-NCR (613-998-4888).
- **Currency evidence:** The page lists a **recurring live event** — "General Information
  Briefing: CAF LTD Vocational Rehabilitation Program... Third Wednesday of each month 11am-12pm
  virtual" — a specific, dated recurring commitment, stronger currency evidence than a static
  page.
- **Confidence: high.** Meets all six tests — independently verifiable, URLs loaded and quoted,
  catchment matches parent MFS-NCR, disability/OSI hook is explicit and quoted, contact
  verified, and a recurring monthly session is live evidence of current operation.
- **Modality + provenance:** Found via the "veteran-family-program" link surfaced from the
  `support-to-families-with-special-needs` widget page, then followed to the NCR-specific
  transition-support tree.
- **Already carried?** `grep -i 'Veteran Family Program'` against both CSVs: **0 hits.** NEW.

---

### Veterans Affairs Canada – Ottawa Area Office

- **What it is:** The local VAC office for the Ottawa area — this is the "local delivery agent"
  distinct from the national VAC program the task asked me to find, per the scope rules
  (national VAC benefits are presumably already carried; this is the physical Ottawa door).
- **Who runs it:** Veterans Affairs Canada (federal department). Tier:
  provincial/federal-delivered-locally (federal, delivered from a local office).
- **Which municipality/municipalities:** Ottawa.
- **Catchment, in the source's words:** VAC's own contact-us page does not publish a catchment
  boundary for the Ottawa office (area offices are listed by city, not by served region on that
  page). The **Champlain Healthline directory** record (a corroborating source, not first-party)
  states catchment as "**Area Served: Eastern Ontario**" — flagged per the brief as directory
  info, weaker than first-party, not to be presented as VAC's own claim.
- **Disability hook (quoted):** From the Champlain Healthline record (corroborating a function
  VAC's own pages describe in pieces): "Counsels and advises Veterans and their dependents
  concerning entitlement under Veteran's Legislation... accepts and initiates applications for
  Veterans' benefits including health care applications... **assessment of Veterans with
  physical or mental disabilities and placement in an appropriate treatment centre: Perley and
  Rideau Veterans' Health Centre**." VAC's own site corroborates disability benefits as a core
  function department-wide (see BPA block below, which is explicitly disability-benefits-only
  and IS first-party-sourced with this exact language).
- **Ages:** Not age-gated; veterans and their dependents (our 0–65 population bound applies to
  a dependent with a disability, not the veteran themselves necessarily).
- **Cost/value:** Free (a government office; "Fees: None" per the directory record).
- **How to apply:** "Call to apply" — 1-866-522-2122 (toll-free), or via My VAC Account online.
- **URLs:**
  - `https://www.veterans.gc.ca/en/contact-us` — LOADED-OK via r.jina.ai (200); direct curl to
    the equivalent `/eng/contact/offices` path **404'd** (wrong guessed path; the live path is
    `/en/contact-us`). Body quoted: "### Ottawa Office / 2323 Riverside Drive / 2nd Floor, Suite
    1 / Ottawa, ON / K1A 0P5 / Hours: Monday to Friday, 8:30 to 4:30, local time. / Telephone:
    1-866-522-2122 / Language Offered: English/French."
  - Corroborating child: `https://www.champlainhealthline.ca/displayService.aspx?id=210932` —
    LOADED-OK (200, 17,715 bytes). Directory record, "last completely updated May 20, 2026."
- **Contact:** 1-866-522-2122 (toll-free); TTY Information 1-833-921-0071, Crisis
  1-800-567-5803 (per the Healthline record); address as above.
- **Currency evidence:** The live `veterans.gc.ca/en/contact-us` page is the department's own
  current office directory (first-party, no dated artifact needed beyond being the live,
  actively-served page) — and the Healthline record's own "last completely updated" stamp of
  2026-05-20 corroborates it independently. Two independent sources agree on the same address
  within the last 3 months.
- **Confidence: high.**
- **Modality + provenance:** WebSearch ("Veterans Affairs Canada district office Ottawa Ontario
  location address") because the guessed direct URL 404'd; corroborated first-party on VAC's own
  contact-us page and the Champlain Healthline directory.
- **Already carried?** `grep -i 'VAC Ottawa'` and `grep -i 'veterans.gc.ca'` against both CSVs:
  **0 hits.** NEW — and note this is explicitly the LOCAL delivery office, not the national
  program, so it is in scope per the brief even if VAC's national disability pension itself
  turns out to already be carried elsewhere in Layer 1 (I did not check that; out of my axis).

---

### Bureau of Pensions Advocates (BPA) – Ottawa

- **What it is:** VAC's own free legal-representation service for veterans appealing a
  disability-benefits decision — this is the single most disability-specific find on this axis.
- **Who runs it:** Veterans Affairs Canada — "a nation-wide organization of **lawyers within
  Veterans Affairs Canada**." Tier: federal-delivered-locally (one of only three Ontario BPA
  offices — Ottawa, Toronto — the others are out-of-province).
- **Which municipality/municipalities:** Ottawa (office address); represents veterans at
  hearings nationally, but the Ottawa office is the physical/local door for this area.
- **Catchment:** Not stated as a discrete boundary on VAC's own BPA page (the page lists offices
  by city, national mandate). Given Toronto also has its own BPA office, Ottawa's most plausibly
  covers Eastern Ontario, matching the VAC Area Office's directory-stated catchment above — but
  **this specific claim is inferred, not sourced**, and I am flagging it as such rather than
  asserting it.
- **Disability hook (quoted), from VAC's own page:** "Have you made an application for
  disability benefits and received a decision from Veterans Affairs Canada? If your application
  was rejected or you received less than you expected, you can review or appeal that decision,
  and the Bureau of Pensions Advocates can help." And: "the Bureau of Pensions Advocates
  (BPA)... can provide you with **free legal advice and representation**." And on eligibility:
  "If you have applied for disability benefits from Veterans Affairs Canada and have received a
  response related to that application, you qualify for support from the Bureau of Pensions
  Advocates. **There is no application form** to request the help of the Bureau of Pensions
  Advocates." And on outcome: "The Bureau of Pensions Advocates (BPA) represents the **vast
  majority of Veterans** at [Veterans Review and Appeal] Board hearings."
- **Ages:** Not age-gated (adult veteran population; a dependent under 65 with a disability
  would access this only through the veteran's own claim, not directly).
- **Cost/value:** Free legal advice and representation — explicit, no fee mentioned anywhere.
- **How to apply:** No form — contact directly by phone.
- **URLs:**
  - `https://www.veterans.gc.ca/eng/about-us/organization/bureau-pensions-advocates` —
    LOADED-OK via r.jina.ai (200); direct curl not separately re-tested (same domain/pattern as
    the contact-us page above, confirmed JS-shell-to-curl / full-render-to-jina).
  - Office list is on the same `contact-us` page as the VAC Area Office above (not a separate
    URL): "### Bureau of Pensions Advocates (BPA) Ottawa / 2nd floor / Billings Tower / 2323
    Riverside Drive / Ottawa, ON K1A 0P5 / Telephone: 1-877-228-2250 / Language Offered:
    English/French." — same building as the VAC Area Office (Billings Bridge Plaza / Billings
    Tower, 2323 Riverside Dr).
- **Contact:** 1-877-228-2250; 2323 Riverside Drive, 2nd Floor, Ottawa, ON K1A 0P5.
- **Currency evidence:** Same live first-party VAC contact-us page as the Area Office finding;
  the BPA's own about-page links forward to "how to review or appeal a decision" and to the
  Veterans Review and Appeal Board's own live site, i.e. an actively maintained cross-linked
  process description, not an orphaned page.
- **Confidence: high** on existence, mandate, contact and free-legal-help hook (all first-party,
  quoted verbatim); **low** specifically on the Eastern-Ontario catchment claim, which is
  inferred not sourced — flagged above, do not ship that line without independent confirmation.
- **Modality + provenance:** Found on the same `veterans.gc.ca/en/contact-us` page load as the
  VAC Area Office, then followed the "Learn more about the Bureau of Pension Advocates" link
  from the CFMWS NCR transition-support page, which is where this office first surfaced.
- **Already carried?** `grep -i 'Bureau of Pensions Advocates'` against both CSVs: **0 hits.**
  NEW.

---

### CAF Transition Centre – Ottawa

- **What it is:** A physical, base-level office that supports releasing CAF members (and by
  extension their families) through the formal transition-from-military process. This is the
  DND/CAF-side counterpart to VAC's Area Office — different department, adjacent function.
- **Who runs it:** Department of National Defence / CAF (not CFMWS, not VAC). Tier:
  federal-delivered-locally.
- **Which municipality/municipalities:** Ottawa.
- **Catchment:** Not stated on the page I loaded (a bare office-address listing; no separate
  descriptive page was found in this pass).
- **Disability hook:** **Not established at the six-test bar.** I did not find eligibility prose
  connecting this specific office to disability services — the transition process broadly
  touches medical-release members (who may have a service-related disability), but I have no
  quoted disability-relevance language from the office's own page, only an address. This is a
  **lead, not a find.**
- **Ages:** N/A — not established.
- **Cost/value:** Not established.
- **How to apply:** Not established beyond the address.
- **URLs:** The only content I have is embedded in the `veterans.gc.ca/en/contact-us` office
  list (a VAC page listing DND facilities, unusual but as-published): "### CAF Transition
  Centre - Ottawa / 1745 Alta Vista Drive / Ottawa, Ontario / Language Offered: English/French."
  I did not separately locate or load a DND-hosted page for this specific office (out of budget
  for this pass) — **JS-only/not independently verified beyond this one listing.**
- **Contact:** Address only — 1745 Alta Vista Drive, Ottawa, Ontario. No phone/email captured in
  this pass.
- **Currency evidence:** None beyond appearing on the live VAC contact-us page alongside
  currently-operating offices.
- **Confidence: low.** Existence is corroborated by a first-party-adjacent source (VAC's own
  office directory lists it), but disability relevance, catchment, ages, cost, and how-to-apply
  are all unestablished. **Recorded as a lead per the brief's definition** ("a candidate without
  these [six tests] is a lead, not a find").
- **Modality + provenance:** Surfaced incidentally while reading the VAC contact-us office list
  for the BPA and Area Office entries above.
- **Already carried?** `grep -i 'CAF Transition Centre'` against both CSVs: **0 hits.** NEW (as
  a lead).

---

## Checked and NOT elevated to a candidate (leads/context only — not findings)

- **Canadian Forces Family Information Line (FIL), 1-800-866-4546.** Explicitly checked per the
  task ("how it connects to Ottawa specifically"). **Verified: it is a single national line**
  ("Our counsellors are a team of helping professionals... 365 days a year, 24 hours a day"),
  bilingual, and MFS-NCR simply lists it as one of several "Key Contacts" alongside genuinely
  local numbers (MP non-emergency, Ottawa Distress Centre, etc.) on its own contact page. There
  is **no Ottawa-specific FIL branch, office, or local number** — it is the same
  1-800-866-4546 / FIL-LIF@cfmws.com nationwide. Not a candidate (no local delivery
  distinguishes Ottawa); recorded here so the "how does it connect locally" question in the
  task is answered rather than left open. Source: `cfmws.ca/national-capital-region/
  military-family-services/transition-support` (r.jina.ai render) and
  `cfmws.ca/support-services/family-information-line` (linked, not independently re-loaded).

- **National Child and Youth Disability Reimbursement Program (Support Our Troops).** A real,
  substantial, disability-specific program — up to $2,500/child/fiscal year (up to $1,500 for
  assessments/therapies, up to $1,000 for equipment) for CAF-family school-aged children with
  disabilities — but it is **run by Support Our Troops, a national charity, with no Ottawa- or
  NCR-specific delivery, office, or catchment.** MFS-NCR's own "Families with Children & Youth
  with Disabilities" page simply links out to it as a national resource
  (`supportourtroops.ca/Get-Support/Special-Needs-Grant`). Per the brief's scope rule ("only
  their local delivery agent... is a candidate") this does not clear the bar for THIS axis —
  it is not a local Ottawa body, it is a national program Ottawa families happen to also be
  eligible for, identically to every other CAF family in Canada. Flagging its existence for the
  record since it is a strong disability-relevant resource this landscape does not otherwise
  carry anywhere, but **not writing it up as an Ottawa candidate.** Source:
  `cfmws.ca/support-services/education/education-supports/national-child-and-youth-disability-
  reimbursement-program` (r.jina.ai render, quoted dollar figures above).

## The continuity problem (military postings resetting provincial disability waitlists)

**I did not find a program, on either the CFMWS/MFS-NCR side or the VAC side, that names and
solves this specific problem** — i.e., nothing published states "we hold/transfer/expedite a
child's DSO, Passport, or school-based-support waitlist position across a posting." This is
**not a full verified absence** by the brief's bar (I did not enumerate and sweep every
plausible provider's own site — e.g. I did not check DSO Ontario's or the school boards' own
sites for a military-family fast-track clause; that is other axes' territory and outside this
axis's provider set). What I DID check, and what came back:
- MFS-NCR's "Family Navigation" service (see above) offers general one-on-one navigation and
  "connectivity to community partners" — the closest fit, but its own prose never names
  waitlist portability or continuity across a posting specifically.
- The national "Families with Children & Youth with Disabilities" page, the "Guide to Working
  with Military-Connected Children and Youth" page, and a WebSearch combining "military family
  posting waitlist reset disability services DSO Passport Ontario continuity CFMWS" all came
  back with **no program addressing this named problem.**
- **Grain of this check:** CFMWS's own national and NCR-regional web presence, plus one
  WebSearch pass. **Method:** direct URL read (r.jina.ai render) of the pages most likely to
  carry this content, plus a targeted WebSearch. **This is a genuine gap I am flagging as
  unresolved, not a claim that no such help exists anywhere** — it may sit inside DSO's or a
  school board's own posting/transfer-priority policy, which is outside this axis's provider
  set to check.

---

## Summary of new candidates on this axis

| Name | Confidence | Already carried? |
|---|---|---|
| Military Family Services – NCR (MFS-NCR) | high | NEW |
| MFS-NCR Sensory Lending Library | high (medium on currency) | NEW |
| Veteran Family Program in NCR | high | NEW |
| Veterans Affairs Canada – Ottawa Area Office | high | NEW |
| Bureau of Pensions Advocates (BPA) – Ottawa | high (low on catchment claim only) | NEW |
| CAF Transition Centre – Ottawa | low (lead only) | NEW (lead) |
