# Method findings from W0 Part 2 — for ONE versioned runbook edit at close-out

## 1. ⚠ THE 145-RECORD CIOC CAP IS INSTANCE-SPECIFIC, AND v1.11 STATES IT TOO GENERALLY
Runbook v1.11 says "a CIOC keyword search silently caps at 145 records". MEASURED on Toronto:
**`211toronto.ca` 301s to `211central.ca`, which is NOT stock CIOC** — it is WordPress running a
`dataportal` plugin over Findhelp's data. `?STerms=` is **ignored**. The real interface is
`GET /results/` with `searchTerms` + `searchLocation` + **mandatory `latitude`/`longitude`**
(a location without lat/lng silently degrades to province-wide), paginated at 20/page via
`ajax-results.php?…&p=N`, taxonomy via `POST ajax-topics.php`. All plain HTML to curl.
**The cap on this instance is 500, not 145.** One query hit it (`disability` → exactly 500 =
25 × 20, truncated, and correctly used for no coverage claim); 53 others terminated naturally.
A node returning **146** was a coincidence, not a cap — which is exactly how a hard-coded number
misleads.
**Runbook fix:** the rule becomes *identify the platform first, then establish ITS cap
empirically by looking for a round number that repeats across unrelated queries* — not "the cap
is 145".

## 2. OR-MATCHED KEYWORD ENUMERATION UNDER-RECALLS INVISIBLY
MEASURED: the Brain Injury Society of Toronto does not appear in the OR-matched `brain injury`
or `acquired brain injury` Toronto result sets at all — only under exact-phrase (`exct=1`).
**Drive the TAXONOMY for coverage, use exact-phrase for names, treat keywords as supplement.**

## 3. THE WEBSEARCH 200 CEILING IS PER AGENT-TREE, NOT SESSION-WIDE
E0d could not settle this. MEASURED here: four finders reported 200/200 exhaustion; the
ORCHESTRATOR searched successfully afterwards, and a freshly-launched agent had a full budget.
**An agent shares its budget with its own sub-agents** — so a finder spawning two sub-agents
splits one budget three ways, and the sub-agents' searches are what exhaust the parent.
**Runbook fix:** budget searches explicitly per finder; prefer fetch; and treat "I ran out of
search" as a MANDATORY line in the hunt record, because otherwise a truncated sweep is
indistinguishable from a converged one. (Both were reported here only because the brief asked.)

## 4. FIND THE MUNICIPALITY'S OWN ACCESSIBILITY INDEX FIRST
MEASURED: the single most productive page in the Toronto municipal sweep was the City's own
"City services for people with disabilities" index — and it hangs off the **corporate AODA
section**, not the social-services or recreation tree, so a benefits-shaped crawl never reaches
it. It is a curated list a human already built. **Add as an explicit first step of the municipal
modality.**

## 5. PATH-BASED FILTERING PRODUCES FALSE NEGATIVES — the URL-path twin of the title trap
MEASURED: **three real in-scope Toronto programs sit under `/seniors-services/` URLs and are 18+
with explicit disability clauses** (Homemakers and Nurses Services is the clearest — "physical
disability or mental condition that a physician confirms, in writing, is not expected to
improve"). The runbook already says eligibility prose beats the program TITLE. This is the same
failure one level out: it beats the URL PATH and the site section too.

## 6. ⚠ A MUNICIPALITY'S OWN DISABILITY TAG IS NOT A SCOPE FILTER
MEASURED in a browser: the City of Toronto's benefits picker enumerates **41 programs**, and its
own "People with a Disability" filter returns **6**. It excludes Fair Pass (which has an ODSP
stream), the Hardship Fund, the Special Diet Allowance, Medical Transportation, property-tax
relief and the Welcome Policy. Applying the source's own tag would have hidden most of the City's
disability-relevant benefits. Third instance of the same lesson: **read eligibility, never the label.**

## 7. A WEBSITE RELAUNCH REQUIRES RE-VERIFYING EVERY STORED URL FOR THAT ORG
MEASURED: Surrey Place and Community Living Toronto both relaunched inside the sweep window, and
both broke URLs **partially** — some old paths 404, some still resolve. A one-URL spot-check
falsely clears the org. And the near-miss that names the rule: `cltoronto.ca/myjobmatch/` 404s
after the relaunch, which reads as a terminated program; MyJobMatch is **live** at myjobmatch.ca.
**After a relaunch, a 404 means "URL moved" until proven otherwise — never "program ended".**
Corollary: retired staging hosts (e.g. `splacedev.wpenginepowered.com`) may still serve the old
article bodies. Useful as an archive; **must never be stored as a source URL.**

## 8. THE PDF RECIPE, CONFIRMED TWICE INDEPENDENTLY
WebFetch reports large gov PDFs as corrupted binary **but writes the real file to disk and prints
the path**. `pdftotext` is absent on this machine; **`pypdf` is present**. Extracting locally
turned four unreadable fetches (73pp + 60pp + 39pp + 37pp) into text and produced three of one
finder's five best findings, and recovered a City staff report and a provincial clinic-mandate PDF
for another. Add to Phase B step 0's fetchability toolkit.

## 9. `curl` AGAINST THE WAYBACK CDX API DATES A PROGRAM'S DISAPPEARANCE
WebFetch is blocked for web.archive.org, but curl against the CDX API is not. It produced the
strongest single leg of the Toronto Renovates absence: `200` continuously to 2023-06-14, `302` on
2024-02-04, `301` on 2024-09-27. **Add to the verified-absence method** — it converts "the page is
gone" into "the page went from live to redirect between these two dates", which is evidence.

## 10. WRITE OUTPUT FILES EARLY AND RE-SAVE
A host sleep killed six finders and a sub-agent mid-run. Only the one that had already written
its files kept its work product; the rest were recoverable only because the harness could resume
them from transcript. **A finder that holds everything in context until the end is one
interruption away from losing all of it.** Make early-write a standing instruction in the brief.

## 11. A CORRECTION WRITTEN AHEAD OF ITS EFFECTIVE DATE NEEDS TENSE TRUE IN BOTH WINDOWS
*(Added 2026-08-19 on review — this is a row-authoring + gate rule, not a sweep finding, but it
belongs in the same versioned edit.)* MEASURED at the Part 2 gate, by hand: a row saying the Fair
Pass monthly pass "ENDED on August 31, 2026" made the model tell a family *in August* that a
still-existing pass had ended — correct from September 1, wrong for the 13 days before. The
machine layer graded both versions PASS; only the hand read caught it. Rewritten to "runs until
August 31, 2026 and is not being renewed".
**Runbook fix:** any row edit carrying a FUTURE effective date is written so it reads true both
before and after the date ("runs until X and is not being renewed", never "ended on X"), and the
gate's hand read includes every scenario that surfaces the dated fact.
