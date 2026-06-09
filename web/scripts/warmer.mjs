// Cache-warmer control. Flips the single-row `warmer_state` flag in Neon that
// gates /api/warm. This is the canonical, standalone control surface — Claude
// can run these same commands on request. See notes/cache_warmer_spec.md.
//
// Usage (DATABASE_URL loaded from web/.env.local via --env-file):
//   npm run warmer:init                 # create the table (idempotent), default OFF
//   npm run warmer:status               # show on/off + last ping
//   npm run warmer:on                   # turn warming ON
//   npm run warmer:on  -- demo with Pat # optional note
//   npm run warmer:off                  # turn warming OFF
import { neon } from "@neondatabase/serverless";

const url = process.env.DATABASE_URL;
if (!url || url.includes("placeholder")) {
  console.error(
    "DATABASE_URL is not set to a real Neon string in web/.env.local.",
  );
  process.exit(1);
}
const sql = neon(url);

const [, , cmd, ...rest] = process.argv;
const note = rest.filter((a) => !a.startsWith("--")).join(" ") || null;

function fmt(ts) {
  return ts ? new Date(ts).toISOString().replace("T", " ").slice(0, 16) : "never";
}

// Idempotent — every command ensures the table+row exist so `on`/`off`/`status`
// work even if `init` was never run explicitly.
async function ensureTable() {
  await sql`
    create table if not exists warmer_state (
      id             int primary key default 1,
      enabled        boolean     not null default false,
      note           text,
      last_pinged_at timestamptz,
      last_result    text,
      updated_at     timestamptz not null default now(),
      constraint warmer_state_singleton check (id = 1)
    )
  `;
  await sql`insert into warmer_state (id, enabled) values (1, false) on conflict (id) do nothing`;
}

async function init() {
  await ensureTable();
  console.log("warmer_state ready (default: OFF). Control with warmer:on / warmer:off.");
}

async function status() {
  await ensureTable();
  const [r] = await sql`
    select enabled, note, last_pinged_at, last_result, updated_at
    from warmer_state where id = 1
  `;
  console.log(`Cache warmer: ${r.enabled ? "ON  ✅" : "OFF ⏸"}`);
  console.log(`  changed:     ${fmt(r.updated_at)}${r.note ? `  — "${r.note}"` : ""}`);
  console.log(`  last ping:   ${fmt(r.last_pinged_at)}`);
  console.log(`  last result: ${r.last_result ?? "—"}`);
}

async function setEnabled(enabled) {
  await ensureTable();
  await sql`
    update warmer_state
    set enabled = ${enabled}, note = ${note}, updated_at = now()
    where id = 1
  `;
  console.log(`Cache warmer set to ${enabled ? "ON  ✅" : "OFF ⏸"}${note ? `  — "${note}"` : ""}.`);
}

const commands = {
  init,
  status,
  on: () => setEnabled(true),
  off: () => setEnabled(false),
};
const run = commands[cmd];
if (!run) {
  console.error("Commands: init | status | on | off");
  process.exit(1);
}
run().catch((e) => {
  console.error("Failed:", e.message);
  process.exit(1);
});
