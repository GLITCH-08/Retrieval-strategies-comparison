"use client";

import { useState } from "react";
import { BarChart3, Loader2 } from "lucide-react";
import { runBenchmark } from "@/lib/api";
import type { BenchmarkResponse } from "@/lib/types";
import { Button } from "@/components/ui/button";
import { Card } from "@/components/ui/card";
import { ResultCard } from "@/components/result-card";
import { formatScore } from "@/lib/utils";

export function BenchmarkRunner() {
  const [benchmark, setBenchmark] = useState<BenchmarkResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function handleRun() {
    setLoading(true);
    setError(null);
    try {
      setBenchmark(await runBenchmark());
    } catch (err) {
      setError(err instanceof Error ? err.message : "Benchmark failed");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="space-y-6">
      <Card className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
        <div>
          <h2 className="text-lg font-semibold">Retrieval Benchmark</h2>
          <p className="mt-1 text-sm text-muted">Runs curated architecture queries against both retrieval strategies.</p>
        </div>
        <Button onClick={handleRun} disabled={loading}>
          {loading ? <Loader2 className="h-4 w-4 animate-spin" /> : <BarChart3 className="h-4 w-4" />}
          Run Benchmark
        </Button>
      </Card>

      {error ? <p className="rounded-md border border-rose/30 bg-rose/10 p-3 text-sm text-rose">{error}</p> : null}

      {benchmark ? (
        <div className="space-y-5">
          {benchmark.results.map((item) => (
            <Card key={item.query}>
              <div className="mb-4">
                <h3 className="text-base font-semibold">{item.query}</h3>
                <p className="mt-2 text-sm text-slate-300">{item.expanded_query}</p>
              </div>
              <div className="mb-5 grid gap-3 sm:grid-cols-3">
                <Metric label="Raw Avg" value={formatScore(item.strategy_a_avg_similarity)} />
                <Metric label="Enhanced Avg" value={formatScore(item.strategy_b_avg_similarity)} />
                <Metric label="Topic Diversity" value={`${item.strategy_a_diversity} vs ${item.strategy_b_diversity}`} />
              </div>
              <p className="mb-5 rounded-md bg-white/[0.04] p-3 text-sm text-slate-200">{item.qualitative_comparison}</p>
              <div className="grid gap-4 lg:grid-cols-2">
                <div className="space-y-3">
                  <h4 className="text-sm font-semibold text-muted">Strategy A Results</h4>
                  {item.strategy_a_results.map((result) => <ResultCard key={`a-${item.query}-${result.chunk_id}`} result={result} />)}
                </div>
                <div className="space-y-3">
                  <h4 className="text-sm font-semibold text-muted">Strategy B Results</h4>
                  {item.strategy_b_results.map((result) => <ResultCard key={`b-${item.query}-${result.chunk_id}`} result={result} />)}
                </div>
              </div>
            </Card>
          ))}
        </div>
      ) : null}
    </div>
  );
}

function Metric({ label, value }: { label: string; value: string }) {
  return (
    <div className="rounded-lg border border-border bg-white/[0.04] p-4">
      <p className="text-xs uppercase tracking-[0.18em] text-muted">{label}</p>
      <p className="mt-2 text-xl font-semibold">{value}</p>
    </div>
  );
}

