import { Resend } from "resend";
import { logEmailShare } from "@/lib/db";

export const runtime = "nodejs";
export const maxDuration = 30;

const FROM = "Antonio <noreply@askantonio.ca>";
const SITE = "https://askantonio.ca";
const MAX_RECIPIENTS = 5;
const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

type Kind = "owner" | "shared";

/**
 * Two conditional cover notes (spec: notes/memory f18-jtbd-affordances). The
 * person who had the conversation ("Your email") gets the owner note; anyone
 * they share with gets a "shared with you" variant — honest, one explainer
 * line, a single soft link. Each recipient gets a SEPARATE email so they don't
 * see one another's addresses.
 */
function coverNote(kind: Kind): { subject: string; html: string; text: string } {
  const link = `<a href="${SITE}" style="color:#2f5d62">askantonio.ca</a>`;
  const shell = (paras: string[]) =>
    `<div style="font-family:-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif;max-width:560px;margin:0 auto;padding:8px 4px">${paras
      .map((p) => `<p style="margin:0 0 16px;color:#1f2733;font-size:15px;line-height:1.55">${p}</p>`)
      .join("")}</div>`;

  if (kind === "owner") {
    return {
      subject: "Your conversation with Antonio",
      html: shell([
        "Here's your recent conversation with Antonio, attached as a PDF.",
        `We hope it was helpful. If more questions come up — about benefits, forms, or what to do next — Antonio is here whenever you need: ${link}`,
        "— Antonio",
      ]),
      text: "Here's your recent conversation with Antonio, attached as a PDF.\n\nWe hope it was helpful. If more questions come up — about benefits, forms, or what to do next — Antonio is here whenever you need: askantonio.ca\n\n— Antonio",
    };
  }
  return {
    subject: "A conversation with Antonio was shared with you",
    html: shell([
      "Someone shared their recent conversation with Antonio with you — it's attached as a PDF.",
      `Antonio is a free tool that helps Ontario families find and claim the disability benefits and supports they're entitled to. If it's useful, you can ask your own questions anytime: ${link}`,
      "— Antonio",
    ]),
    text: "Someone shared their recent conversation with Antonio with you — it's attached as a PDF.\n\nAntonio is a free tool that helps Ontario families find and claim the disability benefits and supports they're entitled to. If it's useful, you can ask your own questions anytime: askantonio.ca\n\n— Antonio",
  };
}

type Body = {
  threadId?: string;
  ownerEmail?: string;
  sharedEmails?: string[];
  pdfBase64?: string;
  filename?: string;
};

export async function POST(req: Request) {
  if (!process.env.RESEND_API_KEY) {
    return Response.json({ error: "Email is not configured" }, { status: 500 });
  }

  const body = (await req.json()) as Body;
  const { threadId, pdfBase64, filename } = body;
  if (!pdfBase64 || !filename || !threadId) {
    return Response.json({ error: "Missing conversation data" }, { status: 400 });
  }

  const clean = (e?: string) => (e ?? "").trim().toLowerCase();
  const owner = clean(body.ownerEmail);
  const ownerValid = EMAIL_RE.test(owner);

  // Dedupe shared against each other and the owner; keep only valid; respect cap.
  const seen = new Set<string>(ownerValid ? [owner] : []);
  const shared: string[] = [];
  for (const raw of body.sharedEmails ?? []) {
    const e = clean(raw);
    if (!EMAIL_RE.test(e) || seen.has(e)) continue;
    if ((ownerValid ? 1 : 0) + shared.length >= MAX_RECIPIENTS) break;
    seen.add(e);
    shared.push(e);
  }

  if (!ownerValid && shared.length === 0) {
    return Response.json({ error: "Enter at least one valid email" }, { status: 400 });
  }

  const resend = new Resend(process.env.RESEND_API_KEY);
  const attachment = { filename, content: Buffer.from(pdfBase64, "base64") };

  const send = async (to: string, kind: Kind) => {
    const note = coverNote(kind);
    const { error } = await resend.emails.send({
      from: FROM,
      to,
      subject: note.subject,
      html: note.html,
      text: note.text,
      attachments: [attachment],
    });
    if (error) throw new Error(error.message);
  };

  const jobs: Promise<void>[] = [];
  if (ownerValid) jobs.push(send(owner, "owner"));
  for (const e of shared) jobs.push(send(e, "shared"));

  const results = await Promise.allSettled(jobs);
  const sent = results.filter((r) => r.status === "fulfilled").length;
  const failed = results.length - sent;
  if (failed > 0) {
    console.error("email send: some recipients failed", results.filter((r) => r.status === "rejected"));
  }

  if (sent > 0) await logEmailShare(threadId, sent);

  if (sent === 0) {
    return Response.json({ error: "Couldn't send — please try again" }, { status: 502 });
  }
  return Response.json({ sent, failed });
}
