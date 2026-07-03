# ML Course — Interactive

A fully client-side, local-first course reader for *Hands-On Machine Learning*.
Read chapter PDFs, run coding challenges in the browser, work through exercises,
and keep Markdown notes — no backend, no accounts. All progress lives in your
browser.

**▶ Live demo: https://krmanik.github.io/handson-ml3-interactive/**

## Quick start

```bash
npm install
npm run dev        # http://localhost:5173
npm run build      # type-check + production bundle into dist/
npm run preview
```

## Features

- **Reader** — chapter PDFs with selectable, searchable text.
- **Notebook** — one-click open in Colab, GitHub, or nbviewer.
- **Exercises** — multiple-choice, fill-in-the-blank, and short-answer review.
- **Challenges** — LeetCode-style problems that execute locally via Pyodide.
- **Notes** — Markdown notes with KaTeX math support.
- **Flashcards** — chapter-wise Anki decks (313 cards across all 19 chapters).
- **Persistence** — progress saved to IndexedDB in the browser; no server.

> Deep-learning notebooks require PyTorch/TensorFlow, which cannot run in the
> browser. The Notebook tab links out to environments that can (Colab et al.);
> only the small, self-contained coding challenges execute locally. Pyodide
> loads from a CDN on first use of the Challenges tab, so that tab needs a
> network connection.

## Tech stack

Vite · Svelte · TypeScript · Tailwind · PDF.js · Monaco Editor · Pyodide · IndexedDB.

## Adding a chapter

Content lives in [`public/chapters/`](public/chapters). Each chapter is a folder
named by id (`01`, `02`, …) plus an entry in
[`manifest.json`](public/chapters/manifest.json):

```json
{
  "id": "04",
  "title": "Training Linear Models",
  "pdf": "chapter.pdf",
  "notebook": "notebook.ipynb",
  "exercises": "exercises.json",
  "challenges": "challenges.json"
}
```

Every asset is optional — omit `pdf` and the Reader tab simply says so. Drop the
files into `public/chapters/04/`; no code changes needed.

### Exercise schema (`exercises.json`)

An array of objects discriminated by `kind`:

- `mcq` — `options: string[]`, `answer: number` (index), optional `explanation`.
- `fill` — `answers: string[]` (any match, case-insensitive), optional `explanation`.
- `short` — `sample: string` (model answer, revealed on demand; not auto-graded).

### Challenge schema (`challenges.json`)

```json
{
  "id": "ch1-c1",
  "title": "Mean Absolute Error",
  "difficulty": "Easy",
  "description": "Implement mae(y_true, y_pred). Markdown supported.",
  "examples": [{ "input": "[1,2,3],[2,2,2]", "output": "0.666...", "explanation": "(|1|+|0|+|1|)/3" }],
  "constraints": ["1 <= n <= 10^4"],
  "hints": ["Average the absolute differences."],
  "entry": "mae",
  "starter": "def mae(y_true, y_pred):\n    pass\n",
  "tests": [
    { "call": "abs(mae([1,2,3],[1,2,3])) < 1e-9", "expected": "0 for identical lists" },
    { "call": "mae([0,10],[10,0]) == 10", "expected": "edge case", "hidden": true }
  ]
}
```

`difficulty`, `examples`, `constraints`, and `hints` are optional and drive the
LeetCode-style problem pane (problem list ▸ description + examples ▸ editor +
test console). Each `call` is a Python expression evaluated against the user's
defined names; a truthy result passes. `hidden` tests reveal only pass/fail, not
their `expected` text.

## Anki flashcards

Chapter-wise spaced-repetition decks (313 cards, all 19 chapters) with Python
syntax highlighting, MathJax math, and SVG diagrams.

**⬇ [Download the full deck — `HOML_All.apkg`](anki/decks/HOML_All.apkg)** — all
chapters in one import. Or grab a single chapter from
[`anki/decks/`](anki/decks). Import in Anki via **File → Import**.

Cards are generated from editable source (`anki/content/chNN.yaml`) — edit and
rebuild with `python3 scripts/anki/build_anki.py`. See
[`anki/README.md`](anki/README.md) for the pipeline and card schema.

## Project layout

```
src/
  lib/         # framework-free core: db, pyodide, pdf, monaco, content loader, types, state
  components/  # one Svelte component per concern
  App.svelte   # sidebar + chapter view shell
public/chapters/  # all course content (git-friendly, no build step)
```

Persistence lives in [`src/lib/db.ts`](src/lib/db.ts): a single IndexedDB
database with object stores for notebooks, exercises, challenges, notes, and
progress, each keyed by chapter id. Edits are debounced before writing, and
"Reset all progress" in the sidebar clears every store.

## Sources & license

Course text, notebooks, and figures are from *Hands-On Machine Learning with
Scikit-Learn and PyTorch* by Aurélien Géron. All rights to the course materials
remain with their authors. This repository provides only the interactive reader.
