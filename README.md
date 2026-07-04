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

## Anki flashcards

Grab the full deck —
**[⬇ `HOML_All.apkg`](anki/decks/HOML_All.apkg)** (all 19 chapters in one
import) — or a single chapter from [`anki/decks/`](anki/decks). Import in Anki
via **File → Import**.

## Tech stack

Vite · Svelte · TypeScript · Tailwind · PDF.js · Monaco Editor · Pyodide · IndexedDB.

## Docs

Authoring content, data schemas, the Anki pipeline, and project layout live in
[`DOCS.md`](DOCS.md).

## Sources & license

Course text, notebooks, and figures are from *Hands-On Machine Learning with
Scikit-Learn and PyTorch* by Aurélien Géron. All rights to the course materials
remain with their authors. This repository provides only the interactive reader.
