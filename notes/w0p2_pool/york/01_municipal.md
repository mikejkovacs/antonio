# York W0P2 — FINDER 01 — MUNICIPAL SITES (all nine lower-tier municipalities)

STATUS: IN PROGRESS (2026-08-19). Re-saved as the sweep proceeds.

Lead finder personally covers: **Markham · Whitchurch-Stouffville · Georgina** (the three with NO
recreation_fee_subsidy row in the inventory) **plus Aurora · King · East Gwillimbury** (sub-agent B
could not launch — concurrency limit — so the lead absorbed them).
Sub-agent A (opus, declared): Vaughan · Richmond Hill · Newmarket → `01_municipal_subA.md`.

---

# MARKHAM (City of Markham, markham.ca)

**METHOD NOTE — the URL-path trap fired here exactly as the brief predicted.** Markham's corporate
AODA/accessibility page (`/diversity-equity-inclusion-and-accessibility/accessibility`) is a
compliance-documents page ONLY — multi-year plan, status reports, customer-service policy — with
**zero family-facing programs**. Every Markham disability program is filed elsewhere, and the single
richest page in the whole city sits under **`/seniors-older-adults/`** despite being a 4–18-year-old
camp/recreation page. A benefits-shaped crawl or a path filter misses it.

### Markham Inclusion Services (adapted programs · 1:1 camp inclusion staff · inclusion volunteer · external support person)
- **What it is:** The City of Markham's recreation inclusion service — adapted programs run year-round, one-to-one summer camp inclusion staff, a program inclusion volunteer, and free registration for a family's own external support person in any program, camp, drop-in, public swim or public skate.
- **Who runs it:** City of Markham, Recreation Services (Inclusion Supervisor) — municipal (lower-tier)
- **Catchment:** City of Markham recreation programs and camps (municipal residents/registrants)
- **Disability hook:** QUOTED — "Extra support may be required for camp or program participation if: Extra support is required at school in the classroom. · A physical, development, and or learning disability exists. · Extra support is needed at home for basic care (toileting, feeding, changing, etc). · Participant has a safety plan in place with their educational institution. · There are behaviours that need to be managed that could affect the safety of the participant or other participants, such as biting, pinching, slapping, or running." Also: "Some participants with special needs may benefit from the additional support of a volunteer…" and "Families are welcome to bring their own external support person, at no charge, to any recreation program or camp to support a participant with special needs."
- **Ages:** not stated for adapted programs (all-ages recreation); camp inclusion is camp-age; inclusion VOLUNTEERS are themselves "14 and 15 years of age"; external support person must "be 16 years or older"
- **Cost / value:** external support person admitted **at no charge** ("to have the support person registered at no cost"); 1:1 camp inclusion staff carries no extra camp fee (see Camp Inclusion Services below)
- **How to apply:** register for the program through the PerfectMind booking system, then complete the **Participant Intake Application** form; contact the Inclusion Supervisor at Inclusion@markham.ca. For an external support person in a drop-in/swim/skate: register the participant first, then email Inclusion@markham.ca to have the support person registered at no cost.
- **URLs:**
  - https://www.markham.ca/about-the-city-of-markham/seniors-older-adults/seniors-resources-support/inclusion-services-financial-assistance — LOADED-OK (WebFetch + r.jina.ai raw text)
  - https://www.markham.ca/sports-recreation-fitness/sports-recreation-programs/registration-general-information/participant-intake-application — linked from the above (intake form)
  - https://cityofmarkham.perfectmind.com/Clients/BookMe4?widgetId=bfd08479-60d6-43d9-b586-5b4c8305a003 — JS-only (PerfectMind adapted-programs widget)
  - https://www.markham.ca/about-the-city-of-markham/diversity-equity-inclusion-and-accessibility/accessibility — LOADED-OK (compliance docs only; does NOT link this program)
- **Contact:** Inclusion@markham.ca (inclusion supervisor); 905.477.5530; 101 Town Centre Boulevard, Markham, ON L3R 9W3 — all from the inclusion page / camp inclusion page
- **Currency evidence:** live PerfectMind registration widget; current-season camp registration deadline published (May 19); accessibility page carries a March 2025 Level Access conformance statement and a Multi-Year Accessibility Plan 2025–2029, so the site is actively maintained
- **Confidence:** high — quoted eligibility prose, named intake route, live booking system, staffed inbox
- **Modality + provenance:** 01 municipal — markham.ca/sitemap.xml enumeration (649 URLs, curl+grep) surfaced the DEIA tree; the inclusion page itself was found only via a WebSearch result title, because it is filed under `/seniors-older-adults/`
- **New?** NOT in the York inventory. No Markham inclusion/adapted-recreation row exists.

### Camp Inclusion Services — City of Markham
- **What it is:** One-to-one inclusion support staff attached to City of Markham summer camps for campers who need extra support, at no additional camp fee.
- **Who runs it:** City of Markham, Recreation Services — municipal
- **Catchment:** City of Markham summer camps
- **Disability hook:** QUOTED — eligibility indicators are "A physical, development, and or learning disability exists"; "Extra support is required at school in the classroom such as resource assistant"; behaviours needing management for safety. Page framing: "The City of Markham welcomes campers of all abilities and ensures we make our best effort to support the diverse needs of our campers."
- **Ages:** camp age (not separately published on the inclusion-camps page)
- **Cost / value:** QUOTED — "If a family registers for inclusion support, there are no additional camp fees for that week of camp. Some specialty camps may require additional material fees."
- **How to apply:** register online for Inclusion Support by the **May 19** deadline, then email Inclusion@markham.ca with camp details; an intake meeting follows to confirm arrangements
- **URLs:** https://www.markham.ca/sports-recreation-fitness/sports-recreation-programs/camps/summer-camps/inclusion-camps — LOADED-OK
- **Contact:** Inclusion@markham.ca; 905.477.5530; 101 Town Centre Blvd, Markham ON L3R 9W3 — from the inclusion-camps page
- **Currency evidence:** current-season May 19 registration deadline published; page sits inside the live summer-camps tree alongside 2026 camp programming pages
- **Confidence:** high
- **Modality + provenance:** 01 municipal — markham.ca sitemap enumeration
- **New?** NOT in inventory. (Closely related to the row above; a verifier may prefer one row with camp as a sub-fact, or two.)

### Assisted Collection Service (assisted recycling & garbage collection) — City of Markham
- **What it is:** Curbside waste and recycling collected from the house rather than the curb for residents who cannot place material at the curb because of a disability.
- **Who runs it:** City of Markham (Waste Management / Contact Centre) — municipal
- **Catchment:** City of Markham curbside-collection households
- **Disability hook:** QUOTED — "If you are unable to place your recycling and garbage material at the curb due to a temporary or permanent physical disability, you may qualify for Markham's Assisted Recycling Collection Service."
- **Ages:** no age limit published (disability-tested, not age-tested) — in-scope for 0–65
- **Cost / value:** no fee published; the service is the benefit
- **How to apply:** three routes — (1) download/print the application form PDF, **physician's certification required**; (2) in person at the Markham Civic Centre Contact Centre (page notes this is "currently unavailable"); (3) by phone 905.477.5530 (Mon–Fri 8:30–4:30). Completed forms mailed or emailed to Attention: Contact Centre — Assisted Recycling Collection Services, City of Markham, 101 Town Centre Boulevard, Markham ON L3R 9W3 / customerservice@markham.ca
- **URLs:** https://www.markham.ca/neighbourhood-services/recycling-garbage/assisted-collection-service — LOADED-OK
- **Contact:** 905.477.5530; customerservice@markham.ca — from the same page
- **Currency evidence:** page carries a current operational note (in-person channel "currently unavailable") and current Contact Centre hours; no explicit date stamp — MEDIUM on currency, HIGH on existence
- **Confidence:** high on existence and eligibility; medium on currency (no date stamp on the page)
- **Modality + provenance:** 01 municipal — markham.ca/sitemap.xml grep on `assist`
- **New?** NOT in inventory. Nothing in the York inventory covers assisted waste collection for any municipality — this is likely a **nine-municipality pattern** worth checking across the board.

### City of Markham Financial Assistance (recreation) — EXISTS, NO PUBLISHED ELIGIBILITY → PHONE
- **What it is:** A City of Markham recreation fee assistance offer with no published criteria — the city invites a phone call.
- **Who runs it:** City of Markham Recreation — municipal
- **Catchment:** City of Markham programs
- **Disability hook:** NO-ELIGIBILITY-PROSE. The whole published text is: "We want everyone to use our programs. If you can't afford a program, we may be able to help you. Please call us at 905.477.7000 extension 6258." No income test, no dollar amount, no disability stream, no renewal window is published anywhere on markham.ca.
- **Ages:** not published
- **Cost / value:** not published
- **How to apply:** phone 905.477.7000 ext. 6258
- **URLs:** https://www.markham.ca/about-the-city-of-markham/seniors-older-adults/seniors-resources-support/inclusion-services-financial-assistance — LOADED-OK (the only page that mentions it)
- **Contact:** 905.477.7000 ext. 6258 — from that page
- **Currency evidence:** published on a currently-maintained page alongside the live inclusion service
- **Confidence:** high that a discretionary municipal fee-assistance offer exists; **low** on every operational detail
- **Modality + provenance:** 01 municipal
- **New?** NOT in inventory.
- **DISPOSITION NOTE:** this settles Markham's `recreation_fee_subsidy` cell as **PRESENT-BUT-UNPUBLISHED**, not as an absence. Markham's published routes are (a) this discretionary city line, (b) **York Region PLAY** (already carried), and (c) **Canadian Tire Jumpstart, of which Markham's Recreation Department is itself the local Chapter** — see below. Settling the city line's criteria requires a phone call → logged to the phone ledger.

### Canadian Tire Jumpstart — City of Markham is the local Chapter (delivered by Markham Recreation)
- **What it is:** Markham's Recreation Department operates as the local Canadian Tire Jumpstart Chapter, identifying children in financial need and delivering the grant locally.
- **Who runs it:** national charity delivered by a municipal department — City of Markham Recreation Department
- **Catchment:** QUOTED — "National in scope, but local in focus… Markham, through its Recreation Department, is one such Chapter. The City, working together with Canadian Tire Associate Dealers, identifies children who would benefit from Canadian Tire Jumpstart® and ensures effective delivery of the program."
- **Disability hook:** NO-ELIGIBILITY-PROSE — Jumpstart's published Markham criteria are financial-need + age only, with no disability hook stated on this page
- **Ages:** QUOTED — "Eligible applicants include children and youth between the ages 4 and 18 years of age."
- **Cost / value:** QUOTED — "Children are eligible for up to $600 per calendar year; maximum $300 for the same sport"; "$150 per application"; "Funding should be for a sustained program that lasts a season. One week camps are not eligible."
- **How to apply:** jumpstart.canadiantire.ca
- **URLs:** https://www.markham.ca/about-the-city-of-markham/seniors-older-adults/seniors-resources-support/inclusion-services-financial-assistance — LOADED-OK
- **Contact:** via the Markham inclusion/financial-assistance page
- **Currency evidence:** current dollar caps published on a live city page
- **Confidence:** high on the facts; the scope call is the issue
- **Modality + provenance:** 01 municipal
- **New?** NOT in inventory
- **DISPOSITION NOTE:** likely **OUT-OF-SCOPE as a row** (generic financial-need, no disability hook) but valuable as **routing knowledge**, and the municipal-chapter delivery fact is genuinely local and non-obvious. Flagging for the verifier rather than deciding.

---
(Whitchurch-Stouffville, Georgina, Aurora, King, East Gwillimbury to follow; sub-agent A covers
Vaughan, Richmond Hill, Newmarket.)
