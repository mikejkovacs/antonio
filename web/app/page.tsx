import Chat from "@/components/Chat";

// Gated by middleware (matcher includes "/"). If we render, the session is valid.
export default function Page() {
  return <Chat />;
}
