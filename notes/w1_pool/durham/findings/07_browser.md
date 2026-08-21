# durham — 07_browser (real-browser modality)

STATUS: IN PROGRESS (started 2026-08-21). Written early per brief; re-saved as work proceeds.

## DEFERRED ITEM 1 — Grandview Kids `/inclusive-recreation/` — **CLOSED (partially): STILL BLOCKED at the page, but the PROGRAMME is confirmed and dated by another route**

**Browser verdict on the page itself: BLOCKED — a genuine WordPress password gate.**
Loaded `https://grandviewkids.ca/inclusive-recreation/` in a real browser (mcp__Claude_Browser__, tab-6).
The 400 KB body is theme/asset weight; the `<article>` element's entire text is:
> "This content is password-protected. To view it, please enter the password below. Password:"
This is the brief's named "WordPress password gate" variant of the blocked-200. It is not a JS
render failure and no amount of clicking opens it. **Classified: BLOCKED (password gate).**

Corroborated server-side — `curl https://grandviewkids.ca/wp-json/wp/v2/pages?slug=inclusive-recreation`:
`{"id":64108,"modified":"2026-08-18T16:02:06","status":"publish","link":".../inclusive-recreation/","title":"Inclusive Recreation","content":{"rendered":"","protected":true}}`
⚠ **`modified: 2026-08-18` — three days before this sweep.** The gate is not an abandoned page; it is
an actively maintained page deliberately closed to the public (almost certainly a registration
portal for enrolled families). No Wayback capture exists (`cdx?url=grandviewkids.ca/inclusive-recreation*`
returns `[]`), so it has never been public.

### Grandview Kids — Inclusive Recreation program (incl. camps)
- **What it is:** Grandview Kids' inclusive recreation program line — year-round recreational programming and camps for children/youth with physical, communication and developmental needs, staffed with Special Needs Counsellors.
- **Who runs it:** Grandview Kids (Grandview Children's Centre) — the children's treatment centre for Durham Region. Charity / provincially-funded CTC.
- **Which municipality:** all of Durham Region; delivered from six sites (below).
- **Catchment:** Durham Region (children's treatment centre for the region).
- **Disability hook (quoted, from the org's own current job posting):** "Grandview Kids provides an array of specialized programs, rehabilitation services, and outpatient clinical treatments to children and youth with **physical, communication, and developmental needs**." The Inclusive Recreation manager is "responsible for providing support to **inclusive recreation programs, including camps**, ensuring the safety of clients attending programs … providing leadership, supervision, direction and support to Head Leaders, Coordinators, **Special Needs Counsellors** and other staff".
- **Ages:** children and youth (0–18 range for the CTC; camp/recreation specifics sit behind the gate).
- **Cost / value:** NOT OBTAINABLE — sits behind the password gate. Do not guess.
- **How to apply:** registration route is behind the gate; the manager "review[s] registration forms and applications prior to start or registration in a program to identify client's needs for additional supervision or support." Front door 905-728-1673 / 1-800-304-6180.
- **URLs:** `https://grandviewkids.ca/inclusive-recreation/` — **200 but PASSWORD-GATED** (browser-verified). `https://grandviewkids.ca/wp-json/wp/v2/pages?slug=inclusive-recreation` — **LOADED-OK** (proves publish status + modified date).
- **Contact:** Grandview Kids, **1461 Harwood Avenue North, Ajax, ON L1T 0R3** (HQ, from the job posting's correspondence block).
- **Currency evidence — this is the find:** `Job Posting 26.24 — Program Manager, Inclusive Recreation (Contract Full-time)`, media-library date **2026-02-23**, at `https://grandviewkids.ca/wp-content/uploads/Job-Posting-26.24-Program-Manager-Inclusive-Recreation-1FTE-March2026-September2026.pdf` (downloaded, extracted with pypdf, 4 pages). It states: "**Contract Duration: March 2026 – September 30th, 2026** (with the possibility of extension)", salary "$82,972.50 - $97,071.00 per annum", "On-Site / In Person", applications due "5:00 PM March 3rd, 2026", reporting to "the Director, Clinical and Client Services". **A dated, first-party artifact proving the program is staffed and running through the 2026 season** — exactly the leg the six-test bar usually cannot fill.
- **Confidence:** HIGH that the program exists and runs in 2026; **the page's own contents remain unread**.
- **Modality + provenance:** 07_browser — browser confirmed the gate; wp-json + media-library enumeration got round it.
- **Already carried?** No — `grep -i grandview data/local_resources.csv data/programs.csv` = 0 hits.

### Grandview Kids — SIX SERVICE SITES (the location layer no other finder carried)
Enumerated from the site's custom post type `location` via `wp-json/wp/v2/location?per_page=100` — a
post type that does **not** appear in the sitemap and is invisible to page-level crawling:
| Site | URL | wp `modified` |
|---|---|---|
| Ajax — Headquarters (1461 Harwood Ave N) | /location/ajax/ | 2025-01-24 |
| Oshawa — Dwyer | /location/oshawa-dwyer/ | 2026-02-28 |
| Whitby — **at the Abilities Centre** | /location/whitby-abilities-centre/ | 2026-02-28 |
| Bowmanville Health Centre | /location/bowmanville-health-centre/ | 2026-02-28 |
| Port Perry | /location/port-perry/ | 2026-02-28 |
| Grandview School | /location/grandview-school/ | 2025-01-10 |
⚑ **Grandview Kids delivers out of the Abilities Centre in Whitby** — the two Durham bodies on this
work list are co-located, which matters for routing a family.
- **Confidence:** HIGH (first-party REST enumeration, four of six re-saved 2026-02-28).
- **Already carried?** No.

### ⚑ Durham recreation-funding crosswalk — "Recreation Funding Handout • TR H #10" (Grandview Kids)
- **What it is:** A 7-page Grandview Kids therapeutic-recreation handout that crosswalks, **per Durham municipality**, every recreation fee-assistance route a family with a disabled child can use — plus the national funders and the per-municipality Jumpstart contact.
- **URL:** `https://grandviewkids.ca/wp-content/uploads/Recreation-Funding-Info-Sheet-Final-Edit.pdf` — **LOADED-OK** (downloaded, 335 KB, 7 pages extracted with pypdf).
- ⚠⚠ **CURRENCY WARNING — media-library date 2026-01-26 is the UPLOAD record but the document is demonstrably OLD:** it cites CERB as a live eligibility route, uses the **2016** LICO table, and prints Grandview's **former** address ("600 Townline Road South, Oshawa, ON L1H 7K6") rather than the current Ajax HQ. **Treat every figure in it as a LEAD requiring live re-verification, never as a value to ship.** I flag it because of what it *routes to*, not what it asserts.
- **What it uniquely adds** (checked against the other Durham finders' output — `grep -ril` across `notes/w1_pool/durham/findings/`):
  - **The Jumpstart per-municipality contact roster for Durham** — nobody carried this: Ajax → Boys and Girls Club of South West Durham (Jasmin Oblitey, 905-831-3777) · **Brock → Township of Scugog** (Tanya Budgen, 905-985-8698 x101) · Clarington → Municipality of Clarington (Jennifer Stycuk, 905-435-1061 x2564) · Oshawa → Boys and Girls Club of Durham (Lisa McNee Baker) · Pickering → City of Pickering (Sharon Milton, 905-420-4620 x3601) · Scugog → Township of Scugog · Uxbridge → Township of Uxbridge (Tracey Kerr) · Whitby → Town of Whitby (Sarah Klein, 905-430-4310). ⚑ **Brock Township has no Jumpstart contact of its own — Scugog serves it.** That is precisely the kind of routing fact a family cannot find.
  - **"Community Programs Offering Funding Support"**: Abilities Centre (Sheree Nicholson, snicholson@abilitiescentre.org) · Boys and Girls Club of Durham (Lisa McNee Baker) · Girls Inc. Durham (Tracey McCannell, tmccannell@durham.girls-inc.org, 905-428-8111 x22).
  - Municipal subsidy contact desk numbers: Ajax 905-619-2529 x7247 · Oshawa 905-436-3311 · Whitby 905-655-2893 / subsidy@whitby.ca · Pickering smilton@pickering.ca · Clarington kaucoin@clarington.net 905-623-5728 x2590 · **Scugog Craig Belfry 905-985-8698 x102 / cbelfry@scugog.ca** · **Uxbridge Amanda Ferraro 905-852-9181 x400 / aferraro@town.uxbridge.on.ca**.
- **Already covered elsewhere (do NOT re-author):** Oshawa R.A.M.P. (15 files in this findings dir mention it), Clarington Fee Assistance + Inclusion Membership Discount (the handout's "Membership Access Program (MAP)" is the **old name** for what `01_municipal_clarosh_subagent.md` carries as the Inclusion Membership Discount — same programme, renamed; worth noting as an alias), Ajax/Pickering/Whitby fee assistance, and Access 2 (carried as `prog_access2`).
- **Confidence:** HIGH for the document's existence and contents; **LOW for its figures' currency** — stated plainly above.
- **Modality + provenance:** 07_browser — Grandview `wp-json/wp/v2/media?search=recreation`, a layer the sitemap does not list.

### Grandview Kids — Saturday Respite Services (⚠ EVIDENCE OF A PROGRAMME THAT MAY HAVE QUIETLY ENDED)
- **What it is:** A paid Saturday respite block: caregivers get a break while youth do recreational activities with peers.
- **Quoted, verbatim from the flyer:** "Participants must be **past or current Grandview Kids clients. Ages 13-18.**" · "5 spots available. **Cost is $235.**" · "Services are on **April 1, April 15, and May 6, 2023**, at the **Oshawa Main Site**. For ages 13-18, sessions are from **12:45 to 3:35 PM**." · "Registration is non-refundable if you are unable to attend some or all sessions."
- **URL:** `https://grandviewkids.ca/wp-content/uploads/Saturday-Respite-Services.pdf` — **LOADED-OK**; the flyer points to `Grandviewkids.ca/saturday-respite-services`.
- **Currency:** ⚠ **the only dates are 2023 and the site named is the Oshawa Main Site, which is no longer HQ.** Flagged for the verifier as a possible ended-programme-with-a-live-looking-artifact. Do NOT ship the $235 figure.
- **Confidence:** LOW on currency, HIGH that the programme existed in this form.
- **Already carried?** No.

---
---

# ⬛ ROUND 2 — the modality RESUMED after a usage limit, and the WORK LIST IS NOW CLOSED

Round 1 (above) closed **item 1 only** (Grandview Kids `/inclusive-recreation/`). The remaining
five items were finished in round 2. **Full disposition, with the renders / genuinely-gone /
still-blocked classification for each, is the table in `07_browser_hunt.md`.** Candidates live in:

| where the work is | items it closed |
|---|---|
| **`07_browser_sub_lakeridge.md`** (sub-agent, **Opus / claude-opus-5**) | ⚠ **the `lh.ca` relaunch** — `lakeridgehealth.on.ca` 301s to `www.lh.ca` **preserving the path with NO redirect map**, so every legacy `/en/ourservices/*.asp` 404s at the new site. Per the relaunch rule that is **"URL moved", never "programme ended" — and it held in every case: 4 repointed · 0 gone · 0 blocked.** ⭐ `/Intensive-Ambulatory-Program.asp` was **absorbed, not ended.** ⚠ **Its Section 2 (the `durham.ca` document layer) still reads PENDING** — partially superseded by `08_axes`, which enumerated `durham.ca/sitemap.xml` (2,409 `<loc>`) and worked its `/media/<hash>/` layer. |
| **`07_browser_sub_rec.md`** (sub-agent, **Opus / claude-opus-5**, round 2) | **Oshawa Kicks · Pickering FC · Born This Way Dance · Abilities Centre programme layer — all four CLOSED, all four classified RENDERS.** ~11 candidates and **8 corrections to `06_snowball`, each with both sides quoted**. **59 tool calls, ZERO WebSearch, no browser used.** |

## The three round-2 results this file's own reader most needs
1. ⛔ **Oshawa Kicks "All Abilities" QUIETLY ENDED.** It ran **May 26 – Aug 15 2025** and is
   **absent from the 2026 offering**, on three first-party legs — while **`/allabilities` still
   returns HTTP 200** (a SportsEngine sign-in page). This is the brief's *"a program that had
   QUIETLY ENDED but still had a live-looking page"*, caught.
2. ⭐ **The Abilities Centre answers this file's own open item.** Round 1 recorded that
   *"Grandview Kids delivers out of the Abilities Centre in Whitby"*; round 2 enumerated the
   Centre's **~25 programmes** — **TR in Summer** (4 blocks, **Jun 29 → Aug 21 2026, M–F 9–3,
   FREE for DDSB/DCDSB students**), **Thrive** (DSO-gated), Community Connections, camps.
   ⚠⚠ **The Membership Assistance Program's ODSP rule is NOT an auto-qualification** — an ODSP
   Statement is **one of several alternative income proofs**, followed by *"a completed application
   **for review**"*, in person at the Welcome Desk, **re-applied annually**. **Do not write "ODSP
   recipients qualify."**
3. ⭐⭐ **The instrument finding retires a blocker recorded by another modality.** `06_snowball_hunt`
   wrote that Oshawa Kicks and Pickering FC *"NeedS a browser"*. **They do not** — SportsEngine
   sites are `sitemap.xml`-enumerable to plain `curl`, and **`parasportontario.ca/clubs` is a
   fully enumerable province-wide adapted-sport club directory** nobody in this wave had used.

⚠ **Both sub-agents are declared with the model named explicitly on the spawn (`claude-opus-5`),
one level deep, neither permitted to spawn further. At most two were ever live at once.**
