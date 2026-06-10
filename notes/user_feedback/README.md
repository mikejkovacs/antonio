# User feedback — beta call capture

Where we capture notes from the beta calls (see `notes/beta_call_guide.md`). The point isn't a pile
of notes — it's to **prove or disprove the hypothesis**: can we understand the benefits landscape
well enough to *meaningfully help* a real caregiver? Measured by **Discovery / Activation / Trust**.

## How it works

- **One file per call**, named `YYYY-MM-DD_persona_FirstL.md` (e.g. `2026-06-10_professional_SaraK.md`).
  Copy `_TEMPLATE.md` for each.
- **Personas:** `caregiver` · `adjacent` · `professional`.
- **Anonymization:** first name + last initial (e.g. "Sara K."). Most of what's discussed is generic;
  there's little personal health detail. No codes needed.
- **Git:** committed to this private repo — versioned and convenient.
- **Workflow:** owner dictates (messy / voice is fine) → Claude structures it into the template, keeps
  the raw words, pulls verbatim quotes, tags the D/A/T signals, flags follow-ups, and updates
  `_themes.md`.

## Linking the website test (decoupled from the call)

There's usually a lag between the call and when the person actually tries the link — hours, or days.
That's fine. The call note stands on its own. When they do test, run `/conversation-review`, find
their Neon session by rough timestamp, and paste the actual queries into the **URL test** section of
that same call file.

## The rollup

`_themes.md` is where the calls add up — the running D/A/T tally, emerging patterns, reusable quotes,
open follow-ups, and any product/data issues surfaced. That's where the hypothesis actually gets
decided; the individual files feed it.
