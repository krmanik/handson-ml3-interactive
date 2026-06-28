// Slim Monaco build. Importing the full `monaco-editor` barrel pulls in ~80
// language grammars and every editor feature. We only edit Python / Markdown /
// JSON here, so we start from the core API and opt into a small set of grammars
// and features — cutting the bundle by an order of magnitude.

import * as monaco from "monaco-editor/esm/vs/editor/editor.api";

// Languages we actually use.
import "monaco-editor/esm/vs/basic-languages/python/python.contribution";
import "monaco-editor/esm/vs/basic-languages/markdown/markdown.contribution";

// Editor features worth keeping for a code playground.
import "monaco-editor/esm/vs/editor/contrib/bracketMatching/browser/bracketMatching";
import "monaco-editor/esm/vs/editor/contrib/comment/browser/comment";
import "monaco-editor/esm/vs/editor/contrib/find/browser/findController";
import "monaco-editor/esm/vs/editor/contrib/folding/browser/folding";
import "monaco-editor/esm/vs/editor/contrib/indentation/browser/indentation";
import "monaco-editor/esm/vs/editor/contrib/linesOperations/browser/linesOperations";
import "monaco-editor/esm/vs/editor/contrib/suggest/browser/suggestController";
import "monaco-editor/esm/vs/editor/contrib/wordHighlighter/browser/wordHighlighter";

import EditorWorker from "monaco-editor/esm/vs/editor/editor.worker?worker";

self.MonacoEnvironment = {
  // Only the generic editor worker is needed — we ship no TS/JSON language
  // services, so the same worker serves every model.
  getWorker() {
    return new EditorWorker();
  },
};

monaco.editor.defineTheme("course", {
  base: "vs-dark",
  inherit: true,
  rules: [],
  colors: {
    "editor.background": "#0f172a",
  },
});

export { monaco };
