#!/usr/bin/env python3
"""
Türkisch A1 – der komplette Kurs: ein langes Lernvideo (Deutsch → Türkisch) mit Aussprache.

Inhalt: Alphabet & Aussprache, Vokalharmonie, alle A1-Themen mit Wortschatz (über 1000 Wörter und
Sätze), die ganze A1-Grammatik mit Tabellen, Beispielsätze zum Nachsprechen, Dialoge, Übungen nach
jeder Lektion und ein Abschlusstest. Jede Lektion wird als eigenes Video gerendert und dann zum
Gesamtvideo (mit Kapitelmarken) und zu Teilen unter 100 MB zusammengefügt.

Aufruf:
    pip install -r ../requirements.txt
    python make_video.py                    # alles rendern und zusammenfügen (output/)
    python make_video.py --jobs 3           # Lektionen parallel rendern
    python make_video.py --only 3,4         # nur diese Lektionen (neu) rendern
    python make_video.py --preview --only 3 # Standbilder zur Kontrolle (build/preview/)
    python make_video.py --stats            # nur Länge je Lektion ausgeben
    python make_video.py --verify --takes 4 # Aussprache aller türkischen Aufnahmen mit Whisper prüfen
                                            # (beste von bis zu 4 Aufnahmen wird gespeichert)
"""
from __future__ import annotations

import argparse
import hashlib
import importlib
import json
import multiprocessing as mp
import os
import subprocess
import sys
import time
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import kurs  # noqa: E402
from kurs import E  # noqa: E402
from lektionen import LESSONS  # noqa: E402

BUILD = os.path.join(HERE, "build")
OUT = os.path.join(HERE, "output")
FULL_NAME = "tuerkisch_a1_komplettkurs.mp4"
TITLE = "Türkisch A1 – der komplette Kurs (Deutsch → Türkisch)"
PART_LIMIT = 92e6  # Bytes je Teil (GitHub erlaubt max. 100 MB pro Datei)
AUDIO_KBPS = 64

BASE_EMOJIS = [v[0] for v in kurs.STATUS.values()] + ["💡", "✅", "🎧", "🇩🇪", "🇹🇷", "🗣", "📚", "✍", "🎉",
                                                       "🏆", "⭐"]


def build_lesson(K, idx):
    mod = importlib.import_module(f"lektionen.{LESSONS[idx]}")
    return mod.build(K, idx)


def src_hash(idx):
    h = hashlib.sha1()
    for p in [os.path.join(HERE, "kurs.py"), os.path.join(HERE, "lektionen", "__init__.py"),
              os.path.join(HERE, "lektionen", LESSONS[idx] + ".py"), os.path.join(kurs.REPO, "lernvideo", "engine.py")]:
        with open(p, "rb") as f:
            h.update(f.read())
    return h.hexdigest()[:16]


def paths(idx):
    d = os.path.join(BUILD, "lessons")
    os.makedirs(d, exist_ok=True)
    b = os.path.join(d, f"L{idx:02d}")
    return b + ".mp4", b + ".wav", b + ".json"


_K = None


def _init(cache, crf):
    global _K
    _K = (kurs.Kurs(cache), crf)


def _render(idx):
    K, crf = _K
    v, w, j = paths(idx)
    L = build_lesson(K, idx)
    total = kurs.render_lesson(K, L, v, w, crf, log=lambda s: print(s, flush=True))
    meta = {"idx": idx, "num": L.num, "de": L.de, "tr": L.tr, "total": total,
            "marks": kurs.lesson_marks(L), "hash": src_hash(idx)}
    with open(j, "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=1)
    return idx, total


def up_to_date(idx):
    v, w, j = paths(idx)
    if not (os.path.exists(v) and os.path.exists(w) and os.path.exists(j)):
        return False
    with open(j, encoding="utf-8") as f:
        return json.load(f).get("hash") == src_hash(idx)


def fmt(t):
    t = int(t)
    return f"{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}" if t >= 3600 else f"{t // 60:02d}:{t % 60:02d}"


def write_meta(path, marks, total):
    lines = [";FFMETADATA1", f"title={TITLE}"]
    for i, (st, name) in enumerate(marks):
        end = marks[i + 1][0] if i + 1 < len(marks) else total
        lines += ["[CHAPTER]", "TIMEBASE=1/1000", f"START={int(round(st * 1000))}", f"END={int(round(end * 1000))}",
                  f"title={name}"]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def mux(metas, out, label):
    """Lektionsvideos (ohne Ton) aneinanderhängen und mit dem Ton der Lektionen zu einer MP4 verbinden."""
    tag = os.path.splitext(os.path.basename(out))[0]
    lst = os.path.join(BUILD, f"{tag}_list.txt")
    wav = os.path.join(BUILD, f"{tag}.wav")
    meta = os.path.join(BUILD, f"{tag}_chapters.txt")
    with open(lst, "w") as f:
        for m in metas:
            f.write(f"file '{paths(m['idx'])[0]}'\n")
    marks, t = [], 0.0
    with wave.open(wav, "wb") as wo:
        wo.setnchannels(1)
        wo.setsampwidth(2)
        wo.setframerate(kurs.SR)
        for m in metas:
            with wave.open(paths(m["idx"])[1]) as wi:
                wo.writeframes(wi.readframes(wi.getnframes()))
            marks += [(t + st, name) for st, name in m["marks"]]
            t += m["total"]
    write_meta(meta, marks, t)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav, "-i", meta,
           "-map", "0:v", "-map", "1:a", "-map_metadata", "2", "-map_chapters", "2", "-c:v", "copy",
           "-c:a", "aac", "-b:a", f"{AUDIO_KBPS}k", "-ac", "1", "-ar", "44100",
           "-metadata", f"title={TITLE}{label}", "-metadata", "language=deu", "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    os.remove(wav)
    return marks, t


def assemble(metas):
    os.makedirs(OUT, exist_ok=True)
    full = os.path.join(OUT, FULL_NAME)
    marks, total = mux(metas, full, "")
    print(f"Gesamtvideo: {full}  ({os.path.getsize(full) / 1e6:.0f} MB, {fmt(total)})")
    # Teile unter 100 MB (für GitHub): Lektionen nach Größe gruppieren
    parts, cur, size = [], [], 0.0
    for m in metas:
        s = os.path.getsize(paths(m["idx"])[0]) + m["total"] * AUDIO_KBPS * 1000 / 8 * 1.02
        if cur and size + s > PART_LIMIT:
            parts.append(cur)
            cur, size = [], 0.0
        cur.append(m)
        size += s
    if cur:
        parts.append(cur)
    pdir = os.path.join(OUT, "teile")
    os.makedirs(pdir, exist_ok=True)
    for old in os.listdir(pdir):
        if old.endswith(".mp4"):
            os.remove(os.path.join(pdir, old))
    info = []
    for i, p in enumerate(parts, 1):
        a, b = p[0]["num"], p[-1]["num"]
        name = f"teil{i:02d}_lektion_{a:02d}-{b:02d}.mp4"
        out = os.path.join(pdir, name)
        _, t = mux(p, out, f" – Teil {i}")
        info.append((name, a, b, t, os.path.getsize(out)))
        print(f"  Teil {i}: Lektion {a}–{b}, {fmt(t)}, {os.path.getsize(out) / 1e6:.0f} MB")
    with open(os.path.join(OUT, "kapitel.json"), "w", encoding="utf-8") as f:
        json.dump({"total": total, "marks": marks, "parts": info}, f, ensure_ascii=False, indent=1)
    print("\nKapitel:")
    for st, name in marks:
        print(f"  {fmt(st)}  {name}")


def preview(K, idxs):
    pdir = os.path.join(BUILD, "preview")
    os.makedirs(pdir, exist_ok=True)
    for idx in idxs:
        L = build_lesson(K, idx)
        steps, nfr, total = kurs.timeline(L)
        seen = {}
        for k, st in enumerate(steps):
            key = type(st.slide).__name__
            last_of_slide = k + 1 == len(steps) or steps[k + 1].slide is not st.slide
            if not last_of_slide and st.status not in ("think", "speak"):
                continue
            seen[key] = seen.get(key, 0) + 1
            if seen[key] > 3:
                continue
            im = kurs.compose(K, L, st, st.t0 / total)
            im.save(os.path.join(pdir, f"L{idx:02d}_{k:04d}_{key}.png"))
        print(f"Lektion {idx}: {total / 60:.1f} min – Vorschau in {pdir}")


def check_glyphs(K, idxs):
    """Warnt vor Zeichen, die die Schrift nicht hat (z. B. Emojis im Text)."""
    from fontTools.ttLib import TTFont
    cmap = TTFont(os.path.join(K.cache, "fonts", "Poppins-Bold.ttf")).getBestCmap()
    bad = {}
    import re

    def strings(o, depth=0):
        if isinstance(o, str):
            yield o
        elif isinstance(o, (list, tuple)) and depth < 4:
            for x in o:
                yield from strings(x, depth + 1)
        elif isinstance(o, kurs.Word):
            yield from (s for s in (o.de, o.tr, o.note, o.ex, o.ex_de) if s)

    skip = {"people", "emo", "icon"}
    for idx in idxs:
        L = build_lesson(K, idx)
        texts = [L.tr, L.de, L.short]
        for sl in L.slides:
            for k, v in vars(sl).items():
                if k not in skip:
                    texts += list(strings(v))
            if isinstance(sl, kurs.DialogSlide):
                texts += [p[0] for p in sl.people.values()]
        for t in texts:
            for ch in re.sub(r"[«»\[\]*→\s]", "", t):
                if ord(ch) not in cmap:
                    bad.setdefault(ch, set()).add(idx)
    return bad


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cache", default=E.DEFAULT_CACHE)
    ap.add_argument("--only", help="Lektionen, z. B. 3,4,7")
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--crf", type=int, default=23)
    ap.add_argument("--preview", action="store_true")
    ap.add_argument("--stats", action="store_true")
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--takes", type=int, default=4)
    ap.add_argument("--no-assemble", action="store_true")
    ap.add_argument("--force", action="store_true", help="auch unveränderte Lektionen neu rendern")
    args = ap.parse_args()

    idxs = list(range(len(LESSONS))) if not args.only else [int(x) for x in args.only.split(",")]
    E.ensure_assets(args.cache, [])
    kurs.fetch_emojis(args.cache, BASE_EMOJIS)
    if args.verify:
        E.ensure_whisper(args.cache)
    t0 = time.time()
    K = kurs.Kurs(args.cache, verify=args.verify, takes=args.takes)

    # Aufbau: Sprachaufnahmen erzeugen/prüfen, Emojis laden, Längen berechnen
    totals = {}
    for idx in idxs:
        L = build_lesson(K, idx)
        totals[idx] = kurs.timeline(L)[2]
        print(f"  {idx:2d} {L.de:<45s} {totals[idx] / 60:5.1f} min  ({len(L.slides)} Folien)", flush=True)
    print(f"Summe: {fmt(sum(totals.values()))}  (Aufbau {time.time() - t0:.0f}s)")
    kurs.fetch_emojis(args.cache, K.emojis)
    bad = check_glyphs(K, idxs)
    for ch, ls in bad.items():
        print(f"  ! Zeichen {ch!r} (U+{ord(ch):04X}) fehlt in der Schrift – Lektion {sorted(ls)}")
    if args.verify:
        rep = K.sp.tr_voices["tr"].report + K.sp.tr_voices["tr2"].report
        uniq = list({(r["text"], r["length_scale"]): r for r in rep}.values())
        exact = [r for r in uniq if r["exact"]]
        print(f"Aussprache-Check: {len(exact)}/{len(uniq)} Aufnahmen exakt erkannt")
        os.makedirs(BUILD, exist_ok=True)
        with open(os.path.join(BUILD, "aussprache_check.json"), "w", encoding="utf-8") as f:
            json.dump(sorted(uniq, key=lambda r: r["similarity"]), f, ensure_ascii=False, indent=1)
    if args.stats or args.verify:
        return
    if args.preview:
        preview(K, idxs)
        return

    todo = [i for i in idxs if args.force or args.only or not up_to_date(i)]
    todo.sort(key=lambda i: -totals.get(i, 0))
    print(f"Rendere {len(todo)} Lektionen mit {args.jobs} Prozessen …", flush=True)
    t1 = time.time()
    if todo:
        with mp.get_context("fork").Pool(args.jobs, initializer=_init, initargs=(args.cache, args.crf)) as pool:
            for idx, total in pool.imap_unordered(_render, todo):
                print(f"  ✓ Lektion {idx} fertig ({total / 60:.1f} min) – {time.time() - t1:.0f}s", flush=True)
    if args.no_assemble or args.only:
        return
    metas = []
    for i in range(len(LESSONS)):
        with open(paths(i)[2], encoding="utf-8") as f:
            metas.append(json.load(f))
    assemble(metas)
    print(f"Fertig in {fmt(time.time() - t0)}")


if __name__ == "__main__":
    main()
