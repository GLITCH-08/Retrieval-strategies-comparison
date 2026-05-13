from collections.abc import Iterator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services.embedding_service import DeterministicHashEmbeddingModel
from app.services.ingestion_service import IngestionService
from app.services.vector_store import ChromaVectorStore


@pytest.fixture
def client() -> TestClient:
    return TestClient(app)


@pytest.fixture
def test_vector_store(tmp_path: Path) -> Iterator[ChromaVectorStore]:
    yield ChromaVectorStore(persist_dir=tmp_path / "chroma", collection_name="test_chunks")


@pytest.fixture
def indexed_store(test_vector_store: ChromaVectorStore) -> ChromaVectorStore:
    _, chunks = IngestionService().load_and_chunk()
    model = DeterministicHashEmbeddingModel()
    embeddings = model.embed([chunk.chunk_text for chunk in chunks])
    test_vector_store.upsert_chunks(chunks, embeddings)
    return test_vector_store

