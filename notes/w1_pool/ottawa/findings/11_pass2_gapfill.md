# Ottawa — pass 2, gap-fill (modality `11_pass2_gapfill`)

**Model: Opus. Started 2026-08-21.** Register `ottawa_pool.csv` (396 rows, O001–O396) read
first; anything already in it is NOT reported as new.

_(in progress — this file is written early and re-saved as the sweep runs)_

## NEW candidates

### Nepean, Rideau and Osgoode Community Resource Centre (NROCRC)
- **What it is:** A City-funded community resource centre for Ottawa's south-west and rural south, whose adult team does free ODSP/OW/housing/legal systems navigation with no referral.
- **Who runs it:** Nepean, Rideau and Osgoode Community Resource Centre — charity, City-funded (Community Funding Framework Sustainability Fund)
- **Which municipality:** City of Ottawa (single-tier)
- **Catchment:** in its own words — "**Residents of Wards 3, 5, 8, 9, 20, and 21 are welcome**" (Adult page); the Seniors page says "residents of **Nepean, Rideau, and Osgoode**"
- **Disability hook:** "Our team can help you access **Ontario Works, ODSP**, housing supports, employment programs, healthcare, and legal aid connections — at no cost, no referral needed." Seniors page adds "Home care and personal support … Income benefits … **Respite support for caregivers** … Community transportation".
- **Ages:** Adult page not age-gated ("Programs & Support for Adults"). Seniors stream is "Seniors 55+" — **55, not 65**, so 55–65 is IN the 0–65 band.
- **Cost / value:** "All services are free and confidential." $864,817 in 2022 Sustainability Funding.
- **How to apply:** Call 613-596-5626 or email; drop-in/appointment; no referral.
- **URLs:** `https://nrocrc.org/` (403 + Cloudflare "Just a moment…" to curl with a browser UA — **LOADED-OK in a real browser**); `/adult/` LOADED-OK; `/seniors-services/` LOADED-OK; `/wrap-around-support/` LOADED-OK; `wp-json/wp/v2/pages?per_page=100` **26 pages enumerated** — but only same-origin from inside the browser, the shell 403s (the WAF filters on client fingerprint, not path)
- **Contact:** 613-596-5626 (City's own CRC partner table AND the org's own Adult page — two independent sources)
- **Currency evidence:** `wp-json` `modified` dates — About Us and Leadership **2026-08-14**, most pages **2026-07-31**; plus the City's live partner table.
- **Confidence:** high that the body exists, is City-funded and is missing; **medium** that it merits a program row rather than a resource row — the ODSP mention is a navigation service, not an eligibility gate.
- **Modality + provenance:** the CFF recipient PDF (row 54, "Nepean Community Support Services", $864,817) → the City's own "Community resource centres and social services" partner table → own site.
- **Already carried?** `grep -i nepean data/local_resources.csv data/programs.csv` → **0 hits**. Register: 0 hits as an organisation (the five "Nepean" strings are Nepean Sailing Club, a City-LTC-home address, an ADP vendor city value, and WOCRC's Snow Go zoning).

### Lowertown Community Resource Centre / Centre de ressources communautaires de la Basse-Ville (CRCBV)
- **What it is:** A francophone-led community resource centre in Lowertown with a social-support team that does needs assessment, crisis intervention and accompaniment into social services.
- **Who runs it:** CRCBV — charity, City-funded (4th-largest CFF Sustainability recipient at **$1,214,248**)
- **Which municipality:** City of Ottawa
- **Catchment:** its own words — "les résident.es de la **Basse-Ville**"
- **Disability hook:** **NONE FOUND, and this is the finding.** The services page's own eligibility prose reads "…défis liés au logement, aux finances, à l'insécurité alimentaire, à la **santé physique et mentale**, à l'usage des substances" and "Orientation vers des programmes, des services et des professionnels **adaptés**" — a generic navigation door, not a disability gate.
- **Ages:** not stated
- **Cost / value:** free; three intake routes (email, appointment, walk-in)
- **How to apply:** `soutiensocial@crcbv.ca` or 613-789-3930
- **URLs:** `https://crcbv.ca/` LOADED-OK (200, 115,627 b, plain curl — no block); `crcbv.ca/wp-json/wp/v2/pages?per_page=100` LOADED-OK, **all 56 pages enumerated**; `/services/soutien-et-services-aux-residents/` LOADED-OK (200, 110,911 b, quoted above); `/services/` **302** (redirect, not a 404)
- **Contact:** 613-789-3930 (City partner table); `soutiensocial@crcbv.ca` (own page)
- **Currency evidence:** `wp-json` `modified` — home and Organisation **2026-08-18**, services page **2026-02-18**
- **Confidence:** high — the org, the funding and the absence of a disability hook are all first-party
- **Disposition I'd propose:** **routing knowledge, not a row** — but recorded because a verifier would otherwise spend the same hour I did. The 56-page enumeration is the verified absence.
- **Already carried?** `grep -i 'Basse-Ville\|Lowertown'` → **0 hits** in the register, **0** in `data/`.

