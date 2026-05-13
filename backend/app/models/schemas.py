from pydantic import BaseModel, Field


class SearchRequest(BaseModel):
    query: str = Field(..., min_length=3, max_length=500)
    top_k: int = Field(default=5, ge=1, le=10)


class ChunkMetadata(BaseModel):
    chunk_id: str
    source: str
    topic: str
    chunk_text: str


class SearchResult(BaseModel):
    chunk_id: str
    source: str
    topic: str
    chunk_text: str
    similarity_score: float = Field(..., ge=0, le=1)


class SearchResponse(BaseModel):
    strategy: str
    original_query: str
    expanded_query: str | None = None
    top_k: int
    results: list[SearchResult]


class IngestResponse(BaseModel):
    documents_loaded: int
    chunks_indexed: int
    collection_name: str
    persist_directory: str


class HealthResponse(BaseModel):
    status: str
    service: str
    embedding_model: str
    vector_store: str


class BenchmarkQueryResult(BaseModel):
    query: str
    expanded_query: str
    strategy_a_results: list[SearchResult]
    strategy_b_results: list[SearchResult]
    strategy_a_avg_similarity: float
    strategy_b_avg_similarity: float
    strategy_a_diversity: int
    strategy_b_diversity: int
    qualitative_comparison: str


class BenchmarkResponse(BaseModel):
    queries_run: int
    json_output_path: str
    markdown_output_path: str
    results: list[BenchmarkQueryResult]

