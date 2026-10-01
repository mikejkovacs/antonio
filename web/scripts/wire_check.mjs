// Verification probe: read the newest logged turns and check, at the point where they
// are actually observable, the two things about a served turn that source code cannot
// prove — the thinking-off usage signature (Session 2A) and the sharded two-breakpoint
// cache cascade (Session 3).
//
// The wire observer in lib/anthropic.ts proves what was SENT. This proves what came
// back: that onFinish fired at all (a row exists — its ABSENCE is the failure signature
// for a turn killed by the 60s ceiling), that the cached prefix was read rather than
// rewritten, and that the output/visible-token ratio sits at the thinking-off value
// (~1.34) rather than the thinking-on one (~3.3).
//
// THE CASCADE SIGNATURE. With the sharded prefix, cache_read and cache_write together
// say which entries a turn hit, and the `areas` column says which slices it asked for:
//
//   cw ≈ CORE,      cr ≈ 0            cold — this turn wrote the shared core
//   cw ≈ slice,     cr ≈ CORE         first turn after a locale landed: core read, slice written
//   cw ≈ 0,         cr ≈ CORE+slice   warm, sliced — the cascade working
//   cw ≈ 0,         cr ≈ CORE         warm, core only (no locale yet)
//
// COLDNESS IS READ FROM THE ROW, NEVER FROM DEPLOY FRESHNESS. Cache entries are keyed on
// prefix bytes + model + API key and are shared across deployments — a preview deploy can
// warm the exact entry production then reads (measured 2026-08-10: 14 minutes apart). A
// turn is cold if and only if its own row shows a write with no read.
//
//   node --env-file=.env.local scripts/wire_check.mjs [limit]
import { neon } from "@neondatabase/serverless";

const url = process.env.DATABASE_URL;
if (!url || url.includes("placeholder")) {
  console.error("DATABASE_URL is not a real Neon string in web/.env.local.");
  process.exit(1);
}
const sql = neon(url);
const limit = Number(process.argv[2] ?? 6);

// Real token counts, MEASURED — not chars/4, which understates the Sonnet-5 tokenizer by ~54%.
// Used only to LABEL a row, so approximate is fine; but it has to track the artifact, or a
// correct cold write gets labelled something else and the label becomes the thing that lies.
//
// Re-measure after ANY change to the served bytes and update CORE_TOKENS here:
//     python3 scripts/measure_context_tokens.py --built
//
// 2026-08-11 (session E0): 230,908. Cross-area local resources stopped being promoted into core
// and now duplicate into each area's slice, and the derived row counts left core — so core FELL
// from 235,650 and every slice grew a little. Do not re-derive core from a share of the compact
// prefix: since E0 the two move in opposite directions as areas are added, which is the whole
// point of the change (notes/retrieval_design.md §10.7).
const PREFIX_TOKENS = 1467229; // unserved compact, measured 2026-10-01 (W2 ship) — past the window; reference only   // the unserved compact artifact, for reference only
const CORE_TOKENS = 240953;   // measured 2026-10-01 (W2 ship — Windsor prose + the oh_athome split rule)
const near = (a, b, tol = 0.12) => b > 0 && Math.abs(a - b) / b < tol;

const rows = await sql`
  select thread_id, turn_index, created_at, model, prompt_version, areas,
         input_tokens, output_tokens, cache_read_tokens, cache_write_tokens,
         length(assistant_text) as answer_chars, stt_used
  from turns
  order by created_at desc
  limit ${limit}
`;

if (rows.length === 0) {
  console.log("no rows");
  process.exit(0);
}

for (const r of rows.reverse()) {
  // Visible tokens estimated from characters at the ~4 chars/token rate used
  // elsewhere in this project. Ratio = output_tokens / visible_tokens; anything
  // near 1.3 is thinking-off, anything near 3 means private reasoning is back.
  const visible = r.answer_chars / 4;
  const ratio = r.output_tokens ? r.output_tokens / visible : 0;
  const thinking =
    ratio === 0 ? "?" : ratio < 2 ? "thinking-OFF" : "THINKING-ON (!)";

  const cr = r.cache_read_tokens ?? 0;
  const cw = r.cache_write_tokens ?? 0;
  const cache =
    cw === 0 && cr === 0 ? "NO CACHE (!)"
    : cr === 0 ? (near(cw, CORE_TOKENS) || near(cw, PREFIX_TOKENS) ? "COLD (wrote the core)" : "cold-ish write")
    : cw === 0 ? (r.areas ? "warm sliced" : "warm core-only")
    : near(cr, CORE_TOKENS) ? "SLICE ATTACHED (core read + slice written)"
    : "read + write";

  console.log(
    [
      new Date(r.created_at).toISOString().replace("T", " ").slice(0, 19),
      `${r.thread_id.slice(0, 8)}#${r.turn_index}`,
      r.model,
      r.prompt_version,
      `areas=${r.areas ?? "core-only"}`,
      `in=${r.input_tokens}`,
      `cr=${cr}`,
      `cw=${cw}`,
      `out=${r.output_tokens}`,
      `${r.answer_chars}ch`,
      `ratio=${ratio.toFixed(2)}`,
      thinking,
      cache,
    ].join(" | "),
  );
}

console.log(
  `\nreference (measured 2026-10-01, W2 ship): core ${CORE_TOKENS.toLocaleString()} tok · slices ` +
  `49.6k-153.7k tok (windsor is the deepest; prefix windsor 394,702 — 5.3K under the 400,000 line) · ` +
  `unserved compact ${PREFIX_TOKENS.toLocaleString()} tok. A turn is COLD only if ` +
  `its own row shows cw>0 with cr=0. Rows before 2026-08-11 read against the OLD core (235,650); 2026-08-11 to 08-20 against ` +
  `230,908-236,038. The slice band TRIPLED in R1 when the tier-2 shelf shipped.`,
);
