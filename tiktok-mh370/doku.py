"""Kleine Motion-Graphics-Engine für Doku-TikToks (1080x1920).

Alles wird mit Pillow + numpy gezeichnet und per ffmpeg zu einem Video
zusammengesetzt. Stil angelehnt an moderne Doku-Erklärvideos:
dunkle Pinnwand, Papierschnipsel, rote Fäden, leuchtende Icons, dunkle Karten.
"""
import io
import json
import math
import os
import random
from functools import lru_cache

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageOps, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
W, H = 1080, 1920
FPS = 30

# Farben
BG = (17, 18, 20)
PAPER = (234, 230, 220)
INK = (24, 24, 26)
RED = (222, 32, 38)
RED_GLOW = (255, 46, 46)
YELLOW = (255, 212, 0)
WHITE = (240, 240, 240)
GREEN = (60, 230, 110)
CYAN = (90, 230, 200)


# ---------------------------------------------------------------- Easing
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def prog(t, t0, t1):
    if t1 <= t0:
        return 1.0 if t >= t1 else 0.0
    return clamp((t - t0) / (t1 - t0))


def lerp(a, b, x):
    return a + (b - a) * x


def ease_out_cubic(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def ease_in_cubic(x):
    x = clamp(x)
    return x ** 3


def ease_in_out(x):
    x = clamp(x)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def ease_out_expo(x):
    x = clamp(x)
    return 1.0 if x >= 1 else 1 - 2 ** (-10 * x)


def ease_out_back(x, s=1.9):
    x = clamp(x)
    c3 = s + 1
    return 1 + c3 * (x - 1) ** 3 + s * (x - 1) ** 2


def ease_out_elastic(x):
    x = clamp(x)
    if x in (0, 1):
        return x
    return 2 ** (-10 * x) * math.sin((x * 10 - 0.75) * (2 * math.pi) / 3) + 1


def pop(t, t0, dur=0.38, s=1.9):
    """Skalierung 0 -> 1 mit Überschwingen."""
    return ease_out_back(prog(t, t0, t0 + dur), s)


def fade(t, t0, dur=0.25):
    return ease_out_cubic(prog(t, t0, t0 + dur))


def wobble(t, seed=0, amp=1.0, speed=1.0):
    """Weiche Pseudo-Zufallsbewegung (Summe von Sinuswellen)."""
    r = random.Random(seed)
    v = 0.0
    for k in range(3):
        f = (0.35 + r.random() * 0.9) * (1.7 ** k) * speed
        v += math.sin(t * f * 2 * math.pi + r.random() * 6.283) / (1.6 ** k)
    return v * amp / 1.6


def shake(t, t0, dur=0.45, amp=18, seed=1):
    """Kamerawackler nach einem Aufprall (abklingend)."""
    if t < t0 or t > t0 + dur:
        return 0.0, 0.0
    k = 1 - (t - t0) / dur
    k = k * k
    return (wobble(t, seed, amp * k, 7.0), wobble(t, seed + 9, amp * k, 7.5))


# ---------------------------------------------------------------- Fonts & Text
FONT_FILES = {
    "anton": "Anton-Regular.ttf",
    "bebas": "BebasNeue-Regular.ttf",
    "mont": "Montserrat[wght].ttf",
    "mono": "JetBrainsMono[wght].ttf",
    "type": "SpecialElite-Regular.ttf",
    "marker": "PermanentMarker-Regular.ttf",
    "brush": "CaveatBrush-Regular.ttf",
    "oswald": "Oswald[wght].ttf",
}


@lru_cache(maxsize=256)
def font(name, size, weight=None):
    f = ImageFont.truetype(os.path.join(ASSETS, "fonts", FONT_FILES[name]), int(size))
    if weight is not None:
        try:
            f.set_variation_by_axes([weight])
        except Exception:
            pass
    return f


def text_img(text, fnt, fill=WHITE, tracking=0, stroke=0, stroke_fill=(0, 0, 0), pad=None):
    """Text als RGBA-Bild (eng zugeschnitten) mit optionaler Laufweite."""
    pad = pad if pad is not None else stroke + 4
    asc, desc = fnt.getmetrics()
    if tracking == 0:
        bb = fnt.getbbox(text, stroke_width=stroke)
        w = bb[2] - min(bb[0], 0) + 2 * pad
        img = Image.new("RGBA", (max(1, w), asc + desc + 2 * pad), (0, 0, 0, 0))
        ImageDraw.Draw(img).text((pad - min(bb[0], 0), pad), text, font=fnt, fill=fill,
                                 stroke_width=stroke, stroke_fill=stroke_fill)
        return img
    widths = [fnt.getlength(c) for c in text]
    w = int(sum(widths) + tracking * (len(text) - 1) + 2 * pad + stroke * 2)
    img = Image.new("RGBA", (max(1, w), asc + desc + 2 * pad), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    x = pad + stroke
    for c, cw in zip(text, widths):
        d.text((x, pad), c, font=fnt, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
        x += cw + tracking
    return img


def trim(img):
    bb = img.getchannel("A").getbbox()
    return img.crop(bb) if bb else img


def glow(img, radius=12, strength=1.6, color=None, keep=True):
    """Leuchteffekt um ein RGBA-Bild (vergrößert das Bild um den Radius)."""
    p = int(radius * 2.5)
    base = Image.new("RGBA", (img.width + 2 * p, img.height + 2 * p), (0, 0, 0, 0))
    base.paste(img, (p, p), img)
    src = base
    if color is not None:
        src = Image.new("RGBA", base.size, color + (0,))
        src.putalpha(base.getchannel("A"))
    bl = src.filter(ImageFilter.GaussianBlur(radius))
    a = bl.getchannel("A").point(lambda v: min(255, int(v * strength)))
    bl.putalpha(a)
    if keep:
        bl.alpha_composite(base)
    return bl


def shadow(img, radius=10, offset=(8, 12), opacity=0.7):
    p = int(radius * 2.5) + max(abs(offset[0]), abs(offset[1]))
    out = Image.new("RGBA", (img.width + 2 * p, img.height + 2 * p), (0, 0, 0, 0))
    sh = Image.new("RGBA", img.size, (0, 0, 0, 255))
    sh.putalpha(img.getchannel("A").point(lambda v: int(v * opacity)))
    out.paste(sh, (p + offset[0], p + offset[1]), sh)
    out = out.filter(ImageFilter.GaussianBlur(radius))
    out.alpha_composite(img, (p, p))
    return out


def with_alpha(img, a):
    if a >= 0.999:
        return img
    img = img.copy()
    img.putalpha(img.getchannel("A").point(lambda v: int(v * a)))
    return img


def place(canvas, img, cx, cy, scale=1.0, rot=0.0, alpha=1.0, resample=Image.BICUBIC):
    """Bild mittig bei (cx, cy) platzieren – skaliert, gedreht, transparent."""
    if img is None or scale <= 0.01 or alpha <= 0.01:
        return
    if abs(scale - 1) > 0.002:
        img = img.resize((max(1, int(img.width * scale)), max(1, int(img.height * scale))), resample)
    if abs(rot) > 0.05:
        img = img.rotate(rot, resample=Image.BICUBIC, expand=True)
    img = with_alpha(img, alpha)
    x, y = int(round(cx - img.width / 2)), int(round(cy - img.height / 2))
    canvas.alpha_composite(img, (x, y)) if _inside(canvas, img, x, y) else _paste_clip(canvas, img, x, y)


def _inside(c, img, x, y):
    return x >= 0 and y >= 0 and x + img.width <= c.width and y + img.height <= c.height


def _paste_clip(canvas, img, x, y):
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(canvas.width, x + img.width), min(canvas.height, y + img.height)
    if x1 <= x0 or y1 <= y0:
        return
    canvas.alpha_composite(img.crop((x0 - x, y0 - y, x1 - x, y1 - y)), (x0, y0))


# ---------------------------------------------------------------- Texturen
def noise_field(w, h, scale, seed, octaves=4):
    """Weiches Wolkenrauschen 0..1 (hochskalierte Zufallsgitter)."""
    rng = np.random.default_rng(seed)
    acc = np.zeros((h, w), np.float32)
    amp, tot = 1.0, 0.0
    for o in range(octaves):
        gw, gh = max(2, int(w / scale) + 2), max(2, int(h / scale) + 2)
        g = Image.fromarray((rng.random((gh, gw)) * 255).astype(np.uint8), "L")
        g = g.resize((w, h), Image.BICUBIC)
        acc += np.asarray(g, np.float32) / 255 * amp
        tot += amp
        amp *= 0.5
        scale /= 2.1
    return acc / tot


@lru_cache(maxsize=8)
def wall_texture(w, h, seed=3, base=BG, contrast=10):
    """Dunkle, leicht fleckige Wand wie im Referenzvideo."""
    n = noise_field(w, h, 420, seed, 5)
    fine = np.random.default_rng(seed + 1).normal(0, 1, (h, w)).astype(np.float32)
    v = (n - 0.5) * contrast * 2 + fine * 2.2
    arr = np.clip(np.array(base, np.float32)[None, None, :] + v[..., None], 0, 255).astype(np.uint8)
    img = Image.fromarray(arr, "RGB")
    return img


@lru_cache(maxsize=4)
def paper_texture(w=1400, h=1400, seed=5, color=PAPER):
    n = noise_field(w, h, 160, seed, 5)
    fine = np.random.default_rng(seed).normal(0, 1, (h, w)).astype(np.float32)
    v = (n - 0.5) * 26 + fine * 4
    arr = np.clip(np.array(color, np.float32)[None, None, :] + v[..., None], 0, 255).astype(np.uint8)
    return Image.fromarray(arr, "RGB")


def torn_mask(w, h, seed, jag=5, torn_edges="tb", margin=8):
    """Maske eines Papierschnipsels mit gerissenen Kanten."""
    r = random.Random(seed)
    m = margin
    pts = []

    def edge(p0, p1, torn):
        n = max(2, int(math.hypot(p1[0] - p0[0], p1[1] - p0[1]) / 7))
        for i in range(n):
            x = lerp(p0[0], p1[0], i / n)
            y = lerp(p0[1], p1[1], i / n)
            if torn:
                nx, ny = -(p1[1] - p0[1]), (p1[0] - p0[0])
                L = math.hypot(nx, ny) or 1
                d = (r.random() - 0.5) * 2 * jag + (r.random() - 0.5) * jag * 0.6
                x += nx / L * d
                y += ny / L * d
            pts.append((x, y))

    c = [(m, m), (w - m, m), (w - m, h - m), (m, h - m)]
    edge(c[0], c[1], "t" in torn_edges)
    edge(c[1], c[2], "r" in torn_edges)
    edge(c[2], c[3], "b" in torn_edges)
    edge(c[3], c[0], "l" in torn_edges)
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).polygon(pts, fill=255)
    return mask.filter(ImageFilter.GaussianBlur(0.7))


def paper_card(w, h, seed=0, color=PAPER, torn="tblr", jag=5, dark=False):
    tex = paper_texture(color=color) if not dark else paper_texture(color=(26, 26, 28), seed=8)
    r = random.Random(seed)
    ox, oy = r.randint(0, tex.width - w - 1), r.randint(0, tex.height - h - 1)
    card = tex.crop((ox, oy, ox + w, oy + h)).convert("RGBA")
    card.putalpha(torn_mask(w, h, seed, jag, torn))
    return card


def note(lines, fnt, seed=0, pad=(34, 22), color=PAPER, ink=INK, dark=False, align="center", line_gap=8,
         min_w=0, jag=5):
    """Papierschnipsel mit Schreibmaschinentext (wie '450.000 $' im Referenzvideo)."""
    if isinstance(lines, str):
        lines = [lines]
    imgs = [text_img(l, fnt, fill=ink if not dark else WHITE, pad=0) for l in lines]
    tw = max(max(i.width for i in imgs), min_w)
    th = sum(i.height for i in imgs) + line_gap * (len(imgs) - 1)
    w, h = tw + 2 * pad[0], th + 2 * pad[1]
    card = paper_card(w, h, seed, color, dark=dark, jag=jag)
    y = pad[1]
    for i in imgs:
        x = pad[0] + ((tw - i.width) // 2 if align == "center" else 0)
        card.alpha_composite(i, (x, y))
        y += i.height + line_gap
    return shadow(card, 9, (6, 10), 0.75)


def tape(w=120, h=38, seed=0, angle=0):
    r = random.Random(seed)
    t = Image.new("RGBA", (w, h), (225, 215, 185, 170))
    t.putalpha(torn_mask(w, h, seed, 3, "lr", margin=2).point(lambda v: int(v * 0.72)))
    return t.rotate(angle, expand=True, resample=Image.BICUBIC)


def pin(r=13, color=RED):
    s = r * 4
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    c = s // 2
    d.ellipse((c - r + 4, c - r + 7, c + r + 4, c + r + 7), fill=(0, 0, 0, 120))
    img = img.filter(ImageFilter.GaussianBlur(3))
    d = ImageDraw.Draw(img)
    d.ellipse((c - r, c - r, c + r, c + r), fill=color + (255,))
    d.ellipse((c - r * 0.45 - 3, c - r * 0.55 - 3, c - r * 0.45 + 4, c - r * 0.55 + 4), fill=(255, 190, 190, 230))
    return img


# ---------------------------------------------------------------- Fotos
def load_photo(name, max_side=2000):
    p = os.path.join(ASSETS, "media", name)
    img = Image.open(p)
    img = ImageOps.exif_transpose(img).convert("RGB")
    if max(img.size) > max_side:
        img.thumbnail((max_side, max_side), Image.LANCZOS)
    return img


def grade(img, sat=0.55, contrast=1.15, bright=0.92, tint=(0.96, 1.0, 1.06)):
    """Doku-Look: entsättigt, kontrastreich, leicht kühl."""
    img = ImageEnhance.Color(img).enhance(sat)
    img = ImageEnhance.Contrast(img).enhance(contrast)
    img = ImageEnhance.Brightness(img).enhance(bright)
    if tint != (1, 1, 1):
        r, g, b = img.split()
        r = r.point(lambda v: min(255, int(v * tint[0])))
        g = g.point(lambda v: min(255, int(v * tint[1])))
        b = b.point(lambda v: min(255, int(v * tint[2])))
        img = Image.merge("RGB", (r, g, b))
    return img


def bw(img, contrast=1.25):
    g = ImageOps.grayscale(img)
    g = ImageEnhance.Contrast(g).enhance(contrast)
    return Image.merge("RGB", (g, g, g))


def cover(img, w, h, fx=0.5, fy=0.5):
    """Bild füllend auf w x h zuschneiden (Fokuspunkt fx, fy)."""
    s = max(w / img.width, h / img.height)
    nw, nh = int(math.ceil(img.width * s)), int(math.ceil(img.height * s))
    im = img.resize((nw, nh), Image.LANCZOS)
    x = int(clamp(fx * nw - w / 2, 0, nw - w))
    y = int(clamp(fy * nh - h / 2, 0, nh - h))
    return im.crop((x, y, x + w, y + h))


def photo_card(img, w, h, seed=0, border=18, torn=True, color=(236, 234, 228), fx=0.5, fy=0.5):
    """Foto mit Papierrand (wie die angepinnten Fotos im Referenzvideo)."""
    ph = cover(img, w, h, fx, fy).convert("RGBA")
    cw, ch = w + 2 * border, h + 2 * border
    card = paper_card(cw, ch, seed, color, torn="tblr" if torn else "", jag=4)
    card.alpha_composite(ph, (border, border))
    return shadow(card, 12, (8, 14), 0.8)


# ---------------------------------------------------------------- Icons (Tabler, MIT)
@lru_cache(maxsize=128)
def icon(name, size=160, color=WHITE, stroke=1.6):
    import cairosvg
    p = os.path.join(ASSETS, "icons", name + ".svg")
    svg = open(p).read()
    hexc = "#%02x%02x%02x" % color
    svg = svg.replace('stroke="currentColor"', f'stroke="{hexc}"').replace('fill="currentColor"', f'fill="{hexc}"')
    svg = svg.replace('stroke-width="2"', f'stroke-width="{stroke}"')
    png = cairosvg.svg2png(bytestring=svg.encode(), output_width=size, output_height=size)
    return Image.open(io.BytesIO(png)).convert("RGBA")


@lru_cache(maxsize=64)
def glow_icon(name, size=160, color=WHITE, stroke=1.6, radius=10, strength=1.8, glow_color=None):
    return glow(icon(name, size, color, stroke), radius, strength, glow_color)


# ---------------------------------------------------------------- Kamera
def camera(world, cx, cy, zoom=1.0, rot_deg=0.0, out=(W, H), resample=Image.BILINEAR, fill=BG):
    """Ausschnitt einer Weltebene: Mittelpunkt (cx, cy), Zoom (Ausgabe-px pro Welt-px), Drehung."""
    r = math.radians(rot_deg)
    cs, sn = math.cos(r), math.sin(r)
    a, b = cs / zoom, -sn / zoom
    d, e = sn / zoom, cs / zoom
    c = cx - a * out[0] / 2 - b * out[1] / 2
    f = cy - d * out[0] / 2 - e * out[1] / 2
    if world.mode == "RGBA":
        world = world.convert("RGB")
    return world.transform(out, Image.AFFINE, (a, b, c, d, e, f), resample=resample, fillcolor=fill)


# ---------------------------------------------------------------- Linien
def bezier(p0, p1, p2, n=60):
    pts = []
    for i in range(n + 1):
        t = i / n
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]
        y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
        pts.append((x, y))
    return pts


def partial(pts, frac):
    """Erster Teil eines Polygonzugs (frac 0..1 der Länge)."""
    if frac <= 0 or len(pts) < 2:
        return pts[:1]
    if frac >= 1:
        return list(pts)
    seg = [math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1)]
    total = sum(seg)
    goal = total * frac
    out = [pts[0]]
    acc = 0
    for i, s in enumerate(seg):
        if acc + s >= goal:
            k = (goal - acc) / s if s else 0
            out.append((lerp(pts[i][0], pts[i + 1][0], k), lerp(pts[i][1], pts[i + 1][1], k)))
            return out
        out.append(pts[i + 1])
        acc += s
    return out


def string_line(canvas, p0, p1, frac=1.0, sag=60, width=5, color=RED, seed=0):
    """Roter Faden mit leichtem Durchhang zwischen zwei Pins."""
    mid = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 + sag)
    pts = partial(bezier(p0, mid, p1, 40), frac)
    if len(pts) < 2:
        return
    d = ImageDraw.Draw(canvas)
    d.line([(x + 3, y + 6) for x, y in pts], fill=(0, 0, 0, 110), width=width + 2, joint="curve")
    d.line(pts, fill=color + (255,), width=width, joint="curve")
    d.line([(x, y - 1) for x, y in pts], fill=(255, 120, 120, 120), width=max(1, width // 3))


def glow_line(size, pts, color=RED_GLOW, width=6, radius=14, strength=2.2, core=(255, 220, 220), dash=None):
    """Leuchtende Linie (z. B. Flugroute) als RGBA-Ebene in Größe size."""
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    if dash:
        _dashed(d, pts, color + (255,), width, dash)
    else:
        d.line(pts, fill=color + (255,), width=width, joint="curve")
    bl = layer.filter(ImageFilter.GaussianBlur(radius))
    bl.putalpha(bl.getchannel("A").point(lambda v: min(255, int(v * strength))))
    bl.alpha_composite(layer)
    if core and not dash:
        d2 = ImageDraw.Draw(bl)
        d2.line(pts, fill=core + (200,), width=max(1, width // 3), joint="curve")
    return bl


def _dashed(d, pts, fill, width, dash):
    on, off = dash
    acc, draw = 0.0, True
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        L = math.hypot(x1 - x0, y1 - y0)
        pos = 0.0
        while pos < L:
            seg = (on if draw else off) - acc
            step = min(seg, L - pos)
            if draw:
                k0, k1 = pos / L, (pos + step) / L
                d.line([(lerp(x0, x1, k0), lerp(y0, y1, k0)), (lerp(x0, x1, k1), lerp(y0, y1, k1))], fill=fill, width=width)
            pos += step
            acc += step
            if acc >= (on if draw else off) - 1e-6:
                acc, draw = 0.0, not draw


# ---------------------------------------------------------------- Karten (Natural Earth)
def merc_y(lat):
    lat = max(-85, min(85, lat))
    return math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))


class MapProj:
    def __init__(self, lon0, lon1, lat0, lat1, px_per_deg):
        self.lon0, self.lon1, self.lat0, self.lat1 = lon0, lon1, lat0, lat1
        self.k = px_per_deg * 180 / math.pi  # px pro Radiant
        self.w = int((lon1 - lon0) * px_per_deg)
        self.ytop = merc_y(lat1)
        self.h = int((merc_y(lat1) - merc_y(lat0)) * self.k)

    def __call__(self, lon, lat):
        return ((lon - self.lon0) * self.w / (self.lon1 - self.lon0), (self.ytop - merc_y(lat)) * self.k)


@lru_cache(maxsize=2)
def _geo(name):
    return json.load(open(os.path.join(ASSETS, "geo", name + ".geojson")))


def _rings(geom):
    if geom["type"] == "Polygon":
        return geom["coordinates"]
    if geom["type"] == "MultiPolygon":
        return [r for poly in geom["coordinates"] for r in poly]
    return []


def render_map(proj, land=(30, 32, 36), ocean=(9, 10, 13), coast=(215, 218, 225), borders=(70, 72, 78),
               coast_glow=True, grid=True, land_file="ne_50m_land"):
    """Dunkle Karte mit leuchtenden Küstenlinien (wie im Referenzvideo)."""
    w, h = proj.w, proj.h
    img = Image.new("RGB", (w, h), ocean)
    # sehr feines Gitter auf dem Meer
    if grid:
        d = ImageDraw.Draw(img)
        for lon in range(-180, 181, 5):
            if proj.lon0 <= lon <= proj.lon1:
                x = proj(lon, 0)[0]
                d.line([(x, 0), (x, h)], fill=(19, 21, 26), width=1)
        for lat in range(-80, 81, 5):
            if proj.lat0 <= lat <= proj.lat1:
                y = proj(0, lat)[1]
                d.line([(0, y), (w, y)], fill=(19, 21, 26), width=1)
    mask = Image.new("L", (w, h), 0)
    md = ImageDraw.Draw(mask)
    lines = Image.new("L", (w, h), 0)
    ld = ImageDraw.Draw(lines)
    pad = 6
    for feat in _geo(land_file)["features"]:
        for ring in _rings(feat["geometry"]):
            lons = [p[0] for p in ring]
            lats = [p[1] for p in ring]
            if max(lons) < proj.lon0 - pad or min(lons) > proj.lon1 + pad or max(lats) < proj.lat0 - pad or min(lats) > proj.lat1 + pad:
                continue
            pts = [proj(lo, la) for lo, la in ring]
            md.polygon(pts, fill=255)
            ld.line(pts + [pts[0]], fill=255, width=2)
    land_img = Image.new("RGB", (w, h), land)
    tex = wall_texture(w, h, 11, land, 7)
    img.paste(tex, (0, 0), mask)
    # Ländergrenzen
    bd = ImageDraw.Draw(img)
    for feat in _geo("ne_50m_admin_0_countries")["features"]:
        for ring in _rings(feat["geometry"]):
            lons = [p[0] for p in ring]
            lats = [p[1] for p in ring]
            if max(lons) < proj.lon0 - pad or min(lons) > proj.lon1 + pad or max(lats) < proj.lat0 - pad or min(lats) > proj.lat1 + pad:
                continue
            pts = [proj(lo, la) for lo, la in ring]
            bd.line(pts + [pts[0]], fill=borders, width=1)
    if coast_glow:
        gl = lines.filter(ImageFilter.GaussianBlur(7)).point(lambda v: min(255, int(v * 2.0)))
        img = Image.composite(Image.new("RGB", (w, h), (120, 124, 132)), img, gl)
    img = Image.composite(Image.new("RGB", (w, h), coast), img, lines)
    return img


def map_label(text, size=34, dot=True, color=WHITE, box=False):
    f = font("mono", size, 600)
    t = text_img(text, f, fill=(15, 15, 15) if box else color, pad=0)
    if box:
        b = Image.new("RGBA", (t.width + 18, t.height + 10), color + (235,))
        b.alpha_composite(t, (9, 5))
        t = b
    if not dot:
        return glow(t, 8, 1.2)
    r = size // 3
    img = Image.new("RGBA", (t.width + r * 2 + 16, max(t.height, 2 * r) + 4), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cy = img.height // 2
    d.ellipse((2, cy - r, 2 + 2 * r, cy + r), fill=color + (255,))
    img.alpha_composite(t, (2 * r + 14, cy - t.height // 2))
    return glow(img, 8, 1.3)


# ---------------------------------------------------------------- Postprocessing
class Post:
    """Vignette, Filmkorn, leichte Helligkeitsschwankung."""

    def __init__(self):
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.6)) ** 2)
        v = np.clip(1.0 - 0.55 * np.clip(r - 0.35, 0, None) ** 1.6, 0.35, 1.0)
        self.vig = Image.fromarray((v * 255).astype(np.uint8), "L")
        self.vig = Image.merge("RGB", (self.vig, self.vig, self.vig))
        rng = np.random.default_rng(42)
        self.grain = []
        for _ in range(6):
            g = rng.normal(0, 6.5, (H // 2, W // 2)).astype(np.float32)
            g = np.repeat(np.repeat(g, 2, 0), 2, 1)
            pos = Image.fromarray(np.clip(g, 0, 255).astype(np.uint8), "L")
            neg = Image.fromarray(np.clip(-g, 0, 255).astype(np.uint8), "L")
            self.grain.append((Image.merge("RGB", (pos, pos, pos)), Image.merge("RGB", (neg, neg, neg))))

    def __call__(self, img, t, vignette=True, grain=1.0):
        if vignette:
            img = ImageChops.multiply(img, self.vig)
        if grain > 0:
            pos, neg = self.grain[int(t * FPS) % len(self.grain)]
            img = ImageChops.subtract(ImageChops.add(img, pos), neg)
        return img


def rgb_split(img, dx=8, dy=0):
    r, g, b = img.split()
    r = ImageChops.offset(r, dx, dy)
    b = ImageChops.offset(b, -dx, -dy)
    return Image.merge("RGB", (r, g, b))


def glitch(img, amount, seed):
    """Digitaler Glitch: RGB-Versatz + verschobene Streifen."""
    if amount <= 0.01:
        return img
    r = random.Random(seed)
    img = rgb_split(img, int(18 * amount * (r.random() + 0.5)), 0)
    out = img.copy()
    for _ in range(int(3 + 9 * amount)):
        y = r.randint(0, H - 40)
        h = r.randint(8, int(30 + 140 * amount))
        dx = int((r.random() - 0.5) * 220 * amount)
        band = img.crop((0, y, W, min(H, y + h)))
        out.paste(ImageChops.offset(band, dx, 0), (0, y))
    return out


def motion_blur_x(img, px):
    """Schnelle horizontale Bewegungsunschärfe (Box-Filter über kumulierte Summen)."""
    px = int(abs(px))
    if px < 2:
        return img
    a = np.asarray(img, np.float32)
    c = np.cumsum(np.pad(a, ((0, 0), (px, px), (0, 0)), mode="edge"), axis=1)
    out = (c[:, 2 * px:, :] - c[:, :-2 * px, :]) / (2 * px)
    out = out[:, : a.shape[1], :]
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGB")


def motion_blur_y(img, px):
    return motion_blur_x(img.transpose(Image.TRANSPOSE), px).transpose(Image.TRANSPOSE)


def soft_blur(img, factor=8):
    """Schneller, starker Weichzeichner über Herunter-/Hochskalieren."""
    small = img.resize((max(1, img.width // factor), max(1, img.height // factor)), Image.BILINEAR)
    return small.resize(img.size, Image.BICUBIC)
