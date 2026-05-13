# Retrieval Benchmark Summary

The canonical generated benchmark report lives at `backend/app/benchmark/retrieval_benchmark.md`.

This top-level file is included for assessment reviewers who expect documentation at the repository root. It summarizes the same benchmark intent: compare raw vector search against AI-enhanced query expansion using technical architecture questions.

| Query Theme | Strategy A | Strategy B | Expected Outcome |
|---|---|---|---|
| Peak load and traffic spikes | Finds load balancing and scalability chunks. | Adds high concurrency, autoscaling, and load balancing terms. | Higher confidence on peak-load infrastructure chunks. |
| Caching and latency | Finds caching and inference latency chunks. | Adds cache hit ratio, edge caching, and response time terms. | Stronger match to the caching document. |
| Microservice dependency failure | Finds microservices and cloud infrastructure chunks. | Adds resilience, service discovery, tracing, and cloud infrastructure terms. | Broader retrieval with observability context. |

Run this command to regenerate full JSON and Markdown outputs:

```bash
cd backend
python -m app.benchmark.benchmark
```

