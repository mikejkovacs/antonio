# 08_axes — SUB-AGENT B — Waterloo Region (Cambridge, Kitchener, Waterloo, North Dumfries, Wellesley, Wilmot, Woolwich)

Axes: (1) SEAC minutes/agendas + French boards' CCÉS · (2) Volunteer transport · (3) Adapted sport & rec (club/charity layer) · (4) Hospice-palliative under 65 · (5) Service dogs · (6) Institutions as provider surfaces

STATUS: ⚠ **INCOMPLETE — TERMINATED BY A HOST USAGE LIMIT.** Of the six axes this sub-agent was
assigned it reached **only axis 3 (adapted sport)**. SEAC rosters, volunteer transport,
hospice-palliative under 65, service dogs and institutions-as-provider-surfaces were **never
started here** — they were reassigned to **sub-agent C** in the resumed run and are in
`08_axes_subC.md`. See the eighteen-axis table in `08_axes.md` for the per-axis disposition.
(Skeleton written first per the unconditional write-early rule, which is why this file survives.)

---
# AXIS 3 — ADAPTED SPORT & RECREATION (club / charity layer)

### Special Olympics Kitchener-Waterloo
- **What it is:** A volunteer-run local Special Olympics community offering year-round sport training and competition for people with an intellectual disability — 15 named sports.
- **Who runs it:** Special Olympics Ontario (charity, reg. #11906 8435 RR0001), delivered by the local KW Volunteer Community Council.
- **Which municipality/municipalities:** Kitchener and Waterloo (registration/celebration event held at Doon Pioneer Park Community Centre, 150 Pioneer Drive, Kitchener).
- **Catchment:** In the source's words — the site's own title is "SO Kitchener-Waterloo"; the about page reads "Leading, guiding and developing Special Olympics Kitchener-Waterloo community sport and competition support." (No township clause; Wilmot is served by the separate New Hamburg community, below.)
- **Disability hook (quoted):** "Special Olympics Ontario is part of a worldwide charitable organization providing sport opportunities for individuals with intellectual disabilities." and "Help make a difference in the lives of individuals with intellectual disabilities by making a donation to Special Olympics Kitchener-Waterloo."
- **Ages:** not stated on the KW site. (Provincially SOO runs Active Start from age 2; the KW sport list is the adult/competitive set — Alpine Skiing, Basketball, Bocce, Bowling, Curling, Floor Hockey, Golf, Nordic Skiing, Pickleball, Powerlifting, Snowshoeing, Softball, Swimming, Track & Field.)
- **Cost / value:** not published on the site.
- **How to apply:** "Get Involved → Athletes" page; volunteer route is `kwvolcc@specialolympicsontario.ca`. Fall/winter sport registration event **Sunday, September 13, 2026, 4:30–6:30 p.m., Doon Pioneer Park Community Centre**.
- **URLs:** parent `https://kw.specialolympicsontario.ca/` **LOADED-OK** (200, 42,170 bytes, body read); child `https://kw.specialolympicsontario.ca/contact-us` **LOADED-OK** (200, 38,722 bytes); `/about-us` **LOADED-OK**; `/sports` **LOADED-OK**. ⚠ `waterloo.specialolympicsontario.ca` and `kitchener.specialolympicsontario.ca` do NOT resolve — `kw.` is the live host.
- **Contact:** Community Coordinator/Chair `kw.coordinator@specialolympicsontario.ca`; Volunteer Coordinator Tannis Gayler `kwvolcc@specialolympicsontario.ca`; Registrar Ellen Libertini `kw.registrar@specialolympicsontario.ca`; Communications Lauren Wolfe `kw.communications@specialolympicsontario.ca`; provincial program consultant Pratima Bhatt `pratimab@specialolympicsontario.com` — all from `/contact-us`.
- **Currency evidence:** HIGH — the home page carries a dated future event ("Save the date … Sunday, September 13, 2026") and a 2026 news item ("KW Athletes Are Headed to Nationals … Medicine Hat, Alberta … Special Olympics Canada Summer Games", linking `socmedhat2026.ca`).
- **Confidence:** **high** — first-party site, named humans, dated 2026 event.
- **Modality + provenance:** axis 3. Found by SUBDOMAIN PROBING of `*.specialolympicsontario.ca` (zero WebSearch), after the provincial `www1.specialolympicsontario.com/communities/` page turned out to be a fitness-club donation form, not a community list.
- **Already carried?** `grep -i 'special olympic' data/local_resources.csv` → 4 rows: `loc_special_olympics_hamilton`, `loc_special_olympics_on` (provincial), `loc_special_olympics_halton`, `loc_special_olympics_york`. **No Waterloo row. NEW.**

### Special Olympics Cambridge
- **What it is:** The Cambridge local Special Olympics community — a separate community council from KW, with its own sport list including a CHILDREN'S stream KW does not publish.
- **Who runs it:** Special Olympics Ontario (charity #11906 8435 RR0001) via the Cambridge Volunteer Community Council.
- **Which municipality/municipalities:** Cambridge. (North Dumfries is not named.)
- **Catchment:** in the source's words — "Dedicated to enriching the lives of individuals in **Cambridge** with intellectual disabilities through the power of sport"; about page "Leading, guiding and developing Special Olympics Cambridge community sport and competition support."
- **Disability hook (quoted):** "providing sport opportunities for individuals with intellectual disabilities"; donation line "individuals with intellectual disabilities … Special Olympics Cambridge."
- **Ages:** ⭐ published per-programme and this is the value: **"Active Start (2-4 years of age)"** and **"FUNdamentals (7-12 years of age)"** are named programmes on `/programs`. Full list — Fall/Winter: 10-Pin Bowling, Active Start (2-4), Alpine Skiing, Basketball, Figure Skating, Floor Hockey, FUNdamentals (7-12), Multi-Sport, Powerlifting, Rhythmic Gymnastics, Snowshoeing, Swimming, Track & Field. Spring/Summer: Bocce, Multi-Sport, Soccer, Softball, Track & Field. (5-Pin Bowling and Golf appear in the nav but not on the seasonal lists.)
- **Cost / value:** not published.
- **How to apply:** `/get-involved` → Athletes.
- **URLs:** parent `https://cambridge.specialolympicsontario.ca/` **LOADED-OK** (200, 40,668 bytes); `/programs` **LOADED-OK** (200, 37,957 bytes, seasonal lists read); `/contact-us` **LOADED-OK**; `/about-us` **LOADED-OK**. `/sports` **404** (the KW site uses `/sports`, Cambridge and New Hamburg use `/programs` — different templates).
- **Contact:** ⚠ **THE CONTACT PAGE IS AN UNFILLED TEMPLATE.** It reads "Community Coordinator/Chair — **Jane Smith** — community.coordinator@specialolympicsontario.ca", then "Volunteer Coordinator / **Name** - Email" repeated for seven more roles. The generic address `community.coordinator@specialolympicsontario.ca` is the only usable route and it is not Cambridge-specific. A verifier should get the real contact from the provincial office.
- **Currency evidence:** ⚠ **WEAK.** The home page's four feature tiles are the COVID-era set ("practicing social distancing", "Stay Active … from home"), and the contact page is unfilled. The programme list is plausible and structured but carries no date. **Recommend the verifier confirm Cambridge is an ACTIVE community before shipping ages/sport detail.**
- **Confidence:** **medium** — existence and disability hook are high; currency and contact are weak, and the unfilled template is exactly the "page that exists is not evidence a program runs" trap.
- **Modality + provenance:** axis 3, subdomain probe.
- **Already carried?** No Waterloo Special Olympics row (grep above). **NEW.**

### Special Olympics New Hamburg ⭐ (Wilmot — a township community with its own council)
- **What it is:** A Special Olympics community based in New Hamburg, Township of Wilmot — i.e. sport for people with an intellectual disability in a rural township, not only in the cities.
- **Who runs it:** Special Olympics Ontario via the New Hamburg Volunteer Community Council.
- **Which municipality/municipalities:** **New Hamburg (Township of Wilmot)**.
- **Catchment:** "Dedicated to enriching the lives of individuals in **New Hamburg** with intellectual disabilities through the power of sport"; "Leading, guiding and developing Special Olympics New Hamburg community sport and competition support."
- **Disability hook (quoted):** as above — "individuals with intellectual disabilities".
- **Ages:** same published age-banded programmes as Cambridge — **Active Start (2-4 years of age)**, **FUNdamentals (7-12 years of age)**, plus the full seasonal sport set.
- **Cost / value:** not published.
- **How to apply:** `/get-involved` → Athletes.
- **URLs:** parent `https://newhamburg.specialolympicsontario.ca/` **LOADED-OK** (200, 40,608 bytes); `/programs` **LOADED-OK** (200, 37,916 bytes); `/contact-us` **LOADED-OK**; `/about-us` **LOADED-OK**. `/sports` **404**.
- **Contact:** ⚠ **same unfilled template as Cambridge** — "Jane Smith / community.coordinator@specialolympicsontario.ca" and seven "Name - Email" rows.
- **Currency evidence:** ⚠ **WEAK** — same COVID-era tiles, no dated artifact. Existence of the dedicated subdomain with New Hamburg-specific text and a New Hamburg-specific land acknowledgement ("Treaty 3, 1792") is evidence the community was constituted; it is not evidence it currently runs.
- **Confidence:** **medium** (existence high, currency weak). Flagged for verifier phone check.
- **Modality + provenance:** axis 3, subdomain probe. **Probes that did NOT resolve: `elmira.`, `wilmot.`, `northdumfries.`, `ayr.`, `wellesley.`, `woolwich.`, `waterloo.`, `kitchener.`, `waterlooregion.` — so the Waterloo-Region Special Olympics footprint is exactly THREE communities: KW, Cambridge, New Hamburg.**
- **Already carried?** **NEW.**
