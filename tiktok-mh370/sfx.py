"""Sounddesign für das MH370-TikTok: alle Effekte werden synthetisch erzeugt (keine fremden Samples).

    python sfx.py   ->  build/mix.wav  (Stimme + Effekte + Drone, auf -14 LUFS normalisiert)
"""
import math
import os
import subprocess
import wave

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000
DUR = 75.3
VOICE = os.path.join(HERE, "assets", "audio", "voice.mp3")
BUILD = os.path.join(HERE, "build")
rng = np.random.default_rng(7)


# ---------------------------------------------------------------- Grundbausteine
def t_axis(d):
    return np.arange(int(d * SR)) / SR


def env_ad(n, a, d, curve=4.0):
    """Attack/Decay-Hüllkurve (Sekunden)."""
    na, nd = max(1, int(a * SR)), max(1, int(d * SR))
    e = np.concatenate([np.linspace(0, 1, na), np.exp(-curve * np.linspace(0, 1, nd))])
    e = e[:n] if len(e) >= n else np.pad(e, (0, n - len(e)))
    return e


def lowpass(x, fc):
    """Einpoliger Tiefpass, fc darf ein Array sein (zeitvariabel)."""
    fc = np.broadcast_to(np.asarray(fc, np.float64), x.shape)
    a = 1 - np.exp(-2 * np.pi * fc / SR)
    y = np.empty_like(x)
    s = 0.0
    for i in range(len(x)):
        s += a[i] * (x[i] - s)
        y[i] = s
    return y


def highpass(x, fc):
    return x - lowpass(x, fc)


def bandnoise(d, f0, f1, q=1.0):
    """Rauschen mit wanderndem Band (für Whooshes)."""
    n = int(d * SR)
    x = rng.normal(0, 1, n)
    fc = np.geomspace(f0, f1, n)
    lo = lowpass(x, fc * (1 + 0.6 / q))
    return lo - lowpass(lo, fc * (1 - 0.4 / q) * 0.6)


def spectral(x, fn):
    """Rauschen spektral formen (fn: Frequenz -> Verstärkung)."""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X * fn(f), len(x))


def norm(x, peak=1.0):
    m = np.max(np.abs(x)) or 1
    return x / m * peak


# ---------------------------------------------------------------- Effekte
def whoosh(d=0.55, up=True, bright=1.0):
    n = int(d * SR)
    f0, f1 = (300, 5000 * bright) if up else (5000 * bright, 250)
    x = bandnoise(d, f0, f1, 0.8)
    t = np.linspace(0, 1, n)
    e = np.sin(np.pi * t ** (0.6 if up else 0.4)) ** 2
    return norm(x * e, 0.9)


def boom(d=1.8, f0=95, f1=32, click=0.5):
    t = t_axis(d)
    f = f1 + (f0 - f1) * np.exp(-t * 9)
    ph = 2 * np.pi * np.cumsum(f) / SR
    body = np.sin(ph) * np.exp(-t * 2.6)
    sub = np.sin(2 * np.pi * 38 * t) * np.exp(-t * 2.0) * 0.6
    n = len(t)
    cl = lowpass(rng.normal(0, 1, n), 2500) * env_ad(n, 0.001, 0.08, 6) * click
    return norm(np.tanh((body + sub + cl) * 1.6), 1.0)


def hit(d=0.6, f0=180, f1=55, noise=0.8):
    """Kurzer, druckvoller Treffer für Text-Slams."""
    t = t_axis(d)
    f = f1 + (f0 - f1) * np.exp(-t * 25)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7)
    n = len(t)
    nz = highpass(rng.normal(0, 1, n), 800) * env_ad(n, 0.001, 0.12, 7) * noise
    return norm(np.tanh((body + nz * 0.5) * 2.0), 1.0)


def stamp_sfx():
    t = t_axis(0.5)
    n = len(t)
    thud = np.sin(2 * np.pi * (70 + 80 * np.exp(-t * 40)) * t) * np.exp(-t * 14)
    crack = lowpass(rng.normal(0, 1, n), 3500) * env_ad(n, 0.0005, 0.05, 8)
    return norm(np.tanh((thud * 1.2 + crack * 0.8) * 2), 1.0)


def paper(d=0.25):
    n = int(d * SR)
    x = highpass(rng.normal(0, 1, n), 1200) * env_ad(n, 0.002, d * 0.8, 5)
    t = t_axis(d)
    thud = np.sin(2 * np.pi * 120 * t) * np.exp(-t * 30) * 0.6
    return norm(x * 0.6 + thud, 0.9)


def tick(f=2400, d=0.03):
    t = t_axis(d)
    return np.sin(2 * np.pi * f * t) * np.exp(-t * 160) + highpass(rng.normal(0, 0.3, len(t)), 3000) * np.exp(-t * 300)


def pop_sfx():
    t = t_axis(0.18)
    f = 300 + 900 * np.exp(-t * 30)
    return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 22), 0.9)


def beep(f=1000, d=0.18, f2=None):
    t = t_axis(d)
    s = np.sin(2 * np.pi * f * t)
    if f2:
        s = np.where(t < d / 2, s, np.sin(2 * np.pi * f2 * t))
    return s * env_ad(len(t), 0.005, d, 3)


def sat_ping():
    t = t_axis(0.9)
    s = 0.6 * np.sin(2 * np.pi * 1760 * t) + 0.4 * np.sin(2 * np.pi * 2637 * t)
    s *= np.exp(-t * 6)
    echo = np.zeros_like(s)
    k = int(0.18 * SR)
    echo[k:] = s[:-k] * 0.35
    return norm(s + echo, 0.8)


def sonar():
    t = t_axis(2.2)
    s = np.sin(2 * np.pi * 1180 * t) * np.exp(-t * 2.2) * (1 - np.exp(-t * 200))
    out = s.copy()
    for k, g in ((0.35, 0.4), (0.7, 0.2), (1.05, 0.1)):
        d = int(k * SR)
        out[d:] += s[:-d] * g
    return norm(lowpass(out, 3000), 0.8)


def radar_blip():
    t = t_axis(0.25)
    return np.sin(2 * np.pi * 880 * t) * np.exp(-t * 18)


def glitch_sfx(d=0.25):
    n = int(d * SR)
    x = rng.normal(0, 1, n)
    hold = int(SR / 900)
    x = np.repeat(x[::hold], hold)[:n]  # Bitcrush / Sample-Hold
    t = t_axis(d)
    buzz = np.sign(np.sin(2 * np.pi * 120 * t)) * 0.5
    gate = (np.sin(2 * np.pi * 37 * t) > -0.2).astype(float)
    return norm((x * 0.7 + buzz) * gate * env_ad(n, 0.002, d, 2), 0.8)


def static(d=1.3):
    n = int(d * SR)
    x = spectral(rng.normal(0, 1, n), lambda f: ((f > 400) & (f < 3500)).astype(float))
    crackle = (rng.random(n) > 0.9993) * rng.normal(0, 4, n)
    e = np.minimum(1, np.linspace(0, 6, n)) * np.minimum(1, np.linspace(6, 0, n))
    return norm((x + crackle) * e, 0.5)


def flatline(d=1.0):
    t = t_axis(d)
    return np.sin(2 * np.pi * 1000 * t) * env_ad(len(t), 0.005, d, 1.5) * 0.6


def shutter():
    a = tick(3200, 0.025)
    b = paper(0.12) * 0.5
    out = np.zeros(int(0.2 * SR))
    out[: len(a)] += a
    k = int(0.06 * SR)
    out[k:k + len(b)] += b[: len(out) - k]
    return out


def scribble(d=0.35):
    n = int(d * SR)
    x = spectral(rng.normal(0, 1, n), lambda f: np.exp(-((f - 2500) / 1500) ** 2))
    am = 0.5 + 0.5 * np.sin(2 * np.pi * 14 * t_axis(d))
    return norm(x * am * env_ad(n, 0.01, d, 2), 0.5)


def riser(d=1.2):
    n = int(d * SR)
    x = bandnoise(d, 200, 6000, 1.5)
    t = t_axis(d)
    tone = np.sin(2 * np.pi * np.cumsum(np.geomspace(100, 800, n)) / SR) * 0.3
    return norm((x + tone) * np.linspace(0, 1, n) ** 2, 0.8)


def flap_clatter(d=0.6, rate=45):
    out = np.zeros(int(d * SR))
    k = 0.0
    while k < d - 0.03:
        tk = tick(rng.uniform(1500, 3500), 0.02) * rng.uniform(0.3, 0.8)
        i = int(k * SR)
        out[i:i + len(tk)] += tk[: len(out) - i]
        k += 1 / rate * rng.uniform(0.6, 1.4)
    return out


def typewriter(n_chars, cps=22):
    out = np.zeros(int((n_chars / cps + 0.2) * SR))
    for c in range(n_chars):
        tk = tick(rng.uniform(1800, 2600), 0.03) * rng.uniform(0.5, 1.0)
        th = pop_sfx()[: int(0.02 * SR)] * 0.2
        i = int(c / cps * SR)
        out[i:i + len(tk)] += tk
        out[i:i + len(th)] += th
    return out


def heartbeat():
    t = t_axis(0.5)
    one = np.sin(2 * np.pi * 52 * t) * np.exp(-t * 16)
    out = np.zeros(int(0.7 * SR))
    out[: len(one)] += one
    k = int(0.2 * SR)
    out[k:k + len(one)] += one[: len(out) - k] * 0.7
    return norm(out, 1.0)


# ---------------------------------------------------------------- Drone
def drone(d):
    n = int(d * SR)
    t = np.arange(n) / SR
    s = np.zeros(n)
    for f, g in ((55, 0.5), (55.4, 0.4), (82.4, 0.25), (110.2, 0.15), (164.8, 0.06)):
        s += g * np.sin(2 * np.pi * f * t + 0.3 * np.sin(2 * np.pi * 0.07 * t * f / 55))
    air = spectral(rng.normal(0, 1, n), lambda f: np.exp(-((np.log(f + 1) - np.log(400)) / 0.6) ** 2)) * 0.12
    lfo = 0.75 + 0.25 * np.sin(2 * np.pi * t / 9.0)
    return (s + air) * lfo


# ---------------------------------------------------------------- Cues (Zeit, Effekt, Pegel)
def cues():
    C = []
    add = lambda t, snd, g: C.append((t, snd, g))
    add(0.0, boom(2.2), 0.55)
    add(0.0, whoosh(0.5, False), 0.35)
    add(2.45, glitch_sfx(0.25), 0.4)
    add(3.04, hit(), 0.6)
    add(3.04, boom(1.2, 80, 35), 0.35)
    add(3.72, glitch_sfx(0.4), 0.45)
    add(3.72, beep(1500, 0.5, 700), 0.2)
    add(4.32, whoosh(0.4), 0.45)
    add(4.47, hit(0.4, 250, 80), 0.3)
    add(4.55, paper(0.3), 0.4)
    add(5.52, stamp_sfx(), 0.75)
    add(5.52, boom(1.0, 70, 30, 0.2), 0.35)
    add(6.44, whoosh(0.4), 0.45)
    add(6.8, paper(), 0.45)
    add(7.7, paper(0.2), 0.3)
    add(8.82, paper(0.35), 0.55)
    add(8.9, scribble(0.4), 0.25)
    add(9.4, scribble(0.5), 0.25)
    add(10.2, hit(0.5, 160, 60), 0.45)
    add(10.2, paper(0.3), 0.35)
    add(10.62, pop_sfx(), 0.3)
    add(11.55, whoosh(0.45), 0.45)
    for i in range(24):
        add(12.2 + i * 0.052, tick(2000 + i * 30, 0.025), 0.18)
    add(13.45, hit(0.5, 200, 70, 0.4), 0.35)
    add(14.67, whoosh(0.4, False), 0.4)
    add(15.15, beep(1320, 0.12), 0.12)
    add(16.12, beep(1047, 0.2, 1568), 0.16)
    add(17.94, boom(1.6, 70, 30), 0.5)
    add(18.0, static(1.25), 0.35)
    add(18.66, glitch_sfx(0.2), 0.35)
    add(19.2, glitch_sfx(0.3), 0.45)
    add(19.2, flatline(1.1), 0.22)
    add(19.72, hit(), 0.55)
    add(20.42, glitch_sfx(0.3), 0.35)
    for tb in (20.75, 22.35):
        add(tb, radar_blip(), 0.12)
    add(21.62, glitch_sfx(0.25), 0.35)
    add(21.62, beep(900, 0.6, 500), 0.15)
    add(22.3, hit(), 0.5)
    add(23.75, whoosh(0.5), 0.45)
    for i in range(7):
        add(24.45 + i * 0.55, sat_ping(), 0.22)
    add(26.4, whoosh(0.5, False, 0.6), 0.25)
    add(27.82, hit(), 0.5)
    add(28.0, hit(0.4, 150, 60), 0.35)
    add(29.67, whoosh(0.4), 0.45)
    add(30.0, pop_sfx(), 0.3)
    add(31.26, hit(0.45), 0.4)
    add(31.64, hit(), 0.5)
    add(32.85, whoosh(0.35), 0.35)
    add(33.0, shutter(), 0.4)
    add(34.3, hit(), 0.45)
    add(34.6, shutter(), 0.45)
    add(35.14, hit(0.45), 0.4)
    add(35.7, pop_sfx(), 0.3)
    add(36.54, whoosh(0.35), 0.45)
    for tt in (36.84, 37.33, 38.45):
        add(tt, whoosh(0.3, False, 1.2), 0.35)
    add(39.64, riser(0.9), 0.18)
    add(40.1, whoosh(0.45), 0.45)
    for i in range(30):
        add(40.5 + i * 0.053, tick(2200, 0.02), 0.13)
    add(42.32, boom(2.0, 60, 30, 0.0), 0.25)
    add(43.57, whoosh(0.4), 0.45)
    add(43.99, hit(), 0.45)
    add(44.42, paper(0.3), 0.5)
    add(44.42, hit(0.4, 140, 60), 0.3)
    add(45.2, pop_sfx(), 0.3)
    add(45.77, whoosh(0.4, False), 0.4)
    for tt in (46.02, 46.4, 46.8, 47.2, 47.5, 47.8):
        add(tt, pop_sfx(), 0.25)
    add(46.02, hit(0.4), 0.35)
    add(47.0, paper(0.3), 0.35)
    add(48.15, whoosh(0.8, False, 0.4), 0.45)
    add(48.4, boom(2.4, 55, 25, 0.0), 0.35)
    for i in range(3):
        add(48.5 + i * 0.8, sonar(), 0.13)
    add(49.12, hit(0.6, 120, 40), 0.5)
    add(50.26, stamp_sfx(), 0.75)
    add(50.26, boom(1.2, 70, 30, 0.2), 0.35)
    add(50.85, glitch_sfx(0.3), 0.4)
    add(52.06, hit(0.45), 0.45)
    add(52.06, glitch_sfx(0.15), 0.25)
    add(52.68, hit(), 0.45)
    add(53.05, whoosh(0.3), 0.35)
    add(53.2, pop_sfx(), 0.4)
    add(53.55, whoosh(0.4, False), 0.35)
    add(53.94, hit(0.45), 0.4)
    add(54.74, hit(), 0.45)
    add(55.57, whoosh(0.4), 0.45)
    for tt in (55.95, 56.25, 56.55, 56.85, 57.15, 57.45):
        add(tt, paper(0.25), 0.45)
        add(tt, hit(0.3, 200, 90, 0.3), 0.2)
    add(57.94, boom(1.8, 70, 30), 0.45)
    for i in range(6):
        add(58.38 + i * 0.22, scribble(0.2), 0.3)
    add(60.08, stamp_sfx(), 0.9)
    add(60.08, boom(3.0, 75, 28, 0.3), 0.6)
    add(61.7, whoosh(0.7, False, 0.5), 0.25)
    add(62.15, flap_clatter(0.9), 0.35)
    add(62.34, pop_sfx(), 0.3)
    for tt in (63.5, 64.5, 65.48):
        add(tt, flap_clatter(0.4), 0.3)
    add(65.48, boom(1.5, 70, 30, 0.1), 0.4)
    add(66.34, scribble(0.4), 0.35)
    add(67.05, whoosh(0.4), 0.4)
    add(67.2, shutter(), 0.35)
    add(67.5, typewriter(22), 0.35)
    add(68.5, hit(0.4, 140, 60, 0.3), 0.3)
    add(69.8, whoosh(0.6), 0.45)
    add(70.0, boom(3.5, 70, 26, 0.3), 0.6)
    add(71.28, hit(), 0.5)
    add(72.74, hit(), 0.5)
    add(73.6, whoosh(0.4), 0.35)
    add(73.8, pop_sfx(), 0.35)
    # Herzschlag in den Spannungsmomenten
    for start, end in ((17.94, 23.6), (48.4, 50.9), (57.9, 61.6)):
        tt = start
        while tt < end:
            add(tt, heartbeat(), 0.22)
            tt += 0.86
    return C


# ---------------------------------------------------------------- Mischen
def load_voice():
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", VOICE, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def reverb_ir(d=1.6):
    n = int(d * SR)
    t = np.arange(n) / SR
    ir = rng.normal(0, 1, n) * np.exp(-t * 4.2)
    ir = lowpass(ir, 5000)
    ir[0] = 0
    return ir / np.sqrt(np.sum(ir ** 2))


def fft_conv(x, h):
    n = len(x) + len(h) - 1
    N = 1 << (n - 1).bit_length()
    return np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(h, N), N)[: len(x)]


def build():
    os.makedirs(BUILD, exist_ok=True)
    n = int(DUR * SR)
    voice = load_voice()[:n]
    voice = np.pad(voice, (0, n - len(voice)))
    fx = np.zeros(n)
    for (t0, snd, g) in cues():
        i = int(t0 * SR)
        if i >= n:
            continue
        seg = snd[: n - i] * g
        fx[i:i + len(seg)] += seg
    wet = fft_conv(fx, reverb_ir())
    fx = fx + wet * 0.22
    # Drone mit Ducking unter der Stimme
    dr = drone(DUR)[:n] * 0.10
    env = np.abs(voice)
    k = int(0.15 * SR)
    env = np.convolve(env, np.ones(k) / k, mode="same")
    duck = 1 - 0.45 * np.clip(env / (np.percentile(env, 95) + 1e-9), 0, 1)
    # Drone schwillt in den Spannungsmomenten an, Ausklang am Ende
    tt = np.arange(n) / SR
    swell = 1 + 0.8 * (np.exp(-((tt - 20) / 3.5) ** 2) + np.exp(-((tt - 49.5) / 2) ** 2) +
                       np.exp(-((tt - 61) / 1.6) ** 2) + np.exp(-((tt - 72) / 3) ** 2))
    fade_in = np.clip(tt / 0.5, 0, 1)
    dr = dr * duck * swell * fade_in
    fx_duck = 1 - 0.25 * np.clip(env / (np.percentile(env, 95) + 1e-9), 0, 1)
    mix = voice * 1.0 + fx * 0.45 * fx_duck + dr
    fade_out = np.clip((DUR - tt) / 0.6, 0, 1)
    mix *= fade_out
    mix = np.tanh(mix * 1.1) / 1.1  # weiches Limiting
    raw = os.path.join(BUILD, "mix_raw.wav")
    with wave.open(raw, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
    out = os.path.join(BUILD, "mix.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af",
                    "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(SR), "-ac", "2", out], check=True)
    print("fertig:", out)
    return out


if __name__ == "__main__":
    build()
