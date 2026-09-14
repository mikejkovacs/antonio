# W1 — measured method findings, for ONE versioned runbook edit at close-out

Same pattern as `notes/w0p2_runbook_items.md` and `notes/w0p2b_runbook_items.md`: findings
accumulate here during the wave and land as a single runbook version bump at close-out, rather
than as a dozen in-flight edits nobody can review. **Every item names what was MEASURED.**

---

## 1. ⚠ The Ontario Health atHome postal router needs a FULL SIX-CHARACTER postal code

**Measured 2026-08-21, twice independently (orchestrator and the London Phase A agent).** A
bare FSA returns **HTTP 404 with a zero-length body** — which reads exactly like a dead
endpoint, and is not one.

```
curl -s 'https://hccss-prod-func.azurewebsites.net/api/FindMyRegion?postalCode=L3Z'      -> 404, empty
curl -s 'https://hccss-prod-func.azurewebsites.net/api/FindMyRegion?postalCode=L3Z2A7'   -> {"name":"Central",...}
```

R1's Burlington record quotes FSAs ("L7R and L7L both return…"), which is what sent this
session down that path first. **Runbook §4 Phase A: name the instrument, and say it needs a
full code taken from a page you actually loaded** — an invented code either 404s or lands
somewhere else, and the second is worse than no answer.

Related, and worth stating separately: **the router answers by POSTAL CODE, not by
municipality.** Adjala-Tosorontio returns three different regions across its own territory
(Central for Everett/Colgan/Loretto, Central West at Rosemont, North Simcoe Muskoka at Lisle).
Write the row to the populated core and SAY the edges differ, rather than asserting a clean
boundary the province does not have.

## 2. A FIFTH blocked-200 variant: 200-with-"Page not found" in the body

**Measured on `middlesex.ca`** (London Phase A). Menu paths return HTTP 200 carrying a "Page
not found" body. v1.14 lists four variants (navigation chrome only · Cloudflare interstitial ·
zero-byte body · raw `wp-json` shortcodes); this is the fifth and it is the one most likely to
be recorded as a verified absence, because the status says success and the body says the page
is gone rather than saying the *programme* is gone. **The workaround that worked: the site's
own sitemap.**

## 3. A 403 is not always a policy — but ⚠ THIS ITEM WAS PARTLY WRONG AND IS CORRECTED BELOW

**Measured: three agents in one tree derived three different wrong rules for london.ca's 403s
before one retested and found they clear on retry.** The standing rule ("a 403 on a gov host
is usually bot-blocking, not death") is right but incomplete: it does not distinguish a
*standing* block from *rate limiting*, and the difference decides whether you route around the
host or simply wait. **Retry once with a pause before concluding anything about a gov host's
403**, and record which of the two it was.

### ⚠ CORRECTION (2026-08-21, same day) — the `london.ca` half of this item is REFUTED

**Both sides quoted, as the rule requires.** This item said: *"london.ca 403s are transient
rate-limiting that clear on retry."* The London municipal finder tested it properly:
**15 controlled retries with pauses ALL 403'd, and a browser User-Agent returned 200
immediately.** Reproduced independently by its transport sub-agent.

So london.ca is **USER-AGENT GATED, not rate-limited**, and the "retry" advice was wrong —
worse than useless, because fifteen retries look like diligence and produce a confident false
absence. The original three agents who "derived three different wrong rules" included the one
whose rule this item recorded.

**What survives, and it is the more important half:** an intermittent block IS a real third
category — `ottawa.ca` genuinely behaves that way. What does not survive is *treating retry as
the diagnostic*. **The diagnostic is VARYING THE CLIENT** (item 30): default curl → curl with
browser headers → `r.jina.ai` → a real browser. Retry only after the client is varied, and
record which client worked.

**Measured a second time, in a second city, by three more agents.** `ottawa.ca`'s Incapsula
layer blocks **intermittently and inconsistently BY URL DEPTH AND PATTERN** — bare section
roots and `?page=` SPA-tab URLs are the worst offenders — and **retrying one to five times
often clears it with no change of technique**. Two independent agents surfaced this without
knowing the other had.

So the rule generalises past 403: **an intermittent block is a THIRD category alongside a
standing block and a dead page, and it is the one most likely to be recorded as an absence**,
because a single attempt looks exactly like a policy. One retry with a pause is the cheapest
check in the toolkit and it belongs before any absence is written.

## 4. The designated Service System Manager is not necessarily who a family deals with

**Measured on London/Middlesex, and it is a structural finding, not a London one.** The
province designates the **City of London** as CMSM for all nine municipalities. But for the
eight Middlesex municipalities:
- **Ontario Works** is delivered by the **County of Middlesex** ("To qualify for financial
  assistance from Middlesex County, you must be a resident of Middlesex County"; offices in
  Strathroy, London, Parkhill and Glencoe);
- **child-care fee subsidy** likewise the County, on a waitlist shared with London;
- **social housing** does route to the City of London's Housing Access Centre — confirmed
  from both sides.

So the runbook's Phase A step 1 needs a sharper instruction than "identify the service-delivery
structure": **the DESIGNATION and the COUNTER ARE DIFFERENT FACTS, and both belong in the
row.** A family sent to the designated manager for Ontario Works walks into the wrong building.
The shared 1-888-999-1142 intake number is provincial centralized intake and is NOT evidence of
a shared service — that inference was available and would have been wrong.

## 5. Trap 2 can fire in the OPPOSITE direction — the upper tier delivering transit

The runbook warns that a region may pull transit UP from its cities (Peel). London/Middlesex
is the mirror: the **upper-tier County of Middlesex** runs the inter-community transit
(Middlesex County Connect, four routes) that none of its eight lower tiers could run alone.
Meanwhile recreation and property-tax relief are genuinely lower-tier and wildly uneven —
**3 of 9 publish a recreation subsidy, 1 of 9 property-tax relief, 1 of 9 a snow program.**
The instruction should be symmetric: *check which body delivers each service; do not assume
either direction.*

## 6. "No transit" is not "no way to get to a medical appointment"

**Four of the eight Middlesex municipalities are touched by no transit route at all** — and
there is a real answer for them (VON Accessible Transportation, Four Counties, the
London-Middlesex Community Support Services front door) that the County's own transit
directory omits entirely. This is v1.14's "a universal service is not an absence" rule meeting
its harder sibling: **the absence of the OBVIOUS service is not the absence of the NEED being
met.** When a transit cell comes back empty, the next question is the need, not the cell.

## 7. The police-village trap fired again, and the historical-incorporation test has a date

**`Lambeth` (London)** — everyday name only, never its own incorporated municipality, exactly
the class that dropped Malton, Unionville and Oak Ridges in S1.

And a sharper test surfaced for the ambiguous ones: **`Byron` (London)** was left out because
its cited "incorporated 1804" predates the **Baldwin Act (1849)** by ~45 years, so the claim
cannot mean municipal incorporation in the sense the rule uses. *An incorporation date before
1849 is evidence against, not for.* Worth stating in the rule.

## 8. ⚠ FOUR more blocked-200 / false-404 variants, measured this wave — the list is now nine

v1.14 named four. W1 has added five more in a single day across three areas, which is itself
the finding: **this is not a short list of known hosts, it is a standing class, and the rule
has to be "verify by the body" rather than "watch out for these sites".**

| # | variant | where measured |
|---|---|---|
| 5 | **200 carrying a "Page not found" body** | `middlesex.ca` menu paths (London). Workaround: the site's own sitemap. |
| 6 | **200 carrying a 212-byte Incapsula bot-block stub** | `ottawa.ca` direct curl. `r.jina.ai` passes through cleanly. |
| 7 | **200 carrying a 404 body — including a FAKE `sitemap.xml`** | `niagararegion.ca`. The sitemap variant is the dangerous one: it is the fallback the other variants tell you to use. |
| 8 | **A true 404 carrying 34–157 KB of usable chrome** | Niagara municipal sites. The inverse trap — a body big enough to look like content. |
| 9 | **`r.jina.ai` 200s carrying only an "iframe hidden" warning, or an empty body** | Niagara. The proxy is not a ground truth either. |

Also measured and worth carrying: **`octranspo.com` 403s BOTH bare curl and `r.jina.ai`, but
serves a browser User-Agent** — so a double-proxy failure does not establish a datacentre-egress
block on its own; and **e-Laws is a JS SPA that defeats curl and jina alike.**

## 9. The router's silence means "unknown code", never "no region" — and it costs a false boundary

**Measured in Niagara**: an invented full postal code (`ZZZ 9Z9`, `L2N 9Z9`) returns an **empty
body**, not a wrong answer. And **Grimsby's town hall (L3M 0J5) and the entire L3J FSA are
absent from the router's table** — which reads exactly like a boundary and is not one. Probe
each municipality with **two to four real codes**, and read silence as a gap in the table.

## 10. The French school boards are NOT Viamonde/MonAvenir outside the GTA-and-west

**Measured in Ottawa, and it generalises to every eastern-Ontario area added after this one.**
All six covered areas pair **CS Viamonde** (French public) with **CSC MonAvenir** (French
Catholic). Ottawa's are **CEPEO** and **CECCE**; London's French Catholic board is **Csc
Providence**, not MonAvenir. Any default that carries the GTA pair forward is wrong for three
of the twelve areas in scope. **Source the four boards per area; never inherit them.**

## 11. A Children's Treatment Centre does not follow the DSO/home-care boundary

**Measured in Niagara**: Niagara shares its DSO region, its Passport agency and its home-care
region with Hamilton — and has its **own** CTC, Niagara Children's Centre, whose catchment
quotes *"a resident of the Regional Municipality of Niagara"*. The overlapping-geographies
principle already says these boundaries are non-coincident; what is new is that **sharing three
of four is not evidence about the fourth**, and the cheap inference is available and wrong.

## 12. A regional transit umbrella can hide twelve municipal deliveries

**Measured in Niagara.** Niagara Transit is regional and its own page says *"a unique provider
serves each area"* — and **seven of twelve municipalities cannot travel WITHIN their own town**
on the specialized service. A family reading "the region runs specialized transit" would book a
ride that does not exist. Recreation fee assistance: **3 of 12**. Snow: **4 of 12, clearing
four different things**, with two municipalities publishing explicit refusals. The regional
page is never evidence for a municipal cell.

## 13. ⚠ A PARKED DOMAIN FOR SALE serves a clean 200 — the tenth variant, and the worst

**Measured in Waterloo: `viamonde.ca` is a parked domain for sale returning a clean HTTP 200
with real-looking content.** The actual French public school board is `csviamonde.ca`.

This is worse than the other nine variants because there is nothing anomalous to notice: no
interstitial, no error text, no empty body, no chrome-only page. A URL check "verifies" and the
row ships pointing a family at a squatter. **The only defence is the six-test bar's first
test — the entity must appear on a source that is not itself** — which means a domain reached
by GUESSING a name is never verified by loading it. Reach org domains from a third-party
listing or the org's own parent, never from a plausible-looking guess.

(Eleventh, same area: `cscmonavenir.ca/nos-ecoles/` returns 200 carrying "Page non trouvée" —
variant 5 in French.)

## 14. Check `data/` for the body BEFORE authoring, and check its CATCHMENT too

**Measured in Waterloo.** The Passport agency for Waterloo Region is **CWSDS**, which the
project already carries as `loc_cwsds_passport` — but its stored `serves_municipalities` omits
Waterloo entirely. So the correct action is an EDIT to an existing row, not a new row, and the
defect was invisible to "do we carry this body?" because we do.

v1.14's rule is "before authoring ANY org, check data/ for it under another area". W1 sharpens
it: **check the catchment as well as the existence.** A body we carry with a catchment that
stops at the previous area's boundary is exactly the under-claim the cross-surface X3 check now
catches at commit time — and it is why that check exists.

Also measured there: **Extend-A-Family Waterloo Region is a local broker, not the administering
agency.** Two bodies sit in the same sentence on the same page and only one of them is the
Passport agency; conflating them sends a family to the wrong door.

## 15. ⚠ An `everyday_names` entry can collide with a MUNICIPALITY ELSEWHERE IN THE PROVINCE

**Caught in Niagara before it shipped, by reading the alias list rather than by any check.**
Fort Erie's sourced neighbourhood list includes **"Thunder Bay"** — a real Fort Erie
place name, correctly sourced from the Town's own Official Plan.

It is also the name of a city of 108,000 people. Under `served-beats-unserved` (S1) a token
claimed by one COVERED area and one UNCOVERED one resolves to the covered area — so shipping
it would silently route every Thunder Bay family to the Niagara slice. The rule is right in
general (it is what keeps the City of Hamilton its own name against Northumberland's Township
of Hamilton) and wrong here, because the covered claimant is a neighbourhood and the uncovered
one is a city.

**The rule to add: before adding an `everyday_names` value, check it against the SPINE, not
just against the area.** The spine carries all 444 Ontario municipalities precisely so an
unserved name is recognised; a neighbourhood name that equals one of them is a name to drop,
not a name to resolve. `served-beats-unserved` should not be asked to arbitrate a
neighbourhood against a city.

Two intra-area collisions were also flagged and are harmless for the opposite reason —
**Grassie** (Grimsby and West Lincoln) and **Glendale** (St. Catharines and Niagara-on-the-Lake)
both resolve to the same slice, so the matcher sees one claimant. Worth recording so the next
reader does not re-litigate them.

## 16. ⚠ The home-care router is SUFFIX-SENSITIVE, and it can be WRONG — triangulate it

Two more measurements on the same instrument, both from Durham, and together they change how
it should be used:

1. **It is suffix-sensitive, not FSA-level.** Inside `L0K`, one arbitrary suffix returns North
   Simcoe Muskoka while Beaverton's *real* code returns Central East. So a made-up suffix on a
   real FSA does not merely fail — **it can return a confident wrong answer**. Every probe must
   use a full code taken from a page you loaded.
2. **The router's own table has errors.** Cannington (`L0E1E0`) and Sunderland (`L0C1H0`), both
   in Brock Township, return **Central**; every other line of evidence says Central East.
   Triangulated rather than accepted: Central East Healthline publishes "Durham West" and
   "Durham North East" sub-regions, Central Healthline holds no Durham at all, there is no
   Central office anywhere near Durham, and the neighbouring Durham code `L0E1T0` (Zephyr)
   returns Central East correctly. And a real in-use code (`L1T0R3`, Grandview Kids HQ) **404s**
   — a 404 means "not in my table", never "no region".

**The rule: the router is the strongest single instrument and it is not sufficient alone.**
Corroborate against the region's own office list and the healthline's own sub-region names
before writing a boundary, and say which pieces of evidence agree. R1's Burlington correction
did exactly this (router + region page + office address); it should be the standing method,
not that one case's diligence.

## 17. A Passport agency can sit OUTSIDE the area it serves, and one DSO region can hold three

**Measured in Durham.** Durham's Passport agency is **Canopy Support Services in Peterborough**
— not in Durham at all. And DSO Central East contains **three** different Passport agencies
(YSSN for York, Catulpa for Simcoe, Canopy for Durham).

The runbook's Phase B note says a new local area in a different DSO/Passport region has no
Passport agency modelled yet. W1 sharpens it: **the Passport agency is not derivable from the
DSO region, and it is not necessarily located in the area.** Look it up on the province's own
agency table, per area, every time.

Ottawa is the second instance in this wave — March of Dimes Canada Eastern Region, reached
only after DSO Eastern Region transfers the file. **A two-hop route is a fact a family needs
stated**, not an implementation detail.

## 18. The community-index landscape is a NETWORK OF SKINS OVER SHARED BACKENDS — identify it, don't assume

**Measured in Ottawa**, and it revises v1.13's platform rule rather than merely confirming it:

- **`ottawa.cioc.ca` IS DEAD** — every path, including legacy record paths, 302s to the generic
  `cioc.ca` homepage. An agent expecting the CIOC pattern from Halton would have recorded a
  false absence for a whole city.
- **`211ontario.ca` is WordPress running the Findhelp-family "dataportal" plugin**, 25
  results/page, and **its cap was established empirically at exactly 500**
  (`searchTerms=services&sd=Any` returns exactly 500). Third instance, third different cap:
  Halton's CIOC 145 · Toronto's index 500 · Ottawa's 500.
- **Several regional "sites" are SKINS OVER ONE PROVINCE-WIDE BACKEND** — 211ontario.ca,
  211north.ca, cneo-nceo.ca and connectingottawa.com return **identical 8-digit record ids**.
  So querying four of them is querying one, and the appearance of corroboration is an artifact.
- **And `211north.ca`, despite "Northern Ontario" branding, genuinely carries Ottawa records** —
  159 for developmental disabilities alone. A branded index is not a scoped index.
- **`champlainhealthline.ca` is a genuinely SEPARATE ASP.NET platform with a finer disability
  taxonomy — 21 leaf topics against 211ontario's 12** — and it surfaced strong finds
  211ontario.ca missed or under-detailed. This is v1.14's "a taxonomy NULL needs the sister
  index's same node checked", measured a second time in a second area.

**The rule to write: identify the PLATFORM and the BACKEND separately.** Two sites can be one
index (no corroboration) or one brand can be two platforms (real corroboration), and only
probing record ids tells them apart.

## 19. A taxonomy tag is not an eligibility statement — one measured miss

**Measured in Ottawa**: "Wheels for the Wise" sits under `211ontario.ca`'s
**disability-transportation** taxonomy node and is actually a **Veterans** transportation
service. Excluded with reason. This is the mirror of the 37% keyword-blindness measurement —
the index's own classification both under-includes AND over-includes, so **the eligibility
prose is the filter in both directions**, not just when hunting for missed records.

## 20. The WebSearch ceiling bound a finder again, and it was the index sweep

`02_211index` for Ottawa reported **200/200 used**, partway through verification, and said so —
which is the mandatory line working as intended. It is the same modality that binds every time
because an index sweep is search-shaped by nature. **Brief the index finder to lead with
taxonomy-node enumeration and direct record-id paths rather than search**, and expect to give
that modality a second agent on a fresh budget rather than a longer leash.

## 21. ⚠ FRENCH e-Laws renders as static HTML where ENGLISH e-Laws is chrome-only

**Measured in Ottawa, and it turned an unreadable source into a settled question.** Phase A
recorded e-Laws as "a JS SPA that defeats curl and jina alike" — true of the English site. The
**French** rendering of the same instrument is static HTML and reads with an ordinary fetch.

That let a finder read **O. Reg. 398/93** (the French Language Services Act designation
regulation) in full and close Phase A's open flag directly, naming the actually-designated
Ottawa disability agencies rather than inferring them.

**The rule generalises: when a bilingual government source defeats you in one language, try the
other before reaching for a browser.** The two renderings are different applications.

## 22. A French-language designation is PROGRAMME-SCOPED, not blanket

Same sweep. An agency named in O. Reg. 398/93 is designated **for the programmes the schedule
names**, not for everything it does. v1.14 already says "designation is a legal status — check
the regulation"; W1 adds the second half: **check the SCOPE inside the regulation too.**
Telling a francophone family an agency owes them French service across the board, when the
designation covers one programme, is a specific and checkable kind of wrong.

Companion fact from the same area, worth keeping distinct: **provincial offices owe French by
STATUTE; the City of Ottawa owes it by its OWN BY-LAW (2001-170).** Different instruments,
different remedies, and conflating them misstates what a family can insist on.

## 23. Concurrent agents racing on ONE repo — and ⚠ A DIRECTORY PATH IS THE SAME HAZARD AS `-A`

Every W1 finder was briefed to commit named paths and none used `git add -A` — the W0 defect
did not recur. But an agent still reported its commit landing under a **different message than
the one it wrote**, because sibling commits interleaved. It verified content integrity with
`git show HEAD:<path>` and moved on, which is the right instinct.

### ⚠ AND THE ORCHESTRATOR DID IT, which is the part worth recording

A finder flagged that a commit had swept a sub-agent's in-flight file into an unrelated change,
and attributed it to `git add -A` by another agent. **Checked: it was `028e025`, and it was
MINE.** Not `git add -A` — `git add -- notes/w1_pool/`, a DIRECTORY path, which caught thirteen
files across four areas that other agents were mid-write on.

Content landed intact and `validate_data.py` plus an artifacts-in-sync regenerate both came back
clean, so nothing was lost. But the rule as written says "commit NAMED PATHS, never `git add
-A`", and **a directory path is functionally identical to `-A` scoped to that directory** — every
agent in this wave writes under `notes/w1_pool/`. The rule needs the sharper wording: **name
FILES, not directories, in any tree where another process is writing.**

Recorded because the person who wrote the rule into the shared brief broke it four hours later,
which is the more useful data point than a finder breaking it.

**The rule: in a tree several agents commit to, verify the CONTENT after committing
(`git show HEAD:<path>`), not the commit message.** The message is the racy part; the content
is what matters. And the orchestrator re-runs `validate_data.py` plus an
artifacts-in-sync regenerate after any burst of concurrent commits — cheap, and it is the only
thing that would catch a sibling having swept generated bytes into history.

## 24. A grant-recipient list behind a JS-only ArcGIS Hub widget — and the finder stopped correctly

**Measured in Ottawa.** The service manager's grant-recipient list IS a programme index (v1.9's
`05_news` rule), and Ottawa's Community Funding Framework distributes **$34M across ~140
organisations**. The aggregate impact report publishes no names. The disclosure portal's
programme index is reachable — but **the actual name-and-amount table sits behind a JS-only
ArcGIS Hub widget that neither `curl` nor `r.jina.ai` can execute.**

Two things worth carrying:
- **ArcGIS Hub is a new member of the browser-only class**, alongside e-Laws (English) and
  collapsed accordions. It is a common municipal open-data surface, so this will recur.
- **The finder reported it as a genuinely thin result and STOPPED, rather than letting it read
  as converged.** That is the mandatory-hunt-record rule working exactly as intended, on a
  modality where a thin result is otherwise indistinguishable from "nothing changed". Route it
  to the browser finder rather than treating it as an absence.

## 25. A finder RE-VERIFIED its own sub-agent's work first-hand, and it mattered

Same agent, same run. Its sub-agent produced the Residential Services Homes (domiciliary
hostel) finding from search snippets; the parent **re-fetched `ottawa.ca` twice directly** before
writing it up, and only then had the real eligibility criteria, the $149/month personal-needs
allowance, the $40,000 / $2,101.07 thresholds and the five-zone home list.

v1.14 says delegated work outlives the agent waiting for it and must be re-checked ON DISK.
W1 adds the other half: **a sub-agent's finding is a CANDIDATE, not a verified fact**, and the
parent is the first verifier. A search-snippet finding promoted straight into a parent's output
file is how a lead becomes a row without anyone deciding it should.

## 26. ⚠ TEXT EXTRACTION READS HTML COMMENTS; A BROWSER DOM CANNOT. This explains a whole class of false positives

**Measured in Ottawa, and it is the most generally useful finding of the wave so far** because
it explains a disagreement rather than merely recording one.

Phase A read OC Transpo's page through text extraction and found a banner: *"Customer Service
Centres are closed until further notice starting April 8."* That banner governs the only
in-person channel for setting up a discounted transit pass, so it mattered. A browser finder
then found the centres **open**, with published hours.

**Both were reading the same page correctly.** The banner is **dead code inside an unrendered
HTML comment** (`<!-- … covid-19-closure … -->`). A text extractor (`r.jina.ai`, most scrapers,
`curl` piped through a converter) walks the raw HTML and returns comment contents as text; a
browser's DOM **cannot** — a comment node has no rendered text. So:

> **A fact that appears ONLY in text-extracted output and not in a browser is a candidate for
> being commented-out dead code, not a live claim.** And the reverse is the accordion trap
> already in the runbook: a fact that appears only in a browser is behind JS.

This is a *both-directions* rule and the runbook currently carries only one direction. A
stale banner read as live is exactly how a row tells a family a service is closed when it is
open — the same harm shape as the Fair Pass "ENDED on August 31" defect, arriving by a
different route.

### ⚠ THIRD MEASUREMENT (2026-08-21), and it retires a live finding of ours

Niagara's *"facilities are closed to the public"* banner — which this wave recorded as a **stale
COVID banner on all six Community Service Office pages**, and which I reported to the owner as a
real thing needing confirmation — **is a well-formed HTML COMMENT.** The doors are open, the page
renders clean, and *"closed to the public"* appears nowhere in the rendered DOM. The service-
disruptions page reads *"no major service disruptions."*

**Three found in this wave, all three disabled code.** So the rule sharpens into a slogan worth
remembering: **A STALE BANNER CAN BE YOUR EXTRACTOR'S ARTIFACT.** Before reporting any banner —
closure, suspension, "temporarily unavailable" — confirm it renders. A regex tag-stripper fakes
all three of these, and so did my summary.

⚠ **And a companion trap from the same run: the fake-200 POISONS THE WAYBACK CDX INDEX.** On a
host that serves 404 bodies under HTTP 200, the CDX **status column is useless** — every capture
reads 200. **Diff the capture LENGTHS instead.** That undercuts the standing "registries settle
liveness" remedy on exactly the hosts where it is most needed.

## 27. The WAF asymmetry can run the OTHER WAY — a browser blocked where curl succeeds

`octranspo.com` **403s a real browser session persistently (Azure App Gateway) while `curl`
succeeds** — the inverse of the usual pattern, and the inverse of what Phase A measured for the
same host from a different client. The runbook's standing advice ("if the shell is blocked, try
the browser") is one-directional and this is the counter-example.

**The rule: the block is a property of the CLIENT FINGERPRINT, not of the host**, so when one
client fails, try the *other* — in both directions — and record which one worked rather than
recording the host as blocked.

## 28. ⚠ TWO FINDERS CITED TWO DIFFERENT FLSA DESIGNATION REGULATIONS — unreconciled, for the critic

`08_axes_a` read **O. Reg. 398/93** and derived the designated Ottawa disability agencies from
its schedule. `07_browser` read **O. Reg. 272/25, in force January 2026**, and concluded Ottawa
is **fully designated**.

Both quote a real instrument. They may be consistent (a designation regulation superseded by a
newer one, with agency-level designations still live under their own schedule) or one may be
stale — **and this pass is not going to settle it by asserting.** It is logged as a
CONTRADICTION in the register and handed to the critic, which is what the register's
contradiction column exists for.

Standing rule this reinforces: **when two finders cite two instruments, the newer one does not
automatically win** — designation regulations layer, and "fully designated" and "designated for
these programmes" are different claims with different consequences for what a francophone
family can insist on.

## 29. ⚠ THE MUNICIPAL POLICY DOCUMENT CONTRADICTS THE WEB PAGE — and the page is what a family reads

**The single most valuable find of Durham's municipal sweep, and it is a class, not a case.**

Whitby's recreation fee-assistance **policy MS-410** says an **ODSP recipient qualifies for 100%
coverage on ODSP receipt alone.** The Town's web page presents the same programme as a pure
income table and lists ODSP only among the *proof documents* — so **an ODSP family reading the
page would take the $27,478 income threshold as the test and never apply.**

Two more of the same shape in one sweep:
- **Ajax's snow-clearing fee is on page 1 of the application PDF and on no web page at all**:
  Service Level 1 **$360.70** (driveway + windrow + sidewalk + path to door) vs Service Level 2
  **$41.13**. That spread runs from the cheapest paid snow help in the region to the most
  expensive, and Phase A had it as "fee unpublished". The PDF also carries a full indemnity —
  staff must confirm they told the applicant they are *"giving up their right to sue the Town."*
- **Pickering's "unpublished" recreation rate IS published** — *"Persons with disabilities … are
  eligible for a 50% fee reduction"* — but it sits on the **Program Registration** page, not on
  the Financial Assistance page residents are directed to. Pickering is also the only Durham
  municipality accepting the **Disability Tax Credit form** as proof.

**The rule: for any municipal programme, read the POLICY and the APPLICATION FORM, not only the
service page.** The by-law or council policy states the rule; the form states the price and the
conditions; the web page is a summary written by a communications team, and it is the only one
of the three that a family ever sees. Where they disagree, the row carries the policy's rule AND
says the page is misleading — because the family will read the page.

## 30. ⚠ CLIENT-FINGERPRINT FILTERING, THIRD INSTANCE — and this one nearly cost a whole municipality

`ajax.ca` was recorded in Phase A as 403-ing on deep paths with `r.jina.ai` also blocked. **It
does not block. It filters on CLIENT FINGERPRINT** — full browser headers returned 200 on every
path including the PDFs.

**The consequence, stated plainly: the Phase A route would have written off Ajax's entire
municipal layer, and it turned out to be the richest of its three swept municipalities** — free
Hoyer lift, rollator and ice-sledge loans; multisensory drop-in rooms; PECS boards; and
inclusion support that covers ADULTS, which is rare.

Three instances now, in three shapes: `octranspo.com` blocks a browser and serves curl;
`ottawa.ca` blocks intermittently by URL depth; `ajax.ca` blocks a default UA and serves browser
headers. **The rule is settled: a block is a property of the CLIENT, not of the host.** Vary the
client — default curl, `curl` with browser headers, `r.jina.ai`, a real browser — before
recording ANY host as blocked, and record which client worked so the next agent does not repeat
the probe.

## 31. ⚠ IN A SMALL MUNICIPALITY THE FEE HELP IS AN UNNAMED SENTENCE, NOT A PROGRAMME

**Measured in Niagara, and it refuted the area's own Phase A finding.** "Only 3 of 12
municipalities have recreation fee assistance" is **wrong**: Grimsby's sits in a **Canva
flipbook** and Niagara-on-the-Lake's is **a sentence on a camp page**. Waterloo produced the
same shape twice — Wilmot's subsidy is filed under *budget and finance* rather than recreation,
and its PAL card sits inside a collapsed accordion on its *swimming* page.

This is a **second failure mode, distinct from the accordion trap**. The accordion hides a
programme that exists as a programme. This one is a municipality that never had a programme to
hide — it has a line in a by-law, a sentence in a camp brochure, or a discretion the recreation
director exercises. **A sweep looking for a named programme finds nothing and writes an absence
that is false.**

The absence bar already says to distinguish "no programme keyed to disability" from "no help
available". W1 adds the operational half: **in a municipality under ~30,000, search for the
HELP, not for a programme name** — read the camp brochure, the fees-and-charges by-law schedule,
the community guide and the registration page, not the "financial assistance" page.

## 32. Two paid vulnerable-person registries in one wave, where every carried row is free

Ottawa: **MedicAlert Connect Protect via Ottawa Police, $129.99/yr.** Niagara: **NRPS Vulnerable
Persons Registry, $60/yr** — plus a separate Project Lifesaver. Every sibling row Layer 1
carries today (Toronto, Peel, York, Barrie, Mississauga) is **free**.

**The cost is the whole value of the row to a family**, and a sweep that records "a
vulnerable-person registry exists here" flattens exactly the fact that decides whether they use
it. Also: London's is **autism-specific** (the London Police ASD Registry, run with Autism
Ontario) — not a general vulnerable-person registry, and flattening those two into one cell
would be wrong in a third way.

## 33. ⚠ A SECOND SURFACE CAN DROP A WORD THAT CHANGES WHAT A FAMILY OWES

**Measured in London.** Ontario Renovates gives up to $25,000, and **the first $5,000 of
accessibility work is a GRANT (forgivable)**. The City of London's page says so. **Middlesex
County's page drops the word "forgivable"** — so a Middlesex family reads the same programme as
a $25,000 debt and does not apply.

Companion instances the same day: **Grandview Kids' live SSAH page publishes the TORONTO
region's phone number for Durham families** (the page is six weeks old); **`middlesex.ca`
ROT13-obfuscates every email address**, so a text scrape silently records `@email`; and
**Woolwich publishes a reciprocity claim unsupported by the list it cites** (zero occurrences —
do not ship it).

**The rule: where two surfaces describe one programme, ship the one that is CORRECT and say the
other misleads** — do not average them, and do not assume the body's own page is authoritative
about a programme it delivers on someone else's behalf.

## 34. ⚠ `service_system_region` NAMES AN AREA THAT `serves_municipalities` OMITS — audit the pattern

**Found independently by two Durham agents.** `loc_dso_central_east`, `loc_cnsc_central_east`
and `loc_kinark_central_east` all carry a `service_system_region` naming Durham while
`serves_municipalities` lists only Simcoe and York towns. Waterloo found the identical shape on
`loc_dsocwr` and `loc_employnext` — and for EmployNext the evidence was already sitting **inside
its own `notes` field**.

This is the catchment-stops-short class, and it is now measured at **five rows in one wave**.
The cross-surface X3 check catches it once an area is `covered`; what this adds is that
**the row often already knows** — the prose field says the truth and the served filter does not.

**Audit every multi-region row for the pattern before the wave's gate.** It is a one-query
check: any row whose `service_system_region` names an area not present in its own
`serves_municipalities`.

## 35. ⚠ THE MCCSS RECIPIENT LIST *IS* PUBLISHED — under a name that no search for it will find

**Measured in Ottawa, and it qualifies a measurement made in Durham the same day.** Durham
reported that **no transfer-payment-agency register is published: all 21 relevant
`data.ontario.ca` datasets carry zero resources.** Re-confirmed across 15 of them — every
dataset *literally named* "transfer payment …" does return `res: 0`.

**But the list exists. It is published as "Public Accounts — Detailed Schedule of Payments".**
Enumerating the MCCSS schedule surfaced **Ottawa-Carleton Lifeskills Inc., receiving
$17,575,414, with zero mentions across the area's 396 frozen candidates.** Not found by any
search; found by enumerating a register under its real name.

**The rule, and it generalises to every area: a register's ABSENCE under the name you expect is
not the register's absence.** Search the publisher's catalogue by what the data IS, not by what
the programme is called. And re-run this one per area — it is a province-wide instrument.

⚠ The companion caveat stands and both must ship together: the **licensed children's residence**
register is fully enumerable (423 rows, 28 Ottawa licences, 16 licensees) and **every expiry date
is 2016–2017**. STRONG for corporate name, useless for currency. A seed set, not a census, and no
absence may be asserted from it.

## 36. ⚠ AN AGENCY CAN RUN ITS OWN UNENUMERATED INDEX — and ⚠ THE HEADLINE COUNT IS DOWNGRADED, see below

**The single most consequential find of Ottawa's pass 2.** `search.scsonline.ca` is a **44-node
disability taxonomy** run by Service Coordination Support — the DSO Eastern Region host the
project already carries as a row. It holds **229 distinct organisations, of which 116 match none
of the 396 candidates the ten pass-1 modalities produced.**

No result cap observed across 25 paginated nodes. It carries a French filter and an age filter,
is driven by plain GET against `ajax-topics.php` / `ajax-results.php`, and **costs zero WebSearch
budget**. The City's own special-needs page links it **four times**.

### ⚠ CORRECTION, same day, by a sibling agent that checked the claim rather than repeating it

**"116 organisations not in the register" does not reproduce, and it is now a LEAD at index
grade rather than a settled count.** A second Ottawa pass-2 agent confirmed the taxonomy by curl
and read 60 live Autism-node records in a browser — the index is real and substantial and pass 1
genuinely never reached it. But **the finding agent's curl recipe does not reproduce: the
results are JS-only**, so the enumeration behind the number cannot currently be re-derived.

It remains **the highest-value open item in the area**. What changes is the claim's status, not
its importance — and this is the register's own rule applied to a headline: *a measurement you
cannot re-derive is a number, not evidence.*

⚠ **The same check surfaced a process deviation, reported as observation rather than inference:**
the finding agent returned no completion report, and disk shows **three file pairs where one was
commissioned**, in a shape suggesting it fanned out to sub-agents despite an explicit
prohibition. Its WebSearch spend is unaccounted for. Recorded because an unattributed fan-out is
exactly what the declaration rule exists to prevent.

**Two rules fall out.**
1. **The DSO host, the CTC and the CMSM may each run an index of their own**, distinct from 211
   and from the healthline. Check the bodies you are already carrying as ROWS for an index they
   operate — the project had this one as a provider row and never asked what it published.
2. **This is what "the sweep did not converge" looks like from the inside.** Ten modalities,
   396 candidates, and a single unenumerated taxonomy adds 116 organisations. Any absence claim
   over Ottawa disability services made before this was reachable was unsupportable, and the
   dry-pass count would never have said so.

## 37. ⚠ `r.jina.ai` DEGRADES OVER A SESSION — and the degraded response looks like the page

**Measured with a control, in Ottawa.** `r.jina.ai` served full bodies early in one agent's run
(22 KB, 85 KB, 111 KB), then returned **a uniform 242-byte stub for every `ottawa.ca` URL —
including a page it had itself served in full minutes earlier.**

**The stub is a property of the CLIENT'S STATE, not of the page.** That is a new failure mode: the
other twelve blocked-200 variants are properties of a host or a client TYPE and are stable within
a run, so a second attempt reproduces them. This one **changes mid-run**, which means an absence
recorded late in a session can contradict evidence gathered early in the same session by the same
agent — and nothing in the output says so.

**The rule: re-fetch one page you already read successfully before recording any absence late in
a run.** It is a two-second control and it is the only thing that distinguishes "this page is
empty" from "my proxy has gone stale". (Distinct from Phase A's 212-byte Incapsula stub on bare
curl — different size, different client, different cause.)

## 38. THE POLICY-CONTRADICTS-THE-PAGE PATTERN, THIRD INSTANCE IN A THIRD AREA — it is a wave-level rule now

Durham gave two (Whitby's MS-410: **100% coverage on ODSP receipt alone**, while the page
presents an income table; Ajax's snow fee on **page 1 of a PDF and nowhere on the web**). Ottawa
now gives a third, and it is the sharpest: **the Olde Forge Recreation Fee Assistance Program**
exists only inside a **3-page application PDF on a community agency's server, with no web page
anywhere**. Its prose says *"low income **seniors**"* **twice**. Its binding eligibility criteria
admit **ODSP and CPP-Disability as standalone routes with no age condition**, and the thresholds
that actually decide it ($25,000 single / $32,000 household) are printed nowhere else.

**A 45-year-old ODSP recipient reads the framing and never applies.**

Three instances, three areas, three different hiding places — a council policy, an application
PDF, and a community agency's server. **This is no longer a trap to watch for; it is a required
leg: for any fee-assistance or subsidy programme, find and read the APPLICATION FORM and the
governing POLICY before writing the row, and where they contradict the public framing, ship the
binding rule and say the framing misleads.**

## 39. A FALSE ABSENCE MADE IT INTO THE REGISTER, and `sitemap.xml` was never tried

Candidate **O053 recorded "no A–Z index on ottawa.ca"**. `ottawa.ca/sitemap.xml` returns **200
and 1,906 URLs**. The pass-1 A–Z sweeper had also explicitly dismissed the by-law index as "not
a services index" — which is why two of pass 2's six angles were wholly unrun until pass 2.

**The absence bar already requires an own-site leg "including its sitemap".** What this shows is
that the requirement is being read as optional when the sweep feels thorough. It is the cheapest
leg in the bar and it was skipped on the largest municipal site in the wave.

## 40. ⚠ 64% OF ONE AREA'S DISABILITY PROVIDERS DECLARE FRENCH SERVICE — AND MOST HAVE ENGLISH NAMES

**Measured, not estimated: 147 of 229 Ottawa disability providers declare French-language
service, and 68 of those appear nowhere in the 396-candidate pool ten modalities produced.**
Most of the 68 have **English** names — Carefor, Roberts/Smart Centre, Upstream Ottawa, Camp
Misquah.

**This retires the framing.** The francophone axis has been treated as a CATEGORY to sweep
alongside seventeen others. It is not. **It is a second index of the same landscape**, and an
English-only sweep under-recalls it **structurally, not marginally** — because the bodies are
not French-named, they are ordinary agencies with a French-service declaration that only a
language FILTER surfaces.

**The rule: in a designated or substantially bilingual area, run the language filter as a
DIMENSION over every modality, not as one axis among many.** And a methodology note worth its
own line, because it failed silently: the SCS index's filter parameter is `l=French` — an
agent's first sweep used a plausible wrong name (`searchLanguage`) and **returned unfiltered
results that looked like an answer.** A filter that is ignored rather than rejected is the same
silent-failure shape as a capped search.

## 41. Three Ottawa surfaces are still UNSWEPT, and each is named rather than assumed empty

- **`eSanteMentale.ca`** — CHEO's bilingual Ottawa directory, **CAPTCHA-gated**. Not bypassed,
  and it should not be: a CAPTCHA is a stated instruction from the publisher. Recorded as
  **unswept, not empty**, and it needs a human decision about whether to reach it another way.
- **`cneo-nceo.ca`** — has live record URLs and is probably a **third index**, un-enumerated.
  The highest-value unfinished thread in the area.
- **The City's own special-needs resource page** — a hand-curated directory of ~30 local
  disability services that pass 1 never opened, because it returns a **blocked-200 through curl
  AND through `r.jina.ai`, and an EMPTY BODY through WebFetch**. Only a real browser gets it.
  Three clients failing in three different ways on one page is why "a block is a property of the
  client" has to be applied by *varying* the client, not by concluding.

## 42. ⚠ `211ontario.ca` IS NOW BEHIND CLOUDFLARE TURNSTILE — and the open sibling is free

**Measured in Waterloo.** `211ontario.ca`'s search returns **200 with a 757-byte body,
`<title>Verification</title>`, posting to `check.search211.ca`**. It defeats bare curl, curl with
a Chrome UA, and `r.jina.ai`. **A small 200 from it is the gate, not an empty result set.** Also:
the live results path is **`/results/`, not `/search/`**, and the cap is **500** (25/page × 20
pages) measured across seven unrelated queries — never a 21st page.

**And the lesson that would have saved Ottawa's 200/200 exhaustion: PROBE FOR AN OPEN SIBLING
PLATFORM BEFORE SPENDING BUDGET ON THE GATED ONE.** `wwhealthline.ca` is a genuinely separate
ASP.NET platform, open to plain curl, whose **taxonomy leaves are UNCAPPED and UNPAGINATED** —
347 leaves × 2 sub-regions gave **2,082 distinct records for the cost of six Python runs and
ZERO WebSearch calls.** Ottawa's index finder burned its entire 200 on the gated one.

**Tell the platforms apart by record-id shape**: the healthline family uses 5–6 digit ids, the
211 skins 8-digit ones. And **run BOTH, because they disagree in ways that decide answers**: the
healthline's specialized-transit record **omitted a municipality and its description stopped
mid-sentence** while 211's was correct, and a fare-subsidy programme existed on 211 and **not at
all** on the healthline.

**A third dead CIOC**: `regionofwaterloo.cioc.ca` 302s every path to a generic `cioc.ca` with a
143-byte body — the Ottawa shape, not Halton's. Two of three regional CIOC instances probed in
this wave are dead. **Probe for that shape first**; an agent carrying Halton's working-CIOC
expectation writes a false absence for a whole region.

## 43. ⭐ `search.ottawa.ca/svc/v1/Search?keywords=…` — the REST service behind a JS-only municipal search

**The best tooling find of the wave, and it should be tried on every municipal site.** Ottawa's
site search is JS-only and its Community Funding Framework recipient list was recorded as
unreachable behind it. The service underneath **answers plain `curl` at zero WebSearch cost**,
and through it came the **full 95-organisation name-and-amount table ($25.8M)**, the City's own
22-organisation CRC partner table, and the ANCHOR memos.

⚠ **And it retires a lead that was in the queue as an ArcGIS problem.** The ArcGIS Hub theory was
a dead end and was *proved* so — all 685 Open Ottawa DCAT datasets enumerated, zero `arcgis`
strings on the page. The real blockers were **Incapsula plus a stale pass-1 URL**. Two agents had
been sent after the wrong obstacle.

**The general rule: a JS-only search box is a REST endpoint you have not found yet.** Look for
`/svc/`, `/api/`, `ajax-*.php`, `wp-json`, `admin-ajax.php?action=…` — this wave has now found
four of them (`search.ottawa.ca/svc/v1`, `search.scsonline.ca`'s `ajax-topics.php`, an Employment
Ontario locator's `admin-ajax.php?action=hc2_ajax`, and an MCCSS office locator's
`connector.aspx`). Each cost zero search budget and each opened a surface recorded as blocked.

**Fifth blocked-200 variant from the same run**: OCAPDD has no WordPress and no sitemap, so the
agent **enumerated the id space 1–170** — and empty pages return a **1,147-byte template**, not a
404. Fifty content pages behind it.

## 44. THE FLSA CONTRADICTION IS RESOLVED — both finders were right, about different instruments

Item 28 logged two finders citing two different French Language Services Act regulations. **Both
are CURRENT on the same consolidation date and neither supersedes the other, because they answer
different questions:**
- **O. Reg. 272/25 (Designation of Areas)** designates "City of Ottawa — All" for **s.5(1)(b)** —
  French from **provincial offices**.
- **O. Reg. 398/93** designates **named third-party agencies**, each scoped to named ministries.

**And reading it properly refuted an absence already in the register**: item 7 of 398/93 is
**Andrew Fleck Child Care Services** — the operator of Ottawa's Children's Inclusion Support
Services. **A francophone family can insist on French from CISS by statute**, which the pool had
recorded as absent.

**The rule generalises: when two agents cite two instruments, ask what QUESTION each answers
before asking which is newer.** "Fully designated" and "designated for these programmes" are not
competing answers; they are answers to different questions, and collapsing them loses a family's
actual entitlement in both directions.

## 45. "THE THRESHOLD IS STALE, THE REFERENCE IS ACCURATE" — do not correct a correctly-tensed page

A live 2026 page carried a "2022 threshold" LICO reference, flagged in pass 1 as possibly stale.
**Verdict: the page is right and should be carried as published.** It says *"LICO… changes
yearly. **Currently, the 2022 threshold is used**"* — correctly tensed, and describing a real
administrative fact.

⚠ **The consequence for families runs the wrong way and belongs in the row: a 2022 ceiling
unindexed into 2026 admits FEWER families, not more.** That is a fact about the programme, not an
error to fix.

**The rule: a dated figure on a live page is not automatically stale.** Read whether the page is
describing the CURRENT RULE (carry it) or has simply not been updated (correct it). Getting this
backwards would have had us "correct" a threshold to a number the programme does not use.

## 46. ⚠⚠ THE NAV-ONLY PARTIAL RENDER — it passes a byte-floor check AND a blocked-string check

**The most insidious blocked-200 variant measured on this project, and it was found by an agent
auditing its own crawl after it had already reported.** Of 286 `ottawa.ca` pages crawled:
**128 real content · 35 NAV-ONLY PARTIAL RENDERS · 30 blocked-200 · 93 tiny.**

The nav-only class is the trap. `earlyon/support-your-childs-development` returned **3,906 bytes
of perfect navigation with the article silently missing.** It is big enough to clear a
byte-floor heuristic and clean enough to clear a "does the body contain a block string" check —
**both of the screens this project had invented for the earlier variants.**

**The client failure rate on that host is therefore 55%, not the ~5% the same agent first
reported.** Any absence recorded from a single fetch of a large municipal CMS is roughly a coin
flip.

**The rule: verify by the presence of the CONTENT YOU CAME FOR, not by size, not by the absence
of a block marker.** A page you fetched to learn a programme's eligibility is verified when it
contains eligibility prose you can quote — and by nothing else.

## 47. ⚠ `wp-json` GIVES A CONFIDENT, COMPLETE-LOOKING COUNT OF THE WRONG SET — call `wp/v2/types` FIRST

**Measured, and it produced a false absence that was asserted before it was evidenced.** An agent
swept Family Services Ottawa via `wp/v2/pages`, got **`x-wp-total: 47`** — an exact, authoritative-
looking enumeration — and concluded no disability stream existed. The site registers a **custom
`services` post type holding 31 further entries**, including a live Financial Empowerment
Program that `ottawa.ca` itself links to.

Re-run against the right post type, **the absence happened to hold** — but it had not been
evidenced when it was asserted, and the agent said so plainly rather than letting the lucky
outcome stand as method.

**The rule: `wp/v2/types` before `wp/v2/pages`.** A WordPress REST enumeration is only complete
for the post types you asked for, and the header count is complete *for that type* — which is
exactly what makes it convincing and wrong. (Item 42's `wp-json` advice stands; this is the
missing first step.)

**Companion, same host:** `ottawa.ca` hides whole sections behind **`?page=NNNNNNN` query-string
URLs that are absent from `sitemap.xml`** — which is why one section looked like 23 pages. So
**sitemap ∪ nav-crawl is mandatory**, and neither alone is an enumeration.

## 48. AN AGENT'S OWN CRAWL CAP IS A TRUNCATION, AND IT MUST BE REPORTED AS ONE

Same run: the nav-tree walk **stopped at the agent's own 260-visit cap with 276 URLs still
queued**, and was reported as finished. The agent caught it when a background job completed after
it had summarised, and corrected all three claims unprompted.

The runbook already makes **"I ran out of search" a mandatory hunt-record line**. W1 generalises
it: **any self-imposed cap — visits, pages, time, concurrency — is a truncation and belongs in
the hunt record beside the search ceiling.** A sweep bounded by the agent's own budget is
indistinguishable from a converged one unless it says so, and "converged" is the word the
critic's ≤2 bar is measured against.

## 49. ⭐ THREE PROVINCIAL REGISTERS THE WAVE BELIEVED DID NOT EXIST — and the best one is per-county

Three agents in three areas each concluded, correctly at their own grain, that the MCCSS
provider list is unpublished. **All three were wrong in the same way: they searched for the
register by the name of the PROGRAMME rather than by what the DATA is.**

| register | grain | what it settles | caveat |
|---|---|---|---|
| **`dsontario.ca/funded-services`** | **BY COUNTY** | MCCSS-funded agencies — 19 under `London– Middlesex:` | the grain a wave actually needs, and nobody looked |
| **`public-accounts-detailed-schedule-of-payments`** (data.ontario.ca; "Formerly Public Accounts: Volume 3") | recipient + **dollar amount** | found an Ottawa agency taking **$17,575,414** with zero mentions across 396 candidates | not named "transfer payment" — every dataset that IS so named returns `res: 0` |
| licensed children's-residence register | licensee | 423 rows, 28 licences in one area | ⚠ **every expiry date is 2016–2017** — STRONG for corporate name, USELESS for currency |

⚠ **And no single one of them enumerates the provider set.** Cross-referencing the licence
register against the payments schedule in one area showed **12 licensees holding a licence but no
direct transfer-payment agreement.** Every one of these is a **seed set, not a census**, and no
absence may be asserted from any of them alone.

**The rule: a register's absence UNDER THE NAME YOU EXPECT is not the register's absence.** Search
the publisher's catalogue by what the data IS. And run `dsontario.ca/funded-services` per area —
it is a province-wide instrument at exactly the right grain and it should be in the standing
modality list, not rediscovered.

## 50. AN 8% ADMINISTRATIVE FEE ON PASSPORT FUNDING, PUBLISHED NOWHERE THE FAMILY LOOKS

**VON Middlesex-Elgin administers Passport funding at an 8% administrative fee** — stated on
neither CSCN's site nor `passportfunding.ca`. Eight per cent off an allocation is a fact a family
plans around, and it is invisible on every surface they would think to check.

This is the policy-contradicts-the-page pattern (item 38) in its fourth shape: not a
contradiction this time, but a **material term that exists only in the agreement layer**. It
belongs with the measured sibling from Durham — a Passport broker charging a published **10%**
fee while a different body is the actual agency, *one word apart, ten per cent of an allocation*.

**The rule: for any programme where a THIRD PARTY administers someone else's money, look for the
administrative fee explicitly.** It will not be on the programme page, and a family who does not
know about it will budget wrong.

## 51. A SELF-CORRECTION WORTH KEEPING: the ADP authorizer register exists for ONE class

An agent wrote "no ADP authorizer register is published" — the standing wave-wide belief — and
then corrected itself: **`communication_aids`'s CKAN CSV carries a `Device` column holding
`Clinics` (43) and `Individual Authorizers` (45).** So the claim is right for twelve device
classes and wrong for the thirteenth.

⚠ **And the enumeration produced a compounding-disadvantage finding no search would give**: of
4,908 vendor rows, **11 of 13 device classes have ZERO vendor anywhere in Middlesex County**, and
**four municipalities have zero of ANY class — three of which also have no transit route.** That
is what "enumerate a register; never grep it for the area name" buys: not just presence, but the
shape of the absence.

## 52. ⚠⚠ "TWO-INDEX CORROBORATION" CAN BE ONE WITNESS PUBLISHED TWICE — and the register claimed it

**The most consequential correction to the register itself.** `211ontario.ca`, `211north.ca`,
`211central.ca` and `cneo-nceo.ca` are **skins over ONE dataset** (identical 8-digit record ids).
So a candidate recorded as corroborated by "two indexes" **has one witness published twice** —
and Ottawa's register makes that claim explicitly on at least two rows (O075, O076).

This is item 18's finding turning around and biting the artefact built on top of it. The
corroborating agent then **applied the test to its own diff** and it held, because
`champlainhealthline.ca` is a genuinely separate platform.

**Two rules:**
1. **Corroboration is by BACKEND, not by hostname.** Before recording a second witness, establish
   that the second source is a different dataset — record-id shape is the cheap test (healthline
   family: 5–6 digits; 211 skins: exactly 8, at `/service/########/slug/`).
2. **Re-audit any register that counted index hits as independent.** The wave's registers must be
   re-scored on this basis before their SHIP piles are trusted, because "two witnesses" is exactly
   the property the single-witness attrition estimate is built on.

## 53. THE SINGLE-WITNESS ROWS ARE SYSTEMATICALLY *INCOMPLETE*, NOT WRONG — 17 of 17

A corroboration sub-agent took 17 single-witness SHIP proposals and returned **17
corroborated-WITH-CORRECTION and ZERO clean.** Not one was refuted; not one was right as written.

**That is a different failure mode from the one the verification budget assumes.** W0 measured
32–64% of a curated SHIP pile *moving* under verification, which reads as "a third to two thirds
get rejected". This says the movement is mostly **completion** — a missing extension, a second
site, an eligibility clause, a fee — rather than **refutation**.

**What it changes: budget verification as EDITING, not as triage.** A verifier told to sort
ship-from-reject will mark 17 of 17 as "confirmed" and lose every correction. The verdict
vocabulary needs `SHIP-WITH-CORRECTION` as a first-class outcome, and the verifier brief's "what
moved" line is the load-bearing field, not the verdict.

## 54. A PROVINCE-WIDE GAP, visible only because someone looked across areas

**The project carries no Alzheimer/Dementia Society row anywhere in Ontario** — not in any of the
eleven areas. Surfaced by an Ottawa agent noticing an absence that is not an Ottawa absence.

Related, and the same shape: **`prog_mno_community_support_services_simcoe`** (Métis Nation of
Ontario) is scoped to eighteen Simcoe municipalities, and its own notes already model help
*"applying for … ODSP FORMS"* — while MNO runs an Ottawa community-support office. It is the
third `already_carried` value in the flesh: **carried, correct, and catchment-blind**, invisible
to a do-we-carry-this-body check.

**The rule: an area sweep is the wrong instrument for a province-wide gap.** Both of these need a
cross-area pass — the sibling-analogue instrument (`scripts/audit_sibling_analogues.py`) exists
for exactly this and should be run against the wave's finished registers, not only against `data/`.

## 55. ⚠⚠ A THIRD CIOC FAILURE SHAPE — A LIVE SHELL WITH AN EMPTIED DATABASE

Three regional CIOC instances probed in this wave, three different behaviours, and **the third is
the dangerous one**:

| shape | behaviour | what a Halton-recipe agent concludes |
|---|---|---|
| **alive** (Halton) | real records, cap 145 | correct |
| **dead-302** (Ottawa, Waterloo) | every path 302s to a generic `cioc.ca`, 143-byte body | "the index is gone" — correct, and obvious |
| **⚠ LIVE SHELL** (Durham) | root **200 / 6,393 bytes with full CIOC chrome**; `results.asp` and `tresults.asp` both **200**; `tresults.asp` returns CIOC's own **empty-query** string *"There are no records that match your criteria."* | **"this region has no records"** — a FALSE ABSENCE FOR AN ENTIRE REGION |

Nothing about the live shell looks wrong. It answers, it renders, it returns a well-formed empty
result. **Its own body carries the retirement notice** — Information Durham (United Way Durham
Region) moved to `durham.211central.ca` — which is the only thing distinguishing it, and only if
you read the page rather than the result set.

⚠ **Same run, same class:** `ajax-results.php` on the live index **returns 200 with "No
Resources Found" whenever `sd`, `ss` or `l` is omitted** — a *manufactured* absence on every
query, and not a cookie problem. **A well-formed empty answer is the hardest absence to doubt,
and this wave has now measured two mechanisms that produce one on demand.**

## 56. ⚠ THE DETAIL ENDPOINT IS NOT PORTAL-SCOPED — a corroboration trap

Measured in Durham: a record id taken **only** from Simcoe's portal resolves in full on Durham's
detail endpoint, and a Durham detail URL renders a record whose own eligibility reads *"Residency
Requirements: Toronto, in a postal code beginning with 'M'"*.

**So a `durham-region-agency-detail-page/?id=…` URL is NOT evidence that the record serves
Durham.** Combined with item 52 — the four 211 hostnames being one dataset — this is the second
way a "corroborated in the local index" claim can be worth nothing. **Catchment comes from the
record's own `Service Area(s)` and eligibility prose, never from the URL it was reached by.**

## 57. THE KEYWORD-BLINDNESS RATE IS AREA-SPECIFIC, AND DURHAM'S IS 76%

Toronto measured **37%** of disability-hooked index records carrying no disability keyword in
name, classification or tag. **Durham re-measured it at 76% — 203 of 267** — driven by **41% of
records carrying no `Topic(s)` field at all.**

**A disability-term search finds about a quarter of what is there.** The rule ("read eligibility
on every record in a full enumeration") is unchanged; what changes is that **37% was not a
constant, it was one instance**, and an area whose index is poorly tagged is invisible to
keyword search almost entirely. Over-inclusion was confirmed too — long-term-care homes and MPP
constituency offices sit under these nodes.

⚠ **And the same agent caught its own truncation**: it first reported "exactly 1200" results
across four queries — a round number, the classic cap signature — then found it was **its own
`maxpages=60` ceiling, not the server's.** No probe in the corrected sweep hit a cap at all
(2,113 and 1,727, non-round). Item 48 firing exactly as intended, self-caught.

## 58. A SUSPENDED SERVICE BEHIND LIVE-LOOKING RECORDS — and three of the five are the rural vans

**Community Care Durham Assisted Transportation** publishes records that look current and read
as available. Their own text says the service is *"currently closed to new requests as it has
reached full program capacity… anticipates… **Spring of 2026**"* — **stamped April 2026, and
still saying closed on 21 August 2026.** Three of the five suspended vans serve **north Durham**,
the three rural townships that have no municipal recreation subsidy and no snow assistance either.

Two things this is NOT: it is not a labour disruption (the owner ruling says those never touch
rows), and it is not a dissolution. It is **a live programme that cannot currently be joined** —
and the honest row says so with its date, because "call this number" is wrong for a family today
and right again whenever intake reopens. **Not settleable from the index; it goes to the ledger.**

## 59. ⚠ THE ORCHESTRATOR NAMED A HOST THAT DOES NOT EXIST — `niagarahealthline.ca` is NXDOMAIN

**My error, and it went into a task prompt.** I told the Niagara index agent to sweep
`niagarahealthline.ca`. **It does not resolve.** The real host is **`hnhbhealthline.ca`** — the
region shares its healthline with Hamilton, exactly as it shares its DSO, Passport agency and
home-care region, which is precisely the fact I had recorded two items earlier and did not apply.

**An agent that took the instruction literally would have concluded Niagara has no healthline** —
a false absence over a whole platform, caused by the brief rather than by the sweep. The agent
caught it and relayed the correction rather than recording the null.

**The rule: a hostname in a BRIEF is a hypothesis, not a fact.** Where a brief names a source,
the agent probes it and reports what it found, and the orchestrator does not get to assert
infrastructure it has not touched. (Same class as the `middlesex.ca` 200-with-"Page not found"
and the parked `viamonde.ca`: the difference is that this one came from me.)

## 60. ⚠⚠ THE HEALTHLINE SPLITS A REGION INTO TWO, AND THE SECOND HOLDS THE WORST-SERVED TOWNS

**Measured in Niagara.** `hnhbhealthline.ca` serves the region as **two separate values** —
`region=Niagara` and `region=NiagaraNorthWest` — which return **different records**. And
**Grimsby, Lincoln and West Lincoln appear ONLY in NorthWest.**

Those are the same three municipalities that have **no Ontario Works counter, no fixed-route
transit, and an explicit in-town exclusion on specialized transit**. **A single-region sweep
reports the worst-served corner of the area as empty** — the failure compounding exactly where a
family has the least to fall back on.

**The rule: enumerate a platform's REGION PARAMETER before sweeping it**, the same way the cap is
established empirically. An area is not one value just because it is one area.

### ⭐ And the two-runs trap now has a MACHINE-READABLE discriminator

v1.14 says healthline listing pages render two alphabetical runs under one heading and the
restart IS the region boundary — detectable only by eye. **It is detectable in the markup:** the
repeaters are **`rptRegionalServices` vs `rptOtherServices`**, separated by the literal label
*"These services are located outside of Niagara, but provide service to Niagara."* Caught live on
one node where reading them as one list turned **2 in-region records into 7**.

Nobody needs to spot an alphabetical restart again. Split on the repeater id.

## 61. ⚠ TWO SKINS OVER ONE BACKEND HAVE DIFFERENT CAPS — do not carry a sibling's number

I relayed "the cap is 500" to the Niagara agent from the Ottawa and Waterloo measurements.
**Wrong for that instance.** `niagara.211centralsouth.ca` is the same WordPress + Findhelp
`dataportal` plugin over the same province-wide 211 database — and **pages 20, 21, 25, 30, 40,
44, 50 and 55 each returned a full 25**, with 60+ empty. **≥1,400 records for one query.**

**A cap is a property of the DEPLOYMENT, not of the platform or the backend.** Establish it per
instance, every time, by direct high-page probe — and note the agent did it *independently of its
own harness*, which is what caught it.

⚠ **Two more silent-failure modes from the same probe, and both invert a defence this project
already uses:**
- **`latitude`/`longitude` are MANDATORY; zeros silently widen the query to province-wide.** A
  search with `latitude=0` returned Toronto, Peel and London records for a Niagara sweep.
- **Sustained paging triggers a 429 with a 228-byte body that reads as "0 results"** — and **the
  LEGITIMATE empty page is 160 bytes.** So a `len > 500` block-detector treats a real empty page
  as a block and backs off forever, while treating the 429 as data. **A size threshold is not a
  block detector**, in either direction. That is the counterpart to the nav-only partial render
  (item 46): size tells you nothing at either end of the scale.

## 62. A LIVE RECALL DEFECT IN THE INDEX ITSELF — the region-wide service scoped to one town

Niagara's **region-wide specialized-transit record (94190774) carries `Service Area(s): Pelham`**.
A caregiver in the other **eleven** municipalities searching by need will never be shown the
service that covers them.

This is not our defect and we cannot fix it — but it is a fact about the instrument that changes
how its output is read: **an index's own catchment field can be wrong in the narrowing direction**,
which means a record's ABSENCE from a municipality's result set is not evidence, and a sweep that
searches per-community (correctly) will miss exactly the region-wide services that matter most.
**Search per community AND region-wide, and diff the two.**

## 63. ⭐ THE PUBLIC-ACCOUNTS REGISTER IS FUNDED-YEAR EVIDENCE — ⚠ AND I OVERCLAIMED IT AS CURRENCY

Item 49 found the register. Niagara found what it is actually *for*: the FY2024-25 schedule
(15,571 rows, `Payment Detail` = programme name) is **dated first-party proof that a body was
operating in the funded year** — for every provider at once, in one fetch.

### ⚠ CORRECTION (2026-08-21) — this item said the register "attacks the six-test bar's weakest leg". It does not.

**Measured in London, and it is a clean refutation.** **Craigwood Youth Services closed in
December 2024 after seventy years — and it sits in the 2023-24 Public Accounts as a funded MCCSS
recipient.** Both its domains now serve an **HTTP 200 cPanel default page**.

Nothing about the register was wrong: Craigwood *was* operating in the funded year. **The
overclaim was mine.** A public-accounts schedule proves operation **in a fiscal year that ended
one to two years before you read it** — which is precisely the trust window that the standing
rule about registries already rejects (*"a provider registry is STRONG for existence and
catchment, WEAK for currency"*).

**Restated correctly: the register is a strong ENUMERATION instrument and an EXISTENCE instrument
at a stated past date. It is not currency evidence, and a body's presence in it must never
substitute for a dated first-party artefact.** Its real value is that it names bodies no index
carries — which is what it did.

That matters because it enumerates a whole provider set in one fetch. Niagara got it wholesale: Brain Injury Community Re-Entry
$7.28M under `Acquired Brain Injury`; five Community Living bodies at $9.3M–$24.7M; CMHA Niagara
$8.2M — **none carried**. Plus the Region's own lines, invisible on any Region page: **$102.8M
Long-Term Care · $980,991 Assisted Living in Supportive Housing · $6.78M Community Support
Services.**

⚠ **And the Ottawa cross-register measurement reproduced independently**: a body sits in the DSO
funded-services register with **no public-accounts line**, while another sits in both. Neither
register alone enumerates the provider set — **use them together, and treat either alone as a
seed set.**

## 64. ⚠ AN ELIGIBILITY CLAUSE THAT IS GENEROUS AND A REPAYMENT CLAUSE THAT IS A TRAP

**Niagara's tax-deferral by-law, read in full rather than from the Region's summary page — which
understates it twice.** The ODSP branch has **NO AGE FLOOR** (squarely in the 0–65 band), and it
covers a person **"in receipt of, *or has made application for*"** ODSP. **A pending application
qualifies.**

Paired with repayment trigger 3(a)(v): **if that ODSP application is later REJECTED, the whole
deferred balance falls due at once.**

Both halves must ship together, and the row is wrong if it carries either alone. This is the
policy-contradicts-the-page pattern (item 38) reaching its most consequential form: the page
under-sells who qualifies, so a family does not apply — and the by-law contains a condition that
can convert a deferral into an immediate debt, which no summary mentions.

## 65. TWO SELF-CORRECTIONS TO SCRAPING TECHNIQUE, both caught mid-run

- **A link regex requiring a DOUBLE-QUOTED `href` under-recalled 5×.** An A-Z index looked
  client-side at **37 links**; quote-agnostic it returns **172** — and the re-run found three more
  programmes and two more broken links. Unquoted and single-quoted attributes are ordinary HTML.
- **⚠ AN MD5 OF THE 404 BODY IS NOT A STABLE DETECTOR.** The body **embeds the server clock**, so
  the hash rotates every minute and a hash-based "is this the 404 page" check silently stops
  matching. Use the `<title>` and the stable body length instead.

Both were surfaced by a sub-agent and reproduced by its parent rather than taken on trust — the
same discipline as item 25.

## 66. A DATED CLOSURE AND A STALE BANNER, in one area, both needing the both-windows rule

- **Niagara Renovates is CLOSED for 2026 — both streams — reopening 2027**, stated first-party.
  The row must read true on both sides of that: *"closed for 2026, reopening in 2027"*, never
  *"apply here"*. ⚠ And its **multi-unit LANDLORD stream** is a shape the wave has not seen: up to
  **$5,000 per application as a grant that is never repaid**, inside a forgivable loan — but **a
  disabled tenant cannot apply; only their landlord can.** Filed under
  `/government/incentive-programs/`, not under housing.
- **A stale COVID "facilities are closed to the public" banner sits on all six Community Service
  Office pages** — the dead-banner class again (item 26), here on the six counters that serve
  twelve municipalities. Not a closure, and a row that repeats it would tell families the door is
  shut.

## 67. ⭐⭐ A NEW COVERAGE-GRID CELL: the medical/disability ADDITIONAL-BEDROOM provision in RGI housing

**We carry this for NO area, and Durham's housing access system publishes three distinct
disability provisions inside it.** From DASH's own pages:

- **a Medical Request for an Additional Bedroom** — *"a room required to store large medical
  equipment"*; *"a spouse needing a separate room due to a chronic condition or disability"*;
- and, **only on the RGI page and not the DASH page**, *"you are disabled and looking for a
  roommate"*;
- alongside the modified-unit gate — *"using a mobility aid… does **not** automatically qualify"* —
  which is the kind of clause a family reads as a refusal when it is a criterion.

Per Phase C2's own rule — *"a cell the grid lacks is a finding"* — **this is a 29th cell**, and
adding it means dispositioning it across all eleven areas, which is exactly what the rule
intends. **Held for the grid phase rather than added now**, because adding it mid-wave creates
eleven undispositioned cells while five areas are still being swept.

⚠ The context that makes it matter: the same Durham report shows Special Priority is one of only
two routes that actually reaches housing, against *"not uncommon… to wait ten years or longer"* —
**10,785 on the list and 182 housed in 2024.** An extra bedroom for medical equipment is not a
detail when the queue is a decade long.

**A second cell candidate from the same sweep:** child-care fee subsidy's **special/social-need
route**, whose real test lives only in a request-only PDF — it covers *"the parent's illness or
disability that limits their ability to care for the child"*, so **a disabled PARENT who is
neither working nor studying qualifies.** The web page shows four words. Layer 1 models the
disabled child; this is the disabled parent, and it is a different door.

## 68. THE ACCORDION TRAP IS PLATFORM-DEPENDENT — and on Umbraco it is free to defeat

**Measured in Durham**: `durham.ca` is Umbraco and **ships every collapsed accordion panel in the
served HTML.** The measured trap there — only one of four Special Needs Resourcing agencies
visible — is **fully recoverable with `curl --compressed` + grep**. All four agencies, the OAP-D
consortium paragraph, all eight OW benefit categories, all five long-term-care homes and all nine
housing accordions came back that way.

Against Waterloo, where **GovStack/eSolutions sites hide content in accordions that a rendered
read genuinely misses** (ten measured hits, including a tax deferral in accordion 9 of 10) — and
where the same sweep found a Region-funded ODSP dental top-up, a route for **dependent ADULT
children** of ODSP recipients, and an emergency dental benefit for people **on no assistance at
all**, in accordions 7 and 8 of 8.

**The rule: identify the CMS, then choose the technique.** Umbraco → raw HTML is complete.
GovStack/eSolutions → raw HTML is required and the sitemap is not enough, because
`forms.<town>.ca` and CMS origin hosts are absent from it. **A rendered-text read of a municipal
page is unreliable on both, in different ways.**

## 69. ⚠ A SITE SEARCH THAT MANUFACTURES FALSE ABSENCES — six queries, byte-identical bodies

**`durham.ca`'s Cludo site search is a JS shell.** Six unrelated queries returned **byte-identical
bodies**, and its API 401s because no key is in the page. Every query "succeeds" and every query
returns the same nothing.

Third mechanism this wave that manufactures a well-formed empty answer, after the live-shell CIOC
index (item 55) and the AJAX endpoint that returns "No Resources Found" on a missing parameter.
**Coverage had to come from elsewhere** — a 2,407-URL sitemap, the **813-entry by-law register**
(which yielded two programmes with no service page at all), and an eSCRIBE `GetSearchData.asmx`
enumeration of 30 committee meetings and 180 agenda items.

**The test that catches all three: run two UNRELATED queries and diff the bodies.** Identical
bodies mean the search is not searching.

## 70. THREE CONTRADICTORY DEADLINES FOR ONE PROGRAMME, ACROSS TWO FIRST-PARTY SOURCES

Waterloo's Ontario Renovates publishes **Dec 1 on the web page, Nov 15 on page 1 of the fact
sheet, and Dec 1 again on page 2 of the same fact sheet.** A missed deadline is a year lost.

With three more from the same pair of sweeps, all first-party self-contradictions:
- **the Region's own page calls a DEFERRAL a "rebate"** — it is a lien repaid on sale, and the
  words mean different things to someone deciding whether they can afford to apply;
- **two Region pages give different waitlists for one programme** (2–3 years vs 3–4);
- **one township mislabels its POLICY as an application form**, so a family downloads a document
  it cannot submit.

**The rule: where one publisher contradicts itself, the row carries the SAFEST reading and says
the source disagrees** — the earliest deadline, the longest waitlist, the correct instrument —
and the disagreement goes in the notes so the next refresh does not "fix" it back.

## 71. ⚠⚠ READ ELIGIBILITY FOR EXCLUSIONS, NOT ONLY FOR INCLUSION

**The sharpest instance of the title-vs-eligibility rule measured on this project**, because it
inverts the usual direction. A Durham supportive-housing programme reads as an excellent match —
until its own eligibility says it **"cannot accommodate individuals who have a significant
cognitive/intellectual impairment as a primary diagnosis or who are in need of ongoing medical
services."**

**Developmental disability is the excluded condition.** The population this project exists for is
the population that programme turns away. Its sibling programme is forensic-only.

Every earlier instance of this rule was about a candidate being *narrower than its title*
("Developmental Disabilities Employment Skills" requiring work without a support worker;
"Independent Living" requiring a permanent PHYSICAL disability). This one is about a candidate
that is **in-scope on every positive test and disqualified by a negative one.**

**The rule: a candidate whose eligibility prose you read only far enough to confirm relevance is
a candidate you have not read.** Read to the end, and read for the word "cannot". Now in the
shared finder brief under six-test #4.

## 72. ⭐ eSCRIBE's `GetSearchData.asmx` — council business for ANY Ontario municipality, free

At **`pub-<name>.escribemeetings.com`**, the `GetSearchData.asmx` endpoint plus `PastMeetings`
**enumerates committee meetings and agenda items directly** — one Durham sweep pulled **30
meetings and 180 agenda items** at **zero WebSearch cost**.

**This is the standing answer to a JS-shell site search**, and this wave has measured three of
those. It also feeds the modality that most needs it: *local news + council/staff reports* is the
only one that sees what is new, ending or just changed, and it is the modality where a thin
result reads as "nothing changed" rather than as a failed sweep.

Promoted into the shared finder brief so every remaining sweep inherits it rather than
rediscovering it.

## 73. THE NAME IS DEAD AND THE SERVICE IS ALIVE — trace the successor before writing the absence

**Durham's domiciliary hostels.** The Region's own archived page: *"long-term, supervised shelter
for adults with psychiatric or related disabilities… 13 domiciliary hostel beds at two
locations."* The **name** is dead — zero hits for `domiciliary`/`hostel` across four years of
council business and no such page in a 2,407-URL sitemap. The **service** is alive under
Lakeridge Health, joined to the old programme by **the same phone number, the same "live
co-operatively with others" wording, and the same population** — and now charging *"rents aligned
with social housing rates"* rather than a per-diem.

**So the honest disposition is neither "it exists" nor "it is gone".** The programme class we were
looking for (a municipal per-diem subsidy) genuinely does not exist in Durham; the service a
family needs does. **Do not write a per-diem row, and do not write an absence** — write the
successor, and say the Region's funding role is unresolved.

This is item 42's *"before recording a dissolution, look for a live successor"* applied to a
programme rather than an organisation, and the joining evidence is worth naming: **a shared phone
number is stronger provenance than a shared name.**

## 74. ⚠⚠ THE FORM NARROWS THE DISABILITY AND EXEMPTS THE RDSP — and neither fact is on any web page

**The single most consequential row-level finding of the wave.** London/Middlesex's Ontario
Renovates application form carries two conditions that appear on **no** public page:

1. **"All requested accessibility modifications must be directly related to a household member's
   *PHYSICAL* disability."** Every web page says only *"persons with disabilities"*. That is a
   scope fact — it decides whether the programme reaches this project's population at all.
2. **"Total household assets (*excluding RRSP's, RDSP's*, RRIF's, RESP's…) cannot exceed
   $30,000."** ⚠ **The RDSP is very often a disability household's LARGEST asset.** A family
   reading the web page — which states the $30,000 ceiling without the exemption — concludes they
   are over the line and does not apply.

**This is what the read-the-form rule is FOR.** Items 29, 38 and 45 established that the policy
and the form carry terms the page omits; this is the case where the omission both **excludes** our
population on one axis and **wrongly excludes** them on another. A row built from the web pages
alone would be wrong in both directions at once.

⚠ **And the same programme's second defect is page-specific, not house style**: the County's page
drops the word "forgivable" (`grep -ci forgiv` = **0** on the page, **7** in its own linked form)
AND splits the envelope so accessibility work reads as capped at $5,000, where the form is one
$25,000 forgivable loan for repairs *and/or* accessibility. The County's Down Payment page *does*
say "forgivable" — so this is one page written badly, not a publisher convention, and the row
should say so.

## 75. ⚠ eSCRIBE'S GET SEARCH RETURNS A CONVINCING `iTotalRecords:0` — use the hidden POST

**Measured the same day eSCRIBE was promoted into the shared brief, which is the useful part.**
Its **GET search form returns a well-formed `iTotalRecords:0`** while a **hidden POST full-text
search returns real results** — and the defect **transfers unchanged to another municipality's
eSCRIBE portal**, so it is a property of the platform, not of one deployment.

Fourth mechanism in this wave that manufactures a well-formed empty answer, after the live-shell
CIOC index, the AJAX endpoint missing a required parameter, and the JS-shell site search. **A zero
from a search you did not verify against a known-present term is not evidence.** The brief now
carries the correction alongside the instrument.

## 76. ⭐ A DRUPAL SITEMAP OMITS THE ENTIRE DOCUMENT LAYER — HEAD-scan `/media/<N>/download`

**2,460 files, 485 of them PDFs, indexed in about two minutes**, producing three of one sweep's
best findings. A municipal sitemap enumerates **pages**; the fee schedules, application forms,
policies and staff reports are **files**, and on Drupal they are addressed by numeric id.

This is the counterpart to the Waterloo finding that `forms.<town>.ca` and CMS origin hosts are
absent from the sitemap. **Stated generally: the sitemap is an index of the narrative layer, and
every number a family needs lives in the document layer.** Now in the shared brief.

## 77. TWO FINDINGS THAT ARE NOT ROWS BUT CHANGE WHAT AN ANSWER SHOULD SAY

- **London is the ONLY covered service manager without a residential-care per-diem programme** —
  a verified absence established with positive controls (the same method found it present
  elsewhere). That is a grid cell answered honestly rather than left blank, and it is the kind of
  cross-area fact only the symmetry audit would otherwise surface.
- **The City's own committee report on the OW psycho-vocational assessment route: "230 individuals
  had a psycho-vocational assessment… 155 were granted ODSP… average length of time in receipt of
  Ontario Works prior to grant was 13.7 YEARS."** Published in one committee report and nowhere
  else. It does not become a row — but it is exactly the kind of fact that should shape how the
  system talks about the OW→ODSP route, and E2's refresh method should know where it lives.

⚠ **And a retraction recorded rather than tidied away**: a sub-agent asserted a COHB absence and
then **refuted it itself later in the same run** — COHB sits on the County's richest page,
**linked from nothing**. The self-refutation was kept in the file. An unlinked page on a live site
is a standing hazard for every sitemap-driven sweep, and the honest record of the miss is worth
more than a clean file.

## 78. ⛔ OWNER DECISION (2026-08-21): the 211 family stops being a discovery instrument

`211ontario.ca` serves `User-agent: ClaudeBot` / `Disallow: /`; `ementalhealth.ca` and
`esantementale.ca` carry the same plus `Content-Signal: ai-train=no, use=reference`. Four sibling
hostnames return **403 on `robots.txt` itself**, so their directives are unknown — recorded as
unknown, not assumed.

**Decision: stop.** No automated enumeration of the 211 family, and no hunting for an
unprotected endpoint behind their gates. Full record and the options considered:
`notes/w1_robots_compliance.md`.

**What survives, and why it is not a workaround:** candidates already surfaced stay, confirmed
**first-party on the organisation's own site** — which the six-test bar always required, since a
directory record was never permitted as the stored citation. The index was a POINTER; it is now
only a pointer we no longer generate.

⚠ **The cost, stated rather than absorbed.** The community index was **the single biggest
shippable contributor of any modality measured** (31 finds in one area). Its irreplaceable
property was **discovery BY NEED** — reaching bodies whose disability hook exists only in
eligibility prose that no keyword search touches, measured at **37% of records in one area and
76% in another.** Every affected area's dossier must say that its absences are weaker than they
would have been, and the runbook's modality table needs `02_211index` rewritten rather than
deleted: the healthline family, the three provincial registers, municipal sites and the
provider-own-site leg are the replacements, and they have their own gaps.

**The finder's conduct is the standard to keep**: it stopped on discovery, did not look for a way
around, attached an own-site URL to every affected candidate, noted that its own requests carried
a browser UA so no directive addressed to its client had been violated — and raised it anyway.

## 79. ⚠ ONE DATASET, SEVERAL PUBLISHED SUBSETS — a skin is one WITNESS but not one ENUMERATION

Item 52 said the 211 hostnames are skins over one dataset, so "two-index corroboration" can be one
witness twice. **Pass 3 refines that, and the refinement cuts the other way for RECALL:**

`cneo-nceo.ca` is confirmed a skin — same 8-digit ids, verbatim-identical record bodies. **But the
skins do not serve the same SET.** Nine of twenty-five records one skin returned for a node are
**absent from another skin's complete 134-record enumeration of that node**, because the taxonomy
trees and the record→topic mappings differ per skin. And the id spaces are three-way different:
on one skin `id=4` is "Crisis lines for abused people"; on another it is the entire Disabilities
category.

**So: one dataset, several published subsets. One witness for CORROBORATION — not one enumeration
for RECALL.** Both halves matter and they point opposite ways: you may not count two skins as two
sources, and you may not treat one skin as having covered the dataset.

## 80. A NAV-CRAWL CANNOT CLOSE A LARGE MUNICIPAL SITE — rank the cache instead

**Measured, and it is the honest end of a thread the wave chased through three passes.** The
ottawa.ca crawl queue went **276 → 63** (apparently converging) **→ 1,235** the moment the
crawler crossed into unexplored sections. Pass 2's "276 queued" understated the work **by over an
order of magnitude**, and pass 3's verdict is that **the gap cannot be closed this way at all.**

**The replacement method, which produced both of that pass's ottawa.ca finds: crawl wide, then
RANK THE CACHE BY DISABILITY-KEYWORD DENSITY.** Both finds sat in `living-ottawa/` — **not** in
`family-and-social-services/`, which is where three passes had been looking.

Also quantified on the same crawl: **105 `?page=` query-string nodes, none of them in the
pass-1+2 corpus**, and a **58% client failure rate over 1,135 pages** — independently reproducing
the 55% from item 46.

## 81. TWO ROWS THAT ARE RIGHTS, NOT SERVICES

Pass 3's best finds are both by-laws, and neither is a programme anyone applies to:

- **Ottawa's Vehicle-for-Hire By-law 2016-272** — 21,201 words, and an enforceable rights set for
  anyone registered with Para Transpo: **priority dispatch at the metered fare** (s.45), a duty to
  come to the accessible entrance and wait three minutes (s.41), mandatory mobility-aid
  securement, a scent ban (s.42), guaranteed return-trip booking (s.43), and **a 24-hour duty to
  report a driver's refusal to the Chief License Inspector** (s.74). The register had carried it
  as a LEAD reading *"none stated — not read by finder"* in every field.
- **The Tenant Support Registry (By-law 2020-255)** — landlords **must** maintain a registry of
  tenants requesting disability support, covering emergency evacuation, pest-treatment
  preparation and complex documents, enforced by the City.

Zero hits for either in `data/`. **A right a family can invoke is worth as much as a service they
can apply for, and the by-law layer is where those live** — which is the third distinct thing the
by-law modality has now produced, after the policy-vs-page contradictions and the fee schedules.

## 82. ⚠⚠ A SINGLE-SOURCE ABSENCE, CORRECTLY DERIVED AND WRONG — the worked example, left visible

**The best self-correction of the wave, and the agent left it in place rather than tidying it.**
It recorded a verified absence — *Lacrossing Barriers runs nothing in Durham* — sourced properly
from **the organisation's own Ontario page**, which is the strongest single source the bar names.
Then it **refuted itself** from a different body's site: Abilities Centre publishes *"Lacrossing
Barriers at Abilities Centre"* with a December 2025 registration date.

**True at its grain, wrong about the world.** The org's own page was incomplete about the org.

**This is the absence bar's own "own-site leg" rule failing in the one way the rule cannot
protect against**, and it sharpens the rule rather than replacing it: **an own-site leg is
necessary and not sufficient. A programme can run in a place its operator does not list.** The
second leg is the HOST — sweep the venues, hubs and partner organisations that would be running
it locally, not only the programme's owner.

## 83. THE SWEEP CARRIED THE ORGANISATION AND NOT ITS PROGRAMMES

**Measured in Durham on Abilities Centre**, and it is a whole-layer miss rather than a row miss.
The body was already surfaced; what was not was **anything it runs** — a Membership Assistance
Program accepting an **ODSP statement** as proof, Wheelchair Basketball, six Therapeutic
Recreation streams, ASAD, and **"TR in Summer"**: four two-week blocks, weekdays 09:00–15:00,
ages 14+, **free for students of both school boards**, published only inside a fee table.

**A free full-day summer programme for disabled youth is exactly the kind of row this project
exists to surface**, and the sweep had the organisation the whole time.

**The rule: "we carry this body" is not "we carry what it does."** When a candidate is an
organisation, the sweep is not finished until its **programme list** has been enumerated — and
`already_carried = yes` is the moment to check that, not the moment to stop.

## 84. FIVE MORE INSTRUMENT FACTS, all cheap and all measured

- **Two new blocked-200 variants**: a **WordPress password gate returning 200 with a 400 KB body**
  (unobtainable by fetch, needs a browser), and a **parked Squarespace domain**. The list is now
  fifteen.
- **When `/sitemap.xml` 404s, try `/sitemap`.** One character, and it worked.
- **A 406-on-every-path Joomla site can still be fully readable** — a 231-club enumeration came
  out of a single response.
- **`wp-json`'s `modified` field refutes a stale copyright line for free** — currency evidence
  without a second fetch.
- ⚠ **A SAME-PROVINCE NAMESAKE TRAP**: ParaSport Ontario's "Brock Niagara Penguins" is **Brock
  UNIVERSITY**, not Brock Township. The standing rule is *append "Ontario" to every search*, aimed
  at UK and US namesakes; this one is inside Ontario and that rule does not catch it. **A place
  name that is also an institution name needs the disambiguation done by hand.**
- **Lakeridge Health has relaunched onto `lh.ca`** — every `lakeridgehealth.on.ca` deep link
  gathered in this wave needs repointing, and the standing relaunch rule applies: **after a
  relaunch a 404 means "URL moved" until proven otherwise, never "programme ended."**

## 85. A CATCHMENT PHRASE THAT MEANS LESS THAN IT SAYS — "Durham (Pickering to Newtonville)"

`loc_kerrys_place` carries 31 municipalities and **none in Durham**, while its own page reads
*"East Region Covers Durham (Pickering to Newtonville)"*.

⚠ **The obvious fix is wrong.** "Durham Region" as a flat value would over-claim: the parenthetical
is **the lakeshore corridor**, and it **excludes Brock, Scugog and Uxbridge** — the three rural
townships that already have no municipal recreation subsidy and no snow assistance.

This is runbook v1.14's *"a catchment fix can over-claim exactly as the original under-claimed"*,
caught before it shipped. **When an org states its catchment with a qualifier in brackets, the
qualifier IS the catchment** — and the agent that found it flagged the trap rather than proposing
the tidy value.

## 86. ⭐⭐ THE COUNCIL MODALITY EARNED THE WHOLE WAVE — twice in one sweep

**Two facts, both invisible on every public-facing page, both found only by enumerating agenda
packages.**

1. **The Voyago contract is EXTENDED to 31 August 2027**, not expiring in ten days as three
   earlier passes had recorded. Found in a memorandum inside a 107-page agenda package.
   ⭐ **And a SERVICE EXPANSION nobody was hunting for came with it: Sunday and holiday
   specialized transit from September 2026.**
2. **⚠ NT+ is re-certifying its ENTIRE specialized-transit user base with a 30 AUGUST 2026
   deadline** — *"if you do not reapply by August 30, 2026, you are off the program"* — reported
   in a municipal accessibility-committee's minutes by a member who is herself a rider. **The
   transit operator's own public pages carry no warning of it.**

The second is the argument for this modality in one sentence: **a deadline that removes a
family's transit, announced in committee minutes and nowhere a family looks.**

⚠ **AND THE SEARCH WOULD HAVE MISSED BOTH.** Searching the eSCRIBE corpus for "Voyago" returned
**zero 2026 hits.** The answer was reachable only by **enumerate → download → grep**. Two more
measured defects in that endpoint, on top of item 75's GET-returns-zero:
- **multi-word queries OR-match and return the whole corpus** (3,448 "hits" against a 3,452-item
  corpus — a result set that is not a result set);
- **a large `iTotalRecords` can serve ONE row, with `iDisplayStart` ignored.**

**The rule: on eSCRIBE, ENUMERATE VIA `PastMeetings` — DO NOT SEARCH.** Download the packages and
grep them locally. Search on that platform is worse than useless: it returns zero when the answer
is there, and the whole corpus when it is not.

## 87. FOUR MORE INSTRUMENTS AND ONE NAMESAKE TRAP INSIDE ONE MUNICIPALITY

- **BLOX/TownNews `f=rss` site search is a free local-news endpoint** — worth trying on any
  regional paper before spending WebSearch.
- **WebFetch refused a host `curl` loaded fine** — the client-fingerprint rule (item 30) running
  in a fourth direction. Vary the client; never conclude from one.
- ⚠ **"Windrow" in a Lincoln by-law means a TREE LINE in a woodlot**, not a snow ridge. A
  keyword that is a term of art in one domain and a different term of art in another will produce
  confident, wrong hits — and "windrow" is the standard search term for municipal snow assistance
  across this entire wave.
- **`niagararegion.ca` has a REBUILD IN FLIGHT** — every URL gathered from it in this wave needs a
  re-verification pass before the gate, per the standing relaunch rule (a 404 after a relaunch
  means "URL moved" until proven otherwise, never "programme ended").

## 88. A ROW THAT MUST NOT SAY WHAT IT KNOWS — three allocated places

**Fairview, Grimsby** (Inclusion West Niagara, 21 August 2026): a licensed home built so that
**three eighteen-year-olds ageing out of children's services can stay together.** It is exactly
the kind of thing families search for, and **the three places are already allocated.**

**Publishing it as available capacity would be cruel and false.** The row exists — the home is
real, the model is real, and a family should know Inclusion West Niagara builds this way — but it
ships **with the allocation stated**, not as a vacancy. Filed alongside the standing rule that a
row can be factually right and still wrong on the day someone reads it.

## 89. ⚠⚠ A BRANCH NAMED FOR TWO REGIONS WHOSE CHILDREN'S STREAM SERVES ONLY ONE

**"CMHA Waterloo Wellington" does not serve Waterloo children.** Its adult services here are real
(Cambridge and Kitchener addresses). But `/services/children-youth-families/` says verbatim
*"Our services are provided in **Guelph and Wellington County**"*; its SSAH/MFTD stream requires
*"living in Wellington County"*; its short-term crisis stream requires *"Guelph-Wellington"*; and
its care-and-treatment classes run through the Upper Grand and Wellington Catholic boards.

**A body whose NAME contains the area, and whose children's programmes exclude it, is the most
mis-writable fact in an area** — and it independently corroborates a separate finding that
Waterloo's SSAH agent sits in Mississauga.

**The rule: a two-region name is a claim about the ORGANISATION, not about any programme it
runs.** Check catchment **per programme stream**, not per body — and the streams most likely to
diverge are exactly the children's ones, because they are funded through school boards and
ministry envelopes with their own boundaries.

## 90. ⭐ A NEGATIVE EDIT IS A DELIVERABLE — recording a row you must NOT "fix"

`dsontario.ca/funded-services` names Kerry's Place under **Peel, Halton, Wellington and Dufferin
— and omits it under Waterloo.** So `loc_kerrys_place` must **NOT** gain Waterloo, and the agent
recorded that as a finding in its own right: *"this absence protects a row someone will otherwise
fix."*

This is the counterweight to the catchment-under-claim work that has dominated the wave (six rows
naming an area their filter omits). **The register is now surfacing candidates for EXTENSION so
consistently that the reflex to extend is itself a hazard** — and a well-evidenced "do not extend
this one" is worth as much as an extension.

Same shape, differently sourced: **Bob Rumball** appears under "Waterloo Region:" in that register
while **its own site never says Waterloo** (`wp-json` search across 97 pages returns `[]`). Filed
as a CANDIDATE with both sides quoted and one phone call named — **not** as a correction.

## 91. TWO POPULATIONS ONE WORD APART, AND MERGING THEM MISROUTES FAMILIES

Phase A flagged the **Old Order Mennonite** community in Woolwich and Wellesley as a structural
fact. The snowball sweep found a health-centre programme, *Gesundheit für Kinder*, serving **Low
German Speaking Mennonites from Mexico and Latin America** — **a different population**, with a
different language, a different migration history and different service needs.

**Both are real, both are in this region, and a row that merges them sends families to the wrong
door.** Recorded because the distinction is invisible to any keyword sweep: one word, "Mennonite",
covers two communities that a service designs for separately.

## 92. FOUR MORE CLIENT-SIDE TRAPS, one of which kills an agency outright

- ⚠⚠ **`Community Care Concepts` serves NO WORKING TLS AT ALL** — `curl` exit 35 on https, **200
  on http**, `r.jina.ai` 422s. **Any https-upgrading tool records this live agency as dead.** It
  is the volunteer-transport provider for three townships with no conventional transit; a false
  death here removes the only ride those families have.
- **A live 200 whose ENTIRE BODY is *"Information on our Autism Services coming soon!"*** — two
  years stale. A page that exists is not evidence a programme runs, in its purest form.
- **Second parked-domain trap in one area**: `wcsonline.ca` returns a clean 200 that is a **French
  e-commerce catalogue**. The real domain (`.org`) was recovered from an `href` on the
  municipality's own site — which is the reliable route: **reach an org's domain from a
  third-party link, never from a guess.**
- **Bot-verification cleared by a browser where `r.jina.ai` returned the interstitial-200** —
  the client-fingerprint rule again, now measured in five directions.

⚠ **And a whole-axis gap the snowball caught:** the word **"hospice" appeared ZERO times across
the entire prior Waterloo pool**, while Hospice Waterloo Region provides *"all programs and
services to residents of the Region of Waterloo at no charge"*, **"regardless of age"**, with
self-referral and a caregiver-respite Day Away Program in two cities. The hospice-palliative axis
exists precisely so this does not happen — evidence that assigning an axis is not the same as
sweeping it.

## 93. ⭐ THE WAF FILTERS PAGE ROUTES, NOT UPLOADS — and it settled a four-month-stale absence

**Community Care Durham's host 403s `curl` AND `r.jina.ai`.** The route that worked: a **browser**
read the page, **one JS expression** harvested the PDF `href`s, and those **`wp-content/uploads/`
paths then served to plain curl**.

**The rule: a WAF that blocks page routes very often leaves the uploads directory open.** Get the
file paths however you can, then fetch the files directly — no browser session needed for the
part that carries the content.

**What it settled**: Assisted Transportation is **LIVE**; the index record saying it was suspended
was **four months stale**. Two dated PDFs did it — a fee schedule *"Effective April 1, 2026"* and
a 1 August 2026 sheet routing clients **into** the service. It also recovered **an 18+ floor on
all that agency's transportation**, and a **hardship fee cap ($84 + $0.63/km per round trip) for
monthly life-sustaining treatment that appears NOWHERE on the website.**

## 94. ⚠⚠ THE PRINTED NUMBER AND THE `tel:` LINK ARE DIFFERENT NUMBERS

**Family Counselling Centre Niagara's own page prints `905-937-3226` and links it to
`tel:905-937-7731`.** **Tapping dials a different line than reading.**

Half this project's users reach a page on a phone, where the tap is the whole interaction. A
verifier who reads the number — the correct, diligent thing — records the one a desktop user
would dial and misses the one a phone user actually gets.

**The rule: for every contact number, read the `href` as well as the text.** It is one grep
(`tel:`) and it is now a required leg of six-test #5. Sits beside the measured case where a live,
answered, correct number was published under the wrong label — a patient-relations line shipped
as intake.

## 95. ⭐ A NON-211 CURATED DIRECTORY — a partial replacement for what the 211 stop cost

**`noht-eson.ca` (Niagara Ontario Health Team) — zero hits in `data/` and zero across all
nineteen prior Niagara finding files.** A curated service directory, 24 category pages, four
modified 2026-08-18, 18 still unread.

**This matters beyond Niagara.** The 211 stop (item 78) cost the wave its discovery-by-need
instrument, and the recorded replacements were the healthline family and the provincial
registers. **An Ontario Health Team's own curated directory is a third kind** — locally curated,
recently maintained, and outside the 211 backend entirely. **Check for an OHT directory in every
remaining area**; there are 57 OHTs province-wide and this is the first one any sweep has looked at.

## 96. THREE MORE WAYS A BODY GETS MERGED OR MISPLACED

- **NTEC Regional Respite serves SIX of twelve municipalities and its own page says so** —
  *"Resides in Fort Erie, Niagara Falls, Pelham, Port Colborne, Thorold, or Welland"* plus *"No
  other respite supports are being utilized."* An earlier pass had it at medium with the honest
  note *"I did not read its full eligibility prose."* **No regional page states the catchment.**
- **The "twelfth municipality" gap is actually THREE**: Niagara Falls, Niagara-on-the-Lake and
  Thorold have **no Community Living body**; the five agencies' first-party catchments cover nine.
- **Niagara has THREE separate brain-injury organisations** — Brain Injury Community Re-Entry, the
  Brain Injury Association of Niagara, and the Brain Injury Association of Fort Erie. **Do not
  merge them.** Three bodies with similar names in one region is the mirror of item 91's two
  populations one word apart.
- ⚠ **`clnf.ca` resolves to a real, well-built Community Living site 400 km away in North
  Frontenac** — the domain-probe form of the append-"Ontario" rule. A plausible acronym domain
  that loads cleanly is not the body you were looking for.

## 97. TWO CONCURRENCY HAZARDS THE WAVE ACTUALLY HIT

- ⚠ **A sibling agent OVERWROTE another's helper script in the shared session scratchpad
  mid-sweep.** The failure mode is the dangerous one: **silent empty output, exit 0 — not a
  crash.** The brief already says *namespace every helper file per agent, never bare `/tmp`*;
  this is that rule being broken and the cost being invisible.
- **Another agent navigated a browser tab a sibling had reused rather than created.** Second
  instance this wave. **Always pass a `tabId`, and create your own tab.**

Both were logged by the agents that suffered them rather than discovered later, which is the only
reason they are recorded at all.

## 98. THE RECALL LOSSES OF THIS WAVE, STATED RATHER THAN ABSORBED

Three, and each was named by the agent that hit it:

1. **The 211 family** — owner decision, and the biggest. Discovery by need, gone.
2. **`durhamregion.com` is unreachable by this user agent** (hard API error) — **the dominant
   local-news corpus for all eight Durham municipalities**, removed from the one modality whose
   job is dated local news.
3. **Special Olympics Ontario's Niagara communities** — page-builder content invisible to REST,
   sitemap index 404s at 273 KB. **A blocked source, not an absence.**

**Each is a hole in a specific area's coverage and each dossier must carry it.** The wave's
convergence claims are only as good as its honesty about what it could not reach — and a sweep
that absorbs its losses reports convergence it has not earned.

## 99. ⚠⚠ "WHO COVERS THIS MUNICIPALITY?" CAN BE A MALFORMED QUESTION — and answering it wrongly writes a false absence

**The best structural finding of London's snowball, and it changes how the grid gets filled.**
Asked which developmental-services agency covers Adelaide-Metcalfe, Thames Centre and Middlesex
Centre, the honest answer is that **the question does not have a municipal-grain answer**:

- **DSO South West's own area list is COUNTY-grain**, and placement is **vacancy-matched** —
  proven first-party: *"The name may or may not be a 'local' candidate."*
- **Every agency's catchment prose is DESCRIPTIVE of where its houses are, not exclusionary.**
  Adelaide-Metcalfe is **named by no agency and excluded by none**; 73 sitemap-enumerated agency
  pages plus a 140-URL sitemap and two annual reports contain **no exclusion clause anywhere.**
- ⚠ **Community Living London's catchment is a published NULL — not "London only".** (An earlier
  brief of mine said "London". Corrected. Its live host is `cll.on.ca`;
  `communitylivinglondon.ca` is a 114-byte parked lander.)

**Writing "uncovered" for those three municipalities would be the absence-vs-universal-service
failure in its purest form** — recording a gap where what actually exists is a system that
allocates by vacancy across a county.

**The rule: before filling a municipal-grain cell, establish that the SERVICE HAS A MUNICIPAL
GRAIN.** Some do — recreation, snow, property tax are municipal by construction. Residential
developmental services are not, and a grid that forces them into a municipal cell manufactures
false absences at exactly the towns with the fewest services.

And the counter-example from the same sweep, so the rule does not become a licence: **Middlesex
Centre IS covered outright**, first-party — *"Supports are provided in the communities of
**Ilderton**, Ailsa Craig, Granton, and Lucan"* — plus therapeutic riding and an adult day
programme physically in Arva. That is a municipal-grain answer where one genuinely exists.

## 100. FIVE PASSPORT BODIES IN ONE SERVICE AREA, AND NO SOURCE NAMES MORE THAN ONE

**Assembled from five agencies' own sites** in London/Middlesex: **CSCN** (the agency) · **VON
Middlesex-Elgin** (**8% fee** — the only published one) · **Hutton House** · **Alice Saddy** (two
modes) · **Family Service Thames Valley** (⚠ **referral via CSCN only — a family cannot approach
it directly**).

**No single source lists more than one.** A family told "your Passport agency is CSCN" has been
given a true and badly incomplete answer: who *administers* the money, who may be *chosen* to
administer it, at what *fee*, and which doors are reachable directly are four different facts.

This is the fourth distinct shape of the administrative layer this wave has found, after the 8%
and 10% fees and the two-hop DSO→agency route. **The Passport question is not "who is the
agency" — it is "what are my options and what do they cost."**

## 101. ⭐ `parasportontario.ca` — an uncapped 225-club registry with a disability-specific field

New standing instrument, zero search cost: an **uncapped 225-club registry** carrying a
**"Disability Specific"** field, plus **accessible venues, equipment rentals and grants**. It
directly serves the adapted-sport axis, which every area must sweep.

⚠ **With two measured caveats, both from the same pass**: its records can be **wrong about the
operator** (a club titled for one municipality with no operator named turned out to be a
different body serving an entire region), and **both it and a children's-treatment-centre page
link a club domain that now redirects to an unrelated commercial site** — the club is alive, per
a registry record, but **that URL must never ship**.

⚠ **And a province-wide gap it surfaced:** the repo carries **no provincial or demonstration
school anywhere in Ontario.** Amethyst School and the Robarts School for the Deaf share one
London campus. Like the missing Alzheimer/Dementia Society row, this is a cross-area finding an
area sweep would never name.

## 102. ⚠ REPORTED: OUR OWN `grep` CAN MANUFACTURE AN ABSENCE — reported twice, NOT reproduced by the orchestrator

**Two agents in one tree independently hit it**: the system `grep` is **ugrep 7.8.4**, and they
report it throwing *"exceeds complexity limits"* on `.{0,120}`-style patterns over UTF-8 HTML and
**returning no matches**. A sub-agent found the fix — `LC_ALL=C`.

**⚠ I tried to reproduce it and could not.** On a small crafted file and on a real 53,911-byte
municipal page, `grep -oE 'X.{0,120}'` returned correct matches with and without `LC_ALL=C`,
exit 0 both ways. So the trigger is narrower than "UTF-8 HTML" — probably a specific pattern
shape, file size or encoding the reproduction did not hit.

**Recorded as REPORTED-AND-UNREPRODUCED rather than as a rule**, because the distinction matters:
two agents describing a failure they hit is evidence; my failing to reproduce it is not a
refutation, and neither is it confirmation. **Both halves belong in the record.**

**What to do anyway, because it costs nothing:** prefix `LC_ALL=C` on bounded-repetition greps
over fetched HTML, and — the general rule this sits under — **treat an empty result from your own
tooling as a possible TOOL FAILURE, not an absence.** Every silent-failure class this wave has
measured has been about a source lying about emptiness; this is the first candidate for the
*instrument* doing it, and the same discipline applies: **verify by finding something you know is
there before believing you found nothing.**

## 103. ⚠ AN "ODSP PROOF RULE" IS NOT AN AUTO-QUALIFICATION — I relayed this one wrongly

I carried into several briefs that Abilities Centre's Membership Assistance Program accepts *"an
ODSP statement as proof"*, framed alongside the Whitby MS-410 finding where **ODSP receipt alone
grants 100% coverage**. **Those are different things and the Durham finisher caught it.**

MAP's ODSP Statement is **one of several alternative INCOME PROOFS**, followed by *"a completed
application for review."* **Do not write "ODSP recipients qualify."**

The distinction is exactly the one that makes MS-410 valuable — there, ODSP receipt **is** the
test and the page hides it. Conflating "accepted as proof of income" with "qualifies on receipt"
would over-claim in the same breath as the finding that under-claiming is the common defect.
**Per programme, establish which of the two it is, and quote the clause.**

⚠ **And a counter-example from London the same day, where it IS an auto-qualification**: London's
recreation fee assistance carries an **explicit ODSP auto-qualification**, clause 4.11. Both
shapes are real; neither may be assumed.

## 104. ⚠ "DO NOT TELL A DURHAM FAMILY THEY CAN TEXT 9-1-1"

Two sources, and they disagree in the direction that matters. **Durham Regional Police's own
release (2026-06-25)**: *"voice calling is currently the only way to reach 9-1-1"*, real-time text
*"not yet available."* **The national operator's page (modified 2023)**: Ontario is covered
province-wide.

⚠ **And the bigger finding is the silence.** Neither DRPS's **886-URL sitemap** nor `durham.ca`
mentions T9-1-1 **at all**. The only place a Durham family is told anything is a single municipal
fire page.

**A national rollout page is not evidence about a local PSAP.** Text-to-911 requires the
answering point to support it, and a deaf or non-speaking family acting on the national page
would try a channel that does not answer. **The row says what DRPS says, with its date.**

⭐ Two things came out of the same axis: **`centraleasthealthline.ca/alphaListing.aspx` is an
UNCAPPED FULL ENUMERATION** — 52 fetches, **1,914 names**, zero search cost, and it belongs in the
standing instrument list. And **three new axes are proposed for the checklist**: a PSAP's
accessible-communication status · the upper-tier municipality as a **direct clinical provider** ·
national charities' local chapters **enumerated alphabetically** (which is how Parkinson Canada –
Durham Region surfaced with **zero hits in `data/` and zero across all 42 prior pool files**).

## 105. THE NT+ DEADLINE IS REAL, AND IT IS ON NO NT+ SURFACE

Corroborated first-party: the application PDF (`Last-Modified 4 Aug 2026`) asks **"Are you an
existing customer (Y/N): If yes, enter your Client ID"**, names **"eligibility renewals"**, and
carries the graded eligibility the committee Chair described as check-boxes — *"Cold, icy, and/or
snowy weather"… "I can never ride."* The re-certification is happening.

⚠ **The 30 August date appears on NO NT+ surface.** Four pages read; the news index covers all of
2026; nothing. **The only place a rider is told is a municipal accessibility committee's
minutes** — which is precisely the shape that makes this the wave's best worked example of what
a local tier is for.

⚠ **And the operator's own site contradicts itself on where to send the application** —
`@nrtransit.ca` and `@niagaratransit.ca`, **three times each**. That refutes an earlier finder's
ruling on the address. **Publish the phone, not the email.** Plus the rule a family must know:
an incomplete application *"will not be assessed, and Niagara Transit will not follow up."*

## 106. FOUR CARRIED-ROW AND CROSS-AREA CORRECTIONS FROM ONE AXIS SWEEP

- ⚠ **`loc_cnsc_central_east` is the WRONG NETWORK for Niagara** — Niagara is **Southern**, not
  Central East. A carried row pointing a family at the wrong specialized-care network.
- ⚠ **Niagara is NOT a French-designated area — only Port Colborne and Welland are** (O. Reg.
  272/25) — **and Niagara is not in the 2029 expansion while HAMILTON IS**, which is a correction
  to our Hamilton rows, found from Niagara.
- ⚠ **The service-dog gap is PROJECT-WIDE**: `data/` carries **no service-dog provider in any
  area.** Second independent confirmation, after London's. Alongside the missing
  Alzheimer/Dementia Society row and the missing provincial/demonstration schools, that is three
  province-wide gaps this wave has surfaced that no area sweep would name.
- **MonAvenir's Special Education Advisory Committee is legally under-composed — 3 of 9.** Not a
  row, but it bears on how much weight a SEAC roster carries as an instrument in that board.

⭐ **Best hand-off out of the area**: `hnhbhealthline.ca` node
`listCategories.aspx?id=10014` is a free, uncapped **"People with Disabilities"** taxonomy with
**19 of 20 child nodes unswept, × 2 region values.** Given the 211 stop, that is the largest
un-enumerated discovery surface left in this wave.

## 107. "RIGHT AT THEIR GRAIN AND WRONG ABOUT THE AREA" — the grain rule, stated as a verdict

Niagara's axis sweep found **three prior municipal absences that are correct as written and
misleading as recorded**: each was established at MUNICIPAL grain, and each is wrong as a
statement about the AREA, because a regional or cross-municipal body provides the thing.

This is the same shape as the Durham self-refutation (item 82) and the London malformed-question
finding (item 99), and together they are one rule with three faces:

> **An absence carries the grain it was established at, and the grid must not promote it.** A
> municipal "no" is not an area "no"; an organisation's own "no" is not a place's "no"; and a
> municipal-grain cell for a service with no municipal grain manufactures a false absence.

**Three areas, three independent measurements, one rule.** It belongs in the absence bar as its
own line, because every instance so far was produced by a diligent agent doing the check
correctly and recording the answer at the wrong scope.

## 108. ⚠⚠ EVERY VOLUNTEER-DRIVER ROUTE IN ONE REGION EXCLUDES WHEELCHAIRS

**Measured in Waterloo, and it is the finding that most changes what an answer must say.** The
volunteer-transport layer is the standing answer to "this township has no bus" — and in Waterloo
**every volunteer-driver route excludes wheelchair users.**

So the honest answer to a wheelchair user in Wellesley or North Dumfries — townships with **no
conventional transit at all** — is not "there are volunteer drivers." It is that the volunteer
layer does not serve them, and the specialized service is the only door.

⚠ **This is the third area where the same question needed a second half.** London's residual was
named identically — *wheelchair-accessible VON service is **NOT-NAMED**, which is not the same as
absent* — and it is still open there on one phone call. **The rule: whenever a volunteer-transport
row is written, state the mobility-aid position explicitly.** "Transportation exists" and
"transportation exists for a wheelchair user" are different facts, and only the second answers the
question the family asked.

## 109. THREE AXIS GAPS NAMED RATHER THAN FAKED — which is why the area is not done

Waterloo's sweep closed fifteen axes and **named three it did not**: EarlyON specialized streams
(*"assigned, never swept"*), home-delivered meals (*"the seniors-only-vs-disability test never
applied"*), and food security (*"never swept; provider set named"*).

**That is the exit condition working exactly as designed.** The rule is that an axis with zero
finder coverage **gets an assigned sweep and a fresh critic before the area counts done** — and
an agent that says so plainly is worth more than one that rounds up. Toronto passed its ≤2 bar
with four axes never swept precisely because nobody said so.

**Consequence: Waterloo does not go to its critic yet.** One targeted sweep closes the three.

## 110. FIVE CARRIED-ROW AND TENSE CORRECTIONS FROM ONE FINISHING RUN

- ⚠ **Both Waterloo service-dog providers have CLOSED INTAKE** — contradicting a carried row's
  *"no referral required."* Second area to find its service-dog answer is "closed", after
  London's three providers all closed as of 2026-08-21.
- ⚠ **`grhosp.on.ca` is DEAD — Grand River Hospital and St. Mary's are now `wrhn.ca`.** Every
  stored URL on that host needs repointing; the standing relaunch rule applies (a 404 after a
  relaunch means "URL moved", never "programme ended").
- ⚠ **Elmira sidewalk clearing is ALREADY discontinued in law** — By-law 39-2026 — **not "will
  be."** The tense matters: a family reading "will be discontinued" plans for a service that has
  already stopped.
- **The 404'd "Ontario Works benefits will be changing" item is from 2012.** A dated non-finding,
  and worth more than the open thread it closes.
- **By-law 98-048's thresholds: settled NEGATIVE** — four years of council silence, so they are
  administered as written. An absence established by enumeration rather than assumed.

⭐ **And an unusual catchment shape worth carrying: Lisaard & Innisfree run two FREE residential
hospices whose catchment is keyed to THE CAREGIVER'S address**, not the patient's. No other
catchment in this wave works that way, and a row that assumes patient-address would exclude the
families it is for.

## 111. TWO MORE INSTRUMENT FAILURES — the sixth `r.jina.ai` mode, and a one-URL sitemap

- ⚠ **Sixth measured `r.jina.ai` failure mode: a 200 whose body is a Cloudflare interstitial
  rendered as TIDY MARKDOWN.** The output looks like a clean extraction of a real page. This is
  the worst of the six because the others announce themselves by being small, empty or obviously
  chrome — this one reads as success.
- ⚠ **A Drupal sitemap containing EXACTLY ONE URL for an entire police service.** A sitemap that
  parses, validates and enumerates one page is indistinguishable from a small site. Combined with
  item 76 (a Drupal sitemap omits the whole document layer), the conclusion is blunt: **a Drupal
  sitemap is not an enumeration of anything.**

## 112. ⚠ A SITE EXISTING IS NOT EVERY SERVICE RUNNING THERE — TVCC Strathroy, answered

The area's highest-value open item is closed, and **the answer is more useful than "yes"**:

- **tykeTALK RUNS at 114 Albert St** — confirmed twice (a live flyer naming Strathroy, plus a
  **deleted healthline record recovered from Wayback** carrying the full service record: free,
  MCCSS-funded, birth-to-school-entry, Middlesex catchment, wheelchair accessible, feeding and
  swallowing work, and ⭐ **a French speech-language pathologist — availability WITHOUT
  designation**, in municipalities that are not FLSA-designated).
- **Early Years OT and PT** — named on the June 2026 org chart.
- ⛔ **Autism & Behavioural Services does NOT.** Its unpublished locations page (Drupal 403 →
  Wayback) enumerates **nine sites and Strathroy is absent.** Those families travel to London or
  St. Thomas.

**"TVCC has a Strathroy site" is true and would mislead every autism family in Middlesex County.**
The rule: **when a body has multiple sites, the service list is PER SITE.** Establish which
services run where before writing a row that names a location — and a deleted record in Wayback
can carry the service detail the live site never published.

## 113. ⚠ TWO CORRECTIONS TO INSTRUMENTS I HARDENED INTO THE BRIEF

- **`london.ca` is UA-GATED, not browser-only.** A plain `curl -A '<Chrome UA>'` returns the full
  body. I wrote "effectively browser-only" after the earlier retry-rule refutation, and
  **over-corrected**: the first finding (retries do not work) was right; the conclusion (use a
  browser) was more expensive than necessary. **When a host is UA-gated the fix is a HEADER.**
- **The Drupal `/media/<N>/download` rule is NOT universal.** On one Drupal host the media route
  had **download disabled** — 151 entities, 3 PDFs — while the real documents sat at legacy
  **`/sites/default/files/`** paths linked from page bodies. **Run both.**

Both were promoted by me on a single area's measurement and both needed a second area to bound.
**The pattern is worth naming: an instrument measured once is a hypothesis; the brief should say
where it was measured**, so the next agent knows whether it has been tested on their terrain.

⭐ **And a genuinely new instrument from the same run: e-Laws has a REST endpoint** behind its
React shell — `/laws/api/v2/legislation/en/doc-search/statute|regulation/<id>`. Designation,
scope and repeal dates have decided several rows in this wave, and "check the regulation" is now
two calls at zero search cost.

## 114. ⚠ A NUMBER I REPORTED UPWARD WAS STALE — 13.7 years is 2023

I reported that a City committee report showed **155 of 230 psycho-vocational assessments leading
to an ODSP grant after an average 13.7 YEARS on Ontario Works.** **That is the 2023 figure.** The
current report gives **156 of 201, after an average 10.36 years.**

Still a devastating number, and the correction cuts the right way — but it is the wave's own
"timestamp the diff" rule applied to a committee report: **a figure quoted from a staff report
carries the report's date, and there is usually a newer one.**

## 115. THE CORPUS WAS LESS BLIND THAN THE FINDERS THOUGHT — a collation failure, not a sweep failure

London's finisher reports that of eighteen axes, **twelve had already been swept by other finder
files and nobody had collated them.** Only **six** were genuinely untouched.

**That is a different defect from the one the axis rule was built for.** Toronto's four blind axes
were genuinely unswept. Here the work existed and was invisible — spread across modality files
with no index. The finisher's fix is the right one and should be standard: **tag every axis row
with its provenance** — corpus-assembled, finisher-swept, or delegated — **so the critic can see
DEPTH per axis**, not merely that a cell is filled.

⚠ **And the recall loss from the 211 stop is stated per-axis rather than once**, with the
sharpest evidence yet that it costs something real: **North Middlesex devotes a full guide page
to 211, and Elgin-Oxford Legal Clinic lists it FIRST on its Links page.** The families and the
agencies both treat it as the front door.

## 116. ⚠⚠ AN INTERNET ARCHIVE OUTAGE FAILS DECEPTIVELY — and it silently corrupts a PDF grep

**Measured mid-run: the CDX index stayed UP the whole time while the replay layer returned `000`
and then a well-formed 503 body.** The consequence is the dangerous part:

> **`curl -o x.pdf` writes an HTML error page under a `.pdf` filename, and grepping it returns a
> clean miss.**

**111 of 173 archived PDFs came back as IA error HTML in one run** — and every one of them would
have read as "the term is not in this document." **Test the BODY for "Temporarily Offline", never
the status**, and count how many of your downloads are actually the file type you asked for
before you grep them.

This is the standing "a 200 is verified by its body" rule reaching the one instrument the wave
uses to settle deaths and recover deleted records — and it means **an absence established from a
Wayback sweep during an outage is worthless without that check.**

⚠ **Companion, same run: on that site the sitemap AND a one-wave frontier crawl BOTH
under-enumerated** — a second wave found **36 more pages**. Neither a sitemap nor a single crawl
pass is an enumeration; the frontier has to be run to exhaustion or declared truncated.

## 117. ⭐ `familyinfo.ca` — a permitted index, and probably the best one for this area

**Established first-party by two agents independently: `familyinfo.ca` is a HEALTHLINE-family
index** (`author: thehealthline.ca`, sharing `southwesthealthline`'s id space) — **not a 211
host.** It is **London and Middlesex scoped, carries a full disability taxonomy, and its
`robots.txt` has no `*` rule and no ClaudeBot rule.**

**That matters directly for the 211 stop.** The owner decision covers the 211 family; it does not
cover the healthline family, and this instance is scoped to exactly the area whose recall the
stop hurt most. One agent called it *"probably the best index for this whole W1 area."*

**The rule: establish an index's FAMILY before applying a family-level decision to it.** Two
directories can look identical and belong to different publishers with different terms — the same
backend-not-hostname discipline as item 52, applied to permissions rather than to corroboration.

## 118. THE NAMESPACING RULE IS BEING BROKEN REPEATEDLY IN THIS TREE

Third instance: an agent found **a sibling writing to a bare `pages/` directory in the shared
scratchpad** (`ssm_cc.txt`, `br_*.html`). Earlier: **a sibling overwrote another's helper script**
— silent empty output, exit 0 — and **two browser-tab hijacks**.

The brief says *namespace every helper file per agent, never bare `/tmp`*, and *always create your
own tab*. **Four violations in one wave, none of them by the agent that suffered them.** Each was
caught only because the victim noticed and reported it.

**For the next wave this needs to be structural rather than instructed**: give each agent a
scratch directory in its prompt (`.../scratchpad/<area>_<modality>/`) rather than telling it to
invent one. An instruction that four capable agents broke is a design problem, not a compliance
problem.

## 119. ⚠ A CONSOLIDATION STEP NEEDS THE SAME INTERRUPTION DISCIPLINE AS A SWEEP — measured three times

**The Ottawa register rebuild has now died THREE times**: once to a usage limit, once to a 529,
and once (the first attempt) by finishing with the job silently incomplete. **After all three the
file is unchanged at 409 rows with no summary.**

Compare the finder sweeps hit by the *same* two outages: **~380 KB of research survived**, because
the early-write rule is drilled into every finder brief — write output files EARLY, re-save as
you go, and it propagates to every level of the tree.

**The consolidation step had no equivalent rule, and so it lost everything, three times.** A
finder writes findings continuously because each one is independently useful; a consolidator
naturally holds the whole table in memory and writes once at the end, which is precisely the
shape that loses all of it.

**The rule: a CONSOLIDATION is an incremental, committed operation.** Append and commit in small
batches — the six named misses first, then the rest, then the summary — because **a
half-finished append that is committed is worth more than a complete one that is not.** The third
attempt is briefed that way, and told not to spawn sub-agents, since a flat run has fewer places
to die.

⚠ **And the deeper reason this kept happening: the SUMMARY was treated as the last step.** The
summary is where the convergence curve lives, and **stating the curve is what would have exposed
the 13-rows-against-140-names gap to the agent itself.** A verification artefact scheduled last
is a verification artefact that never runs. **Write the count first, then reconcile to it.**

---

## 120. Convergence is a counting claim; a pass may not certify itself dry

**Measured 2026-08-21, W1, all five areas.** Ottawa's pass 3 was recorded dry and yielded 10
candidates (4 `high`). It read as dry because the register append silently dropped 42 of 55
pass-2/3 blocks, so "no new rows" was mistaken for "no new findings". Meanwhile durham,
waterloo, london and niagara had run 45/44/27/26 finder files each and had **no register file
at all** — nothing to count, so nothing to notice was missing.

**Rule.** An area's convergence is read off the register's growth curve, never off a pass's own
report. A pass whose output has not been mechanically folded into a register **has not been
assessed**, however confident its summary reads. `scripts/w1_convergence_report.py` prints the
curve; run it before scheduling any critic.

**Why it recurs.** A pass that honestly found nothing new and a pass whose output was dropped
produce the identical sentence. This is the assertion phrasing-vs-behaviour class again: a
report about the work is not the work.

## 121. A consolidation of fixed-format blocks is parsing, not judgement — script it

**Measured 2026-08-21.** Three agent attempts at Ottawa's register rebuild: two died to
transient 529s, one finished silently incomplete (13 of 55). The finder brief *fixes* the block
format, so the mapping is mechanical. `scripts/w1_extract_pool_candidates.py` did all five
areas idempotently in seconds and reports what it cannot see.

**Corollary — an extractor is an instrument and must be calibrated in BOTH directions before
its output is trusted.** The first version reported 177 missing candidates; the first six
spot-checked were all already in the register. Four successive matcher bugs followed. The
calibration that settled it was cheap and should be standard: take a handful of names
`grep`-confirmed ABSENT and a handful `grep`-confirmed PRESENT, and require the instrument to
get both sets right. 5/5 and 0/5 here. Freeze it as a fixture-based self-test — **not** against
live data, which makes the test pass until the moment the fix lands and then fail on its own
success.

## 122. Hamilton has no CMSM body row — found by the step-0 cross-surface check

**Measured 2026-08-21.** Every covered service area names a body for its Consolidated Municipal
Service Manager except Hamilton, live since W0. Peel, Toronto, Halton, York and Simcoe each have
a `cmsm`-tagged `local_resources` row; Hamilton has none, though the crosswalk names
"City of Hamilton (Consolidated Municipal Service Manager / Service System Manager)".

**It is not a service failure.** A Hamilton family can act — 107 programs serve them, the slice
names the City 58 times and Ontario Works 38 times. It is an **asymmetry**: "who runs Ontario
Works here" is answerable by pointing at a body in five areas and only by inference in the sixth.
Hamilton's other three service systems (DSO, OH atHome, CTC) *are* served by tagged rows, so this
is one specific gap rather than a pattern.

Queued for the wave's symmetry step. Adding the row is a served change → full gate.

## 123. Split a warning that mixes two opposite situations, and export the split as DATA

**Measured 2026-08-21.** X3 emitted one warning naming 37–38 municipalities. It mixed Hamilton —
onboarded, served, genuinely asymmetric — with Niagara, which has no content at all. Opposite
problems; only one is a defect; the real signal was invisible inside the wall. Split into an
**asymmetry warning** (has content, no role-tagged body) and a **work-queue line** (nothing
shipped yet, not a defect, empties as the wave lands). The wall collapsed from 37–38 names to
**one real finding**, which is item 122 above and had been sitting unread since W0.

**The corollary cost me a probe.** The first test of the split read the WARNING TEXT — which
truncates to the first eight names. Hamilton moved between branches exactly as designed and the
probe still failed, because the name sat past the ellipsis. A test that reads rendered output is
testing the phrasing. `validate_data.X3_SPLIT` now exports the sets as data and the probe reads
those. Same class as [[assertion-phrasing-vs-behaviour]], committed by the test rather than by
the thing under test.

## 124. A first-party document can be built on a REPEALED act — check the Act, not the host

**Measured 2026-08-21.** `london.ca` hosts a *Guide to Rent-Geared-to-Income Assistance* that is
detailed, quotable, plainly official (Ministry of Municipal Affairs & Housing) and served by the
right municipality. It is built on the **Social Housing Reform Act, 2000** and cites the repealed
**O. Reg. 298/01 421 times**. Its prescriptive list of qualifying grounds for an additional
bedroom is no longer the provincial rule — the Housing Services Act, 2011 replaced that list with
a duty on each service manager to set its own local standard.

**Rule.** Currency has two independent axes and passing one says nothing about the other:

| axis | what it asks | how it fails |
|---|---|---|
| **link** currency | does the URL resolve? | 404, bot-block false negative (already in memory) |
| **legal** currency | is the content still in force? | a live page under a repealed Act |

Before quoting a policy document as authority, identify the **Act and regulation it is built on**
and confirm those are in force. A superseded guide is *more* dangerous than a dead link, because
a dead link announces itself.

**Corollary for this landscape specifically:** Ontario social-policy statutes were consolidated
in the 2010s (SHRA 2000 → HSA 2011 is the example here), and the pattern of the replacement
matters — the new Act often devolves a PRESCRIPTIVE PROVINCIAL LIST into a LOCAL STANDARD. When
that happens, an old guide is not merely stale, it points the wrong way: it will state as
province-wide fact something that is now the very thing that varies by municipality.

Same class as method item 63 (public accounts = a strong instrument for what WAS true).

## 125. The extractor lost work EIGHT ways — and only finders reading their own output found it

**Measured 2026-08-21.** `w1_extract_pool_candidates.py` shipped with four calibrated matcher
bugs already recorded (item 121). Pass 2's finders then found **four more**, each of which had
been silently discarding real, finished, evidenced work:

| # | defect | measured cost |
|---|---|---|
| 5 | a **GAP record** in the "already carried" haystack | O306 (*"Residual gap — FASD … Ottawa member-group list"*) suppressed the FASD Group of Ottawa — a row recording that something is MISSING was read as proof it was present |
| 6 | a heading led by a **register id** (`O013 — The Glebe Centre`) | read as a new body instead of an amendment to O013 |
| 7 | heading depth fixed at **`#{3,4}`** | **~204 KB across three areas** — Durham's `08_axes_sub_stigma2.md` alone is 46 KB of finished work on five axes that contributed **zero** rows, because its author wrote candidates at `##` |
| 8 | a **label prefix** (`⭐ CANDIDATE — <name>`) | 44 headings collapsed to the name `"CANDIDATE"`; London's `08_axes.md` held ~40 headings and put **6** rows in the register |

Plus three more found while fixing those: `META` killing real candidates on words like
"enumerated" and "could not" (14 blocks); an **infinite append loop** (gap rows excluded from
the haystack could never be recognised as already-appended, so they re-appended every run); and
the diagnostic itself crying wolf on Ottawa because it read only one of two provenance formats.

**Three rules come out of this.**

**(a) Every filter on a finder's output must be justified by what it IDENTIFIES, not by what it
happens to correlate with.** Heading depth, a label, a leading id and a meta word were all
proxies for "is this a candidate". The real test — does the block carry candidate FIELDS — was
already in the code. Every proxy silently discarded work the real test would have kept.

**(b) A register scoped to one area inverts token rarity.** Four successive matchers weighted
words by how unusual they are; all four broke, because in Durham's register the word that
distinguishes "Durham Community Health Centre" from "**Brock** Community Health Centre" is
`durham` — the single most common word in the file. Plain containment (a row carries the
candidate only if it contains **every** identifying word) has no opinion about which words
matter and so cannot be wrong about which words matter.

**(c) Make the loss visible in the tool.** London's finder asked for it directly, and it is the
cheapest fix here: the extractor now prints **any file holding 3+ candidate-shaped blocks that
has never contributed a row**. Every one of the eight defects produces exactly that signature,
and nothing else does.

## 126. Have finders run the ingest tool against their own output

**London's pass-2 finder imported the extractor and ran it over its own file before finishing —
the only agent in this wave to do so — and caught three defects in its own headings.** Niagara's
independently reported that three of its blocks were invisible on first check. A finder cannot
detect this by reading their own file: the output looks perfect, and it is the ingest step that
disagrees.

**Add to the finder brief: run the extractor against your own output before you report.** It
costs one call. It is the only check that closes the loop between "I wrote it down" and "the
system can see it", and this wave has now measured that gap at ~204 KB.

## 127. `niagararegion.ca` serves SOFT 404s at exactly 9,913 bytes

**Measured 2026-08-22**, and confirmed against a deliberately nonsense URL:

```
/government/budget-taxes/tax-relief.aspx   200   9,913 b   <- soft 404
/this-page-cannot-exist-xyz                200   9,913 b   <- soft 404
/government/budget-taxes/default.aspx      200  23,539 b   <- the real page
```

Two verifiers hit this independently — one reported "four Region URLs returned HTTP 200 with the
9,913-byte soft-404 body", the other called the same URL "a real 404". Both were right about the
substance and the byte count is what settles it.

**A body is not a status, and the body SIZE is often the cheapest discriminator on a host.** Where
a host serves soft 404s, measure its fingerprint once and reuse it for every URL on that host
instead of re-reading each page.

## 128. "Absent from `data/`" is NOT "absent from the pool" — three agents have now conflated them

**Measured three times in this wave.** A Waterloo verifier reported KidsAbility and the Waterloo
Region Family Network as appearing "nowhere as a candidate"; a Niagara verifier reported Contact
Niagara, Pathstone and Niagara Children's Centre as spine gaps with "three leaf rows hanging off
missing parents". In every case the bodies **were in the area's pool** — KidsAbility on four rows,
Contact Niagara as N058, Pathstone as N159.

What they measured was absence from `data/local_resources.csv` and `data/programs.csv`. **For an
area that has not shipped yet, that absence is the expected state, not a defect** — it is what
"not onboarded" means.

**Rule for the briefs:** when checking whether something is already carried, `grep` the area's own
`<area>_pool_v2.csv` as well as `data/`. `data/` answers "does the live product know this"; the
pool answers "did this wave find it". Only the second is a finding about the sweep, and it is the
one an agent inside the wave is usually trying to make.

## 129. `ottawa.ca` is Imperva-fronted: HTTP 200 with a challenge body, at every header level

**Measured 2026-08-22** on `https://ottawa.ca/en/family-and-social-services/childrens-services`:

```
plain curl                 200,   212 bytes    <- challenge stub
full browser header set    200, 1,052 bytes    <- still the challenge
curl with a cookie jar     200,   212 bytes    <- still the challenge
r.jina.ai                  200, 5,884 bytes    <- the real page
```

**A "LOADED-OK 200" note on any `ottawa.ca` URL is very likely a challenge page, not evidence.**
This is the most consequential instance of "a body is not a status" the wave has found, because
ottawa.ca is the primary source for a large share of Ottawa's rows and the failure is silent at
every header level a finder would normally escalate through.

Working route: `curl -sS "https://r.jina.ai/https://ottawa.ca/<path>"`. Use it as one client in a
rotation, not a default — it has six measured failure modes in this project, and a load-bearing
fact (a dollar figure, a deadline, an eligibility gate) should be confirmed verbatim rather than
trusted to its layout.

**Also relocation, not closure:** the City has moved two whole subtrees — Community Funding, and
Long-term care + Residential Services Homes, both now under `/housing-and-homelessness`. Several
finder-typed URLs are dead by relocation. **Check the new location before writing an absence.**

**Escalation ladder for a blocked host, now measured three ways in this wave** — they are
genuinely different and trying them in order costs almost nothing:
1. **plain curl** → the branded 15,482-byte 403 (`epilepsysco.org`, `vswr.ca`) needs only step 2;
2. **full browser header set** → clears that class, and does nothing for the next two;
3. **`r.jina.ai`** → clears Imperva on ottawa.ca;
4. **a real browser** → clears Cloudflare hosts a browser can reach (`wrfn.info`, `dafrs.com`),
   and even then it timed out three times on one host.

⚠ **The steps are NOT a strict ladder — they are a rotation, and the order is host-specific.**
Counter-example measured 2026-08-22: `glebecentre.ca` served a 2,983-byte **Cloudflare 403** that
HTTP/1.1 did **not** clear — and **`r.jina.ai` did**. That single fetch overturned a shipped
absence and found that the service is a *referral directory*, not a service. So "Cloudflare yields
to neither" is false as stated; try every client before concluding anything about a page.

**Add a step 2b: `curl --http1.1` with the full browser header set.** Measured 2026-08-22 —
several live charities (`dogguides.com`, `durhamcommunityfoundation.ca`, `windreachfarm.org`)
return **EMPTY BODIES over HTTP/2 + brotli** and yield only on HTTP/1.1, and one origin recorded
as Cloudflare-blocked read fine this way. **An `https`-only check records those agencies as
dead.** If a body is suspiciously empty, retry on HTTP/1.1 before writing anything down.

⚠ **`r.jina.ai` is intermittent, and the failure is per-host and per-window.** A Durham verifier
got 403 from it on three origins in the same hour that it was returning ottawa.ca's real page
here. Never read a 403 from it as evidence about the page. And HTTP/1.1 does **not** clear
ottawa.ca — tested; still the 1,051-byte challenge.

## 130. Three enumeration methods, three different blind spots — and a one-call probe that fixes one

**Measured 2026-08-22, all three hit inside a single Ottawa batch:**

| method | what it misses |
|---|---|
| walking the site nav | pages that exist only in `wp-json` |
| fetching raw HTML | JS-collapsed accordions a rendered fetch reveals — *"this nearly cost me a real programme"* |
| dumping `wp-json/wp/v2/pages` | **nineteen other post types** — the predicted FASD event was in `tribe_events` |

**`wp-json/wp/v2/types` is a one-call universal probe** and should be the standing first step
before any own-site absence on a WordPress host: it lists every post type the site actually
registers, so the `pages`-only dump stops being a silent ceiling.

This sharpens the standing absence bar. "I enumerated the site" is not one claim — it is a claim
about ONE enumeration surface, and each surface has a different hole.

## 131. FLSA designation is per-PROGRAMME, and a body-level field would be wrong most of the time

The Ottawa addendum's per-row rule was tested and paid off concretely. **One regulation, three
different scopes, in one batch:**

- **CHEO** — designated for *all* MoH and MCCSS programmes (item 63.1), so its OAP Foundational
  Family Services delivery carries a French-language right
- **WOCRC** — designated for *only two named programmes*, and **not** the transportation arm the
  row actually describes (item 213)
- **Pinecrest-Queensway** — *only* its Early Years centre (item 172)

**A body-level yes/no field would have been wrong on two of the three.** The area-level answer is
separately clean: O. Reg. 272/25 Table item 2 reads **"City of Ottawa — All"**.

## 132. Spine-first subsetting lowers the rejection rate, and the reason matters

Waterloo was verified WITHOUT subsetting: completion:rejection **7.9 : 1**. The four subset areas,
partway through: ottawa **24.6 : 1** · durham **20.0 : 1** · niagara **17.3 : 1** · london
**41.3 : 1**.

The selection removed exactly the rows most likely to reject — `low` confidence, `LEAD` and
`OUT-OF-SCOPE` dispositions — before anyone paid to verify them. Waterloo's own rejections were
mostly out-of-scope rows and duplicates rather than refutations, which is the same population.

**So the subset does not merely fit the budget; it also stops the wave paying six-test rates to
discover that a row was never a candidate.** The cheaper filter (a disposition and a confidence
value already in the register) runs first.

⚠ Do not read the higher ratio as better data. It is the same landscape with a different
denominator.

## 133. ⚠ The brotli zero-byte 200 — measured by THREE verifiers, and it CAUSED false findings

**A curl that advertises `br` explicitly alongside `--compressed` gets a zero-byte HTTP 200 from
live hosts.** When curl negotiates encoding itself, the same hosts return full bodies.

| verifier | hosts affected |
|---|---|
| London batch 1 | **six** — `tvcc.on.ca`, `nlslm.com`, `oneida.on.ca`, `munsee.ca`, `braininjurylondon.on.ca`, `londonblizzard.com` |
| Niagara batch 4 | **nine** |
| Durham batch 3 | `dogguides.com`, `durhamcommunityfoundation.ca`, `windreachfarm.org` |

**This is not a nuisance; it manufactured false findings that were about to ship.** It refuted a
recorded *verified absence* (`oneida.on.ca/sitemap.xml` exists at 200/1,152 b — the finder's
"empty body" was the artefact), produced a false "the org's own front page does not publish the
other three lines" (it publishes all four), and produced a false "JS-only" diagnosis.

**Rule: never set `Accept-Encoding` by hand. Let curl negotiate, and re-fetch any zero-byte 200
before writing anything down.** An `--compressed`-with-explicit-`br` sweep would have recorded at
least eighteen live agencies as dead across three areas.

## 134. A VERSION-PINNED legal URL freezes the law at a superseded consolidation

**Measured 2026-08-22.** Two Ottawa rows cite `ontario.ca/fr/lois/reglement/930398/**v39**` — a
pinned historical version of O. Reg. 398/93. Against the **current in-force** text:

- item 162 (Ottawa Children's Treatment Centre) now reads **"Revoked: O. Reg. 551/22"**
- **CHEO is separately designated in its own name at item 63.1**, covering both MoH and MCCSS

So a question the register had flagged as unsettleable was settled — by a third answer neither
side had considered — and a claim that "the complete set is exactly six" is refuted by roughly
**twelve** Ottawa-area designated bodies.

This is a third axis on top of [[legal-currency-vs-link-currency]]: a URL can be **live**, the
document can be **first-party**, and the *version segment* still pins it to repealed law. **Strip
the version segment and re-read.**

**And a companion trap on the same host:** e-Laws served **byte-identical 54,247-byte SPA shells
for two different regulations**. Every e-Laws "LOADED-OK (curl)" in the register is a
misleading-200 — the shell is the same regardless of which law you asked for.

## 135. I repeated method item 119's mistake: `git add` on a directory, mid-write

**2026-08-28.** Method item 119 records that `git add -- notes/w1_pool/` swept 13 in-flight
finder files, and sharpens the rule to "name FILES, not directories". While ten authoring agents
were mid-run I ran `git add -- notes/w1_pool/authoring/` and committed a staging file **nine rows
behind its working tree**. The agent noticed and said so.

**No work was lost** — the working tree is authoritative and the next commit captures it — but
the commit is a snapshot of a file nobody had finished writing, which is exactly the state that
makes a later `git show` misleading.

**The rule was right and I did not follow it.** The sharper form: **while agents are writing,
commit nothing in their output directory at all.** Naming files individually is not enough
protection when the files themselves are still growing; the only safe commit is after the last
agent reports. If an interim safety commit is genuinely wanted, say in the message that the
files are mid-write.

## 136. A federal or provincial row authored by several AREA batches lands in core N times

**Measured 2026-08-28.** Three authoring batches — London, Niagara and Waterloo — each authored
the CFMWS / Support Our Troops child-and-youth disability reimbursement as a row of its own:
`prog_cfmws_child_youth_disability_reimbursement`, `prog_support_our_troops_child_youth_disability`,
`prog_sot_child_youth_disability_reimbursement`.

**Two were `federal` with an empty `serves_municipalities`, which is the correct shape — and that
shape renders into CORE.** So the programme would have been served to *every user in every area*
three times over, paid for on every warm turn. The third was `local_on` with twelve municipalities,
which is simply the wrong jurisdiction for a national programme.

**The id-collision check cannot catch this** — three different ids. Only the name-key check does,
and it reports it as a warning among many.

**Rule for any wave with per-area authoring:** a row whose `jurisdiction` is `federal` or
`provincial_on` is by definition NOT that area's to author. Either it is already carried, or it
belongs to whoever is authoring core — never to the area batch that happened to trip over it.
Add it to the brief, and check for it explicitly at merge time: **group staged rows by name key
and inspect every group whose members are not all `local_on`.**

## 137. The slice ceiling was raised a third time — and the reasoning is now a pattern, not an event

**Decided 2026-09-14 (owner).** W1's 769 authored rows put four slices past the 120K fail line
(niagara 141,147 · london 135,316 · waterloo 123,612 · durham 120,648). A 52-row spine-first
hold-back was built (`scripts/w1_trim_proposal.py`) and NOT applied. The owner chose to raise the
ceiling (slice warn 120K / fail 145K; prefix 360K/400K untouched) and ship every verified row.

**What made it a raise and not a trim, in the order that decided it:**
1. The prefix line is the one that describes a real turn, and every W1 area fits under it
   (worst: core 240,555 + niagara = 381,702; ~18K headroom).
2. Cost is ~2¢ per warm turn for families in those four areas and zero for everyone else.
3. Retrieval does not rescue it — measured twice as costing MORE — and more rows do not change
   that arithmetic, because the saving and the second-pass cost grow together.
4. The gate runs anyway and answers the only open question (does 375K degrade recall or
   proactivity). If it does, the trim proposal is applied WITH a measured reason.

**The pattern.** This is the third raise (45K/50K → 60K/80K → 90K/120K → 120K/145K), each one
"a ceiling on THIS batch, re-justified by the next one." That is the right shape as long as the
prefix line holds and the gate keeps passing — the slice budget is an early-warning instrument,
not a serving limit. **The number to watch now is prefix headroom, not slice size.** Niagara's
18K is one small depth pass. The day core + deepest slice cannot fit under 400K is the day
per-query retrieval on the requirements/evidence/joins block (retrieval_design.md §11.4) is due.

**Method rule for the next wave:** project the slice size BEFORE authoring, through the renderer
(`w1_staged_slice_size.py` — raw field lengths overstate by ~20 points), and project it in ROWS,
not tokens-per-row: W1's per-row cost landed inside projection (665–778 vs 720) and the overrun
was entirely the count, from composite finder blocks splitting into several real rows.

**A guard that broke because the data got better:** `test_cross_surface_negatives.py` named
Fort Erie as its "not yet onboarded" probe. W1 onboarded Niagara and the live work queue went
EMPTY (every covered municipality now ships content), so the probe failed on an improvement.
Rewritten to CONSTRUCT the queue case from any municipality in the X3 gap — strip its content,
expect the queue; seed one row, expect the asymmetry branch. Never name a live-data state in a
guard that a later wave is supposed to change.

## 138. The spine now admits a First Nation — by declaration, never by lookup

**Owner decision 2026-09-14** (`notes/w1_decision_first_nations_spine.md`, option 1). Three
crosswalk rows with `municipality_type=first_nation` — Chippewas of the Thames First Nation,
Munsee-Delaware Nation, Oneida Nation of the Thames — each admitted only because its name is in
`validate_data.SPINE_EXEMPTIONS` with a stated reason (its own verified Ontario Works office).
Held to everything else a covered row is held to, plus: a non-empty `cmsm` naming the Nation's own
office, no designation, no upper tier, and X3 requires a cmsm-tagged local row that serves it.

**What it changed downstream, all derived:** the slice header and coverage index list the
Nations (so the matcher attaches London); the area lead-in pulls them OUT of "the lower-tier
municipalities of the County of Middlesex" and adds one derived sentence saying the service
manager does not administer OW for them (`build_alpha_context._first_nations_tail`); five local
rows re-keyed from the neighbouring-municipality workaround to the Nation itself, three tagged
`cmsm`; five locale fixtures; golden scenario 82 with its FAIL probe and refusal control.

**Two things left honest rather than tidy.** (1) X2 now warns that `loc_tvcc` and `loc_cscn`
(DSO SWR) do not list the Nations although the crosswalk assigns them — those catchments get a
PER-ROW verdict at the next refresh, never a sweep (runbook v1.14), and the crosswalk columns are
marked medium for exactly this reason. (2) `school_boards` is blank on all three: on-reserve
schooling is First Nation-operated and unverified.

**The exemption must not become a back door.** Ontario has 133 First Nations; Six Nations of the
Grand River sits beside Hamilton and Niagara. Add an entry per Nation as a wave VERIFIES its own
social-assistance office — never because a name appears in a provider's catchment. A separate
spine table joined at match time is the right long-term shape; not inside a wave.

**The assertion-phrasing defect fired again, on its own scenario.** 82's first `must_not`
matched "Don't go to the City of London … for Ontario Works" in the refusal control — the
paired-probe check caught it before any paid run. Retargeted at the affirmative directive.

## 139. The renderer was cutting verified rows mid-sentence, and the size instrument measured through it

**Found 2026-09-14 while reading gate A.** `COMPACT_TRUNCATE_LOCAL` cut `local_resources.
plain_language_summary` at 400 characters — a cap set when local rows were one-sentence blurbs.
W1's authors wrote 800–1,000 characters because the brief said full depth. **293 W1 local rows
were cut, 292 mid-sentence; 78 program prose fields too, 76 mid-sentence.** London: 75 of 75.
Nothing validated, nothing warned. `w1_staged_slice_size.py` — built precisely so the size
measurement would go "through the renderer's own rules" — treated the cut as the rendering and
reported the areas as fitting. That is [[ingest-shape-blindness]] in its purest form: the
instrument answered "how big" faithfully and never asked "what got dropped".

**Rules.** (1) A truncation cap is a guard against a runaway field, never a serving shape: set
it above the live maximum and let it fail loudly, not trim quietly. (2) The authoring brief
states the served shape — which fields are served, which are capped, at what length — or the
authors are writing to a rule they cannot see. (3) Any instrument that measures the served
artifact must also report what the renderer removed to produce it; size and loss are one
measurement, not two. (4) A correction that exists only in `notes` does not exist (72's
taxi-plate queue, WLCC's refuted rent subsidy) — if a family can be misdirected by a public
page, the refutation goes in the served summary, first.

**Decision record:** `notes/w1_decision_local_summary_cap.md`. Owner lifted the caps and raised
the slice line to 155K without a second gate — the change ships ungated, declared, and the next
golden run is its gate. London's prefix is now 3.3K under 400K.
