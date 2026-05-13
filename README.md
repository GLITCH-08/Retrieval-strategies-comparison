# Semantic RAG + Vector Search Assessment

Production-style full-stack project for benchmarking two retrieval strategies:

- **Strategy A:** raw semantic vector search using the user query directly.
- **Strategy B:** deterministic AI-style query expansion before embedding and retrieval.

The backend uses FastAPI, ChromaDB, Pydantic, pytest, and `sentence-transformers/all-MiniLM-L6-v2`. The frontend is a Next.js 15 + TypeScript app with TailwindCSS and shadcn-inspired UI primitives.

## Architecture

```mermaid
flowchart LR
  User["User Query"] --> API["FastAPI API"]
  API --> Raw["Strategy A: Raw Query"]
  API --> Expand["Strategy B: Query Expansion"]
  Expand --> Embed["MockTextEmbeddingModel"]
  Raw --> Embed
  Dataset["Local Technical Corpus"] --> Chunk["Fixed Window Chunker"]
  Chunk --> EmbedDocs["Document Embeddings"]
  EmbedDocs --> Chroma["Persistent ChromaDB Collection"]
  Embed --> Chroma
  Chroma --> Results["Ranked Chunks + Scores"]
  Results --> UI["Next.js Comparison UI"]
  Results --> Bench["JSON + Markdown Benchmark"]
```

## Repository Layout

```text
backend/
  app/
    api/              FastAPI routes
    benchmark/        CLI entrypoint and generated reports
    core/             settings and logging
    data/             local technical corpus
    models/           Pydantic schemas
    services/         ingestion, chunking, embeddings, retrieval, Chroma, benchmark
  tests/              pytest suite
frontend/
  app/                Next.js App Router pages
  components/         UI and retrieval visualization components
  lib/                typed API client and helpers
```

## Quick Start

Backend:

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Ingest the corpus:

```bash
curl -X POST http://localhost:8000/ingest
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:3000`.

On Windows, you can also launch the local demo with:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\start-backend.ps1
powershell -ExecutionPolicy Bypass -File .\scripts\start-frontend.ps1
```

## API Usage

```bash
curl http://localhost:8000/health
```

```bash
curl -X POST http://localhost:8000/search/raw \
  -H "Content-Type: application/json" \
  -d "{\"query\":\"How does the system handle peak load?\",\"top_k\":5}"
```

```bash
curl -X POST http://localhost:8000/search/enhanced \
  -H "Content-Type: application/json" \
  -d "{\"query\":\"How does the system handle peak load?\",\"top_k\":5}"
```

```bash
curl -X POST http://localhost:8000/benchmark
```

Benchmark outputs are written to:

- `backend/app/benchmark/benchmark_results.json`
- `backend/app/benchmark/retrieval_benchmark.md`

## Design Decisions

- **ChromaDB:** used for persistent local vector search with a straightforward path to hosted vector infrastructure.
- **Cosine similarity:** chosen because sentence-transformer embeddings are normalized semantic vectors. Cosine compares direction rather than magnitude, making it better suited to semantic closeness than Euclidean distance for this use case.
- **Vertex-like abstraction:** `MockTextEmbeddingModel` and `MockGenerativeModel` isolate provider-specific behavior. Production code can swap the adapters without rewriting ingestion, retrieval, or API layers.
- **Deterministic query expansion:** the project avoids random prompt text. Expansion is based on technical synonym rules and domain paraphrases for scalability, caching, distributed systems, cloud, inference, and microservices.
- **Clean metadata:** every chunk preserves `chunk_id`, `source`, `topic`, and `chunk_text`, making benchmark inspection and UI rendering transparent.

## How This Would Migrate To Vertex AI Vector Search In Production

The current project mirrors a Vertex AI deployment shape without requiring cloud credentials:

- Replace `MockTextEmbeddingModel` with Vertex AI embedding calls such as `text-embedding-005` or the current approved embedding model.
- Replace local ChromaDB with Vertex AI Vector Search, formerly Matching Engine, using an index endpoint for low-latency approximate nearest neighbor search.
- Move ingestion into a batch pipeline that chunks documents, generates embeddings, writes records to Cloud Storage, and triggers distributed index updates.
- Use deployed index endpoints with autoscaling and regional placement close to the backend service.
- Store metadata in a durable database or object store and keep vector IDs stable so search results can hydrate full source context.
- Optimize latency with request batching, connection reuse, cached query expansions for repeated questions, and region-aware routing.
- Add production observability around embedding latency, index query latency, recall quality, cache hit rate, and empty-result rates.

## Testing

```bash
cd backend
pytest -q
```

The test suite covers chunk metadata, deterministic embeddings, query expansion, Chroma vector retrieval, API validation, and benchmark artifact generation.

Frontend checks:

```bash
cd frontend
npm run lint
npm run build
```

## Deployment

Backend options:

- **Render:** use `render.yaml`, set environment variables, and deploy the `backend` root.
- **Railway:** create a Python service from `backend`, use `uvicorn app.main:app --host 0.0.0.0 --port $PORT`, and mount persistent storage for `app/data/chroma` if long-lived local Chroma data is required.
- **Docker:** run `docker compose up --build`.

Frontend:

- Deploy `frontend` to Vercel.
- Set `NEXT_PUBLIC_API_BASE_URL` to the deployed backend URL.

## Screenshots

Add screenshots after running locally:

- Home dashboard
- Search playground comparison
- Benchmark comparison page

## Notes For Reviewers

The generated benchmark files are included as sample artifacts. Running `/benchmark` after `/ingest` regenerates them with live scores from the installed embedding model and Chroma collection.
