"""
Folien-Engine für lange Lernvideos (A1-Komplettkurs Türkisch).

Anders als die kurzen Wortkarten-Videos (lernvideo/engine.py rendert jedes Bild einzeln mit Animation)
besteht ein langes Video hier aus Folien mit Schritten: Jeder Schritt ist ein Standbild plus Ton
(deutsche Erklärung, türkische Aussprache, Pausen zum Nachsprechen mit Countdown). Das ist schnell
genug für mehrere Stunden Video. Stimmen, Schrift, Twemoji und Audio-Helfer kommen aus lernvideo/engine.py.

Markup in Texten:
  «…»   Türkisch (rot, fett; gesprochen von der türkischen Stimme)
  […]   hervorgehobene Endung (grün-blau), z. B. «ev[de]»
  **…** fett (nur Anzeige)
  →     Pfeil (wird gezeichnet)
"""
from __future__ import annotations

import io
import json
import math
import os
import re
import subprocess
import sys
import time
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
if REPO not in sys.path:
    sys.path.insert(0, REPO)

from lernvideo import engine as E  # noqa: E402
from lernvideo.engine import (FPS, GREEN, H, INK, LINE, MUTED, NOTE_BG, RED, RED_SOFT, SR, TEAL, WHITE, W,  # noqa: E402
                              box, put, put_center)

VOICE_TR2 = "tr_TR-fahrettin-medium"
TR_SPEED, TR_SLOW, DE_SPEED = 1.08, 1.38, 1.04
TR2_FACTOR = 1.12  # die zweite Stimme spricht von sich aus schneller

TEAL_SOFT = (222, 242, 238)
GREEN_SOFT = (226, 246, 233)
GOLD = (236, 160, 30)
PAPER = (255, 253, 249)

X0, X1 = 110, 1810          # linker / rechter Rand
TOP, BOTTOM = 172, 930      # Inhaltsbereich
STATUS_CY = 998

# --------------------------------------------------------------------------------------
# Text-Helfer
# --------------------------------------------------------------------------------------
TR_VOW = "aeıioöuüâîû"
LAUT_MAP = {"c": "dsch", "ç": "tsch", "ş": "sch", "y": "j", "v": "w", "z": "s", "s": "ß", "j": "sch",
            "â": "a", "î": "i", "û": "u", "q": "k", "w": "w", "x": "ks"}


def tr_lower(s: str) -> str:
    return s.replace("I", "ı").replace("İ", "i").lower()


def syllables(word: str) -> list:
    """Türkische Silbentrennung: vor einem Vokal beginnt eine Silbe mit (höchstens) einem Konsonanten."""
    vi = [i for i, c in enumerate(word) if c in TR_VOW]
    if len(vi) < 2:
        return [word]
    cuts = []
    for k in range(1, len(vi)):
        v = vi[k]
        b = v if word[v - 1] in TR_VOW else v - 1
        cuts.append(max(b, vi[k - 1] + 1))
    parts, prev = [], 0
    for c in cuts:
        parts.append(word[prev:c])
        prev = c
    parts.append(word[prev:])
    return parts


def _laut_syl(s: str, nxt: str) -> str:
    out = ""
    for i, ch in enumerate(s):
        if ch == "ğ":  # weiches g: verlängert den Vokal davor, zwischen Vokalen fast stumm
            prev = out[-1] if out else ""
            after = s[i + 1] if i + 1 < len(s) else (nxt[:1] if nxt else "")
            if prev and prev in "aeıioöuü" and (after == "" or after not in TR_VOW):
                out += prev
            continue
        out += LAUT_MAP.get(ch, ch)
    return out


def lautschrift(text: str) -> str:
    """Aussprache in deutscher Schreibweise mit Silbenpunkten: „Teşekkürler“ → „te·schek·kür·ler“."""
    words = re.findall(r"[A-Za-zÇĞİÖŞÜÂÎÛçğıöşüâîû']+", text)
    res = []
    for w in words:
        w = tr_lower(w).replace("'", "")
        sy = syllables(w)
        res.append("·".join(_laut_syl(s, sy[i + 1] if i + 1 < len(sy) else "") for i, s in enumerate(sy)))
    return " ".join(res)


def split_lang(s: str) -> list:
    """„Hallo heißt «Merhaba».“ → [("de", "Hallo heißt"), ("tr", "Merhaba"), ("de", ".")]"""
    out, pos = [], 0
    for m in re.finditer(r"«(.*?)»", s):
        if m.start() > pos:
            out.append(("de", s[pos:m.start()]))
        out.append(("tr", m.group(1)))
        pos = m.end()
    if pos < len(s):
        out.append(("de", s[pos:]))
    return out


def strip_markup(s: str) -> str:
    return s.replace("«", "").replace("»", "").replace("[", "").replace("]", "").replace("**", "")


DE_REPL = [("A1", "A eins"), ("A2", "A zwei"), ("z. B.", "zum Beispiel"), ("z.B.", "zum Beispiel"),
           ("d. h.", "das heißt"), ("usw.", "und so weiter"), ("ca.", "circa"), ("Nr.", "Nummer"),
           ("&", " und "), ("→", ","), ("–", ","), ("·", ","), ("…", ","), ("„", ""), ("“", ""), ("‚", ""),
           ("‘", ""), ("(", ","), (")", ","), ("/", " oder "), ("=", " ist "), ("+", " plus "), (":", ".")]


def clean_de(s: str) -> str:
    s = strip_markup(s)
    for a, b in DE_REPL:
        s = s.replace(a, b)
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"\s*,\s*([,.!?])", r"\1", s)
    s = re.sub(r"^[\s,.;]+", "", s).strip()
    if not re.search(r"[A-Za-zÄÖÜäöüß0-9]", s):
        return ""
    return s


def clean_tr(s: str) -> str:
    s = strip_markup(s)
    s = s.replace("___", " ").replace("…", " ").replace("·", ",").replace("/", ",").replace("→", ",")
    s = s.replace("–", ",").replace("(", ",").replace(")", ",").replace("„", "").replace("“", "")
    s = s.replace("’", "'")
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"\s*,\s*([,.!?])", r"\1", s)
    s = re.sub(r"^[\s,.;]+", "", s).strip(" ,;")
    if not re.search(r"[A-Za-zÇĞİÖŞÜçğıöşüâîû0-9]", s):
        return ""
    return s


# Aussprache-Korrekturen: Text → Lautschrift „[[…]]“ (IPA wie espeak) oder andere Schreibweise.
# Gilt, wenn die ganze Äußerung genau so lautet (ohne Satzzeichen am Ende).
PRON: dict = {
    "Perşembe": "[[peɾɾʃembˈe]]", "perşembe": "[[peɾɾʃembˈe]]",
    "Ekim": "[[ˈekimm]]", "ağaç": "[[aːˈatʃ]]", "deniz": "[[denˈɪz]]", "yıldız": "[[jɯɫdˈɯz]]",
    "tuz": "[[tˈuːz.]]", "on üç": "[[ˈɔnn ˈøtʃ]]", "on yedi": "[[ˈɔnn jedˈɪ]]",
}


# --------------------------------------------------------------------------------------
# Stimmen
# --------------------------------------------------------------------------------------
class Verifier16(E.Verifier):
    """Wie engine.Verifier, aber das Audio wird selbst auf 16 kHz umgerechnet (keine Log-Flut)."""

    def check(self, text, audio):
        pad = np.zeros(int(0.4 * SR), np.float32)
        if self.carrier is not None and len(E.tr_words(text)) == 1:
            audio = np.concatenate([self.carrier, np.zeros(int(0.12 * SR), np.float32), E.trim(audio)])
            text = "Bu bir " + text
        a = np.concatenate([pad, audio, pad, pad])
        n16 = int(len(a) * 16000 / SR)
        a16 = np.interp(np.linspace(0, len(a) - 1, n16), np.arange(len(a)), a).astype(np.float32)
        s = self.rec.create_stream()
        s.accept_waveform(16000, a16)
        self.rec.decode_stream(s)
        heard = s.result.text.strip()
        want, got = E.tr_words(text), E.tr_words(heard)
        import difflib
        ratio = difflib.SequenceMatcher(None, " ".join(want), " ".join(got)).ratio()
        return want == got, ratio, heard


class TrVoice(E.Voice):
    """espeak schreibt türkisches e oft als offenes „æ“ und ö als „œ“. Die Stimmen machen daraus manchmal
    a bzw. o („öğrenci“ klingt dann wie „oranci“). Bei der Prüfung wird darum abwechselnd auch die
    Lautschrift mit e und ø versucht – es bleibt die Aufnahme, die Whisper am besten versteht."""

    FIX = {"æ": "e", "œ": "ø"}

    def variants(self, text):
        if text.startswith("[["):
            return [text]
        sents = ["".join(p) for p in self.voice.phonemize(text)]
        alt = ["".join(self.FIX.get(c, c) for c in p) for p in sents]
        return [text, "[[" + "]][[".join(alt) + "]]"] if alt != sents else [text]


class Speech:
    def __init__(self, cache, verify=False, takes=4):
        ver = Verifier16(cache) if verify else None
        self.tr_voices = {"tr": TrVoice(E.VOICE_TR, cache, ver, takes),
                          "tr2": TrVoice(VOICE_TR2, cache, ver, takes)}
        self.de_voice = E.Voice(E.VOICE_DE, cache)
        self.log = []  # (sprache, text) aller Äußerungen

    def TR(self, text, slow=False, v="tr"):
        clean = clean_tr(text)
        if not clean:
            return None
        key = clean.rstrip(".!?")
        say = PRON.get(key) or PRON.get(clean)
        if say is None:
            say = clean if clean[-1] in ".!?" else clean + "."
        scale = (TR_SLOW if slow else TR_SPEED) * (TR2_FACTOR if v == "tr2" else 1.0)
        self.log.append(("tr", clean))
        return self.tr_voices[v].say(say, round(scale, 3), expect=clean)

    def DE(self, text):
        clean = clean_de(text)
        if not clean:
            return None
        self.log.append(("de", clean))
        return self.de_voice.say(clean, DE_SPEED)

    def mix(self, s, v="tr", gap=0.14):
        """Gemischter Text (Deutsch mit «Türkisch») → ein Audio-Clip."""
        parts = []
        for lang, txt in split_lang(s):
            clip = self.TR(txt, v=v) if lang == "tr" else self.DE(txt)
            if clip is not None:
                parts.append(clip)
        if not parts:
            return None
        out = [parts[0]]
        for p in parts[1:]:
            out += [np.zeros(int(gap * SR), np.float32), p]
        return np.concatenate(out)


def alen(a) -> float:
    return 0.0 if a is None else len(a) / SR


# --------------------------------------------------------------------------------------
# Grafik
# --------------------------------------------------------------------------------------
def emoji_code(ch: str) -> str:
    cps = [ord(c) for c in ch]
    if 0x200D not in cps:
        cps = [c for c in cps if c != 0xFE0F]
    return "-".join(f"{c:x}" for c in cps)


class KGfx(E.Gfx):
    missing: set = set()

    def _background(self):
        top, bot = np.array((255, 249, 241)), np.array((253, 236, 220))
        g = np.linspace(0, 1, H)[:, None, None]
        arr = (top[None, None, :] * (1 - g) + bot[None, None, :] * g)
        arr = np.repeat(arr, W, axis=1).astype(np.uint8)
        bg = Image.fromarray(arr, "RGB").convert("RGBA")
        blobs = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(blobs)
        for (x, y, r, c) in [(1780, 110, 280, (255, 190, 170, 60)), (90, 1010, 320, (170, 225, 215, 60)),
                             (1640, 1000, 220, (255, 215, 150, 55)), (160, 70, 170, (255, 200, 200, 45))]:
            d.ellipse([x - r, y - r, x + r, y + r], fill=c)
        bg = Image.alpha_composite(bg, blobs.filter(ImageFilter.GaussianBlur(80)))
        return bg.convert("RGB")

    def emo(self, ch, size):
        """Emoji als Zeichen („🍎“) oder Code; None, wenn es kein Bild dafür gibt."""
        if not ch:
            return None
        code = ch if re.fullmatch(r"[0-9a-fx+&-]+", ch) else emoji_code(ch)
        parts = code.replace("&", "+").split("+")
        if any(p in self.missing for p in parts):
            return None
        try:
            return self.emoji(code, size)
        except Exception:  # noqa: BLE001
            self.missing.update(parts)
            return None


def fetch_emojis(cache, chars):
    ok = 0
    for ch in sorted(set(c for c in chars if c)):
        code = emoji_code(ch)
        path = os.path.join(cache, "emoji", code + ".svg")
        if os.path.exists(path):
            ok += 1
            continue
        try:
            E.download(E.TWEMOJI_URL.format(code), path)
            ok += 1
        except Exception:  # noqa: BLE001
            print(f"  ! kein Twemoji für {ch!r} ({code})")
    return ok


# ------------------------------- Rich Text --------------------------------------------
STY = {"de": ("Medium", INK), "mut": ("Medium", MUTED), "b": ("Bold", INK), "sb": ("SemiBold", INK),
       "tr": ("Bold", RED), "hl": ("Bold", TEAL), "w": ("SemiBold", WHITE), "wb": ("Bold", WHITE),
       "trk": ("Bold", INK), "teal": ("SemiBold", TEAL), "green": ("Bold", GREEN)}
RICH_RE = re.compile(r"«|»|\[|\]|\*\*")


def parse_rich(text: str, base: str = "de", tr_style: str = "tr"):
    runs, tr, hl, bold, pos = [], False, False, False, 0

    def style():
        if hl:
            return "hl"
        if tr:
            return tr_style
        if bold:
            return "wb" if base in ("w", "wb") else "b"
        return base

    for m in RICH_RE.finditer(text):
        if m.start() > pos:
            runs.append((text[pos:m.start()], style()))
        tok = m.group()
        if tok == "«":
            tr = True
        elif tok == "»":
            tr = False
        elif tok == "[":
            hl = True
        elif tok == "]":
            hl = False
        else:
            bold = not bold
        pos = m.end()
    if pos < len(text):
        runs.append((text[pos:], style()))
    words, cur = [], []
    for t, st in runs:
        for i, p in enumerate(t.split(" ")):
            if i > 0:
                if cur:
                    words.append(cur)
                cur = []
            if p:
                for j, q in enumerate(p.split("→")):
                    if j:
                        cur.append(("→", st))
                    if q:
                        cur.append((q, st))
    if cur:
        words.append(cur)
    return words


class Rich:
    """Mehrzeiliger Text mit gemischten Stilen. .img = RGBA-Bild, .w/.h = Größe ohne Rand."""

    def __init__(self, g, text, size, max_w=None, base="de", align="left", lh=1.3, tr_style="tr", colors=None):
        self.size = size
        words = parse_rich(text, base, tr_style)
        sp = g.font("Medium", size).getlength(" ")

        def rw(t, st):
            return size * 0.95 if t == "→" else g.font(STY[st][0], size).getlength(t)

        def ww(word):
            return sum(rw(t, st) for t, st in word)

        lines, cur, curw = [], [], 0.0
        for wd in words:
            wl = ww(wd)
            if cur and max_w and curw + sp + wl > max_w:
                lines.append((cur, curw))
                cur, curw = [wd], wl
            else:
                curw = wl if not cur else curw + sp + wl
                cur.append(wd)
        if cur:
            lines.append((cur, curw))
        if not lines:
            lines = [([], 0.0)]
        f = g.font("Bold", size)
        asc, desc = f.getmetrics()
        lhp = int(size * lh)
        self.w = int(max(lw for _, lw in lines)) + 2
        self.h = asc + desc + lhp * (len(lines) - 1)
        self.nlines = len(lines)
        pad = 10
        self.pad = pad
        im = Image.new("RGBA", (self.w + 2 * pad, self.h + 2 * pad), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        for li, (ws, lw) in enumerate(lines):
            x = pad + (0 if align == "left" else (self.w - lw) / 2 if align == "center" else self.w - lw)
            y = pad + asc + li * lhp
            for wi, wd in enumerate(ws):
                if wi:
                    x += sp
                for t, st in wd:
                    wt, col = STY[st]
                    if colors and st in colors:
                        col = colors[st]
                    if t == "→":
                        s = size
                        yy = y - s * 0.30
                        th = max(2.0, s * 0.085)
                        x1, x2, hl_, hh = x + s * 0.1, x + s * 0.85, s * 0.30, s * 0.22
                        d.rectangle([x1, yy - th / 2, x2 - hl_ * 0.6, yy + th / 2], fill=col)
                        d.polygon([(x2 - hl_, yy - hh), (x2, yy), (x2 - hl_, yy + hh)], fill=col)
                    else:
                        d.text((x, y), t, font=g.font(wt, size), fill=col, anchor="ls")
                    x += rw(t, st)
        self.img = im
        self.asc = asc

    def draw(self, frame, x, y, align="left"):
        """x, y = linke obere Ecke des Textes (align=center: x = Mitte)."""
        if align == "center":
            x -= self.w / 2
        elif align == "right":
            x -= self.w
        frame.paste(self.img, (int(x - self.pad), int(y - self.pad)), self.img)


def fit_rich(g, text, size, max_w, min_size=24, base="de", align="left", max_lines=1, **kw):
    """Größte Schrift ≤ size, bei der der Text in max_lines Zeilen passt."""
    s = size
    while True:
        r = Rich(g, text, s, max_w if max_lines > 1 else None, base, align, **kw)
        if (r.nlines <= max_lines and r.w <= max_w) or s <= min_size:
            if r.w > max_w or r.nlines > max_lines:
                r = Rich(g, text, s, max_w, base, align, **kw)
            return r
        s -= 2


def rbox(frame, x, y, w, h, r=28, fill=WHITE, outline=None, ow=0, shadow=True, blur=16, alpha=40, dy=7):
    im, pad = box(int(w), int(h), r, fill, shadow=shadow, outline=outline, ow=ow, blur=blur, sh_alpha=alpha, sh_dy=dy)
    frame.paste(im, (int(x - pad), int(y - pad)), im)


# --------------------------------------------------------------------------------------
# Kopfzeile und Statusleiste
# --------------------------------------------------------------------------------------
STATUS = {
    "de": ("👂", "Hör zu", False),
    "tr": ("👂", "Hör genau hin – Türkisch", False),
    "slow": ("🐌", "Noch einmal – langsam", False),
    "speak": ("🗣", "Jetzt du! Sprich laut nach", True),
    "think": ("🤔", "Denk nach – sag die Antwort laut!", True),
    "answer": ("✅", "Lösung – sprich nach!", False),
    "listen": ("🎧", "Nur zuhören – verstehst du alles?", False),
    "read": ("👀", "Lies mit", False),
    "role": ("🎭", "Du bist dran – sprich die Rolle!", True),
}


class StatusBar:
    def __init__(self, g):
        self.w, self.h = 900, 80
        self.imgs = {}
        for k, (icon, label, hot) in STATUS.items():
            im, pad = box(self.w, self.h, 40, RED if hot else WHITE, blur=14, sh_alpha=45, sh_dy=6)
            e = g.emo(icon, 50)
            if e is not None:
                put_center(im, e, pad + 58, pad + self.h / 2)
            t = E.text_layer(g, [(label, "SemiBold", 34, WHITE if hot else INK)])
            put(im, t, pad + 104, pad + self.h / 2 - t.baseline + 12)
            self.imgs[k] = (im, pad)
        self.x0 = W // 2 - self.w // 2
        self.y0 = STATUS_CY - self.h // 2
        # Countdown-Balken (gerade Koordinaten wegen 4:2:0)
        self.bx0, self.bx1 = (self.x0 + 40) // 2 * 2, (self.x0 + self.w - 40) // 2 * 2
        self.by0 = (self.y0 + self.h + 14) // 2 * 2
        self.by1 = self.by0 + 10

    def draw(self, frame, state, countdown=False):
        if state is None:
            return
        im, pad = self.imgs[state]
        frame.paste(im, (self.x0 - pad, self.y0 - pad), im)
        if countdown:
            ImageDraw.Draw(frame).rectangle([self.bx0, self.by0, self.bx1 - 1, self.by1 - 1], fill=LINE)


# --------------------------------------------------------------------------------------
# Schritte und Folien
# --------------------------------------------------------------------------------------
class Step:
    __slots__ = ("slide", "state", "clips", "dur", "pause_at", "pause", "status", "t0")

    def __init__(self, slide, state, clips, dur, pause_at, pause, status):
        self.slide, self.state, self.clips, self.dur = slide, state, clips, dur
        self.pause_at, self.pause, self.status = pause_at, pause, status
        self.t0 = 0.0


def speak_pause(clip, lo=1.8, hi=6.0, k=1.15, base=0.7):
    return max(lo, min(hi, base + k * alen(clip)))


class Slide:
    label = ""

    def __init__(self, L, label=None):
        self.L, self.K, self.g = L, L.K, L.K.g
        self.label = label if label is not None else (L.label or self.label)
        self.steps = []
        self._last = (None, None)
        L.slides.append(self)

    def add(self, state, audio=(), status=None, pause=0.0, tail=0.3, gap=0.22, lead=0.0):
        clips, t, last_clip = [], lead, False
        for a in audio:
            if a is None:
                continue
            if isinstance(a, (int, float)):
                t += a
                last_clip = False
                continue
            if isinstance(a, tuple) and a[0] == "sfx":
                clips.append((t, self.K.sfx[a[1]]))
                continue
            clips.append((t, a))
            t += alen(a) + gap
            last_clip = True
        if last_clip:
            t -= gap
        self.steps.append(Step(self, state, clips, t + pause + tail, t, pause, status))

    def image(self, state):
        if self._last[0] != state:
            im = self.K.g.bg.copy()
            self.draw(im, state)
            self._last = (state, im)
        return self._last[1]

    def draw(self, frame, state):  # pragma: no cover - überschrieben
        raise NotImplementedError

    # kleine Helfer
    def title(self, frame, text, y=212, size=58, base="b"):
        r = fit_rich(self.g, text, size, X1 - X0 - 40, base=base, align="center")
        r.draw(frame, W / 2, y - r.asc * 0.62, align="center")


# ------------------------------- Titel-Folien -----------------------------------------
class CourseTitleSlide(Slide):
    def __init__(self, L, title, sub, chips, say):
        super().__init__(L, label="")
        self.t, self.sub, self.chips = title, sub, chips
        K = self.K
        self.add(0, [0.4, ("sfx", "chord"), 0.6] + [K.sp.mix(s) for s in say], tail=0.8, gap=0.45)

    def draw(self, f, state):
        g = self.g
        for (e, x, y, s) in [("🇩🇪", 300, 260, 150), ("🇹🇷", 1620, 260, 150), ("🗣", 330, 960, 110),
                             ("📚", 1590, 960, 110), ("🎧", 560, 190, 90), ("✍", 1360, 190, 90)]:
            im = g.emo(e, s)
            if im is not None:
                put_center(f, im, x, y)
        r = fit_rich(g, self.t, 150, 1300, base="tr", align="center")
        r.draw(f, W / 2, 330, align="center")
        r2 = fit_rich(g, self.sub, 58, 1400, base="sb", align="center", max_lines=2)
        r2.draw(f, W / 2, 330 + r.h + 40, align="center")
        # Chips
        y = 760
        chips = [Rich(g, c, 38, base="sb") for c in self.chips]
        tw = sum(c.w + 80 for c in chips) + 30 * (len(chips) - 1)
        x = W / 2 - tw / 2
        for c in chips:
            rbox(f, x, y, c.w + 80, 84, r=42)
            c.draw(f, x + 40, y + 42 - c.asc * 0.62)
            x += c.w + 80 + 30


class LessonTitleSlide(Slide):
    def __init__(self, L, goals, say):
        super().__init__(L, label="")
        self.goals = goals
        K = self.K
        intro = f"Lektion {L.num}. «{L.tr}». {L.de}." if L.num else f"«{L.tr}». {L.de}."
        self.add(0, [0.3, ("sfx", "chord"), 0.5, K.sp.mix(intro)], tail=0.5)
        for i in range(len(goals) + 1):
            if i == 0:
                self.add(1, [K.sp.mix(say or "In dieser Lektion lernst du:")], tail=0.35)
            else:
                g_say = goals[i - 1][1] if isinstance(goals[i - 1], tuple) else goals[i - 1]
                self.add(1 + i, [K.sp.mix(g_say)], tail=0.35)
        self.add(len(goals) + 1, [], tail=0.6)

    def draw(self, f, state):
        g, L = self.g, self.L
        cx, cy, r = 430, 540, 230
        d = ImageDraw.Draw(f)
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).ellipse([cx - r, cy - r + 16, cx + r, cy + r + 16], fill=(120, 60, 20, 60))
        f.paste(sh.filter(ImageFilter.GaussianBlur(20)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED)
        if L.num:
            lab = Rich(g, "LEKTION", 44, base="w")
            lab.draw(f, cx, cy - 150, align="center")
            n = Rich(g, str(L.num), 210, base="wb")
            n.draw(f, cx, cy - 115, align="center")
        e = g.emo(L.icon, 170)
        if e is not None:
            d.ellipse([cx + 120, cy - r - 40, cx + 330, cy - r + 170], fill=WHITE, outline=LINE, width=4)
            put_center(f, e, cx + 225, cy - r + 65)
        x = 780
        t = fit_rich(g, L.tr, 104, X1 - x, base="tr")
        t.draw(f, x, 230)
        s = fit_rich(g, L.de, 60, X1 - x, base="sb", max_lines=2)
        s.draw(f, x, 230 + t.h + 24)
        y = 230 + t.h + 24 + s.h + 60
        if state >= 1 and self.goals:
            Rich(g, "Das lernst du:", 38, base="mut").draw(f, x, y)
            y += 70
            for i, gl in enumerate(self.goals):
                if state < 2 + i:
                    break
                text = gl[0] if isinstance(gl, tuple) else gl
                ic = g.emo("✅", 40)
                if ic is not None:
                    put_center(f, ic, x + 20, y + 24)
                rr = Rich(g, text, 38, X1 - x - 70)
                rr.draw(f, x + 64, y)
                y += rr.h + 22


class OverviewSlide(Slide):
    """Inhaltsverzeichnis: alle Lektionen in zwei Spalten."""

    def __init__(self, L, items, say):
        super().__init__(L, label="Inhalt")
        self.items = items  # (Nummer, Deutsch, Türkisch)
        self.add(0, [self.K.sp.mix(s) for s in say], gap=0.4, tail=0.8)

    def draw(self, f, state):
        g = self.g
        self.title(f, "Das lernst du in diesem Kurs", y=210)
        n = len(self.items)
        per = (n + 1) // 2
        rh = min(64, (BOTTOM - 280) // per)
        for i, (num, de, tr) in enumerate(self.items):
            col, row = divmod(i, per)
            x = X0 + 30 + col * 860
            y = 275 + row * rh
            d = ImageDraw.Draw(f)
            d.ellipse([x, y + 4, x + rh - 12, y + rh - 8], fill=RED)
            Rich(g, str(num), int(rh * 0.42), base="wb").draw(f, x + (rh - 12) / 2, y + rh * 0.2, align="center")
            fit_rich(g, f"**{de}** · «{tr}»", int(rh * 0.46), 760, tr_style="teal").draw(f, x + rh + 4, y + rh * 0.16)


# ------------------------------- Erklärung --------------------------------------------
class ExplainSlide(Slide):
    """Überschrift + Punkte, die nacheinander erscheinen.
    Punkte: "Text" | ("ex", tr, de) | ("rule", text[, say]) | ("big", text[, say]) | ("t", text, say)."""

    def __init__(self, L, heading, items, label=None, status=False):
        super().__init__(L, label)
        self.heading = heading
        self.items = [self._norm(it) for it in items]
        self.status = status
        self.lay = None
        K = self.K
        for i, it in enumerate(self.items):
            kind = it[0]
            if kind == "ex":
                tr_clip = K.sp.TR(it[1])
                de_clip = K.sp.DE(it[2]) if it[2] else None
                self.add(i + 1, [tr_clip, 0.15, de_clip], status="tr" if status else None, tail=0.45)
            else:
                self.add(i + 1, [K.sp.mix(it[2])], tail=0.4)
        if not self.items:
            self.add(0, [], tail=1.0)

    @staticmethod
    def _norm(it):
        if isinstance(it, str):
            return ("t", it, it)
        if it[0] in ("t", "rule", "big"):
            return (it[0], it[1], it[2] if len(it) > 2 else it[1])
        if it[0] == "ex":
            return ("ex", it[1], it[2] if len(it) > 2 else "")
        raise ValueError(it)

    def layout(self):
        g = self.g
        out, y = [], 300
        for kind, show, _ in self.items:
            if kind == "t":
                r = Rich(g, show, 40, 1540)
                out.append((kind, r, y))
                y += r.h + 30
            elif kind == "rule":
                r = Rich(g, show, 38, 1460)
                out.append((kind, r, y))
                y += r.h + 64
            elif kind == "big":
                r = fit_rich(g, show, 64, 1600, align="center", max_lines=2, tr_style="tr")
                out.append((kind, r, y + 10))
                y += r.h + 50
            elif kind == "ex":
                de = _
                r1 = fit_rich(g, f"«{show}»" if "«" not in show else show, 50, 1480, max_lines=2)
                r2 = Rich(g, de, 34, 1480, base="mut") if de else None
                hgt = r1.h + (r2.h + 14 if r2 else 0) + 44
                out.append((kind, (r1, r2, hgt), y))
                y += hgt + 24
        return out, y

    def draw(self, f, state):
        g = self.g
        self.title(f, self.heading, y=215)
        if self.lay is None:
            self.lay = self.layout()[0]
        for i, (kind, r, y) in enumerate(self.lay):
            if state < i + 1:
                break
            if kind == "t":
                ImageDraw.Draw(f).ellipse([150, y + 18, 168, y + 36], fill=RED)
                r.draw(f, 190, y)
            elif kind == "rule":
                rbox(f, 150, y - 22, 1620, r.h + 44, r=24, fill=NOTE_BG, shadow=False)
                ic = g.emo("💡", 44)
                if ic is not None:
                    put_center(f, ic, 200, y + 26)
                r.draw(f, 250, y)
            elif kind == "big":
                r.draw(f, W / 2, y, align="center")
            elif kind == "ex":
                r1, r2, hgt = r
                rbox(f, 150, y, 1620, hgt, r=26, fill=WHITE, blur=12, alpha=28, dy=5)
                ImageDraw.Draw(f).rounded_rectangle([150, y, 162, y + hgt], 6, fill=RED)
                r1.draw(f, 200, y + 22)
                if r2:
                    r2.draw(f, 200, y + 22 + r1.h + 14)


# ------------------------------- Wortschatz -------------------------------------------
class Word:
    """de darf „Anzeige|gesprochen“ sein, z. B. „20|zwanzig“."""
    __slots__ = ("de", "tr", "emo", "note", "ex", "ex_de", "de_say")

    def __init__(self, de, tr, emo=None, note=None, ex=None, ex_de=None):
        self.de, self.de_say = (de.split("|", 1) + [None])[:2] if "|" in de else (de, None)
        self.tr, self.emo, self.note, self.ex, self.ex_de = tr, emo, note, ex, ex_de


def as_word(t):
    if isinstance(t, Word):
        return t
    t = list(t) + [None] * (6 - len(t))
    return Word(*t[:6])


class VocabSlide(Slide):
    """Große Wortkarte links (Bild, Deutsch, Türkisch, Aussprache, Tipp) und Wortliste rechts."""
    label = "Wortschatz"

    def __init__(self, L, topic, words, page, pages, label=None, repeat=True):
        super().__init__(L, label)
        self.topic, self.words, self.page, self.pages = topic, words, page, pages
        K = self.K
        for i, w in enumerate(words):
            de_clip = K.sp.DE(w.de_say or w.de)
            tr_clip = K.sp.TR(w.tr)
            slow = K.sp.TR(w.tr, slow=True)
            self.add((i, 0), [de_clip], status="de", tail=0.25)
            self.add((i, 1), [tr_clip], status="tr", tail=0.3)
            self.add((i, 1), [slow], status="slow", tail=0.15)
            if repeat:
                self.add((i, 1), [], status="speak", pause=speak_pause(slow), tail=0.15)
            if w.ex:
                self.add((i, 2), [K.sp.TR(w.ex), 0.2, K.sp.DE(w.ex_de) if w.ex_de else None], status="tr", tail=0.5)
        self.add((len(words) - 1, 9), [], tail=0.3)

    def draw(self, f, state):
        g = self.g
        idx, st = state
        w = self.words[idx]
        # Karte links
        cx0, cy0, cw, ch = X0, TOP + 8, 1040, BOTTOM - TOP - 8
        rbox(f, cx0, cy0, cw, ch, r=40, fill=PAPER)
        mx = cx0 + cw / 2
        tag = Rich(g, self.topic, 30, base="teal")
        rbox(f, mx - tag.w / 2 - 26, cy0 + 26, tag.w + 52, 56, r=28, fill=TEAL_SOFT, shadow=False)
        tag.draw(f, mx, cy0 + 54 - tag.asc * 0.62, align="center")
        # Größen vorab bestimmen, damit nichts aus der Karte rutscht (Layout bleibt je Wort gleich)
        de = fit_rich(g, w.de, 52, cw - 100, base="mut", align="center", max_lines=2)
        tr = fit_rich(g, w.tr, 120, cw - 90, base="tr", align="center", max_lines=1, min_size=76)
        if tr.nlines > 1 or tr.w > cw - 90:
            tr = fit_rich(g, w.tr, 84, cw - 90, base="tr", align="center", max_lines=2, min_size=56)
        ls = Rich(g, "Aussprache:  " + lautschrift(w.tr), 34, base="teal")
        if ls.w > cw - 120:
            ls = fit_rich(g, "Aussprache:  " + lautschrift(w.tr), 34, cw - 120, base="teal", align="center",
                          max_lines=2)
        has_note = bool(w.ex or w.note)
        need = de.h + 34 + max(tr.h + 28 + ls.h + 30, 170) + (96 if has_note else 0)
        avail = ch - 30 - 105
        esz, estep = 200, 230
        if need + estep > avail:
            esz, estep = 150, 175
        if need + estep > avail:
            esz, estep = 110, 130
        e = g.emo(w.emo, esz) if w.emo and need + estep <= avail + 20 else None
        y = cy0 + 105
        if e is not None:
            put_center(f, e, mx, y + estep / 2 - 10)
            y += estep
        else:
            y += 40
        de.draw(f, mx, y, align="center")
        y += de.h + 34
        if st >= 1:
            tr.draw(f, mx, y, align="center")
            y += tr.h + 28
            ls.draw(f, mx, y, align="center")
            y += ls.h + 30
        else:
            d = ImageDraw.Draw(f)
            d.rounded_rectangle([mx - 160, y + 10, mx + 160, y + 120], 30, outline=LINE, width=5)
            q = Rich(g, "?", 80, base="mut")
            q.draw(f, mx, y + 6, align="center")
            y += 170
        note = None
        if st >= 2 and w.ex:
            note = f"«{w.ex}»" + (f"  →  {w.ex_de}" if w.ex_de else "")
        elif st >= 1 and w.note:
            note = w.note
        if note:
            rest = cy0 + ch - 30 - y
            r = fit_rich(g, note, 34, cw - 150, align="center", max_lines=3, min_size=24)
            bh = r.h + 36
            by = max(y, cy0 + ch - 30 - bh)
            if rest > 40:
                rbox(f, cx0 + 40, by, cw - 80, bh, r=22, fill=NOTE_BG, shadow=False)
                r.draw(f, mx, by + 18, align="center")
        # Liste rechts
        lx, lw = X0 + 1080, X1 - X0 - 1080
        rbox(f, lx, cy0, lw, ch, r=36, fill=WHITE, alpha=28)
        head = f"Wörter  {self.page}/{self.pages}" if self.pages > 1 else "Wörter"
        Rich(g, head, 30, base="mut").draw(f, lx + 36, cy0 + 26)
        n = len(self.words)
        rh = min(96, (ch - 100) / n)
        trs, des = int(min(36, rh * 0.40)), int(min(27, rh * 0.30))
        d = ImageDraw.Draw(f)
        for i, wd in enumerate(self.words):
            y0 = cy0 + 84 + i * rh
            if i == idx:
                d.rounded_rectangle([lx + 16, y0 + 2, lx + lw - 16, y0 + rh - 4], 18, fill=RED_SOFT)
                d.rounded_rectangle([lx + 16, y0 + 2, lx + 26, y0 + rh - 4], 5, fill=RED)
            done = i < idx or (i == idx and st >= 1)
            if done:
                fit_rich(g, wd.tr, trs, lw - 80, base="trk" if i != idx else "tr").draw(f, lx + 44, y0 + rh * 0.12)
                fit_rich(g, wd.de, des, lw - 80, base="mut").draw(f, lx + 44, y0 + rh * 0.12 + trs * 1.25)
            else:
                fit_rich(g, wd.de, des + 2, lw - 80, base="mut").draw(f, lx + 44, y0 + rh / 2 - des * 0.75)


class ReviewSlide(Slide):
    """Wiederholung: alle Wörter eines Themas im Raster, jedes wird noch einmal gesprochen."""
    label = "Wiederholung"

    def __init__(self, L, topic, words, label=None):
        super().__init__(L, label)
        self.topic, self.words = topic, words
        K = self.K
        self.add(-1, [K.sp.DE(f"Wiederholung: {topic}. Hör zu und sprich mit.")], status="de", tail=0.3)
        for i, w in enumerate(words):
            self.add(i, [K.sp.TR(w.tr)], status="tr", tail=0.55)
        self.add(len(words), [], tail=0.5)

    def draw(self, f, state):
        g = self.g
        self.title(f, f"Wiederholung: {self.topic}", y=210, size=52)
        n = len(self.words)
        cols = 2 if n <= 12 else 3
        rows = math.ceil(n / cols)
        cw = (X1 - X0) / cols
        rh = min(100, (BOTTOM - 270) / rows)
        d = ImageDraw.Draw(f)
        for i, w in enumerate(self.words):
            c, r = divmod(i, rows)
            x, y = X0 + c * cw, 270 + r * rh
            if i == state:
                d.rounded_rectangle([x + 6, y + 4, x + cw - 6, y + rh - 4], 20, fill=RED_SOFT)
            base = "tr" if i == state else "trk"
            size = int(min(40, rh * 0.42))
            txt = f"«{w.tr}»  ·  {w.de}"
            r = fit_rich(g, txt, size, cw - 60, tr_style=base, base="mut")
            if r.size < size * 0.8 and rh >= 80:  # zu lang für eine Zeile → zwei Zeilen
                r2 = fit_rich(g, txt, int(size * 0.8), cw - 60, tr_style=base, base="mut", max_lines=2, min_size=20)
                if r2.nlines <= 2 and r2.h <= rh - 8 and r2.size > r.size:
                    r2.draw(f, x + 30, y + rh / 2 - r2.h / 2)
                    continue
            r.draw(f, x + 30, y + rh / 2 - size * 0.72)


# ------------------------------- Tabelle ----------------------------------------------
class TableSlide(Slide):
    """Grammatik-Tabelle; Zeilen erscheinen nacheinander mit Ton.
    cols = [(Überschrift, stil)], stil "tr"/"de"/"b"; rows = [[zelle, …]]; says = gesprochener Text je Zeile."""
    label = "Grammatik"

    def __init__(self, L, heading, cols, rows, says=None, intro=None, note=None, label=None, repeat=False,
                 sub=None):
        super().__init__(L, label)
        self.heading, self.cols, self.rows, self.note, self.sub = heading, cols, rows, note, sub
        K = self.K
        if intro:
            self.add(0, [K.sp.mix(intro)], tail=0.35)
        for i, row in enumerate(rows):
            say = says[i] if says else " ".join(
                (f"«{strip_markup(c)}»" if cols[j][1] == "tr" else strip_markup(c)) for j, c in enumerate(row) if c)
            clip = K.sp.mix(say)
            has_tr = "«" in say
            self.add(i + 1, [clip], status="tr" if has_tr else None, tail=0.3)
            if repeat and has_tr:
                self.add(i + 1, [], status="speak", pause=speak_pause(clip, lo=1.6, hi=4.5, k=0.8), tail=0.1)
        if note:
            ntext, nsay = (note if isinstance(note, tuple) else (note, note))
            self.add(len(rows) + 1, [K.sp.mix(nsay)], tail=0.6)
        else:
            self.add(len(rows) + 1, [], tail=0.6)

    def draw(self, f, state):
        g = self.g
        self.title(f, self.heading, y=205, size=56)
        top = 262
        if self.sub:
            r = fit_rich(g, self.sub, 34, 1600, align="center", max_lines=2, base="mut")
            r.draw(f, W / 2, 255, align="center")
            top = 255 + r.h + 22
        nrows = len(self.rows) + 1
        note_h = 0
        if self.note:
            ntext = self.note[0] if isinstance(self.note, tuple) else self.note
            nr = Rich(g, ntext, 34, 1450)
            note_h = nr.h + 70
        avail = BOTTOM - top - note_h
        rh = max(50, min(92, avail / nrows))
        fs = int(rh * 0.44)
        widths = []
        for j, (hd, sty) in enumerate(self.cols):
            mw = Rich(g, hd, fs, base="w").w
            for row in self.rows:
                if j < len(row) and row[j]:
                    mw = max(mw, Rich(g, row[j], fs, base="trk" if sty == "tr" else sty).w)
            widths.append(mw + 70)
        tw = sum(widths)
        if tw < 1000:
            widths = [w_ * 1000 / tw for w_ in widths]
            tw = 1000
        if tw > X1 - X0:
            widths = [w_ * (X1 - X0) / tw for w_ in widths]
            tw = X1 - X0
        x0 = W / 2 - tw / 2
        rbox(f, x0, top, tw, rh * nrows, r=24, fill=WHITE, alpha=30)
        d = ImageDraw.Draw(f)
        d.rounded_rectangle([x0, top, x0 + tw, top + rh], 24, fill=RED)
        d.rectangle([x0, top + rh - 24, x0 + tw, top + rh], fill=RED)
        x = x0
        for j, (hd, sty) in enumerate(self.cols):
            r = fit_rich(g, hd, fs, widths[j] - 30, base="w", align="center")
            r.draw(f, x + widths[j] / 2, top + rh / 2 - r.asc * 0.62, align="center")
            x += widths[j]
        for i, row in enumerate(self.rows):
            y = top + rh * (i + 1)
            if i > 0:
                d.line([x0 + 20, y, x0 + tw - 20, y], fill=LINE, width=2)
            if state == i + 1:
                d.rounded_rectangle([x0 + 8, y + 4, x0 + tw - 8, y + rh - 4], 16, fill=RED_SOFT)
            if state < i + 1:
                continue
            x = x0
            for j, cell in enumerate(row):
                if cell:
                    sty = self.cols[j][1]
                    base = "trk" if sty == "tr" else sty
                    r = fit_rich(g, cell, fs, widths[j] - 30, base=base, align="center")
                    r.draw(f, x + widths[j] / 2, y + rh / 2 - r.asc * 0.62, align="center")
                x += widths[j]
        if self.note and state >= len(self.rows) + 1:
            ntext = self.note[0] if isinstance(self.note, tuple) else self.note
            nr = Rich(g, ntext, 34, 1450)
            ny = top + rh * nrows + 36
            rbox(f, W / 2 - 800, ny, 1600, nr.h + 36, r=22, fill=NOTE_BG, shadow=False)
            ic = g.emo("💡", 40)
            if ic is not None:
                put_center(f, ic, W / 2 - 750, ny + 18 + nr.asc * 0.55)
            nr.draw(f, W / 2 - 700, ny + 18)


# ------------------------------- Beispielsätze ----------------------------------------
class SentencesSlide(Slide):
    label = "Beispielsätze"

    def __init__(self, L, heading, pairs, label=None, repeat=True, slow=True):
        super().__init__(L, label)
        self.heading, self.pairs = heading, pairs
        K = self.K
        for i, (tr, de) in enumerate(pairs):
            c = K.sp.TR(tr)
            self.add((i, 0), [c], status="tr", tail=0.25)
            self.add((i, 1), [K.sp.mix(de)], status="de", tail=0.25)
            if slow:
                s = K.sp.TR(tr, slow=True)
                self.add((i, 1), [s], status="slow", tail=0.15)
            else:
                s = c
            if repeat:
                self.add((i, 1), [], status="speak", pause=speak_pause(s, lo=2.0, hi=7.0, k=0.95), tail=0.15)
        self.add((len(pairs), 0), [], tail=0.3)

    def draw(self, f, state):
        g = self.g
        idx, st = state
        self.title(f, self.heading, y=208, size=52)
        n = len(self.pairs)
        top, gap = 262, 22
        ch = min(230, (BOTTOM - top - gap * (n - 1)) / n)
        top = 262 + ((BOTTOM - 262) - (ch * n + gap * (n - 1))) / 2
        for i, (tr, de) in enumerate(self.pairs):
            if i > idx:
                break
            y = top + i * (ch + gap)
            cur = i == idx
            rbox(f, X0 + 40, y, X1 - X0 - 80, ch, r=28, fill=WHITE, outline=RED if cur else None,
                 ow=4 if cur else 0, alpha=30 if cur else 18)
            trs = fit_rich(g, tr, 50 if n <= 3 else 44, X1 - X0 - 200, base="trk", max_lines=2, min_size=30)
            show_de = (i < idx) or st >= 1
            des = fit_rich(g, de, 34, X1 - X0 - 200, base="mut", max_lines=2, min_size=24) if show_de else None
            hgt = trs.h + (des.h + 12 if des else 0)
            yy = y + ch / 2 - hgt / 2
            trs.draw(f, X0 + 100, yy)
            if des:
                des.draw(f, X0 + 100, yy + trs.h + 12)


# ------------------------------- Dialog -----------------------------------------------
class DialogSlide(Slide):
    label = "Dialog"

    def __init__(self, L, heading, lines, people, page_lines, second_pass=True, label=None, start=0):
        """people = {"A": ("Name", "Emoji", "tr"|"tr2")}; lines = [(sprecher, tr, de)] (nur diese Seite)."""
        super().__init__(L, label)
        self.heading, self.lines, self.people = heading, lines, people
        K = self.K
        self.clips = [K.sp.TR(tr, v=people[sp][2]) for sp, tr, de in lines]
        if second_pass == "only":
            for i in range(len(lines)):
                self.add(("p2", i), [self.clips[i]], status="listen", tail=0.45)
            return
        for i, (sp, tr, de) in enumerate(lines):
            self.add(("p1", i, 0), [self.clips[i]], status="tr", tail=0.3)
            self.add(("p1", i, 1), [K.sp.mix(de)], status="de", tail=0.45)

    def draw(self, f, state):
        g = self.g
        self.title(f, self.heading, y=205, size=50)
        mode, idx = state[0], state[1]
        shown_de = state[2] if mode == "p1" else 1
        y = 268
        for i, (sp, tr, de) in enumerate(self.lines):
            if mode == "p1" and i > idx:
                break
            name, emo, _v = self.people[sp]
            left = list(self.people).index(sp) % 2 == 0
            trr = Rich(g, tr, 40, 1080, base="trk")
            show = (i < idx) or (i == idx and shown_de)
            der = Rich(g, de, 29, 1080, base="mut") if show else None
            bw = max(trr.w, der.w if der else 0, 200) + 80
            bh = 50 + trr.h + (der.h + 10 if der else 0) + 26
            bx = 270 if left else X1 - 150 - bw
            cur = i == idx
            fill = WHITE if left else TEAL_SOFT
            rbox(f, bx, y, bw, bh, r=30, fill=fill, outline=RED if cur else None, ow=4 if cur else 0,
                 alpha=30, blur=12, dy=5)
            Rich(g, name, 26, base="tr" if left else "teal").draw(f, bx + 40, y + 16)
            trr.draw(f, bx + 40, y + 56)
            if der:
                der.draw(f, bx + 40, y + 56 + trr.h + 10)
            ax = 190 if left else X1 - 80
            d = ImageDraw.Draw(f)
            d.ellipse([ax - 58, y + 6, ax + 58, y + 122], fill=WHITE, outline=RED if left else TEAL, width=4)
            e = g.emo(emo, 82)
            if e is not None:
                put_center(f, e, ax, y + 64)
            y += max(bh, 130) + 18


def paginate_dialog(g, lines, avail=BOTTOM - 268):
    """Zeilen auf Seiten verteilen – so gleichmäßig wie möglich (keine Seite mit nur einer Zeile am Ende)."""
    hs = []
    for ln in lines:
        trr = Rich(g, ln[1], 40, 1080, base="trk")
        der = Rich(g, ln[2], 29, 1080, base="mut")
        hs.append(max(50 + trr.h + der.h + 10 + 26, 130) + 18)

    def split(limit):
        pages, cur, h = [], [], 0
        for ln, bh in zip(lines, hs):
            if cur and h + bh > limit:
                pages.append(cur)
                cur, h = [], 0
            cur.append(ln)
            h += bh
        if cur:
            pages.append(cur)
        return pages

    pages = split(avail)
    lo, hi = max(hs), avail  # kleinstes Seitenlimit mit gleich vielen Seiten suchen
    while hi - lo > 4:
        mid = (lo + hi) / 2
        if len(split(mid)) <= len(pages):
            hi = mid
        else:
            lo = mid
    return split(hi)


# ------------------------------- Übung / Quiz -----------------------------------------
class QuizSlide(Slide):
    """kind: "tr" (Deutsch → Türkisch), "de" (Türkisch → Deutsch, Hörverstehen), "fill" (Lücke),
    "mc" (Auswahl). answer_tr = gesprochene türkische Lösung."""
    label = "Übung"

    def __init__(self, L, num, total, instr, prompt, answer, kind="tr", options=None, correct=None,
                 explain=None, think=None, label=None, prompt_say=None, answer_say=None):
        super().__init__(L, label)
        self.num, self.total, self.instr, self.prompt, self.answer = num, total, instr, prompt, answer
        self.kind, self.options, self.correct, self.explain = kind, options, correct, explain
        K = self.K
        if kind == "fill" and "«" not in prompt:
            m = re.match(r"^(.*?)\s*(\([^()]*\))?\s*$", prompt)
            self.prompt = f"«{m.group(1)}»" + (f"   {m.group(2)}" if m.group(2) else "")
        a = [K.sp.mix(instr)]
        if prompt_say is not None:
            a.append(K.sp.mix(prompt_say))
        elif kind == "de":
            a.append(K.sp.TR(prompt))
        elif kind == "tr":
            a.append(K.sp.mix(prompt))
        elif kind == "mc":
            a.append(K.sp.mix(prompt) if prompt else None)
        if options and kind == "mc":
            for i, opt in enumerate(options):
                a += [K.sp.DE("ABCD"[i] + ":"), K.sp.mix(opt)]
        self.add(0, a, status="de" if kind != "de" else "tr", tail=0.2, gap=0.35)
        if think is None:
            think = {"tr": 5.0, "de": 4.5, "fill": 6.0, "mc": 5.0}.get(kind, 5.0)
        self.add(0, [], status="think", pause=think, tail=0.1)
        only_tr = kind in ("tr", "fill") or bool(re.fullmatch(r"«[^«»]*»[.!?]?", answer.strip()))
        if answer_say is not None:
            ans = K.sp.mix(answer_say)
        elif kind == "de" or (kind == "mc" and not only_tr):
            ans = K.sp.mix(answer)
        else:
            ans = K.sp.TR(answer)
        ex = K.sp.mix(explain[1] if isinstance(explain, tuple) else explain) if explain else None
        self.add(1, [("sfx", "ding"), 0.25, ans, 0.2, ex], status="answer", tail=0.3)
        if only_tr and answer_say is None:
            s = K.sp.TR(answer, slow=True)
            self.add(1, [s], status="slow", tail=0.1)
            self.add(1, [], status="speak", pause=speak_pause(s, lo=1.6, hi=5.0, k=0.9), tail=0.2)

    def draw(self, f, state):
        g = self.g
        d = ImageDraw.Draw(f)
        # Nummer
        tag = Rich(g, f"Übung {self.num} / {self.total}", 32, base="w")
        rbox(f, W / 2 - tag.w / 2 - 34, 186, tag.w + 68, 62, r=31, fill=TEAL, shadow=False)
        tag.draw(f, W / 2, 186 + 31 - tag.asc * 0.62, align="center")
        if self.prompt.strip():
            ins = fit_rich(g, self.instr, 42, 1600, align="center", max_lines=2, base="mut")
            ins.draw(f, W / 2, 285, align="center")
            y = 285 + ins.h + 40
            base = {"de": "tr", "fill": "mut"}.get(self.kind, "b")
            pr = fit_rich(g, self.prompt, 84, 1640, align="center", max_lines=2, base=base, min_size=44)
        else:  # nur eine Frage (z. B. „ohne Zucker“ heißt:) → sie selbst steht groß im Kasten
            y = 300
            pr = fit_rich(g, self.instr, 64, 1640, align="center", max_lines=2, base="b", min_size=40)
        rbox(f, W / 2 - min(1700, pr.w + 140) / 2, y - 10, min(1700, pr.w + 140), pr.h + 60, r=34, fill=WHITE,
             alpha=26)
        pr.draw(f, W / 2, y + 20, align="center")
        y += pr.h + 90
        if self.options:
            n = len(self.options)
            ow = min(520, (X1 - X0 - 40 * (n - 1)) / n)
            tot = n * ow + (n - 1) * 40
            ox = W / 2 - tot / 2
            for i, opt in enumerate(self.options):
                ok = state >= 1 and i == self.correct
                dim = state >= 1 and i != self.correct
                fill = GREEN if ok else (245, 240, 234) if dim else WHITE
                rbox(f, ox, y, ow, 100, r=26, fill=fill, alpha=24)
                d.ellipse([ox + 18, y + 22, ox + 74, y + 78], fill=WHITE if ok else RED if not dim else LINE)
                Rich(g, "ABCD"[i], 32, base="tr" if ok else "wb").draw(f, ox + 46, y + 50 - 0.62 * g.font(
                    "Bold", 32).getmetrics()[0], align="center")
                r = fit_rich(g, opt, 40, ow - 110, base="wb" if ok else ("mut" if dim else "trk"),
                             colors={"tr": WHITE} if ok else ({"tr": MUTED} if dim else None))
                r.draw(f, ox + 92, y + 50 - r.asc * 0.62)
                ox += ow + 40
            y += 140
        if state >= 1:
            a = fit_rich(g, self.answer, 64, 1500, align="center", max_lines=2,
                         base="b" if self.kind in ("de", "mc") else "tr", min_size=36)  # mc: Türkisch steht in «»
            ex = None
            if self.explain:
                etext = self.explain[0] if isinstance(self.explain, tuple) else self.explain
                ex = fit_rich(g, etext, 34, 1500, align="center", max_lines=2, base="mut")
            hgt = a.h + (ex.h + 14 if ex else 0) + 50
            y = min(y, BOTTOM - hgt)
            rbox(f, W / 2 - 820, y, 1640, hgt, r=30, fill=GREEN_SOFT, outline=GREEN, ow=4, shadow=False)
            ic = g.emo("✅", 56)
            if ic is not None:
                put_center(f, ic, W / 2 - 760, y + hgt / 2)
            a.draw(f, W / 2 + 20, y + 25, align="center")
            if ex:
                ex.draw(f, W / 2 + 20, y + 25 + a.h + 14, align="center")


# ------------------------------- Alphabet ---------------------------------------------
class LetterSlide(Slide):
    label = "Alphabet"
    LETTERS = list("ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ")

    def __init__(self, L, letter, name, word, de, emo, hint, hint_say=None):
        super().__init__(L)
        self.letter, self.name, self.word, self.de, self.emo, self.hint = letter, name, word, de, emo, hint
        K = self.K
        self.add(0, [K.sp.DE("Der Buchstabe"), 0.1, K.sp.TR(name)], status="tr", tail=0.3)
        self.add(1, [K.sp.mix(hint_say or hint)], status="de", tail=0.3)
        self.add(2, [K.sp.TR(word)], status="tr", tail=0.25)
        self.add(2, [K.sp.DE(de)], status="de", tail=0.25)
        s = K.sp.TR(word, slow=True)
        self.add(2, [s], status="slow", tail=0.15)
        self.add(2, [], status="speak", pause=speak_pause(s), tail=0.2)

    def draw(self, f, state):
        g = self.g
        d = ImageDraw.Draw(f)
        # Leiste mit allen Buchstaben
        n = len(self.LETTERS)
        cw = (X1 - X0) / n
        for i, ch in enumerate(self.LETTERS):
            x = X0 + i * cw
            cur = ch == self.letter
            if cur:
                d.rounded_rectangle([x + 2, 180, x + cw - 2, 244], 12, fill=RED)
            Rich(g, ch, 34, base="wb" if cur else "mut").draw(f, x + cw / 2, 190, align="center")
        # großer Buchstabe
        rbox(f, X0, 280, 640, 640, r=44, fill=PAPER)
        big = Rich(g, f"{self.letter} {tr_lower(self.letter)}", 230, base="tr")
        big.draw(f, X0 + 320, 330, align="center")
        nm = Rich(g, f"Name: «{self.name}»", 40, base="mut", tr_style="teal")
        nm.draw(f, X0 + 320, 820, align="center")
        # rechts: Tipp und Beispielwort
        x = X0 + 700
        wdt = X1 - x
        if state >= 1:
            r = fit_rich(g, self.hint, 38, wdt - 120, max_lines=3)
            rbox(f, x, 280, wdt, r.h + 50, r=26, fill=NOTE_BG, shadow=False)
            ic = g.emo("💡", 44)
            if ic is not None:
                put_center(f, ic, x + 50, 280 + 25 + r.asc * 0.55)
            r.draw(f, x + 95, 305)
            y = 280 + r.h + 80
        else:
            y = 420
        if state >= 2:
            ch = 920 - y
            rbox(f, x, y, wdt, ch, r=36, fill=WHITE)
            e = g.emo(self.emo, 170) if self.emo else None
            if e is not None:
                put_center(f, e, x + 150, y + ch / 2)
            tx = x + (300 if e is not None else 60)
            w1 = fit_rich(g, self.word, 96, X1 - tx - 40, base="tr")
            w2 = Rich(g, self.de, 44, base="mut")
            w3 = Rich(g, "Aussprache:  " + lautschrift(self.word), 32, base="teal")
            hh = w1.h + w2.h + w3.h + 40
            yy = y + ch / 2 - hh / 2
            w1.draw(f, tx, yy)
            w2.draw(f, tx, yy + w1.h + 14)
            w3.draw(f, tx, yy + w1.h + w2.h + 34)


class ListenSlide(Slide):
    """Hörverstehen: ein Text wird am Stück vorgelesen (ohne Text auf dem Bildschirm)."""
    label = "Hörverstehen"

    def __init__(self, L, heading, sentences, v="tr", intro=None, label=None):
        super().__init__(L, label)
        self.heading, self.n = heading, len(sentences)
        K = self.K
        if intro:
            self.add(0, [K.sp.mix(intro)], status="de", tail=0.5)
        for i, s in enumerate(sentences):
            self.add(i + 1, [K.sp.TR(s, v=v)], status="listen", tail=0.55)
        self.add(self.n + 1, [], tail=0.6)

    def draw(self, f, state):
        g = self.g
        self.title(f, self.heading, y=215)
        e = g.emo("🎧", 300)
        if e is not None:
            put_center(f, e, W / 2, 520)
        d = ImageDraw.Draw(f)
        n = self.n
        gap = min(60, 1400 / max(1, n))
        x0 = W / 2 - gap * (n - 1) / 2
        for i in range(n):
            col = RED if i < state else LINE
            d.ellipse([x0 + i * gap - 14, 790 - 14, x0 + i * gap + 14, 790 + 14], fill=col)


class OutroSlide(Slide):
    def __init__(self, L, big, sub, lines, say):
        super().__init__(L, label="")
        self.big, self.sub, self.lines = big, sub, lines
        K = self.K
        self.add(0, [0.3, ("sfx", "fanfare"), 1.2] + [K.sp.mix(s) for s in say], gap=0.45, tail=2.0)

    def draw(self, f, state):
        g = self.g
        for (e, x, y, s) in [("🎉", 330, 300, 170), ("🏆", 1590, 300, 170), ("🇹🇷", 300, 800, 120),
                             ("⭐", 1620, 800, 120)]:
            im = g.emo(e, s)
            if im is not None:
                put_center(f, im, x, y)
        r = fit_rich(g, self.big, 160, 1200, base="tr", align="center")
        r.draw(f, W / 2, 250, align="center")
        r2 = fit_rich(g, self.sub, 54, 1300, base="sb", align="center", max_lines=2)
        r2.draw(f, W / 2, 250 + r.h + 30, align="center")
        y = 250 + r.h + 30 + r2.h + 60
        for ln in self.lines:
            rr = fit_rich(g, ln, 38, 1300, align="center", max_lines=2)
            rr.draw(f, W / 2, y, align="center")
            y += rr.h + 18


# --------------------------------------------------------------------------------------
# Lektion (Baukasten)
# --------------------------------------------------------------------------------------
class Lesson:
    def __init__(self, K, num, tr, de, icon, short=None):
        self.K, self.num, self.tr, self.de, self.icon = K, num, tr, de, icon
        self.short = short or de
        self.slides = []
        self.marks = []  # (Folien-Index, Titel)
        self.label = ""
        self.mark(f"{'Lektion ' + str(num) + ': ' if num else ''}{de}")

    def mark(self, title):
        self.marks.append((len(self.slides), title))

    def sec(self, label, chapter=None):
        """Neuer Abschnitt: Beschriftung oben rechts, optional Kapitelmarke im Video."""
        self.label = label
        if chapter:
            self.mark(chapter)

    # Bausteine -------------------------------------------------------------
    def title(self, goals, say=None):
        LessonTitleSlide(self, goals, say)

    def explain(self, heading, items, label=None, status=False):
        """Erklärung; zu lange Listen werden automatisch auf mehrere Folien verteilt."""
        page, pages = [], []
        probe = ExplainSlide.__new__(ExplainSlide)
        probe.g = self.K.g
        for it in items:
            probe.items = [ExplainSlide._norm(x) for x in page + [it]]
            if page and probe.layout()[1] > (BOTTOM + 10 if status else 1040):
                pages.append(page)
                page = []
            page.append(it)
        if page:
            pages.append(page)
        for i, p in enumerate(pages):
            ExplainSlide(self, heading if i == 0 else heading + " (Forts.)", p, label, status)

    def vocab(self, topic, words, per_page=7, review=True, label=None, repeat=True):
        ws = [as_word(w) for w in words]
        for w in ws:
            self.K.need(w.emo)
        n = len(ws)
        pages = max(1, math.ceil(n / per_page))
        size = math.ceil(n / pages)
        for p in range(pages):
            VocabSlide(self, topic, ws[p * size:(p + 1) * size], p + 1, pages, label, repeat)
        if review and n >= 4:
            for p in range(0, n, 24):
                ReviewSlide(self, topic, ws[p:p + 24], label)

    def table(self, heading, cols, rows, says=None, intro=None, note=None, label=None, repeat=False, sub=None):
        TableSlide(self, heading, cols, rows, says, intro, note, label, repeat, sub)

    def sentences(self, heading, pairs, per_page=4, label=None, repeat=True, slow=True):
        for i in range(0, len(pairs), per_page):
            SentencesSlide(self, heading, pairs[i:i + per_page], label, repeat, slow)

    def dialog(self, heading, people, lines, intro=None, second_pass=True, label=None):
        for p in people.values():
            self.K.need(p[1])
        if intro:
            ExplainSlide(self, heading, [intro], label or "Dialog")
        pages = paginate_dialog(self.K.g, lines)
        for pg in pages:
            DialogSlide(self, heading, pg, people, len(pg), label=label)
        if second_pass:
            first = True
            for pg in pages:
                s = DialogSlide(self, heading + " – nur Türkisch", pg, people, len(pg), second_pass="only",
                                label=label)
                if first:
                    s.steps.insert(0, Step(s, ("p2", -1), [(0.0, self.K.sp.DE(
                        "Und jetzt der ganze Dialog noch einmal – nur auf Türkisch."))], 0, 0, 0, "listen"))
                    st = s.steps[0]
                    st.dur = alen(st.clips[0][1]) + 0.5
                    first = False

    def quiz(self, items, heading="Übungen", intro=None, label=None):
        """items: (kind, instr, prompt, answer[, extra dict])"""
        lab = label or "Übung"
        ExplainSlide(self, heading, [("t", intro or
                                      "Jetzt bist du dran! Nach jeder Frage hast du ein paar Sekunden Zeit. "
                                      "Sag die Antwort laut – pausiere das Video, wenn du mehr Zeit brauchst.",
                                      intro or "Jetzt bist du dran! Nach jeder Frage hast du ein paar Sekunden Zeit. "
                                      "Sag die Antwort laut. Pausiere das Video, wenn du mehr Zeit brauchst.")], lab)
        total = len(items)
        for i, it in enumerate(items):
            kind, instr, prompt, answer = it[:4]
            extra = it[4] if len(it) > 4 else {}
            QuizSlide(self, i + 1, total, instr, prompt, answer, kind=kind, label=lab, **extra)

    def summary(self, items, heading="Zusammenfassung"):
        self.explain(heading, items, label="Zusammenfassung")

    def letter(self, *a, **kw):
        for ch in [a[4]]:
            self.K.need(ch)
        LetterSlide(self, *a, **kw)

    def listen(self, heading, sentences, v="tr", intro=None):
        ListenSlide(self, heading, sentences, v, intro)

    def outro(self, big, sub, lines, say):
        OutroSlide(self, big, sub, lines, say)

    def course_title(self, title, sub, chips, say):
        CourseTitleSlide(self, title, sub, chips, say)

    def overview(self, items, say):
        OverviewSlide(self, items, say)


class Kurs:
    def __init__(self, cache=E.DEFAULT_CACHE, verify=False, takes=4):
        self.cache = cache
        self.g = KGfx(cache)
        self.sp = Speech(cache, verify, takes)
        self.sfx = E.make_sfx()
        self.status = StatusBar(self.g)
        self.emojis = set()
        self._hdr = {}

    def need(self, ch):
        if ch:
            self.emojis.add(ch)

    def lesson(self, num, tr, de, icon, short=None):
        self.need(icon)
        return Lesson(self, num, tr, de, icon, short)

    # Kopfzeile -------------------------------------------------------------
    def header(self, frame, L, label, progress):
        g = self.g
        key = ("L", L.num, L.tr)
        if key not in self._hdr:
            head = f"Lektion {L.num}" if L.num else "A1-Kurs"
            lay = E.text_layer(g, [(head, "Bold", 32, RED), ("  ·  " + L.short, "Medium", 32, MUTED)])
            w = lay.width + 96
            pill_, pad = box(w, 70, 35, WHITE, blur=14, sh_alpha=32, sh_dy=6)
            e = g.emo(L.icon, 44)
            if e is not None:
                put_center(pill_, e, pad + 48, pad + 35)
            put(pill_, lay, pad + 78, pad + 35 - lay.baseline + 12)
            self._hdr[key] = (pill_, pad)
        im, pad = self._hdr[key]
        frame.paste(im, (X0 - pad, 34 - pad), im)
        if label:
            k2 = ("R", label)
            if k2 not in self._hdr:
                lay = E.text_layer(g, [(label, "SemiBold", 30, INK)])
                w = lay.width + 60
                pill_, pad2 = box(w, 62, 31, WHITE, blur=12, sh_alpha=28, sh_dy=5)
                put(pill_, lay, pad2 + 30 - 12, pad2 + 31 - lay.baseline + 11)
                self._hdr[k2] = (pill_, pad2)
            im2, pad2 = self._hdr[k2]
            frame.paste(im2, (X1 - (im2.width - 2 * pad2) - pad2, 38 - pad2), im2)
        d = ImageDraw.Draw(frame)
        d.rounded_rectangle([X0, 128, X1, 136], 4, fill=LINE)
        d.rounded_rectangle([X0, 128, X0 + max(8, int((X1 - X0) * progress)), 136], 4, fill=RED)


# --------------------------------------------------------------------------------------
# Rendern
# --------------------------------------------------------------------------------------
def rgb_to_yuv420(img: np.ndarray) -> bytearray:
    f = img.astype(np.float32)
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    y = 16 + 0.1826 * r + 0.6142 * g + 0.0620 * b
    u = 128 - 0.1006 * r - 0.3386 * g + 0.4392 * b
    v = 128 + 0.4392 * r - 0.3989 * g - 0.0403 * b
    u = u.reshape(H // 2, 2, W // 2, 2).mean(axis=(1, 3))
    v = v.reshape(H // 2, 2, W // 2, 2).mean(axis=(1, 3))
    out = np.empty(W * H * 3 // 2, np.uint8)
    out[:W * H] = np.clip(np.rint(y), 0, 255).ravel()
    out[W * H:W * H * 5 // 4] = np.clip(np.rint(u), 0, 255).ravel()
    out[W * H * 5 // 4:] = np.clip(np.rint(v), 0, 255).ravel()
    return bytearray(out.tobytes())


def _yuv_of(rgb):
    r, g, b = rgb
    return (int(round(16 + 0.1826 * r + 0.6142 * g + 0.0620 * b)),
            int(round(128 - 0.1006 * r - 0.3386 * g + 0.4392 * b)),
            int(round(128 + 0.4392 * r - 0.3989 * g - 0.0403 * b)))


def timeline(L):
    steps = [st for sl in L.slides for st in sl.steps]
    t = 0.0
    for st in steps:
        st.t0 = t
        t += st.dur
    nfr = int(math.ceil(t * FPS - 1e-6))
    return steps, nfr, nfr / FPS


def lesson_audio(steps, nfr):
    n = nfr * SR // FPS
    out = np.zeros(n, np.float32)
    for st in steps:
        for off, clip in st.clips:
            i = int(round((st.t0 + off) * SR))
            m = min(len(clip), n - i)
            if m > 0:
                out[i:i + m] += clip[:m]
    peak = float(np.abs(out).max()) if n else 0
    if peak > 0.97:
        out *= 0.97 / peak
    return out


def compose(K, L, st, progress):
    im = st.slide.image(st.state).copy()
    K.header(im, L, st.slide.label, progress)
    K.status.draw(im, st.status, countdown=st.pause > 0)
    return im


def render_lesson(K, L, video_path, wav_path, crf=23, log=print):
    steps, nfr, total = timeline(L)
    E.write_wav(wav_path, lesson_audio(steps, nfr))
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-tune", "stillimage",
           "-crf", str(crf), "-g", str(FPS * 10), "-pix_fmt", "yuv420p", "-colorspace", "bt709",
           "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-an", video_path]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    sb = K.status
    ry, ru, rv = _yuv_of(RED)
    t1 = time.time()
    for k, st in enumerate(steps):
        f0 = int(round(st.t0 * FPS))
        f1 = nfr if k == len(steps) - 1 else int(round((st.t0 + st.dur) * FPS))
        if f1 <= f0:
            continue
        img = compose(K, L, st, st.t0 / total)
        yuv = rgb_to_yuv420(np.asarray(img))
        if st.pause > 0 and st.status in ("speak", "think", "role"):
            p0, p1 = st.t0 + st.pause_at, st.t0 + st.pause_at + st.pause
            Y = np.frombuffer(yuv, np.uint8, W * H).reshape(H, W)
            for fi in range(f0, f1):
                t = (fi + 0.5) / FPS
                rem = 1.0 if t < p0 else max(0.0, 1 - (t - p0) / (p1 - p0))
                xe = sb.bx0 + int((sb.bx1 - sb.bx0) * rem) // 2 * 2
                fr = bytearray(yuv)
                if xe > sb.bx0:
                    Yf = np.frombuffer(fr, np.uint8, W * H).reshape(H, W)
                    Uf = np.frombuffer(fr, np.uint8, W * H // 4, W * H).reshape(H // 2, W // 2)
                    Vf = np.frombuffer(fr, np.uint8, W * H // 4, W * H * 5 // 4).reshape(H // 2, W // 2)
                    Yf[sb.by0:sb.by1, sb.bx0:xe] = ry
                    Uf[sb.by0 // 2:sb.by1 // 2, sb.bx0 // 2:xe // 2] = ru
                    Vf[sb.by0 // 2:sb.by1 // 2, sb.bx0 // 2:xe // 2] = rv
                proc.stdin.write(fr)
            del Y
        else:
            b = bytes(yuv)
            for _ in range(f1 - f0):
                proc.stdin.write(b)
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError("ffmpeg fehlgeschlagen")
    log(f"  Lektion {L.num}: {total / 60:.1f} min, {len(steps)} Schritte, gerendert in {time.time() - t1:.0f}s")
    return total


def lesson_marks(L):
    """Kapitelmarken (Zeit relativ zur Lektion, Titel)."""
    starts, t = [], 0.0
    for sl in L.slides:
        starts.append(t)
        t += sum(st.dur for st in sl.steps)
    return [(starts[i] if i < len(starts) else t, title) for i, title in L.marks]
