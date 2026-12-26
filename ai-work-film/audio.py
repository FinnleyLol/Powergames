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
M = {'field': ([41, 48, 53, 57, 60], .44, 1200, .55), 'harvest': ([39, 46, 51, 55, 58], .42, 900, .4), 'belt': ([36, 43, 48, 52, 55], .32, 1700, .25), 'flaps': ([34, 41, 46, 53, 57], .34, 1600, .4), 'muscle': ([38, 45, 50, 53, 57], .46, 800, .4), 'takeover': ([37, 44, 49, 52], .48, 700, .45), 'sheet': ([34, 46, 53, 57, 60], .34, 1700, .35), 'night': ([33, 40, 45, 52], .40, 700, .5), 'feed': ([38, 50, 53, 57, 62, 65], .42, 1700, .5), 'exposed': ([36, 48, 51, 55, 58], .46, 900, .45), 'atlas': ([32, 44, 51, 55, 60], .44, 1300, .5), 'ring': ([41, 48, 53, 57, 60], .32, 1700, .3), 'two': ([38, 45, 53, 57, 62], .40, 1100, .45), 'firm': ([31, 43, 50, 53], .46, 750, .45), 'ads': ([31, 43, 46, 50], .40, 900, .35), 'string': ([29, 41, 48, 51, 56], .44, 1000, .4), 'tree': ([31, 43, 50, 55, 58], .42, 1100, .45), 'hall': ([34, 41, 46, 53], .44, 950, .4), 'chat': ([41, 48, 53, 57], .30, 1900, .25), 'seats': ([39, 46, 51, 58, 62], .40, 1300, .5), 'places': ([36, 43, 51, 55, 60], .38, 1300, .4), 'care': ([41, 48, 53, 60, 64], .50, 1200, .75), 'sign': ([38, 45, 53, 57, 62], .46, 1100, .6), 'shake': ([34, 46, 53, 57, 62, 65], .52, 1500, .75), 'tug': ([38, 45, 50, 57], .36, 1200, .35), 'replace': ([37, 44, 49, 52, 56], .46, 800, .45), 'people': ([34, 41, 46, 53, 57, 62], .54, 1800, .7)}
AR = {'field': ([65, 69, 72, 77, 72, 69], .36, .11, 2400, .5), 'belt': ([60, 64, 67, 72, 67, 64], .2, .13, 3200, .2), 'flaps': ([70, 74, 77, 81, 77, 74], .2, .12, 3200, .6), 'sheet': ([70, 74, 77, 81, 77, 74], .24, .10, 2800, .5), 'feed': ([62, 65, 69, 74, 77, 74, 69, 65], .14, .13, 3600, .9), 'atlas': ([68, 72, 75, 79, 75, 72], .24, .12, 3000, .6), 'ring': ([65, 69, 72, 77, 72, 69], .28, .11, 2600, .2), 'two': ([62, 65, 69, 74, 69, 65], .34, .10, 2000, -.2), 'tree': ([67, 70, 74, 79, 74, 70], .26, .11, 2600, .4), 'hall': ([58, 62, 65, 70], .26, .11, 2200, .4), 'seats': ([70, 74, 77, 82, 77, 74], .32, .10, 2800, .3), 'places': ([67, 72, 75, 79, 75, 72], .3, .10, 2600, .2), 'tug': ([62, 69, 74, 69], .3, .11, 2200, .2), 'people': ([65, 70, 74, 77, 82, 77, 74, 70], .3, .13, 2800, .6)}
PU = {'harvest': (39, .5, .24), 'belt': (36, .4, .24), 'flaps': (34, .4, .18), 'muscle': (38, .8, .26), 'takeover': (37, .62, .26), 'sheet': (34, .48, .16), 'feed': (38, .42, .22), 'exposed': (36, .66, .24), 'atlas': (32, .5, .22), 'firm': (31, .85, .24), 'ads': (31, .5, .20), 'string': (29, .6, .24), 'tree': (31, .52, .20), 'hall': (34, .56, .24), 'seats': (39, .64, .20), 'places': (36, .6, .18), 'tug': (38, .5, .22), 'replace': (37, .62, .26), 'people': (34, .6, .18)}
for s, (ch, g, cut, rv) in M.items(): b, e = Z[s]; put(mus, pad(ch, (DUR if s == 'people' else e) - b + .7, cut, 1.6 if s in ('field', 'care') else .5, 2.6 if s == 'people' else .8, .2), max(0, b - .1), g, 0, rv)
for s, (ns, st, g, cut, up) in AR.items(): b, e = Z[s]; ostinato(b + (2.0 if s == 'field' else .3), e - (5.0 if s == 'people' else .1), ns, st, g, cut, max(0, up))
for s, (n, st, g) in PU.items(): b, e = Z[s]; pulse(b + .2, e - (5.0 if s == 'people' else .1), n, st, g)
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
for q in _c[1:-1]: # cuts that move are heard
    if q[2] in ('whip', 'whipup', 'zoom'): W(q[1] + q[3] * .5, .30, 0, d=.5, a=300, b=5000, pk=.55)
tt = T(9); put(fx, filt(nz(9), 'bandpass', [260, 1500]) * (.55 + .45 * np.sin(2 * np.pi * .17 * tt + 1)) * np.minimum(1, tt / 1.5) * np.clip((9 - tt) / 1.6, 0, 1), 0, .13, 0, .2); a2, tw = c('a2'), c('a2', 'two'); put(fx, engine(3.9), a2 - .3, .22, 0, .1); put(fx, swish(3.0), a2 - .1, .16, 0); [put(fx, thunk(130 + 60 * R.random()), a2 + .1 + R.random() * 2.1, .06, R.uniform(-.7, .7), .2) for i in range(34)]; put(mus, glass(77, 2.4), tw, .16, -.2, .6)
b, e = Z['belt']; tt = T(e - b); put(fx, filt(nz(e - b), 'bandpass', [60, 420]) * (.6 + .4 * np.sin(2 * np.pi * 7.5 * tt)), b, .13); [put(fx, clack(), b + i * .127, .10, R.uniform(-.5, .5), .1) for i in range(int((e - b) / .127))]; [put(fx, wood(120 + 30 * k), c('b1') - .1 + i * 1.263 + k * .16, .28, -.5 + .5 * k, .2) for i in range(4) for k in range(3)]
tj, ex = c('b2', 'jobs'), c('b2', 'exist'); [put(fx, flap(), tj - .2 + o * .27 + k * .19, .42 if k < 3 else .55, [-.6, .3, .1, .3, -.4, .7][o], .15) for o in range(6) for k in range(4)]; put(mus, glass(82, 2.6), ex + .1, .16, 0, .6)
mc, rp, hn, hd = c('c1', 'machine'), c('c1', 'replaced'), c('c1', 'hand'), c('c1', 'head'); put(fx, servo(.62, 180, 420), mc - .1, .15, .3, .3); put(fx, wood(110), rp, .45, -.1, .4); put(fx, tear(.12), rp + .1, .1); put(fx, servo(.8, 160, 360), rp + .22, .14, .2, .3); put(fx, servo(.85, 220, 480), rp + 1.0, .13, .5, .3); put(fx, thunk(70), rp + 2.3, .5, .6, .4); put(fx, riser(hd - hn + .5, 160, 3200), hn - .4, .24); put(mus, glass(74, 3), hd, .22, -.1, .8)
m = c('c2', 'machine'); [put(fx, clack(), 28.2 + i * .115 + R.random() * .03, .16, -.1, .1) for i in range(int((m - 28.2) / .115))]; put(fx, boom(2.6, 34, .5), m, .6, 0, .5); [put(fx, blip(980 + 260 * R.random(), .02), m + .15 + i * .075, .045, .1, .2) for i in range(34)]
for i, (ph, wd) in enumerate([('d1', 'writes'), ('d2', None), ('d3', None), ('d4', None), ('d5', 'codes')]): x = c(ph, wd) if wd else c(ph); put(fx, pen(.36), x - .38, .15, -.3 + .15 * i, .1); put(fx, pop_(360 + 50 * i), x, .22, -.4 + .2 * i, .2); put(fx, pen(.6), x + .12, .17, -.4 + .2 * i, .1)
b, e = Z['night']; put(fx, hum(e - b, 100), b, .06); [put(fx, tick(2100 if i % 2 else 1700, .005), b + i * .13, .16, -.4, .3) for i in range(int((e - b) / .13))]; [put(fx, blip(980 + 260 * R.random(), .02), b + i * .06, .035, .2, .2) for i in range(int((e - b) / .06))]
le = c('d6', 'learns'); put(fx, riser(3.4, 90, 3600), le - .1, .26); [put(fx, blip(R.choice([523, 587, 698, 784, 880, 1047, 1175]), .04), le + .1 + 2.7 * R.random() ** .8, .05, R.uniform(-.9, .9), .5) for i in range(56)]
fo = c('e1', 'forty'); [put(fx, riser(.8, 120 + 40 * i, 1900), fo - .5 + i * .22, .16, -.5 + .3 * i) for i in range(4)]; [put(mus, glass(n, 2.6), fo + .1 + i * .22, .14, -.5 + .3 * i, .7) for i, n in enumerate([72, 75, 79, 84])]; put(fx, boom(2.6, 36, .5), fo + .5, .5, 0, .4); ri, sx = c('e2', 'rich'), c('e2', 'sixty'); put(fx, roll(1.3), ri - .35, .26, 0, .4); put(fx, boom(2.6, 33, .6), ri + .5, .6, 0, .5); put(mus, glass(80, 2.6), sx, .16, -.3, .7)
f1, er, bu, pu = c('f1'), c('f1', 'erased'), c('f2', 'bundle'), c('f3', 'pulls'); put(fx, pop_(300), 57.95, .2); put(fx, pen(.3), f1 + .25, .3); put(fx, pen(.28), f1 + .55, .3); put(fx, swish(.6), er - .15, .3, .2); [put(fx, tick(2600 + 90 * i, .012), bu - .05 + i * .13, .2, -.5 + .15 * i, .3) for i in range(7)]; put(mus, glass(77, 2), bu - .2, .14, 0, .5); W(c('f3') + .4, .3, .5, d=.8, a=200, b=2400); [(put(fx, tick(2300, .02), pu + x, .3, .1, .3), put(fx, swish(1.0), pu + x, .24, .3, .2), put(fx, pop_(300), pu + x + 1.1, .24, .5, .2)) for x in (-.15, .75)]
f4, jb, f5, so, no = c('f4'), c('f4', 'job'), c('f5'), c('f5', 'so'), c('f5', 'nothing'); put(fx, riser(.9, 200, 2600), f4 - .3, .14, -.5); [put(fx, paper(.16) if False else tear(.13), jb - .3 + i * .27, .12, -.4, .2) for i in range(8)]; [(put(fx, riser(.5, 300, 4200), so + .05 + i * .36, .16, .3), put(fx, glass(84 - 2 * i, 1.2), so + .25 + i * .36, .06, .3, .6)) for i in range(6)]; put(fx, boom(3, 30, .4), no, .5, .2, .5)
[(put(fx, glitch(.25), x, .16, p, .2), put(fx, thunk(90), x + .4, .4, p, .4)) for x, p in ((c('g1', 'visible') - .1, -.5), (c('g1', 'bottom') + .1, .5))]; put(fx, hum(5, 100), Z['firm'][0], .06)
g2 = c('g2'); [(put(fx, tear(.34), g2 + .13 + i * .33, .30, -.3 + .1 * i, .15), put(fx, thunk(160), g2 + .74 + i * .33, .22, .2 + .06 * i, .2), put(fx, pen(.2), g2 + .82 + i * .33, .22, .3, .1)) for i in range(7)]
fa, fi, yo = c('g2', 'fallen'), c('g2', 'fifth'), c('g2', 'young'); put(fx, rope_(fi - 88.8), 88.8, .20, 0, .2); [put(fx, wood(240), 89.0 + i * .62, .22, -.5 + .2 * i, .2) for i in range(6)]; put(fx, thunk(120), yo + .05, .3, -.1, .2); put(fx, thunk(80), fi + .15, .6, .4, .4)
be, hw, xp = c('g3', 'beginners'), c('g3', 'how'), c('g3', 'expert'); [put(fx, flap(), be - .4 + i * .12, .3, -.7 + .2 * i, .2) for i in range(8)]; [put(fx, blip(740, .05), be - .25 + i * .12, .06, -.7 + .2 * i, .3) for i in range(8)]; [put(fx, tick(900, .02), hw + i * .07, .2, -.7 + .2 * i, .3) for i in range(8)]; [put(fx, thunk(150), hw + .1 + i * .39, .16, (-.3, 0, .3)[i % 3], .2) for i in range(6)]; put(fx, boom(2.4, 34, .3), xp, .4, 0, .5)
ai, sv, hi = c('h2', 'AI'), c('h2', 'seven'), c('h3', 'hiring'); tt = T(ai - Z['hall'][0] + 1.6); put(fx, filt(nz(len(tt) / SR), 'bandpass', [280, 1700]) * (.5 + .5 * np.sin(2 * np.pi * 3.1 * tt + 2 * np.sin(1.7 * tt))) * np.clip((tt[-1] - tt) / 1.6, 0, 1), Z['hall'][0], .10, 0, .3); [put(fx, clack(), Z['hall'][0] + R.random() * (ai - Z['hall'][0] + .8), .05, R.uniform(-.9, .9), .3) for i in range(90)]; put(fx, riser(sv - ai + .7, 70, 3000), ai - .2, .34); put(fx, boom(3, 31, .8), sv + .45, .75, 0, .5); put(fx, hum(hi - sv, 62), sv, .10); [put(fx, lamp(), hi - .3 + 2.4 * R.random(), .13, R.uniform(-.9, .9), .3) for i in range(70)]; [put(mus, glass(n, 2.4), hi + i * .4, .11, (-1) ** i * .5, .7) for i, n in enumerate([65, 70, 74, 77])]
su = c('h3', 'suffered'); [put(fx, pop_(f), x, .3, p, .15) for f, x, p in ((420, 112.6, -.5), (260, 113.15, .5), (620, su + .3, .4))]; put(fx, pen(.18), 113.55, .3, .4); put(fx, pen(.18), 113.75, .3, .4); put(mus, glass(81, 2), su + .35, .16, .3, .6)
nt, di, on, ap = c('i1', 'ninety'), c('i1', 'disappear'), c('i2', 'one'), c('i2', 'appear'); [(put(fx, wood(R.uniform(150, 260)), nt + .4 + R.random() * (di - nt + .35), .11, R.uniform(-.8, .3), .35), put(fx, thunk(R.uniform(80, 130)), nt + .42 + R.random() * (di - nt + .35), .08, R.uniform(-.8, .3), .35)) for i in range(52)]; W(on + .3, .34, .3, d=1.6, a=120, b=1600, pk=.5); [put(fx, wood(R.uniform(320, 480)), on + R.random() * (ap - on + .5), .06, R.uniform(0, .9), .35) for i in range(80)]; [put(mus, glass(n, 2.4), on + .3 + i * .5, .10, .3, .7) for i, n in enumerate([70, 74, 77, 82])]
i3, bt, pl, sm, pe = c('i3'), c('i3', 'but'), c('i3', 'place'), c('i3', 'same#2'), c('i3', 'people'); [put(fx, pop_(360), i3 - .35 + i * .05, .10, R.uniform(-.2, .7), .2) for i in range(11)]; [put(fx, pen(.16), bt + .1 + h * .9, .16, R.uniform(-.1, .7), .1) for h in R.random(11)]; [put(fx, pop_(520 + 30 * i), pl - 1.1 + i * .16, .16, R.uniform(-.8, .6), .3) for i in range(7)]; put(fx, pop_(300), sm, .3, -.4, .2); put(fx, pop_(440), sm + .25, .3, .4, .2); put(fx, pen(.2), pe - .1, .3); put(fx, pen(.2), pe + .08, .3); put(fx, boom(2, 38, .3), pe, .35, 0, .4)
hh, cf = c('j2', 'hand'), c('j2', 'comforts'); put(fx, swish(1.1), hh - .5, .08, .2, .3); [put(mus, glass(n, 3), hh + .3 + i * .3, .14, (-1) ** i * .3, .8) for i, n in enumerate([72, 77, 81])]; j3 = c('j3'); put(fx, pen(ce('j3') - j3 + .25), j3 - .15, .24, .1, .12); tr = c('j4'); put(fx, swish(.6), tr - .4, .10, 0, .3); put(fx, thunk(72), tr + .1, .42, 0, .5); put(mus, glass(77, 3.4), tr + .1, .2, 0, .9)
b, e = Z['tug']; k2, sv2, k3, co, an = c('k2', 'who'), c('k2', 'saves'), c('k3', 'who'), c('k3', 'cost'), c('k1', 'AI'); put(fx, pop_(260), 147.05, .24, .4, .2); [put(fx, tick(2100 if i % 2 else 1700, .005), an - .1 + i * .075, .17, 0, .2) for i in range(18)]; [put(fx, rope_(1.7), k2 + .2 + i * 2.03, .26, (-1) ** i * .5, .2) for i in range(4)]; [put(fx, thunk(58), k3 + .05 + i * .14, .42, -.2 + .1 * i, .35) for i in range(5)]; put(fx, roll(2.6), co - .1, .18, 0, .2)
tk, jo = c('l1', 'tasks'), c('l1', 'jobs'); [put(fx, clack(), 157.2 + i * .12 + R.random() * .03, .12, -.1, .1) for i in range(36)]; put(fx, riser(.8, 140, 2600), tk - .4, .26); put(fx, boom(2.4, 38, .4), tk + .3, .4, 0, .4); put(fx, riser(.8, 180, 3400), jo - .35, .28); put(fx, boom(3, 31, .7), jo + .4, .65, 0, .5)
l2, wh, wo = c('l2'), c('l2', 'what'), c('l2', 'worth'); put(mus, pad([41, 53, 57, 60, 65, 69, 72], DUR - l2 + .3, 2600, 1.6, 3.4), l2 + .2, .42, 0, .7); [put(mus, glass(n, 4), l2 + .5 + i * .3, .14, -.8 + .18 * i, .9) for i, n in enumerate([65, 70, 74, 77, 82, 77, 81, 84, 86, 89])]; put(fx, boom(3.6, 30, .3), wo + .2, .6, 0, .6)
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
