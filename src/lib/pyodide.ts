// Pyodide runtime — loaded once from the CDN and shared by the coding
// challenges. The Pyodide JS loader attaches `loadPyodide` to window.

const PYODIDE_VERSION = "0.27.2";
const CDN = `https://cdn.jsdelivr.net/pyodide/v${PYODIDE_VERSION}/full`;

// Minimal shape of the bits of Pyodide we touch.
interface PyodideAPI {
  runPythonAsync(code: string): Promise<unknown>;
  loadPackagesFromImports(code: string): Promise<void>;
  setStdout(opts: { batched: (s: string) => void }): void;
  setStderr(opts: { batched: (s: string) => void }): void;
  globals: { get(name: string): unknown };
  FS: unknown;
}

declare global {
  interface Window {
    loadPyodide?: (opts: { indexURL: string }) => Promise<PyodideAPI>;
  }
}

let pyodide: PyodideAPI | null = null;
let loading: Promise<PyodideAPI> | null = null;

export type LoadStatus = "idle" | "loading" | "ready" | "error";

type StatusListener = (status: LoadStatus, detail?: string) => void;
const listeners = new Set<StatusListener>();
let status: LoadStatus = "idle";

export function onStatus(fn: StatusListener): () => void {
  listeners.add(fn);
  fn(status);
  return () => listeners.delete(fn);
}

function setStatus(s: LoadStatus, detail?: string) {
  status = s;
  listeners.forEach((l) => l(s, detail));
}

function loadScript(src: string): Promise<void> {
  return new Promise((resolve, reject) => {
    const el = document.createElement("script");
    el.src = src;
    el.onload = () => resolve();
    el.onerror = () => reject(new Error(`Failed to load ${src}`));
    document.head.appendChild(el);
  });
}

/** Idempotent: returns the shared interpreter, booting it on first call. */
export async function getPyodide(): Promise<PyodideAPI> {
  if (pyodide) return pyodide;
  if (loading) return loading;

  loading = (async () => {
    setStatus("loading", "Downloading Python runtime…");
    if (!window.loadPyodide) {
      await loadScript(`${CDN}/pyodide.js`);
    }
    const py = await window.loadPyodide!({ indexURL: CDN });
    pyodide = py;
    setStatus("ready");
    return py;
  })();

  try {
    return await loading;
  } catch (e) {
    setStatus("error", e instanceof Error ? e.message : String(e));
    loading = null;
    throw e;
  }
}

export interface TestOutcome {
  passed: boolean;
  /** Error/assertion detail, present only on failure. */
  error?: string;
}

export interface ChallengeRun {
  /** Compile/runtime error from the user's code itself (blocks all tests). */
  setupError: string | null;
  outcomes: TestOutcome[];
}

/**
 * Run a challenge: execute the user's solution in a fresh namespace, then
 * evaluate each test expression (must yield a truthy value). Failures are
 * captured per-test rather than aborting the run.
 */
export async function runTests(
  userCode: string,
  tests: { call: string }[],
): Promise<ChallengeRun> {
  const py = await getPyodide();
  py.setStdout({ batched: () => {} });
  py.setStderr({ batched: () => {} });

  try {
    await py.loadPackagesFromImports(userCode);
  } catch {
    /* surfaces below */
  }

  // Run user code inside an isolated dict so challenges don't leak into each other.
  const setup = `
import json
__ns = {}
__setup_err = None
try:
    exec(${JSON.stringify(userCode)}, __ns)
except Exception as __e:
    import traceback
    __setup_err = "".join(traceback.format_exception_only(type(__e), __e)).strip()
__setup_err
`;
  const setupError = (await py.runPythonAsync(setup)) as string | null;
  if (setupError) {
    return { setupError, outcomes: tests.map(() => ({ passed: false })) };
  }

  const outcomes: TestOutcome[] = [];
  for (const t of tests) {
    // NOTE: the final bare `__res` must be the last statement. A json.dumps(...)
    // placed directly inside the try/except is a compound statement, so Pyodide
    // returns `undefined` for the cell — assign to a var and end on it instead.
    const probe = `
__res = "null"
try:
    __ok = bool(eval(${JSON.stringify(t.call)}, __ns))
    __res = json.dumps({"passed": __ok})
except Exception as __e:
    __res = json.dumps({"passed": False, "error": repr(__e)})
__res
`;
    const raw = (await py.runPythonAsync(probe)) as string;
    const parsed = JSON.parse(raw ?? "null") as TestOutcome | null;
    outcomes.push(parsed ?? { passed: false, error: "no result" });
  }
  return { setupError: null, outcomes };
}
