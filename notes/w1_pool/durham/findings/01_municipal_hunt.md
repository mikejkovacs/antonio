# Durham — modality `01_municipal` — HUNT RECORD

Parent agent model: **Opus (claude-opus-5)**. Sweep date **2026-08-21**.
Division of labour: **I personally swept Ajax, Pickering and Whitby.** Two declared sub-agents,
one level deep, both **Opus (claude-opus-5)** named explicitly on the spawn, took the other five.

**I did NOT run out of WebSearch.** In fact I ran **zero** WebSearch calls in my own leg —
the entire parent sweep was done with `curl --compressed` + sitemap enumeration + raw-markup
re-reads + one `pypdf` extraction. That was deliberate: the ~200-call ceiling is per agent-tree
and shared with sub-agents, so the parent spent none of it.

---

## 1. Method, stated plainly

Every claim in `01_municipal.md` was taken from a **body I read as prose**, never from a status
code. The extraction chain was:

```
curl --compressed -sS -A "<full Chrome UA>" \
     -H 'Accept: text/html,application/xhtml+xml' \
     -H 'Accept-Language: en-CA,en;q=0.9' -L --max-time 40 <url>
   → local python HTML→text (strips script/style/noscript/svg/nav/header/footer,
     converts <br>/<li>/<tr>/<h*> to newlines, <td>/<th> to " | ", unescapes entities)
   → prose-length line filter (>55 chars, or contains "|", "$", a phone number, or "@")
     + de-duplication  ← this is what kills the repeated municipal site-nav
```

Where the filter risked losing a table or a short but load-bearing phrase, I went **back to the
raw HTML** and re-extracted `<table>` markup cell-by-cell. **I did this twice and it mattered
both times** — see §4.

---

## 2. Sitemap enumeration — the backbone, and the per-host quirks

| host | entry point | result |
|---|---|---|
| **ajax.ca** | `https://ajax.ca/sitemap_index.xml` → **200, 1,915 b, Yoast index** | `page-sitemap.xml` **149 URLs** + `az-services-sitemap.xml` **64 URLs** = **212 unique** |
| **www.ajax.ca** | `/sitemap.xml`, `/sitemap_index.xml`, `/wp-sitemap.xml` | **all 301** — the `www.` host redirects; use the bare host |
| **ajax.ca** | `/sitemap.xml`, `/wp-sitemap.xml` | **301** — only `sitemap_index.xml` resolves |
| **www.pickering.ca** | `/sitemap.xml` | **200, 162,368 b → 684 URLs** |
| **www.pickering.ca** | `/sitemap_index.xml`, `/wp-sitemap.xml` | **404 — but each returns a 49,222-byte body of full site chrome** ⚠ trap-5 instance |
| **www.whitby.ca** | `/sitemap.xml` | **200, 203,540 b → 847 URLs** |
| **www.whitby.ca** | `/sitemap_index.xml`, `/wp-sitemap.xml` | **404 with ~66,334-byte chrome bodies** ⚠ same trap |

**Ajax is WordPress/Yoast** (the index carries a `wordpress-seo` XSL stylesheet reference), so
`wp-json` was available as a fallback. **I never needed it** — direct fetches all succeeded.
**Pickering and Whitby are Govstack** (Pickering's footer: "Made with Govstack").

⚠ **The 404-with-a-full-page-body is live on both Govstack hosts.** A `sitemap_index.xml` probe
that returns ~49–66 KB looks like a successful read to any pipeline that checks size before
status. I recorded the status alongside the size for every probe for exactly this reason.

---

## 3. ⚠ METHOD CORRECTION TO PHASE A — ajax.ca does NOT 403 on deep paths

**Phase A recorded:** "`https://www.ajax.ca/` — plain curl **403 on deep paths and r.jina.ai
returns the same 403**; the root with full browser headers returns 200… `ajax.ca/sitemap.xml`
returned **0 `<loc>` entries** to me."

**What I measured:** every ajax.ca deep path I requested returned **HTTP 200 with full prose**,
using nothing more exotic than a complete browser header set on plain `curl`:

| URL | result |
|---|---|
| `/explore/parks-recreation/sports-recreation/recreation-financial-assistance/` | **200, 151,696 b** |
| `/explore/parks-recreation/sports-recreation/recreation-programs/inclusion-services/` | **200, 173,495 b** |
| `/life-in-ajax/getting-around/accessibility-mobility-services/` | **200, 174,989 b** |
| `/life-in-ajax/town-services/emergency-services-safety/fire-services/` | **200, 218,964 b** |
| `/wp-content/uploads/2026/03/Senior-Snow-Application-Form-2025-2026-Jan-1-2026.pdf` | **200, `application/pdf`, 310,905 b** |

**Diagnosis: ajax.ca filters on client fingerprint, not on path.** The fix is `-A <browser UA>`
plus `Accept` and `Accept-Language` headers — **not** a text proxy. This matters because
r.jina.ai *also* 403s here, so the Phase A route ("if curl fails, use r.jina.ai") has no
fallback left on this host and would have written the whole Ajax municipal layer off. Phase A's
sitemap result is also explained: `ajax.ca/sitemap.xml` **301s**; the live entry point is
`sitemap_index.xml`.

**Both sides are stated above** because this is a correction and a correction cannot be
evidenced from one side.

---

## 4. Where the raw-markup re-read changed the answer (twice)

1. **Pickering snow fee table.** My prose extractor rendered the table as an interleaved run —
   `$0.00 / Net Income – less than $90,997 / $114.00 + HST = $128.82 / …` — which reads as
   "$0 if your income is under $90,997." **Re-extracting the raw `<table>` cell-by-cell gave the
   real pairing:** `Receipt of Guaranteed Annual Income Supplement (GAINS) || $0.00`, then
   `Net Income – less than $90,997 || $114.00 + HST = $128.82`. Had I trusted the flattened
   text I would have published a wrong and very consequential fee. **This is the reason the
   $0-tier finding (GAINS is a 65+ benefit, so the disability stream cannot reach $0) exists at
   all.** The same re-read confirmed **"The program accommodates 750 qualified applicants"** and
   the exact lottery wording.
2. **Ajax's 50% disability proof list.** The prose filter dropped the short bullet lines. A raw
   keyword scan for `CPP` / `T4A` recovered: "Provide one of the following: … a recent **Drug
   Benefit Eligibility Card** · Screenshot of **CRA My Account** … · Approval letter from
   **Durham Region Social Services** · **CPP Disability Letter or T4A showing Disability
   Income**." The same scan established that Ajax's **34% stream publishes no income table** —
   I searched the raw `<table>` markup and there is none, so that gap is verified rather than
   assumed.

---

## 5. Every URL I loaded, with what it actually returned

**Whitby (whitby.ca)** — all **200 with real prose bodies** unless noted:
- `/explore-and-enjoy/parks-and-recreation/register-for-a-recreation-program/subsidized-programs/` (114,688 b) — Access Program, full LICO table
- `/explore-and-enjoy/parks-and-recreation/register-for-a-recreation-program/inclusion-services/` (111,085 b) — the richest single page in my leg
- `/services-and-payments/parking-roads-and-transportation/snow-and-windrow-clearing-services/` (118,630 b) — free windrow programme + 2026 dates
- `/services-and-payments/property-taxes/tax-rebate-and-relief-programs/` (106,811 b) — parent; thin
- `/…/tax-rebate-and-relief-programs/low-income-homeowner-with-disabilities/` (112,325 b) — ODSP rebate + deferral, **no closure notice**
- `/…/tax-rebate-and-relief-programs/low-income-seniors/` (113,445 b) — **carries the "currently closed" deferral notice**
- `/…/tax-rebate-and-relief-programs/sickness-or-extreme-poverty/` (112,746 b) — s.357 / ARB route
- `/town-hall/accessibility/` (131,747 b) — free accessible parking, sensory-room pilot, grant streams, Circle Taxi
- `/community-and-people/community-supports/` (120,687 b) — food/homelessness; **Community Care Durham** and **Brain Injury Association of Durham** named
- `/media-manager/media-pages/policies/accessibility/a-020-accessibility-improvement-grant-policy/` (70,388 b) — organisation-facing grant
- `/services-and-payments/fire-and-emergency-services/fire-safety/` (161,826 b) — **no registry**
- `/services-and-payments/water-services/` (105,111 b) — **no relief content of any kind**
- `/explore-and-enjoy/parks-and-recreation/camps-and-playground-program/` (138,833 b) — **camps@whitby.ca**, 2-week cap confirmed, $44.85/wk extended care

**Pickering (pickering.ca)** — all **200 with real prose bodies**:
- `/parks-recreation-culture/recreation-programs/financial-assistance/` (94,752 b) — **no rate published**
- `/parks-recreation-culture/recreation-programs/program-registration/` (116,733 b) — **the 50% disability fee reduction lives HERE**
- `/parks-recreation-culture/recreation-programs/camps/` (158,674 b) — 1:1 inclusion support, toileting rule, **Youth Exceptionalities Camp 13–23**
- `/property-roads-safety/parking-roads-and-driveways/snow-removal-and-clearing/seniors-and-persons-with-disabilities-snow-clearing/` (97,447 b) — full fee table, 750 cap
- `/property-roads-safety/property-taxes/tax-deferrals-grants-and-rebates/` (106,585 b) — $620 grant, co-ownership rules, **s.319** deferral
- `/council-city-administration/accessibility/` (124,673 b) — Sunflower, AAC, aquatics equipment
- `/property-roads-safety/fire-services/home-fire-and-safety-information/` (116,146 b) — **no registry**
- `/parks-recreation-culture/chestnut-hill-developments-recreation-complex/memberships/` (135,295 b) — scanned, nothing disability-specific surfaced

**Ajax (ajax.ca)** — all **200 with real prose bodies**:
- `/explore/parks-recreation/sports-recreation/recreation-financial-assistance/` (151,696 b)
- `/explore/parks-recreation/sports-recreation/recreation-programs/inclusion-services/` (173,495 b) — inclusion + **adapted equipment loan** + multisensory + sledge hockey
- `/life-in-ajax/getting-around/accessibility-mobility-services/` (174,989 b) — Sunflower, PECS boards, library assistive tech, snow programme pointer
- `/life-in-ajax/town-services/emergency-services-safety/fire-services/` (218,964 b) — **no registry**
- `/wp-content/uploads/2026/03/Senior-Snow-Application-Form-2025-2026-Jan-1-2026.pdf` — **200, 310,905 b, 4 pages**, extracted with `pypdf`; **this is where the unpublished fee was**

**PDF links harvested from ajax.ca raw HTML** (all live, all dated — used as currency evidence):
`2026-Multi-Year-Accessibility-Plan-Mission-Inclusion.pdf` · `Appendix-A-2024-Mission-Inclusion-Plan-Status-Update.pdf` · `Updated-2025-Provincial-Accessibility-Compliance-Report-1.pdf` · `2022-Post-Election-Accessibility-Report-Remediated-10-02-2025.pdf` · `Lets-Communicate-Picture-Communication-Symbols-Signage-with-QR-code.pdf` · `RespectTheSpace-Brochure-2022.pdf`

---

## 6. What blocked me, and what did not

- **Nothing blocked me on any of the three hosts.** No 403, no Cloudflare interstitial, no
  zero-byte body, no gzip-binary failure. `--compressed` was used on every call as a matter of
  course.
- **The only 404s I hit were the two Govstack sitemap-index guesses**, and both returned
  full-chrome bodies (documented in §2).
- **I did not use `r.jina.ai` at all** — it was unnecessary, and on ajax.ca it is known to 403.
- **I did not use any municipal `/search/?q=` endpoint.** The brief records these return
  HTTP 200 with JS-only navigation chrome on whitby.ca and pickering.ca; I took that as given
  and enumerated sitemaps instead rather than re-measuring a known trap.

---

## 7. Repo de-duplication checks (`grep -i … data/local_resources.csv data/programs.csv`)

| org | hits | disposition |
|---|---|---|
| Community Care Durham | **0** | new — cross-modality lead |
| Brain Injury Association | **1** | ⚠ **the hit is `loc_hbia, Hamilton Brain Injury Association`** — a different body. **Durham's is NOT carried.** |
| Autism Home Base | **0** | new — cross-modality lead |
| Circle Taxi | **0** | new — accessible taxi operator named by the Town of Whitby |
| Grandview | **0** | new (Phase A already flags Grandview Kids) |
| Abilities Centre | **0** | new |
| Canopy Support | **0** | new (Phase A already flags it as Durham's Passport agency) |
| Feed the Need / John Howard | **0** | out of scope (no disability hook) |

**Timestamp guard on the negative claims:** `git log --oneline -3 -- data/local_resources.csv`
→ `268670f`, `8199bb6`, `5553ce9`. The file is actively maintained on this branch, so these
zero-hit results are current, not stale.

---

## 8. Verified absences — grain, method and source for each

1. **No municipal vulnerable-person / special-needs registry in Ajax, Pickering or Whitby.**
   *Grain:* the three municipal websites, **not** the Region and **not Durham Regional Police**.
   *Method:* full sitemap enumeration of all three hosts (212 / 684 / 847 URLs) searched for
   `vulnerable|registry|special-needs`, plus direct body reads of all three fire services'
   public safety pages keyword-scanned for `vulnerable|registry|special needs|disabilit|mobility|deaf`.
   *Result:* the only `registry` hits were Whitby's Heritage Registry and Pickering's Lobbyist
   Registry; the only `vulnerable` hit was "vulnerable sector check" in an Ajax job posting.
   ⚠ **DRPS is regional and was outside my grain — this absence must NOT be read as "Durham has
   no registry."** Flagged as a live regional-modality lead.
2. **No municipal water/utility relief in Ajax, Pickering or Whitby — because water is REGIONAL in Durham.**
   *Grain:* the three municipal websites. *Method:* sitemap search for `water|utility` plus a
   direct read of Whitby's Water Services page (200, 105,111 b, zero relief content). *Correct
   framing per the finder brief:* **this is a routing fact, not an absence of help** — the Region
   bills water and a regional programme may exist.
3. **Pickering publishes no rate on its Financial Assistance page.** *Grain:* that one page.
   *Method:* full body read (200, 94,752 b) — the quoted text is the page's complete content on
   value. ⚠ **But this is NOT "Pickering publishes no rate"** — see §9, the biggest single
   correction in this sweep.
4. **Ajax publishes no income table for its 34% recreation discount.** *Grain:* the Recreation
   Financial Assistance page. *Method:* body read **plus a raw `<table>` markup search that
   returned zero tables**.
5. **Ajax publishes no free municipal parking for accessible-permit holders** on its
   Accessibility & Mobility page — that page carries **enforcement** content only (330 tickets
   a year; $45–$60 sidewalk-blocking fines). *Grain:* that page. **Not verified absent** — the
   Ajax parking by-law was not read.

**Not asserted as absences** (recorded as *not found*, because the plausible hiding place was
not swept): accessibility renovation / ramp grants in Ajax and Pickering — neither municipality's
**Community Improvement Plan** by-laws were read, and a CIP accessibility stream is the most
likely location.

---

## 9. Corrections to Phase A — both sides quoted, per the brief

1. **⭐ Pickering's recreation rate IS published.** *Phase A:* "Pickering — ⚠ **Rate/amount not
   published anywhere**." *Source (pickering.ca Program Registration page):* "**Persons with
   disabilities and senior citizens (65+ years of age) are eligible for a 50% fee reduction**,
   except in programs specifically designed for these individuals." Phase A's claim was true of
   the *Financial Assistance* page and false of the *site*. **Closes Phase A open question #5.**
2. **⭐ Ajax's snow fee IS published — in the application PDF.** *Phase A:* "**Ajax's and Oshawa's
   snow-programme fees — neither is published.** Ajax's application PDF 404s and its host serves
   a Cloudflare interstitial to the text proxy." *Source:* the PDF loads at **HTTP 200,
   `application/pdf`, 310,905 bytes** with browser headers, and page 1 carries **Service Level 1
   $360.70 incl. HST** and **Service Level 2 $41.13 incl. HST**. **Closes Phase A open question #2
   for Ajax** (Oshawa is the sub-agent's).
3. **ajax.ca does not 403 on deep paths** — full detail in §3.
4. **Pickering's snow lottery is conditional, not automatic.** *Phase A:* "**Capped at 750
   applicants, electronic lottery if oversubscribed**." *Source:* "Apply any time - Applications
   will continue to be accepted **until all spots are full**" and "Qualified applications will be
   selected by the use of an electronic lottery system, **if applicable or necessary**." The
   750 cap is confirmed exactly; the lottery is a contingency layered on first-come intake.
5. **Whitby DOES publish a support-person free-admission line.** *Phase A:* "Ajax, Whitby,
   Pickering, Scugog, Uxbridge, Brock — **nothing published either way**." *Source (Whitby
   Inclusion Services):* "**The worker is admitted to the program free of charge.**" Scope-limited
   to a family-provided outside worker in a **registered program** — the drop-in/Access 2
   question stays open.
6. **Pickering's deferral is s.319 and Pickering runs 1:1 camp inclusion** — two facts Phase A
   did not carry, both first-party.

---

## 10. Contradictions found INSIDE a single municipality's own materials

These are findings in their own right — a family reading one page gets a different answer from
the same Town on another page. All are recorded with both sides in `01_municipal.md`.

| municipality | the contradiction |
|---|---|
| **Whitby** | The **deferral is "currently closed"** on the seniors page and **reads as open** on the disabilities page. The disabled resident's own page never mentions the closure. |
| **Whitby** | Snow programme deadline: **November 1, 2026** (snow page) vs **October 31** (accessibility page). |
| **Ajax** | The snow PDF **excludes rental tenants** on page 1 ("not to be used as a service to rental tenants") but its Release on page 3 binds "an **Owner (including a tenant)**". |
| **Ajax** | Snow service starts "**seven days**" (PDF p.1, web page) vs "**seven (7) business days**" (PDF p.2). |
| **Ajax** | Operations office hours **7:30 a.m.–4 p.m.** (web page) vs **8:00 a.m.–4 p.m.** (PDF). |
| **Pickering** | The **50% disability fee reduction** appears on Program Registration and is **absent from the Financial Assistance page** residents are directed to. |
| **Pickering** | The accessibility page implies **no 1:1 inclusion programme** ("all swim programs are fully integrated"); the camps page publishes a **full 1:1 inclusion programme**. |

---

## 11. The cross-municipal divergences worth carrying into the ledger

- **Camp inclusion week caps: Pickering 4 · Ajax 3 · Whitby 2.** Only Pickering has a fixed
  calendar deadline (**May 30, 2026**); Ajax and Whitby ration by availability at registration.
- **Toileting — the sharpest divergence found.** Pickering camp: "**Participants must be toilet
  trained, as we do not change diapers during camp.**" Whitby camp/programs: staff handle
  "**Toileting and changing diapers**," with "**two staff members present at all times**."
- **Snow-programme disability tests are NOT uniform.** Pickering names "**permanent physical or
  cognitive disability**"; **Whitby and Ajax both require *physical* inability certified by a
  doctor.** A care receiver with an intellectual or psychiatric disability may qualify in
  Pickering and not in Whitby or Ajax on the published wording.
- **Snow prices span an order of magnitude:** Whitby **free** · Ajax Level 2 **$41.13** ·
  Clarington **$105.99** (Phase A) · Pickering **$128.82–$240.69** · Ajax Level 1 **$360.70**.
- **Disability proof lists diverge sharply, and each reaches a different family:** Pickering
  accepts the **Disability Tax Credit form** (unique in Durham) · Ajax accepts **CPP-D letter,
  T4A disability income, Drug Benefit card or a Durham Social Services letter** · Whitby's tax
  rebate accepts **ODSP receipt only**.
- **Statutory hooks confirmed non-uniform:** Pickering deferral **s.319** · Whitby rebate by-law
  #7856-22 **s.365** · Whitby sickness/extreme poverty **s.357** · Oshawa **s.319** (Phase A).
- **Three separate Hidden Disabilities Sunflower adopters** in Durham — **DRT** (regional),
  **Ajax** (municipal, "the first municipality in Durham Region to adopt"), **Pickering**
  (municipal). Only Ajax is confirmed to hand out the physical pin/lanyard/wristband free.

---

## 12. Sub-agents — declared

**Two, one level deep, both spawned with `model: opus` named explicitly** (an unstated model is
inherited and would silently invalidate the arm). Neither was permitted to spawn its own.
**Both were briefed to write their files early and re-save** — I did not brief either of them out
of writing to disk, and I confirmed both files existed on disk during the run rather than relying
on their final messages.

1. **"Durham rural townships sweep"** — **Brock, Scugog, Uxbridge**. Asked for: each township
   swept separately; resolve Uxbridge's discretionary/unpublished recreation subsidy and Brock's
   seniors-only tax rebate; confirm the three "no snow programme" findings against the
   *universal-service* rule; establish per-township whether a support-person policy exists or is
   merely unpublished; plus adapted/inclusive recreation, camp subsidy, accessible parking,
   water/utility relief, building-accessibility and CIP grants, fire/DRPS vulnerable-person
   registries, and library home-delivery services. Output paths:
   `findings/01_municipal_rural_subagent.md` + `_hunt.md`.
2. **"Clarington and Oshawa sweep"** — asked for: Clarington's $300/$200 Fee Assistance credit,
   its Access 2 support-person policy and Inclusion Membership Discount, its $105.99 snow
   programme, and whether it administers the regional deferral or an s.357 route; Oshawa's RFAP,
   **R.A.M.P. modelled to full depth**, policy SRV-14-01, the $535 s.319 rebate, and above all
   **pricing Oshawa's unpublished snow fee** via the user-fee by-law, council reports, the
   application PDF or a Wayback capture from an open application window. Output paths:
   `findings/01_municipal_clarosh_subagent.md` + `_hunt.md`.

**Their returns are recorded in their own files and summarised at the end of `01_municipal.md`.**

---

## 13. Effort

- **My own tool calls: ≈30.** Roughly 20 `curl` invocations (most batching 3–5 URLs each,
  so ~45 distinct HTTP requests), 4 raw-markup/keyword re-read passes, 1 PDF download +
  `pypdf` extraction, 2 repo `grep` passes, and the file writes.
- **WebSearch calls by me: 0.** Direct URL probing, sitemap enumeration and raw-markup reads
  covered the whole parent leg.
- **I did not run out of search.**
