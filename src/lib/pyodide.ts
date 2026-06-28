// Pyodide runtime — loaded once from the CDN and shared by every notebook cell
// and coding challenge. The Pyodide JS loader attaches `loadPyodide` to window.

const PYODIDE_VERSION = "0.27.2";
const CDN = `https://cdn.jsdelivr.net/pyodide/v${PYODIDE_VERSION}/full`;

export interface RunResult {
  stdout: string;
  stderr: string;
  /** repr() of the last expression value, if any. */
  result: string | null;
  /** Base64 PNGs captured from matplotlib, if the cell drew figures. */
  images: string[];
  error: boolean;
}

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
    // Helper that lets us pull matplotlib figures out as base64 PNGs.
    await py.runPythonAsync(`
import sys
def __display_setup():
    try:
        import matplotlib
        matplotlib.use("AGG")
    except Exception:
        pass
__display_setup()
`);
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

const CAPTURE_IMAGES = `
import base64, io
__imgs = []
try:
    import matplotlib.pyplot as __plt
    for __n in __plt.get_fignums():
        __buf = io.BytesIO()
        __plt.figure(__n).savefig(__buf, format="png", bbox_inches="tight")
        __imgs.append(base64.b64encode(__buf.getvalue()).decode())
    __plt.close("all")
except Exception:
    pass
__imgs
`;

/**
 * Run a block of Python, capturing stdout/stderr, the last-expression repr,
 * and any matplotlib figures. Packages imported in the code are auto-loaded.
 */
export async function runPython(code: string): Promise<RunResult> {
  const py = await getPyodide();
  let stdout = "";
  let stderr = "";
  py.setStdout({ batched: (s) => (stdout += s + "\n") });
  py.setStderr({ batched: (s) => (stderr += s + "\n") });

  const res: RunResult = { stdout: "", stderr: "", result: null, images: [], error: false };

  try {
    try {
      await py.loadPackagesFromImports(code);
    } catch {
      // Missing wheels surface as a normal runtime ImportError below.
    }
    const value = await py.runPythonAsync(code);
    if (value !== undefined && value !== null) {
      res.result = String(value);
    }
    const imgs = (await py.runPythonAsync(CAPTURE_IMAGES)) as unknown;
    if (imgs && typeof (imgs as { toJs?: unknown }).toJs === "function") {
      res.images = (imgs as { toJs: () => string[] }).toJs();
    } else if (Array.isArray(imgs)) {
      res.images = imgs as string[];
    }
  } catch (e) {
    res.error = true;
    stderr += (e instanceof Error ? e.message : String(e)) + "\n";
  }

  res.stdout = stdout;
  res.stderr = stderr;
  return res;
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
    const probe = `
try:
    __ok = bool(eval(${JSON.stringify(t.call)}, __ns))
    json.dumps({"passed": __ok})
except Exception as __e:
    json.dumps({"passed": False, "error": repr(__e)})
`;
    const raw = (await py.runPythonAsync(probe)) as string;
    outcomes.push(JSON.parse(raw) as TestOutcome);
  }
  return { setupError: null, outcomes };
}
