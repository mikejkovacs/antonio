# W1 — the per-finder task wrapper (what every finder task says on top of the shared brief)

Every finder agent is launched with: this wrapper, filled in for its area and modality.
Kept here so the briefs are re-derivable — W0's finding 3, "commit the pool, not the
scorecard", applied to the instructions as well as the output.

```
Read these two files IN FULL before anything else:
  notes/w1_pool/00_finder_brief.md     — the shared rules, the evidence bar, the tooling traps
  notes/w1_pool/<area>/00_phase_a.md   — this area's geography, delivery structure and bodies

Repo: /Users/michaelkovacs/Developer/Antonio

AREA: <name> (slug <slug>) — <n> municipalities: <list>
MODALITY: <nn>_<name> — <one paragraph of what this modality IS and is not>
MODEL: you are running on <model>, named explicitly. If you spawn a sub-agent you must name
its model explicitly too — an unstated model is inherited and silently invalidates the arm.

You are BLIND TO THE OTHER MODALITIES by design. Do not try to guess what they are covering
and do not narrow your sweep to avoid overlap: overlap is cheap, a shared blind spot is not.

Write:
  notes/w1_pool/<area>/findings/<nn>_<name>.md        the candidates
  notes/w1_pool/<area>/findings/<nn>_<name>_hunt.md   the hunt record
Write them EARLY and re-save as you go. Commit named paths only, never `git add -A`.
```

## The modality set (same six E0d measured as producing shippable rows, plus three)

| id | modality | note |
|---|---|---|
| `01_municipal` | every lower-tier municipality's own site, separately | **18/18 precision, the cleanest source measured — never thin it.** Start from the municipality's own accessibility / "services for people with disabilities" index, not the benefits tree. Never use the site's own disability TAG as a scope filter, and never read the URL path as eligibility. |
| `02_211index` | the community index, searched by need | biggest single shippable contributor (31). Identify the platform, establish ITS cap empirically, drive the taxonomy. |
| `03_cmsm` | the service system manager's own site incl. the A–Z index | not just the disability-framed pages |
| `04_provlocal` | provincial programme → local delivery agent | produced a whole layer seven other modalities missed. "Administered centrally, no local agent" is a real answer and gets recorded. |
| `05_news` | local news + council/staff reports | the ONLY modality that sees what is new, ending or just changed. The service manager's grant-recipient list is itself a programme index. |
| `06_snowball` | agency snowball | highest volume, **32% precision** — filter its output, never treat it as rows |
| `07_browser` | the JS-gated / accordion / interstitial layer, with a real browser | W0: ~19 "JS-only" deferrals included a DELETED page and a MISLABELLED id. A "needs browser" claim must distinguish "renders elsewhere" from "gone". |
| `08_axes_a` · `09_axes_b` · `10_axes_c` | the standing category axes, split three ways | `notes/w1_pool/00_category_axes.md`. **Assigned sweeps, never left to a dry-pass count.** |

**Funding aggregators are NOT swept** — 4 shippable of 33, measured. The province-wide funder
register (`notes/provincial_funder_register.md`) is reused. A local-funder sweep runs only where
a chapter is genuinely area-specific, and that is a finding for `06_snowball` to raise.
