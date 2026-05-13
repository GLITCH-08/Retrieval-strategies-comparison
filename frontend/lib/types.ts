export type SearchResult = {
  chunk_id: string;
  source: string;
  topic: string;
  chunk_text: string;
  similarity_score: number;
};

export type SearchResponse = {
  strategy: string;
  original_query: string;
  expanded_query?: string | null;
  top_k: number;
  results: SearchResult[];
};

export type IngestResponse = {
  documents_loaded: number;
  chunks_indexed: number;
  collection_name: string;
  persist_directory: string;
};

export type BenchmarkQueryResult = {
  query: string;
  expanded_query: string;
  strategy_a_results: SearchResult[];
  strategy_b_results: SearchResult[];
  strategy_a_avg_similarity: number;
  strategy_b_avg_similarity: number;
  strategy_a_diversity: number;
  strategy_b_diversity: number;
  qualitative_comparison: string;
};

export type BenchmarkResponse = {
  queries_run: number;
  json_output_path: string;
  markdown_output_path: string;
  results: BenchmarkQueryResult[];
};
