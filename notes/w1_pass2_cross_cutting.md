# W1 pass 2 — the findings that are not about one area

All five pass-2 finders returned. Registers went **986 → 1,367 rows**. Per-area detail is in each
`findings/15_pass2_*.md`; this file holds only what generalises, because those are the items that
will be wrong in the six ALREADY-COVERED areas too.

## 1. ⚠ A Layer 1 data defect: the $84/month guide-dog benefit

Niagara's finder measured that the guide-dog benefit is **mandatory in both the Ontario Works and
the ODSP regulations**. The project carries it as **a Toronto row, and not at all for ODSP**.

That is not a Niagara gap. It is a province-wide entitlement modelled as a municipal one, so it
is wrong for every area the project serves today. **Verify and re-scope before the wave ships**
— it belongs in core, not a slice.

## 2. Two pass-1 "verified absences" were REFUTED, both for the same reason

- **Waterloo's vulnerable-person registry.** Pass 1 read three own-site surfaces and 6,431
  sitemap URLs and concluded none exists. `vulnerablepersonsregistry.ca` is live, free, all-ages,
  and Waterloo Region is one of five partner communities. **It failed because the service is not
  published by the tier that runs it** — the regional police site still says nothing.
- **London's DTC/RDSP help.** Pass 1 read five *disability agencies* and concluded nobody helps
  with a T2201. **A T2201 is a tax instrument, so the body that helps is an anti-poverty
  agency**: LIFE\*SPIN publishes that its Community Advocate completes DTC applications and
  publishes an RDSP guidebook.

**The generalisable rule: an absence is only as good as the PROVIDER SET it was read against,
and the provider set is chosen by guessing who would run the thing.** Both pass-1 absences were
rigorously evidenced against a provider set that was simply the wrong one. Before writing an
absence, ask which *kind* of body delivers this — and check whether the answer is a kind you did
not look at. The runbook's absence bar covers depth; it does not yet cover this.

## 3. Currency traps, four new shapes

- **A live-looking page for a stopped service.** Patro d'Ottawa's own homepage says services were
  **suspended effective 2024-01-08**; an index record for it is stamped *"updated July 22, 2026"*.
- **A dead-looking site for a live organisation** — the mirror image, and the more dangerous one
  for an automated freshness pass. London's GOADogs has a 2007 footer, a mid-2000s CMS and its
  newest news item from April 2014 — and an events page listing an event six days before the
  sweep. **An automated freshness pass would have pruned a live body.**
- **Parked domains return HTTP 200.** Three in London alone (`jessicashouse.ca`,
  `goldenopportunity.ca`, `swomfrc.ca`). All 200s, all under 1 KB. **The tell is the byte count,
  not the status code.**
- **A live charity site serving injected spam.** `hivaidsconnection.ca` carries casino and
  essay-mill spam **inside its own service pages**. Quoting that charity verbatim would put the
  spam into Layer 1. Adds to [[legal-currency-vs-link-currency]]: a page can be live, correct
  in law, and still unsafe to quote.

## 4. A CDN block that lands hardest on the bodies we most need

Waterloo measured **one CDN 403ing four unrelated Ontario nonprofits with a byte-identical
15,482-byte body** — `vswr.ca`, `ofifc.org`, `epilepsysco.org`, plus Cloudflare on `wrfn.info`.
`epilepsysco.org` answered `curl` in the morning and blocked by the afternoon.

**It lands on exactly the stigmatised- and minority-serving bodies** — Indigenous, epilepsy,
victim services, family networks. That is a *systematic* recall bias, not scattered bad luck, and
it compounds the already-measured under-recall of the stigmatised classes by the indexes. A
browser clears it. **Any absence in those categories reached by fetch alone is not an absence.**

## 5. Two new zero-cost enumeration instruments

- **KEyON's Angular shell hides an open REST API** (Durham): `/api/regions/getregiondropdown`
  (28 regions) · `/api/site/getsitesformap` (325 EarlyON sites with address, phone, region) ·
  `/api/program/calendar-programs`. **This solves EarlyON currency for every Ontario area the
  project will ever onboard.** A bare call 500s — that means "real endpoint, wrong call", not
  "no endpoint". It appears to cap results, so paginate and check.
- **e-Laws REST** (Niagara) settled the francophone designation question in four calls at zero
  search cost. **O. Reg. 272/25: Port Colborne and Welland only**, and the FLSA's own Schedule
  was repealed 2026-01-01 — so any source citing the Schedule is stale. This is
  [[legal-currency-vs-link-currency]] arriving a second time in one day.

## 6. Catchment cannot be inferred from an address

**Community Support Connections' office is in Breslau (Woolwich) — a township it does not
serve.** Address-based catchment inference gets this exactly backwards. Related, from London:
**one charity split internally** — St. Joseph's Hospice's *residence* takes Middlesex, while its
home-visiting arm publishes *"if you're 18 or older and live in London."* Catchment is a
per-service fact, not a per-organisation one, and not a per-address one.

## 7. Two service-quality facts no fetch-only pass can reach

- **Waterloo's Victim Services excludes people in active mental-health crisis** from on-scene
  support — verbatim on its own site.
- **Epilepsy SCO states that calls and emails about intake "will NOT be responded to."** The
  phone number Layer 1 carries is the wrong route for every service a family wants.

Both are the kind of fact that makes an answer *useful rather than merely correct*, and both were
found by reading a provider's own words rather than an index record.
