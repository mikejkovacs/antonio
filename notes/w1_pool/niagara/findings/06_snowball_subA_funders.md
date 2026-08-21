# 06 SNOWBALL — SUB-AGENT A (funder grantee lists + SEAC member rosters) — Niagara, Ontario

**STATUS: IN PROGRESS** (written early per the brief; re-saved as work proceeds)
Model: **claude-opus-5**. **No sub-agents spawned** (forbidden by my task).
Two legs: (1) funder grantee/recipient lists → one level deeper onto the recipient's own site;
(2) school-board SEAC **member-association** rosters.

---

# CANDIDATES (six-test bar met or near-met)

### Autism Ontario — South Region (Niagara) local programs: Play Pals · F.A.S.T. Club · STARS · Niagara Region Summer Camp
- **What it is:** The Niagara arm of Autism Ontario runs four named local, in-person programs out of Niagara — a 5–7 play group, an 8–12 social/rec club, a 13+ social/rec program, and a Niagara-specific summer camp.
- **Who runs it:** Autism Ontario, **South Region (Niagara, Brant, Haldimand, Norfolk)** — provincial charity delivered locally. Charitable # **119248789RR0001** (printed in the site footer).
- **Which municipality/municipalities:** Niagara region-wide; the funder record adds that the chapter **expanded programs into Welland "to decrease transportation barriers"** (NCF 2020 grant, $7,500).
- **Catchment (source's words):** the region page is titled **"South Region (Niagara, Brant, Haldimand, Norfolk)"**; the camp page is **"Niagara Region Summer Camp."**
- **Disability hook (quoted):** "The FAST Club is an **inclusive social and recreational program for children ages 8-12**. It is open to individuals of all abilities, **with one-to-one support available as needed**." / STARS: "…for teens and adults **aged 13 and up**… open to individuals of all abilities, with one-to-one support available as needed." / Play Pals: "…for children ages 5-7… **circle time, fine and gross motor activities, sensory play**…"
- ⚠ **EXCLUSION READ (important, and the kind of clause the brief warns about):** "*** **These programs are not transfer of care and caregivers are required to remain on-site for the duration of the program.**" — i.e. **this is NOT respite.** A caregiver told "there's a program for your kid" and expecting a break will be wrong. Carry that line.
- **Ages:** Play Pals **5–7** · FAST Club **8–12** · STARS **13 and up** (no upper bound published).
- **Cost / value:** not published on the program page — held behind the CampBrain registration portal (**JS-only**, see URLs).
- **How to apply:** register at **https://aoniagara.campbrainregistration.com** ; questions to **south@autismontario.com**.
- **URLs:**
  - `https://www.autismontario.com/south-region-niagara-brant-haldimand-norfolk/children-and-youth-programs` — **LOADED-OK** (program prose above read verbatim)
  - `https://www.autismontario.com/south-region-niagara-brant-haldimand-norfolk/niagara-region-summer-camp` — **LOADED-OK**
  - `https://www.autismontario.com/region/south` — **LOADED-OK** (67,286 bytes; parent region page, links both children pages)
  - `https://www.autismontario.com/niagara` — **200 but 302s to `/region/south`** — there is no standalone Niagara chapter URL in English
  - `https://www.autismontario.com/fr/chapitre/region-de-niagara` — French equivalent, linked from the region page (not loaded)
  - `https://autismontario.com/chapter/niagara` — **404** (do not store this shape)
  - `https://aoniagara.campbrainregistration.com` — **200 but JS-only** ("We're sorry but … doesn't work properly without JavaScript enabled"). Fees/sessions sit behind it.
- **Contact:** `south@autismontario.com` — from the Children and Youth Programs page itself.
- **Currency evidence:** ⚠ **MIXED, and this is the honest read.** The camp page says *"Registration is now closed for the 2025 summer season… We look forward to welcoming campers back in the summer of 2026"* — written for 2025 and **not updated for the 2026 season that has just ended** (today 2026-08-21). The CampBrain portal is live. Funder-side corroboration is dated: NCF grants to "Autism Society Ontario – Niagara Region Chapter" in **2020 ($7,500) and 2021 ($8,000 + $15,000)**. **Treat the camp as needing a phone confirm; the year-round Play Pals/FAST/STARS prose carries no stale year.**
- **Confidence:** **medium-high** on the three year-round programs (first-party prose, named ages, named registration route, live portal); **medium** on the summer camp (stale season text).
- **Modality + provenance:** funder leg — Niagara Community Foundation's own **`/site/grantees`** table names "Autism Society Ontario - Niagara Region Chapter" three times with disability-explicit descriptions; I then went one level deeper onto autismontario.com and found the Niagara-specific program pages off `/region/south`.
- **Already carried?** `grep -i "autism ontario" data/` → **6 hits, but the only org row is `loc_autism_ontario`, a PROVINCE-WIDE row** ("Autism Ontario is a province-wide charity for autistic people and their families — information, navigation help with the Ontario Autism Program, family support, events, and some fu…"). **No Niagara local-delivery row, and none of these four named programs.** `grep -il` across `findings/*.md` → **0 — no other Niagara modality reported Autism Ontario at all.** **NEW.**

### ATTCH Niagara — Attachment and Trauma Treatment Centre for Healing
- **What it is:** A non-profit specialist trauma/attachment mental-health clinic in St. Catharines serving the whole Niagara Region, free at point of use, run on a teaching-clinic model.
- **Who runs it:** Attachment and Trauma Treatment Centre for Healing (ATTCH Niagara) — charity/non-profit.
- **Which municipality/municipalities:** based **St. Catharines**; NCF's 2023 grant record says the money was to **"expand trauma specific therapy and programs to Beamsville and Niagara Falls"** — i.e. **Lincoln (Beamsville) and Niagara Falls** are named delivery points. Its own Community Collaboration Sites page names **Niagara Falls Community Health Centre**, **Quest CHC**, **Southridge Shelter**, **The Bridge (Niagara Falls)** as host sites.
- **Catchment (source's words):** "…**available to the Niagara Region, regardless of ability to pay**."
- **Disability hook (quoted):** "a non-profit clinic providing **specialized therapy for individuals, families, and children affected by trauma, neglect, or loss**"; the funder's record adds "for **people with complex mental health concerns who are otherwise unable to access such assistance**" (NCF 2023, $40,000) and "**vulnerable people with complex, mental health needs**" (NCF 2024, $50,000).
- **Ages:** "**Children & Youth**" and "**Adults & Families**" — both streams named on the home page. No upper bound published. **In the 0–65 band.**
- **Cost / value:** **free / no ability-to-pay barrier** — "regardless of ability to pay." Note the operating constraint they publish themselves: "**we maintain a waitlist of nearly 100 individuals**"; "ATTCH Niagara **does not receive government funding for our trauma therapy services**. We operate with only **one regularly funded full-time therapist position**, yet we are able to **serve over 300 clients annually**."
- **How to apply:** "For general inquiries and **referrals**, please email **reception@attchniagara.com**" or phone. Waitlist supports ("Internal Toolkit") are given while waiting.
- **URLs:**
  - `https://attchniagara.com/` — **LOADED-OK** (28,353 b)
  - `https://attchniagara.com/contact/` — **LOADED-OK via `r.jina.ai`**
  - `https://attchniagara.com/waitlist-services/` — **LOADED-OK via `r.jina.ai`** (the waitlist + funding prose above)
  - `https://attchniagara.com/about/funding-partners/` — **LOADED-OK via `r.jina.ai`**
  - `https://attchniagara.com/resources/niagara-flood-support/` — exists, `modified` **2026-08-16** (not opened)
  - `https://www.attchniagara.com` → 301 to `https://attchniagara.com` — **LOADED-OK**
  - `https://attch.org` — **200**, the (separate) training/professional arm — do not conflate with the Niagara clinic
  - `https://attchniagara.com/wp-json/wp/v2/pages?...` — **200 but returns RAW `[vc_row …]` SHORTCODES**, exactly the trap the brief names. Used it only for `modified` dates; content read from the rendered page.
- **Contact:** **Phone 905-684-9333** · Fax 905-684-6217 · **reception@attchniagara.com** · "ATTCH Niagara is located in St. Catharines, Ontario." — all from `https://attchniagara.com/contact/`.
- **Currency evidence:** **strong.** `wp-json` `modified` dates: **contact page 2026-08-21 (today)**, Niagara Flood Support **2026-08-16**, funding-partners **2026-06-26**, ~20 pages modified June–August 2026. Site footer **© 2026**. Funder side: NCF grants **2022 $15,000 · 2023 $40,000 · 2024 $50,000 · 2025 $16,590** — four consecutive years, the most recent this year. The funding page announces a **"renewed three-year commitment"** from the Branscombe Family Foundation.
- **Confidence:** **high.**
- **Modality + provenance:** funder leg — appears **four times** in NCF's `/site/grantees` table; domain found by probe (`attchniagara.com`, after `attachmentandtraumatreatmentcentreforhealing.com` failed to resolve).
- **Already carried?** `grep -i "ATTCH" / "Attachment and Trauma" data/local_resources.csv data/programs.csv` → **0 hits.** `grep -il` across `findings/*.md` → **0.** **NEW.**

### The Willow Community Support Services (Willow Arts Community)
- **What it is:** Arts programming — visual arts studio, music and performance — for people living with mental illness and/or substance use disorder in Niagara.
- **Who runs it:** The Willow Community Support Services (operates as **Willow Arts Community**) — charity.
- **Which municipality/municipalities:** **St. Catharines** (the 2024 mural grant names Ontario St., Haig St., Pleasant Ave. and Carlton St. — all St. Catharines, the former GM property); catchment described as "in Niagara."
- **Catchment (source's words):** "…for **folks living with mental illness/substance use in Niagara**."
- **Disability hook (quoted, from the funder's own grant records):** "Increase access to programming by delivering an exciting and **accessible music and performance program for folks living with mental illness/substance use in Niagara**" (NCF 2023, $11,000); "Build the framework for **new visual arts studio/education space available to people with lived experience of mental illness/substance use disorder in Niagara**" (NCF 2021, $9,900); "…celebrates **artists living with mental illness/substance use**" (NCF 2025, $1,500).
- **Ages:** **NOT ESTABLISHED** — no age statement found.
- **Cost / value:** **NOT ESTABLISHED.**
- **How to apply:** **NOT ESTABLISHED.**
- **URLs:** ⚠ **NO LIVE FIRST-PARTY SITE FOUND.** Probed and all failed to resolve (curl exit code 000, empty body): `willowartscommunity.ca`, `willowarts.ca`, `www.willowartscommunity.com`, `willowcommunity.ca`. `thewillow.ca` **200s but is a New Glasgow, NOVA SCOTIA apartment building** — a namesake trap, not this body.
- **Contact:** **NOT ESTABLISHED.**
- **Currency evidence:** funder-side only, but **strong and recent**: NCF grants in **2021, 2022 (via Project SHARE partnership), 2023 (×2), 2024 (×3) and 2025 (×1)** — six grant years, most recent 2025.
- **Confidence:** ⚠ **MEDIUM — this is short of the six-test bar on tests 2 and 5.** The entity is independently verified (test 1), the catchment and disability hook are quoted from the funder (tests 3, 4) and currency is strong (test 6), but **I could not load a first-party URL or a contact**. Filed as a candidate rather than a lead only because the funder evidence is six years deep and disability-explicit — **but a verifier must find the domain before this ships.**
- **Modality + provenance:** funder leg — six rows in NCF's `/site/grantees`.
- **Already carried?** `grep -i "Willow" data/` → 4 hits, **none this body**. `grep -il "Willow" findings/*.md` → hits in `03_cmsm.md`, but those are **"Willowbridge Community Services" (the Brant Family Counselling Centre)** — a different organisation, explicitly disambiguated in that file. **NEW.**

### Horse Cents for Kids
- **What it is:** A horsemanship / riding centre in Niagara running programmes for at-risk youth **and people with disabilities**, out of its own "Horse Discovery Centre."
- **Who runs it:** Horse Cents for Kids — charity (a registered NCF grantee, therefore a qualified donee).
- **Which municipality/municipalities:** **NOT ESTABLISHED** (Niagara; exact town not pinned).
- **Catchment (source's words):** grants are made only to Niagara-serving bodies under NCF's discretionary programs, which are "**fairly dispersed across the region**"; no finer statement obtained.
- **Disability hook (quoted, funder's own words):** "Support update of the barn to become resilient against weather impacts to allow for **continued riding and skill building programming for at-risk-youth and those with disabilities**" (NCF **2025**, $30,000). Earlier records describe "**at-risk youth… improving their mental health and well being**" (2020, $7,700).
- **Ages:** youth ("for Kids"), not otherwise published.
- **Cost / value:** **NOT ESTABLISHED.**
- **How to apply:** **NOT ESTABLISHED.**
- **URLs:** ⚠ probed `horsecentsforkids.ca`, `horsecentsforkids.com`, `www.horsecents.ca` — **all failed to resolve (000, empty body).** No first-party URL loaded.
- **Contact:** **NOT ESTABLISHED.**
- **Currency evidence:** **strong on the funder side** — NCF grants in **2020, 2022, 2023 (×2), 2024, 2025 (×2, incl. the $30,000 barn grant and a $14,860 Indigenous-youth pilot)**. Six grant years, two of them 2025.
- **Confidence:** ⚠ **LOW-MEDIUM — below the bar on tests 2, 3 and 5.** Distinct from **I CAN Therapeutic Equestrian Riding** (already reported) — both are Niagara equine programmes and a verifier must not merge them.
- **Modality + provenance:** funder leg — seven rows in NCF's `/site/grantees`.
- **Already carried?** `grep -i "Horse Cents" data/` → **0.** `findings/*.md` → **0.** **NEW.**

---

# LEADS (below the six-test bar — NOT candidates)

Each of these came off the **Niagara Community Foundation grantee table** (505 grant rows, 2019–2025,
238 distinct grantees) with a **disability-relevant description in the funder's own words** — the exact
"hook exists only in the FUNDER's record" case the brief names. None has been taken one level deeper yet.

- **Brock University — SNAP (Supporting Neurodiversity through Adaptive Programming).** NCF 2022, **$32,500**: "a developmentally appropriate movement education-based, embedded curriculum offered to **youth, teens and adults experiencing disability in the Niagara Region**." ⚠ **This is NOT Brock Niagara Penguins** (already reported) — it is a second, separate Brock adaptive-movement programme. `grep` "Neurodiversity" data/ → 1 hit (not this); `findings/*.md` → **0**. `brocku.ca/goodman/snap` and `brocku.ca/snap` both **404/403** — the real path was not found. **Highest-value unresolved lead I have.**
- **McNally House Hospice (Grimsby).** NCF **2025, $84,000** for cuddle beds — the second-largest single grant in the disability-relevant set. Serves **West Niagara** (Grimsby/Lincoln/West Lincoln), the half of the region **Hospice Niagara** (already reported) does not. `grep` data/ → **0**; `findings/*.md` → **0**. ⚠ **`mcnallyhouse.com` 200s but is a PARKED NAMECHEAP DOMAIN** — a textbook blocked-200. `mcnallyhouse.ca` and `mcnallyhousehospice.ca` do not resolve. Real domain not found.
- **West Niagara Palliative Care Services o/a Rose Cottage Visiting Volunteers.** NCF 2022, $32,000, for "renovations including **front ramp, door and accessible washroom** to meet the needs of community during on site programming." `grep` data/ → **0**; `findings/*.md` → **0**. ⚠ **`rosecottage.ca` 200s but is a B&B in Valemount, BRITISH COLUMBIA** — namesake trap, exactly what the brief's "append Ontario" rule guards against. Real domain not found.
- **Niagara Foundation for Family & Children's Services.** NCF **2024, $11,360**: "appliances for **10-bedroom group home in Welland for children between the ages of 9-14 living with complex mental health and behavioral challenges**"; NCF 2023, $15,000: "**accessible play area**" at the St. Catharines site. A **children's residential** body in Welland + St. Catharines. `grep` data/ → **0**; `findings/*.md` → **0**. Domain not probed successfully (`fandcs.org`, `niagarafoundation.ca` both 000).
- **March of Dimes Canada — After Stroke, Niagara Region.** NCF **2021, $40,000**: "Support the needs of **stroke survivors** as they navigate their path forward after a stroke by **expanding the After Stroke program throughout Niagara Region**." ⚠ We carry `prog_modc_hamilton_young_stroke` — **Hamilton only**. A Niagara After Stroke presence is not carried. 13 March of Dimes hits in data/, none Niagara. **NEW as a Niagara delivery point**, but 2021 is the only dated evidence — **currency unproven**.
- **CNIB — Niagara.** NCF 2019, $5,000 for accessible-technology training "for **people with blindness and sight loss**." ⚠ **Already flagged by `02_211index.md`** ("we hold 21 CNIB mentions but our rows reference the Mississauga office… no Niagara office is carried"). Recording only that the **funder record independently corroborates a Niagara CNIB delivery presence** — a second source for that agent's find.
- **Canadian Chamber Academy (Music Niagara) — "Arts Unbound."** NCF **2024, $5,000**: "an **inclusive talent show with 10 performances by artists with a disability**, aimed at engaging new audiences and showcasing exceptional talent, **in partnership with Community Living and Niagara College**." An event, probably not a row — but it names a live Community Living × Niagara College partnership.
- **St. Catharines Public Library — sensory kits.** NCF 2023, $750: "**sensory kits with noise-cancelling headphones and tactile items for individuals with autism and neurodivergent challenges** to reduce stress and anxiety when visiting the Library and attending programs." A free, walk-in accessibility affordance at a municipal library — small, but the sort of thing families ask for. Also **Carousel Players** (2019, $4,600) ran "**Sensory Friendly** dance/theatre performance… welcoming **children of diverse abilities and special needs** and their families."
- **Bethlehem Housing and Support Services — Unit Preparation Pest (UPP) Program.** NCF **2024, $15,000**: "an **eviction-prevention program** that addresses the challenges of trauma, poverty, literacy, and **disabilities**." Bethlehem Housing is already reported; **this specific eviction-prevention programme, with a disability hook in the funder's words, is not.**
- **Heartland Forest** (already reported) — noting only that NCF **2023, $20,000** funded "**a new ramp, adjustable tables, storage solutions and designated parking spots**… a critical space for **inclusive programming**", and **2025, $12,250** a wood-shop programme. Currency + accessibility detail for the existing block.
- **Niagara Children's Centre** (already reported) — NCF **2025** twice: **$59,000** for "a **Recreation Therapy Assistant** [to] expand **Recreation Therapy programs** to more youth and children with physical, developmental or communicative delays and disabilities in Niagara" and **$20,434** for gait equipment. A **named, currently-funded programme** that may not be in that agent's block.
- **Wellspring Niagara Cancer Support Foundation** — NCF grantee; `grep` data/ → **0**, `findings/*.md` → **0**. Cancer-support programmes for patients and caregivers. Scope call for the verifier (illness, not disability per se). `wellspringniagara.ca` **403s** (bot-block, redirects to `wellspring.ca/niagara` which also 403s) — **treat as bot-blocking, not death**, per the brief.
- **Design For A New Tomorrow** · **Mishka Social Services** · **Tomorrow's Voices Foundation** · **REACH Niagara** (REACH already reported by `03_cmsm`) — NCF grantees whose descriptions do **not** carry a disability hook. Recorded as checked-and-rejected so a later agent does not re-walk them.


---

# LEG 2 — SEAC MEMBER-ASSOCIATION ROSTERS (both Niagara boards)

**This leg worked exactly as the brief predicted.** Both boards publish a named member-association
roster, and between them they name **three local disability bodies no Niagara modality has reported**.

## The two rosters, read first-party

**DSBN — Special Education Advisory Committee, 12 community organization members** (representative
name printed against each), taken from **the board's own `Special Education Plan 2026-27` PDF, Section 9,
p.57** — `https://www.dsbn.org/docs/default-source/default-document-library/2026-27-dsbn-spec-ed-plan-final-revised-seac-dates.pdf` — **LOADED-OK** (2,805,148 bytes, 60 pages, extracted locally with `pypdf`). Corroborated by the live web page `https://www.dsbn.org/programs-services/special-education/Special-Education-Advisory-Committee` — **LOADED-OK**, which prints the same list with outbound links:

| Representative | Community organization | Status |
|---|---|---|
| Flavia Orvitz | **Autism Ontario – Niagara Chapter** | ⭐ **NEW** (candidate above) |
| Brianne Freiwat | Bethesda Services | already reported |
| TBA | Contact Niagara | already reported |
| TBA | Down Syndrome Niagara | already reported |
| Linda Morrice | Pathstone Mental Health | already reported |
| Victoria Everett | Learning Disabilities Association of Niagara | already reported |
| **Katie McKay** | **Niagara FASD Coalition** | ⭐ **NEW** (candidate below) |
| Barb Wilson | **Inclusion Action in Ontario** | lead — provincial body holding a Niagara SEAC seat |
| Kathy Bell | Niagara Children's Centre | already reported |
| Patty Ferrie | **Inclusion West Niagara** *(formerly Community Living Grimsby, Lincoln and West Lincoln)* | already reported — **and this PDF independently confirms `04_provlocal`'s rebrand finding, in the board's own words** |
| Cynthia Nyaundi | NTEC-NSS | already reported |
| **Tessa Alexander** | **VOICE for Children Who Are Deaf and Hard of Hearing** | ⭐ **NEW** (candidate below) |

**Niagara Catholic DSB — SEAC members and affiliations, 2024-2025 school year**, from
`https://www.niagaracatholic.ca/parents/special_education_advisory_committee___s_e_a_c_` — **LOADED-OK**
(130,350 bytes; the roster sits below a very large nav block, so a naive text extract misses it):

> "The list below includes those names of the SEAC members for the **2024-2025 school year**, and their affiliations:"
> Monique Somma, **Chair** – Community Living (Welland/Pelham) · Madeline Cipriano – Learning Disabilities Association of Niagara Region · **Jessica Thomas, Cynthia Peterson – Autism Ontario Niagara Region** · Andrea Pede – Down Syndrome Niagara · Christine Bowers – Community Living Port Colborne/Wainfleet · **Vacant – Indigenous Community Member** · Michelle Maxwell – Niagara Children's Centre

⚠ **The Catholic roster is stamped 2024-2025 and has not been updated** — versus DSBN's 2026-27 plan.
Use DSBN's for currency. Both name **Autism Ontario Niagara**, which is the independent-verification
leg (test 1) for the Autism Ontario candidate above: **three separate first-party sources** (DSBN plan
PDF, DSBN web page, Niagara Catholic web page) name it, none of them Autism Ontario itself.

## New candidates off the SEAC rosters

### VOICE for Children Who Are Deaf and Hard of Hearing — Hamilton/Halton/Niagara/Peel (HHNP) Chapter
- **What it is:** The parent-led charity for children who are deaf or hard of hearing and their families — advocacy, auditory-verbal therapy resources, a summer camp, and a local volunteer chapter covering Niagara. It **holds a seat on the DSBN's SEAC**, so it is the named route for a Niagara parent contesting a special-education decision on a hearing exceptionality.
- **Who runs it:** VOICE for Children who are Deaf and Hard of Hearing — provincial charity, **Charity # 123609364 RR 0001** (printed in the site footer), delivered locally through a volunteer chapter.
- **Which municipality/municipalities:** chapter catchment spans four regions; the DSBN seat makes the **whole DSBN catchment — all twelve Niagara municipalities** — the served area.
- **Catchment (source's words):** the chapter list heading is **"Hamilton, Halton, Niagara, Peel (HHNP)"**; DSBN's plan names the seat as **"VOICE for Children Who Are Deaf and Hard of Hearing."**
- **Disability hook (quoted):** the organisation's own name and footer — "**VOICE for children who are deaf and hard of hearing**"; its resources are organised as AVT/LSLS (auditory-verbal therapy), Audiology Resources, Early Years, Teens.
- **Ages:** children and youth; distinct Early Years and Teens streams published.
- **Cost / value:** membership-based (a "Join" page and a member-benefits page). ⚠ **Its own `/Financial-Resources` page points families at the *Keller Fund* — "funding to help cover the cost of hearing aids NOT covered under the assistive devices program"** — a named top-up over ADP. **That is a Layer 1-shaped item in its own right** and is listed as a lead below.
- **How to apply:** email the chapter lead directly, or join provincially.
- **URLs:**
  - `https://www.voicefordeafkids.com/` — **LOADED-OK** (11,143 b)
  - `https://www.voicefordeafkids.com/Chapters` — **LOADED-OK** (the HHNP chapter + contact, quoted below)
  - `https://www.voicefordeafkids.com/Financial-Resources` — **LOADED-OK**
  - `https://www.voicefordeafkids.com/SEAC` — exists in nav (not opened)
  - `https://www.voicefordeafkids.com/VOICECamp2026` — exists, linked from the home page with a live "Register Here" event link
  - `https://www.voicefordeafkids.com/Member-chapters` — **404** (linked from its own home page — a broken internal link; use `/Chapters`)
- **Contact:** **HHNP chapter — Lesley Hrbacek, `hhnpvoicechapter@yahoo.com`** (from `/Chapters`). Provincial office: 478 Dundas St. West, P.O. Box 30045, Oakville, ON L6H 6Y3 · `admin@voicefordeafkids.com`. Niagara SEAC representative: **Tessa Alexander** (from the DSBN 2026-27 plan).
- **Currency evidence:** ⚠ **mixed but sufficient.** The site footer says "Copyright **2023**" and `/Member-chapters` 404s — so the site is *not* well maintained. But the home page carries a **VOICE Camp 2026** page with a live registration event, and **DSBN's 2026-27 Special Education Plan names it as a current SEAC member with a named representative**. The board-side artifact is the stronger one.
- **Confidence:** **medium-high** — entity, catchment, disability hook, contact and a 2026-dated board artifact are all first-party; the chapter's own activity level in Niagara specifically is not evidenced.
- **Modality + provenance:** SEAC leg — DSBN SEAC page → `voicefordeafkids.com` → `/Chapters`.
- **Already carried?** `grep -i "Voice for Deaf" / "voicefordeafkids" / "VOICE Niagara" data/local_resources.csv data/programs.csv` → **0 hits each.** `findings/*.md` → **0.** **NEW.**

### Niagara FASD Coalition (a.k.a. FASD Niagara Network)
- **What it is:** Niagara's standing multi-agency FASD committee — the local coordinating body for fetal alcohol spectrum disorder — and a **seated member of the DSBN SEAC**.
- **Who runs it:** a voluntary standing committee of member agencies; the provincial FASD ONE register gives its current contact **inside Family and Children's Services Niagara**.
- **Which municipality/municipalities:** Niagara region-wide.
- **Catchment (source's words):** "provide education, leadership and direction to **the Niagara community and beyond** on issues related to Fetal Alcohol Spectrum Disorder."
- **Disability hook:** FASD is the population; no eligibility prose beyond that was located.
- **Ages / Cost / How to apply:** **NOT ESTABLISHED** — this is a coordinating committee, not an intake service. Families are routed to **Contact Niagara's FASD Program** (already reported) for service.
- **URLs:** ⚠ **NO FIRST-PARTY DOMAIN.** Probed `niagarafasd.ca`, `niagarafasdcoalition.ca`, `fasdniagara.ca`, `niagarafasdcoalition.com` — **all NXDOMAIN**; `fasdniagara.com` is listed as **expired**. Its only surfaces are third-party:
  - `https://fasdontario.ca/service-areas/intervention-and-support/fasd-committees/` — **LOADED-OK**, lists it as "**FASD Niagara Network** — Grasan Gopaul, `grasan.gopaul@facsniagara.on.ca`"
  - `https://fasdinfotsaf.ca/info/niagara-fasd-coalition/` — **404** (the search index still points here; the record is gone)
  - `https://www.dsbn.org/…/2026-27-dsbn-spec-ed-plan-final-revised-seac-dates.pdf` — **LOADED-OK**, names it "Niagara FASD Coalition," rep **Katie McKay**
- **Contact:** `grasan.gopaul@facsniagara.on.ca` (FASD ONE register). An older phone/email pairing — 905-318-5967 / `nancy@fascetscanada.com` — surfaced in search and should be treated as **unverified/likely stale**.
- **Currency evidence:** the **DSBN 2026-27 plan** (current school year) seats it with a named representative. That is the strongest dated artifact; the registers are weaker.
- **Confidence:** **medium** — real, currently seated, but no first-party surface and **no family-facing service of its own**. A verifier may well conclude this is *routing knowledge*, not a row.
- **Modality + provenance:** SEAC leg — DSBN roster → provincial FASD register.
- **Already carried?** `grep -i "FASD Coalition"` data/ → **0**; `findings/*.md` → **0**. (10 generic "FASD" hits in data/ are other areas.) **NEW.**

### Linkages Niagara — FASD family & caregiver support group (Family Counselling Centre Niagara)
- **What it is:** A named FASD **family and caregiver support group** in St. Catharines, run out of Family Counselling Centre Niagara.
- **Who runs it:** **Family Counselling Centre (FCC) Niagara** — charity.
- **Which municipality/municipalities:** **St. Catharines** (address below); Niagara Region catchment.
- **Catchment (source's words):** the register's own record title is "**Linkages Niagara – Niagara Region**."
- **Disability hook:** it is filed under **Support Groups** in the provincial **FASD** services directory; FASD is the population.
- **Ages:** caregivers/families of people with FASD — **the caregiver is the participant**, which makes it directly on-mission.
- **Cost / How to apply:** **NOT ESTABLISHED**; contact either named representative.
- **URLs:** `https://www.fasdinfotsaf.ca/service-provider/linkages-niagara-niagara-region/` — **LOADED-OK**. ⚠ **This is a REGISTRY record, not a first-party page** — strong for existence and catchment, **WEAK for currency** per the brief. No FCC Niagara page for Linkages was located.
- **Contact:** **Valerie Secord** `valerie.secord@fccniagara.on.ca` · **905-937-7731 x3663**; **Cathy Gales** · **905-937-7731 x3535**. Address: **82 Hannover Dr, Box 24028, St Catharines, ON L2R 7P7**.
- **Currency evidence:** ⚠ **WEAK, and there is a live risk flag.** The register itself carries a banner: "**Following the closure of Health Nexus on March 31, 2026**, Partners for Planning (P4P) will be managing and updating this website **and the FASD Family & Caregiver Support Group Grants**." The body that funded these groups **wound up five months ago** and the register is mid-handover — so a support group listed here may or may not still be meeting. **Phone-confirm before shipping.**
- **Confidence:** **low-medium** on currency, high on the entity and contact.
- **Modality + provenance:** SEAC leg → FASD register.
- **Already carried?** `grep -i "Linkages"` data/ → **0**; `findings/*.md` → **0**. Family Counselling Centre Niagara appears in `03_cmsm.md` (as the Adult Protective Services operator, explicitly disambiguated from Willowbridge/Brant) — **but this FASD support group is not there.** **NEW.**

## Also off the boards' own documents (leads)

- ⭐ **Niagara Children's Centre SCHOOL — a Section 68 school authority.** DSBN's 2026-27 plan: "The Niagara Children's Centre School provides individualized education programming in a group setting to **children 4-21 years of age with multiple learning exceptionalities**… **NCC School is not designed to be a permanent educational environment**." NCC itself is already reported, but **the school is a separate, age-bounded (4–21) provision with its own admission logic**, and the "not permanent" line is exactly the kind of expectation-setting a family needs. Worth checking against the existing NCC block.
- **Bethesda CTEP "EmpowerED" classroom at the Lifetime Learning Centre**, and **Pathstone's fourteen Day Treatment (CTEP) classrooms**, with DSBN's plan naming every site: Merrittville (4 elementary), Princess Elizabeth (1), St. Catharines Collegiate (1), Eastdale SS (1), Lifetime Learning Centre (3 secondary), Port Colborne HS (1), Thorold SS (1), Westlane SS (1). Both agencies already reported; **the classroom-level geography is not.**
- **John Howard Society Niagara** — runs DSBN's CTEP "Shifting Gears" (grades 7–12) and "Mindful Minds" (grades 9–12) classrooms at the Lifetime Learning Centre. Youth-justice, not disability-specific — recorded as checked.
- **DSBN "Protocol for External Agencies Provision of Services" (PDF)** — `https://www.dsbn.org/docs/default-source/special-education/protocol-for-external-agencies-provision-of-services.pdf`. Not opened; it is the document that governs whether a family's private therapist can work inside a DSBN school, which families ask about constantly.
- **DSBN Parent/Guardian Guide to Special Education 2026-27** — `…/specialed-parentguide-2026-27-final-revised-seac-dates.pdf`. The plan states the Guide "includes… **lists of local associations eligible to be on SEAC**" — i.e. a **longer roster than the seated one**. Not opened. **Highest-value unopened document in my sweep.**
- **Keller Fund** — named on VOICE's `/Financial-Resources` page as "funding to help cover the cost of **hearing aids not covered under the assistive devices program**." A top-up over ADP. `grep` data/ → not checked by name; flagging for the census leg, not this area's.
- ⚠ **`fasdontario.ca` is serving injected spam.** DSBN's community-partners page links it as a partner resource; the live page's link set is **half casino/gambling spam URLs** (`bdmbet…`, `bitstarzcasinoaustralia…`, ~20 of them) alongside the genuine FASD ONE content. The FASD content itself still reads correctly. **Do not store `fasdontario.ca` as a family-facing URL**, and note that a board is currently linking a compromised site.

## Boards not reached

- **Conseil scolaire Viamonde** (`csviamonde.ca`) — robots.txt read, TYPO3 confirmed (`Disallow: /typo3conf/`), sitemap at `/sitemap.xml` exists. **Not swept — out of time.**
- **CSC MonAvenir** (`cscmonavenir.ca`) — robots.txt read (`Disallow:` — nothing blocked). **Not swept — out of time.**
- Both French boards run region-wide catchments including Niagara and each must seat a SEAC. **This is a real, named gap in my coverage**, not an absence.

---

# LEG 1 (continued) — UNITED WAY NIAGARA + ONTARIO TRILLIUM FOUNDATION

## More candidates

### Person Centered Care of Niagara Inc. — respite, day services, person-directed planning and Passport brokerage
- **What it is:** A Fort Erie developmental-services agency offering **in-home / overnight / emergency respite**, day services, outreach life-skills coaching, person-directed planning, and — the part that matters most for a caregiver product — **brokerage, bookkeeping, payroll and support-worker scheduling**, i.e. the administrative work of running a Passport or SSAH budget.
- **Who runs it:** Person Centered Care of Niagara Inc. — independent incorporated agency (charity/non-profit).
- **Which municipality/municipalities:** office **Fort Erie** (74 Jarvis Street); mailing address **Crystal Beach**. Serves the region.
- **Catchment (source's words):** "**Serving the entire Niagara region (and beyond!)**, we are committed to providing the highest standard of care."
- **Disability hook (quoted):** the Respite service is "Offering temporary relief to **primary caregivers of individuals with disabilities, chronic illnesses, or aging-related needs**." Person-directed planning, day services and outreach life-skills coaching are the standard developmental-services suite.
- **Ages:** **NOT PUBLISHED.** No lower or upper age bound stated on the services page — a verifier must ask. (Note the respite prose says "aging-related needs," so some of its caseload may be 65+, but the agency is not seniors-only.)
- **Cost / value:** **NOT PUBLISHED.** The brokerage/payroll offer strongly implies it is a Passport/SSAH-funded purchased service rather than free.
- **How to apply:** phone or email service navigation (below); the site has a contact form.
- **URLs:**
  - `https://www.personcenteredcare.ca/` — **LOADED-OK** (161,325 b). ⚠ **Spelling matters: "cent<u>e</u>red", not "centred".** `personcentredcare.ca` **does not resolve** — I lost a probe to that.
  - `https://www.personcenteredcare.ca/our-services` — **LOADED-OK** (165,325 b; all six service blocks quoted above)
  - `https://www.personcenteredcare.ca/services` — **404** (do not store)
  - Wix site: no crawlable internal `href`s in the HTML (nav is JS-built) — enumerate by guessing slugs off the visible menu.
- **Contact:** **(289) 303-8956** · **servicenavigation@personcenteredcare.ca** · **74 Jarvis Street, Fort Erie, ON L2A 2S4**; mailing: 2 Queen's Circle, PO Box 291, Crystal Beach, ON L0S 1B0. Executive Director **Alyshia Kilner**. All from the site's own footer / contact block.
- **Currency evidence:** the home page carries a **"PCC NEWSLETTER FALL 2025"** panel and an upcoming **"27 Sept — PCC Golf Tourney Fundraiser."** ⚠ The footer says "**© 2017**" — an un-updated copyright line, not evidence of dormancy. Funder side: **OTF CI-Capital grant, $70,400, 2023-2024, Location served: Niagara** — a dated, third-party, dollar-denominated proof of operation.
- **Confidence:** **high** on entity/catchment/services/contact; **medium** on currency (2025 newsletter + 2023-24 OTF grant, but a stale copyright and an undated event).
- **Modality + provenance:** funder leg — surfaced from the **OTF grants-awarded** query (`geographical_area_served=Niagara`, `population_served=People living with disabilities`), then one level deeper onto its own site.
- **Already carried?** `grep -i "Person Centered Care" data/local_resources.csv data/programs.csv` → **0 hits.** `findings/*.md` → **0.** **NEW.**

### Brain Injury Association of Niagara (BIAN) — Oasis Clubhouse + four peer support groups
- **What it is:** Niagara's acquired-brain-injury membership association, running a drop-in **Oasis Clubhouse** in St. Catharines and **four separately-located monthly peer support groups** across the region.
- **Who runs it:** Brain Injury Association of Niagara — charity, **Charitable Registration No. 118954833 RR0001**.
- **Which municipality/municipalities:** Clubhouse and two groups in **St. Catharines**; one group in **Welland**; one in **Grimsby** (serving West Niagara). Annual event in **Pelham**.
- **Catchment (source's words):** groups are "open to all … adults **in the Niagara region** living with the effects of brain injury"; the Welland group "open to all adults **in Welland**"; the West Niagara group "open to all adults **in West Niagara**."
- **Disability hook (quoted):** "**Dedicated to enhancing the quality of life for individuals affected by acquired brain injury.**" Oasis Clubhouse: "a community centre **for people living with brain injury**."
- ⚠⚠ **EXCLUSION READ — and it is a real one:** "**Due to our staffing model, we are unable to offer one-on-one support to members and visitors. All members and visitors must be fully independent in their own care to attend independently. Should additional support be required, it must be arranged in advance by the Member and/or visitor.**" A family whose relative needs personal support **cannot simply send them** — they must bring or arrange a worker. Also: "we kindly ask that you **refrain from dropping in** without a scheduled tour or intake, unless our Monthly Calendar indicates that it is a designated 'drop-in' day." This is the single most important line in the whole block for a caregiver.
- **Ages:** **adults** (all four groups say "adults"); the Clubhouse is for members.
- **Cost / value:** **membership-based** — "As a **Member** of the Brain Injury Association of Niagara, you have the opportunity to access our Oasis Clubhouse." Membership fee **not published** on the pages I read.
- **How to apply:** Clubhouse — "reach out to BIAN's **Program Coordinator, Tamara, at tamara@bianiagara.org or by calling 905-646-2426, extension 1**, to schedule a tour or intake appointment." Support groups — contact the named facilitator.
- **Schedule and locations, as published:**
  - **Men's Peer Support Group** — BIAN/Oasis Clubhouse, 300 Bunting Rd Unit 4, St. Catharines — **2nd Thursday monthly, 1:00–2:00 PM** — facilitator Tamara Little. "open to all **men, non-binary and gender-fluid adults**"
  - **Women's Peer Support Group** — same location — **last Thursday monthly, 1:00–2:00 PM** — Tamara Little. "open to all **women, non-binary and gender-fluid adults**"
  - **Welland "Friends Helping Friends"** — **Welland Public Library, 50 The Boardwalk, Welland** — **1st Friday monthly, 1:00–2:00 PM** — Rachel Irvine
  - **West Niagara Peer Support Group** — **Grimsby Public Library, 18 Carnegie Lane, Grimsby** — **3rd Wednesday monthly, 6:00–7:00 PM** — Rachel Irvine
  - Oasis Clubhouse operates **Monday to Thursday**.
- **URLs:**
  - `https://www.bianiagara.org/` — **LOADED-OK** (204,913 b)
  - `https://www.bianiagara.org/oasis-clubhouse` — **LOADED-OK**
  - `https://www.bianiagara.org/support-groups` — **LOADED-OK**
  - `https://www.bianiagara.org/about-us` — **404** (linked from its own nav as "About Us" — the working slug is different)
  - `https://biana.ca` — **403** (a different org; do not use)
  - `https://braininjuryniagara.ca` — **200 but redirects to `ladassociates.ca`**, an unrelated business — **a blocked-200/parked redirect. Do not store.**
- **Contact:** **905-646-2426** · **info@bianiagara.org** · **300 Bunting Road, Unit 4, St. Catharines, ON L2M 7X3** ("*Only open during Clubhouse hours"). Program Coordinator **Tamara Little**, `tamara@bianiagara.org`, ext 1. **Rachel Irvine**, ext 5 — ⚠ **her email is printed on their own page as `rachel@bianiagra.org`, which is missing the second "a" and is almost certainly a typo for `rachel@bianiagara.org`. Do not carry the printed value without checking.**
- **Currency evidence:** **strong.** A **future-dated event on the home page — "Kerry's Heads for the Hills, Oct 17, 2026, 7:00 a.m.–12:00 p.m., White Meadows Farm, 2519 Effingham St, Pelham"** — described as "32 Years of Trails, Hills, and Heart." Funder side: **OTF Resilient Communities Fund $159,700 (2023-24)**, **OTF CI-Grow $455,200 (2018-19)**, **OTF CI-Seed**. (Site footer says © 2023 — again a stale copyright, not evidence of closure.)
- **Confidence:** **high.**
- **Modality + provenance:** funder leg — OTF grants-awarded, Niagara × disability populations.
- **Already carried?** `grep -i "Brain Injury Association of Niagara" data/` → **0 hits**; `findings/*.md` → **0.** ⚠⚠ **THIS IS A THIRD, DISTINCT ABI BODY IN NIAGARA.** The area already has **Brain Injury Community Re-Entry (BICR) Niagara** (reported — the rehab/service provider) and **Brain Injury Association of Fort Erie** (reported by `02_211index`). **BIAN is neither.** A verifier must keep all three apart: BICR delivers services, BIAN is the membership/peer body, Fort Erie is a municipality-specific association. **NEW.**

## United Way Niagara — 2024 Funded Partners (the full list, read first-party)

`https://unitedwayniagara.org/community-investment/` — **LOADED-OK**. UWN publishes its **"2024 Funded Partners — Community Fund-supported agencies"** as a plain list of **45 agencies**. That is a *dated funding* artifact, which is exactly the six-test bar's weakest leg, so it is worth more as corroboration than as discovery.

**What it adds:**
- ⭐ **"Autism Ontario – Niagara Region Chapter" is a 2024 United Way Funded Partner.** That is the **fourth** independent source for my lead candidate and the **most recent dated one**.
- ⭐ **"West Niagara Palliative Care Services (Rose Cottage)" is a 2024 Funded Partner** — upgrading my NCF-only lead from a 2022 grant to a 2024 funding relationship. Still no first-party domain.
- **"Family Counselling Centre Niagara" is a 2024 Funded Partner** — currency for the Linkages Niagara host agency.
- Corroborates as currently funded: Bethlehem Housing, BGC Niagara, Bridges CHC, CMHA Niagara, Community Care of St. Catharines & Thorold, Community Care of West Niagara, **Community Living Grimsby Lincoln and West Lincoln** (still listed under the pre-rebrand name — a second instance of the stale-name pattern `04_provlocal` found), Community Living Port Colborne–Wainfleet, Community Support Services of Niagara, **Epilepsy Niagara**, LDA Niagara, **Mainstream**, Meals on Wheels Niagara Falls / Port Colborne, **Niagara Centre for Independent Living**, Positive Living Niagara, Quest CHC, Start Me Up Niagara, The FORT, The RAFT, Victim Services Niagara, YMCA of Niagara, YWCA Niagara.
- **New names with no disability hook found** (recorded so nobody re-walks them): Birchway Niagara · Bridges Niagara · Distress Centre Niagara · Fort Erie Multicultural Centre · Niagara Regional Learning Centre · Niagara Women's Enterprise Centre · Southridge Church · St. Vincent de Paul (St. Alfred's) · The Brown Homestead · Westview Centre4Women. **`Distress Centre Niagara` is the one worth a second look** (crisis line, mental-health adjacent) — `grep` data/ **0 hits**, `findings/` → mentioned in `04_provlocal.md`.
- ⛔ Note: 211 Ontario appears on this list. Recorded as a fact about the funder's portfolio; **not followed** — the 211 family is off-limits per the owner's 2026-08-21 decision.

## Ontario Trillium Foundation — how I got in, and what it gave

⭐ **OTF's grants search is NOT a JS-only box and NOT behind an API — it is a plain Drupal `views-exposed-form` with `method="get"`, so every filter is a URL parameter and it costs zero WebSearch budget.** I found this by reading the form markup on `https://otf.ca/our-grants/grants-awarded`.

**The recipe, for reuse in every other area of this sweep:**
```
https://otf.ca/our-grants/grants-awarded?geographical_area_served=<Area>&population_served=<Value>&page=<N>
```
Parameter names, read off the `<select name=…>` attributes:
`organization_name` · `grant_program_title` · `budget_fund` · `geographical_area_served` · `age_group` · `fiscal_year` · `population_served`.
- `geographical_area_served` uses OTF's **own 16 catchments**, and **"Niagara" is one of them** — the grain is exactly right.
- **6 results per page**; page with `&page=N` (0-indexed). Rows are `<div class="grant-awarded views-row">`.
- `age_group` includes purpose-built disability values: *"12 to 29 years for youth living with disabilities and/or special needs"*, *"12 to 29 years for youth living with mental health needs and/or addictions"*, *"6 to 29 years for youth living with special needs"*.
- `population_served` includes *People with Disabilities* · *People living with disabilities* · *People living with mental health challenges/addiction* · *Families with members living with disabilities or special needs* · *Living with disabilities or special needs between the ages of 6 to 29* · *Parents, guardians, and caregivers and/or their children living with disabilities or special needs*.
- ⚠ **Measured caveat:** the two broad values returned **48 unique Niagara rows**; the four narrower/YOF-specific values returned **0**. Do not read a 0 from a narrow facet as an absence — the vocabulary is inconsistent across grant programs (note the duplicate near-identical option values in the list, e.g. "People with Disabilities" *and* "People living with disabilities" as separate options). **Query the broad values; the narrow ones are decoration.**
- ⚠ **Recipient names are dirty.** The same body appears as `Community Living Port Colborne-Wainfleet` and `COMMUNITY LIVING PORT COLORNE~WAINFLEET` (sic); `Brain Injury Association of Fort Erie` and `Head Injury Association of Fort Erie` are almost certainly one body under an old and a new name; `Autism Society Ontario` is the pre-rebrand Autism Ontario. **Normalise before deduping.**
- **`data.ontario.ca` has NO OTF grants dataset.** I checked: `package_search?q=trillium` returns 18 datasets, **none of them OTF grants** (they are Trillium Drug Program, Trillium Gift of Life, the Trillium textbook list, and the Trillium student SIS). The task brief's suggestion to "prefer the dataset" is **wrong for OTF** — the dataset does not exist and the site's own form is the way in. **Recording this so no later agent burns calls hunting it.**

**The 24 distinct Niagara recipients OTF returned under disability populations:** Alzheimer Society of Niagara Region · **Autism Society Ontario** · Big Brothers Big Sisters of North & West Niagara · **Brain Injury Association of Fort Erie** · ⭐ **Brain Injury Association of Niagara** · Community Living Port Colborne-Wainfleet (×2 spellings) · Community Living Fort Erie · Community Living St. Catharines · Consumer/Survivor Initiative of Niagara · **Epilepsy Niagara** · Head Injury Association of Fort Erie · Heartland Forest · LDA Niagara · Niagara Centre for Independent Living · Niagara Children's Centre · Niagara Falls Community Health Centre · **ParaSport Ontario** · ⭐ **Person Centered Care of Niagara Inc** · Positive Living Niagara · Royal Canadian Legion Branch #393 · **South Niagara Canoe Club** · Start Me Up Niagara · The Niagara Pumphouse Arts Centre.

Two of those are the new candidates written up above. Three more are **leads**:
- **ParaSport Ontario** — **OTF CI-Grow $694,500 (2019-20) and CI-Seed $64,300 (2018-19), both with Location served: Niagara.** A ~$759K provincial investment *targeted at Niagara* for parasport. `grep` data/ → 3 ParaSport hits (not Niagara-scoped); `findings/*.md` → **0**. ⚠ `parasportontario.ca` returned **406** to curl — a bot-block, not a dead site (99,263 b of body came back with the 406). **Worth a browser leg**: what did that $759K build in Niagara, and does it still run?
- **South Niagara Canoe Club** — an OTF grant under a **disability population** facet. A canoe club is not obviously in scope, but an OTF disability-population tag on a Welland/Port Colborne paddling club points at an **adaptive paddling** programme. `grep` → **0 / 0**. Unresolved.
- **Royal Canadian Legion Branch #393** and **The Niagara Pumphouse Arts Centre** — disability-tagged OTF grants, but per the brief's measured rule (4 shippable out of 33) service clubs and arts venues are not swept. Recorded as checked-and-declined.

## Not reached in Leg 1

- **Jays Care Foundation** — named in my task as an Inclusion West Niagara partner. **Not swept.** I did not establish which Niagara body it funds. Real gap.
- **Municipal community-grant / community-partnership grantee lists** for Niagara Falls, St. Catharines and Welland — **not swept.** These are eSCRIBE council-report attachments and would have been the right use of the `GetSearchData.asmx` **POST** route. Real gap, and the one I would do first with more time.
- **CanadaHelps / CRA charity register** as a liveness registry for the five bodies whose domains I could not find (Willow Arts, Horse Cents, McNally House, Rose Cottage/West Niagara Palliative, Niagara Foundation for Family & Children's Services). **Not done** — this is the single cheapest next step and it would probably convert three or four of my leads into candidates.
- **NCF's `/site/annual-report`** and its per-municipality Local Community Fund pages (Grimsby, NOTL, Welland, Wainfleet, Lincoln, Pelham, Port Colborne, St. Catharines, Niagara Falls) — sitemap-enumerated but **not opened.** Each is a separate small grant stream.

---

# HUNT RECORD

**Agent:** 06_snowball SUB-AGENT A (funders + SEAC). **Model: claude-opus-5**, named explicitly on spawn.
**Sub-agents spawned: NONE** (forbidden by my task).
**Approximate tool calls: ~46** (≈43 Bash, 1 Read, 2 WebSearch).
**WebSearch calls: 2.** **I ran out of search: no.**
Ran roughly one session block. Output file written **before** any candidate was confirmed and re-saved **four times**.

## Budget discipline — what I did instead of searching

The task capped me at 25 WebSearch and I used **2**. Everything else came from direct URL probing,
`robots.txt` → `sitemap.xml` enumeration, `wp-json`, a Drupal exposed-form GET, and a board PDF
extracted locally with `pypdf`. The two searches were both for a body whose domain I could not guess
(`"Niagara FASD Coalition" Ontario`, `"Person Centered Care of Niagara" Ontario`) — and the second
one converted a bare OTF recipient name into my strongest respite find. **Both carried "Ontario".**

## Sources run — Leg 1 (funders)

| Source | What it returned |
|---|---|
| `niagaracommunityfoundation.org/robots.txt` | `Allow: /`, sitemap pointer. **OK** |
| `…/sitemap.xml` | **218 URLs**, non-standard 0.84 schema, no `lastmod`. Enumerated fully |
| `…/site/grantees` | ⭐ **THE FIND OF LEG 1 — 505 grant rows, 2019–2025, 238 distinct grantees, each with a free-text description.** Parsed to `ncf_grantees.txt` and read in full |
| `…/site/fund-list` | Full endowment-fund list (~hundreds). Named a **"Community Living St. Catharines Endowment Fund"**, an **"Agape Fund for Red Roof Retreat"**, a **"Bethlehem Housing… Endowment Fund"** — donor-designated funds confirming those agencies are perpetual beneficiaries. No new agency |
| `niagaracommunityfoundation.org/wp-json/wp/v2/types` | **400 Bad Request** — not WordPress. Fell back to the sitemap |
| `unitedwayniagara.org/robots.txt` → `wp-sitemap.xml` | WordPress. 8 sub-sitemaps enumerated |
| `…/wp-sitemap-posts-program-1.xml` | 13 UWN own-programs. **All out of scope** (backpacks, period promise, hygiene kits, food security, community gardens, workplace campaigns) — recorded so nobody re-walks them |
| `…/community-investment/` | ⭐ **2024 Funded Partners — 45 agencies.** Read in full |
| `…/reports-publications/` | Impact Reports 2020–2024 + audited financials 2023–2025, all live PDFs. **Not opened** (would have given per-agency dollar amounts) |
| `otf.ca/robots.txt` | Drupal confirmed |
| `otf.ca/jsonapi`, `/api`, `/wp-json/*` | **404 (Drupal 404 page, 316KB)** — no JSON:API exposed |
| `otf.ca/sitemap.xml` | 545 URLs. Located `/our-grants/grants-awarded` |
| `otf.ca/our-grants/grants-awarded` | ⭐ **Drupal `views-exposed-form`, `method="get"`.** Parameter names read off the markup; queried directly. **48 unique Niagara × disability rows, 24 distinct recipients.** Full recipe recorded above for the rest of the sweep |
| `data.ontario.ca/api/3/action/package_search?q=trillium` | **18 datasets, ZERO of them OTF grants.** ⚠ Recorded as a **verified absence** (see below) |
| Domain probes for grantee first-party sites | See the block-list below |

## Sources run — Leg 2 (SEAC)

| Source | What it returned |
|---|---|
| `dsbn.org/robots.txt`, `/sitemap.xml` | **both 404** (IIS). No sitemap. Navigated by link-extraction from the home page instead |
| `dsbn.org/seac`, `/board/seac`, `/Board/SEAC`, `/apps/pages/index.jsp?uREC_ID=SEAC`, `/programs-services/special-education` (no trailing slash) | **all 404.** The working path is `/programs-services/special-education/` **with the trailing slash** |
| `dsbn.org/programs-services/special-education/` | **OK** — revealed the section's own sub-nav and four PDFs |
| `…/special-education/Special-Education-Advisory-Committee` | ⭐ **12-member SEAC community-organisation roster with outbound links** |
| `…/special-education/community-partners-and-organizations` | ⭐ A second, overlapping partner list with **direct agency URLs** — this is where `voicefordeafkids.com`, `fasdontario.ca`, `inclusionactionontario.ca` and `downsyndromeniagara.ca` came from |
| `…/2026-27-dsbn-spec-ed-plan-final-revised-seac-dates.pdf` | ⭐⭐ **2.8 MB, 60 pages, extracted with `pypdf` (130,751 chars).** Gave the SEAC roster **with named representatives**, the NCC School's 4–21 age band, every Pathstone/Bethesda/JHS CTEP classroom by site, and independent confirmation of the Inclusion West Niagara rebrand |
| `niagaracatholic.ca/robots.txt` → `/sitemap.xml` | **626 URLs with `lastmod`.** Grepped to two SEAC pages |
| `niagaracatholic.ca/parents/special_education_advisory_committee___s_e_a_c_` | ⭐ **2024-2025 SEAC roster with affiliations.** ⚠ **Trap: a naive text extract of this 130 KB page returns ~320 lines of school-list and mega-menu chrome and the roster looks absent.** The roster is at line ~325 of the flattened text. **A fetch-only agent would have called this an absence.** |
| `niagaracatholic.ca/board/meetings/special_education_advisory_committee_seac` | Loaded; **agenda/minutes are not in the HTML** — same chrome problem, no roster |
| `csviamonde.ca/robots.txt` | TYPO3 confirmed, sitemap exists. **NOT SWEPT** |
| `cscmonavenir.ca/robots.txt` | `Disallow:` (nothing blocked). **NOT SWEPT** |
| `voicefordeafkids.com` + `/Chapters` + `/Financial-Resources` | Chapter roster + HHNP contact + the Keller Fund pointer |
| `voicefordeafkids.com/Member-chapters` | **404 — and it is linked from their own home page.** Use `/Chapters` |
| `fasdontario.ca/service-areas/intervention-and-support/fasd-committees/` | ⭐ **Province-wide enumeration of every regional FASD committee with a named contact.** Niagara's entry: "FASD Niagara Network — Grasan Gopaul, grasan.gopaul@facsniagara.on.ca" |
| `fasdinfotsaf.ca/service-provider/linkages-niagara-niagara-region/` | Linkages Niagara record with two named reps, two phone extensions, a street address |
| `fasdinfotsaf.ca/info/niagara-fasd-coalition/`, `/info/fasd-worker-coordinator-niagara/` | **both 404** — the search index still points at them; the records are gone |

## Blocks, traps and how I got round them

- **`wp-json` returned raw `[vc_row …]` shortcodes** on `attchniagara.com` — the exact trap the brief names. **Worked around** by reading the rendered page via `r.jina.ai`, and using `wp-json` **only** for `modified` timestamps (which is what gave me "contact page modified today").
- **`r.jina.ai` 403s from a Python `urllib` User-Agent but works from `curl`.** Same URL, same second. If jina 403s, retry with `curl` before concluding anything.
- **Four separate blocked-200s, all of which read as success:**
  - `mcnallyhouse.com` → **200, 1,279 bytes, a Namecheap parked-domain lander.**
  - `rosecottage.ca` → **200, 23,381 bytes of genuine content — for a bed-and-breakfast in Valemount, BRITISH COLUMBIA.**
  - `thewillow.ca` → **200, 20,966 bytes — an apartment building in New Glasgow, NOVA SCOTIA.**
  - `braininjuryniagara.ca` → **200, but 301s to `ladassociates.ca`**, an unrelated business.
  **Every one of these would have passed a status-code check.** Three of the four are the namesake trap the brief warns about, and they are exactly why "append Ontario" matters — except these were *domain probes*, where you cannot append anything. **The only defence is reading the body.**
- **`brocku.ca` 403s to curl** on `/goodman/snap` and `/snap`; via `r.jina.ai` both resolve to a genuine **Brock 404 page** ("Sorry, we could not find the page… Return to the Goodman School of Business") — so it is a **real 404, not a bot-block**. SNAP is somewhere else on brocku.ca and I did not find it.
- **`wellspringniagara.ca` 403** → redirects to `wellspring.ca/niagara` which **also 403s**. Two failures at the same origin: per the brief, **recording this as datacentre-egress bot-blocking, not as a dead organisation.**
- **`parasportontario.ca` returned HTTP 406 with a 99 KB body** — a WAF content-negotiation rejection, i.e. bot-blocking. Not dead.
- **`biana.ca` 403** — and it is **not** the Niagara body anyway. `bianiagara.org` is.
- ⚠ **`fasdontario.ca` is serving injected casino/gambling spam links** (~20 of them: `bdmbet-casino.net`, `bitstarzcasinoaustralia.net`, `chumbacasinocanada.net`, …) alongside genuine FASD ONE content. **DSBN links this site as a special-education community partner.** The FASD content still reads correctly, so I used it — but **do not store `fasdontario.ca` as a family-facing URL.**
- **`ugrep` (this environment's `grep`) fails with "exceeds complexity limits" on `grep -o` patterns containing `.\{0,140\}` against UTF-8 CSVs.** It aborts with an error that reads like a match failure. **Worked around** with `grep -in … | cut -c1-260` and with Python. Anyone doing `grep -o` context extraction against `data/*.csv` will hit this.
- **NXDOMAIN (curl exit 6 / code 000, zero bytes)** on: `willowartscommunity.ca`, `willowarts.ca`, `www.willowartscommunity.com`, `willowcommunity.ca`, `horsecentsforkids.ca`, `horsecentsforkids.com`, `www.horsecents.ca`, `mcnallyhouse.ca`, `mcnallyhousehospice.ca`, `attachmentandtraumatreatmentcentreforhealing.com`, `niagarafoundation.ca`, `www.fandcs.org`, `niagarafasd.ca`, `www.niagarafasdcoalition.ca`, `fasdniagara.ca`, `niagarafasdcoalition.com`, `personcentredcare.ca` (**British spelling — the real site is `personcenteredcare.ca`**), `pccniagara.ca`. **Per the brief, a failed domain probe should have been followed by a REGISTRY (CanadaHelps/CRA), not more domain probes. I did more domain probes. That is my clearest process miss and it is why five leads stayed leads.**
- **`pccn.ca` 200s and is a real disability agency — the *Peel* Crisis Capacity Network.** Not Niagara. Another near-miss caught only by reading the body.
- **`aoniagara.campbrainregistration.com` 200s with a JS-only shell** — Autism Ontario Niagara's fees and session dates are behind it and I did not get them.

## Verified absences (with grain, method and source)

1. **`data.ontario.ca` carries NO Ontario Trillium Foundation grants dataset.**
   **Grain:** the whole CKAN catalogue. **Method:** `package_search?q=trillium&rows=20` — returns `count: 18`, and **all 18 are enumerated and read**: Trillium Student Information Management System, OTF Grants for *heritage properties* (0 resources), Trillium Drug Program processing times, households enrolled in the Trillium Drug Program, six Trillium **Gift of Life Network** datasets, the Trillium textbook list, trust income allocations, OLG profits, two Ontario Drug Benefit datasets, Benefit Program Client Services, Youth Opportunities Fund recipients 2013-16. **None is an OTF grants file.** **Source:** data.ontario.ca CKAN API. This refutes the premise in my own task brief and saves the next agent the hunt. (The one near-miss, *Youth Opportunities Fund recipients 2013-16*, is OTF money but a decade stale and superseded by the live `grants-awarded` view.)
2. **The Niagara Community Foundation publishes NO disability-specific or accessibility field-of-interest fund.**
   **Grain:** the complete `/site/fund-list` endowment list plus all 34 sitemap-enumerated `/site/funds/*` pages. **Method:** full read of the fund list; its own legend defines the four fund types. **Source:** `niagaracommunityfoundation.org/site/fund-list`. Field-of-interest funds exist (Ann Fast, Anna Angelone, Arthur Dalfen, Bowman Family, Bread & Roses, Children & Youth Fund for Niagara, Christopher John Slater, Barbara Gale Seniors & Youth, …) but **none is named for disability**, and the field-of-interest designations are not published per fund. ⚠ **This is an absence about the FUND STRUCTURE, not about disability grantmaking** — NCF demonstrably funds disability heavily through its *discretionary* programs, and the grantee table proves it. My task brief asked me to "look for a disability/accessibility fund"; there is not one.
3. **The Niagara Catholic DSB's SEAC roster has not been updated for 2025-26 or 2026-27.**
   **Grain:** both of that board's SEAC pages (`/parents/…` and `/board/meetings/…`). **Method:** loaded both, read the flattened text past the mega-menu. **Source:** `niagaracatholic.ca`. The page states its own vintage: "**for the 2024-2025 school year**." **This is an absence of currency, not of the committee** — the committee exists and meets; the published roster is two years stale. DSBN's 2026-27 plan is the current artifact.
4. **The Niagara FASD Coalition has no first-party web presence.**
   **Grain:** four constructed domains plus the two provincial FASD registers. **Method:** DNS probe (all NXDOMAIN), plus `fasdinfotsaf.ca` (both candidate paths **404**) and `fasdontario.ca` (which lists it, under a *different name*, with only an email). **Source:** as listed. ⚠ **Weak absence** — I did not check CanadaHelps/CRA or the Wayback CDX, and `fasdniagara.com` is reported *expired*, which suggests it once did.

## ⚠ Recall loss I am NOT absorbing

The 211 family is off-limits, and **this modality feels that loss more than most.** My leg is
funder-record discovery, and the funder record is precisely where "the hook exists only in the
FUNDER's record" bodies live — the brief measures that at **37% in one area and 76% in another**.
For five of my leads (Willow Arts, Horse Cents, McNally House, Rose Cottage / West Niagara
Palliative, Niagara Foundation for Family & Children's Services) **a community index would have
handed me the address, phone, hours, fees and eligibility in one record each**, and every one of
them is stuck at "funder says it exists and serves disabled Niagarans, I cannot find its front
door." I got a first-party surface for six bodies and failed on five. **That 6:5 ratio is the
measured cost of the 211 stop on this modality, in this area.** The replacement that would actually
have closed it is **CanadaHelps / the CRA charity register**, which I did not use.

Separately: **two of my own candidates are below the six-test bar and I have said so in the block
rather than quietly promoting them** (Willow Arts, Horse Cents). This modality was measured at 32%
precision. Filtering my own output is the job.

## What I would do first with more time, in order

1. **CanadaHelps / CRA charity register** on the five domain-less leads. Cheapest, highest yield, converts leads to candidates.
2. **DSBN's Parent/Guardian Guide to Special Education 2026-27 PDF** — the plan says it contains "lists of local associations **eligible** to be on SEAC," i.e. **a longer roster than the twelve seated**. This is the single highest-value unopened document in my sweep.
3. **Municipal community-grant grantee lists** (Niagara Falls, St. Catharines, Welland) via the eSCRIBE **POST** full-text search. Untouched, and it is where council report attachments name every funded group.
4. **Conseil scolaire Viamonde and CSC MonAvenir SEACs.** Both boards serve Niagara; both must seat one; neither was swept.
5. **Jays Care Foundation** — named in my task, not swept.
6. **Brock SNAP** — a $32,500 adaptive-movement programme for "youth, teens and adults experiencing disability in the Niagara Region", and I could not find its page.
