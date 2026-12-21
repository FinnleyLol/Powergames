"""Die Lektionen des A1-Kurses (Reihenfolge = Reihenfolge im Video)."""

LESSONS = [
    "l00_einfuehrung",
    "l01_alphabet",
    "l02_vokalharmonie",
    "l03_begruessung",
    "l04_vorstellen",
    "l05_zahlen",
    "l06_fragen",
    "l07_beschreiben",
    "l08_familie",
    "l09_var_yok",
    "l10_wohnen",
    "l11_zeit",
    "l12_praesens",
    "l13_unterwegs",
    "l14_essen",
    "l15_einkaufen",
    "l16_gesundheit",
    "l17_wetter",
    "l18_alltag",
    "l19_vergangenheit",
    "l20_zukunft",
    "l21_imperativ",
    "l22_verbinden",
    "l23_abschluss",
]

# Abkürzungen für Übungen: (art, anweisung, aufgabe, lösung, extras)
TR = "Wie sagt man das auf Türkisch?"
DE = "Hör zu: Was bedeutet das?"
FILL = "Ergänze die Lücke:"
NUM = "Sag die Zahl auf Türkisch:"
CLOCK = "Wie spät ist es? Sag die Uhrzeit auf Türkisch:"


def tr(prompt, answer, explain=None, instr=TR, **kw):
    return ("tr", instr, prompt, answer, dict(explain=explain, **kw) if explain else kw)


def de(prompt, answer, explain=None, instr=DE, **kw):
    return ("de", instr, prompt, answer, dict(explain=explain, **kw) if explain else kw)


def fill(prompt, answer, explain=None, instr=FILL, **kw):
    return ("fill", instr, prompt, answer, dict(explain=explain, **kw) if explain else kw)


def mc(instr, prompt, options, correct, answer=None, explain=None, **kw):
    ans = answer if answer is not None else options[correct]
    extra = dict(options=options, correct=correct, **kw)
    if explain:
        extra["explain"] = explain
    return ("mc", instr, prompt, ans, extra)
