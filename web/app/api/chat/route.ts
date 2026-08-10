import { streamText, type ModelMessage } from "ai";
import {
  anthropic,
  MODEL,
  MAX_OUTPUT_TOKENS,
  PREFIX_CACHE_CONTROL,
  THINKING_OFF,
} from "@/lib/anthropic";
import { assembleSystemPrompt, getPromptVersion } from "@/lib/context";
import { logTurn } from "@/lib/db";

export const runtime = "nodejs";
// Vercel Hobby ceiling. Measured worst case on the golden suite: 26.3s
// (sonnet-5, thinking off) — ~2.3x headroom. For contrast, adaptive thinking at
// the DEFAULT effort (high) put 5 of 48 calls past this limit, peaking at
// 105.6s; blowing it kills the stream mid-answer AND skips the onFinish log
// write. That was high effort specifically, not thinking as such — thinking on
// at `effort: low` is a real, still-untested middle option. See lib/anthropic.ts.
export const maxDuration = 60;

// Model, max tokens, thinking-off and the prefix cache_control all live in
// lib/anthropic.ts — one module both this route and /api/warm import, so the
// runtime config cannot fork between them. The thinking-off rationale and the
// two config bugs that produced it are documented there.
//
// Thinking-off was validated on the full golden suite: 38/44 machine (best of
// any run), proactivity + discovery canaries intact, median latency 14.6s.

type ClientMessage = { role: "user" | "assistant"; content: string };

export async function POST(req: Request) {
  const { threadId, messages, sttUsed } = (await req.json()) as {
    threadId: string;
    messages: ClientMessage[];
    sttUsed?: boolean;
  };

  if (!threadId || !Array.isArray(messages) || messages.length === 0) {
    return new Response("Bad request", { status: 400 });
  }

  const systemText = assembleSystemPrompt();
  const userTurns = messages.filter((m) => m.role === "user");
  const lastUser = userTurns.at(-1)?.content ?? "";
  const turnIndex = userTurns.length - 1;

  const result = streamText({
    model: anthropic(MODEL),
    maxOutputTokens: MAX_OUTPUT_TOKENS,
    providerOptions: THINKING_OFF,
    // The Layer-1 prefix, marked for prompt caching (see lib/anthropic.ts).
    system: {
      role: "system",
      content: systemText,
      providerOptions: PREFIX_CACHE_CONTROL,
    },
    messages: messages as ModelMessage[],
    onFinish: async ({ text, usage, providerMetadata }) => {
      const cacheWrite = providerMetadata?.anthropic?.cacheCreationInputTokens;
      await logTurn({
        threadId,
        turnIndex,
        userText: lastUser,
        assistantText: text,
        model: MODEL,
        promptVersion: getPromptVersion(),
        inputTokens: usage?.inputTokens,
        outputTokens: usage?.outputTokens,
        cacheReadTokens: usage?.cachedInputTokens,
        cacheWriteTokens: typeof cacheWrite === "number" ? cacheWrite : undefined,
        sttUsed: Boolean(sttUsed),
      });
    },
  });

  return result.toTextStreamResponse();
}
