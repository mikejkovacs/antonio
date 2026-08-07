import { anthropic } from "@ai-sdk/anthropic";
import { streamText, type ModelMessage } from "ai";
import { assembleSystemPrompt, getPromptVersion } from "@/lib/context";
import { logTurn } from "@/lib/db";

export const runtime = "nodejs";
export const maxDuration = 60; // Hobby ceiling; worst-case latency ~39s on opus. We stream.

// Kept in lockstep with scripts/run_golden_tests.py (same model, same max tokens,
// same thinking mode) so the golden suite grades the exact configuration that
// serves real caregivers — the clean-eval rule. Adaptive thinking is the
// claude-sonnet-5 default when `thinking` is unset, which is what both sides do.
const MODEL = "claude-sonnet-5";
const MAX_OUTPUT_TOKENS = 16000;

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
    // The ~233K Layer-1 prefix, marked for prompt caching. The same prefix is
    // sent on every turn for EVERY user (shared, identical prefix), so one
    // person's question keeps it warm for everyone. ttl '1h' (vs the 5m
    // default) means intermittent testers who come back within the hour hit the
    // cache (~$0.13) instead of paying cold (~$1.37) — the dominant cost lever
    // for sparse feedback traffic. 1h cache is GA (no beta header needed).
    system: {
      role: "system",
      content: systemText,
      providerOptions: {
        anthropic: { cacheControl: { type: "ephemeral", ttl: "1h" } },
      },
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
