# London — PASS 2 hunt record (seven thin axes)

Finder: pass-2 drilling agent, 2026-08-21.

## ⚠⚠ ROOT-CAUSE FINDING, recorded first because it re-frames the whole pass

My task brief said seven axes produced zero or one candidate row. I checked the register against
the corpus before searching anything, and **the two disagree for a mechanical reason, not a
research reason.**

- `notes/w1_pool/london/london_pool_v2.csv` holds 107 rows. **Exactly 8 (L100–L107) come from
  `08_axes.md` / `08_axes_sub_b.md`**, and all 8 are Indigenous-axis or county-navigator rows.
- `08_axes.md` in fact contains full, six-test-quality candidate blocks for **La ribambelle**
  (francophone), **SWOMFRC** + **National Child and Youth Disability Reimbursement Program**
  (military), **Autism Dog Services** (service dogs), **Social Sexual Awareness Classes /
  Community Living London** (sexuality) and **Community Living London Fee For Service**.
- **None of them reached the register.** Cause, read off `scripts/w1_extract_pool_candidates.py`:
  every one of those headings is `### ⭐ CANDIDATE — <name>`. `clean_name()` first strips the
  `⭐`, then does `re.split(r'\s+[—–]\s+', head)[0]` — which returns **`CANDIDATE`**. The name is
  discarded and the descriptive half kept out. `already_present("CANDIDATE", rows)` then matches
  the token `candidate` against any register row whose rationale text contains the word, and the
  block is suppressed as already carried.
- **This is exactly the failure mode `00_pass2_brief.md` says caused this pass** ("an append that
  dropped 42 of 55 blocks"), recurring in a second file with a second surface. The pass-1 finder
  followed the *brief's prose* ("put the organisation's name first") and still lost the work,
  because it prefixed a status word before the name.

**Consequence for how to read my output:** five of my blocks are RE-VERIFIED RECOVERIES of pass-1
finds, marked as such in `Modality + provenance`. I re-loaded every URL rather than copying, and
I say where the live page now differs. The rest are new.

**Recommended fix, out of scope for me to make:** `clean_name()` should drop a leading
`CANDIDATE` / `NEW` / `LEAD` / `VERIFIED ABSENCE` status token after splitting, and the extractor
should print a per-file count of headings it parsed vs rows it emitted, so a 40-block file
emitting 8 rows is visible at the moment it happens rather than a wave later.

---

## Method for this pass

Order worked: francophone → hospice → DTC/RDSP → food-security → service-dogs → military → sexuality.
Every axis asked twice: **City of London**, and **a Middlesex township**.
Direct URL probing + sitemap/`wp-json`/e-Laws-REST enumeration first; WebSearch only for
disambiguation, always with "Ontario" appended.

---
## AXIS 1 — FRANCOPHONE — done. 3 candidates, 1 declined-with-reason, 1 blocked.

**Provider set I enumerated (own-site leg, not index):** Carrefour communautaire francophone de
London (`ccflondon.ca`, 488-`<loc>` sitemap — ⚠ ~430 are Squarespace event drafts, real page set
≈55) → Accès Franco-Santé London (`francosante.ca`, 60-`<loc>` sitemap, **all 47 non-event pages
fetched and grepped** for `handicap|déficien|incapacit|invalidit|autis|accessibilit`) →
Thames Valley Children's Centre (`tvcc.on.ca`, 272-URL sitemap + its own `/search/node?keys=`) →
Réseau-Femmes du Sud-Ouest (`rfsoo.ca`, 41 pages via `wp-json`) → Centre Communautaire Francophone
Windsor Essex Kent (`ccfwek.org`, London page).

**What the drill added over pass 1:** pass 1 read the *regulation* (O. Reg. 272/25 item 14 —
designated area = City of London only; O. Reg. 398/93 — four designated agencies) and found ONE
in-scope body, La ribambelle. **It never read a francophone service's own site for a disability
hook.** Doing so produced AFSL, CCFL and the TVCC francophone autism consultant.

**The city/county answer, and it inverts the law.** The FLSA right stops at London's boundary.
But AFSL publishes *"Nous desservons London **et les comtés environnants**"*, and TVCC's catchment
is *"London, Middlesex, Elgin, Oxford, Huron, Perth, Grey and Bruce"*. **Every francophone SERVICE
I verified reaches the eight; only the RIGHT stops at the city line.** An answer that leads with
the designation would tell a Strathroy family the wrong thing.

**The axis's named trap fired and I caught it.** `ccfwek.org/en/services/…/london/` — a
francophone organisation's page titled "London", in French, on a francophone community centre's
site — is a **relocation marketing page** ("VIVRE À LONDON… London est le centre commercial du
Sud-Ouest"). No service, no hook. **That is the French-referral-notice-vs-French-service trap
exactly**, and a keyword sweep would have counted it.

**Declined with reason:** *Le Carrefour des Femmes du Sud-Ouest* — pass 1's call (real,
FLSA-designated, **no disability hook published**) stands; I did not re-open it.
*Réseau-Femmes du Sud-Ouest de l'Ontario* (O. Reg. 398/93 item 178.1, London office, contacts
published on francosante.ca) — **I enumerated all 41 of its pages via `wp-json` and NOT ONE is
disability-titled**; same disposition as its sister agency: routing knowledge, not a row.

⚠ **A SIXTH VARIANT OF THE BLOCKED-200, measured on `reseau-femmes-soo.com` / `rfsoo.ca`:**
`curl --compressed` returns **`curl: (56) Unrecognized content encoding type` with
`%{http_code}=200` and `%{size_download}=0`** — the host forces an encoding libcurl does not
carry (brotli/zstd) and **ignores an explicit `Accept-Encoding: gzip`**. Dropping `--compressed`
gives a 200 with 28,498 bytes of **binary garbage**. Both read exactly like a dead or empty page.
**Two things get round it: `sitemap.xml` and `wp-json` come back as plain text from the same
host** (so the forced encoding is on HTML only). ⚠ `r.jina.ai` does NOT help — the origin sits
behind **Sucuri**, which returns *"Block reason: Your IP address is listed in our blacklist"* to
datacentre egress. ⚠ Also note `reseau-femmes-soo.com` **redirects to a different real domain,
`rfsoo.ca`** — visible only in the Sucuri block page's own "URL:" field.
⚠ `https://rfsoo.ca/wp-json/wp/v2/pages?…&_fields=link,content` **404s with 82,276 bytes** while
the same call with `_fields=id,link,title,modified` returns clean JSON — **the WAF filters on the
`content` field name.** Enumerate titles, then fetch bodies individually if needed.

## AXIS 2 — HOSPICE — done. 3 candidates (1 low), 0 absences. **The only genuinely unswept axis.**

**Confirmed unswept before I started:** `grep -c hospice` across all 28 pass-1 London finding
files returns 3 total mentions, all incidental, and **no heading on any file**. Meanwhile
`data/local_resources.csv` already carries eight hospice rows (York/Simcoe) plus The Darling Home
for Kids — **so this is a modelled row type with a London-shaped hole.**

**Provider set (own-site leg):** St. Joseph's Hospice of London (`sjhospicelondon.com` — **83-URL
sitemap, ALL 83 fetched and whole-site grepped** for `middlesex|strathroy|glencoe|parkhill|lucan|
dorchester|age of|children|paediatric`) · Regional HIV/AIDS Connection / John Gordon Home
(`hivaidsconnection.ca`, 139 non-event URLs) · Jessica's House, Exeter (not completed).
**Index leg (brief-approved, NOT 211):** `southwesthealthline.ca` taxonomy leaf
`listServicesDetailed.aspx?id=11236&region=London` — "Hospice Palliative Care Residences — London
and Middlesex", footer **© 2026**, *"Provided as a health and community service by Ontario Health
atHome"*. **It returned exactly three, and it is the leaf that separates "located in London and
Middlesex" from "located outside… but provide service to London and Middlesex"** — the second
heading is the county-side answer and is precisely what a city-centred sweep loses.

**The scope test, applied:** St. Joseph's `/history` says *"adults **and children** with
life-threatening illnesses"* → in scope, not a seniors' programme. John Gordon Home's eligibility
list says *"be **16 years of age or older**"* → in scope. **Neither is 65+-gated.**

**The city/county split on this axis, and it is inside one organisation.** St. Joseph's Hospice
residence: catchment *"London and Middlesex"* (own `/history`, corroborated by Ontario Health
atHome South West's hospice referral form routing "London Middlesex: 519-472-3257"). St. Joseph's
Hospice **Community & Supportive Care**: *"If you're **18 or older and live in London**."*
**Same charity, same phone tree, two different geographies** — the residence takes the county, the
home-visiting/respite/bereavement arm publishes a London-residency gate. A row that carries one
catchment for "St. Joseph's Hospice" would be wrong about half of it.

⚠ **Two traps recorded.** (1) `https://jessicashouse.ca/` is a **114-byte parked lander**
(`window.onload=…location.href="/lander"`), the second parked-domain instance in this area after
`swomfrc.ca`; `jessicashouse.org` is a **different, likely US, organisation** — the namesake trap
at domain level. (2) **`hivaidsconnection.ca` carries INJECTED SEO SPAM inside its own service
pages** — an online-casino sentence in the John Gordon Home mission paragraph and a fabricated
essay-mill paragraph inside the Transitional Care section. It is a live charity site with
content injection. **Never quote those pages verbatim without reading what you are quoting**, and
do not treat "the page is live" as currency evidence there. Its LHIN funding credit (LHINs
dissolved 2021) is a second staleness signal.

⚠ **Search-trap measured, and it is this wave's named worst case.** `children's hospice paediatric
palliative care London Ontario Middlesex "life-limiting"` — with "Ontario" appended as the brief
requires — returned **ten results, every one of them London UK or Middlesex University UK**
(Noah's Ark, Great Ormond Street, Evelina London, Shooting Star, Hospice UK). **Appending
"Ontario" is NOT sufficient when the query also contains "Middlesex"**, because Middlesex is
itself a UK county and a UK university. The Ontario answer came from the healthline taxonomy leaf,
at zero search cost.

## AXIS 3 — DTC / RDSP — done. **2 candidates, and pass 1's VERIFIED ABSENCE IS REFUTED.**

See the two blocks in the findings file for both sides quoted. The short version: pass 1 ran a
correct own-site leg over the wrong provider set — five *disability agencies* — and concluded no
body publishes DTC-form help. **LIFE*SPIN, an anti-poverty charity at 866A Dundas Street, London,
publishes on `/house-supports` that its Community Advocate "can assist you in completing
applications for… **Disability Tax Credits**", and publishes a plain-language **RDSP** guidebook
on `/legal-financial-advice`.** Both halves of the absence fall to one organisation.

**Why the miss is structural and worth carrying to other areas:** a T2201 is a *tax* instrument,
so the body that helps with it is enumerated under poverty/tax/advocacy, not under disability.
**The right question for this axis is "who helps a low-income person complete a benefits form",
not "which disability agencies exist here."** This is the 37%/76% eligibility-prose effect showing
up in the provider-set construction rather than in an index.

⚠ **A web search does NOT find it.** `"Disability Tax Credit" help application clinic London
Ontario agency assistance T2201` returns canada.ca, Wikipedia and national tax-refund firms — zero
local bodies. The find came from probing `lifespin.org` directly and grepping all 57 pages.
⚠ **Three big-bodied 404s on one host:** `sitemap_index.xml`, `wp-sitemap.xml` and
`wp-json/wp/v2/pages` on `lifespin.org` all return **404 with 29,380 bytes** of identical
Squarespace chrome. The working enumerator is plain `sitemap.xml` (53 URLs).

**City/county:** LIFE*SPIN names **only London** (*"led programming in London for over 25 years"*,
*"the low-income community of London"*). **No exclusion clause** — so per this area's
malformed-question rule I am NOT writing "Middlesex is refused". The honest answer is that the
appointment-based advocacy is London-published and **the downloadable RDSP/ADP/ACSD guides are
not geographically gated at all**, which is the county's usable half.

## AXIS 4 — FOOD SECURITY — done. 2 candidates. 1 county absence at published grain.

**Provider set (own-site leg):** Meals on Wheels London (`mowl.ca`, **59 pages via `wp-json` with
`modified` stamps**) · LIFE*SPIN (`lifespin.org`, 53-URL sitemap + homepage `href` harvest) ·
County of Middlesex's own food-programme PDF · (London Food Bank was completed by pass 1 —
35-URL sitemap, no delivery, no disability provision; I did not redo it).

**Both halves of the axis are answered and the answers are different bodies:**
- *"a food bank with delivery for people who cannot get there"* → **LIFE*SPIN Community Food Box**,
  whose eligibility prose ends *"…and for those who struggle with shopping, **due to age or
  mobility**."* ⭐ **And the London Food Bank is one of its funders** — the body with no delivery
  pays for the delivery programme. Neither site says so from the other's side.
- *"a medically-tailored programme"* → **Meals on Wheels London**, *"seven dietary profiles:
  low-sodium, **pureed**, diabetic-friendly, halal-certified, and more"*, delivered daily.

**City vs county, and they split in opposite directions:**
- **Meals on Wheels London names the county in its own eligibility bullets** — *"Adults 18 and
  older with a disability, living in… London, Ontario **or Middlesex County**."* Same answer both
  sides. It is the **only** body I found in this whole pass whose eligibility bullets name the
  county without hedging.
- **LIFE*SPIN's Community Food Box is London-only** — *"low-income **Londoners**"*, delivered *"by
  postal code areas"* on a commercial courier's existing routes. **A Middlesex family gets
  nothing from it**, and rural postal-code routing is why.

⚠ **VERIFIED ABSENCE — no food programme in Middlesex County publishes delivery.**
- *Grain:* **the County of Middlesex's own published enumeration** — *"Meal Programs and Food Banks
  (2025) – Middlesex County"*, `https://www.middlesex.ca/media/1861/download`, LOADED-OK
  (200, 204,759 b, 2 pages, extracted with pypdf).
- *Method:* full read of the County's own table — **15 named programmes** with address, hours,
  phone and frequency-of-use: Ailsa Craig and Area Food Bank · Back Alley Burrito · Bethel Baptist
  Church · BUB'Z Dropin & Soup Kitchen · **Dorchester Food Bank** · Mount Brydges Caring Cupboard ·
  Salvation Army St. Marys · Salvation Army Strathroy Food Bank · St. John the Evangelist Anglican ·
  St. John's Presbyterian (Wardsville) · St. Vincent de Paul All Saints (Strathroy) · St. Vincent
  de Paul Glencoe · The ReGeneration Centre & Caring Cupboard (Glencoe) · 37 Frank Youth Centre ·
  Women's Rural Resource Centre of Strathroy.
- *Result:* **not one of the fifteen states delivery, a homebound provision, or any disability
  hook.** Every entry is an address and an opening window. The closest thing to an accommodation
  is **Dorchester Food Bank, "By Appointment Only", 519-268-7872 — with NO ADDRESS PUBLISHED AT
  ALL**, which is itself an access barrier worth carrying.
- *Strength, stated honestly:* this is an absence **at the County's published grain**, which is
  stronger than a search but weaker than an own-site leg over fifteen church-run cupboards, which
  I did not do. **Several of these bodies have no website.** A volunteer who drops a box off for a
  known neighbour would appear in no document. **Read it as "no county food programme PUBLISHES
  delivery", not "nobody in the county will bring you food".**
- ⚠ **Two defects in the County's own document, both of which would mislead:** (1) it is stamped
  *"Updated **Dec 24th, 2024**"* and titled *"(2025)"* — **about 20 months stale** at this sweep;
  (2) **it includes programmes outside Middlesex County** — *Salvation Army – **St. Marys*** is in
  Perth County and *BUB'Z Dropin, **Southwold*** is in Elgin. A row built by trusting the title
  would place two out-of-county services inside Middlesex.
- ⚠ **The real county answer is not a food bank at all**: Meals on Wheels London delivers into
  Middlesex County seven days a week with a published disability eligibility line and **no
  waitlist**. The County's own food document does not mention it. **That is the same
  directory-omission failure Phase A found for transportation** — the County's Community Supports
  directory listing County Connect as the only transport option while VON, Four Counties and the
  CSS Network exist. **Twice now, the County's own directories are the thing that would mislead
  a caregiver.**

## AXIS 5 — SERVICE DOGS — done. 1 candidate. Pass 1's named gap CLOSED; the funding half stays open.

**Golden Opportunity Assistance Dogs (GOADogs), London ON** — an **owner-training** programme,
which is exactly the "local handler support" pass 1 declared unfound. Full block in the findings
file. Provider set checked: `goadogs.ca` (own site, 6 pages) · **Assistance Dogs International's
full Canada member list** (enumerated, not grepped — GOAD is **not** a member; the only SW-Ontario
member is Autism Dog Services) · **CRA charity register** search for "Golden Opportunity" →
**no match**, so its charitable status is unestablished.

⭐⭐ **THE METHOD FINDING OF THIS AXIS, AND IT IS THE MIRROR OF THE BRIEF'S WARNING.** The brief
warns about *"a program that had QUIETLY ENDED but still had a live-looking page."* **GOADogs is
the inverse: a dead-looking page for a live programme.** Generator meta = **NetObjects Fusion 8 for
Windows**; every footer = **"Copyright 2007"**; newest news item = **CTV News London, April 7,
2014**. Every heuristic says defunct. But `/html/events.html` reads *"Upcoming Events **2026**…
Pawlooza - London - **Saturday, August 15, 2026**"* — **six days before this sweep.**
**An automated freshness pass keyed on copyright year or newest-article date would have pruned a
live organisation.** ⚠ Carry the corollary: *the currency signal was on the page nobody checks*,
exactly as the hospice axis's scope and catchment sentences were both on `/history`.

⚠ **Third parked-domain instance in this area.** `goldenopportunity.ca` = **114 bytes,
`window.onload=…location.href="/lander"`** — byte-identical in shape to `jessicashouse.ca`, and the
same class as `swomfrc.ca` (581-byte parked iframe) that pass 1 found. **Three in one area.** The
generalisation for the wave: **an organisation's most guessable domain is the one most likely to be
squatted**, and a 200 with a body under ~1 KB is the tell.

⚠ **`web.archive.org/cdx/search/cdx` was DOWN on 2026-08-21** — it returns a full HTML page reading
*"Internet Archive services are temporarily offline"* with HTTP 200. **That reads like a malformed
CDX response, not an outage.** Anyone whose method depends on CDX dating this day should know.

**Still open (declared, not padded):** *"who helps a family with the ~$2,500/yr running cost"*.
GOADogs publishes **no cost and no funding offer** for the assistance-dog side. **Nothing in this
area was found that subsidises a service dog's upkeep.** I did not reach CNIB London or a local
Lions Club sponsorship, which remain the two obvious untried surfaces.

## AXIS 6 — MILITARY / MFRC — done. 1 candidate. Pass 1's absence STANDS but was not the whole answer.

The task asked: *"check whether an MFRC or military-family service actually serves residents here.
If none does, that is a verified absence to write up."* **One does — two, in fact.** SWOMFRC at
Wolseley Barracks (pass 1, stands, and its absence of a special-needs page — verified against 14
sibling MFRC communities across all 8,636 CFMWS URLs — stands too). **The one pass 1 missed is
St. Joseph's Health Care London's Operational Stress Injury Clinic at Parkwood Institute** — VAC-
funded, established 2003, one of ten in the national network, serving *"southwestern Ontario"* and
therefore **all nine municipalities**, with *"couples and/or family counseling"* in its own
treatment list.

⚠ **The exclusion that decides its usefulness, and it is easy to miss:** the eligible **client** is
the member or veteran. Family appears only as a *modality of the member's treatment*, never as a
client. **A military spouse seeking her own support is not eligible here** — she goes to SWOMFRC,
which is the body with no special-needs page. **The two findings interlock: the gap pass 1 measured
is real, and the clinic does not fill it.**

⚠ **Age-scope trap on the same page, flagged because "Parkwood serves veterans" is the natural
summary and it is wrong:** the 141-bed **Veterans Care Program** long-term-care units are described
first-party as *"Most of our resident veterans served in **World War II and/or the Korean War**"* —
**out of the 0–65 population.** The OSI Clinic is working-age. **One page, two programmes, opposite
scope verdicts.**

⚠ **The top search result for this axis was `ementalhealth.ca`, which is on the owner's
do-not-enumerate list. I did not open it.** Everything in the block comes from
`sjhc.london.on.ca`'s own two pages. ⚠ The clinic's street address and direct phone are
**secondary-sourced only** (healthline family record) — St. Joseph's own pages carry no
clinic-specific number, and I have marked it as unverified rather than presenting it as first-party.

## AXIS 7 — SEXUALITY — done. 1 re-emission, 1 low lead, **1 properly-evidenced COUNTY ABSENCE.**

The mandatory own-site leg, run on four of pass 1's eight named gaps plus RHAC:

| body | how enumerated | sexuality/relationships programme? |
|---|---|---|
| **Middlesex Community Living** (`middlesexcl.on.ca`) | **complete `wp-json` page set — 23 pages, all content read** | **NONE** |
| **Quad County Support Services** (`quadcounty.ca`) | **complete `wp-json` page set — 10 pages, all content read** | **NONE** |
| **Crest Support Services** (`crestsupportservices.com`) | full navigation enumerated via r.jina.ai (~14 pages: Accommodations Supports · Connections · News · Resources · Bake Shop · Portal) | **NONE** |
| **Women's Rural Resource Centre of Strathroy & Area** (`wrrcsa.org`) | **complete `wp-json` page set — 12 pages, all content read** | **NONE** — one incidental *"Trauma/Abuse/Addictions/**Mental Health**/Poverty"* list item, no disability-keyed service |
| **Regional HIV/AIDS Connection** (`hivaidsconnection.ca`) | 139-URL sitemap; **70 pages fetched and grepped** for `disabilit\|ODSP\|accessib\|deaf\|blind\|wheelchair\|cognitive\|intellectual` | **3 hits in 70 pages**, all incidental — a building-entrance accessibility notice, *"accessible sex props"* on a safer-sex retail page, and the ODSP line on `/pepinyourpocket` (logged as a low lead). **Its in-scope row is the John Gordon Home**, written up under hospice. |

⚠⚠ **VERIFIED ABSENCE — neither Middlesex County developmental-services agency publishes a
social-sexual, relationships, consent or dating programme.**
*Grain:* the two county DD agencies' own complete published page sets (23 + 10 = 33 pages), plus
Crest's full navigation. *Method:* `wp-json` **full-content** enumeration and per-page regex, **not
a site search and not a keyword query** — i.e. every page's body was read by machine, which is the
own-site leg the stigmatised-class rule demands. *Result:* **Community Living London runs Social
Sexual Awareness Classes; there is no county equivalent.** A Strathroy or Glencoe family wanting
adapted relationships education has, on the published record, only the London class — whose own
catchment is a null, so it may or may not admit them.

⚠⚠ **THE TRAP THAT ALMOST PRODUCED A FALSE POSITIVE, and it is the phrasing-vs-behaviour class in
the wild.** Middlesex Community Living's `/diversity/` page reads: *"We believe that supporting and
engaging diverse populations regardless of age, gender, culture, language, country of birth,
spiritual beliefs, **sexual orientation, sexuality, disability**, race, political associations, and
health is integral to the services we provide."* **That single sentence contains "sexuality" AND
"disability" adjacent to each other, and it is a non-discrimination statement, not a service.** Any
keyword sweep of this axis scores it as a hit. **It is the exact inverse of CLL's real find, which
contains neither word in any URL.** The axis's two most important records are a false positive that
reads like a service and a true positive that reads like nothing.

⛔ **RECALL LOSS ON THIS AXIS, STATED NOT ABSORBED.** The 211 family is out of bounds by owner
decision (2026-08-21) and this is where it costs most. The measured value of that index was
**discovery BY NEED** — reaching bodies whose disability hook sits only in eligibility prose, at
**37% of records in one area and 76% in another**. A small county agency running an adapted
relationships group with no website is precisely the record that index surfaced and nothing
available to me does. **My county absence is real at the published grain and weaker than the same
claim would have been six months ago. It should not be treated as settled.**
⚠ Four of pass 1's eight named gaps remain unswept by anyone: **ANOVA · London Family Court Clinic ·
Atlohsa · (and the London-side neighbourhood resource centres).**

---

# BLOCKED, EMPTY AND MISLEADING — the full list

**Blocked or degraded hosts, and what got round them:**
| host | what happened | resolution |
|---|---|---|
| `reseau-femmes-soo.com` → `rfsoo.ca` | `--compressed` → **`curl: (56) Unrecognized content encoding`, code 200, size 0**; without it, 200 + 28,498 bytes of binary. Forced encoding, ignores `Accept-Encoding: gzip` | `sitemap.xml` and `wp-json` return plain text from the same host |
| same | `r.jina.ai` → **Sucuri WAF: "Your IP address is listed in our blacklist"** | not resolvable from datacentre egress |
| same | `wp-json/…&_fields=link,**content**` → **404 with 82,276 bytes**; `_fields=id,link,title,modified` → clean JSON | the WAF filters on the field NAME |
| `www.tvcc.on.ca/service/foundational-family-services` | **403 carrying full site chrome + "You are not authorized to access this page"** (Drupal node access; r.jina.ai returns the same) | the public path is `/program/talk-me`, given only by the on-site banner |
| `www.rhac.ca` | **TLS failure** — "no alternative certificate subject name matches target host name" | use `hivaidsconnection.ca` |
| `crestsupportservices.ca` | **HTTP 525** (Cloudflare origin TLS handshake failed) with a 7,112-byte body | the working domain is `crestsupportservices.com` |
| `canadahelps.org` | **403 with a zero-length body** | not resolved; CRA register used instead |
| `web.archive.org/cdx/search/cdx` | **HTTP 200 carrying "Internet Archive services are temporarily offline"** | unavailable on 2026-08-21 |

**Parked domains — three in this one area (four counting pass 1's `swomfrc.ca`):**
`jessicashouse.ca` (114 b) · `goldenopportunity.ca` (114 b) · `swomfrc.ca` (581 b, pass 1).
**All are 200s. All are under 1 KB. That is the tell.**

**Big-bodied 404s measured this pass** (a byte-floor check passes every one):
`lifespin.org/sitemap_index.xml`, `/wp-sitemap.xml`, `/wp-json/wp/v2/pages` — **all 404 / 29,380 b,
identical** · `sjhospicelondon.com/wp-sitemap.xml` — 404 / 34,320 b ·
`hivaidsconnection.ca/sitemap_index.xml` and `/wp-sitemap.xml` — 404 / ~9,270 b ·
`tvcc.on.ca/program/autism-behavioural-services` — 404 with full chrome while
`/autism-behavioural-services` is live.

**Sitemaps that would have produced a FALSE ABSENCE — three, and each hid the best page:**
1. `tvcc.on.ca/sitemap.xml` (272 URLs, `http://` scheme) **does not contain `/program/talk-me`** —
   the only page carrying the francophone autism consultant.
2. `lifespin.org/sitemap.xml` (53 URLs) **does not contain `/community-food-box`** — the only
   delivered-food programme with a mobility clause in the whole area.
3. `ccflondon.ca/sitemap.xml` reports **488 `<loc>` entries of which ~430 are Squarespace event
   drafts** — a raw count reads as a large site; the real page set is ~55.
**In all three, the recovery was the same: harvest `href`s from the rendered page, or drive the
site's own search endpoint.** ⚠ The brief prescribes the body-link harvest for **Drupal document
layers**; **it is equally necessary for Squarespace and Drupal PAGE layers**, and that
generalisation is the reusable part.

**Search traps measured:**
- `children's hospice paediatric palliative care London Ontario Middlesex "life-limiting"` →
  **10/10 results were UK** (Noah's Ark, GOSH, Evelina, Shooting Star, Hospice UK, Middlesex
  University). **Appending "Ontario" does not save a query that also contains "Middlesex."**
- `"Disability Tax Credit" help application clinic London Ontario agency assistance T2201` →
  **zero local bodies**; canada.ca, Wikipedia and national tax-refund firms only. The real answer
  (LIFE*SPIN) is invisible to this search and was found by direct probing.
- `ccfwek.org/…/london/` — a francophone organisation's French-language page titled "London" that
  is **relocation marketing, not a service**. The axis's named trap, caught.

**Not attempted (declared, not padded):** ANOVA · London Family Court Clinic · Atlohsa (sexuality) ·
CNIB London and local Lions Club service-dog sponsorship (the service-dog funding half) ·
`jessicashousehospice.ca` own-site read (hospice) · the fifteen individual Middlesex food-bank
operators' own sites · SWOMFRC by phone (519-660-5366) · the OSI Clinic's first-party phone.

**211 was NOT used for discovery.** `211ontario.ca` appeared in three search result lists and I
opened none of them. `ementalhealth.ca` was the top result on the military axis and I did not open
it. Every corroboration came from the **healthline family** (`southwesthealthline.ca`), which the
brief names as an unaffected replacement and which is *"Provided as a health and community service
by Ontario Health atHome"*. ⚠ One caveat I am flagging rather than absorbing: `informationlondon.ca`
and `familyinfo.ca` surfaced in search results and are linked from LIFE*SPIN's own resource pages;
**I did not enumerate either**, and their relationship to the 211 family should be settled by the
owner before a future pass treats them as an approved index.

**I did NOT run out of WebSearch.** ~8 WebSearch calls across the whole pass, all with "Ontario"
appended. **No sub-agents spawned** (my brief forbade it). ~65 tool calls, roughly 90 minutes.
Everything else was direct URL probing, `sitemap.xml` / `wp-json` enumeration, one PDF extracted
with pypdf, and whole-site regex greps over **about 330 fetched pages** across nine hosts.

---

# ⭐ I RAN THE EXTRACTOR AGAINST MY OWN FILE BEFORE FINISHING. NO FINDER IN THIS WAVE HAS DONE THAT, AND IT CAUGHT THREE DEFECTS.

Since the whole reason this pass exists is that finder output goes invisible, I imported
`scripts/w1_extract_pool_candidates.py` and ran `parse_blocks` + `clean_name` + `REQUIRED_ANY` +
`META` + `already_present` over `15_pass2_thin_axes.md` against the live 107-row register. **This
is a ~10-line check and it should be a standing step for every finder in this wave.**

**Final state: 18 blocks, 17 emit, 1 deliberately and documentedly suppressed.**

**Three defects it caught in MY OWN file, all of which I had written while explicitly trying to
avoid this failure:**

1. ⚠ **`### Golden Opportunity Assistance Dogs (GOADogs) — … the local handler-support pass 1
   could not find`** was **DROPPED BY THE `META` REGEX**, which matches `\bcould not\b`. **A
   perfectly-formatted block with the organisation name first, killed by two ordinary English
   words in the explanatory half of the heading.** The `META` filter exists to skip
   "what-I-couldn't-settle" sections and it cannot tell them from a candidate whose *description*
   contains the phrase. Reworded to "…which is the local handler support pass 1 declared unfound."
   **Other META triggers a finder will hit by accident: `the rest`, `enumerated`, `blocks`,
   `timestamp`, `correction`, `verified absence`.**
2. ⚠ **Five blocks lost their distinguishing half to `clean_name()`'s em-dash cut** — `LIFE*SPIN —
   Community Advocate` and `LIFE*SPIN — Money Smarts RDSP guides` both collapsed to `LIFESPIN`;
   `St. Joseph's Hospice of London — Community & Supportive Care` collided with the residence
   block; `Community Living London — Social Sexual Awareness Classes` and `Regional HIV/AIDS
   Connection — PEP in Your Pocket` lost the programme name. **The brief says "organisation name
   first, explanation after an em-dash" — but when the organisation runs TWO things, the programme
   name is part of the identity and must sit BEFORE the dash.** Fixed by promoting the programme
   name in all five.
3. ⚠⚠ **`already_present()` FALSELY SUPPRESSED `Thames Valley Children's Centre`** — matched
   against **`Family Service Thames Valley`**, **`Vanier Children's Mental Wellness`** and
   `tykeTALK` on the generic pair `thames`+`valley`. **TVCC is the children's treatment centre for
   eight counties and appears in ZERO rows of `data/`.** The suppression is exactly the
   masking bug the script's own comments say was fixed for AccessMHA, recurring on a different
   pair. ⚠ **The mechanism to know: `lead = strong[0]` is POSITIONAL, so a name beginning with two
   common words is unprotected no matter what follows it.** I worked round it by renaming the
   heading to lead with the distinctive tokens (`TVCC Talk With Me francophone autism
   consultation`) — **that is a workaround, not a fix**, and the same trap will fire for the next
   agent who writes a heading starting `Family…`, `Community…`, `Thames…` or `Middlesex…`.
   `St. Joseph's Hospice of London` was also matched against `St. Joseph's Health Care London` and
   **`Parkwood Fitness Centre`** — two unrelated bodies — and only survived because `hospice` is a
   rare token; **rename it and it disappears.**

**Recommended fixes, in priority order (out of scope for me to make):**
- `clean_name()` should strip a leading status token (`CANDIDATE`, `NEW`, `LEAD`, `⭐ CANDIDATE`,
  `VERIFIED ABSENCE`) **after** the em-dash split, and refuse to return a name that is only a
  status word.
- The extractor should **print a per-file count of headings parsed vs rows emitted, with the
  reason for every drop.** `08_axes.md` contains ~40 headings and produced **6 rows**; nothing
  surfaced that. A one-line-per-file report would have caught this a whole wave earlier.
- `already_present()` should require the lead token to be **rare** in the register, or compare
  against the row's `name` column rather than the flattened row, before suppressing.

**The one deliberate loss:** `Meals on Wheels London` is correctly matched to existing pool row
**L040**, created by `01_municipal_sub_transport.md` for the **Wheels for Wellness ride
programme**. The dedup is right and the merge is a human job — details, with both catchments
quoted first-party, are inside the block itself.

---

# SUMMARY OF THIS PASS

**18 blocks · 17 parseable · 1 flagged for hand-merge.**

| axis | candidates | verified absences | city ≠ county? |
|---|---|---|---|
| francophone | **4** (AFSL · CCFL · TVCC Talk With Me · La ribambelle*) | 0 | ⭐ **YES, and it inverts the law** — FLSA right = City of London only; every service verified reaches the county |
| hospice <65 | **3** (St. Joseph's residence · St. Joseph's community arm · John Gordon Home) + 1 low lead (Jessica's House) | 0 | ⭐ **YES, inside one charity** — residence takes Middlesex, community/respite arm is "18 or older and live in London" |
| DTC / RDSP | **2** (LIFE*SPIN Community Advocate · LIFE*SPIN Money Smarts guides) | ⚠ **pass 1's absence REFUTED** | **YES** — advocacy is London-published, the downloadable guides are ungated |
| food security | **2** (Meals on Wheels London · LIFE*SPIN Community Food Box) | **1** — no Middlesex food programme publishes delivery (County's own 15-programme table) | ⭐ **YES, both ways** — MOWL meals name the county; the Food Box is London-only; MOWL *rides* are London-only |
| service dogs | **1** (Golden Opportunity Assistance Dogs) | 0 | partial — "London and the immediate surrounding area", undefined, with a published referral route |
| military / MFRC | **2** (OSI Clinic · CFMWS reimbursement programme*) + SWOMFRC* | pass 1's MFRC special-needs absence **stands** | **NO** — both gate on service affiliation, not geography |
| sexuality | 1 re-emission* + 1 low lead | ⭐ **1** — neither county DD agency publishes a social-sexual programme (33 pages, complete `wp-json`) | ⭐ **YES** — CLL's class exists in London, nothing equivalent in the county |

`*` = recovered pass-1 block, re-verified live by me today.

**Findings that differ between the City of London and a Middlesex township: SIX**, listed above.
Five favour the city. **The single exception runs the other way and is the most useful row in the
pass: Meals on Wheels London's meal delivery names Middlesex County in its own eligibility
bullets, has no waitlist, needs no referral, and delivers pureed and low-sodium meals seven days
a week — and the County of Middlesex's own food directory does not mention it.**

**Two absences REFUTED or overturned this pass** (both pass 1's, both correctly reasoned and
wrongly scoped): the DTC/RDSP absence, and "no local service-dog body". **Two absences NEWLY
ESTABLISHED with an own-site leg:** county delivered-food, and county adapted-sexuality
programming. **One pass-1 absence re-verified and left standing:** SWOMFRC's missing special-needs
page.

**What surprised me most, in order:**
1. **The axes were not blind spots — the PARSER was.** Six pass-1 candidate blocks on my seven
   axes were written to the six-test bar and lost to a heading convention. My first hour was
   forensics on a script, not research.
2. **A dead-looking site for a live organisation** (GOADogs: 2007 footer, mid-2000s CMS, news
   ending 2014, and a 2026 event six days before the sweep). Every wave-level warning is about the
   opposite failure.
3. **The DTC answer was in an anti-poverty agency, not a disability agency** — and no web search
   finds it. The provider set, not the sweep, was the defect.
4. **`hivaidsconnection.ca` has injected casino and essay-mill spam inside its own live service
   pages.** A charity's own site, quoted verbatim, would put that in Layer 1.
5. **Three parked domains in one area** (`jessicashouse.ca`, `goldenopportunity.ca`,
   `swomfrc.ca`), all 200s, all under 1 KB.
6. **Three sitemaps that each omitted precisely the best page on their site.**
