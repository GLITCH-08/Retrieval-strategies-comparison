import json
from pathlib import Path

from app.services.chunking_service import Document, FixedWindowChunker, TextChunk


DATASET_PATH = Path(__file__).resolve().parents[1] / "data" / "technical_corpus.json"


class IngestionService:
    def __init__(self, chunker: FixedWindowChunker | None = None) -> None:
        self.chunker = chunker or FixedWindowChunker()

    def load_documents(self, dataset_path: Path = DATASET_PATH) -> list[Document]:
        payload = json.loads(dataset_path.read_text(encoding="utf-8"))
        return [
            Document(source=item["source"], topic=item["topic"], text=item["text"])
            for item in payload["documents"]
        ]

    def load_and_chunk(self) -> tuple[list[Document], list[TextChunk]]:
        documents = self.load_documents()
        return documents, self.chunker.chunk_documents(documents)

