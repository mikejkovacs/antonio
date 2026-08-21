# Durham — modality 06_snowball — FINDINGS (in progress)

Agent: Opus (claude-opus-5). Started 2026-08-21.
Method: agency snowball — partner lists, referral pages, "community resources" pages,
annual reports, funder grantee lists; one level deeper on anything new.

STATUS: writing early per brief; this file is re-saved as the sweep proceeds.

---

## BATCH 1 — the funder-grantee leg (Durham Community Foundation) and the north-Durham corner

### Durham Region Para Sport & Recreation Opportunities Fund (+ the Legacy Fund)
- **What it is:** a Durham-only grant fund, created as the legacy of the Durham Region 2023 Ontario Parasport Games, that pays for para/adapted sport programs, equipment, infrastructure and events inside Durham Region.
- **Who runs it:** Durham Community Foundation (registered charity 898797931RR0001), in partnership with the Region of Durham. Charity tier.
- **Which municipality/municipalities:** all eight — grants made across Whitby (Abilities Centre), Pickering (Pickleplex), Uxbridge (Precious Minds), Ajax (J. Clarke Richardson CI), Oshawa (Durham College), Ashburn/Whitby (WindReach Farm).
- **Catchment:** in the fund's words — *"Durham Region-based organizations supporting residents of Durham Region"*; eligible projects are *"(Durham Region-based)"*.
- **Disability hook:** the whole fund is disability-scoped — *"to support parasport activities, programs, equipment and events offered within the Region of Durham, to grow para sport and recreation opportunities and participation"*; criteria include *"Application will increase opportunities for participation in para or adapted sport for residents of Durham Region."*
- **Ages:** not age-gated at the fund level (grantees range from a Grade 9 student to adult programs).
- **Cost / value:** *"has already provided $22,616.20 in grants since inception"*; the Legacy Fund is a permanent endowment — *"The initial budgeted legacy fund target of $60,230 was surpassed by about 240 per cent for a total of $145,579."*
- **How to apply:** ⚠ **ORGANISATION-FACING, NOT FAMILY-FACING.** Eligible applicants are *"Charitable organizations (non-profit organizations must partner with a registered charity)"* — a family cannot apply. **Recommend ROUTING KNOWLEDGE, not a family row.** *"The application stream will open September 1, 2026."*
- **URLs:** parent https://durhamcommunityfoundation.ca/ **LOADED-OK** (200, 76,246 b) · child https://durhamcommunityfoundation.ca/parasport/ **LOADED-OK** (200, 90,511 b, real body quoted above) · https://durhamcommunityfoundation.ca/parasport-application/ **LOADED-OK** (200, 479,615 b).
- **Contact:** 905-430-6507 · 2-157 Harwood Avenue North, Box 250, Ajax, Ontario L1Z 0B6 — from the site footer on `/parasport/`.
- **Currency evidence:** `wp-json` `modified` = **2026-05-30**; page states the next stream **opens September 1, 2026**; a **2025** grantee list is published.
- **Confidence:** **high** as to existence/catchment/currency; **out of scope as a family row** (org-facing) — carried here for its grantee list.
- **Modality + provenance:** snowball — Precious Minds' own Fitness Club page thanked *"the Durham Community Foundation-Para Recreation Grant"*; walked back to the funder, then out along its grantee list.
- **Already carried?** `grep -i 'Durham Community Foundation' data/local_resources.csv data/programs.csv` → **no match**. NEW.

#### ⭐ THE GRANTEE LIST — this is what the fund is worth (2024 + 2025, verbatim)
This is a curated roster of who actually runs adapted sport in Durham, and **four of the seven bodies are not in any Durham finding file so far**:
- **Abilities Centre Eagles** (2024 + 2025) — *"support the Abilities Centre Eagles wheelchair basketball program with latex-free basketballs and hosting a youth wheelchair basketball tournament."* Whitby. → separate block below.
- **ParaSport Ontario × Pickering Pickleplex** (2025) — *"partner with Pickering Pickleplex to launch a pilot Para Pickleball program with paddles and sport wheelchairs available for use."* Pickering. → separate block below.
- **Lacrossing Barriers** (2024) — *"cover equipment rental/lease maintenance."* → separate block below. **Not named anywhere else in this sweep.**
- **WindReach Farm** (2025) — *"expand para sport activities including cycling, archery, bocce, and yoga."* Org already covered by another modality; **the para-sport program set is new detail**.
- **Precious Minds Support Services** (2024 + 2025) — Fitness Zone Swim and the Fitness Zone Gym Program. → programs blocked below.
- **Durham College Athletics** (2024) — *"purchasing sitting volleyball equipment & poles."* Institution-as-provider; assigned to my `06_snowball_sub_inst` sub-agent.
- **Golf Canada / First Tee** (2025) — national body, not a Durham entity. **LEAD only.**
- **J. Clarke Richardson Collegiate** (2024) — *"purchase of a racing wheelchair for a Grade 9 student with cerebral palsy"* (DDSB, Ajax). A one-off individual purchase, **not a program**. **Recorded, not a candidate.**

### Durham Community Foundation scholarships — a VERIFIED NEAR-ABSENCE at its own grain
Six named scholarships and two music bursaries, read in full on `/scholarships/` (LOADED-OK, 200, 76,288 b). **None carries a disability eligibility criterion.** The closest is the *Mighty Warriors Reid and Dallas Scholarship* — *"supports black youth, who experienced or have been impacted by domestic violence or mental health challenges"* — a mental-health hook inside a race-scoped award. **LEAD, not a candidate.** Grain: DCF's own published scholarship list, first-party, 2026 cycle dates on the page (stream opened 30 Mar 2026, deadline 27 Apr 2026; bursaries open 1 Sep 2026, deadline 31 Oct 2026). This is an absence at the level of *this funder's scholarships*, and says nothing about Durham scholarships generally.

### ⭐ Izzy Salangsang Sibling Scholarship (Durham Down Syndrome Association)
- **What it is:** two annual $500 scholarships for **siblings** of people with Down syndrome who are enrolled in post-secondary education.
- **Who runs it:** Durham Down Syndrome Association (DDSA), charity 89144 4572 RR0001. Charity tier.
- **Which municipality/municipalities:** region-wide (DDSA is Durham-wide; mailing address Whitby).
- **Catchment:** DDSA's own words — *"Since 1986, the Durham Down Syndrome Association (DDSA) has been more than a support group… What began with a few dedicated families in Durham Region…"*; the scholarship page states no geographic restriction beyond DDSA's community.
- **Disability hook:** verbatim eligibility — *"Students currently enrolled in a college or university program. Must have a sibling with Down syndrome."*
- **Ages:** post-secondary students; no numeric age stated.
- **Cost / value:** *"We are awarding two $500 scholarships"*; *"While the scholarships will never be below the $500 per recipient, the more money raised specifically for this amazing scholarship, the more that will be evenly distributed amongst the winners."*
- **How to apply:** apply via the DDSA page's APPLY NOW route. **Deadline: May 15.**
- **URLs:** parent https://www.ddsa.ca/ **LOADED-OK** (200, 167,208 b) · child https://www.ddsa.ca/get-involved/izzy-salangsang-sibilng-scholarship **LOADED-OK** (200; note the typo `sibilng` is in the real published URL).
- **Contact:** info@ddsa.ca · P.O. Box 231, Whitby, Ontario L1N 5S1 — from the DDSA site footer.
- **Currency evidence:** *"The DDSA is now accepting applications for the **2026** Izzy Salangsang Sibling Scholarship."*
- **Confidence:** **high**.
- **Modality + provenance:** snowball — DDSA sitemap (`pages-sitemap.xml`) enumeration, not the front page.
- **Already carried?** `grep -i 'Izzy' data/*.csv` → **no match**. NEW. (The DDSA *organisation* is already named by another modality; **this money item is not**.)
- ⚠ **This is a SIBLING-facing benefit** — an unusual shape, and the kind a caregiver never finds.

### ⚠ REFUTATION of an open lead: DDSA's "service and supports" resource list does not exist
`04_provlocal.md` §H5 recorded: *"Durham Down Syndrome Association (ddsa.ca) — 200 but JS-only to plain curl; its `/resources/service-and-supports` page is a Durham-specific agency list and is the classic 'agency that exists only on a bigger agency's resource page' surface. **Unread — recommend a browser pass.**"*
**Settled, and it points the other way.** `https://www.ddsa.ca/resources/service-and-supports` returns **404** (809 b). The real resource layer was enumerated from `https://www.ddsa.ca/pages-sitemap.xml` (200) — 23 pages, all loaded. **Every resource sub-page reads "COMING SOON"**: Recreation, Adult Life, School Life, Adolescence, Early Years, DS Education, Government & Funding are each a heading followed by the literal words *"COMING SOON"*, and `/services-1` and `/copy-of-youth-program` still carry unedited Wix template text (*"This is a Paragraph. Click on 'Edit Text'…"*). **There is no DDSA agency list to snowball from.** Method: full sitemap enumeration + first-party read of all 23 pages, `curl --compressed`. **No browser pass needed.**

### Durham Down Syndrome Association — the programme set (the part that IS real)
Age-banded and published on `/programs-events` (**LOADED-OK**, 200, 165,847 b): **Growing Together (ages 0–3)**, **Youth Program (ages 12–18)** — *"From a night at the movies to cooking classes"* — and **Social Hub (ages 19+)** — *"providing unique opportunities to socialize and maintain connections for the adults in our community."* Plus caregiver-facing: **Moms & Dads Night Out**, an overnight **Summer Retreat** (*"space is limited"*), and **Sibling Outings**. Region-wide, Down-syndrome-specific, free/unpriced (no fees published anywhere on the site — **a genuine publication gap, not an assertion of free**). Confidence **medium** on operation (no dated 2026 event artifact on these pages; the 2026 scholarship line is the only dated proof the org is active).

### ⭐ Precious Minds Support Services — the PROGRAM LAYER, priced (org already named; these programs are not)
North Durham's only developmental-disability provider scoped to Brock/Scugog/Uxbridge. Domain is **`preciousminds.com`** — ⚠ `preciousminds.ca`, `preciousminds.org`, `preciousmindssupport.ca` and `pmss.ca` **all fail DNS**; those are my guesses and are recorded so nobody reads a failed guess as an absence. `wp-json` **404** (it is a Wix site, not WordPress); enumerated instead from `https://www.preciousminds.com/sitemap.xml` → `pages-sitemap.xml` and the root's internal link set (21 pages, all 200).
- ⚠⚠ **THE STRUCTURAL FACT THAT CHANGES EVERY ANSWER ABOUT IT:** *"Precious Minds is **not government funded** and relies on the generosity of corporations, foundations, community grants and individuals to help raise funds and keep fees affordable for our families."* (`/about-us`, LOADED-OK). It is **not** a DSO-entered service and **not** an MCCSS agency — a family pays fees directly.
- ⚠ **There is no office to walk into.** Published on every page: *"2 Campbell Drive, Suite 719, Uxbridge ON L9P 0A3 — **Please note this is an UPS Mail Box and not an actual office space.**"* (Note: 2 Campbell Drive is also the address of the Region's Uxbridge Ontario Works office, a different unit.) Charity # 86747 6319 RR0001.
- **Skills for Life, Adult Day Program** — *"Weekly Sessions - September 9, 2025 to June 25, 2026. Monday: Scout Hall, Port Perry · Tuesday: Uxbridge Baptist Church, Uxbridge · Wednesday: Programming Room UxPool, Uxbridge · Thursday: Uxbridge Baptist Church, Uxbridge. Time: 9:00am-3:00pm (6 hours). **Cost: $65.00/day-session** — invoices are sent out in September, January and April."* Adults. Five focus areas incl. Work Readiness (*"customer service, teamwork, cleaning and disinfecting, WHMIS, and food safety"*). Coordinator Ashley Showers, skillsforlife@preciousminds.com. ⚠ **Monday is in Port Perry (Scugog), the other three days in Uxbridge** — that is the whole north-Durham adult day footprint.
- **Saturday Breakaway** — explicitly a **respite** program: *"offers participants individualized programming and tailored levels of support (often 1:1), while also providing parents and caregivers with a valuable break."* Uxbridge Baptist Church, 231 Brock St. W., Uxbridge. 9:00–15:00. **$90.00/session.** Five dated Saturdays published. ⚠ **Rationed, and the rule is published:** *"She will begin by scheduling each participant for two fall sessions, and then will fairly fill any remaining spots."*
- **Summer Camp** — 8-week day camp at the **Uxbridge Community Centre**, three streams: **Fusion (18 years+)**, **Connect (child & youth)**, **Blaze** (*"supports campers that require additional support, often 1:1"*). *"There is **no other program of its kind in North Durham Region**!"* A **2026 Camp Schedule** is published. Coordinator Elizabeth Runnalls, erunnalls@preciousminds.com. ⚠ **An adult stream in a summer camp is rare and worth carrying.**
- **Fitness Zone Swim** — 8 Sunday sessions, two 40-minute slots, **$100.00 (8 sessions)**; participants paired with high-school student volunteers.
- **Fitness Club** — *"Tuesday evenings: April 7 - June 23, 2026… **Cost: $120.00**"*; the winter run was an 11-week circuit program hosted after-hours at **Curves Uxbridge** (a women's-only gym opened for the group by owner Carrie-Lynn Dufton), with *"The support of the Durham Community Foundation-Para Recreation Grant covered the space rental and trainer fees."*
- **Hygge Adventures** — teen/adult community outings (mini golf in Whitby, dinner/movie night at Scout Hall, a show at the Uxbridge Music Hall). ⚠ **The cost split is published and matters:** *"Participants will be responsible for arranging transportation and the associated expenses (admission, food etc.). **Precious Minds will cover the cost of staffing these events.**"*
- **Zoom Café** — weekly Thursday 18:00–19:00 virtual social, January 8–June 25, *"Cost: Donations gratefully accepted"*, charding@preciousminds.com.
- **Intake route, verbatim:** *"A Team Member will: Give you a call to discuss the Program of Interest · Have you complete a Client Profile · Arrange for an Intake interview"* — contacts Elizabeth Runnalls (child & youth) and Ashley Showers (adult).
- **Currency evidence:** 2025-26 session dates, a **2026** camp schedule, a **Spring 2026** Fitness Club schedule (April 7 – June 23, 2026).
- **Confidence:** **high** on every program above (all first-party, all priced, all dated).
- **Already carried?** `grep -i 'precious' data/*.csv` → **no match**. Org NEW; every program NEW.

---

## BATCH 2 — the ParaSport Ontario club-registry leg (adapted sport in Durham)

**Instrument note (new, and it costs zero WebSearch):** `parasportontario.ca` is a **Joomla** site that returns **HTTP 406 with a complete, readable body on every path** — the memory note had this for the root; it holds site-wide. `wp-json` 404s (wrong CMS). The club directory at `/clubs` returns a **326,527-byte** single unpaginated page from which **231 club URLs** were extracted by regex — a full enumeration, not a keyword search. `/sitemap.xml` was never needed.
⚠ **Registry strength, stated per the brief:** STRONG for existence and catchment, **WEAK for currency**. Every club below therefore got a first-party leg or is marked as failing it.
⚠ **A same-province namesake trap, measured here:** the registry's **"Brock Niagara Penguins"** is **Brock University in St. Catharines**, NOT Brock Township in Durham. A place-name scan of this registry would have shipped it.

### ⭐ Durham Region Challenger Baseball (DRCB) — and the ParaSport registry has the NAME AND SCOPE WRONG
- **What it is:** adaptive baseball for children and youth with physical and/or cognitive disabilities, played with a 1:1 "buddy" on an accessible diamond, scoreless.
- **Who runs it:** **Durham Region Challenger Baseball (DRCB)**, now constituted as **a Division of the Whitby Minor Baseball Association (WMBA)**, in partnership with Little League Canada, Baseball Canada and Jays Care. Charity/community-sport tier.
- **Which municipality/municipalities:** based in **Whitby**; catchment is **all of Durham Region**.
- **Catchment (source's words):** *"Whitby Minor Baseball Association (WMBA) and Durham Region Challenger Baseball (DRCB) are proud to announce that DRCB will be a Division of WMBA… We are very excited to offer Challenger Baseball to **all our young athletes in Durham Region**."*
- **Disability hook (quoted):** *"Challenger Baseball is an adaptive baseball program… specifically designed to empower **children and youth living with physical and/or cognitive disabilities**."*
- **Ages:** "children and youth" — **no numeric band published on the Whitby page** (⚠ the carried Barrie sibling row `prog_challenger_baseball_barrie` publishes 5–18; **do not transfer that band to Durham without a source**).
- **Cost / value:** **not published** on the Challenger page. WMBA runs a separate **WMBA Subsidy Policy** — *"Subsidy shall be recognized as funds used by the WMBA towards a specific player's registration and/or surcharge fees"* — plus signposting to KidSport, Canadian Tire Jumpstart and Their Opportunity. ⚠ The subsidy gate is **financial need, not disability**.
- **How to apply:** *"For more information or to volunteer to be a Coach or 'Buddy' please do not hesitate to contact **Lynn** at durhamregionchallengerbaseball@gmail.com"* (⚠ the published address contains a stray space — `durhamregionchallenger baseball@gmail.com` — treat the unspaced form as correct and verify by phone).
- **URLs:** parent https://whitbybaseball.ca/ **LOADED-OK** (200, 18,204 b) · child https://whitbybaseball.ca/content/challenger-baseball **LOADED-OK** (200, 16,240 b) · child https://whitbybaseball.ca/content/financial-assistance **LOADED-OK** (200, 16,419 b) · registry record https://parasportontario.ca/clubs/whitby-challenger-baseball **406-with-full-body** (99,732 b, read).
- **Contact:** durhamregionchallengerbaseball@gmail.com (Lynn Greco, League Coordinator DRCB) · WMBA, P.O. Box 81, Whitby, ON L1N 5R7 · President Jeff Canning. All from the two pages above.
- **Currency evidence:** WMBA news items dated **Monday, August 17, 2026** ("2027 Registration is open", "2027 Rep Try Schedule") and **Wednesday, August 12, 2026** — four days before this sweep. Footer *"© 2026 Whitby Minor Baseball Association."*
- **Confidence:** **high** on existence/catchment/hook/contact; **medium** on ages and cost, both genuinely unpublished.
- **Modality + provenance:** snowball — DCF Para Sport grantee list → ParaSport Ontario club registry (`/clubs`, full enumeration) → the registry named it *"Whitby Challenger Baseball"* → **first-party leg corrected the entity**.
- **⚠ CORRECTION TO A THIRD-PARTY REGISTRY (both sides quoted):** ParaSport Ontario's record is titled **"Whitby Challenger Baseball"** and describes only *"Challenger Baseball is an adaptive baseball program designed to empower children and youth with cognitive and/or physical disabilities"* with no operator named. The operator's own site says the entity is **"Durham Region Challenger Baseball (DRCB)"**, a **Division of WMBA**, serving **all of Durham Region**. Carry the first-party name and the regional catchment; a Whitby-only row would wrongly exclude seven municipalities.
- **Already carried?** `grep -i 'challenger baseball' data/programs.csv` → **one match, `prog_challenger_baseball_barrie` (Barrie only)**. Durham is **NOT** carried. NEW — and the carried Barrie row confirms the project already models this program shape.

### Durham Steelhawks Sledge Hockey — registry-only, FIRST-PARTY LEG FAILED
- **What it is:** sledge hockey club, Whitby/Durham.
- **Catchment / hook (registry's words):** *"The Durham/Whitby Steelhawks is dedicated to the great sport of sledge hockey and promoting the participation and development of players of ALL abilities… a not-for-profit organization that benefits from assisting **people with physical disabilities** participate in the sport of sledge hockey."* Disability Specific: Any. Options: Competitive Opportunities. Named expert: Joe Millage.
- **URLs:** https://parasportontario.ca/clubs/durham-steelhawks-sledge-hockey **406-with-full-body** (90,769 b, read) · `durhamsteelhawks.ca` and `durhamsteelhawks.com` **both fail DNS** (these are my guesses, recorded so nobody reads a failed guess as an absence).
- **Contact:** the registry's email is spam-obfuscated (*"This email address is being protected from spambots"*) and it directs to *"our Facebook page"*.
- **Currency evidence:** ⚠ **NONE.** A registry record is not currency evidence. No first-party dated artifact found.
- **Confidence:** **low.** **LEAD, not a candidate** — it fails test 2 (no live own-URL), test 5 (no verifiable contact) and test 6 (no currency).
- **Next step for a verifier:** the carried row `loc_islanders_sledge_hockey` shows this project already models sledge clubs; a Durham sledge row needs the club's real surface (likely Facebook-only, which the brief puts out of scope as a source) or a phone call. ⚠ Compare `prog_/loc_` note: **Markham Islanders Sledge Hockey** is also in this registry, and it *is* carried — so the registry is a known-good discovery surface, just not a currency one.
- **Already carried?** `grep -i 'steelhawks' data/*.csv` → **no match**.

### Pickering Football Club — All Abilities soccer
- **Hook (registry's words):** *"Pickering Football Club's All Abilities soccer programs offer **children and youth with intellectual and/or physical disabilities** an opportunity to participate in specially designed recreational opportunities."* Registry catchment: *"within **Durham Region and the Greater Toronto Area**."* Disability Specific: **Any, Blind**. Named experts: Dave Sora, Kristen English.
- **URLs:** https://parasportontario.ca/clubs/pickering-football-club **406-with-full-body** (91,614 b, read) · https://www.pickeringfc.ca/ **LOADED-OK** (200, 12,471 b) — ⚠ **a SportsEngine (sportngin) site whose navigation is JS-built**; the root HTML exposes only `/opentrials`, `/pickleball`, `/rentalinformation` and news article ids. **The All Abilities page was NOT reached from the root markup.**
- **Confidence:** **medium** — hook and catchment are strong and specific, but **the first-party program page is unlocated**, so currency rests on a registry record.
- **Status:** **LEAD bordering on candidate.** Needs one browser pass or the SportsEngine page-id route (`/page/show/<id>`) to convert.
- **Already carried?** no match.

### Durham Rowing Club — adaptive rowing
- **Hook (registry's words):** *"The Durham Rowing Club is a non-profit sport and recreation club… dedicated to making the sport of rowing available to everyone in the Durham Region. **The goal of the program is to make the sport of rowing accessible to people with a broad range of disabilities and special needs.**"*
- **URLs:** https://parasportontario.ca/clubs/durham-rowing-club **406-with-full-body** (88,744 b, read) · `durhamrowingclub.ca` **fails DNS** (my guess).
- **Currency:** none first-party. **Confidence low → LEAD.**
- **Already carried?** no match.

### ⚠ THREE REGISTRY ENTRIES THAT DO **NOT** CLEAR TEST 4 — disability relevance is INFERRED, not stated
The brief's measured trap is exactly this shape, so they are recorded as **LEADS, explicitly not candidates**:
- **Durham Dragons Athletics** — *"The Dragons support an inclusive environment that supports athletes of all backgrounds and abilities."* That is inclusion prose, not an eligibility gate. No adapted stream named.
- **Pickering Rouge Canoe Club** — *"We encourage paddlers of all ages and abilities… pleased to welcome athletes of all levels of ability!"* Same shape.
- **Oshawa Kicks Soccer Club** — the registry tags it *Any, CP* but its own description is *"a not-for-profit organization dedicated to providing quality soccer programs to the Oshawa community"* with **no disability sentence at all**. The disability signal exists ONLY in the funder/registry tag — which is precisely the brief's "the hook may exist only in the FUNDER's record" case, and it needs a first-party leg before it can ship.
- **Durham Attack Volleyball Club** — its registry page rendered **empty of body content** (67,201 b of chrome only). Nothing to assess.

### ⚠ Lacrossing Barriers — a DCF grantee whose Durham footprint DOES NOT EXIST TODAY
The Durham Community Foundation funded it in **2024** (*"cover equipment rental/lease maintenance"*). Its own site settles the current picture and it points the other way.
- `lacrossingbarriers.com` **fails DNS**; `lacrossingbarriers.ca` returns **200 but is a Squarespace parking page titled "Coming Soon"** (1,104 b — the brief's blocked-200 family, arriving as a parked-domain variant); the live site is **`https://www.lacrossingbarriers.org/`** (**LOADED-OK**, 200, 25,509 b).
- It is a **Calgary-headquartered** body (*"the Autism Aspergers Friendship Society Of Calgary (AAFS Calgary)"*; phone 1 (403) 975-2557).
- Its **`/on` Ontario page** (**LOADED-OK**, 200, 15,479 b) names exactly two Ontario locations: **"Oakville Lacrossing Barriers Programs"** and **"Peterborough Information Session"**. **No Durham programme.** `/camps` (**LOADED-OK**) states *"**All camps in Calgary, AB**."*
- **Verified absence, at its grain:** *as published on the organisation's own Ontario page*, Lacrossing Barriers runs **no Durham Region programme**. Method: first-party enumeration of its full internal link set (12 paths) and a full read of `/on`, `/what-we-offer` and `/camps`. Grain: this one organisation's own site, today. It does **not** mean the 2024 grant was unspent.
- **Status: LEAD.** Its programme set (Peer Mentorship Day Program, adaptive lacrosse/dance/boxing/rugby/judo, camps, *"Your first drop-in session is FREE!"*) is worth knowing if it ever enters Durham. Contact liz@lacrossingbarriers.org / registrations@lacrossingbarriers.org.
- **Already carried?** no match.

### ParaSport Ontario itself — a provincial body with two family-facing instruments, and a named Durham partnership
Provincial (Toronto: 3701 Danforth Avenue, Toronto, ON M1N 2G2 — **the Variety Village building**, which the project already carries as `loc_variety_village`), charity 129602553RR0001, 416-426-7187. **`/partners/region-of-durham` exists** (**406-with-full-body**, 85,313 b) and states *"The Regional Municipality of Durham is committed to ensuring that people of all ages and abilities enjoy the same opportunities…"* — thin, but it evidences a standing Region-of-Durham partnership.
Family-facing instruments seen in the site's own nav and worth a verifier's time: **Equipment Rentals** (*"Adaptive equipment for rent. Daily, weekly or monthly basis."*), **Try-It Sessions**, **Play to Podium Fund Grants**, **Find a Venue**, and **free membership** (*"Join Today — Membership is free"*). ⚠ These are **provincial**, not Durham-local, so under the brief only their Durham delivery matters — but **Equipment Rentals and the Play to Podium Fund are money/kit a Durham family can actually reach**, and I did not read either page's eligibility prose to the bottom. **Recorded as a HIGH-VALUE OPEN LEAD for the province-wide layer, not claimed as a Durham find.**
- **Already carried?** `grep -i 'parasport' data/*.csv` → mentioned inside two carried rows' notes (`loc_variety_village` "Parasport Ontario partner"; `loc_islanders_sledge_hockey` records the 406). **No ParaSport Ontario row of its own.**
