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
M = {'nightshop': ([33, 40, 45, 52, 59], .46, 900, .6), 'japan': ([38, 45, 50, 53, 60], .34, 1500, .35), 'empty': ([31, 38, 43, 50, 53], .50, 700, .6), 'fridge': ([36, 43, 48, 51, 58], .42, 900, .5), 'rollout': ([41, 48, 53, 57, 60], .32, 1800, .3), 'robot': ([38, 45, 50, 57, 60], .38, 1300, .4), 'hundred': ([34, 41, 46, 53, 57], .34, 1600, .4), 'slip': ([37, 44, 49, 52], .48, 600, .5), 'headset': ([33, 40, 45, 52], .44, 800, .5), 'route': ([41, 48, 53, 57, 64], .44, 1600, .6), 'sync': ([38, 45, 50, 53, 57], .42, 1300, .45), 'fifty': ([34, 41, 46, 50, 57], .38, 1400, .4), 'pay': ([31, 38, 43, 46], .50, 600, .5),
     'morning': ([41, 48, 55, 57, 64], .42, 1500, .55), 'order': ([36, 43, 48, 55, 57], .30, 2000, .25), 'rain': ([39, 46, 51, 55, 58], .32, 1500, .4), 'half': ([41, 48, 53, 57, 60], .30, 2000, .25), 'press': ([38, 45, 50, 53, 60], .42, 1100, .5), 'bin': ([33, 40, 45, 48], .34, 1400, .25), 'rice': ([36, 43, 48, 51, 55], .42, 1100, .45), 'section': ([38, 45, 50, 53, 57], .42, 1200, .5), 'filled': ([34, 41, 46, 53, 57, 60], .50, 1500, .7), 'hall': ([31, 38, 43, 46, 50], .52, 700, .7), 'dawn': ([41, 48, 53, 57, 60, 64], .46, 1900, .8)}
AR = {'nightshop': ([69, 76, 81, 76, 71, 76], .5, .09, 2200, .3), 'japan': ([62, 65, 69, 74, 72, 69], .24, .12, 2800, .3), 'rollout': ([65, 69, 72, 77, 81, 77], .2, .12, 3200, .5), 'robot': ([62, 69, 74, 77, 74, 69], .25, .10, 2600, .6), 'hundred': ([70, 74, 77, 82, 77, 74], .2, .11, 3000, 0), 'route': ([65, 69, 72, 76, 81, 76], .22, .12, 2800, .8), 'sync': ([62, 65, 69, 74, 69, 65], .28, .09, 2400, .5), 'fifty': ([70, 74, 77, 81, 77, 74], .17, .10, 3000, .4), 'morning': ([69, 72, 76, 81, 76, 72], .42, .10, 2600, .3), 'order': ([60, 64, 67, 72, 76, 72], .21, .12, 3200, .4), 'rain': ([67, 70, 75, 79, 75, 70], .21, .10, 2800, 0), 'half': ([65, 69, 72, 77, 72, 69], .21, .12, 3200, .3), 'section': ([62, 65, 69, 74, 77, 74], .32, .08, 2400, .4), 'filled': ([70, 74, 77, 81, 82, 77], .26, .10, 2800, .9), 'dawn': ([69, 72, 76, 81, 84, 81], .44, .10, 2600, 0)}
PU = {'japan': (38, .48, .20), 'empty': (31, .9, .26), 'rollout': (41, .4, .20), 'robot': (38, .5, .22), 'hundred': (34, .4, .18), 'headset': (33, .7, .22), 'route': (41, .44, .22), 'sync': (38, .56, .22), 'fifty': (34, .34, .22), 'order': (36, .42, .20), 'rain': (39, .42, .16), 'half': (41, .42, .18), 'bin': (33, .42, .24), 'rice': (36, .75, .22), 'section': (38, .64, .18), 'filled': (34, .52, .22), 'hall': (31, .8, .26)}
for s, (ch, g, cut, rv) in M.items(): b, e = Z[s]; put(mus, pad(ch, (DUR if s == 'dawn' else e) - b + .7, cut, 1.6 if s in ('nightshop', 'morning', 'dawn') else .5, 2.6 if s == 'dawn' else .8, .2), max(0, b - .1), g, 0, rv)
for s, (ns, st, g, cut, up) in AR.items(): b, e = Z[s]; ostinato(b + (1.0 if s == 'nightshop' else .3), e - (2.2 if s == 'dawn' else .1), ns, st, g, cut, up)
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
def chime(t0, g=.16): [put(fx, glass(n, 1.6), t0 + i * .26, g, .3, .5) for i, n in enumerate([76, 72, 79])]  # own three-note door bell
def bottle(f=2300): t = T(.5); return sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t / d) for r, a, d in [(1, 1, .05), (1.83, .5, .03), (2.9, .3, .02)]) * .7 + filt(nz(.5), 'bandpass', [1200, 5000]) * np.exp(-t / .006)
def rainfx(d): t = T(d); x = filt(nz(d), 'bandpass', [900, 6500]) * .6; [np.add.at(x, slice(i, i + 160), np.exp(-np.arange(160) / 40) * R.uniform(-.8, .8) * np.sin(np.arange(160) * .5)) for i in (R.random(int(d * 60)) * (len(x) - 200)).astype(int)]; return x * np.minimum(1, t / .5) * np.clip((d - t) / .5, 0, 1)
def breath(): t = T(1.1); return filt(nz(1.1), 'bandpass', [500, 2600]) * np.sin(np.pi * t / 1.1) ** 2
for q in _c[1:-1]: # cuts that move are heard
    if q[2] in ('whip', 'whipup', 'zoom'): W(q[1] + q[3] * .5, .30, 0, d=.5, a=300, b=5000, pk=.55)
# night street: neon hum, steps, far traffic, the light
tt = T(9.4); put(fx, filt(nz(9.4), 'bandpass', [70, 520]) * (.6 + .4 * np.sin(2 * np.pi * .13 * tt)) * np.minimum(1, tt / 1.2) * np.clip((9.4 - tt) / .8, 0, 1), 0, .16, 0, .2); put(fx, hum(9, 100), .2, .05); [put(fx, thunk(150), .4 + i * .604, .07 + .02 * (i % 2), -.7 + i * .06, .3) for i in range(15)]; put(fx, boom(3, 30, .2), .5, .45, 0, .5); chime(c('a2', 'open') - .05)
n5, nt = c('b1', 'fifty-six'), c('b2', 'not'); [put(fx, pop_(380 + 240 * R.random()), c('b1') + .1 + i * (n5 + .5 - c('b1')) / 56, .08, -.6 + 1.2 * i / 56, .2) for i in range(56)]; [put(fx, tick(700 + 300 * R.random(), .03), nt - .05 + R.random() * 1.1, .14, R.uniform(-.7, .7), .3) for i in range(22)]; put(fx, boom(2.4, 36, .4), nt + .05, .5, 0, .4)
b3, el = c('b3'), c('b3', 'eleven'); [put(fx, swish(.4), b3 - .25 + d * .16, .16, (-1) ** d * d * .15, .3) for d in range(6)]; put(fx, riser(1.3, 90, 1800), el - 1.2, .2); put(fx, boom(3.4, 29, .7), el + .1, .8, 0, .6)
# cold room: compressor, bottles sliding, breath
b, e = Z['fridge']; put(fx, hum(e - b, 50), b, .10); put(fx, filt(nz(e - b), 'bandpass', [90, 700]), b, .06); [(put(fx, roll(.3, 700, 2600), c('c1') - .2 + i * 1.35 + .35, .22, .2, .3), put(fx, bottle(2100 + 200 * R.random()), c('c1') - .2 + i * 1.35 + .62, .20, .2, .4)) for i in range(6)]; [put(fx, breath(), x, .20, -.2, .2) for x in (24.6, 27.6, c('c1', 'cold') - .5)]
rb, th = c('c2', 'robots'), c('c2', 'three'); put(fx, servo(.8, 220, 620), rb - .5, .16, .2, .3); put(fx, thunk(110), rb + .32, .4, 0, .3); [put(fx, pop_(520 + 30 * i), rb + .5 + i * .09, .13, -.2, .2) for i in range(12)]; [put(fx, pop_(400 + 500 * R.random()), th - .1 + 1.2 * R.random() ** .7, .05, R.uniform(-.8, .8), .2) for i in range(90)]; put(mus, glass(81, 2), th + .75, .18, 0, .5)
# robot: scan, gap, pick, push, then the night run
lk, gp, pk, bt, pu, pl, ag = c('c3', 'looks'), c('c3', 'gap'), c('c3', 'picks'), c('c3', 'bottle'), c('c3', 'pushes'), c('c3', 'place'), c('c4'); b, e = Z['robot']; put(fx, hum(e - b, 50), b, .08); put(fx, servo(1.6, 260, 520), lk, .12, .2, .3); [put(fx, blip(1700 + 40 * i, .012), lk + .15 + i * .07, .06, -.6 + i * .08, .3) for i in range(16)]; [put(fx, blip(660, .07), gp - .05 + k * .16, .16, 0, .3) for k in (0, 1)]; put(fx, servo(.7, 200, 520), pk + .05, .15, -.4, .3); put(fx, bottle(2500), bt - .1, .28, -.4, .4); put(fx, servo(.75, 240, 600), bt + .1, .15, 0, .3); put(fx, roll(.45, 700, 2600), pu - .02, .26, .2, .3); put(fx, bottle(2200), pl - .05, .34, .2, .5); put(mus, glass(86, 1.4), pl, .12, .2, .5); [(put(fx, servo(.23, 300, 700), ag - .05 + i * .46, .10, (-1) ** i * .4, .2), put(fx, bottle(1900 + 700 * R.random()), ag + .25 + i * .46, .20, (-1) ** i * .4, .4)) for i in range(7)]
d1, n9, wk = c('d1'), c('d1', 'ninety-six'), c('d1', 'works'); [put(fx, tick(1800 + 9 * i, .012), n9 - .1 + i * .011, .06, -.8 + (i % 20) * .08, .2) for i in range(100)]; [(put(fx, bottle(1500 + 120 * i), wk + .5 + i * .13, .26, -.5 + .3 * i, .3)) for i in range(4)]
sl = c('d2', 'slips'); b, e = Z['slip']; put(fx, hum(e - b, 50), b, .07); [put(fx, tick(500, .02), sl - .5 + i * .06, .14, 0, .2) for i in range(8)]; put(fx, whoosh(.62, 1800, 300, .8), sl, .22, .1, .2); [put(fx, bottle(1300 + 160 * i), sl + 1.24 + t_, .55 * g_, .2, .6) for i, (t_, g_) in enumerate([(0, 1), (.16, .5), (.27, .3), (.35, .18)])]; put(fx, thunk(90), sl + 1.24, .45, .2, .5); [put(fx, blip(520, .1), sl + .25 + i * .42, .09, 0, .4) for i in range(4)]
hd = c('d3', 'headset'); put(fx, swish(.7), c('d3', 'puts') - .1, .14, 0, .2); put(fx, thunk(120), hd + .05, .38, 0, .3); put(fx, riser(.5, 200, 2400), hd - .05, .16); [put(mus, glass(n, 2), hd + .3 + i * .09, .13, 0, .6) for i, n in enumerate([69, 76, 81])]
tk, mn, th = c('d4', 'Tokyo'), c('d4', 'Manila'), c('d4', 'three'); put(fx, pop_(420), 61.35, .2, .4, .3); put(fx, riser(mn - tk - .1, 140, 2600), tk + .5, .24); W(tk + 1.2, .30, 0, d=1.6, a=160, b=2400, pk=.5); put(fx, boom(2.8, 34, .5), mn + .3, .6, -.3, .5); put(mus, glass(77, 2.4), mn, .18, -.4, .6)
ey, mv, tk, ar, pk, bo = c('d5', 'eyes'), c('d5', 'move'), c('d5', 'Tokyo'), c('d5', 'arm'), c('d5', 'picks'), c('d5', 'bottle'); W(ey - .5, .28, .5, d=.8, a=250, b=2600); put(fx, swish(1.0), mv - .1, .12, -.5, .2); [put(fx, blip(1200 + 50 * i, .02), mv + .1 + i * .09, .05, -.5 + i * .08, .4) for i in range(14)]; put(fx, servo(1.4, 180, 460), tk + .1, .17, .5, .3); put(fx, bottle(2300), bo - .28, .36, .5, .5); put(fx, servo(1.0, 200, 560), bo - .2, .14, .5, .3)
d6, ff = c('d6'), c('d6', 'fifty'); [put(fx, pop_(480 + 8 * i), d6 + .55 + i * .026, .07, np.sin(i) * .8, .3) for i in range(50)]; [(put(fx, blip(780, .06), ff + i * .62, .12, (-1) ** i * .5, .4), put(fx, tick(2000), ff + .1 + i * .62, .12, (-1) ** i * .5, .3)) for i in range(4)]
put(fx, paper(.5), 79.95, .34, 0, .2); put(fx, thunk(110), 80.2, .32, 0, .2); [put(fx, clack(), c('d7', 'two') + i * .13, .24, -.3, .1) for i in range(4)]; [put(fx, clack(), c('d7', 'three') - .1 + i * .15, .24, .2, .1) for i in range(5)]; put(fx, pen(.75), c('d7', 'month') - .5, .34, .1, .1); put(fx, boom(2.6, 32, .3), c('d7', 'month') + .3, .5, 0, .5)
chime(c('e1', 'morning') - .1, .13); tt = T(5.6); put(fx, filt(nz(5.6), 'bandpass', [300, 1800]) * (.5 + .5 * np.sin(2 * np.pi * 2.1 * tt + 2 * np.sin(1.3 * tt))) * np.sin(np.pi * tt / 5.6), 86.6, .06, 0, .3); put(mus, glass(84, 2.4), c('e1', 'tablet'), .16, 0, .6)
sg, sa, we, dy = c('e2', 'suggests'), c('e2', 'sales') - .3, c('e2', 'weather'), c('e2', 'day'); put(fx, thunk(150), 92.1, .25, .3, .2); [put(fx, pop_(360 + 60 * i), sg - .1 + i * .16, .2, .4, .2) for i in range(4)]; [(put(fx, pop_(300 + 80 * i), x, .26, -.6, .2), put(fx, pen(.4), x + .1, .16, -.3, .1)) for i, x in enumerate((sa, we, dy))]; [put(fx, tick(1500 + 700 * R.random(), .008), sa + i * .07, .09, .4, .2) for i in range(int((dy + .4 - sa) / .07))]; [put(mus, glass(n, 1.6), dy + .4 + i * .08, .14, .4, .5) for i, n in enumerate([72, 76, 79, 84])]
e3, fw, mr = c('e3'), c('e3', 'Fewer'), c('e3', 'More'); put(fx, rainfx(Z['rain'][1] - e3 + .3), e3 - .2, .22, 0, .1); [put(fx, bottle(1700 - 60 * i), fw + i * .09, .16, .5 - .15 * i, .3) for i in range(7)]; [put(fx, pop_(360 + 40 * i), mr - .1 + i * .09, .20, -.3 + .13 * i, .2) for i in range(8)]
e4, th, mi = c('e4'), c('e4', 'thirty'), c('e4', 'minutes'); [put(fx, tick(2100 if i % 2 else 1700, .005), e4 + .1 + i * .12, .2, 0, .2) for i in range(int((th - e4) / .12))]; put(fx, tear(.22), th - .1, .2, .1, .2); put(fx, thunk(120), mi + .1, .42, .3, .3)
pe = c('e5', 'person'); put(fx, swish(.6), pe - .75, .08, .2, .2); put(fx, tick(900, .02), pe, .5, 0, .3); put(fx, thunk(170), pe, .30, 0, .3); [put(mus, glass(n, 2), pe + .04 + i * .1, .2, 0, .6) for i, n in enumerate([76, 81, 88])]
f1, ai, fg = c('f1'), c('f1', 'AI'), c('f1', 'fights'); [put(fx, thunk(80), f1 + .05 + i * .3, .34, 0, .3) for i in range(4)]; W(ai, .3, 0, d=.6, a=300, b=3000); put(fx, servo(.6, 220, 560), ai - .25, .16, 0, .3); [(put(fx, wood(230 + 30 * (i % 3)), ai + .5 + i * .3, .3, 0, .2), put(fx, pop_(420), ai + 1.0 + i * .3, .16, (-1) ** i * .5, .2)) for i in range(5)]
f2, di, an = c('f2'), c('f2', 'discount'), c('f2', 'anymore'); [put(fx, tick(2100 if i % 2 else 1700, .005), 118.2 + i * .25, .10 + .10 * i / 28, .4, .3) for i in range(28)]; put(fx, whoosh(.32, 400, 3600, .8), di - .27, .3, .3); put(fx, thunk(130), di + .04, .55, .1, .3); put(fx, paper(.2), di + .05, .26, .1, .2); put(fx, swish(.7), an - .05, .22, 0, .3); put(mus, glass(84, 2), an + .1, .16, 0, .6)
[(put(fx, lamp(), x, .4, p, .3), put(fx, thunk(90), x, .34, p, .4), put(mus, glass(n, 2.4), x + .05, .13, p, .7)) for x, p, n in ((c('g1', 'robot') - .1, -.6, 69), (c('g1', 'program') - .1, -.1, 72), (c('g1', 'pilot') - .1, .6, 76), (c('g2', 'human') - .1, .1, 81))]; W(c('g1', 'pilot') + .5, .22, 0, d=1.2, a=200, b=3000, pk=.5); put(fx, swish(.7), c('g2', 'human') + .15, .08, .1, .3)
fi = c('h1', 'fills'); [(put(fx, riser(.9, 160 + 30 * i, 2800), fi - .15 + i * .19, .10, -.7 + .2 * i, .3), put(fx, hum(.5, 120), fi + .4 + i * .19, .05, -.7 + .2 * i, .3)) for i in range(7)]; [put(mus, glass(n, 2.6), fi + .3 + i * .22, .12, -.6 + .2 * i, .8) for i, n in enumerate([70, 74, 77, 81, 82, 86])]
h2, mo, no = c('h2'), c('h2', 'moved'), c('h2', 'nobody'); b, e = Z['hall']; put(fx, hum(e - b, 60), b, .10); [put(fx, tick(1300 + 900 * R.random(), .006), b + R.random() * (e - b), .06, R.uniform(-.9, .9), .5) for i in range(90)]; put(fx, boom(3, 30, .5), h2 - .35, .6, 0, .6); W(mo + .3, .26, 0, d=2.2, a=100, b=1200, pk=.5); put(fx, boom(3.4, 28, .3), no + .1, .55, 0, .6)
[put(fx, sum(.5 * np.sin(2 * np.pi * np.cumsum(f + 700 * np.sin(2 * np.pi * 14 * T(.16))) / SR) * np.sin(np.pi * T(.16) / .16) for _ in (0,)), x, .05, p, .7) for x, f, p in ((150.9, 3300, -.6), (151.15, 3700, -.6), (152.2, 3000, .5), (152.45, 3400, .5), (152.7, 3600, .5))]; chime(151.6, .10)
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
