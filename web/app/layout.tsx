import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Antonio",
  description: "A calm, knowledgeable guide to Ontario disability supports.",
};

export default function RootLayout({
  children,
}: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
