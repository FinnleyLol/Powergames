#!/usr/bin/env python3
"""
TikTok short (9:16, 1080x1920, 30 s, German): Der Mona-Lisa-Diebstahl.

Steps (all run by default):
  voice   German male voiceover with Piper (de_DE-thorsten-high), phrase by phrase, plus word timings
  audio   sound effects synthesized with numpy (no music), mixed under the voice
  render  canvas animation (scene.html) captured frame by frame with Playwright (render.mjs)
  mux     video + audio -> output/monalisa_tiktok.mp4

    python make_video.py            # everything
    python make_video.py --only render,mux
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import urllib.request
import wave

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
CACHE = os.path.join(REPO, ".cache")
BUILD = os.path.join(HERE, "build")
OUT = os.path.join(HERE, "output")
OUT_FILE = os.path.join(OUT, "monalisa_tiktok.mp4")

PIPER_VOICE = "de_DE-thorsten-high"   # the German host voice, chosen by the owner
PIPER_DIR = os.path.join(CACHE, "voices", "vits-piper-" + PIPER_VOICE)
PIPER_URL = f"https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-{PIPER_VOICE}.tar.bz2"
FONTS = {
    "Montserrat.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/montserrat/Montserrat%5Bwght%5D.ttf",
    "JetBrainsMono.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/jetbrainsmono/JetBrainsMono%5Bwght%5D.ttf",
}

LENGTH_SCALE = 1.0  # Piper speed (smaller = faster)
VOICE_START = 0.30
PAUSE_PHRASE = 0.10
PAUSE_LINE = 0.26
PAUSE_AFTER = {1: 0.45, 2: 0.4, 4: 0.45, 5: 0.35, 6: 0.6, 8: 0.6, 10: 0.4, 11: 0.5, 13: 0.5, 14: 0.45, 15: 0.5, 16: 0.4, 17: 0.45, 18: 0.4, 19: 0.45, 20: 0.5, 21: 0.4}
PHRASE_PAUSE = {}
DURATION = 90.0
TARGET_LUFS = -6.5  # owner asked three times for louder. Measured result about -7.4 to -7.8 LUFS (was -9, -11, -14);
# the safety limiter caps it there, more would need audible distortion.
# loudnorm alone cannot reach these levels with TP -1.5 (too much peak-to-loudness), so the mix is boosted and
# limited first (oversampled limiter, catches inter-sample peaks), and an oversampled safety limiter follows
# loudnorm. Tested on tiktok-venus / tiktok-mikrowelle: -7.4 / -7.8 LUFS, true peak -1.3 / -1.6 dB, speech still clear.
PRE_GAIN_DB = 9
PRE_LIMIT = 0.45
TRUE_PEAK = -1.5
POST_LIMIT = 0.74
FPS = 30
SR = 48000

# Script: lines -> phrases -> tokens. "display|spoken" when the caption differs from the speech,
# a leading "*" marks a keyword that is highlighted in the captions.
SCRIPT = [
    [["*1911.|neunzehnhundertelf.", "Ein", "Montag", "im", "*Louvre", "in", "Paris."]],
    [["Das", "Museum", "ist", "*geschlossen."], ["Nur", "Handwerker", "sind", "im", "Gebäude."]],
    [["Einer", "von", "ihnen", "heißt"], ["*Vincenzo|Wintschenzo", "*Peruggia.|Perudscha."]],
    [["Er", "hat", "hier", "früher", "*Schutzgläser"], ["für", "die", "Gemälde", "eingebaut."]],
    [["Er", "kennt", "das", "Museum", "also", "*gut."]],
    [["Jetzt", "geht", "er", "in", "einen", "Saal,"], ["nimmt", "ein", "kleines", "Bild", "von", "der", "*Wand"], ["und", "versteckt", "es", "unter", "seinem", "*Kittel."]],
    [["Es", "ist", "die", "*Mona", "*Lisa."]],
    [["Im", "Treppenhaus", "entfernt", "er", "den", "*Rahmen."], ["Dann", "spaziert", "er", "einfach", "*hinaus."]],
    [["Niemand", "hält", "ihn", "*auf."]],
    [["Das", "Verrückte:"], ["Erst", "am", "*nächsten", "Tag", "fällt", "auf,", "dass", "sie", "fehlt."]],
    [["Ein", "Maler", "will", "sie", "abzeichnen"], ["und", "findet", "nur", "vier", "leere", "*Haken."]],
    [["Die", "Wärter", "denken", "zuerst,"], ["sie", "wird", "gerade", "*fotografiert."], ["Doch", "sie", "ist", "*weg."]],
    [["Der", "Louvre", "bleibt", "eine", "Woche", "*zu."], ["Die", "Polizei", "verhört", "viele", "Leute,"], ["sogar", "den", "jungen", "Maler", "*Pablo", "Picasso."]],
    [["Die", "Zeitungen", "sind", "voll", "davon."], ["Und", "als", "das", "Museum", "wieder", "öffnet,"], ["kommen", "*Tausende,"], ["nur", "um", "die", "*leere", "Stelle", "zu", "sehen."]],
    [["*Zwei", "Jahre", "lang", "bleibt", "das", "Bild", "verschwunden."]],
    [["Es", "liegt", "die", "ganze", "Zeit", "in", "Peruggias|Perudschas", "Wohnung,"], ["in", "einem", "Koffer", "mit", "*doppeltem", "Boden."]],
    [["*1913|neunzehnhundertdreizehn", "schreibt", "er", "einem", "Kunsthändler", "in", "*Florenz:"], ["Er", "will", "die", "Mona", "Lisa", "nach", "Italien", "bringen."]],
    [["Er", "unterschreibt", "mit", "dem", "Namen", "*Leonardo."]],
    [["Der", "Händler", "kommt", "mit", "dem", "Museumsdirektor."], ["Auf", "der", "Rückseite", "finden", "sie", "den", "*Stempel", "des", "Louvre."], ["Es", "ist", "*echt."]],
    [["Kurz", "darauf", "wird", "Peruggia|Perudscha", "*verhaftet."], ["Er", "sagt,", "er", "habe", "es", "für", "*Italien", "getan."]],
    [["Er", "muss", "nur", "einige", "Monate", "ins", "*Gefängnis."]],
    [["Und", "die", "Mona", "Lisa?"], ["Vorher", "kannten", "sie", "vor", "allem", "*Kunstexperten."]],
    [["Danach", "war", "sie", "das", "*berühmteste", "Gemälde", "der", "Welt."]],
]
KEYS = {
    "louvre": "Louvre", "zu0": "geschlossen", "name": "Vincenzo", "glass": "Schutzgläser", "gut": "gut",
    "wand": "Wand", "kittel": "Kittel", "mona": "Mona", "rahmen": "Rahmen", "hinaus": "hinaus", "auf": "auf",
    "naechsten": "nächsten", "haken": "Haken", "foto": "fotografiert", "weg": "weg", "zu": "zu", "picasso": "Pablo",
    "tausende": "Tausende", "leere": "leere", "zwei": "Zwei", "koffer": "doppeltem", "y1913": "1913", "florenz": "Florenz",
    "leonardo": "Leonardo", "stempel": "Stempel", "echt": "echt", "verhaftet": "verhaftet", "italien": "Italien",
    "gefaengnis": "Gefängnis", "experten": "Kunstexperten", "beruehmt": "berühmteste",
}

# --------------------------------------------------------------------------------------
# helpers
# --------------------------------------------------------------------------------------
def download(url: str, path: str) -> None:
    if os.path.exists(path) and os.path.getsize(path) > 0:
        return
    os.makedirs(os.path.dirname(path), exist_ok=True)
    print(f"download {url}", flush=True)
    with urllib.request.urlopen(url, timeout=600) as r, open(path + ".part", "wb") as f:
        shutil.copyfileobj(r, f)
    os.replace(path + ".part", path)


def ensure_assets() -> None:
    for name, url in FONTS.items():
        download(url, os.path.join(CACHE, "fonts", name))
    if not os.path.exists(os.path.join(PIPER_DIR, PIPER_VOICE + ".onnx")):
        tarpath = os.path.join(CACHE, "voices", PIPER_VOICE + ".tar.bz2")
        download(PIPER_URL, tarpath)
        with tarfile.open(tarpath, "r:bz2") as tf:
            tf.extractall(os.path.dirname(PIPER_DIR), filter="data")
        os.remove(tarpath)


def write_wav(path: str, x: np.ndarray, sr: int) -> None:
    x = np.asarray(x, dtype=np.float32)
    ch = 1 if x.ndim == 1 else x.shape[1]
    with wave.open(path, "wb") as w:
        w.setnchannels(ch)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


def read_wav(path: str) -> tuple[np.ndarray, int]:
    with wave.open(path) as w:
        sr, ch = w.getframerate(), w.getnchannels()
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    return (x.reshape(-1, ch) if ch > 1 else x), sr


def syllables(word: str) -> int:
    """German: one syllable per vowel group (ei, au, eu, ie … count once)."""
    w = re.sub(r"[^a-zäöüß]", "", word.lower())
    return max(1, len(re.findall(r"[aeiouyäöü]+", w)))


def parse_token(tok: str) -> dict:
    key = tok.startswith("*")
    tok = tok.lstrip("*")
    disp, _, spoken = tok.partition("|")
    return {"text": disp, "spoken": spoken or disp, "key": key}


# --------------------------------------------------------------------------------------
# voice
# --------------------------------------------------------------------------------------
def make_tts():
    from piper import PiperVoice, SynthesisConfig

    voice = PiperVoice.load(os.path.join(PIPER_DIR, PIPER_VOICE + ".onnx"))
    cfg = SynthesisConfig(length_scale=LENGTH_SCALE)

    def synth(text: str) -> tuple[np.ndarray, int]:
        import io
        buf = io.BytesIO()
        with wave.open(buf, "wb") as w:
            voice.synthesize_wav(text, w, syn_config=cfg)
        buf.seek(0)
        with wave.open(buf) as w:
            sr = w.getframerate()
            x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        return x, sr
    return synth


def speech_bounds(x: np.ndarray, sr: int, thr: float = 0.012) -> tuple[int, int]:
    hop = int(sr * 0.005)
    env = np.array([np.abs(x[i:i + hop]).max() for i in range(0, len(x) - hop, hop)])
    idx = np.where(env > thr)[0]
    if len(idx) == 0:
        return 0, len(x)
    return max(0, idx[0] * hop - int(0.02 * sr)), min(len(x), (idx[-1] + 1) * hop + int(0.04 * sr))


def step_voice() -> None:
    synth = make_tts()
    vsr = synth("Test")[1]
    pieces, t = [], VOICE_START
    lines_out = []
    for li, line in enumerate(SCRIPT):
        line_out = {"start": None, "end": None, "phrases": []}
        for pi, phrase in enumerate(line):
            toks = [parse_token(tok) for tok in phrase]
            text = " ".join(tk["spoken"] for tk in toks)
            x, _ = synth(text)
            s, e = speech_bounds(x, vsr)
            x = x[s:e]
            # fade edges to avoid clicks
            f = int(0.006 * vsr)
            x[:f] *= np.linspace(0, 1, f)
            x[-f:] *= np.linspace(1, 0, f)
            dur = len(x) / vsr
            # word timings: syllable-weighted, small extra weight after punctuation
            weights = []
            for tk in toks:
                sw = tk["spoken"].split()
                wgt = sum(syllables(w) for w in sw) + 0.35 * len(sw)
                weights.append(wgt)
            total = sum(weights)
            words, acc = [], 0.0
            for tk, wgt in zip(toks, weights):
                ws = t + 0.03 + (dur - 0.07) * acc / total
                acc += wgt
                we = t + 0.03 + (dur - 0.07) * acc / total
                words.append({"text": tk["text"], "key": tk["key"], "start": round(ws, 3), "end": round(we, 3)})
            line_out["phrases"].append({"start": round(t, 3), "end": round(t + dur, 3), "words": words})
            if line_out["start"] is None:
                line_out["start"] = round(t, 3)
            line_out["end"] = round(t + dur, 3)
            pieces.append((t, x))
            last_phrase = pi == len(line) - 1
            t += dur + (PAUSE_AFTER.get(li, PAUSE_LINE) if last_phrase else PHRASE_PAUSE.get((li, pi), PAUSE_PHRASE))
            print(f"  line {li} phrase {pi}: {dur:5.2f}s  {text}")
        lines_out.append(line_out)
    end = lines_out[-1]["end"]
    print(f"voice ends at {end:.2f}s (video {DURATION:.0f}s)")
    if end > DURATION - 0.6:
        sys.exit("voiceover too long, raise SPEED or shorten the script")

    voice = np.zeros(int(DURATION * vsr) + 1, dtype=np.float32)
    for t0, x in pieces:
        i = int(round(t0 * vsr))
        voice[i:i + len(x)] += x
    write_wav(os.path.join(BUILD, "voice24.wav"), voice, vsr)
    # resample to 48 kHz and give the voice a little presence + compression
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(BUILD, "voice24.wav"),
                    "-af", "highpass=f=75,equalizer=f=180:t=q:w=1:g=2,equalizer=f=3500:t=q:w=1.2:g=3,"
                           "acompressor=threshold=-26dB:ratio=4:attack=3:release=70:makeup=4,alimiter=limit=0.95",
                    "-ar", str(SR), os.path.join(BUILD, "voice.wav")], check=True)

    cues = make_cues(lines_out)
    v, _ = read_wav(os.path.join(BUILD, "voice.wav"))
    hop = SR // FPS
    env = [float(np.sqrt(np.mean(v[i * hop:(i + 1) * hop] ** 2))) for i in range(int(DURATION * FPS))]
    m = max(env) or 1.0
    timeline = {"duration": DURATION, "fps": FPS, "lines": lines_out, "cues": cues,
                "voiceEnv": [round(e / m, 3) for e in env]}
    with open(os.path.join(BUILD, "timeline.json"), "w", encoding="utf-8") as f:
        json.dump(timeline, f, ensure_ascii=False, indent=1)


def find_word(lines, li, text):
    for ph in lines[li]["phrases"]:
        for w in ph["words"]:
            if w["text"].lower().strip(".,?!:") == text.lower().strip(".,?!:"):
                return w
    raise KeyError(text)


def make_cues(L) -> dict:
    """Shot changes and effect moments, shared by picture (scene.js) and sound (audio.py):
    every line start (l3), every phrase start (l3p1) and the named key words in KEYS
    (looked up by text in reading order; "word#2" means its second occurrence)."""
    cues = {}
    for li, l in enumerate(L):
        cues[f"l{li}"] = l["start"]
        for k, p in enumerate(l["phrases"]):
            cues[f"l{li}p{k}"] = p["start"]
    words = [w for l in L for p in l["phrases"] for w in p["words"]]
    norm = lambda s: s.lower().strip(".,?!:")
    for name, txt in KEYS.items():
        base, _, nth = txt.partition("#")
        hits = [w for w in words if norm(w["text"]) == norm(base)]
        cues[name] = hits[int(nth or 1) - 1]["start"]
    cues["finish"] = DURATION
    return cues


# --------------------------------------------------------------------------------------
# audio: music + sfx + mix
# --------------------------------------------------------------------------------------
def step_audio() -> None:
    import audio  # local module

    with open(os.path.join(BUILD, "timeline.json"), encoding="utf-8") as f:
        tl = json.load(f)
    voice, sr = read_wav(os.path.join(BUILD, "voice.wav"))
    assert sr == SR
    mix = audio.build_mix(voice, tl["cues"], DURATION, SR)
    write_wav(os.path.join(BUILD, "mix.wav"), mix, SR)


# --------------------------------------------------------------------------------------
# render + mux
# --------------------------------------------------------------------------------------
def step_render(workers: int) -> None:
    subprocess.run(["node", os.path.join(HERE, "render.mjs"), "--workers", str(workers)], check=True, cwd=HERE)


def pre_limit(src: str, dst: str) -> None:
    lim = f"alimiter=limit={PRE_LIMIT}:attack=1:release=50:level=false"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-af",
                    f"volume={PRE_GAIN_DB}dB,{lim},aresample=192000,{lim},aresample={SR}", dst], check=True)


def loudnorm_args(path: str) -> str:
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af",
                        f"loudnorm=I={TARGET_LUFS}:TP={TRUE_PEAK}:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True, check=True)
    js = json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1])
    return (f"loudnorm=I={TARGET_LUFS}:TP={TRUE_PEAK}:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:"
            f"measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true")


def step_mux() -> None:
    os.makedirs(OUT, exist_ok=True)
    mix = os.path.join(BUILD, "mix_limited.wav")
    pre_limit(os.path.join(BUILD, "mix.wav"), mix)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(BUILD, "video.mp4"), "-i", mix,
                    "-af", loudnorm_args(mix) + f",aresample=192000,alimiter=limit={POST_LIMIT}:attack=1:release=50:level=false,"
                    f"aresample={SR}", "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(DURATION),
                    "-movflags", "+faststart", OUT_FILE], check=True)
    print("done:", OUT_FILE)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="voice,audio,render,mux")
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()
    os.makedirs(BUILD, exist_ok=True)
    steps = args.only.split(",")
    ensure_assets()
    if "voice" in steps:
        step_voice()
    if "audio" in steps:
        step_audio()
    if "render" in steps:
        step_render(args.workers)
    if "mux" in steps:
        step_mux()


if __name__ == "__main__":
    sys.path.insert(0, HERE)
    main()
