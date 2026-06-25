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
  function renderComposer() {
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
        <div className="flex items-end gap-2 rounded-2xl border border-border bg-surface p-2">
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
            placeholder={transcribing ? "Transcribing…" : "Type or tap the mic…"}
            className="max-h-40 flex-1 resize-none overflow-y-auto bg-transparent px-2 py-2 text-fg outline-none"
          />
          <button
            type="button"
            onClick={toggleMic}
            disabled={transcribing}
            aria-label={recording ? "Stop recording" : "Start recording"}
            title={recording ? "Stop recording" : "Speak"}
            className={
              recording
                ? "flex h-10 w-10 animate-pulse cursor-pointer items-center justify-center rounded-full bg-red-600 text-white ring-2 ring-red-300"
                : "flex h-10 w-10 cursor-pointer items-center justify-center rounded-full border border-border text-accent transition-colors hover:border-accent disabled:cursor-default disabled:opacity-50"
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
                strokeWidth="2"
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
            className="flex h-10 cursor-pointer items-center rounded-full bg-accent px-4 font-medium text-white transition-colors enabled:hover:bg-[#264c50] disabled:cursor-default disabled:opacity-50"
          >
            Send
          </button>
        </div>
      </>
    );
  }

  return (
    <main className="mx-auto flex min-h-dvh max-w-3xl flex-col px-4 sm:px-6">
      <header className="border-b border-border py-5">
        <div className="flex items-start justify-between gap-3">
          <h1 className="text-xl font-semibold text-fg">Antonio</h1>
          {messages.length > 0 && (
            <button
              type="button"
              onClick={newConversation}
              disabled={sending}
              className="shrink-0 cursor-pointer rounded-full border border-border px-3 py-1.5 text-sm text-accent transition-colors hover:border-accent disabled:cursor-default disabled:opacity-50"
            >
              New conversation
            </button>
          )}
        </div>
        <p className="mt-1.5 text-base text-fg">
          Find every benefit your family qualifies for in Ontario
        </p>
      </header>

      {messages.length === 0 ? (
        // Empty state: the intro line, then the centered composer, then the
        // starter tiles below it. Vertically centered as a group; the wrapper
        // scrolls if the group is taller than the viewport (e.g. 8 tiles on a
        // small phone).
        <div className="flex flex-1 flex-col overflow-y-auto">
          <div className="m-auto w-full py-6">
            <p className="mb-[18px] text-sm text-muted">
              Start by telling me about yourself and the person you care for —
              where you live, their situation, whatever feels important. The
              more you share, the more I can do. Type it, or tap the mic and
              talk.
            </p>
            {renderComposer()}
            <div className="mt-6">
              <p className="mb-3 text-sm text-muted">
                Not sure where to begin? Tap one of these:
              </p>
              <div className="grid grid-cols-1 gap-2.5 sm:grid-cols-2 lg:grid-cols-4">
                {STARTERS.map((s) => (
                  <button
                    key={s.text}
                    type="button"
                    onClick={() => send(s.text)}
                    disabled={sending || !threadId}
                    className="cursor-pointer rounded-xl border border-border bg-surface px-3 py-2.5 text-left text-sm leading-snug text-fg transition-colors hover:border-accent disabled:cursor-default disabled:opacity-50"
                  >
                    {s.text}
                  </button>
                ))}
              </div>
            </div>
          </div>
        </div>
      ) : (
        // Active conversation: messages scroll, the composer docks at the
        // bottom and stays there for the rest of the thread.
        <>
          <div ref={scrollRef} className="flex-1 space-y-6 overflow-y-auto py-4">
            {messages.map((m, i) =>
          m.role === "user" ? (
            // Your messages: a compact bubble, right-aligned.
            <div key={i} className="flex justify-end">
              <div className="max-w-[85%] whitespace-pre-wrap rounded-2xl bg-accent px-4 py-2.5 text-white">
                {m.content}
              </div>
            </div>
          ) : (
            // Answers: full-width, rendered Markdown, sized for long-form reading.
            <div key={i}>
              <div
                className="prose prose-sm sm:prose-base max-w-none leading-relaxed text-fg
                  prose-headings:text-fg prose-headings:font-semibold prose-headings:mt-5 prose-headings:mb-2
                  prose-p:text-fg prose-p:my-3
                  prose-li:text-fg prose-li:my-1 prose-ul:my-3 prose-ol:my-3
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
          ),
        )}
          </div>
          <div className="sticky bottom-0 bg-bg pb-4 pt-2">{renderComposer()}</div>
        </>
      )}
      <EmailModal
        open={emailOpen}
        onClose={() => setEmailOpen(false)}
        messages={messages}
        threadId={threadId}
      />
    </main>
  );
}
