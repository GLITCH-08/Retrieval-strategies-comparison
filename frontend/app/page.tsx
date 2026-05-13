import Link from "next/link";
import { ArrowRight, Database, Gauge, Network, Sparkles } from "lucide-react";
import { Navigation } from "@/components/navigation";
import { Card } from "@/components/ui/card";

const features = [
  { icon: Database, title: "Persistent ChromaDB", body: "Local vector persistence with cosine similarity and metadata-rich chunk retrieval." },
  { icon: Sparkles, title: "Query Expansion", body: "Deterministic Vertex-style enrichment for technical paraphrases and domain synonyms." },
  { icon: Gauge, title: "Benchmarked Quality", body: "JSON and Markdown outputs compare similarity, diversity, and relevance notes." },
  { icon: Network, title: "Production Shape", body: "FastAPI, typed services, tests, Docker, CI, and deployment-ready boundaries." },
];

export default function Home() {
  return (
    <main>
      <Navigation />
      <section className="mx-auto grid min-h-[calc(100vh-88px)] max-w-6xl items-center gap-10 px-5 pb-12 lg:grid-cols-[1.05fr_0.95fr]">
        <div>
          <p className="mb-4 text-sm font-semibold uppercase tracking-[0.24em] text-accent">Semantic Retrieval Assessment</p>
          <h1 className="max-w-3xl text-4xl font-semibold leading-tight text-white sm:text-6xl">
            RAG retrieval that makes expansion measurable.
          </h1>
          <p className="mt-5 max-w-2xl text-base leading-7 text-slate-300">
            A production-grade reference app comparing raw vector search against AI-enhanced query expansion across cloud infrastructure, distributed systems, caching, microservices, and AI inference topics.
          </p>
          <div className="mt-8 flex flex-wrap gap-3">
            <Link href="/playground" className="inline-flex h-11 items-center gap-2 rounded-md bg-accent px-4 text-sm font-semibold text-slate-950 transition hover:bg-teal-300">
              Open Playground
              <ArrowRight className="h-4 w-4" />
            </Link>
            <Link href="/benchmark" className="inline-flex h-11 items-center gap-2 rounded-md border border-border bg-white/5 px-4 text-sm font-semibold text-white transition hover:bg-white/10">
              View Benchmark
            </Link>
          </div>
        </div>
        <Card className="p-4">
          <div className="rounded-lg border border-border bg-slate-950/70 p-4">
            <div className="mb-4 flex items-center justify-between text-xs text-muted">
              <span>retrieval.pipeline</span>
              <span>live architecture</span>
            </div>
            <div className="space-y-3">
              {["Ingest technical corpus", "Chunk and preserve metadata", "Embed with all-MiniLM-L6-v2", "Store vectors in ChromaDB", "Compare raw vs enhanced retrieval"].map((item, index) => (
                <div key={item} className="flex items-center gap-3 rounded-md border border-border bg-white/[0.04] p-3">
                  <span className="flex h-7 w-7 items-center justify-center rounded-md bg-accent/15 text-xs font-bold text-accent">{index + 1}</span>
                  <span className="text-sm text-slate-200">{item}</span>
                </div>
              ))}
            </div>
          </div>
        </Card>
      </section>
      <section className="mx-auto grid max-w-6xl gap-4 px-5 pb-12 sm:grid-cols-2 lg:grid-cols-4">
        {features.map(({ icon: Icon, title, body }) => (
          <Card key={title}>
            <Icon className="mb-4 h-5 w-5 text-accent" />
            <h2 className="text-base font-semibold">{title}</h2>
            <p className="mt-2 text-sm leading-6 text-muted">{body}</p>
          </Card>
        ))}
      </section>
    </main>
  );
}

