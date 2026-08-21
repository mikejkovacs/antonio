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

## 3. A 403 is not always a policy — on `london.ca` it is transient rate-limiting

**Measured: three agents in one tree derived three different wrong rules for london.ca's 403s
before one retested and found they clear on retry.** The standing rule ("a 403 on a gov host
is usually bot-blocking, not death") is right but incomplete: it does not distinguish a
*standing* block from *rate limiting*, and the difference decides whether you route around the
host or simply wait. **Retry once with a pause before concluding anything about a gov host's
403**, and record which of the two it was.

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
