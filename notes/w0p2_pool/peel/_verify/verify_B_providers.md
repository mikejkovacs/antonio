# Verifier B — Peel providers / developmental services + fee-for-service cluster (W0 Part 2)

**Verified live 2026-08-20.** Every URL below was loaded by me today; the status recorded is today's
status, not the sweep's. Where a fact moved, the move is stated, not smoothed over. Negative claims
carry the date and the exact string that produced the zero.

Scope: 38 candidates, all proposed SHIP — the Region's own respite/bathing/registry layer, the
ErinoakKids stack, Peel Behavioural Services, Caledon Community Services, Mary Centre, the cioc
provider set, and the fee-for-service day/respite market.

---

## Verdict summary

| verdict | n | items |
|---|---:|---|
| BUILD-PROGRAM | 15 | P021 · P023 · P024 · P096 · P097 · P193 · P194 · P198 · P199 · P202 · P227 · P228 · P233 (×5 programs) · P237 · P238 · P239 · P240 · P241 |
| BUILD-PROGRAM (+ provider row) | 2 | P025 Oliver House · P232 Peel Behavioural Services (5 programmes) |
| BUILD-PROVIDER | 9 | P133 Kerry's Place · P138 PAHA · P153 Recreational Respite · P156 Options Mississauga · P201 CDRCP/InfoPeel · P218 Applewood · P219 DEEN · P221 Mary Centre · P229 Caledon Community Services |
| DEPTH-EDIT | 3 | P076 → CCS provider row · P217 → TransHelp row + CCS provider row · P243 → ErinoakKids provider row |
| PHONE | 1 | **P136 Rosa's Centre** |
| DOWNGRADE-TO-NEEDS-VERIFICATION | 1 | P037 VON |
| REJECT (duplicate) | 3 | P093 · P129 · P231 |
| correction confirmed | 1 | P230 respiteservices.com |

Counting by candidate (P233's five programmes are one candidate): **38 accounted for.**

**8 of 38 (21%) moved to a different verdict.** A further **14** keep a BUILD verdict but carry a
material correction — a failed quote, a wrong URL, a wrong catchment, or a fact the sweep called
unpublished that is published. Detail in each section; roll-up at the end.

**Nothing here ships at low confidence.**

---

## URL load status — whole cluster, all loaded by me 2026-08-20

| URL | status today |
|---|---|
| `peelregion.ca/services/respite-care` | **200 LOADED-OK** (137KB) |
| `peelregion.ca/services/bathing-assistance-program` | **200 LOADED-OK** (131KB) |
| `peelregion.ca/housing-social-support/homeless-support/transitional-housing` | **200 LOADED-OK** (130KB) |
| `https://snipeel.ca/record/CDR0095` | **000 — TLS FAILURE.** `SSL: no alternative certificate subject name matches target host name 'snipeel.ca'`. **Apex is broken; only `https://www.snipeel.ca/…` resolves (200).** |
| `infopeel.ca/respite/` | **200 LOADED-OK** (178KB) |
| `infopeel.ca/` · `cdrcp.com/` | **200 LOADED-OK** |
| `centralwesthealthline.ca/displayService.aspx?id=61229` (VON) | **200 LOADED-OK** |
| `centralwesthealthline.ca/displayservice.aspx?id=60741` (Rosa's) | **200 LOADED-OK**, Last Updated **January 14, 2026** |
| `caledon.library.on.ca/…ccs-partner…/` | **200 LOADED-OK**; article dated **October 11 2024**; footer "© Copyright 2025"; **"2026" = ZERO on page** |
| `caledon.ca/en/town-services/programs-and-services.aspx` | **200 LOADED-OK** |
| `ccs4u.org/` · `/health/transportation` · `/health/respite-companionship` | **200 LOADED-OK to curl with a browser UA** — the sweep's "403 direct, r.jina.ai needed" no longer applies |
| `ccs4u.org/health/transportation/transportation-faq` | **200 LOADED-OK**, sitemap `lastmod` **2026-07-17** |
| `ccs4u.org/sitemap.xml` | **200**, 60 URLs, 60 `lastmod` values; `/donate/*` **2026-08-19**, `/health/*` **2026-05-25** |
| `marycentre.com/` | **200 LOADED-OK**, page stamp **2026-06-19**, footer "© Copyright 2012 - 2026" |
| `marycentre.com/how-we-help/` | **200 LOADED-OK**, page stamp **2025-10-16** |
| `peel.cioc.ca/record/CDR0049` (PBS) | **200 LOADED-OK** |
| `peelbehaviouralservices.ca/` `/about-us` `/referrals` `/contact-us` | **200 LOADED-OK to curl** with a browser UA — sweep's "403 to curl AND r.jina.ai" no longer holds |
| `peelbehaviouralservices.ca/services` | **403 Forbidden to curl** — **WebFetch serves it cleanly** (brief's guidance correct for this path only) |
| `peel.cioc.ca/record/CDR0155` (Kerry's) | **200 LOADED-OK**, Last Full Update **17 Mar 2026** |
| `http://www.kerrysplace.org/Public/Home.aspx` | **403** — dead legacy path |
| `https://www.kerrysplace.org/` | **200 LOADED-OK**, news posts dated **August 2026** |
| `peel.cioc.ca/record/CWL0214` (Rosa's) | **200 LOADED-OK**, Last Full Update **14 Jan 2026** |
| `http://www.rosascentre.com` | **200 LOADED-OK** (52KB) — **`Last-Modified: Sat, 26 Feb 2022 13:58:02 GMT`**; **HTTPS fails** (`sslv3 alert handshake failure`) |
| `rosascentre.com/news.html` | **200**, `Last-Modified: 2022-02-26`; footer "2022 Rosa's Centre" |
| `caredove.com/rosascentre` | **200 LOADED-OK** — live listing, one service, **no dates** |
| `peel.cioc.ca/record/CDR0284` (PAHA) | **200 LOADED-OK**, Last Full Update **27 Jul 2026** |
| `pahapeel.ca/` | **200 LOADED-OK** (7KB), **"Copyright © 2026"**, live event list |
| `peel.cioc.ca/record/CDR0891` (Rec Respite) | **200 LOADED-OK**, Last Full Update **04 Jun 2026** |
| `recrespite.com/` | **200 LOADED-OK** |
| `peel.cioc.ca/record/CDR0290` (Options) | **200 LOADED-OK**, Last Full Update **20 Feb 2026** |
| `optionsmississauga.org/` | **200 LOADED-OK** |
| `peel.cioc.ca/record/CDR1678` (SSAH) | **200 LOADED-OK**, Last Full Update **27 Mar 2026** |
| `peel.cioc.ca/record/CAL1229` (Oliver House) | **200 LOADED-OK**, Last Full Update **23 Jul 2025** |
| `erinoakkids.ca` — smartstart-hub · preschool-speech-and-language · autism/service-offerings · family-support-fund · special-services-at-home · independent-living-program · respite · respite/day-respite · respite/regional-respite-centre · assistive-device-resource-services · transitions-services · about-us/visiting-our-sites/lfrc | **200 LOADED-OK, body confirmed by `<title>`** |
| `erinoakkids.ca/all-services/family-supports/respite/overnight` | **200 LOADED-OK** — note the slug is `/overnight`, **not** `/overnight-respite` |
| `erinoakkids.ca/smartstarthubregistration` | **200 status, `<title>ErinoakKids - 404</title>` — SOFT-404.** Correct path is **`/smartstarthubrequest`** |
| `erinoakkids.ca/services/smartstart-hub` | **200 status, SOFT-404** |
| `erinoakkids.ca/programs/summer-programs-2026` | **200 status, SOFT-404** — this was cited as P227 currency evidence |
| `applewoodcentre.com/` | **200 LOADED-OK** |
| `deensupportservices.ca/` | **200 LOADED-OK**, footer **© 2025** |
| `darlinghomeforkids.ca/respite-care/` | **200 LOADED-OK to curl** (201KB); **WebFetch 403s** — the inverse of Peel Behavioural |
| `respiteservices.com/about-us/` | **301 → `https://respiteservices.com/index.html` → 200 LOADED-OK** |
| `dsocwr.ca/community-resources/` | **200 LOADED-OK** |
| `clmiss.ca/child-and-youth-programs/` | **200 LOADED-OK** |
| `ontario.ca/page/ontario-autism-program-foundational-family-services` | **200 LOADED-OK to curl direct** — the sweep's r.jina.ai proxy is no longer needed |
| `pub-peelregion.escribemeetings.com/FileStream.ashx?DocumentId=33423` | **200, application/pdf, 3 pages, 185KB** |

**Soft-404 warning for the build.** `erinoakkids.ca` returns **HTTP 200 with a "404" title** on every
bad path — I proved it against `/qqqqqqq` and `/all-services/family-supports/zzz-not-a-real-page-12345`,
both **200**. Three URLs in this cluster are soft-404s. Any ErinoakKids URL must be validated by
`<title>`, never by status code.

---

# THE WEAK LEG

## P136. Rosa's Centre — **PHONE**

**Moved off SHIP / BUILD-PROVIDER.** The task asked me to settle this. I got the own-site leg. It
does not carry the row.

**Six tests**

1. **Entity** — real and independently verifiable. Registered charity **#843268004RR0001**,
   registered **2011-03-18**, CRA-registered status confirmed on CanadaHelps today. Board of
   directors published by name. Not a listing artefact.
2. **URLs, loaded today** —
   - `http://www.rosascentre.com` **200 LOADED-OK, 52,193 bytes, real body.**
   - **`Last-Modified: Sat, 26 Feb 2022 13:58:02 GMT`.** Every CSS/asset on the page is stamped
     `20220226`. `news.html` is stamped **2022-02-26 13:58:19**. Footer: **"2022 Rosa's Centre - all
     rights reserved."**
   - **`https://rosascentre.com/` FAILS TLS** — `LibreSSL: sslv3 alert handshake failure`. The site
     is HTTP-only in 2026.
   - Searching the body for `2023|2024|2025|2026`: **ZERO hits, 2026-08-20.** The only year token
     anywhere on the page is `2022` (9 occurrences).
   - The page still links **`http://blort.com`** — an unreplaced template placeholder.
3. **Catchment** — **the own site corrects the index.** Own site, verbatim:
   > "The dedicated, compassionate and qualified staff of Rosa's Centre serve anyone living in
   > **Brampton, Mississauga and Caledon** with a physical, intellectual, or developmental disability."

   The sweep recorded catchment as "Peel Region ; **Vaughan**" from `peel.cioc.ca`; the healthline
   record says "Vaughan, Peel Region and Caledon". **The provider's own sentence names only Peel's
   three municipalities and does not mention Vaughan.** Do not "fix" the index — this is a live
   conflict, and it is a phone question.
4. **In-population match, quoted eligibility** — the own site's operative sentence is the one above.
   It is a genuine own-site disability hook. **But:**
   - **The age-21 gate is index-only.** The sweep's eligibility — *"Contact Service Provider. Simple
     Application over age of 21"* — is a cioc **index field**. Searching the own site for `21`:
     **ZERO, 2026-08-20.** The brief's own warning is exactly right: that is not the provider's
     sentence.
   - **The own site contradicts itself on population.** The About section says "physical,
     intellectual, or developmental disability"; the Mission section says
     > "To provide a safe and loving environment for adults with **developmental** disabilities…"
5. **Contact** — usable. **905-791-7444** · learn@rosascentre.com · 221 Deerhurst Drive Unit 10,
   Brampton L6T 5L7 · Hours "Monday to Friday: 8:00 AM - 4:30 PM". Note the site publishes the
   **same number for phone and fax**.
6. **Current operation — FAILS.** This is the leg that decides it.
   - Provider's own surface: **frozen for 4 years and 6 months.**
   - The only 2026-dated evidence is **index records**: `peel.cioc.ca` "Last Full Update 14 Jan 2026"
     and `centralwesthealthline.ca` "Last Updated: January 14, 2026" — the **same index family**
     (CIOC), updated the same day. Per the brief, that proves the index was updated, not that the
     service runs.
   - **`caredove.com/rosascentre` is live** and lists one bookable service at 221 Deerhurst Drive.
     It is the strongest non-index signal — but it is undated, and its service blurb is
     **Caredove's stock category text, not Rosa's own words**, and it is seniors-framed in a way
     that contradicts the provider:
     > "Provides a daytime group environment of supervised activities, meals, companionship and
     > recreation for **older adults and those with chronic or palliative conditions**."
   - CRA registration is active — but registration is a legal status, not evidence a day program ran
     this week. `opengovca.com` shows a most-recent filed fiscal period of **2021-12-31**; that
     mirror may simply be stale, so I do **not** rely on it in either direction.

**⚠ THE MOVE.** The sweep's headline was a **published price band, $80–$100/day**, which it called
the thing that makes Peel's three-way adult-day comparison possible. **That price appears nowhere on
the provider's own site — ZERO hits for `$80`, `$100` and `80` as a price, 2026-08-20.** It exists
only in the cioc/healthline "Fees" field. So the two facts doing all the work in this row — **the
price band and the 21+ gate — are both index-only**, and the provider's own surface has not been
touched since February 2022.

**Verdict: PHONE.** Not BUILD-PROVIDER on an index record, and not REJECT — the organisation is real,
charitably registered, has a live e-referral listing and a working phone. One call settles it.
See phone ledger #1.

---

# THE REGION'S OWN LAYER

## P021. Respite care (overnight) — Region of Peel — **BUILD-PROGRAM**

**Six tests**

1. **Entity** — a Region of Peel Long Term Care service with its own service page. Real.
2. **URLs** — `peelregion.ca/services/respite-care` **200 LOADED-OK**, full body, accordions in DOM.
3. **Catchment** — Region of Peel. Two sites: **Seniors Health and Wellness Village at Peel Manor,
   Brampton (8 beds)** and **Vera M. Davis Centre, Caledon (1 bed)**. Nine beds confirmed.
4. **In-population match, quoted eligibility** — verbatim, today:
   > "Respite care is appropriate for adults who are frail, living with dementia, **a disability**,
   > chronic illness, or other conditions. They are required to be **18 years or older** and have a
   > valid Ontario health card."

   **The disability hook survives and there is no upper age bound.** This is not a seniors programme
   with a seniors gate; it is a seniors-*named* programme with a functional gate. **Not a REJECT.**
5. **Contact** — Integrated Care Coordinator **905-791-6905 ext. 7663**.
6. **Current operation** — live fee **$82.04/day**, "Fees are reviewed and updated annually",
   live booking guidance ("short notice (10 days or less), but recommend… preferably 6 to 8 weeks").

**⚠ One gate the sweep half-had, and it is the routing fact.** The two beds are not equivalent:
> "**A single respite care bed is offered at the Vera M. Davis Centre**… The respite bed is reserved
> for clients who attend our **in-person Adult Day Services program**. There is a minimum **13-night**
> stay per booking."

versus Peel Manor, which is
> "designed to support our Adult Day Services clients **and eligible members in the community**."

So **Caledon's single bed is closed to anyone not already in Adult Day Services**; Peel Manor is the
only community-accessible door. A Caledon family reading "9 beds in Peel" would be wrong.

Confirmed verbatim and worth carrying, as the sweep said: *"It is designed to prevent crisis, not
respond to one."* Also confirmed: Peel Manor minimum 7-day / maximum 2-week stay, and
*"For new clients, the first respite stay at the Seniors Health and Wellness Village at Peel Manor is
limited to **2 nights**."*

## P023. Bathing assistance program — Region of Peel — **BUILD-PROGRAM**

**Six tests**

1. **Entity** — Region of Peel service page. Real.
2. **URLs** — `peelregion.ca/services/bathing-assistance-program` **200 LOADED-OK**.
3. **Catchment** — single site: **Sheridan Villa, 2460 Truscott Dr., Mississauga**. Region-wide
   eligibility, one location — and see the transport constraint below, which makes the practical
   catchment much smaller than "Peel".
4. **In-population match, quoted eligibility** — verbatim, today:
   > "Adults who are having trouble with at-home facilities are eligible. This could include seniors,
   > **people with disabilities** or individuals recovering from an illness, accident, or surgical
   > procedure."

   **Disability hook survives. Not a REJECT.**
5. **Contact** — **Kelsey Schiller, 437-224-8932**; "Appointments need to be made at least 24-hours
   in advance."
6. **Current operation** — **$10.56 per one-hour appointment**, "Fees are reviewed annually",
   live named booking contact.

Confirmed verbatim, and this is the caregiver-facing sentence that justifies the row:
> "The program also supports caregivers who can't help their loved ones to bathe at home because of
> their own physical or health limitations, their loved ones physical limitations, or inadequate
> bathroom facilities in their home."

And the binding constraint, confirmed verbatim:
> "**You will need to arrange your own transportation** to Sheridan Villa located at 2460 Truscott Dr.
> in Mississauga."

Other services confirmed on-page: hair washing, basic nail care, shaving, changing dressings on
minor wounds, monitoring weight, referral to community resources.

## P024. Peel Respite Services (CDRCP) — **BUILD-PROGRAM** (administrator/registry)

**⚠ The NO-ELIGIBILITY-PROSE flag is CLEARED, and the cost is published.**

**Six tests**

1. **Entity** — a named service of CDRCP, corroborated from an **independent surface**: the
   respiteservices.com wind-down notice names Peel's host agency as
   *"Child Development Resource Connection Peel"* with `peelrespiteservices@cdrcp.com` and
   `https://infopeel.ca/respite`. Real.
2. **URLs** — `infopeel.ca/respite/` **200 LOADED-OK** (178KB, full prose).
   **`https://snipeel.ca/record/CDR0095` FAILED today: TLS certificate name mismatch, curl code 60,
   `000`.** `http://snipeel.ca/record/CDR0095` redirects to **`https://www.snipeel.ca/record/CDR0095`**,
   which is 200. **Fix the stored URL to the `www.` host.**
3. **Catchment** — Region of Peel.
4. **In-population match, quoted eligibility** — the prose the sweep said was owed, verbatim today:
   > "Respite care is a family support service that promotes active living and provides temporary
   > relief from the physical and emotional demands involved in caring for a family member who has a
   > disability."
   > "To develop and maintain a coherent access process for families of **children and adults**
   > requiring respite options."
5. **Contact** — 905-890-9432 · peelrespiteservices@cdrcp.com · 75 Watline Ave Unit 103, Mississauga.
6. **Current operation** — live Family and Provider registration, live classified ads, live
   facilitator function.

**⚠ Three corrections.**

**(a) The cost IS published.** Sweep: *"cost: not published"*. Site, verbatim:
> "**There is no charge for the use of the database.**"

**(b) The load-bearing caveats the sweep did not carry.** This registry is not a service — it is a
hiring tool, and the family carries the risk. Verbatim:
> "Respite providers are **not employees of CDRCP** - families accessing the database **contract
> respite providers directly**."
> "Each worker also has a Police Reference Check conducted, and has attended an information session;
> however, **it is an expectation that each family does their own screening**."
> "**We cannot guarantee that families will always find the support they require.** We strongly
> encourage caregivers to also recruit their own providers through community schools, churches,
> libraries and community centres."
> "Respite providers vary in experience, skill sets, and availability, and **should not be considered
> trained therapists**."

Against Toronto's verified absence this still inverts the cell — but the honest framing is
"a matching database you hire from", not "a respite service".

**(c) Peel's own live page still carries the dead brand.** `infopeel.ca/respite` describes
**respiteservices.com in the present tense** — *"respiteservices.com assists with providing
parent/caregiver relief…"* — 17 months after that site went dark. Noted, not fixed.

Also published on the page and worth carrying as the funding spine: ACSD, SSAH ("Up to age 18"),
Passport, ODSP, Incontinence Supplies Grant, RDSP, OHIP, CCB.

## P025. Oliver House — **BUILD-PROGRAM (+ provider row)** · **PHONE for the resident charge**

**Six tests**

1. **Entity** — real. Formal name, from `peel.cioc.ca/record/CAL1229`:
   **"Oliver House, Community Homes for Opportunity, Housing with Supports Region of Peel."**
2. **URLs** —
   - `peelregion.ca/housing-social-support/homeless-support/transitional-housing` **200 LOADED-OK**.
   - `peel.cioc.ca/record/CAL1229` **200 LOADED-OK**, Last Full Update **23 Jul 2025**.
3. **Catchment** — cioc Areas Served: **"Orangeville ; Peel Region"** — Orangeville is in, which the
   sweep did not have. Site: 18186 Heart Lake Rd, Caledon L7K 1Z6.
4. **In-population match, quoted eligibility** — verbatim from the Region's page, confirmed today:
   > "Specifically designed for those who **do not qualify for long-term care**, Oliver House serves
   > as a safe and affordable home for tenants **requiring supervision and assistance**. Peel Region's
   > supportive housing program aims to help individuals with **serious mental illness** achieve and
   > maintain stability by offering appropriate housing and support services."
   > "Offers permanent housing, room and board, personal support, and **assistance with activities of
   > daily living** for vulnerable adults with limited financial resources."

   **The serious-mental-illness sentence is confirmed verbatim.** The cioc record adds the age band
   the sweep did not have: **"Ages: 18 year(s) - 70 year(s)"** and *"Men and women who require a
   supportive housing environment."*
5. **Contact** — **oliverhousecorbett@gmail.com** · 519-927-5285 · fax 519-927-5677. The 519 numbers
   are correct (rural northwest Caledon).
6. **Current operation** — live on the Region's current page; cioc maintained Jul 2025.

**⚠ THE EMAIL DEFECT IS REAL AND CONFIRMED TODAY.** The Region's page prints, verbatim:
> "Email **oliverhousecorbett@gmail** to request a residential home referral application."

The cioc record prints the full **oliverhousecorbett@gmail.com**. Ship the full address; the Region's
page is broken.

**⚠ THE STREAM STRUCTURE IS REAL — BUT IT IS NOT ON THE URL THE SWEEP CITED.** This is a provenance
failure, not a fact failure. Searching `peelregion.ca/…/transitional-housing` today, 2026-08-20:

| string | result on the cited page |
|---|---|
| `Housing With Supports` / `Housing with Supports` | **ZERO** |
| `Community Homes for Opportunity` | **ZERO** |
| `47` | **ZERO** |
| `7 bed` | **ZERO** |
| `rent-geared` | **ZERO** |
| `per diem` / `per-diem` | **ZERO** |

The sweep asserted "Housing With Supports **returns 26 results site-wide**", "**CHO 47 beds**",
"**Housing With Supports 7 beds**", "**rent-geared-to-income**", and "Operated by SHIP (Community
Homes for Opportunity) 'in partnership with Region of Peel'" — **all against this one URL, which
carries none of them.** SHIP does appear on the page, but as a **separate, unrelated item**:
*"Services and Housing in the Province (SHIP) Provides access to other housing options. Visit SHIP's
website or call 905-795-8742."* — SHIP is not named as Oliver House's operator anywhere on it.

**The facts are nonetheless true — they are on `peel.cioc.ca/record/CAL1229`**, verbatim:
> "Oliver House is part of the Community Homes for Opportunity (CHO) program… **Total capacity is 52
> residents, delivered through two intake streams:**"
> "**Option 1: Community Homes for Opportunity (CHO) - 47 beds.**"
> "**Option 2: Region of Peel - Housing With Supports (HWS) - 7 beds.** Who HWS is for? HWS is for
> adults who need supportive housing with daily living assistance in a home-like setting."

**Add CAL1229 as the source for the stream structure.** Shipping those figures citing only the
Region's page would be unsourced.

**⚠ The best routing fact in the record, and the sweep did not have it** — verbatim:
> "**Important: All CHO applications must go through SHIP's central intake. Oliver House does not
> have access to CHO wait-lists, timelines, or application files. Please do not send CHO applications
> directly to the home.**"

Two doors, two agencies, and sending a CHO application to the house is a dead end. Also:
> "If Oliver House is at full capacity, eligible referrals are placed on a waiting list. If an
> applicant does not meet eligibility criteria, we will inform you and the referral will not be added
> to the waiting list."

**⚠ And one fact that should stop a caregiver.** cioc, verbatim: **"Accessibility: Not Accessible."**
A supportive-housing residence recorded as not accessible is a fact a family with a mobility need
must have before they apply.

**Cost — the expected negative, timestamped.** No per-diem, rent figure or room-and-board amount
appears on either surface. `per diem` and `per-diem` = **ZERO on peelregion.ca, 2026-08-20**. cioc
publishes a **rule but no number**, verbatim:
> "The tenants in the program pay their **rent based on their income**. The homeowner provides meals,
> snacks, and boarding for the tenants. The program covers the costs of medications and most health
> care expenses. Transportation for non-medical purposes and regularly scheduled recreational
> activities are also provided to tenants, with the clients being responsible for covering the
> associated costs. * **Fee assistance available.**"

Funding field: **"Provincial ; Fees - rent-geared-to-income ; Apply directly"** — so the sweep's RGI
claim is supported, by cioc. **Route to PHONE for the dollar figure only** — ledger #2. Everything
else ships.

---

# PEEL BEHAVIOURAL SERVICES

## P232. Peel Behavioural Services — **BUILD-PROGRAM (+ provider row)** — five programmes

## P129. Trillium Health Partners — Peel Behavioural Services — **REJECT (duplicate of P232)**

P129 and P232 are **the same body**. P129 is the `peel.cioc.ca/record/CDR0049` index view; P232 is
the provider's own site. Same phone (**905-712-4124**), same address (**5770 Hurontario St, Suite 101,
Mississauga L5R 3G5**), same ABA description. **Build one row, sourced from the provider's own site;
fold P129's cioc facts (Fees: None; Last Full Update 10 Jun 2026) into it as depth.**

**Six tests (P232)**

1. **Entity** — real; a Trillium Health Partners service with its own domain and its own site.
   The provider's own Patient Relations section links to THP, confirming the parent relationship.
2. **URLs, loaded today** — `/`, `/about-us`, `/referrals`, `/contact-us` all **200 LOADED-OK to
   curl** with a browser UA. **`/services` 403s to curl and serves cleanly to WebFetch** — the
   brief's channel note is right for that one path, wrong for the rest of the site. Footer
   **"Copyright © 2026 Peel Behavioural Services"** on every page.
3. **Catchment** — "must be over the age of two and **live in the Region of Peel**." Region-wide.
4. **In-population match, quoted eligibility** — verbatim:
   > "Our clients are individuals with developmental disabilities (including Autism Spectrum Disorder
   > and **individuals with a Dual Diagnosis**) experiencing behavioural difficulties. They must be
   > over the age of two and live in the Region of Peel."

   **⚠ A closed door the sweep missed entirely**, verbatim from `/about-us`:
   > "**Individuals living in Supported Living environments are not eligible for services through PBS.**"

   **⚠ And a hard diagnostic threshold**, verbatim from `/services`:
   > "Children under the age of 18 years of age must have either a developmental disability
   > (**IQ of 70 or lower based on psychological assessment**) or an autism spectrum disorder"

   That IQ number is the single most operationally decisive fact on the site and appears nowhere in
   the sweep.
5. **Contact** — **905-712-4124**; referral by phone **ext. 2202**; **fax 905-712-4128**; French
   line **ext. 2201**. The sweep had only the main number and the French extension — **the fax is
   the actual referral channel** and was missing.
6. **Current operation** — a live, in-effect operational notice; © 2026.

### ⚠ THE REFERRAL PAUSE IS STILL LIVE TODAY — AND IT IS NARROWER THAN THE SWEEP SAID

Confirmed verbatim on `/` and `/referrals`, **2026-08-20**:
> "*** Temporary Pause on New Referrals *** Due to high demand for our services in the community, we
> have reached full capacity. This has resulted in long wait times for preschool, children, and adult
> services… we are **temporarily pausing new referrals for the preschool, children, and adult core
> services along with adult preventative sexual health education program**… We encourage you to reach
> out to other providers who may be able to support your needs sooner. We will update our website
> once these services are available again."

**But the sweep wrote the door as shut.** Its rationale: *"The referral pause is operationally
critical — a family told to 'get a behaviour assessment' cannot currently enter here."* The site says
otherwise, verbatim on `/referrals`:
> "**Referrals to Take Charge Groups. Referrals continue to be accepted for Take Charge Groups** and
> will be assessed according to group fit and eligibility."

**The pause names four streams. The site lists five. Three doors are open.** Writing this row as a
closed service would be wrong in the caregiver-facing direction.

### The programme layer — both critic finds VERIFIED, one with a correction

Verbatim from `/services` (WebFetch, 2026-08-20):

| programme | eligibility, verbatim | status today |
|---|---|---|
| **Core Program** | Pre-School (2-6), Child (7-17), Adult (18+). "Children under the age of 18 years of age must have either a developmental disability (IQ of 70 or lower based on psychological assessment) or an autism spectrum disorder" | **PAUSED** |
| **Preventative Sexual Health Education** | 18+. "All adult clients must reside in the Peel region and been deemed eligible for services through **Developmental Services Ontario (DSO)**." | **PAUSED** |
| **Children's Therapeutic Respite Program** | "**All clients have a diagnosed developmental disability and are between the ages of 2 and 17 years.**" | not named in the pause — **OPEN** |
| **Foundations Program** | "**Clients must be between the ages of 18-27. Clients must be participating in day or work programs within Community Living Mississauga and Brampton-Caledon Community Living.**" | not named in the pause — **OPEN** |
| **Take Charge Groups** | "**Clients must have a diagnosis of ASD and be between the ages of 10 and 17.**" | **explicitly OPEN** |

**⚠ Correction to the critic's own quote — both sides.** The critic recorded Foundations as
*"Clients must be participating in day or work programs within **Community Living Mississauga**."*
The site says *"…within Community Living Mississauga **and Brampton-Caledon Community Living**."*
The gate is still a closed door — you cannot walk in off the street — but it is **two agencies, not
one**, and a Brampton or Caledon family reading the critic's version would wrongly conclude they are
excluded. Quote the site.

The **DSO-eligibility gate on the sexual-health programme** is a second closed door worth carrying,
and it is a stigmatised-class service — noted, and sourced from the agency's own site rather than an
index, per the brief.

---

# THE ERINOAKKIDS STACK — seven claims, one provider

Every ErinoakKids URL below was body-verified by `<title>`, because this site soft-404s under 200.

## P193. SmartStart Hub — **BUILD-PROGRAM**

1. **Entity** — a designated provincial SmartStart Hub. Real.
2. **URLs** — `/all-services/accessing-services/smartstart-hub` **200, title "SmartStart Hub"**.
   **⚠ `www.erinoakkids.ca/smartstarthubregistration` is a SOFT-404 today** (200 status,
   `<title>ErinoakKids - 404</title>`). The live path, from the page's own href, is
   **`/smartstarthubrequest`** (also `/all-services/accessing-services/smartstart-hub/smartstart-hub-request`).
   The sweep's stored registration URL is dead — **fix it.**
3. **Catchment** — verbatim: "the services and supports available in **Peel, Halton and Dufferin
   regions**."
4. **Eligibility, quoted** — verbatim:
   > "The SmartStart Hub at ErinoakKids is for those not sure what their child's needs may be, or
   > what services are available, but **it is not the only way to access children's services**.
   > Families do not have to go through the Hub to access ErinoakKids/community programs."

   **⚠ The age sentence is not on this page.** The sweep quoted *"children and youth from birth until
   the age of 19, or up to age 21 if they are in school and living in Ontario"*. Searching the page
   for `age of 19`, `birth` and `21`: **ZERO, 2026-08-20.** That is the standard provincial band, but
   it is not published here — do not attribute it to this URL.
5. **Contact** — 905-855-2690 / 1-877-374-6625, **press 9**; "Our Service Navigators will telephone
   the contact listed on the form between 8:00 a.m. and 4:00 p.m., **within two business days**."
6. **Current operation** — live request form and live callback SLA.

**⚠ A qualifier the sweep dropped, and it matters.** The full sentence:
> "There is no fee to connect with the SmartStart Hub at ErinoakKids. The initial, exploratory
> conversation will help determine appropriate and relevant services for your individual situation,
> **which may include fee for service supports**."

"Free" describes the phone call, not what it routes you to.

## P194. Preschool Speech and Language — **BUILD-PROGRAM**

All six tests pass; every quoted fact confirmed verbatim today.
> "Children with speech and/or language problems, aged **six months** until **June 30** of the year
> they are eligible to enter junior kindergarten (JK)."
> "…the child can be referred to the program again, up until **April 1** of the year that they are
> about to enter JK."
> "**Must live in Peel, Halton or Dufferin.**"

**The sweep's own warning is upheld: `lead agency` returns ZERO on the page, 2026-08-20.** Do not
assert it.

**⚠ New operational trap.** Verbatim: *"A **password is required** to open the PDF referral form,
which is identified on the Thank You page."* A family that closes the confirmation page cannot open
its own referral form.

## P198. Ontario Autism Program delivery — **BUILD-PROGRAM** ⚠ three streams, not four

1. **Entity** — real, an OAP delivery agency.
2. **URLs** — `/all-services/services/autism-services/service-offerings` **200, title "Ontario Autism
   Program"**.
3. **Catchment** — **⚠ NOT ON THE PAGE.** The sweep quoted *"children and youth who are registered
   with the Ontario Autism Program and reside in the Regions of Peel, Halton or Dufferin County"*.
   Searching today: **`reside in` = ZERO, `Dufferin` = ZERO, `Peel, Halton` = ZERO, 2026-08-20.**
   Catchment must be sourced from the org's service-area pages, not this one.
4. **Eligibility, quoted** — CMEY "**12 months to four years**"; Entry to School "**three to six years
   of age**", registered with OAP and entering school for the first time; Urgent Response Services up
   to 18, "Provides time-limited services and supports intended to respond rapidly to a specific need".
   Gate: "**your child must be registered with the OAP to access these services.**"
5. **Contact** — 905-855-2690.
6. **Current operation** — live service-offerings page; no dated waitlist notice.

**⚠ THE MOVE.** The candidate title claims four streams: *"CMEY, Entry to School, Urgent Response,
**Core Clinical**"*. **`Core Clinical` / `core clinical` returns ZERO on this page, 2026-08-20.**
The page's own stream list is CMEY · Entry to School · Urgent Response Services · Autism (ABA)
Services · Free Foundational Services. **Ship three OAP streams; drop "Core Clinical" or source it
elsewhere.** Toronto's zero-coverage comparison still holds.

## P199. OAP Foundational Family Services — **BUILD-PROGRAM**

1. **Entity** — the provincial FFS provider list. Real.
2. **URLs** — **`ontario.ca/page/ontario-autism-program-foundational-family-services` 200 LOADED-OK
   to curl direct today.** The sweep needed the r.jina.ai proxy; **store the direct ontario.ca URL.**
3. **Catchment** — deliberately none. Verbatim:
   > "You can access foundational family services from any of the providers listed below – **regardless
   > of where you live**. You can also choose to access services from multiple providers to meet your
   > family's needs, including virtual and in-person services, where available."
4. **Eligibility, quoted** — verbatim:
   > "**Everyone registered in the Ontario Autism Program is eligible to receive foundational family
   > services.** You can choose to access these services at any point based on your needs, **at no
   > cost**. **There are no limits to the number of times you can register for these services.**"

   **⚠ Two corrections.** (a) The sweep recorded ages as *"children under 18 registered with the
   Ontario Autism Program"* and cost as *"available at no cost for families with children under 18"*.
   **`under 18` returns ZERO on the page, 2026-08-20** — the eligibility sentence carries **no age
   qualifier at all**. Do not import a gate the province does not state. (b) "**There are no limits to
   the number of times you can register**" is a genuine unlock the sweep missed and belongs on the row.
5. **Contact** — as listed: **ErinoakKids Centre for Treatment and Development, 1230 Central Parkway
   West, Mississauga, 905-855-2690** (Central); **Kerry's Place Autism Services, 17345 Leslie Street,
   Suite 200, Newmarket, 905-841-6611** (Central). Note Kerry's Place is listed at its **Newmarket**
   head office, not a Peel address — which is fine precisely because the list is not catchment-bound.
6. **Current operation** — current provincial provider table.

## P227. ErinoakKids Family Support Fund — **BUILD-PROGRAM**

All six tests pass. Confirmed verbatim today: eligibility *"The need for financial assistance must
result from extraordinary costs directly related to child's illness/disability"*; client gate
**0–18, or a client of the 18+ overnight respite program**; income test **"Household annual income to
be under $75,000"**; *"Families must have exhausted other available financial resources"*; *"Must not
have received a grant from this fund in the preceding 12 months"*. Bands confirmed: **up to $1,000**
(prescribed medication, recreation, respite), **up to $2,000** (emergency), **up to $3,000**
(equipment). Staff-mediated route confirmed; **respiteadmin@erinoakkids.ca**.

**⚠ One currency citation fails.** The sweep's evidence included *"the post-relaunch site tree, which
also carries `/programs/summer-programs-2026`"*. **That path is a SOFT-404 today** (200 status,
`<title>ErinoakKids - 404</title>`). Drop it. The row does not need it — the **application form is
dated Aug 13, 2025** on the live page, which is real currency.

## P237. ErinoakKids as SSAH fund-management agency — **BUILD-PROGRAM** (administrator)

All six tests pass; this is the strongest operational-layer find in the cluster and it holds.
Confirmed verbatim: the child must *"need extra support, beyond what is expected for their age,
because of a physical and/or developmental disability"*, be **under 18**, be an Ontario resident
legally entitled to live in Canada, and live at home. Fund-management role confirmed: ErinoakKids
accepts invoice submissions, provides Service Navigator support, gives direct contact with financial
staff on balances, runs an online portal, publishes a payment schedule. Cost confirmed verbatim:
> "**No charge for this support when families are utilizing ErinoakKids as a supporting agency.**"

Contact **SSAH Client Financial Service Clerk 905-855-2690 ext. 2467** confirmed.
**URL refinement:** the page gives the deep application path **`https://www.tpon.gov.on.ca/indiv/#/ssah/apply`**,
more precise than the sweep's `tpon.gov.on.ca`. There is also a child page
`/special-services-at-home/ssah-respite-services` worth carrying as depth.

## P238. ErinoakKids Independent Living Program — **BUILD-PROGRAM** ⚠ write it cycle-agnostic

1. **Entity** — real, a named ErinoakKids programme.
2. **URLs** — `/all-services/programs/independent-living-program` **200, title confirmed**.
3. **Catchment** — ErinoakKids clients; held at the **University of Toronto Mississauga** campus.
4. **Eligibility, quoted** — the trap the sweep correctly identified, confirmed verbatim:
   > "**Applicants must be receiving centre-based physiotherapy and/or occupational therapy services
   > at ErinoakKids**"

   plus ages **16–19** and still attending high school. The title says "Independent Living"; the
   real filter is an active centre-based PT/OT caseload.
5. **Contact** — **Andrea Cachia, Life Skills Coordinator, 905-855-2690 ext. 2684**.
6. **Current operation** — **⚠ this is where it moves.**

**⚠ THE PAGE CONTRADICTS ITSELF, AND THE SWEEP QUOTED ONLY THE OPEN HALF.**
Sweep: *"we are still currently accepting applications until spaces fill up!"* and it called this
*"Strongest currency evidence of any find."*
The same page also says: **"Applications for the 2026 ILP program are now closed."**

Both sentences are on the page today. And the cycle it describes has **already happened**: the
interview date was **Saturday March 21, 2026**, and **"The 2026 program will run from July 5 to 15"**
— which ended six weeks before this check (today is 2026-08-20).

Per the brief's rule on time-bound facts, **this row must be written so it is correct today and after
the next cycle opens**: an annual programme, **$800 fee**, ~12 participants, held at UTM in early
July, interviews in March, applications in the winter. Do **not** ship "still accepting applications".
The **fee + Family Support Fund pairing (P227) is a real two-row interaction** and the page states it.

## P239. ErinoakKids Respite — **BUILD-PROGRAM** ⚠ the fees ARE published

**This candidate moves the most of any confirmed row.**

1. **Entity** — real. Two distinct sub-programmes with their own pages, plus a facility.
2. **URLs** — parent `/all-services/family-supports/respite` **200**; child
   `/respite/day-respite` **200**; child **`/respite/overnight`** **200**
   (⚠ the slug is `/overnight` — `/respite/overnight-respite` is a **SOFT-404**);
   `/respite/regional-respite-centre` **200**.
3. **Catchment** — Day Respite is explicitly gated: *"children living at home in **Peel or Halton**"*.
4. **Eligibility, quoted** — parent page:
   > "respite offers a short-term break for caregivers of children, youth or young adults with
   > complex medical or complex behavioural needs"

   **Overnight**, verbatim:
   > "children, youth and young adults **up to age 25** currently living at home, who have complex
   > medical and/or behavioural needs"

   **Day Respite**, verbatim:
   > "children living at home in Peel or Halton with challenging behaviour needs, autism or
   > developmental disabilities that make it difficult to access community based programs"

   — and its **exclusion**, which is the routing fact: children **who do not require nursing support
   for medical complexities**. That is the exact complement of P228 Darling Home, which requires
   nursing needs. The two rows should point at each other.
5. **Contact** — 905-855-2690 / 1-877-374-6625 **press 3** · respiteadmin@erinoakkids.ca.
6. **Current operation** — dated referral windows, below.

**⚠ MOVE 1 — the sweep recorded "cost: not published" and "medium on cost". The fees are published.**

| stream | published rate |
|---|---|
| Overnight, under 18 | **$340.00 per weekend stay** |
| Overnight, ages 18–25 | **$720.00 per weekend stay** |
| Day Respite, Saturday (6 sessions, 9am–3pm) | **$300** |
| Day Respite, Mon/Wed evening (6 sessions, 4pm–7pm) | **$250** |
| Day Respite, Tue/Thu evening (6 sessions, 4pm–7pm) | **$250** |

Overnight stays are Friday to Sunday, at the Brampton centre, and:
> "Stays are booked and confirmed only when: 1. We have received payment and a signed Terms of
> Engagement 2. All pre-assessments are complete."

**⚠ MOVE 2 — the "18+ stream" has a ceiling the sweep did not have.** It is **up to age 25**, not
open-ended 18+. And the 18–25 rate is **more than double** the under-18 rate — a fact that changes
what a family plans for across the 18 transition.

**⚠ MOVE 3 — "Regional Respite Centre" is resolved: it is a FACILITY, not a programme.** Verbatim:
*"The largest and most specialized respite centre in the province of Ontario"* — a **26-bed** facility
opened **2018** at **10145 McVean Drive, Brampton**, with two wings (Brannon Family Aspen Lodge and
Birch Lodge), nurses on site, accessible pool and Snoezelen Room. It is where overnight respite
happens. **Carry it as depth on this row; do not build it as a separate programme.**

**⚠ MOVE 4 — the site contradicts itself on current intake, and the child page is the one to trust.**
Parent page: *"Currently accepting referrals for fall."*
Overnight child page: **"Referrals for fall 2026 is now closed…Referrals for winter 2026 will open on
October 9, 2026."**
Day Respite child page: **"Registration for Recreational Respite fall sessions is now full."**
Write the row on the seasonal rule (four intakes, opening 12–14 weeks before each season), not on
either sentence. See phone ledger #9.

## P240. ErinoakKids Assistive Devices Resource Service (ADRS) — **BUILD-PROGRAM**

All six tests pass. Three referral streams confirmed with their own gates, verbatim:
- **Face-to-Face Communication** — full assessment: *"Client currently uses a minimum of 20 different
  symbols…to communicate intentionally in more than one environment"*; adapted access: *"at least 2
  different symbols… and has difficulty pushing buttons"*; Communicating with Pictures workshop:
  *"2-19 different symbols"*.
- **Writing Aids** — *"Client is unable to use a pen/pencil and paper to write due to a long-term
  physical disability"*, ages **7–18** for ADP funding, physical (not primary learning) disability,
  home-based writing needs beyond homework, with an under-6 pathway on adjusted criteria.
- **Adapted Access** — documented physical disability; complex switch needs at home.

ADP linkage confirmed. **Catchment reads Peel and Halton** (offices Brampton, Mississauga, Oakville,
Orangeville). This does partially answer the project's recorded "NO published ADP authorizer registry"
absence — for **children**, and only for these device classes. Do not over-claim it.

## P241. ErinoakKids Transitions Services — **BUILD-PROGRAM**

All six tests pass; eligibility confirmed verbatim as three referral reasons:
> "Clients approaching age 19 and preparing to enter the adult service sector or post-secondary
> education" · "Clients transitioning to high school with concerns regarding the appropriate setting
> and program" · "Clients with complex medical needs, to ensure those needs will be met within the
> adult service system"

**The clinician-only gate is confirmed** — referrals come from ErinoakKids clinicians already working
with the child, and the youth must already be receiving at least one other ErinoakKids service.
**A family cannot self-refer.** Contact **Jon Greenaway, Transitions Consultant, 905-855-2690 ext.
2420** confirmed. Cost not published (not decision-blocking for a clinician-referred service).

## P243. Longo Family Resource Centres — **DEPTH-EDIT** (ErinoakKids provider row)

**Moved off SHIP.** This is exactly the failure mode the task warned about: **a page section /
facility mis-modelled as a programme.** It lives under **About → Visiting Our Sites**, not under
Services or Family Supports, and its own sentence is a description of rooms:
> "Located at each of our three sites, the Longo Family Resource Centres (LFRC) offer children and
> their families access to information and resources."

There is no application, no eligibility criteria beyond being a client, no intake, no funding. It has
**no independent existence as a programme**. Facts confirmed and worth carrying **as depth on the
ErinoakKids provider row**: three sites (**Brampton, Mississauga, Oakville** — not Orangeville);
toy lending library restricted to *"clients currently receiving therapy"*; family lounge, resource
library, kitchenette, Wi-Fi and work stations free; therapeutic items (pencil grips, sensory toys,
therapy putty, loop scissors) for purchase; lending **8:30 a.m.–4:30 p.m. Mon–Fri**, cashiering
**9:00–12:00 and 1:00–4:00**; extensions **Brampton 2205 · Mississauga 2401 · Oakville 2480**.

---

# CALEDON COMMUNITY SERVICES — four candidates, two rows

**Resolution.** CCS appears four times in this cluster (plus once as a library-siting fact). It is
**one organisation with two genuinely distinct programmes**; the other two candidates are depth.

| candidate | resolution |
|---|---|
| **P229** CCS (the organisation) | **BUILD-PROVIDER** — the one org row |
| **P096** Specialized Transportation | **BUILD-PROGRAM** — distinct programme, own fares, own eligibility, own booking |
| **P097** Respite Companionship | **BUILD-PROGRAM** — distinct programme, different contact, different population |
| **P217** TransHelp delivery agent | **DEPTH-EDIT** — a fact about *TransHelp*, not a CCS row |
| **P076** in-branch library service points | **DEPTH-EDIT** — a siting fact, and it fails the disability test |

## P229. Caledon Community Services (the organisation) — **BUILD-PROVIDER**

1. **Entity** — real; a long-standing non-profit under contract to the Region since **June 2000**
   (confirmed in the Regional Council report, below).
2. **URLs** — `ccs4u.org/` **200 LOADED-OK to curl with a browser UA today** — the sweep's "403
   direct, r.jina.ai needed" no longer applies; sitemap **200**, 60 URLs, all with `lastmod`.
3. **Catchment** — Town of Caledon.
4. **Eligibility** — agency-level; per-programme prose in P096/P097.
5. **Contact** — **(905) 584-2300** · Evolve Caledon, 4 Industrial Rd, Bolton.
6. **Current operation** — sitemap `lastmod` **2026-08-19** across `/donate/*` (the day before this
   check) and **2026-05-25** across `/health/*`; plus a live forward-dated campaign on every page:
   > "Our annual gala returns **November 27** and tickets are available now!"

The structural point stands: Caledon is one of Peel's three municipalities and its local service
agency was absent from the inventory.

## P096. CCS Specialized Transportation — **BUILD-PROGRAM** ⚠ source URL correction

1. **Entity** — real, named programme.
2. **URLs** — `ccs4u.org/health/transportation` **200 LOADED-OK** (`lastmod` 2026-05-25) — **but it
   is the wrong source for most of the row.** I searched it today and got **ZERO** for the fare
   table (`$4`, `$30`), `Escorts ride free`, `two business days`, `municipal boundaries`, and
   `walker`. Every one of those facts is on the **child page**
   **`ccs4u.org/health/transportation/transportation-faq`** (**200 LOADED-OK**, `lastmod`
   **2026-07-17**). **Store the FAQ as the source.**
3. **Catchment** — verbatim (FAQ):
   > "Individuals that reside within the **municipal boundaries of the Town of Caledon**, generally
   > defined as south of Highway #9, North of Mayfield Rd, East of Winston Churchill Blvd and West of
   > Albion-Bolton Townline."
4. **In-population match, quoted eligibility** — verbatim on the parent page:
   > "Eligible clients are: **All Caledon seniors 60+. Persons with a disability 16+.** Caledon
   > residents unable to drive because of a short or long-term medical disability or are experiencing
   > mobility issues (**Applicants may be asked to provide a physician's note**). People who require
   > dialysis. Transportation needed due to a temporary medical need. TransHelp clients York Region
   > and WheelTrans transfer riders."

   **⚠ Two documentary gates the sweep missed:** the physician's-note clause above, and a named form
   on the page — **"CERTIFICATE OF DISABILITY TO BE SIGNED BY DOCTOR"**. Registration is not a form
   you fill in alone.
5. **Contact** — (905) 584-2300 ext. 217, 218, 221 · bookings@ccs4u.org · online booking
   `bookyourride.ccs4u.org`.
6. **Current operation** — FAQ `lastmod` **2026-07-17**; live gala campaign.

**⚠ THE HEADLINE ROUTING RULE IS REAL — I found it, on the FAQ, verbatim:**
> "If you reside in Caledon and **require a mobility aid to travel such as a wheelchair or walker you
> must apply to the Region of Peel TransHelp program**."

This is genuinely counter-intuitive and must be carried: the parent page advertises that the fleet
*"includes wheelchair-accessible buses"*, so a caregiver reading only that page would apply to the
wrong agency. **Also confirmed verbatim: "Escorts ride free of charge."** Full fare table confirmed
(Caledon $4 · Orangeville shopping $4 · Orangeville medical $5 · mall $5 · Brampton/Etobicoke/
Woodbridge/Georgetown/Newmarket $10 · Mississauga $20 · Toronto $30). Booking rule confirmed:
minimum **two business days**, maximum **seven days** in advance.

**⚠ New, and the sweep did not have it — service hours**, verbatim:
> "Monday to Saturday 6:00 a.m. – 6:00 p.m. **Sunday and Statutory Holidays 6:00 a.m. – 2:00 p.m.**"

The sweep carried "between 6 a.m. and 6 p.m." from the Town's page. The Sunday/holiday 2 p.m. cut-off
is a real constraint on getting home.

## P097. CCS Respite Companionship — **BUILD-PROGRAM** · PHONE for the rate

All six tests pass. Confirmed verbatim on `ccs4u.org/health/respite-companionship` (**200 LOADED-OK**,
`lastmod` 2026-05-25):
> "**Available for seniors and adults with disabilities**, respite companionship connects you with a
> respite worker and allows you to build a relationship and schedule that best suits your needs. Care
> is provided in client homes and/or in the community and can include light meal preparation,
> accompaniment to activities and personal companionship."
> "**This is a paid service program**"

Explicitly **not** limited to 65+. Contact **(905) 584-2300 ext. 225 · kshadlock@ccs4u.org**. Rate
unpublished — ship with the rate recorded as unpublished and see phone ledger #3. The sweep flagged
this correctly; no move.

## P217. CCS as TransHelp delivery, screening and booking agent — **DEPTH-EDIT**

**Moved off SHIP-as-administrator.** This is not a new organisation row — CCS already gets one
(P229). It is a **fact about the TransHelp row**, and it is the most operationally load-bearing fact
in this cluster.

**Source verified today:** `pub-peelregion.escribemeetings.com/FileStream.ashx?DocumentId=33423` —
**200, application/pdf, 3 pages**, extracted and read. (Curl with a browser UA works; the sweep's
note that WebFetch 403s is consistent with my experience of eScribe.)

Verbatim from the staff report:
> "**Caledon Community Services operates accessible transportation on behalf of the Region of Peel in
> the Town of Caledon.**"
> "Beyond offering specialized transit trip service, **CCS has acted as a TransHelp presence in
> Caledon for almost 25 years, providing TransHelp eligibility screening, trip scheduling, and serving
> as the main point of contact for Caledon residents requiring specialized transit services.**"
> "Caledon Community Services (CCS) has been under contract to the Region of Peel since **June 2000**…
> The partnership also includes the sharing of scheduling software to ensure Caledon residents receive
> a similar level of TransHelp service as provided in Brampton and Mississauga."

**Edit to make:** on the TransHelp row, record that **in Caledon the front door is CCS at
905-584-2300, not Peel's central TransHelp office** — screening, booking and first contact all sit
with CCS.

**⚠ A durability caveat the sweep did not carry.** The contract is a **one-year agreement with up to
three one-year extensions**, and the report explicitly puts the Caledon model up for reconsideration:
> "TransHelp intends to review and update the ATMP, beginning in 2025… **all contracted services
> including those provided by CCS in Caledon will be assessed**… The review is expected to evaluate
> the effectiveness of the current service delivery model in Caledon and **determine if changes are
> necessary**."

True today; flag for the next freshness pass rather than writing it as permanent.

## P076. CCS in-branch service points at Caledon Public Library — **DEPTH-EDIT**

**Moved off SHIP.** Two independent reasons.

**(1) It fails test 4.** The sweep's own record says it: *"disability_hook: **none stated for the
in-branch service points themselves**."* The services actually offered at the branches are
**"Employment and Training"** and **"Community Resources"** — generic services with no disability
gate. Under the project's disability-relevance inclusion rule, that is **routing knowledge, not a
row**. The disability hook the sweep imported belongs to CCS's *transportation* service, which is
already P096.

**(2) Its currency is 2024.** The library announcement loaded **200 LOADED-OK** today but is dated
**October 11 2024**, describes a schedule "Beginning October 1st", and the site footer reads
**"© Copyright 2025"**. **`2026` returns ZERO on that page, 2026-08-20.**

The partnership *is* ongoing — the library's own news index confirms it won the **2025 Ontario Public
Library Service Award** for *"its partnership with Caledon Community Services (CCS), launched in 2024,
which embeds CCS employment and community support staff"*, and CPL is publishing news into
January 2026. But **no 2026-dated confirmation of the branch schedule exists**, so the Tuesday /
Wednesday / Thursday 10 a.m.–5 p.m. timetable must not be shipped as current fact.

**Edit to make:** on the CCS provider row, note that CCS staff hold weekly in-person hours at three
Caledon Public Library branches (Caledon East, Southfields Village, Albion Bolton), **as published
October 2024 and not re-confirmed for 2026 — call 905-584-2300 to confirm the current schedule.**

---

# MARY CENTRE — three candidates, one organisation

**P093, P221 and P231 are the same body.** All three carry the same Peel office
(**1 Bartley Bull Parkway, Suite 18, Brampton L6W 3T7**), the same phone (**905-866-6300**), the same
fax (905-866-6304), the same email (support@marycentre.com) and the same six programmes. Build **one**
provider row.

## P221. Mary Centre — **BUILD-PROVIDER** (canonical)
## P093. Mary Centre — **REJECT (duplicate of P221)**
## P231. Mary Centre — Peel Region office and day programs — **REJECT (duplicate of P221)**

**Six tests (P221)**

1. **Entity** — real; a developmental-services agency with a staffed Brampton office.
2. **URLs** — `marycentre.com/` **200 LOADED-OK**, page stamp **2026-06-19**, footer
   **"© Copyright 2012 - 2026 MARY CENTRE"**; `marycentre.com/how-we-help/` **200 LOADED-OK**,
   page stamp **2025-10-16**.
3. **Catchment** — "Toronto, Peel and York Region"; day programs "Toronto & Peel"; Peel office in
   Brampton.
4. **In-population match, quoted eligibility** — no verbatim eligibility paragraph is published; the
   operative gate is **developmental disability + DSO referral**. Record it as not-verbatim, as the
   sweep proposed. Age, verbatim: *"The people we currently support range in age from **late teens**
   onwards."* — in scope. Passport, verbatim:
   > "Each person with a developmental disability who has been involved with the local DSO and has
   > been accepted for services is eligible for Passport Program Funding."

   Route, verbatim (the site's own four steps): take a look around the site → *"Contact your local
   DSO. They will provide the referral we need to work with you."* → *"**Passport Funding can be used
   for Mary Centre services.** Various opportunities are available. We can also assist in submitting
   information."* → get in touch.
5. **Contact** — 905-866-6300 · support@marycentre.com · 1 Bartley Bull Parkway Suite 18, Brampton.
6. **Current operation** — homepage stamped **2026-06-19**; © 2026.

Six programmes confirmed on `/how-we-help/`: Community Connections Support · **Respite Care** ·
Faith Inclusion/Outreach · **Day Programs (Toronto & Peel)** · Supported Independent Living ·
Supported Community Group Living. Respite cost, verbatim: *"Some of our services, such as respite,
do require an additional fee"* — no figure published.

**⚠ Currency correction.** P093 claimed *"**STRONG** — a dated **Executive Director Update, August
2026** on the own site (current month at time of check)."* **`August 2026` returns ZERO on
marycentre.com today, 2026-08-20.** "Executive Director Updates" is a **navigation menu item**, not a
dated post. The real currency is the page stamp **2026-06-19** and the © 2026 footer — good, but two
months older than claimed, and sourced differently. Correct it.

---

# THE cioc / FEE-FOR-SERVICE PROVIDER SET

## P133. Kerry's Place Autism Services — **BUILD-PROVIDER** ⚠ URL fix + the diagnosis gate is index-only

1. **Entity** — real; describes itself as *"Canada's largest Autism service provider to kids,
   teenagers, adults, and families."*
2. **URLs** — **⚠ `http://www.kerrysplace.org/Public/Home.aspx` returns 403 today** — a dead legacy
   path. **`https://www.kerrysplace.org/` is 200 LOADED-OK**, with news posts dated **August 2026**.
   **Fix the stored URL.** `peel.cioc.ca/record/CDR0155` **200**, Last Full Update **17 Mar 2026**.
3. **Catchment** — cioc Areas Served: Dufferin County ; Halton Region ; **Peel Region** ; Wellington
   County. **⚠ The record gives three Peel-serving centres, not one**: Brampton Resource Centre
   (**71 West Dr., Unit 28**, 905-457-1130), Mississauga Resource Centre (6535 Millcreek Dr. Unit 65,
   905-363-1111) and North Mississauga Resource Centre (6660 Kennedy Rd Unit 6, 905-293-9788), each
   marked "Serving Peel and Halton". The sweep carried only the 178 John Street head address.
4. **In-population match, quoted eligibility** — **⚠ this is the one soft spot.** The gate the sweep
   called *"the operationally decisive fact"* —
   > "All ages; must have a diagnosis under Pervasive Development Disorder spectrum/Autism Spectrum
   > Disorder"

   — is a **cioc Eligibility field**. **Kerry's Place's own site states no diagnosis requirement and
   no age restriction anywhere I could find, 2026-08-20.** Likewise cioc's *"Fees: None"* has no
   own-site counterpart. Ship the diagnosis gate **labelled as index-sourced**, and do not use it to
   route families away (the sweep's "families still awaiting assessment are excluded here → route to
   PIRS") until it is confirmed. Phone ledger #8.
5. **Contact** — **⚠ the own site publishes central intake, which the sweep did not have:
   1-833-775-3779 · info@kerrysplace.org · registration form at `/get-started/`.** cioc's *"Referrals
   made by individuals, families, or professionals"* is right in spirit; the actual 2026 route is the
   central form.
6. **Current operation** — **news posts dated August 2026 on the own site** — the strongest own-site
   currency in this whole cluster. Accreditation through Agrément Canada.

Services named on the own site: OAP services · ABA · supported living · **respite care** · camps ·
family and caregiver supports · employment services · transitional supports · **2SLGBTQ+ supports** ·
adult supports · skill-building groups. The 2SLGBTQ+ stream is a stigmatised-class service found on
the **agency's own site**, per the brief's rule, and is worth carrying.

## P138. Peel Association for Handicapped Adults (PAHA) — **BUILD-PROVIDER** ⚠ two corrections

1. **Entity** — real, a peer-run association with a live own site.
2. **URLs** — `peel.cioc.ca/record/CDR0284` **200**, Last Full Update **27 Jul 2026**;
   **`pahapeel.ca/` 200 LOADED-OK** (7KB — small but a real body, not a shell).
3. **Catchment** — Region of Peel.
4. **In-population match, quoted eligibility** — **⚠ the own site is broader than the index the
   sweep quoted.**
   - Sweep / cioc: *"Group of disabled and able bodied persons whose objective is to promote the
     interests of **physically disabled** adults within the Region of Peel"*, "Ages: 18 year(s) and up".
   - **Own site, verbatim:** *"Peel Association for Handicapped Adults (PAHA) is a non-profit
     organization that provides, facilitates and coordinates recreational, social and cultural
     activities for **disabled adults** within the Region of Peel."* and *"**We encourage any person
     who is disabled** to visit us and see if PAHA fits your desires as a meeting group."*

   The own site carries **no "physically" restriction**. Ship the broader own-site sentence; note the
   index's narrower phrasing. Writing this as physical-disability-only would wrongly exclude people.
5. **Contact** — **⚠ THE SWEEP'S HEADLINE FACT IS WRONG.** Sweep: *"**no phone or email published on
   the record** — website only. That absence is itself the operational fact… Carry the
   no-published-phone fact explicitly."* **The record publishes both, today:**
   > "Primary Contact: **Peter Somogyi, President; Phone: 905-451-7911; Email: peter@pahapeel.ca**"
   > "Alternate Executive: **Sandra Goudreau, Treasurer; Phone: 905-455-0150; Email:
   > sandra@pahapeel.ca**"

   Delete the absence claim; ship the numbers.
6. **Current operation** — **the best own-site currency in the cluster after Kerry's Place.**
   `pahapeel.ca` carries **"Copyright © 2026"** and a live forward-dated event list:
   > "**August 29: PAHA Summer Picnic**" · "**September 21: 2025-2026 PAHA Annual General Meeting**"

   The picnic is **nine days after this check**. Unambiguously running.

**⚠ Meeting details conflict; the own site wins.** cioc lists two groups (Mon 9:30–1:30 Brampton *
Wed 1–3:30 Cawthra Seniors Centre, Mississauga). The own site lists **one**: *"Every Monday… 10:00 am
to 1:30 pm, Knightsbridge Seniors Community Centre, 1A Knightsbridge Road, Brampton. We do not meet on
Statutory Holidays or if the weather is really bad."* Ship the own-site Monday group; carry the
Mississauga Wednesday group as index-sourced and unconfirmed.

Membership **$15/yr/person** and **self referral** are cioc-sourced and consistent with the site's
Membership Form. Low-cost peer community with no gate — the category rationale holds.

## P153. Recreational Respite — **BUILD-PROVIDER** · PHONE for fees

All six tests pass. `peel.cioc.ca/record/CDR0891` **200**, Last Full Update **04 Jun 2026**;
`recrespite.com/` **200 LOADED-OK**. Eligibility verbatim:
> "Recreational Respite promotes inclusion and nurtures social health for **children, youth and adults
> with disabilities, mental health experiences, and other barriers to participation** across Canada."

Ages **"2 year(s) and up"**, no upper bound. Areas Served: Halton Region ; **Peel Region** ; more in
Ontario; **"Boundaries: None"**. Entry step confirmed verbatim — *"An initial individual discovery
(assessment) is required (provided in-home)"* with a **"Discovery fee, hourly rate"**, amounts
unpublished. Contact **1-877-855-7070** · info@recrespite.com · groups@recrespite.com.

**⚠ Two facts the sweep missed, both worth carrying.**
**(a) The funding interaction is published, not inferred.** The sweep called Passport/SSAH purchase
"the obvious interaction to model". The record's Funding field states it outright:
> "Private - **Veteran's affairs, passport funding, OAP, and SSAH (special services at home),
> Jordan's principle**… **OAP, OAP URS and SSAH**"

**Jordan's Principle** and **OAP Urgent Response** are named funding routes we can state, not guess.
**(b) It is a commercial operator** — Service Level **"(60) Commercial"**, established 2008, no fixed
Peel address (mailing c/o Alliston). A family should know it is buying from a company, not accessing
a funded agency.

## P156. Options Mississauga — **BUILD-PROVIDER** · PHONE for fee + intake

All six tests pass. `peel.cioc.ca/record/CDR0290` **200**, Last Full Update **20 Feb 2026**;
`optionsmississauga.org/` **200 LOADED-OK**. Eligibility verbatim (record):
> "Options Mississauga provides unique programs, including employment training and paid work
> experience, for **individuals aged 18+ who are neurodiverse or have an intellectual disability**"

Own site, verbatim: *"has supported adults with intellectual disabilities, developmental delays, and
individuals on the autism spectrum since 1993."* Contact **905-274-8663** · opportunity@
optionsmississauga.org · 113 Lakeshore Rd W, Mississauga.

**⚠ It is four training programmes, not one.** The sweep described only the retail store. Both
surfaces list: **Retail Training · Arts / Visual Arts · Culinary · Horticulture (incl. microgreens)**.
The culinary rationale is published and worth carrying: *"About 2/3 of intellectually disabled adults
in Canada who are employed have found jobs in this sector."*

Currency: cioc **20 Feb 2026** plus a **2024-2025 Annual Report** on the own site (own-site footer
copyright reads 2018 — a stale template, not a dead site). **No eligibility, fees or application
fields exist on the record**, and the own site publishes no intake process — so the "18+" figure is
from the description, not an eligibility field. Phone ledger #5.

## P201. Child Development Resource Connection Peel (CDRCP) / InfoPeel — **BUILD-PROVIDER**

All six tests pass. `cdrcp.com/` **200 LOADED-OK**, `infopeel.ca/` **200 LOADED-OK**. Hook confirmed
verbatim on cdrcp.com today:
> "Our InfoPeel and Service Pathways department provides **free resources on specialized services for
> children, youth, and adults with special needs**."

Catchment Region of Peel. Contact **905-890-9432** · 75 Watline Avenue Unit #103, Mississauga ·
Mon/Wed/Fri 08:30–17:00, Tue/Thu 08:30–19:30. Currency: **"2025 AGM Report"** and
**"CDRCP's New 5-Year Strategic Plan (2024-2028)"** live on the homepage — note **`2026` returns ZERO
on cdrcp.com, 2026-08-20**, so currency is 2025-dated, which is adequate but should be re-checked next
pass. Independently corroborated as Peel's respite host by the respiteservices.com notice (P230).

**Not a duplicate of P024.** P201 is the organisation; P024 is the named registry service it operates.
Both ship. The multi-tenancy flag is resolved in P024's favour: 75 Watline Ave Unit 103 is CDRCP's own
address, published on both cdrcp.com and every cioc record footer.

## P202. MCCSS Central West Regional Office — **BUILD-PROGRAM** (administrator) ⚠ scope correction

1. **Entity** — real; a ministry regional office physically in Mississauga.
2. **URLs** — `peel.cioc.ca/record/CDR1678` **200**, Last Full Update **27 Mar 2026**.
3. **Catchment** — "Dufferin County ; Halton Region ; **Peel Region** ; Waterloo Region ; Wellington
   County".
4. **In-population match, quoted eligibility** — SSAH, verbatim and fuller than the sweep had:
   > "be under 18 years of age" · "have a written diagnosis of a developmental and/or physical
   > disability **from a physician, psychologist or psychological associate, nurse practitioner,
   > ophthalmologist and/or audiologist**" · "be a resident of Ontario and legally entitled to live in
   > Canada" · "live at home and not receive support from other residential services"

   **⚠ Two closed doors the sweep did not have**, verbatim:
   > "Only one individual with decision-making responsibility for the child can apply for funding. If
   > you have a parenting order (joint custody), **only one parent can apply for funding**."
   > "Please note that **children under the care of children's aid societies are not eligible** for
   > the SSAH program."

   And the widened diagnosis-author list (**nurse practitioner, ophthalmologist, audiologist**) is a
   real unlock — families told "you need a paediatrician's letter" may already have a qualifying one.
5. **Contact** — 6733 Mississauga Road, Suite 200, Mississauga L5N 6J5 · **905-567-7177** ·
   1-877-832-2818 · fax 866-563-9708 · **⚠ E-Mail `SNUMississauga@Ontario.ca`, which the sweep did
   not have.**
6. **Current operation** — record updated **27 Mar 2026**; live TPON application route
   `https://www.app.grants.gov.on.ca/indiv/#/ssah`.

**⚠ THE MOVE — the candidate is over-scoped.** It is titled *"SSAH, **ACSD** and **Enhanced Respite**
intake for Peel"* and its rationale claims *"'Enhanced Respite' is a third programme name at the same
office we carry nowhere."* Searching **CDR1678** today, 2026-08-20:

| string | hits in CDR1678 |
|---|---|
| `ACSD` | **0** |
| `Enhanced Respite` | **0** |
| `Assistance for Children` | **0** |
| `Severe Disabilities` | **0** |

**The cited record is an SSAH record only.** Ship it as the SSAH intake/administration row. ACSD and
"Enhanced Respite" must be sourced from the 211central records the candidate listed as merely
"surfaced" and never loaded, or dropped. Do not ship a three-programme claim on a one-programme
record. (The naming wrinkle the sweep flagged is real and harmless: the address and ontario.ca say
**Central West**; cioc labels it Central.)

## P218. Applewood Centre for Adult Learning — **BUILD-PROVIDER** · PHONE for fee

1. **Entity** — real; charity **#850242413RR0001**.
2. **URLs** — `applewoodcentre.com/` **200 LOADED-OK**. (The sweep's `/admissions` 404 was a path
   guess; the content is on the main site.)
3. **Catchment** — Mississauga; Peel's Community Investment Program roster marks it Ward 8.
4. **In-population match, quoted eligibility** — **⚠ the verbatim exclusion list the sweep marked
   BROWSER-NEEDED is now obtained.** Inclusion, verbatim: *"Applewood Centre for Adult Learning is a
   one-of-a-kind day program in Mississauga where adults with special needs come to explore their
   potential…"*, **"Has a developmental disability"**, can participate safely in a group, can
   transition between activities with staff support, and **"Does not require continuous one-to-one
   supervision"**. Exclusions: **"Does not elope or wander from supervised areas"**; no
   *"aggression that places other participants or staff at risk"*; cannot require **mechanical lifts
   or physical transfers**. Minimum age **21**, no maximum.

   **⚠ New and material: "Currently has a waiting list for wheelchair users."** A capacity fact that
   changes the answer for a whole population, and it was not in the sweep.
5. **Contact** — **905-826-6260** · info@applewoodcentre.com · 3566 South Common Court, Mississauga
   L5L 2B1. Route: Student Application package, then a **half-day free trial**.
6. **Current operation** — **⚠ no date of any kind on the own site** — no copyright year, no news, no
   calendar. Currency rests entirely on an external but authoritative source: a **2025 Peel Community
   Investment Program Core Fund** grant of **$71,492**, per a staff report tabled at Regional Council
   **2026-06-25**. That is adequate for ship, but it is externally sourced and should be re-checked
   next pass.

The rationale holds: Peel's carried "Adult Day Services" is a seniors service at LTC centres, so this
is the answer for a 25-year-old. **Fee unpublished — phone ledger #6.**

## P219. DEEN Support Services — **BUILD-PROVIDER** · PHONE for fee + intake

1. **Entity** — real; charity **#850137241RR0001**.
2. **URLs** — `deensupportservices.ca/` **200 LOADED-OK**. (`deensupport.com` and `deensupport.ca` do
   not resolve — consistent with the sweep.)
3. **Catchment** — **⚠ narrower in Peel than the sweep implied.** Peel's grant roster marks it serving
   Brampton and Mississauga; **its own site names only Mississauga** in Peel (Muneeba Centre,
   **1486 Southdown Rd, Mississauga L5J 2Z4**), plus Ottawa (Jami Omar Mosque) and Scarborough
   (Islamic Institute of Toronto). Record the own-site footprint.
4. **In-population match, quoted eligibility** — Day Program: **"adults with intellectual and
   developmental disabilities"**, "Monday to Friday from 9AM to 4PM in Mississauga" plus a virtual
   Zoom option. Five services confirmed on the own site: **Day Program · Drop-In (Sundays) ·
   Caregiver Network · Mobility/Peer Network · Vision Network**.
5. **Contact** — Mississauga **+1 905-593-3461**; Ottawa +1 343-202-5558; Scarborough +1 647-836-3461.
6. **Current operation** — live recurring programming: the **Caregiver Network** meets
   *"bi-weekly virtual support group on **Tuesdays from 8:00-9:00 pm EST**"*, and Sunday drop-ins run
   at all three sites. Own-site footer reads **© 2025**. Corroborated by a **2025 Peel Core Fund
   grant of $110,000** in the 2026-06-25 staff report.

**Fees and intake route are published nowhere** — phone ledger #7. The caregiver network and the
vision network are categories Peel's carried set does not cover; the rationale holds.

## P228. The Darling Home for Kids — Respite Care — **BUILD-PROGRAM**

All six tests pass, every fact confirmed verbatim today.

**Channel note:** `darlinghomeforkids.ca/respite-care/` **200 LOADED-OK to curl** (201KB) — but
**WebFetch 403s on it**. That is the exact inverse of Peel Behavioural Services. Both channels are
needed in this wave.

Eligibility, verbatim:
> "Children must: be between the ages of **0-18 years**. qualify for **enhanced respite funding**
> (i.e. your child's needs have been designated as **medically fragile and/or technology dependent**)…
> **live in the Peel/Halton/Waterloo/Wellington/Dufferin area**. **require ongoing, frequent nursing
> interventions and monitoring on a daily basis for survival.**"

Named examples confirmed: tracheostomy tube care · airway management (suctioning, repositioning, chest
physiotherapy, aspiration risk) · oxygen support · tube feeding (G-tube, GJ tube, NG tube) · routine
urinary catheterization · complex seizure management. Fees confirmed: **"Overnight Stay $25/calendar
day. Day Program $15/calendar day."** Route confirmed as a gated five-step flow with
**"Application reviewed by The Darling Home for Kids within 45 days"**. Contact **905.878.7673** ·
info@darlinghomeforkids.ca · 5657 15th Side Road, Milton.

**⚠ Three facts the sweep did not have.**
**(a) Intake is quarterly**: *"Intake days are held **4 times per year**."*
**(b) Eligibility is re-tested**: *"Eligibility is reassessed regularly by The Darling Home for Kids
(at a minimum of **once per year**) to ensure continued eligibility."* A family can age or improve out.
**(c) A published cross-row interaction** — verbatim:
> "Respite invoices can be remitted directly from the organization that manages your enhanced respite
> funding (**ErinoakKids**, Halton Support Services, etc.), or families can pay the invoice directly
> through credit card or e-transfer."

That is P237 (ErinoakKids as fund manager) named by a second, independent provider. Model the link.

**⚠ One sweep fact I could not confirm today.** The exclusion *"children who demonstrate dangerous
behaviours"* — **`dangerous behaviour` returns ZERO on `/respite-care/`, 2026-08-20.** It is likely
inside the JS-gated eligibility screener. Do not ship that exclusion as quoted until it is seen.

Pairs precisely against **P239 ErinoakKids Day Respite**, which excludes children requiring nursing
support. Between them Peel's medical-complexity respite question is answered in both directions.

## P233. Community Living Mississauga — Child and Youth Programs — **BUILD-PROGRAM ×5**

`clmiss.ca/child-and-youth-programs/` **200 LOADED-OK**. Five programmes confirmed with ages,
residency and session structure:

| programme | ages | residency | structure |
|---|---|---|---|
| Early Childhood Education Resource Services | infants–preschool | licensed care facility in **Brampton, Caledon, or Mississauga** | ongoing resource consultation |
| Summer Teen Activity Program | **13 to 21 years of age** | "resident of Mississauga" | Mon–Fri 8:30–4:30, summer |
| Children's Summer Support Program | **4-12 years of age** | "resident of Mississauga" | Mon–Fri 8:30–4:30 or 9:00–5:00 |
| Weekend Respite Programs | **13 and 17 years of age** | "resident of Mississauga" | 6-month session: 12 Friday Night Out evenings + 6 Saturday Teen Activity days |
| Futures | **16-21** | "residents of Mississauga" | two-week sessions, 8:30–4:30 |

The ECE hook is verbatim disability-gated: *"support to facilitate the successful inclusion of children
who have a **developmental disability** into licensed community child care programs"*; the Children's
Summer Support and Weekend Respite entries name **intellectual disability**.

The PIRS linkage the sweep flagged as absent from our data is confirmed verbatim:
> "Through **Peel Inclusion Resource Services (PIRS)**, our team of Resource Consultants work with
> community Early Childhood Educators to promote inclusive learning experiences."

Contacts: **905-542-2694 ext. 2246** (Manager of Respite and Leisure Services) for four of five;
**905-791-7800 / PIRS@peelregion.ca** for ECE.

**Catchment is the load-bearing fact**: ECE covers all three municipalities; **the other four are
Mississauga-residents-only**. A Brampton family reading "Community Living Mississauga runs weekend
teen respite" is excluded.

**⚠ Cost: NOT PUBLISHED for any of the five, and no Passport/SSAH mention anywhere on the page** —
confirmed today. The rows ship (real programmes, real ages, real route), but fees are a depth gap —
phone ledger #10.

---

# P037. VON Peel Region — **DOWNGRADE-TO-NEEDS-VERIFICATION** ⚠ catchment failure

**Moved off SHIP.** Two legs fail.

1. **Entity** — VON is real. Not in dispute.
2. **URLs** — `centralwesthealthline.ca/displayService.aspx?id=61229` **200 LOADED-OK**.
3. **Catchment — FAILS.** The candidate is titled **"VON Peel Region"** and records catchment as
   **"Peel Region"**. The record's own field, verbatim today:
   > "**Area Served: Mississauga, South Etobicoke, Oakville, Milton**"

   That is **Mississauga only within Peel — not Brampton, not Caledon** — and it straddles into
   Halton and Toronto. The referral route corroborates it: *"contact **Mississauga Halton** Central
   Registry at 905-281-4443"* — a Mississauga-Halton corridor body, not a Peel one. The sweep's
   headline claim, *"Peel's Meals on Wheels operator"*, is wrong for two of Peel's three
   municipalities.
4. **In-population match, quoted eligibility** — this leg passes. Verbatim:
   > "Eligibility / Target Population: **Older adults and people with disabilities**, who need
   > physical, social, or emotional supports"

   And SDL is genuinely attendant-care-shaped, verbatim: *"Supports for Daily Living (SDL) provides
   24-hour pre-scheduled or urgent on call response for support services including multiple daily
   visits based on individual needs by trained personal support workers (PSWs) * personal care could
   include bathing, dressing, grooming, medication assistance/reminders, light food preparation"*.
   New: **"Fees: Varies per program"** and **"Application: Call * no referral required"** — the sweep
   left both untranscribed.
5. **Contact** — Mississauga Halton Central Registry **905-281-4443**. Passes.
6. **Current operation — FAILS.** The candidate's only currency evidence is *"live healthline
   record"*. **The record carries no "Last Updated" date at all — `Last Updated` returns ZERO,
   2026-08-20** — and per the brief a healthline record is an index, not the provider's own surface.
   **No own-site leg was obtained by the sweep or by me.**

**Verdict: DOWNGRADE-TO-NEEDS-VERIFICATION.** Correct the catchment to
**Mississauga · South Etobicoke · Oakville · Milton** before anything is built, and get a VON own-site
leg for the Peel-serving branch. Shipping this as "VON Peel Region" would tell a Brampton or Caledon
caregiver they can get Meals on Wheels from a body that does not serve them.

---

# P230. respiteservices.com is dead as a front door — **CORRECTION CONFIRMED**, both sides, dated

**Re-proved today, 2026-08-20, with the exact URLs and statuses.**

**Side A — the notice.**
`https://respiteservices.com/about-us/` → **301 → `https://respiteservices.com/index.html` → 200
LOADED-OK.** (⚠ URL correction: the sweep recorded `/about-us/` as a plain LOADED-OK; it is a
redirect. Store the root.) Verbatim on the live page:
> "Thank you for your involvement with RespiteServices.com / SupportYourWay.ca, whether you are
> seeking or providing direct support in Ontario. **Unfortunately, effective April 1, 2025, this site
> no longer operational.** The Geneva Centre in Toronto, which has hosted the site since its launch,
> has made the difficult decision to end their role as owner and host of this site."

The page's own host-agency table names Peel's host verbatim:
> "Community: **Peel** — Host Agency: **Child Development Resource Connection Peel** — Contact: Peel
> Respite Services at Child Development Resource Connection Peel, Email: **peelrespiteservices@cdrcp.com**,
> Website: **https://infopeel.ca/respite**"

and Halton's separately:
> "Community: **Halton** — Host Agency: **Central West Specialized Developmental Services (CWSDS)** —
> Contact: intake@cwsds.ca"

This independently corroborates P024/P201 **and** confirms the qualification to the standing "CWSDS
serves both Peel and Halton" fact: **CWSDS is Halton's respite host, not Peel's.**

**Side B — DSO Central West still points at the dead site.**
`https://www.dsocwr.ca/community-resources/` **200 LOADED-OK, 2026-08-20.** It **still links
`https://respiteservices.com/`**, described in the present tense as a live resource:
> "respiteservices.com — Provides your caregiver(s) with a short break from caregiving so they can
> take some time off to recharge and reconnect."

And it offers no correct alternative: on that page, **`infopeel` = ZERO, `CDRCP` = ZERO,
`SupportYourWay` = ZERO, 2026-08-20.**

**Both sides quoted, both dated.** The correction stands exactly as claimed: if we mirror DSO Central
West's resource list we send Peel families to a site that has been dark for 17 months. Point at
`infopeel.ca/respite`.

---

# Phone ledger

| # | who / number | ask for | the exact question | why it blocks ship |
|---:|---|---|---|---|
| 1 | **Rosa's Centre — 905-791-7444** (learn@rosascentre.com) | anyone in the office | "Is the adult day program running now, in 2026? What is the current daily rate? Is there a minimum age of 21? Do you serve Vaughan, or only Brampton, Mississauga and Caledon?" | **Settles the cluster's weak leg.** Own site frozen since 2022-02-26; the $80–$100/day price and the 21+ gate exist only in index records; catchment conflicts between the own site and both indexes. |
| 2 | **Oliver House — 519-927-5285** | the home operator | "For the Housing With Supports (7-bed) stream, what does a resident actually pay per month, and how is the income-based rent calculated? Is fee assistance automatic or applied for?" | Cost is the first question a family asks. `per diem` = ZERO on peelregion.ca; cioc gives a rule, no number. Everything else on P025 ships. |
| 3 | **CCS Respite Companionship — 905-584-2300 ext. 225** (kshadlock@ccs4u.org) | Kim Shadlock | "What is the hourly rate for respite companionship, and is there a minimum booking?" | Site says only *"This is a paid service program"*. A respite row without a rate cannot be compared. |
| 4 | **Recreational Respite — 1-877-855-7070** (info@recrespite.com) | Client Relations | "What is the discovery/assessment fee, and what is the hourly rate for one-to-one support? Can Passport, SSAH, OAP URS or Jordan's Principle pay both?" | Families are surprised by a paid in-home assessment before service starts. |
| 5 | **Options Mississauga — 905-274-8663** (opportunity@optionsmississauga.org) | Christine Barlow, ED | "Is there a fee for the training programs? What is the intake process, and is 18 a firm minimum age?" | No eligibility, fees or application field exists on the record and none on the own site. |
| 6 | **Applewood — 905-826-6260** (info@applewoodcentre.com) | admissions | "What is the program fee (daily/monthly/annual)? How long is the current waiting list for wheelchair users?" | Fee published nowhere; the wheelchair waitlist is a live capacity gate. |
| 7 | **DEEN — 905-593-3461** | day program intake | "What does the Day Program cost, and what is the intake process? Is the Caregiver Network open to non-clients?" | Neither fee nor intake route is published on any surface. |
| 8 | **Kerry's Place — 1-833-775-3779** (info@kerrysplace.org) | central intake | "Is a confirmed ASD/PDD diagnosis required to access community services, or will you work with families still awaiting assessment? Are community services free?" | The diagnosis gate and "Fees: None" are **cioc index fields with no own-site counterpart**, and the sweep wanted to route undiagnosed families away on that basis. |
| 9 | **ErinoakKids respite — 905-855-2690 press 3** (respiteadmin@erinoakkids.ca) | respite administrator | "Your Respite page says you are accepting fall referrals; the Overnight page says fall 2026 is closed and winter opens October 9. Which is current, and are Day Respite fall sessions full?" | The site contradicts itself across parent and child pages; the row must state one correct intake status. |
| 10 | **Community Living Mississauga — 905-542-2694 ext. 2246** | Manager of Respite and Leisure Services | "What do the Summer Teen Activity, Children's Summer Support, Weekend Respite and Futures programs cost, and can Passport or SSAH pay for them?" | Cost is unpublished for all five and no funding route is named. |
| 11 | **Peel Behavioural Services — 905-712-4124 ext. 2202** | intake | "Are the Foundations Program and the Children's Therapeutic Respite Program still accepting referrals, or does the pause cover them too?" | The pause names four streams; the site lists five. Confirming which doors are open decides how the row reads. |

---

# Movement count

**38 candidates. 8 moved to a different verdict (21%).**

| candidate | proposed | verdict | why it moved |
|---|---|---|---|
| **P136** Rosa's Centre | SHIP | **PHONE** | Own-site leg obtained but frozen at **2022-02-26**; the $80–$100/day price and the 21+ gate are **index-only**; no 2026 provider-surface evidence. |
| **P037** VON | SHIP | **DOWNGRADE** | Catchment is **Mississauga · South Etobicoke · Oakville · Milton**, not "Peel Region"; currency is registry-only, no own-site leg. |
| **P093** Mary Centre | SHIP | **REJECT** | Duplicate of P221 — same office, phone, fax, email, programmes. |
| **P231** Mary Centre Peel office | SHIP | **REJECT** | Duplicate of P221. |
| **P129** THP–Peel Behavioural | SHIP | **REJECT** | Duplicate of P232 — same phone, address, service. |
| **P076** CCS library service points | SHIP | **DEPTH-EDIT** | No disability hook (its own record says so); services are generic employment/community resources; schedule is 2024-dated and unconfirmed for 2026. |
| **P217** CCS TransHelp agent | SHIP | **DEPTH-EDIT** | A fact about the TransHelp row, not a new organisation row; CCS already gets one via P229. |
| **P243** Longo Family Resource Centres | SHIP | **DEPTH-EDIT** | A **facility under About → Visiting Our Sites**, not a programme — no eligibility, no intake, no funding. |

**A further 14 keep a BUILD verdict but carry a material correction:**
P024 (eligibility prose found, cost published, snipeel URL broken) ·
P025 (stream/bed/RGI facts absent from the cited URL — re-source to cioc CAL1229; new 18–70 band; "Not Accessible") ·
P096 (fares, escorts, booking and the wheelchair rule are on the **FAQ child page**, not the cited parent; new physician's-note and Certificate of Disability gates) ·
P133 (cited URL 403s; diagnosis gate is index-only; central intake number missing) ·
P138 (**"no phone published" is false** — two named contacts with numbers; own site widens eligibility beyond "physically disabled") ·
P153 (funding routes incl. Jordan's Principle are published; commercial operator) ·
P156 (four training programmes, not one) ·
P193 (registration URL is a **soft-404**; the quoted age sentence is not on the page; "no fee" has a fee-for-service tail) ·
P198 (**"Core Clinical" = ZERO** — three streams, not four; catchment quote absent) ·
P199 (**"under 18" = ZERO** — no age gate stated; "no limits on registrations" missed; direct ontario.ca now works) ·
P202 (**ACSD and "Enhanced Respite" = ZERO** on the cited record; new CAS and single-parent exclusions; email missing) ·
P227 (one currency citation is a **soft-404**) ·
P232 (pause covers **4 of 5** streams — Take Charge explicitly open; Foundations gate names **two** agencies not one; IQ≤70 gate; supported-living exclusion) ·
P238 (page contradicts itself on whether applications are open; the 2026 cycle **ended six weeks ago** — must be written cycle-agnostic) ·
P239 (**fees ARE published** — $340/$720 overnight, $300/$250 day; ceiling is **age 25**, not open 18+; Regional Respite Centre resolved as a facility; intake status contradictory).

**Cross-cutting finding for the build:** `erinoakkids.ca` returns **HTTP 200 with a "404" title** on
every bad path — proved against two deliberately bogus URLs today. Three URLs in this cluster are
soft-404s that the sweep recorded as loaded or surfaced. Every ErinoakKids URL must be validated by
page title, not status code.
