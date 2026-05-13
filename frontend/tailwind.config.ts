import type { Config } from "tailwindcss";

const config: Config = {
  darkMode: ["class"],
  content: ["./app/**/*.{ts,tsx}", "./components/**/*.{ts,tsx}", "./lib/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        background: "#080a12",
        foreground: "#f7fbff",
        muted: "#9aa6b2",
        panel: "rgba(14, 18, 32, 0.74)",
        border: "rgba(148, 163, 184, 0.18)",
        accent: "#37d4b0",
        amber: "#f5b84b",
        rose: "#fb7185"
      },
      boxShadow: {
        glow: "0 0 0 1px rgba(55, 212, 176, 0.14), 0 24px 80px rgba(0, 0, 0, 0.45)"
      }
    }
  },
  plugins: [],
};

export default config;

