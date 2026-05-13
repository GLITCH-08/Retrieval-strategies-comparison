import Link from "next/link";
import { Activity, BarChart3, Search } from "lucide-react";

const links = [
  { href: "/", label: "Home", icon: Activity },
  { href: "/playground", label: "Search", icon: Search },
  { href: "/benchmark", label: "Benchmark", icon: BarChart3 },
];

export function Navigation() {
  return (
    <header className="mx-auto flex w-full max-w-6xl items-center justify-between px-5 py-5">
      <Link href="/" className="flex items-center gap-3 text-sm font-semibold tracking-wide">
        <span className="flex h-9 w-9 items-center justify-center rounded-md bg-accent text-slate-950">R</span>
        Semantic RAG
      </Link>
      <nav className="flex items-center gap-1 rounded-lg border border-border bg-white/5 p-1">
        {links.map(({ href, label, icon: Icon }) => (
          <Link key={href} href={href} className="flex items-center gap-2 rounded-md px-3 py-2 text-sm text-slate-300 transition hover:bg-white/10 hover:text-white">
            <Icon className="h-4 w-4" />
            <span className="hidden sm:inline">{label}</span>
          </Link>
        ))}
      </nav>
    </header>
  );
}

