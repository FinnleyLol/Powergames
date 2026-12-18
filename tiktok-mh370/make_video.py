"""TikTok-Doku „MH370 – spurlos verschwunden“ (1080x1920, 30 fps).

    python make_video.py                 # komplettes Video rendern
    python make_video.py --stills 3.5,12 # nur einzelne Standbilder (build/still_*.png)
    python make_video.py --range 10 20   # nur einen Ausschnitt rendern (Vorschau)
"""
import argparse
import json
import math
import multiprocessing as mp
import os
import random
import subprocess
import sys
from functools import lru_cache

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageOps

from doku import *  # noqa: F401,F403
import doku

BUILD = os.path.join(HERE, "build")
OUT = os.path.join(HERE, "output")
VOICE = os.path.join(ASSETS, "audio", "voice.mp3")
DUR = 75.3
MEDIA = os.path.join(ASSETS, "media")


def media(*names):
    """Erstes vorhandene Bild aus einer Liste (Fallbacks)."""
    for n in names:
        if os.path.exists(os.path.join(MEDIA, n)):
            return n
    if os.environ.get("ALLOW_MISSING"):
        print("WARNUNG: fehlt", names, file=sys.stderr)
        return "mro_errera.jpg"
    raise FileNotFoundError(names)


# ====================================================================== Text-Helfer
@lru_cache(maxsize=1024)
def T(text, f="anton", size=100, color=WHITE, weight=None, tracking=0, stroke=0, glow_r=0, glow_s=1.4,
      glow_c=None, stroke_fill=(0, 0, 0)):
    img = text_img(text, font(f, size, weight), color, tracking, stroke, stroke_fill)
    if glow_r:
        img = glow(img, glow_r, glow_s, glow_c)
    return img


def anim_text(canvas, img, cx, cy, t, t0, kind="pop", dur=None, rot=0.0):
    if t < t0:
        return
    if kind == "pop":
        place(canvas, img, cx, cy, pop(t, t0, dur or 0.38), rot)
    elif kind == "slam":
        k = ease_out_cubic(prog(t, t0, t0 + (dur or 0.18)))
        place(canvas, img, cx, cy, lerp(2.2, 1.0, k), rot, alpha=min(1, k * 2))
    elif kind == "rise":
        k = ease_out_cubic(prog(t, t0, t0 + (dur or 0.4)))
        place(canvas, img, cx, cy + (1 - k) * 70, 1.0, rot, alpha=k)
    elif kind == "fade":
        place(canvas, img, cx, cy, 1.0, rot, alpha=fade(t, t0, dur or 0.3))
    elif kind == "wipe":
        k = ease_out_cubic(prog(t, t0, t0 + (dur or 0.35)))
        w = max(1, int(img.width * k))
        place(canvas, img.crop((0, 0, w, img.height)), cx - img.width / 2 + w / 2, cy, 1.0, rot)


def typed(text, t, t0, cps=24):
    n = int((t - t0) * cps)
    return text[: max(0, min(len(text), n))]


@lru_cache(maxsize=64)
def stamp(text, size=130, color=RED, seed=1, f="anton"):
    """Roter Gummistempel mit Rahmen und rauer Struktur."""
    t = text_img(text, font(f, size), color + (255,), tracking=6, pad=0)
    pad = int(size * 0.28)
    w, h = t.width + 2 * pad, t.height + 2 * pad
    img = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    lw = max(6, size // 14)
    d.rounded_rectangle((10, 10, w + 10, h + 10), radius=size // 8, outline=color + (255,), width=lw)
    d.rounded_rectangle((10 + lw * 2, 10 + lw * 2, w + 10 - lw * 2, h + 10 - lw * 2), radius=size // 10,
                        outline=color + (255,), width=max(2, lw // 3))
    img.alpha_composite(t, (10 + pad, 10 + pad))
    n = noise_field(img.width, img.height, 10, seed, 3)
    speck = np.random.default_rng(seed).random((img.height, img.width))
    keep = ((n > 0.33) & (speck > 0.08)).astype(np.float32) * 0.92 + 0.08 * (n > 0.2)
    a = np.asarray(img.getchannel("A"), np.float32) * keep
    img.putalpha(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "L"))
    return img


def slam_stamp(canvas, img, cx, cy, t, t0, rot=-8):
    if t < t0:
        return
    k = ease_out_cubic(prog(t, t0, t0 + 0.14))
    place(canvas, img, cx, cy, lerp(2.4, 1.0, k), rot, alpha=min(1, 0.2 + k))


def chalk(text, size=70, color=(235, 235, 228), seed=2):
    """Handgeschriebene Kreide-Notiz (wie „Millionär“ im Referenzvideo)."""
    img = text_img(text, font("marker", size), color + (255,), pad=6)
    n = noise_field(img.width, img.height, 6, seed, 2)
    a = np.asarray(img.getchannel("A"), np.float32) * np.clip((n - 0.18) * 2.2, 0.35, 1)
    img.putalpha(Image.fromarray(a.astype(np.uint8), "L"))
    return img


def chalk_arrow(w=220, h=90, color=(235, 235, 228), flip=False):
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    pts = [(10, 20), (40, h - 25), (w * 0.5, h - 18), (w - 20, h - 30)]
    d.line(pts, fill=color + (255,), width=7, joint="curve")
    d.line([(w - 20, h - 30), (w - 55, h - 58)], fill=color + (255,), width=7)
    d.line([(w - 20, h - 30), (w - 60, h - 10)], fill=color + (255,), width=7)
    if flip:
        img = img.transpose(Image.FLIP_LEFT_RIGHT)
    return img


def check_badge(ok=True, size=56):
    name = "circle-check" if ok else "circle-x"
    col = GREEN if ok else RED_GLOW
    return glow_icon(name, size, col, 2.2, 8, 1.6)


# ====================================================================== Kamera-Helfer
def cam_keys(keys, t):
    if t <= keys[0][0]:
        return keys[0][1:]
    for k0, k1 in zip(keys, keys[1:]):
        if t <= k1[0]:
            x = ease_in_out((t - k0[0]) / (k1[0] - k0[0]))
            return tuple(lerp(a, b, x) for a, b in zip(k0[1:], k1[1:]))
    return keys[-1][1:]


class Cam:
    """Kamera über einer Weltebene + Umrechnung Welt -> Bildschirm."""

    def __init__(self, cx, cy, zoom, rot):
        self.cx, self.cy, self.zoom, self.rot = cx, cy, zoom, rot
        r = math.radians(rot)
        self.cs, self.sn = math.cos(r), math.sin(r)

    def screen(self, x, y):
        dx, dy = x - self.cx, y - self.cy
        return (W / 2 + (self.cs * dx + self.sn * dy) * self.zoom, H / 2 + (-self.sn * dx + self.cs * dy) * self.zoom)

    def view(self, world, resample=Image.BILINEAR):
        return camera(world, self.cx, self.cy, self.zoom, self.rot, resample=resample)


def drift_cam(keys, t, seed=0, amp=10, rot_amp=0.4, shakes=()):
    cx, cy, z, r = cam_keys(keys, t)
    cx += wobble(t, seed, amp)
    cy += wobble(t, seed + 3, amp)
    r += wobble(t, seed + 7, rot_amp, 0.5)
    for (ts, a) in shakes:
        sx, sy = shake(t, ts, 0.5, a, seed + 11)
        cx += sx / z
        cy += sy / z
    return Cam(cx, cy, z, r)


def glow_overlay(base_rgb, overlay, radius=12, strength=1.8):
    """Overlay mit Leuchten über ein RGB-Bild legen (Glow in halber Auflösung)."""
    small = overlay.resize((overlay.width // 2, overlay.height // 2), Image.BILINEAR)
    bl = small.filter(ImageFilter.GaussianBlur(radius / 2)).resize(overlay.size, Image.BILINEAR)
    bl.putalpha(bl.getchannel("A").point(lambda v: min(255, int(v * strength))))
    out = base_rgb.convert("RGBA")
    out.alpha_composite(bl)
    out.alpha_composite(overlay)
    return out


def darken(img, k):
    return ImageEnhance.Brightness(img).enhance(k)


def grad_v(w, h, top_a, bot_a, color=(0, 0, 0)):
    a = np.linspace(top_a, bot_a, h, dtype=np.float32)[:, None].repeat(w, 1)
    img = Image.new("RGBA", (w, h), color + (0,))
    img.putalpha(Image.fromarray((a * 255).astype(np.uint8), "L"))
    return img


# ====================================================================== Videoclips
class VideoClip:
    """Ausschnitt eines Videos, einmal dekodiert und als Rohdaten im build-Ordner abgelegt."""

    def __init__(self, name, ss, dur, size=(1080, 608)):
        self.name, self.ss, self.dur, self.size = name, ss, dur, size
        self.ok = False

    def prepare(self):
        src = os.path.join(MEDIA, self.name)
        if not os.path.exists(src):
            return
        w, h = self.size
        raw = os.path.join(BUILD, f"clip_{os.path.splitext(self.name)[0]}_{self.ss}_{self.dur}_{w}x{h}.raw")
        if not os.path.exists(raw):
            vf = f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},fps={FPS}"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(self.ss), "-t", str(self.dur), "-i", src,
                            "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", raw], check=True)
        n = os.path.getsize(raw) // (w * h * 3)
        if n < 2:
            return
        self.frames = np.memmap(raw, np.uint8, "r", shape=(n, h, w, 3))
        self.ok = True

    def frame(self, lt):
        i = int(clamp(lt * FPS, 0, len(self.frames) - 1))
        return Image.fromarray(np.array(self.frames[i]), "RGB")


# ====================================================================== Szenen-Basis
class Scene:
    kin, tin = "cut", 0.0  # Übergang hinein

    def __init__(self, t0, t1, kin=None, tin=None):
        self.t0, self.t1 = t0, t1
        if kin:
            self.kin = kin
        if tin is not None:
            self.tin = tin

    def prepare(self):
        pass

    def render(self, t):
        raise NotImplementedError


# ---------------------------------------------------------------------- A1: Foto-Hook
class PhotoHook(Scene):
    def prepare(self):
        ph = grade(load_photo(media("mro_errera.jpg")), sat=0.75, contrast=1.1, bright=0.95)
        self.bg = darken(soft_blur(cover(ph, 1300, 2300, 0.45, 0.5), 14), 0.38)
        self.ph = ph
        self.band = cover(ph, 1500, 1000, 0.42, 0.55)
        self.lbl = T("BOEING 777-200ER · 9M-MRO", "mono", 30, (230, 230, 230), 600)

    def render(self, t):
        lt = t - self.t0
        z = lerp(1.06, 1.0, ease_out_cubic(lt / 2.6))
        canvas = camera(self.bg, 650 + lt * 12, 1150, z).convert("RGBA")
        k = ease_out_expo(prog(lt, 0, 0.6))
        s = lerp(1.25, 0.84, k) + lt * 0.06
        bx = 560 - lt * 75
        band = self.band
        bw_, bh = int(band.width * s), int(band.height * s)
        band_s = band.resize((bw_, bh), Image.BILINEAR)
        top = 900 - bh // 2
        place(canvas, shadow(band_s.convert("RGBA"), 20, (0, 20), 0.8), bx, top + bh / 2 + 0)
        # dünner weißer Rahmen oben/unten
        d = ImageDraw.Draw(canvas)
        d.line([(0, top), (W, top)], fill=(240, 240, 240, 200), width=3)
        d.line([(0, top + bh), (W, top + bh)], fill=(240, 240, 240, 200), width=3)
        # Typo-Label
        lbl = T(typed("BOEING 777-200ER · 9M-MRO", lt, 0.5, 30), "mono", 30, (235, 235, 235), 600)
        canvas.alpha_composite(lbl, (60, top - 62))
        if int(lt * 3) % 2 == 0:
            d.rectangle((60 + lbl.width + 4, top - 56, 60 + lbl.width + 20, top - 24), fill=(235, 235, 235, 255))
        # Hook-Text oben
        anim_text(canvas, T("STELL DIR VOR …", "anton", 120, WHITE, glow_r=10, glow_s=0.6), 540, 300, lt, 0.05, "rise")
        rgb = canvas.convert("RGB")
        if lt < 0.12:  # weißer Blitz am Anfang
            rgb = Image.blend(rgb, Image.new("RGB", (W, H), (255, 255, 255)), 1 - lt / 0.12)
        return rgb


# ---------------------------------------------------------------------- Karten-Singletons
_MAPS = {}


def asia_map():
    if "asia" not in _MAPS:
        p = MapProj(90, 118, -8, 24, 80)
        _MAPS["asia"] = (p, render_map(p))
    return _MAPS["asia"]


def wide_map():
    if "wide" not in _MAPS:
        p = MapProj(25, 132, -46, 26, 56)
        _MAPS["wide"] = (p, render_map(p))
    return _MAPS["wide"]


KUL = (101.71, 2.74)
IGARI = (103.585, 6.936)
PENANG = (100.27, 5.29)
LAST_RADAR = (97.7, 6.75)
PEK_DIR = (109.5, 16.5)
SOUTH_PATH = [LAST_RADAR, (95.4, 5.9), (93.9, 2.5), (93.3, -4), (93.2, -12), (93.6, -21), (94.2, -28), (94.8, -34.3)]
KNOWN_PATH = [KUL, (102.4, 4.4), IGARI, (103.3, 6.9), (102.3, 6.4), (101.0, 5.7), PENANG, (99.0, 6.2), LAST_RADAR]


def plane_sprite(size=90, color=WHITE):
    return glow_icon("plane-filled", size, color, 1.5, 10, 1.6)


def rot_toward(p0, p1):
    return -math.degrees(math.atan2(p1[1] - p0[1], p1[0] - p0[0]))


def path_point(pts, frac):
    sub = partial(pts, frac)
    p = sub[-1]
    q = sub[-2] if len(sub) > 1 else pts[1]
    if len(sub) == 1:
        q, p = pts[0], pts[1]
        return pts[0], rot_toward(q, p)
    return p, rot_toward(q, p)


# ---------------------------------------------------------------------- A2: Verschwinden
class Vanish(Scene):
    def prepare(self):
        self.proj, self.map = asia_map()

    def render(self, t):
        lt = t - self.t0
        pts_w = [self.proj(*KUL), self.proj(102.6, 4.9), self.proj(*IGARI), self.proj(106.0, 10.5)]
        frac = lerp(0.25, 0.75, ease_in_out(prog(t, self.t0 - 0.3, self.t1)))
        (px, py), ang = path_point(pts_w, frac)
        cam = drift_cam([(self.t0, px + 60, py - 150, 1.15, -3), (self.t1, px + 30, py - 120, 1.32, -1)], t, 4, 8,
                        shakes=[(3.04, 26), (3.72, 18)])
        sx_, sy_ = shake(t, 3.04, 0.5, 26, 3)
        sx2, sy2 = shake(t, 3.72, 0.5, 18, 4)
        cam = Cam(px + 40 + wobble(t, 4, 6) + sx_ + sx2, py - 140 + wobble(t, 5, 6) + sy_ + sy2, cam.zoom, cam.rot)
        base = cam.view(self.map)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        trail = [cam.screen(*p) for p in partial(pts_w, frac)]
        ahead = [cam.screen(*p) for p in pts_w]
        d = ImageDraw.Draw(ov)
        doku._dashed(d, ahead, (255, 255, 255, 70), 3, (14, 12))
        if len(trail) > 1:
            d.line(trail, fill=RED_GLOW + (255,), width=7, joint="curve")
        sx, sy = cam.screen(px, py)
        visible = True
        if t > 3.72:
            visible = (t < 4.15) and (int(t * 26) % 3 != 0)
        if visible:
            place(ov, plane_sprite(110), sx, sy, 1.0, ang + cam.rot * 0)
        if t > 3.72:  # Ping-Ring beim Verschwinden
            k = prog(t, 3.72, 4.4)
            r = 30 + 260 * ease_out_cubic(k)
            d.ellipse((sx - r, sy - r, sx + r, sy + r), outline=RED_GLOW + (int(255 * (1 - k)),), width=5)
            if t > 4.1:
                q = T("?", "anton", 150, RED_GLOW, glow_r=14, glow_s=1.5)
                place(ov, q, sx, sy, pop(t, 4.1, 0.3))
        out = glow_overlay(base, ov, 14, 1.6)
        anim_text(out, T("SPURLOS", "anton", 230, WHITE, glow_r=16, glow_s=0.8), 540, 400, t, 3.04, "slam")
        anim_text(out, T("VERSCHWUNDEN", "anton", 128, RED_GLOW, glow_r=16, glow_s=1.0), 540, 610, t, 3.72, "slam")
        rgb = out.convert("RGB")
        if 3.72 <= t < 4.05:
            rgb = glitch(rgb, 0.8 * (1 - prog(t, 3.72, 4.05)), int(t * 30))
        return rgb


# ---------------------------------------------------------------------- B: Akte / Wahre Geschichte
class CaseFile(Scene):
    def prepare(self):
        self.wall = wall_texture(1400, 2400, 21).convert("RGBA")
        doc = paper_card(760, 1000, 31, (232, 228, 216), torn="", jag=0)
        d = ImageDraw.Draw(doc)
        f = font("type", 64)
        d.text((60, 60), "FALL: MH370", font=f, fill=INK)
        d.line([(60, 150), (700, 150)], fill=INK, width=4)
        fs = font("type", 32)
        lines = ["Datum:      08.03.2014", "Route:      Kuala Lumpur", "            -> Peking",
                 "Maschine:   Boeing 777", "An Bord:    239 Menschen", "Status:     ???"]
        for i, l in enumerate(lines):
            d.text((60, 190 + i * 58), l, font=fs, fill=INK)
        r = random.Random(4)
        for i in range(6):
            y = 560 + i * 62
            w = r.randint(380, 640)
            d.rectangle((60, y, 60 + w, y + 30), fill=(20, 20, 22))
        self.doc = shadow(doc, 18, (12, 22), 0.85)
        folder = Image.new("RGBA", (860, 1120), (0, 0, 0, 0))
        fd = ImageDraw.Draw(folder)
        fd.rounded_rectangle((0, 60, 860, 1120), 18, fill=(178, 142, 88, 255))
        fd.rounded_rectangle((40, 0, 340, 100), 16, fill=(178, 142, 88, 255))
        tex = noise_field(860, 1120, 60, 9, 4)
        a = np.asarray(folder, np.float32)
        a[..., :3] *= (0.85 + 0.3 * tex)[..., None]
        folder = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
        self.folder = shadow(folder, 18, (10, 20), 0.85)
        self.stamp = stamp("WAHRE GESCHICHTE", 104, RED, 3)

    def render(self, t):
        lt = t - self.t0
        world = self.wall.copy()
        k = ease_out_cubic(prog(lt, 0, 0.45))
        place(world, self.folder, 700, 1240 + (1 - k) * 900, 1.0, lerp(-14, -3, k))
        k2 = ease_out_cubic(prog(lt, 0.15, 0.6))
        place(world, self.doc, 720, 1200 + (1 - k2) * 1000, 1.0, lerp(10, 2, k2))
        slam_stamp(world, self.stamp, 700, 1450, t, 5.52, -9)
        cam = drift_cam([(self.t0, 700, 1250, 0.92, 2), (self.t1, 700, 1250, 1.12, -2)], t, 8, 8,
                        shakes=[(5.52, 34)])
        rgb = cam.view(world)
        if t >= 5.52:
            dust = prog(t, 5.52, 5.9)
            if dust < 1:
                rgb = Image.blend(rgb, Image.new("RGB", (W, H), (60, 10, 10)), 0.25 * (1 - dust))
        return rgb


# ---------------------------------------------------------------------- C: Pinnwand Datum/Flug
class BoardIntro(Scene):
    def prepare(self):
        self.wall = wall_texture(2400, 3600, 7).convert("RGBA")
        self.date = note("08.03.2014", font("type", 104), 11, pad=(46, 26))
        self.day = note("SAMSTAG · 00:41 UHR", font("type", 44), 12, pad=(30, 16))
        ph = bw(load_photo(media("mro_2013.jpg")))
        self.photo = photo_card(ph, 900, 600, 13, fx=0.42)
        self.tape = tape(170, 50, 3, 4)
        self.flight = note("FLUG MH370", font("type", 128), 14, pad=(50, 30))
        self.route = note(["KUALA LUMPUR", "-> PEKING"], font("mono", 54, 700), 15, pad=(36, 22), dark=True)
        self.chalk = chalk("Boeing 777", 76)
        self.arrow = chalk_arrow(230, 100, flip=True)
        self.pin = pin(15)

    def render(self, t):
        world = self.wall.copy()
        P = {"date": (680, 880), "photo": (1500, 1500), "flight": (1300, 2200), "route": (1700, 2520)}
        pins = {"date": (680, 820), "photo": (1500, 1215), "flight": (1300, 2130), "route": (1700, 2440)}
        if t > 8.9:
            string_line(world, pins["date"], pins["photo"], ease_out_cubic(prog(t, 8.9, 9.4)), 90)
        if t > 10.25:
            string_line(world, pins["photo"], pins["flight"], ease_out_cubic(prog(t, 10.25, 10.7)), 60)
        if t > 10.7:
            string_line(world, pins["flight"], pins["route"], ease_out_cubic(prog(t, 10.7, 11.1)), 50)
        anim_text(world, self.date, *P["date"], t, 6.8, "pop", rot=-4)
        anim_text(world, self.day, P["date"][0] + 60, P["date"][1] + 170, t, 7.7, "pop", rot=2)
        if t >= 8.82:
            k = ease_out_back(prog(t, 8.82, 9.25), 1.4)
            place(world, self.photo, P["photo"][0], P["photo"][1] + (1 - k) * 120, lerp(1.25, 1.0, k), 3,
                  alpha=min(1, k * 1.5))
            place(world, self.tape, P["photo"][0] - 300, P["photo"][1] - 300, 1.0, 0, alpha=min(1, k))
        anim_text(world, self.chalk, 1120, 1960, t, 9.4, "wipe", 0.4, rot=4)
        anim_text(world, self.arrow, 1660, 1930, t, 9.6, "wipe", 0.3, rot=-16)
        anim_text(world, self.flight, *P["flight"], t, 10.2, "slam", rot=-2)
        anim_text(world, self.route, *P["route"], t, 10.62, "pop", rot=3)
        for k, (x, y) in pins.items():
            tt = {"date": 6.9, "photo": 8.95, "flight": 10.3, "route": 10.7}[k]
            if t >= tt:
                place(world, self.pin, x, y, pop(t, tt, 0.25))
        cam = drift_cam([(self.t0, 700, 900, 1.35, -3), (7.6, 720, 950, 1.3, -2), (8.7, 760, 1050, 1.15, -1),
                         (9.6, 1350, 1450, 0.92, 1.5), (10.2, 1380, 1750, 0.9, 1), (11.0, 1400, 2050, 0.95, -1),
                         (self.t1 + 0.4, 1350, 1950, 0.8, -2)], t, 12, 10, shakes=[(10.2, 22)])
        return cam.view(world)


# ---------------------------------------------------------------------- D: 239 Menschen
class People(Scene):
    COLS, ROWS, SP = 16, 15, 48

    def prepare(self):
        self.bg = wall_texture(1300, 2300, 17)
        self.p_w = glow(icon("user-filled", 40, (235, 235, 235)), 5, 0.9)
        self.p_r = glow(icon("user-filled", 40, RED_GLOW), 6, 1.4)

    def render(self, t):
        lt = t - self.t0
        z = lerp(1.12, 1.0, ease_out_cubic(lt / 3.0))
        canvas = camera(self.bg, 650 + wobble(t, 2, 10), 1150, z, wobble(t, 3, 0.6)).convert("RGBA")
        n = int(round(239 * ease_out_cubic(prog(t, 12.2, 13.45))))
        num = T(str(n), "anton", 330, WHITE, glow_r=18, glow_s=0.8)
        place(canvas, num, 540, 330 + (1 - fade(t, 12.0, 0.3)) * 40, lerp(1.08, 1.0, prog(t, 13.4, 13.7)),
              alpha=fade(t, 12.0, 0.25))
        anim_text(canvas, T("MENSCHEN AN BORD", "mont", 62, (240, 240, 240), 800, 6), 540, 545, t, 13.5, "rise")
        x0 = 540 - (self.COLS - 1) * self.SP / 2
        y0 = 700
        for i in range(239):
            r, c = divmod(i, self.COLS)
            ta = 12.2 + i / 239 * 1.25
            if t < ta:
                break
            s = pop(t, ta, 0.25)
            img = self.p_r if (i >= 227 and t > 14.0) else self.p_w
            place(canvas, img, x0 + c * self.SP, y0 + r * self.SP, s)
        anim_text(canvas, T("227 PASSAGIERE  +  12 CREW", "mono", 36, (255, 120, 120), 700), 540, 620, t, 14.0,
                  "rise")
        return canvas.convert("RGB")


# ---------------------------------------------------------------------- E/F: Flugroute + Kontaktabbruch
class FlightMap(Scene):
    def prepare(self):
        self.proj, self.map = asia_map()
        self.hud = self._hud_bg()

    def _hud_bg(self):
        w, h = 860, 300
        img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        d.rounded_rectangle((0, 0, w - 1, h - 1), 22, fill=(8, 10, 14, 215), outline=(200, 200, 200, 160), width=2)
        return img

    def render(self, t):
        pr = self.proj
        route = [pr(*KUL), pr(102.4, 4.4), pr(*IGARI)]
        planned = [pr(*IGARI), pr(105.8, 9.5), pr(*PEK_DIR)]
        k = ease_in_out(prog(t, self.t0 - 0.2, 19.35))
        (px, py), ang = path_point(route, k)
        cam = drift_cam([(self.t0, px, py, 1.05, 0), (self.t1, px, py, 1.25, 0)], t, 21, 6,
                        shakes=[(19.2, 26), (17.94, 10)])
        cam = Cam(px + 40 + wobble(t, 21, 8), py - 260 + wobble(t, 22, 8), cam.zoom,
                  -4 + wobble(t, 23, 0.5) + shake(t, 19.2, 0.5, 2.5)[0])
        base = cam.view(self.map)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        doku._dashed(d, [cam.screen(*p) for p in planned], (255, 255, 255, 110), 3, (16, 12))
        tr = [cam.screen(*p) for p in partial(route, k)]
        lost = t > 19.2
        if len(tr) > 1:
            d.line(tr, fill=(RED_GLOW if lost else (255, 255, 255)) + (255,), width=6, joint="curve")
        sx, sy = cam.screen(px, py)
        blink = (not lost) or int(t * 8) % 2 == 0
        if blink:
            place(ov, plane_sprite(96, RED_GLOW if lost else WHITE), sx, sy, 1.0, ang + cam.rot)
        kx, ky = cam.screen(*pr(*KUL))
        ov.alpha_composite(map_label("KUALA LUMPUR", 32), (int(kx) - 14, int(ky) - 24))
        if t > 16.6:
            ix, iy = cam.screen(*route[-1])
            place(ov, map_label("IGARI", 30), ix + 70, iy, fade(t, 16.6))
        out = glow_overlay(base, ov, 12, 1.7)
        # HUD oben
        hud = self.hud.copy()
        hd = ImageDraw.Draw(hud)
        hd.text((40, 30), "MH370  KUL -> PEK", font=font("mono", 46, 800), fill=(245, 245, 245))
        hd.text((40, 110), "HÖHE  35.000 ft", font=font("mono", 34, 500), fill=(200, 200, 200))
        hd.text((40, 160), "SPEED 870 km/h", font=font("mono", 34, 500), fill=(200, 200, 200))
        if not lost:
            hd.text((40, 225), "STATUS: NORMAL", font=font("mono", 40, 800), fill=GREEN)
        else:
            on = int(t * 6) % 2 == 0
            hd.text((40, 225), "STATUS: KEIN KONTAKT", font=font("mono", 40, 800),
                    fill=RED_GLOW if on else (140, 30, 30))
        k_h = ease_out_back(prog(t, 15.1, 15.5), 1.4)
        if k_h > 0:
            place(out, hud, 540, 330 - (1 - k_h) * 400, 1.0)
            if not lost and t > 15.6:
                place(out, check_badge(True, 64), 860, 430, pop(t, 16.12, 0.35) * (1 + 0.08 * math.sin(t * 8)))
        # Funkspruch-Karte
        if t > 17.9:
            self._radio(out, t)
        if lost:
            anim_text(out, T("KONTAKT ABGEBROCHEN", "anton", 108, RED_GLOW, glow_r=16, glow_s=1.1), 540, 1240, t,
                      19.72, "slam")
        rgb = out.convert("RGB")
        if 18.66 <= t < 18.9 or 19.2 <= t < 19.45:
            rgb = glitch(rgb, 0.7, int(t * 30))
        if 19.2 <= t < 19.5:
            rgb = Image.blend(rgb, Image.new("RGB", (W, H), (120, 0, 0)), 0.35 * (1 - prog(t, 19.2, 19.5)))
        return rgb

    def _radio(self, out, t):
        w, h = 900, 290
        card = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(card)
        d.rounded_rectangle((0, 0, w - 1, h - 1), 20, fill=(10, 10, 12, 225), outline=(200, 200, 200, 120), width=2)
        d.text((30, 22), "LETZTER FUNKSPRUCH · 01:19 UHR", font=font("mono", 30, 700), fill=(190, 190, 190))
        txt = typed("„Good night, Malaysian three seven zero.“", t, 18.0, 40)
        d.text((30, 70), txt, font=font("type", 37), fill=(245, 245, 245))
        lost = t > 19.2
        amp = 0 if lost else 34 * (0.6 + 0.4 * math.sin(t * 13))
        pts = []
        for x in range(30, w - 30, 4):
            v = math.sin(x * 0.09 + t * 22) * math.sin(x * 0.023 + t * 5) + 0.4 * math.sin(x * 0.31 - t * 31)
            pts.append((x, 205 + v * amp))
        col = RED_GLOW if lost else (120, 255, 170)
        d.line(pts, fill=col + (255,), width=4)
        icon_name = "antenna-bars-off" if lost else "antenna-bars-5"
        card = glow(card, 8, 0.6)
        k = ease_out_back(prog(t, 17.94, 18.3), 1.5)
        place(out, card, 540, 1000 + (1 - k) * 600, 1.0, alpha=min(1, k * 2))
        place(out, glow_icon(icon_name, 70, col, 2.0, 8, 1.6), 910, 900 + (1 - k) * 600)


# ---------------------------------------------------------------------- G: Radar
class Radar(Scene):
    R = 420
    C = (540, 800)
    COL = (80, 255, 160)

    def prepare(self):
        R = self.R
        size = 2 * R + 80
        base = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        d = ImageDraw.Draw(base)
        c = size // 2
        d.ellipse((c - R, c - R, c + R, c + R), fill=(4, 22, 14, 255), outline=self.COL + (220,), width=4)
        for f in (0.25, 0.5, 0.75):
            r = R * f
            d.ellipse((c - r, c - r, c + r, c + r), outline=self.COL + (70,), width=2)
        d.line([(c - R, c), (c + R, c)], fill=self.COL + (55,), width=2)
        d.line([(c, c - R), (c, c + R)], fill=self.COL + (55,), width=2)
        for a in range(0, 360, 10):
            ra = math.radians(a)
            r0 = R - (22 if a % 30 == 0 else 12)
            d.line([(c + r0 * math.cos(ra), c + r0 * math.sin(ra)), (c + R * math.cos(ra), c + R * math.sin(ra))],
                   fill=self.COL + (160,), width=2)
        # Küstenlinien-Andeutung
        rng = random.Random(3)
        for _ in range(240):
            a = rng.random() * 6.283
            r = R * (0.2 + 0.75 * rng.random())
            x, y = c + r * math.cos(a), c + r * math.sin(a)
            d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=self.COL + (rng.randint(15, 60),))
        self.base = glow(base, 10, 0.7)
        # Sweep-Keil
        yy, xx = np.mgrid[0:size, 0:size].astype(np.float32) - c
        ang = np.arctan2(yy, xx)
        rr = np.hypot(xx, yy)
        behind = np.mod(-ang, 2 * np.pi)
        a = np.clip(1 - behind / (np.pi * 0.55), 0, 1) ** 2.2 * 150 * (rr < R)
        sw = np.zeros((size, size, 4), np.uint8)
        sw[..., 0], sw[..., 1], sw[..., 2] = self.COL
        sw[..., 3] = a.astype(np.uint8)
        self.sweep = Image.fromarray(sw, "RGBA")
        self.size = size
        self.blip_angle = math.radians(-50)
        self.blip_r = 0.52

    def render(self, t):
        lt = t - self.t0
        canvas = Image.new("RGBA", (W, H), (6, 8, 9, 255))
        canvas.alpha_composite(wall_texture(W, H, 5, (8, 10, 10), 6).convert("RGBA"))
        rad = Image.new("RGBA", (self.size, self.size), (0, 0, 0, 0))
        rad.alpha_composite(self.base)
        period = 1.6
        sweep_a = (lt / period) * 2 * math.pi - 1.0
        rad.alpha_composite(self.sweep.rotate(-math.degrees(sweep_a), resample=Image.BILINEAR))
        c = self.size // 2
        d = ImageDraw.Draw(rad)
        # Ziel-Echos
        targets = [(self.blip_angle, self.blip_r, "MH370 · FL350", True), (math.radians(150), 0.7, "", False),
                   (math.radians(70), 0.35, "", False), (math.radians(-160), 0.82, "", False)]
        for (ba, br, label, main) in targets:
            since = ((sweep_a - ba) % (2 * math.pi)) / (2 * math.pi) * period
            last_hit = t - since
            if main and last_hit > 21.62:  # nach dem Verschwinden: kein neues Echo mehr
                last_hit -= math.ceil((last_hit - 21.62) / period) * period
            age = t - last_hit
            inten = max(0.0, 1 - age / (period * 0.95))
            x, y = c + br * self.R * math.cos(ba), c + br * self.R * math.sin(ba)
            if inten > 0:
                r = 11 if main else 7
                col = self.COL if not (main and t > 21.62) else (255, 90, 90)
                d.ellipse((x - r, y - r, x + r, y + r), fill=col + (int(255 * inten),))
            if main and label:
                gone = t > 22.0
                txt = label if not gone else "SIGNAL WEG"
                col = (190, 255, 210) if not gone else RED_GLOW
                if not gone or int(t * 5) % 2 == 0:
                    d.line([(x + 14, y - 14), (x + 70, y - 70)], fill=col + (200,), width=2)
                    d.text((x + 76, y - 96), txt, font=font("mono", 30, 700), fill=col + (255,))
        z = lerp(0.95, 1.12, ease_in_out(lt / 3.4))
        rad_g = rad
        place(canvas, rad_g, self.C[0], self.C[1], z, wobble(t, 31, 1.5) + lt * 3)
        anim_text(canvas, T("ZIVILES RADAR", "mono", 52, self.COL, 800, 8, glow_r=10, glow_s=0.9), 540, 260, t,
                  self.t0 + 0.05, "rise")
        if t > 22.3:
            anim_text(canvas, T("TRANSPONDER: STUMM", "anton", 120, RED_GLOW, glow_r=16, glow_s=1.0), 540, 1300,
                      t, 22.3, "slam")
        rgb = canvas.convert("RGB")
        if 21.62 <= t < 21.85:
            rgb = glitch(rgb, 0.6, int(t * 30))
        return rgb


# ---------------------------------------------------------------------- H1: Satellit + Globus
def ortho(lon, lat, lon0, lat0, R, cx, cy):
    lon, lat = np.radians(lon), np.radians(lat)
    l0, p0 = math.radians(lon0), math.radians(lat0)
    cosc = math.sin(p0) * np.sin(lat) + math.cos(p0) * np.cos(lat) * np.cos(lon - l0)
    x = np.cos(lat) * np.sin(lon - l0)
    y = math.cos(p0) * np.sin(lat) - math.sin(p0) * np.cos(lat) * np.cos(lon - l0)
    vis = cosc > 0
    n = np.hypot(x, y)
    n[n == 0] = 1
    x = np.where(vis, x, x / n)
    y = np.where(vis, y, y / n)
    return cx + R * x, cy - R * y, vis


def circle_pts(lon0, lat0, dist_deg, n=360):
    la1, lo1, d = math.radians(lat0), math.radians(lon0), math.radians(dist_deg)
    th = np.linspace(0, 2 * math.pi, n)
    la2 = np.arcsin(math.sin(la1) * math.cos(d) + math.cos(la1) * math.sin(d) * np.cos(th))
    lo2 = lo1 + np.arctan2(np.sin(th) * math.sin(d) * math.cos(la1), math.cos(d) - math.sin(la1) * np.sin(la2))
    return np.degrees(lo2), np.degrees(la2)


class Globe(Scene):
    R = 400
    LON0, LAT0 = 84, -6
    SAT = (64.5, 0.0)

    def prepare(self):
        R = self.R
        size = 2 * R + 200
        c = size // 2
        img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        d.ellipse((c - R, c - R, c + R, c + R), fill=(10, 14, 22, 255))
        land = Image.new("L", (size, size), 0)
        ld = ImageDraw.Draw(land)
        lines = Image.new("L", (size, size), 0)
        lnd = ImageDraw.Draw(lines)
        for feat in doku._geo("ne_50m_land")["features"]:
            for ring in doku._rings(feat["geometry"]):
                a = np.array(ring)
                x, y, vis = ortho(a[:, 0], a[:, 1], self.LON0, self.LAT0, R, c, c)
                if not vis.any():
                    continue
                pts = list(zip(x.tolist(), y.tolist()))
                ld.polygon(pts, fill=255)
                seg = []
                for p, v in zip(pts, vis):
                    if v:
                        seg.append(p)
                    elif len(seg) > 1:
                        lnd.line(seg, fill=255, width=2)
                        seg = []
                    else:
                        seg = []
                if len(seg) > 1:
                    lnd.line(seg, fill=255, width=2)
        disc = Image.new("L", (size, size), 0)
        ImageDraw.Draw(disc).ellipse((c - R, c - R, c + R, c + R), fill=255)
        land = ImageChops.multiply(land, disc)
        img.paste(Image.new("RGBA", (size, size), (34, 37, 44, 255)), (0, 0), land)
        img.paste(Image.new("RGBA", (size, size), (200, 205, 215, 255)), (0, 0), lines)
        # Schattierung (Licht von oben links)
        yy, xx = np.mgrid[0:size, 0:size].astype(np.float32) - c
        sh = np.clip(1.05 - 0.55 * np.hypot(xx + R * 0.35, yy + R * 0.35) / R, 0.35, 1.0)
        a = np.asarray(img, np.float32)
        a[..., :3] *= sh[..., None]
        img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
        rim = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        ImageDraw.Draw(rim).ellipse((c - R, c - R, c + R, c + R), outline=(140, 190, 255, 255), width=5)
        self.globe = Image.alpha_composite(glow(rim, 22, 1.6).crop((55, 55, 55 + size, 55 + size)), img)
        self.gsize = size
        self.arcs = []
        for dist in (31.0, 34.5, 37.5, 40.0, 42.5, 44.6, 45.4):
            lo, la = circle_pts(*self.SAT, dist, 540)
            x, y, vis = ortho(lo, la, self.LON0, self.LAT0, R, c, c)
            segs, seg = [], []
            for xi, yi, v in zip(x, y, vis):
                if v:
                    seg.append((xi, yi))
                else:
                    if len(seg) > 1:
                        segs.append(seg)
                    seg = []
            if len(seg) > 1:
                segs.append(seg)
            self.arcs.append(segs)
        sx, sy, _ = ortho(np.array([self.SAT[0]]), np.array([self.SAT[1]]), self.LON0, self.LAT0, R, c, c)
        self.subsat = (float(sx[0]), float(sy[0]))
        self.sat = glow_icon("satellite", 230, WHITE, 1.4, 14, 1.7)
        self.times = ["02:25", "03:41", "04:41", "05:41", "06:41", "08:10", "08:19"]
        self.bg = wall_texture(W, H, 41, (6, 7, 10), 5)
        rng = random.Random(9)
        self.stars = [(rng.random() * W, rng.random() * H, rng.random()) for _ in range(160)]

    def render(self, t):
        lt = t - self.t0
        canvas = self.bg.convert("RGBA")
        d = ImageDraw.Draw(canvas)
        for (x, y, b) in self.stars:
            v = int(60 + 120 * b * (0.7 + 0.3 * math.sin(t * 3 + x)))
            d.point((x, (y + lt * 8 * b) % H), fill=(v, v, v, 255))
        g = self.globe.copy()
        gd = ImageDraw.Draw(g)
        n_arcs = int(clamp((t - 24.45) / 0.55, 0, 7)) + (1 if t >= 24.45 else 0)
        n_arcs = min(7, n_arcs)
        for i in range(n_arcs):
            last = i == 6
            col = RED_GLOW if last else (255, 120, 120)
            age = t - (24.45 + i * 0.55)
            a = int(255 * (0.55 + 0.45 * max(0, 1 - age / 0.6))) if not last else 255
            for seg in self.arcs[i]:
                gd.line(seg, fill=col + (a,), width=6 if last else 3)
        g = glow(g, 8, 0.6) if n_arcs else g
        gz = lerp(0.98, 1.1, ease_in_out(lt / 2.8))
        gx, gy = 540, 1010
        place(canvas, g, gx, gy, gz, -lt * 2.5)
        # Satellit + Ping-Wellen
        satx, saty = 540 + wobble(t, 50, 8), 290 + wobble(t, 51, 8)
        for i in range(7):
            tp = 24.45 + i * 0.55
            if t >= tp:
                k = prog(t, tp, tp + 0.9)
                if k < 1:
                    r = 40 + 900 * ease_out_cubic(k)
                    d2 = ImageDraw.Draw(canvas)
                    d2.arc((satx - r, saty - r, satx + r, saty + r), 35, 145, fill=(255, 90, 90, int(230 * (1 - k))),
                           width=6)
        place(canvas, self.sat, satx, saty, pop(t, self.t0 + 0.05, 0.4), -20 + wobble(t, 52, 4))
        anim_text(canvas, T("INMARSAT-SATELLIT", "mono", 36, (235, 235, 235), 700, 4), 540, 440, t, self.t0 + 0.3,
                  "rise")
        if t >= 24.45:
            i = min(6, int((t - 24.45) / 0.55))
            chip = T(f"PING {i + 1}/7 · {self.times[i]} UHR", "mono", 40, (255, 255, 255), 800)
            box = Image.new("RGBA", (chip.width + 50, chip.height + 26), (180, 20, 25, 235))
            box.alpha_composite(chip, (25, 13))
            place(canvas, glow(box, 10, 0.8, RED_GLOW), 540, 535, pop(t, 24.45 + i * 0.55, 0.2, 1.4))
        return canvas.convert("RGB")


# ---------------------------------------------------------------------- H2: Route nach Süden
class RouteSouth(Scene):
    def prepare(self):
        self.proj, self.map = wide_map()

    def render(self, t):
        pr = self.proj
        known = [pr(*p) for p in KNOWN_PATH]
        south = [pr(*p) for p in SOUTH_PATH]
        k1 = ease_in_out(prog(t, self.t0 - 0.2, 27.3))
        k2 = ease_in_out(prog(t, 27.0, 29.3))
        head = path_point(south, k2) if t > 27.0 else path_point(known, k1)
        (hx, hy), ang = head
        arc_lo, arc_la = circle_pts(64.5, 0, 45.4, 720)
        z = cam_keys([(self.t0, 0, 0, 1.45, 0), (27.3, 0, 0, 1.1, 0), (29.6, 0, 0, 0.39, 0), (30.2, 0, 0, 0.38, 0)], t)[2]
        # weich nachgeführte Kamera (Zielpunkt = Flugzeug, leicht oberhalb im Bild)
        tgt = lambda tt: (path_point(south, ease_in_out(prog(tt, 27.0, 29.3)))[0] if tt > 27.0 else
                          path_point(known, ease_in_out(prog(tt, self.t0 - 0.2, 27.3)))[0])
        acc = [tgt(t - k * 0.06) for k in range(8)]
        fx = sum(p[0] for p in acc) / len(acc)
        fy = sum(p[1] for p in acc) / len(acc) + 120 / z
        ov_x = pr(101, 0)[0]
        ov_y = (pr(0, 7)[1] + pr(0, -34.3)[1]) / 2 + 70 / 0.38
        b = ease_in_out(prog(t, 27.4, 29.5))
        cx, cy = lerp(fx, ov_x, b), lerp(fy, ov_y, b)
        cam = Cam(cx + wobble(t, 61, 10), cy + wobble(t, 62, 10), z, -3 + wobble(t, 63, 0.6))
        base = cam.view(self.map)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        arc = [cam.screen(*pr(lo, la)) for lo, la in zip(arc_lo, arc_la) if 80 < lo < 125 and -45 < la < 5]
        if t > 27.6 and len(arc) > 1:
            a = int(150 * fade(t, 27.6, 0.4))
            doku._dashed(d, arc, (255, 80, 80, a), 3, (10, 10))
        kn = [cam.screen(*p) for p in partial(known, k1)]
        if len(kn) > 1:
            d.line(kn, fill=(255, 255, 255, 255), width=6, joint="curve")
        if t > 27.0:
            so = [cam.screen(*p) for p in partial(south, k2)]
            if len(so) > 1:
                doku._dashed(d, so, RED_GLOW + (255,), 7, (22, 14))
        sx, sy = cam.screen(hx, hy)
        place(ov, plane_sprite(84, RED_GLOW if t > 27 else WHITE), sx, sy, 1.0, ang + cam.rot)
        out = glow_overlay(base, ov, 12, 1.8)
        lx, ly = cam.screen(*pr(*LAST_RADAR))
        if t > self.t0 + 0.2:
            place(out, map_label("LETZTER RADARKONTAKT 02:22", 26), lx + 10, ly - 60, fade(t, self.t0 + 0.2))
        for name, ll, t_ in (("MALAYSIA", (102.0, 4.2), 27.6), ("AUSTRALIEN", (122, -25), 28.4),
                             ("SUMATRA", (101.5, -1.5), 28.0)):
            if t > t_:
                x, y = cam.screen(*pr(*ll))
                place(out, T(name, "mont", 34, (200, 200, 205), 800, 8), x, y, alpha=fade(t, t_, 0.4))
        if t > 29.0:
            ex, ey = cam.screen(*south[-1])
            place(out, map_label("LETZTES SIGNAL 08:19", 28, color=(255, 120, 120)), ex + 140, ey + 40, fade(t, 29.0))
        # Uhr (wandert bei der Übersicht nach rechts über Australien)
        bx, by = lerp(540, 790, b), lerp(300, 720, b)
        sc = lerp(1.0, 0.82, b)
        if t >= 26.7:
            h0, h1 = 1 * 60 + 21, 8 * 60 + 19
            m = int(lerp(h0, h1, ease_in_out(prog(t, 26.8, 29.2))))
            clock = T(f"{m // 60:02d}:{m % 60:02d}", "mono", 120, WHITE, 800, glow_r=12, glow_s=0.8)
            place(out, clock, bx, by, pop(t, 26.7, 0.3) * sc)
        anim_text(out, T("+ CA. 7", "anton", 120, RED_GLOW, glow_r=16, glow_s=1.0), bx, by + 150 * sc, t, 27.82,
                  "slam")
        anim_text(out, T("STUNDEN", "anton", 120, RED_GLOW, glow_r=16, glow_s=1.0), bx, by + 275 * sc, t, 28.0,
                  "slam")
        return out.convert("RGB")


# ---------------------------------------------------------------------- Charakter
class Char:
    POSES = {"standing": "standing.png", "thinking": "thinking.png", "thumbsup": "thumbsup.png"}

    def __init__(self, pose, t0, t1, x, y_bottom, height, side="left", halo=True):
        self.pose, self.t0, self.t1 = pose, t0, t1
        self.x, self.yb, self.h, self.side, self.halo = x, y_bottom, height, side, halo

    def prepare(self):
        img = Image.open(os.path.join(ASSETS, "character", self.POSES[self.pose])).convert("RGBA")
        s = self.h / img.height
        img = img.resize((int(img.width * s), int(img.height * s)), Image.LANCZOS)
        halo = glow(img, 26, 0.9, (150, 255, 150), keep=False)
        halo.putalpha(halo.getchannel("A").point(lambda v: int(v * (0.55 if self.halo else 0))))
        sh = shadow(img, 14, (10, 16), 0.6)
        hp = (halo.width - img.width) // 2
        sp = (sh.width - img.width) // 2
        halo.alpha_composite(sh, (hp - sp, hp - sp))
        self.img = halo
        self.pad = hp

    def visible(self, t):
        return self.t0 <= t <= self.t1

    def render(self, canvas, t):
        if not self.visible(t):
            return
        kin = ease_out_back(prog(t, self.t0, self.t0 + 0.5), 1.5)
        kout = ease_in_cubic(prog(t, self.t1 - 0.35, self.t1))
        sign = -1 if self.side == "left" else 1
        dx = sign * ((1 - kin) * 700 + kout * 700)
        dy = 0
        if self.side == "bottom":
            dx, dy = 0, (1 - kin) * 900 + kout * 900
        bob = math.sin((t - self.t0) * 2.4) * 7
        rot = math.sin((t - self.t0) * 1.6) * 1.6
        cx = self.x + dx
        cy = self.yb - self.img.height / 2 + self.pad + dy + bob
        place(canvas, self.img, cx, cy, 1.0, rot)


# ---------------------------------------------------------------------- I: Niemand weiß es
class Thinking(Scene):
    def prepare(self):
        try:
            ph = bw(load_photo(media("mro_cabin.png")), 1.1)
            self.bg = darken(cover(ph, 1300, 2300), 0.35)
        except FileNotFoundError:
            self.bg = wall_texture(1300, 2300, 77)
        self.bg = soft_blur(self.bg, 4)
        rng = random.Random(5)
        self.qs = []
        for i in range(14):
            size = rng.choice([90, 120, 160, 220, 300])
            col = RED_GLOW if rng.random() < 0.35 else (225, 225, 225)
            self.qs.append((rng.random() * 1080, rng.random() * 1700 + 100, size, col, rng.random() * 6.28,
                            rng.uniform(-20, 20), 29.95 + rng.random() * 1.6))

    def render(self, t):
        lt = t - self.t0
        canvas = camera(self.bg, 650 + lt * 15, 1150, lerp(1.0, 1.08, lt / 3.2), wobble(t, 70, 0.6)).convert("RGBA")
        canvas.alpha_composite(grad_v(W, H, 0.25, 0.75))
        for (x, y, size, col, ph, rot, ta) in self.qs:
            if t < ta:
                continue
            q = T("?", "anton", size, col, glow_r=12, glow_s=0.9 if col != RED_GLOW else 1.3)
            yy = y - (t - ta) * 40 * (size / 200)
            place(canvas, q, x + math.sin(t * 1.3 + ph) * 18, yy, pop(t, ta, 0.4) * 0.9, rot + math.sin(t + ph) * 5,
                  alpha=0.75)
        anim_text(canvas, T("WAS PASSIERTE", "anton", 132, WHITE, glow_r=12, glow_s=0.7), 540, 280, t, 31.26, "slam")
        anim_text(canvas, T("AN BORD?", "anton", 170, RED_GLOW, glow_r=16, glow_s=1.0), 540, 440, t, 31.64, "slam")
        return canvas.convert("RGB")


# ---------------------------------------------------------------------- J: Suchaktion (Fotos)
class SearchPhotos(Scene):
    def prepare(self):
        a = grade(load_photo(media("bridge_lookout.jpg", "p8_pilot_scan.jpg", "uss_kidd.jpg")), 0.5)
        b = grade(load_photo(media("p8_window.jpg")), 0.55)
        self.a = cover(a, 1300, 2310, 0.5, 0.5)
        self.b = cover(b, 1300, 2310, 0.55, 0.45)
        self.cut = 34.6
        self.clip = VideoClip("weather.webm", 6.0, 2.4, (1080, 1920))
        self.clip.prepare()

    def render(self, t):
        if t < self.cut:
            lt = t - self.t0
            if self.clip.ok:
                img = grade(self.clip.frame(lt + 0.3), 0.55, 1.15, 0.9)
                img = camera(img, 540 + wobble(t, 82, 8), 960, lerp(1.08, 1.16, lt / 1.6), wobble(t, 83, 0.6))
            else:
                img = camera(self.a, 650 - lt * 30, 1155, lerp(1.05, 1.14, lt / 1.6))
        else:
            lt = t - self.cut
            k = ease_out_expo(prog(lt, 0, 0.5))
            img = camera(self.b, 650 + lt * 12, 1155 - lt * 18, lerp(1.3, 1.0, k) + lt * 0.03, wobble(t, 81, 0.5))
        canvas = img.convert("RGBA")
        canvas.alpha_composite(grad_v(W, 900, 0.85, 0.0), (0, 0))
        canvas.alpha_composite(grad_v(W, 500, 0.0, 0.6), (0, H - 500))
        anim_text(canvas, T("EINE DER GRÖSSTEN", "mont", 58, (235, 235, 235), 800, 4), 540, 250, t, 33.68, "rise")
        anim_text(canvas, T("SUCHAKTIONEN", "anton", 168, WHITE, glow_r=12, glow_s=0.6), 540, 400, t, 34.3, "slam")
        anim_text(canvas, T("DER GESCHICHTE", "anton", 110, RED_GLOW, glow_r=14, glow_s=0.9), 540, 560, t, 35.14,
                  "slam")
        if t >= 35.7:
            chip = T("26 LÄNDER SUCHEN MIT", "mono", 38, (20, 20, 20), 800)
            box = Image.new("RGBA", (chip.width + 44, chip.height + 22), (240, 240, 240, 240))
            box.alpha_composite(chip, (22, 11))
            place(canvas, box, 540, 700, pop(t, 35.7, 0.3))
        rgb = canvas.convert("RGB")
        if self.cut <= t < self.cut + 0.1:
            rgb = Image.blend(rgb, Image.new("RGB", (W, H), (255, 255, 255)), 1 - (t - self.cut) / 0.1)
        return rgb


# ---------------------------------------------------------------------- K1: Schiffe / Flugzeuge / Roboter
class Strips(Scene):
    ROWS = [(36.89, "SCHIFFE", "ship", ("uss_pinckney.jpg", "uss_kidd.jpg", "bluefin_deploy.jpg"), 0.5),
            (37.38, "FLUGZEUGE", "plane", ("p3_orion.jpg", "p8_pilot_scan.jpg"), 0.5),
            (38.5, "UNTERWASSER-ROBOTER", "robot", ("bluefin.jpg", "bluefin_deploy.jpg"), 0.5)]
    Y = [330, 730, 1130]
    HH = 380

    def prepare(self):
        self.imgs = []
        for (_, _, _, names, fx) in self.ROWS:
            ph = grade(load_photo(media(*names)), 0.45, 1.2, 0.85)
            self.imgs.append(cover(ph, 1400, 520, fx, 0.5))
        self.bg = wall_texture(W, H, 91)

    def render(self, t):
        canvas = self.bg.convert("RGBA")
        for i, ((ta, label, ic, _, _), y) in enumerate(zip(self.ROWS, self.Y)):
            if t < ta - 0.05:
                continue
            k = ease_out_expo(prog(t, ta - 0.05, ta + 0.35))
            side = -1 if i % 2 == 0 else 1
            off = side * (1 - k) * 1200
            pan = (t - ta) * 40 * side
            src = self.imgs[i]
            crop = src.crop((int(160 + pan), 60, int(160 + pan) + W, 60 + self.HH))
            if k < 0.95:
                crop = motion_blur_x(crop, (1 - k) * 60)
            strip = crop.convert("RGBA")
            strip.alpha_composite(Image.new("RGBA", (W, self.HH), (0, 0, 0, 70)))
            # Scanlinie bei „durchsuchen“
            if t >= 39.64:
                sl = (t - 39.64) * 900 + i * 300
                x = int(sl % (W + 200)) - 100
                sd = ImageDraw.Draw(strip)
                sd.rectangle((x - 3, 0, x + 3, self.HH), fill=(255, 70, 70, 230))
                sd.rectangle((x - 60, 0, x, self.HH), fill=(255, 60, 60, 40))
            sd = ImageDraw.Draw(strip)
            sd.rectangle((0, 0, W - 1, self.HH - 1), outline=(235, 235, 235, 200), width=3)
            lab = T(label, "anton", 96 if len(label) < 12 else 80, WHITE, glow_r=10, glow_s=0.8)
            icn = glow_icon(ic, 110, WHITE, 1.6, 10, 1.4)
            strip.alpha_composite(icn, (30, self.HH - icn.height - 10))
            strip.alpha_composite(lab, (30 + icn.width, self.HH - lab.height - 30))
            place(canvas, strip, W / 2 + off, y)
        cam = Cam(540 + wobble(t, 95, 6), 960 + wobble(t, 96, 6), 1.0 + 0.04 * prog(t, self.t0, self.t1), wobble(t, 97, 0.5))
        return cam.view(canvas.convert("RGB"))


# ---------------------------------------------------------------------- K2: Suchgebiet + km²
class SearchArea(Scene):
    def prepare(self):
        self.proj, self.map = wide_map()
        lo, la = circle_pts(64.5, 0, 45.4, 900)
        self.arc = [(a, b) for a, b in zip(lo, la) if 84 < a < 120 and -42 < b < -18]
        self.arc.sort(key=lambda p: p[1])
        cells = []
        for i, (a, b) in enumerate(self.arc[::6]):
            for off in (-1.3, 0.0, 1.3):
                cells.append((a + off * 0.8, b + off * 0.35))
        cells.sort(key=lambda p: -p[1])
        self.cells = cells

    def render(self, t):
        pr = self.proj
        c0 = pr(104, -31)
        cam = Cam(c0[0] + wobble(t, 101, 12) + (t - self.t0) * 10, c0[1] + wobble(t, 102, 12),
                  lerp(0.62, 0.74, ease_in_out(prog(t, self.t0, self.t1))), -6 + (t - self.t0) * 1.2)
        base = cam.view(self.map)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        arc = [cam.screen(*pr(a, b)) for a, b in self.arc]
        doku._dashed(d, arc, (255, 90, 90, 200), 3, (10, 8))
        n = int(len(self.cells) * ease_in_out(prog(t, 40.5, 42.1)))
        cell_px = 1.25 * 56 * cam.zoom
        for (a, b) in self.cells[:n]:
            x, y = cam.screen(*pr(a, b))
            s = cell_px / 2
            d.rectangle((x - s, y - s, x + s, y + s), fill=(255, 40, 40, 70), outline=(255, 90, 90, 230), width=2)
        out = glow_overlay(base, ov, 10, 1.5)
        px, py = cam.screen(*pr(115.86, -31.95))
        place(out, map_label("PERTH", 30), px + 70, py, fade(t, self.t0 + 0.3))
        km = int(120000 * ease_in_out(prog(t, 40.5, 42.1)))
        num = T(f"{km:,}".replace(",", ".") + " km²", "anton", 150, WHITE, glow_r=14, glow_s=0.7)
        place(out, num, 540, 330, pop(t, 40.45, 0.3))
        anim_text(out, T("DURCHSUCHTER MEERESBODEN", "mono", 38, (220, 220, 220), 700, 3), 540, 470, t, 40.9, "rise")
        if t >= 42.32:
            k = ease_out_cubic(prog(t, 42.32, 42.9))
            lab = T("INDISCHER OZEAN", "mont", 76, (235, 235, 235), 800, int(lerp(40, 14, k)))
            place(out, lab, 540, 1300, 1.0, alpha=k)
        return out.convert("RGB")


# ---------------------------------------------------------------------- L1: Flaperon
def flaperon_sketch(w=1000, h=560):
    """Skizze der Flaperon (Landeklappe) auf Papier, Stil: Ermittlungsakte."""
    card = paper_card(w + 36, h + 36, 4, (233, 229, 218), jag=4)
    d = ImageDraw.Draw(card)
    ink = (28, 28, 32, 255)
    ox, oy = 90, 150
    pts = [(ox, oy + 60), (ox + 780, oy), (ox + 830, oy + 40), (ox + 830, oy + 150), (ox + 40, oy + 250),
           (ox, oy + 215)]
    d.polygon(pts, outline=ink, width=6)
    d.line([(ox + 40, oy + 85), (ox + 780, oy + 28)], fill=ink, width=3)
    for i in range(1, 9):  # Rippen
        x0 = ox + i * 90
        d.line([(x0, oy + 60 - i * 7), (x0, oy + 240 - i * 11)], fill=(28, 28, 32, 150), width=2)
    rr = random.Random(3)
    for _ in range(34):  # Seepocken
        x = rr.uniform(ox + 60, ox + 700)
        y = rr.uniform(oy + 120, oy + 200) + (x - ox) * -0.09
        r = rr.uniform(4, 10)
        d.ellipse((x - r, y - r, x + r, y + r), outline=ink, width=2)
    d.line([(ox, oy + 330), (ox + 830, oy + 330)], fill=ink, width=3)
    d.line([(ox, oy + 315), (ox, oy + 345)], fill=ink, width=3)
    d.line([(ox + 830, oy + 315), (ox + 830, oy + 345)], fill=ink, width=3)
    t = text_img("ca. 2 m", font("type", 40), ink, pad=0)
    card.alpha_composite(t, (ox + 415 - t.width // 2, oy + 345))
    t2 = text_img("FLAPERON · BOEING 777", font("type", 44), ink, pad=0)
    card.alpha_composite(t2, (60, 50))
    return shadow(card, 12, (8, 14), 0.8)



class Flaperon(Scene):
    def prepare(self):
        self.wall = wall_texture(1800, 2800, 111).convert("RGBA")
        try:
            ph = grade(load_photo(media("flaperon.png", "debris_moz1.jpg")), 0.6, 1.15, 1.0)
            self.ch = chalk("Flügelteil von MH370", 62)
            self.photo = photo_card(ph, 1000, 560, 4, fx=0.5)
        except FileNotFoundError:  # ohne Foto: technische Skizze der Flaperon
            self.ch = chalk("Flügelteil von MH370", 62)
            self.photo = flaperon_sketch()
        self.tape = tape(200, 56, 9, -6)
        self.n1 = note("JULI 2015", font("type", 90), 21, pad=(40, 22))
        self.n2 = note("LA RÉUNION", font("type", 70), 22, pad=(36, 20))
        self.ar = chalk_arrow(220, 100)

    def render(self, t):
        world = self.wall.copy()
        k = ease_out_back(prog(t, self.t0 + 0.05, self.t0 + 0.5), 1.3)
        place(world, self.photo, 900, 1140 + (1 - k) * 200, lerp(1.3, 1.0, k), -3, alpha=min(1, k * 2))
        place(world, self.tape, 900, 830, 1.0, 0, alpha=min(1, k))
        anim_text(world, self.n1, 640, 1520, t, 44.42, "slam", rot=-4)
        anim_text(world, self.n2, 1180, 1610, t, 45.2, "pop", rot=3)
        cam = drift_cam([(self.t0, 900, 1300, 1.0, -2), (self.t1, 920, 1320, 1.12, 1)], t, 113, 8,
                        shakes=[(44.42, 18)])
        out = cam.view(world).convert("RGBA")
        anim_text(out, T("MONATE SPÄTER", "anton", 140, WHITE, glow_r=12, glow_s=0.6), 540, 280, t, 43.99, "slam")
        anim_text(out, T("WRACKTEIL VON MH370 ENTDECKT", "mono", 34, (235, 235, 235), 700, 2), 540, 410, t, 44.6,
                  "rise")
        return out.convert("RGB")


# ---------------------------------------------------------------------- L2: Wrackteile an Küsten
class DebrisMap(Scene):
    PLACES = [(46.02, "LA RÉUNION", (55.5, -21.1)), (46.4, "MAURITIUS", (57.6, -20.2)),
              (46.8, "MOSAMBIK", (35.4, -22.0)), (47.2, "MADAGASKAR", (49.4, -15.6)),
              (47.5, "TANSANIA", (39.7, -5.2)), (47.8, "RODRIGUES", (63.4, -19.7))]

    def prepare(self):
        self.proj, self.map = wide_map()
        self.pinimg = glow_icon("map-pin-filled", 84, RED_GLOW, 1.5, 10, 1.6)
        try:
            ph = grade(load_photo(media("debris_moz1.jpg", "flaperon.png")), 0.6)
            self.photo = photo_card(ph, 360, 270, 7)
        except FileNotFoundError:
            self.photo = None

    def render(self, t):
        pr = self.proj
        c0 = pr(48, -14)
        z = lerp(0.54, 0.6, ease_in_out(prog(t, self.t0, self.t1)))
        cam = Cam(c0[0] + wobble(t, 121, 12) - (t - self.t0) * 20, c0[1] + wobble(t, 122, 12), z,
                  3 - (t - self.t0) * 1.0)
        base = cam.view(self.map)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        src = cam.screen(*pr(94, -33))
        for (ta, name, ll) in self.PLACES:
            if t < ta:
                continue
            x, y = cam.screen(*pr(*ll))
            k = ease_out_cubic(prog(t, ta - 0.2, ta + 0.4))
            line = partial(bezier(src, ((src[0] + x) / 2, min(src[1], y) - 200), (x, y), 40), k)
            doku._dashed(d, line, (255, 110, 110, 150), 3, (8, 10))
        out = glow_overlay(base, ov, 8, 1.3)
        for (ta, name, ll) in self.PLACES:
            if t < ta:
                continue
            x, y = cam.screen(*pr(*ll))
            k = ease_out_cubic(prog(t, ta, ta + 0.25))
            place(out, self.pinimg, x, y - 40 - (1 - k) * 200, 1.0, alpha=k)
            right = True
            lab = map_label(name, 30, dot=False)
            place(out, lab, x + (lab.width / 2 + 40) * (1 if right else -1), y - 40, fade(t, ta + 0.1))
        if t > 47.0 and self.photo is not None:
            place(out, self.photo, 240, 1260, pop(t, 47.0, 0.35) * 0.85, -5)
        anim_text(out, T("WRACKTEILE", "anton", 160, WHITE, glow_r=12, glow_s=0.6), 540, 300, t, 46.02, "slam")
        anim_text(out, T("AN VERSCHIEDENEN KÜSTEN", "mont", 50, (235, 235, 235), 800, 3), 540, 450, t, 46.8, "rise")
        return out.convert("RGB")


# ---------------------------------------------------------------------- M: Tiefsee / verschollen
def seafloor(w=1400, h=2800, seed=12):
    """Prozeduraler Meeresboden (Bathymetrie-Look) mit Schummerung."""
    base = noise_field(w, h, 520, seed, 6)
    ridge = 1 - np.abs(noise_field(w, h, 300, seed + 1, 5) - 0.5) * 2
    hgt = base * 0.65 + ridge ** 3 * 0.55
    gy, gx = np.gradient(hgt * 900)
    lx, ly, lz = -0.6, -0.5, 0.62
    shade = np.clip((-gx * lx - gy * ly + lz) / np.sqrt(gx ** 2 + gy ** 2 + 1), 0, 1)
    v = np.clip((hgt - hgt.min()) / (np.ptp(hgt) + 1e-9), 0, 1)
    deep = np.array([4, 18, 46], np.float32)
    mid = np.array([20, 90, 140], np.float32)
    top = np.array([140, 215, 225], np.float32)
    col = np.where(v[..., None] < 0.6, deep + (mid - deep) * (v[..., None] / 0.6),
                   mid + (top - mid) * ((v[..., None] - 0.6) / 0.4))
    col = col * (0.35 + 0.85 * shade[..., None])
    img = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8), "RGB")
    d = ImageDraw.Draw(img)
    for x in range(0, w, 100):  # Vermessungsgitter
        d.line([(x, 0), (x, h)], fill=(70, 160, 190), width=1)
    for y in range(0, h, 100):
        d.line([(0, y), (w, y)], fill=(70, 160, 190), width=1)
    return img



class DeepSea(Scene):
    def prepare(self):
        name = media("bathy3d.jpg", "sonar_mosaic.jpg", "rough_sea1.jpg", "p8_window.jpg")
        ph = load_photo(name)
        ph = ImageOps.grayscale(ph)
        ph = ImageOps.colorize(ImageEnhance.Contrast(ph).enhance(1.3), (2, 6, 14), (90, 150, 190))
        self.bg = darken(cover(ph, 1500, 2600, 0.5, 0.5), 0.75)
        self.clip = VideoClip("bathymetry.webm", 20.0, 3.4, (1080, 1920))
        self.clip.prepare()
        self.floor = seafloor()
        rng = random.Random(7)
        self.parts = [(rng.random() * W, rng.random() * H, rng.uniform(1, 4), rng.uniform(20, 90)) for _ in range(160)]

    def render(self, t):
        lt = t - self.t0
        if self.clip.ok:
            fr = ImageOps.grayscale(self.clip.frame(lt + 0.4))
            fr = ImageOps.colorize(ImageEnhance.Contrast(fr).enhance(1.3), (2, 6, 14), (90, 150, 190))
            img = camera(darken(fr, 0.8), 540 + wobble(t, 131, 10), 960, lerp(1.05, 1.15, lt / 2.6), wobble(t, 132, 0.8))
        else:  # 3D-Flug über den Meeresboden (Perspektive)
            fw, fh = self.floor.size
            y0 = int(fh - 1500 - lt * 260)
            src = [(250, y0), (fw - 250, y0), (fw, y0 + 1400), (0, y0 + 1400)]
            dst = [(-200, 700), (W + 200, 700), (W + 900, H + 300), (-900, H + 300)]
            floor = self.floor.transform((W, H), Image.PERSPECTIVE, persp_coeffs(dst, src), Image.BILINEAR)
            sky = Image.new("RGB", (W, H), (2, 8, 18))
            m = np.zeros((H, 1), np.float32)
            m[700:] = 1
            fogm = np.clip((np.arange(H)[:, None] - 700) / 650, 0, 1) ** 0.8
            mask = Image.fromarray((np.repeat(m * fogm, W, 1) * 255).astype(np.uint8), "L")
            img = Image.composite(floor, sky, mask)
            img = camera(img, 540 + wobble(t, 131, 8), 960 + wobble(t, 132, 8), 1.02, wobble(t, 133, 0.8))
        canvas = img.convert("RGBA")
        canvas.alpha_composite(grad_v(W, H, 0.65, 0.2, (0, 4, 12)))
        d = ImageDraw.Draw(canvas)
        for (x, y, r, sp) in self.parts:
            yy = (y - lt * sp) % H
            d.ellipse((x - r, yy - r, x + r, yy + r), fill=(170, 210, 235, 90))
        # Sonar-Ping
        for i in range(3):
            k = ((lt + i * 0.8) % 2.4) / 2.4
            r = 40 + 900 * k
            d.ellipse((540 - r, 1050 - r, 540 + r, 1050 + r), outline=(120, 220, 255, int(140 * (1 - k))), width=3)
        depth = int(lerp(3200, 4000, ease_out_cubic(lt / 2.5)))
        g = T(f"TIEFE: {depth:,} m".replace(",", "."), "mono", 44, (170, 220, 245), 700)
        canvas.alpha_composite(g, (60, 760))
        anim_text(canvas, T("HAUPTWRACK", "anton", 170, WHITE, glow_r=14, glow_s=0.6), 540, 330, t, 49.12, "slam")
        slam_stamp(canvas, stamp("VERSCHOLLEN", 130, RED, 5), 540, 1020, t, 50.26, -7)
        return canvas.convert("RGB")


# ---------------------------------------------------------------------- N: Defekt oder Absicht?
class Question(Scene):
    def prepare(self):
        self.proj, self.map = asia_map()
        self.top_bg = wall_texture(W, 760, 141, (26, 10, 10), 10)
        e = np.ones(760, np.float32)
        e[:120] = np.linspace(0, 1, 120)
        e[-120:] = np.linspace(1, 0, 120)
        self.edge = Image.fromarray((np.repeat(e[:, None], W, 1) * 255).astype(np.uint8), "L")

    def render(self, t):
        canvas = Image.new("RGBA", (W, H), (10, 10, 12, 255))
        # oben: technischer Defekt
        k1 = ease_out_expo(prog(t, self.t0, self.t0 + 0.4))
        top = self.top_bg.convert("RGBA")
        flick = 0.75 + 0.25 * math.sin(t * 31) * math.sin(t * 7)
        ic = glow_icon("alert-triangle", 240, (255, 80, 60), 1.5, 16, 1.8)
        place(top, ic, 300, 330 + wobble(t, 141, 6), 1.0 + 0.05 * math.sin(t * 6), alpha=flick)
        fl = glow_icon("flame", 200, (255, 150, 60), 1.5, 16, 1.6)
        place(top, fl, 780, 340 + wobble(t, 142, 8), 1.0 + 0.08 * math.sin(t * 9), wobble(t, 143, 6))
        place(top, glow_icon("engine-off", 150, (220, 220, 220), 1.5, 10, 1.2), 540, 210, 1.0, wobble(t, 144, 8),
              alpha=0.85)
        anim_text(top, T("TECHNISCHER", "anton", 120, WHITE, glow_r=10, glow_s=0.6), 540, 560, t, 52.06, "slam")
        anim_text(top, T("DEFEKT?", "anton", 120, (255, 90, 70), glow_r=14, glow_s=1.0), 540, 680, t, 52.68, "slam")
        top.putalpha(ImageChops.multiply(top.getchannel("A"), self.edge))
        place(canvas, top, W / 2 - (1 - k1) * W, 110 + 380)
        # unten: Kursänderung (Mini-Karte mit Kehrtwende)
        pr = self.proj
        cam = Cam(pr(101.5, 5.2)[0] + wobble(t, 145, 8), pr(101.5, 5.2)[1] + wobble(t, 146, 8), 1.6, 0)
        m = camera(self.map, cam.cx, cam.cy, cam.zoom, 0, out=(W, 700))
        ov = Image.new("RGBA", (W, 700), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        path = [pr(*p) for p in KNOWN_PATH]

        def scr(p):
            x, y = cam.screen(*p)
            return x, y - (H - 700) / 2

        kk = ease_in_out(prog(t, 53.94, 55.2))
        pts = [scr(p) for p in partial(path, max(0.35, kk) if t > 53.94 else 0.35)]
        d.line(pts, fill=RED_GLOW + (255,), width=7, joint="curve")
        (hx, hy), ang = path_point(path, max(0.35, kk) if t > 53.94 else 0.35)
        sx, sy = scr((hx, hy))
        place(ov, plane_sprite(80, RED_GLOW), sx, sy, 1.0, ang)
        bot = glow_overlay(m, ov, 10, 1.6)
        bot.alpha_composite(grad_v(W, 700, 0.75, 0.0))
        anim_text(bot, T("ABSICHTLICHE", "anton", 110, WHITE, glow_r=10, glow_s=0.6), 540, 150, t, 53.94, "slam")
        anim_text(bot, T("KURSÄNDERUNG?", "anton", 110, RED_GLOW, glow_r=14, glow_s=1.0), 540, 270, t, 54.74, "slam")
        k2 = ease_out_expo(prog(t, 53.6, 54.0))
        if k2 > 0:
            place(canvas, bot, W / 2 + (1 - k2) * W, 1010 + 350)
        # ODER
        if t >= 53.2:
            s = pop(t, 53.2, 0.35)
            o = Image.new("RGBA", (230, 230), (0, 0, 0, 0))
            od = ImageDraw.Draw(o)
            od.ellipse((5, 5, 225, 225), fill=(240, 240, 240, 255))
            ot = T("ODER", "anton", 84, (15, 15, 15))
            o.alpha_composite(ot, ((230 - ot.width) // 2, (230 - ot.height) // 2))
            place(canvas, glow(o, 16, 0.8), 540, 960, s, wobble(t, 147, 6))
        rgb = canvas.convert("RGB")
        if 52.06 <= t < 52.2:
            rgb = glitch(rgb, 0.6, int(t * 30))
        return rgb


# ---------------------------------------------------------------------- O: Theorien
class Theories(Scene):
    NOTES = [(55.95, "PILOT?", (620, 1050), -5), (56.25, "ENTFÜHRUNG?", (1780, 980), 4),
             (56.55, "FEUER AN BORD?", (560, 2380), 3), (56.85, "DRUCKVERLUST?", (1800, 2420), -4),
             (57.15, "STROMAUSFALL?", (1240, 760), 2), (57.45, "ABSCHUSS?", (1220, 2760), -3)]

    def prepare(self):
        self.wall = wall_texture(2500, 3600, 151).convert("RGBA")
        ph = bw(load_photo(media("mro_zrh.jpg", "mro_aeroprints.jpg")))
        self.photo = photo_card(ph, 820, 540, 23, fx=0.55)
        self.notes = [note(txt, font("type", 100), 60 + i, pad=(44, 26)) for i, (_, txt, _, _) in enumerate(self.NOTES)]
        self.pin = pin(16)
        self.st = stamp("UNGEKLÄRT", 190, RED, 8)
        self.qm = [chalk("?", 240, (255, 80, 80), 40 + i) for i in range(6)]

    def render(self, t):
        world = self.wall.copy()
        center = (1220, 1720)
        cpin = (1220, 1450)
        for i, (ta, txt, pos, rot) in enumerate(self.NOTES):
            if t >= ta:
                string_line(world, cpin, (pos[0], pos[1] - 70), ease_out_cubic(prog(t, ta, ta + 0.3)), 70, seed=i)
        k = ease_out_back(prog(t, self.t0, self.t0 + 0.45), 1.3)
        place(world, self.photo, center[0], center[1] + (1 - k) * 200, 1.0, -2, alpha=min(1, 2 * k))
        if t > self.t0:
            place(world, self.pin, *cpin, pop(t, self.t0 + 0.2, 0.25))
        for i, (ta, txt, pos, rot) in enumerate(self.NOTES):
            if t >= ta:
                anim_text(world, self.notes[i], pos[0], pos[1], t, ta, "slam", 0.16, rot=rot)
                place(world, self.pin, pos[0], pos[1] - 70, pop(t, ta + 0.1, 0.2))
            tq = 58.38 + i * 0.22
            if t >= tq:
                place(world, self.qm[i], pos[0] + 190 * (1 if i % 2 else -1), pos[1] - 40, pop(t, tq, 0.25),
                      rot * 2)
        keys = [(self.t0, 1220, 1650, 0.9, 0), (55.95, 900, 1250, 1.05, -3), (56.3, 1500, 1150, 1.0, 2),
                (56.6, 900, 2150, 1.0, -2), (56.9, 1500, 2200, 1.0, 3), (57.2, 1240, 1000, 1.0, 0),
                (57.55, 1220, 2450, 1.0, -2), (58.2, 1180, 1960, 0.55, 0), (60.0, 1180, 1940, 0.57, -1),
                (61.9, 1180, 1900, 0.7, 1)]
        cam = drift_cam(keys, t, 155, 10, shakes=[(60.08, 30)])
        out = cam.view(world).convert("RGBA")
        slam_stamp(out, self.st, 540, 900, t, 60.08, -8)
        return out.convert("RGB")


# ---------------------------------------------------------------------- P: Anzeigetafel
class Departures(Scene):
    ROWS = [("23:55", "KE 672", "SEOUL", "GESTARTET"), ("00:10", "CX 724", "HONGKONG", "GESTARTET"),
            ("00:41", "MH 370", "PEKING", None), ("01:00", "EK 345", "DUBAI", "PLANMÄSSIG"),
            ("01:25", "TG 416", "BANGKOK", "PLANMÄSSIG"), ("01:50", "QF 36", "SYDNEY", "PLANMÄSSIG")]
    CH = 44
    CW = 46

    def prepare(self):
        self.bg = wall_texture(W, H, 161, (12, 12, 14), 6)
        self.f = font("mono", 46, 800)
        self.cell = {}
        self.board_w, self.board_h = 1020, 860

    def status(self, t):
        if t < 63.5:
            return "PLANMÄSSIG", (230, 200, 60)
        if t < 64.5:
            return "BOARDING", (90, 230, 120)
        if t < 65.48:
            return "GESTARTET", (230, 230, 230)
        return "VERSCHOLLEN", RED_GLOW

    def flap(self, txt, t, t_set, seed, stagger=0.035):
        """Split-Flap: Buchstaben rattern kurz durch, bevor sie (gestaffelt) stehen bleiben."""
        r = random.Random(int(t * 30) * 31 + seed)
        alpha = "ABCDEFGHIJKLMNOPRSTUVWXYZ0123456789"
        return "".join(c if (c == " " or t >= t_set + j * stagger) else r.choice(alpha) for j, c in enumerate(txt))

    def render(self, t):
        lt = t - self.t0
        board = Image.new("RGBA", (self.board_w, self.board_h), (0, 0, 0, 0))
        d = ImageDraw.Draw(board)
        d.rounded_rectangle((0, 0, self.board_w - 1, self.board_h - 1), 24, fill=(18, 19, 22, 250),
                            outline=(70, 72, 78, 255), width=3)
        d.text((40, 34), "ABFLUG", font=font("mont", 58, 900), fill=(245, 245, 245))
        board.alpha_composite(icon("plane-departure", 70, (245, 245, 245), 2), (self.board_w - 120, 30))
        hdr = font("mono", 28, 600)
        for x, h_ in ((40, "ZEIT"), (200, "FLUG"), (420, "ZIEL"), (700, "STATUS")):
            d.text((x, 130), h_, font=hdr, fill=(140, 140, 140))
        fs = font("mono", 40, 800)
        for i, (tm, fl, dest, st) in enumerate(self.ROWS):
            y = 190 + i * 108
            hl = fl == "MH 370"
            if hl:
                d.rectangle((14, y - 18, self.board_w - 14, y + 72), fill=(55, 45, 10, 255) if t < 65.48 else (70, 10, 12, 255))
            tset = self.t0 + 0.3 + i * 0.12
            col = (245, 210, 60) if hl else (230, 230, 230)
            for x, txt in ((40, tm), (200, fl), (420, dest)):
                for j, ch in enumerate(self.flap(txt, t, tset, i * 100 + x)):
                    d.rectangle((x + j * 28 - 3, y - 6, x + j * 28 + 25, y + 58), fill=(30, 31, 35, 255))
                    d.line((x + j * 28 - 3, y + 26, x + j * 28 + 25, y + 26), fill=(10, 10, 12, 255), width=2)
                    d.text((x + j * 28, y), ch, font=fs, fill=col)
            if st is None:
                s_txt, s_col = self.status(t)
                change = max([c for c in (63.5, 64.5, 65.48) if c <= t] or [self.t0])
                s_txt = self.flap(s_txt, t, change + 0.35, 7)
                if s_txt == "VERSCHOLLEN" and int(t * 4) % 2 == 1:
                    s_col = (150, 30, 30)
            else:
                s_txt, s_col = self.flap(st, t, tset + 0.4, i), (180, 180, 180)
            for j, ch in enumerate(s_txt):
                d.rectangle((700 + j * 28 - 3, y - 6, 700 + j * 28 + 25, y + 58), fill=(30, 31, 35, 255))
                d.text((700 + j * 28, y), ch, font=fs, fill=s_col)
            if hl and t >= 66.34:  # Ziel durchstreichen
                k = ease_out_cubic(prog(t, 66.34, 66.7))
                d.line((410, y + 26, 410 + 210 * k, y + 26), fill=RED_GLOW + (255,), width=8)
        board = shadow(board, 20, (0, 24), 0.8)
        canvas = self.bg.convert("RGBA")
        # leichte 3D-Neigung über Perspektive
        tilt = lerp(0.07, 0.02, ease_in_out(lt / 5.3))
        bwid, bht = board.size
        k_in = ease_out_cubic(prog(t, self.t0, self.t0 + 0.7))
        scale = lerp(0.93, 1.01, ease_in_out(lt / 5.3)) * lerp(0.85, 1, k_in)
        dw = bwid * scale
        dh = bht * scale
        cx, cy = 540 + wobble(t, 171, 10), 690 + wobble(t, 172, 10)
        quad = [(cx - dw / 2, cy - dh / 2 + dh * tilt), (cx + dw / 2, cy - dh / 2),
                (cx + dw / 2, cy + dh / 2), (cx - dw / 2, cy + dh / 2 - dh * tilt)]
        coeffs = persp_coeffs(quad, [(0, 0), (bwid, 0), (bwid, bht), (0, bht)])
        warped = board.transform((W, H), Image.PERSPECTIVE, coeffs, Image.BICUBIC)
        canvas.alpha_composite(with_alpha(warped, k_in))
        if t >= 62.34:
            chip = T("239 MENSCHEN AN BORD", "mono", 42, (20, 20, 20), 800)
            box = Image.new("RGBA", (chip.width + 48, chip.height + 26), (245, 210, 60, 245))
            box.alpha_composite(chip, (24, 13))
            place(canvas, shadow(box, 10, (0, 10), 0.7), 540, 1215, pop(t, 62.34, 0.35))
        if t >= 66.34:
            anim_text(canvas, chalk("nie angekommen", 84, (255, 90, 90), 3), 560, 1330, t, 66.4, "wipe", 0.4, rot=-4)
        return canvas.convert("RGB")


def persp_coeffs(dst, src):
    """Koeffizienten für Image.PERSPECTIVE: Ausgabe-Viereck dst <- Quelle src."""
    A, B = [], []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y])
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y])
        B += [u, v]
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()


# ---------------------------------------------------------------------- Q1: Erinnerung
class Memory(Scene):
    def prepare(self):
        ph = bw(load_photo(media("mro_zrh.jpg", "mro_aeroprints.jpg")), 1.15)
        self.ph = cover(ph, 2400, 2300, 0.45, 0.5)
        self.fog = noise_field(1400, 2400, 300, 33, 4)

    def render(self, t):
        lt = t - self.t0
        img = camera(self.ph, 1050 + lt * 70, 1150, lerp(1.0, 1.1, lt / 2.8) * 1.0, wobble(t, 181, 0.4))
        img = darken(img, 0.8)
        canvas = img.convert("RGBA")
        # Nebel zieht auf
        f = np.roll(self.fog, int(lt * 60), axis=1)[:H, :W]
        a = np.clip((f - 0.35) * 2.0 * (0.45 + 0.35 * prog(t, self.t0, self.t1)), 0, 1)
        fog = Image.new("RGBA", (W, H), (210, 215, 222, 0))
        fog.putalpha(Image.fromarray((a * 200).astype(np.uint8), "L"))
        canvas.alpha_composite(fog)
        canvas.alpha_composite(grad_v(W, H, 0.6, 0.6))
        txt = typed("08.03.2014 · 08:19 UHR", t, 67.5, 22)
        place(canvas, T(txt or " ", "type", 64, (240, 240, 240)), 540, 360)
        anim_text(canvas, T("LETZTES SIGNAL", "mono", 40, (255, 110, 110), 700, 6), 540, 460, t, 68.5, "rise")
        return canvas.convert("RGB")


# ---------------------------------------------------------------------- Q2: Finale
class Finale(Scene):
    def prepare(self):
        self.bg = wall_texture(1300, 2300, 191, (8, 9, 12), 8)
        self.fog = noise_field(1300, 2300, 280, 44, 4)
        rng = random.Random(4)
        self.dust = [(rng.random() * W, rng.random() * H, rng.uniform(1, 3), rng.uniform(8, 30)) for _ in range(120)]

    def render(self, t):
        lt = t - self.t0
        cam = Cam(650 + wobble(t, 191, 12), 1150 + wobble(t, 192, 12), lerp(1.0, 1.1, lt / 5.3), wobble(t, 193, 0.5))
        canvas = cam.view(self.bg).convert("RGBA")
        f = np.roll(self.fog, int(lt * 40), axis=1)[:H, :W]
        a = np.clip((f - 0.4) * 1.6, 0, 1) * 0.5
        red = Image.new("RGBA", (W, H), (150, 20, 25, 0))
        red.putalpha(Image.fromarray((a * 255).astype(np.uint8), "L"))
        canvas.alpha_composite(red)
        d = ImageDraw.Draw(canvas)
        for (x, y, r, sp) in self.dust:
            yy = (y - lt * sp) % H
            d.ellipse((x - r, yy - r, x + r, yy + r), fill=(230, 230, 230, 70))
        k = ease_out_cubic(prog(t, self.t0, self.t0 + 0.8))
        mh = T("MH370", "anton", 330, WHITE, glow_r=24, glow_s=0.9)
        place(canvas, mh, 540, 470, lerp(1.25, 1.0, k) + lt * 0.012, alpha=k)
        anim_text(canvas, T("EINES DER GRÖSSTEN", "mont", 56, (230, 230, 230), 800, 5), 540, 720, t, 70.06, "rise")
        anim_text(canvas, T("UNGELÖSTEN RÄTSEL", "anton", 118, RED_GLOW, glow_r=16, glow_s=1.1), 540, 850, t, 71.28,
                  "slam")
        anim_text(canvas, T("DER LUFTFAHRT", "anton", 118, WHITE, glow_r=12, glow_s=0.6), 540, 990, t, 72.74, "slam")
        rgb = canvas.convert("RGB")
        if t > DUR - 0.5:
            rgb = Image.blend(rgb, Image.new("RGB", (W, H), (0, 0, 0)), prog(t, DUR - 0.5, DUR))
        return rgb


# ====================================================================== Untertitel
class Captions:
    Y = 1480
    FIX = {"8.": "8.", "MH370": "MH370"}

    def __init__(self, words):
        self.chunks = []
        cur = []
        for w in words:
            cur.append(w)
            txt = " ".join(x["w"] for x in cur)
            end = w["w"][-1] in ".,!?"
            if end or len(cur) >= 3 or len(txt) > 17:
                self.chunks.append(cur)
                cur = []
        if cur:
            self.chunks.append(cur)
        for i, c in enumerate(self.chunks):
            nxt = self.chunks[i + 1][0]["s"] if i + 1 < len(self.chunks) else c[-1]["e"] + 0.5
            c_end = min(nxt, c[-1]["e"] + 0.45)
            self.chunks[i] = (c[0]["s"] - 0.04, c_end, c)
        self.f = font("mont", 70, 900)

    @lru_cache(maxsize=4096)
    def word(self, txt, hl):
        col = YELLOW if hl else (255, 255, 255)
        return text_img(txt.upper(), self.f, col, stroke=9, stroke_fill=(0, 0, 0))

    def render(self, canvas, t, cx=540, maxw=880):
        for (s, e, words) in self.chunks:
            if s <= t < e:
                imgs = []
                for w in words:
                    hl = w["s"] - 0.02 <= t < max(w["e"], w["s"] + 0.12)
                    raw = w["w"].strip()
                    txt = raw if raw[:-1].isdigit() else raw.strip(",.!?")
                    imgs.append(self.word(txt, hl))
                gap = -4
                lines, line, lw = [], [], 0
                for im in imgs:
                    if line and lw + gap + im.width > maxw:
                        lines.append(line)
                        line, lw = [], 0
                    line.append(im)
                    lw += (gap if lw else 0) + im.width
                lines.append(line)
                k = ease_out_back(prog(t, s, s + 0.14), 2.2)
                block = Image.new("RGBA", (maxw + 60, 110 * len(lines) + 20), (0, 0, 0, 0))
                y = 10
                for line in lines:
                    lw = sum(i.width for i in line) + gap * (len(line) - 1)
                    x = (block.width - lw) // 2
                    for im in line:
                        block.alpha_composite(im, (x, y))
                        x += im.width + gap
                    y += 100
                block = shadow(block, 10, (0, 6), 0.6)
                place(canvas, block, cx, self.Y, lerp(0.85, 1.0, k))
                return


def load_words():
    data = json.load(open(os.path.join(ASSETS, "audio", "transcript.json")))
    return [w for seg in data for w in seg["words"]]


# ====================================================================== Timeline
SCENES = [
    PhotoHook(0.0, 2.5),
    Vanish(2.5, 4.47, "glitch", 0.2),
    CaseFile(4.47, 6.62, "flash", 0.3),
    BoardIntro(6.62, 11.75, "whip", 0.36),
    People(11.75, 14.85, "zoom", 0.4),
    FlightMap(14.85, 20.55, "slide", 0.36),
    Radar(20.55, 23.95, "glitch", 0.25),
    Globe(23.95, 26.6, "zoom", 0.4),
    RouteSouth(26.6, 29.85, "fade", 0.4),
    Thinking(29.85, 33.0, "whip", 0.36),
    SearchPhotos(33.0, 36.7, "flash", 0.3),
    Strips(36.7, 40.3, "whip", 0.32),
    SearchArea(40.3, 43.75, "zoom", 0.4),
    Flaperon(43.75, 45.95, "whip", 0.36),
    DebrisMap(45.95, 48.4, "slide", 0.36),
    DeepSea(48.4, 50.98, "fade", 0.5),
    Question(50.98, 55.75, "glitch", 0.25),
    Theories(55.75, 61.9, "whip", 0.36),
    Departures(61.9, 67.2, "fade", 0.5),
    Memory(67.2, 70.0, "flash", 0.3),
    Finale(70.0, DUR + 0.5, "zoom", 0.45),
]

CHARS = [
    Char("standing", 6.9, 11.4, 190, 1985, 900, "left"),
    Char("thinking", 29.95, 33.0, 330, 1960, 1250, "bottom"),
    Char("standing", 58.1, 61.75, 175, 1985, 880, "left"),
    Char("thumbsup", 73.75, DUR + 1, 330, 1935, 760, "bottom"),
]

POST = None
CAPS = None


def transition(prev, cur, b, d, kind, t):
    p = clamp((t - (b - d / 2)) / d)
    if kind == "cut":
        return cur.render(t) if t >= b else prev.render(t)
    if kind == "fade":
        return Image.blend(prev.render(t), cur.render(t), ease_in_out(p))
    if kind == "flash":
        img = prev.render(t) if p < 0.5 else cur.render(t)
        return Image.blend(img, Image.new("RGB", (W, H), (255, 255, 255)), (1 - abs(p - 0.5) * 2) ** 0.7)
    if kind == "glitch":
        img = prev.render(t) if p < 0.5 else cur.render(t)
        return glitch(img, 1 - abs(p - 0.5) * 2, int(t * 1000))
    if kind in ("whip", "slide"):
        horiz = kind == "whip"
        L = W if horiz else H
        if p < 0.5:
            img, off = prev.render(t), -ease_in_cubic(p * 2) * L * 0.7
        else:
            img, off = cur.render(t), (1 - ease_out_cubic((p - 0.5) * 2)) * L * 0.7
        blur = (1 - abs(p - 0.5) * 2) * 90
        out = Image.new("RGB", (W, H), (0, 0, 0))
        out.paste(img, (int(off), 0) if horiz else (0, int(off)))
        if horiz:
            out.paste(img, (int(off) + (W if off < 0 else -W), 0))
            return motion_blur_x(out, blur)
        out.paste(img, (0, int(off) + (H if off < 0 else -H)))
        return motion_blur_y(out, blur)
    if kind == "zoom":
        if p < 0.5:
            img = prev.render(t)
            z = 1 + ease_in_cubic(p * 2) * 0.9
        else:
            img = cur.render(t)
            z = 1 + (1 - ease_out_cubic((p - 0.5) * 2)) * 0.6
        img = camera(img, W / 2, H / 2, z)
        bl = 1 - abs(p - 0.5) * 2
        if bl > 0.05:
            img = Image.blend(img, soft_blur(img, 10), bl * 0.8)
        return img
    raise ValueError(kind)


def scene_frame(t):
    idx = 0
    for i, s in enumerate(SCENES):
        if s.t0 <= t:
            idx = i
    s = SCENES[idx]
    if idx > 0 and t < s.t0 + s.tin / 2:
        return transition(SCENES[idx - 1], s, s.t0, s.tin, s.kin, t)
    if idx + 1 < len(SCENES):
        n = SCENES[idx + 1]
        if t >= n.t0 - n.tin / 2:
            return transition(s, n, n.t0, n.tin, n.kin, t)
    return s.render(t)


def render_frame(t):
    img = POST(scene_frame(t), t)
    canvas = img.convert("RGBA")
    char_vis = False
    for c in CHARS:
        if c.visible(t):
            c.render(canvas, t)
            char_vis = char_vis or c.side == "left"
    if char_vis:
        CAPS.render(canvas, t, cx=620, maxw=760)
    else:
        CAPS.render(canvas, t)
    rgb = canvas.convert("RGB")
    if t < 0.08:
        rgb = Image.blend(Image.new("RGB", (W, H), (255, 255, 255)), rgb, t / 0.08)
    return rgb


def prepare_all():
    global POST, CAPS
    POST = Post()
    CAPS = Captions(load_words())
    for s in SCENES:
        print("prepare", type(s).__name__, flush=True)
        s.prepare()
    for c in CHARS:
        c.prepare()


def _worker(args):
    k, f0, f1, path = args
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
           path]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(f0, f1):
        p.stdin.write(render_frame(f / FPS).tobytes())
        if (f - f0) % 60 == 0:
            print(f"  worker {k}: {f - f0}/{f1 - f0}", flush=True)
    p.stdin.close()
    p.wait()
    return path


def render_video(t0, t1, out_path, audio=None, workers=4):
    os.makedirs(BUILD, exist_ok=True)
    f0, f1 = int(round(t0 * FPS)), int(round(t1 * FPS))
    n = f1 - f0
    parts = []
    step = math.ceil(n / workers)
    for k in range(workers):
        a, b = f0 + k * step, min(f1, f0 + (k + 1) * step)
        if a < b:
            parts.append((k, a, b, os.path.join(BUILD, f"part_{k}.mp4")))
    with mp.get_context("fork").Pool(len(parts)) as pool:
        paths = pool.map(_worker, parts)
    lst = os.path.join(BUILD, "parts.txt")
    with open(lst, "w") as fh:
        for p in paths:
            fh.write(f"file '{p}'\n")
    silent = os.path.join(BUILD, "video_silent.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent],
                   check=True)
    # Endfassung: Filmkorn frisst bei CRF 17 ~35 Mbit/s -> auf ~9 Mbit/s begrenzen (≈85 MB, TikTok-tauglich)
    venc = ["-c:v", "libx264", "-preset", "slow", "-crf", "21", "-maxrate", "9M", "-bufsize", "18M",
            "-pix_fmt", "yuv420p", "-profile:v", "high", "-level", "4.2"]
    if audio:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-ss", str(t0), "-t", str(t1 - t0), "-i",
                        audio, "-map", "0:v", "-map", "1:a", *venc, "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                        "-shortest", "-movflags", "+faststart", out_path], check=True)
    else:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, *venc, "-movflags", "+faststart",
                        out_path], check=True)
    print("fertig:", out_path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills", default="")
    ap.add_argument("--range", nargs=2, type=float)
    ap.add_argument("--audio", default=os.path.join(BUILD, "mix.wav"))
    ap.add_argument("--out", default=os.path.join(OUT, "mh370_tiktok.mp4"))
    a = ap.parse_args()
    os.makedirs(BUILD, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    prepare_all()
    if a.stills:
        for s in a.stills.split(","):
            t = float(s)
            render_frame(t).save(os.path.join(BUILD, f"still_{t:06.2f}.png"))
            print("still", t)
        return
    audio = a.audio if os.path.exists(a.audio) else VOICE
    if a.range:
        render_video(a.range[0], a.range[1], os.path.join(BUILD, "preview.mp4"), audio)
    else:
        render_video(0, DUR, a.out, audio)


if __name__ == "__main__":
    main()
