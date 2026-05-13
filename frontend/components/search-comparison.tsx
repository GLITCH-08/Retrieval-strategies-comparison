"use client";

import { useState } from "react";
import { Loader2, Play, Sparkles } from "lucide-react";
import { ingest, searchEnhanced, searchRaw } from "@/lib/api";
import type { SearchResponse } from "@/lib/types";
import { Button } from "@/components/ui/button";
import { Card } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Textarea } from "@/components/ui/textarea";
import { ResultCard } from "@/components/result-card";

export function SearchComparison() {
  const [query, setQuery] = useState("How does the system handle peak load during traffic spikes?");
  const [topK, setTopK] = useState(5);
  const [raw, setRaw] = useState<SearchResponse | null>(null);
  const [enhanced, setEnhanced] = useState<SearchResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [ingesting, setIngesting] = useState(false);
  const [ingestMessage, setIngestMessage] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);

  async function runIngest() {
    setIngesting(true);
    setError(null);
    try {
      const response = await ingest();
      setIngestMessage(`Indexed ${response.chunks_indexed} chunks from ${response.documents_loaded} documents.`);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Ingestion failed");
    } finally {
      setIngesting(false);
    }
  }

  async function runSearch() {
    setLoading(true);
    setError(null);
    try {
      const [rawResponse, enhancedResponse] = await Promise.all([searchRaw(query, topK), searchEnhanced(query, topK)]);
      setRaw(rawResponse);
      setEnhanced(enhancedResponse);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Search failed");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="space-y-6">
      <Card>
        <div className="mb-4 flex flex-wrap items-center justify-between gap-3">
          <p className="text-sm text-muted">{ingestMessage ?? "Ingest the sample corpus once before first search."}</p>
          <Button onClick={runIngest} disabled={ingesting} className="border border-border bg-white/10 text-white hover:bg-white/15">
            {ingesting ? <Loader2 className="h-4 w-4 animate-spin" /> : <Sparkles className="h-4 w-4" />}
            Ingest Corpus
          </Button>
        </div>
        <div className="grid gap-4 lg:grid-cols-[1fr_120px_auto]">
          <Textarea value={query} onChange={(event) => setQuery(event.target.value)} aria-label="Search query" />
          <Input type="number" min={1} max={10} value={topK} onChange={(event) => setTopK(Number(event.target.value))} aria-label="Top K" />
          <Button onClick={runSearch} disabled={loading || query.length < 3} className="h-full min-h-11">
            {loading ? <Loader2 className="h-4 w-4 animate-spin" /> : <Play className="h-4 w-4" />}
            Compare
          </Button>
        </div>
        {error ? <p className="mt-4 rounded-md border border-rose/30 bg-rose/10 p-3 text-sm text-rose">{error}</p> : null}
      </Card>

      {enhanced?.expanded_query ? (
        <Card className="border-accent/30">
          <div className="mb-2 flex items-center gap-2 text-sm font-semibold text-accent">
            <Sparkles className="h-4 w-4" />
            Expanded Query
          </div>
          <p className="text-sm leading-6 text-slate-200">{enhanced.expanded_query}</p>
        </Card>
      ) : null}

      <div className="grid gap-5 lg:grid-cols-2">
        <ResultColumn title="Strategy A: Raw Vector Search" response={raw} />
        <ResultColumn title="Strategy B: AI-Enhanced Expansion" response={enhanced} />
      </div>
    </div>
  );
}

function ResultColumn({ title, response }: { title: string; response: SearchResponse | null }) {
  return (
    <Card className="min-h-[420px]">
      <h2 className="mb-4 text-lg font-semibold">{title}</h2>
      {response ? (
        <div className="space-y-3">
          {response.results.map((result) => <ResultCard key={`${title}-${result.chunk_id}`} result={result} />)}
        </div>
      ) : (
        <div className="flex h-72 items-center justify-center rounded-lg border border-dashed border-border text-sm text-muted">
          Run a comparison to inspect retrieved chunks.
        </div>
      )}
    </Card>
  );
}
