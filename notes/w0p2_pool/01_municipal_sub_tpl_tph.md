# W0 Part 2 — Toronto municipal sweep: Toronto Public Library + Toronto Public Health

Scope: TPL (torontopubliclibrary.ca → redirects to tpl.ca) and Toronto Public Health (toronto.ca/health…).
Care receiver age 0–65. Seniors-only programs excluded. Sweep date: 2026-08-18.

**Site note that shaped the whole TPL sweep:** every `www.torontopubliclibrary.ca/...` URL now 301-redirects to `tpl.ca/...`.
WebFetch returns the redirect rather than following it cross-host, so every TPL URL below is given in its
final `tpl.ca` form. Old `torontopubliclibrary.ca` paths in our data will still resolve in a browser but
will break naive fetchers.

---

## FINDS

### Toronto Public Library — Home Library Service (HLS)
- **What it is:** Free monthly delivery of library materials to the homes of Toronto residents who cannot get to a branch because of disability, illness, mobility or age.
- **Who runs it:** Toronto Public Library (City of Toronto agency; single-tier municipal).
- **Catchment:** "Toronto residents who are homebound for three months or longer due to age, mobility, illness or disability."
- **Disability hook:** Quoted eligibility — "Toronto residents who are homebound for three months or longer due to age, mobility, illness or disability." Page further offers "Winter service … available for customers who use mobility aids, or who otherwise are physically unable to visit the library" and "Short term service … to those recovering from illness or injury lasting three months or longer."
- **Ages:** No age restriction published — eligibility is the homebound criterion, not age. (In scope for 0–65.)
- **Cost / value:** "free of charge"; "up to 20 items" per month — "regular print hardcovers and paperbacks, large print books, magazines, CDs, DVDs, audiobooks, and DAISY Talking Books."
- **How to apply:** Phone or email HLS directly; staff verify eligibility, set the monthly delivery day, and take reading interests. No form, no medical documentation named on the page.
- **URLs:**
  - Parent: https://tpl.ca/accessibility/accessibility-services/ — LOADED-OK
  - Child: https://tpl.ca/using-the-library/services/home-library-service/ — LOADED-OK
  - Old path https://www.torontopubliclibrary.ca/using-the-library/accessibility-services/ — 301 REDIRECT to tpl.ca
- **Contact:** 416-395-5557 / hls@tpl.ca — both from the Home Library Service page above.
- **Currency evidence:** Page footer "Last Updated: August 18, 2026" (i.e. today). Service update note dated June 29 re: an Envoy Connect 2 device lending pilot.
- **Confidence:** HIGH — disability wording is in the eligibility sentence itself, contact is on-page, page updated today.
- **Modality + provenance:** WebSearch "Toronto Public Library Home Library Service eligibility disability Ontario" → tpl.ca service page; corroborated by the Accessibility Services hub which lists it first.

---

### Toronto Public Library — Talking Books Status + CELA / accessible-format collections
- **What it is:** A library-card status for people with print disabilities that unlocks the Talking Books collection and free registration into CELA (Centre for Equitable Library Access), including Bookshare.
- **Who runs it:** Toronto Public Library, with CELA as the national accessible-collection partner.
- **Catchment:** Toronto — requires "a valid full-service Toronto Public Library card"; "Non-Resident cardholders are currently ineligible."
- **Disability hook:** Eligibility is defined by statute and quoted on the page, per section 32 of the Canadian Copyright Act — "learning disability: an impairment relating to comprehension"; "physical disability: the inability to hold or manipulate a book"; "visual disability: severe or total impairment of sight or the inability to focus or move one's eyes."
- **Ages:** None published — CELA collection described as "700,000 items for all ages."
- **Cost / value:** Free. Formats: "audio, eaudio, etext, braille, printbraille, e-braille." Status also exempts the holder from "fines for holds not picked up" and from "being referred to a collection agency for long overdue items or charges." Limited DAISY player loans for eligible customers.
- **How to apply:** Complete the Talking Books Status Application online or at a branch; staff confirm status within two business days. CELA can also be self-registered on CELA's own site, or set up by TPL by phone/email.
- **URLs:**
  - Parent: https://tpl.ca/accessibility/ — LOADED-OK
  - Child: https://tpl.ca/accessibility/collections/ — LOADED-OK
  - Child: https://tpl.ca/accessibility/accessibility-services/talking-books-status/ — LOADED-OK
  - Guessed path https://tpl.ca/accessibility/talking-book-status/ — 404 (wrong guess; correct path is nested under accessibility-services/)
  - Guessed path https://tpl.ca/accessibility/accessible-collections/ — 404 (correct path is /accessibility/collections/)
- **Contact:** Home Library Services 416-395-5557 / hls@tpl.ca (registration + Talking Books info); Membership Services 437-908-7358 / membershipservices@tpl.ca (alternate formats / help completing the form) — both from the Talking Books Status page.
- **Currency evidence:** A dated service change is published on the collections page — "CELA ceases DAISY production July 31, 2025; TPL continues offering them." That forward-looking operational note is itself the currency marker.
- **Confidence:** HIGH — statutory eligibility quoted verbatim, two working contact routes, a dated service change.
- **Modality + provenance:** WebSearch "Toronto Public Library CELA NNELS accessible collections print disability Ontario" → /accessibility/collections/; the status-application URL came from a second targeted search after the first guessed URL 404'd.

---

### Toronto Public Library — Persons with Disabilities Status
- **What it is:** A separate library-card status for people whose disability prevents them from returning items or picking up holds on time; it removes the resulting penalties.
- **Who runs it:** Toronto Public Library.
- **Catchment:** Toronto — "A valid full-service Toronto Public Library card is mandatory. Non-Resident cardholders are currently ineligible."
- **Disability hook:** Quoted — "Persons with Disabilities Status is for people with disabilities who cannot return library materials on time or pick up holds on time because of a disability."
- **Ages:** None published.
- **Cost / value:** Free. Exempts the holder from "fines for holds not picked up" and from "being referred to a collection agency for long overdue items or charges." Standard loan periods, borrowing limits and suspension thresholds are unchanged.
- **How to apply:** Application completed in person or with staff assistance at a branch (an online form is also referenced); staff confirm status within two business days.
- **URLs:**
  - Parent: https://tpl.ca/accessibility/accessibility-services/ — LOADED-OK
  - Child: https://tpl.ca/accessibility/persons-with-disabilities-status/ — LOADED-OK
- **Contact:** Membership Services 437-908-7358 / membershipservices@tpl.ca; Accessibility Services 416-393-7099 / accessibleservices@tpl.ca — both from the Persons with Disabilities Status page.
- **Currency evidence:** Live current-state statement "Non-Resident cardholders are currently ineligible," plus the ongoing responsibilities list (annual card renewal, notifying the library of a change in disability status).
- **Confidence:** HIGH — distinct from Talking Books Status (different benefit, different eligibility test, different phone number), eligibility quoted, two contacts.
- **Modality + provenance:** Listed as item 3 on the Accessibility Services hub page.

---

### Toronto Public Library — Request Accessibility Supports (accessible formats + program accommodations)
- **What it is:** On-request accommodations so a person with a disability or a Deaf person can use library documents, programs and events — alternate formats, interpretation, captioning, intervenor services.
- **Who runs it:** Toronto Public Library.
- **Catchment:** TPL customers city-wide (no narrower catchment published).
- **Disability hook:** Quoted — the library serves "persons with disabilities and persons who are Deaf" and is "committed to providing equitable access to Library services and materials for all customers."
- **Ages:** None published.
- **Cost / value:** Free to the requester. Accessible formats: "audio, braille, large print and accessible digital documents." Program supports: "sign language interpretation, closed captioning, or intervenor services."
- **How to apply:** Two request forms — one for formats, one for programs/events. "At least 2 weeks' notice is preferred for requests." Cancellation needs "at least 3 business days … or 10 business days for LSQ Interpretation, so that no fees are charged to TPL."
- **URLs:**
  - Parent: https://tpl.ca/accessibility/accessibility-supports/ — LOADED-OK
  - Child: https://tpl.ca/accessibility/accessibility-supports/formats/ — link present on parent, not separately fetched
  - Child: https://tpl.ca/accessibility/accessibility-supports/programs-and-events/ — link present on parent, not separately fetched
- **Contact:** 416-397-5981 — from the Accessibility Supports page.
- **Currency evidence:** The live LSQ 10-business-day cancellation rule is an operational, currently-enforced term; page is in the current /accessibility/ tree reachable from the hub.
- **Confidence:** MEDIUM-HIGH — clearly real and disability-scoped, but it is an accommodation channel rather than a benefit with a dollar value. The two child forms were not individually loaded.
- **Modality + provenance:** Listed on https://tpl.ca/accessibility/ as "Request Accessibility Supports."

---

### Toronto Public Library — Sensory Room (S. Walter Stewart branch)
- **What it is:** A free, bookable, self-serve interactive sensory space built for children with sensory processing needs, usable with a parent or caregiver.
- **Who runs it:** Toronto Public Library, at the S. Walter Stewart branch.
- **Catchment:** One location — S. Walter Stewart branch. No residency test published; "All children are welcome at the library!"
- **Disability hook:** Quoted — the space was "created with children with sensory processing needs in mind" and is designed to "engage and delight the senses, stimulate reactions and development, support self-regulation, and encourage communication."
- **Ages:** "open to all children, aged birth to 12 years, to use with their parents or caregivers."
- **Cost / value:** Free. Sessions of 15 to 60 minutes during regular branch hours.
- **How to apply:** "Call 416-396-3975 or ask at the Children's Desk at S. Walter Stewart branch. Bookings can be made on the same day or up to one week in advance."
- **URLs:**
  - Parent: https://tpl.ca/accessibility/ — LOADED-OK (links to it under Related Resources)
  - Child: https://tpl.ca/using-the-library/services/sensory-room/ — LOADED-OK
- **Contact:** 416-396-3975 (S. Walter Stewart Children's Desk) — from the Sensory Room page.
- **Currency evidence:** Live booking rule (same-day to one week ahead) and current session lengths; also listed in the current A–Z services index at https://tpl.ca/using-the-library/services/.
- **Confidence:** HIGH — explicit sensory-processing framing, published age band, bookable with a direct phone number.
- **Modality + provenance:** Found via the Accessibility hub's "Related Resources" block, not via the Accessibility Services list — it would have been missed by sweeping /accessibility-services/ alone.

---

### Toronto Public Library — Adaptive workstations and assistive equipment at branches
- **What it is:** Assistive technology and adaptive equipment installed at TPL branches — screen readers, magnification software, scanning-and-read-aloud stations, braille writers, adaptive input devices and an FM amplification system.
- **Who runs it:** Toronto Public Library.
- **Catchment:** Named branches. All branches carry the baseline kit; specialised stations are at named locations only.
- **Disability hook:** The page's own categories are the hook — equipment is organised by disability need. Quoted items: "Computer with screen reader software (JAWS)"; "Computer with Kurzweil 1000 software and scanner"; "Computer with Kurzweil 3000 software and scanner"; "Computer with screen magnification software (Zoomtext)"; "Braille writer"; "CCTV - Print Magnifier" (magnifies up to 50x); "Large trackball mouse" — "requires less fine motor control"; "Page turner" — "assists with limited hand mobility"; "FM personal amplification system"; "Wheelchair Accessible Furniture" with 29" clearance.
- **Branch specifics (as published):**
  - All branches: book stand, handheld magnifier (2x), natural spectrum lamp, ZoomText computer, large trackball mouse, page turner, large print keyboard, wheelchair accessible furniture.
  - Kurzweil 1000 + scanner: North York Central, Toronto Reference.
  - Kurzweil 3000 + scanner: Cedarbrae, Fairview, North York Central, Richview, Toronto Reference.
  - JAWS screen reader: Cedarbrae, Richview, Toronto Reference.
  - Braille writer: North York Central, Toronto Reference.
  - FM personal amplification system: Toronto Reference Library only.
  - CCTV print magnifier: "check local branch for availability."
- **Ages:** None published.
- **Cost / value:** Free with library access; no booking system or fee published on the page.
- **How to apply:** Walk-in use at the listed branches. The page does not publish a booking procedure — noted as a gap, not an absence.
- **URLs:**
  - Parent: https://tpl.ca/accessibility/ — LOADED-OK
  - Child: https://tpl.ca/accessibility/branch-equipment/ — LOADED-OK
- **Contact:** No equipment-specific contact on the page. Nearest published route: Accessibility Services 416-393-7099 / accessibleservices@tpl.ca (from the Persons with Disabilities Status page), or TPL general 416-397-5981.
- **Currency evidence:** Branch-by-branch software naming (Kurzweil 1000 vs 3000, ZoomText, JAWS) is a maintained inventory; the page sits in the current /accessibility/ tree linked from the hub.
- **Confidence:** MEDIUM-HIGH — equipment and locations are explicit and quotable; downgraded because the page publishes no contact, no booking route and no date of its own.
- **Modality + provenance:** Listed on https://tpl.ca/accessibility/ as "Accessibility at Library Branches."

---

### Toronto Public Library — Social and Crisis Support Services
- **What it is:** Free drop-in crisis and mental-health support staffed by community crisis workers inside seven TPL branches, with no appointment.
- **Who runs it:** Toronto Public Library in partnership with Gerstein Crisis Centre and TAIBU Community Health Centre.
- **Catchment:** Seven named branches, city-wide reach. "Anyone seeking help or guidance" — no residency or eligibility restriction published.
- **Disability hook:** Mental-health scope stated on the page — offers "short-term crisis counselling" and connects people to "mental health supports," wellness programs and services navigation. NB this is a mental-health hook, not a stated disability test; see Confidence.
- **Ages:** None published.
- **Cost / value:** Free.
- **How to apply:** "No appointment is needed." Drop in during the posted per-branch hours:
  - Toronto Reference Library: Mon–Fri 10 am–6 pm
  - Cedarbrae: Tue 12:30–8:30 pm; Wed 10 am–6 pm; Sat 9 am–5 pm
  - Lillian H. Smith: Mon–Wed 10 am–6 pm
  - Malvern: Thu 12:30–8:30 pm; Fri 10 am–6 pm
  - Maria A. Shchuka: Thu–Fri 10 am–6 pm
  - Parkdale: Mon, Tue, Fri 10 am–6 pm
  - Parliament Street: Wed–Thu 10 am–6 pm
- **URLs:**
  - Parent: https://tpl.ca/using-the-library/services/ — LOADED-OK
  - Child: https://tpl.ca/using-the-library/services/social-crisis-support-services/ — LOADED-OK
- **Contact:** 416-397-5981 / https://tpl.ca/contact/ — from the Social and Crisis Support Services page.
- **Currency evidence:** Live per-branch staffing schedule with named partner agencies — a schedule that specific is maintained.
- **Confidence:** MEDIUM — real, verifiable, free, and squarely mental-health; but it is open to "anyone" with no disability eligibility test, so it is disability-*relevant* routing rather than a disability-gated program. Include or exclude on the disability-relevance rule, not on evidence quality.
- **Modality + provenance:** Found only via the A–Z services index at https://tpl.ca/using-the-library/services/ — it is not on the accessibility hub.

---

### Toronto Public Health / Surrey Place — Infant Hearing Program (Toronto delivery agent)
- **What it is:** Ontario's Infant Hearing Program as delivered in Toronto — newborn hearing screening, audiology assessment, hearing technology, family support and communication development for children with permanent hearing loss.
- **Who runs it:** **Surrey Place** is the Toronto delivery agent. Province-funded (MCCSS). **Toronto Public Health transferred this program to Surrey Place effective April 1, 2022** — this is the key routing fact.
- **Catchment:** Quoted — must "live in City of Toronto (postal codes starting with M only)."
- **Disability hook:** Quoted risk/eligibility criteria — children who "have a permanent hearing loss"; "family history of childhood permanent hearing impairment"; "postnatal infections associated with hearing impairment, including bacterial meningitis."
- **Ages:** Published in three service bands — "zero – two months," "two – 24 months," "24 months – six years."
- **Cost / value:** "free hearing screening"; program is "fully funded by the Province of Ontario – so there is no cost to families." Services: hearing assessment, hearing technology evaluation, "family support" counselling, and "oral and/or visual communication support" with language development guidance.
- **How to apply:** Contact Surrey Place directly. "You do not need a doctor's referral or OHIP to register."
- **URLs:**
  - Parent (public): https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/speech-language-vision-hearing/ — LOADED-OK
  - Child (public): https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/speech-language-vision-hearing/hearing/ — LOADED-OK
  - Child (professional, richest eligibility detail): https://www.toronto.ca/community-people/health-wellness-care/information-for-healthcare-professionals/maternal-child-health-info-for-doctors/infant-hearing-program/ — LOADED-OK
- **Contact:** Surrey Place 416-925-5141; Infant Hearing Program direct 416-925-5141 ext. 2529; central registration 1-833-575-KIDS (5437) — from the toronto.ca professional page and the Surrey Place program pages.
- **Currency evidence:** Public hearing page "Date Modified: August 13, 2026" — five days ago. That page also carries a live operational notice that Surrey Place "is currently experiencing a labour disruption," which is a strong currency signal and an operational fact worth carrying. Professional page "Date Modified: April 1, 2022" (the transfer date).
- **Confidence:** HIGH — postal-code catchment quoted, age bands published, transfer of delivery agent documented with a date, live service-disruption notice.
- **Modality + provenance:** TPH program A–Z index at /health-programs-advice/ surfaced "Speech & Language, Vision, Hearing"; drilled to the hearing child page, then to the health-professional page for eligibility depth.

---

### Toronto Public Health / Surrey Place — Blind-Low Vision Early Intervention Program (Toronto delivery agent)
- **What it is:** Ontario's Blind-Low Vision Early Intervention Program as delivered in Toronto — family-centred early intervention for children who are blind or have low vision, from birth to school entry.
- **Who runs it:** **Surrey Place** is the Toronto delivery agent, "as of April 1, 2022; previously Toronto Public Health." Province-funded.
- **Catchment:** Toronto — "Contact Surrey Place at 416-925-5141 for Toronto services"; other regions are directed to the Ministry of Children, Community and Social Services.
- **Disability hook:** Quoted eligibility — "Diagnosed visual impairment that is impacting the child's development and access to learning," defined as "visual acuity of no better than 20/70 in the better eye after correction"; "visual field restriction to 20 degrees or less"; or a physical condition of the visual system that cannot be medically corrected and requires specially designed intervention, "including cortical visual impairment, delayed visual maturation, progressive visual loss."
- **Ages:** "Birth until school entry."
- **Cost / value:** "free services and supports"; "fully funded by the Province of Ontario – so there is no cost to families."
- **How to apply:** Contact Surrey Place. An ophthalmologist diagnosis is required for services, **but families may receive support while awaiting formal diagnosis** — an operationally important nuance.
- **URLs:**
  - Parent (public): https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/speech-language-vision-hearing/ — LOADED-OK
  - Child (public): https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/speech-language-vision-hearing/vision/ — LOADED-OK
  - Child (professional): https://www.toronto.ca/community-people/health-wellness-care/information-for-healthcare-professionals/maternal-child-health-info-for-doctors/blind-low-vision-early-intervention-program/ — LOADED-OK
- **Contact:** Surrey Place 416-925-5141; central registration 1-833-575-KIDS (5437) — from the toronto.ca professional page.
- **Currency evidence:** Public vision page "Date Modified: July 22, 2026." Professional page "Date Modified: April 1, 2022" (transfer date).
- **Confidence:** HIGH — clinical eligibility thresholds quoted with numbers, age band published, delivery agent and transfer date documented, public page modified within the last month.
- **Modality + provenance:** Same route as the Infant Hearing Program — TPH A–Z → speech-language-vision-hearing hub → vision child page → professional page.

---

### Toronto Public Health / Surrey Place — Preschool Speech and Language Program (Toronto delivery agent)
- **What it is:** Ontario's Preschool Speech and Language Program as delivered in Toronto — assessment and intervention for preschool children with speech and language delays or disorders, and their families.
- **Who runs it:** **Surrey Place** is the Toronto delivery agent as of April 1, 2022 (previously Toronto Public Health, where it ran as "Early Abilities"). Province-funded.
- **Catchment:** Quoted — must "live in City of Toronto (postal codes starting with 'M' only)."
- **Disability hook:** Quoted — "Assessment and intervention for preschool aged children with communication delays/difficulties, and their families." Eligibility route is a concern about "speech and/or language development" where the child "hasn't met age milestones." The page adds "One out of every ten preschool children experiences some type of speech and/or language delay."
- **Ages:** Quoted — "a child from birth up until August 31st of the year they would normally begin attending junior kindergarten."
- **Cost / value:** No cost — "fully funded by the Province of Ontario." (Note the page's own contrast: "There may be a cost associated with community-based speech and language services" — i.e. the private alternative is not free.)
- **How to apply:** Contact Surrey Place. "OHIP is not required." No doctor's referral needed.
- **URLs:**
  - Parent (public): https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/speech-language-vision-hearing/ — LOADED-OK
  - Child (public): https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/speech-language-vision-hearing/speech-and-language/ — LOADED-OK
  - Child (professional): https://www.toronto.ca/community-people/health-wellness-care/information-for-healthcare-professionals/maternal-child-health-info-for-doctors/speech-and-languague-vision-and-hearing/ — LOADED-OK (note the typo "languague" is in the real City URL)
- **Contact:** Surrey Place 416-925-5141; central registration 1-833-575-KIDS (5437).
- **Currency evidence:** Public speech-and-language page "Date Modified: January 5, 2026." Professional page "Date Modified: April 1, 2022."
- **Confidence:** HIGH — postal-code catchment and the August-31 age cutoff are both quoted; no-OHIP/no-referral access rules published.
- **Modality + provenance:** Same route as above. The misspelled City URL segment was recovered from a WebSearch result, not guessed.

---

### Toronto Public Health — Healthy Babies Healthy Children (HBHC)
- **What it is:** A free voluntary home-visiting and developmental-screening program run by Public Health Nurses and Family Home Visitors for pregnant people and families with children under three.
- **Who runs it:** Toronto Public Health (City of Toronto, single-tier) — TPH is the local delivery agent for this provincial program.
- **Catchment:** Clients must be "living in Toronto." Program itself is "offered province wide" with each Public Health Unit delivering locally.
- **Disability hook:** The developmental route into the program is quoted in the eligibility list — "Client has concerns or questions about the child's health and development, parenting, parent-child relationship" and "Healthcare professional has concerns about the health and well-being of the client, family and/or child." Also on the list: "History of physical/mental health issues affecting parenting capacity." NB this is a developmental-concern hook, not a diagnosed-disability test — see Confidence.
- **Ages:** "Prenatal period and to families with children in their early years (birth up until a child's third birthday)." Universal screening is offered "to all families just after their babies are born."
- **Cost / value:** "The program is free, voluntary and offered province wide." Delivers screening, targeted assessment, intervention services, home visiting, and referrals into community resources.
- **How to apply:** Regulated healthcare providers use the Online Referral Form. Families and non-professionals contact Toronto Public Health directly. Full eligibility requires living in Toronto, being pregnant or parenting a child under three, being the legal guardian, being available for home visits, **and** meeting at least one of the listed risk conditions.
- **URLs:**
  - Parent: https://www.toronto.ca/community-people/health-wellness-care/information-for-healthcare-professionals/patient-referrals/ — referenced, reached via its child
  - Child: https://www.toronto.ca/community-people/health-wellness-care/information-for-healthcare-professionals/patient-referrals/healthy-babies-healthy-children-hbhc-program/ — LOADED-OK
  - Guessed public path https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/pregnancy-and-parenting/healthy-babies-healthy-children/ — 404 (no public-facing HBHC page found under health-programs-advice; see HUNT RECORD)
- **Contact:** Toronto Public Health intake 416-338-7600 / intake@toronto.ca (referral route, from the search-surfaced TPH referral guidance); TPH general 416-338-7600 / PublicHealth@toronto.ca.
- **Currency evidence:** "Date modified: October 3, 2025" on the HBHC referral page.
- **Confidence:** MEDIUM — the program, catchment, ages, cost and referral route are all solid and dated. Downgraded because the disability hook is "concerns about the child's health and development" rather than a disability eligibility test; HBHC is best carried as the *screening-and-referral front door* that routes families toward Surrey Place and developmental services, not as a disability benefit in its own right.
- **Modality + provenance:** WebSearch "toronto.ca Healthy Babies Healthy Children …" after the guessed public URL 404'd; landed on the health-professional referral page, which turned out to hold the full eligibility list.

---

### Toronto Public Library — Light Therapy Lamps
- **What it is:** Free in-branch light therapy lamps at eleven TPL locations for seasonal affective disorder and the "winter blues."
- **Who runs it:** Toronto Public Library.
- **Catchment:** Eleven named branches — Agincourt, Brentwood, Don Mills, Fairview, Forest Hill, Malvern, Maria A. Shchuka, North York Central (4th floor and Teen Zone), Parkdale, Parliament, Toronto Reference Library (4th and 5th floors).
- **Disability hook:** Quoted — "Light therapy lamps are designed to mimic spring and summer light levels as a way to treat the 'winter blues' or seasonal affective disorder (SAD)." The page cites the Canadian Mental Health Association: "2-3% of the general population of Ontario have SAD and another 15% have a less severe experience."
- **Ages:** None published.
- **Cost / value:** Free. Usage guidance: "sit about 2 feet away," "20-30 minutes."
- **How to apply:** First-come, first-served, in-branch only — lamps "cannot be removed from the library."
- **URLs:**
  - Parent: https://tpl.ca/using-the-library/services/ — LOADED-OK
  - Child: https://tpl.ca/using-the-library/services/light-therapy-lamps/ — LOADED-OK
- **Contact:** 416-397-5981 / https://tpl.ca/contact/ — from the Light Therapy Lamps page.
- **Currency evidence:** Current eleven-branch inventory with floor-level detail; listed in the live A–Z services index.
- **Confidence:** LOW-MEDIUM — genuinely verifiable and explicitly framed around a diagnosable mental-health condition with a CMHA citation, but it is an in-branch amenity with no eligibility test and no application. Carry only if amenity-grade mental-health items are in scope. Note the published contraindication: "People with certain medical conditions (retinal disease, macular degeneration or diabetes), and those taking certain medications (melatonin, thioridazine, or lithium) should consult a doctor before using."
- **Modality + provenance:** A–Z services index at https://tpl.ca/using-the-library/services/.

---

## RULED OUT (checked, with the reason)

- **TPL tpl:map / Museum + Arts Pass** — general library-card perk, no disability eligibility. "TPL customers 18 years and older are eligible"; the only carve-outs are corporate, digital-access, non-resident, visitor and temporary cardholders. No accessibility angle in the eligibility. OUT. (https://tpl.ca/using-the-library/services/map/ and .../map/faq/ — surfaced via search, LOADED-OK via search snippets.)
- **TPL Adult Literacy Program** — free 1:1 tutoring for adults 19+ reading below Grade 12. No disability hook in eligibility; searched specifically for a learning-disability angle and found none on TPL's own pages (United for Literacy runs the LD-specific program, and it is a different organisation). OUT as generic. (https://tpl.ca/using-the-library/services/adult-literacy/)
- **TPL Library Settlement Partnerships / New to Canada** — newcomer settlement, no disability hook. OUT.
- **TPL Sunnybrook Hospital Service** — real and verifiable (Sunnybrook Health Sciences Centre, Aging and Veterans Care, L Wing; Mon–Fri 9–5; 416-480-6100 ext. 62624; https://tpl.ca/using-the-library/services/sunnybrook-hospital-service/ LOADED-OK). But it is a branch-in-a-hospital serving "hospital patients, veterans and staff," sited in the **Aging and Veterans Care** wing, with **no disability or accessibility wording on the page** and a population skewing 65+. OUT on both the age bound and the missing disability hook. Recorded because the task asked whether it exists — it does.
- **Toronto Public Health "Investing in Families"** — a 2019 TPH + Toronto Employment and Social Services + Parks/Forestry/Recreation collaborative service model for families receiving Ontario Works. Goal is "to reduce the impact of poverty and increase prosperity for families with children and youth." No disability eligibility, no disability hook. Also: no toronto.ca program page found (see HUNT RECORD for method) — the only substantive documentation is third-party (NCCDH). OUT as generic low-income.
- **Toronto Public Health Student Nutrition Program** — school meal programs, funding-and-grants oriented (TGRIP grant portal, snp@toronto.ca). Universal school-based, no disability hook. OUT as generic.
- **Toronto Public Health School Dental Screening** — annual screening in public schools with parental opt-out. No disability hook. Feeds the dental program we already hold. OUT.
- **Toronto Public Health Mobile Dental Care Pilot** — confirmed to be a City of Toronto **Long-Term Care Homes** partnership (contact 416-338-5824, staff-facing only: "If you work at a City of Toronto Long Term Care Home, please call"). Seniors/LTC population, no disability wording. OUT on age bound. **Correction to the brief's premise:** the "Mobile Dental Clinic … for eligible clients who have difficulty accessing dental services in a customary manner" phrasing appears in search snippets, but I could not find that wording on any live toronto.ca page — the live pages describe only the LTC pilot. Treat the "difficulty accessing services" framing as unverified.
- **Toronto Public Health Seniors Dental / OSDCP / Dental Screenings in Seniors' Facilities** — 65+. OUT on age bound.
- **Toronto Public Health Liaison Public Health Nurse** — school-based public health nursing on "select health topics including mental health and wellbeing," with assigned nurses for hundreds of Toronto schools for 2025-2026. Contact 416-338-7600 / PublicHealth@toronto.ca. **No disability, special-needs or medically-fragile wording** on the page — it is school-level health promotion, not individual student support. OUT, but flagged as a near-miss worth a second look if school-based supports come into scope.
- **Toronto Public Health Nurse-Family Partnership** — evidence-based home visiting for "young, first-time pregnant individuals" for pregnancy plus the child's first two years. Eligibility is age-and-first-pregnancy based, not disability. OUT.

---

## VERIFIED ABSENCES (with method)

- **No Toronto Public Health "Peer Nutrition Program" currently published.** Method: targeted WebSearch "Toronto Public Health Peer Nutrition Program eligibility toronto.ca Ontario" returned only Student Nutrition Program pages; independently, the full TPH program A–Z at https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/ (LOADED-OK, ~118 programs enumerated) contains "Student Nutrition Program," "Nutrition and Food Access," "Healthy Eating During Pregnancy," "Feeding Your Infant/Toddler/School-Age" — but **no Peer Nutrition entry**. Two independent modalities (site index enumeration + targeted search) agree. Concluding: discontinued or renamed. Not a fetch-only absence.
- **No current TPH at-home / mobile immunization service for medically fragile or homebound people.** Method: WebSearch "Toronto Public Health immunization at home medically fragile homebound exemption Ontario" returned only (a) the ISPA **medical exemption** paperwork route — a Statement of Medical Exemption form completed by a health care practitioner, which is an exemption from school immunization requirements, not a home-visit service — and (b) a 2021 CBC article about pandemic-era in-home COVID vaccination for homebound seniors. The TPH program A–Z lists "Immunization & Vaccines" and "Report Student Vaccination (ISPA)" but no home/mobile immunization program. Corroborated by index enumeration + search. **Caveat:** the ISPA medical exemption itself may be worth carrying separately as a disability-adjacent administrative route for medically fragile children — it is real (form published at https://www.toronto.ca/wp-content/uploads/2021/12/8b60-3.-COVID-19-Statement-of-Medical-Exemption12222021.pdf, though that specific PDF is the COVID-era one).
- **No public-facing (family-facing) Healthy Babies Healthy Children page under /health-programs-advice/.** Method: guessed URL 404'd; the pregnancy-and-parenting hub at https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/pregnancy-and-parenting/ (LOADED-OK) lists only Healthy Pregnancy, Postpartum Depression, Breastfeeding/Chestfeeding, Healthy Parenting — no HBHC; and the Healthy Parenting page (LOADED-OK) explicitly does not mention HBHC, developmental screening, home visiting or special needs. HBHC is documented **only** on the health-professional referral page. This is a real finding: families cannot easily self-discover HBHC on toronto.ca.
- **TPL publishes no booking procedure, cost or contact for assistive equipment** on https://tpl.ca/accessibility/branch-equipment/. Method: page loaded in full; the inventory is complete but the operational layer is absent from that page.

---

## NEEDS BROWSER

- **https://tpl.ca/accessibility/accessibility-supports/formats/** — the "Request an Accessible Format" form. Expect: a web form with the format menu (audio / braille / large print / accessible digital), turnaround commitment, and possibly an eligibility attestation. Linked from the Accessibility Supports parent page; not individually fetched.
- **https://tpl.ca/accessibility/accessibility-supports/programs-and-events/** — the "Request Program Support" form. Expect: the accommodation menu (ASL/LSQ interpretation, closed captioning, intervenor services), the 2-week notice field, and the cancellation terms.
- **https://tpl.ca/accessibility/aoda-compliance/** — AODA multi-year accessibility plan. Expect: a dated multi-year plan PDF and a feedback route. Not fetched; low program value but it is the dated compliance artifact if currency evidence is ever challenged.
- **https://tpl.bibliocommons.com/v2/list/display/2862188857/2931551577** — TPL "Deaf and Disability Book Lists." BiblioCommons is a JS-driven single-page app; will not render via fetch. Expect: curated booklists, not a program. Low priority.
- **https://tph.icon.ehealthontario.ca/** — Toronto Public Health Immunization Connect portal. React/SPA behind a login. Expect: the individual immunization-record and exemption submission flows. Would confirm or refute any at-home/medically-fragile immunization pathway that is not published on the static site.
- **https://www.surreyplace.ca/programs/inquire/3d67f33e-3929-f111-88b4-002248af7c9d/infant-hearing-program-ihp** — Surrey Place's own IHP intake page (GUID-based route, likely a dynamic CRM-backed form). Expect: the live registration form, current intake status, and confirmation of the labour-disruption impact flagged on toronto.ca as of 2026-08-13. **Worth doing** — Surrey Place is now the delivery agent for three programs above, and its live intake state is the operational fact most likely to be stale in our data.

---

## HUNT RECORD

### Toronto Public Library — URLs attempted
| URL | Result |
|---|---|
| https://www.torontopubliclibrary.ca/using-the-library/accessibility-services/ | 301 REDIRECT → tpl.ca (cross-host, not auto-followed) |
| https://tpl.ca/accessibility/ | LOADED-OK — the true hub; yielded 5 child links + Related Resources |
| https://tpl.ca/accessibility/accessibility-services/ | LOADED-OK — 5 services + TTY |
| https://tpl.ca/using-the-library/services/home-library-service/ | LOADED-OK |
| https://tpl.ca/accessibility/persons-with-disabilities-status/ | LOADED-OK |
| https://tpl.ca/accessibility/accessible-collections/ | **404** — wrong path |
| https://tpl.ca/accessibility/collections/ | LOADED-OK — correct path, recovered by search |
| https://tpl.ca/accessibility/talking-book-status/ | **404** — wrong path |
| https://tpl.ca/accessibility/accessibility-services/talking-books-status/ | LOADED-OK — correct path, recovered by search |
| https://tpl.ca/accessibility/accessibility-supports/ | LOADED-OK |
| https://tpl.ca/accessibility/branch-equipment/ | LOADED-OK |
| https://tpl.ca/using-the-library/services/sensory-room/ | LOADED-OK |
| https://www.torontopubliclibrary.ca/hospital-service/ | 301 REDIRECT → tpl.ca/using-the-library/services/sunnybrook-hospital-service/ |
| https://tpl.ca/using-the-library/services/sunnybrook-hospital-service/ | LOADED-OK |
| https://tpl.ca/using-the-library/services/ | LOADED-OK — **full A–Z index, ~68 services**; highest-yield single page of the sweep |
| https://tpl.ca/using-the-library/services/social-crisis-support-services/ | LOADED-OK |
| https://tpl.ca/using-the-library/services/light-therapy-lamps/ | LOADED-OK |

### Toronto Public Health — URLs attempted
| URL | Result |
|---|---|
| .../health-programs-advice/pregnancy-and-parenting/healthy-babies-healthy-children/ | **404** |
| .../information-for-healthcare-professionals/patient-referrals/healthy-babies-healthy-children-hbhc-program/ | LOADED-OK — full eligibility list, dated 2025-10-03 |
| .../health-programs-advice/pregnancy-and-parenting/ | LOADED-OK — only 4 children, no HBHC |
| .../children-parenting/pregnancy-and-parenting/parenting/ | LOADED-OK — 9 topics, no HBHC/disability |
| .../children-parenting/pregnancy-and-parenting/parenting/healthy-child-development/ | LOADED-OK — no screening/disability wording |
| .../health-programs-advice/ | LOADED-OK — **full TPH program A–Z, ~118 programs**; highest-yield single page on the TPH side |
| .../health-programs-advice/dental-and-oral-health-services/ | LOADED-OK — 11 dental programs, dated 2026-02-12 |
| .../health-programs-advice/dental-and-oral-health-services/free-dental-care/ | LOADED-OK — dated 2024-07-12; **no** disability/special-needs/homebound wording |
| /home/311-toronto-at-your-service/find-service-information/article/?kb=kA06g000001cwFuCAI | LOADED-OK — Mobile Dental = LTC pilot only |
| .../health-programs-advice/speech-language-vision-hearing/ | LOADED-OK — navigation only |
| .../speech-language-vision-hearing/hearing/ | LOADED-OK — dated 2026-08-13, labour-disruption notice |
| .../speech-language-vision-hearing/speech-and-language/ | LOADED-OK — dated 2026-01-05 |
| .../speech-language-vision-hearing/vision/ | LOADED-OK — dated 2026-07-22 |
| .../maternal-child-health-info-for-doctors/infant-hearing-program/ | LOADED-OK — postal-code catchment, risk factors |
| .../maternal-child-health-info-for-doctors/blind-low-vision-early-intervention-program/ | LOADED-OK — acuity thresholds |
| .../maternal-child-health-info-for-doctors/speech-and-languague-vision-and-hearing/ | LOADED-OK — note City's own URL typo "languague" |
| .../health-programs-advice/liaison-public-health-nurse/ | LOADED-OK — no disability wording |

### Searches run (every one appended "Ontario" per the tooling rule)
1. "Toronto Public Library Home Library Service eligibility disability Ontario" — HIT (HLS)
2. "Toronto Public Library CELA NNELS accessible collections print disability Ontario" — HIT (recovered the correct /collections/ path after a 404)
3. "Toronto Public Library Sunnybrook hospital library service Ontario" — HIT (confirmed it exists; ruled out on scope)
4. "Toronto Public Health dental services children adults developmental disabilities special needs Ontario" — PARTIAL (surfaced the Mobile Dental lead, which did not survive verification)
5. "Toronto Public Health immunization at home medically fragile homebound exemption Ontario" — EMPTY for the target; produced the verified absence
6. "Toronto Public Health 'Investing in Families' program eligibility Ontario" — HIT on third-party sources only; no toronto.ca page
7. "toronto.ca Toronto Public Health 'Investing in Families' site:toronto.ca Ontario" — EMPTY on toronto.ca; confirms #6
8. "toronto.ca Healthy Babies Healthy Children Toronto Public Health home visiting developmental screening Ontario" — HIT (recovered the referral page after the 404)
9. "Toronto Public Health Nurse-Family Partnership Peer Nutrition program Ontario toronto.ca" — PARTIAL (NFP confirmed; Peer Nutrition not found)
10. "Toronto Public Health Peer Nutrition Program eligibility toronto.ca Ontario" — EMPTY; produced the verified absence
11. "Surrey Place Toronto Infant Hearing Program Blind-Low Vision Preschool Speech Language contact phone Ontario" — HIT (all phone numbers + the April 1 2022 transfer + no-OHIP/no-referral rule)
12. "Toronto Public Library 'Museum + Arts Pass' MAP eligibility accessibility Ontario" — HIT; ruled out (no disability hook)
13. "Toronto Public Library 'Talking Book Status' application print disability form Ontario" — HIT (recovered the correct nested path after a 404)
14. "Toronto Public Library adult literacy program learning disability adults Ontario" — HIT; ruled out (no disability hook)

### Blocks encountered and how they were handled
- **Cross-host 301 redirects (torontopubliclibrary.ca → tpl.ca), 2 occurrences.** WebFetch returns the redirect target rather than following it. Handled by re-issuing against the tpl.ca URL. No r.jina.ai proxy was needed.
- **404s on guessed URL paths, 4 occurrences** (accessible-collections, talking-book-status, the public HBHC path, 18-month-well-baby-visit). Handled by targeted WebSearch to recover the real path rather than guessing again. Two of the four were genuine path errors on my part; two (HBHC public page, 18-month well baby visit) turned out to be real absences from the expected tree.
- **No 403s encountered.** The r.jina.ai fallback was never required. Both toronto.ca and tpl.ca served cleanly.
- **Navigation-only landing pages, 3 occurrences** (speech-language-vision-hearing hub, healthy-child-development, pregnancy-and-parenting). Handled by drilling to child pages, then to the parallel `information-for-healthcare-professionals` tree, which consistently carried the real eligibility criteria. **Method note worth reusing: on toronto.ca, the health-professional tree is where the quotable eligibility prose lives; the public tree is reassurance copy.**

### Method note on completeness
The two highest-yield pages in this sweep were both full site indexes rather than topic hubs:
`https://tpl.ca/using-the-library/services/` (~68 services) and
`https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/` (~118 programs).
Sweeping only the accessibility hub would have missed the Sensory Room, Social and Crisis Support Services and Light Therapy Lamps. Enumerate the A–Z index first on any future municipal sweep.

### Approximate tool-call count
**~30** — 2 setup/write calls, 14 WebSearch, ~22 WebFetch attempts (of which 4 returned 404 and 2 returned redirects). Calls were batched two-per-turn throughout.
