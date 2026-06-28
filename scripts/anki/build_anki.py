"""Build beautiful chapter-wise Anki decks from editable YAML content.

Pipeline:
  anki/content/chNN.yaml  --(this script)-->  anki/decks/NN_<slug>.apkg
                                              anki/decks/HOML_All.apkg

Card features:
  - Python code rendered with Pygments syntax highlighting (self-contained HTML+CSS).
  - Math via Anki's built-in MathJax:  \\( inline \\)  and  \\[ block \\].
  - Light markdown in text fields (**bold**, *italic*, `code`, bullet/number lists).
  - Optional raw-HTML/SVG diagram block.
  - Stable note GUIDs (from card id) so re-importing UPDATES instead of duplicating.

Usage:
  python3 scripts/anki/build_anki.py            # all chapters with a YAML file
  python3 scripts/anki/build_anki.py 01 04 12   # only those chapters
"""
import os, sys, re, glob, hashlib, html
import yaml
import genanki
from pygments import highlight
from pygments.lexers import PythonLexer, BashLexer, TextLexer
from pygments.formatters import HtmlFormatter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CONTENT = os.path.join(ROOT, "anki", "content")
DECKS = os.path.join(ROOT, "anki", "decks")
os.makedirs(DECKS, exist_ok=True)

# --- stable ids ----------------------------------------------------------
def sid(s: str) -> int:
    """Deterministic 31-bit id from a string (for deck/model ids)."""
    return int(hashlib.md5(s.encode()).hexdigest()[:8], 16) & 0x7FFFFFFF

MODEL_ID = sid("homl::card-model::v1")

# --- pygments ------------------------------------------------------------
_FMT = HtmlFormatter(style="friendly", nowrap=False, cssclass="hl")
PYGMENTS_CSS = _FMT.get_style_defs(".hl")

def render_code(code: str, lang: str = "python") -> str:
    lexer = {"python": PythonLexer, "bash": BashLexer, "text": TextLexer}.get(lang, PythonLexer)()
    return highlight(code.rstrip("\n"), lexer, _FMT)

# --- tiny markdown -> html ----------------------------------------------
_INLINE = [
    (re.compile(r"\*\*(.+?)\*\*"), r"<strong>\1</strong>"),
    (re.compile(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])"), r"<em>\1</em>"),
]

def _inline(s: str) -> str:
    # Protect math (\( \), \[ \], $ $, $$ $$) and `inline code` from escaping
    # and markdown, so literal '<'/'>'/'&' in prose can be safely HTML-escaped.
    holders = []
    def stash(m):
        holders.append(m.group(0)); return f"\x00{len(holders)-1}\x00"
    s = re.sub(r"\\\(.+?\\\)|\\\[.+?\\\]|\$\$.+?\$\$|\$[^$\n]+?\$|`[^`]+?`", stash, s, flags=re.S)
    s = html.escape(s, quote=False)              # neutralise stray < > & in prose
    for pat, rep in _INLINE:
        s = pat.sub(rep, s)
    def fix_math(s: str) -> str:
        # bare < / > inside math trip Anki's HTML validator; use LaTeX relations.
        return s.replace("<", " \\lt ").replace(">", " \\gt ")
    def restore(m):
        t = holders[int(m.group(1))]
        if t.startswith("`"):
            return "<code>" + html.escape(t[1:-1], quote=False) + "</code>"
        if t.startswith("$$"):
            return "\\[" + fix_math(t[2:-2]) + "\\]"
        if t.startswith("$"):
            return "\\(" + fix_math(t[1:-1]) + "\\)"
        return fix_math(t)                         # math \( \) / \[ \] pass through
    return re.sub(r"\x00(\d+)\x00", restore, s)

def md(text: str) -> str:
    if text is None:
        return ""
    # YAML literal blocks keep backslashes verbatim, so authored "\\(" / "\\theta"
    # arrive as double backslashes. MathJax wants single — collapse them.
    text = text.replace("\\\\", "\\")
    if "<" in text and re.search(r"<(div|table|svg|ul|ol|p|h\d|pre|img|figure)\b", text):
        # already HTML-rich (diagram/table) — pass through, only inline-format loose text? keep as-is
        return text
    blocks, cur, kind = [], [], None
    def flush():
        nonlocal cur, kind
        if not cur:
            return
        if kind == "ul":
            blocks.append("<ul>" + "".join(f"<li>{_inline(x)}</li>" for x in cur) + "</ul>")
        elif kind == "ol":
            blocks.append("<ol>" + "".join(f"<li>{_inline(x)}</li>" for x in cur) + "</ol>")
        else:
            blocks.append("<p>" + "<br>".join(_inline(x) for x in cur) + "</p>")
        cur, kind = [], None
    for raw in text.split("\n"):
        line = raw.rstrip()
        if not line.strip():
            flush(); continue
        mbul = re.match(r"\s*[-*]\s+(.*)", line)
        mnum = re.match(r"\s*\d+[.)]\s+(.*)", line)
        if mbul:
            if kind != "ul": flush(); kind = "ul"
            cur.append(mbul.group(1))
        elif mnum:
            if kind != "ol": flush(); kind = "ol"
            cur.append(mnum.group(1))
        else:
            if kind in ("ul", "ol"): flush()
            kind = "p"; cur.append(line)
    flush()
    return "\n".join(blocks)

# --- card template / styling --------------------------------------------
CARD_CSS = """
.card { background:#f8fafc; color:#1e293b; font-family:-apple-system,Segoe UI,Roboto,sans-serif;
        font-size:17px; line-height:1.55; text-align:left; padding:18px 20px; }
.wrap { max-width:760px; margin:0 auto; }
.chip { display:inline-block; font-size:11px; font-weight:600; letter-spacing:.04em;
        text-transform:uppercase; color:#2563eb; background:#dbeafe; border-radius:999px;
        padding:3px 10px; margin-bottom:10px; }
.q { font-size:20px; font-weight:700; color:#0f172a; }
hr#answer { border:0; border-top:1px solid #cbd5e1; margin:16px 0; }
.a { font-size:17px; }
.a p { margin:.5em 0; }
.a ul,.a ol { margin:.4em 0 .4em 1.3em; } .a li { margin:.2em 0; }
.a code { background:#e2e8f0; padding:1px 5px; border-radius:4px; font-size:.92em;
          font-family:SFMono-Regular,Menlo,Consolas,monospace; }
.label { font-size:11px; font-weight:700; text-transform:uppercase; letter-spacing:.05em;
         color:#64748b; margin:14px 0 4px; }
.hl { background:#fff; border:1px solid #e2e8f0; border-radius:8px; padding:12px 14px;
      overflow-x:auto; font-family:SFMono-Regular,Menlo,Consolas,monospace; font-size:14px;
      line-height:1.45; }
.hl pre { margin:0; }
.expl { background:#fffbeb; border-left:3px solid #f59e0b; border-radius:0 6px 6px 0;
        padding:10px 14px; margin-top:12px; font-size:15px; color:#78350f; }
.diagram { margin:14px 0; text-align:center; }
.diagram svg { max-width:100%; height:auto; }
.foot { margin-top:16px; font-size:11px; color:#94a3b8; }
.nightMode .card { background:#0f172a; color:#e2e8f0; }
.nightMode .q { color:#f1f5f9; } .nightMode .hl { background:#1e293b; border-color:#334155; }
.nightMode .a code { background:#334155; } .nightMode .expl { background:#1c1917; color:#fde68a; }
.nightMode .chip { background:#1e3a8a; color:#bfdbfe; }
""" + PYGMENTS_CSS

QFMT = """
<div class="wrap">
  {{#Topic}}<div class="chip">{{Topic}}</div>{{/Topic}}
  <div class="q">{{Front}}</div>
  {{#QCode}}<div class="label">Code</div>{{QCode}}{{/QCode}}
</div>
"""

AFMT = """
<div class="wrap">
  {{#Topic}}<div class="chip">{{Topic}}</div>{{/Topic}}
  <div class="q">{{Front}}</div>
  {{#QCode}}<div class="label">Code</div>{{QCode}}{{/QCode}}
  <hr id="answer">
  <div class="a">{{Back}}</div>
  {{#Code}}<div class="label">Solution</div>{{Code}}{{/Code}}
  {{#Diagram}}<div class="diagram">{{Diagram}}</div>{{/Diagram}}
  {{#Explanation}}<div class="expl">{{Explanation}}</div>{{/Explanation}}
  <div class="foot">Ch {{Chapter}} · Hands-On ML with Scikit-Learn &amp; PyTorch (Géron)</div>
</div>
"""

MODEL = genanki.Model(
    MODEL_ID, "HOML Card",
    fields=[{"name": n} for n in
            ["Front", "Back", "Code", "QCode", "Explanation", "Diagram", "Topic", "Chapter"]],
    templates=[{"name": "Card", "qfmt": QFMT, "afmt": AFMT}],
    css=CARD_CSS,
)

# --- build one chapter ---------------------------------------------------
def build_chapter(path: str):
    with open(path) as f:
        data = yaml.safe_load(f)
    num = str(data["chapter"]).zfill(2)
    title = data["title"]
    deck_name = f"Hands-On ML::Ch {num} · {title}"
    deck = genanki.Deck(sid(f"homl::deck::{num}"), deck_name)
    cards = data.get("cards", [])
    for i, c in enumerate(cards):
        cid = c.get("id") or f"ch{num}-{i+1:03d}"
        front = md(c.get("front", ""))
        back = md(c.get("back", ""))
        code = render_code(c["code"], c.get("lang", "python")) if c.get("code") else ""
        qcode = render_code(c["qcode"], c.get("lang", "python")) if c.get("qcode") else ""
        expl = md(c.get("explanation", "")) if c.get("explanation") else ""
        diagram = c.get("diagram", "") or ""
        topic = c.get("topic", "")
        note = genanki.Note(
            model=MODEL,
            fields=[front, back, code, qcode, expl, diagram, topic, num],
            tags=["HOML", f"ch{num}"] + [str(t) for t in c.get("tags", [])],
            guid=genanki.guid_for(f"homl::{cid}"),
        )
        deck.add_note(note)
    out = os.path.join(DECKS, f"{num}_{slug(title)}.apkg")
    genanki.Package(deck).write_to_file(out)
    print(f"  ch{num}: {len(cards):3d} cards -> {os.path.relpath(out, ROOT)}")
    return deck, len(cards)

def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")

def main():
    want = set(sys.argv[1:])
    files = sorted(glob.glob(os.path.join(CONTENT, "ch*.yaml")))
    if want:
        files = [f for f in files if any(w in os.path.basename(f) for w in want)]
    if not files:
        print("no content files found in", CONTENT); return
    all_decks, total = [], 0
    for f in files:
        d, n = build_chapter(f)
        all_decks.append(d); total += n
    # combined deck (all chapters) for one-shot import
    combined = os.path.join(DECKS, "HOML_All.apkg")
    genanki.Package(all_decks).write_to_file(combined)
    print(f"total {total} cards across {len(all_decks)} chapters")
    print("combined ->", os.path.relpath(combined, ROOT))

if __name__ == "__main__":
    main()
