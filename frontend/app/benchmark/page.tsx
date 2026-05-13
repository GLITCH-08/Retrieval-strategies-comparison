import { Navigation } from "@/components/navigation";
import { BenchmarkRunner } from "@/components/benchmark-runner";

export default function BenchmarkPage() {
  return (
    <main>
      <Navigation />
      <section className="mx-auto max-w-6xl px-5 pb-12 pt-6">
        <div className="mb-7">
          <p className="text-sm font-semibold uppercase tracking-[0.22em] text-accent">Benchmark</p>
          <h1 className="mt-3 text-3xl font-semibold sm:text-4xl">Measure similarity, diversity, and relevance.</h1>
          <p className="mt-3 max-w-2xl text-sm leading-6 text-muted">
            The benchmark writes durable JSON and Markdown reports while rendering results for reviewer inspection.
          </p>
        </div>
        <BenchmarkRunner />
      </section>
    </main>
  );
}

