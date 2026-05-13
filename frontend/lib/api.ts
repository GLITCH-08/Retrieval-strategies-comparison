import type { BenchmarkResponse, IngestResponse, SearchResponse } from "@/lib/types";

const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    ...init,
    headers: {
      "Content-Type": "application/json",
      ...(init?.headers ?? {}),
    },
  });

  if (!response.ok) {
    const message = await response.text();
    throw new Error(message || `Request failed with ${response.status}`);
  }

  return response.json() as Promise<T>;
}

export async function ingest() {
  return request<IngestResponse>("/ingest", { method: "POST" });
}

export async function searchRaw(query: string, topK: number) {
  return request<SearchResponse>("/search/raw", {
    method: "POST",
    body: JSON.stringify({ query, top_k: topK }),
  });
}

export async function searchEnhanced(query: string, topK: number) {
  return request<SearchResponse>("/search/enhanced", {
    method: "POST",
    body: JSON.stringify({ query, top_k: topK }),
  });
}

export async function runBenchmark() {
  return request<BenchmarkResponse>("/benchmark", { method: "POST" });
}
