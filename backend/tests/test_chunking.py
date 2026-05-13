from app.services.ingestion_service import IngestionService


def test_chunking_preserves_metadata() -> None:
    documents, chunks = IngestionService().load_and_chunk()

    assert len(documents) >= 5
    assert chunks
    assert all(chunk.chunk_id for chunk in chunks)
    assert all(chunk.source for chunk in chunks)
    assert all(chunk.topic for chunk in chunks)
    assert all(chunk.chunk_text for chunk in chunks)

