import { Database } from "lucide-react";
import type { SearchResult } from "@/lib/types";
import { formatScore } from "@/lib/utils";

export function ResultCard({ result }: { result: SearchResult }) {
  return (
    <article className="rounded-lg border border-border bg-white/[0.04] p-4">
      <div className="mb-3 flex items-start justify-between gap-3">
        <div className="flex items-center gap-2 text-sm font-medium text-white">
          <Database className="h-4 w-4 text-accent" />
          {result.topic.replaceAll("_", " ")}
        </div>
        <span className="rounded-md bg-accent/15 px-2 py-1 text-xs font-semibold text-accent">
          {formatScore(result.similarity_score)}
        </span>
      </div>
      <p className="text-sm leading-6 text-slate-300">{result.chunk_text}</p>
      <p className="mt-3 text-xs text-muted">{result.source} - {result.chunk_id}</p>
    </article>
  );
}

