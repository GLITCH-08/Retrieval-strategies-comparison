from __future__ import annotations

import logging
from pathlib import Path
from typing import Any

from app.core.config import settings
from app.models.schemas import SearchResult
from app.services.chunking_service import TextChunk

logger = logging.getLogger(__name__)


class ChromaVectorStore:
    def __init__(
        self,
        persist_dir: Path = settings.chroma_persist_dir,
        collection_name: str = settings.chroma_collection_name,
    ) -> None:
        import chromadb

        self.persist_dir = Path(persist_dir)
        self.collection_name = collection_name
        self.persist_dir.mkdir(parents=True, exist_ok=True)
        self.client = chromadb.PersistentClient(path=str(self.persist_dir))
        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"},
        )

    def upsert_chunks(self, chunks: list[TextChunk], embeddings: list[list[float]]) -> int:
        if len(chunks) != len(embeddings):
            raise ValueError("chunks and embeddings must have the same length")
        self.collection.upsert(
            ids=[chunk.chunk_id for chunk in chunks],
            embeddings=embeddings,
            documents=[chunk.chunk_text for chunk in chunks],
            metadatas=[
                {
                    "chunk_id": chunk.chunk_id,
                    "source": chunk.source,
                    "topic": chunk.topic,
                    "chunk_text": chunk.chunk_text,
                }
                for chunk in chunks
            ],
        )
        logger.info("Upserted %s chunks into %s", len(chunks), self.collection_name)
        return len(chunks)

    def similarity_search(self, query_embedding: list[float], top_k: int) -> list[SearchResult]:
        response = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
            include=["documents", "metadatas", "distances"],
        )
        return self._to_results(response)

    def count(self) -> int:
        return int(self.collection.count())

    def _to_results(self, response: dict[str, Any]) -> list[SearchResult]:
        metadatas = response.get("metadatas", [[]])[0]
        distances = response.get("distances", [[]])[0]
        results: list[SearchResult] = []
        for metadata, distance in zip(metadatas, distances):
            similarity = max(0.0, min(1.0, 1.0 - float(distance)))
            results.append(
                SearchResult(
                    chunk_id=str(metadata["chunk_id"]),
                    source=str(metadata["source"]),
                    topic=str(metadata["topic"]),
                    chunk_text=str(metadata["chunk_text"]),
                    similarity_score=round(similarity, 4),
                )
            )
        return results

