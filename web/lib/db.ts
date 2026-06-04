import { neon } from "@neondatabase/serverless";

/**
 * Neon turn-logging. Every completed turn is captured for the refinement loop
 * and the eventual voice fine-tune corpus (see notes/mvp_build_plan.md).
 *
 * Logging must NEVER break the user's reply — every write is wrapped so a DB
 * hiccup degrades to a logged error, not a failed response (reliability first).
 */

export type TurnLog = {
  threadId: string;
  turnIndex: number;
  userText: string;
  assistantText: string;
  model: string;
  promptVersion: string;
  inputTokens?: number;
  outputTokens?: number;
  cacheReadTokens?: number;
  cacheWriteTokens?: number;
  sttUsed: boolean;
};

let sql: ReturnType<typeof neon> | null = null;

function getSql() {
  if (sql === null) {
    const url = process.env.DATABASE_URL;
    if (!url) throw new Error("DATABASE_URL is not set");
    sql = neon(url);
  }
  return sql;
}

export async function logTurn(t: TurnLog): Promise<void> {
  try {
    await getSql()`
      insert into turns (
        thread_id, turn_index, user_text, assistant_text, model, prompt_version,
        input_tokens, output_tokens, cache_read_tokens, cache_write_tokens, stt_used
      ) values (
        ${t.threadId}, ${t.turnIndex}, ${t.userText}, ${t.assistantText},
        ${t.model}, ${t.promptVersion},
        ${t.inputTokens ?? null}, ${t.outputTokens ?? null},
        ${t.cacheReadTokens ?? null}, ${t.cacheWriteTokens ?? null}, ${t.sttUsed}
      )
    `;
  } catch (err) {
    console.error("logTurn failed (response was unaffected):", err);
  }
}
