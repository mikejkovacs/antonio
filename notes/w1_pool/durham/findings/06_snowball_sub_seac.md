# Durham — modality 06_snowball_sub_seac — FINDINGS (in progress)

Agent: Opus (claude-opus-5). Sub-finder on the SCHOOL-BOARD snowball leg. Started 2026-08-21.
Scope: SEAC member-association rosters (DDSB, DCDSB, Viamonde, MonAvenir), Special Education Plan
community-agency appendices, transition-to-adulthood guides, board community/parent resource
pages, Grandview School (Section 23 school authority).

STATUS: writing early per finder brief §"Working rules"; re-saved as the sweep proceeds.


---

# PART 1 — THE FOUR SEAC ROSTERS (the assignment's core artefact)

## §1.1 DDSB SEAC — the full member-association roster, first-party
Source: `https://www.ddsb.ca/about-ddsb/special-education-advisory-committee/` **LOADED-OK**
(HTTP 200, 110,471 bytes, real body read — full association descriptions, websites, named reps
and reps' emails all rendered server-side).

The board's own composition rule, verbatim, and it is the filter that makes this roster useful:
> *"As per Regulation 464/97 of the Ontario Education Act: Associations must have provincial
> context and **operate locally within Durham Region supporting families**."*
> *"As per the DDSB SEAC by-laws, **associations must be no fee for services. For profit or
> fee-based organizations are not eligible** to have membership."*

**Current associations (7) + 2 members at large + 3 trustees. SEAC may seat up to 12 associations
and the page says it "is looking to expand" — i.e. the roster is UNDER-FULL, so its silence is
not evidence a body does not exist.**

| Association | Rep | Contact given | Durham-serving? | New to `data/`? |
|---|---|---|---|---|
| Association for Bright Children (ABC) Ontario | Eva Kyriakides (SEAC Chair) | bill.eva.k@rogers.com · abcontario.ca | provincial, gifted | not a disability body → **LEAD ONLY** |
| Autism Ontario – Durham Region | sensaRAneb Burrell | Durham@autismontario.com · 905-432-5092 · 1-866-495-4680 | **YES, named chapter** | `loc_autism_ontario` carried PROVINCIALLY — see §3.2 |
| Durham Down Syndrome Association (DDSA) | Tara Culley | SEAC@ddsa.ca · ddsa.ca | YES | already in sweep |
| Easter Seals Ontario | Allyson Eamer | allyson.eamer@ontariotechu.ca | provincial | carried as `prog_easterseals_on_equipment` |
| Grandview Kids' Family Advisory Council | Seana Haley | seanahaley@gmail.com | YES | Grandview already in sweep; **the FAC itself is new** |
| Learning Disabilities Association of Durham Region | Rowin Jarvis | info@ldadr.on.ca · 905-430-9230 (SEAC page) / 905-426-1442 (transition page) ⚠ | YES | already in sweep — **⚠ TWO DIFFERENT PHONES, see §5.4** |
| Ontario Parents for Visually Impaired Children (OPVIC) | (no rep named) | opvicfeedback@gmail.com · opvic.ca | provincial | **NEW** — §2.9 |
| Sawubona Africentric Circle of Support | Jenny McLaughlin | info@sawubonaacs.org | **YES (board-attested)** | **NEW — §2.1, a top-3 find** |

Board-side contacts (all from the same page): **Lisa Wry**, Admin Assistant, Inclusive Student
Services, `lisa.wry@ddsb.ca` (nomination intake) · **Lauren Bliss**, Superintendent of Education,
**905-666-6371** · meets **6:30 p.m., 1st Thursday of the month, DDSB Education Centre, 400
Taunton Rd. E., Whitby L1R 2K6** · public may attend but **must pre-register** and *"Once
pre-registration capacity has been reached, the form will be closed."*

⭐ **The one line that makes this a family-facing row, verbatim:**
> *"SEAC provides information, advice and assistance to parents/guardians whose children may
> require additional support."* … *"SEAC brochure contains contact information for SEAC members
> giving parents/caregivers access to connect as resource to them."*

## §1.2 DCDSB SEAC — roster, first-party
Source: `https://www.dcdsb.ca/our-board/our-committees/special-education-advisory-committee/`
**LOADED-OK** (HTTP 200, 128,123 bytes).
> *"SEAC is made up of school board trustees and representatives of local associations that
> further the well-being of groups of exceptional children or adults."*

Associations represented (7): **Autism Ontario – Durham Region · Community Representative ·
Durham Down Syndrome Association · Grandview Children's Centre · Learning Disabilities
Association – Durham · Participation House Project – Durham · VOICE for the Hearing Impaired.**

- **NEW vs the sweep: `VOICE for the Hearing Impaired`** (repo grep = 0 hits) — §2.10.
- Contact: **905-576-6150 ext. 22279**; accessibility accommodations `karen.lutz@dcdsb.ca`.
- **Currency: HIGH** — the page publishes its 2025-2026 dates (Sept 9 2025 → June 2 2026),
  monthly, first Tuesday-ish.
- Board address for the Special Education Plan: **650 Rossland Road West, Oshawa L1J 7C4**,
  905-576-6150 ext. 22279, toll-free 1-877-482-0722.
- **Note the divergence from DDSB: DCDSB seats Grandview and Participation House (SERVICE
  PROVIDERS); DDSB seats parent associations only.** A family reading one roster gets a
  materially different list from the other — both are worth carrying.

## §1.3 Conseil scolaire Viamonde CCÉS — ⚠ ROSTER PUBLISHED NOWHERE ON THE SITE; recovered from
## the dated minutes PDF. **VERIFIED ABSENCE OF ANY DURHAM BODY.**
- `https://csviamonde.ca/services/enfance-en-difficulte` **LOADED-OK** — describes the committee,
  names **no members**.
- `https://csviamonde.ca/gouvernance/calendrier-du-comite-enfance-en-difficulte` **LOADED-OK** —
  calendar + agenda/minutes PDFs only, **no roster**.
- **Method that worked:** pulled the most recent adopted minutes,
  `https://csviamonde.ca/fileadmin/viamonde/Documentation_des_Comites/3.3_-_2026-04-07-pv-rencontre_no_8_-_VF.pdf`
  **LOADED-OK** (HTTP 200, 170,394 bytes, real PDF, 7 pages, extracted with `pypdf`).
- **Roster, verbatim from the minutes of 7 April 2026 (adopted 12 May 2026):**
  *"Membres d'organismes présents: Mme Manoushka Aimable, représentante du **Centre francophone
  de Grand Toronto** … M. Aliou Sene, représentant de l'organisme **CAMH** … Mme Marguerite
  Schabas, représentante d'**Autism Ontario – Metro Toronto Chapter** … Mme Joanne Bovine,
  représentante de **Contact Niagara**"*; absent: *"Mme Nancy Komi, représentante de **Epilepsy
  Southwestern Ontario**"*.
- ⭐ **FINDING: not one Durham-serving body sits on Viamonde's CCÉS.** Grain: the Viamonde CCÉS
  member roster as recorded in its own adopted minutes for the 2025-26 year. Method: first-party
  dated PDF, not a fetch-only 404.

## §1.4 Csc MonAvenir CCÉS — same result, independently
- `https://cscmonavenir.ca/comite-consultatif-de-leducation-en-specialisee/` **LOADED-OK** via
  `wp-json` (`?slug=…`), **`modified: 2026-08-12`** — nine days before this sweep, excellent currency.
- Composition rule, verbatim: *"En vertu du Règlement 464/97, le CCÉS est composé de douze membres
  dont trois conseillers ou conseillères scolaires et **neuf représentantes et représentants
  d'associations ou de la communauté**."*
- Community members actually named: **Arlette Kasongo-Chima – Santé à domicile Ontario (Ontario
  Health atHome), Vice-présidente · Joanne Bovine – coordinatrice bilingue, Contact Niagara ·
  Manoushka Aimable – coordonnatrice, Programme La Passerelle 6-17, Centre francophone du Grand
  Toronto.** Three of nine seats filled; **an open call for candidates is running for a mandate
  ending November 2030.**
- ⭐ **FINDING, second independent instance: no Durham body on MonAvenir's CCÉS either.**

### ⭐⭐ §1.5 THE CROSS-BOARD FINDING WORTH CARRYING AS AN ANSWER
**A francophone family in Durham gets NO Durham-serving association through either French-language
board's special-education committee.** Both French boards' committees are staffed out of Toronto
and Niagara (Centre francophone du Grand Toronto, Contact Niagara, CAMH, Autism Ontario *Metro
Toronto* Chapter, Epilepsy Southwestern Ontario). The two English boards' rosters are the ONLY
board-vetted Durham lists that exist. This is a real, evidenced navigation fact, not a data gap
— and it is exactly the kind of thing a caregiver cannot find out for themselves.

---

# PART 2 — NEW CANDIDATE BODIES

### Sawubona Africentric Circle of Support
- **What it is:** A support organisation, originally the **Black Parents of Children and Adults with a Disability Support Group (BPSG)**, for families of African descent raising or supporting a person with a disability.
- **Who runs it:** Sawubona Africentric Circle of Support (charity/community organisation; DDSB SEAC member association).
- **Which municipality/municipalities:** Durham Region — seat held under the DDSB SEAC rule requiring the association to *"operate locally within Durham Region supporting families"*; the org's own site does not print a municipality.
- **Catchment (source's words):** DDSB by-law attestation above. Own site says only *"families of African descent"* — ⚠ **catchment is board-attested, not self-attested. Verifier must close this.**
- **Disability hook (quoted, own site):** *"the Black Parents of Children and Adults with a Disability Support Group (BPSG) was created in November 2020. Our goal is to provide a safe space for families of African descent to come together, share resources and expertise, and support one another through the unique and often challenging journey of **raising Black children or supporting a sibling of any age with a disability**."* Also: *"families caring for someone with special needs often face many challenges, including a lack of emotional support, isolation, funding, resources… For families in racialized communities who have a child with special needs, finding help can be especially difficult."*
- **Ages:** no cap stated — *"a child or adult with a disability"*, *"a sibling of any age"*. **In-scope 0–65.**
- **Cost / value:** not published. DDSB by-law forces an inference: **SEAC associations "must be no fee for services"**, so it is free at the point of use.
- **How to apply:** *"we invite you to join us"* — via `info@sawubonaacs.org` or the site's contact form. There is a Members Only area and a **Resource Directory** and a **Handbook and Toolkit** it publishes itself.
- **URLs:** `https://www.sawubonaacs.org/` **LOADED-OK** (HTTP 200, 236,616 b; Wix — read cleanly through `r.jina.ai`) · `https://www.sawubonaacs.org/mission-vision` · `/items-1` (Resource Directory) · `/sawubona-reso` (Handbook and Toolkit) · `https://www.ddsb.ca/about-ddsb/special-education-advisory-committee/` **LOADED-OK** (the independent second source).
- **Contact:** `info@sawubonaacs.org`; SEAC rep **Jenny McLaughlin**. No phone published. Instagram/X/Facebook group live.
- **Currency evidence:** seated on the DDSB SEAC roster as at the live 2026 page; site offers translation into **AM/AR/ES/FR/SO/SW/TI/YO** and carries a live funders panel — an actively maintained site, not a shell.
- **Confidence:** **medium-high.** Entity, disability hook and independent verification are all solid; what is missing is a published Durham catchment on its own site and a published programme/cost.
- **Modality + provenance:** DDSB SEAC roster → own site. Zero WebSearch spend.
- **Already carried?** `grep -i 'Sawubona' data/local_resources.csv data/programs.csv` → **0 hits. NEW.**

### Autism Home Base (Durham)
- **What it is:** A member-run social/recreation hub for **autistic adults 18+ and their families**, with a physical hub and a studio in Bowmanville plus activities at venues across Durham.
- **Who runs it:** Autism Home Base — charity, family-led, **receives no core government funding** (its own words).
- **Which municipality/municipalities:** **Clarington (Bowmanville)** is the hub and studio; activities *"at venues across Durham Region"*.
- **Catchment (source's words):** *"We offer activities at venues across **Durham Region**, and at our community hub and new studio in **Bowmanville**."*
- **Disability hook (quoted):** *"A social hub for Autistic adults and the people who love them."* · *"We are Autistic adults across the spectrum and their friends and family…"* · membership terms: *"**Participants must be 18 years of age or older.**"*
- ⚠⚠ **READ FOR THE EXCLUSION — and there is one that changes who this works for.** Membership terms, verbatim: *"**All members who require communication, behavioural or navigational support must be accompanied by a family caregiver/guardian who is 18 years of age or older and who will participate in the activity.** In the event that a family caregiver is unavailable, paid caregivers may attend as support **no more than 10% of sessions**."* → **This is NOT respite. A caregiver looking for a break cannot use it as one.** Also: *"Each family will be asked to contribute volunteer hours and support fundraising efforts."* — participation is a condition, not an option.
- **Ages:** **18+** (explicit). In-scope up to 65.
- **Cost / value:** *"an annual fee per family which renews each **December**"* — the fee amount is **NOT on the membership-terms page**; the DDSB partner blurb prices it: *"**It's $100 per year per family.**"* ⚠ Two sources, one price, one silence — verifier should confirm the current figure with AHB before shipping a dollar amount.
- **How to apply:** `https://autismhomebase.com/account-registration/` then `/membership-onboarding/`; *"All participating members must complete a registration package."* Payment by cash, cheque or e-transfer to `accounting@autismhomebase.com`.
- **URLs:** `https://autismhomebase.com/` **LOADED-OK** · `/membership-terms/` **LOADED-OK** · `/what-we-do/`, `/hub/`, `/studio/`, `/explore-programs/`, `/member-programs/`, `/zen-den/`, `/leap_workshops/`, `/autismafter18/`, `/contact-us/` all present in `wp-sitemap-posts-page-1.xml` **LOADED-OK** · ⚠ guessed `/become-a-member/` **404** — take paths from the sitemap. DDSB's link to its **Impact Report** (`https://media-003-ca.cdn.govstack.com/ddsb-ca/media/eadaaijz/impact-report-autism-home-base.pdf`) **LOADED-OK**, 2,795,421 b, real PDF.
- **Contact:** `info@autismhomebase.com` · **289-278-3489** (from the DDSB 2024 Life Beyond High School Event Guide, p.8).
- **Currency evidence:** live members' area with login, a current member calendar, a published events slate (Polar Bear Swim, World Autism Day, Angels Walk/Run, Charity Golf Tournament), and a dated third-party Impact Report hosted by DDSB. Fee "renews each December" is an operating cadence, not marketing.
- **Confidence:** **high.**
- **Modality + provenance:** DDSB "Life Beyond High School Transition Supports" page → DDSB 2024 Event Guide PDF → own site + own sitemap. Also on DCDSB's Pathways autism list. Three independent surfaces.
- **Already carried?** **0 hits. NEW.**

### Sarah's Place
- **What it is:** A day program and learning centre in Whitby for adults with disabilities — education, movement, life skills, arts, hot lunch, field trips; a recreational program is advertised as coming.
- **Who runs it:** Sarah's Place (charity/non-profit day-program operator).
- **Which municipality/municipalities:** **Whitby.**
- **Catchment:** placed under **"Whitby"** in the DDSB 2024 Life Beyond High School Event Guide (p.4). Own site does not print a catchment. ⚠ **open.**
- **Disability hook (quoted, own site):** program pages are written for *"our members"* with *"Life Skills lessons … tailored to empower our members with essential abilities for daily living"*; the DDSB guide's classification is the explicit hook: listed under **COMMUNITY SUPPORTS / Whitby** with *"✓ Day Program ✓ Community Events"*. It also runs a **Family Advocacy** page.
- **Ages:** not published on-site. The guide places it in a post-secondary-transition (18+) context.
- **Cost / value:** not published.
- **How to apply:** `https://www.sarahsplace.ca/contact` · `info@sarahsplace.ca` · **905-556-1632**.
- **URLs:** `https://www.sarahsplace.ca/` **LOADED-OK** (HTTP 200, 394,864 b) · `/day-program-learning-centre` **JS-only** (Wix; raw HTML returns CSS, and the fetch errored `HTTP/2 stream not closed cleanly` — **read successfully through `https://r.jina.ai/https://…`**) · `/our-story`, `/our-team-1`, `/family-advocacy`, `/faq`, `/community-partners`, `/calendar`, `/recreational-program-coming-soon` all in `pages-sitemap.xml` **LOADED-OK**.
- **Contact:** 905-556-1632 · info@sarahsplace.ca (DDSB Event Guide p.4).
- **Currency evidence:** a live calendar and event list; "coming soon" pages for a recreational program and professional development — an expanding operation. ⚠ **No dated first-party artefact was captured. Currency is MEDIUM.**
- **Confidence:** **medium** — real entity, real service, but ages, cost and catchment are all unpublished.
- **Modality + provenance:** DDSB 2024 Life Beyond High School Event Guide PDF (board-curated) → own site + own sitemap.
- **Already carried?** **0 hits. NEW.**

### Nova's Ark
- **What it is:** A registered charity running an animal- and nature-based individualised day program ("Out of the Box") and summer camp for people with disabilities, on a rural property.
- **Who runs it:** Nova's Ark — **Registered Charity #85916 1176 RR0001** (printed on its own home page).
- **Which municipality/municipalities:** **Whitby** (rural) per the DDSB Event Guide p.5 — *"Nova's Ark is a specialized service provider in rural Whitby."* ⚠ the org's land acknowledgement names *"the Mississaugas of Scugog Island First Nation"*, which is a treaty statement, not a location.
- **Catchment:** not stated by the org. Board-placed under **Whitby**.
- **Disability hook (quoted):** DDSB partner blurb — *"Nova's Ark is devoted to providing individualized, strength-based programming for individuals of all ages and abilities. The **'Out of the Box' week day program** offers unique, personalized learning … Using the natural environment and a variety of **therapy animals** … Our focus continues to be on **social and communication skills** to enhance integration in the community."* Own site: *"programs are designed to fit individual needs. We focus on the individual's strengths…"*
- **Ages:** *"individuals of all ages and abilities"* (DDSB blurb). Guide lists *"✓ Day Program ✓ Summer Camp ✓ Therapeutic Interventions"*.
- **Cost / value:** not published.
- **How to apply:** **905-706-1009** · `novasark@sympatico.ca`.
- **URLs:** `https://novasark.ca/` **LOADED-OK** (HTTP 200, 17,373 b) · `https://novasark.ca/programs/` **LOADED-OK** (HTTP 200, 13,828 b).
- **Contact:** 905-706-1009 · novasark@sympatico.ca (both the DDSB transition page and the Event Guide).
- **Currency evidence:** live charity registration number on the home page; **⚠ no date captured — currency MEDIUM.**
- **Confidence:** **medium-high** (charity number + two board sources + live own-site).
- **Modality + provenance:** DDSB transition page and DCDSB Pathways "Day Programs" list (both boards independently) → own site.
- **Already carried?** **0 hits. NEW.**

### My Place Day Program
- **What it is:** A day program for adults with disabilities focused on social skills, fitness goals, job search and **public transit training**.
- **Who runs it:** My Place (day-program operator; corporate status not published — ⚠ may be a private business, which would put it out of scope).
- **Which municipality/municipalities:** **Pickering** (DCDSB and the DDSB Event Guide both place it in Pickering).
- **Catchment (source's words, own site):** *"We are currently accepting members in the **Pickering, Scarborough, and Brampton** areas."* — so its Durham footprint is Pickering only.
- **Disability hook (quoted, own site):** *"My Place Day Program offers a supportive and interactive community for **adults with special needs**, their families, and caregivers."* And the gap it names, which is exactly our transition problem: *"'What happens to our young adults once they reach the age of 22?' Unfortunately, the answer is often 'nothing.'"*
- **Ages:** *"considering extending our services to **individuals aged 18 and above** who require after-school support"* — i.e. today it is post-22-shaped; **18+ is aspirational, not current. Read this one carefully before publishing an age.**
- **Cost / value:** not published.
- **How to apply:** register on-site; `info@myplacedp.ca` · **416-697-5223**.
- **URLs:** `https://myplacedp.ca/` **LOADED-OK** (HTTP 200, 15,518 b). DCDSB link `https://myplace.ca/` in its own text but the working href is `myplacedp.ca`.
- **Contact:** info@myplacedp.ca · 416-697-5223.
- **Currency evidence:** *"we are exploring options for aftercare and weekend care"* — forward-looking prose, no date. **Currency WEAK.**
- **Confidence:** **medium-low.** Real and disability-hooked, but corporate form unknown, no cost, no date, and the age statement is conditional.
- **Modality + provenance:** DCDSB Pathways "Day Programs" + DDSB Event Guide p.6 → own site.
- **Already carried?** **0 hits. NEW.**

### Tristan's Place
- **What it is:** An Oshawa mental-health and day-program provider; the DDSB Event Guide is the only source that states its **dual-diagnosis** specialism.
- **Who runs it:** Tristan's Place. ⚠ Its own site reads as a **counselling/psychotherapy practice** (*"psychotherapy and counselling, strength activities, individuals and group sessions"*) — corporate form not published.
- **Which municipality/municipalities:** **Oshawa.**
- **Catchment:** not published by the org; board-placed under Oshawa.
- **Disability hook:** ⚠ **the hook is on the BOARD's page, not the operator's.** DDSB Event Guide p.7, verbatim: *"Tristan's Place is a mental health and day program service provider in Oshawa. What They Offer: ✓ Crisis Support ✓ **Dual Diagnosed Day Program** ✓ **Dual Diagnosed Respite**."* The org's own site says only *"empower people affected by life's adversities"* — **no disability eligibility prose at all.**
- **Ages:** not published anywhere.
- **Cost / value:** not published (a fee-for-service therapy practice would normally charge).
- **How to apply:** **905-233-8817** · `mentalhealthsupport@tristansplace.ca`.
- **URLs:** `https://tristansplace.ca/` **LOADED-OK** (HTTP 200, 20,549 b, thin site).
- **Contact:** 905-233-8817 (both sources agree).
- **Currency evidence:** *"Now Accepting New Clients!"* and *"Copyright © 2025"* — **2025 copyright, so at least one year stale relative to today.**
- **Confidence:** **low-medium.** ⚠ **DO NOT SHIP AS A DUAL-DIAGNOSIS RESPITE ROW ON THE BOARD'S WORD ALONE.** Dual-diagnosis respite is scarce and high-value in Durham, so a wrong row here does real harm. The operator must confirm it.
- **Modality + provenance:** DDSB 2024 Event Guide p.7 → own site.
- **Already carried?** **0 hits. NEW (as a lead).**

### Karis Disability Services (Durham)
- **What it is:** A faith-based developmental-services provider delivering day programs, recreation and housing supports in Durham. (Formerly **Christian Horizons** — the repo grep covers both names.)
- **Who runs it:** Karis Disability Services (charity, province-wide).
- **Which municipality/municipalities:** placed under **Whitby** by the DDSB Event Guide p.5.
- **Catchment (source's words):** *"Karis Disability Services is a faith-based developmental service provider **in Durham**."* (DDSB Event Guide p.5.)
- **Disability hook (quoted):** as above — *"developmental service provider"*; *"✓ Day Program ✓ Recreation Programs ✓ Housing Supports"*.
- **Ages:** not published in the guide.
- **Cost / value:** not published; developmental day/housing supports of this type are normally DSO/Passport-routed.
- **How to apply:** **705-741-1977** · `cedo@karis.org` (a **Peterborough** number for a Durham service — flag for the verifier).
- **URLs:** `https://karis.org/` **LOADED-OK** (HTTP 200, 31,827 b). ⚠ `karis.org/locations/` **404** and **`karis.org/sitemap.xml` 404 and `/wp-sitemap.xml` 404** — no cheap enumeration path; the Durham location page was NOT found this run. **Open.**
- **Contact:** 705-741-1977 · cedo@karis.org.
- **Currency evidence:** live own-site; **⚠ no Durham-specific first-party page reached. Currency for the DURHAM presence is WEAK — board guide only.**
- **Confidence:** **medium.** Organisation is certain; the Durham footprint rests on one board PDF.
- **Modality + provenance:** DDSB 2024 Event Guide p.5.
- **Already carried?** `grep -Ei 'Karis Disability|karis.org|Christian Horizons'` → **0 hits. NEW.**

### Global Community Development Network Inc. (GCDN)
- **What it is:** A day program in Pickering.
- **Who runs it:** GCDN Inc.
- **Which municipality/municipalities:** **Pickering.**
- **Catchment:** *"GCDN is a day program provider located in Pickering."* (DDSB Event Guide p.6.)
- **Disability hook:** ⚠ **the guide's classification is the only hook** — it sits under COMMUNITY SUPPORTS / Ajax & Pickering alongside the developmental-services providers, and on DCDSB's **Day Programs** list. Its own site's front matter is an events feed (Fun Fridays, sensory games, field trips, nature series) consistent with a special-needs day program but **not stating eligibility**.
- **Ages:** not published.
- **Cost / value:** not published.
- **How to apply:** **416-725-7079** · `info@gcdn.ca`.
- **URLs:** `https://www.gcdn.ca/` **LOADED-OK** (HTTP 200, 63,315 b) · `https://www.gcdn.ca/sitemap.xml` **LOADED-OK** (an events-heavy sitemap: `/events/pasta-sensory-games`, `/events/nature-series-all-about-dogs`, `/events/summer-program-party`, …) · guessed `/about-us` **404**.
- **Contact:** 416-725-7079 · info@gcdn.ca.
- **Currency evidence:** ⭐ a **live dated events feed** (summer programme party, field trips, Fun Fridays) — this is exactly the "current fee schedule / recent item" the six-test bar asks for, and it is the strongest currency signal among the small Durham day programs.
- **Confidence:** **medium** — currency strong, eligibility prose absent.
- **Modality + provenance:** DCDSB Pathways "Day Programs" + DDSB Event Guide p.6 → own site + own sitemap.
- **Already carried?** **0 hits. NEW.**

### Progressive Life Centre
- **What it is:** A specialised service provider in Ajax offering employment-readiness and one-to-one essential-skills sessions.
- **Which municipality:** **Ajax.**
- **Catchment:** *"Progressive Life Centre is a specialized service provider in **Ajax**."* (DDSB Event Guide p.6.)
- **Disability hook:** guide classification only — COMMUNITY SUPPORTS / Ajax & Pickering, *"✓ Specialized Programs ✓ Employment Readiness Programs ✓ Essential Skills – One on One Sessions"*.
- **Cost / ages:** not published. **How to apply:** `radica@progressivelifecentre.ca`; no phone published.
- **URLs:** `https://www.progressivelifecentre.ca/` **LOADED-OK** (HTTP 200, 53,634 b).
- **Confidence:** **low-medium** — eligibility prose not read first-party this run. **LEAD-plus.**
- **Already carried?** **0 hits. NEW.**

### Melly's Workplace
- **What it is:** A pre-employment **social enterprise** in Whitby running an employment-readiness programme.
- **Which municipality:** **Whitby.** **Catchment:** *"Melly's Workplace is a pre-employment, social enterprise in Whitby."*
- **Disability hook:** guide classification (EMPLOYMENT SUPPORTS, in a guide whose entire audience is students with special education needs); *"✓ Employment Readiness Program ✓ Community Events"*. ⚠ **not stated by the operator.**
- **How to apply:** `info@mellysworkplace.ca`. **URLs:** `https://www.mellysworkplace.ca/` **LOADED-OK** (HTTP 200, 85,959 b; **Shopify** — `sitemap.xml` LOADED-OK with products/pages/collections/blogs children, so it sells goods).
- **Confidence:** **low-medium.** A social enterprise that trades is a plausible row but the disability gate is unread. **LEAD-plus.**
- **Already carried?** **0 hits. NEW.**

### Ontario Parents for Visually Impaired Children (OPVIC)
- **What it is:** Provincial parent advocacy body for children with vision loss; **DDSB SEAC member**.
- **Catchment:** provincial. **Disability hook (quoted, DDSB page):** *"the provincially recognized non-profit, non-partisan advocacy voice of parents and guardians of children with vision loss in Ontario. This includes children and youth who are **blind, or who have low vision, deaf blindness, or vision loss combined with one or more disabilities**."*
- **Contact:** `opvicfeedback@gmail.com` · `www.opvic.ca` · Facebook/X live. **URL not independently loaded this run.**
- **Confidence:** **medium.** Provincial advocacy, no local delivery → per the brief's scope rule this is closer to **routing knowledge than a Durham row**, but it is the ONLY vision-loss parent body on any Durham board's roster and the repo carries no equivalent.
- **Already carried?** **0 hits. NEW.**

### VOICE for the Hearing Impaired (VOICE for Deaf and Hard of Hearing Children)
- **What it is:** Parent/advocacy association for children with hearing loss; **DCDSB SEAC member**.
- **Disability hook:** DCDSB's own composition sentence — *"representatives of local associations that further the well-being of groups of exceptional children or adults"* — plus the name.
- **Confidence:** **low-medium** — named on a first-party board page, nothing else read. **LEAD.** Worth closing because Durham's only carried hearing body in this sweep is Durham Deaf Services, and no CHS Durham service point is carried at all (see §3.4).
- **Already carried?** **0 hits. NEW.**

### DDSB Transition Coordinators (Inclusive Student Services)
- **What it is:** A named, free, board-employed role that helps a family through the transition out of secondary school — connecting them to community agencies and running **Integrated Transition Meetings** at school level.
- **Who runs it:** Durham District School Board, Inclusive Student Services (municipal-tier public body).
- **Which municipality/municipalities:** all eight Durham municipalities (DDSB is region-wide).
- **Catchment:** DDSB students and their families.
- **Disability hook (quoted):** *"In this role, the Transition Coordinator supports school teams in developing **Individual Education Plans (IEP's)** and implementing a student-focused approach that identifies the student's goals for work, further education and life in the community… **provide opportunities that assist in the growth and development for students with disabilities**."* And the questions it exists to answer, verbatim, which map straight onto our product: *"What government aid is available, if any? Will my child be able to work? Is my child ready for college? … **How do I prepare financially for my child's needs after high school?**"*
- **Ages:** secondary-school age through exit (to 21 in Ontario).
- **Cost / value:** free (board staff).
- **How to apply:** contact a coordinator directly — the page publishes them: **Sade (Folashade) Gbalajobi** `Folashade.gbalajobi@ddsb.ca` **905-706-5210** · **Ashley Romano** `Ashley.romano@ddsb.ca` **905-391-0153** · **Braden Sherwood** `Braden.Sherwood@ddsb.ca` **905-391-0702**. ⚠ **The page's own prose names only Gbalajobi and Sherwood ("Sade Gbalajobi and Braden Sherwood work with the Inclusive Student Services team") but the contact block lists THREE including Ashley Romano** — an internal inconsistency; take the contact block.
- **URLs:** `https://www.ddsb.ca/about-ddsb/inclusive-student-services/life-beyond-high-school-transition-supports/` **LOADED-OK** (HTTP 200, 259,989 b).
- **Currency evidence:** the same page links **"2025-Life Beyond High School Transition Planning"** (`…/snng250o/2025-life-beyond-high-school-transition-planning.pdf` **LOADED-OK**, 9,981,548 b) — a 2025-stamped artefact.
- **Confidence:** **high.**
- **Already carried?** No DDSB body of any kind in `data/`. **NEW.** ⭐ Analogous to the carried `prog_ycdsb_life_after_high_school`.

### DDSB "Life Beyond High School" — the transition event and its Community Guide
- **What it is:** An annual board event connecting DDSB families to Durham transition agencies, **now replaced by an always-on web resource** plus a downloadable event guide.
- **The board says so itself, verbatim:** *"We are excited to launch this resource which supports access at any time, from anywhere & **replaces the previous in-person format**."* ⚠ **This is a programme that quietly changed shape — the kind of thing the brief flags. Anyone answering "when is the Life Beyond High School event" from an older source will be wrong.**
- **Cost:** free. **Ages:** secondary → adult transition.
- **URLs:** page as above **LOADED-OK**; guide `https://media-003-ca.cdn.govstack.com/ddsb-ca/media/4bhfr4le/lbh-2024-25-community-guide.pdf` **LOADED-OK** (HTTP 200, 1,092,056 b, 13 pages, extracted with `pypdf`).
- **Currency evidence:** the guide's own line — *"general information from all the participating Community Partners that attended this year's Life Beyond High School Event, **on October 23rd, 2024**"* — a hard date. **Also its own honest caveat, which we should carry: *"Please note, this is not an exhaustive list of all service providers and/or resources."***
- **Confidence:** **high.**
- **Already carried?** **NEW.**

### DCDSB "Pathways to Student Success — Community Resources" (transition appendix)
- **What it is:** DCDSB's transition-to-adult agency list, published as two web pages rather than a PDF: *Recreation/Social Programs and Community Agencies* and *Health Care Supports*.
- **Its own scope caveat, verbatim:** *"We offer these resources and links as a potential starting point to help support students and families as they transition to post-secondary education. Although we have made an effort to include a wide variety of resources, **this is not a finite list**. The DCDSB does not represent or speak on behalf of any other organization…"*
- **URLs:** `https://www.dcdsb.ca/our-programs-learning/academics/pathways-to-student-success/community-resources/recreationsocial-programs-and-community-agencies/` **LOADED-OK** (110,942 b) · `…/community-resources/health-care-supports/` **LOADED-OK** (108,723 b).
- **Confidence:** **high** as a source; the bodies it names are triaged individually above and in §5.
- **Already carried?** **NEW.**

### DCDSB Project SEARCH (Durham)
- **What it is:** The Project SEARCH supported-employment internship model, running in Durham through DCDSB with a **Business Advisory Council**.
- **URLs:** `https://www.dcdsb.ca/our-programs-learning/student-services-special-education/project-search/` and `…/academics/pathways-to-student-success/project-search/business-advisory-council/` — both present in the **live sitemap** (LOADED-OK); page bodies not individually read this run.
- **Already carried?** `grep -i 'Project SEARCH' data/programs.csv` → **3 hits, none Durham.** ⭐ **This is a CATCHMENT/INSTANCE gap: Project SEARCH is carried for other areas and Durham has its own DCDSB instance.** **NEW instance — high value, and cheap for the verifier to close.**

---

# PART 3 — EDITS TO CARRIED ROWS (both sides quoted, per the finder brief)

### ⭐⭐ EDIT 1 — `loc_kerrys_place` (Kerry's Place Autism Services): catchment omits ALL of Durham
- **WHAT WE CARRY**, `data/local_resources.csv`, `serves_municipalities`, verbatim:
  `Toronto|Vaughan|Markham|Richmond Hill|Newmarket|Aurora|King|East Gwillimbury|Georgina|Whitchurch-Stouffville|Mississauga|Brampton|Caledon|Barrie|Orillia|Wasaga Beach|Collingwood|Clearview|Midland|Penetanguishene|Tiny|Tay|Springwater|Bradford West Gwillimbury|New Tecumseth|Innisfil|Essa|Adjala-Tosorontio|Oro-Medonte|Ramara|Severn`
  — **not one Durham municipality.** `service_system_region` = `Toronto (Ontario-wide org)`.
  Carried `notes` show the row has been extended twice already ("2026-06-15 … extended to the 9
  York municipalities"; "W0P2 PEEL (2026-08-20): CATCHMENT EXTENDED TO PEEL"), so extension is
  the established pattern for this row, not a novel change.
- **WHAT THE SOURCE SAYS**, `https://www.kerrysplace.org/contact-us/` **LOADED-OK** (HTTP 200,
  29,199 b), under "Kerry's Place Regional Directory", verbatim:
  > *"**East Region** — The East Region Covers **Durham (Pickering to Newtonville)**,
  > Northumberland (Port Hope to Brighton), HKPR …, Southeast Region …"*
  > *"**Durham** — Toll Free: 1-833-77-KERRY (1-833-775-3779) · **Phone: 905-579-2720** ·
  > Fax: 905-720-0348"*
  Corroborated independently by DDSB's transition page (*"Kerry's Place … **905.579.2720** ·
  info@kerrysplace.org"*) and by the DDSB 2024 Event Guide p.7 (*"Kerry's Place is an Autism
  service provider **in Durham**. ✓ Day Program – DSO ✓ Social Groups ✓ Respite ✓ Employment
  Supports ✓ Specialized Services"*), and by DCDSB's Pathways autism list.
- ⚠⚠ **DO NOT FLATTEN THIS TO "Durham Region".** The operator's own words are
  **"Durham (Pickering to Newtonville)"** — the lakeshore corridor: **Pickering, Ajax, Whitby,
  Oshawa, Clarington** (Newtonville is in Clarington). **The three north-Durham townships —
  Brock, Scugog, Uxbridge — are NOT inside the phrase.** A family in Uxbridge told "Kerry's Place
  serves you" on the strength of a flattened catchment would be told something the operator does
  not say. Precious Minds and Community Living Durham North are the north-Durham answers.
- **Proposed edit:** add `Pickering|Ajax|Whitby|Oshawa|Clarington` to `serves_municipalities`;
  record the Durham line **905-579-2720** and the East Region designation in `notes`; record the
  Pickering-to-Newtonville boundary explicitly so it is not later widened by inference.
- **Timestamp guard:** `git log --oneline -- data/local_resources.csv` not run for this claim —
  but the claim is not that the repo is wrong-in-principle, only that Durham was never added, and
  the row's own notes date its last extension to 2026-08-20 (Peel), before this Durham onboarding.

### EDIT 2 — `loc_autism_ontario` (Autism Ontario): a NAMED Durham chapter with its own phone and
### mailbox exists, and the row's `service_system_region` warns against asserting a region
- **WHAT WE CARRY:** `serves_municipalities` = **EMPTY**; `geography_type: province`;
  `service_system_region` carries a deliberate warning that Autism Ontario's own materials
  disagree about regions and *"Do not assert a region to a Hamilton family — use the provincial
  front door."*
- **WHAT THE SOURCE SAYS** (DDSB SEAC page, **LOADED-OK**), verbatim:
  > *"**Autism Ontario Durham Region** … The **Durham Chapter** of Autism Ontario has focus on
  > providing social learning opportunities for children, youth and their families."*
  > Website: `https://www.autismontario.com/region/central-east` · Email:
  > **`Durham@autismontario.com`**
  and (DDSB transition page, **LOADED-OK**), verbatim:
  > *"**Durham Region Chapter of Autism Ontario** — **905.432.5092** · 1.866.495.4680 ·
  > durham@autismontario.com. **Currently serving hundreds of families throughout Durham Region**,
  > Autism Ontario - Durham Region is comprised of parents and others who volunteer…"*
- ⚠ **The two DDSB pages disagree with each other about the region name:** the SEAC page links
  `/region/central-east` while the chapter is called "Durham Region". That is the SAME failure
  mode the carried row already documents for Hamilton. **Recommend: do NOT assert a region
  label; DO add the Durham-specific contact points** (`Durham@autismontario.com`, 905-432-5092)
  as a Durham service point, since a family needs a door, not a taxonomy.
- Also carried elsewhere: `prog_march_break_reimbursement` (MCCSS-funded, Autism Ontario-run) —
  a Durham family is eligible for it and nothing in `data/` currently connects them to a Durham
  chapter contact.

### EDIT 3 — `loc_dnaagdawenmag_binnoojiiyag`: DCDSB lists it as a **Durham** health-care support;
### our catchment is Simcoe-only. ⚠ **I could NOT settle this and I am NOT asserting the edit.**
- **WHAT WE CARRY:** `serves_municipalities` = `Barrie|Midland|Tiny|Ramara`; and the row's own
  note is explicit about why: *"THE GRAIN OF THE CATCHMENT: this is a MEMBER-COMMUNITY service,
  not a muni…"* (member communities: Beausoleil, Rama, Hiawatha, Alderville).
- **WHAT THE SOURCE SAYS:** DCDSB's *Health Care Supports* page (**LOADED-OK**) lists
  **"Dnaagdawenmag Binnoojiiyag Child & Family Services" → `https://www.binnoojiiyag.ca/`**
  among the resources it offers *Durham* families for life after graduation.
- **Why this is NOT an edit yet:** a school board's resource list is a pointer, not a catchment
  statement, and the carried row already warns the catchment is by member community rather than
  by municipality. **Alderville and Hiawatha are Rice Lake communities adjacent to but outside
  Durham.** The brief's rule — a correction must quote both sides and a difference cannot be
  evidenced from one side — bites here: I have DCDSB's pointer but **no first-party Binnoojiiyag
  page naming Durham.** `binnoojiiyag.ca/about/communities/` was **not fetched this run.**
  **OPEN. One cheap fetch closes it.**

### ⚠ ANNOTATION (not a repo edit) — the Durham Family Court Clinic has REBRANDED, and both
### school boards still publish the dead brand
- **DCDSB** publishes *"Durham Family Court Clinic → `http://www.dfcc.org/`"*; **DDSB** publishes
  a "Durham Family Court Clinic" partner block under Community and Recreational Supports with the
  copy *"In everything we do, DFCC is all about safe, hopeful, healthy communities."*
- **`http://www.dfcc.org/` 301-REDIRECTS to `https://nscommunity.ca/`** (verified: HTTP 200,
  49,941 b, `final=https://nscommunity.ca/`). The body reads: *"**Northstar** walks alongside
  justice-involved youth…"* · *"For over 40 years, **Northstar** has walked alongside youth and
  families in **Durham Region** who are navigating the complexities of the justice system.
  **Since 1980**…"* · *"Check out our **2026-2030 Strategic Plan**"*.
- **Northstar is ALREADY in this sweep** (`02_211index.md`, 5 Carlow Court, Whitby L1N 9T7,
  905-444-7470, Durham Region, 0 hits in `data/` → NEW). **What that block does NOT carry, and
  should:** (a) the former name **Durham Family Court Clinic / DFCC**, (b) that `dfcc.org` still
  resolves and redirects, (c) the dated **2026-2030 Strategic Plan** — which is *stronger*
  currency evidence than the block's "Last Updated On March 25, 2026" index stamp, and (d) that
  both Durham school boards still route families under the old name. Passing this to whoever
  writes the Northstar row.

### ⚠ ANNOTATION — a phone conflict inside ONE board's own site (LDADR)
`https://www.ddsb.ca/about-ddsb/special-education-advisory-committee/` publishes
**"Learning Disabilities Association of Durham Region … Telephone: 905-430-9230"**, while
`https://www.ddsb.ca/about-ddsb/inclusive-student-services/life-beyond-high-school-transition-supports/`
publishes **"Learning Disabilities Association of Durham Region — 905.426.1442"**. Same board,
same org, two numbers, both live pages. LDADR is already in this sweep; whoever writes its row
must take the number from **ldadr.on.ca**, not from DDSB. Both sides quoted here so the conflict
is not rediscovered.

---

# PART 4 — VERIFIED ABSENCES (grain + method + source, per the brief)

1. **No Durham-serving body sits on the Conseil scolaire Viamonde CCÉS.**
   *Grain:* the Viamonde CCÉS member roster for the 2025-26 committee year.
   *Method:* first-party adopted minutes PDF (7 April 2026, adopted 12 May 2026), extracted with
   `pypdf` — **not** a fetch-only 404. *Source:*
   `csviamonde.ca/fileadmin/viamonde/Documentation_des_Comites/3.3_-_2026-04-07-pv-rencontre_no_8_-_VF.pdf`.
   The five member organisations are Centre francophone du Grand Toronto, CAMH, Autism Ontario
   *Metro Toronto* Chapter, Contact Niagara, Epilepsy Southwestern Ontario.

2. **No Durham-serving body sits on the Csc MonAvenir CCÉS.**
   *Grain:* the roster as published on MonAvenir's own committee page, `modified 2026-08-12`.
   *Method:* `wp-json` page fetch (real body, member names rendered). *Source:*
   `cscmonavenir.ca/comite-consultatif-de-leducation-en-specialisee/`. Three of nine community
   seats are filled: Ontario Health atHome, Contact Niagara, Centre francophone du Grand Toronto.
   ⚠ **Six seats are VACANT and an open call runs to a 2030 mandate — so this absence reflects a
   half-empty committee, not a survey of francophone Durham.** Stated at that grain deliberately.

3. **Viamonde publishes no CCÉS member roster anywhere in its web page layer.**
   *Grain:* all 434 URLs of `csviamonde.ca/sitemap/pages/sitemap.xml`.
   *Method:* full sitemap enumeration + fetch of the three candidate pages
   (`/services/enfance-en-difficulte`, `/gouvernance/calendrier-du-comite-enfance-en-difficulte`,
   `/services/le-coin-dapprentissage/ressources-pour-les-eleves-a-besoins-particuliers`), all
   HTTP 200 with real bodies. The roster exists ONLY inside the minutes PDFs.

4. **The DCDSB Special Education Plan's "Standard 4 – Coordination of Services with other
   Ministries and Agencies" names NO community agency.**
   *Grain:* the Standard 4 section of the DCDSB Special Education Plan as published (page
   `…/student-services-special-education/special-education-plan/`, HTTP 200, 227,941 b, 41,370
   chars of text extracted, `Updated June 2026`). *Method:* full-text read of the rendered plan.
   Standard 4 covers only *"Students with Special Needs Arriving from Other Programs"* and the
   board's Entry Plan, listing generic source categories (*"Pre-school nursery programs;
   Intensive programs for children with autism; Care, treatment, and correctional programs;
   Programs offered by other district school boards"*) — **no named agency**.
   ⭐ **The named-agency layer this leg was sent to find lives instead on DCDSB's Pathways
   *Community Resources* pages, which is where I got it.** So the absence is real at its grain
   and does NOT mean DCDSB has no partner list.

5. **Durham Community Health Centre (formerly Carea CHC) publishes NO disability-specific stream.**
   *Grain:* every leaf of `durhamchc.ca/service-sitemap.xml` (21 service pages, enumerated).
   *Method:* sitemap enumeration, not keyword search. Its equity-based programs are **seniors ·
   newcomer · unsheltered · Black · Indigenous · 2SLGBTQI · children-youth-and-family ·
   corporate**; its clinical services are chronic disease, wellness, clinical care, health
   education, **GAIN (geriatric)**, family medicine, paediatric care, diabetes, gender care,
   hepatitis C, harm reduction, mental health. **No disability stream, no accessibility stream.**
   → Per the brief's scope rule this is **routing knowledge (a universal service), NOT a row**,
   and it is a *universal service*, not "no help available": *"free, community programs and
   services to people of all ages across **Oshawa, Whitby, Ajax and Pickering**"* (its blurb on
   the DDSB transition page). Recorded so nobody re-sweeps it.

6. **`inclusivehoops.com` returns HTTP 404** (918 bytes — a real 404, not a block). The DDSB 2024
   Event Guide p.9 lists *"Inclusive Hoops … 647 609 2143 · info@inclusivehoops.com"*.
   *Grain:* the domain only. **This is NOT a verified dissolution** — per the brief, the next step
   after a failed domain probe is a REGISTRY (Wayback CDX / CanadaHelps), which I did **not** run.
   **OPEN: a possible quietly-ended programme with a live-looking board listing.** Flagged as
   exactly the shape the brief calls a high-value find, and left unclosed.

7. **⚠ RECALL-LOSS STATEMENT (mandatory).** The 211 family is withdrawn as a discovery
   instrument. For a SEAC leg the loss is small — a roster is a first-party curated list and
   needs no index — but every absence above would previously have been cross-checked against
   discovery-BY-NEED, measured at 37% and 76% of records in two prior areas. Absences 5 and 6 in
   particular are weaker than they would have been, and absence 6 is explicitly left open.

---

# PART 5 — LEADS (named on a board surface, NOT cleared to candidate this run)

**From DDSB's transition page and 2024 Event Guide, and DCDSB's Pathways pages. All have `0` repo
hits. Ordered by my estimate of value.**

| Lead | Where | Why it matters | What's missing |
|---|---|---|---|
| **Canadian Council on Rehabilitation and Work (CCRW) — "Youth The Future"** | Oshawa (named as a delivery city) | ⭐ A **22-week disability-specific pre-employment programme, ages 15–30**, with certifications (First Aid, WHMIS, Food Handlers) then a 14-week paid placement. Verbatim: *"working age youth with disabilities (15-30)"*, *"programs currently serving Brampton ON, Mississauga ON, Scarborough ON, **Oshawa ON**…"*. Named staff: Monique Symister 289-222-0084 `msymister@ccrw.org`; Simone Muise 289-222-0085 `smuise@ccrw.org` | own-site not loaded; intake, cost and current cohort unverified |
| **Durham College — Access and Support Centre (ASC)** | Oshawa | Post-secondary accommodation office; *"services to students who are temporarily at-risk or identified with an **exceptionality**"*, assistive technology, self-advocacy coaching. 905-721-3123 `asc@durhamcollege.ca` | own-site not loaded |
| **Durham College — Community Integration through Co-operative Education (CICE)** | Oshawa | ⭐ *"gives individuals with **intellectual disabilities or significant learning challenges** the opportunity to enhance their academic and vocational skills with modified programming"* → **College Certificate**. 905-721-3126 `cice@durhamcollege.ca`. This is a real 18+ education pathway and the repo carries no Durham College row at all | own-site, fees, entry route |
| **Ontario Tech University — Student Accessibility Services (SAS)** | Oshawa | *"facilitating accommodations, support and services for students with **disability related needs**"* | own-site |
| **Agilec** | **Courtice (905-743-7242)** and **Ajax (905-426-8337)** | Two Durham storefronts; Agilec is an ODSP-ES/EO provider elsewhere in Ontario | **no disability gate published in the DDSB blurb** — must be read first-party before it counts |
| **Tropicana Community Services** | on DCDSB's list for Durham | Named by DCDSB under "Other Services"; Toronto-headquartered | Durham catchment unverified |
| **Deafblind Community Services (`deafblindservices.ca`)** | DCDSB Health Care Supports | Repo has **0** hits on any Deafblind spelling; Durham carries no intervenor-services body | Durham catchment |
| **Women's Multicultural Resource and Counselling Centre of Durham (`wmrcc.org`)** | DCDSB Health Care Supports | Durham-named, 0 repo hits | disability hook |
| **TeachAbility** (`teachability.wixsite.com`, `teachability@outlook.com`) | Event Guide p.8 | *"provides **coaching to adults with disabilities**"*, 1:1 + social groups | tiny; entity/corporate form; may be a private practice |
| **Phoenix Home Care** (`phoenixhomecare.co`, 437-449-2371, Oshawa) | Event Guide p.9 | *"residential respite home"* — **respite beds are scarce in Durham, so this is worth closing** | ⚠ likely a **private business** (gmail contact, `.co` domain) → probably OUT of scope; must be checked, not assumed |
| **All Abilities — Pickering Football Club** (`pickeringfc.ca/allabilities`) | Event Guide p.9 | *"a program for individuals with **intellectual or physical disabilities** to participate in sport"*, Pickering | own-site; cost |
| **Ready, Willing & Able (RWA) — Kerry's Place** (905-409-3342, `maite.bowes@kerrysplace.org`) | Event Guide p.10 | A named Durham-staffed employment programme sitting inside a body we already carry | programme page |
| **Partners for Planning (P4P)** (`planningnetwork.ca`) | Event Guide p.12 | Provincial; free webinars and action guides on **DSO, ODSP, RDSP, DTC, housing, estate planning** — i.e. our exact subject matter | provincial, so routing knowledge rather than a Durham row |
| **Transition Resource Guide for Students with Disabilities** (`transitionresourceguide.ca`) | Event Guide p.11 | Provincial post-secondary transition tool | provincial |
| **Fleming College CICE** (Peterborough, 705-749-5546) | Event Guide p.11 | ⚠ **the Event Guide misspells it "Flemming" and gives `cice@flemmingcollege.ca` / `flemmingcollege.ca` — a DEAD domain spelling.** The real one is `flemingcollege.ca`. Do not copy the board's typo into a row | out-of-area anyway |
| **Durham Region Unemployed Help Centre · YMCA Durham Employment Services** | Event Guide p.10 / DDSB | **No disability gate published.** OUT of scope per the brief (generic, no hook) — recorded so they are not swept again | — |
| **Association for Bright Children (ABC) Ontario** | DDSB SEAC | Giftedness is an Ontario *exceptionality* but not a disability benefit hook. The carried `loc_ycdsb_seac` note already reached this conclusion for York: *"ABC Ontario is the Association for Bright Ch…"* among bodies that *"do not belong in an answer"*. **Apply the same ruling here** | — |

**Grandview School Authority** — my task listed it; it is **already reported** in
`02_211index_ceh_subagent.md` (Ajax, under 21, referral by a Grandview therapist **before Jan 31**,
905-576-8403, `school@grandviewkids.ca`). **Not re-reported.** One improvement to pass on: that
block's currency evidence is a healthline stamp (WEAK by the brief's own rule that a registry is
weak for currency); **`grandviewkids.ca`'s own school page was not reached this run** and would
upgrade it. Separately, **Grandview Kids' Family Advisory Council** — a distinct body from
Grandview Kids itself — holds a DDSB SEAC seat (rep Seana Haley, `seanahaley@gmail.com`,
`www.grandviewkids.ca/family-advisory-council/`) and is **not** in the sweep.

---

# PART 6 — TWO OPEN ITEMS CLOSED AFTER THE FIRST WRITE-UP

### ⭐⭐ EDIT 3 IS NOW CONFIRMED — `loc_dnaagdawenmag_binnoojiiyag` catchment OMITS DURHAM
- **WHAT WE CARRY**, verbatim: `serves_municipalities` = `Barrie|Midland|Tiny|Ramara`.
- **WHAT THE SOURCE SAYS** — the agency's OWN member-community list,
  `https://www.binnoojiiyag.ca/about/communities/` **LOADED-OK** (HTTP 200, 16,341 b), verbatim
  and in full:
  > *"Communities: Beausoleil First Nation · Georgina Island · Hiawatha First Nation · Alderville
  > First Nation · Chippewas of Rama First Nation · **Scugog Island** · Moose Deer Point ·
  > Wahta Mohawks · Tungasuvvingat Inuit"*
- ⭐ **`Scugog Island` is the Mississaugas of Scugog Island First Nation — inside the Township of
  Scugog, Durham Region.** The carried row's own note already frames the catchment correctly as
  *"a MEMBER-COMMUNITY service, not a muni…"*, and named four of the nine communities; **the
  Durham one was missed.** DCDSB's pointer was right.
- **Proposed edit:** add **`Scugog`** to `serves_municipalities`; record the full nine-community
  list in `notes` (it also adds **Georgina**, York Region, and Moose Deer Point / Wahta,
  Muskoka — all currently absent, so this row under-states its reach in three directions, not
  one). Charity #830618088RR0001; head office 517 Hiawatha Line, Hiawatha K9J 0E6;
  1-844-523-2237; `info@binnoojiiyag.ca`; site footer stamped **© 2026**.
- **Both programmes it administers are already carried** (`prog_dbcfs_education_liaison`,
  `prog_dbcfs_jordans_principle`) — so this single-word catchment fix puts **Jordan's Principle
  representation and school-special-education advocacy** in front of Scugog Island families who
  are currently invisible to us. **Cheapest high-value fix in this whole leg.**

### Inclusive Hoops — bounded, but NOT declared dead
- `https://inclusivehoops.com/` → **HTTP 404**, 918 bytes (a real 404 body, not a block).
- **Wayback CDX** (`web.archive.org/cdx/search/cdx?url=inclusivehoops.com&matchType=domain`)
  returns exactly **ONE row in the entire archive**:
  `http://inclusivehoops.com/feed/  20260301213636  200`
  — i.e. the site served content as recently as **1 March 2026**, and the root 404s today.
- ⚠ **This is NOT a verified dissolution.** Per the brief: one CDX row is thin, the captured path
  is `/feed/` not the root (so I cannot say the root ever resolved), no CRA/CanadaHelps registry
  was checked, and a control CDX query timed out — meaning the archive was answering unreliably
  during this run. **Recorded as: a Durham programme published in a live 2024 board guide whose
  domain 404s five months after its only archived capture. Someone should phone 647-609-2143.**
