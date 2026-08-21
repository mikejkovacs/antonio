# waterloo — 07_browser (real-browser modality)

STATUS: IN PROGRESS (started 2026-08-21). Written early per brief; re-saved as work proceeds.

## DEFERRED ITEM 1 — Community Care Concepts — **CLOSED. Its service mechanics are now published, and a prior finding is CORRECTED.**

### ⚠⚠ CORRECTION — both sides quoted, as the brief requires

- **What `01_municipal.md` (line 373) records:** "the site is an old-style static HTML site whose
  service names in the nav **carry no hrefs at all** (the only hrefs on the whole site are
  `index.htm`, `services.htm`, `contact.htm`, `location.htm`, `Job092010.html`). So **there is no
  per-service page** — no eligibility, no fees, no booking rules, no service hours for Assisted
  Transportation. A verifier will need to phone." Confidence recorded there: "**LOW on service
  mechanics — nothing published.**"
- **What is actually true:** there are **nine per-service pages** and they serve real prose. Verified
  two ways.
- **Timestamp guard:** `git log --oneline -- notes/w1_pool/waterloo/findings/01_municipal.md` — this
  correction is against the file as it stands on 2026-08-21; the claim above is quoted verbatim from it.

**WHY BOTH A SCRAPER AND A BROWSER MISS THEM — a failure mode I did not find named in the brief, so
recording it: the links are invisible to href-scraping AND to rendered-text extraction, by two
different mechanisms at once.**
1. In the **raw HTML** the service menu is a Dreamweaver `MM_showMenu` pop-up from roughly 2005. The
   items are not `<a href>` at all — they are **JavaScript string literals inside a `<script>` block
   that is itself wrapped in an HTML comment**:
   `mm_menu_0121111212_0.addMenuItem("Assisted&nbsp;Transportation","location='assistTransport.htm'");`
   An href scrape of the delivered HTML therefore returns exactly the five hrefs `01_municipal` lists.
2. In a **real browser** the legacy `mm_menu.js` runs and the anchors DO materialise — I measured
   `anchorCount: 16` with real hrefs (`assistTransport.htm`, `congregate.htm`, `homemaking.htm`,
   `friendlyvisit.htm`, `maintenance.htm`, `mow.htm`, `seniorday.htm`, `volunteer.htm`,
   `homeatlast.htm`, `location.htm`, `contact.htm`, `Job092010.html`) — **but the menu builds into a
   hidden layer, so `document.body.innerText` does NOT contain the string "Assisted Transportation"**
   (measured: `bodyTextHasServiceNames: false`, while `domHasAssistTransportHref: true`).
   **Any `get_page_text` / `r.jina.ai` / readability-style extraction drops them too.**
   ⚑ The rule for the pool: **on a legacy site, scrape `document.querySelectorAll('a')` hrefs from the
   live DOM, not the delivered HTML and not the rendered text.** Neither alone is sufficient here.

### The TLS fact, re-measured
`curl https://www.communitycareconcepts.ca/` → **`curl: (35) Recv failure: Connection reset by peer`**,
HTTP code `000`. `http://www.communitycareconcepts.ca/` → **200, 6,302 bytes**. Confirmed again on
2026-08-21. **This live agency has no TLS at all; any https-upgrading tool records it as DEAD.** It is
the volunteer-transport provider for three townships, one of which (Wellesley) has no GRT service at
all — so the false-dead is expensive. **Store the `http://` URL, and flag on the row that https fails.**

### ⚠⚠ CURRENCY — the real problem with this body, and it is worse than "undated"
`01_municipal` recorded the site as "UNDATED". It is worse: **the site has not changed in ten years.**
Wayback CDX (`cdx?url=communitycareconcepts.ca&matchType=domain&collapse=timestamp:6&filter=statuscode:200`)
returns the **same content digest `PPF3D5NHV2RSYWN5NT3YNUBTN3KOCUUL`** on every capture from
**2016-02-24 through 2026-01-14** — 25 captures, byte-identical content, a full decade.
So the prose below is *published* but is **not evidence of current fees, hours or fleet**. The currency
that stands is external and municipal: the Township of Wilmot's live 2025/26 snow page names CCC's
toll-free number as the current help route. **A verifier must phone 519-664-1900 before any fee,
notice period or vehicle claim ships.** Do not ship "minivan" or "48 hours" as current without that call.

### Community Care Concepts — Assisted Transportation (the item the task asked for)
- **What it is:** Door-to-door volunteer/van transportation, primarily to medical appointments, for the three western Waterloo townships.
- **Who runs it:** Community Care Concepts of Woolwich, Wellesley and Wilmot — independent non-profit, volunteer-based. (Charity tier; named by the Township of Wilmot as its snow-help route.)
- **Which municipalities:** Woolwich, Wellesley, Wilmot. **NOT North Dumfries.**
- **Catchment (source's words):** "Community Care Concepts provides high quality support services throughout the **Townships of Woolwich, Wellesley and Wilmot**."
- **Disability hook (quoted):** "This enables **seniors and special needs clients** to remain as independent as possible in their own homes." ⚠ Thin and generic — but explicitly not seniors-only, which is what keeps it in the 0–65 population. The per-service pages do **not** restate an age or disability gate.
- **Service mechanics — VERBATIM from `/assistTransport.htm` (LOADED-OK, http, browser + curl):**
  > "Our **minivan** is now available for **door to door service for medical appointments**. We also rely on our courteous **volunteers using their own vehicles** for these appointments as well as other destinations when the van is booked or not available. This service is available **Monday to Friday**. There is a **minimal fee** for this service with an additional small f[e]e for extra stops. We also require **at least 48 hours notice** to try to schedule your transportation needs."
- **Cost:** "minimal fee" + "small fee for extra stops" — **no dollar figure is published anywhere on the site.** Absence stated at the grain of the whole site.
- **How to apply:** phone 519-664-1900 / 1-855-664-1900, ≥48 hours ahead, Mon–Fri.
- **URLs:** `http://www.communitycareconcepts.ca/assistTransport.htm` — **LOADED-OK (http only; https = TLS reset)**; parent `http://www.communitycareconcepts.ca/` — **LOADED-OK**.
- **Contact:** 929 Arthur St. S., Elmira, ON N3B 2Z2 · 519-664-1900 · toll free 1-855-664-1900 · fax 519-664-1944 · info@communitycareconcepts.ca (from `/contact.htm`, LOADED-OK).
- **Currency:** see the decade-frozen warning above. **LOW.**
- **Confidence:** HIGH that the page says this; **LOW that the fees/fleet are current.**
- **Modality + provenance:** 07_browser — live-DOM anchor scrape after `mm_menu.js` executed, then each `.htm` fetched.
- **Already carried?** No (`grep -i 'Community Care Concepts' data/*.csv` = 0).

### Community Care Concepts — the other EIGHT service pages, now readable
All fetched at `http://www.communitycareconcepts.ca/<file>` — every one **LOADED-OK**. Quoted:
- **`/homeatlast.htm` — Home at Last** (hospital-discharge-to-home; the one a caregiver needs at 4pm on a discharge day): "If you are an **older adult** and are being discharged from hospital alone either from an i[n]patient stay or from an emergency visit **ask your nurse or doctor** about Home At Last." Mechanics: "coordinating an enhanced hospital discharge process to meet a pre-determined discharge time, with community support services arranging **transportation home and a Personal Support Worker** to assist the patient to get settled. The worker may **prepare a homecoming meal, pick-up prescriptions and basic groceries, and remain with the patient for up to six hours.** The next day, the Home at Last Care Coordinator will follow up with the patient and family to arrange any needed community services and supports." ⚠ **READ FOR EXCLUSION: this page's own eligibility prose says "older adult" — unlike the mission statement, Home at Last is NOT stated as open to younger disabled adults.** Flagged for the verifier as the one service on this site whose prose narrows the population. The route is via the hospital, not via CCC.
- **`/friendlyvisit.htm` — Friendly Visiting** — the strongest disability hook on the site, and it is a **caregiver-relief** service: "Our friendly visitors provide one on one companionship and friendship to **seniors and adults with special needs** who feel lonely and isolated in their homes." / "**There is no charge for this service.**" / "This program provides a weekly visitor to a person who **lives with a family member or caregiver**. Visitors provide companionship to **relieve family and friends from their care giving role** and help relieve stress placed on family relationships." ⚑ Free, weekly, explicitly framed as respite for the family caregiver — this is the most shippable single item on the site.
- **`/maintenance.htm` — Inside and Outside Maintenance** (this is what Wilmot's snow page routes to): "The service arranges for an individual worker to undertake basic home maintenance and/or repair jobs. Generally, the job is **beyond the client's or their caregiver's capability** to undertake or arrange by themselves. The job may be undertaken regularly, occasionally or one time only. A variety of yard work services include **raking leaves, cutting grass, trimming shrubs, gardening and weeding. Heavy and seasonal cleaning services are also available.** There is a **low priced hourly rate that is paid directly to the service provider.**" ⚑ Note the payment model: **paid directly to the worker, not to CCC** — that matters for anyone trying to use Passport/SSAH funds against it, and it is not the model a family would assume.
- **`/homemaking.htm` — Homemaker Services:** "light housekeeping, shopping and meal preparation. **After a home assessment is completed**, the Program Coordinator **matches a homemaker** with the senior, taking into consideration location, interests, skills and general personality." "**low priced hourly rate that is paid directly to the service provider.**" ⚠ This page says "**the senior**" throughout — narrower than the mission statement. Flag.
- **`/mow.htm` (Meals on Wheels) · `/congregate.htm` (Congregate Dining) · `/seniorday.htm` (Seniors Day / Alzheimer's Program) · `/volunteer.htm`** — all LOADED-OK. The Seniors Day/Alzheimer's programme reads as 65+-oriented → **out of the 0–65 population**; noted, not swept.
- **`/services.htm`** — LOADED-OK but its body is **the nav and nothing else** (extracted text: "Community Care Concepts" alone). ⚑ A textbook **nav-only partial render** — and here it is not a proxy artefact, the page genuinely has no article. Anyone who checked only `/services.htm` would correctly conclude "no service detail exists"; the detail is on the nine sibling files.

---
---

# ⭐ CLOSURE — every deferred item in this modality is now dispositioned

**Written by the parent (Opus, claude-opus-5) in the resumed run**, after the first run was killed
by a host usage limit. Two sub-agents did the hidden-layer and registry legs; both are declared in
`07_browser_hunt.md`. **Nothing below is re-authored — this is the map.**

| # | deferred item | disposition | where |
|---|---|---|---|
| **1** | ⚠⚠ **Community Care Concepts serves NO working TLS** — the volunteer-transport provider for three townships, one with no GRT service at all | ✅ **CLOSED by the parent, above.** `curl` exit **35** on https, **200 on http**, re-measured. **Nine per-service pages recovered** and a prior "there is no per-service page" finding CORRECTED — the links are invisible to href-scraping *and* to rendered-text extraction, by two different mechanisms at once. ⚠ **And the currency is worse than "undated": Wayback CDX returns the SAME content digest on all 25 captures from 2016-02-24 to 2026-01-14 — a byte-identical decade.** Store the `http://` URL. Phone 519-664-1900 before shipping any fee. | `07_browser.md` (above) |
| **2** | ⚠ **WRFN Housing Resource List** — 229,903 bytes, fetched 200 in a browser but could not be got to disk; 57 compressed object streams | ✅⭐⭐ **CLOSED.** **It is open, 9 pages, and self-dated "Updated February 9, 2026."** ⚑ **Method worth propagating: when a PDF is reachable only inside the browser, `import()` pdf.js INTO the page and extract text there — do not ship base64 out.** ~14× cheaper and it solved the blocker. **Every named Waterloo housing body enumerated**, and **every one is 0/0 in `data/`** — each non-zero grep verified row-by-row as a *different area's* body (Hamilton/Toronto/Oakville/Peel/Halton). Includes the **DSO Central West Housing Navigator** by name and direct email, EDSC's *"we don't accept applications until there's a vacancy"*, **KWHab 878 Frederick (completing May 2026)**, Extend-A-Family facilitation **(launching April 2026)**, and the **Lutherwood → Starling Community Services rename** (both 0/0, so a naming warning, not a stale-row correction). | `07_browser_subL_layers.md` |
| **2b** | The **Wayback `wrfn.info/userContent/*` layer**, hundreds of PDFs, unworked | ✅ **ENUMERATED**, and the most family-facing documents pulled. ⚠ Archival documents are recorded as archival — **an archived PDF is not currency evidence**, and the file says which is which. ⚠⚠ **Measured trap: Wayback's `id_` replay TRUNCATES AT EXACTLY 1,048,576 bytes and the stub still parses** — `file` reported "23 pages" on a broken file, proven against true sizes of 2.07 MB and 1.37 MB. | `07_browser_subL_layers.md` |
| **3** | **`forms.regionofwaterloo.ca`** — "never explored"; `forms.<town>.ca` absent from every sitemap | ✅ **CLOSED, AND THE PREMISE IS REFUTED — recorded because a wrong premise in a brief is itself a defect.** The pool **already names all eight `forms.*` hosts** and `01_municipal.md:429` had already worked one. All eight mapped at DNS level: ⚠ **every host that resolves 301s to the main site, so its clean 200 is the HOMEPAGE, not a form index**; **`forms.kitchener.ca` and `forms.cambridge.ca` are NXDOMAIN.** ⭐ **What the leg DID find instead: a hidden "I want to…" MEGA-MENU on the Region's site that is NOT in the 1,249-URL sitemap.** | `07_browser_subL_layers.md` |
| **4** | **The GovStack / eSolutions accordion layer** — ten measured hits, incl. a tax deferral in accordion 9 of 10 | ⚠ **CLOSED AS AN OVERLAP, not as new work.** **20 pages across the four townships and the Region fully expanded** — and the township accordion layer turned out to be **already closed by `01_municipal`**. The sub-agent **confirmed the overlap rather than re-authoring it**, which is the right call and is recorded so the critic can see the axis was swept, not skipped. One genuine provenance finding surfaced; three surfaces recorded as **verified empty** so nobody re-sweeps them. | `07_browser_subL_layers.md` |
| **5** | **Dunara Homes** — both domains 000; *"the next step is a REGISTRY, not another domain probe"* | ✅ **CLOSED by the registry leg, and the instruction was exactly right.** **Both probed domains never existed.** The real domain was **`dunara.com`** (a `.com`), found via Wayback CDX — 2,000 rows, last content capture 2020-08-15, every root capture since a 301. **Dunara amalgamated with Thresholds Homes and Supports effective 1 May 2020.** ⭐ **The Waterloo value is the SUCCESSOR, not the deceased:** Thresholds is Kitchener-headquartered, alive (pages `modified` 2026-08-19/20) and **not in `data/`** — six programmes written up, ⚠ **including one that EXCLUDES developmental disability and acquired brain injury as a primary cause while another explicitly INCLUDES them.** | `07_browser_sub_registry.md` |
| **6** | **Wellesley Hospice** — CHPCA lists it at a health centre whose own 58-page sitemap never mentions it. *"UNSETTLED, leaning stale."* | ✅⭐⭐ **SETTLED — and "leaning stale" was the wrong lean.** Its real name is **"Woolwich and Wellesley Hospice"**, and `wchc.on.ca/event-type/woolwich-and-wellesley-hospice/` is **live 200 today**, saying *"We have not set the next date for this program."* → **DORMANT, NOT DEFUNCT.** ⚑ **Why the sitemap leg could never have found it: WCHC's `sitemap_index.xml` has 8 sitemaps and NOT ONE covers the `event-type` taxonomy.** The sibling's absence was structurally unreachable by the method used — a reusable finding. ⚠ Still open: the current session, which needs the call to **519-664-3794**. | `07_browser_subL_layers.md` |
| **7** | Any GovStack/eSCRIBE surface yielding a NEW disability-gated municipal programme | ⚠ **HONEST NEGATIVE, with the grain stated.** No new disability-gated municipal programme from this leg. | `07_browser_subL_layers.md` |

## ⭐ WHAT THE BROWSER MODALITY PRODUCED THAT NO OTHER MODALITY COULD
- **CHAC (Community Housing Access Centre) waitlist numbers** — ⚠⚠ **1-bedroom non-senior = EIGHT YEARS**, the longest on the board and **exactly the unit a single disabled adult needs**; ~8,000 active applications; and **the one-offer policy — refusing an offer costs you your application date** — which appears in **zero** other pool files. All 0/0 in `data/`.
- **The MCCSS Waterloo Region Supportive Housing Registry** — the actual queue, by municipality.
- **The APSW & DSO Housing Navigator Expansion Project** (Central West / Waterloo Region).
- **Two decks the pool had recorded as truncated, read in full** off `wrfn.info`.

## ⚠ FLAGGED AND DELIBERATELY NOT ASSERTED — a correction that must not be written on this evidence
WRFN's list states the **Canada-Ontario Housing Benefit "will end in March of 2029"**, and our five
COHB rows carry **no sunset**. ⚠ **A parent-authored resource list is not authority on a provincial
programme's sunset.** Per the corrections rule — *a correction is a claim about a difference and a
difference cannot be evidenced from one side* — **this needs one check against Ontario's own page
before anyone edits those rows.** Recorded as a lead, not as a correction.

## ⚠ NAMED AS UNSWEPT, so a truncated leg stays distinguishable from a converged one
The **~35 named housing bodies** from the WRFN list are leads at **test 1 only** (independently
verifiable entity). They need a first-party or `wwhealthline.ca` pass. ⚠ **The sanctioned
`wwhealthline.ca` replacement leg was NOT run by the browser modality** — flagged as an un-run leg
rather than implied coverage. Also open: **WCHC's own nav (3 sites) and footer (4, including a New
Hamburg site in Wilmot) disagree with each other.**
