import { anthropic } from "@ai-sdk/anthropic";
import { streamText, type ModelMessage } from "ai";
import { assembleSystemPrompt, getPromptVersion } from "@/lib/context";
import { logTurn } from "@/lib/db";

export const runtime = "nodejs";
export const maxDuration = 60; // Hobby ceiling; worst-case opus latency ~39s. We stream.

const MODEL = "claude-opus-4-8";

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
    // The ~212K Layer-1 prefix, marked for prompt caching. The same prefix is
    // sent on every turn for every user, so cache reads (~0.1x) dominate after
    // the first cold write within the 5-minute TTL.
    system: {
      role: "system",
      content: systemText,
      providerOptions: { anthropic: { cacheControl: { type: "ephemeral" } } },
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
