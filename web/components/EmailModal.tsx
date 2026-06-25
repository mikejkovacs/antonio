"use client";

import { useEffect, useRef, useState } from "react";
import { getConversationPdfBase64 } from "@/lib/pdf";

type Message = { role: "user" | "assistant"; content: string };
type Status = "idle" | "sending" | "sent" | "error";

const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const MAX_RECIPIENTS = 5; // owner + shared

export default function EmailModal({
  open,
  onClose,
  messages,
  threadId,
}: {
  open: boolean;
  onClose: () => void;
  messages: Message[];
  threadId: string;
}) {
  const [ownerEmail, setOwnerEmail] = useState("");
  const [shared, setShared] = useState<string[]>([""]);
  const [status, setStatus] = useState<Status>("idle");
  const [errorMsg, setErrorMsg] = useState("");
  const firstFieldRef = useRef<HTMLInputElement | null>(null);

  // Reset to a clean form each time it opens, and focus the first field.
  useEffect(() => {
    if (!open) return;
    setOwnerEmail("");
    setShared([""]);
    setStatus("idle");
    setErrorMsg("");
    const t = setTimeout(() => firstFieldRef.current?.focus(), 50);
    return () => clearTimeout(t);
  }, [open]);

  // Escape closes (unless mid-send).
  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape" && status !== "sending") onClose();
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [open, status, onClose]);

  if (!open) return null;

  const validRecipients = [ownerEmail, ...shared]
    .map((e) => e.trim())
    .filter((e) => EMAIL_RE.test(e));
  const canSend = validRecipients.length > 0 && status !== "sending";
  const totalFields = 1 + shared.length;

  async function handleSend() {
    if (!canSend) return;
    setStatus("sending");
    setErrorMsg("");
    try {
      const { base64, filename } = await getConversationPdfBase64(messages, new Date());
      const res = await fetch("/api/email", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({
          threadId,
          ownerEmail: ownerEmail.trim(),
          sharedEmails: shared.map((e) => e.trim()).filter(Boolean),
          pdfBase64: base64,
          filename,
        }),
      });
      if (!res.ok) {
        const data = await res.json().catch(() => ({}));
        throw new Error(data.error || "Couldn't send — please try again");
      }
      setStatus("sent");
      setTimeout(onClose, 1500);
    } catch (err) {
      setStatus("error");
      setErrorMsg(err instanceof Error ? err.message : "Couldn't send — please try again");
    }
  }

  const inputClass =
    "w-full rounded-xl border border-border bg-bg px-3 py-2.5 text-sm text-fg outline-none placeholder:text-muted focus:border-accent";

  return (
    <div
      role="dialog"
      aria-modal="true"
      aria-label="Email this conversation"
      className="fixed inset-0 z-50 flex items-end justify-center bg-black/40 sm:items-center sm:p-4"
      onClick={() => status !== "sending" && onClose()}
    >
      <div
        className="w-full rounded-t-2xl border border-border bg-surface p-5 shadow-xl sm:max-w-md sm:rounded-2xl"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="flex items-start justify-between gap-3">
          <h2 className="text-base font-semibold text-fg">Email this conversation</h2>
          <button
            type="button"
            onClick={onClose}
            disabled={status === "sending"}
            aria-label="Close"
            className="shrink-0 cursor-pointer rounded-full p-1 text-muted transition-colors hover:text-accent disabled:cursor-default disabled:opacity-50"
          >
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" aria-hidden="true">
              <line x1="18" y1="6" x2="6" y2="18" />
              <line x1="6" y1="6" x2="18" y2="18" />
            </svg>
          </button>
        </div>
        <p className="mt-1 text-sm text-muted">
          We&apos;ll send the conversation as a PDF to:
        </p>

        <div className="mt-4 space-y-2.5">
          <input
            ref={firstFieldRef}
            type="email"
            inputMode="email"
            value={ownerEmail}
            onChange={(e) => setOwnerEmail(e.target.value)}
            placeholder="Your email"
            className={inputClass}
          />
          {shared.map((val, i) => (
            <input
              key={i}
              type="email"
              inputMode="email"
              value={val}
              onChange={(e) =>
                setShared((prev) => prev.map((v, j) => (j === i ? e.target.value : v)))
              }
              placeholder="Share with someone else (optional)"
              className={inputClass}
            />
          ))}
        </div>

        {totalFields < MAX_RECIPIENTS && (
          <button
            type="button"
            onClick={() => setShared((prev) => [...prev, ""])}
            className="mt-2.5 inline-flex cursor-pointer items-center gap-1 text-sm text-muted transition-colors hover:text-accent"
          >
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" aria-hidden="true">
              <line x1="12" y1="5" x2="12" y2="19" />
              <line x1="5" y1="12" x2="19" y2="12" />
            </svg>
            Add another
          </button>
        )}

        {status === "error" && (
          <p className="mt-3 text-sm text-red-600">{errorMsg}</p>
        )}

        <div className="mt-5 flex items-center justify-end gap-3">
          {status === "sent" ? (
            <span className="inline-flex items-center gap-1.5 text-sm font-medium text-accent">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
                <polyline points="20 6 9 17 4 12" />
              </svg>
              Sent
            </span>
          ) : (
            <>
              <button
                type="button"
                onClick={onClose}
                disabled={status === "sending"}
                className="cursor-pointer rounded-full px-3 py-2 text-sm text-muted transition-colors hover:text-accent disabled:cursor-default disabled:opacity-50"
              >
                Cancel
              </button>
              <button
                type="button"
                onClick={handleSend}
                disabled={!canSend}
                className="cursor-pointer rounded-full bg-accent px-4 py-2 text-sm font-medium text-white transition-colors enabled:hover:bg-accent-hover disabled:cursor-default disabled:opacity-50"
              >
                {status === "sending" ? "Sending…" : "Send"}
              </button>
            </>
          )}
        </div>
      </div>
    </div>
  );
}
