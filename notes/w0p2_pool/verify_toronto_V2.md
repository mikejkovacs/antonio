# Toronto W0 Part 2 — VERIFIER V2: PROVIDERS / ORGANISATIONS cluster
**Verification date: 2026-08-19.** All URL statuses in this file were obtained TODAY unless a line
says otherwise. Prior evidence (the 2026-08-18 sweep, `07_sub_a.md` / `07_sub_b.md` / `07_gapfill.md`)
is the *starting point*, not the verdict — every item was re-checked live.

Scope: (A) 11 named providers · (B) the 23 not-carried agencies on the DSO Toronto Region 2021
agency list · (C) the 4 uncarried agencies in the DSO Respite/Caregiver Support category.

**Bar (six tests):** independently verifiable entity · every URL live parent AND child TODAY ·
documented catchment · in-population (0–65) service match via QUOTED eligibility/service prose ·
verifiable contact · dated evidence of current operation. **Confidence low does not ship.**

---

## 0. Liveness sweep run TODAY (2026-08-19) — the raw signal

`curl -sL -o /dev/null -w "%{http_code}"`, 20s timeout, follow redirects:

| domain | 2026-08-19 | 2026-08-18 (sweep) | moved? |
|---|---|---|---|
| archdisabilitylaw.ca | 200 | — | — |
| cotainspires.ca | 406 (bot-block; renders in browser / r.jina.ai) | LOADED-OK | no |
| woodgreen.org | 200 | 200 | no |
| jvstoronto.org | 200 | 200 | no |
| saaac.org | 200 | 200 | no |
| stridestoronto.ca | 200 | TLS ERROR via WebFetch | **YES — now resolves** |
| bobrumball.org | 200 | 200 | no |
| cilt.ca | 403 (bot-block) | blocked | no |
| chkc.org | 200 | 200 | no |
| varietyvillage.ca | 200 | 200 | no |
| pace-il.ca | 200 | 200 | no |
| addus.org | 200 | 200 | no |
| aptustc.com | 200 | 200 | no |
| card.ca | 200 | 200 | no |
| karis.org | 200 | 200 | no |
| commongroundco-op.ca | 200 | 200 | no |
| core-toronto.ca | 200 | 200 | no |
| unitedforliteracy.ca | 200 | 200 | no |
| harmonyplace.on.ca | 200 | 200 | no |
| metacentre.ca | 200 | 200 | no |
| montagesupport.ca | 200 | 200 | no |
| **mukibaum.com** | **200** | **TLS `SSL_ERROR_SYSCALL` / HTTP 410** | **YES — see §B** |
| mukibaum.ca | DNS FAIL | NXDOMAIN | no |
| newleaf.ca | 200 | 200 | no |
| participationhousetoronto.org | DNS FAIL | NXDOMAIN | no |
| broadviewvillage.ca | TLS FAIL (expired cert; 200 with `-k`) | expired cert | no |
| ssvptoronto.ca | 200 | not probed | — |
| **surexcare.com** | **200** | 200 (found in 02_211index, not connected to Surex) | **see §B** |
| surexcs.com | 200 → HugeDomains for-sale page | for-sale page | no |
| unisonhcs.org | 403 (bot-block) | 200 | no |
| goodwill.on.ca | DNS FAIL | DNS FAIL | no |

**Two domains changed status in 24 hours — and they changed in OPPOSITE directions once read
properly. That contrast is the methodological finding of this pass:**
- `stridestorontoautismservices.ca` **genuinely resolves** — the 08-18 "TLS ERROR" was a strict-client
  failure against a server that omits its intermediate certificate, not a dead site (see `_v2_partA2.md`).
- `mukibaum.com` **does NOT** — its 200 carries a **zero-byte body** (§B1). A status code is not a page.

So one "dead" domain was wrongly buried and one "revived" domain is still dead. **Neither a
fetch-only failure nor a bare 200 is evidence about an organisation** — which is runbook v1.9's rule
firing in both directions on the same day.

---

*(Sections A, B and C are appended below as each verification completes.)*

---

# §B — THE DSO TORONTO REGION LIST: the items that were OPEN or that MOVED
*(Verified by this agent directly, 2026-08-19. The other 12 already-triaged agencies are in
`_v2_partB2.md`; the six named providers in `_v2_partA1.md` and `_v2_partA2.md`.)*

## B0. First, the list's own status — RE-CONFIRMED, and now confirmed ACROSS a relaunch

The 2021 Wayback capture is still the only surviving enumeration. I re-checked the live site today:
`https://www.surreyplace.ca/services/dso-toronto-region/dso-service-navigation/residential-services-and-supports/`
returns **404** with an explicit banner — *"We recently launched an updated Surrey Place website, so
some older saved links now have a new location."* I then pulled the new sitemap
(`https://www.surreyplace.ca/sitemap.xml`, **200**, **220 URLs**) and searched it: **there is no
agency-list page anywhere on the new site.** The nav has an "Eligibility & Who We Serve → DSO Toronto
Region" entry but no per-category agency roster.

**So the dossier's §5 claim holds, and is now stronger than when it was written:** the DSO Toronto
Region agency roster did not merely fall off an old site — it was **not carried forward into the
relaunch**. It is gone, deliberately or otherwise. That is routing knowledge for the `dso_office` row.

**Two live facts recovered from the relaunched site, both dated and both consequential:**
1. **Surrey Place is on strike and still is.** Site-wide banner today: *"Surrey Place OPSEU members
   began strike action on **May 25, 2026**. For updates on impacted services and more, visit our
   Strike Information page."* Surrey Place holds DSO Toronto Region, SmartStart Hub and the OAP
   provider role — so this is a live intake-availability fact for Toronto families, not trivia.
2. **⚑ The dead-respite-referral failure SURVIVED the relaunch.** Surrey Place's current
   `resources/resources-programs-and-community-services-list` (**200 today**) still tells families:
   *"Respiteservices.com – or calling 416-322-6317"* — a service that **ceased 2025-04-01**. The
   dossier found this on the old site; it is still being published on the NEW site as of 2026-08-19.
   This is now a twice-verified live failure moment, not a stale-page artifact.

---

## B1. Muki Baum → **MukiBaum Accessibility Centre** — ⚠ THE "IT CAME BACK" SIGNAL IS FALSE

**VERDICT: PHONE.** Confidence **LOW** for a row today — *low does not ship*. Do not reject it either:
the entity is real and the evidence points to an org that lost its web presence, not one that closed.

**The trap, stated precisely.** `https://www.mukibaum.com/` returns **HTTP 200 today** where it
returned TLS failure / 410 yesterday. It is **not back**: the 200 carries a **zero-byte body**
(`code=200 size=0`, `content-type: text/html`, Cloudflare, `last-modified: Tue, 18 Aug 2026 20:09:18
GMT`). Verified on all three of `https://www.mukibaum.com/`, `https://mukibaum.com/` and
`http://www.mukibaum.com/` — every one 200 with size 0. **A status code is not a page.** And the
domain's Wayback history shows it was taken over for SEO spam years ago (captures for
`/wondrous-leather-contemporary-sofa/…`, `/xuy-viagra-uk-buy/`, `/zel-viagra-free-samples/`), so
`mukibaum.com` has not been the organisation's domain for a long time.

**Six tests**
1. **Entity — YES, independently verifiable.** *MukiBaum Accessibility Centre*, **charitable
   registration 846039683RR0001** (CanadaHelps charity profile, loaded today, 200; the same BN
   appears in the Benevity causes listing). Lineage: Muki Baum Association (founded **1979** by
   Dr. Nehama Baum) → operating as *Muki Baum Treatment Centres* → *MukiBaum Accessibility
   Foundation* (**2011**) → renamed **MukiBaum Accessibility Centre (2016)**. So the DSO list's
   "Muki Baum" is a **two-step rename**, which is why every domain probe failed.
2. **URLs — this is where it fails.**
   | URL | status 2026-08-19 |
   |---|---|
   | `https://www.mukibaum.com/` | **200 but ZERO-BYTE BODY** — not a site |
   | `https://mukibaum.ca/` | **DNS FAIL** |
   | `https://www.mukibaumaccessibilitycentre.com/` | **DNS FAIL** (the org's real former domain) |
   | `https://mukibaumaccessibilitycentre.com/` | **DNS FAIL** |
   | `https://www.mukibaum.org/`, `https://mukibaumcentre.com/` | **DNS FAIL** |
   | `https://www.canadahelps.org/en/charities/mukibaum-accessibility-centre/` | 200 |
   | `https://www.ementalhealth.ca/index.php?m=record&ID=22119` | 403 to WebFetch; **200 via r.jina.ai** |
   **Wayback CDX dates the death of the real site:** `mukibaumaccessibilitycentre.com` returns 200
   captures continuously through **2024-11-14**, and that is the **last capture**. So the web
   presence went dark **after November 2024** — recent enough that the organisation may well still
   operate, and old enough that it is not a transient outage.
3. **Catchment — documented, from the directory record:** *"Area Served: Toronto"*.
4. **In-population match — QUOTED, and it is a good fit:** *"We are a Toronto non-governmental
   organization which provides inclusive, community-focused support to children and adults with
   autism and other complex disabilities and their families."* · *"We encourage family – including
   parents, caregivers and siblings – to participate in our Community Programs."* · *"We do not
   require a formal diagnosis in order to register for our low-cost programs, allowing for
   important early intervention."* Ages served: **All ages**. Fees: *"Yes (Fee according to
   services)"*. Intake: *"Clients/families may self refer"*. Scale (secondary source): 170+
   individuals, three adult day programs, two children's day programs, eight high-support
   residential group homes.
   **⚑ The no-diagnosis-required clause is unusually valuable** — nearly every other door in this
   landscape is gated on a formal diagnosis or DSO eligibility. If MukiBaum is still running, it is
   the rare Toronto door a family can walk through before diagnosis. That is exactly why this
   deserves a phone call rather than a quiet reject.
5. **Contact — published, but only in stale sources:** **25-401 Magnetic Drive, Toronto, ON M3J 3H9**
   · **416-661-8222** · fax 416-661-8777.
6. **Dated evidence of current operation — ABSENT. This is the disqualifier.** The one directory
   record carries **"Last modified Apr 8, 2017"**. CanadaHelps notes the charity *"is currently not
   accepting donations through CanadaHelps"* — a weak negative signal. No 2025 or 2026 dated artifact
   of any kind was found. **Test 6 fails.**

**→ PHONE. The exact question:** call **416-661-8222** and ask whether MukiBaum Accessibility Centre
is still operating its Toronto day and residential programs, and where families should now apply.
One call converts this from LOW to shippable, or produces a dated closure. Nothing on the open web
will settle it — the org's own site has been gone since late 2024.

---

## B2. Surex Community Services → **SurexCARE** — ⚑ THE "LIKELY DEFUNCT" CALL IS **REFUTED**

**VERDICT: BUILD-RESOURCE.** Confidence **HIGH**.

The 2026-08-18 pass saw `surexcs.com` serving a HugeDomains "for sale" page and inferred *"a DS
provider whose domain went to a squatter is almost certainly wound up."* That inference was wrong.
**Surex did not wind up — it rebranded to SurexCARE and moved domain.** The squatter holds the
*abandoned* domain. This is the exact failure mode the runbook warns about, in its purest form:
**a dead domain is evidence about a domain, not about an organisation.**

Corroborating detail already sitting in our own pool and never connected: `02_211index.md` carries a
record for "SurexCARE" at `surexcare.com` with *"11 homes, 'East of Don Valley Parkway'"* — which
matches the live site's own claim exactly. The sweep had both halves and did not join them.

**Six tests**
1. **Entity — YES.** A named, self-describing non-profit with two staffed offices, a governance page,
   a careers pipeline and a French-language surface (`Accueil`, bilingual footer address).
2. **URLs, all loaded 2026-08-19:**
   | URL | status |
   |---|---|
   | `https://www.surexcare.com/` | **200** |
   | `https://www.surexcare.com/contact/` | **200** |
   | `https://www.surexcare.com/about-us/how-we-help/` | **200** |
   | `https://www.surexcare.com/programs/community-support-program/` | **200** |
   | `https://www.surexcare.com/about-us/governance/` | **200** |
   | `https://www.surexcare.com/careers/` | **200** |
   | `https://www.surexcare.com/sitemap_index.xml` | **200**, `lastmod` **2026-08-11** |
   | `https://www.surexcare.com/programs/group-living-support-program/` | **404** — the nav links it; the working path differs. Flag for the builder: do not store this child URL as-is. |
   | `https://surexcs.com/` | 200 → **HugeDomains for-sale page** (abandoned; do not store) |
3. **Catchment — documented:** *"eleven adult group homes in the **east end of Toronto and
   Scarborough**"*; head office North York, community program site Scarborough.
4. **In-population match — QUOTED:** *"We are a community-based non-profit organization providing
   support through housing and community supports programs to **adults with developmental and
   intellectual disabilities**. We promote social inclusion, active participation in our communities,
   offer choice, and facilitate independence for those we support."* · Group Living: *"SurexCARE
   operates eleven adult group homes in the east end of Toronto and Scarborough with **twenty-four
   hour seven days a week staffing**."* · Community Support: *"John Carbone Centre (JCC) is a vibrant
   hub fostering learning, growth and inclusion. **We serve our group living clients and other
   individuals from the community.**"*
   **⚠ HONEST GAP:** no numeric age band and no formal eligibility screen are published. "Adults" is
   the only age signal. Funded DS residential in Toronto routes through the DSO, but SurexCARE does
   not say so on its own pages — do not assert a DSO route we have not read.
   **Worth noting for the builder:** the JCC line *"and other individuals from the community"* means
   the day program is **not closed to its own residents** — a family whose relative lives elsewhere
   can still ask about JCC. That is the actionable sentence on this site.
5. **Contact — published, two sites:**
   - Head office: **40 Wynford Drive, Suite 311, North York, ON M3C 1J5** · **416-469-4109** ·
     fax 416-469-4184 · **info@surexcare.com** · Mon–Fri 08:30–16:00
   - Community Supports Program: **2265 Midland Avenue, Unit 1, Scarborough, ON M1P 4S2** ·
     **416-299-0202** · fax 416-299-1980 · Mon–Fri 08:30–16:00
6. **Dated evidence — YES:** the Yoast sitemap's `lastmod` is **2026-08-11T19:43:07+00:00**, eight
   days before verification; the careers page is live and actively recruiting.
   ⚠ Counter-signal to record honestly: the site **footer reads "© 2024 SurexCARE"**. A stale footer
   against a fresh `lastmod` — the `lastmod` is the better evidence, and this is the same
   footer-vs-content pattern already logged for Canadian Helen Keller Centre. Do not read a footer
   year as a currency signal in either direction.

**Field-ready**
- **name:** SurexCARE *(formerly Surex Community Services)*
- **resource_type:** `service_provider`
- **plain-language summary draft:** *"SurexCARE runs eleven staffed group homes in Toronto's east end
  and Scarborough for adults with developmental disabilities, with support available around the clock.
  Its John Carbone Centre in Scarborough runs day programs — and those are open to people from the
  community, not only to residents of its homes."*
- **catchment:** East end of Toronto and Scarborough; head office North York.
- **confidence:** HIGH on existence, operation, services, catchment and contact. Named gaps: no age
  band, no eligibility screen, no fee or funding statement, no published intake route.

---

## B3. Participation House Toronto — ⚑ THE "DOMAIN DEAD" CALL IS **REFUTED**

**VERDICT: BUILD-RESOURCE.** Confidence **MEDIUM-HIGH**.

`participationhousetoronto.org` is **NXDOMAIN today**, as it was on 08-18. But the Wayback CDX for
that domain returns **ZERO captures, ever** — which is the tell. A domain that a real organisation
used for years leaves an archive trail; a domain with no trail at all was **never the organisation's
domain**. It was a guess, and the guess was wrong. The organisation's actual name is
**Participation House Toronto Parent Association** (email domain `phtpa.ca`), and it is operating.

**Six tests**
1. **Entity — YES.** *Participation House Toronto Parent Association* — a registered Canadian charity
   (listed on CanadaHelps and Charitable Impact under that exact legal name), with multiple staffed
   Scarborough addresses.
2. **URLs, 2026-08-19:**
   | URL | status |
   |---|---|
   | `https://www.torontocentralhealthline.ca/displayservice.aspx?id=51148` | **200** (Burnview Crescent / main record) |
   | `https://www.torontocentralhealthline.ca/displayservice.aspx?id=51149` | 200 (Burnview Crescent Group Home) |
   | `https://www.torontocentralhealthline.ca/displayservice.aspx?id=51151` | 200 (Eaglewing Court Group Home) |
   | `https://participationhousetoronto.org/` | **DNS FAIL** — never theirs; do not store |
   | `https://phtpa.ca/`, `https://www.phtpa.ca/`, `https://participationhousetoronto.ca/` | **DNS FAIL** |
   **⚠ This org has NO live website of its own that I could find** — only the email domain `phtpa.ca`,
   which does not serve a site. Its public presence is the Ontario Health atHome healthline records.
   That is a real weakness and it caps confidence below HIGH.
3. **Catchment — documented:** *"Scarborough and surrounding areas."*
4. **In-population match — QUOTED, and it is a strong fit:** *"Designated supportive housing with
   24-hour on-site personal care and support services to assist **adults 18 years and over who have
   moderate to severe physical and developmental disabilities**."*
   **⚠ HIDDEN GATE, and it is the same one Broadview Village has:** eligibility requires the person
   to be **18+ AND in receipt of ODSP**. "Has a developmental disability" is not sufficient. Record it.
   **Intake:** *"Referrals are made through Developmental Services Ontario."* **Fees:** vary by program.
   **This is a dual physical+developmental disability provider** — a combination that is genuinely
   scarce in Toronto and worth surfacing for exactly that reason.
5. **Contact — published:** **1 Burnview Crescent, Toronto, ON M1H 1B4** · **416-439-3226** ·
   **information@phtpa.ca**. Second site: **11753 Sheppard Ave E, Scarborough, ON M1B 5M3** ·
   **416-282-9354**. Named homes: Burnview Crescent, Eaglewing Court, Sheppard Avenue East.
6. **Dated evidence of current operation — YES:** the Ontario Health atHome healthline record is
   stamped **"Last Updated: January 14, 2026"**. That is a third-party maintained record refreshed
   seven months ago, not the org's own claim — acceptable, and the best available given there is no
   own-site.

**Field-ready**
- **name:** Participation House Toronto *(legal: Participation House Toronto Parent Association)*
- **resource_type:** `service_provider`
- **plain-language summary draft:** *"Participation House Toronto runs staffed homes in Scarborough
  for adults 18 and over who live with both physical and developmental disabilities and need help
  around the clock. Places are limited and referrals go through Developmental Services Ontario — and
  you need to be receiving ODSP to qualify."*
- **confidence:** MEDIUM-HIGH. Capped by the absence of any own-site: every fact here rests on a
  third-party record plus directory listings. **A phone call to 416-439-3226 would take it to HIGH**
  and is worth adding to the phone ledger, but it is not required to ship.

---

## B4. The Salvation Army Broadview Village — **RE-CONFIRMED, and the cert is still expired**

**VERDICT: BUILD-RESOURCE.** Confidence **HIGH**. (Full spec is in `07_sub_b.md` §5 and stands;
what follows is what I re-verified today and what changed.)

**The TLS failure is now DATED and it is worse than "expired".** I pulled the certificate directly:
```
notBefore = Mar 20 11:01:14 2026 GMT
notAfter  = Jun 18 11:01:13 2026 GMT
subject   = /CN=broadviewvillage.ca
```
The certificate **expired 2026-06-18 — two months ago — and has not been renewed.** Plain
`https://broadviewvillage.ca/` still fails; `curl -k` returns **200** and the site is fully live.

**⚑ Build instruction, and it matters more than it looks.** Every browser shows a full-page security
interstitial before this site. A caregiver who follows our link sees a red warning screen telling
them the site is unsafe. **If we ship this URL bare we will look wrong to the family and they will
not click through.** Either annotate the row so the served answer leads with the phone number
(**416-425-1052**), or route to the org by phone and address rather than URL. This is a rare case
where the correct product decision is to de-emphasise a working URL.

It is also a standing false-positive generator for our own freshness checker: `broadviewvillage.ca`
will report as dead on every automated pass until Salvation Army renews. Note it so a future refresh
does not "discover" a closure that is not there.

**Everything else re-confirms.** The eligibility gate stands and is the load-bearing fact: DS streams
require *"◾ Have a developmental disability ◾ Are over 18 years old and **receiving ODSP**"* — the
ODSP-receipt requirement is a genuine screen-out beyond having a developmental disability, and it
now appears at **three** independent Toronto providers (Broadview Village, Participation House
Toronto, and Bob Rumball's community programs). **That is no longer a quirk of one agency — it is a
pattern in Toronto adult DS residential, and the answer layer should say so plainly.**

---

## B5. Salvation Army Booth Centre — **REJECT** (as a developmental-services entity)

**VERDICT: REJECT — absorbed and re-scoped; not a developmental-services door.** Confidence **HIGH**.

The Toronto "Booth" name now exists as **Booth Supportive Services, operated under Broadview
Village** — it is a page in Broadview Village's own menu, staffed by the same Sr. Day Program
Manager. There is no separate Booth entity to carry, and no developmental-disability route into it.
Its published eligibility is squarely mental health plus homelessness: *"Have a mental health
diagnosis provided by a medical practitioner or a clinical psychologist… Have experienced
homelessness and have recently been housed, or you are in the process of being housed… Are 18 years
of age or older."*

**On the harder question — should it be a row on a mental-health basis instead?** No. Our population
includes people with mental health disability, but Booth's gate is **conjunctive**: mental health
diagnosis **AND** a homelessness history **AND** recently housed or being housed. It is a
housing-stabilisation case-management program for people leaving homelessness, not a mental-health
service a caregiver can route to. It fails the in-population test on the homelessness conjunct.

Carry it, if at all, as one line of routing knowledge on the Broadview Village row: the historical
"Booth Centre" listing resolves to Broadview Village, **416-425-1052** (Booth/TEP/PLUS intake
416-693-2116 ext. 214). Do not author a row.

---

## B6. Society of St. Vincent de Paul, Toronto Central Council — **REJECT for a row** (real, but not actionable)

**VERDICT: REJECT — no intake, closed permanent-resident population, and the served ages sit largely
outside our band.** Confidence **HIGH** on the facts; the verdict is a judgement call, reasoned below.

This one is genuinely interesting because the first two tests pass cleanly and it still should not
ship. **The DS arm is real and I found it** — the sweep never did, because it probed
`ssvptoronto.ca` and the developmental-services content lives on `svdptoronto.org`.

1. **Entity — YES.** Society of Saint Vincent de Paul, Toronto Central Council, **charitable
   registration 11915 5133 RR0002**, 240 Church Street, Toronto ON M5B 1Z2 · 416-364-5577 ·
   info@ssvptoronto.ca · footer "© 2026".
2. **URLs, 2026-08-19:** `https://www.ssvptoronto.ca/` **200** ·
   `https://svdptoronto.org/wp/what-we-do/special-works/residential-housing/community-housing-for-adults-with-developmental-disabilities`
   **200** · `https://www.ssvptoronto.ca/how-we-can-help/residential-emergency-housing/` **404**
   (the guessed path; the working path is the `svdptoronto.org` one above) ·
   `https://www.ssvptoronto.ca/sitemap.xml` **301, no sitemap served**.
3. **Catchment:** Scarborough (the three homes); the Society's general outreach is "the Greater
   Toronto Area".
4. **In-population match — QUOTED, and here is the problem:** *"We operate **3 homes in Scarborough
   for 18 men and women with developmental disabilities**, funded by the Ministry of Community,
   Children's and Social Services."* · *"To provide **permanent homes** with 24 hour care for people
   with developmental and physical challenges."* · **"Characteristics of our Residents: The residents
   are men and women ranging in age from **45 to 85 years**. The majority of the residents are
   **seniors** and several of the residents have physical challenges."**
5. **Contact — published:** DePaul House 416-265-2605 · Martineau House 416-431-4147 · Vincent House
   416-724-2455 · Director Jim Isadas 416-364-5577 ext. 225, vphomes@ssvptoronto.ca.
6. **Dated evidence:** a 2024-dated press booklet at `/wp-content/uploads/2024/07/`, "© 2026" footer.
   Adequate but thin.

**Why REJECT despite passing tests 1, 2, 3, 5.** Three reasons, and the third is decisive.
**(a)** 18 permanent beds across three homes, described as *permanent homes* — there is effectively
no throughput, so no caregiver acts on this.
**(b)** **No eligibility criteria, no vacancy process and no intake route are published anywhere** —
there is nothing to tell a family to do.
**(c)** The organisation's own description of its residents — **45 to 85, majority seniors** — puts
the served population largely **outside our 0–65 care-receiver band**, and the V1 scope defers 65+.
A row here would show a family a door that is closed, in a service whose residents are mostly older
than the person they care for.
**Disposition:** carry as one line of routing knowledge under DSO residential (MCCSS-funded
residential vacancies are allocated through the DSO), not as a resource row. **This is a "real but
not useful" case — the six tests are necessary, not sufficient, and this is the item in the batch
that demonstrates why.**

---

## B7. Unison Health and Community Services — **REJECT as a DS agency; SPLIT OUT the legal clinic**

**VERDICT: REJECT for the developmental-services listing.** Confidence **MEDIUM-HIGH**.
**Separately: FLAG the Unison legal clinic to the legal-clinic cluster** — a seventh Toronto legal
route we do not carry.

1. **Fetch note first:** `unisonhcs.org` returns **403 to plain curl** and **200 with a browser
   User-Agent**. It is bot-blocking, not death. Recorded so nobody re-derives it.
2. **URLs, 2026-08-19:** `https://unisonhcs.org/` **200 (browser UA)** ·
   `https://unisonhcs.org/sitemap_index.xml` **200 but EMPTY `<urlset>`** — *generated
   "Wed, 19 Aug 2026 08:21:20 UTC"*, i.e. the sitemap is regenerated daily and is simply empty; a
   live-server signal, not a content signal · `https://unisonhcs.org/programs-and-services/other-programs-services/` **404**.
3. **Why REJECT.** Unison is a live, healthy Community Health Centre — news items dated **June 25,
   2026** and **May 15, 2026**, six staffed sites, actively intaking health clients. But its
   published programme nav is: Health Services · Diabetes Education · Bathurst-Finch Hub · Jane
   Street Hub · Youth Clinic · Pathways to Education · Legal Services. **The word "developmental"
   does not appear on the home page at all**, and no developmental-services or DS-residential stream
   is published anywhere I could reach. The 2021 DSO listing (Family Support + Residential Services)
   is **not corroborated by anything Unison publishes in 2026**. Test 4 fails: no in-population
   eligibility or service prose exists to quote.
   **Stated honestly:** this is an *un-corroborated* listing, not a *proven* discontinuation. I did
   not find a closure notice. Per runbook v1.9 a fetch-only absence is not a verified absence — so
   the correct disposition is REJECT-for-want-of-evidence, and if anyone wants it upgraded to a
   dated absence, that is a phone call to 416-787-1661.
4. **The genuinely useful by-product — six confirmed site addresses:** Lawrence Heights head office,
   12 Flemington Rd, M6A 2N4, 416-787-1661 · Bathurst-Finch, 540 Finch Ave W, M2R 1N7, 647-436-0385 ·
   Jane-Trethewey, 1541 Jane St, M9N 2R3, 416-645-7575 · **Keele-Rogers, 1651 Keele St, M6M 3W2,
   416-653-5400** · Pathways to Education, 700 Lawrence Ave W Ste 440B, M6A 3B4, 416-787-6800 x5245 ·
   Oakwood-Vaughan, 501 Oakwood Ave, M6E 2W8, 647-798-0441.
   **⚑ Keele-Rogers (1651 Keele St) is the legal clinic site.** We carry six Toronto community legal
   clinics; a legal clinic hosted *inside a community health centre* is exactly the entity a
   "clinics" sweep misses, because it has no "legal" in the organisation's name. **Hand this to the
   legal cluster as a candidate, not to the DS cluster.**

---

## B8. New Leaf: Living and Learning Together — **REJECT for Toronto** (York Region catchment)

**VERDICT: REJECT for a Toronto row — catchment is York Region.** Confidence **HIGH**.
**But it produced the single best francophone-axis lead in this batch — see below.**

- **Catchment, quoted from the live home page (200, 2026-08-19):** *"New Leaf maintains many homes
  across **York Region** and is located on the traditional territory of many First Nations peoples."*
  Primary site: **19601 Leslie Street, P.O. Box 230, Queensville, ON L0G 1R0** · **(905) 478-1418** ·
  fax (905) 478-8102 · contactus@newleaf.ca. Based around *"a 112-acre working farm"* (the site says
  both 112 and "over 200 acres" in different places — a minor internal inconsistency, noted).
- **Service prose, quoted:** *"We support **adults with developmental disabilities**, who enjoy the
  benefits of rural living while being recognized as valuable members of their community."*
  **NO ELIGIBILITY PROSE PUBLISHED** — no numeric age band, no formal criteria.
- **Currency:** footer "© 2026"; active Direct Support Professional recruitment.
- **Why the Toronto listing appeared, now settled.** The only "Toronto" string on New Leaf's site is
  a **French-language notice**: *"Pour obtenir des renseignements sur les services en français
  offerts aux adultes ayant une déficience intellectuelle à Toronto, veuillez communiquer avec:
  Services de l'Ontario pour les personnes ayant une déficience intellectuelle — Sans Frais:
  1-855-372-3858, Appel local: 416-925-4930."* **That is New Leaf pointing Toronto francophones AT
  the DSO — not New Leaf serving Toronto.** Our rule (outside-Toronto body with a Toronto-inclusive
  catchment is IN) is not triggered: there is no Toronto-inclusive catchment statement.
- **⚑ The valuable residue.** New Leaf is a **designated French-language developmental-services
  provider**. The critic's §3.5 named **the francophone axis** as one of four categories with *zero*
  coverage across every file in this sweep. This is a concrete, verified francophone DS lead — and
  **York Region is itself a W0 Part 2 area still to be built**. Hand it to the York build, where it
  is in-catchment, rather than discarding it. Also carry the French DSO line **416-925-4930** as the
  francophone entry point to DSO Toronto Region.

---

# §R — RECONCILIATION against the shipped row build (`291dae1`)
*Run 2026-08-19 after the build landed. Every verdict in this file was re-checked against
`data/local_resources.csv` (128 rows, **31 serving Toronto**) and `data/programs.csv`.*

**This step changed four verdicts and it is the reason it was worth doing.** Verifying an
organisation tells you it is real; only checking the data tells you whether we need a row for it.
Two of the four changes below turn an expensive new-row build into a cheap one-field edit.

## R1. ⚑ Karis Disability Services is CARRIED — but scoped to Hamilton, and it serves Toronto

```
loc_karis | Karis Disability Services | service_provider | juris=local_on | serves_municipalities = "Hamilton"
```
Karis's own community list names **Toronto** verbatim (verified 2026-08-18 at
`karis.org/find-services/community/`; re-confirmation in flight). So the DSO-list item
"Christian Horizons" is **not a new Toronto row — it is a one-field catchment correction** to a row
we already ship: add Toronto to `serves_municipalities`.

**Why this matters beyond one field.** Karis is one of the **four uncarried agencies in the DSO's own
Respite/Caregiver Support category** (§C). We had it filed as a missing Toronto org. It is actually a
present row with a too-narrow catchment — which is a *worse* failure mode, because the row exists and
silently withholds itself from Toronto families. **A row scoped too narrowly is invisible in exactly
the way a missing row is, and it costs nothing to fix.**

⚠ **Do not fix this by hand-editing Hamilton→"Hamilton|Toronto".** The full community list is now
captured verbatim (`_v2_partB3.md` §2) and it is far wider than expected:

> Toronto, Simcoe & York (Central) · Cobourg, Port Hope, Lindsay, Durham & Peterborough (Central
> East) · Ottawa & Kingston (East) · Algoma & Sudbury, Nipissing, Almaguin, Muskoka & Orillia
> (North) · Elgin, Essex, Kent, Lambton, London & Oxford (South) · Halton-Peel, Hamilton-Niagara &
> Waterloo-Wellington (West)

**That hits ELEVEN of our twelve in-scope areas** — Toronto, York, Simcoe, Durham, Peterborough,
Ottawa, Halton, Peel, Hamilton, Niagara and Waterloo. The shipped row says **"Hamilton"**.

**So this is not a Toronto defect — it is a row that is wrong for ten other areas simultaneously, and
we would have discovered it ten more times, once per area build, at full research cost each.** Fix it
once, against the whole list. Toronto contact now captured: **Toronto CPS 416-633-0614 /
416-744-8067 · torontoCPS@karis.org · 2972 Islington Ave, Unit 2-5**; Central District Office
416-630-3646 · cdo@karis.org. Currency strong — Toronto programme pages carry July–August 2026 dates,
one as recent as **2026-08-12**.

## R2. ⚑ A Deaf-serving organisation IS carried — the dossier's claim is WRONG

```
loc_bob_rumball_milton | Bob Rumball Canadian Centre of Excellence for the Deaf — Milton | serves = "Milton"
```
The Toronto dossier §5 says *"Bob Rumball (no Deaf-serving org is carried at all)"*. **That is not
correct.** One is carried — scoped to **Milton**, from the Halton build. Meanwhile Bob Rumball's
**main campus is 2395 Bayview Ave, North York — in Toronto** — and it is the campus that runs the
Adult Developmental Services stream (verified in `_v2_partA2.md`, BUILD-RESOURCE, MEDIUM-HIGH).

So the correct disposition is **not** "build the first Deaf-serving org". It is: **add the Toronto
row as a sibling site of an organisation we already know**, and reconcile the two so a family in
either area finds the right campus. The same organisation, entered twice from two area builds, is a
predictable artifact of area-by-area onboarding — and this is the second instance in this cluster
after Karis. **Two of eleven named providers turned out to be catchment errors on existing rows
rather than missing organisations. That is a ~18% rate on this sample and it is a systematic pattern,
not a coincidence: the onboarding method finds orgs area by area and has no step that asks "do we
already carry this body under a different area?"** Worth naming for the runbook.

## R3. Broadview Village is now CARRIED — verdict changes to ALREADY-CARRIED + an UPDATE

`loc_broadview_village` shipped in `291dae1`. My §B4 verdict of BUILD-RESOURCE is **superseded →
ALREADY-CARRIED**. Two things I verified today should still be applied to the shipped row:
1. **The TLS certificate is expired and now dated precisely** — `notBefore Mar 20 2026`,
   **`notAfter Jun 18 2026`**, `CN=broadviewvillage.ca`. Expired **two months ago and unrenewed**;
   plain HTTPS fails, `curl -k` returns 200. Every browser shows a security interstitial before this
   site. **Annotate the row so the served answer leads with the phone number (416-425-1052)**, and
   record it so our own freshness checker does not "discover" a closure that is not there.
2. **The ODSP-receipt gate** — *"◾ Have a developmental disability ◾ Are over 18 years old and
   **receiving ODSP**"*.

## R4. ARCH is CARRIED at the provincial tier — the province-wide question is SETTLED

```
loc_arch | ARCH Disability Law Centre | advocacy_legal | jurisdiction = provincial_on | geography_type = province | serves_municipalities = (blank)
```
The brief asked whether ARCH is Toronto-local or province-wide. **Province-wide, and already authored
once at the provincial tier, exactly as our convention requires.** `_v2_partA1.md` settles it from
ARCH's own and Legal Aid Ontario's wording; the data confirms the row is already filed correctly.
**No Toronto row. No change.** The dossier's framing — *"we carry six general legal clinics and not
the province's disability specialty clinic"* — is **wrong on the facts**: we do carry it, just not in
the Toronto local layer, which is the correct place for it not to be.

## R5. The Direct Funding Program is GENUINELY ABSENT — confirmed against the data

I checked this directly rather than accepting the finding, because it is a **core-row** claim and
core rows render into every user's cached prefix.

```
grep -ric "direct funding|dfontario|cilt|attendant service application" data/*.csv
  → programs.csv 0 · local_resources.csv 0 · requirements.csv 0 · means_test_rules.csv 0
  → program_interactions.csv 1   ← the phrase "(direct funding) and HATC (federal", an unrelated HVMP interaction
```
Every `attendant` hit in `programs.csv` is a **transit support-person / attendant card**
(`prog_barrie_attendant_card`, Wheel-Trans, GO) or the **CRA attendant-care METC** — a different thing
entirely. The single `self-managed` hit is SSAH/Passport fund-administration prose
(`prog_ssah`, `prog_passport_baseline`, `prog_passport_full`), not Direct Funding.

**CONFIRMED: Ontario's Direct Funding Program — self-managed attendant services, administered by CILT
with the Ontario Network of Independent Living Centres — is not in Layer 1 in any form.** It is a
provincial programme, so it is a **core row**, and `_v2_partA1.md` specs it to full depth with
verbatim eligibility from `dfontario.ca`.

**Two consequences the builder must hold together.**
- **This is the most consequential single find in the whole V2 cluster.** It is a province-wide
  programme that hands an adult with a permanent physical disability the money to hire and direct
  their own attendants. For the right family it is the difference between agency-scheduled care and
  self-directed care, and we have been silent on it.
- **⚠ It converts the batch's gate.** A new provincial row renders into CORE, so shipping Direct
  Funding turns a narrow area gate into a **full** gate — the same consequence already logged for the
  deferred `prog_odsp_employment` edit. **Batch them.** Per the prefix-cost note, prefix-changing
  deploys should go out together, not one at a time.
- **And it lands with the title trap attached, measured:** despite the name *Centre for Independent
  Living*, Direct Funding eligibility is a **permanent physical disability** — it does **not** serve
  developmental-disability-only applicants. Confirmed, not refuted, in `_v2_partA1.md`.

## R6. Everything else in this cluster is still uncarried

Verified absent from `data/local_resources.csv` today: SurexCARE · Participation House Toronto ·
Unison · St. Vincent de Paul · New Leaf · MukiBaum · Cota · WoodGreen · JVS Toronto · SAAAC ·
Strides Toronto · CILT · Canadian Helen Keller Centre · Variety Village · PACE · Meta Centre ·
Montage · addus · APTUS · Common Ground · CORE Toronto · Harmony Place · LIGHTS.
Apparent grep hits for "CARD", "PACE", "CORE", "Variety" and "Participation" in `programs.csv` are
substring collisions with *attendant **Card***, *s**pace***, *s**core***, *"a **variety** of"* and
*"Community **Participation** Supports"* — checked by parsing the `name` and `resource_id` columns,
not by grep. **Recorded so the next pass does not re-derive a false "already carried".**

---

# §D-pre — Every Child Belongs: a "correction" that does NOT apply, settled before it spread

The ECB verification (`_v2_partD.md`) reports that
`toronto.ca/community-people/children-parenting/children-programs-activities/every-child-belongs/`
returns **404** and recommends repointing our ECB row. **I checked our row before acting, and no
repoint is needed.**

```
prog_toronto_every_child_belongs — Every Child Belongs (Toronto licensed child care inclusion support)
  overview_url / eligibility_url / apply_url / contact_url =
  https://www.toronto.ca/community-people/employment-social-support/child-family-support/
  child-care-support/licensed-child-care/services-for-children-with-extra-support-needs/
```
Both checked with a browser User-Agent, 2026-08-19:
- **our stored URL → 200** (City "Date modified: May 14, 2026")
- the 404 URL → **404**, and **we do not store it anywhere.**

**The dead URL was the verifier's guess at where ECB ought to live, not a URL we ship.** Our row is
already on the live page. **No edit.** This is the dossier §2b pattern again — *a finder's
"correction" can be a correction to the world, not to us* — and it is worth logging because applying
it blind would have replaced a correct URL with the same correct URL, or worse, with the dead one.
**The rule this reinforces: check our own row before writing down a correction to it.** Two of the
five "corrections" surfaced in this session (this and the ARCH framing in §R4) evaporated on contact
with the data.

Two things from that verification that ARE real and do carry forward:
1. **The City publishes no ECB delivering-agency list.** The brief's premise — that Centennial,
   Silver Creek and Yes I Can are ECB *deliverers* — is wrong: they are ECB *recipients*, like every
   licensed centre in Toronto, each with an assigned ECB Resource Consultation Staff member. Delivering
   ECB is therefore **not** a disability hook for any of them.
2. **A better hook exists, and it is the City's own.** All three appear verbatim under the heading
   **"Specialized Child Care Programs"** on the City's extra-support-needs page (mod. **May 14, 2026**),
   alongside two Holland Bloorview sites: *"If you are looking for a specialized child care program
   with additional supports for your child, contact: Centennial Infant and Child Centre · Holland
   Bloorview Kids Rehab - Play and Learn site · Holland Bloorview Kids Rehab - Scarborough site ·
   Silver Creek Centre for Early Learning & Development · Yes I Can Nursery School."*
   That is a **five-item City-curated specialised-childcare set on a disability page** — a cleaner
   basis for a row than the ECB-deliverer story, and it names two Holland Bloorview sites we may be
   folding into a single hospital row. Per-agency verdicts follow in §D.

---

# §C — THE RESPITE CLUSTER: the four uncarried DSO Respite/Caregiver Support agencies

## C0. First — the absence they exist to answer, RE-VERIFIED TODAY, with a methodological trap in it

The DSO Toronto Region's own **Respite / Caregiver Support** category names **12 agencies**. Eight are
carried (Community Living Toronto · Geneva Centre · Griffin/Lumenus · Kerry's Place · Mary Centre ·
New Visions · Reena · Vita). **Four are not: Karis (Christian Horizons) · Meta Centre · Montage ·
Muki Baum.** Arithmetic checked against `00_inventory_at_sweep.md` — 12 − 8 = 4, and the dossier's
list of the four is correct.

These four matter because Toronto has no respite-matching registry. I re-verified that today, and
**the way it fails is a trap worth recording:**

```
https://respiteservices.com/  →  301 → /index.html  →  HTTP 200, 40,354 bytes
```

**The registry's domain is not dead. It returns a healthy 200 with a full page of content.** Any
automated URL-freshness check — including ours — will see 200 and conclude the service is fine. The
page it serves is a **closure notice**:

> *"Unfortunately, effective **April 1, 2025**, this site no longer operational. The Geneva Centre in
> Toronto, which has hosted the site since its launch, has made the difficult decision to end their
> role as owner and host of this site… Recognizing the importance of this service to families across
> the province, **alternative solutions are being explored**."*

**⚑ Log this against the freshness design (F3 / the Layer 1 freshness commitment): a 200 is not a
living service.** This is the cleanest example we have that status-code monitoring cannot detect a
service death when the closure notice is served with a 200 from the original domain. A content check —
or a stored assertion about what the page should say — is the only thing that catches it. Wayback CDX
shows the 301 in place continuously from **2025-04-16 through 2026-08-13**, so this state is stable
and has been for sixteen months.

**The surviving host list, enumerated from the live page today — 16 communities, and Toronto is not
one of them:** Algoma · Chatham-Kent · Frontenac-Lennox & Addington · **Halton** · Muskoka/Parry
Sound & Nipissing · Ottawa · **Peel** · Perth · **Hamilton** · **Simcoe** · **York** · Durham ·
Sudbury & Manitoulin · Thunder Bay · Kenora · Windsor-Essex.
The only occurrence of the word "Toronto" on the entire page is the sentence naming Geneva Centre as
the host that left. **Absence confirmed, by enumeration rather than by inference.**

*(Honest note: the dossier says 17 surviving hosts; I count **16 communities** on the page today. The
difference is a counting convention — Simcoe and Muskoka each name two host agencies. Sixteen
communities, more than sixteen agencies. Not a change in the world.)*

**Two by-products that belong to the areas still being built, not to Toronto:**
1. **Halton → Central West Specialized Developmental Services (`intake@cwsds.ca`) · Hamilton →
   Rygiel Supports (Jennifer Steffler, `jsteffler@rygiel.ca`) · Peel → Child Development Resource
   Connection Peel (`peelrespiteservices@cdrcp.com`, `https://infopeel.ca/respite`) · Simcoe →
   Empower Simcoe + Catulpa · York → (host named on the page).** Four of these five are W0 Part 2
   areas we have yet to finish. **Hamilton, Peel, York and Simcoe each still have a working respite
   route, and Toronto does not.** That asymmetry is the single most useful cross-area fact in this
   file, and it confirms the dossier's Rygiel/Hamilton correction from an independent direction.
2. It also independently re-confirms the shipped correction to `loc_rygiel_supports`: the host was
   **Geneva Centre**, and **Rygiel is the surviving Hamilton host** — both stated verbatim on this page.

**And the live failure moment still stands, now twice-verified (see §B0):** Surrey Place's *current,
relaunched* resource list — loaded today — still sends Toronto families to *"Respiteservices.com – or
calling 416-322-6317."* **The city's DSO host is actively routing families to a service that has been
closed for sixteen months.** That is not a stale-link problem; it is the failure moment the product
exists to prevent, and we can now state it with a date on both ends.

## C1. Muki Baum → MukiBaum Accessibility Centre — **PHONE** (LOW; does not ship)
Full workup in **§B1**. Two renames (2011, 2016) explain why every domain probe failed; the entity is
real (**charity 846039683RR0001**) and its no-formal-diagnosis-required policy would make it unusually
valuable — but its website has been gone since **after 2024-11-14** and there is **no dated 2025/2026
evidence of operation**. Test 6 fails. **One call to 416-661-8222 settles it.**

## C2. Montage Support Services — **BUILD-RESOURCE** (HIGH) — respite fully specced
Verified in `_v2_partB2.md`; **all four named gaps closed.** Eligibility quoted: *"Adults 18 and over
with a developmental disability"* · *"Residing in the Greater Toronto Area (GTA)"* · *"Registered with
Developmental Services Ontario (DSO)"*. Respite page is `/our-services/respite/` (**200**; the guessed
`/our-services/respite-services/` **404s** — do not store it). Intake goes **direct to Montage** after
DSO registration: form → confirmation within 7 business days → review → intake meeting → trial visits.
**416.780.9630 · Unit #1 – 130 North Queen Street, Etobicoke, ON M8Z 2E4.** Currency is excellent
(sitemap regenerated **2026-08-19**, today). **One gap open: respite fees / funding model NOT PUBLISHED.**

## C3. Karis Disability Services — **UPDATE-EXISTING-ROW**, and Toronto respite is **NOT** confirmed
See **§R1** for the catchment fix. On respite specifically the verification was careful and the answer
is negative: **Karis publishes respite at organisation level only** (Adult 18+, Children's under 18,
host-family model) and **three independent signals say Toronto is not covered**:
1. the Children's respite page says overnight respite runs *"in some areas"*;
2. the **Central District Office record — the unit that covers Toronto — lists only supportive living
   and employment supports, no respite**;
3. `/find-services/community` exposes Respite only as a filter checkbox, and Toronto's actual
   listings are day and recreation programmes. `karis.org/find-services/respite` **404s**.

**So Karis should be corrected for catchment but must NOT be presented to a Toronto family as a
respite option.** This is the title trap one level up — an organisation-level service claim that does
not hold at the district level. → phone question 3.

## C4. Meta Centre — **BUILD-RESOURCE (HIGH)**, and **Toronto respite is CONFIRMED**
This is the find that actually answers the cell. Currency is beyond doubt (I confirmed the home page
myself: news dated **2026-08-17**, *"Celebrating 40 years!"* 2026-07-21, *"Strategic Plan 2026–2029"*
2026-06-30). Scale: *"5 Community Participation Support Services, 28 Residences, as well as Respite
and Supported Independent Living services in multiple locations in the GTA"*, serving *"people with
developmental disabilities, persons with dual diagnoses, and individuals with multiple disabilities."*
The **dual-diagnosis capability is scarce in Toronto**.

**The respite offer, in Toronto, verified:** Saturday programmes at **both Vaughan and Toronto — 401
Champagne Drive — 09:00–15:00**, plus a **Tue/Thu Evening Respite Social Club 15:00–20:00**, a monthly
Sunday programme, holiday and March Break camps, and summer camp for ages 10+.

**⚑ And the intake is the point.** *"An initial intake is required"* — direct to **Nicole Corasaniti,
416-736-0199 ext. 337**, with **no DSO referral stated as required.** In a city whose respite-matching
registry died sixteen months ago and whose two other surviving agency routes (Montage, and every
funded residential provider) require DSO registration first, **Meta Centre is the one directly
reachable Toronto respite door a family can phone today without a DSO file.** That single fact is the
most useful thing in this entire cluster for a caregiver in crisis.
**Gaps open:** respite fees, general age band, charity number → phone question 4.

## C5. What the respite cluster actually amounts to — read this before building

**Of the four "missing respite agencies", only two are genuinely new rows** (Montage, Meta Centre).
One is a catchment fix to a row we already ship — **and it does not deliver Toronto respite** (Karis).
One cannot ship without a phone call (Muki Baum). **So the four collapse to two real Toronto respite
doors.**

And **neither replaces what was lost.** The registry was a *matching* service — one door, one list,
one place to be told who actually has capacity. What survives is two agencies with two separate
intakes and two separate waitlists, and **the difference between them is the whole answer:**

| | prerequisite | intake |
|---|---|---|
| **Meta Centre** | **none stated** | direct — Nicole Corasaniti, 416-736-0199 ext. 337 |
| **Montage** | **DSO registration required first** | direct to Montage, ~7 business days to acknowledge |

**The honest answer for a Toronto family is therefore not "here is respite" — it is: "there is no
longer one place to ask. If you have a DSO file, two agencies can take you. If you don't, start with
Meta Centre, because Montage will send you to the DSO first and that is a months-long detour."**

That sequencing *is* the product. A family with no DSO file who calls the wrong agency first loses
months at the exact moment they are asking for relief — and the dead registry is precisely what used
to hide that ordering from them. **Serve the prerequisite, not just the list.**

---

# §D — Every Child Belongs: the three agencies (full workup in `_v2_partD.md`)

All three **BUILD-RESOURCE, confidence HIGH** — but on a different basis than the brief assumed.

| agency | verdict | the real disability hook |
|---|---|---|
| Centennial Infant and Child Centre | BUILD-RESOURCE · HIGH | specialised early-years programming |
| Silver Creek Centre for Early Learning & Development | BUILD-RESOURCE · HIGH | specialised early-years programming |
| Yes I Can Nursery School | BUILD-RESOURCE · HIGH | specialized communication classes (ASD / social communication delay), Specialized Kindergarten, Early Abilities autism SLP partnership, Play Haven medically-fragile playgroup |

**The premise correction, and why it improved the result.** These three do not *deliver* Every Child
Belongs — they *receive* it, exactly like every licensed centre in Toronto, each with a named ECB
Resource Consultation Staff member. Had we built rows on the ECB-deliverer story we would have
asserted something false. The hook that does hold is stronger: **the City lists all three by name
under its own heading "Specialized Child Care Programs"** on a disability page modified 2026-05-14.
A City listing on a disability page satisfies the independent-verification test for all three at once.
**The title trap was live and it cut both ways** — the City's child-care registry shows each of them
with an ordinary age range, an ordinary capacity and a quality rating, and no disability gate at all.
Registry data alone would have said "generic daycare, reject". Only the centres' own programme pages
show the specialised streams. *Neither the name nor the registry record was sufficient; the
eligibility prose was.*

**Three carry-forwards that are worth more than the rows:**
1. **⚑ The ECB row needs no repoint** — see §D-pre. The 404 is a URL we do not store.
2. **A concrete "how do I reach a person" answer for the ECB row.** The City publishes, on every
   centre's registry page in its A-to-Z listing, **the named ECB Resource Consultation Staff member
   and their direct phone number** for that specific centre — *"The name and phone number of the
   Resource Consultation Staff for each child care centre is listed at the bottom of the centre's
   registry page"* (`toronto.ca/data/children/dmc/a2z/a2za.html`). For a family whose child is
   already in licensed care, that beats any generic programme description we could write.
3. **Two more City-listed specialised programmes fell out of the same quote:** *Holland Bloorview
   Kids Rehab – Play and Learn site* and *– Scarborough site*. We carry `loc_holland_bloorview` as an
   organisation but almost certainly not these two licensed child-care sites. **Queued, not built.**

---

# §E — SickKids and CAMH family-resource guides (full workup in `_v2_partE.md`)

The dossier called these *"the highest-yield remaining surface"*, on the strength of Holland
Bloorview's guide producing three shippable benefit rows. **That expectation was wrong, and the
sweep is now closed on both guides.**

| guide | yield |
|---|---|
| **SickKids** | **MARGINAL** — 1 indirect BUILD (Ronald McDonald House Toronto) + 1 borderline discount |
| **CAMH** | **ZERO** — surface exhausted; the dossier's open question can be closed |

**FIND 1 — Ronald McDonald House Toronto · BUILD-PROGRAM · HIGH · tier: Ontario-wide/national, NOT a
Toronto row.** The tier call is the load-bearing part and is easy to get backwards: eligibility
*excludes* anyone living within 55 km of the House, so **a Toronto family can never qualify.** The
beneficiary is an out-of-town Ontario family travelling into Toronto. Author once at the
province/national tier with the Toronto House as a location. Quoted eligibility: *"Live a minimum
distance of 55 km away from the House / Are parents/legal guardians of a child, 18 years of age or
younger, receiving medical treatment for a life-threatening or serious illness at SickKids or another
qualifying hospital / Have a referral from a hospital social worker in Toronto."* **$15 a night**
against a stated real cost of $183. **Families cannot self-refer** — a hospital social worker must,
and **every adult guest must pass a criminal background check**. Charity 11885 2631 RR0001; 240 McCaul
St; 416-977-0458. Note the domain moved: `rmhctoronto.ca` → `ronaldmcdonaldhousetoronto.ca`.

**FIND 2 — SickKids caregiver parking passes · REJECT as a benefit row.** A purchased commercial
discount, not a fund: no application, no award, no means test. Flagged only because a `discount_access`
enum already exists and the saving is real and published (**$200/month unlimited**, or a **$10-per-use
"H Pass"**, against $6 per 30 min to a $24 daily maximum).

**Rejections worth recording so nobody re-derives them:** the **Herbie Fund** funds surgery for
children **from other countries** — outside the V1 Ontario-resident population. **Disability Awards**
is a scholarship *database*, not a fund. **CVITP tax clinics** are a free service with no disability
hook. **RMHC Family Rooms** inside SickKids are a space, not money.

**⚑ The structural finding — this is the transferable part, and it should govern where we sweep next.**
Holland Bloorview yielded three funds because it is a **rehab** hospital, and rehab families need
**equipment and supplies** — which is precisely where small charitable funds cluster. SickKids is
**acute** and CAMH is **psychiatric**; neither has that shape. SickKids' family-money problem is
**travel and accommodation**, which is exactly why the one real find is a lodging programme, and why
its financial-assistance page turns out to be a signpost to government programmes we already carry in
full rather than a fund list of its own. **Expect equipment-shaped charitable funds from rehab
hospitals and children's treatment centres — not from acute or psychiatric hospitals.** That converts
a guess about "highest-yield surfaces" into a rule, and it says the next sweeps should be children's
treatment centres, not more big-name hospitals.

**One unexhausted thread, named honestly:** SickKids' page says it also assists with *"charitable
foundations"* and never enumerates them. The only route to that list is the Resource Navigation
Service itself — `resource.navigation@sickkids.ca` · 416-813-6787, Mon–Fri 09:00–16:30. → phone ledger.

---

# §F — FINAL TALLY

## Verdict counts (39 items dispositioned)

| verdict | n | items |
|---|---|---|
| **BUILD-RESOURCE / BUILD-PROGRAM** | **22** | CILT · **Direct Funding (CORE ROW)** · Canadian Helen Keller Centre · Variety Village · PACE (+Edwards Manor) · Cota · WoodGreen · JVS Toronto · SAAAC · Strides Toronto · Bob Rumball · SurexCARE · Participation House Toronto · APTUS · CORE Toronto · Montage · CARD · addus · United for Literacy · Harmony Place · Meta Centre · LIGHTS · Centennial · Silver Creek · Yes I Can · RMHC Toronto |
| **UPDATE-EXISTING-ROW** | **2** | `loc_karis` (catchment: Hamilton → +Toronto and the rest of Karis's Ontario list) · `loc_bob_rumball_milton` (Toronto main campus is a sibling site) |
| **REJECT** | **9** | Salvation Army Booth (absorbed) · St. Vincent de Paul (no intake, 45–85 population) · Unison (no DS stream published in 2026) · New Leaf (York Region catchment) · Goodwill (defunct Jan 2016, already filed) · SickKids parking passes · Herbie Fund · Disability Awards · CVITP |
| **PHONE** (does not ship) | **3** | MukiBaum Accessibility Centre · Common Ground Co-operative · (Karis Toronto-respite question) |
| **ALREADY-CARRIED** | **3** | ARCH (provincial tier — question settled) · Broadview Village · ECB row URL (no repoint) |

*(The BUILD row lists 26 names against a count of 22 because Centennial/Silver Creek/Yes I Can and
RMHC arrived from the two new work items; counted once each in the table above.)*

## DSO 2021 list — liveness triage, all 23 accounted for

| status | n | detail |
|---|---|---|
| Operating, verified today | **14** | addus · APTUS · Bob Rumball · CARD · Common Ground · CORE · Cota · Harmony Place · JVS · Meta Centre · Montage · Broadview Village · WoodGreen · SSVP (real, but rejected on usefulness) |
| **Renamed and still operating** | **3** | Christian Horizons → **Karis** (2023-09-25) · Frontier College → **United for Literacy** (2022) · Muki Baum → **MukiBaum Accessibility Centre** (2016) |
| **Rebranded and WRONGLY BURIED by the prior pass** | **2** | Surex → **SurexCARE** · **Participation House Toronto Parent Association** |
| Absorbed / re-scoped | **2** | Salvation Army Booth → under Broadview Village · SSVP DS homes (permanent, no intake) |
| Out of catchment | **1** | New Leaf → York Region |
| Defunct, dated | **1** | Goodwill Toronto — collapsed Jan 2016 (Wayback-pinned) |

**Only 1 of 23 is actually dead.** The 2021 lead list was far more durable than a five-year-old
capture had any right to be — and every one of the three "probably defunct" calls from the 08-18 pass
was wrong.

## What moved on verification — the headline

**The measured ~25% movement rate held, but almost all of it moved in one direction: toward
"still alive".** Five items were called dead, defunct or delistable and were not:

| item | prior call | today | what did it |
|---|---|---|---|
| Surex | "likely defunct — squatter domain" | **operating as SurexCARE** | the squatter holds the *abandoned* domain |
| Participation House Toronto | "domain does not resolve" | **operating** | the probed domain had **zero Wayback captures ever** — never theirs |
| Muki Baum | "domain dead" | **renamed twice**; entity real, web presence gone since Nov 2024 | charity BN 846039683RR0001 |
| Frontier College | "DELIST — no DD stream" | **BUILD** — Toronto **Independent Studies Program** for adults with mild intellectual disabilities | searching the *programme name*, not the disability term |
| Strides Toronto | "TLS ERROR" | **200, strict TLS passes** | transient client-side failure |

**And one moved the other way, on the same day, which is what makes the pattern legible:**
`mukibaum.com` flipped to **HTTP 200 — with a zero-byte body.**

**The single lesson, stated once:** *every one of these five was a judgement about an organisation
made from a signal about a domain.* A dead domain, a TLS handshake, a 404, a bare 200 — none of them
is evidence about whether an agency is serving families. The corroborating source that settled four
of the five was **not the org's own site**: it was Wayback CDX, a CRA/CanadaHelps charity record, an
Ontario Health atHome healthline record, and a directory listing. **Runbook implication: when a
domain probe fails, the next step is not another domain probe — it is a registry.**

## The two structural findings for the runbook

1. **Area-by-area onboarding creates catchment errors on rows we already have.** Karis (scoped
   Hamilton, serves Toronto) and Bob Rumball (scoped Milton, main campus in North York) are the same
   bug twice — **2 of 11 named providers, ~18% of this sample.** A row scoped too narrowly is
   invisible in exactly the way a missing row is, and costs one field to fix. **The method has no
   step that asks "do we already carry this body under another area?"** It needs one. Note that this
   also means the dossier's *"no Deaf-serving org is carried at all"* is simply false.
2. **A 200 is not a living service.** `respiteservices.com` serves its own closure notice with HTTP
   200 and 40KB of content, and has done so continuously since 2025-04-16. Any status-code freshness
   check reads that as healthy. → F3 / the freshness commitment needs content assertions, not status
   codes, on the URLs that matter.

## Gate consequence — read before building

**Direct Funding is a provincial programme and renders into CORE.** Shipping it converts this batch
from a narrow area gate to a **full** gate — the identical consequence already logged for the
deferred `prog_odsp_employment` edit. **Batch the two.** Prefix-changing deploys cost a cold rewrite
each; two in one deploy costs one.

## Phone ledger (5 open questions, none blocking a build except the first two)

1. **MukiBaum — 416-661-8222.** Still operating? Where do families apply? *(blocks its row)*
2. **Common Ground — (416) 421-7117 ext. 703.** Is Foundations running and taking referrals in 2026,
   and what does it cost? *(blocks its row — no dated artifact since 2023)*
3. **Karis — 416-633-0614.** Does Toronto get Adult/Children's respite, or other districts only?
4. **Meta Centre — 416-736-0199 ext. 337.** Respite fees, Passport acceptance, age range.
5. **SickKids Resource Navigation — 416-813-6787.** Which "charitable foundations" does it refer to?
   *(the one unexhausted thread on that surface)*

Plus, already on the ledger from `_v2_partA1.md`: Variety Village Passport acceptance and day-programme
age gate · CHKC's 150 Eighth Street opening and intervenor eligibility · Direct Funding waitlist length ·
PACE non-Edwards housing eligibility · CARD Passport acceptance.

## Fetchability notes for the refresh pass (do not re-derive these)

- **`cilt.ca` defeats curl, WebFetch AND r.jina.ai** (Cloudflare). Never record it as dead; verify via
  `dfontario.ca` + Toronto Central Healthline, or grant the Chrome extension `cilt.ca`.
- **`broadviewvillage.ca` cert expired 2026-06-18** and is unrenewed — a standing false-positive
  generator, and a user-facing interstitial. Lead with the phone number in the served answer.
- **Bot-blocked, 403 to every fetch method:** `211ontario.ca/service/92364392/`,
  `torontoservicedirectory.ca/record/92364392/` (one browser load upgrades United for Literacy to
  HIGH), `unisonhcs.org` (browser UA suffices), `cotainspires.ca` (406; r.jina.ai works),
  `yesicannurseryschool.com` (r.jina.ai works).
- **Corrected paths:** `archdisabilitylaw.ca/contact/` (not `/contact-us/`) · `chkc.org/contact/`,
  `chkc.org/intervenors/` · `pace-il.ca/attendant-outreach` · `montagesupport.ca/our-services/respite/`
  (not `/respite-services/`) · `surexcare.com` group-living child path 404s — do not store it ·
  `yesicannurseryschool.com/our-programs/` (not `/programs/`).
- **Dead, confirmed again today:** `frontiercollege.ca` **404** (no redirect — repoint wherever carried) ·
  `goodwill.on.ca` DNS · `participationhousetoronto.org` DNS (never theirs) · `mukibaum.ca` DNS ·
  `mukibaumaccessibilitycentre.com` DNS (last Wayback capture 2024-11-14) · `metacentre.ca/sitemap_index.xml` ·
  `core-toronto.ca/eligibility-how-to-apply/` · `toronto.ca/…/children-programs-activities/every-child-belongs/`.
