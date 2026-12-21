#!/usr/bin/env python3
"""Erzeugt README.md, WORTLISTE.md und GRAMMATIK.md aus den Lektionen (und – falls vorhanden – den
Längen und Kapitelmarken aus build/lessons/*.json und output/kapitel.json).

    python docs.py
"""
from __future__ import annotations

import json
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import kurs  # noqa: E402
import make_video as mv  # noqa: E402
from kurs import E  # noqa: E402
from lektionen import LESSONS  # noqa: E402


def _silent(self, text, *a, **k):
    """Für die Doku wird kein Ton gebraucht: Stille in passender Länge statt Sprachsynthese."""
    return None if not text else np.zeros(int(len(str(text)) * 0.06 * kurs.SR) + 1, np.float32)


kurs.Speech.TR = lambda self, text, slow=False, v="tr": _silent(self, text)
kurs.Speech.DE = lambda self, text: _silent(self, text)


def md(text: str) -> str:
    """Folien-Markup → Markdown: «Türkisch» kursiv, [Endung] fett."""
    text = str(text)
    text = re.sub(r"\[([^\[\]]*)\]", r"**\1**", text)
    text = re.sub(r"«([^«»]*)»", r"*\1*", text)
    text = text.replace("****", "")
    return text.replace("|", "\\|")


def plain(text: str) -> str:
    return re.sub(r"[«»\[\]]|\*\*", "", str(text))


def fmt(t):
    return mv.fmt(t)


def load_metas():
    metas = {}
    for i in range(len(LESSONS)):
        p = mv.paths(i)[2]
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                metas[i] = json.load(f)
    return metas


def main():
    K = kurs.Kurs(E.DEFAULT_CACHE)
    lessons = [mv.build_lesson(K, i) for i in range(len(LESSONS))]
    metas = load_metas()
    kap = None
    kp = os.path.join(mv.OUT, "kapitel.json")
    if os.path.exists(kp):
        with open(kp, encoding="utf-8") as f:
            kap = json.load(f)

    # Zahlen für die Einleitung
    vocab, sents, dlines, quiz = set(), set(), 0, 0
    for L in lessons:
        for s in L.slides:
            if isinstance(s, kurs.VocabSlide):
                vocab.update(w.tr for w in s.words)
            elif isinstance(s, kurs.SentencesSlide):
                sents.update(p[0] for p in s.pairs)
            elif isinstance(s, kurs.DialogSlide) and not any(st.state[0] == "p2" for st in s.steps):
                dlines += len(s.lines)
            elif isinstance(s, kurs.QuizSlide):
                quiz += 1
    total = sum(m["total"] for m in metas.values()) if metas else None

    # ---------------------------------------------------------------- README
    r = ["# Türkisch A1 – der komplette Kurs 🇩🇪 → 🇹🇷", ""]
    r += [f"Ein langes Lernvideo (1080p, 16:9{', ' + fmt(total) + ' Stunden' if total and total >= 3600 else ''}) "
          "für Deutschsprachige: **alles für das Niveau A1** – Aussprache, Wortschatz, die ganze Grammatik, "
          "Dialoge und Übungen. Jedes türkische Wort und jeder Satz wird **vorgesprochen** (normal und langsam), "
          "danach hast du Zeit zum **Nachsprechen**.", ""]
    r += [f"- **{len(vocab)} Wörter und Wendungen** auf Wortkarten, mit Aussprachehilfe",
          f"- **{len(sents)} Beispielsätze** zum Nachsprechen und **{dlines} Dialogzeilen**",
          "- **die ganze A1-Grammatik** mit Tabellen: Vokalharmonie, „sein“, Fragen, Possessiv, alle Fälle, "
          "Präsens, Vergangenheit, Zukunft, Imperativ, können, müssen, wollen …",
          f"- **{quiz} Übungsaufgaben** mit Lösung, Hörverstehen und ein **Abschlusstest**", ""]
    r += ["## Video", ""]
    if kap and kap.get("parts"):
        r += ["Wegen der Dateigrößen-Grenze von GitHub (100 MB) liegt der Kurs hier in **Teilen** "
              "(`output/teile/`). Jeder Teil hat eigene Kapitelmarken (z. B. in VLC: *Wiedergabe → Kapitel*).", ""]
        r += ["| Teil | Lektionen | Länge | Datei |", "|---|---|---|---|"]
        for name, a, b, t, size in kap["parts"]:
            r.append(f"| {name[4:6].lstrip('0')} | {a}–{b} | {fmt(t)} | [`{name}`](output/teile/{name}) "
                     f"({size / 1e6:.0f} MB) |")
        r += ["", f"Das Gesamtvideo (`output/{mv.FULL_NAME}`, {fmt(kap['total'])}) erzeugt `python make_video.py` "
                  "lokal; es ist zu groß für das Repository.", ""]
    r += ["## So lernst du mit dem Video", "",
          "1. **Hör zu:** Jedes türkische Wort hörst du zweimal – normal und langsam.",
          "2. **Sprich nach:** Wenn unten „Jetzt du!“ steht, sprich laut nach. Der rote Balken zeigt die Zeit.",
          "3. **Übe:** Nach jeder Lektion kommen Übungen. Sag die Antwort laut, bevor die Lösung erscheint.",
          "4. **Pausiere** jederzeit und **wiederhole** schwierige Stellen – die Kapitelmarken helfen beim Springen.",
          "", "Die Aussprachehilfe unter jedem Wort schreibt das Türkische so, wie man es auf Deutsch lesen würde "
                "(z. B. *teşekkürler* → te·schek·kür·ler, ß = stimmloses s, s = weiches s).", ""]
    r += ["## Inhalt", "", "| Nr. | Lektion | Das lernst du | Länge | Start |", "|---|---|---|---|---|"]
    start = 0.0
    for i, L in enumerate(lessons):
        goals = next((s.goals for s in L.slides if isinstance(s, kurs.LessonTitleSlide)), [])
        m = metas.get(i)
        ln = fmt(m["total"]) if m else "–"
        st = fmt(start) if m else "–"
        if m:
            start += m["total"]
        r.append(f"| {i} | **{md(L.de)}**<br>*{L.tr}* | {' · '.join(md(g) for g in goals)} | {ln} | {st} |")
    r += ["", "**Start** = Zeit im Gesamtvideo.", ""]
    r += ["## Zum Nachlesen", "",
          "- [**WORTLISTE.md**](WORTLISTE.md) – alle Wörter, Beispielsätze und Dialoge aller Lektionen",
          "- [**GRAMMATIK.md**](GRAMMATIK.md) – alle Grammatik-Erklärungen und Tabellen", ""]
    if kap:
        r += ["## Kapitelmarken (Gesamtvideo)", "", "<details><summary>alle Kapitel anzeigen</summary>", ""]
        r += [f"- `{fmt(st)}` {md(name)}" for st, name in kap["marks"]]
        r += ["", "</details>", ""]
    r += ["## Technik", "",
          "- `kurs.py` – Folien (Wortkarten, Tabellen, Dialoge, Übungen …), Statusleiste mit Countdown, "
          "schneller Renderer (Standbilder → ffmpeg/x264)",
          "- `lektionen/` – eine Datei pro Lektion mit allen Inhalten",
          "- `make_video.py` – rendert jede Lektion einzeln (parallel) und fügt Gesamtvideo und Teile mit "
          "Kapitelmarken zusammen",
          "- `docs.py` – erzeugt diese README, die Wortliste und die Grammatik-Übersicht",
          "- Stimmen: Piper TTS (*tr_TR-dfki*, *tr_TR-fahrettin*, *de_DE-thorsten*); die türkischen Aufnahmen "
          "wurden mit Whisper geprüft (`--verify`): von mehreren Aufnahmen bleibt die, die Whisper genau "
          "so versteht, wie sie geschrieben ist.", "",
          "```bash", "pip install -r ../requirements.txt", "python make_video.py --jobs 3       # alles rendern",
          "python make_video.py --only 12      # nur Lektion 12", "python make_video.py --preview --only 12",
          "python docs.py                      # README, WORTLISTE, GRAMMATIK", "```", ""]
    with open(os.path.join(HERE, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(r))

    # ---------------------------------------------------------------- WORTLISTE
    w = ["# Wortliste – Türkisch A1", "",
         "Alle Wörter, Beispielsätze und Dialoge des Kurses, nach Lektionen. "
         "Aussprache: so, wie man es auf Deutsch lesen würde (ß = stimmloses s, s = weiches s, "
         "ı = dumpfes i, ğ = langer Vokal).", ""]
    w += ["## Inhalt", ""] + [f"- [Lektion {i}: {plain(L.de)}](#lektion-{i})" for i, L in enumerate(lessons)] + [""]
    for i, L in enumerate(lessons):
        w += [f'<a id="lektion-{i}"></a>', f"## Lektion {i}: {md(L.de)} – *{L.tr}*", ""]
        topic, done_dialogs = None, set()
        for s in L.slides:
            if isinstance(s, kurs.VocabSlide):
                if s.topic != topic:
                    topic = s.topic
                    w += [f"### {md(topic)}", "", "| Deutsch | Türkisch | Aussprache | Tipp / Beispiel |",
                          "|---|---|---|---|"]
                for wd in s.words:
                    tip = md(wd.note) if wd.note else ""
                    if wd.ex:
                        tip = (tip + " · " if tip else "") + f"*{md(wd.ex)}* – {md(wd.ex_de or '')}"
                    w.append(f"| {md(wd.de)} | **{md(wd.tr)}** | {kurs.lautschrift(wd.tr)} | {tip} |")
                if s.page == s.pages:
                    w.append("")
            elif isinstance(s, kurs.SentencesSlide):
                if s.heading != topic:
                    topic = s.heading
                    w += [f"### {md(topic)}", "", "| Türkisch | Deutsch |", "|---|---|"]
                for tr_, de_ in s.pairs:
                    w.append(f"| **{md(tr_)}** | {md(de_)} |")
                w.append("")
            elif isinstance(s, kurs.DialogSlide):
                key = s.heading.replace(" – nur Türkisch", "")
                if key in done_dialogs and topic != key:
                    continue
                if any(st.state[0] == "p2" for st in s.steps):
                    continue
                if topic != key:
                    topic = key
                    done_dialogs.add(key)
                    w += [f"### {md(key)}", "", "| | Türkisch | Deutsch |", "|---|---|---|"]
                for sp, tr_, de_ in s.lines:
                    w.append(f"| {s.people[sp][0]} | **{md(tr_)}** | {md(de_)} |")
                w.append("")
        w.append("")
    with open(os.path.join(HERE, "WORTLISTE.md"), "w", encoding="utf-8") as f:
        f.write(re.sub(r"\n{3,}", "\n\n", "\n".join(w)))

    # ---------------------------------------------------------------- GRAMMATIK
    g = ["# Grammatik – Türkisch A1", "",
         "Alle Erklärungen und Tabellen aus dem Kurs. *Kursiv* = Türkisch, **fett** in Tabellen = Endung.", ""]
    g += ["## Inhalt", ""] + [f"- [Lektion {i}: {plain(L.de)}](#lektion-{i})" for i, L in enumerate(lessons)] + [""]
    for i, L in enumerate(lessons):
        g += [f'<a id="lektion-{i}"></a>', f"## Lektion {i}: {md(L.de)}", ""]
        for s in L.slides:
            if isinstance(s, kurs.ExplainSlide) and s.label not in ("Übung", "Dialog", "Hörverstehen"):
                if s.heading.startswith("Übungen") or s.heading in ("Abschlusstest", "Fragen zum Text"):
                    continue
                g += [f"### {md(s.heading)}", ""]
                for kind, show, _say in s.items:
                    if kind == "ex":
                        g.append(f"- *{md(plain(show))}* → {md(_say)}" if _say else f"- *{md(plain(show))}*")
                    elif kind == "big":
                        g.append(f"- **{md(show).replace('**', '')}**")
                    elif kind == "rule":
                        g.append(f"> {md(show)}")
                    else:
                        g.append(f"- {md(show)}")
                g.append("")
            elif isinstance(s, kurs.TableSlide):
                g += [f"### {md(s.heading)}", ""]
                if s.sub:
                    g += [f"*{md(s.sub)}*", ""]
                g.append("| " + " | ".join(md(h) or " " for h, _ in s.cols) + " |")
                g.append("|" + "---|" * len(s.cols))
                for row in s.rows:
                    cells = []
                    for j, c in enumerate(row):
                        c = md(c) if c else ""
                        cells.append(f"*{c}*" if s.cols[j][1] == "tr" and c and "**" not in c else c)
                    g.append("| " + " | ".join(cells) + " |")
                if s.note:
                    g += ["", f"> {md(s.note[0] if isinstance(s.note, tuple) else s.note)}"]
                g.append("")
    with open(os.path.join(HERE, "GRAMMATIK.md"), "w", encoding="utf-8") as f:
        f.write(re.sub(r"\n{3,}", "\n\n", "\n".join(g)))
    print(f"README.md, WORTLISTE.md, GRAMMATIK.md geschrieben – {len(vocab)} Wörter, {len(sents)} Sätze, "
          f"{dlines} Dialogzeilen, {quiz} Übungen")


if __name__ == "__main__":
    main()
