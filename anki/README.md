# Hands-On ML — Anki Decks

Chapter-wise Anki flashcard decks generated from *Hands-On Machine Learning with
Scikit-Learn and PyTorch* (Géron) and the companion `handson-ml3` notebooks.

## What's here

```
anki/
  content/chNN.yaml   <- editable source (one file per chapter) — EDIT THESE
  decks/NN_*.apkg     <- generated importable decks (one per chapter)
  decks/HOML_All.apkg <- all chapters in one import
  outline.md/.json    <- section/subsection checklist from the book TOC
```

196 cards across all 19 chapters. Each card supports:

- **Python syntax highlighting** (Pygments) for code questions/solutions.
- **Math** via Anki's built-in MathJax — `\( inline \)` and `\[ block \]` (or `$…$`).
- **Light markdown** in text — `**bold**`, `*italic*`, `` `code` ``, bullet/number lists.
- **Diagrams** — inline SVG (workflow, MLP, CNN, GAN, attention, …).
- Dark-mode styling and a stable GUID per card (re-import **updates**, no duplicates).

## Edit & rebuild

Edit the YAML in `content/`, then:

```bash
python3 scripts/anki/build_anki.py          # rebuild every chapter + combined
python3 scripts/anki/build_anki.py 04 12    # rebuild only chapters 4 and 12
```

Regenerate the outline checklist (after a book change):

```bash
python3 scripts/anki/outline.py
```

## Card YAML schema

```yaml
chapter: "04"
title: "Training Models"
cards:
  - topic: "Gradient Descent"     # sub-topic chip (groups within a chapter)
    front: "Question text…"        # markdown + math
    back: "Answer text…"           # markdown + math
    code: |                        # optional — rendered with Python highlighting
      import torch
    qcode: |                       # optional — code shown on the QUESTION side
      ...
    explanation: "extra note…"     # optional — amber callout under the answer
    diagram: "<svg>…</svg>"        # optional — raw HTML/SVG
    difficulty: Easy               # optional (unused by template, free tag)
    tags: [gradient-descent]       # optional extra Anki tags (HOML + chNN added auto)
```

## Requirements

```bash
pip install genanki pyyaml pygments pymupdf
```

Import a `.apkg` in Anki via **File → Import**. Cards land in the
`Hands-On ML::Ch NN · <title>` deck hierarchy.
