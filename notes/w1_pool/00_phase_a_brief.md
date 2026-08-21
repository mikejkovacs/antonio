# W1 — Phase A geography brief (shared by every area's geography agent)

You are resolving the **service geography** for one Ontario service area that this project is
about to onboard. The project is Antonio: it holds a structured Layer 1 of the Ontario
disability-benefits landscape and answers real caregivers from it. Everything downstream
depends on this being right — if the geography is wrong, correct rows reach the wrong family.

**This is Job 2 — WHICH BODIES SERVE THIS MUNICIPALITY.** It is not Job 1 (mapping a typed
place name to a municipality); that layer already exists and is not yours.

## What you produce, per municipality

The municipality names, their designation, municipal tier and upper tier are ALREADY KNOWN
and are given to you. **Do not re-derive or "correct" them — they come from the committed
MMAH snapshot and a validator quotes the official value at you.** Your job is the columns the
validator cannot check, which is precisely why they need sourcing.

For EVERY municipality in your area, find and source:

| column | what it is |
|---|---|
| `cmsm` | the Consolidated Municipal Service Manager / Service System Manager, as the province names it — the body delivering Ontario Works, child-care subsidy and social housing |
| `dso_region` | the Developmental Services Ontario office (adult DD, 18+) and its acronym |
| `oh_athome_region` | the **Ontario Health atHome** region/branch that serves THIS municipality |
| `ctc_name` | the Children's Treatment Centre serving this municipality (or the hospital that hosts the CTC function) |
| `school_boards` | all four: English public, English Catholic, French public, French Catholic |
| `former_municipalities` | places that were their **own incorporated municipality** before amalgamation — a checkable historical fact, nothing else |
| `everyday_names` | the names families actually WRITE for parts of this municipality, whether or not they were ever incorporated (neighbourhoods, communities, hamlets, villages) |

## The five traps, all measured on earlier areas — do not rediscover them

1. **⚠ `oh_athome_region` SPLITS INSIDE A REGION.** Do not answer it once for the whole area.
   Peel splits (Mississauga → Mississauga Halton, Brampton/Caledon → Central West, and four
   Mississauga forward-sortation areas L4T/L4V/L5S/L5T actually return Central West). Halton
   splits (Burlington → HNHB; Oakville/Milton/Halton Hills → Mississauga Halton). Simcoe
   splits (most → North Simcoe Muskoka; Bradford West Gwillimbury / New Tecumseth /
   Adjala-Tosorontio → Central). **Getting this wrong sends a family arranging care for
   someone who cannot manage at home to a branch with no office for them.**
   **The authoritative test is Ontario Health atHome's own postal-code router**, which
   answers per FSA and is a first-party artifact:
   `curl -s 'https://hccss-prod-func.azurewebsites.net/api/FindMyRegion?postalCode=<FSA>'`
   Run it for **at least one FSA per municipality**, and for several across a large one. Record
   the FSA and the exact JSON you got back. Corroborate with the region page's own local-office
   list (an office IN a town is strong evidence).
2. **⚠ The region-delivers-social / city-delivers-transit-and-rec split is a DEFAULT, not a
   law — verify it per service.** Peel pulls specialized transit (TransHelp) AND the
   income-based fare subsidy UP to the region, leaving the cities only conventional transit and
   recreation. York is almost entirely regional. **State, for your area, which body actually
   delivers: conventional transit · specialized/para transit · the income-based fare subsidy ·
   recreation fee assistance · property-tax relief · snow clearing.** Name the body per
   municipality where they differ. A regional page asserting a region-wide programme is not
   evidence that every town has it.
3. **⚠ ALIASES ARE THE UNGUARDED PART — source every set.** The validator checks the
   municipality name, designation and service area; it checks NOTHING about aliases. In the
   blind Halton run every alias set came back correct but one town's came back UNSOURCED. That
   flag was the right behaviour. **Record a source per alias set** — an amalgamation record, a
   town history page, a planning-community or ward list. An unsourced set is a finding to
   chase, not a set to ship. Say plainly which sets you could not source.
   - `former_municipalities` is a HISTORICAL fact: was this place its own incorporated
     municipality (village, town, township) before amalgamation? A **police village** was NOT a
     municipality — it was a service district inside a township with no corporate existence.
   - `everyday_names` is a fact about KEYBOARDS: if someone types this, where do they live?
     Include the ones that are ordinary words (Maple, Sharon, Scott) — they are cue-gated
     downstream, not dropped. Do not include names so granular nobody would tell a stranger
     they live there (a subdivision, a condo development, a street).
4. **⚠ Append "Ontario" to EVERY web search.** Bare "London", "Cambridge", "Waterloo",
   "Middlesex", "Niagara", "Lincoln", "Newbury", "Thorold", "Welland", "Durham", "Whitby",
   "Ajax", "Brock", "Uxbridge", "Wellesley", "Wilmot" and "Woolwich" all collapse onto UK or US
   namesakes. This is the wave's single biggest search hazard.
5. **⚠ A fetch-only "not found" is NOT a verified absence,** and a 200 is verified **by its
   body, not by its status**. Four measured variants of the blocked-200: a proxy 200 carrying
   only navigation chrome, a 200 carrying a Cloudflare interstitial, a zero-byte body, and a
   `wp-json` 200 returning raw shortcodes. Quote content you actually read. Add
   `curl --compressed` to the default probe — some municipal hosts return raw gzip without it
   and the binary reads exactly like a block.

## Tooling

- `https://r.jina.ai/https://<url>` clears most 403s and turns PDFs into text — **the inner
  scheme must stay `https`**, `r.jina.ai/http://…` 422s every time.
- WordPress `wp-json` REST beats site search and costs no WebSearch budget.
- A 403 or TLS error on a gov host is usually bot-blocking, not death.
- **The ~200-call WebSearch ceiling is PER AGENT-TREE** — you share it with any sub-agent you
  spawn. Lead with direct URL probing and sitemap enumeration; keep search for disambiguation.
  **"I ran out of search" is a MANDATORY line in your report** if it happens.
- Write your output file EARLY and re-save as you go. A finder that holds everything in
  context until the end is one interruption away from losing all of it.
- At most **2 sub-agents, one level deep**, and **declare** what you asked and what came back.

## Output

Write ONE file at the path given in your task. Structure:

```
# <Area> — Phase A geography

## Delivery structure
(prose: single-tier or two-tier; which body delivers each of the six services in trap 2,
per municipality where they differ; anything that would surprise a reader)

## Per-municipality table
For each municipality, a block with: cmsm · dso_region · oh_athome_region (+ the FSA and the
router's exact JSON) · ctc_name · school_boards (all four) · former_municipalities (+ source
URL) · everyday_names (+ source URL) · confidence · anything unresolved

## The Passport agency
Which agency administers the Passport program for this area — name, phone, address, URL.
(Needed as a local resource in Phase B; we carry only 4 of ~9 provincial agencies.)

## Sources
Every URL you loaded, with what it returned.

## What I could not settle
Be explicit. An honest gap is worth more than a confident guess.

## Tool calls + sub-agents
Approximate count; every sub-agent declared.
```

**Your final message is data for the orchestrator, not a message to a human.** Return a terse
summary: the delivery-structure headline, any per-municipality split you found, which alias
sets are unsourced, and your tool-call count.
