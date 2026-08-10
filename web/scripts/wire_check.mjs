// Session 2A verification probe: read the newest logged turns and check the
// thinking-off usage signature at the point where it is actually observable.
//
// The wire observer in lib/anthropic.ts proves what was SENT. This proves what
// came back: that onFinish fired at all (a row exists), that the cached prefix
// was read rather than rewritten, and that the output/visible-token ratio sits
// at the thinking-off value (~1.34) rather than the thinking-on one (~3.3).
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

const rows = await sql`
  select thread_id, turn_index, created_at, model, prompt_version,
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
  const verdict =
    ratio === 0 ? "?" : ratio < 2 ? "thinking-OFF" : "THINKING-ON (!)";
  console.log(
    [
      new Date(r.created_at).toISOString().replace("T", " ").slice(0, 19),
      `${r.thread_id.slice(0, 8)}#${r.turn_index}`,
      r.model,
      r.prompt_version,
      `in=${r.input_tokens}`,
      `cr=${r.cache_read_tokens}`,
      `cw=${r.cache_write_tokens}`,
      `out=${r.output_tokens}`,
      `${r.answer_chars}ch`,
      `ratio=${ratio.toFixed(2)}`,
      verdict,
    ].join(" | "),
  );
}
