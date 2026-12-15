#!/usr/bin/env python3
"""
Lernvideo „Goethe-Zertifikat A2 – Sprechen Teil 1, 2, 3“ für Türkischsprachige (Erklärungen auf Türkisch,
Beispiele auf Deutsch).

Anders als die Wortkarten-Videos der Reihe besteht dieses Video aus Folien (HTML, gerendert mit Playwright),
die Schritt für Schritt aufgebaut werden. Ablauf:

  1. inhalt.py liefert das Drehbuch: Folien mit Schritten und Sprechtext (siehe modell.py).
  2. Sprechtext → Audio mit Piper (türkische Erzählstimme, deutsche Männer- und Frauenstimme),
     mit Pausen zum Nachsprechen und Countdown-Pausen für Übungen.
  3. Jeder Schritt → ein Standbild (node render.js, Vorlage slides.html).
  4. Bilder + Audio → MP4 (Überblendungen, ablaufende Countdown-Balken, Kapitelmarken), dazu ein Video pro Kapitel.

Aufruf:
    pip install -r ../requirements.txt          # Playwright für Node muss vorhanden sein
    python make_video.py                        # rendert output/…mp4 (+ Kapitel-Videos)
    python make_video.py --preview              # nur Standbilder + Übersichtsbilder (build/preview/)
    python make_video.py --only 1               # nur Kapitel 1 (zum Testen)
    python make_video.py --asr                  # alle Aufnahmen mit Whisper gegenprüfen (Bericht in build/)
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
import subprocess
import sys
import time

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, REPO)
sys.path.insert(0, HERE)

from lernvideo import engine  # noqa: E402
from lernvideo.engine import SR, Voice, download, make_sfx, write_wav  # noqa: E402
from modell import parse  # noqa: E402
import inhalt  # noqa: E402

W, H, FPS = 1920, 1080, 25
XFADE = 4  # Bilder Überblendung zwischen zwei Schritten
HF = "https://huggingface.co"
VOICES = {  # Kürzel → (Piper-Stimme, Download-URL ohne Endung)
    "tr": ("tr_TR-dfki-medium", f"{HF}/rhasspy/piper-voices/resolve/main/tr/tr_TR/dfki/medium/tr_TR-dfki-medium"),
    "m": ("de_DE-thorsten-high", f"{HF}/rhasspy/piper-voices/resolve/main/de/de_DE/thorsten/high/de_DE-thorsten-high"),
    "f": ("de_DE-dii-high", f"{HF}/csukuangfj/vits-piper-de_DE-dii-high/resolve/main/de_DE-dii-high"),
}
SPEED = {"tr": 1.06, "m": 1.12, "f": 1.10, "ms": 1.5, "fs": 1.45}  # Piper length_scale (größer = langsamer)
GAP = {("tr", "tr"): 0.34, ("tr", "de"): 0.32, ("de", "tr"): 0.45, ("de", "de"): 0.5}
SENT_GAP = {"tr": 0.3, "de": 0.38}
TRACK = (238, 222, 206)  # Farbe des leeren Countdown-Balkens


def ensure_voices(cache):
    for name, url in VOICES.values():
        for ext in (".onnx", ".onnx.json"):
            download(url + ext, os.path.join(cache, "voices", name + ext))


def sentences(text):
    """In Sätze teilen (Piper macht zwischen Sätzen sonst kaum Pausen)."""
    parts = re.split(r"(?<=[.!?…])\s+(?=[\"„«(]?[A-ZÄÖÜÇĞİŞa-zäöüçğış0-9])", text.strip())
    return [p for p in parts if p.strip()]


class Speech:
    def __init__(self, cache):
        self.v = {k: Voice(name, cache) for k, (name, _) in VOICES.items()}
        self.sfx = make_sfx()
        self.log = []  # (stimme, text, clip) für --asr

    def clip(self, kind, text, voice="m", slow=False):
        key = "tr" if kind == "tr" else voice
        speed = SPEED["tr"] if kind == "tr" else SPEED[voice + ("s" if slow else "")]
        out = []
        for i, s in enumerate(sentences(text)):
            a = self.v[key].say(s, speed)
            self.log.append((kind if kind == "tr" else "de", s, a))
            if i:
                out.append(np.zeros(int(SENT_GAP["tr" if kind == "tr" else "de"] * SR), np.float32))
            out.append(a)
        return np.concatenate(out) if out else np.zeros(1, np.float32)


def build_items(slides, sp: Speech):
    """Drehbuch → Liste von Zeitabschnitten (Bild-Zustand, Audio, Dauer, Countdown)."""
    items = []
    for si, sl in enumerate(slides):
        for st_i, st in enumerate(sl.steps):
            parts = parse(st["say"])
            buf, cur, last_kind, last_de = [], 0.12, None, 0.0
            first_of_step = True

            def flush(force=False):
                nonlocal buf, cur, last_kind, first_of_step
                if not buf and not force:
                    return
                dur = max(cur + 0.45, 1.3) if buf else max(cur, 1.2)
                audio = np.zeros(int(math.ceil(dur * SR)), np.float32)
                for t0, clip in buf:
                    i = int(t0 * SR)
                    n = min(len(clip), len(audio) - i)
                    audio[i:i + n] += clip[:n]
                items.append({"slide": si, "state": dict(st["state"]), "audio": audio, "dur": len(audio) / SR,
                              "chapter": sl.chapter if (st_i == 0 and first_of_step) else None})
                first_of_step = False
                buf, cur, last_kind = [], 0.12, None

            for p in parts:
                if p[0] in ("tr", "de"):
                    kind = p[0]
                    clip = sp.clip("tr", p[1]) if kind == "tr" else sp.clip("de", p[3], voice=p[1], slow=p[2])
                    if last_kind:
                        cur += GAP[(last_kind, kind)]
                    buf.append((cur, clip))
                    cur += len(clip) / SR
                    last_kind = kind
                    if kind == "de":
                        last_de = len(clip) / SR
                elif p[0] == "pause":
                    cur += p[1]
                elif p[0] == "sfx":
                    buf.append((cur, sp.sfx[p[1]]))
                    if not last_kind:
                        cur += 0.25
                elif p[0] == "timer":
                    mode, sec = p[1], p[2]
                    flush(force=first_of_step)
                    if sec is None:
                        sec = max(2.6, 1.35 * last_de + 1.1) if mode == "rep" else 8.0
                    audio = np.zeros(int(sec * SR), np.float32)
                    if mode in ("think", "speak"):
                        t = sp.sfx["tick"]
                        audio[:len(t)] += t
                    items.append({"slide": si, "state": {**st["state"], "mode": mode}, "audio": audio,
                                  "dur": len(audio) / SR, "timer": True, "chapter": None})
            flush(force=first_of_step)
    return items


TEMPLATE_HASH = hashlib.sha1(open(os.path.join(HERE, "slides.html"), "rb").read()).hexdigest()[:8]


def item_key(slide_data, state):
    """Bildname: hängt von Folie, Zustand und Vorlage ab (geänderte Vorlage → neu rendern)."""
    blob = json.dumps([slide_data, state, TEMPLATE_HASH], ensure_ascii=False, sort_keys=True)
    return hashlib.sha1(blob.encode()).hexdigest()[:20]


def render_images(slides, items, work, cache):
    imgdir = os.path.join(work, "img")
    os.makedirs(imgdir, exist_ok=True)
    tpl = open(os.path.join(HERE, "slides.html"), encoding="utf-8").read()
    tpl = tpl.replace("FONTDIR", "file://" + os.path.join(cache, "fonts")).replace("EMODIR", "file://" + os.path.join(cache, "emoji"))
    tpath = os.path.join(work, "slides_rendered.html")
    with open(tpath, "w", encoding="utf-8") as f:
        f.write(tpl)
    jobs, seen = [], set()
    for it in items:
        data = slides[it["slide"]].data
        it["key"] = item_key(data, it["state"])
        if it["key"] not in seen:
            seen.add(it["key"])
            jobs.append({"key": it["key"], "slide": data, "state": it["state"]})
    jpath = os.path.join(work, "jobs.json")
    with open(jpath, "w", encoding="utf-8") as f:
        json.dump({"template": tpath, "outdir": imgdir, "jobs": jobs}, f, ensure_ascii=False)
    subprocess.run(["node", os.path.join(HERE, "render.js"), jpath], check=True)
    over = 0
    for it in items:
        with open(os.path.join(imgdir, it["key"] + ".json")) as f:
            meta = json.load(f)
        it["png"] = os.path.join(imgdir, it["key"] + ".png")
        it["timer_box"] = meta.get("timer")
        if meta.get("overflow") and not it.get("_warned"):
            over += 1
            print(f"  ! Überlauf bis y={meta['overflow']}: Folie {it['slide']} ({slides[it['slide']].data.get('h') or slides[it['slide']].data.get('big')})"
                  f"{' [' + it['state']['mode'] + ']' if it['state'].get('mode') else ''}")
    return over


def needed_emoji(slides):
    codes = set()
    for sl in slides:
        codes |= set(re.findall(r'"(?:icon|chapIcon|ruleIcon)": "([0-9a-f-]+)"', json.dumps(sl.data)))
        codes |= set(re.findall(r'\["([0-9a-f]{4,5}(?:-[0-9a-f]{4,5})*)", ', json.dumps(sl.data)))
        for v in sl.data.get("icons", []):
            codes.add(v)
    codes |= {"1f50a", "1f5e3", "1f914", "1f3a4", "2705", "274c", "1f64b", "1f4ac", "1f1e9-1f1ea", "1f1f9-1f1f7", "1f4a1"}
    for sl in slides:
        for key in ("A", "B"):
            if key in sl.data:
                codes.add(sl.data[key].get("icon", ""))
                for ev in sl.data[key]["ev"]:
                    if len(ev) > 3 and ev[3]:
                        codes.add(ev[3])
        for p in (sl.data.get("people") or {}).values():
            codes.add(p.get("icon", ""))
    return sorted(c for c in codes if c)


def write_chapters(path, items):
    marks, t = [], 0.0
    for it in items:
        if it.get("chapter"):
            marks.append((t, it["chapter"]))
        t += it["dur"]
    lines = [";FFMETADATA1"]
    for i, (st, name) in enumerate(marks):
        end = marks[i + 1][0] if i + 1 < len(marks) else t
        lines += ["[CHAPTER]", "TIMEBASE=1/1000", f"START={int(st * 1000)}", f"END={int(end * 1000)}", f"title={name}"]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return marks, t


def encode(items, wav, meta, out, marks, crf, preset="slow", gop=60, abr="40k"):
    total = sum(it["dur"] for it in items)
    kf = ",".join(f"{st:.3f}" for st, _ in marks)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-i", wav, "-i", meta, "-map", "0:v", "-map", "1:a", "-map_metadata", "2", "-map_chapters", "2",
           "-c:v", "libx264", "-preset", preset, "-tune", "stillimage", "-crf", str(crf), "-g", str(FPS * gop),
           "-force_key_frames", kf or "0", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", abr, "-ar", "22050", "-ac", "1",
           "-metadata", "title=Goethe A2 Sprechen – Türkçe açıklamalı", "-metadata", "language=tur",
           "-movflags", "+faststart", out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    cache, prev, t, t0 = {}, None, 0.0, time.time()
    nframes = int(round(total * FPS))
    written = 0
    for n, it in enumerate(items):
        if it["png"] not in cache:
            if len(cache) > 6:
                cache.pop(next(iter(cache)))
            arr = np.asarray(Image.open(it["png"]).convert("RGB"))
            cache[it["png"]] = (arr, arr.tobytes())
        img, raw = cache[it["png"]]
        f0, f1 = int(round(t * FPS)), int(round((t + it["dur"]) * FPS))
        t += it["dur"]
        same = prev is not None and prev is img
        box = it.get("timer_box") if it.get("timer") else None
        for fi in range(f0, f1):
            k = fi - f0
            frame = None
            if prev is not None and not same and k < XFADE:
                a = (k + 1) / (XFADE + 1)
                frame = (prev.astype(np.float32) * (1 - a) + img.astype(np.float32) * a).astype(np.uint8)
            if box:
                if frame is None:
                    frame = img.copy()
                x, y, w, h = box
                p = 1 - (fi - f0) / max(1, f1 - f0 - 1)
                xc = x + int(round(w * p))
                frame[y:y + h, xc:x + w] = TRACK
            proc.stdin.write(raw if frame is None else frame.tobytes())
            written += 1
            if written % (FPS * 120) == 0:
                print(f"  {written / nframes * 100:5.1f}%  ({time.time() - t0:.0f}s)", flush=True)
        prev = img
    proc.stdin.close()
    if proc.wait() != 0:
        sys.exit("ffmpeg ist fehlgeschlagen")


def split_parts(out, marks, total, outdir):
    """Ein Video pro Kapitel (ohne neu zu kodieren; an den Kapitelanfängen liegen Keyframes)."""
    paths = []
    for i, (st, name) in enumerate(marks):
        end = marks[i + 1][0] if i + 1 < len(marks) else total
        slug = re.sub(r"[^a-z0-9]+", "_", name.lower().translate(str.maketrans("äöüßçğışİ", "aouscgisi"))).strip("_")
        p = os.path.join(outdir, f"{i}_{slug}.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{st:.3f}", "-i", out, "-t", f"{end - st:.3f}",
                        "-map", "0:v", "-map", "0:a", "-c", "copy", "-map_chapters", "-1",
                        "-metadata", f"title={name}", "-movflags", "+faststart", p], check=True)
        paths.append(p)
    return paths


def asr_check(sp: Speech, cache, work):
    import difflib
    import sherpa_onnx

    engine.ensure_whisper(cache)
    d = os.path.join(cache, "whisper")
    recs = {lang: sherpa_onnx.OfflineRecognizer.from_whisper(
        encoder=os.path.join(d, "small-encoder.int8.onnx"), decoder=os.path.join(d, "small-decoder.int8.onnx"),
        tokens=os.path.join(d, "small-tokens.txt"), language=lang, task="transcribe", num_threads=4)
        for lang in ("tr", "de")}

    def words(t):
        t = t.replace("İ", "i").replace("I", "ı").lower()
        return re.findall(r"[a-zçğıöşüäß]+", t)

    seen, report = set(), []
    for lang, text, clip in sp.log:
        if (lang, text) in seen or len(words(text)) == 0:
            continue
        seen.add((lang, text))
        s = recs[lang].create_stream()
        pad = np.zeros(int(0.4 * SR), np.float32)
        s.accept_waveform(SR, np.concatenate([pad, clip, pad, pad]))
        recs[lang].decode_stream(s)
        heard = s.result.text.strip()
        ratio = difflib.SequenceMatcher(None, " ".join(words(text)), " ".join(words(heard))).ratio()
        report.append({"lang": lang, "text": text, "heard": heard, "sim": round(ratio, 3)})
    report.sort(key=lambda r: r["sim"])
    with open(os.path.join(work, "asr_report.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=1)
    for r in report[:60]:
        print(f"  {r['sim']:.2f} [{r['lang']}] {r['text']}  →  {r['heard']}")


def contact_sheets(items, pdir):
    os.makedirs(pdir, exist_ok=True)
    keys = []
    for it in items:
        if not keys or keys[-1] != it["png"]:
            keys.append(it["png"])
    tw, th, cols = 480, 270, 4
    per = cols * 4
    for s in range(0, len(keys), per):
        sheet = Image.new("RGB", (tw * cols, th * 4), "white")
        for j, k in enumerate(keys[s:s + per]):
            im = Image.open(k).convert("RGB").resize((tw, th), Image.LANCZOS)
            sheet.paste(im, ((j % cols) * tw, (j // cols) * th))
        sheet.save(os.path.join(pdir, f"sheet_{s // per:03d}.jpg"), quality=80)
    print(f"Übersichtsbilder: {pdir} ({len(keys)} Bilder)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cache", default=engine.DEFAULT_CACHE)
    ap.add_argument("--out", default=os.path.join(HERE, "output", "goethe_a2_sprechen_tuerkisch.mp4"))
    ap.add_argument("--preview", action="store_true")
    ap.add_argument("--only", type=str, default="", help="nur diese Kapitel (z. B. „1“ oder „0,2“)")
    ap.add_argument("--asr", action="store_true")
    ap.add_argument("--no-parts", action="store_true")
    ap.add_argument("--crf", type=int, default=23)
    ap.add_argument("--preset", default="slow")
    ap.add_argument("--gop", type=int, default=60, help="Sekunden zwischen Keyframes")
    ap.add_argument("--abr", default="40k", help="Audio-Bitrate")
    args = ap.parse_args()

    work = os.path.join(HERE, "build")
    os.makedirs(work, exist_ok=True)
    t0 = time.time()
    chapters = inhalt.build()
    if args.only:
        keep = {int(x) for x in args.only.split(",")}
        chapters = [c for i, c in enumerate(chapters) if i in keep]
        args.no_parts = True
        if args.out.endswith("goethe_a2_sprechen_tuerkisch.mp4"):
            args.out = os.path.join(work, f"test_{args.only.replace(',', '_')}.mp4")
    slides = [s for ch in chapters for s in ch]
    ensure_voices(args.cache)
    engine.ensure_assets(args.cache, needed_emoji(slides))
    sp = Speech(args.cache)
    items = build_items(slides, sp)
    total = sum(it["dur"] for it in items)
    print(f"{len(slides)} Folien, {len(items)} Abschnitte, Länge {total / 60:.1f} min (Audio {time.time() - t0:.0f}s)")
    if args.asr:
        asr_check(sp, args.cache, work)
    over = render_images(slides, items, work, args.cache)
    if over:
        print(f"  {over} Abschnitte mit Überlauf!")
    if args.preview:
        contact_sheets(items, os.path.join(work, "preview"))
        return
    wav = os.path.join(work, "audio.wav")
    audio = np.concatenate([it["audio"] for it in items])
    peak = float(np.abs(audio).max())
    if peak > 0.97:
        audio *= 0.97 / peak
    write_wav(wav, audio)
    meta = os.path.join(work, "chapters.txt")
    marks, total = write_chapters(meta, items)
    for st, name in marks:
        print(f"  {int(st // 60):02d}:{int(st % 60):02d}  {name}")
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    encode(items, wav, meta, args.out, marks, args.crf, args.preset, args.gop, args.abr)
    print(f"Fertig: {args.out} ({os.path.getsize(args.out) / 1e6:.1f} MB, {time.time() - t0:.0f}s)")
    if not args.no_parts and len(marks) > 1:
        pdir = os.path.join(os.path.dirname(args.out), "kapitel")
        os.makedirs(pdir, exist_ok=True)
        for p in split_parts(args.out, marks, total, pdir):
            print(f"  Kapitel: {p} ({os.path.getsize(p) / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
