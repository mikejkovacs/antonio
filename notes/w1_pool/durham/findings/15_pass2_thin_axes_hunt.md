# Durham W1 pass 2 — thin-axes drill: HUNT RECORD

**Agent:** `15_pass2_thin_axes`, model `claude-opus-5`. Started 2026-08-21.
**Status:** IN PROGRESS — written before research per the write-early rule.
**Output file:** `notes/w1_pool/durham/findings/15_pass2_thin_axes.md`

## Ran out of search?
TBD — will be stated explicitly at the end.

---

## ⭐⭐⭐ THE HEADLINE FINDING, FOUND IN THE FIRST TEN MINUTES: five of my nine "thin" axes are not thin. They are INVISIBLE.

`notes/w1_pool/durham/findings/08_axes_sub_stigma2.md` is **46,665 bytes** of finished, evidenced
candidate work covering **exactly five of my nine axes** — sexuality, justice, DTC/RDSP,
food-security and service-dogs. It contributed **ZERO rows** to `durham_pool_v2.csv`.

```
$ grep -c 'stigma2' notes/w1_pool/durham/durham_pool_v2.csv
0
```

**Mechanism, confirmed from the parser source.** `scripts/w1_extract_pool_candidates.py`,
`parse_blocks()`:

```python
parts = re.split(r'^#{3,4}\s+', text, flags=re.M)[1:]
```

It matches `###` and `####`. **`08_axes_sub_stigma2.md` writes every one of its candidate blocks at
`##`.** Its field lines are perfectly formatted; its headings are one hash too shallow. The file is
well-formed to a human reader and structurally invisible to the register.

So the pass-2 brief's own diagnosis — "pass 1 searched for it the way an index describes it and
walked past it" — is not what happened in Durham on these five axes. **Pass 1 found the things.
The register never saw them.** This is the same defect class as the append that dropped 42 of 55
blocks, arriving by a different route (heading depth rather than a lost append).

**What that means for my pass, and I am changing my plan because of it:** the highest-value work
available to me is not re-searching those five axes from zero. It is to **re-verify the recovered
blocks first-party and re-emit them at `###`** so they enter the register, then spend the remaining
budget on the axes that genuinely were never worked. Copying without re-verifying would make me a
transcription step; every block I re-emit below carries URLs I loaded myself, this session, and I
mark any claim I could not re-confirm.

### Second, smaller instance of the same class, same area
`08_axes_sub_franco.md` is a **six-axis** task (francophone · EarlyON specialized developmental
streams · condition associations · **home-delivered meals** · volunteer transport · adapted sport).
The file is 190 lines and **stops dead at the end of axis 1**; its hunt record's last line is
`- (initialising)`. That agent was killed mid-run. **Axes 2–6 of that task were never worked at
all** — which is precisely why `earlyon-dev` and `meals`, two of my targets, read as zero. Those
two ARE genuine blind spots. The five stigma2 axes are not.

---

## Log (append-only)

### AXIS 1 — earlyon-dev. **BLIND SPOT, now closed. 3 candidates.**
- `durham.ca/en/living-here/earlyon-child-and-family-centres.aspx` **LOADED-OK (200, 25,592 b)**.
  ⚠ **Instrument correction for the shared brief:** other Durham finders recorded the `/en/….aspx`
  pattern as the DEAD old-site pattern. On this page the reverse is true — the `.aspx` URL serves
  the full live page and the *new*-pattern `durham.ca/living-here/earlyon-child-and-family-centres/`
  returns the 404 body. **Durham runs both patterns and neither is reliably the live one; probe
  both.**
- `durham.ca/media/2gvfod4j/program-descriptions-2023.pdf` **LOADED-OK (200, 181,851 b, 3 pp)** —
  the Region's full EarlyON programme catalogue. This is the Drupal/CMS **document layer** the
  shared brief keeps flagging: the two disability-specific streams (**Special Connections**,
  **Connections café**) exist ONLY in this PDF, nowhere in any HTML page on `durham.ca`. A sitemap
  sweep, a site search and every index would all miss them. ⚠ Its `/ModDate` is **2023-06-02** —
  strong for programme wording, useless for currency, so I went and got currency separately.
- ⭐ **NEW INSTRUMENT, province-wide, zero WebSearch cost: KEyON is an Angular SPA with an open REST
  API.** `keyon.ca/calendar` is a 9 KB JS shell; `main.27b5e342c415641e.js` names the endpoints.
  Anonymous and unauthenticated:
  · `GET /api/regions/getregiondropdown` → **28 Ontario regions** (`regionId 79 = Durham Region`)
  · `GET /api/site/getsitesformap` → **325 EarlyON sites province-wide** with id, region, lat/long,
    postal code, phone and bilingual name/address — **12 of them in Durham**
  · `GET /api/program/calendar-programs?selectedSite=<id>&username=&start=<d>&end=<d>` → every dated
    event with its **full description HTML**, capacity, participants, cancelled flag.
  A bare `/api/program/calendar-programs` 500s (params required) — **a 500 here means "real endpoint,
  wrong call", not "no endpoint"**. Pulled all 12 Durham sites twice (803 events for Aug–Oct 2026;
  1,007 for Sep 2025–Jun 2027 — note the wider window returned barely more, so **the endpoint
  appears to cap; do not read either number as an enumeration**).
  **This resolves EarlyON currency for every Ontario area the project will ever onboard.**
- The 12 Durham EarlyON sites, from the API: North Oshawa (1205 Simcoe St N) · Central Oshawa
  (425 Wilson Rd N) · South Oshawa (155 Gibb St) · Pickering (1911 Dixie Rd) · Whitby (250 Michael
  Blvd) · Ajax (75 Centennial Rd) · Scugog (494 Queen St, Port Perry) · Courtice (600 Townline Rd S)
  · Bowmanville (600 Townline Rd S) · Newcastle (20 King Ave W) · Brock (91 Elliot St, Cannington) ·
  Uxbridge (64 Victoria Dr). **Two operators only:** YMCA Family Support and Enrichment Programs
  (Pickering/Ajax/Whitby/Oshawa/Port Perry/Clarington) and Durham Farm and Rural Family Resource
  (Uxbridge, Brock-Beaverton, Cannington, Sunderland).
- **Special Connections** confirmed live in **four** municipalities (Ajax, Oshawa, Whitby, Scugog)
  with events dated **2026-08-06 / 08-20 / 08-27**. **Connections café** is published in the
  catalogue but I found **no scheduled instance** — recorded as unscheduled, not as absent.
- `grandviewkids.ca` WP REST (`wp-json/wp/v2/pages?search=speech`, `wp-json/wp/v2/search?search=
  preschool+speech`) **LOADED-OK** — zero search cost. **Resolved a question pass 1 left open:**
  `02_211index_smartstart_subagent.md` scanned 183 index records over three tokens for the
  MCCSS-named *"Durham Preschool Speech and Language program"* and concluded **"NOT IN THE INDEX"**.
  It is not an agency at all — it is a **named programme inside Grandview Kids**, which is the
  **lead agency for preschool speech and language in Durham Region** in its own words. An
  agency-name search could never have found it.

### AXIS 2 — meals. **BLIND SPOT, now closed. 1 candidate + a bounded absence.**
- `communitycaredurham.on.ca` **403s to `curl` (Cloudflare)** → read via `r.jina.ai` (22,534 b).
  ⚠ **But `/wp-content/uploads/…pdf` serves cleanly to plain `curl`** — the WAF filters the HTML
  routes, not the uploads directory. Worth carrying: the dated fact sheet that answered the axis
  was reachable when the page was not.
- **The answer to the axis question is in the PDF and not on the web page.** The web page never
  states a population; the fact sheet's population line reads **"Meals on Wheels — Seniors and
  Adults (16 +)"**, and it carries **"Brock Township delivers hot meals on Wednesdays only."**
  Neither fact is anywhere in the HTML.
- ⚠ **NAMESAKE TRAP, hit live, exactly as the shared brief warns.** A search for Durham meals
  returns **`mowdurham.org` — "Meals on Wheels of Durham"** at the top. **That is Durham, North
  Carolina.** The brief lists Durham among the poisoned names; this is the concrete instance.
- **Bounded absence — a SECOND non-commercial home-delivered-meals provider.** Grain: the Central
  East Healthline's *Meal Delivery Services* leaf for both Durham slugs (read via
  `caregiverexchange.ca/Services/List/10107/…`, LOADED-OK, which is the healthline's own data on a
  different skin). **Durham North East:** CCD Clarington · CCD Scugog · CCD Uxbridge · Heart To Home
  Meals. **Durham West:** CCD Ajax and Pickering · CCD Oshawa · CCD Whitby Hub · Shirley's Baked
  Goods. **Every non-commercial record is Community Care Durham.** Heart To Home and Shirley's are
  private businesses — out of scope by the brief. So: **one charitable home-delivered-meals provider
  serves all eight municipalities, and it is not seniors-only.** ⚠ Absence weakened in the usual
  way: a closed-door meal service inside a disability agency would carry its hook in eligibility
  prose only. `08_axes_sub_stigma2.md` already found exactly that shape on the food axis (DMHS runs
  a meal program; ACDR and CMHA run client-only food banks).
