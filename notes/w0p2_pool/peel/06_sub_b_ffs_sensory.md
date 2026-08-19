# FINDER 06 SUB-AGENT B — Peel — (c) Fee-for-service developmental-services layer + (d) Deaf/HoH/Blind/Low-vision/Deafblind

STATUS: IN PROGRESS (re-saved as work proceeds)

## BROWSER-NEEDED
(pending — see end)

## CANDIDATES

### Canadian Hearing Services (CHS) — Mississauga office (Peel Region)
- **What it is:** The Peel-serving branch office of Ontario's largest Deaf/hard-of-hearing service agency — a hearing clinic plus the delivery point for CHS's non-clinical Deaf/HoH programs.
- **Who runs it:** Canadian Hearing Services (charity, registration 106846926RR0001), provincially/United-Way funded charity delivered locally.
- **Catchment:** "CHS Mississauga has been serving the communities of Peel Region including Mississauga, Oakville, Brampton, Milton, Halton Hills, Caledon and Dufferin County since 1985." (Wayback capture of chs.ca/contact/locations/mississauga-peel-region, 2024-01-24). Live page confirms the same address.
- **Disability hook:** Programme eligibility is explicitly Deaf/hard-of-hearing. General Support Services: "We serve: individuals aged 16 and over who are Deaf and hard of hearing / families with children under age 16 who are Deaf or hard of hearing". Connect Mental Health Counselling: "professional services to Deaf and hard of hearing individuals age 16 and over, who are living with mental health issues or other serious challenges." Deafblind Services: "intervenors provide the visual and auditory information necessary to enable people with Deafblindness to interact successfully with other people and their environment."
- **Ages:** Hearing clinic — "Hearing tests are available starting from age 5 years and older." General Support Services — 16+ directly, plus families with children under 16. Connect Mental Health Counselling — 16+. Hearing Care counselling — 55+ (out of V1 population). Deafblind Services — no published age bound.
- **Cost / value:** Non-clinical programmes: "Our services are free-of-charge, confidential" (General Support Services, Connect counselling); "Deafblind Services are available free of charge." Hearing clinic: "Hearing tests are free for individuals 55 years and older. For those under 55, there is a charge of $80. Additionally, fees may apply for tests conducted for employment purposes, reports, or application completions." Funding route: direct/free (charity + ministry + United Way), not Passport/SSAH/OAP. Hearing aids purchasable with ADP.
- **How to apply:** Clinic — book online at chs.ca/hearing-clinics/mississauga or call 1‑866‑518‑0000 (no referral required). General Support Services — email generalsupportservices@chs.ca or 1‑866‑518‑0000 / TTY 1‑877‑215‑9530. Connect Mental Health — connectmentalhealth@chs.ca. Deafblind Services — Deafblindservices@chs.ca.
- **URLs:**
  - https://www.chs.ca/hearing-clinics/mississauga — LOADED-OK (curl w/ browser UA; WebFetch is 403 on chs.ca)
  - https://www.chs.ca/contact/locations/mississauga-peel-region — 301 → /hearing-clinics/mississauga (LOADED-OK via redirect)
  - https://www.chs.ca/service/general-support-services — LOADED-OK
  - https://www.chs.ca/service/connect-mental-health-counselling-services — LOADED-OK
  - https://www.chs.ca/service/deafblind-services — LOADED-OK
  - https://www.chs.ca/service/employment — LOADED-OK (employer-facing)
  - https://www.chs.ca/employment-services-for-job-seekers — LOADED-OK (redirects to /service-for-individuals)
  - https://www.chs.ca/sitemap.xml — LOADED-OK (572KB, full enumeration)
  - https://www.chs.ca/contact-us/programs — 403 ("You are not authorized to access this page")
  - https://web.archive.org/web/20240124113036/https://www.chs.ca/contact/locations/mississauga-peel-region — LOADED-OK
- **Contact:** 2227 South Millway, Suite 104, Mississauga, ON L5L 3R6. Phone 1‑866‑518‑0000, TTY 1‑877‑215‑9530, Fax 1‑855‑259‑8152, audiology@chs.ca. Hours Mon–Fri 9am–5pm. Free parking in lot; wheelchair accessible; languages English, ASL. (Address + hours + phone on the live /hearing-clinics/mississauga page; fax/email/accessibility detail from the archived Peel location page.)
- **Currency evidence:** Live clinic page carries "Copyright © 2026 Canadian Hearing Services"; live booking flow and 2026 fee schedule ($80 under 55, free 55+, 90-day trial) published on the page; sitemap is actively regenerated.
- **Confidence:** high — for the office's existence, address, catchment, and the free non-clinical programmes.
- **Modality + provenance:** Direct URL probe of chs.ca/locations (403 via WebFetch) → sitemap.xml enumeration (depth 1) → /contact/locations/mississauga-peel-region (depth 2) → live clinic page + Wayback for catchment prose (depth 3). Service pages enumerated from the same sitemap.

### CHS Ontario Interpreting Services (ASL/LSQ interpreting) — Peel coverage
- **What it is:** CHS's sign-language interpreting booking service, used by Deaf residents (and by the organisations serving them) for medical, legal and personal appointments.
- **Who runs it:** Canadian Hearing Services (charity, provincially funded).
- **Catchment:** Booked centrally; the Mississauga office's stated catchment ("Peel Region including Mississauga, Oakville, Brampton, Milton, Halton Hills, Caledon and Dufferin County") is CHS's service area for the region.
- **Disability hook:** Service is for Deaf, deafened and hard-of-hearing people needing ASL/LSQ interpretation — see /service/chs-interpreting-services.
- **Ages:** not age-bounded as published.
- **Cost / value:** Fee schedule / terms published at /chs-interpreting-services-terms-and-conditions-service. Not a Passport/SSAH/OAP route.
- **How to apply:** "Book Interpreter" at https://www.chs.ca/book-sign-language-interpreter
- **URLs:** https://www.chs.ca/service/chs-interpreting-services (in sitemap); https://www.chs.ca/book-sign-language-interpreter (in sitemap); https://www.chs.ca/chs-interpreting-services-terms-and-conditions-service (in sitemap) — all ENUMERATED FROM SITEMAP, NOT INDIVIDUALLY LOADED in this run.
- **Contact:** 1‑866‑518‑0000 / TTY 1‑877‑215‑9530.
- **Currency evidence:** "Book Interpreter" is a persistent primary nav item on every live 2026 CHS page loaded.
- **Confidence:** medium — the service is unambiguously live, but I did not individually load the interpreting service pages to quote catchment/fee prose. Treat as depth on the CHS row, not a standalone row.
- **Modality + provenance:** CHS sitemap enumeration, depth 1.

### Vision Loss Rehabilitation Canada / Ontario (VLRO) — Halton/Peel office, Mississauga
- **What it is:** The clinical vision-rehabilitation body (occupational-therapy-style low-vision, orientation & mobility, independent living skills, assistive technology training) with a physical Halton/Peel office in Mississauga. This is the *clinical* arm; CNIB Foundation is the separate community/peer arm.
- **Who runs it:** Vision Loss Rehabilitation Canada (health-service organisation, Charitable Registration No. 708628896RR0001), a CNIB partner body; provincially funded / OHIP-adjacent, delivered locally.
- **Catchment:** Location listed under Ontario as "**Halton/Peel** — 10 Kingsbridge Garden Cir, Unit 402, Mississauga ON, L5R 3K6" on the national /en/locations page. The office name is itself the catchment statement.
- **Disability hook:** "Is your vision loss affecting your independence, safety and mobility? If so, you might benefit from vision loss rehabilitation therapy… Does vision loss make it challenging to do things on a day-to-day basis? (i.e. reading the newspaper, preparing meals, looking after a home, personal care, navigating stairs/curbs, travelling safely, care of others, getting job ready etc.) If you have answered yes to any of these questions you may be eligible for our services." (/en/patients-families/getting-started)
- **Ages:** All ages. Children have a distinct route: "Referrals for Children — To get started, speak to your ophthalmologist, optometrist or health care professional about your child's vision."
- **Cost / value:** No fee published for the general (non-veteran) stream — it is a funded health service. A separate Veterans stream is covered by VAC/Medavie Blue Cross POC-14, "up to 40 hours of service per year". Not a Passport/SSAH/OAP route.
- **How to apply:** Self/community referral — online form at /en/referrals/self-and-community/make-referral, or download the Community Referral Form PDF and fax to 1‑844‑268‑7294; or call 1‑844‑887‑8572. Eye-care professionals use the patient referral form. "Our friendly and experienced client navigators will contact you within an average of 10 days."
- **URLs:**
  - https://visionlossrehab.ca/en/locations — LOADED-OK (Halton/Peel entry with address)
  - https://visionlossrehab.ca/en/patients-families/getting-started — LOADED-OK
  - https://visionlossrehab.ca/en/programs-and-services-0/primary-services — LOADED-OK
  - https://visionlossrehab.ca/en/referrals/self-and-community/make-referral — LOADED-OK
  - https://visionlossrehab.ca/en/eligibility — LOADED-OK (Veterans-specific)
  - https://www.visionlossrehab.ca/sitemap.xml — LOADED-OK (83KB, full enumeration)
  - https://vlrehab.ca/ and https://www.vlrehab.ca/sitemap.xml — HTTP 000 (domain does not resolve; the correct domain is visionlossrehab.ca)
- **Contact:** 10 Kingsbridge Garden Circle, Unit 402, Mississauga ON L5R 3K6. Telephone 1‑844‑887‑8572. Fax 905‑275‑7710. "Hours: Services by Appointment, Monday to Friday, 8:30 - 4:30". (From https://visionlossrehab.ca/en/locations.)
- **Currency evidence:** Site footer "Copyright © 2026 Vision Loss Rehabilitation Canada"; the sitemap carries a live job posting `/en/brampton-specialist-orientation-mobility` (a Brampton-based Specialist, Orientation & Mobility), i.e. active staffing for Peel; and a "2026 Eye Van Tour" page.
- **Confidence:** high.
- **Modality + provenance:** cnib.ca sitemap enumeration → footer partner-site link to Vision Loss Rehabilitation Canada → visionlossrehab.ca sitemap (depth 2) → /en/locations (depth 3).

### CNIB Foundation — Peel/Brampton service (hybrid, no physical office since 2025-02-01)
- **What it is:** CNIB's community programs for people who are blind, Deafblind or have low vision — peer support, technology training, youth and family programs, employment (Come to Work), Mobile Hub visits — delivered to Peel residents virtually and in borrowed community spaces rather than from a Peel office.
- **Who runs it:** CNIB Foundation (charity, Registered Charity 119219459RR0003), province-wide charity delivered locally.
- **Catchment:** "call 1-800-563-2642 to register for virtual programs and learn more about in-person programs and CNIB Mobile Hubs **in Brampton and area**." (CNIB news item, dated content "As of February 1, 2025").
- **Disability hook:** "an organization with a mandate to remove barriers for Canadians with sight loss"; programs connect "a community of people who are blind, Deafblind, or have low vision from across country."
- **Ages:** CNIB program pages are split into children-and-youth programs, adult programs (ages 19+), and family programs (all ages) — see /en/children-and-youth-programs, /en/adult-programs-ages-19-1, /en/family-programs-all-ages-0.
- **Cost / value:** CNIB community programs are free to clients (charity-funded). Not a Passport/SSAH/OAP route. (Note the separate CNIB SmartLife retail arm, cnibsmartlife.ca, is paid — ADP-relevant for some devices.)
- **How to apply:** Register via cnib.ca/event or call 1‑800‑563‑2642.
- **URLs:**
  - https://www.cnib.ca/sitemap.xml — LOADED-OK (305KB, full enumeration)
  - https://www.cnib.ca/en/news/cnib-brampton-transition-hybrid-program-delivery-model-delivering-person-programs-community — LOADED-OK
  - https://www.cnib.ca/en/news/help-shape-future-home-cnib-gta-community-hub — enumerated from sitemap (dated July 14, 2026 per the news sidebar), not individually loaded
  - CNIB `/en/contact/...` pages enumerated exhaustively from the sitemap: Ontario has Barrie, London, Ottawa, Sudbury community hubs, Lake Joseph Centre, Guide Dogs Canine Campus and the national office — **no Peel, Mississauga, Brampton or Caledon contact page exists**.
- **Contact:** 1‑800‑563‑2642 (national line — the only published route for Peel since the Brampton office closed).
- **Currency evidence:** Dated statement "As of February 1, 2025, CNIB Brampton has transitioned to a hybrid program delivery model"; sibling news items dated July 14 2026 and July 30 2026 show the site is current; footer "Copyright © 2026 CNIB".
- **Confidence:** medium-high — the org and its Peel-serving intent are certain; what is genuinely *uncertain* is which specific in-person programs currently run in Peel and where, because the closure moved them into unnamed "community spaces".
- **Modality + provenance:** cnib.ca sitemap enumeration (depth 1) → Brampton transition news item (depth 2).
- **NB — a correction-grade fact for the landscape:** CNIB has **no physical office in Peel Region**. Any Layer 1 row that carries a CNIB Brampton address is stale as of 2025-02-01.

## HUNT RECORD
(in progress — see end of file)
