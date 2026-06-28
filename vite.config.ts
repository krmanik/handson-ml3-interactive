import { defineConfig } from "vite";
import { svelte } from "@sveltejs/vite-plugin-svelte";
import tailwindcss from "@tailwindcss/vite";

export default defineConfig({
  // Set via BASE_PATH in CI for project Pages (e.g. "/handson-ml3-interactive/").
  // Defaults to "/" for local dev and user/org Pages.
  base: process.env.BASE_PATH || "/",
  plugins: [svelte(), tailwindcss()],
  worker: {
    format: "es",
  },
  optimizeDeps: {
    // Pyodide is loaded from CDN at runtime; never prebundle it.
    exclude: ["pyodide"],
  },
});
