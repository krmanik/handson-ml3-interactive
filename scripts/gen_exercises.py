import fitz, os, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "public", "chapters")

def extract_questions(pdf_path):
    d = fitz.open(pdf_path)
    txt = "".join(p.get_text() for p in d)
    d.close()
    # Locate the start of the numbered Exercises list ("1. <question>")
    m = re.search(r"\n1\.\s+\S", txt)
    if not m:
        return []
    region = txt[m.start():]
    # Cut at the solutions pointer or trailing footer
    for stop in ["Solutions to these exercises", "\nExercises \n|"]:
        k = region.find(stop)
        if k > 0:
            region = region[:k]
            break
    lines = [l.rstrip() for l in region.split("\n")]
    questions = {}
    cur_n = None
    main_buf = []          # main question text segments
    subs = []              # list of [letter, [text segments]]
    in_sub = False

    def clean(text):
        text = re.sub(r"\s+", " ", " ".join(text)).strip()
        text = text.replace("‐ ", "").replace("- ", "")  # de-hyphenate line breaks
        text = re.sub(r"\s*\d+\s*\|\s*Chapter\s+\d+.*$", "", text)
        text = re.sub(r"\s*Chapter\s+\d+\s*:.*$", "", text)
        text = re.sub(r"\s*\|\s*\d+\s*$", "", text)
        return text.strip()

    def flush():
        if cur_n is None:
            return
        main = clean(main_buf)
        if subs:
            parts = [main] if main else []
            for letter, buf in subs:
                t = clean(buf)
                if t:
                    parts.append(f"- **{letter}.** {t}")
            q = "\n".join(parts) if parts else main
        else:
            q = main
        if q:
            questions[cur_n] = q

    for l in lines:
        s = l.strip()
        if not s:
            continue
        mq = re.match(r"^(\d+)\.\s+(\S.*)$", s)
        mq_bare = re.match(r"^(\d+)\.\s*$", s)
        msub = re.match(r"^([a-z])\.\s+(\S.*)$", s)
        msub_bare = re.match(r"^[a-z]\.\s*$", s)
        if mq:
            flush()
            cur_n = int(mq.group(1))
            main_buf = [mq.group(2)]
            subs = []
            in_sub = False
        elif msub and cur_n is not None:
            subs.append([msub.group(1), [msub.group(2)]])
            in_sub = True
        elif mq_bare or msub_bare:
            continue  # noise placeholder line
        else:
            if cur_n is None:
                continue
            if in_sub:
                subs[-1][1].append(s)
            else:
                main_buf.append(s)
    flush()
    # keep contiguous 1..N
    out = []
    n = 1
    while n in questions:
        out.append((n, questions[n]))
        n += 1
    return out

def extract_answers(nb_path):
    if not os.path.exists(nb_path):
        return {}
    nb = json.load(open(nb_path))
    cells = nb["cells"]
    idx = None
    for i, c in enumerate(cells):
        if c["cell_type"] == "markdown" and "".join(c["source"]).strip().lower().startswith("# exercise solution"):
            idx = i
            break
    if idx is None:
        return {}
    # gather following markdown text until a non-answer heading
    text = ""
    for c in cells[idx + 1:]:
        if c["cell_type"] == "markdown":
            text += "".join(c["source"]) + "\n"
    answers = {}
    parts = re.split(r"(?m)^(\d+)\.\s", "\n" + text)
    # parts: ['', '1', ' answer1\n', '2', 'answer2', ...]
    it = iter(parts[1:])
    for num, ans in zip(it, it):
        try:
            n = int(num)
        except ValueError:
            continue
        a = re.sub(r"\s+", " ", ans).strip()
        if a:
            answers[n] = a
    return answers

manifest = json.load(open(os.path.join(OUT, "manifest.json")))
by_id = {c["id"]: c for c in manifest}

for cid in sorted(by_id):
    folder = os.path.join(OUT, cid)
    pdf = os.path.join(folder, "chapter.pdf")
    nb = os.path.join(folder, "notebook.ipynb")
    qs = extract_questions(pdf)
    ans = extract_answers(nb)
    if not qs:
        print(f"{cid}: no questions found")
        continue
    exercises = []
    for n, q in qs:
        ex = {
            "id": f"ch{int(cid)}-q{n}",
            "topic": "Review Questions",
            "kind": "short",
            "prompt": q,
            "sample": ans.get(n, "See this chapter's notebook for the full solution."),
        }
        exercises.append(ex)
    with open(os.path.join(folder, "exercises.json"), "w") as f:
        json.dump(exercises, f, indent=2, ensure_ascii=False)
    by_id[cid]["exercises"] = "exercises.json"
    print(f"{cid}: {len(exercises)} questions, {sum(1 for n,_ in qs if n in ans)} with answers")

json.dump(manifest, open(os.path.join(OUT, "manifest.json"), "w"), indent=2, ensure_ascii=False)
print("manifest updated")
