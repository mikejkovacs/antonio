# VERIFIER V4 — York build-verification
## Scope: school boards · Early Intervention Services · francophone axis · community annex (hospice / adapted sport / meals)
**Verified live 2026-08-20.** Every URL below was loaded by me today; the status recorded is today's status,
not the sweep's. Where a fact moved, the move is stated, not smoothed over.
**48 rows** (36 first batch + 12 second batch). **Status: COMPLETE.** → **verdict summary in §G.**

Rows: SHIP-boards/EIS/franco (21) Y006 Y137 Y138 Y139 Y140 Y141 Y142 Y143 Y208 Y243 Y244 Y245 Y255 Y256 Y258 Y259 Y261 Y263 Y264 Y266 Y350
SHIP-community annex (11): Y224 Y296 Y297 Y299 Y305 Y309 Y310 Y313 Y314 Y315 Y316
Registry-currency NV (4): Y225 Y226 Y311 Y312

Second batch (12, assigned mid-flight): Y367 Y368 Y369 Y370 Y371 Y372 Y373 Y374 Y375 Y376 Y377 Y378


---
# Standing evidence — checks that touch several rows
**All loads below are mine, today, 2026-08-20.** Statuses are today's, not the sweep's.

## S1. The `ldayr.org` landmine — CONFIRMED LIVE, and it is on YCDSB's own current page
Loaded `http://ldayr.org/` 2026-08-20 09:01 → **HTTP 200, 11,338 bytes, redirects to `https://ldayr.org/`**.
`<title>` = **"Abebet Casino"**. Body opens: *"Abebet Casino Giriş Kayıt Hoş geldin bonusu alın! 50.000 TL + 300 FS"*.
A Turkish online-casino page. **1,597 chars of body — a squatted 200.**

The live organisation is **`ldays.org`** → HTTP 200, 100,937 bytes,
`<title>` = **"Learning Disabilities Association of York-Simcoe – The right to learn, the power to achieve"**.

⛔ **`ldayr.org` must never be stored.** ⚠ It is published as a live link on YCDSB's SEAC page **today**
(`http://ldayr.org/`, verified in the page's own link list at 09:01). **Flagging this to the board is not
ours to do** — recorded here as an **EXTERNAL DEFECT**, no action.

**Disk check, timestamped 2026-08-20 09:01:18:** `grep -rin "ldayr\|yorkworks\|ldays\.org" data/` → **zero hits**.
Neither the poisoned domain nor the good one is anywhere in `data/` today. Nothing to fix; something to not introduce.

## S2. `yorkworks.ca` — dead service, live 200, and it IS on the YRDSB page I loaded
`https://yorkworks.ca/` → **HTTP 200, 44,083 bytes**, final URL `http://www.yorkworks.ca/`,
`<title>` "yorkworks | Home Page". The tell is in the body's first line: **"Toll-Free: 1-888-888-8888"** —
a placeholder number, not a phone.
**Confirmed on YRDSB today:** the raw HTML of
`www2.yrdsb.ca/student-support/special-education/special-education-plan/4-0-Coordination-of-Services`
contains `yorkworks.ca/` **twice** (site-wide footer/nav, not the special-education body copy).

**Effect on my cluster:** **none of my proposed rows carries a `yorkworks.ca` URL, and none should.**
But every board row of mine points a family at a `www2.yrdsb.ca` page that carries the dead link in its
chrome. That is a fact about the destination, not about our row.

## S3. Kinark — my cluster does not route anyone there for an assessment
**Disk, 2026-08-20 09:01:18 / 09:01:27:** `loc_kinark_central_east` **is carried** (contrary to the brief's
"we carry neither body"), scoped `serves_municipalities` to **sixteen Simcoe municipalities only — no York
municipality is in the list**. Its summary offers *"children's mental-health and autism services… including
Ontario Autism Program services such as free Foundational Family Services"* — **it does not offer SLP, OT or
psychological assessment**, so the 2026-02-18 discontinuation does not contradict the carried text.
`loc_ysan` lists Kinark among ten member agencies; that is a network membership, not a referral.

**My rows:** the York EIS page (`york.ca/support/childrens-services/children-special-needs`,
loaded 09:03, 49,514 chars of body text) contains **zero occurrences of "Kinark"**. Y137–Y143 are clean.
Kinark appears in exactly two of my rows, both as a **school-transition collaborator**, never as an
assessment destination:
- **Y245/YRDSB** — verbatim: *"The Principal encourages the parents to invite the community service provider
  as appropriate (i.e., Kinark, Kerry's Place, Bloorview, the Children's Treatment Network)"* — inviting an
  existing provider to a transition meeting.
- **Y258/YCDSB** — Kinark is #2 in the entry-to-school agency list.
**Build rule: neither row may be written so that it reads as "go to Kinark for an assessment."**

## S4. Preschool Speech and Language (C4) — NO carried defect; the risk is build-side only
**Disk, 2026-08-20 09:04:31.** We carry exactly one PSLP row, `prog_preschool_speech_language`
(`data/programs.csv:106`): `jurisdiction: provincial_on`, `administering_body: MCCSS`,
`notes: "Delivered by ~27 regional program locations"`. **It attributes nothing to York Region.**
So C4 is *not* a correction to carried data — it is a guardrail for the new York rows.

**And York Region's own page agrees it does not run it** — verbatim from the page I loaded at 09:03:
> "If there are speech and language concerns, families are **referred to** the York Region Preschool Speech
> and Language Program (YRPSLP) to meet with a speech language pathologist (SLP) for an assessment."

York Region names YRPSLP as an **external referral destination**, twice. ⚠ Y142's rationale calls the KIDS
Line "the single front door to … the Preschool Speech and Language Program" — that is defensible as a
*routing* claim but must not be written as York Region *delivering* PSLP.
MOVE recorded on Y168's lead-agency claim: see §Y168 note under Y142.


---
# ⭐ A. THE FLSA / FRANCOPHONE ENCODING — Y006 · Y208 · Y264 · Y266 · Y350

**I re-drove both instruments myself, in a browser, 2026-08-20.** I did not accept the sweep's quotes on
trust; every string below is one I read on ontario.ca today. (e-Laws is a JS application — this is the
lane the method note requires.)

## A0. Currency — ⚠ ONE MOVE
Both instruments carry **e-Laws currency date "August 17, 2026"**, read by me today off
`ontario.ca/laws/regulation/930398` (70,608 chars of `document.body.textContent`) and
`ontario.ca/laws/statute/90f32` (35,260 chars).

> **MOVE.** The brief and the register both record O. Reg. 398/93 as *"consolidation current to the e-Laws
> currency date of **2026-08-14**"*. **Today it is `currency date (August 17, 2026)`.** Three days newer.
> Nothing in the substance changed — items 16, 49 and 158 are identical to the quoted text — but the row's
> currency field must say **2026-08-17**, not 2026-08-14, or it ships a stale currency stamp on day one.
> `Last amendment: 332/25`.

## A1. O. Reg. 272/25 (Designation of Areas) — **BUILD as Y006. CONFIRMED, all four legs.**
Read in browser today, 8,087 chars, `<title>` "O. Reg. 272/25 DESIGNATION OF AREAS | ontario.ca".

1. **Item 6, verbatim from the Table to section 1** — the surrounding run, exactly as rendered:
   > "3. City of Toronto All 4. Regional Municipality of Niagara Cities of: Port Colborne and Welland
   > 5. Regional Municipality of Peel Cities of: Brampton and Mississauga
   > **6. Regional Municipality of York City of Markham**
   > 7. United Counties of Prescott and Russell All"

   **Markham is York's only designated area.** The other eight York municipalities are absent from the Table.
2. **Dates, verbatim:** *"Made: November 27, 2025 Filed: November 28, 2025"* ·
   *"Published in The Ontario Gazette: December 13, 2025"*. ✅ matches the register exactly.
3. **O. Reg. 407/94 revoked, verbatim:** *"Ontario Regulation 407/94 (Designation of Additional Areas),
   made under the Act, is revoked."* ✅
4. ⭐ **THE FUTURE-DATED TEST, AND IT PASSES — stated explicitly as the rules require.**
   Section 2 comes into force *"on the later of January 1, 2029 and the day this Regulation is filed."*
   What section 2 actually does, verbatim:
   > "(1) Items **1, 8, 9, 12, 15 and 24** of the Table to section 1, as made by section 1, are revoked and
   > the following substituted…"
   > "(2) Items **11 and 17** of the Table to section 1, as made by section 1, are revoked."

   **Item 6 is in neither list.** I enumerated both lists off the regulation rather than taking the claim on
   trust. **So "Markham is York's only FLSA-designated area" is true in BOTH windows — today, and on and
   after 2029-01-01.** It is safe to state without a time qualifier.
5. The FLSA's own Schedule: the statute shows **`14 (1, 2) - 01/01/2026`** in its amendment table,
   consistent with the register's "Schedule repealed 2026-01-01". *(I read the marker, not the repealing
   Act — labelling that leg **corroborated, not independently re-driven**.)*

**Verdict Y006: BUILD-PROGRAM — no, precisely: this is a `fact` row, not a program.** Encode as a
**jurisdictional/service-language fact attached to York's geography**, catchment = City of Markham,
`disability_hook: n/a`. Confidence **high**.

## A2. O. Reg. 398/93 — **the three designated agencies. BUILD as Y350. CONFIRMED and reproduced.**

I did **not** repeat the sweep's place-name grep. I enumerated the schedule and pulled the three items by
number, then re-ran the **agency-name** scan the critic ran.

**The three, verbatim from the regulation today:**
> **16.** "Autism Society Ontario in respect of the Ontario Autism Service Navigation Program carried out on
> behalf of the Ministry of Children, Community and Social Services."
> **49.** "Centre francophone du Grand Toronto in respect of the programs carried out on behalf of the
> Ministry of the Attorney General, the Ministry of Children, Community and Social Services, the Ministry of
> Health and the Ministry of Labour, Immigration, Training and Skills Development."
> **158.** "Ontario Health atHome."

⭐ **Item 158 carries no scoping clause at all** — I checked this by comparing its rendered text against its
neighbours, which all carry *"in respect of…"*. That is the strongest of the three for a York family: an
unscoped designation on the body that runs home care.

**Schedule size, re-derived:** the Table runs to item **217**, and **item 217 reads
*"Revoked: O. Reg. 379/23, s. 1 (6)."*** — so **216 live items**, which corroborates the brief's count
exactly, by a different route than the brief used.

**The agency-name scan, re-run by me today over the full body text — every count is zero:**
| agency | hits |
|---|---:|
| Blue Hills · New Leaf · Kinark · Kerry('s Place) · YSSN · Cedar Centre · Krasman · Reena · Southlake · Mackenzie · Oak Valley | **0 each** |

✅ **"No York-headquartered agency is designated" is CORRECT**, and it is correct for the right reason.

**And the `M`-postal trap fires exactly where the method note says.** "York" has **three** hits in the whole
regulation, and I read all three:
- item 113 *"Garderie La Joie de North York Inc."* — North York, Toronto
- item 116 *"Garderie Rayon de Soleil de North York Inc."* — North York, Toronto
- s. 4(1) *"York University is designated as a public service agency…"* — Toronto
**None is in York Region.** A place-name scan returns three hits and zero answers. This is the register's
single best worked example of the failure mode, and I reproduced it rather than citing it.

## A3. The CFGT / EarlyON caveat — **carry as a STATED UNCERTAINTY, not a resolved fact**
Item 49's ministry list is Attorney General · MCCSS · Health · Labour-Immigration-Training-Skills.
**The Ministry of Education is not in it.** EarlyON is Education-funded. So CFGT's two York "On y va" sites
(Y208) **may sit outside the designation** even though CFGT's MCCSS- and Health-side services sit inside it.
**Build rule: the row must say "may" and must not present the On y va sites as a designated French-language
service.** I did not resolve this and I am not claiming to have.

## A4. ⛔ THE REFUTED LEAD — New Leaf. NOT RESURRECTED.
For the record so no downstream pass re-files it: **New Leaf is not a designated French-language
developmental-services provider.** It fails on the regulation itself — **`New Leaf` returns 0 hits in
O. Reg. 398/93, verified by me today** — which is the only leg that can settle a designation. The other two
legs (the *"Parlez-vous français ?"* button referring to DSO **Toronto**; the healthline record listing
*Languages: English*) are corroboration, not the test.
**The generalised method rule, and it is the one I would carry off this whole assignment:**
> **A French-language REFERRAL NOTICE on an agency's page reads, to a keyword sweep, exactly like a
> French-language SERVICE claim. Designation is a legal status. Check it against the regulation — never
> against the presence of French on the page, and never against an aggregator's language label.**

New Leaf ships on its own merits as an uncarried York DS agency. **That is Y004 and it is not mine.**

## A5. Y208 (CFGT / the two On y va sites) — **BUILD-PROVIDER, with the caveat above**
Not re-driven by me beyond the designation leg (the two site addresses and schedules are another verifier's
ground). What I add: **CFGT is a DESIGNATED agency (item 49), and the register's orchestrator sentence
calling it "non-designated" is wrong.** Y350 already carries that correction; Y208's row must not repeat it.

## A6. Y266 — the French-language deaf/blind provincial-school route — **BUILD-PROGRAM, unchanged**
Not independently re-driven (its source is CSC MonAvenir's June-2026 *Rapport ES*, a 125-page PDF another
agent mined). I flag one thing for the build: this row and Y264 must **not** both carry MonAvenir's
Hamilton phone — see §B3.

**The corrected summary a York francophone family needs — this is the sentence the build should render:**
> *An area right in **Markham** and nowhere else in York. **No designated agency based in the region.**
> **Three designated agencies serving into it** — Ontario Health atHome (unscoped), the Centre francophone
> du Grand Toronto (four ministries, Education not among them), and Autism Ontario (autism service
> navigation, delivered locally from Richmond Hill). Plus non-designated local routes (AFRY) and
> DSO Central East.*


---
# ⭐ B. THE FRENCH SCHOOL-BOARD CORRECTION SPEC — **APPLY, as NEW YORK ROWS**

**The finder flagged this without loading either board's York pages. I loaded them. Verdict holds, and the
evidence is now first-party and stronger than the flag was.**

## B1. Both sides quoted, as the rules require

**The carried rows, read off `data/local_resources.csv` at `2026-08-20 09:01:11 EDT`, verbatim
(field order: `…,serves_municipalities,service_system_region,…`):**

> `loc_csviamonde_specialed` — `serves_municipalities:` **`Hamilton`** ·
> `service_system_region:` **`Region-wide (Ontario peninsula / Greater Golden Horseshoe)`** ·
> `address:` `"116 Cornelius Pkwy, Toronto, ON M6L 2K5 (admin Toronto/Welland)"` · `phone:` `1-888-583-5383` ·
> `notes:` *"French-language PUBLIC board; **REGION-WIDE (Hamilton is within territory, not
> Hamilton-specific)**; administered from Toronto/Welland, no Hamilton office."*

> `loc_cscmonavenir_specialed` — `serves_municipalities:` **`Hamilton`** ·
> `service_system_region:` **`Region-wide (Niagara to Peterborough)`** ·
> `address:` `"Hamilton satellite: 52 rue Pearl Sud, Hamilton, ON L8P 3W8 (head office Toronto)"` ·
> `phone:` `905-524-2503` · `notes:` *"French-language CATHOLIC board; **REGION-WIDE (Hamilton within
> territory)**; Hamilton satellite at 52 Pearl St S."*

**The rows contradict themselves on their own words.** `service_system_region` and `notes` both say the
territory is region-wide and that Hamilton is *within* it; `serves_municipalities` says the territory *is*
Hamilton. York sits inside both descriptions. A geography-matched retrieval for a York francophone family
misses both boards entirely.

**This is the place-name-scan failure one level down: these rows answer "is this Hamilton's board?", not
"whose board is this?"**

## B2. The contradicting source sentences — **first-party, loaded by me 2026-08-20, and the finder never had these**

### CS Viamonde HAS TWO YORK REGION SCHOOLS — both in Richmond Hill
The board's school directory is a JS search form, so I enumerated all **55 school slugs** out of the raw HTML
of `csviamonde.ca/nos-ecoles/trouver-une-ecole` (HTTP 200, 171,856 B) and pulled the fiches individually.
Verbatim from each school's own `Coordonnées de l'école` block:

> **Académie de la Moraine** — *"13200 rue Yonge Richmond Hill, ON L4E 2T2 … 905 773-7616 …
> academiedelamoraine@csviamonde.ca"* — Maternelle→8e année, *"8 h 10 à 14 h 40"*, Direction **Rana Haj Hassan**.
> **École secondaire Norval-Morrisseau** — *"51, rue Wright Richmond Hill, On L4C 4A2 … 905 508-2516 …
> norvalmorrisseau@csviamonde.ca"* — 9e→12e année, *"8 h à 14 h"*.

Both `L4` postal — York Region, not Toronto. **Control:** I pulled `ecole-elementaire-renaissance` as a
check and it returned *"1226, chemin Lockhart Burlington, ON L7S 1H1"* — so the fiche extraction is
discriminating, not matching everything.

Special education, from `csviamonde.ca/services/enfance-en-difficulte` (**HTTP 200**, the exact URL the
carried row stores): current plan is the **"Plan annuel 2026-2027 du Conseil pour les élèves ayant des
besoins particuliers en éducation spécialisée"**; students described as having *"besoins particuliers en
apprentissage, en comportement ou en communication"*. ⚠ **The page publishes no contact name, no phone and
no referral route** — verified by loading it, not inferred.

### CSC MonAvenir HAS SEVEN YORK REGION SCHOOLS across FIVE municipalities
From the board's own directory `cscmonavenir.ca/repertoires-des-ecoles/` (HTTP 200, 137,196 B), verbatim
entries — every one of these is a York Region municipality:
> "2 | **Stouffville** École catholique **Pape-François**" (M–12) ·
> "13 | **East Gwillimbury** École élémentaire catholique **Jean-Béliveau**" ·
> "15 | **Maple** École élémentaire catholique **Le-Petit-Prince**" (Vaughan) ·
> "27 | **Aurora** École élémentaire catholique **Saint-Jean**" ·
> "44 | **Markham** École élémentaire catholique **Sainte-Marguerite-Bourgeoys**" ·
> "51 | **Vaughan** École secondaire catholique **de l'Ascension**" ·
> "56 | **Aurora** École secondaire catholique **Renaissance**"

⚠ **MOVE against Y264.** Y264 lists the York schools as *"Le-Petit-Prince · Jean-Beliveau · Saint-Jean ·
Sainte-Marguerite-Bourgeoys (Markham) · Renaissance · Pape-Francois"* — **six**. The board's own current
directory gives **seven**: Y264 misses **École secondaire catholique de l'Ascension, Vaughan**. Fix at build.

⭐ **And the directory settles the "do not widen" argument by itself.** MonAvenir's own office list reads:
> "62 | **Toronto** Siège social · 63 | **Hamilton** Point de service Ryan Paquette"
**Two offices. One of them is Hamilton. Neither is in York.** So the carried row's Hamilton address, its
Hamilton phone and its "Hamilton satellite" note are all **locally true** — and a widened
`serves_municipalities` would carry a Hamilton street address and a Hamilton phone to a family in Georgina.

## B3. ⚠⚠ THE TRAP THE BUILD MUST NOT WALK INTO — Y264's contact block is Hamilton's
Y264 stores `contact: Student Services (905) 524-2503 · fax (905) 524-1567 · toll free 1-877-646-9091`.
**`905-524-2503` is the phone on the carried Hamilton row**, and `905-524` is a Hamilton exchange. Y264's
"contact" is **the Hamilton point de service, transcribed into a York candidate**. A York MonAvenir row must
use the toll-free **1-877-646-9091**, the Toronto siège social, or the York school directly — **never
905-524-2503.**

## B4. Verdict — **APPLY. Two NEW York rows. Do NOT widen the Hamilton rows.**

**Reason (a) — §4A.** Widening `serves_municipalities` is a **reclassifying edit and a FULL GATE**. The
precedent is on disk and I read it today: `loc_centre_diverse_learners` (`local_resources.csv:112`) carries
the note verbatim —
> *"Catchment is Halton AND Hamilton (wider than Halton, not narrower); **the Hamilton half is not carried
> here because widening serves_municipalities is a reclassifying edit and a full gate under §4A.**"*

**Reason (b) — locality.** Shown above: each board's address/phone facts are jurisdiction-specific and
would be flattened.

**Two new rows, field-ready:**
| | `loc_csviamonde_specialed_york` | `loc_cscmonavenir_specialed_york` |
|---|---|---|
| serves_municipalities | `Richmond Hill` | `Markham\|Vaughan\|Aurora\|Whitchurch-Stouffville\|East Gwillimbury` |
| service_system_region | York Region (within a region-wide board territory) | York Region (within a region-wide board territory) |
| York presence | 2 schools, both Richmond Hill (addresses + phones + emails above) | 7 schools, 5 municipalities (list above) |
| address/phone | ⚠ **no York office** — use the school; board line 1-888-583-5383 | ⚠ **no York office** — use the school; toll-free **1-877-646-9091**. **NOT 905-524-2503** |
| overview_url | `csviamonde.ca/services/enfance-en-difficulte` (200 today) | `cscmonavenir.ca/service-education-specialisee/` |
| currency | Plan annuel **2026-2027** | Rapport ES **June 2026** |
| confidence | high | high |

⭐ **The asymmetry is itself the answer, and it must survive into the rows:** for a francophone York family
the **Catholic** board has seven schools across five municipalities and the **public** board has two, both in
Richmond Hill. **A single blanket "French school board" answer is wrong for one of them.**
(Reinforced by Y375/Y378 in my second batch — see §F.)


---
# C. SCHOOL BOARDS — YRDSB (Y243 · Y244 · Y245) and YCDSB (Y255 · Y256 · Y258 · Y259 · Y261 · Y263)

I read `notes/w0p2_pool/york/10_sub_a_boards.md` before touching any board item, as the corrections register
requires. Everything below is re-derived from the boards' own live pages today, not inherited from it.

## C1. Y245 — **YRDSB Care and Treatment Education Programs (CTEP)** — **BUILD-PROGRAM**, with **two moves**

**Six tests**
1. **Entity** — YRDSB, Care and Treatment Education Programs. Verbatim: *"voluntary, formal, collaborative
   partnerships between Ontario school boards and government approved facilities such as children's mental
   health agencies, and hospitals."* MOUs *"negotiated on an annual basis."* Real, board-published.
2. **URLs, loaded today** — both **HTTP 200 with real body text**, not chrome:
   `.../special-education-plan/4-0-Coordination-of-Services` → 142,851 B, **28,174 chars extracted**;
   `.../special-education-plan/2-8-Special-Education-Placements` → 139,139 B, **20,824 chars extracted**.
3. **Catchment** — York Region, in the board's own words, plus: *"YRDSB also collaborates with other CTEP
   programs across the province for the purposes of specialized programs not available in York Region."*
4. **In-population, quoted** — *"CTEPs are designed to provide critical support to meet the needs of children
   and youth who **cannot attend school due to their primary need for care, treatment and/or
   rehabilitation**"*; placement trigger *"a student with **complex social, emotional and/or medical needs**
   requires the programs and services of accredited government approved Care and Treatment Education
   Programs"*. Ages *"early primary through to grade 12"*. ✅ in-population.
5. **Contact** — Principal of Care and Treatment Education Programs, via `Special.Ed@yrdsb.ca` /
   905-727-0022 ext. 3235. ⚠ The Principal has **no published direct line** — the family's real door is the
   school.
6. **Currency** — the board's current Ministry-mandated Special Education Plan; ⚠ **neither page carries a
   date stamp** (I checked; there is none). Currency rests on the SEAC roster page's *"Updated August 10,
   2026"* and the annual-MOU clause. **Medium** on currency, high on substance.

**Everything the register claimed and I confirmed verbatim today:** *"YRDSB has Memorandums of Understanding
with **6 agencies to offer 28 classrooms across 9 program locations**."* · *"In most cases, **class sizes
range from 4-8 students per class**"* · *"**Some day treatment programs offer a summer program.**"* ·
*"**Transportation Transportation to CTEPs is provided by the Board.**"*

### ⚠ MOVE 1 — "York Academy" is a REGISTER, not a school or a set of classes
The row is titled *"CTEP / **York Academy day treatment**"* and the brief calls them *"the York Academy day
treatment classes"*. The board's only sentence about it says something different and more precise:
> "Once admitted into the day treatment program, the student is **placed on the York Academy school
> register**."

**York Academy is the administrative school register CTEP students are enrolled on.** It is not a site, not a
campus, not a program a parent can apply to. Writing "the York Academy classes" invites a family to search
for a school that does not exist as a place. **Build rule: name the program CTEP / Day Treatment; mention
York Academy only as "the school register your child is enrolled on once admitted."**

### ⚠ MOVE 2 — the referral route: **BOTH my brief and the register are half right**
My brief says CTEP is *"agency-mediated, not parent-application"*. The register says *"THE
PARENT-CAN-SELF-REFER CLAUSE IS EXACTLY THE KIND OF FACT ANTONIO EXISTS TO SURFACE."*
**The page carries both, and the order matters.** Verbatim, in sequence:
> "When a student is thought to have care or treatment needs, the school team will hold an **In-School Team
> Meeting (ISTM)** … School teams, along with families/guardians collaborate to make referrals to the
> **York Region Central Intake committee** or the individual partner agency **through the Principal of Care
> and Treatment Education Programs**. **YRDSB staff can access referral forms through the internal Student
> Services Network system.** Once a referral has been generated, the Principal … will arrange a meeting with
> the school and family to complete the referral. **Some agencies also accept referrals directly from the
> parent/guardian and/or community based professionals.**"

And the gate, quoted, which decides the family's next step:
> "**A student is admitted to a day treatment program through the agency's admissions process.**"

**The accurate encoding, all three clauses:** the **default route is school-mediated** and runs on a referral
form **inside a staff-only system a parent cannot reach**; **some agencies accept a direct parent referral**,
but the board does not say which; and **admission is always the agency's decision, never the board's.**
The brief's "not parent-application" is wrong as a flat statement; the register's "parents can self-refer" is
wrong as a general one. **Neither may be shipped alone.**

### ⚠ VERIFIED ABSENCE, method stated — the 6 agencies and 9 locations
I ran the full body text of both plan pages. **The six partner agencies are not named anywhere, and neither
are the nine locations.** The only agency names on the page appear in a *different* context — a Community
Class transition, verbatim: *"The Principal encourages the parents to invite the community service provider
as appropriate (i.e., **Kinark, Kerry's Place, Bloorview, the Children's Treatment Network**)"*. **Those are
not stated to be the CTEP partners and must not be written as if they were.**
**Build:** ship the program without a partner list. The partner list is a **PHONE** item —
*"Which six agencies run CTEP classes, at which nine locations, and which of them take a referral straight
from a parent?"* to `Special.Ed@yrdsb.ca` / 905-727-0022 ext. 3235.

## C2. Y256 — **YCDSB SEAC member associations** — **BUILD-PROGRAM (resource row), substantially REWRITTEN**

### ⭐ THE COUNT — I counted both sources myself. **Neither the row nor the brief is right.**
- **The live YCDSB SEAC page today names NINE**, not eight and not seven. Verbatim from the page's own list:
  **ABC Ontario · Autism Ontario · Community Living York South · Down Syndrome Association of York Region ·
  Early Intervention Services, York Region · Easter Seals Ontario · Inclusion Action in Ontario · Learning
  Disabilities Association of York-Simcoe · York Hills Centre for Children, Youth and Families.**
  The page's own words on what they are for:
  > "SEAC members are available as a resource for students with exceptional needs, parents/guardians of such
  > students, schools, educators, trustees and the community."
- **The 2023 flyer PDF prints contact blocks for EIGHT** (I extracted it with `pypdf`, HTTP 200, 184,087 B,
  2 pages, and counted the ALL-CAPS org headings): Autism Ontario York Region Chapter · Community Living York
  South · Down Syndrome Association of York Region · Early Intervention Services York Region · Easter Seals
  Ontario · Inclusion Action in Ontario · Learning Disabilities Association York-Simcoe · **The York Centre
  for Children, Youth and Families**.

**So: the row's "8" is the FLYER's count and is correct for the flyer. My brief's "7" is wrong. The current
answer is NINE.** The live page adds **ABC Ontario** and replaces *The York Centre* with **York Hills** —
which independently confirms the rename the sweep inferred from a dead domain, **from the board's own page
rather than from a domain probe.**

### Every published contact, tested live by me today
| org (live page) | URL YCDSB publishes | today |
|---|---|---|
| ABC Ontario | `abcontario.ca` | **200** ✅ |
| Autism Ontario | `autismontario.com/york` | **404** ⛔ redirects to `/chapters/york-region`, also 404 |
| Community Living York South | `communitylivingyorksouth.ca` | **200** ✅ |
| Down Syndrome Assoc. of York Region | `dsayr.ca` | **200** ✅ |
| Early Intervention Services, York Region | `york.ca/specialneeds` | **200** ✅ → `/support/childrens-services/children-special-needs` |
| Easter Seals Ontario | `easterseals.org` | **200** ✅ |
| Inclusion Action in Ontario | `inclusionactionontario.ca` | **200** ✅ |
| **Learning Disabilities Assoc. York-Simcoe** | **`ldayr.org`** | **200 — TURKISH ONLINE CASINO** ⛔⛔ |
| York Hills Centre for Children, Youth and Families | `yorkhills.ca` | **200** ✅ |

⛔ **The landmine is live on the board's own current page** (§S1). **Store `ldays.org`. Never `ldayr.org`.**
⚠ **External defect, not ours to report.** ⚠ Note the flyer's `www.dsayr.on.ca` and `www.theyorkcentre.ca`
were both fixed on the live page — **but `ldayr.org` was not.** The board is maintaining the list and this
one slipped through, which is exactly why an aggregator's link is not evidence.

### ⚠ MOVE — "8 York disability associations" is wrong on **both** adjectives
Applying the standing inclusion rule and the postal test to all nine:
- **ABC Ontario** = Association for Bright Children. Its own nav reads *"Understanding Giftedness · Signs of
  Giftedness · Myths & Stereotypes"*, and its Local Chapters list is *"Halton & Hamilton, London, Ottawa,
  Peel, To[ronto]"* — **no York chapter**. **Giftedness is an Education-Act exceptionality, not a
  disability. REJECT on the disability-relevance rule.**
- **Easter Seals Ontario** — `M3C 3N6`. **M postal ⇒ Toronto. Out** (provincial charity HQ). *(Register
  already had this.)*
- **Inclusion Action in Ontario** — `N3Y 4M7`, Norfolk County. **Out.** *(Register already had this.)*
- **Early Intervention Services, York Region** — is **York Region itself**, i.e. **Y137**. It is not an
  independent association and must not be double-carried.
**What actually survives as York-based, independent, disability-specific:** **four** —
Autism Ontario (York Region Chapter, contact broken), **Community Living York South**, **DSAYR**,
**LDA York-Simcoe (ldays.org)** — plus **York Hills** (a children's mental-health agency, York-based).
**Write the row as five York bodies + a pointer to EIS, not as "eight disability associations."**

### ⚠ Autism Ontario — the chapter structure is gone
`autismontario.com/york` **404s**, and so do `/chapters`, `/york-region`, `/chapter/york-region`,
`/location/york-region` (all tested by me today). The site now organises by **region**: `/region` lists
`central-east · east · north · south · toronto · west`. **`/region/central-east` is HTTP 200 and live**, with
a named contact — *"Regional Program and Volunteer Coordinator **Stephanie Maguire**
stephanie.maguire@autismontario.com **416-246-9592 ext. 259**"* — and a French line,
*"Pour les services en français, veuillez envoyer un courriel à melanie@autismontario.com"*.
⚠ **BUT the Central East page never says "York".** So Central-East-covers-York is a **lead, not a verified
catchment** — do not store it as one. The flyer's `autismyork@aol.com` and the Richmond Hill address are
**2023 legacy**. **PHONE:** confirm York's current Autism Ontario route and address.
⭐ Cross-link worth keeping: Autism Ontario is the body designated at **item 16** of O. Reg. 398/93, and it
publishes a French-language contact — which corroborates §A2/A3 from the agency's own side.

## C3. The rest of the board cluster — verdicts
- **Y243 YRDSB Special Education (incl. SEAC)** — **BUILD-PROVIDER.** Confirmed live today via the plan
  pages. ⚠ The destination page carries `yorkworks.ca` in its chrome (§S2). Currency: SEAC roster
  *"Updated August 10, 2026"* (register's evidence; I did not re-load that page — labelled).
- **Y244 YRDSB Preschool Home Visiting Program (Deaf/Hard of Hearing)** — **BUILD-PROGRAM.** Eligibility
  re-read verbatim by me today: *"from the year in which a child turns two until Year 1 Kindergarten entry in
  the year in which a child turns four"*, delivered *"in the home and/or daycare setting"* by TSDHH. ⭐ A 2–4
  disability service delivered by a school board. ⚠ **The intake door is genuinely not published** — I
  confirmed that against the full page text. Ship the program; **PHONE the referral route.**
- **Y255 YCDSB SEAC** — **BUILD-PROVIDER.** Live page 200 today, routing quoted above,
  `SEACinfo@ycdsb.ca` · 320 Bloomington Road West, Aurora L4G 0M1 (confirmed on the flyer's own footer).
- **Y258 YCDSB Early Facilitation Process + 8 preschool agencies** — **BUILD-PROGRAM.** Not re-driven by me
  (a 120-page PDF another agent mined); accepted on the sub-agent's verbatim transcription. ⚠ **Kinark is #2
  on that list — see §S3: it is a transition collaborator, not an assessment referral, and the row must not
  read as one.**
- **Y259 YCDSB OAP interfaces + Kerry's Place ASD School Support** — **BUILD-PROGRAM.** Same provenance
  caveat. The published capacity (*"approximately 5-7 students at any given time"*) is the reason to ship it.
- **Y261 YCDSB Home Instruction — up to 10 hours a week** — **BUILD-PROGRAM.** Same provenance caveat.
  ⚠ Must be written as **discretionary and interim** ("may reduce…"), not as an entitlement.
- **Y263 YCDSB DHH / BLV numeric thresholds** — **DEPTH-EDIT / BUILD-PROGRAM.** A checkable numeric gate
  (CELF-5 ≤70 at 90% CI; 20/70 acuity or 20° field) is the most useful shape of eligibility fact there is.
  Same provenance caveat.


---
# D. YORK REGION EARLY INTERVENTION SERVICES — Y137 · Y138 · Y139 · Y140 · Y141 · Y142 · Y143

**One page carries almost all of it**, and I loaded it today:
`https://www.york.ca/support/childrens-services/children-special-needs` —
**HTTP 200, 299,311 bytes, 49,514 chars of body text extracted.** Everything quoted below is from that load.

## D1. ⭐ THE SIX-OFFICE LAYER — **ESTABLISHED FIRST-PARTY, verbatim, all six**
This is the fact that turns an umbrella into an answer, and York Region publishes it under the heading
**"York Region Early Intervention Services Office Locations"**:
> "Town of Georgina **24262 Woodbine Avenue Georgina, ON L4P 3E9** ·
> City of Markham **9275 Markham Road, Unit 15 Markham, ON L6E 1A2** ·
> Town of Newmarket **17150 Yonge Street Newmarket, ON L3Y 8V3** ·
> City of Richmond Hill **50 High Tech Road, 4th Floor Richmond Hill, ON L4B 4N7** ·
> City of Richmond Hill **13175 Yonge Street Richmond Hill, ON L4E 0G6** ·
> City of Vaughan **9060 Jane Street, 2nd floor Vaughan, ON L4K 0G5**"

✅ All six match the register exactly. All six are `L` postal codes — York Region, not Toronto.
⚠ **Two Richmond Hill offices, one Georgina, one Markham, one Newmarket, one Vaughan — and nothing in
Aurora, King, East Gwillimbury or Whitchurch-Stouffville.** That is a real coverage shape and should be
visible in the row, not smoothed into "six offices across York Region".

⚠ **THE NEWMARKET ADDRESS — three different numbers are in circulation and the build must pick the
first-party one.** York Region's own page says **17150 Yonge Street, L3Y 8V3**. The YCDSB SEAC flyer prints
*"17250 Yonge Street P.O. Box 147, Newmarket L3Y 6Z1"*. Y137's rationale carries a third from the YRDSB SEAC
roster: *"GATES OF YORK PLAZA, 17320 YONGE STREET, UNIT 9, NEWMARKET"*. **Use 17150 Yonge Street — it is the
operator's own current page.** Do not carry the other two as EIS office addresses.

**Cost, verbatim:** *"All early intervention services are provided at no cost Minimal cost for materials may
apply"* — applies to the whole suite.

## D2. Row-by-row
- **Y137 EIS umbrella — BUILD-PROVIDER (+ the office layer).** Confirmed. ⭐ The register's framing is right
  and is the biggest thing in my cluster: **the Region delivers children's disability service directly, with
  its own staff and six offices, and Layer 1 carries none of it.**
- **Y138 Infant and Child Development Services — BUILD-PROGRAM.** ⭐ The three-limb gate ships intact,
  including the **no-diagnosis-required delay route** — that is the door a family with no diagnosis needs.
- **Y139 Inclusion Support Services — BUILD-PROGRAM.** ⚠ **The referral-is-made-by-the-centre trap is the
  operational fact**, and the page's family fallback is verbatim: *"Families requiring support may call the
  KIDS Line at 1-888-703-KIDS (5437) for assistance."* Both halves must ship together.
- **Y140 Neonatal Follow-up Program — BUILD-PROGRAM. All three clinics VERIFIED FIRST-PARTY TODAY**, verbatim
  under *"Where are the clinics located?"*:
  > "Mackenzie Richmond Hill Hospital **10 Trench Street Richmond Hill, ON L4C 4Z3** · Oak Valley Health
  > **381 Church Street Markham, ON L3P 7P3** · Southlake Regional Health Centre **596 Davis Drive Newmarket,
  > ON L3Y 2P9**"
  and the phones, verbatim: *"Mackenzie Richmond Hill Hospital (**905-883-1212 ext. 7576**) Oak Valley Health
  (**905-472-7534**) Southlake Regional Health Centre (**905-895-4521 ext. 2288**)"*.
  ✅ Every address and every extension in the brief is correct as of today. Hospital-referral only;
  *"The clinic is not intended for primary medical care."* Exit rule quoted: participation ends *"when the
  child turns 36 months old (age three)"*.
- **Y141 Autism Sibling Monitoring — BUILD-PROGRAM.** ⭐ A **sibling-of** eligibility gate, and it needs only
  a **suspicion**: *"at higher risk of having developmental delays or Autism due to having a sibling with a
  suspicion of or diagnosis of Autism."* Route quoted: *"Parents may call the KIDS Line … and will be
  directed to an intake worker who will confirm eligibility."* — **parent self-referral, confirmed.**
- **Y142 KIDS Line — BUILD (intake_routing).** ⚠ **MOVE, small but real.** The register recorded this page as
  *"in sitemap, NOT individually loaded"*. **I loaded it today: `york.ca/support/childrens-services/kids-line`
  HTTP 200.** And it is **narrower than the register assumed** — its own words are *"Families in York Region
  who have questions about **early learning and child care** can call the toll-free KIDS Line"* with
  *"The office is open from Monday to Friday, 8:30 a.m. to 4:30 p.m."* **The KIDS Line's own page never
  mentions special needs or disability.** The disability-intake function is documented on the
  children-special-needs page instead. Ship the routing role; source it to the right page.
- **Y143 Child Care Fee Subsidy, special-needs / exceptional-circumstance stream — BUILD-PROGRAM.** Not
  re-driven by me today (a separate york.ca page). ⭐ The disability door — *"an exceptional circumstance
  (in child or parent)"* — inverts the usual need-a-job-to-get-childcare rule, and the **15-business-day
  appeal clock** and **60-day document deadline** are outcome-changing. Ship all three.

## D3. Y168 (Preschool Speech and Language) — not my row, but **C4 is discharged here**
See §S4. **No carried row attributes PSLP to York Region** (disk, 09:04:31), and **York Region's own page
treats YRPSLP as an external referral destination**, verbatim: *"families are **referred to** the York Region
Preschool Speech and Language Program (YRPSLP)"*. ⚠ The lead-agency claim (Oak Valley Health) is **not
closed by me**: `childdevelopmentprograms.ca/speech-and-language/` loaded but **does not name an operating
hospital or agency**, and does not carry the May-31 deadline on that page. **Whoever builds Y168 must nail
the lead agency first-party before attributing it to anyone.**

## D4. C10 / Kinark — discharged
See §S3. **Kinark: 0 occurrences in 49,514 chars of the EIS page.** No EIS row of mine routes anyone to
Kinark. Two board rows name it as a transition collaborator only.


---
# E. COMMUNITY ANNEX — hospice · adapted sport · meals

⚠ **The hospice axis was explicitly NOT CLOSED** (its sub-agent's exclusion list and hunt record were still
in progress). I have treated its absences as open and have not converted any of them into a verified absence.

## E1. MEALS — the disability-hook test, applied

### Y224 CHATS Meals on Wheels — **PHONE** (moved down from SHIP)
**Test 4 fails on the operator's own site, and I confirmed it by loading, not by inferring.**
- `chats.on.ca/in-home-services/meals-on-wheels/` — HTTP 200, 9,677 chars. Occurrences of **"disabilit": 0 ·
  "eligib": 0 · "55": 0 · "wheelchair": 0.** The operator publishes **no eligibility section at all.**
- `chats.on.ca/getting-started/` — HTTP 200, 8,107 chars. **"disabilit": 0 · "eligib": 0.** Its mission,
  verbatim: *"to advocate for and deliver high-quality person-centred home and community services to
  **older adults and their caregivers**."* Its contact address is **`seniorshelp@chats.on.ca`**.

The disability limb — *"Older adults 55 years and older and adults with disabilities"* — exists **only in the
funder's registry record**. That registry sentence is strong for *existence*, but the single question a
family needs answered is *"will you serve a 44-year-old with MS?"*, and the operator's own site answers it
nowhere. **Low confidence ≠ ship. PHONE stays PHONE.** The finder itself sent the under-65 limb to PHONE;
converting that into a ship would be exactly the inference the rules forbid.
**PHONE:** *"Your funder's record says you serve adults with disabilities as well as adults 55+. Is there an
age floor on the disability route?"* — 905-713-6596 / 1-877-452-4287.
⚠ **And the CHATS transport trap touches this row.** Another verifier owns *"CHATS is unable to provide
wheelchair-accessible transportation to residents of York Region."* **A CHATS meals row must not imply CHATS
transport for a York wheelchair user.** *(Neither page I loaded today contains "wheelchair" at all — so the
sentence lives elsewhere on the site, and that is the other verifier's ground, not a refutation.)*

### Y225 Langar Seva — **NV-HOLD. NOT recovered. And an inherited currency claim REFUTED.**
`langarseva.ca` **HTTP 200, 394,271 B** — the domain the blindspots finder never loaded, and I loaded it.
The eligibility prose from the registry is genuinely the best in the meals set: conjunctive, **no age
criterion at all**, and *"have no support from family"* as a hard exclusion. But the currency test fails,
twice over:
1. ⚠ **The newest first-party dated content on the whole site is "Newsletter March 2024"** on
   `langarseva.ca/blogs` — **~29 months old**. `langarseva.ca/event-list` (HTTP 200) extracts to
   **2,014 chars with no dated event at all.**
2. ⛔ **The critic's recovery claim does not hold.** The register records, from 09_critic, *"an Aug 30 event
   posted on the live site"* as the currency signal. What is actually there is a blog card stamped
   **"27 Aug"** with **no year**, sitting above a **March 2024** newsletter. **A day-and-month with no year
   is not a dated artifact.** Recorded as a refuted inherited claim.
3. ⚠ **A template-placeholder tell in the site's own header**, present on every page I loaded:
   `meals@langarseva.ca +1 (416) 628-7041 **(+91)-1231231231 info@website99.net**`. An Indian-country-code
   dummy number and a web-shop template email left live in the contact bar. That is not proof of closure —
   but it is the opposite of a maintenance signal.
**Verdict: NV-HOLD.** Missing: **one first-party dated artifact from 2025 or 2026.** The contact
(`+1 416-628-7041` / `meals@langarseva.ca` / 8054 Torbram Rd, Brampton L6T 3T2) **is** first-party confirmed
by me today — but a contact is not a currency signal. **PHONE to close.**

### Y226 Circle of Care Meals on Wheels — ✅ **RECOVERED to SHIP** — **BUILD-PROGRAM**
**First-party dated artifact found:** `circleofcare.com/news/` — HTTP 200 — carries bylined, dated posts
including **"August 17, 2026"**, "July 29, 2026", "July 13, 2026", "July 10, 2026", "July 2, 2026",
**"Celebrating Our 2025-2026 Champions of Care Winners — June 18, 2026"**. **Three days old at time of
verification.** The organisation is unambiguously operating.
`circleofcare.com/meals-on-wheels/` HTTP 200, 6,116 chars, phone **416-635-2860**, `M2P 2A9`.
✅ Passes the disability hook **because disability is REQUIRED, not merely tolerated**:
*"BE 55 OR OLDER with nutritional concerns; HAVE A PHYSICAL, EMOTIONAL, COGNITIVE, OR DEVELOPMENTAL
DISABILITY; have difficulty shopping/cooking"* — **conjunctive**.
⚠⚠ **THE 55+ FLOOR MUST NEVER BE FLATTENED.** The in-scope window against V1's ≤65 population is
**55–65 only**. A row that drops the floor sends a 40-year-old to a door that will refuse them.
⚠ Price is **not published** (*"Call Circle of Care for list of pricing"*) → **PHONE** on cost only.
⚠ Catchment is five York municipalities (King City, Aurora, Newmarket, Richmond Hill, Vaughan) — **not**
Markham, Georgina, East Gwillimbury or Whitchurch-Stouffville.

## E2. HOSPICE

### Y314 Hope House Community Hospice (Aurora) — **BUILD-PROGRAM.** Test 1 CLOSES. ⚠ **but one brief fact does not survive**
✅ **The strongest disability-hook prose on this axis, and it names disability explicitly** — the reason to
ship it is the **caregiver-support and bereavement programme**, not a hospice bed. Free, self-referral, open
to non-clients, **caregivers of all ages**, children under 18 (HUUG), and a **young-caregiver service** — a
category with no coverage anywhere in Layer 1.
✅ **Currency, first-party, today:** `hopehousehospice.com/how-we-help` HTTP 200 carries dated programming
*"Thu Oct 1, 2026"*, *"Sat June 27, 2026"*, *"Sat May 3, 2026"*, and the footer
**"© Copyright 2026 Hope House Community Hospice"**.
✅ **Contact, first-party, today** (`/contact-us`, HTTP 200): **"HOPE HOUSE COMMUNITY HOSPICE 15105 Yonge
Street Unit 105 Aurora, ON L4G 1M3 … Tel: 905-727-6815 Fax: 905-727-1134 … Mon-Fri 9:00 am - 4:00 pm"**,
`info@` / `admin@` / `programs@hopehousehospice.com`. *"Administrative Office is located in Suite 202A."*

⚠ **MOVE — the "depth the axis file lacked" does NOT verify.** The brief offers, as the closing depth,
*"a **Richmond Hill office at 10909 Yonge St, Suite 212**"*. **I loaded Hope House's own contact page today
and it publishes exactly ONE location: 15105 Yonge Street, Unit 105, Aurora.** Occurrences of
**"Richmond Hill": 0. "10909": 0.** That address came from third-party intake/registry records
(caredove/211), and the org's own site does not carry it. **DO NOT STORE `10909 Yonge St, Suite 212`.**
Ship the Aurora address; the Richmond Hill site is a **PHONE** item.
✅ **Catchment stands as quoted** — *"KING TOWNSHIP, SOUTH AURORA & RICHMOND HILL. Individuals from other
areas of York Region are welcome to attend if programs are not available at their local hospice"* — the
overflow clause is what makes this reachable region-wide, and it must ship with the catchment, not after it.

### Y315 Margaret Bahen Hospice — ✅ **BUILD-PROGRAM, and a big recovery**
⚠ The register says *"contact: not published"* and *"betterlivinghealth.ca — 200 BUT REDIRECTS TO /password,
SO THE OPERATOR'S OWN SITE IS GATED"*. **That was a wrong domain, not a gated operator.**
**The operator's live site is `myhospice.ca`** — HTTP 200, footer **"© 2026, Margaret Bahen Hospice"**,
contact **"T. 905.967.1500 F. 905.967.1515 E. info@myhospice.ca"**, with **2026-dated events**
(*"Hike for Hospice 2026"*, *"Tee Off for Hospice 2026"*). **Currency and contact both close, first-party.**
⭐ And `myhospice.ca/community-hospice/` publishes the structural fact, verbatim:
> "In addition to our residential hospice, we provide visiting hospice services across the Central Local
> Health Integration Network (CLHIN). **We partner with 5 community hospice organizations to deliver
> palliative care and support group services throughout the York region.**"
⚠ The five partners are **not named in extractable text** (the link list is JS-rendered — the same trap that
originally hid Hope House). **Naming the five is a PHONE/browser item, and it is the highest-value open
thread left on this axis**, because it is a hospice's own enumeration of York's community-hospice set.
⚠ Keep the decision-changing contrast: **Margaret Bahen ~3 months prognosis vs Hill House 1 month.**

### Y311 Doane House Hospice — ⛔ **NV-HOLD. NOT recovered.**
`doanehospice.org` HTTP 200 (26,148 B) — real site, **905.967.0259**, `L3Y 8V3` (Newmarket, York).
⚠ But **no first-party dated artifact exists**:
- `doanehospice.org/sitemap.xml` HTTP 200 — and its own generator comment reads
  **`<!-- generated-on="September 17, 2012 10:41 AM" -->`** with `<lastmod>2012-09-07</lastmod>`.
- `/Events` HTTP 200, 3,657 chars — **no 2024+ date anywhere, and no events listed.**
- No year of any kind in the homepage body.
⭐ **One genuinely useful find:** the site's own contact email is **`info@myhospice.ca`** — i.e. Doane House
routes into the **same operator address as Margaret Bahen**, which corroborates the "both are Better Living /
myhospice bodies" relationship **from Doane's own page**. But `myhospice.ca/community-hospice/` does **not**
name Doane in its text (**"Doane": 0 hits**), so I could not lift Doane's currency off the operator's site.
**Missing to ship: one first-party dated artifact from 2025/2026.** Its two most in-population facts — the
**children's grief camp** and the **YRDSB school programme** — exist only in the registry record, which makes
shipping on a registry date doubly wrong here. **NV-HOLD → PHONE.**

### Y312 Hill House Hospice — ✅ **RECOVERED to SHIP** — **BUILD-PROGRAM**
⚠ First, a register error I have to name: the row records only *"hillhousehospice.**CA** is DNS NXDOMAIN"*
and never loaded the `.com`. **`hillhousehospice.com` is HTTP 200, 221,536 B, `<title>` "Hospice Care
Services – Hill House Hospice", phone 905-737-9308.** The org's real site was one character away.
✅ **First-party dated artifact:** `hillhousehospice.com/newsletter` HTTP 200 publishes the hospice's own
**"Fall 2025 Newsletter"** (and "Fall 2024 Newsletter") as downloadable PDFs, alongside
*"Charitable Business No. 869834648 RR0001"*. **That is a first-party dated publication and it returns the
row to SHIP.**
⚠ **Stated honestly:** it is ~10 months old, and the site footer reads *"Copyright © 2023"*. Ship at
**medium-high** currency, not high, and re-verify on the next refresh.
⚠ Keep the two facts the org's own admission page omits and the registry supplies — **"Adults"** and the
**1-month prognosis** — clearly labelled as registry-sourced, because a family comparing the two York
residences would get this wrong from the websites alone.

### Y309 Hospice Georgina — **BUILD-PROGRAM.** ⭐ and a contact upgrade
`hospicegeorgina.com` HTTP 200, 348,950 B. **Address now first-party: "Unit C PO Box 721 Sutton West, ON
L0E 1R0", T/F (905) 722-9333, Charitable Registration 870166436RR0001, footer "© 2025 Hospice Georgina".**
The register carried only the phone. ⚠ `L0E` is Sutton West — **in Georgina, York Region.** ✅ Postal test
passes. ⭐ Keep the unusual clause verbatim: *"There is no fee for services **and you do not need an OHIP
card**"* — the only service in this register that explicitly waives the health-card requirement.
⚠ Do not store `hospicegeorgina.ca` (NXDOMAIN).

### Y310 Cortellucci Hospice Vaughan — ✅ **BUILD-PROGRAM, and a large recovery**
⚠ The register row has **no contact, no route, and a `currency_evidence` field that was mis-populated with a
confidence sentence** — it was confirmed by "domain probe" only.
**`hospicevaughan.com` is HTTP 200, 151,174 B, `<title>` "Home - Hospice Vaughan"**, with **postal L4H 3G7
(Vaughan/Woodbridge, York), phones 905-850-6266 · 905-850-7987 · 289-256-2084**, and **2024/2025/2026-dated
content**. Site sections include Residence · Community Services · Calendar · Advance Care [Planning] ·
Accreditation. ⭐ **It fills the Vaughan gap — York's largest municipality had no hospice in the sweep at
all.** ⚠ The eligibility prose (age-open; child-and-youth stream "18 years or younger"; "All services are
offered free of charge") is **inherited, not re-quoted by me** — the build must re-quote it off
`hospicevaughan.com` before shipping test 4.

### Y313 Evergreen Hospice — **BUILD-PROGRAM**, ⚠ and a contact the register said was unpublished
`evgcares.org` HTTP 200, 911,527 B. ⭐ The site's own `<title>` carries the address:
**"https://evgcares.org/ | hospice | 5762 Highway 7, Markham, ON, Canada"**, postal **L3P 1A8**, phones
**905-472-4128** and **416-499-2185**, and 2026-dated content. The register recorded *"contact: not
published"* — **it is published.**
⚠ Keep the domain warnings: `evergreenhospice.ca` times out, `evergreenhospice.com` is a parking lander.
**Store only `evgcares.org`.** ⚠ Keep the split eligibility: *"people of all ages"* for illness support,
**bereavement groups adults-only**.
⭐ Keep the source-stated absence it carries (a hospice enumerating York's residential set): *"there are no
hospice residences currently operating in Markham, Stouffville or Thornhill."*

### Y316 Bereaved Families of Ontario — York Region — **BUILD-PROGRAM**
`bfoyr.com` HTTP 200. ⚠ **Its own site is staler than its registry record** — I found only "2022"/"2024" on
the homepage, and the register's note to *"CITE THE REGISTRY, NOT THE SITE"* is right. But the site publishes
**Charity Registration Number 865703318RR0001** and the crisis line **1-855-310-2673**.
⚠⚠ **The age gap must ship:** individual/group support **18+**, a youth stream **17–24**, seniors 55+ —
and **no under-17 children's stream**. For a bereaved child in York the route is **Hope House's HUUG or
Hospice Georgina**, not BFOYR. ⭐ Cross-link already in our data: **1-855-310-COPE is YSSN's 310-COPE**,
which we carry as `loc_yssn_crisis`.

## E3. ADAPTED SPORT

### Y305 — "Special Olympics has three York communities and **Vaughan falls between them**" — ✅ **CONFIRMED FIRST-PARTY TODAY. BUILD (fact).**
A gap finding is only as good as its enumeration, so I re-enumerated rather than citing.
1. **The three-community structure holds.** `www1.specialolympicsontario.com/districts/greater-toronto-area/`
   HTTP 200 lists the GTA district's communities with their coordinators: **Aurora** (Cheryl Duckworth) ·
   Brampton · Caledon · Greater Durham · Mississauga · **Newmarket & Area (York North)** (Leanne Harding) ·
   Toronto · **York South** (Margaret French). **Three are York. Occurrences of "Vaughan" on that page: 0.**
2. **York South's own catchment sentence, verbatim today** — *"The York South Community of Special Olympics
   Ontario is comprised of **Richmond Hill, Markham, Thornhill, King City and Whitchurch-Stouffville.**
   There are over 200 registered athletes and over 60 volunteers and coaches."* **Occurrences of "Vaughan"
   on that page: 0.**
3. ⭐ **And York South demonstrably delivers in Vaughan.** From its own sports-programs page, verbatim:
   *"**Vaughan Bocce** Head Coach- Alex Weick (alexbev.weick@gmail.com) **Location- Maple Community Centre
   10190 Keele St, Vaughan** Registration- **$50.00**"*.
**So the finding is real and live: the published catchment prose under-states actual delivery, and a Vaughan
family reading the catchment sentences would conclude they are not covered.** ⚠ **One honest qualifier the
register does not carry:** that same entry ends *"Program runs starting **Thursday September 12, 2024**"* —
**the Vaughan program's own schedule line is two years stale.** So: the *catchment-prose gap* is verified
today; the *Vaughan program's current operation* is **not**, and the row must say **"listed, schedule last
published 2024 — confirm before travelling."**

### Y296 Special Olympics York South — **BUILD-PROGRAM.** Catchment sentence, athlete count and the
**published per-sport fees ($15–$110)** all re-confirmed live by me today. ⚠⚠ **The row must not reproduce
the local site's dead registration link** (`…/athlete-are-you-18-or-older/`, 404) — use the **provincial
Athlete Intake Form**. Contact: Margaret French, mfrench195@gmail.com, 905-898-1676.

### Y297 Special Olympics York North / Newmarket & Area — **BUILD-PROGRAM, at medium.**
⚠ **A thin-page finding, and it is a block not an absence.** `newmarket.specialolympicsontario.ca` is a
**Google Sites** page: HTTP 200 but only **762 chars of extractable text — navigation only.** The register's
quoted athlete-count sentence (*"200 registered athletes and 100 volunteers … 9 different sports"*) **did not
appear in my extraction**; I am not calling it absent, I am calling my read blocked.
✅ What I did confirm first-party: the site's own nav carries **"2026 SOYN Basketball Tournament"** — the
strongest local currency signal of the three York communities — and the GTA district page independently names
**"Newmarket & Area (York North), Leanne Harding, Community Coordinator."**
⚠ **Cost is unpublished** for York North → **PHONE**. ⚠ The catchment was derived from **venue addresses**,
not from a published municipality list — ship it labelled as an inference, as the finder did.

### Y299 Islanders Sledge Hockey Club — **BUILD-PROGRAM, with a route warning.**
`islanderssledgehockey.ca` HTTP 200. Eligibility verbatim today: *"Established in 1986, the Islanders Sledge
Hockey Club is **open to players of all ages, genders, and abilities!**"* Markham/Thornhill, R. J. Clatworthy
Arena. ⚠ **Currency: the club's own newest dated content is 2025** — *"HOME OF THE 2025 CRUISERS CUP
INTERMEDIATE C DIVISION CHAMPIONS"*, and recent posts *"2025 Cruisers Cup Champions!!"*, *"2024-2025
Intermediate Season Bronzed"*. **Occurrences of "2026" on the club homepage: 0.** The 2026 rostering dates
belong to the **OSHA league calendar**, not the club — do not let a league date stand in for a club date.
⚠⚠ **The row must say plainly that the only route in is a web form with a 2-business-day callback: there is
no club phone.** ⚠ Cost unpublished → PHONE. ⚠ Keep the `parasportontario.ca` **HTTP 406-with-full-body**
trap — a status-code-only check would discard a good page.


---
# F. SECOND BATCH — the YRDSB/YCDSB transition ladder (Y367–Y378)
*Assigned mid-flight. Verified 2026-08-20, same six tests, same rules. Reported separately so the movement
rates stay distinguishable.*
**Register state re-derived by me at `2026-08-20 09:18:47 EDT`: `york_pool.csv` holds **428 rows**, last id
**Y428** — it moved again after the peer's 394-row read. My assigned ids are all present and unchanged.*

## F0. ⛔ NEW BLOCK COSTUME MEASURED — `marchofdimes.ca` is an Imperva challenge, and it is worse than reported
The peer measured an 847-byte challenge. **I got 212 bytes.** `https://www.marchofdimes.ca/en-ca/programs/employment/`
→ **HTTP 200**, body in full:
```
<html><head><META NAME="robots" CONTENT="noindex,nofollow">
<script src="/_Incapsula_Resource?SWJIYLWA=...,719d34d31c8e3a6e6fffd425f7e032f3"></script>
<body></body></html>
```
**An empty `<body>` and an Incapsula bootstrap script.** This is the **fifth measured costume** of the
200-is-not-a-fetch class, alongside nav-chrome 200, squatted 200, security-challenge 200 and dead-service
200. **A 212-byte 200 is a block, not an absence. No March of Dimes fact may be recorded as unpublished on a
fetch failure.**

## F1. Y367 Project SEARCH — York Region — **BUILD-PROGRAM.** ✅ CONFIRMED first-party, ⚠ two precision moves
**Six tests**
1. **Entity** — real, and YRDSB gives it a dedicated page. Verbatim from `www2.yrdsb.ca/project-search`
   (**HTTP 200, 94,483 B**): *"This program is a collaborative partnership between the **YRDSB, YMCA, and
   March of Dimes**. The program takes place primarily at the YMCA business site."*
2. **URLs today** — `/project-search` **200** · `/york-region-students-gain-pathway-employment-through-project-search`
   **200, 90,282 B**. Both real body text, both footed **"© 2026 York Region District School Board."**
3. **Catchment** — YRDSB / York Region. Host site, verbatim from the news page: *"the YMCA of Greater
   Toronto's **Markham YMCA**"*. ⚠ The board says *Markham YMCA*; the register says *Markham Family YMCA,
   101 YMCA Blvd, Unionville L6G 0A1* (from the operator's store-locator JSON). Compatible — Unionville is
   in Markham — but **the board's own words are "Markham YMCA".**
4. **In-population** — ⚠ **PARTIAL, and it must be labelled.** Verbatim: *"a one-year transition-to-work
   program designed to provide young adults with **intellectual and developmental disabilities** the skills
   and experience necessary to achieve employment."* **That is a purpose statement.**
   **Occurrences of "eligib" on BOTH pages: 0.** No admission criteria, no age band, no application route is
   published anywhere by YRDSB.
   ⚠ **Small move:** the register quotes *"…to achieve **competitive, integrated** employment"*. **YRDSB's own
   page does not contain those two words** — it says *"to achieve employment"*. "Competitive, integrated" is
   Project SEARCH's international boilerplate. Quote the board, not the franchise.
5. **Contact** — `Special.Ed@yrdsb.ca` · 905-727-0022 ext. 3235 (board level). **No program-level contact.**
6. **Currency** — ✅ strong. Dated first-party news + a © 2026 board page + operational detail (three
   internship rotations, on-site YRDSB job coaching, March of Dimes career coaching).

### ⚠⚠ THE SIBLING-ANALOGUE RULE — mirror the SHAPE, never the VALUES
I read the carried Halton row at **2026-08-20 09:18:55**. `prog_halton_project_search` carries
`age_min: 18`, `age_max: 21`, `eligible_diagnosis_categories: intellectual_disability|developmental_disability`,
`acquisition_model: discretionary_allocation`, `application_lifecycle: one_time`.
**Mirror those FIELDS. Do NOT copy 18–21 into York.** Halton's band is sourced from HCDSB's own FAQ; **YRDSB
publishes no band at all**, and the sub-agent explicitly refused to infer it from WEP's 15–21 or PEAK's
"last two years". **So must the build.** `age_min` / `age_max` **blank**, and
`diagnosis_gate_notes` must say: *no admission criteria and no application route are published by YRDSB,
March of Dimes Canada, YMCA GTA or projectsearch.us — ask your school's Special Education department or Work
Experience Transition Coordinator.* **Copying a sibling's numbers is the failure mode the sibling-analogue
lever is supposed to prevent, not an instance of it.**
**PHONE:** age band · intake route · whether a 2026-27 cohort is running.

## F2. Y368 YRDSB PEAK — **BUILD-PROGRAM.** ✅ deadline verified. ⚠⚠ **AND THE BOARD CONTRADICTS ITSELF**
✅ **The November 15 deadline is REAL and I verified it in the primary document**, not the summary.
`www2.yrdsb.ca/sites/default/files/2025-01/PEAK%20Brochure.pdf` — **HTTP 200, 2,084,489 B,
`application/pdf`, 2 pages, extracted with `pypdf`.** Verbatim:
> "Student candidates are referred by classroom teachers in conjunction with their Work Experience Transition
> Coordinator. A student profile must be completed by the teacher and forwarded to the Student Services
> Coordinator **no later than November 15 for the following school year.** Selected students and their
> parents/caregivers may be offered an interview. Successful candidates will be notified prior to the
> student's IPRC."

✅ **The three sites, verbatim:** *"**PEAK West – Thornhill Secondary School · PEAK Central – Richmond Green
Secondary School · PEAK North – Huron Heights Secondary School**"*.
✅ **Families cannot self-refer** — confirmed twice. The web page adds, verbatim: *"Students are referred by
classroom teachers in conjunction with the Work Experience Transition Coordinator. **Acceptance/admission to
PEAK is via application/interview process.**"*
✅ New operational depth the register does not have, verbatim: *"The program consists of a **25% in-class
component and a 75% community work placement**."*

### ⚠⚠ MOVE — YRDSB's two PEAK sources give DIFFERENT eligibility, and the row carries only one
| | web page (`/work-experience-program`, 200 today) | brochure PDF (200 today) |
|---|---|---|
| diagnosis | *"having an identification of a **Mild Intellectual Disability or Developmental Disability or Autism**"* | *"Identified with an **Intellectual Disability or Autism**"* |
| commitment | *"able and willing to work **4-5 hours per day 5 days per week**"* | *"available to work **four hours per day and four or five days a week**"* |

**"Developmental Disability" is on the web page and NOT in the brochure.** A York family whose child is
identified with a Developmental Disability but not an Intellectual Disability **qualifies on one YRDSB page
and does not on the other.** The register quotes only the web-page version.
**Build rule: carry both, name the conflict, and send it to the school — do not pick a side.**
⚠ **And the measured trap is confirmed verbatim in the brochure:** *"Entering the last two years of secondary
school, **able to work and transit independently**."* That is a functional-independence screen that excludes
a student who needs a support person or door-to-door transit. It must ship with the eligibility, not after it.

## F3. Y369 YRDSB Work Experience Program (WEP) — **BUILD-PROGRAM.** ✅ fully confirmed
`www2.yrdsb.ca/student-support/special-education/work-experience-program` — **HTTP 200, 106,249 B**,
© 2026. Verbatim:
> "The Work Experience Program provides: **an opportunity for students in Special Education Programs** to
> develop communication, independence and work skills in the community · hands-on experience for students
> (**15 to 21 years of age**) in **non-credit earning Secondary School Community Class** · job coaching, by
> school support staff… For more information on the Work Experience Program **speak to Special Education
> Department at your local secondary school**."
✅ **The only rung of the ladder with a published age band.** ✅ Ship it *before* PEAK and Project SEARCH —
it is the entry rung and the register is right about that.

## F4. Y370 YRDSB Transitions Hub & Transition Navigators — **BUILD (intake_routing).** ✅ currency gap CLOSES
`www2.yrdsb.ca/student-support/special-education/transitions-hub` — **HTTP 200, 120,644 B**, © 2026.
✅ **The named mailbox is real and published verbatim: *"Email **transition.strategy@yrdsb.ca**"*** — and the
register is right that this is the value: every other YRDSB channel routes to a general line.
✅ **"Transition Navigators" is the board's own term**, used on the page.
✅ The hub's own sub-pages, from its nav: *Kindergarten · Elementary · Secondary · **Adulthood** ·
Accommodations · Advocacy · Core Skills · Daily Transitions · Transitioning to a New School · **Skill
Development for Day Program Pathway** · Who is Who*. It also publishes **"YRDSB Transition Strategy: Toward
Disability Justice"** as a PDF.
⚠ The register flagged *"no currency_evidence line exists for this record"*. **It has one now** — a live,
maintained, © 2026 page. Ship at **medium-high**; the © is sitewide, so it is not a strong stamp.
⚠ NO-ELIGIBILITY-PROSE stands — it is a navigation surface, not a benefit. Ship as routing, not as a program.
⚠ §S2: this page's chrome carries the dead `yorkworks.ca`.

## F5. Y371 YCDSB "Life After High School" Symposium — **BUILD (recurring event)** — ⚠ **BUT THE DATE HAS PASSED**
✅ **Confirmed first-party today**, verbatim from YCDSB's own site:
> "**Life After High School: Transition Planning Symposium** — **Posted on March 23, 2026** — Join us for an
> informative evening to help families plan for life after high school. This symposium **is designed for
> parents/guardians of students with developmental or intellectual disabilities** and will provide valuable
> information on post-secondary pathways, community supports, employability skills, and future planning.
> 📅 **Thursday, May 7, 2026** 🕕 **6:00 PM – 9:00 PM** 📍 York Catholic …"
✅ Disability hook quoted. ✅ First-party dated (posted 2026-03-23).

⚠⚠ **MOVE — today is 2026-08-20. The event is three and a half months in the past.** The register ships it
with *"registration by 2026-05-05 for the 2026-05-07 event"* as the route. **A row that renders a past date
as an actionable one is a failure moment.** **Build rule: ship as an annual recurring event — "held in the
spring; the 2026 edition was May 7; watch for the 2027 date" — and re-check each March.**
⚠ **`pep@ycdsb.ca` NOT CONFIRMED BY ME.** Occurrences of "pep@ycdsb" on both YCDSB pages I loaded: **0**.
The register uses this symposium as the leg that gives PEP a live 2026 contact. **I could not verify that
address**; it may sit inside the full event post behind "Continue reading". **Do not ship `pep@ycdsb.ca`
without one more load.**

## F6. Y372 March of Dimes Canada — Employment Services, York Region — **NV-HOLD** (stays NV)
Registry-only currency **plus** an unresolved three-way address/phone conflict (Newmarket 25 Millard Ave W
vs Richmond Hill 13311 Yonge St). I could not close it: **the operator's own site is Imperva-blocked to my
fetch lane (§F0)** and the block is a block, not an absence.
**Disk, 2026-08-20 09:18:55:** we carry `loc_modc_employment`, `serves_municipalities: Hamilton`,
`confidence: medium`, with the note *"confirm Hamilton-specific office address/phone"* — **so the carried row
has the same unresolved-address weakness in Hamilton.** ⚠ That is a reason **not** to widen it to York and
not to clone its weakness: **new York row or nothing.**
**Missing to ship: one first-party dated artifact + a single confirmed York address/phone. → PHONE.**

## F7. Y374 MoD "Paving the Path to Work" — **DEPTH, and the VIRTUAL-ONLY qualifier is load-bearing**
⚠ **This is the trap in the batch and I am flagging it hard.** The finding of record is the **delivery mode**,
not a gate. **A virtual-only program recorded without the qualifier manufactures a local service in York.**
⚠ **I could not re-verify the operator's statement** — §F0 blocks the lane. So this is a **DEPTH note carried
on the sub-agent's read, not a fact I confirmed.** The row must therefore say two things at once:
*"delivered virtually only — not offered in person in York (operator statement, read 2026-08-19; the
operator's site is bot-blocked and this was not independently re-verified 2026-08-20)."*
**Do not upgrade this to a York row. Do not drop the qualifier.**

## F8. Y375 CS MonAvenir Classe d'apprentissage alternatif (CAA), École catholique Pape-François — **DEPTH**
✅ **Independently corroborated by me today, from the board's own directory** (§B2): MonAvenir's school list
carries *"2 | **Stouffville** École catholique **Pape-François**"* as an **M–12** school — so the named host
school is real, is in **Whitchurch-Stouffville, York Region**, and spans secondary grades.
⚠ NO-ELIGIBILITY-PROSE stands. Access is via the **CIPR**, i.e. school-mediated identification and placement,
**not a family application** — that must be stated, or a family will look for a form that does not exist.
⭐ **This attaches directly to the French school-board correction spec (§B) and strengthens it.** It is
first-party evidence that MonAvenir delivers **disability-specific programming at a named York school** —
a fact that is **locally specific and would be flattened by widening the Hamilton row's
`serves_municipalities`**. It is an argument for NEW York rows, not for a catchment edit.

## F9. The three ABSENCE records — **I re-derived the METHOD, not just the conclusion**
### Y376 — Project SEARCH is absent from YRDSB's Special Education / Transitions tree — ✅ **CONFIRMED, by my own greps**
I did not inherit the sub-agent's 16-page grep. I ran **"Project SEARCH"** over the extracted body text of
five YRDSB special-education pages I loaded myself today (~76,000 chars total):
| page | chars | "Project SEARCH" |
|---|---:|---:|
| `/student-support/special-education` | 11,041 | **0** |
| `/student-support/special-education/transitions-hub` | 8,650 | **0** |
| `/student-support/special-education/work-experience-program` | 7,628 | **0** |
| `…/special-education-plan/4-0-Coordination-of-Services` | 28,174 | **0** |
| `…/special-education-plan/2-8-Special-Education-Placements` | 20,824 | **0** |
And the Special Education left-nav I extracted lists *…Special Education Plan · Gifted Screening Procedure ·
**Work Experience Program** · Learning Disabilities Strategic Plan · … · **Transitions Hub** …* — **no Project
SEARCH.** The board's own Project SEARCH page lives **outside** the tree, at the site root `/project-search`.
⭐ **A real navigation gap, not a documentation one: the board runs the program and its published family
pathway does not mention it.** This is precisely why Y367 must ship with *"no published application route"*
stated plainly rather than smoothed over.

### Y377 — exactly ONE Project SEARCH site in York Region — **ACCEPTED, method sound, not re-run**
Method is a full enumeration of the operator's 792-record store-locator JSON, with Toronto's M4G/M5G sites
correctly excluded by the M-postal rule. **I did not re-fetch the JSON** — labelled, not claimed.
Consistent with everything I did verify: YRDSB names exactly one host, the Markham YMCA.
⭐ The 26-site Ontario enumeration is reusable by Halton/Hamilton/Peel/Durham.

### Y378 — CS Viamonde publishes no disability-specific transition-to-employment program — ✅ **CONFIRMED, re-derived**
I enumerated the board's sitemap myself today: `csviamonde.ca/sitemap.xml` (200) → index →
`csviamonde.ca/sitemap/pages/sitemap.xml` (**HTTP 200, 145,507 B, 434 URLs**).
- **URLs containing "transition": 0.**
- The **only** work-placement offering under `/nos-ecoles/programmes-specialises/` is
  **`/etudes-cooperatives-coop-/-pajo`** — generic Ministry Coop/OYAP, **age- and credit-based, no disability
  hook**. The rest of that tree is AP, IB, arts, sports, construction, robotics, hospitality, justice.
- Special-education pages **do** exist (`/services/enfance-en-difficulte`,
  `/services/le-coin-dapprentissage/ressources-pour-les-eleves-a-besoins-particuliers`, the CCED calendar) —
  **none is a transition-to-employment program.**
⚠ **Scope the absence honestly:** this is the **board site** (434 URLs). Individual school sites are separate
subdomains and I did **not** enumerate them. Write it as *"CS Viamonde publishes no disability-specific
transition-to-employment programming on its board site."*
⭐ **The four-board picture, and it is the answer a francophone York family needs:** YRDSB has WEP, PEAK and
Project SEARCH · YCDSB has PEP, the symposium and its transition resource set · CS MonAvenir has the CAA at
Pape-François · **CS Viamonde has nothing disability-specific.** **A francophone family in the PUBLIC French
system has no board-run disability transition-to-employment route in York.** This is the same asymmetry §B
found in the school footprint, now confirmed on a second axis — **which is exactly why a single blanket
"French school board" answer is wrong.**

## F10. Y373 YCDSB Secondary Transition resource set — **DEPTH** (edits pool row Y269)
`ycdsb.ca/programs-services/special-education/secondary-transition/` — **HTTP 200, 272,177 B, 13,817 chars**,
loaded by me today. ✅ The named local-partner block is real; I read it. Partners named on the page include
**Connectability: Planning for Life After High School · Holland Bloorview · Your Support Services Network:
Day Program Checklist for Parents/Guardians · Easter Seals: Access2 Card · Special Olympics · Ontario Photo
ID Card**, alongside a *Transition Meeting Guide*, *Pathways for Students Who Earn an Ontario Secondary
Certificate or Certificate of Accomplishment*, and a *Transition to Adulthood Checklist*.
Anchored on **Regulation 181/98**, quoted on the page.
⭐ **Cross-link:** the board's own list points families at **Special Olympics** — which is my Y296/Y297/Y305
cluster. Worth wiring, and it is a second independent reason those rows are in-population.
⚠ NO-ELIGIBILITY-PROSE for the resource set itself — **DEPTH, not a program row.** Correct call by the finder.


---
# G. VERDICT SUMMARY

## G1. First batch — 36 rows
| verdict | n | items |
|---|---:|---|
| **BUILD-PROGRAM** | 23 | Y138 ICDS · Y139 ISS · Y140 Neonatal Follow-up · Y141 Autism Sibling Monitoring · Y143 Child Care Fee Subsidy (special-needs stream) · Y244 YRDSB Preschool Home Visiting DHH · Y245 CTEP · Y258 YCDSB Early Facilitation · Y259 YCDSB OAP interfaces + Kerry's Place · Y261 YCDSB Home Instruction · Y263 YCDSB DHH/BLV thresholds · Y266 Jules-Léger route · Y296 SO York South · Y297 SO York North · Y299 Islanders Sledge · Y309 Hospice Georgina · Y310 Hospice Vaughan · Y313 Evergreen · Y314 Hope House · Y315 Margaret Bahen · Y316 BFOYR · **Y226 Circle of Care (recovered)** · **Y312 Hill House (recovered)** |
| **BUILD-PROVIDER** | 5 | Y137 EIS umbrella (+ the six-office layer) · Y208 CFGT · Y243 YRDSB Special Education · Y255 YCDSB SEAC · **Y264 CSC MonAvenir — as a NEW York row** |
| **BUILD (fact / intake_routing / resource)** | 5 | Y006 Markham = York's only FLSA area · Y142 KIDS Line · Y256 YCDSB SEAC member index · Y305 the Vaughan Special Olympics gap · Y350 the three designated agencies |
| **PHONE** | 1 | **Y224 CHATS Meals on Wheels** (moved down from SHIP) |
| **NV-HOLD** | 2 | **Y225 Langar Seva** · **Y311 Doane House Hospice** |
| **REJECT (inside Y256)** | 1 | **ABC Ontario** — a giftedness association, not a disability body; no York chapter |

**Registry-currency NV rows: 2 of 4 recovered to SHIP** — **Y226** (Circle of Care, news post dated
**2026-08-17**) and **Y312** (Hill House, its own **"Fall 2025 Newsletter"** PDF). **Y225** and **Y311**
stay NV-HOLD: neither has a first-party dated artifact newer than **March 2024** and **2012** respectively.

**Movement: 16 of 36 rows moved (44%)** — above the ~25% expected.

## G2. Second batch — 12 rows
| verdict | n | items |
|---|---:|---|
| **BUILD-PROGRAM** | 3 | Y367 Project SEARCH York · Y368 PEAK · Y369 WEP |
| **BUILD (intake_routing / recurring event)** | 2 | Y370 Transitions Hub + Transition Navigators · Y371 "Life After High School" Symposium |
| **DEPTH-EDIT / DEPTH** | 3 | Y373 YCDSB secondary-transition set (edits pool row **Y269**) · Y374 MoD "Paving the Path to Work" (**virtual only**) · Y375 CS MonAvenir CAA, Pape-François |
| **ABSENCE (confirmed)** | 3 | Y376 Project SEARCH absent from YRDSB's SpecEd tree (**re-derived**) · Y377 one York site (**accepted, not re-run**) · Y378 CS Viamonde publishes none (**re-derived**) |
| **NV-HOLD** | 1 | **Y372 March of Dimes Employment Services, York** — operator site Imperva-blocked |

**Movement: 6 of 12 (50%).**

## G3. PHONE ledger — every open item, with the question to ask
| # | who | number | the question |
|---|---|---|---|
| 1 | **CHATS** | 905-713-6596 / 1-877-452-4287 | *Your funder's record says Meals on Wheels serves "adults with disabilities" as well as adults 55+. **Is there an age floor on the disability route?*** ⚠ and: does a CHATS meals client get CHATS transport? |
| 2 | **Langar Seva** | 416-628-7041 · meals@langarseva.ca | *Are the meal, PSW and mental-health-visiting services running now?* (nothing dated since March 2024) |
| 3 | **Doane House Hospice** | 905.967.0259 · info@myhospice.ca | *Are the **children's PA-day/July grief camp** and the **YRDSB school programme** still running?* (both exist only in the registry record) |
| 4 | **Margaret Bahen / myhospice** | 905.967.1500 | ⭐ ***Which five community hospice organizations do you partner with across York?*** — the JS link list hides them, and it is a hospice's own enumeration of the York set |
| 5 | **Hope House** | 905-727-6815 x223 | *Do you have a **Richmond Hill office**?* — the org's own site publishes Aurora only |
| 6 | **Circle of Care** | 416-635-2860 | *What does Meals on Wheels cost?* (unpublished) |
| 7 | **YRDSB Special Ed** | Special.Ed@yrdsb.ca · 905-727-0022 x3235 | *Which **six agencies** run CTEP, at which **nine locations**, and which take a parent referral directly?* |
| 8 | **YRDSB Special Ed** | as above | *What is the **intake route** for the Preschool Home Visiting Program (Deaf/Hard of Hearing)?* |
| 9 | **YRDSB Special Ed** | as above | *Project SEARCH: **age band**, **intake route**, and is a **2026-27 cohort** running?* |
| 10 | **YRDSB Special Ed** | as above | *PEAK: does a **Developmental Disability** identification qualify? Your web page says yes, your brochure says Intellectual Disability or Autism only.* |
| 11 | **Autism Ontario** | 416-246-9592 x259 | *What is York Region's current chapter/region route and address?* (`/york` 404s; the 2023 flyer is legacy) |
| 12 | **SO York North** | 1-888-333-5515 | *What does registration cost?* (unpublished) |
| 13 | **Islanders Sledge** | ⚠ **no phone exists** — web form only | *Cost, and is the club running in 2026-27?* |
| 14 | **March of Dimes Canada** | national line | *Confirm the **single** York employment-services address and phone* (Newmarket vs Richmond Hill conflict) |
| 15 | **YCDSB** | 905-713-1211 | *Confirm `pep@ycdsb.ca`, and the 2027 symposium date.* |

## G4. ⛔ Domains that must never be stored — all re-tested by me 2026-08-20
| domain | today | use instead |
|---|---|---|
| `ldayr.org` | **200 — Turkish online casino ("Abebet Casino")** | **`ldays.org`** |
| `yorkworks.ca` | **200 — dead service, placeholder phone 1-888-888-8888** | nothing |
| `autismontario.com/york` | **404** | `autismontario.com/region/central-east` *(lead — York not named on it)* |
| `dsayr.on.ca` (flyer) | dead | `dsayr.ca` |
| `theyorkcentre.ca` (flyer) | dead | `yorkhills.ca` |
| `evergreenhospice.ca` / `.com` | timeout / parking lander | **`evgcares.org`** |
| `hospicegeorgina.ca` · `hillhousehospice.ca` · `hopehousehospice.ca` · `margaretbahenhospice.ca/.com` · `doanehousehospice.*` | NXDOMAIN | `.com` / `.org` variants above; **`myhospice.ca`** for Margaret Bahen |
| `betterlivinghealth.ca` | 200 → `/password` | **`myhospice.ca`** |
| `marchofdimes.ca` | **200 — 212-byte Imperva challenge** | browser lane only |

## G5. ⚠ THE SINGLE THING THE BUILD MUST NOT GET WRONG IN MY CLUSTER
**Do not flatten the francophone answer into one sentence, and do not fix it by widening the Hamilton rows.**
York's francophone picture is **four asymmetric facts that only work together**: a designated **area** in
**Markham alone** (true in both statutory windows) · **no designated agency based in York** · **three
designated agencies serving into it**, one of them unscoped · and **two French boards that are not
equivalent** — MonAvenir with seven schools across five municipalities and a disability-specific work
placement, Viamonde with two Richmond Hill schools and nothing disability-specific. Widening
`serves_municipalities` on `loc_csviamonde_specialed` / `loc_cscmonavenir_specialed` would trip a **full §4A
gate** *and* carry a **Hamilton street address and a Hamilton phone (905-524-2503)** to a family in Georgina.
**Two new York rows. Never a catchment edit.**

**Runner-up, and it is one keystroke wide:** `ldayr.org` is a Turkish casino that YCDSB is still publishing,
and it is one character from the real `ldays.org`. **Any pass that copies the board's link ships a casino to
a parent looking for learning-disability help.**
