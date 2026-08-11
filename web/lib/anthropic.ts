import { createAnthropic } from "@ai-sdk/anthropic";

/**
 * THE SINGLE SOURCE OF RUNTIME CONFIG for every Anthropic call this app makes.
 *
 * Both callers (/api/chat and /api/warm) import from here so the config cannot
 * fork. It used to: the warm route built its own plain `anthropic` instance with
 * no thinking field and its own copy of the model id. That divergence was benign
 * only by luck — the two calls must produce a byte-identical prefix or they stop
 * sharing the same cache entry, and nothing enforced it.
 *
 * Kept in lockstep with scripts/run_golden_tests.py (same model, same max tokens,
 * same thinking mode) so the golden suite grades the exact configuration that
 * serves real caregivers — the clean-eval rule.
 */
export const MODEL = "claude-sonnet-5";
export const MAX_OUTPUT_TOKENS = 16000;

/**
 * Thinking is OFF, stated explicitly. Two reasons it must never be left to the
 * model default:
 *   1. The default FLIPPED between generations — omitting `thinking` meant OFF
 *      on claude-opus-4-8 but ADAPTIVE on claude-sonnet-5. Leaving it unset is
 *      what silently turned thinking on during the swap.
 *   2. With adaptive thinking on, ~70% of output tokens were private reasoning
 *      and 5 of 48 golden calls ran past the chat route's 60s maxDuration —
 *      which kills the function mid-stream, truncating the answer AND skipping
 *      the onFinish log write. Measured 2026-08-07.
 *
 * HOW it is set has its own history. On @ai-sdk/anthropic <= 3.0.91 this option
 * was SILENTLY DROPPED when the value was `{type:"disabled"}`: the provider only
 * forwarded `thinking` when it was *enabled* (legacy budget_tokens-era
 * behaviour), so the request went out with no `thinking` field — which on
 * sonnet-5 means ADAPTIVE. That shipped thinking-ON to production on 2026-08-10.
 * The stopgap was a `createAnthropic({ fetch })` wrapper that wrote the field
 * onto the wire by hand.
 *
 * Fixed upstream in 3.0.93 (`sendThinking = isThinking || type === "disabled"`),
 * which this app pins at 3.0.107 — so the option below is now genuinely
 * forwarded and the wire mutation is retired. Verified by observing the outgoing
 * request body, not by reading the provider source: see assertWireInvariants.
 */
export const THINKING_OFF = {
  anthropic: { thinking: { type: "disabled" as const } },
};

/**
 * The cache breakpoint marker, used on BOTH marked blocks of the sharded prefix — the
 * core block and the last area slice (lib/context.ts). One constant, imported by
 * /api/chat, /api/warm and the seam, because two breakpoints spelled out in two places
 * is two chances to write a different cache entry than the one real turns read.
 *
 * The core block is byte-identical for EVERY user, so one person's question keeps it warm
 * for everyone; a slice is shared by everyone in that service area. ttl '1h' (vs the 5m
 * default) means intermittent testers who come back within the hour hit the cache instead
 * of paying a cold write — the dominant cost lever for sparse feedback traffic. 1h cache
 * is GA (no beta header needed). TTL is not a variable in the sharding change: both marked
 * blocks carry the same 1h that the single block carried before.
 */
export const PREFIX_CACHE_CONTROL = {
  anthropic: { cacheControl: { type: "ephemeral" as const, ttl: "1h" } },
};

type WireBody = {
  model?: string;
  max_tokens?: number;
  thinking?: { type?: string };
  system?: Array<{ text?: string; cache_control?: unknown }>;
};

/**
 * Wire verification, not wire mutation.
 *
 * This wrapper began life as a hack that FORCED `thinking` onto the outgoing
 * body. That job now belongs to the provider. What survives is the instrument:
 * the only place in this codebase that can see what is actually sent to
 * api.anthropic.com. Two config bugs shipped to real caregivers because reading
 * the source proved nothing — both passed code review. Anything asserted about
 * the request is asserted here or it is not asserted at all.
 *
 * Deliberately does not throw: a serving turn should not die because an
 * assertion tripped. It logs loudly instead, and the Neon usage signature
 * (output/visible-token ratio ~1.34 thinking-off vs ~3.3 thinking-on) is the
 * independent second signal.
 */
function assertWireInvariants(body: WireBody): void {
  const system = body.system ?? [];
  const observed = {
    model: body.model,
    max_tokens: body.max_tokens,
    thinking: body.thinking,
    system_blocks: system.length,
    system_cache_control: system.map((b) => b.cache_control),
    system_block_chars: system.map((b) => b.text?.length ?? 0),
    system_chars: system.reduce((n, b) => n + (b.text?.length ?? 0), 0),
  };

  const problems: string[] = [];
  if (body.thinking?.type !== "disabled") {
    problems.push(`thinking is ${JSON.stringify(body.thinking)}, expected {"type":"disabled"}`);
  }
  if (body.model !== MODEL) {
    problems.push(`model is ${body.model}, expected ${MODEL}`);
  }

  // The sharded prefix's cascade, asserted at the only place it is observable. This used
  // to be `system.some(b => b.cache_control)` — true of any prefix with a breakpoint
  // anywhere, which would have passed a request that lost its SECOND breakpoint entirely
  // (slices billed at 1x on every turn, answers unchanged, nothing to notice). The shape
  // is exact: breakpoint on the core block, breakpoint on the last block, nothing else.
  // With core only, those are the same block and one breakpoint is correct.
  const marked = system.filter((b) => b.cache_control).length;
  const expected = system.length > 1 ? 2 : 1;
  if (system.length === 0) {
    problems.push("system prefix is empty");
  } else if (!system[0].cache_control) {
    problems.push("no cache_control breakpoint on the core block");
  } else if (!system[system.length - 1].cache_control) {
    problems.push(`no cache_control breakpoint on the last of ${system.length} system blocks`);
  } else if (marked !== expected) {
    problems.push(`${marked} cache_control breakpoints over ${system.length} system blocks, expected ${expected}`);
  }

  if (problems.length > 0) {
    console.error("[WIRE] INVARIANT VIOLATED:", problems.join("; "), observed);
  } else if (process.env.VERCEL_ENV !== "production") {
    // Verbose only off-production, so a preview deploy can be observed directly.
    console.log("[WIRE] ok", JSON.stringify(observed));
  }
}

export const anthropic = createAnthropic({
  fetch: async (url, init) => {
    if (init?.body && typeof init.body === "string") {
      try {
        assertWireInvariants(JSON.parse(init.body) as WireBody);
      } catch {
        // Non-JSON body, or a shape we don't recognise: observing must never be
        // able to break the request it is observing.
      }
    }
    return fetch(url, init);
  },
});
