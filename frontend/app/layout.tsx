import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Semantic RAG Vector Search",
  description: "Benchmark raw vector search against AI-enhanced query expansion.",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en" className="dark">
      <body>{children}</body>
    </html>
  );
}

