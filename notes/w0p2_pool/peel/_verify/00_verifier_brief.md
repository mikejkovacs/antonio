# Peel build-verification — shared verifier brief (2026-08-20)

You are one of four verifier sub-agents for the **Peel** build-verification wave. Your job is to
take a cluster of candidates that the sweep proposed as **SHIP** and decide, **live today**, whether
each one is actually build-ready — and at what shape.

## The six-test bar

Every candidate must pass all six, with the evidence written down, or it does not ship as proposed:

1. **Entity** — is this a real, independently verifiable body/programme, not a listing artefact,
   not a duplicate of something already carried, not a page section mistaken for a programme?
2. **URLs, loaded today** — load parent *and* child URLs **yourself today**. Record the literal
   status (`200 LOADED-OK`, `404`, `403 WAF`, `redirect to X`) and any "date modified" the page
   publishes. **A 200 is only a 200 if the BODY is the expected content** — a Cloudflare
   interstitial, a JS shell, a soft-404 or a generic landing page served under 200 is NOT a pass.
   Say which channel worked (curl / WebFetch / r.jina.ai) when they disagree.
3. **Catchment** — which municipalities does it actually serve? Peel = Mississauga · Brampton ·
   Caledon. Region-wide vs single-municipality is load-bearing and is a frequent sweep error.
4. **In-population match, with QUOTED eligibility** — paste the source's own eligibility sentence
   in quotation marks. A programme with no quotable disability/eligibility hook does not ship as a
   programme. Ages, diagnosis gates, income gates, referral gates — quote them.
5. **Contact** — a phone number and/or a route that a family can actually use today.
6. **Current operation** — evidence the thing is running *now*: a dated page, a live session
   listing, a current-year notice, a recent `modified` timestamp. **A registry/index record is not
   currency evidence** (see rules below).

## Verdicts you may return

- `BUILD-PROGRAM` — build a new program row.
- `BUILD-PROVIDER` — build a new `local_resources.csv` row (an organisation, not a benefit).
- `BUILD-PROGRAM (+ provider row)` — both.
- `DEPTH-EDIT` — the fact belongs on a row we already carry; name the row id if you can infer it.
- `CATCHMENT-EDIT` — the entity is carried; only its `serves_municipalities` is wrong/incomplete.
- `PHONE` — real, but a load-bearing fact (fee, per-diem, capacity, current status) is unpublished
  and must be phoned before ship. Say the exact question to ask and the number to call.
- `ABSENCE` — the verified-absence disposition, with the method that proved it and a timestamp.
- `REJECT` — does not ship: duplicate, out of scope, not disability-relevant, or evidence failed.
- `DOWNGRADE-TO-NEEDS-VERIFICATION` — a leg failed and it is not a clean reject.

**Expect roughly 25% of your cluster to MOVE off its proposed disposition.** That is the measured
rate this wave. If you return ~100% confirmation you have almost certainly not tested hard enough.

## The rules, measured this wave — apply all of them

- **Quote both sides of a correction.** If you say a source now says X where the sweep said Y, quote
  the sweep's Y *and* the source's X. Never paraphrase one side of a diff.
- **Timestamp every negative disk claim.** "Not on the site", "no such page", "0 results" must
  carry the date and the exact query/path that produced the zero.
- **Registries ≠ currency.** A 211/cioc/healthline record with a "Last Full Update" date proves the
  *index* was updated, not that the *service* runs. Currency needs the provider's own surface.
- **A 200 is verified by BODY, not by status code.** See test 2.
- **Own-site leg over named-and-checked lists.** If you assert a bounded absence, you must have
  read the provider's OWN site, not only an index that lists it. Index absence ≠ service absence.
- **Stigmatised-class absences need agency-site reads.** Sexuality, addiction, justice-involvement,
  abuse: these are systematically under-indexed. Never assert their absence from index sweeps alone.
- **Strikes never hedge rows.** If evidence fails, say the verdict moved. Do not ship a row with a
  softening caveat in place of a verdict.
- **Future-dated facts must be true in BOTH windows.** A fee/date/threshold labelled "effective
  2026-09-01" must be written so it is correct today and correct after that date, or flagged.
- **Low confidence never ships.** `confidence: low` is a PHONE or a
  DOWNGRADE-TO-NEEDS-VERIFICATION, never a BUILD.

## Output format

Write **one file**, at the path your task names, in the format of
`notes/w0p2_pool/verify_toronto_V1.md` (read its first ~150 lines for the house style):

1. A header stating the verification date and that every URL was loaded by you today.
2. A **verdict summary table** (`| verdict | n | items |`).
3. A **URL load-status table** for your whole cluster.
4. Then one section per candidate, `## <P-id>. <name> — **VERDICT**`, containing the six tests
   numbered, the quoted eligibility, and — where anything moved — a `⚠` block naming the move.
5. A **phone ledger** at the end: number, who to ask for, the exact question, why it blocks ship.
6. A closing **movement count**: how many of your N moved off their proposed disposition, and how.

Write terse, factual prose. No hedging, no filler. Where you could not verify something, say so
plainly and give it the honest verdict rather than a softened one.

## Budget

Work briskly. Prefer batched `curl -sS -o /dev/null -w '%{http_code} %{url_effective}\n' -L` sweeps
for status, then fetch bodies only for what you will actually quote. WebFetch is the fallback when
curl 403s (measured: `peelbehaviouralservices.ca` 403s to curl AND r.jina.ai but serves WebFetch).
Do **not** edit anything under `data/`, `prompts/`, or `scripts/`. Write only your one output file.
