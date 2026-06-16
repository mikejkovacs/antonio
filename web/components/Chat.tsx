"use client";

import { useEffect, useRef, useState } from "react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

type Message = { role: "user" | "assistant"; content: string };

export default function Chat() {
  const [threadId, setThreadId] = useState<string>("");
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState("");
  const [sending, setSending] = useState(false);
  const [recording, setRecording] = useState(false);
  const [transcribing, setTranscribing] = useState(false);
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

  async function send() {
    const text = input.trim();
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
              className="shrink-0 rounded-full border border-border px-3 py-1.5 text-sm text-accent disabled:opacity-50"
            >
              New conversation
            </button>
          )}
        </div>
        <p className="mt-1.5 text-base text-fg">
          Helping you find and claim the support your family is entitled to in
          Ontario.
        </p>
        <p className="mt-2 text-sm text-muted">
          Start by telling me about yourself and the person you care for — where
          you live, their situation, whatever feels important. The more you
          share, the more I can do. Type it, or tap the mic and talk.
        </p>
      </header>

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
            <div
              key={i}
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
                <span className="text-muted">…</span>
              ) : null}
            </div>
          ),
        )}
      </div>

      <div className="sticky bottom-0 bg-bg pb-4 pt-2">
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
                ? "flex h-10 w-10 items-center justify-center rounded-full bg-red-600 text-white"
                : "flex h-10 w-10 items-center justify-center rounded-full border border-border text-accent disabled:opacity-50"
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
            onClick={send}
            disabled={sending || input.trim().length === 0}
            className="flex h-10 items-center rounded-full bg-accent px-4 font-medium text-white disabled:opacity-50"
          >
            Send
          </button>
        </div>
      </div>
    </main>
  );
}
