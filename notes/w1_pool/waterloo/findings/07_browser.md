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
