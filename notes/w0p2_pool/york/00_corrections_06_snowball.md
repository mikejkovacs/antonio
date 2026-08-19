# York — CORRECTIONS raised by finder 06 (agency snowball), 2026-08-19

Corrections only. **Nothing under `data/` was edited by this finder.** Each item names the row or
the pool file it corrects, the evidence, and what should change.

---

## C1. `loc_yssn_passport` / `loc_yssn_crisis` — YSSN once ran York's region-wide service navigator, **"Up Hub", and it is DEAD**
**Not a row. A fact about York that changes how we describe the region's navigation landscape, plus
a warning about a source we might otherwise trust.**

- `uphub.ca` and `www.uphub.ca` **do not resolve** — `curl` returns *"Could not resolve host"*,
  WebFetch returns `ENOTFOUND`, and `dig` returns **no A record for either name**. The domain is
  gone, not merely down.
- **Wayback CDX** (`web.archive.org/cdx/search/cdx?url=uphub.ca&matchType=domain`) dates it: content
  captures run to **2021-10-27** (`findhelp.uphub.ca` service records), a form capture **2022-01-19**,
  and by **2022-08-04** only the hosting control-panel subdomains still responded (`mail.` 200,
  `webmail.` 401, `webdisk.` 502).
- **Ownership is established from the archived site's own asset paths:**
  `https://www.uphub.ca/en/images/structure/**yssn-logo.jpg**` and `.../**otf-logo.jpg**` →
  **Your Support Services Network, funded by the Ontario Trillium Foundation.** YSSN is a body we
  already carry; this was its product.
- **⚠ A currently-funded York agency still recommends it.** Addiction Services Central Ontario's
  Community Support Directory (`helpwithaddictions.ca/i-need-help-with/get-help/community-support-directory/`,
  LOADED-OK, site **©2026**) lists Up Hub as *"York Region's resource navigator"* connecting to
  *"400+ local services in mental health, addictions, and developmental disabilities"*.
- **What to change:** (i) do NOT create an Up Hub row; (ii) if any answer or note implies York has a
  region-wide service navigator, it does not — that gap is part of why York families are lost;
  (iii) when weighing ASCO's other published facts, know its referral directory carries a link that
  has been dead for roughly four years.

## C2. `04_sub_a_earlyintervention.md` Block 8b — the francophone EarlyON operator is misnamed
Finder 04 lists York's EarlyON operators as *"Early Intervention Services / EISS, York Child
Development & Family Services Inc. (YCD), Family Day Care Inc., **Centre Franco-Ontarien**, YMCA GTA."*

**There is no body called "Centre Franco-Ontarien" operating EarlyON in York.** The operator is
**Centre francophone du Grand Toronto (CFGT)**, and it runs the two **"ON y va"** sites:
- **On y va Markham** — École catholique Sainte-Marguerite-Bourgeoys, 111 John Button Blvd, Markham
  L3R 9C1, *"Lundi et mardi de 8h30 à 16h30"*.
- **On y va Kleinburg** — École élémentaire La Fontaine, 10110 Islington Ave, Woodbridge L4H 3N5,
  *"Mercredi et jeudi de 8h30 à 16h30"*.
- Contact `centreONYva@centrefranco.org`.

Sources: `york.ca/support/childrens-services/earlyon-child-and-family-centres` (LOADED-OK) ·
`centresonyva.com` (403 to WebFetch, LOADED-OK via `r.jina.ai`) — lists six CFGT centres of which
**three are York: Markham, Kleinburg and an "ON y va mobile"** ·
`torontoservicedirectory.ca/record/219629/` (*"Centre francophone du Grand Toronto – EarlyON Kleinburg"*).

**⚠ And a trap for anyone re-checking this:** `centrefranco.org/services` (LOADED-OK) states CFGT's
catchment as ***"région du Grand Toronto (RGT)"*** and lists its service points as *downtown
Toronto, Mississauga, North York, Scarborough* — **it never names York Region, Markham, Vaughan or
Kleinburg.** A fetch-only check of CFGT's own site would conclude it does not serve York. It does.

## C3. `00_orchestrator_browser.md` §B8 — New Leaf's "Fee For Service" terms are **NOT PUBLISHED**, and that is now settled
The orchestrator flagged the fee-for-service line as *"the one to work up"*. It is closed as a
**not-published**, not left open:
- `newleaf.ca/sitemap.xml` → `wp-sitemap-posts-page-1.xml` enumerates **all 14 pages on the site**
  (privacy · home · about · contact · news-events · get-involved · support-new-leaf · accountability
  + broader-public-sector-accountability + annual-reports · staff-profiles · 404 · AODA ·
  submit-post). **No fee-for-service page exists.**
- The fee-for-service content that does render reads, verbatim: **"Under Construction — Please
  contact us if you are interested in fee-for-service community participation support
  opportunities."**
- **Action:** ship New Leaf per §B8 with the fee-for-service line described as *offered, terms not
  published, contact the agency* — do **not** leave it as an unexamined gap, and do **not** guess a
  rate. Ledger line added (`notes/phone_ledger.md`, area: york).

## C4. `02_211index.md` — "York-Simcoe Brain Injury Services" is a **sub-service of Mackenzie Health's Centre for Behaviour Health Sciences**, not a free-standing agency
Finder 02's unverified list carries it as *"the only ABI body found in York"*. Mackenzie Health's own
CBHS page (`mackenziehealth.ca/programs-services/mental-health/centre-for-behaviour-health-sciences`,
LOADED-OK) lists **"York-Simcoe Brain Injury Services"** as one of its eight named sub-services,
alongside Autism Services, the ABI Adult Day Program, Behavioural Services, BSO, the FASD Assessment
and Diagnostic Collaborative, PATHS and the Adult Day Program.
**Action at row build: ONE organisation row (Mackenzie Health — CBHS) with ABI as a stream inside
it. Do not create a second row.**

## C5. `02_211index.md` — "Schwartz Reisman Centre (Vaughan)" and Reena overlap
Finder 02 lists **Schwartz Reisman Centre (Vaughan)** in its unverified list. Reena's Family Handbook
names **"Older Adult Program (Schwartz Reisman Centre)"** as a Reena program running *at* that venue.
**Check before creating two rows** — the Centre may be a venue rather than a disability service
provider in its own right. (Not settled here; flagged.)

## C6. A trap to record for the runbook — **"York" inside Toronto**
A search for Native Child and Family Services of Toronto's York catchment surfaced two NCFST sites
at **20 Bansley Ave (M6E)** and **1290 Weston Road** described as *"York, ON"*. **Both are in the
former City of York, Toronto — not York Region.** The brief's warning about the York namesake
collision applies to *addresses inside Toronto*, not only to York UK and York University, and the
postal code is the tell (`M…` = Toronto; York Region is `L…`).
**Rule worth adding: for York Region, a Canadian postal code beginning `M` disqualifies the address.**
NCFST is nonetheless an outside-serving body for York — it appears in the York healthline node
(30 College St, Toronto, 416-969-8510) — but it has **no York Region site**.

## C7. Not a correction — a cross-area flag for W1/W2
**`respiteservices.com`'s successor question and the francophone-designation question both have the
same shape as C1: an instrument or a service that ended, with its evidence still live.** Two more
instances found here (Up Hub; AFRY's ON y va Markham closing 2020-12-18 and being taken over by
CFGT). Worth carrying into the runbook: **in a retro sweep, "who runs this NOW" is a different
question from "does this exist", and the second answers yes far more often than the first.**
