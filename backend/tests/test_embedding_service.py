from app.services.embedding_service import DeterministicHashEmbeddingModel


def test_hash_embedding_is_deterministic_and_normalized() -> None:
    model = DeterministicHashEmbeddingModel(dimensions=32)
    first = model.embed(["load balancing traffic"])[0]
    second = model.embed(["load balancing traffic"])[0]

    assert first == second
    assert len(first) == 32
    assert abs(sum(value * value for value in first) - 1.0) < 0.0001

