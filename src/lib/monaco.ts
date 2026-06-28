// Lazy entry point for Monaco. The actual editor (a multi-MB dependency) lives
// in ./monaco-core and is only fetched the first time a CodeEditor mounts — so
// the Reader, Exercises, and Notes tabs never download it.

export type Monaco = typeof import("./monaco-core")["monaco"];

let cached: Promise<Monaco> | null = null;

export function loadMonaco(): Promise<Monaco> {
  if (!cached) cached = import("./monaco-core").then((m) => m.monaco);
  return cached;
}
