"use client";

import { useEffect, useRef, useState } from "react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import { downloadConversationPdf } from "@/lib/pdf";
import EmailModal from "@/components/EmailModal";

type Message = { role: "user" | "assistant"; content: string };

// Empty-state starter prompts. Each is a real caregiver opener in plain,
// first-person language, mapped to a job-to-be-done (the `job` code is for our
// own reference; the question text is what the user sees and sends). They meet
// the dominant beta finding — "awareness precedes navigation" — by turning the
// blank box into a map of what Antonio can help with. Tapping one sends it as
// the first message; the tiles then disappear for the rest of the conversation.
const STARTERS: { job: string; text: string }[] = [
  { job: "A1", text: "We just received a diagnosis. Where do we start?" },
  { job: "B2", text: "I heard about a benefit. Can we get that too?" },
  { job: "B3", text: "What should I ask my doctor about the Disability Tax Credit?" },
  { job: "D2", text: "What can we do safely without affecting ODSP payments?" },
  { job: "B4", text: "Can you check we're not missing any benefits?" },
  { job: "A2", text: "My child is turning 18. What should we plan for?" },
  { job: "N1", text: "Can you help me draft answers for a form about my child?" },
  { job: "B6", text: "I'm managing Passport funding. What items qualify?" },
];

// Three softly-bouncing dots, staggered. Used wherever we signal an in-progress
// state (transcribing, thinking) so the user always knows something is happening.
function TypingDots() {
  return (
    <span className="inline-flex items-center gap-1" aria-hidden="true">
      <span className="h-1.5 w-1.5 rounded-full bg-current animate-bounce [animation-delay:-0.3s]" />
      <span className="h-1.5 w-1.5 rounded-full bg-current animate-bounce [animation-delay:-0.15s]" />
      <span className="h-1.5 w-1.5 rounded-full bg-current animate-bounce" />
    </span>
  );
}

export default function Chat() {
  const [threadId, setThreadId] = useState<string>("");
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState("");
  const [sending, setSending] = useState(false);
  const [recording, setRecording] = useState(false);
  const [transcribing, setTranscribing] = useState(false);
  const [copiedIndex, setCopiedIndex] = useState<number | null>(null);
  const [downloading, setDownloading] = useState(false);
  const [emailOpen, setEmailOpen] = useState(false);
  const sttUsedRef = useRef(false);
  const recorderRef = useRef<MediaRecorder | null>(null);
  const chunksRef = useRef<Blob[]>([]);
  const scrollRef = useRef<HTMLDivElement | null>(null);
  const inputRef = useRef<HTMLTextAreaElement | null>(null);

  // One conversation = one thread. We mint a fresh thread_id per conversation
  // rather than persisting one across reloads: the message history lives in
  // memory and doesn't survive a reload, so a persisted id would bundle
  // unrelated conversations under a single thread — which corrupts
  // per-conversation analysis (and, later, the persistent family profile). A
  // fresh load or the "New conversation" action starts a new thread.
  useEffect(() => {
    setThreadId(crypto.randomUUID());
  }, []);

  function newConversation() {
    if (sending) return;
    setMessages([]);
    setInput("");
    sttUsedRef.current = false;
    setThreadId(crypto.randomUUID());
    inputRef.current?.focus();
  }

  useEffect(() => {
    scrollRef.current?.scrollTo({ top: scrollRef.current.scrollHeight, behavior: "smooth" });
  }, [messages]);

  // Auto-grow the composer with the text, up to ~6 lines (160px), then scroll
  // internally so the most recent line stays visible.
  useEffect(() => {
    const el = inputRef.current;
    if (!el) return;
    el.style.height = "auto";
    el.style.height = `${Math.min(el.scrollHeight, 160)}px`;
  }, [input]);

  async function send(textArg?: string) {
    // textArg is set when a starter tile sends its prompt; otherwise we take
    // the composer's contents. (A bare onClick passes an event, so we only
    // treat a real string as an override.)
    const text = (typeof textArg === "string" ? textArg : input).trim();
    if (!text || sending || !threadId) return;

    const sttUsed = sttUsedRef.current;
    const next: Message[] = [...messages, { role: "user", content: text }];
    setMessages([...next, { role: "assistant", content: "" }]);
    setInput("");
    sttUsedRef.current = false;
    setSending(true);

    try {
      const res = await fetch("/api/chat", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ threadId, messages: next, sttUsed }),
      });

      if (!res.ok || !res.body) {
        throw new Error(`chat failed: ${res.status}`);
      }

      const reader = res.body.getReader();
      const decoder = new TextDecoder();
      let acc = "";
      for (;;) {
        const { done, value } = await reader.read();
        if (done) break;
        acc += decoder.decode(value, { stream: true });
        setMessages((prev) => {
          const copy = [...prev];
          copy[copy.length - 1] = { role: "assistant", content: acc };
          return copy;
        });
      }
    } catch (err) {
      console.error(err);
      setMessages((prev) => {
        const copy = [...prev];
        copy[copy.length - 1] = {
          role: "assistant",
          content:
            "Something went wrong reaching me just now. Give it another try in a moment.",
        };
        return copy;
      });
    } finally {
      setSending(false);
    }
  }

  async function copyAnswer(i: number, text: string) {
    try {
      await navigator.clipboard.writeText(text);
      setCopiedIndex(i);
      setTimeout(() => setCopiedIndex((cur) => (cur === i ? null : cur)), 1500);
    } catch (err) {
      console.error("copy failed", err);
    }
  }

  async function downloadPdf() {
    if (downloading) return;
    setDownloading(true);
    try {
      await downloadConversationPdf(messages, new Date());
    } catch (err) {
      console.error("pdf download failed", err);
    } finally {
      setDownloading(false);
    }
  }

  async function toggleMic() {
    if (recording) {
      recorderRef.current?.stop();
      return;
    }
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      const recorder = new MediaRecorder(stream);
      chunksRef.current = [];
      recorder.ondataavailable = (e) => {
        if (e.data.size > 0) chunksRef.current.push(e.data);
      };
      recorder.onstop = async () => {
        stream.getTracks().forEach((t) => t.stop());
        setRecording(false);
        // recorder.mimeType is the format the browser actually captured —
        // webm/ogg on Chrome/Firefox, mp4 on Safari (iOS + desktop). Pass it
        // through so the server can name the file correctly for Groq.
        const mimeType = recorder.mimeType || "audio/webm";
        const blob = new Blob(chunksRef.current, { type: mimeType });
        if (blob.size === 0) return;
        setTranscribing(true);
        try {
          const fd = new FormData();
          fd.append("audio", blob, "speech");
          fd.append("mimeType", mimeType);
          const res = await fetch("/api/transcribe", { method: "POST", body: fd });
          const data = await res.json();
          if (data.text) {
            setInput((prev) => (prev ? `${prev} ${data.text}` : data.text));
            sttUsedRef.current = true;
          }
        } catch (err) {
          console.error("transcription failed", err);
        } finally {
          setTranscribing(false);
        }
      };
      recorderRef.current = recorder;
      recorder.start();
      setRecording(true);
    } catch (err) {
      console.error("mic unavailable", err);
    }
  }

  // The composer (mic-state line + input bubble). Rendered in one of two
  // places depending on state: centered in the empty screen, or docked at the
  // bottom once a conversation is underway. It's a plain helper (not a nested
  // component) so inlining it at the call site doesn't remount the textarea on
  // every render.
  function renderComposer(docked = false) {
    return (
      <>
        {(recording || transcribing) && (
          // Mic state line — always tell the user where we are: capturing their
          // voice, or turning it into text. Without this the wait feels broken.
          <div className="mb-2 flex items-center gap-2 px-2 text-sm text-muted">
            {recording ? (
              <>
                <span className="h-2 w-2 animate-pulse rounded-full bg-red-600" />
                <span>Recording… tap the mic to stop</span>
              </>
            ) : (
              <>
                <span className="animate-pulse">Transcribing</span>
                <TypingDots />
              </>
            )}
          </div>
        )}
        <div
          className={`flex items-end gap-2 rounded-2xl border border-border bg-surface shadow-[0_2px_10px_rgba(72,58,30,.05)] ${
            docked ? "pb-[7px] pl-[18px] pr-[7px] pt-[7px]" : "py-2 pl-5 pr-2"
          }`}
        >
          <textarea
            ref={inputRef}
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === "Enter" && !e.shiftKey) {
                e.preventDefault();
                send();
              }
            }}
            rows={1}
            placeholder={
              transcribing
                ? "Transcribing…"
                : docked
                  ? "Reply to Antonio…"
                  : "Type, or tap the mic to talk…"
            }
            className={`max-h-40 flex-1 resize-none overflow-y-auto bg-transparent py-2 leading-[1.4] text-fg outline-none placeholder:text-placeholder ${
              docked ? "text-[15px]" : "text-[16px]"
            }`}
          />
          <button
            type="button"
            onClick={toggleMic}
            disabled={transcribing}
            aria-label={recording ? "Stop recording" : "Start recording"}
            title={recording ? "Stop recording" : "Speak"}
            className={
              recording
                ? `flex ${docked ? "h-[38px] w-[38px]" : "h-10 w-10"} animate-pulse cursor-pointer items-center justify-center rounded-full bg-red-600 text-white ring-2 ring-red-300`
                : `flex ${docked ? "h-[38px] w-[38px]" : "h-10 w-10"} cursor-pointer items-center justify-center rounded-full border border-border bg-white text-[#7a7363] transition-colors hover:border-accent hover:text-accent disabled:cursor-default disabled:opacity-50`
            }
          >
            {recording ? (
              // Stop
              <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
                <rect x="6" y="6" width="12" height="12" rx="2" />
              </svg>
            ) : (
              // Flat microphone
              <svg
                width="20"
                height="20"
                viewBox="0 0 24 24"
                fill="none"
                stroke="currentColor"
                strokeWidth="1.7"
                strokeLinecap="round"
                strokeLinejoin="round"
                aria-hidden="true"
              >
                <rect x="9" y="2" width="6" height="12" rx="3" />
                <path d="M5 10v2a7 7 0 0 0 14 0v-2" />
                <line x1="12" y1="19" x2="12" y2="22" />
              </svg>
            )}
          </button>
          <button
            type="button"
            onClick={() => send()}
            disabled={sending || input.trim().length === 0}
            className={`flex cursor-pointer items-center rounded-full bg-accent font-semibold text-white transition-colors enabled:hover:bg-accent-hover disabled:cursor-default disabled:opacity-50 ${
              docked ? "h-[38px] px-[18px] text-[14px]" : "h-10 px-5 text-[14px]"
            }`}
          >
            Send
          </button>
        </div>
      </>
    );
  }

  return (
    <div className="flex h-dvh flex-col bg-bg">
      {messages.length === 0 ? (
        // Landing (empty state): no top bar — a centered identity block, hero,
        // input, and the starter tiles. The wrapper scrolls if the group is
        // taller than the viewport (e.g. 8 tiles on a small phone).
        <div className="flex-1 overflow-y-auto">
          <div className="mx-auto flex w-full max-w-[620px] flex-col items-center px-5 pb-14 pt-[60px] text-center">
            {/* Identity — wordmark centered in the column; the logo is pulled
                out of flow to its left so it doesn't shift the word off-center,
                and nudged up ~12% of its height. */}
            <div className="relative inline-flex items-center justify-center">
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <img
                src="/antonio-logo-terracotta.png"
                alt=""
                aria-hidden="true"
                className="absolute right-full mr-[11px] h-[34px] w-auto -translate-y-[12%]"
              />
              <span className="font-heading text-[19px] font-semibold tracking-[0.01em] text-fg">
                Antonio
              </span>
            </div>

            <p className="mt-[9px] text-[13px] font-normal text-faint">
              Disability Benefits for Ontario Families
            </p>

            <h1 className="mt-[44px] max-w-[560px] text-balance font-heading text-[32px] font-normal leading-[1.25] text-fg">
              Let&apos;s Find Every Benefit Your Family Qualifies For
            </h1>

            <p className="mt-4 max-w-[512px] text-[16px] font-normal leading-[1.6] text-muted">
              Tell me about yourself and the person you care for — where you
              live, their situation, whatever feels important. The more you
              share, the more I can do.
            </p>

            <div className="mt-[30px] w-full text-left">{renderComposer(false)}</div>

            <div className="mt-[30px] w-full text-left">
              <p className="mb-[13px] text-[13px] font-medium text-faint">
                Or start with a common question
              </p>
              <div className="grid grid-cols-1 gap-2.5 sm:grid-cols-2">
                {STARTERS.map((s) => (
                  <button
                    key={s.text}
                    type="button"
                    onClick={() => send(s.text)}
                    disabled={sending || !threadId}
                    className="cursor-pointer rounded-[13px] border border-border bg-surface px-[17px] py-[14px] text-left text-[14.5px] leading-[1.4] text-fg transition-all duration-150 hover:-translate-y-px hover:border-tile-hover-border hover:shadow-[0_4px_14px_rgba(72,58,30,.07)] disabled:cursor-default disabled:opacity-50"
                  >
                    {s.text}
                  </button>
                ))}
              </div>
            </div>
          </div>
        </div>
      ) : (
        // Active conversation: slim sticky header (deliberate override of the
        // handoff — always-reachable "New conversation"), a scrolling
        // conversation column, and the docked composer pinned at the bottom.
        <>
          <header className="flex h-[60px] shrink-0 items-center justify-between border-b border-border bg-bg px-6">
            <div className="flex items-center gap-[9px]">
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <img src="/antonio-logo-terracotta.png" alt="" aria-hidden="true" className="h-7 w-auto" />
              <span className="font-heading text-[16px] font-semibold text-fg">Antonio</span>
            </div>
            <button
              type="button"
              onClick={newConversation}
              disabled={sending}
              className="inline-flex shrink-0 cursor-pointer items-center gap-1.5 rounded-full border border-newconv-border bg-surface px-[15px] py-2 text-[13px] font-semibold text-[#5f5849] shadow-[0_1px_2px_rgba(72,58,30,.04)] transition-colors hover:border-accent hover:text-accent disabled:cursor-default disabled:opacity-50"
            >
              <span className="text-[16px] leading-none">+</span>
              New conversation
            </button>
          </header>

          <div ref={scrollRef} className="flex-1 overflow-y-auto">
            <div className="mx-auto flex max-w-[640px] flex-col gap-5 px-5 py-7">
            {messages.map((m, i) =>
          m.role === "user" ? (
            // Your messages: a compact bubble, right-aligned.
            <div key={i} className="flex justify-end">
              <div className="max-w-[78%] whitespace-pre-wrap rounded-[18px_18px_4px_18px] bg-user-bubble px-[18px] py-[13px] text-[15px] leading-[1.5] text-fg">
                {m.content}
              </div>
            </div>
          ) : (
            // Answers: avatar + rendered Markdown, sized for long-form reading.
            <div key={i} className="flex gap-3">
              <div className="mt-0.5 flex h-[30px] w-[30px] shrink-0 items-center justify-center rounded-full border border-border bg-surface">
                {/* eslint-disable-next-line @next/next/no-img-element */}
                <img src="/antonio-logo-terracotta.png" alt="" aria-hidden="true" className="h-[22px] w-auto" />
              </div>
              <div className="min-w-0 flex-1">
              <div
                className="answer-prose prose prose-sm max-w-none text-[15px] leading-[1.65] text-body
                  prose-headings:font-heading prose-headings:text-fg prose-headings:font-semibold prose-headings:mt-5 prose-headings:mb-2
                  prose-p:text-body prose-p:my-3
                  prose-strong:text-fg prose-strong:font-semibold
                  prose-a:text-accent prose-a:underline prose-a:underline-offset-2"
              >
                {m.content ? (
                  <ReactMarkdown
                    remarkPlugins={[remarkGfm]}
                    components={{
                      a: ({ href, children }) => (
                        <a href={href} target="_blank" rel="noopener noreferrer">
                          {children}
                        </a>
                      ),
                    }}
                  >
                    {m.content}
                  </ReactMarkdown>
                ) : sending ? (
                  // Thinking state — the model is generating but nothing has
                  // streamed back yet. A flashing word + bouncing dots so the
                  // user knows their message landed and an answer is coming.
                  <span className="inline-flex items-center gap-2 text-muted">
                    <span className="animate-pulse">Thinking</span>
                    <TypingDots />
                  </span>
                ) : null}
              </div>
              {/* Action row under each answer. Copy (per-answer) is on every
                  answer. Download PDF (whole-thread) appears only on the latest
                  answer — where the user lands when they finish reading — and
                  exports the entire conversation regardless of which answer it
                  sits under. Both hidden while the latest answer is streaming. */}
              {m.content && !(sending && i === messages.length - 1) && (
                <div className="mt-2 flex items-center gap-5">
                  <button
                    type="button"
                    onClick={() => copyAnswer(i, m.content)}
                    title={copiedIndex === i ? "Copied" : "Copy"}
                    aria-label={copiedIndex === i ? "Copied" : "Copy answer"}
                    className={`inline-flex cursor-pointer items-center gap-1.5 text-sm transition-colors ${
                      copiedIndex === i ? "text-accent" : "text-muted hover:text-accent"
                    }`}
                  >
                    {copiedIndex === i ? (
                      <>
                        <svg
                          width="16"
                          height="16"
                          viewBox="0 0 24 24"
                          fill="none"
                          stroke="currentColor"
                          strokeWidth="2"
                          strokeLinecap="round"
                          strokeLinejoin="round"
                          aria-hidden="true"
                        >
                          <polyline points="20 6 9 17 4 12" />
                        </svg>
                        <span>Copied</span>
                      </>
                    ) : (
                      <>
                        <svg
                          width="16"
                          height="16"
                          viewBox="0 0 24 24"
                          fill="none"
                          stroke="currentColor"
                          strokeWidth="2"
                          strokeLinecap="round"
                          strokeLinejoin="round"
                          aria-hidden="true"
                        >
                          <rect x="9" y="9" width="13" height="13" rx="2" ry="2" />
                          <path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1" />
                        </svg>
                        <span>Copy</span>
                      </>
                    )}
                  </button>
                  {i === messages.length - 1 && (
                    <>
                    <button
                      type="button"
                      onClick={downloadPdf}
                      disabled={downloading}
                      title="Download this conversation as a PDF"
                      aria-label="Download conversation as PDF"
                      className="inline-flex cursor-pointer items-center gap-1.5 text-sm text-muted transition-colors hover:text-accent disabled:cursor-default disabled:opacity-50"
                    >
                      <svg
                        width="16"
                        height="16"
                        viewBox="0 0 24 24"
                        fill="none"
                        stroke="currentColor"
                        strokeWidth="2"
                        strokeLinecap="round"
                        strokeLinejoin="round"
                        aria-hidden="true"
                      >
                        <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4" />
                        <polyline points="7 10 12 15 17 10" />
                        <line x1="12" y1="15" x2="12" y2="3" />
                      </svg>
                      <span>{downloading ? "Preparing…" : "PDF"}</span>
                    </button>
                    <button
                      type="button"
                      onClick={() => setEmailOpen(true)}
                      title="Email this conversation"
                      aria-label="Email this conversation"
                      className="inline-flex cursor-pointer items-center gap-1.5 text-sm text-muted transition-colors hover:text-accent"
                    >
                      <svg
                        width="16"
                        height="16"
                        viewBox="0 0 24 24"
                        fill="none"
                        stroke="currentColor"
                        strokeWidth="2"
                        strokeLinecap="round"
                        strokeLinejoin="round"
                        aria-hidden="true"
                      >
                        <rect x="2" y="4" width="20" height="16" rx="2" />
                        <path d="m22 7-10 5L2 7" />
                      </svg>
                      <span>Email</span>
                    </button>
                    </>
                  )}
                </div>
              )}
              </div>
            </div>
          ),
        )}
            </div>
          </div>
          <div className="shrink-0 border-t border-border bg-bg px-5 pb-[22px] pt-[14px]">
            <div className="mx-auto max-w-[640px]">{renderComposer(true)}</div>
          </div>
        </>
      )}
      <EmailModal
        open={emailOpen}
        onClose={() => setEmailOpen(false)}
        messages={messages}
        threadId={threadId}
      />
    </div>
  );
}
