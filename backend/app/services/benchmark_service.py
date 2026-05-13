from __future__ import annotations

import json
from pathlib import Path

from app.models.schemas import BenchmarkQueryResult, BenchmarkResponse, SearchResult
from app.services.retrieval_service import RetrievalService


BENCHMARK_QUERIES = [
    "How does the system handle peak load during sudden traffic spikes?",
    "What design choices reduce latency for repeated user requests?",
    "How should cloud microservices stay reliable when dependencies fail?",
]


class BenchmarkService:
    def __init__(
        self,
        retrieval_service: RetrievalService | None = None,
        output_dir: Path | None = None,
    ) -> None:
        self.retrieval_service = retrieval_service or RetrievalService()
        self.output_dir = output_dir or Path(__file__).resolve().parents[1] / "benchmark"
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def run(self, top_k: int = 5) -> BenchmarkResponse:
        results: list[BenchmarkQueryResult] = []
        for query in BENCHMARK_QUERIES:
            raw = self.retrieval_service.search_raw(query, top_k)
            enhanced = self.retrieval_service.search_enhanced(query, top_k)
            results.append(
                BenchmarkQueryResult(
                    query=query,
                    expanded_query=enhanced.expanded_query or query,
                    strategy_a_results=raw.results,
                    strategy_b_results=enhanced.results,
                    strategy_a_avg_similarity=self._avg_similarity(raw.results),
                    strategy_b_avg_similarity=self._avg_similarity(enhanced.results),
                    strategy_a_diversity=self._topic_diversity(raw.results),
                    strategy_b_diversity=self._topic_diversity(enhanced.results),
                    qualitative_comparison=self._compare(raw.results, enhanced.results),
                )
            )

        json_path = self.output_dir / "benchmark_results.json"
        markdown_path = self.output_dir / "retrieval_benchmark.md"
        response = BenchmarkResponse(
            queries_run=len(results),
            json_output_path=str(json_path),
            markdown_output_path=str(markdown_path),
            results=results,
        )
        json_path.write_text(response.model_dump_json(indent=2), encoding="utf-8")
        markdown_path.write_text(self._to_markdown(results), encoding="utf-8")
        return response

    def _avg_similarity(self, results: list[SearchResult]) -> float:
        if not results:
            return 0.0
        return round(sum(item.similarity_score for item in results) / len(results), 4)

    def _topic_diversity(self, results: list[SearchResult]) -> int:
        return len({item.topic for item in results})

    def _compare(self, raw: list[SearchResult], enhanced: list[SearchResult]) -> str:
        raw_avg = self._avg_similarity(raw)
        enhanced_avg = self._avg_similarity(enhanced)
        raw_topics = self._topic_diversity(raw)
        enhanced_topics = self._topic_diversity(enhanced)
        if enhanced_avg >= raw_avg and enhanced_topics >= raw_topics:
            return "Enhanced retrieval improved or preserved semantic confidence while broadening topical coverage."
        if enhanced_avg >= raw_avg:
            return "Enhanced retrieval improved semantic confidence but narrowed topical coverage."
        if enhanced_topics > raw_topics:
            return "Enhanced retrieval traded some score confidence for broader architectural coverage."
        return "Raw retrieval remained more precise for this query; expansion may be unnecessary."

    def _to_markdown(self, results: list[BenchmarkQueryResult]) -> str:
        lines = [
            "# Retrieval Benchmark",
            "",
            "| Query | Expanded Query | Strategy A Avg | Strategy B Avg | A Diversity | B Diversity | Notes |",
            "|---|---|---:|---:|---:|---:|---|",
        ]
        for item in results:
            lines.append(
                f"| {item.query} | {item.expanded_query} | {item.strategy_a_avg_similarity:.4f} | "
                f"{item.strategy_b_avg_similarity:.4f} | {item.strategy_a_diversity} | "
                f"{item.strategy_b_diversity} | {item.qualitative_comparison} |"
            )
        lines.extend(["", "## Retrieved Chunks", ""])
        for item in results:
            lines.append(f"### {item.query}")
            lines.append("")
            lines.append("**Strategy A**")
            for result in item.strategy_a_results:
                lines.append(f"- `{result.topic}` score={result.similarity_score:.4f}: {result.chunk_text}")
            lines.append("")
            lines.append("**Strategy B**")
            for result in item.strategy_b_results:
                lines.append(f"- `{result.topic}` score={result.similarity_score:.4f}: {result.chunk_text}")
            lines.append("")
        return "\n".join(lines)

