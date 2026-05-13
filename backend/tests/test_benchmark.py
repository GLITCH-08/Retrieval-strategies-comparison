from pathlib import Path

from app.services.benchmark_service import BenchmarkService
from app.services.embedding_service import DeterministicHashEmbeddingModel
from app.services.ingestion_service import IngestionService
from app.services.retrieval_service import RetrievalService
from app.services.vector_store import ChromaVectorStore


def test_benchmark_writes_json_and_markdown(tmp_path: Path) -> None:
    store = ChromaVectorStore(persist_dir=tmp_path / "chroma", collection_name="benchmark_test")
    _, chunks = IngestionService().load_and_chunk()
    model = DeterministicHashEmbeddingModel()
    store.upsert_chunks(chunks, model.embed([chunk.chunk_text for chunk in chunks]))
    service = RetrievalService(embedding_model=model, vector_store=store)

    response = BenchmarkService(retrieval_service=service, output_dir=tmp_path).run(top_k=2)

    assert response.queries_run == 3
    assert Path(response.json_output_path).exists()
    assert Path(response.markdown_output_path).exists()
    assert "Retrieval Benchmark" in Path(response.markdown_output_path).read_text(encoding="utf-8")

