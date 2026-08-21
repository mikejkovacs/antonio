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
