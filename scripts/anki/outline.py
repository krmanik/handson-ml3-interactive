"""Extract a per-chapter section/subsection outline from the book PDF TOC.

Writes anki/outline.md — a checklist of every section (L3) and subsection (L4)
so the card content can be authored without missing any subtopic.
"""
import fitz, os, re, json

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "Hands-On Machine Learning with Scikit-Learn and PyTorch - Aurélien Geron.pdf")
OUT_DIR = os.path.join(ROOT, "anki")
os.makedirs(OUT_DIR, exist_ok=True)

doc = fitz.open(SRC)
toc = doc.get_toc()

# Walk TOC; a chapter (L2 "Chapter N.") owns following L3/L4 until next L2.
chapters = []
cur = None
for lvl, title, page in toc:
    m = re.match(r"Chapter (\d+)\.\s*(.+)", title)
    if lvl == 2 and m:
        cur = {"num": int(m.group(1)), "title": m.group(2).strip(),
               "page": page, "sections": []}
        chapters.append(cur)
    elif cur and lvl == 3:
        cur["sections"].append({"title": title.strip(), "page": page, "subs": []})
    elif cur and lvl == 4 and cur["sections"]:
        cur["sections"][-1]["subs"].append({"title": title.strip(), "page": page})

# Markdown checklist
lines = ["# HOML Anki — chapter / section / subsection outline\n"]
for ch in chapters:
    lines.append(f"\n## Chapter {ch['num']}. {ch['title']}  (p.{ch['page']})\n")
    for s in ch["sections"]:
        lines.append(f"- [ ] **{s['title']}**  _(p.{s['page']})_")
        for sub in s["subs"]:
            lines.append(f"  - [ ] {sub['title']}  _(p.{sub['page']})_")
with open(os.path.join(OUT_DIR, "outline.md"), "w") as f:
    f.write("\n".join(lines) + "\n")

# JSON for programmatic use
with open(os.path.join(OUT_DIR, "outline.json"), "w") as f:
    json.dump(chapters, f, indent=2)

n_sec = sum(len(c["sections"]) for c in chapters)
n_sub = sum(len(s["subs"]) for c in chapters for s in c["sections"])
print(f"{len(chapters)} chapters, {n_sec} sections, {n_sub} subsections")
print("wrote anki/outline.md and anki/outline.json")
