# Content build scripts

One-off Python scripts that generate the per-chapter content under
`public/chapters/` from the source book PDF and the upstream notebooks. Run from
the repo root.

Requirements: `pip install pymupdf`

Place the source material at the repo root (both are gitignored):
- `Hands-On Machine Learning with Scikit-Learn and PyTorch - Aurélien Geron.pdf`
- `handson-ml3/` (the upstream notebook repo)

## `split_pdf.py`

Splits the source book into 19 per-chapter PDFs (`public/chapters/NN/chapter.pdf`)
using the table-of-contents page ranges, copies the topic-matched notebook into
each chapter folder, and (re)writes `manifest.json`.

```bash
python3 scripts/split_pdf.py
```

## `gen_exercises.py`

Extracts each chapter's end-of-chapter exercises from its `chapter.pdf`
(preserving lettered sub-parts as nested lists) and pairs them with the answers
from that chapter's notebook "Exercise Solutions" section. Writes
`public/chapters/NN/exercises.json` and updates `manifest.json`.

```bash
python3 scripts/gen_exercises.py
```

Run `split_pdf.py` first (it creates the folders and copies notebooks), then
`gen_exercises.py`.
