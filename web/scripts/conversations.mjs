// Pull logged conversations out of Neon for review, cataloguing, and training.
// See notes/transcript_learning_runbook.md for the working process this supports.
//
// Usage (DATABASE_URL is loaded from web/.env.local via --env-file):
//   npm run convos:list                      # recent sessions, one line each
//   npm run convos:list -- --since 2026-06-01 --limit 50
//   npm run convos:show -- <thread_id>       # full back-and-forth for one session
//   npm run convos:export -- --out convos.jsonl   # one JSON object per thread
//   npm run convos:export -- --since 2026-06-04 --out today.jsonl
import { neon } from "@neondatabase/serverless";
import { writeFileSync } from "node:fs";

const url = process.env.DATABASE_URL;
if (!url || url.includes("placeholder")) {
  console.error(
    "DATABASE_URL is not set to a real Neon string in web/.env.local.",
  );
  process.exit(1);
}
const sql = neon(url);

// --- tiny arg parser -------------------------------------------------------
const [, , cmd, ...rest] = process.argv;
function flag(name, fallback = undefined) {
  const i = rest.indexOf(`--${name}`);
  return i >= 0 && rest[i + 1] ? rest[i + 1] : fallback;
}
const positional = rest.filter((a) => !a.startsWith("--") && rest[rest.indexOf(a) - 1]?.startsWith("--") !== true);

function fmt(ts) {
  return new Date(ts).toISOString().replace("T", " ").slice(0, 16);
}

// --- commands --------------------------------------------------------------
async function list() {
  const since = flag("since", "1970-01-01");
  const limit = Number(flag("limit", "50"));
  const rows = await sql`
    select thread_id,
           count(*)::int                       as turns,
           min(created_at)                      as started,
           max(created_at)                      as last,
           bool_or(stt_used)                    as used_voice,
           (array_agg(user_text order by turn_index))[1] as first_q
    from turns
    where created_at >= ${since}
    group by thread_id
    order by last desc
    limit ${limit}
  `;
  if (!rows.length) return console.log("No conversations found.");
  console.log(`${rows.length} session(s):\n`);
  for (const r of rows) {
    const snippet = (r.first_q || "").replace(/\s+/g, " ").slice(0, 60);
    console.log(
      `${fmt(r.started)}  ${String(r.turns).padStart(2)} turns  ${r.used_voice ? "🎙 " : "   "}${r.thread_id}`,
    );
    console.log(`    "${snippet}${snippet.length >= 60 ? "…" : ""}"`);
  }
}

async function show() {
  const threadId = positional[0] || rest.find((a) => !a.startsWith("--"));
  if (!threadId) {
    console.error("Usage: npm run convos:show -- <thread_id>");
    process.exit(1);
  }
  const rows = await sql`
    select turn_index, user_text, assistant_text, stt_used, created_at,
           input_tokens, output_tokens, cache_read_tokens
    from turns where thread_id = ${threadId} order by turn_index
  `;
  if (!rows.length) return console.log(`No turns for thread ${threadId}.`);
  console.log(`Thread ${threadId} — ${rows.length} turn(s)\n${"=".repeat(60)}`);
  for (const t of rows) {
    console.log(`\n[turn ${t.turn_index}]  ${fmt(t.created_at)}${t.stt_used ? "  (voice)" : ""}`);
    console.log(`\nUSER:\n${t.user_text}\n`);
    console.log(`ASSISTANT:\n${t.assistant_text ?? "(no response logged)"}\n${"-".repeat(60)}`);
  }
}

async function exportThreads() {
  const since = flag("since", "1970-01-01");
  const out = flag("out", "conversations.jsonl");
  const rows = await sql`
    select thread_id, turn_index, user_text, assistant_text, stt_used,
           model, prompt_version, input_tokens, output_tokens,
           cache_read_tokens, cache_write_tokens, created_at
    from turns where created_at >= ${since}
    order by thread_id, turn_index
  `;
  const threads = new Map();
  for (const r of rows) {
    if (!threads.has(r.thread_id)) {
      threads.set(r.thread_id, { thread_id: r.thread_id, started: r.created_at, turns: [] });
    }
    threads.get(r.thread_id).turns.push({
      turn_index: r.turn_index,
      stt_used: r.stt_used,
      user_text: r.user_text,
      assistant_text: r.assistant_text,
      model: r.model,
      prompt_version: r.prompt_version,
      tokens: {
        input: r.input_tokens,
        output: r.output_tokens,
        cache_read: r.cache_read_tokens,
        cache_write: r.cache_write_tokens,
      },
    });
  }
  const lines = [...threads.values()].map((t) => JSON.stringify(t)).join("\n");
  writeFileSync(out, lines + (lines ? "\n" : ""));
  console.log(`Exported ${threads.size} thread(s) (${rows.length} turns) -> ${out}`);
}

const commands = { list, show, export: exportThreads };
const run = commands[cmd];
if (!run) {
  console.error("Commands: list | show <thread_id> | export");
  process.exit(1);
}
run().catch((e) => {
  console.error("Failed:", e.message);
  process.exit(1);
});
