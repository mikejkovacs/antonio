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

console.log("turns table ready.");
