// Create the turn-logging table in Neon. Run with the DB env loaded:
//   npm run db-init        (loads web/.env.local via --env-file)
import { neon } from "@neondatabase/serverless";

const url = process.env.DATABASE_URL;
if (!url) {
  console.error("DATABASE_URL is not set (expected in web/.env.local).");
  process.exit(1);
}

const sql = neon(url);

await sql`
  create table if not exists turns (
    id                 bigserial primary key,
    thread_id          text        not null,
    turn_index         int         not null,
    created_at         timestamptz not null default now(),
    user_text          text        not null,
    assistant_text     text,
    model              text        not null,
    prompt_version     text,
    input_tokens       int,
    output_tokens      int,
    cache_read_tokens  int,
    cache_write_tokens int,
    stt_used           boolean     not null default false
  )
`;

await sql`create index if not exists turns_thread_idx on turns (thread_id, turn_index)`;

// Which area slices the sharded prefix carried on this turn (comma-separated slugs;
// null = core only). Added 2026-08-10 with the sharding seam: the cache_read /
// cache_write sizes in the same row are only interpretable next to it. Added as an
// ALTER so an existing deployment picks it up without a rebuild.
await sql`alter table turns add column if not exists areas text`;

console.log("turns table ready.");

// Aggregate email-share log. We record HOW MANY recipients a conversation was
// emailed to — never the addresses themselves (see notes/memory). A shareability
// signal: a caregiver forwarding this is itself a Discovery + Trust signal.
await sql`
  create table if not exists email_shares (
    id              bigserial   primary key,
    thread_id       text        not null,
    recipient_count int         not null,
    created_at      timestamptz not null default now()
  )
`;
await sql`create index if not exists email_shares_thread_idx on email_shares (thread_id)`;

console.log("email_shares table ready.");
