# W1 Waterloo — municipal sub-sweep: KITCHENER + CITY OF WATERLOO
Finder: 01_municipal_sub_kw (Opus / claude-opus-5). Swept 2026-08-21.
Method: sitemap enumeration (kitchener.ca 2,020 URLs · waterloo.ca 1,538 URLs) + direct `curl --compressed` +
raw-HTML/accordion-aware text extraction. Every page below was READ, not just status-checked.
**Accordion note:** my extractor DOES recover collapsed-accordion bodies (verified — Kitchener's Leisure Access FAQ
answers and the PAL partner accordions all came through in the raw HTML), so accordion-hidden content is included.

**Repo grep baseline (run 2026-08-21 against `data/programs.csv` + `data/local_resources.csv`):**
`Leisure Access` 0 · `PAL card` 0 · `Every Kid Counts` 0 · `Textnet` 0 · `Community Support Connections` 0 ·
`Life Made Accessible` 0 · `KW Habilitation` 0 · `Extent-A-Family` 0 · `Independent Living Waterloo` 0 ·
`KidsAbility` 0 · `Waterloo Region Family Network` 0. The 11 `local_resources.csv` "Waterloo" hits are all
other-area rows (Karis, DSOCWR, Kerry's Place, CTN Simcoe York, EmployNext KW-Barrie, etc.) — **no Kitchener or
City-of-Waterloo municipal entity is carried.** Everything below is NEW.

---

# KITCHENER

### Leisure Access (fee assistance) — City of Kitchener
- **What it is:** An annual $400-per-person credit on the household's ActiveNet account that pays for City of Kitchener and neighbourhood-association recreation programs.
- **Who runs it:** City of Kitchener, Neighbourhood Programs and Services (municipal, lower tier).
- **Which municipality:** Kitchener.
- **Catchment:** "You may qualify for Leisure Access if you are a resident of Kitchener…"
- **Disability hook:** Income-tested, NOT disability-gated — but ODSP receipt is an accepted proof of income: the accepted-documents list includes "Ontario Disability Support Program (ODSP) statement (include address portion)" and "Ontario Works (OW) statement including address and Ontario Works eligibility card". In-scope as an income-based program with a disability route in, and because it is the fee-payment rail behind the inclusion and disability programs below.
- **Ages:** No age limit stated; credits are per person listed on the application, adults 18+ must supply proof of income.
- **Cost / value:** "$400 per year for city-run programs" per person. **2026 income cut-offs (total household income BEFORE taxes)** — the page states these are LICO + 30%, based on Statistics Canada's 2023 LICO: family of one **$34,177** · two **$42,545** · three **$52,304** · four **$63,506** · five **$72,025** · six **$81,234** · seven or more **$90,442**. (CONFIRMS Phase A's $34,177 / $90,442 endpoints and fills the full table.)
- **Credit year / renewal:** "The Leisure Access funding year runs from November 1 to October 31 the following year. The last day to use 2026 Leisure Access funds is October 31, 2026." "You must reapply for Leisure Access each year. Applications for the following year are made available in October." Applications are accepted all year. ⚠ **Kitchener's year is Nov 1 – Oct 31 — it is NOT the same as the City of Waterloo's Dec 1 – Nov 30 year.** Unused funds: "you cannot carry them over to the next year / transfer them to another person or family member / redeem them for cash."
- **What the $400 CAN be spent on (verbatim list):** swimming lessons for adults and children; March Break and summer camps; aquatic leadership program; swim tickets and passes at city pools; BYLD (Building Youth Leadership Development); golf lessons, tee times, memberships and carts; leisure and older adult programs; neighbourhood association programs; Kitchener Market classes; public skating at Lions Arena and Grand River Arena; gymnasium tickets at Breithaupt Centre or Downtown Community Centre; a Kitchener Group Card.
- **What it CANNOT be spent on:** "minor sport organizations (examples: hockey, soccer, gymnastics, baseball)" — the page routes you to the minor sport organization's own fee assistance. Golf: "Funds cannot be used in the Pro Shop or for food and beverage purchases."
- **Cap:** Per-person $400; **no household or city-wide cap is published.** The page does say "Funding is based on council approval, budget availability and resident demand" and "Staff may make exceptions, on a case-by-case basis… in unique circumstances." (Absence at the grain of the two Leisure Access pages, method = full read of both.)
- **Refugee/newcomer route (CONFIRMS Phase A):** "People who have arrived in Canada as a refugee or a qualifying newcomer are eligible to apply for Leisure Access within the first year (365 days) of receiving documentation that shows immigration status. In these circumstances, proof of income is not required, but proof of arrival to Canada is." Accepted: Confirmation of Permanent Residency, Refugee Protection Claimant Documentation, or a CUAET visa — each issued within one year.
- **Bonus benefit:** free week of summer camp — "approved for Leisure Access for the current year, AND registered for at least two weeks of summer camps"; applies to city-run camps "including neighbourhood, inclusion, and aquatic camps"; request form for summer 2026 open **June 16 – August 31, 2026**.
- **How to apply:** Online form `https://form.kitchener.ca/CSD/NPS/Leisure-Access-Fee-Assistance` (LOADED-OK as a link target on the page). **Paper route (asked for explicitly):** "Paper application forms are available at any of our community centres, pools, arenas, the Kitchener Market or City Hall," and completed applications + documents are dropped off at City Hall (by appointment) "or any community centre or pool." Decision within two weeks, by email or letter.
- **URLs:** parent `https://www.kitchener.ca/recreation-and-sports/program-registration/leisure-access-fee-assistance/` LOADED-OK (200, 98,648 bytes, full body read) · child `https://www.kitchener.ca/recreation-and-sports/program-registration/using-your-leisure-access-funds/` LOADED-OK (200, 81,434 bytes) · application host `form.kitchener.ca` (link only) · in-person booking `reservation.frontdesksuite.ca/kitchener/communityservices/…` (link only).
- **Contact:** 519-741-2892 · leisureaccess@kitchener.ca · in-person appointment at City Hall — all from the Leisure Access page. Override / program-registration line 519-741-2907 (Mon–Fri 8:30–5) from the "Using your funds" page.
- **Currency evidence:** page names the **"2026 Leisure Access Annual Household Income Eligibility"** table, an October-31-**2026** deadline, and a **summer 2026** free-camp form window.
- **Confidence:** high — first-party, dated 2026, full income table and mechanics read.
- **Modality + provenance:** kitchener.ca sitemap.xml → `/recreation-and-sports/program-registration/`.
- **Already carried?** No — `grep -i 'Leisure Access'` → 0 in both CSVs.
- **Routing leads on the same page (not rows themselves):** KidSport Kitchener-Waterloo (grants for registration + equipment, ages 18 and under, `kidsportcanada.ca/ontario/kitchener-waterloo/`); House of Friendship Family Outreach Program (Region-of-Waterloo-funded, families with children 17 and under).

### Personal Assistance for Leisure (PAL) card — City of Kitchener
- **What it is:** A card that lets a person with a disability bring a support person into city-run recreation, in most cases free.
- **Who runs it:** City of Kitchener (municipal), with a named partner network across Waterloo and Wellington.
- **Which municipality:** Kitchener (issued by Kitchener; honoured well beyond it — see partners).
- **Catchment:** Not residency-restricted in the eligibility prose. "PAL cards are accepted at programs across Waterloo and Wellington Region."
- **Disability hook (QUOTED, full eligibility):** "The PAL Card is the right fit for anyone who: is 4 years of age or older; has a disability that has lasted longer than six months; has a disability that cannot be eliminated by the use of a technical aid, such as eyeglasses." Plus: "Temporary PAL cards are available for those with temporary disabilities."
- **Ages:** Cardholder **4 years or older**. **"Attendants must be 15 years of age or older. Different attendants may assist the program participant on different days."**
- **Cost / value:** "In most cases, there is no extra cost for the assistant to attend, as they are there to make sure participant can partake and enjoy the activity, and are not there to participate themselves."
- **Where accepted:** city-run public swims, public skates at arenas, community centres, golf courses (Doon, Rockway, Grey Silo).
- **Reciprocity (the accordion content — this is the part a naive extraction drops):**
  - *City of Kitchener and City of Waterloo* — municipal pools, arenas, community centres (direct leisure programs), golf courses (Doon, Rockway, Grey Silo). Partners: AR Kaufman YMCA, Bingemans, Chicopee Ski & Summer Resort, Chicopee Tube Park, Conestoga Sailing Club, Driftwood Martial Arts, Funvilla / Grand River Rocks, Games on Tap, Ken Seiling Waterloo Region Museum, Kiwanis Park, Market Sport Inc., Max's Golf Centre, Stork Family YMCA, THEMUSEUM.
  - *City of Cambridge* — aquatics, arenas, direct leisure programs, arts/culture/special events. Partners: iBowl, Cambridge Butterfly Conservatory, Cambridge Ice Centre, Dickson Bowl, Wedges N'Wood Golf Academy, YMCA of Cambridge.
  - *City of Guelph* — aquatics, arenas, direct leisure programs, arts/culture/special events, **Guelph Transit**. Partners: Guelph Transit, YMCA-YWCA of Guelph.
  - *Township of Wilmot* — Wilmot Recreation Complex (swimming, skating).
  - *Township of Woolwich* — Woolwich Memorial Centre.
  - ⚠ **Partial correction to the Woolwich claim in my task brief.** Woolwich reportedly says its PAL card is honoured by "Kitchener, Waterloo, Cambridge, Guelph and Thunder Bay." Kitchener's own partner accordion lists Kitchener, Waterloo, Cambridge, Guelph, Wilmot and Woolwich — and **does NOT list Thunder Bay**. Both sides quoted; Kitchener's page is the source for the Kitchener direction only.
- **Where it is NOT accepted (verbatim):** "The PAL card is not accepted for ticketed events held at municipal facilities that are operated by external organizations, businesses or promoters. For example: Tickets purchased for events, concerts or Kitchener Ranger hockey games offered at the Kitchener Memorial Auditorium Complex or the Waterloo Memorial Recreation Complex are not eligible." And: "Where program or facility policies require adult supervision of a child PAL card holder, the PAL card will not be accepted, and the adult participating with the child with a disability will be required to pay the admission/fee."
- **Cineplex carve-out (useful routing):** "Cineplex Entertainment Theatres (Galaxy, Cineplex Odeon, Famous Players and Silver City) do not participate in the PAL program. However, they do participate in the Access 2 Entertainment Program… apply directly through Easter Seals" — `https://access2card.ca/`.
- **How to apply:** Online at `https://form.kitchener.ca/CSD/NPS/PAL-Card-Application`, **or in person at any City of Kitchener community centre, swimming pool or Kitchener City Hall.** Requirements: name, address, phone, email, date of birth, and **two references who can confirm the disability — "We will contact both references."** Accepted reference types: "an agency or service provider – i.e. KidsAbility, Sunbeam, etc.; an occupational therapist or physiotherapist; a teacher; a doctor or nurse." **Shortcut:** "If you use MobilityPLUS, you may include your MobilityPLUS ID number… You won't need to provide references." Card is mailed on approval.
- **URLs:** `https://www.kitchener.ca/recreation-and-sports/accessibility-and-inclusion/personal-assistance-for-leisure-activities-pal/` LOADED-OK (200, 91,557 bytes) · parent `https://www.kitchener.ca/recreation-and-sports/accessibility-and-inclusion/` LOADED-OK (200, 79,159 bytes) · `form.kitchener.ca/CSD/NPS/PAL-Card-Application` (link) · `https://access2card.ca/` (link).
- **Contact:** Apply in person at any Kitchener community centre / pool / City Hall (page). Inclusion line 519-904-5793 is the nearest staffed number (from the inclusion support page).
- **Currency evidence:** Live partner accordion naming current venues; the page's application form carries a 2026 session token; PAL is cross-referenced from the 2026 inclusion-support and disability-programs pages.
- **Confidence:** high.
- **Modality + provenance:** sitemap → `/recreation-and-sports/accessibility-and-inclusion/`.
- **Already carried?** No — `grep -i 'PAL card'` → 0 in both CSVs.

### Inclusion support / inclusion membership — City of Kitchener
- **What it is:** A registered "inclusion membership" that unlocks free 1:1 support, program adaptations and accessible camps across City of Kitchener recreation.
- **Who runs it:** City of Kitchener (municipal). Membership is administered on Better Impact; program registration on ActiveNet.
- **Which municipality:** Kitchener.
- **Catchment:** City of Kitchener programs. (Kitchener/non-resident registration dates differ — 2026 spring: "Tuesday, March 10 at 8:30 a.m. for Kitchener residents / Tuesday, March 17 at 8:30 a.m. for non-residents.")
- **Disability hook (QUOTED):** "We offer inclusion support to anyone with a disability or anyone who needs support to join any of our programs." And: "If you or your child has a disability and needs support to join any City of Kitchener program, you can apply for an inclusion membership. Those with an inclusion membership can access 1:1 program support at no extra cost."
- **Ages:** All ages ("individuals of all ages, interests and abilities"). Specialised camps are age-banded (below).
- **Cost / value:** **1:1 support is free.** "These groups may provide 1:1 inclusion support at no extra cost: trained inclusion support worker; additional program staff; inclusion support volunteer." 1:1 support covers "program adaptations; redirection for safety reasons; allow for opportunities for sensory or emotional breaks; help with personal care." The *base* program fee is still payable (Leisure Access can pay it).
- **Lead time / process (the answer to "how long"):** membership application review "usually takes between five and 10 business days," then the membership is attached to the ActiveNet account; you then register for the base program AND separately register for the matching "Inclusion 1:1 Support Program" on ActiveNet — "ActiveNet will not let you proceed with registering for support if you do not have an Inclusion Membership already." If either is full, join the waitlist. Camp support is rationed: **"You can register your child for up to 2 weeks of summer camp inclusion support each year, subject to availability."**
- **Adapted / specialised programs named:** fitness, social programs, golf, board games, sensory skate with Santa, skateboarding, swimming. **Summer camps for youth with disabilities:** *YOUth Sense* (9–14; "specifically developed for participants who have a special need and/or a disability and who do not require one to one support"; low staff-to-participant ratio) and *It's All About YOUth Camp* (13–17; "designed for youth 13-17 years old with a special need and/or disability"). Both require an inclusion membership. **Golf Fore Life** — "a supportive golf program for those living with dementia," 1:1 trained caddy, Doon Valley, Tuesdays June 23 – Aug 25 / Thursdays June 25 – Aug 27, 9–11:30 a.m., $159.75+HST (10 wks) / $143.78+HST (9 wks). **Golf for people with disabilities** — basic-skills program, clubs provided, Doon Valley.
- **PSWs:** the page explicitly welcomes support "through personal support workers" and via the PAL program.
- **How to apply:** Inclusion membership form on Better Impact — `https://app.betterimpact.com/Application/Client?OrganizationGuid=739445f0-b0dc-4373-b081-64be0feaaa9f`. Then call **519-904-5793** to request support for a specific program. "Fill out the form as the person who needs inclusion support."
- **URLs:** `https://www.kitchener.ca/recreation-and-sports/accessibility-and-inclusion/inclusion-support/` LOADED-OK (200, 94,289 bytes) · `https://www.kitchener.ca/recreation-and-sports/accessibility-and-inclusion/programs-for-those-with-disabilities/` LOADED-OK (200, 80,881 bytes) · `https://www.kitchener.ca/recreation-and-sports/guides/how-to-request-inclusion-support/` LOADED-OK (200, 73,556 bytes) · Better Impact form host (link).
- **Contact:** **519-904-5793**, Mon–Fri 8:30 a.m.–5 p.m. (inclusion support page). Registration line 519-741-2907. access@kitchener.ca (from the Every Kid Counts page). Golf Fore Life: melissa.bruce@kitchener.ca / 519-783-8615.
- **Currency evidence:** 2026 spring registration dates published; 2026 Golf Fore Life dates; internal staff-mail link timestamped 2026.
- **Confidence:** high.
- **Modality + provenance:** sitemap → accessibility-and-inclusion section + `/recreation-and-sports/guides/`.
- **Already carried?** No.

### Every Kid Counts — City of Kitchener
- **What it is:** The donation-funded program that pays for free 1:1 inclusion workers so children and youth with disabilities can attend City of Kitchener summer camps, plus five weeks of accessible camps.
- **Who runs it:** City of Kitchener (municipal), funded by donations and community grants; supported by Canada Summer Jobs and the Waterloo Region Community Foundation.
- **Which municipality:** Kitchener.
- **Catchment:** "helps to make camp an option for every child and young person in Kitchener."
- **Disability hook (QUOTED):** "Every Kid Counts provides free 1:1 support for children and youth with disabilities at City of Kitchener summer camps. We also offer five weeks of accessible camps."
- **Ages:** Children and youth (camp ages; the specialised camps run 9–14 and 13–17).
- **Cost / value (the number that matters):** "The average cost of a city camp is between $115 to $230 per week. The approximate cost for a week of inclusion support would be $700. Without the Every Kid Counts program, it would cost between $815 and $930 for a child with a disability to attend camp." **i.e. roughly $700/week of value, delivered free.**
- **Scale (2025 actuals, published):** "139 local children and youth with inclusion support at summer camp; 243 weeks of support for children and youth with disabilities; 41 knowledgeable inclusion support workers."
- **How to apply:** There is no separate EKC application — "Learn how to request support on our inclusion support page," i.e. the inclusion membership + 519-904-5793 route above. **This is the operational fact a family needs: you access Every Kid Counts by getting an inclusion membership.**
- **URLs:** `https://www.kitchener.ca/recreation-and-sports/accessibility-and-inclusion/every-kid-counts/` LOADED-OK (200, 84,008 bytes) · donation page `https://www.kitchener.ca/taxes-utilities-and-finance/donations-for-every-kid-counts/` LOADED-OK (200, 41,983 bytes).
- **Contact:** access@kitchener.ca ("Send us an email if you prefer a paper form"); inclusion line 519-904-5793.
- **Currency evidence:** "Thank you to everyone who joined us for this year's Every Kid Counts Day" + 2025 outcome figures published as the most recent year.
- **Confidence:** high.
- **Modality + provenance:** sitemap → accessibility-and-inclusion.
- **Already carried?** No.

### Assistive devices at City of Kitchener facilities
- **What it is:** A published, facility-by-facility inventory of assistive equipment kept at Kitchener community centres, pools, arenas and parks — not a lending or funding program.
- **Who runs it:** City of Kitchener (municipal).
- **Which municipality:** Kitchener.
- **Catchment:** City of Kitchener facilities.
- **Disability hook (QUOTED):** "We equip our facilities with assistive devices to reduce the barriers for entry for people with disabilities."
- **Ages:** Not age-gated.
- **Cost / value:** Nothing to apply for and no fee stated — the devices are on site. Examples read from the table: Breithaupt Centre — wheelchair, commode chair, pool lifts, accessible showers (bench, handheld head), ramp/stair pool entry; Downtown Community Centre — wheelchairs, walkers, canes, elevator, FM system/sound field, smartboard; Doon Pioneer Park and Huron — **adult change table**; Centreville Chicopee and Mill-Courtland — screen magnification software; Country Hills — wheelchair lift to the stage, PPA receiver in the gym; Rockway Centre — wheelchairs, elevator, ramp entry, evacuation chair, PA system; Stanley Park — wheelchair, accessible showers.
- **How to apply:** No application — attend the facility. (⚠ **This settles the Phase A open question**: "assistive devices" on kitchener.ca is a **facility equipment inventory**, NOT a device-funding program and NOT an ADP-style benefit. A row implying Kitchener funds assistive devices would be wrong.)
- **URLs:** `https://www.kitchener.ca/recreation-and-sports/accessibility-and-inclusion/assistive-devices/` LOADED-OK (200, 78,341 bytes).
- **Contact:** No dedicated contact on the page; the section's contact is the inclusion line 519-904-5793.
- **Currency evidence:** Live inventory table naming currently-open facilities; page sits in the maintained 2026 accessibility-and-inclusion section.
- **Confidence:** high for what it is; the *value* to a family is informational, so a verifier may downgrade it to a facility attribute rather than a program row.
- **Modality + provenance:** sitemap → accessibility-and-inclusion.
- **Already carried?** No.

### Textnet — City of Kitchener
- **What it is:** A TTY-to-text relay line for reaching City of Kitchener staff without speaking on the phone.
- **Who runs it:** City of Kitchener (municipal).
- **Which municipality:** Kitchener.
- **Catchment:** Anyone contacting City of Kitchener staff.
- **Disability hook (QUOTED):** "If you're deaf, deafened, hard-of-hearing or speech impaired, you can use Textnet to contact staff."
- **Ages:** Not age-gated.
- **Cost / value:** Free access line.
- **How it works (QUOTED):** "With Textnet, you can use your TTY communication device to convert the communication with our staff to a pop-up text message on your computer screen. This creates an online conversation with staff. Several staff members are trained to use Textnet technology. Incoming calls can be easily redirected to our internal users. If needed, we can use conference calling to communicate with multiple people at once."
- **How to apply:** No application — "Call 1-866-969-9994 to access Textnet."
- **URLs:** `https://www.kitchener.ca/recreation-and-sports/accessibility-and-inclusion/textnet/` LOADED-OK (200, 72,524 bytes).
- **Contact:** **1-866-969-9994** (from that page).
- **Currency evidence:** Live page in the maintained accessibility section; toll-free number published.
- **Confidence:** medium-high — the entity and number are certain; the page is undated and TTY relay is an aging technology, so a verifier should test the number before shipping it as the recommended deaf-access route. ⚠ Settles the Phase A open question: **Textnet is a communication access channel, not a benefit.**
- **Modality + provenance:** sitemap → accessibility-and-inclusion.
- **Already carried?** No — `grep -i Textnet` → 0.

### Accessible golf cart — Doon Valley Golf Course (City of Kitchener)
- **What it is:** A single adaptive golf cart at the City's Doon Valley course that lets a wheelchair user or golfer with mobility limits play.
- **Who runs it:** City of Kitchener Golf (municipal); cart funded by donations via the Kitchener-Waterloo Golf Committee.
- **Which municipality:** Kitchener.
- **Catchment:** Doon Valley Golf Course.
- **Disability hook (QUOTED):** "Doon Valley Golf Course offers an accessible golf cart, allowing golfers, who use a wheelchair or have mobility challenges, to enjoy a round at one of the area's best courses." Features listed: drive onto greens and tees, 350-degree swivel seat, elevating seat, ergonomic controls.
- **Ages:** Not stated.
- **Cost / value:** No separate fee published; normal green fees apply. **Leisure Access credit can be used for golf carts** (per the Leisure Access "using your funds" list) — the two combine.
- **How to apply:** "call us at 519-741-2949, or send us an email - we would love to set up a time to show you how the cart works."
- **URLs:** `https://www.kitchener.ca/recreation-and-sports/accessibility-and-inclusion/accessible-golf-carts/` LOADED-OK (200, 73,325 bytes).
- **Contact:** 519-741-2949 (that page).
- **Currency evidence:** Live YouTube Short demo linked; cross-referenced from the 2026 disability-golf programs page.
- **Confidence:** medium-high (narrow, single-asset).
- **Already carried?** No.

### Life Made Accessible / NAAW AccessAbility Tradeshow & Conference
- **What it is:** A free two-day accessibility tradeshow and conference during National AccessAbility Week, run by a standing multi-agency committee that Kitchener co-chairs.
- **Who runs it:** Life Made Accessible committee — City of Kitchener, City of Waterloo, City of Cambridge, Region of Waterloo, Canadian Hearing Services, Community Support Connections, Extent-A-Family Waterloo Region, Independent Living Waterloo Region, KW Access-Ability, KW Habilitation, Vision Loss Rehabilitation, Waterloo Region Family Network. (Municipal + charity, region-wide.)
- **Which municipality:** Hosted in Kitchener (Ken Seiling Waterloo Region Museum, 10 Huron Road, Kitchener); committee is region-wide.
- **Catchment:** Waterloo Region.
- **Disability hook (QUOTED):** "We're bringing together innovators, professionals and experts to showcase products and services that support people with disabilities, their families, and extended networks."
- **Ages:** All.
- **Cost / value:** "Cost: FREE." Includes "guest speakers, workshops, more than 50 vendors, TFH Sensory Room, a free Mobility Clinic, in-person product testing."
- **How to apply:** Free; workshops need registration via Eventbrite (linked). Tradeshow page `https://ilwr.ca/accessibility-tradeshow/`.
- **URLs:** `https://www.kitchener.ca/recreation-and-sports/accessibility-and-inclusion/life-made-accessible/` LOADED-OK (200, 91,557 bytes) · `https://ilwr.ca/accessibility-tradeshow/` (link, not independently fetched) · Eventbrite listing (link).
- **Contact:** No direct contact on the page; committee members listed.
- **Currency evidence:** **Dated 2026 program** — NAAW May 31–June 6 2026; tradeshow June 1 (11 a.m.–7 p.m.) and June 2 (9 a.m.–4 p.m.) 2026, with a named 2026 session list (Independent Living Waterloo Region on "Direct Funding: Self Managed Attendant Services," Canadian Hearing Services ASL, etc.).
- **Confidence:** high for the event; annual/recurring.
- **⚠ HIGH-VALUE SIDE FINDING for the wider sweep:** this page is a **verified 12-member roster of the disability-service organisations active in Waterloo Region** — a ready-made provider set for sibling finders (Extent-A-Family Waterloo Region, Independent Living Waterloo Region, KW Access-Ability, KW Habilitation, Community Support Connections, Waterloo Region Family Network, Vision Loss Rehabilitation, Canadian Hearing Services). **None of these is currently in `data/local_resources.csv` (grepped, all 0).**
- **Already carried?** No.

### Assisted sidewalk and windrow clearing — City of Kitchener
- **What it is:** The City (or its contractor) clears the public sidewalk in front of an approved resident's home and the windrow at the end of their driveway, free, after every snowfall over 2.5 cm.
- **Who runs it:** City of Kitchener (delivery) + **Community Support Connections (CSC)** (application, eligibility assessment, home visit) — municipal + charity partnership.
- **Which municipality:** Kitchener.
- **Catchment:** "Must live in Kitchener."
- **⚠ CONFIRMS the Phase A claim, from the City's own live page.** Phase A said: "From fall 2025 the application, eligibility assessment and home visit are run by Community Support Connections (CSC), not the City; the City and its contractors still do the clearing. Both new and existing clients must reapply through CSC." The City's page today says, verbatim: *"Starting in the fall of 2025, Community Support Connections (CSC) will partner with the City to help deliver the program. CSC will manage the application and registration process for the program. As part of their assessment, they will check financial details and conduct a home visit to confirm the applicant is eligible for the program. The City and its contractors will continue to deliver the assisted snow clearing services included in the program… **Both current and new clients must apply using this process by the identified deadline.**"* Phase A is correct in every particular.
- **Disability hook (the full criteria, verbatim):**
  > "Must be 65 years-old or older. **OR** Have a disability that prevents you from removing snow. **AND** Must live in Kitchener. Live in a single-family, semi-detached or duplex home and be the owner of that property. **OR** Rent a single-family, semi-detached or duplex home and have a written contract with the landlord confirming that you are responsible for snow clearing at that property. Have no person living in the same home who is physically capable of snow removal. The total gross household income for all people aged 18 or over living in the same home must not be above $46,000. Sign an agreement stating the City is not liable for any property or other damage that may arise from the services being provided."
  Note the disability branch is **not** age-gated — a working-age resident with a disability qualifies. No medical documentation requirement is published; CSC's assessment is a financial check plus a home visit.
- **Ages:** 65+ OR any age with a qualifying disability.
- **Income test:** **$46,000 total gross household income** for all household members 18+. (This is the same figure as the City of Waterloo's two-or-more-person limit — see the Waterloo block — but Kitchener applies it to the whole household regardless of size, with no separate single-person figure. That is a real, quotable difference between the two cities.)
- **What is cleared:** "the sidewalk in front of each approved client's home and the windrow (the pile of snow at the bottom of the driveway that is left after a snowplow clears the street) at the end of their driveway **within 24 hours after a snowfall of more than 2.5 cm (1 inch)**." **The driveway itself is not included** — the City states separately, "Why can't the city remove snow that was plowed into my driveway? It is too costly and time-consuming."
- **Cost / value:** Free to approved clients. (Kitchener does not plow sidewalks generally — "Budget constraints prevent us from offering this service" — so this is a genuine exception, not a universal service.)
- **Cap / waitlist:** ⚠ **None published.** Absence recorded at the grain of the City's snow-removal page and its FAQ page (both read in full, 2026-08-21). Unlike Waterloo, Kitchener does NOT say "space is limited". A verifier should not assert an uncapped program from this alone; CSC may ration at its end.
- **⚠ APPLICATION WINDOW — THE PAGE IS SHOWING A STALE DEADLINE.** Verbatim today: *"Applications are considered for the 2025/2026 winter season until **September 8, 2025**. Any applications received outside of these dates will be considered for the next season's service delivery."* **Read on 2026-08-21 — that deadline is eleven months past and the 2026/2027 window has not been posted.** The shape of the rule (a hard early-September cut-off, roughly two weeks from now if it repeats) is what matters for a row; the specific date must NOT be shipped as current. Recommend a verifier re-checks this page in September 2026 or calls CSC. This is exactly the "live-looking page carrying a dead date" pattern.
- **How to apply:** "contact Community Support Connections at **519-772-8787 Ext. 213** or email **info@cscmow.org**." (⚠ Note: CSC's extension is **213** and the email domain is **cscmow.org**, not the organisation's web domain. Phase A gave the phone as 519-772-8787 without the extension — same number, and the extension is the operational detail.) City questions: Corporate Contact Centre **519-741-2345**.
- **URLs:** `https://www.kitchener.ca/living-in-kitchener/leaves-snow-and-garbage/snow-removal/` LOADED-OK (200, 81,307 bytes) · `https://www.kitchener.ca/living-in-kitchener/leaves-snow-and-garbage/snow-removal-questions/` LOADED-OK (200, 70,887 bytes) · `https://communitysupportconnections.org/help-at-home/` (linked from the City page; not independently fetched by me — a sibling finder should).
- **Currency evidence:** The fall-2025 CSC transition is described in the present/future tense on a live page; a 2016 council report on winter sidewalk maintenance is linked as the policy basis. **The 2025 application deadline is itself the freshness defect flagged above.**
- **Confidence:** high on eligibility and mechanics; **medium-low on the deadline**, which is demonstrably stale.
- **Modality + provenance:** sitemap → `/living-in-kitchener/leaves-snow-and-garbage/`.
- **Already carried?** No — `grep -i 'Community Support Connections'` → 0 in both CSVs. **CSC is a new provider candidate for Waterloo Region.**
- **Adjacent (paid, not a benefit — routing knowledge):** the same page names two agencies that sell snow removal to "seniors or anyone who cannot clear their sidewalks": **Community Support Connections** (519-772-8787 ext. 213) and **The Working Centre** (519-743-1151). Neither is free, but both are real local disability/senior-serving bodies.

### Property tax deferral for low-income disabled persons — Region of Waterloo By-law 98-048, applied for through the City of Kitchener
- **What it is:** A deferral (not a rebate, not a cancellation) of the reassessment-driven *increase* in residential property tax, for a homeowner receiving ODSP or GIS.
- **Who runs it:** **Regional Municipality of Waterloo** sets the policy (By-law 98-048); **each Area Municipality's Treasurer administers it** — so the City of Kitchener takes the application from a Kitchener homeowner, the City of Waterloo from a Waterloo homeowner, etc. Regional policy + lower-tier delivery.
- **Which municipality:** Kitchener (this application route); the underlying policy is **region-wide across every Area Municipality in Waterloo Region**.
- **Catchment (policy wording):** "applications for tax relief will be accepted and processed by the Area Municipality in which the individual resides."
- **⚠ THE ANSWER TO THE HIGH-VALUE QUESTION — YES, ODSP RECIPIENTS UNDER 65 QUALIFY.** I opened the Region's policy PDF itself (Phase A never did). It defines two separate, parallel eligible groups, and only the seniors one carries an age test:
  > "b) For the purposes of this policy, a **low-income senior** is a person who is **65 years of age or older** and in receipt of an increment paid under the Guaranteed Income Supplement Program (GIS)…
  > c) For the purposes of this policy, a **low-income disabled person is a person in receipt of an increment paid under the Ontario Disability Support Program Act (ODSP)** [formerly known the Family Benefits Act (Ontario)]"
  **There is no age qualifier on the disabled-person branch.** Kitchener's own page states the same in plainer words: *"If you receive either the Guaranteed Income Supplement for seniors or if you have a disability, and you receive support through the Ontario Disability Support Program, you can apply for a property tax deferral."*
- **Ages:** No age limit on the ODSP branch. (65+/GIS is the separate seniors branch.)
- **Disability hook:** ODSP receipt is the whole test. The application form requires, for "Disabled Persons: Proof of receipt of support under the Ontario Disability Support Program (ODSP)". Spouses are covered: eligible persons include "low-income seniors, low-income disabled persons **or the spouse of such eligible persons** owning and occupying property in the residential/farm property class."
- **Mechanics — deferral vs cancellation vs rebate (settled):** **Deferral only.** "Tax relief shall be in the form of a **deferral** of the annual eligible amount." Nothing is forgiven. "**Tax relief granted in this policy will not be subject to interest charges.**" "Annual eligible amounts shall be **deferred until the property is sold or transferred**, at which time the total amount deferred, including any part year portions, becomes a debt payable to the applicable Area Municipality." And: "If at any time, an eligible person… **ceases to be an eligible person**, all tax relief ceases and all amounts previously deferred… become a debt payable." (The Region's *rebate* policy, By-law **98-049**, is a separate document and is for **charities occupying commercial or industrial property** — 50% of taxes paid. It is NOT an individual benefit. Do not conflate the two.)
- **Cost / value — this is small, and a row must say so:** the deferral applies only to **assessment-related tax increases in a reassessment year**, not to the whole bill. "b) the first **3.0%** of tax increases are the responsibility of the property owner; c) for tax increases greater than 3.0%, applications will be accepted for deferrals where **the impact exceeds $50.00**; d) tax increases are the difference between the total taxes levied on the property in the year preceding reassessment and the total taxes levied in the year of a reassessment." Kitchener's own form computes it line by line: (a) previous year total tax, (b) current year total tax, (c) tax increase, (d) "Owners cost (First 3% = 3% of previous year tax)", (e) "Amount to be deferred* … *must exceed $50.00".
- **Other conditions read off the policy:** must own AND occupy as principal residence; "assessed as the owner of the property… for a period of not less than **one year** immediately preceding the date of application"; "No tax relief shall be allowed to an eligible owner in respect of residential real property for **more than one (1) single family dwelling unit** in a given year"; for buildings of 2–6 units, relief is "granted on a prorated basis for the unit occupied by the eligible owner only"; "Tax relief applies to **current taxes only, not tax arrears**"; jointly-held property requires all non-spouse co-owners to qualify; amounts are not transferable to deceased owners. "Spouse" is defined broadly (married, cohabiting ≥1 year, shared child, or a cohabitation agreement).
- **⚠ Renters do NOT qualify.** Ownership and occupancy are both required. This is the single most important disqualifier for a working-age ODSP recipient, and it should be on the row.
- **Deadline:** "**applications must be submitted on or before November 1st in the year for which the application applies**" and "**applications must be made annually** to the Area Municipality to establish continued eligibility." Kitchener's page repeats: "Submit your application by November 1 of the tax year for which the application applies. Applications must be submitted annually."
- **How to apply (Kitchener route, with the actual form):** complete the City's PDF **Application for Tax Deferral** and mail it to *Financial Services – Revenue Division, City of Kitchener, PO Box 1113, Kitchener, ON N2G 4R6*, **or** drop it in the payment boxes on the first floor of City Hall (200 King St. West). Tick "Low Income Disabled Person", attach ODSP proof, sign to confirm you have read the Region's policy.
- **URLs:** page `https://www.kitchener.ca/taxes-utilities-and-finance/property-taxes/tax-adjustments-rebates-and-deferrals/` LOADED-OK (200, 66,953 bytes) · **policy PDF** `https://www.kitchener.ca/media/1dxbqfqq/fin_rev_tax_deferral_policy.pdf` LOADED-OK (200, 24,038 bytes, application/pdf, 4 pages, text extracted with pypdf) · **application PDF** `https://www.kitchener.ca/media/nd4l52nn/fin_rev_tax_deferral_application.pdf` LOADED-OK (200, 37,702 bytes, 2 pages, extracted) · charities-rebate policy PDF `https://www.kitchener.ca/media/34ipmxss/fin_rev_region_of_waterloo_policy_on_charities_rebate.pdf` LOADED-OK (200, 38,519 bytes, 6 pages, extracted — organisations only, out of scope for individuals).
- **Contact:** revenuecustomerservice@kitchener.ca · **519-741-2450** · City Hall, 200 King St. West, Kitchener (all from the tax page and the form itself).
- **Currency evidence:** ⚠ **Weak, and this is the caveat that matters.** The governing by-law is 1998, amended June 27 2001, and the policy PDF carries no revision date after that. The page is live and links a working form, and the City's revenue division publishes it as current, but nothing on either document is dated later than 2001. The `_gl` session tokens on the sibling application links resolve to 2026. **Recommend a verifier phone 519-741-2450 to confirm the November 1 deadline and the 3%/$50 thresholds before shipping dollar mechanics.**
- **Confidence:** **high** that the program exists, is disability-gated on ODSP with no age limit, is deferral-only and is applied for at the lower tier. **Medium** on the numeric thresholds' currency (1998/2001 policy).
- **Modality + provenance:** kitchener.ca sitemap → `/taxes-utilities-and-finance/property-taxes/` → the two `/media/` PDFs linked in the "Seniors and disability tax deferrals" section.
- **Already carried?** No.
- **⚠ CROSS-AREA NOTE for the orchestrator:** because the policy is Regional (By-law 98-048) and administered by every Area Municipality Treasurer, **this is ONE program with seven+ application routes** (Kitchener, Waterloo, Cambridge, North Dumfries, Wellesley, Wilmot, Woolwich). The Cambridge and township finders will find the same by-law. It should be modelled once with per-municipality contacts, not seven times.

### Out-of-scope items checked and rejected on kitchener.ca (recorded so nobody re-sweeps them)
- **Travel assistance grant** (`/taxes-utilities-and-finance/grants-and-incentives/travel-assistance-grant/`, LOADED-OK 200, 65,609 bytes) — Kitchener residents **18 or under** travelling to sanctioned sport championships or cultural events more than 500 km round trip; $50/$100/$200 individual, teams to a max $1,000. **Full eligibility prose read — there is NO disability hook and no adaptive-sport stream.** Out of scope per the brief's "generic programs with no disability hook" rule. Noted only so it is not re-derived.
- **Ontario Senior Homeowners' Property Tax Grant** — Kitchener merely links `ontario.ca`; provincial and 65+, out of scope twice over.
- **Section 357 tax cancellation/reduction** — for fire, demolition, repairs, changed use or "gross and manifest error." No disability hook. Deadline February 28 of the following year, form at `form.kitchener.ca/FIN/REV/Tax-adjustment-application`.
- **Charities property tax rebate (By-law 98-049)** — 50% rebate, but only for registered charities/similar organisations occupying **commercial or industrial** property. Organisational, not a family benefit. (Could matter to a small disability charity as an operator, not to a Care Receiver.)

---

# WATERLOO (CITY)

### Fee Assistance (Leisure Access) — City of Waterloo
- **What it is:** A $400-per-person-per-year credit on a City of Waterloo recreation account for recreation, sport and arts programs.
- **Who runs it:** City of Waterloo (municipal, lower tier).
- **Which municipality:** Waterloo. **Separate program and separate application from Kitchener's — a family that moves between the two cities must reapply.**
- **Catchment:** "You can apply if you: live in Waterloo…"
- **Disability hook:** Income-tested with no explicit disability gate. ⚠ **And unlike Kitchener, the City of Waterloo does NOT name ODSP or OW as accepted proof.** Verbatim, the whole document requirement is: *"For each adult in your household, you need: proof of income – such as a tax return or **benefit statement**; proof of address – if not listed on your income document."* A "benefit statement" would in practice cover an ODSP statement, **but the page does not say so and a row must not claim it does.** This is a real, quotable divergence from Kitchener's explicit list. (Grain: the fee-assistance page, read in full 2026-08-21; the linked program policy PDF could not be read — see below.)
- **Ages:** Not age-gated; per-person credit, proof of income required for each adult.
- **Cost / value:** "$400 credit per person, per year."
- **Credit year and renewal (CONFIRMS Phase A verbatim):** *"credits run from **December 1 to November 30** each year; you must reapply every year; credits are **not refundable or transferable**."* ⚠ **Note the contrast: Kitchener's year is November 1 – October 31.** Two adjacent cities, two different credit years — a real trap for a family that uses both.
- **Income limits — ⚠ THE 6+ FIGURES PHASE A WAS MISSING.** Annual income **before taxes**, from the live table: 1 person **$26,926** · 2 **$33,519** · 3 **$41,208** · 4 **$50,032** · 5 **$56,744** · **6 $64,000** · **7+ $71,254**. (Phase A's 1–5 figures are confirmed exactly; 6 and 7+ are new.) ⚠ **Waterloo's limits are dramatically lower than Kitchener's at every household size** — a family of four qualifies in Kitchener at $63,506 but must be under $50,032 in Waterloo. Worth surfacing to a caregiver directly.
- **What the credit covers (verbatim):** "city-run recreation programs; **affiliated minor sports**; arts and culture programs." ⚠ **This is the opposite of Kitchener, which explicitly excludes minor sport organizations.** Both quoted; the difference is real.
- **Refugee/newcomer route:** "If you arrived in Canada as a refugee within the past year, you need: proof of permanent residency or refugee status for each family member." (Narrower wording than Kitchener's 365-day / CUAET-inclusive list.)
- **How to apply:** Online at `https://forms.waterloo.ca/Recreation/Fee-assistance-for-leisure-access-program`. **Paper/in-person route (asked for explicitly): there is NO drop-in paper form — you must book an appointment.** Verbatim: *"apply in person – email lynn.dicksegley@waterloo.ca to book an appointment."* "Documents must be in a digital format. We accept clear photos." Decision by email within 2 weeks.
- **⚠ BROKEN LINK ON THE LIVE PAGE — a finding in itself.** The page says *"For complete program information, read the Fee Assistance Leisure Access Program Policy (PDF)"* and **the anchor's `href` is empty** — the link goes nowhere. The authoritative policy document is therefore unreachable from the City's own page, which is why the ODSP-proof question above cannot be closed from the source.
- **URLs:** `https://www.waterloo.ca/recreation-and-sports/apply-for-financial-and-inclusion-support/apply-for-fee-assistance/` LOADED-OK (200, 72,705 bytes) · parent `https://www.waterloo.ca/recreation-and-sports/apply-for-financial-and-inclusion-support/` LOADED-OK (200, 53,361 bytes) · policy PDF **DEAD LINK (empty href)** · application host `forms.waterloo.ca` (link).
- **Contact:** lynn.dicksegley@waterloo.ca (named staff, from the page). Section contact: inclusion@waterloo.ca · 519-886-1177 ext. 27249.
- **Currency evidence:** Live income table; page is part of the 2026 waterloo.ca rebuild (sitemap `lastmod` 2026-08-17 on the site root). Weaker than Kitchener's, which labels its table "2026".
- **Confidence:** high on the figures and mechanics; medium on whether ODSP alone is sufficient proof (unstated, and the policy PDF link is broken).
- **Modality + provenance:** waterloo.ca sitemap.xml → `/recreation-and-sports/apply-for-financial-and-inclusion-support/`.
- **Already carried?** No.
- **Routing leads named on the page:** Canadian Tire Jumpstart (ages 4–18); House of Friendship Family Outreach Program (Waterloo branch, Region-funded, children 17 and under); KidSport Kitchener-Waterloo (18 and under).

### Personal Assistant for Leisure (PAL) card — City of Waterloo
- **What it is:** Waterloo's own PAL card letting a support person attend city programs with the cardholder at no extra cost.
- **Who runs it:** City of Waterloo (municipal). **A separate application from Kitchener's, though the card is honoured across both.**
- **Which municipality:** Waterloo (issued); honoured across Waterloo Region and Wellington.
- **Catchment:** Not residency-restricted in the eligibility prose.
- **Disability hook (QUOTED, full eligibility):** "Apply if you: are **4 years or older**; have a **disability that lasts longer than 6 months and is not corrected by an aid (such as glasses)**." Temporary: "You can apply for a temporary PAL card if you: are 4 years or older; have a **temporary disability and are expected to make a full recovery**."
- **Ages:** Cardholder 4+. **Attendant "must be at least 15 years old." "You can choose different attendants for different activities."**
- **Cost / value:** "In most cases, there is no extra charge for your PAL attendant." ⚠ **The exception, verbatim:** *"If the activity has its own supervision age rules (for example, swimming), the attendant must follow those rules and **may need to pay if they also participate**."*
- **Documents:** "two references who can confirm your disability… We will contact both references." References: "an agency or service provider; an occupational or physiotherapist; a teacher; a doctor or nurse." **MobilityPLUS shortcut:** "If you use MobilityPLUS, you may include your MobilityPLUS ID number… You won't need to provide references." (Identical in substance to Kitchener's — the two cities run one aligned scheme with two front doors.)
- **Reciprocity (accordion content) — ⚠ THIS SETTLES THE WOOLWICH/THUNDER BAY QUESTION IN MY BRIEF.** Waterloo's own partner accordions list exactly five jurisdictions: **Waterloo and Kitchener** (aquatics, arenas, most city-run programs, community centres, golf courses Doon/Rockway/Grey Silo; partners AR Kaufman YMCA, Bingemans, **Chicopee Ski Club & Summer Resort – "Monday to Friday, 2, 4, or all-day pass only"**, Chicopee Tube Park, Conestoga Sailing Club, Driftwood Martial Arts, Funvilla, Games on Tap, Kiwanis Park, **KW Symphony**, Market Sports Inc., Max's Golf Centre, Stork Family YMCA, THE MUSEUM, Waterloo Region Museum); **Cambridge**; **Guelph** (including **Guelph Transit**); **Township of Woolwich** (Woolwich Memorial Centre); **Township of Wilmot** (Wilmot Recreation Complex — swimming, skating); plus an **Access 2 Entertainment** accordion. **Thunder Bay is NOT listed by Waterloo either.** Both cities' own pages agree with each other and both omit Thunder Bay; the Woolwich claim is not corroborated from the Kitchener/Waterloo side and should be checked against woolwich.ca by whoever holds the townships. (Both sides quoted: Woolwich reportedly names "Kitchener, Waterloo, Cambridge, Guelph and Thunder Bay"; Waterloo's live page names Waterloo/Kitchener, Cambridge, Guelph, Woolwich, Wilmot.)
- **Differences from Kitchener's list worth noting:** Waterloo names **KW Symphony** and **Waterloo Region Museum** as partners; Kitchener names **Ken Seiling Waterloo Region Museum** (same venue) but not KW Symphony. Kitchener's list includes THEMUSEUM; so does Waterloo's. Waterloo's list omits Kitchener's Cineplex/Access-2 explanation from the body but carries its own Access 2 accordion pointing at `https://access2card.ca/participating-venues/?province=4`.
- **How to apply:** Online only per this page — `https://forms.waterloo.ca/PAL-Card-Application`. "If approved, we will mail your PAL card to you." (⚠ Unlike Kitchener, **no in-person paper route is published.** Absence at the grain of this page, method = full read.)
- **URLs:** `https://www.waterloo.ca/recreation-and-sports/apply-for-financial-and-inclusion-support/apply-for-a-personal-assistant-for-leisure-pal-card/` LOADED-OK (200, 78,743 bytes) · `forms.waterloo.ca/PAL-Card-Application` (link) · `https://access2card.ca/participating-venues/?province=4` (link).
- **Contact:** **519-747-8512**, or lynn.dicksegley@waterloo.ca — both from the page.
- **Currency evidence:** Live partner accordion with venue-specific 2026-style restrictions (the Chicopee pass rule); part of the current waterloo.ca information architecture.
- **Confidence:** high.
- **Already carried?** No.

### Inclusion support / inclusion membership — City of Waterloo
- **What it is:** Free adapted or 1:1 support from trained inclusion staff so a person with a disability can take part in City of Waterloo programs.
- **Who runs it:** City of Waterloo (municipal), Inclusion Services.
- **Which municipality:** Waterloo. **⚠ Explicitly open to non-residents: "you don't need to live in Waterloo to apply."** That makes it usable by a family in a neighbouring township — worth surfacing.
- **Catchment:** Any City of Waterloo program; applicant need not live in Waterloo.
- **Disability hook (QUOTED):** "Get inclusion support to join city programs. Support is free and provided by trained inclusion staff." Staff "adapt activities to meet your needs" and "provide 1:1 or shared support." The camps stream is explicitly "for youth… with diverse needs or a disability."
- **Ages:** All ages for the membership; Adapted Discovery Camp is 10–14.
- **Cost / value:** **Free.** Registering a private support worker is also free.
- **⚠ Lead time and the rationing rule — verbatim:** *"Ask for inclusion support as soon as you register for your program: **support depends on staff availability**."* Membership form "takes about 10 to 15 minutes"; "**staff follow up within 2 weeks**"; "A membership is required to receive support from inclusion staff." (Waterloo's turnaround is 2 weeks vs Kitchener's 5–10 business days; Waterloo does not publish a per-child weekly cap the way Kitchener caps camp support at 2 weeks/year.)
- **Private support workers:** "private support workers can come to any City of Waterloo program; it's free to register a private support worker; private support workers must be at least 15 years old." Separate registration form.
- **Adapted / inclusive camp — Adapted Discovery Camp:** "a summer day camp for youth **ages 10 to 14 with diverse needs or a disability**." Details: **July 20 to 24, 8:45 a.m.–4:15 p.m.**, at the Waterloo Memorial Recreation Complex, "**1 staff for every 3 campers**", "led by trained inclusion support workers." Requires an inclusion membership at registration; consent form due **June 1, 2026**. ⚠ **Live status today: "This camp is now full - join the waitlist instead."** A row should say the camp exists and fills, not that it is open.
- **How to apply:** Inclusion membership — `https://form.jotform.com/CityofWaterloo/Inclusion-Services-Application-Form`. Private support worker — `https://form.jotform.com/CityofWaterloo/private-support-worker`. Camp registration via ActiveWaterloo + `https://forms.waterloo.ca/Camps/Adapted-Discovery-Camp-consent-form`.
- **URLs:** `https://www.waterloo.ca/recreation-and-sports/apply-for-financial-and-inclusion-support/get-inclusion-support/` LOADED-OK (200, 73,994 bytes) · **camp info package PDF** `https://media-002-ca.cdn.govstack.com/waterloo-013-ca/media/a0rkmi4i/adapted-discovery-camp-information-package-2026.pdf` LOADED-OK (200, 196,267 bytes, application/pdf) · JotForm + ActiveWaterloo links.
- **Contact:** **inclusion@waterloo.ca** · **519-886-1177 ext. 27249** (from the page).
- **Currency evidence:** **2026-dated camp package filename and a June 1, 2026 consent deadline; the camp is marked full, which only a maintained page says.** Strong.
- **Confidence:** high.
- **Modality + provenance:** waterloo.ca sitemap → recreation section.
- **Already carried?** No.

### Sensory backpacks — City of Waterloo
- **What it is:** A free sensory-regulation kit any visitor can sign out at the desk of five City of Waterloo facilities and use for the length of the visit.
- **Who runs it:** City of Waterloo Inclusion Services (municipal).
- **Which municipality:** Waterloo.
- **Catchment:** Anyone visiting the named city facilities (no residency test stated).
- **Disability hook (QUOTED):** "While available to all, sensory backpacks are **designed to support people with sensory processing needs** when they're visiting city facilities."
- **Ages:** "Sensory backpacks are available for **all ages**, but you must be **13 or older to sign one out**."
- **Cost / value:** **Free.** Contents, verbatim: "reduce sensory input – sunglasses, noise-cancelling headphones; increase sensory input – fidget tools, chair band; support self-regulation and communication – **Picture Exchange Communication System (PECS)**, timer, drawing pad."
- **How to apply:** No application. "Sign out a sensory back[pack] at the customer service desk" at **Albert McCormick Community Centre · RIM Park Manulife Sportsplex & Healthy Living Centre · Waterloo Memorial Recreation Complex and Community Pavilion · City of Waterloo Museum · City Hall.** "You can use backpacks as long as you need to, but they must stay in the facility."
- **URLs:** `https://www.waterloo.ca/recreation-and-sports/apply-for-financial-and-inclusion-support/borrow-a-sensory-backpack/` LOADED-OK (200, 71,055 bytes).
- **Contact:** inclusion@waterloo.ca · 519-886-1177 ext. 27249.
- **Currency evidence:** Live page in the current inclusion section, naming currently-open facilities.
- **Confidence:** high. Small but concrete and immediately usable — the kind of thing a caregiver of an autistic child would want to know and would never find.
- **Already carried?** No. **Kitchener has no equivalent** (absence at the grain of Kitchener's accessibility-and-inclusion section, all eight child pages read).

### Assisted Snow Clearing Program — City of Waterloo
- **What it is:** Free clearing of the sidewalk, driveway apron and windrow at the home of an eligible senior or person with a disability.
- **Who runs it:** **City of Waterloo directly** — ⚠ note the contrast with Kitchener, which handed intake to Community Support Connections in fall 2025. Two adjacent cities, two different front doors for the same-shaped service.
- **Which municipality:** Waterloo.
- **Catchment:** "live in the City of Waterloo."
- **Disability hook (QUOTED, full general requirements):** "live in the City of Waterloo; **be 65 or older, or have a disability that prevents snow removal, or live with someone who does**; have no one in your household who is physically able to remove snow; **must own and reside in the home – the property can't generate rental income**." The "or live with someone who does" clause is broader than Kitchener's — a caregiver household qualifies through the person they care for.
- **Ages:** 65+ OR any age with a qualifying disability. ⚠ **Renters do not qualify** (ownership + occupancy + no rental income).
- **Income requirements (CONFIRMS Phase A verbatim):** "single household: annual income of **$32,894** or less; two or more people: annual income of **$46,000** or less."
- **What IS cleared (verbatim):** "sidewalks on your property; the **driveway apron** – the section between the sidewalk and the road; **windrows** – the pile of snow left at the end of your driveway after a plow passes."
- **What is NOT cleared (verbatim, CONFIRMS Phase A):** "We do not clear: **the rest of the driveway; paths leading to entry points; porches or decks.**"
- **Cap / waitlist (CONFIRMS Phase A, with the mechanism):** "**Space is limited**, so we review applications in the order we receive them: **meeting the eligibility rules does not guarantee a spot**; if the program is full, we will add your name to a **waiting list**. We will contact you to confirm if you've been accepted into the program." First-come, first-served.
- **⚠ THE RE-CHECK MY BRIEF ASKED FOR — ANSWERED, AND THE PAGE HAS MOVED ON.** Phase A read "Applications for the 2025–2026 program are now closed." **As of 2026-08-21 the page still carries that sentence, but it now also carries a reopen date that Phase A did not record.** Verbatim, both lines together:
  > "**Applications for the 2025–2026 program are now closed.**
  > **Applications will reopen for next winter on September 1.**"
  So: **intake is genuinely NOT year-round, and today it is closed** — a row implying year-round intake would be wrong, exactly as my brief feared. But the reopen date is published and is **eleven days away** at the time of this sweep. The correct row says: annual intake, closed outside the window, **reopens September 1**, first-come first-served with a waitlist. (Note the City's page does not name a closing date for the new window; Kitchener's equivalent cut-off was early September.)
- **How to apply:** Application is online when the window is open (currently closed, so no live form URL is exposed). ⚠ **Waterloo publishes an explicit accessibility accommodation route for the application itself, which is unusual and worth carrying:** *"Contact the city if you need: **accessibility accommodations; translation; help filling out the form; help applying without computer or internet access.**"*
- **Contact:** **snowclearingassistance@waterloo.ca** · **519-886-1177 ext. 27248** (CONFIRMS Phase A exactly — both the address and the extension).
- **Paid alternative on the same page:** "The city also has a **fee-based snow removal program managed by Home Support Services**. Call **519-579-6930** to learn more or to join the waiting list." (This is a City of Waterloo service — see the Home Support Services entry below.)
- **URLs:** `https://www.waterloo.ca/home-and-property/snow-removal-and-leaf-collection/apply-for-snow-clearing-help/` LOADED-OK (200, 64,971 bytes) · sibling `https://www.waterloo.ca/home-and-property/snow-removal-and-leaf-collection/sidewalk-snow-removal/` LOADED-OK (200, 65,683 bytes).
- **Currency evidence:** The page distinguishes the closed 2025–2026 season from the September 1 reopening — i.e. it has been touched since the season ended. Better maintained than Kitchener's equivalent, which still shows a September 2025 deadline.
- **Confidence:** high.
- **Already carried?** No.

### Property tax deferral for low-income disabled persons — Region of Waterloo By-law 98-048, City of Waterloo route
- **What it is:** The same Regional deferral described in the Kitchener block, applied for through the City of Waterloo.
- **⚠ I OPENED THE REGION OF WATERLOO POLICY PDF THAT PHASE A NEVER DID — twice, from both cities' copies, and they are the same document.** `kitchener.ca/media/1dxbqfqq/fin_rev_tax_deferral_policy.pdf` and `media-002-ca.cdn.govstack.com/waterloo-013-ca/media/wr3b1rf0/tax-deferral-policy.pdf` both extract as *"REGIONAL MUNICIPALITY OF WATERLOO — POLICY ON TAX RELIEF FOR ELIGIBLE LOW INCOME SENIORS AND LOW INCOME DISABLED PERSONS (Regional Municipality of Waterloo By-law 98-048)"*, 4 pages, approved by Regional Council April 29 / June 24 1998, **amended June 27 2001**. Full mechanics are quoted in the Kitchener block above and are not repeated here.
- **The answer to the brief's question, restated:** **ODSP recipients under 65 DO qualify.** The policy defines "a low-income disabled person" purely as "a person in receipt of an increment paid under the Ontario Disability Support Program Act (ODSP)" with **no age clause**; only the seniors branch carries "65 years of age or older" + GIS. Waterloo's page says it plainly too: *"Seniors who receive the Guaranteed Income Supplement **and people receiving Ontario Disability Support** may qualify for a property tax deferral."*
- **Amount / mechanics (from the policy):** deferral only, no interest, applies to **assessment-related tax increases** in reassessment years; first **3.0%** is the owner's cost; deferrable only where the impact **exceeds $50.00**; repayable in full when the property is sold or transferred, or immediately if the person stops being eligible; **current taxes only, not arrears**; owner-occupier of not less than one year; one dwelling unit per year.
- **Deadline:** **on or before November 1** of the year applied for; **annual reapplication required**.
- **How to apply (Waterloo route — the concrete detail):** download the City's **Tax Deferral Application** PDF, tick "(B) Low Income Disabled Person", attach "PROOF OF RECEIPT OF SUPPORT UNDER THE ONTARIO DISABILITY SUPPORT PROGRAM (ODSP); FORMERLY KNOWN AS THE FAMILY BENEFITS ACT (ONTARIO)", and **submit by email to revenue@waterloo.ca, by fax to 519-747-8760, by mail, or in person at City Hall.** Mailing address printed on the form: *City of Waterloo, Revenue Services, 100 Regina Street South, PO Box 337 STN Waterloo, Waterloo, ON N2J 4A8.* The form also asks for dates of occupancy, year of purchase and the assessed roll number — worth telling a caregiver to have to hand. Staff complete the (a)–(e) calculation; "*if amount is negative deferral is not eligible*."
- **URLs:** page `https://www.waterloo.ca/water-and-tax-billing/tax-billing/check-if-you-qualify-for-a-tax-rebate-or-deferral/` LOADED-OK (200, 64,247 bytes) · **application PDF** `https://media-002-ca.cdn.govstack.com/waterloo-013-ca/media/phqf5brl/tax-deferral-application.pdf` LOADED-OK (200, 548,610 bytes, 1 page, extracted) · **Region policy PDF** `https://media-002-ca.cdn.govstack.com/waterloo-013-ca/media/wr3b1rf0/tax-deferral-policy.pdf` LOADED-OK (200, 23,287 bytes, 4 pages, extracted) · charities-rebate policy `https://media-002-ca.cdn.govstack.com/waterloo-013-ca/media/eflf5tc3/region-policy-on-tax-rebates-to-eligible-charities.pdf` (link).
- **⚠ Two defects on the live Waterloo tax page, worth flagging to the verifier:** (1) the "Read the Region of Waterloo policy document (PDF)" sentence has **two hrefs stacked on it** — the tax-deferral policy AND the charities-rebate policy — so a reader can land on the wrong document; (2) two "Complete the form in person at City Hall" links still point at the **pre-rebuild path** `/en/things-to-do/city-hall-and-service-centre.aspx`, which is a legacy URL from the old CMS.
- **Contact:** **revenue@waterloo.ca** · **519-747-8718** · revenue services counter at City Hall, Monday–Friday 8:30 a.m.–4:30 p.m. · fax 519-747-8760. (⚠ Phase A gave the contact as revenue@waterloo.ca — **confirmed**, and the phone 519-747-8718 and the fax are new.)
- **Currency evidence:** as in the Kitchener block — **weak on the policy itself (1998, amended 2001, no later revision date)**, strong on the delivery page. Same recommendation: confirm the November 1 deadline and the 3%/$50 thresholds by phone before shipping dollar mechanics.
- **Confidence:** high on existence, gating and mechanism; medium on numeric currency.
- **Already carried?** No.
- **Also on this page, out of scope but recorded:** the charity rebate (By-law 98-049, 50%, organisations occupying commercial/industrial property only, deadline last day of February); the tax appeal route (repairs, demolition, fire, assessment error); and links out to the provincial **Senior Homeowners' Property Tax Grant** ("up to $500", 65+) and the **Ontario Energy and Property Tax Credit** ("individuals age 18 and over") — both provincial, already carried at the federal/provincial layer.

### Hidden Disability Sunflower program — City of Waterloo
- **What it is:** A free sunflower lanyard or bracelet that discreetly signals to city and library staff that the wearer may need extra help — no proof, no explanation.
- **Who runs it:** City of Waterloo (municipal), in partnership with **Waterloo Public Library**, as part of the global Hidden Disabilities Sunflower network.
- **Which municipality:** Waterloo. ⚠ **"The City of Waterloo is pleased to be the first municipality in Waterloo Region to launch the Hidden Disability Sunflower program"** — so as of the launch, Kitchener and Cambridge did NOT have one.
- **Catchment:** Anyone using City of Waterloo services or a Waterloo Public Library branch. No residency test.
- **Disability hook (QUOTED):** "The Hidden Disabilities Sunflower Program supports people with hidden or non-visible disabilities. Use a sunflower lanyard or bracelet to discreetly show you may need extra help when using city services." And from the launch release: "Tens of thousands of people in Waterloo Region live with invisible disabilities such as **brain injury, chronic pain, low or no vision, deafness or hearing loss, autism, mental health conditions or learning differences**."
- **Ages:** Not age-gated.
- **Cost / value:** **Free**, and — the operationally important part — **no gatekeeping**: *"visit any city facility, or Waterloo Public Library branch and ask customer service for a free sunflower lanyard or bracelet; **you do not need to explain why you want one**."* The launch release repeats: "The program is based on an **honour system**, meaning people will not have to explain their disability or show proof." For a family that is exhausted by proving things, this is a rare municipal benefit with a zero-evidence door.
- **Where to get one:** Waterloo Service Centre; City Hall; Waterloo Memorial Recreation Complex; RIM Park; Albert McCormick Community Centre; **and all Waterloo Public Library branches**. Also listed against the City of Waterloo Museum and Community Pavilion in the assistive-devices table.
- **Where it works beyond Waterloo:** "take it with you and use it at other sunflower-friendly places" — national/global directory at `https://hdsunflower.com/ca/find-the-sunflower`.
- **URLs:** `https://www.waterloo.ca/council-and-city-administration/reconciliation-equity-accessibility-diversity-and-inclusion/find-accessibility-services/` LOADED-OK (200, 80,907 bytes) · launch release `https://www.waterloo.ca/news/posts/city-of-waterloo-launches-hidden-disability-sunflower-program-in-time-for-national-accessability-week/` LOADED-OK (200, 52,195 bytes) · `https://hdsunflower.com/ca/find-the-sunflower` (link).
- **Contact:** info@waterloo.ca ("If you have any questions about the program, email info@waterloo.ca").
- **Currency evidence:** ⚠ **Strong and dated — the launch release is bylined "By City of Waterloo – May 25, 2026"**, three months before this sweep, and quotes Mayor Dorothy McCabe and WPL CEO Kelly Kipfer by name.
- **Confidence:** high.
- **Modality + provenance:** sitemap → `/council-and-city-administration/reconciliation-equity-accessibility-diversity-and-inclusion/`, then the matching news post found by grepping the sitemap for "sunflower".
- **Already carried?** No.

### Accessibility services desk — City of Waterloo (alternate formats, hearing loops, accessible facilities, barrier reporting)
- **What it is:** The City of Waterloo's single accessibility page: how to report a barrier, request an alternate format, and find the assistive equipment at each facility.
- **Who runs it:** City of Waterloo READI team (Reconciliation, Equity, Accessibility, Diversity and Inclusion), with the **Grand River Accessibility Advisory Committee** (shared with Kitchener).
- **Which municipality:** Waterloo.
- **Disability hook (QUOTED):** "Our goal is to remove barriers and provide accessible goods, services and facilities for all of our residents… All public meetings are held in accessible venues, with supports available on request."
- **AODA feedback / barrier-complaint route (asked for explicitly):** *"Report accessibility issues with city services or facilities using our online form: **it goes directly to the service area responsible; if follow-up is needed, staff will contact you within 1 to 3 business days**."* Form: `https://forms.waterloo.ca/Website/Report-an-issue`.
- **Alternate formats (asked for explicitly):** "If you need a document or communication support in another format, **call 519-747-8780**. This includes **Braille, large print, audio, closed captioning, ASL interpretation** or translation and interpretation support. These requests are sent directly to project managers or support staff that can help."
- **Hearing loops:** "Hearing loops are available at **City Hall, Community Pavilion, Waterloo Memorial Recreation Complex and RIM Park Manulife Sportsplex**. Locate the blue ear symbol and switch your hearing device to the 'T' (telecoil) setting."
- **Assistive equipment inventory (the concrete, hard-to-find detail):** published per facility with addresses. Highlights: **Waterloo Memorial Recreation Complex** — ramp entry into the shallow pool and the swirl pool, "three water wheelchairs – up to 250 pounds (one commode style)", "two adult adapted life jackets – up to 200 pounds", "two youth adapted life jackets – ages 5 to 12, up to 90 pounds", two wheelchair skates, "universal aquatic change room with **ceiling track lift and adult change table – slings available at customer service desk**", tactile wayfinding, participant drop-off area. **Waterloo City Hall** — "elevators with smartphone controls", wheelchair, "universal washroom with **ceiling track lift, adult change table and tactile wayfinding – bring your own sling to use the lift**", multi-level water fountain, hearing loops in meeting rooms. **Community Pavilion** — universal washrooms, **adult change tables on both levels**, tactile wayfinding, listening assistive devices, **mobility scooter charging areas**, participant drop-off. **Moses Springer** — ramp into the outdoor pool, "water wheelchair – up to 250 pounds", "wheelchair skates available on request". **RIM Park** — wheelchair skates on request, single-occupant and universal washrooms, tactile wayfinding to the Eastside Library Branch, height-adjustable podium. ⚠ **The sling rule differs between two City facilities** (WMRC supplies slings at the desk; City Hall says bring your own) — exactly the kind of thing a family finds out the hard way.
- **Accessible washrooms:** "Most public washrooms at city facilities are wheelchair accessible. Some locations also have features like tactile indictors and adult change tables."
- **Published plans:** Multi-year accessibility plan 2025–2030 (PDF, govstack CDN), Get READI Plan (PDF), annual accessibility status report (PDF), corporate accessibility policy (PDF) — all linked, all on live hosts.
- **URLs:** `https://www.waterloo.ca/council-and-city-administration/reconciliation-equity-accessibility-diversity-and-inclusion/find-accessibility-services/` LOADED-OK (200, 80,907 bytes) · `https://media-002-ca.cdn.govstack.com/waterloo-013-ca/media/1oilj5s5/accessibility-plan-2025-2030.pdf` (link) · `https://media-002-ca.cdn.govstack.com/waterloo-013-ca/media/215bdkxd/get_readi_plan.pdf` (link).
- **Contact:** **519-747-8780** (alternate formats) · info@waterloo.ca · the online Report an Issue form.
- **⚠ One stale link on this page:** the Grand River Accessibility Advisory Committee link points at the **pre-rebuild path** `/en/government/committees.aspx#Grand-River-Accessibility-Advisory-Committee` — a legacy CMS URL.
- **Currency evidence:** the accessibility plan is titled **2025 to 2030**; the page carries the Sunflower program launched May 2026.
- **Confidence:** high.
- **Already carried?** No.

### Vote at Home — City of Waterloo 2026 municipal election
- **What it is:** A trained election official comes to the elector's home so they can vote there.
- **Who runs it:** City of Waterloo Clerk's office / elections team (municipal).
- **Which municipality:** Waterloo. **New for 2026** — "In 2026, the City will introduce the Vote-at-Home on Request Program."
- **Catchment:** "eligible electors in Waterloo."
- **Disability hook (QUOTED) — and it explicitly covers CAREGIVERS:**
  > "Vote at Home is an accessible voting option for eligible electors in Waterloo who cannot attend a voting location without unreasonable difficulty due to **illness, injury, or disability, or restricted mobility**. **Caregivers who live at the same address and provide care, assistance, or support to another person are also eligible.**"
  That second sentence is unusual and directly relevant to this project's user: the caregiver gets the accommodation too, on the strength of being a caregiver.
- **Ages:** Any eligible elector (18+).
- **Cost / value:** Free. "Electors can request a scheduled in-home voting appointment, during which trained election officials will provide clear instructions, provide assistance where needed, and ensure that each voter can cast their ballot independently and with dignity."
- **Other 2026 accessibility measures published in the plan:** support persons may accompany voters inside the voting location; **an audio ballot marking device at Waterloo Memorial Recreation Complex during advance voting and on Voting Day, supporting "sip-and-puff devices, adaptive switches, or paddles"**; **ASL and multilingual online interpretation at that location**; magnification tools at **all** voting locations; tabulators programmed to accept any poll within the ward so no transfer is needed; staff training on assisting voters with disabilities; voting proxies. Also, for candidates: "expenses incurred by a candidate or a registered third party who is an individual with a disability, that are directly related to the disability… are considered campaign expenses… **not subject to the maximum spending limit**."
- **How to apply:** "contact the elections team at **519-747-8704** or email **elections@waterloo.ca**."
- **URLs:** `https://www.waterloo.ca/council-and-committees/municipal-elections/election-accessibility-support/` LOADED-OK (200, 96,806 bytes) · **2026 Election Accessibility Plan PDF** `https://media-002-ca.cdn.govstack.com/waterloo-013-ca/media/uawbuf2g/election-accessibility-plan-2026.pdf` (link).
- **Contact:** 519-747-8704 · elections@waterloo.ca.
- **Currency evidence:** ⚠ **Excellent — the page is the statutory 2026 Election Accessibility Plan**, required under s.12.1 of the Municipal Elections Act to be published before voting day in the 2026 municipal and school board elections.
- **Confidence:** high, but **time-boxed** — this is an election-cycle service, live through the October 2026 municipal election and then dormant until 2030. A row must carry that, or it becomes a dead recommendation in November.
- **Already carried?** No.

### Senior Day Program — City of Waterloo (⚠ IN SCOPE from age 55, not 65)
- **What it is:** A weekday adult day program with group activities, run by the City at the Community Pavilion.
- **Who runs it:** City of Waterloo (municipal), referral-gated through Ontario Health atHome.
- **Which municipality:** Waterloo.
- **⚠ Disability hook and AGE — this is why it is in scope despite the `/senior-services/` URL:** *"Join a weekday day program for **those 55+ living with chronic illness, physical disability or memory impairment**."* **55+, not 65+** — so the 55–65 band is squarely inside this project's 0–65 population, and the gate is a disability/health condition, not age alone. (Exactly the trap the finder brief flags: three in-scope Toronto programs sat under `/seniors-services/` URLs.)
- **Ages:** 55 and older.
- **Cost / value:** "The cost is **$17 per day**. **Subsidies are available if necessary**." ⚠ "**There is a waitlist for this service.**"
- **How to apply:** "Referrals are made through **Ontario Health atHome**. Call **519-748-2222** to start a referral." Questions: **519-888-6356**.
- **Caregiver framing:** "Participants, caregivers and families are key partners in care provided by the senior day program… supported by a **Patient Bill of Rights**" (links O. Reg. 187/22).
- **URLs:** `https://www.waterloo.ca/senior-services/join-the-senior-day-program/` LOADED-OK (200, 55,140 bytes).
- **Contact:** 519-888-6356 (program) · 519-748-2222 (Ontario Health atHome referral).
- **Currency evidence:** live fee ($17/day), live waitlist statement, current Ontario Health atHome naming (the post-2024 rebrand of Home and Community Care Support Services).
- **Confidence:** high on existence and gating; medium on whether a 55–64 adult is realistically placed (the program is marketed to seniors and has a waitlist).
- **Already carried?** No.

### Senior Day Program — City of Kitchener (⚠ no published age floor; caregiver respite)
- **What it is:** Kitchener's equivalent adult day program, at the Downtown Community Centre.
- **Who runs it:** City of Kitchener "in partnership and with funding provided through **Ontario Health**" (municipal delivery, provincially funded).
- **Which municipality:** Kitchener.
- **Disability hook (QUOTED):** "Our senior day program offers **older adults with health and mobility limitations** a place to enjoy fun activities and get more support. You need a referral to join the senior day program."
- **⚠ Ages: NOT PUBLISHED.** The page says "older adults" and "local seniors" but states **no numeric age floor** — unlike Waterloo, which says 55+. Absence recorded at the grain of this page, method = full read 2026-08-21. A verifier should phone before excluding an under-65 adult.
- **Cost / value:** "**$18.24 per day**", Monday to Friday, 10 a.m. to 3 p.m. Includes "social activities; activities like art, cards, and games; gentle chair exercises; **a nutritious hot meal**"; sometimes musical entertainment, speakers and discussion groups.
- **⚠ Caregiver respite — quoted, because it is the thing a caregiver actually needs:** *"In some cases, our program offers **caregivers respite support**, while giving seniors a pathway to other community services and programs."*
- **How to apply:** "Local seniors must be referred into our program through **Ontario Health at Home**." Contacts given: "Home and Community Care Support Services at **519-748-2222**" and "**Andrea Klein at 519-741-2916**."
- **Transport:** "If you need transportation to and from the senior day program, please contact **MobilityPLUS**" — correct routing to the regional specialized service.
- **URLs:** `https://www.kitchener.ca/recreation-and-sports/seniors/senior-day-program/` LOADED-OK (200, 74,683 bytes).
- **Contact:** Andrea Klein 519-741-2916 · 519-748-2222 (referral).
- **⚠ Currency caveat:** the page still calls the referral body "**Home and Community Care Support Services**" and links `healthcareathome.ca` alongside `ontariohealthathome.ca`. That is the **pre-2024 name** for what is now Ontario Health atHome — a live page carrying a superseded organisation name. Waterloo's equivalent page uses the current name only. Flagging it: the phone number 519-748-2222 is the same on both pages, so the route works, but the label is stale.
- **Confidence:** medium-high — program certainly runs; age eligibility and whether a under-65 person is accepted is unsettled.
- **Already carried?** No.

### Kitchener Utilities — arrears management and substitute-decision-maker account access
- **What it is:** The City-owned gas/water/sewer/stormwater utility's published customer-service policy, containing a defined arrears program and a rule about who else can be told about the account.
- **Who runs it:** **Kitchener Utilities**, "a division of the City of Kitchener" — municipal, so in modality (this is the City, on a separate domain).
- **Which municipality:** Kitchener (gas also serves parts of Wilmot via Enova for electricity — Enova Power is a separate corporation and out of my scope).
- **Disability hook:** ⚠ **None on the arrears program itself** — it is income-based only. Recorded because the brief asked specifically for "water/utility bill relief or arrears assistance", and because of the second item below.
- **Arrears program (verbatim):** "The City of Kitchener will work with its customers to make reasonable payment arrangements for payment of outstanding arrears. **For individuals who meet provincial low-income criteria, information relating to receiving emergency financial assistance from the Region of Waterloo's social services programs will be made available upon request.**" Eligible low-income is defined as "a residential customer who has a pre-tax household income at or below the most recent pre-tax **Low Income Cut-Off**, according to Statistics Canada, **plus 15%**, taking into account family size and community size, as qualified by a Social Service Agency or Government Agency; has been qualified for Emergency Financial Assistance." (⚠ Note LICO **+15%** here vs LICO **+30%** for Leisure Access — two different City of Kitchener low-income lines.)
- **⚠ The genuinely caregiver-relevant clause, quoted in full:** *"the City of Kitchener provides account information only to the customer on the account, unless it receives written consent… With appropriate proof of consent to do so, account information may also be released to **the individual's attorney under a continuing power of attorney, the individual's attorney under a power of attorney for personal care, the individual's guardian of the person, or the individual's guardian of the property**."* This is a published substitute-decision-maker access rule at a municipal utility — the answer to "can I deal with my adult child's / parent's gas bill?"
- **Disconnection ladder (useful, because the timeline is what a family in trouble needs):** message on the bill once arrears reach **$50 and 40 days**; a disconnection letter at **60 days** giving **8 days**; a collections call; a **3-day grace period**; then a **24-hour disconnection notice**; then disconnection. Late charge **2%** after a 17-day allowance period.
- **Other:** an **equal payment plan** open to sign up "any time of the year", reviewed semi-annually, reconciled in month 12. Tenant security deposits — residential natural gas **$150**, water **$50** — **"The deposit may be waived for customers signing up for the pre-authorized payment plan"** or with 12 months' good payment history from another Ontario utility.
- **How to apply:** No form. Phone **519-741-2450** or revenuecustomerservice@kitchener.ca.
- **URLs:** `https://www.kitchenerutilities.ca/about/customer-service-practices/` LOADED-OK (200, 60,241 bytes) · `https://www.kitchenerutilities.ca/billing-rates/billing-and-payments/` LOADED-OK (200, 63,742 bytes) · `https://www.kitchenerutilities.ca/sitemap.xml` LOADED-OK (200, 56 URLs, `lastmod` 2026-07-20) · collections policy on the Laserfiche host `lf.kitchener.ca` (link).
- **Contact:** 519-741-2450 · revenuecustomerservice@kitchener.ca.
- **Currency evidence:** utility sitemap `lastmod` **2026-07-20**; a July 1 **2026** gas supply rate news post on the same site.
- **Confidence:** high on the policy text; **the arrears program is NOT a disability benefit** and should be carried, if at all, as routing knowledge plus the POA/guardian access fact.
- **Already carried?** No.

### Accessibility office and AODA feedback route — City of Kitchener
- **What it is:** Kitchener's accessibility contact point for accommodations, alternate formats and barrier feedback.
- **Who runs it:** City of Kitchener, with the **Grand River Accessibility Advisory Committee (GRAAC)** — ⚠ **GRAAC is a SHARED committee: it advises Kitchener AND Waterloo (and other area municipalities), not one city.** Both cities' accessibility pages name it.
- **Which municipality:** Kitchener (GRAAC itself is multi-municipal).
- **Disability hook (QUOTED):** "The City of Kitchener is committed to building an inclusive community and providing an accessible environment where all individuals have access to the City's services, facilities open spaces and programs in a way that respects the dignity and independence of people with disabilities."
- **The concrete offer (QUOTED):** "**Alternate formats, communication supports, and accommodations are available. If you require an accessible document or support to take part in a city meeting or city program, let us know.**" And: "**Service dogs are welcome at all City of Kitchener community centres.**"
- **Cost / value:** Free.
- **How to apply / who to call:** "contact **Lolita Paroski at 519-783-8580 (TTY 1-866-969-9994)**." General complaints: info@kitchener.ca or 519-741-2345; the formal complaints process promises acknowledgement within **2 business days**, an initial response within **10 days** and a final resolution within **20 business days**, escalating to the **Ontario Ombudsman (1-800-263-1830)** if unresolved.
- **URLs:** `https://www.kitchener.ca/accessibility/` LOADED-OK (200, 43,089 bytes) · `https://www.kitchener.ca/council-and-city-administration/feedback-about-city-services/` LOADED-OK (200, 79,760 bytes) · accessibility policy PDF `https://www.kitchener.ca/media/dhjcian2/cor_accessibility_policy.pdf` (link) · GRAAC page `https://www.kitchener.ca/council-and-city-administration/civic-engagement/grand-river-accessibility-advisory-committee/` (in sitemap, not separately fetched).
- **Contact:** Lolita Paroski, 519-783-8580 · TTY **1-866-969-9994** (the same number as Textnet — confirming Textnet IS the City's TTY line) · info@kitchener.ca · 200 King Street West, Kitchener N2G 4G7.
- **Currency evidence:** named staff contact; TTY number matches the Textnet page; live accessibility plan and policy links.
- **Confidence:** high.
- **Already carried?** No.
- **⚠ Comparison for the verifier:** Waterloo's equivalent (above) is materially richer — an online barrier-report form with a 1–3 business day follow-up commitment, a dedicated alternate-format line (519-747-8780) naming Braille/large print/audio/captioning/ASL, published hearing-loop locations, and a per-facility assistive-device inventory. **Kitchener's accessibility page is a single short page with one named staff member.** That asymmetry is itself worth carrying: a Kitchener family gets less self-serve information than a Waterloo one.

### Barrier-free ramp building permit — City of Kitchener (⚠ a reduced fee, NOT a waiver)
- **What it is:** A discrete, named low-cost building permit line for a barrier-free ramp.
- **Who runs it:** City of Kitchener, Development Services (municipal).
- **Which municipality:** Kitchener.
- **Disability hook:** The fee schedule carries a line item reading verbatim **"Barrier free Ramp $64.00"**, sitting among permit fees that run to hundreds or thousands of dollars.
- **Cost / value:** **$64.00.** ⚠ **This is a reduced flat fee, not a waiver** — the brief asked whether either city waives permit fees for an accessibility retrofit or ramp, and the answer for Kitchener is *no waiver, but a cheap dedicated line*. A row must not say "free".
- **How to apply:** Normal building-permit route — `https://www.kitchener.ca/development-and-construction/building-permits/apply-for-a-building-permit/`; pay by VISA/Mastercard online, in person, EFT or cheque.
- **URLs:** page `https://www.kitchener.ca/development-and-construction/building-permits/building-permit-fees/` LOADED-OK (200, 80,345 bytes) · **fee schedule PDF** `https://www.kitchener.ca/media/bb4pv5bd/dsd_2025_fee_schedule.pdf` LOADED-OK (200, 120,470 bytes, 1 page, extracted with pypdf).
- **⚠ Currency defect:** the page calls this "our **current** building permit fees" but the file is named and dated **`dsd_2025_fee_schedule.pdf`** — a 2025 schedule presented as current in August 2026. The $64.00 should be confirmed before shipping.
- **Confidence:** medium-high — the line item is unambiguous; the schedule's year is not current.
- **Already carried?** No.
- **⚠ VERIFIED ABSENCE, City of Waterloo:** **Waterloo's permit fee table has NO barrier-free / accessibility / ramp line and no accessibility fee exemption.** Grain: the City of Waterloo's own "Check building permit timelines and fees" page including its full inline fee table (Shed $132.00, Deck $132.00, apartment $1.41/m², Special Permit I/II, exterior work at 1% of construction cost, heritage exterior work…). Method: page fetched (200, 102,621 bytes), rendered text read in full, **and the raw HTML grepped** for `accessib|ramp|barrier|exempt|waive` — the only hits are the site-wide footer link to "Find accessibility services". Source: `https://www.waterloo.ca/building-and-renovating/get-a-building-permit/check-building-permit-timelines-and-fees/`.

---

# VERIFIED ABSENCES (grain · method · source)

1. **No vulnerable-persons / special-needs / medical registry at either city or either fire service.**
   - *Grain:* the complete URL set of both municipal websites — kitchener.ca (2,020 `<loc>` entries) and waterloo.ca (1,538) — plus every Kitchener Fire and Waterloo Fire Rescue page in those sitemaps.
   - *Method:* full sitemap enumeration (not a keyword search): `grep -i 'registr'` over both URL lists returns only dog licensing, program registration and news posts about recreation registration. Then the fire sections were read directly — Kitchener's "Keep your home safe" tree (Direct Detect, escape plans, fire and CO alarms, public education) and Waterloo's "Safety and prevention" tree (Prevent fires at home, Be prepared in an emergency, fire safety boxes). Then the raw HTML of all 54 downloaded pages was grepped for `vulnerable person|special needs registry|vulnerable persons registry|strobe|deaf|hard-of-hearing` — **zero hits for any registry term on either city's site.**
   - *Source:* `https://www.kitchener.ca/sitemap.xml`, `https://www.waterloo.ca/sitemap.xml`, and the fire pages listed above.
   - *What exists instead, and it is not the same thing:* Kitchener Fire sells **Direct Detect**, a paid monitored fire/smoke/CO system wired straight to Kitchener Fire dispatch — "protection as low as $16 a month" if you rent your home (free installation, free repairs) or "as low as $7 a month" if you own; contact directdetect@kitchener.ca for a quote; 5–15% home insurance saving claimed. **It carries no disability eligibility and no subsidy** — it is a commercial service from a fire department, and a family could easily mistake it for a vulnerable-person program. Waterloo's fire pages carry no equivalent and simply link Ontario's *Emergency preparedness guide for people with disabilities* and **Alert Waterloo Region** (alertwr.ca), plus the escape-plan advice to "assign someone to help children, older adults and people with disabilities."
   - *Not settled by me:* whether **Waterloo Regional Police** or the **Region of Waterloo** runs a vulnerable-person registry. That is out of my modality — a sibling finder should check.

2. **No free smoke/strobe alarm program for Deaf or hard-of-hearing residents at either fire department.**
   - *Grain:* both fire services' complete page sets in the sitemaps; both alarm pages read in full.
   - *Method:* sitemap enumeration + full read of `kitchener.ca/…/fire-and-carbon-monoxide-alarms/`-adjacent pages and `waterloo.ca/fire-and-emergency-services/safety-and-prevention/prevent-fires-at-home/` + raw-HTML grep for `strobe|deaf|hard of hearing`. Zero hits.
   - *Source:* the two fire sections above.

3. **Neither city runs its own home-accessibility, renovation or retrofit GRANT for individuals.**
   - *Grain:* Kitchener's complete "Grants and incentives" index (12 named programs: affordable housing incentives, Bloomberg Youth Climate Action Fund, brownfield, Community Development Infrastructure Program, community grants, façade, facility grants, heritage funding, LoveMyHood matching grant, RISE Fund, travel assistance, youth summer employment, Missing Middle CIP) and Waterloo's complete grants set (arts grant, community improvement grant, tax increment grant, READI micro-grant, sports and recreation grant, neighbourhood mini-grant / operating grant / neighbourhood fund, ARU grant, affordable housing page).
   - *Method:* sitemap enumeration of both `/grants-and-incentives/` and `/community-support/grants/` trees, then the index and the plausible children read.
   - *Source:* `https://www.kitchener.ca/taxes-utilities-and-finance/grants-and-incentives/` and `https://www.waterloo.ca/community-support/grants/` + `https://www.waterloo.ca/community-support/affordable-housing/`.
   - *Detail:* **every** housing/renovation incentive at both cities is **developer- or organisation-facing** — Waterloo's Affordable Rental Housing Grant ("**is now closed**", and it funded not-for-profits' capital costs), the CIP tax increment grant (needs "at least 10 affordable housing units", 50% rebate on the tax increase for 6–10 years), development-charge deferrals (25-year affordability agreement), the parking-reduction agreement. **None has an individual applicant and none has a disability hook.** Kitchener's community grants fund "organizations", explicitly not individuals, and the 2026 Tier 2 round "**is now closed**."
   - *Caveat, not an absence:* Waterloo's **ARU (additional residential unit) grant** was fetched (200, 74,261 bytes) and raw-grepped — no accessibility or disability provision. Ontario's Ontario Renovates / regional home-modification funding is a **Region of Waterloo** program and out of my modality; a sibling must cover it, and a family reading only the city sites would conclude nothing exists.

4. **Neither city offers a municipal accessible-parking permit, an on-street disability exemption, or a disability-grounds ticket-appeal route.**
   - *Grain:* both cities' complete parking sections (Kitchener: `/parking/` plus 10 child pages including the ticket-dispute and overnight-exemption guides; Waterloo: `/parking/` plus 7 child pages plus the Disabled Parking Bylaw).
   - *Method:* sitemap enumeration + full read of `kitchener.ca/parking/parking-in-kitchener/`, `kitchener.ca/parking/guides/how-to-dispute-a-parking-or-non-parking-ticket/`, `waterloo.ca/parking/accessible-parking/` and `waterloo.ca/bylaws-and-enforcement/bylaw-directory/disabled-parking-bylaw/` (Bylaw **2009-106**, last passed by council **April 8, 2019**).
   - *Source:* the pages above. **The permit is provincial and both cities say so.** Waterloo: "The Province of Ontario issues accessible parking permits. Get an accessible parking permit on the ServiceOntario website." The bylaw's own recital quotes s.102(1) of the *Municipal Act*: "**the sole manner of identifying vehicles shall be a disabled parking permit issued under… the Highway Traffic Act**" — i.e. a municipal permit is legally impossible.
   - *What IS a real municipal benefit, and it differs between the two cities:* **Waterloo — free parking.** "If you have an accessible parking permit, you can park for **free in most municipal lots**. Time limits still apply, and you must display your permit," specifically "**all city-owned parking lots, except the Uptown Parkade**", plus accessible spaces at all rec and community centres, City Hall and Service Centre, and many parks. **Kitchener — NOT free.** "Accessible parking is available in all of our parking lots and garages **except for Scott Street**… **The posted parking fees include accessible parking spaces in all parking facilities**" — i.e. you pay the normal rate. **A caregiver driving between the two cities faces opposite rules, and neither page says so.** Both quoted.
   - *Bylaw detail worth carrying:* Waterloo's Disabled Parking Bylaw sets a minimum designated space of **3.9 m × 5.5 m**, allows impounding at the owner's expense, and reflects the *Municipal Act* s.427 minimum fine of **not less than $300**. It also reproduces the full R.R.O. 1990 Reg. 581 definition of "Person with a Disability" (seven limbs, from mobility aids through FEV1 under one litre, portable oxygen, Class III/IV cardiovascular, arthritic/neurological/musculoskeletal limitation, 20/200 vision or a 20-degree field, to "whose mobility is severely limited by one or more conditions or functional impairments"). Contact for the bylaw: **519-747-8785** / municipalenforcement@waterloo.ca.

5. **Kitchener has no sensory-backpack, sunflower-lanyard or hearing-loop program.**
   - *Grain:* Kitchener's complete `/recreation-and-sports/accessibility-and-inclusion/` section — all eight child pages (assistive devices, accessible golf carts, Every Kid Counts, inclusion support, Life Made Accessible, PAL, programs for those with disabilities, Textnet) — plus `/accessibility/`, plus a `grep -i 'sunflower'` over the full 2,020-URL sitemap (zero hits).
   - *Method:* sitemap enumeration + full read of all nine pages.
   - *Source:* the pages above; corroborated from the other side by Waterloo's own launch release calling itself "**the first municipality in Waterloo Region**" to launch Sunflower.

6. **Neither city offers water or utility bill relief with a disability or income gate.**
   - *Grain:* Kitchener — the full `kitchenerutilities.ca` sitemap (56 URLs, `lastmod` 2026-07-20) plus `/about/customer-service-practices/` read in full. Waterloo — the full `/water-and-tax-billing/` and `/water-utilities/` trees from the sitemap plus the high-water-bill-credit page read in full.
   - *Method:* sitemap enumeration on both hosts + full page reads.
   - *Source:* `https://www.kitchenerutilities.ca/about/customer-service-practices/`, `https://www.waterloo.ca/water-and-tax-billing/water-billing/apply-for-a-high-water-bill-credit/`.
   - *Detail:* Waterloo's only water-bill relief is a **leak-triggered** credit — "you can apply once every 10 years per property; the credit is capped at **$2,000**; the city covers **50% of the water use above your 12-month average**"; you must "live in a low-density residential home", have had "a water leak inside your property", and show "water use… at least **3 times** your usual 12-month average"; apply **within 90 days** of the bill; contact 519-886-2310. **No income test, no disability test** — and pointedly, high use "from a pool, hot tub, rink, irrigation or other planned use" is excluded. Kitchener's is an arrears-payment-arrangement policy with a LICO+15% low-income definition that routes to the **Region of Waterloo's** emergency financial assistance — regional, not municipal, and not disability-gated. Waterloo also runs a **sewer rebate** and a **stormwater credit**, both property/infrastructure-based with no personal eligibility.
   - ⚠ *This is a "universal service, not an absence" case:* both cities will make payment arrangements for anyone in arrears. "No disability-keyed utility relief" ≠ "no help available."

7. **No municipal camp subsidy at the City of Waterloo beyond fee assistance — the subsidy is Regional.**
   - *Grain:* Waterloo's camp information and support page, read in full.
   - *Method:* full page read.
   - *Source:* `https://www.waterloo.ca/recreation-and-sports/camps-and-youth-leadership-programs/camp-information-and-support/` (200, 72,511 bytes).
   - *Detail, and it matters:* the City routes camp subsidy to the **Region of Waterloo** — "Summer Fun Centres – ages 4 to 6 and 5 to 7; Variety Day Camp – ages 7 to 12; Summer Adventure Camp – ages 7 to 12; school break camps", applied for at `regionofwaterloo.ca` or **519-575-4400**, with a caseworker appointment to check eligibility, and "**Remember to contact your caseworker when registering for camp – we may need proof of your subsidy request.**" Regional, so out of my modality, but it is the operational instruction a Waterloo parent needs.
   - ⚠ **The camp-readiness gate, which belongs on any camp row for either city:** "Your child must be camp ready… A camp ready child can: follow instructions from staff; participate in a way that is safe for themselves and others; **use the bathroom on their own; eat independently**. **If you answered 'no' to any of these, apply for inclusion support.**" The right answer for a disabled child is not "you're excluded" — it is "you go through inclusion support." A family reading the readiness list alone would give up. Camp contact: **camp@waterloo.ca**, 519-886-1177 ext. 27280. Camp leaders "are certified in first aid and CPR C, are trained in High Five Principles of Healthy Child Development, have completed a vulnerable sector police reference check."

---

# TRANSIT CLAIMS ON MUNICIPAL PAGES (flagged per task, not swept)
Transit here is regional (Grand River Transit / ION / MobilityPLUS / the Region's Affordable Transit Program). I did not sweep it. Every transit claim I tripped over on kitchener.ca or waterloo.ca was checked for staleness and **all four route correctly** — no stale municipal transit page found:
- Kitchener senior day program → "contact **MobilityPLUS**", linking `grt.ca/…/using-specialized-services.aspx`. Correct.
- Waterloo Home Support Services rides → "**We are unable to accommodate wheelchairs or rides to day programs. For accessible transportation, contact Mobility Plus**", linking the GRT MobilityPLUS booking page. Correct and usefully explicit about the limit.
- Kitchener snow FAQ → "**Grand River Transit removes snow from bus stops.** Please call 519-585-7555." Correct division of responsibility.
- Kitchener PAL partners accordion → lists **Guelph Transit** as a PAL partner (Guelph, not Waterloo Region). Waterloo's accordion says the same. Not stale, but note it is the ONLY transit system in the PAL network — **the PAL card does NOT get a support person onto Grand River Transit.** A family could easily assume otherwise.
- ⚠ One stale link, non-transit but same class: Waterloo's Home Support Services page links its own snow program as `/en/living/snow-removal.aspx#Apply-for-the-winter-**202425**-program` — a **pre-rebuild CMS path referencing the 2024/25 winter**. The live page is `/home-and-property/snow-removal-and-leaf-collection/apply-for-snow-clearing-help/`.

---

# CROSS-CITY DIFFERENCES A VERIFIER SHOULD NOT FLATTEN
The two cities look like one system and are not. Quoted from both sides:
| | **Kitchener** | **City of Waterloo** |
|---|---|---|
| Fee assistance credit year | **Nov 1 – Oct 31** | **Dec 1 – Nov 30** |
| Income limit, family of 4 | **$63,506** (LICO + 30%) | **$50,032** |
| ODSP/OW as proof of income | **Named explicitly** in the accepted list | **Not named** — "a tax return or benefit statement" |
| Minor sports covered by the credit | **Excluded** ("minor sport organizations… contact the minor sport organization") | **Included** ("affiliated minor sports") |
| Paper fee-assistance application | **Yes** — at any community centre, pool, arena, the Kitchener Market or City Hall | **No** — email a named staff member to book an appointment |
| Snow program front door | **Community Support Connections** (519-772-8787 ext. 213) since fall 2025 | **The City itself** (snowclearingassistance@waterloo.ca, ext. 27248) |
| Snow income limit | **$46,000** whole household, no size bands | **$32,894** single / **$46,000** two or more |
| Snow intake status today | Page shows a **stale Sept 8 2025** deadline | **Closed; "will reopen for next winter on September 1"** |
| Snow: cap published? | No cap stated | "**Space is limited**… does not guarantee a spot"; waitlist |
| Accessible parking in municipal lots | **You pay** ("posted parking fees include accessible parking spaces") | **Free** in all city lots except the Uptown Parkade |
| Barrier-free ramp permit fee | **$64.00** named line | **No accessibility line at all** |
| Sensory backpacks / Sunflower / hearing loops | **None** | **All three** |
| Camp inclusion cap | "**up to 2 weeks** of summer camp inclusion support each year" | No published weekly cap; "support depends on staff availability" |
| Inclusion turnaround | **5–10 business days** | **within 2 weeks** |
| Non-residents may request inclusion support | Not stated (non-resident registration opens one week later) | **Yes** — "you don't need to live in Waterloo to apply" |
| Adapted camps | YOUth Sense (9–14), It's All About YOUth (13–17), Golf Fore Life (dementia) | Adapted Discovery Camp (10–14), 1:3 ratio |
| Day program age floor | **Not published** ("older adults") | **55+** |
