from __future__ import annotations

import hashlib
import logging
from abc import ABC, abstractmethod

import numpy as np

from app.core.config import settings

logger = logging.getLogger(__name__)


class TextEmbeddingModel(ABC):
    @abstractmethod
    def embed(self, texts: list[str]) -> list[list[float]]:
        """Return one normalized embedding per text."""


class MockTextEmbeddingModel(TextEmbeddingModel):
    """Vertex-like local embedding adapter backed by Sentence Transformers."""

    def __init__(self, model_name: str = settings.embedding_model_name) -> None:
        self.model_name = model_name
        self._model = None

    @property
    def model(self):
        if self._model is None:
            from sentence_transformers import SentenceTransformer

            logger.info("Loading embedding model %s", self.model_name)
            self._model = SentenceTransformer(self.model_name)
        return self._model

    def embed(self, texts: list[str]) -> list[list[float]]:
        vectors = self.model.encode(texts, normalize_embeddings=True)
        return vectors.astype(float).tolist()


class DeterministicHashEmbeddingModel(TextEmbeddingModel):
    """Small deterministic embedding model for unit tests and offline smoke checks."""

    def __init__(self, dimensions: int = 384) -> None:
        self.dimensions = dimensions

    def embed(self, texts: list[str]) -> list[list[float]]:
        return [self._embed_one(text) for text in texts]

    def _embed_one(self, text: str) -> list[float]:
        vector = np.zeros(self.dimensions, dtype=np.float32)
        for token in text.lower().split():
            digest = hashlib.sha256(token.encode("utf-8")).digest()
            index = int.from_bytes(digest[:4], "big") % self.dimensions
            vector[index] += 1.0
        norm = np.linalg.norm(vector)
        if norm == 0:
            return vector.tolist()
        return (vector / norm).astype(float).tolist()

