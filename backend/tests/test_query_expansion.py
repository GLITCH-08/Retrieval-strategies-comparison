from app.services.query_expansion_service import QueryExpansionService


def test_query_expansion_adds_relevant_terms() -> None:
    expanded = QueryExpansionService().expand("How does the system handle peak load?")

    assert "peak load" in expanded
    assert "traffic spikes" in expanded
    assert "load balancing" in expanded
    assert "horizontal scaling" in expanded

