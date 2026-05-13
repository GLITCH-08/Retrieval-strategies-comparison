from dataclasses import dataclass


@dataclass(frozen=True)
class Document:
    source: str
    topic: str
    text: str


@dataclass(frozen=True)
class TextChunk:
    chunk_id: str
    source: str
    topic: str
    chunk_text: str


class FixedWindowChunker:
    def __init__(self, chunk_size: int = 420, overlap: int = 80) -> None:
        if overlap >= chunk_size:
            raise ValueError("overlap must be smaller than chunk_size")
        self.chunk_size = chunk_size
        self.overlap = overlap

    def chunk_documents(self, documents: list[Document]) -> list[TextChunk]:
        chunks: list[TextChunk] = []
        for document_index, document in enumerate(documents):
            normalized = " ".join(document.text.split())
            start = 0
            chunk_number = 0
            while start < len(normalized):
                end = min(start + self.chunk_size, len(normalized))
                chunk_text = normalized[start:end].strip()
                if chunk_text:
                    chunks.append(
                        TextChunk(
                            chunk_id=f"{document.topic}-{document_index}-{chunk_number}",
                            source=document.source,
                            topic=document.topic,
                            chunk_text=chunk_text,
                        )
                    )
                if end == len(normalized):
                    break
                start = end - self.overlap
                chunk_number += 1
        return chunks

