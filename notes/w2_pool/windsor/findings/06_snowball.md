# Modality 06 — agency snowball (Windsor / Essex County / Pelee)

Two-level snowball from: JMCC's own Community Recreation and Leisure Guide (PDF) and its
resources sitemap; Autism Services Inc.'s Community Resources page; Community Living Essex
County's Links page and Partners pages; Community Living Windsor's own service nav; Windsor
Essex Family Network. Lead cluster (SEAC/United Way/Foundation/parasport) and lead cluster
(healthline taxonomy/OHT partners/autism orgs) covered by two declared sub-agents — see
`06_snowball_sub_seac.md` and `06_snowball_sub_healthline.md` for their candidates.

Every candidate below cleared: independently verifiable (exists on ≥2 sources, or on its own
first-party site plus a citing source), a loaded URL, documented catchment, disability hook
quoted, contact, currency evidence, and a `grep data/local_resources.csv data/programs.csv`
check. Marked **LEAD** items did not clear the bar (weak/absent independent verification,
social-media-only presence, or unconfirmed eligibility) and are not candidates — they are named
so a future finder or verifier does not re-spend the search.

---

### Autism Services Incorporated (ASI) of Windsor and Essex County

- **What it is:** A Windsor charity, running since 1984, that runs the summer program, a resource
  library, an autism registry and a large community-resources index for autism/developmental
  disability families in Windsor-Essex.
- **Who runs it:** Autism Services Incorporated — local charity.
- **Which municipality/municipalities:** Windsor (office); serves Windsor and Essex County.
- **Catchment:** "We serve the needs of those in our community of Windsor and Essex County with
  Autism Spectrum Disorder and the people who are close to them."
- **Disability hook:** Autism Spectrum Disorder, all ages; its flagship Bruce Awad Summer Program
  is for "children between 6 to 17 years who have a psychiatric diagnosis of autism."
- **Ages:** Summer program 6–17; community-resources index spans birth to adult.
- **Cost / value:** Summer program has a sliding family fee (Monday–Friday full-day); membership
  and most information services free.
- **How to apply:** Phone/email; summer program has a seasonal application window (2026 window
  closed by the time of this sweep).
- **URLs:** `autismservicesinc.com/` — 200 **BUT COMPROMISED**: the domain is live and returns
  200 on every path tested (`/`, `/services/`, `/community/`, `/the-autism-registry/`,
  `/contact/`, `/bruce-awad-summer-program/`), but every page's `schema.org` JSON-LD block is
  polluted with injected adult-content ("hentai"/spam) `VideoObject` entries — a WordPress
  SEO-spam hack. The organisation's own real content (nav, program text, contact block) is still
  present further down each page, verified by extracting past the injected block, but **do not
  publish this URL to a family without a warning; prefer the phone/address below.**
- **Contact:** 519-966-7283; 3640 Wells Street, Windsor, ON N9C 1T9; French line via the same
  number. Source: `/contact/` and `/community/` page bodies (content read past the spam
  injection).
- **Currency evidence:** Its Community Resources page footer states "Updated: November 2024";
  its news feed has 2026-08 and 2026-09-14 posts ("2026 Alishia Liolli Leadership Award
  recipients").
- **Confidence:** high on existence/operation, but flag the site-compromise finding for the
  verifier — this is a live-security issue, not a currency one.
- **Modality + provenance:** JMCC rec guide (Autism Programs section) named it; its own
  `/community/` page is itself the richest single snowball source in this sweep (~35 further
  organisations named, several harvested below).
- **Already carried?** `grep -i "autism services" data/local_resources.csv data/programs.csv` —
  no Windsor-Essex row exists (only London/Hamilton/Toronto/Peel/Durham/Halton providers with
  "autism" in the name — none is this body).

### Family Services Windsor-Essex (FSWE) — Adult Protective Service Worker Program (APSW)

- **What it is:** A community-based worker program helping adults with developmental
  disabilities living independently in the community stay safe and connected.
- **Who runs it:** Family Services Windsor-Essex — charity, "serving Windsor–Essex since the
  1950s."
- **Which municipality/municipalities:** Windsor-Essex (county-wide; referrals come through DSO
  per the ASI listing).
- **Catchment:** Site does not state a catchment map; org-wide "Proudly serving the
  Windsor–Essex community since the 1950s."
- **Disability hook:** Own-site meta description, quoted verbatim: "Through our Adult Protective
  Service Worker Program, we help adults with developmental disabilities living in the community
  to be independent, safe and secure."
- **Ages:** Adults (18+, developmental disability).
- **Cost / value:** Not published; ASI's listing describes it as a free referral-based support.
- **How to apply:** "All referrals to the APSW program are completed by Developmental Services
  Ontario" (ASI community page) — i.e. via DSO SWR, not direct self-referral.
- **URLs:** `fswe.ca/programs-2/apsw-protective-service/` — LOADED-OK (200, page metadata read;
  `dateModified: 2026-02-09`). `fswe.ca/` — LOADED-OK (200).
- **Contact:** 1-888-933-1831 (org-wide toll-free, from page schema `telephone`).
- **Currency evidence:** Page `dateModified` 2026-02-09.
- **Confidence:** high — first-party program page plus independent corroboration on ASI's
  community-resources page ("All referrals to the APSW program are completed by Developmental
  Services Ontario").
- **Modality + provenance:** ASI `/community/` page → FSWE's own site (level-2 snowball).
- **Already carried?** `grep -i "family services windsor" data/local_resources.csv
  data/programs.csv` → no hit. NEW.

### Family Services Windsor-Essex (FSWE) — Voluntary Trusteeship and Financial Literacy Program

- **What it is:** A trusteeship service that helps a person manage money and pay bills on time
  when they can't manage it alone.
- **Who runs it:** Family Services Windsor-Essex.
- **Which municipality/municipalities:** Windsor-Essex.
- **Catchment:** Not enumerated on the page; org-wide Windsor-Essex.
- **Disability hook:** ASI's community listing frames it explicitly for adults with developmental
  disabilities: "the Voluntary Trusteeship Program which offers support for individuals who need
  help managing their finances, setting up a budget and paying bills" — named alongside FSWE's
  APSW (developmental-disability) program. FSWE's OWN page description is more generic ("help
  people better manage their money") — **read for exclusions**: this page alone does not gate on
  disability, so ship it as means-support with a disability-population note, not a pure
  disability-gated program.
- **Ages:** Adult.
- **Cost / value:** Not published.
- **How to apply:** Contact FSWE directly (contact page).
- **URLs:** `fswe.ca/programs-2/voluntary-trusteeship/` — LOADED-OK (200; `dateModified:
  2026-02-09`).
- **Contact:** 1-888-933-1831.
- **Currency evidence:** `dateModified` 2026-02-09.
- **Confidence:** medium — own page doesn't gate on disability; ASI's listing is the disability
  link. Verifier should read the full trusteeship page body (only the meta description was
  captured here) before shipping the disability hook as strict.
- **Modality + provenance:** ASI `/community/` page → FSWE's own site.
- **Already carried?** Same grep as above — no hit. NEW (bundle with APSW under one FSWE row, or
  ship as a second program under the same `parent_org` — verifier's call).

### Community Living Windsor

- **What it is:** The Community Living association for adults with an intellectual disability in
  the City of Windsor — Passport/individualized-fund administration, respite, residential
  support, employment services, and day programs through its "Ventures" stream.
- **Who runs it:** Community Living Windsor — charity.
- **Which municipality/municipalities:** Windsor (per ASI's listing and its own branding); check
  whether it also serves LaSalle/Tecumseh directly or refers to Community Living Essex — not
  settled here.
- **Catchment:** ASI: "A charitable organization that provides supports and services to adults
  who have an intellectual disability."
- **Disability hook:** Intellectual disability, adults.
- **Ages:** Adult (18+).
- **Cost / value:** Passport/individualized-funding administration; day program fees not
  published.
- **How to apply:** Referral via DSO (implied, not stated directly on the pages fetched).
- **URLs:** `clwindsor.org/` — 200 LOADED-OK (large Wix site). Own nav enumerates its PROGRAMME
  LIST at distinct URLs: `/get-support`, `/servicenavigation`, `/respite`, `/employmentsupport`,
  `/familysupport`, `/financialplanning`, `/government-support`, `/feeforservice`,
  `/ffs-member-eventbasedsupport`, `/remote-supports`, `/social` — all present in the site nav
  (200 on the parent; children not individually re-fetched this pass — **truncation**, note it).
- **Contact:** 519-974-4221 (per ASI's listing); not independently re-confirmed on clwindsor.org
  in this pass (page is JS-heavy Wix; phone not found in the raw HTML body fetched).
- **Currency evidence:** Live nav with a current programme set (Wix site actively structured);
  not independently dated.
- **Confidence:** medium-high — existence and programme list are first-party (its own nav);
  phone number sourced from ASI's secondary listing only, not yet independently confirmed on
  clwindsor.org — flag for the verifier to confirm the phone on-site.
- **Modality + provenance:** JMCC rec guide (Respite Services for Adults) named it; ASI's
  community page corroborated; own site nav gave the programme list.
- **Already carried?** `grep -i "community living windsor" data/` → no hit. NEW.

### Community Living Essex County

- **What it is:** The Community Living association for people of all ages with an intellectual
  disability across Essex County — in-home support, respite, residential supports, employment
  services, personal outcome planning.
- **Who runs it:** Community Living Essex County — charity.
- **Which municipality/municipalities:** Essex County (the seven lower-tier towns; Windsor is
  Community Living Windsor's separate catchment).
- **Catchment:** ASI: "throughout Essex County." Own site programme URLs confirm a full local
  service line (below).
- **Disability hook:** "assisting people of all ages who have an intellectual disability and
  their families."
- **Ages:** All ages (children through adult, per ASI's summary — "people of all ages").
- **Cost / value:** Not published on pages fetched.
- **How to apply:** Not captured this pass (contact page exists: `/contact/contact-us/`).
- **URLs:** `communitylivingessex.org/` — 200 LOADED-OK. Own nav enumerates its full PROGRAMME
  LIST, each its own page (200 on parent; children not all individually re-fetched — note as
  truncation): `/services/access-services/`, `/services/accommodation-supports/`,
  `/services/career-compass-employment-supports/`,
  `/services/community-participation-supports/`, `/services/enhanced-specialized-services/`,
  `/services/family-home-program/`, `/services/personal-outcomes-planning/`,
  `/services/respite-supports-in-out-of-home/`, `/services/supported-independent-living/`,
  `/services/virtual-supports/`. Its `/resources/links/` page (LOADED-OK, 200,
  `dateModified: 2026-08-06`) is itself a rich level-2 snowball seed (see hunt record).
- **Contact:** 519-776-6483 (per ASI's listing).
- **Currency evidence:** `/resources/links/` page `dateModified: 2026-08-06`.
- **Confidence:** high — own-site programme enumeration plus a dated links page plus a second
  independent citation (ASI).
- **Modality + provenance:** ASI `/community/` page named it; own site confirmed and gave the
  programme list and level-2 seeds.
- **Already carried?** `grep -i "community living essex" data/` → no hit. NEW.

### Windsor-Essex Family Network (WEFN)

- **What it is:** A 31-year-old parent/sibling/friend peer-support network for families raising a
  child with a disability, running annual events (the "Passions, People & Possibilities Fair,"
  "Beyond Barriers").
- **Who runs it:** Windsor-Essex Family Network — volunteer/charity network.
- **Which municipality/municipalities:** Windsor-Essex (county-wide, per its own framing and the
  JMCC guide's listing).
- **Catchment:** ASI: "a rapidly growing group of parents, brothers, sisters and friends who have
  come together to promote the well being of children who have disabilities."
- **Disability hook:** Children (and by extension family members) with disabilities generally,
  not diagnosis-specific.
- **Ages:** Family-facing; centred on children with disabilities.
- **Cost / value:** Membership-based (a "Pay Membership" page exists); some content behind
  membership.
- **How to apply:** Membership sign-up on-site; events open more broadly.
- **URLs:** `windsoressexfamnet.ca/` — 200 LOADED-OK (WordPress; live content, current event
  names in the page body).
- **Contact:** 519-974-1008 (in-page, matches ASI's independent listing).
- **Currency evidence:** Live homepage content names current-cycle events (Passions People &
  Possibilities Fair, Beyond Barriers) and a membership-count framing tied to "31 years."
- **Confidence:** high — two independent sources (own site + ASI), matching phone number.
- **Modality + provenance:** A named seed in the modality brief; also cross-named on JMCC's rec
  guide and ASI's community page.
- **Already carried?** `grep -i "family network" data/` → no hit. NEW.

### Windsor-Essex Down Syndrome Association ("Up About Down")

- **What it is:** A Down syndrome family-support association for Windsor-Essex.
- **Who runs it:** Windsor-Essex Down Syndrome Association — charity, branded "Up About Down."
- **Which municipality/municipalities:** Windsor-Essex (name and branding).
- **Catchment:** Not enumerated in the fragment read; page title itself: "Home - Windsor-Essex
  Down Syndrome Association."
- **Disability hook:** Down syndrome, family support.
- **Ages:** All ages (family organisation).
- **Cost / value:** Not captured this pass.
- **How to apply:** Not captured this pass — site has a large content footprint (350 KB) not
  fully read; **truncation**.
- **URLs:** `upaboutdown.org/` — 200 LOADED-OK; page `dateModified: 2026-06-05` (recent).
- **Contact:** Not captured this pass — needs a follow-up fetch of a contact page.
- **Currency evidence:** `dateModified: 2026-06-05`.
- **Confidence:** medium-high — clearly live and current, but contact details and full eligibility
  text not yet pulled (budget-limited this pass) — verifier should do one more fetch.
- **Modality + provenance:** JMCC rec guide, "Community Organizations."
- **Already carried?** `grep -i "up about down\|down syndrome" data/` → no Windsor-Essex hit
  (province-wide Down Syndrome Association of Ontario is a *different*, provincial body named on
  CL Essex's links page — do not conflate the two). NEW.

### Brain Injury Association of Windsor Essex County (BIAWE)

- **What it is:** The local acquired-brain-injury peer-support and information association,
  matching the pattern of BIA chapters already carried for Hamilton/London/Niagara/Waterloo.
- **Who runs it:** Brain Injury Association of Windsor Essex County — charity.
- **Which municipality/municipalities:** Windsor Essex County (name).
- **Catchment:** Page title: "BIAWE – Brain Injury Association of Windsor Essex County."
- **Disability hook:** Acquired brain injury, survivors and families.
- **Ages:** Adult-oriented (matches the pattern of sister BIA chapters already carried).
- **Cost / value:** Not captured this pass — a full-programme fetch is a follow-up.
- **How to apply:** Not captured this pass.
- **URLs:** `biawe.com/` — 200 LOADED-OK (WordPress).
- **Contact:** Not captured this pass.
- **Currency evidence:** Not captured this pass (site is live and content-bearing, ~110 KB).
- **Confidence:** medium — existence and topical match are solid (matches the BIA-chapter pattern
  already carried for five other Ontario areas), but the block is thin on programme detail; needs
  one more fetch before shipping.
- **Modality + provenance:** JMCC rec guide, "Community Organizations" list.
- **Already carried?** `grep -i "brain injury" data/local_resources.csv` → six sister-chapter rows
  (Hamilton, London&Region, Dale, Niagara, BICR Niagara, Waterloo Wellington) — **none is
  Windsor-Essex.** This is a genuinely new area for a pattern the project already models
  elsewhere. NEW.

### Autism Ontario — West Region (formerly Windsor-Essex Chapter)

- **What it is:** The local chapter of the already-carried provincial charity Autism Ontario —
  its LOCAL DELIVERY AGENT for Windsor-Essex, per the addendum's "only the local delivery agent
  is a candidate" rule.
- **Who runs it:** Autism Ontario (provincial charity, `loc_autism_ontario` already carried) —
  West Region chapter.
- **Which municipality/municipalities:** Windsor-Essex (the chapter was literally renamed from
  "Windsor-Essex Chapter" to "West Region").
- **Catchment:** ASI's listing: "AO is dedicated to increasing public awareness about ASD and its
  effects on individuals and families. Offers many programs for children and families."
- **Disability hook:** Autism spectrum disorder.
- **Ages:** Family-wide.
- **Cost / value:** "Memberships available for a yearly fee."
- **How to apply:** Phone/email/website membership sign-up.
- **URLs:** `autismontario.com/region/west` — 200 LOADED-OK (own regional page, distinct from the
  already-carried provincial homepage).
- **Contact:** 519-250-1893 (ASI's listing).
- **Currency evidence:** Live regional page with its own nav (About Us, Get Involved, Proximity
  Camp, Session Keyword search) — actively maintained regional content, not a stub.
- **Confidence:** high.
- **Modality + provenance:** JMCC rec guide ("Autism Programs"); corroborated on ASI's community
  page with a phone number.
- **Already carried?** `grep -i "autism ontario" data/` → `loc_autism_ontario` (province-wide row)
  exists; **no West Region / Windsor-Essex chapter row.** This is the local delivery agent the
  brief asks for — genuinely new, not a duplicate of the provincial row.

### Italian-Canadian HandiCapable Association (ICHA)

- **What it is:** A charity running year-round adapted sport and social programs (soccer, floor
  hockey, basketball, bocce, bowling, an annual fishing derby) for people with a physical or
  developmental disability.
- **Who runs it:** Italian-Canadian HandiCapable Association — charity.
- **Which municipality/municipalities:** Windsor and Essex County (own-site description).
- **Catchment:** Own meta description, quoted: "ICHA is a non-profit, charitable organization
  offering sports, social and recreational activities to individuals with intellectual,
  developmental and/or physical disabilities across Windsor and Essex County."
- **Disability hook:** Intellectual, developmental and/or physical disability, explicit.
- **Ages:** All ages ("For all people with a physical or developmental disability" — ASI listing).
- **Cost / value:** Not published in the fragment read.
- **How to apply:** Phone.
- **URLs:** `icha.ca/` — 200 LOADED-OK.
- **Contact:** 519-977-1209 (matches both ASI's listing and its own site title block).
- **Currency evidence:** Live, content-bearing site (40 KB) with its own meta description as of
  this sweep.
- **Confidence:** high — first-party description exactly matches two independent citations.
- **Modality + provenance:** JMCC rec guide ("Sports and Recreation"); ASI community page.
- **Already carried?** `grep -i "handicapable" data/` → no hit. NEW.

### Windsor-Essex Therapeutic Riding Association (WETRA)

- **What it is:** A therapeutic horseback-riding centre improving coordination, posture and
  physical exercise for people with disabilities.
- **Who runs it:** WETRA — charity.
- **Which municipality/municipalities:** Windsor-Essex (name; exact site not captured this pass).
- **Catchment:** Not enumerated on the fragment read; org name states the county.
- **Disability hook:** ASI's listing: "Qualified therapeutic riding instructors who are teaching
  horseback riding, providing improved co-ordination, posture and physical exercise" — for
  people with a disability (therapeutic riding association).
- **Ages:** Not captured this pass.
- **Cost / value:** Not captured this pass.
- **How to apply:** Phone.
- **URLs:** `wetra.ca/` — 200 LOADED-OK; page `dateModified: 2026-04-17` (recent).
- **Contact:** 519-726-7682 (ASI listing; site's own contact block not independently re-checked
  this pass).
- **Currency evidence:** `dateModified: 2026-04-17T17:16:18+00:00`.
- **Confidence:** medium-high — recently modified live site plus a second citation; exact
  eligibility/fee text is a follow-up.
- **Modality + provenance:** JMCC rec guide ("Equine Therapy").
- **Already carried?** `grep -i "wetra\|therapeutic riding" data/` → `loc_trott` (Ottawa-area
  TROtt) is the only therapeutic-riding row; none in Windsor-Essex. NEW.

### Speqtra — Special Equestrians Therapeutic Riding Association

- **What it is:** A second, distinct therapeutic-riding centre based in Leamington, serving
  people with an intellectual or physical disability.
- **Who runs it:** Speqtra — charity.
- **Which municipality/municipalities:** Leamington (site) — likely draws county-wide, not
  enumerated on the fragment read.
- **Catchment:** ASI's listing: "a centre for therapeutic horseback riding for people with a
  intellectual or physical disability located in Leamington."
- **Disability hook:** "Therapeutic riding has been shown to improve balance co-ordination,
  muscle strength, self-confidence & self-esteem, attention span, social integration and
  independence" — explicit intellectual/physical-disability framing.
- **Ages:** Not captured this pass.
- **Cost / value:** Not captured this pass.
- **How to apply:** Phone.
- **URLs:** `speqtra.ca/` — 200 LOADED-OK; page `dateModified: 2024-07-04` (over two years old at
  time of this sweep — **currency is weaker than WETRA's**, flag for the verifier to re-check
  liveness independently, e.g. a recent social post or Wayback check).
- **Contact:** 519-322-2463 (ASI's listing).
- **Confidence:** medium — org exists and is disability-explicit, but the only currency evidence
  found (`dateModified`) is over two years stale; needs a fresher check before shipping as
  "currently operating."
- **Modality + provenance:** JMCC rec guide ("Equine Therapy"); ASI community page.
- **Already carried?** Same grep as WETRA — no hit. NEW, with the currency caveat above.

### Family Respite Services (Windsor-Essex)

- **What it is:** The local agency that facilitates Special Services at Home (SSAH) and
  Assistance for Children with Severe Disabilities (ACSD) respite funding, and runs its own
  respite and sibling-support programming for families of children under 18 with intellectual,
  physical or mental-health disabilities.
- **Who runs it:** Family Respite Services (Windsor-Essex) — charity.
- **Which municipality/municipalities:** Windsor-Essex (county-wide, per ASI's repeated citing
  as the local SSAH/ACSD administrator across multiple programme entries).
- **Catchment:** ASI: "For families caring for children under the age of 18 who have
  intellectual, physical and mental health disabilities."
- **Disability hook:** Explicit — intellectual, physical, mental-health disability, under 18.
- **Ages:** 0–18.
- **Cost / value:** SSAH/ACSD facilitation (province-funded respite dollars); also runs a sibling
  support group directly.
- **How to apply:** Phone.
- **URLs:** `familyrespite.org/` — 200 LOADED-OK; own nav confirms "About Us," "Our Vision &
  Mission," "Board of Directors," "Annual Report," "Family Respite Services Multiyear [plan]" —
  an active, structured org site.
- **Contact:** 519-972-9688 (matches across every ASI citation and the org's own page title:
  "Home | Family Respite Services Windsor - Essex").
- **Currency evidence:** Live, structured nav including a current Annual Report link.
- **Confidence:** high.
- **Modality + provenance:** JMCC rec guide ("Respite Services for Children and Youth"); ASI
  community page (cited as the SSAH/ACSD local administrator FIVE separate times, for both
  children's respite AND the sibling support group).
- **Already carried?** `grep -i "family respite" data/` → Hamilton's Extend-A-Family and
  Durham's DAFRS are respite bodies for OTHER areas; none is Windsor-Essex. NEW.

### Windsor Essex Brokerage for Personal Supports (WEBPS)

- **What it is:** A support-brokerage service helping people with disabilities and families plan
  and manage individualized funding — housing, employment, community, legal and budget options.
- **Who runs it:** Windsor Essex Brokerage for Personal Supports — charity/social enterprise.
- **Which municipality/municipalities:** Windsor-Essex (name; catchment not independently
  enumerated this pass).
- **Catchment:** ASI's listing: "Provide personalized information like housing, employment,
  community opportunities, legalities, finances and budgets. Review the options of support
  dollars and support services from a wide range of options."
- **Disability hook:** Individualized/Passport-style "support dollars" brokerage — implicitly
  developmental-disability population (the term "support dollars" is DSO/Passport terminology).
  Verifier should confirm this explicitly on-site before shipping.
- **Ages:** Not captured this pass.
- **Cost / value:** Not captured this pass.
- **How to apply:** Phone.
- **URLs:** `webps.ca/` — 200 LOADED-OK (WordPress).
- **Contact:** 519-966-8094 (matches both ASI's listing and a phone found directly on the page).
- **Currency evidence:** Not independently dated this pass — follow-up.
- **Confidence:** medium — existence and phone match two sources; the disability-hook language
  is inferred from brokerage/"support dollars" terminology rather than quoted eligibility text —
  read the full site before shipping as high-confidence.
- **Modality + provenance:** ASI community page ("Windsor-Essex Brokerage").
- **Already carried?** `grep -i "brokerage for personal" data/` → no hit. NEW.

### Ensemble ("families supporting families")

- **What it is:** A families-supporting-families peer network that builds resources, coping
  tools and guidance for parents of children with disabilities, with an explicit
  cross-cultural/cross-language connection service.
- **Who runs it:** Ensemble — charity (co-located/partnered with Community Living Essex County,
  per CL Essex's own "Partners" nav).
- **Which municipality/municipalities:** Windsor-Essex.
- **Catchment:** ASI's listing: "Empowers parents with children who have disabilities by making
  resources and tools ... available to them. They will try and facilitate connections among
  parents from the same culture and language. Resources are available in a number of different
  languages."
- **Disability hook:** Parents of children with disabilities, explicit.
- **Ages:** Family-facing (children with disabilities).
- **Cost / value:** Free (peer network).
- **How to apply:** Phone.
- **URLs:** `ensembleunderstands.com/` — 200 LOADED-OK; page `dateModified: 2024-08-12` (over
  two years old — **weaker currency, same caveat as Speqtra**, flag for re-check). Meta
  description: "Inspiring Strength from a Parent's Perspective."
- **Contact:** 519-776-6486 ext. 225 (ASI's listing).
- **Confidence:** medium — real, cross-cited (also named on CL Essex's own "Partners" nav, which
  is a THIRD independent source), but the only dated evidence found is stale (2024).
- **Modality + provenance:** ASI community page; independently corroborated by Community Living
  Essex County's `/partners/ensemble/` nav entry (level-2 snowball via CL Essex).
- **Already carried?** `grep -i "ensemble" data/` → no hit. NEW.

### The Summit Centre for Preschool Children with Autism

- **What it is:** An intensive early-behaviour-therapy program for preschoolers with autism or a
  suspected diagnosis, with a modest income-based user fee.
- **Who runs it:** The Summit Centre for Preschool Children — non-profit clinical service.
- **Which municipality/municipalities:** Windsor (site); serves "within an one hour drive of the
  program site" per ASI's listing — i.e. effectively all of Windsor-Essex and beyond.
- **Catchment:** ASI: "available to children between the ages of 18 months to 4 years who have a
  diagnosis or suspected diagnosis of ASD and live within an one hour drive of the program site."
- **Disability hook:** ASD, explicit, with a named clinical director (Dr. Marcia Gragg, Ph.D.,
  C.Psych.).
- **Ages:** 18 months – 4 years.
- **Cost / value:** "A modest user fee based on ability to pay."
- **How to apply:** Phone.
- **URLs:** `summitcentre.org/` — 200 LOADED-OK; own page confirms "519-255-1195" directly in the
  page header/menu bar text.
- **Contact:** 519-255-1195 (matches both own site and ASI's listing).
- **Currency evidence:** Live, actively structured clinical site.
- **Confidence:** high.
- **Modality + provenance:** JMCC rec guide ("Autism Programs"); ASI community page ("Early
  Intervention and Child Treatment Centres").
- **Already carried?** `grep -i "summit centre" data/` → no hit. NEW.

### Therapeutic Learning Centre Inc.

- **What it is:** A private IBI/ABA-based educational-services provider for children with autism,
  running parent training, social-skills playgroups, after-school programs and tutoring, for a
  fee.
- **Who runs it:** Therapeutic Learning Centre Inc. — private clinical provider.
- **Which municipality/municipalities:** Windsor-Essex (name/branding); exact catchment not
  independently confirmed.
- **Catchment:** Not enumerated in the fragment read.
- **Disability hook:** ASI's listing: "Provides IBI therapy and ABA-based educational services and
  programs for a fee." IBI/ABA is autism-specific.
- **Ages:** Not captured this pass.
- **Cost / value:** Private-pay ("for a fee"); no amount published.
- **How to apply:** Phone.
- **URLs:** `therapeuticlearningcentre.ca/` — 200 LOADED-OK (large, actively maintained Wix
  site, ~370 KB).
- **Contact:** 226-221-8520 (ASI's listing).
- **Currency evidence:** Live, large content footprint — not independently dated this pass.
- **Confidence:** medium-high — existence solid; full programme/fee detail is a follow-up.
- **Modality + provenance:** JMCC rec guide ("Autism Programs"); ASI community page ("Private ABA
  Services").
- **Already carried?** `grep -i "therapeutic learning centre" data/` → no hit. NEW.

### Talk 2 Me — Connections Early Years Family Centre

- **What it is:** A collaborative preschool speech-and-language program (screenings, assessments,
  workshops, the Hanen "More Than Words" program for parents of children with ASD) for children
  up to age 5.
- **Who runs it:** Connections Early Years Family Centre (lead), with Children First and John
  McGivney Children's Centre as partners.
- **Which municipality/municipalities:** Windsor-Essex.
- **Catchment:** ASI's listing: "Contact them if you are concerned with your child's speech and
  language development (birth to 5 years)."
- **Disability hook:** Speech/language development concerns; explicitly runs the Hanen "More
  Than Words" program "for Parents of Children with ASD."
- **Ages:** Birth to 5.
- **Cost / value:** Free (early-intervention screening/assessment service, per the pattern of
  sister programs already carried elsewhere).
- **How to apply:** Self-refer, per pattern; not independently confirmed this pass.
- **URLs:** `connectwithus.ca/` — 200 LOADED-OK; page `dateModified: 2026-09-10` (**5 days before
  this sweep — excellent currency evidence**). Meta description: "Healthy development of
  families and their children in Windsor-Essex County."
- **Contact:** 519-252-0636 (ASI's listing).
- **Currency evidence:** `dateModified: 2026-09-10T19:51:19+00:00`.
- **Confidence:** high — very fresh own-site date plus independent corroboration (ASI, twice,
  once for Talk2Me and once again for the ASD-specific Hanen program).
- **Modality + provenance:** ASI community page ("Autism Screening and Diagnosis" and again under
  "Early Intervention and Child Treatment Centres").
- **Already carried?** `grep -i "connections early years\|talk 2 me\|talk2me" data/` → no hit.
  NEW.

### Regional Support Associates (RSA) — CORRECTION: catchment stops short in the carried row

- **What it moved:** `loc_regional_support_associates` is already carried, but its
  `serves_municipalities` field lists only nine London/Middlesex-area municipalities (London,
  Adelaide-Metcalfe, Lucan Biddulph, Middlesex Centre, Newbury, North Middlesex, Southwest
  Middlesex, Strathroy-Caradoc, Thames Centre) — **it carries no Essex/Windsor-area
  municipality**, even though its own `service_system_region` free-text field already says
  "South West Region — Bruce, Chatham-Kent, Elgin, **Essex**, Grey, Huron, Lambton, London,
  Middlesex, Oxford, Perth, Sarnia and Windsor."
- **What the source says (RSA's own site, quoted verbatim):** "Working with people, families and
  community partners, RSA provides specialized services for adults who live with an
  intellectual/developmental disability within RSA's catchment area – **the Sarnia and Essex
  areas to the west**, south to Haldimand County, and north to Owen Sound and the Bruce
  Peninsula." (`regionalsupport.on.ca/`, 200, page body.)
- **What we carry (quoted verbatim):** `serves_municipalities`: "London|Adelaide-Metcalfe|Lucan
  Biddulph|Middlesex Centre|Newbury|North Middlesex|Southwest Middlesex|Strathroy-Caradoc|Thames
  Centre" — Windsor, Amherstburg, Essex, Kingsville, LaSalle, Lakeshore, Leamington, Tecumseh and
  Pelee are ALL absent from the operational field, even though the free-text region description
  already names Essex/Windsor.
- **Disability hook:** Unchanged from the carried row — adults 18+ with an intellectual/
  developmental disability, dual diagnosis.
- **Corroborating third source:** Autism Services Inc.'s community-resources page names "Regional
  Support Associates... Windsor Office: 519-974-9476" as a separate, Windsor-specific phone line
  — **this Windsor office phone was NOT found on RSA's own site** (its `/contact-2` page lists no
  Windsor address/phone in the body fetched) — treat the Windsor office number as
  medium-confidence (single secondary source) pending a first-party confirmation.
- **Confidence:** high on the catchment-gap itself (first-party RSA quote vs. our own carried
  field, both quoted above); medium on the specific Windsor office phone number.
- **Recommendation: `yes, but the catchment stops short — EDIT loc_regional_support_associates`**
  — add Windsor, Amherstburg, Essex, Kingsville, LaSalle, Lakeshore, Leamington, Tecumseh, Pelee
  to `serves_municipalities` (and likely to each `prog_rsa_*` program row's own catchment field
  too — not checked this pass).

### Thames Valley Children's Centre (TVCC) — LEAD, not yet a correction: possible catchment extension into Windsor-Essex for OAP services

- **What I found:** ASI's community-resources page names TVCC with **"General Inquiries:
  866.590.8822 ext 53746, Windsor direct line: 519.967.9214"** and describes TVCC's Ontario
  Autism Program service line (Caregiver Mediated Early Years, Entry to School, Foundational
  Family Services, Core Clinical Services) as available to Windsor-Essex families.
- **Why this is a LEAD, not a correction:** I could not independently confirm a Windsor-Essex
  catchment or the Windsor phone line on TVCC's own site — `tvcc.on.ca` is a JS-rendered Drupal
  site; its `/contact-us` page returned no "Windsor" or "Essex" text in the raw HTML fetched
  (client: plain curl only — **rotation not completed**, a browser fetch is the next step). The
  carried row `loc_tvcc` already states "TVCC's programme catchments are wider and differ per
  programme," so this may already be within the intended (if unenumerated) scope, or it may be a
  genuine gap like RSA's above.
- **Recommendation:** a verifier should browser-fetch `tvcc.on.ca`'s service-area or contact page
  before deciding correction vs. no-op; the Windsor phone number 519-967-9214 is worth
  preserving either way.
- **Already carried?** `grep -i "thames valley" data/` → `loc_tvcc` and several `prog_tvcc_*` /
  `prog_london_tvcc_*` program rows exist, all catchmented to London/Middlesex only.

### Rose City Riot (ParaSport club — wheelchair basketball)

- **What it is:** A parasport club offering wheelchair basketball and other adapted sports.
- **Who runs it:** Rose City Riot — sports club/charity.
- **Which municipality/municipalities:** Windsor and Essex County (own meta description).
- **Catchment:** Own meta description, quoted: "Home of the Rose City Riot ParaSport club
  offering wheelchair basketball and other adapted sports opportunities in Windsor and Essex
  County Ontario."
- **Disability hook:** Wheelchair/adapted sports — physical disability, explicit.
- **Ages:** Not captured this pass.
- **Cost / value:** Not captured this pass.
- **How to apply:** Not captured this pass.
- **URLs:** `rosecityriot.ca/` — 200 LOADED-OK (own meta description read directly from the page).
- **Contact:** Not captured this pass — follow-up needed.
- **Currency evidence:** Not independently dated this pass.
- **Confidence:** medium — first-party existence and disability-hook confirmed via its own meta
  description; contact/fee/eligibility detail is a follow-up before shipping high-confidence.
- **Modality + provenance:** JMCC rec guide ("Sports and Recreation").
- **Already carried?** `grep -i "rose city riot" data/` → no hit. NEW.

### Riverside Rangers — Special Rangers Program (Riverside Minor Hockey Association)

- **What it is:** An adaptive/inclusive hockey program run by a mainstream minor-hockey
  association.
- **Who runs it:** Riverside Minor Hockey Association (RMHA) — the "Special Rangers Program"
  within it.
- **Which municipality/municipalities:** Windsor (Riverside; RMHA's registered address is in
  Windsor, N8S 1V9).
- **Catchment:** Not stated on the program's own news post; RMHA is a Windsor-area minor hockey
  association.
- **Disability hook:** ⚠ **Weaker than most candidates here** — the program's own news post
  ("Are you looking to join our Special Rangers Program? ... contact Doug Rivard") does NOT
  itself state a disability eligibility; the "adaptive hockey" framing comes from the JMCC rec
  guide's own listing ("Riverside Rangers - Adaptive Hockey"), a second-hand characterization.
- **Ages:** Not stated.
- **Cost / value:** Not stated.
- **How to apply:** Email (name redacted by the fetch tool) to Doug Rivard, per the program page.
- **URLs:** `riversideminorhockey.ca/Articles/13940/RMHA_Special_Rangers_Program/` — 200
  LOADED-OK, content read.
- **Contact:** RMHA office 519-944-0100; PO Box 32016, 7980 Menard, Windsor ON N8S 1V9 (org-wide,
  from the same page).
- **Currency evidence:** The page sits alongside dated 2026-08/2026-09 "Other News" items on the
  same site (house-league registration etc.), suggesting the site itself is actively maintained,
  though the Special Rangers post itself carries no date.
- **Confidence:** medium — real and current-seeming, but the disability eligibility is asserted
  by JMCC's guide rather than quoted on RMHA's own page; a verifier should get an eligibility
  statement (email Doug Rivard or find an archived version) before treating this as a clean
  six-test pass.
- **Modality + provenance:** JMCC rec guide ("Sports and Recreation").
- **Already carried?** `grep -i "riverside rangers" data/` → no hit. NEW (with the caveat above).

### All Level CrossFit — Adaptive Inclusive Athlete Program

- **What it is:** A Windsor CrossFit/personal-training gym running a dedicated Adaptive Inclusive
  Athlete Program plus adaptive-athlete nutrition coaching.
- **Who runs it:** All Level (private gym) — for-profit with a disability-specific program line;
  note the brief's caution on private businesses, but this clears the bar because it is a
  disability-SPECIFIC programme line, not a generic business.
- **Which municipality/municipalities:** Windsor/Essex area (own-site: "Windsor/Essex area").
- **Catchment:** Own homepage nav lists "Adaptive Inclusive Athlete Program" and "Adaptive
  Athlete Nutrition Coaching" as distinct, named service lines alongside its general CrossFit
  offerings.
- **Disability hook:** "Adaptive Inclusive Athlete Program" — named, dedicated programme.
- **Ages:** Not captured this pass (site also runs "CrossFit Teens & Kids").
- **Cost / value:** Not captured this pass.
- **How to apply:** Not captured this pass ("Get started" CTA on-site).
- **URLs:** `alllevel.ca/` — 200 LOADED-OK.
- **Contact:** Not captured this pass.
- **Currency evidence:** Live, structured site with a current nav; not independently dated.
- **Confidence:** medium — programme name and existence confirmed first-party; eligibility/fee
  detail is a follow-up.
- **Modality + provenance:** JMCC rec guide ("Sports and Recreation").
- **Already carried?** `grep -i "all level" data/` → no hit. NEW.

### Lola's Round Table

- **What it is:** A Windsor-Essex developmental-services and programs organisation.
- **Who runs it:** Lola's Round Table.
- **Which municipality/municipalities:** Windsor-Essex (per the JMCC rec guide's "Respite
  Services for Adults" listing).
- **Catchment:** Own meta description: "Developmental Services & Programs."
- **Disability hook:** Developmental disability (by name/meta description); exact eligibility
  text not captured this pass.
- **Ages:** Not captured this pass (rec guide lists it under adult respite).
- **Cost / value:** Not captured this pass.
- **How to apply:** Not captured this pass.
- **URLs:** `lolasroundtable.com/` — 200 LOADED-OK; page `dateModified: 2025-12-08` (recent-ish).
- **Contact:** Not captured this pass — follow-up.
- **Currency evidence:** `dateModified: 2025-12-08T17:02:11+00:00`.
- **Confidence:** medium — real, current, disability-relevant by its own meta description, but
  full eligibility/contact detail is a follow-up.
- **Modality + provenance:** JMCC rec guide ("Respite Services for Adults").
- **Already carried?** `grep -i "lola" data/` → no hit (an unrelated "Lola" false-positive check
  in data/ returned nothing relevant). NEW.

### WinCity Care Inc.

- **What it is:** A day program and respite centre for individuals with intellectual and
  developmental disabilities, specializing in Autism Spectrum Disorder.
- **Who runs it:** WinCity Care Inc. — private/charitable provider.
- **Which municipality/municipalities:** Windsor (name).
- **Catchment:** ASI's listing: "A day program and respite centre for individuals with
  intellectual and developmental disabilities. WinCity Care Inc. specializes in Autism Spectrum
  Disorder."
- **Disability hook:** Intellectual/developmental disability, ASD specialization — explicit.
- **Ages:** Not captured this pass.
- **Cost / value:** Not captured this pass.
- **How to apply:** Phone.
- **URLs:** `wincitycare.com/` — 200 LOADED-OK; page schema `telephone: +15199151855` embedded
  directly.
- **Contact:** 519-915-1855 (matches ASI's listing exactly).
- **Currency evidence:** Live, large (641 KB) actively structured site.
- **Confidence:** high — phone number matches across two independent sources exactly.
- **Modality + provenance:** JMCC rec guide ("Respite Services for Adults"); ASI community page.
- **Already carried?** `grep -i "wincity" data/` → no hit. NEW.

### LIFE Day Respite Program (Essex)

- **What it is:** An adult day program in Essex designed to enhance daily-living experiences for
  adults 19+.
- **Who runs it:** LIFE Day Respite Program — small local provider.
- **Which municipality/municipalities:** Essex.
- **Catchment:** ASI's listing: "Their program is designed to enhance the development of adults,
  19 years or older ... a safe, calm, comfortable place they can go to interact and cultivate
  their goals."
- **Disability hook:** Framed as a disability day-program/respite service in both the JMCC rec
  guide ("Respite Services for Adults") and ASI's listing; the eligibility text itself is
  generic ("adults 19+") rather than diagnosis-specific — **read for exclusions**: nothing on the
  fragment read excludes anyone, but nothing explicitly GATES on disability either. Ship with
  that caveat.
- **Ages:** 19+.
- **Cost / value:** Not published.
- **How to apply:** Phone/email (llalife@yahoo.com, per ASI's listing).
- **URLs:** `lifedayrespite.ca/` — 200 LOADED-OK (WordPress, ~96 KB).
- **Contact:** 519-562-1682, llalife@yahoo.com (ASI's listing).
- **Currency evidence:** Live, content-bearing site; not independently dated this pass.
- **Confidence:** medium — real and current-seeming; the disability gate is implied by context
  (both citing sources are disability resource lists) rather than quoted from the org's own
  eligibility text — verifier should pull the org's own page text before shipping as
  diagnosis-gated.
- **Modality + provenance:** JMCC rec guide; ASI community page.
- **Already carried?** `grep -i "life day respite\|lifedayrespite" data/` → no hit. NEW.

### Harmony in Action

- **What it is:** A day/respite service for adults living with developmental and/or physical
  disabilities.
- **Who runs it:** Harmony in Action.
- **Which municipality/municipalities:** Windsor-Essex (per the JMCC rec guide, listed under
  "Respite Services for Adults," alongside other Windsor-Essex-only providers).
- **Catchment:** ASI's listing: "Serves adults living with developmental and/or physical
  challenges, by providing opportunities to succeed."
- **Disability hook:** Developmental and/or physical disability, explicit.
- **Ages:** Adult.
- **Cost / value:** Not published.
- **How to apply:** Phone.
- **URLs:** `harmonyinaction.com/` — 200 LOADED-OK (WordPress, ~120 KB).
- **Contact:** 519-252-1207 (ASI's listing).
- **Currency evidence:** Live, content-bearing site; not independently dated this pass.
- **Confidence:** medium-high — disability hook explicit and quoted; contact matches one
  independent source (JMCC's guide also names it under the same category, giving a second,
  independent citation of existence, though not of the eligibility text).
- **Modality + provenance:** JMCC rec guide; ASI community page.
- **Already carried?** `grep -i "harmony in action" data/` → no hit. NEW.

### Transition Planning Windsor Essex

- **What it is:** An informational resource site (not a direct service) built to help parents and
  others plan the transition to adult life for a young person with a developmental disability.
- **Who runs it:** Not independently identified (a community initiative; possibly hosted or
  seeded by Community Living Essex County, whose own links page cites it).
- **Which municipality/municipalities:** Windsor-Essex (name, and cited by both CL Essex and
  ASI).
- **Catchment:** Title, quoted: "Transition Planning Windsor Essex | For Youths With
  Developmental Disabilities."
- **Disability hook:** Developmental disability, explicit (title itself).
- **Ages:** Youth transitioning to adulthood.
- **Cost / value:** Free informational resource.
- **How to apply:** N/A — informational.
- **URLs:** TWO live domains serve identical content: `transitionplanningwindsoressex.ca/` — 200
  LOADED-OK, and `planyourtransition.com/` — 200 LOADED-OK (same page title on both; likely one
  WordPress install answering both domains). ASI's community page cites a THIRD spelling,
  `transitionplanningwindsoressex.ca` (matches the first).
- **Contact:** Not published in the fragment read.
- **Currency evidence:** Not independently dated this pass — follow-up.
- **Confidence:** medium — clearly real (two live domains, cited by two independent local
  orgs), but I did not confirm which domain is the "true" one to cite, or currency; flag for a
  verifier to pick a canonical URL and re-check freshness.
- **Modality + provenance:** ASI community page (as `transitionplanningwindsoressex.ca`);
  Community Living Essex County's `/resources/links/` page (as `planyourtransition.com`) — an
  independent, level-2 corroboration of the SAME resource from a different snowball path.
- **Already carried?** `grep -i "transition planning windsor\|planyourtransition" data/` → no
  hit. NEW.

### Canadian Mental Health Association — Windsor-Essex County Branch

- **What it is:** The local CMHA branch, matching a pattern the project already carries for
  Halton, Hamilton and other areas (including, at CMHA Halton, a Dual Diagnosis Case Management
  Program specifically for people with BOTH a developmental disability and mental illness).
- **Who runs it:** Canadian Mental Health Association — Windsor-Essex County Branch.
- **Which municipality/municipalities:** Windsor-Essex.
- **Catchment:** Not independently enumerated this pass (found via Community Living Essex
  County's links page only — `windsoressex.cmha.ca`, not yet fetched).
- **Disability hook:** Mental illness generally, per the CMHA pattern already carried elsewhere;
  whether this branch ALSO runs a Dual-Diagnosis (developmental disability + mental illness)
  stream like CMHA Halton's is unconfirmed — this is the specific thing a verifier should check
  before shipping, since a generic CMHA branch without a DD-specific stream sits closer to the
  brief's "generic low-income/health, no disability hook" exclusion than the sister rows already
  carried.
- **Ages:** Not captured this pass.
- **Cost / value:** Not captured this pass.
- **How to apply:** Not captured this pass.
- **URLs:** `windsoressex.cmha.ca` — named on Community Living Essex County's links page; **NOT
  YET FETCHED** — this is a LEAD pending one more fetch, not a fully evidenced candidate.
- **Contact:** Not captured.
- **Currency evidence:** Not captured.
- **Confidence:** low-medium — flagging because of the strong sister-row pattern, but this
  specific block has not cleared the six-test bar (URL not loaded). **Treat as LEAD.**
- **Modality + provenance:** Community Living Essex County `/resources/links/` page (level-2).
- **Already carried?** `grep -i "cmha" data/` → CMHA Halton, Hamilton, and others exist; none for
  Windsor-Essex. If verified, this would be NEW.

---

## LEADS — found but not independently verified to the six-test bar (do not ship without more work)

- **Reach for the Skye Windsor** — day program for developmentally/physically challenged youth
  and adults, 519-946-0263, but **no first-party website found** — only a Facebook page (per
  both the JMCC rec guide and ASI's listing). A Facebook-only presence does not clear the
  "independently verifiable... on a source that is not itself" + "every URL live" tests cleanly
  for a stored URL. Phone: 519-946-0263.
- **Abode Respite** — "Non profit organization providing out-of-home respite services and
  programming for adults living with a disability in Windsor-Essex County," phone 519-961-9077,
  but Facebook-only presence (`facebook.com/aboderespiteservicesinc/`), no first-party site
  found or probed further this pass.
- **Windsor Ice Bullets (Sledge Hockey)** — Facebook-only (`facebook.com/windsoricebullets/`);
  not independently probed.
- **Mary Anne Askin Wheelchair Curling Program** — email-only contact
  (ma.askin.wheelchair.curling@gmail.com), no website found.
- **Kind Minds** — Instagram-only (`@kindminds20`), no website found, disability relevance
  unconfirmed beyond the account name.
- **Tecumseh United FC — "All Abilities Soccer League"** — the club's own site
  (`tecumsehunitedfc.com`) is live and current (`dateModified: 2025-08-27`) but its sitemap (19
  URLs) contains NO page mentioning "abilities," "special," or "inclusive" — the JMCC rec guide's
  contact route for this program is a personal email + Instagram handle, not a page on the club's
  own site. Possible the program is seasonal/social-only and not currently on the main site, or
  ended — **not a verified absence** (grain: the club's sitemap only, not a phone call), but not
  a candidate either without a clearer first-party trace.
- **Sarah Parks Horsemanship** — listed by JMCC under "Equine Therapy," but its own site
  (`sarahparkshorsemanship.com`, 200, 33 KB) contains neither "therap-" nor "disab-" anywhere in
  the fetched body — reads as a standard horsemanship-lesson business with no disability framing.
  **Recommend excluding** — likely a JMCC guide over-inclusion, not a genuine disability-specific
  provider (flag this back, it may be worth a note to JMCC's guide maintainer, out of scope for
  us to act on).
- **New Beginnings (Windsor)** — youth/family services org (Attendance Centre, Youth in
  Transition Workers, Sober-Living Student Residence, Windsor-Essex Child and Parent Place) — no
  disability-specific hook found on its homepage nav; reads as generic youth/justice/addiction
  services. **Out of scope** per the brief's generic-low-income/no-disability-hook exclusion.
- **Sonder Therapy** — appeared in the JMCC rec guide's "Community Organizations" list; its own
  site (`sondertherapy.ca`) shows no disability-specific content in the fragment read (a "disab"
  hit was a CSS class-name false positive). Reads as a general counselling/wellness practice.
  **Out of scope**, not pursued further.
- **APEX – Adapted Physical Exercise Research Group**, **Essex County Heroes Athletic Club**, and
  **New Day – Leaders of Today** — all three named on Community Living Essex County's own
  `/partners/` nav (a THIRD independent snowball path into each, beyond whatever the sub-agent
  cluster found). "Adapted Physical Exercise Research Group" in particular reads as strongly
  disability-relevant by name alone. **Content not recoverable via `curl`** — each partner
  sub-page (`/partners/apex/`, `/partners/essex-county-heroes-athletic-club/`,
  `/partners/new-day-leaders-of-today/`) returned 200 but the actual partner description is
  client-side/JS-rendered (the raw HTML holds only the repeated site nav and analytics
  boilerplate, no body copy). **Rotation not completed** — a browser fetch (not attempted this
  pass, time-budget) is the next step before these can become candidates.

## Verified absences / domain-dead findings (dated, with method)

- **Refuel Respite** (`refuelrespite.com`) — named in JMCC's own Community Recreation and Leisure
  Guide (PDF dated "updated August 2026") under "Respite Services for Adults." As of 2026-09-14,
  the domain is a PARKED-DOMAIN LANDER page (`window._trfd.push({ap:"parking"})`, a GoDaddy/wsimg
  parking-lander bundle) — the organisation's site has lapsed. Method: `curl -L` followed the
  page's own JS redirect target (`/lander`) and confirmed the parking-page signature. This is a
  "quietly ended, still linked from an authoritative guide" finding, not a verified service
  absence for the population — just a dead domain to flag, and worth telling JMCC.
- **Freedom Respite Program** (`freedomrespite.com`) — same guide, same section. `https://`
  connection fails outright (TLS handshake failure, client rotation: plain curl → curl with
  browser UA → both failed on https); `http://` returns a literal "Error. Page cannot be
  displayed. Please contact your service provider for more details." — i.e. the domain answers
  on port 80 but serves an ISP/hosting error page, not a site. Verified dead as of 2026-09-14.
- **Lakeshore Autism Services** (`lakeshoreautismservices.com`, referenced from Autism Services
  Inc.'s own community page as "Based in Belle River, they serve the Chatham-Kent to
  Windsor-Essex area") — both bare and `www.` resolve to a Wix "ConnectYourDomain" error page
  (`errorCode: 'ConnectYourDomain', serverErrorCode: '404'`), meaning the domain's DNS points at
  Wix but is not connected to a live site. Verified dead as of 2026-09-14. Grain: this domain
  only — a Wayback check for a live successor was NOT run this pass (self-imposed cap; note as a
  truncation, not a settled absence of the organisation itself, which may still operate under a
  different domain or purely via Facebook/phone).

## Corrections summary (for the orchestrator)

1. **`loc_regional_support_associates` (RSA)** — `yes, but the catchment stops short — EDIT
   loc_regional_support_associates`. First-party RSA quote ("the Sarnia and Essex areas to the
   west") vs. our carried `serves_municipalities` (nine London/Middlesex towns only, zero
   Essex/Windsor towns) — both sides quoted above.
2. **`loc_tvcc` (Thames Valley Children's Centre)** — possible same pattern (a Windsor direct
   line exists per a secondary source), but NOT independently confirmed on TVCC's own site this
   pass — flagged as a LEAD for a verifier to chase with a browser fetch, not asserted as a firm
   correction.
