from app.models.schemas import SearchResponse
from app.services.embedding_service import MockTextEmbeddingModel, TextEmbeddingModel
from app.services.query_expansion_service import QueryExpansionService
from app.services.vector_store import ChromaVectorStore


class RetrievalService:
    def __init__(
        self,
        embedding_model: TextEmbeddingModel | None = None,
        vector_store: ChromaVectorStore | None = None,
        query_expander: QueryExpansionService | None = None,
    ) -> None:
        self.embedding_model = embedding_model or MockTextEmbeddingModel()
        self.vector_store = vector_store or ChromaVectorStore()
        self.query_expander = query_expander or QueryExpansionService()

    def search_raw(self, query: str, top_k: int) -> SearchResponse:
        query_embedding = self.embedding_model.embed([query])[0]
        results = self.vector_store.similarity_search(query_embedding, top_k)
        return SearchResponse(strategy="raw_vector_search", original_query=query, top_k=top_k, results=results)

    def search_enhanced(self, query: str, top_k: int) -> SearchResponse:
        expanded_query = self.query_expander.expand(query)
        query_embedding = self.embedding_model.embed([expanded_query])[0]
        results = self.vector_store.similarity_search(query_embedding, top_k)
        return SearchResponse(
            strategy="ai_enhanced_query_expansion",
            original_query=query,
            expanded_query=expanded_query,
            top_k=top_k,
            results=results,
        )

