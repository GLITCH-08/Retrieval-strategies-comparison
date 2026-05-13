import { Navigation } from "@/components/navigation";
import { SearchComparison } from "@/components/search-comparison";

export default function PlaygroundPage() {
  return (
    <main>
      <Navigation />
      <section className="mx-auto max-w-6xl px-5 pb-12 pt-6">
        <div className="mb-7">
          <p className="text-sm font-semibold uppercase tracking-[0.22em] text-accent">Search Playground</p>
          <h1 className="mt-3 text-3xl font-semibold sm:text-4xl">Compare retrieval strategies side by side.</h1>
          <p className="mt-3 max-w-2xl text-sm leading-6 text-muted">
            Run one architecture question through raw semantic search and an expanded technical query.
          </p>
        </div>
        <SearchComparison />
      </section>
    </main>
  );
}

