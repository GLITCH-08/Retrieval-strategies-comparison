import logging

from fastapi import APIRouter, HTTPException

from app.core.config import settings
from app.models.schemas import BenchmarkResponse, HealthResponse, IngestResponse, SearchRequest, SearchResponse
from app.services.benchmark_service import BenchmarkService
from app.services.embedding_service import MockTextEmbeddingModel
from app.services.ingestion_service import IngestionService
from app.services.retrieval_service import RetrievalService
from app.services.vector_store import ChromaVectorStore

logger = logging.getLogger(__name__)
router = APIRouter()


def get_retrieval_service() -> RetrievalService:
    return RetrievalService()


@router.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(
        status="ok",
        service="semantic-rag-api",
        embedding_model=settings.embedding_model_name,
        vector_store="chromadb",
    )


@router.post("/ingest", response_model=IngestResponse)
def ingest() -> IngestResponse:
    try:
        ingestion = IngestionService()
        documents, chunks = ingestion.load_and_chunk()
        embedding_model = MockTextEmbeddingModel()
        embeddings = embedding_model.embed([chunk.chunk_text for chunk in chunks])
        vector_store = ChromaVectorStore()
        indexed = vector_store.upsert_chunks(chunks, embeddings)
        return IngestResponse(
            documents_loaded=len(documents),
            chunks_indexed=indexed,
            collection_name=settings.chroma_collection_name,
            persist_directory=str(settings.chroma_persist_dir),
        )
    except Exception as exc:
        logger.exception("Ingestion failed")
        raise HTTPException(status_code=500, detail="Document ingestion failed") from exc


@router.post("/search/raw", response_model=SearchResponse)
def search_raw(request: SearchRequest) -> SearchResponse:
    try:
        return get_retrieval_service().search_raw(request.query, request.top_k)
    except Exception as exc:
        logger.exception("Raw search failed")
        raise HTTPException(status_code=500, detail="Raw search failed. Run /ingest first.") from exc


@router.post("/search/enhanced", response_model=SearchResponse)
def search_enhanced(request: SearchRequest) -> SearchResponse:
    try:
        return get_retrieval_service().search_enhanced(request.query, request.top_k)
    except Exception as exc:
        logger.exception("Enhanced search failed")
        raise HTTPException(status_code=500, detail="Enhanced search failed. Run /ingest first.") from exc


@router.post("/benchmark", response_model=BenchmarkResponse)
def benchmark() -> BenchmarkResponse:
    try:
        return BenchmarkService().run()
    except Exception as exc:
        logger.exception("Benchmark failed")
        raise HTTPException(status_code=500, detail="Benchmark failed. Run /ingest first.") from exc

