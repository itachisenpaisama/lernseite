#!/usr/bin/env python3
"""Parse LF6 md sources into data.js for the study page."""
import json, re, html, pathlib

SRC = pathlib.Path.home() / "workspace/your_files/lf6-klausur"
OUT = pathlib.Path.home() / "workspace/lernseite/data/lf6.js"

def read(name): return (SRC / name).read_text(encoding="utf-8")

def md_html(text):
    """Tiny markdown to HTML: headings, bold, tables, lists, paragraphs."""
    lines, out, i = text.strip().split("\n"), [], 0
    def inline(s):
        s = html.escape(s)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", s)
        s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
        return s
    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln.strip():
            i += 1; continue
        if ln.strip() == "---":
            out.append("<hr>"); i += 1; continue
        m = re.match(r"^(#{1,4})\s+(.*)", ln)
        if m:
            lvl = min(len(m.group(1)) + 2, 5)
            out.append(f"<h{lvl}>{inline(m.group(2))}</h{lvl}>"); i += 1; continue
        if ln.lstrip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i+1]):
            head = [c.strip() for c in ln.strip().strip("|").split("|")]
            rows, i = [], i + 2
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
            t = "<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
            for r in rows:
                t += "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>"
            out.append(t + "</tbody></table>"); continue
        if re.match(r"^\s*[-*]\s+", ln):
            items = []
            while i < len(lines) and re.match(r"^\s*[-*]\s+", lines[i]):
                items.append(re.sub(r"^\s*[-*]\s+", "", lines[i])); i += 1
            out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ul>"); continue
        if re.match(r"^\s*\d+[.)]\s+", ln):
            items = []
            while i < len(lines) and re.match(r"^\s*\d+[.)]\s+", lines[i]):
                items.append(re.sub(r"^\s*\d+[.)]\s+", "", lines[i])); i += 1
            out.append("<ol>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ol>"); continue
        para = [ln.strip()]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#{1,4}\s|\s*[-*]\s|\s*\d+[.)]\s|\s*\|)", lines[i]):
            para.append(lines[i].strip()); i += 1
        out.append("<p>" + inline(" ".join(para)) + "</p>")
    return "\n".join(out)

# ---------- Fragenbank ----------
fb = read("fragenbank.md")
questions = {}
for m in re.finditer(r"\*\*Frage (\d+) \| ([^|]+) \| Typ: ([^*]+)\*\*\n(.*?)(?=\n\*\*Frage \d+|\n### |\n## |\Z)", fb, re.S):
    n = int(m.group(1))
    questions[n] = {"n": n, "topic": m.group(2).strip(), "type": m.group(3).strip(),
                    "q": "\n".join(l.strip() for l in m.group(4).strip().splitlines() if l.strip())}
answers = {}
for m in re.finditer(r"\*\*Antwort (\d+)\*\*\n(.*?)(?=\n\*\*Antwort \d+|\n### |\n## |\Z)", fb, re.S):
    answers[int(m.group(1))] = m.group(2).strip()
# Zusatz 79-90
zusatz = fb.split("## 4. Zusatzfragen")[1]
qpart, apart = zusatz.split("### Lösungen 79 bis 87")
for m in re.finditer(r"^(\d+)\.\s+(.*?)(?=^\d+\.\s|\Z)", qpart, re.M | re.S):
    n = int(m.group(1))
    if 79 <= n <= 87:
        questions[n] = {"n": n, "topic": "Zusatz Unterrichtsunterlagen", "type": "Erklärung",
                        "q": "\n".join(l.strip() for l in m.group(2).strip().splitlines() if l.strip())}
for m in re.finditer(r"^(\d+)\.\s+(.*)$", apart, re.M):
    n = int(m.group(1))
    if 79 <= n <= 87:
        answers[n] = m.group(2).strip()

# Altklausur Auswertung Teil 4 als Fragen 88-97
ak = read("altklausur-auswertung.md")
teil4 = ak.split("## Teil 4: Neue Übungsfragen")[1]
q4, a4 = teil4.split("## Lösungen zu den Übungsfragen")
for m in re.finditer(r"^Frage (\d+), ([^\n]*):\n(.*?)(?=^Frage \d+, |\Z)", q4, re.M | re.S):
    n = 87 + int(m.group(1))
    questions[n] = {"n": n, "topic": "Thema 5 Altklausur Auswertung", "type": "Übung",
                    "q": "\n".join(l.strip() for l in m.group(2).strip().splitlines() if l.strip())}
for m in re.finditer(r"^Lösung zu Frage (\d+):\n(.*?)(?=^Lösung zu Frage \d+|^## |\Z)", a4, re.M | re.S):
    answers[87 + int(m.group(1))] = m.group(2).strip()

fragenbank = []
for n in sorted(questions):
    q = questions[n]; q["a"] = answers.get(n, ""); q["aHtml"] = md_html(q["a"])
    fragenbank.append(q)

# ---------- Quiz ----------
quiz = []
for m in re.finditer(r"## Frage (\d+) \(([^,]+), 1 Punkt\)\n(.*?)\n\n((?:[A-D]\..*\n?)+)\nFeedback: (.*)", read("quiz-fragen.md")):
    opts, correct = [], -1
    for om in re.finditer(r"^([A-D])\.\s+(.*)$", m.group(4), re.M):
        txt = om.group(2).strip()
        if txt.endswith("(richtig)"):
            correct = len(opts); txt = txt[:-len("(richtig)")].strip()
        opts.append(txt)
    quiz.append({"n": int(m.group(1)), "topic": m.group(2).strip(),
                 "q": " ".join(m.group(3).split()), "options": opts,
                 "correct": correct, "feedback": m.group(5).strip()})

# ---------- Abkürzungen ----------
ab = read("abkuerzungen.md").split("## Teil 2: Lösungen mit Eselsbrücken")[1].split("## Teil 3:")[0]
abbrev, group = [], ""
for ln in ab.split("\n"):
    gm = re.match(r"### (Gruppe .*)$", ln)
    if gm: group = gm.group(1).strip(); continue
    tm = re.match(r"\| ([^|]+) \| ([^|]+) \| ([^|]+) \|", ln)
    if tm and tm.group(1).strip() != "Abkürzung":
        abbrev.append({"abbr": tm.group(1).strip(), "group": group,
                       "meaning": tm.group(2).strip(), "mnemonic": tm.group(3).strip()})

# ---------- Lückentext ----------
cl = read("auswendiglernblatt.md")
cloze_part, sol_part = cl.split("## Lösungen")
solutions = {}
for m in re.finditer(r"^(\d+)\.\s+(.*)$", sol_part, re.M):
    solutions[int(m.group(1))] = m.group(2).strip()
cloze, section, gap_no = [], "", 0
for ln in cloze_part.split("\n"):
    sm = re.match(r"## (Abschnitt .*)$", ln)
    if sm: section = sm.group(1).strip(); continue
    tm = re.match(r"\|\s*(\d+)\s*\|\s*([^|]+)\|\s*____\s*\|", ln)
    nm = re.match(r"^(\d+)\.\s+(.*____.*)$", ln)
    if tm:
        text = tm.group(2).strip() + ": ____"
    elif nm:
        text = nm.group(2).strip()
    else:
        continue
    gaps = []
    for _ in range(text.count("____")):
        gap_no += 1
        gaps.append(solutions.get(gap_no, ""))
    cloze.append({"section": section, "text": text, "gaps": gaps})

# ---------- Probeklausuren ----------
pk = read("probeklausuren.md")
tasks_part = pk.split("# Stopp")[0]
sol_all = pk.split("## Musterlösung Probeklausur 1")[1]
probes = []
for k in (1, 2, 3):
    tsec = re.split(rf"# Probeklausur {k}\n", tasks_part)[1]
    tsec = re.split(r"\n# Probeklausur \d\n", tsec)[0]
    # drop the name/class header block, keep from first Aufgabe
    tsec = tsec[tsec.index("## Aufgabe 1"):]
    aufgaben = []
    parts = re.split(r"\n## (Aufgabe \d+: .*)\n", "\n" + tsec)
    # parts: [pre, title, body, title, body, ...]
    sol_sec = sol_all if k == 1 else re.split(rf"## Musterlösung Probeklausur {k}\n", pk)[1]
    if k < 3:
        sol_sec = re.split(r"\n## Musterlösung Probeklausur \d\n", sol_sec)[0]
    else:
        sol_sec = sol_sec.split("## Begriffsübersicht")[0]
    sol_parts = re.split(r"\n### (Aufgabe \d+: .*)\n", "\n" + sol_sec)
    sol_map = {}
    for j in range(1, len(sol_parts) - 1, 2):
        key = sol_parts[j].split(":")[0].strip()
        sol_map[key] = sol_parts[j + 1].strip()
    for j in range(1, len(parts) - 1, 2):
        title = parts[j].strip()
        key = title.split(":")[0].strip()
        aufgaben.append({"title": title, "taskHtml": md_html(parts[j + 1]),
                         "solutionHtml": md_html(sol_map.get(key, ""))})
    probes.append({"n": k, "aufgaben": aufgaben})

data = {"fragenbank": fragenbank, "quiz": quiz, "abbrev": abbrev,
        "cloze": cloze, "probes": probes}
OUT.write_text("window.MODULE_DATA = window.MODULE_DATA || {};\nwindow.MODULE_DATA[\"lf6\"] = " + json.dumps(data, ensure_ascii=False) + ";\n", encoding="utf-8")

print("Fragenbank:", len(fragenbank), "ohne Antwort:", [q["n"] for q in fragenbank if not q["a"]])
print("Quiz:", len(quiz), "ohne richtige Option:", [q["n"] for q in quiz if q["correct"] < 0 or len(q["options"]) != 4])
print("Abkürzungen:", len(abbrev))
print("Lückentext Items:", len(cloze), "Lücken:", gap_no, "Lösungen:", len(solutions),
      "leere Lücken:", sum(1 for c in cloze for g in c["gaps"] if not g))
print("Probeklausuren:", [(p["n"], len(p["aufgaben"]), [bool(a["solutionHtml"]) for a in p["aufgaben"]]) for p in probes])
from collections import Counter
print("Themen:", Counter(q["topic"] for q in fragenbank))
