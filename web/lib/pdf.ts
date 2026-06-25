/**
 * Whole-thread PDF export. Generates a text-based (selectable) PDF of the
 * conversation entirely client-side — nothing leaves the device. Heavy
 * dependencies (pdfmake + the markdown→pdfmake pipeline) are dynamically
 * imported here so they only load when the user actually downloads, and stay
 * out of the main bundle.
 *
 * Branding: "Antonio" / "askantonio.ca" in the top and bottom corners of every
 * page. The answer markdown (headings, bold, lists, links, tables) is rendered
 * as real PDF text via marked → html-to-pdfmake.
 */

type Message = { role: "user" | "assistant"; content: string };

const ACCENT = "#b56548";
const FG = "#2b2820";
const MUTED = "#76705f";
const BRAND = "#98917f";

function brandColumns() {
  const corner = (text: string, alignment: "left" | "right") => ({
    text,
    alignment,
    fontSize: 8,
    color: BRAND,
  });
  return [corner("Antonio", "left"), corner("askantonio.ca", "right")];
}

async function buildPdf(
  messages: Message[],
  date: Date,
): Promise<{ doc: { download: (f: string) => void; getBase64: () => Promise<string> }; filename: string }> {
  // Dynamic imports — keep these off the initial page load.
  const [pdfMakeMod, vfsMod, markedMod, htmlMod] = await Promise.all([
    import("pdfmake/build/pdfmake"),
    import("pdfmake/build/vfs_fonts"),
    import("marked"),
    import("html-to-pdfmake"),
  ]);

  // Interop across CJS/ESM builds.
  const pdfMake = (pdfMakeMod as any).default ?? pdfMakeMod;
  const vfs = (vfsMod as any).default ?? vfsMod;
  const marked = (markedMod as any).marked ?? (markedMod as any).default;
  const htmlToPdfmake = (htmlMod as any).default ?? htmlMod;
  pdfMake.addVirtualFileSystem(vfs);

  const dateLong = date.toLocaleDateString("en-CA", {
    year: "numeric",
    month: "long",
    day: "numeric",
  });

  const content: any[] = [
    {
      text: `Conversation with Antonio · ${dateLong}`,
      bold: true,
      fontSize: 13,
      color: FG,
      margin: [0, 0, 0, 14],
    },
  ];

  for (const m of messages) {
    if (!m.content || !m.content.trim()) continue;
    if (m.role === "user") {
      content.push({ text: "You", bold: true, fontSize: 9, color: MUTED, margin: [0, 8, 0, 2] });
      content.push({ text: m.content, fontSize: 10.5, color: FG, margin: [0, 0, 0, 4] });
    } else {
      content.push({ text: "Antonio", bold: true, fontSize: 9, color: ACCENT, margin: [0, 8, 0, 2] });
      const html = marked.parse(m.content, { async: false }) as string;
      const converted = htmlToPdfmake(html, {
        window,
        defaultStyles: {
          a: { color: ACCENT, decoration: "underline" },
          h1: { fontSize: 13, bold: true, margin: [0, 6, 0, 4] },
          h2: { fontSize: 12, bold: true, margin: [0, 6, 0, 3] },
          h3: { fontSize: 11, bold: true, margin: [0, 5, 0, 3] },
          p: { margin: [0, 0, 0, 6] },
          li: { margin: [0, 0, 0, 2] },
        },
      });
      content.push({
        stack: Array.isArray(converted) ? converted : [converted],
        margin: [0, 0, 0, 6],
      });
    }
  }

  const docDefinition = {
    pageSize: "LETTER",
    pageMargins: [48, 56, 48, 56] as [number, number, number, number],
    header: () => ({ margin: [48, 22, 48, 0] as [number, number, number, number], columns: brandColumns() }),
    footer: () => ({ margin: [48, 0, 48, 22] as [number, number, number, number], columns: brandColumns() }),
    content,
    defaultStyle: { fontSize: 10.5, lineHeight: 1.25, color: FG },
  };

  // en-CA short date is YYYY-MM-DD, e.g. Antonio-conversation-2026-06-25.pdf
  const filename = `Antonio-conversation-${date.toLocaleDateString("en-CA")}.pdf`;
  return { doc: pdfMake.createPdf(docDefinition), filename };
}

/** Trigger a browser download of the whole-conversation PDF. */
export async function downloadConversationPdf(
  messages: Message[],
  date: Date,
): Promise<void> {
  const { doc, filename } = await buildPdf(messages, date);
  doc.download(filename);
}

/** Produce the same PDF as base64 — used to email it as an attachment. */
export async function getConversationPdfBase64(
  messages: Message[],
  date: Date,
): Promise<{ base64: string; filename: string }> {
  const { doc, filename } = await buildPdf(messages, date);
  // pdfmake 0.3: getBase64() returns a Promise (the 0.2 callback form is gone).
  const base64 = await doc.getBase64();
  return { base64, filename };
}
