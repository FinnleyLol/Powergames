"""
Datenmodell für das Drehbuch: Folien (Slide) mit Schritten (step).

Jeder Schritt hat einen Bildzustand (welche Elemente sichtbar sind, welches hervorgehoben ist …) und einen
Sprechtext mit kleiner Auszeichnung:

    Türkischer Text            → türkische Stimme (Erklärung)
    {Wo wohnen Sie?}           → deutsche Männerstimme
    {f:Ich wohne in Köln.}     → deutsche Frauenstimme
    {s:…} / {fs:…}             → dasselbe, langsam
    [rep] / [rep:4]            → Pause zum Nachsprechen (Länge automatisch oder in Sekunden)
    [think:8]                  → „Jetzt du!“-Pause mit Countdown (Übungen)
    [speak:45]                 → längere Sprechpause (freies Sprechen)
    [p:1.5]                    → stille Pause
    [ding] [pop] [chord]       → Geräusch

[rep], [think] und [speak] teilen den Schritt: die Pause bekommt ein eigenes Bild (gleicher Zustand +
Statusleiste mit ablaufendem Balken).
"""
from __future__ import annotations

import re

TOKEN = re.compile(r"\{(fs:|f:|s:)?(.*?)\}|\[(rep|think|speak|p|ding|pop|chord)(?::([\d.]+))?\]", re.S)


def parse(text: str):
    """Sprechtext → Liste von Teilen: ('tr', text) · ('de', voice, slow, text) · ('pause', s) · ('sfx', name)
    · ('timer', mode, seconds|None)."""
    out, pos = [], 0
    for m in TOKEN.finditer(text):
        tr = text[pos:m.start()].strip()
        if tr:
            out.append(("tr", tr))
        pos = m.end()
        if m.group(3) is None:
            flag = m.group(1) or ""
            out.append(("de", "f" if flag.startswith("f") else "m", "s" in flag, m.group(2).strip()))
        else:
            kind, arg = m.group(3), m.group(4)
            if kind in ("rep", "think", "speak"):
                out.append(("timer", kind, float(arg) if arg else None))
            elif kind == "p":
                out.append(("pause", float(arg or 1)))
            else:
                out.append(("sfx", kind))
    tr = text[pos:].strip()
    if tr:
        out.append(("tr", tr))
    return out


class Slide:
    """Eine Folie. layout + Daten gehen an slides.html; step() hängt Schritte an.

    Zustand: vis = sichtbare Element-IDs (wachsen mit show=…), hl = hervorgehobenes Element,
    weitere Schlüssel (sol, para, band, …) bleiben gesetzt, bis sie überschrieben werden."""

    def __init__(self, layout: str, chapter: str | None = None, **data):
        self.layout = layout
        self.chapter = chapter  # Kapitelmarke im Video beginnt mit dieser Folie
        self.data = {"layout": layout, **data}
        self.steps = []
        self._vis: list = []
        self._state: dict = {}

    def step(self, say: str = "", show=(), hl=None, hide=(), **state):
        if isinstance(show, str):
            show = (show,)
        if isinstance(hide, str):
            hide = (hide,)
        for s in show:
            if s not in self._vis:
                self._vis.append(s)
        for s in hide:
            if s in self._vis:
                self._vis.remove(s)
        self._state.update(state)
        st = {**{k: v for k, v in self._state.items() if v is not None}, "vis": list(self._vis), "hl": hl}
        self.steps.append({"state": st, "say": say})
        return self

    def all(self, say: str = "", **state):
        """Schritt mit allen Elementen sichtbar."""
        st = {**self._state, **state}
        self._state = st
        self.steps.append({"state": {**{k: v for k, v in st.items() if v is not None}, "vis": "all", "hl": None},
                           "say": say})
        return self
