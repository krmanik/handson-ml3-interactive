import { defineConfig } from "vite";
import { svelte } from "@sveltejs/vite-plugin-svelte";
import tailwindcss from "@tailwindcss/vite";

export default defineConfig({
  plugins: [svelte(), tailwindcss()],
  worker: {
    format: "es",
  },
  optimizeDeps: {
    // Pyodide is loaded from CDN at runtime; never prebundle it.
    exclude: ["pyodide"],
  },
});
