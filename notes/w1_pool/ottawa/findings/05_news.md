# Ottawa — modality 05_news (council, staff reports, grant-recipient lists, local news)

Status: IN PROGRESS — writing early per brief, re-saving as the sweep proceeds.
Model: Sonnet 5 (claude-sonnet-5), primary agent. Sub-agents (if any) declared in the hunt
file with their model named explicitly and at most 2, one level deep.
Area: Ottawa (single-tier City, slug `ottawa`). Read starting 2026-08-21.

Candidates below. See `05_news_hunt.md` for the full source log, absences and tool-call
count, including the "Ontario" append-to-every-search discipline (Ottawa, Illinois / Ottawa,
Kansas namesake risk).

---

## SETTLED: the Phase A open question on the OC Transpo Customer Service Centre closure banner

**Phase A flagged as unresolved:** whether the reduced-fares page's banner "For the health
and safety of our customers and staff, Customer Service Centres are closed until further
notice starting April 8" is a live, current restriction or a stale pandemic artefact — a
question that matters because setting a Community Pass / EquiPass / Access Pass discount
normally requires a Customer Service Centre visit or a phone call.

**Answer: it is a STALE PANDEMIC ARTEFACT, and it is not actually rendered on the live page
at all — it is dead markup sitting inside an HTML comment.**

Fetched directly, 2026-08-21, `https://www.octranspo.com/en/fares/reduced-fares/` (curl with
a browser User-Agent, 200, 75,165 bytes). The raw HTML shows:

```html
<!--<div id="covid-19-closure">
<p>For the health and safety of our customers and staff, Customer Service Centres are closed
until further notice starting April 8.</p>
<ul class="bulleted-list">
	<li><a href="https://www.octranspo.com/en/our-services/safe-travels/service-adjustments-covid-19#covidCSC">How to purchase or renew fare products during the closure</a></li>
</ul>
</div>-->
```

The entire block — including the "starting April 8" sentence — is wrapped in an HTML comment
(`<!-- ... -->`). It never renders in a browser. A naive text-extraction tool (a bare curl
piped through a tag-stripper, or a WebFetch that strips tags but not comments) will read this
as visible body copy, which is almost certainly what produced the "live banner" read in Phase
A — a sixth measured variant of the blocked/misleading-200 pattern (the first five are in the
finder brief): **a 200 whose body contains a genuinely dead HTML comment that reads exactly
like live content once tags are stripped naively.**

**Corroboration that Customer Service Centres are in fact operating today:** stripping
comments (not just tags) from the same live fetch, the *rendered* copy on the very same page
tells riders where to set a Youth/Pre-Teen fare discount: "You can set your fare discount at:
**The Rideau OC Transpo Customer Service Centre** / A ServiceOttawa Centre / Participating
Shoppers Drug Mart, Loblaws or Real Canadian Superstores." This is live, uncommented content
naming an operating OC Transpo Customer Service Centre (at Rideau) as a channel — i.e. the
page itself contradicts the commented-out closure banner.

**Wayback CDX confirms this is not a recent fix:** the most recent capture before today
(`web.archive.org/web/20260729034901/https://www.octranspo.com/en/fares/reduced-fares`,
2026-07-29, three weeks before this sweep) shows the identical commented-out block — so the
dead banner has been sitting inert in the source for at least that long, not something OC
Transpo just cleaned up in response to this sweep.

**Practical conclusion for Layer 1:** do not record OC Transpo Customer Service Centres as
closed or as an unavailable channel for setting a Community/EquiPass/Access Pass discount.
The Rideau OC Transpo Customer Service Centre is a live, named, currently-operating channel
per the page's own (uncommented) copy. Phone (per the Community Pass application route
already sourced in Phase A) remains the other channel. This is a correction to a *reading*,
not a correction to any row already carried (Ottawa has no rows yet — this is onboarding).

- **URLs:** `https://www.octranspo.com/en/fares/reduced-fares/` — LOADED-OK (curl + browser
  UA, 200, 75,165 b, fetched live 2026-08-21); Wayback capture
  `https://web.archive.org/web/20260729034901/https://www.octranspo.com/en/fares/reduced-fares`
  — LOADED-OK (200, 87,675 b).
- **Method:** direct curl with a Chrome User-Agent string (bare curl 403s this host per the
  brief's tooling note; a browser UA clears it), Python regex to separately test with-comments
  vs comments-stripped text, and the Wayback CDX API
  (`web.archive.org/cdx/search/cdx?url=octranspo.com/en/fares/reduced-fares&output=json&from=2024&to=2026&filter=statuscode:200&collapse=digest`)
  to date the most recent prior snapshot.
- **Confidence:** high — first-party live fetch, corroborated by an independent Wayback
  snapshot and by the page's own contradictory live copy, not inferred.

---

(candidates being filled in as sub-agent research returns)
