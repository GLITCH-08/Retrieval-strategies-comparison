from app.services.embedding_service import DeterministicHashEmbeddingModel
from app.services.vector_store import ChromaVectorStore


def test_vector_store_returns_ranked_results(indexed_store: ChromaVectorStore) -> None:
    model = DeterministicHashEmbeddingModel()
    query_embedding = model.embed(["traffic spike load balancing"])[0]

    results = indexed_store.similarity_search(query_embedding, top_k=3)

    assert len(results) == 3
    assert all(0 <= result.similarity_score <= 1 for result in results)
    assert any(result.topic == "load_balancing" for result in results)

