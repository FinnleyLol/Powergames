"""Score, sound design and master. Everything is synthesised here with numpy/scipy (no samples, no licences).
   python audio.py  ->  build/mix.wav (voice + score + effects), build/mix_nomusic.wav"""
import json, os, subprocess, sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
import wave
H = os.path.dirname(os.path.abspath(__file__)); B = H + '/build/'; SR = 48000
TL = json.load(open(B + 'timeline.json')); DUR = TL['duration']; N = int(DUR * SR); R = np.random.default_rng(4)
def C(i, w=None):
    p = next(q for q in TL['phrases'] if q['id'] == i)
    return p['t0'] if w is None else next(q[1] for q in p['words'] if q[0].lower().startswith(w))
def T(d): return np.arange(int(d * SR)) / SR
def filt(x, k, f, o=2): return sosfilt(butter(o, f, k, fs=SR, output='sos'), x)
def nz(d): return R.standard_normal(int(d * SR))
def f0(n): return 440 * 2 ** ((n - 69) / 12)
def ad(n, a, d): t = np.arange(n) / SR; return np.minimum(1, t / max(a, 1e-4)) * np.exp(-np.maximum(0, t - a) / d)
def sweepf(x, a, b, bw=1.2, curve=1.):
    y = np.zeros(len(x)); bl = 512; zi = None
    for i in range(0, len(x), bl):
        f = a * (b / a) ** ((i / len(x)) ** curve); s = butter(1, [max(20, f / bw), min(22000, f * bw)], 'bandpass', fs=SR, output='sos')
        if zi is None: zi = np.zeros((s.shape[0], 2))
        y[i:i + bl], zi = sosfilt(s, x[i:i + bl], zi=zi)
    return y
mus = np.zeros((N + SR * 8, 2)); fx = np.zeros((N + SR * 8, 2)); snd = np.zeros((N + SR * 8, 2))
def put(b, x, t, g=1., pan=0., send=0.):
    i = int(max(0, t) * SR); a = (pan + 1) * np.pi / 4; x = np.asarray(x)
    if x.ndim == 1: x = np.stack([x * np.cos(a), x * np.sin(a)], 1) * 1.2
    x = x[:len(b) - i]; b[i:i + len(x)] += x * g
    if send: snd[i:i + len(x)] += x * g * send
# ---------- instruments
def boom(d=2.6, f=34, hit=1.):
    t = T(d); return np.tanh(1.5 * (np.sin(2 * np.pi * np.cumsum(f + 85 * np.exp(-t / .045)) / SR) * np.exp(-t / .62) + hit * .5 * filt(nz(d), 'lowpass', 1500) * np.exp(-t / .05)))
def whoosh(d=.5, a=300, b=5200, pk=.6): x = nz(d); n = len(x); u = np.arange(n) / n; e = np.where(u < pk, (u / pk) ** 2.4, ((1 - u) / (1 - pk)) ** 1.7); return sweepf(x, a, b, 1.9) * e * 3
def riser(d, a=200, b=7000): t = T(d); u = t / d; return sweepf(nz(d), a, b, 1.7) * u ** 2.4 * 2 + .22 * np.sin(2 * np.pi * np.cumsum(110 * 2 ** (2.6 * u ** 1.6)) / SR) * u ** 2
def tick(f=2600, d=.006): t = T(.05); return np.sin(2 * np.pi * f * t) * np.exp(-t / d) + .4 * filt(nz(.05), 'highpass', 5000) * np.exp(-t / .002)
def clack(): t = T(.09); return filt(nz(.09), 'bandpass', [900, 4200]) * np.exp(-t / .008) * 2 + .5 * np.sin(2 * np.pi * 340 * t) * np.exp(-t / .018)
def blip(f=880, d=.09): t = T(.25); return np.sin(2 * np.pi * f * t + 1.2 * np.sin(2 * np.pi * f * 2 * t) * np.exp(-t / .02)) * ad(len(t), .002, d)
def data(d, r=26): 
    x = np.zeros(int(d * SR) + SR)
    for k in np.arange(0, d, 1 / r): 
        if R.random() < .8: s = blip(R.choice([1200, 1500, 1800, 2400, 3000]), .012); i = int(k * SR); x[i:i + len(s)] += s * R.uniform(.3, 1)
    return x
def glass(n, d=2.2): t = T(d * 1.6); f = f0(n); return sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t / (d * q)) for r, a, q in [(1, 1, .5), (2.01, .35, .3), (3.9, .16, .16), (6.8, .07, .08)]) * np.minimum(1, t / .003)
def glitch(d=.25): x = nz(d); k = np.repeat(R.uniform(-1, 1, int(d * 220) + 1), int(SR / 220) + 1)[:len(x)]; return np.sign(k) * np.abs(x) ** .4 * (np.repeat(R.random(int(d * 40) + 1) > .4, int(SR / 40) + 1)[:len(x)]) * .5
def heart(): t = T(.5); g = lambda o, a: a * np.sin(2 * np.pi * (48 + 40 * np.exp(-np.maximum(0, t - o) / .03)) * (t - o)) * np.exp(-np.maximum(0, t - o) / .07) * (t >= o); return g(0, 1) + g(.17, .7)
def horn(n, d, bright=1.):
    t = T(d); x = np.zeros((len(t), 2))
    for i, dt in enumerate([-.09, -.03, .04, .1]): 
        ph = 2 * np.pi * f0(n + dt) * t + R.random() * 6; s = sum(np.sin(ph * h) / h ** 1.05 for h in range(1, 14)); x[:, i % 2] += s
    e = np.minimum(1, t / .05) * np.minimum(1, (d - t) / (d * .55)); x = np.stack([sweepf(x[:, c], 1300 * bright, 260, 6) + filt(x[:, c], 'lowpass', 240) for c in (0, 1)], 1); return np.tanh(x * e[:, None] * .8)
def pad(ns, d, cut=900, a=.8, r=1.2, mo=.25):
    t = T(d); x = np.zeros((len(t), 2))
    for n in ns:
        for i, dt in enumerate([-.07, -.02, .03, .08]): ph = f0(n + dt) * t + R.random(); x[:, i % 2] += (2 * (ph % 1) - 1) * .5 + .3 * np.sin(2 * np.pi * ph)
    x = filt(x.T, 'lowpass', cut, 2).T / max(1, len(ns)) ** .6; e = np.minimum(1, t / a) * np.clip((d - t) / r, 0, 1); return x * (e * (1 - mo + mo * np.sin(2 * np.pi * .23 * t + 1)))[:, None] * .5
def pluck(n, d=.35, cut=2600): t = T(d * 3); f = f0(n); s = sum(np.sin(2 * np.pi * f * h * t) / h * np.exp(-t * (1.6 + h * .9) / d) for h in range(1, 10)); return filt(s, 'lowpass', cut) * np.minimum(1, t / .002)
def ostinato(t0, t1, notes, step, g=.2, cut=2200, up=0.):
    k = 0; t = t0
    while t < t1 - .02: u = (t - t0) / (t1 - t0); put(mus, pluck(notes[k % len(notes)], .2, cut * (1 + up * u)), t, g * (.6 + .4 * (k % 4 == 0)) * (1 + up * .4 * u), .5 * (-1) ** k, .35); k += 1; t += step
def pulse(t0, t1, n, step, g=.3):
    t = t0
    while t < t1 - .02: x = T(step * .9); put(mus, np.tanh(2 * np.sin(2 * np.pi * f0(n) * x)) * ad(len(x), .004, step * .28), t, g); t += step
# ================= time: Z = cuts, c() = cue in the voice take
_c = json.load(open(B + 'cuts.json')) + [['end', DUR, None, 0, 'E']]; Z = {q[0]: (q[1], _c[i + 1][1]) for i, q in enumerate(_c[:-1])}
def c(i, w=None):
    p = next(q for q in TL['phrases'] if q['id'] == i)
    if w is None: return p['t0']
    w, _, k = w.partition('#'); return [q[1] for q in p['words'] if q[0].lower().startswith(w.lower())][int(k or 1) - 1]
def ce(i): return next(q for q in TL['phrases'] if q['id'] == i)['t1']
def thunk(f=95): t = T(.5); return np.tanh(2 * np.sin(2 * np.pi * np.cumsum(f * (1 + 1.4 * np.exp(-t / .012))) / SR) * np.exp(-t / .07)) + .7 * filt(nz(.5), 'bandpass', [700, 3200]) * np.exp(-t / .014)
def hum(d, f=100): t = T(d); return sum(np.sin(2 * np.pi * f * h * t) / h for h in (1, 2, 3, 5, 7)) * np.minimum(1, t / .05) * np.clip((d - t) / .2, 0, 1) * .4
def pen(d): t = T(d); return filt(nz(d), 'bandpass', [1800, 6500]) * (.5 + .5 * np.abs(np.sin(2 * np.pi * 5.2 * t + 2 * np.sin(9 * t)))) * np.minimum(1, t / .03) * np.clip((d - t) / .06, 0, 1)
def paper(d=.4): t = T(d); return filt(nz(d), 'bandpass', [1200, 7000]) * np.minimum(1, t / .02) * np.exp(-t / (d * .35)) * (.6 + .4 * np.sin(2 * np.pi * 31 * t))
def printer(d):  # thermal printer: motor whine in little bursts
    x = np.zeros(int(d * SR)); k = 0.
    while k < d - .06: l = R.uniform(.05, .11); t = T(l); s = (np.sign(np.sin(2 * np.pi * R.choice([410, 440, 470]) * t)) * .35 + filt(nz(l), 'bandpass', [2000, 6000]) * .8) * np.minimum(1, t / .004) * np.clip((l - t) / .01, 0, 1); i = int(k * SR); s = s[:len(x) - i]; x[i:i + len(s)] += s; k += l + R.uniform(.015, .05)
    return filt(x, 'lowpass', 5200)
def coin(n=88): t = T(.9); f = f0(n); return (np.sin(2 * np.pi * f * t) + .6 * np.sin(2 * np.pi * f * 1.5 * t) + .35 * np.sin(2 * np.pi * f * 2.76 * t)) * np.exp(-t / .16) * np.minimum(1, t / .001)
def chipclack(): t = T(.06); return filt(nz(.06), 'bandpass', [2600, 7000]) * np.exp(-t / .006) * 2 + np.sin(2 * np.pi * 2900 * t) * np.exp(-t / .008) * .5
def water(d): t = T(d); return (filt(nz(d), 'bandpass', [350, 2200]) * (.7 + .3 * np.sin(2 * np.pi * 7 * t + 3 * np.sin(4 * t)))) * np.minimum(1, t / .3) * np.clip((d - t) / .5, 0, 1)
def hiss(d): t = T(d); return filt(nz(d), 'highpass', 2600) * np.minimum(1, t / .2) * np.clip((d - t) / .4, 0, 1)
# ================= score. scene: (chord, gain, cutoff, reverb) (arp, step, gain, cutoff, rise) (pulse note, step, gain)
M = {'gone': ([36, 43, 48, 55, 62], .46, 900, .65), 'toilet': ([41, 48, 53, 57, 64], .36, 1500, .5), 'scan': ([39, 46, 51, 55, 60], .30, 1900, .25), 'result': ([44, 51, 56, 60, 63], .30, 2000, .3), 'washer': ([38, 45, 50, 57, 64], .42, 1200, .6), 'cycle': ([43, 50, 55, 59, 62], .30, 1900, .3), 'bikes': ([36, 43, 48, 52, 59], .40, 1300, .45), 'driver': ([41, 48, 53, 57, 64], .42, 1600, .5), 'cat': ([39, 46, 51, 58, 62], .36, 1500, .4), 'sushi': ([33, 40, 45, 48, 52], .32, 1700, .25), 'chain': ([36, 43, 48, 51, 55], .30, 1800, .2),
     'factory': ([31, 38, 43, 46, 53], .48, 900, .55), 'science': ([40, 47, 52, 59, 62], .38, 1500, .5), 'review': ([45, 52, 57, 61], .38, 1200, .5), 'care': ([37, 44, 49, 53, 56], .46, 750, .65), 'people': ([33, 40, 45, 52, 55], .40, 900, .5), 'desks': ([31, 38, 43, 46, 50], .48, 900, .55), 'clean': ([41, 48, 53, 57], .34, 1600, .4), 'ontime': ([43, 50, 55, 59], .34, 1700, .4), 'works': ([45, 52, 57, 60], .36, 1800, .4), 'home': ([36, 43, 48, 55, 59, 62], .48, 1100, .8)}
AR = {'toilet': ([65, 69, 72, 76, 72, 69], .36, .10, 2400, .4), 'scan': ([63, 67, 70, 75, 70, 67], .22, .12, 3000, .3), 'result': ([68, 72, 75, 80, 75, 72], .22, .12, 3200, .3), 'cycle': ([67, 71, 74, 79, 74, 71], .2, .12, 3200, .3), 'bikes': ([60, 64, 67, 71, 67, 64], .25, .10, 2600, .4), 'driver': ([65, 69, 72, 76, 81, 76], .21, .11, 2800, .5), 'cat': ([63, 70, 74, 75, 74, 70], .28, .11, 2800, .5), 'sushi': ([69, 72, 76, 81, 76, 72], .21, .11, 3000, 0), 'chain': ([60, 63, 67, 72, 67, 63], .18, .12, 3000, .8), 'science': ([64, 71, 74, 76, 74, 71], .24, .11, 3000, .7), 'clean': ([65, 69, 72, 77], .22, .10, 2800, .2), 'ontime': ([67, 71, 74, 79], .22, .11, 3000, .2), 'works': ([69, 72, 76, 81], .22, .12, 3200, .2), 'home': ([67, 71, 74, 79, 74, 71], .5, .09, 2200, 0)}
PU = {'scan': (39, .44, .18), 'result': (44, .44, .18), 'cycle': (43, .4, .20), 'bikes': (36, .5, .22), 'driver': (41, .42, .24), 'cat': (39, .56, .20), 'sushi': (33, .42, .22), 'chain': (36, .36, .24), 'factory': (31, .7, .28), 'science': (40, .48, .20), 'review': (33, .7, .20), 'people': (33, .7, .20), 'desks': (31, .6, .26), 'clean': (41, .44, .18), 'ontime': (43, .44, .2), 'works': (45, .44, .2)}
for s, (ch, g, cut, rv) in M.items(): b, e = Z[s]; put(mus, pad(ch, (DUR if s == 'home' else e) - b + .7, cut, 1.6 if s in ('gone', 'home') else .5, 3.0 if s == 'home' else .8, .2), max(0, b - .1), g, 0, rv)
for s, (ns, st, g, cut, up) in AR.items(): b, e = Z[s]; ostinato(b + .3, e - (4.5 if s == 'home' else .1), ns, st, g, cut, up)
for s, (n, st, g) in PU.items(): b, e = Z[s]; pulse(b + .2, e - .1, n, st, g)
# ================= effects: quiet, physical, always tied to something you see
W = lambda t, g=.3, p=0, **k: put(fx, whoosh(**k), t - k.get('d', .5) * k.get('pk', .6), g, p, .25)
def roll(d, a=300, b=1600): t = T(d); return filt(nz(d), 'bandpass', [a, b]) * (.65 + .35 * np.sin(2 * np.pi * 9 * t + 2 * np.sin(5 * t))) * np.minimum(1, t / .15) * np.clip((d - t) / .4, 0, 1)
def engine(d): t = T(d); return (np.sign(np.sin(2 * np.pi * 46 * t + .5 * np.sin(2 * np.pi * 5 * t))) * .3 + filt(nz(d), 'bandpass', [90, 500]) * (.6 + .4 * np.sin(2 * np.pi * 11.5 * t))) * np.minimum(1, t / .9) * np.clip((d - t) / 1.2, 0, 1)
def wood(f=300): t = T(.35); return (np.sin(2 * np.pi * f * t) * np.exp(-t / .03) + .6 * np.sin(2 * np.pi * f * 2.7 * t) * np.exp(-t / .015) + filt(nz(.35), 'bandpass', [600, 4500]) * np.exp(-t / .02)) * .8
def crackw(): t = T(.5); x = np.zeros(len(t)); [np.add.at(x, slice(i, i + 900), filt(nz(900 / SR), 'highpass', 900)[:900] * np.exp(-np.arange(900) / 160)) for i in (0, 700, 1500, 2900, 5200)]; return x * 1.3 + .8 * np.sin(2 * np.pi * 120 * t) * np.exp(-t / .05)
def clang(f=620): t = T(2.2); return sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t / d) for r, a, d in [(1, 1, .5), (2.32, .7, .36), (3.86, .5, .22), (5.7, .3, .12)])
def swish(d=.7): t = T(d); return filt(nz(d), 'bandpass', [1500, 6500]) * np.sin(np.pi * t / d) ** 2 * (.7 + .3 * np.sin(2 * np.pi * 40 * t))
def lamp(): t = T(.12); return filt(nz(.12), 'bandpass', [1800, 5200]) * np.exp(-t / .006)
def flap(): t = T(.09); return filt(nz(.09), 'bandpass', [900, 6000]) * np.exp(-t / .009) + .7 * np.sin(2 * np.pi * 210 * t) * np.exp(-t / .014)
def servo(d, a, b): t = T(d); f = a + (b - a) * np.sin(np.pi * t / d); return (.5 * np.sin(2 * np.pi * np.cumsum(f) / SR) + .3 * np.sin(4 * np.pi * np.cumsum(f) / SR) + .25 * filt(nz(d), 'bandpass', [700, 3000])) * np.minimum(1, t / .05) * np.clip((d - t) / .08, 0, 1)
def pop_(f=420): t = T(.12); return np.sin(2 * np.pi * np.cumsum(f + 380 * t / .12) / SR) * np.exp(-t / .03)
def tear(d=.4): t = T(d); return filt(nz(d), 'bandpass', [900, 7500]) * (.35 + .65 * (np.sin(2 * np.pi * 57 * t + 3 * np.sin(31 * t)) > 0)) * np.sin(np.pi * t / d) ** .6
def rope_(d): t = T(d); return filt(nz(d), 'bandpass', [250, 1300]) * (.3 + .7 * (np.sin(2 * np.pi * 7 * t + 2 * np.sin(3 * t)) > .3)) * np.sin(np.pi * t / d)
def breath(): t = T(1.1); return filt(nz(1.1), 'bandpass', [500, 2600]) * np.sin(np.pi * t / 1.1) ** 2
def chime(t0, g=.16): [put(fx, glass(n, 1.6), t0 + i * .26, g, .3, .5) for i, n in enumerate([76, 72, 79])]  # own three-note door bell
def bottle(f=2300): t = T(.5); return sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t / d) for r, a, d in [(1, 1, .05), (1.83, .5, .03), (2.9, .3, .02)]) * .7 + filt(nz(.5), 'bandpass', [1200, 5000]) * np.exp(-t / .006)
def rainfx(d): t = T(d); x = filt(nz(d), 'bandpass', [900, 6500]) * .6; [np.add.at(x, slice(i, i + 160), np.exp(-np.arange(160) / 40) * R.uniform(-.8, .8) * np.sin(np.arange(160) * .5)) for i in (R.random(int(d * 60)) * (len(x) - 200)).astype(int)]; return x * np.minimum(1, t / .5) * np.clip((d - t) / .5, 0, 1)
def breath(): t = T(1.1); return filt(nz(1.1), 'bandpass', [500, 2600]) * np.sin(np.pi * t / 1.1) ** 2
def bottle(f=2300): t = T(.5); return sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t / d) for r, a, d in [(1, 1, .05), (1.83, .5, .03), (2.9, .3, .02)]) * .7 + filt(nz(.5), 'bandpass', [1200, 5000]) * np.exp(-t / .006)
def breath(): t = T(1.1); return filt(nz(1.1), 'bandpass', [500, 2600]) * np.sin(np.pi * t / 1.1) ** 2
def vanish(t0, p=0, g=.13): put(fx, riser(.8, 180, 3600), t0, g, p, .5); put(mus, glass(76 + int(6 * p), 2.2), t0 + .55, .09, p, .8)
def steps(t0, t1, st, g=.10): [put(fx, thunk(140 + 20 * (i % 2)), t0 + i * st, g, (-1) ** i * .1, .5) for i in range(int((t1 - t0) / st))]
for q in _c[1:-1]: # cuts that move are heard
    if q[2] in ('whip', 'whipup', 'zoom'): W(q[1] + q[3] * .5, .30, 0, d=.5, a=300, b=5000, pk=.55)
nh, on = c('a1', 'no'), c('a1', 'once'); put(fx, boom(3, 30, .3), 1.0, .5, 0, .5); [vanish(nh - .1 + k * .13 + s * .07, (-1 if s == 0 else 1) * (.2 + k * .2), .08) for k in range(4) for s in (0, 1)]; put(fx, boom(3.2, 28, .5), on + .1, .7, 0, .6); put(fx, lamp(), on, .3, 0, .4)
b1 = c('b1'); put(fx, blip(880, .06), b1 - .3, .16, 0, .4); put(fx, servo(1.0, 160, 300), b1 - .1, .16, 0, .3); put(fx, thunk(120), b1 + .92, .28, 0, .3); put(mus, glass(81, 2), b1 + .3, .14, 0, .6)
bm, sh, co, am = c('b2', 'beam'), c('b2', 'shape'), c('b2', 'color'), c('b2', 'amount'); [put(fx, blip(1320, .06), c('b2', 'scanner') - .1 + i * .3, .16 - .04 * i, 0, .4) for i in range(3)]; put(fx, hum(4.6, 200), bm - .1, .05); put(fx, riser(sh - bm - .5, 400, 3800), bm + .7, .13, .4); [put(fx, tick(1900 + 60 * i, .008), bm + .72 + i * .06, .10, .4, .2) for i in range(int((sh - bm - .6) / .06))]; [(put(fx, whoosh(.5, 1400, 300, .8), x + .45, .12, -.4), put(fx, pop_(180), x + .92, .30, -.4, .3)) for x in (bm + .25, bm + 1.6, bm + 2.9)]; [(put(fx, pop_(360 + 90 * i), x - .1, .28, .2 + .2 * i, .2), put(fx, tick(2400), x + .15, .3, .2 + .2 * i, .3)) for i, x in enumerate((sh, co, am))]
do, sa, th, re, ph = c('b3', 'doctor'), c('b3', 'sample'), c('b3', 'The'), c('b3', 'result'), c('b3', 'phone'); [put(fx, pop_(f), x, .28, p, .15) for f, x, p in ((330, c('b3') - .25, -.4), (420, c('b3', 'No#2') - .25, .4))]; [(put(fx, pen(.14), x + d, .36, p, .1)) for x, p in ((do + .15, -.4), (sa + .15, .4)) for d in (0, .15)]; [put(fx, whoosh(.5, 900, 200, .7), x, .2, p) for x, p in ((th - .15, -.4), (th - .05, .4))]; put(fx, whoosh(.5, 200, 2600, .6), th, .24); [put(fx, tick(1500 + 160 * i, .02), re + i * (ph - re) / 6, .2, -.2 + i * .06, .3) for i in range(7)]; [put(mus, glass(n, 1.8), ph + i * .08, .15, 0, .5) for i, n in enumerate((75, 80, 84))]
dn, mc = c('c1', 'down'), c('c1', 'machine'); put(fx, water(4.4), Z['washer'][0], .13, 0, .3); put(fx, servo(1.3, 130, 260), dn - .2, .16, 0, .4); put(fx, thunk(80), mc + .3, .5, 0, .5); put(fx, hiss(.7), mc + .3, .10, 0, .3); [put(fx, pop_(500 + 500 * R.random()), Z['washer'][0] + R.random() * 4, .05, R.uniform(-.6, .6), .3) for i in range(34)]
s0, r1, d1, ft, se, hb = c('c2', 'soaps'), c('c2', 'rinses'), c('c2', 'dries'), c('c2', 'fifteen'), c('c2', 'Sensors'), c('c2', 'heartbeat'); [put(fx, pop_(420 + 60 * i), x - .12, .22, -.6, .2) for i, x in enumerate((s0, r1, d1))]; [put(fx, pop_(500 + 600 * R.random()), s0 + R.random() * .9, .08, R.uniform(-.5, .5), .2) for i in range(26)]; put(fx, water(1.3), r1 - .1, .30, 0, .1); put(fx, filt(nz(1.6), 'bandpass', [300, 2400]) * np.sin(np.pi * T(1.6) / 1.6) ** .7, d1, .16, 0, .1); put(mus, glass(79, 2), ft + .3, .18, 0, .5); [put(fx, heart(), se + .1 + i * .904, .55, 0, .2) for i in range(4)]; [put(fx, blip(988, .05), se + .25 + i * .904, .12, .2, .3) for i in range(4)]
d0, tk, d2, fi, pl, br, sc = c('d1'), c('d1', 'takes'), c('d2'), c('d2', 'finds'), c('d2', 'place'), c('d2', 'brings'), c('d2', 'seconds'); tt = T(3.4); put(fx, filt(nz(3.4), 'bandpass', [200, 1600]) * np.sin(np.pi * tt / 3.4) * (.6 + .4 * np.sin(2 * np.pi * .7 * tt)), d0 - .5, .09, 0, .2); put(fx, coin(90), d0 + .5, .16, -.2, .4); put(fx, coin(90), d0 + .66, .12, -.2, .4); put(fx, thunk(100), tk - .1, .4, 0, .4); put(fx, servo(fi + .3 - tk, 120, 240), tk - .1, .20, 0, .5); put(fx, roll(fi - tk, 120, 700), tk, .16, 0, .5); put(fx, servo(.6, 260, 420), fi + .3, .16, -.3, .5); put(fx, clang(520), pl + .1, .10, -.4, .6); put(fx, thunk(130), pl + .1, .34, -.3, .5); put(fx, servo(.5, 420, 260), br - .55, .16, -.3, .5); put(fx, servo(sc - br + .2, 120, 300), br - .1, .20, 0, .5); [put(fx, tick(2000 if i % 2 else 1600, .006), br + i * (sc - br) / 13, .16, .1, .3) for i in range(13)]; put(fx, thunk(100), sc + .1, .45, 0, .4); put(mus, glass(83, 2), sc + .15, .16, 0, .6)
b, e = Z['driver']; no, dv, ni = c('e1', 'no'), c('e1', 'driver'), c('e1', 'nineteen'); tt = T(e - b + .6); put(fx, filt(nz(len(tt) / SR), 'bandpass', [80, 620]) * np.minimum(1, tt / .5) * np.clip((tt[-1] - tt) / .6, 0, 1), b, .22, 0, .1); put(fx, hum(e - b, 210) * .5, b, .05); [put(fx, thunk(70), b + i * .5625, .13, (-1) ** i * .3, .2) for i in range(int((e - b) / .5625))]; vanish(no, 0, .22); [put(fx, whoosh(.3, 500, 1800, .5), b + .3 + i * .5625, .06, (-1) ** i * .7) for i in range(int((e - b) / .5625))]; put(fx, boom(2.6, 34, .4), ni, .5, 0, .4)
b = Z['cat'][0]; fo, on1, th3 = c('f1', 'food'), c('f1', 'One'), c('f1', 'three'); put(fx, roll(fo - b, 200, 900), b, .11, .1, .2); put(fx, servo(fo - b, 200, 260), b, .05, .1, .2); [put(fx, blip(f, .07), fo + i * .09, .16, 0, .4) for i, f in enumerate((1047, 1319, 1568))]; tt = T(on1 - b); put(fx, filt(nz(on1 - b), 'bandpass', [300, 1700]) * (.5 + .5 * np.sin(2 * np.pi * 2.6 * tt + 2 * np.sin(1.4 * tt))) * np.clip((tt[-1] - tt) / .4, 0, 1), b, .06, 0, .3); [put(fx, blip(R.choice([1047, 1319, 1568, 2093]), .04), on1 + 4.2 * R.random(), .035, R.uniform(-.9, .9), .5) for i in range(70)]; put(fx, riser(1.2, 120, 2600), th3 - 1.1, .24); put(fx, boom(3, 31, .6), th3 + .1, .65, 0, .5)
b, e = Z['sushi']; cm, ct, tk1, pu, bk = c('f2', 'cameras'), c('f2', 'count'), c('f2', 'takes'), c('f2', 'puts'), c('f2', 'back'); put(fx, roll(e - b, 150, 800), b, .12, 0, .1); [put(fx, tick(2600, .006), cm + i * .07, .16, -.7 + i * .2, .2) for i in range(8)]; [(put(fx, swish(.35), x, .12, -.1), put(fx, bottle(1500 + 150 * i), x + .42, .28, -.2, .3), put(fx, blip(880 + 120 * i, .05), x + .45, .14, 0, .3)) for i, x in enumerate((ct - .1, ct + .55, ct + 1.15))]; put(fx, wood(900), tk1, .22, .2, .2); put(fx, wood(900), bk + .1, .22, .2, .2); [put(fx, blip(620, .10), bk + .2 + i * .28, .22, .4, .4) for i in range(3)]
g1, bd, al, rb, g2 = c('g1'), c('g1', 'builds'), c('g1', 'all'), c('g1', 'robots'), c('g2'); [(put(fx, servo(.4, 240, 520), x - .35, .13, -.2, .2), put(fx, wood(200), x, .34, -.3, .2), put(fx, pop_(380 + 60 * i), x + .02, .2, -.4, .2)) for i, x in enumerate((bd - .35, al - .15, rb - .05))]; put(fx, servo(.35, 300, 600), g2 - .3, .14, 0, .2); [[(put(fx, clack(), g2 - .1 + i * .17 - max(0, i - 2) * .06 + k * .07, .14, -.6 + i * .1, .2)) for k in range(4)] for i in range(1, 13)]; put(fx, boom(2.6, 33, .5), g2, .5, 0, .4)
g3, mch, fr, thd, nb, lg = c('g3'), c('g3', 'machines'), c('g3', 'For'), c('g3', 'thirty'), c('g3', 'Nobody'), c('g3', 'light'); tt = T(mch - g3 + .4); put(fx, filt(nz(len(tt) / SR), 'bandpass', [200, 900]) * np.sin(np.pi * tt / tt[-1]), g3 - .4, .14, 0, .3); put(fx, boom(2.6, 32, .6), mch - .15, .6, 0, .5); d = nb - mch + 2.4; put(fx, hum(d, 60), mch - .15, .10); [(put(fx, servo(.55, R.uniform(140, 260), R.uniform(320, 620)), mch + R.random() * (d - .6), .07, R.uniform(-.8, .8), .4), put(fx, clack(), mch + R.random() * d, .10, R.uniform(-.8, .8), .4)) for i in range(30)]; [put(fx, tick(1500, .01), fr + i * (thd + .4 - fr) / 30, .13, -.4, .2) for i in range(30)]; [put(fx, thunk(75), nb + .15 + j * .09, .28, .5 - j * .1, .5) for j in range(9)]
hh, alo, T4 = c('h1'), c('h1', 'alone'), [c('h2', 'idea'), c('h2', 'code'), c('h2', 'experiment'), c('h2', 'paper')]; vanish(alo - .3, 0, .18); [(put(fx, pop_(420 + 70 * i), x - .12, .24, p, .3), put(mus, glass(n, 2.2), x, .16, p, .6)) for i, (x, p, n) in enumerate(zip(T4, (-.5, 0, .5, 0), (71, 76, 79, 83)))]; [put(fx, blip(1200 + 200 * (i % 4), .02), T4[3] + .2 + i * .087, .07, (-.5, 0, .5, 0)[i % 4], .4) for i in range(9)]; [put(fx, clack(), T4[1] + i * .08, .10, 0, .1) for i in range(9)]
h3, ps, rv = c('h3'), c('h3', 'passed'), c('h3', 'review'); [put(fx, paper(.35), h3 + d - .05, .34, p, .2) for d, p in ((-.35, -.4), (-.05, .4), (.25, 0))]; put(fx, swish(.5), ps - .1, .14, 0, .2); put(fx, thunk(62), rv, .85, .1, .4); put(fx, wood(150), rv, .4, .1, .3); [put(mus, glass(n, 2.4), rv + .06 + i * .08, .16, 0, .6) for i, n in enumerate((76, 81, 85))]
b, e = Z['care']; ma, slp, wk, ge = c('i1', 'mattress'), c('i1', 'sleeps'), c('i1', 'wakes'), c('i1', 'gets'); steps(b, ma, .52, .16); vanish(ma - .7, -.3, .16); put(fx, hum(e - b, 50), b, .06); [put(fx, breath(), b + 1 + i * 2.1, .12, (-1) ** i * .4, .3) for i in range(4)]; [put(mus, glass(n, 2.6), ma + i * .16, .12, -.6 + i * .4, .8) for i, n in enumerate((68, 73, 77, 80))]; put(fx, blip(660, .09), wk, .16, -.3, .5); [put(fx, blip(880 if i % 2 else 700, .09), ge + i * .24, .20, .3, .5) for i in range(6)]
j1, mi, od, sm = c('j1'), c('j2', 'missing'), c('j2', 'older'), c('j2', 'smaller'); [put(fx, tick(900 + 500 * R.random(), .012), j1 - .3 + R.random() * .9, .05, R.uniform(-.8, .8), .2) for i in range(60)]; [put(fx, pop_(260), mi - .1 + r * .09, .18, R.uniform(-.7, .7), .4) for r in range(5)]; [put(fx, flap(), od - .3 + i * .018, .09, R.uniform(-.8, .8), .2) for i in range(36)]; [put(fx, pop_(240), sm - .1 + r * .07, .16, R.uniform(-.7, .7), .4) for r in range(10)]
b, e = Z['desks']; ta, fi5, cl = c('j3', 'take'), c('j3', 'five'), c('j3', 'clerks'); [put(fx, clack(), b + (ta + 1.6 - b) * R.random() ** .9, .07, R.uniform(-.8, .8), .2) for i in range(150)]; [vanish(ta - .1 + i * .28, -.8 + i * .27, .11) for i in range(7)]; put(fx, boom(3.2, 29, .6), fi5, .7, 0, .5); [put(fx, blip(R.choice([1200, 1500, 1800]), .015), ta + .5 + (e - ta - .5) * R.random(), .045, R.uniform(-.8, .8), .4) for i in range(90)]
k1, ot, wo = Z['clean'][0], Z['ontime'][0], Z['works'][0]; put(fx, servo(.9, 300, 160), k1 + .3, .16, 0, .3); put(fx, thunk(130), k1 + 1.25, .36, 0, .3); put(fx, filt(nz(wo - ot), 'bandpass', [80, 620]) * np.sin(np.pi * T(wo - ot) / (wo - ot)) ** .3, ot, .24, 0, .1); [put(fx, thunk(70), ot + i * .47, .15, 0, .2) for i in range(3)]; put(fx, roll(1.8, 200, 900), wo, .11, 0, .2); [put(fx, blip(f, .07), c('k1', 'works') + i * .09, .16, 0, .4) for i, f in enumerate((1047, 1319, 1568))]
k2, nbd, gm = c('k2'), c('k2', 'nobody'), c('k2', 'good'); steps(133.9, 139.6, .683 / 1.0, .24); [put(mus, glass(n, 3.4), nbd - .4 + i * .22, .13, (-1) ** i * .4, .9) for i, n in enumerate((67, 71, 74, 79))]; put(fx, riser(1.4, 3000, 200), gm + .5, .10, 0, .6); put(mus, glass(83, 4.5), 139.7, .15, 0, .95); put(fx, boom(3.6, 27, .3), 139.6, .55, 0, .7)
# ================= reverb, ducking, master
t = T(2.4); ir = np.stack([filt(R.standard_normal(len(t)), 'lowpass', 5200) * np.exp(-t / .5) * np.minimum(1, t / .012) for _ in (0, 1)], 1); ir /= np.sqrt((ir ** 2).sum(0)); rev = np.stack([fftconvolve(snd[:, k], ir[:, k])[:len(snd)] for k in (0, 1)], 1); rev = np.stack([filt(rev[:, k], 'highpass', 140) for k in (0, 1)], 1)
w = wave.open(B + 'voice.wav'); v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768; v = v.reshape(-1, w.getnchannels())[:, 0]; v = np.pad(v, (0, max(0, len(mus) - len(v))))[:len(mus)]
env = np.convolve(np.abs(v), np.ones(4800) / 4800, 'same'); env = np.clip(env / .05, 0, 1); env = np.convolve(env, np.hanning(9600) / np.hanning(9600).sum(), 'same')
vr = np.stack([filt(fftconvolve(v, ir[:, k])[:len(v)], 'highpass', 300) for k in (0, 1)], 1) * .045
def out(name, m):
    x = m * (1 - .5 * env)[:, None] + (fx * .8 + rev * .5 * (1 if m is mus or m.any() else .6)) * (1 - .4 * env)[:, None]; x = np.stack([filt(x[:, k], 'highpass', 26) for k in (0, 1)], 1); y = x * .5 + v[:, None] * 1.0 + vr; y = y[:N]; f = np.ones(N); k = int(.5 * SR); f[-k:] = np.linspace(1, 0, k) ** 1.5; y *= f[:, None]; y /= max(1, np.abs(y).max() / .98)
    p = B + name + '_pre.wav'; o = wave.open(p, 'wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((y * 32767).astype(np.int16).tobytes()); o.close()
    ch = 'alimiter=limit=0.6:attack=4:release=90:level=disabled,volume=4.2dB'; r = subprocess.run(['ffmpeg', '-hide_banner', '-i', p, '-af', ch + ',loudnorm=I=-13:TP=-1.5:LRA=9:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', p, '-af', f"{ch},loudnorm=I=-13:TP=-1.5:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=192000,alimiter=limit=0.82:level=disabled,aresample={SR}", '-ar', str(SR), B + name + '.wav'], check=True)
out('mix', mus * 1.6); out('mix_nomusic', mus * 0)
