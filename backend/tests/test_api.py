from fastapi.testclient import TestClient

from app.api import routes
from app.services.benchmark_service import BenchmarkService
from app.services.embedding_service import DeterministicHashEmbeddingModel
from app.services.ingestion_service import IngestionService
from app.services.retrieval_service import RetrievalService
from app.services.vector_store import ChromaVectorStore


def test_health(client: TestClient) -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_ingest_endpoint(monkeypatch, tmp_path, client: TestClient) -> None:
    class TestStore(ChromaVectorStore):
        def __init__(self) -> None:
            super().__init__(persist_dir=tmp_path / "api_ingest_chroma", collection_name="api_ingest")

    monkeypatch.setattr(routes, "MockTextEmbeddingModel", DeterministicHashEmbeddingModel)
    monkeypatch.setattr(routes, "ChromaVectorStore", TestStore)

    response = client.post("/ingest")

    assert response.status_code == 200
    payload = response.json()
    assert payload["documents_loaded"] >= 5
    assert payload["chunks_indexed"] >= 5


def test_search_endpoints(monkeypatch, tmp_path, client: TestClient) -> None:
    store = ChromaVectorStore(persist_dir=tmp_path / "api_search_chroma", collection_name="api_search")
    _, chunks = IngestionService().load_and_chunk()
    model = DeterministicHashEmbeddingModel()
    store.upsert_chunks(chunks, model.embed([chunk.chunk_text for chunk in chunks]))
    service = RetrievalService(embedding_model=model, vector_store=store)
    monkeypatch.setattr(routes, "get_retrieval_service", lambda: service)

    raw = client.post("/search/raw", json={"query": "traffic spike load balancing", "top_k": 3})
    enhanced = client.post("/search/enhanced", json={"query": "traffic spike load balancing", "top_k": 3})

    assert raw.status_code == 200
    assert enhanced.status_code == 200
    assert len(raw.json()["results"]) == 3
    assert enhanced.json()["expanded_query"]


def test_benchmark_endpoint(monkeypatch, tmp_path, client: TestClient) -> None:
    store = ChromaVectorStore(persist_dir=tmp_path / "api_benchmark_chroma", collection_name="api_benchmark")
    _, chunks = IngestionService().load_and_chunk()
    model = DeterministicHashEmbeddingModel()
    store.upsert_chunks(chunks, model.embed([chunk.chunk_text for chunk in chunks]))
    service = RetrievalService(embedding_model=model, vector_store=store)
    monkeypatch.setattr(routes, "BenchmarkService", lambda: BenchmarkService(service, output_dir=tmp_path))

    response = client.post("/benchmark")

    assert response.status_code == 200
    assert response.json()["queries_run"] == 3


def test_search_validation(client: TestClient) -> None:
    response = client.post("/search/raw", json={"query": "x", "top_k": 5})

    assert response.status_code == 422
