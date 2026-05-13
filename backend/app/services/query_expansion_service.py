from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ExpansionRule:
    triggers: tuple[str, ...]
    enrichments: tuple[str, ...]


class MockGenerativeModel:
    """Deterministic Vertex-like query rewriter for assessment-safe local use."""

    RULES: tuple[ExpansionRule, ...] = (
        ExpansionRule(("peak", "load", "traffic", "spike", "concurrency"), ("traffic spikes", "high concurrency", "load balancing", "horizontal scaling", "autoscaling")),
        ExpansionRule(("cache", "latency", "fast", "performance"), ("cache hit ratio", "low latency", "edge caching", "in-memory caching", "response time")),
        ExpansionRule(("microservice", "service", "api"), ("service boundaries", "inter-service communication", "resilience", "service discovery", "distributed tracing")),
        ExpansionRule(("cloud", "infrastructure", "deploy"), ("cloud infrastructure", "regional availability", "managed compute", "container orchestration", "elastic capacity")),
        ExpansionRule(("ai", "inference", "model", "llm"), ("AI inference systems", "batching", "GPU utilization", "model serving", "throughput")),
        ExpansionRule(("distributed", "failure", "scale"), ("distributed systems", "fault tolerance", "replication", "partition tolerance", "coordination")),
    )

    def generate_content(self, prompt: str) -> str:
        query = prompt.strip()
        lowered = query.lower()
        additions: list[str] = []
        for rule in self.RULES:
            if any(trigger in lowered for trigger in rule.triggers):
                additions.extend(rule.enrichments)

        seen: set[str] = set()
        unique_additions = [term for term in additions if not (term in seen or seen.add(term))]
        if not unique_additions:
            unique_additions = ["semantic relevance", "system architecture", "operational tradeoffs"]

        enrichment = ", ".join(unique_additions[:8])
        return f"{query} In technical architecture terms, focus on {enrichment}."


class QueryExpansionService:
    def __init__(self, generative_model: MockGenerativeModel | None = None) -> None:
        self.generative_model = generative_model or MockGenerativeModel()

    def expand(self, query: str) -> str:
        return self.generative_model.generate_content(query)

