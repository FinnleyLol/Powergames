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
M = {'field': ([41, 48, 53, 57, 60], .42, 1400, .5), 'stream': ([39, 46, 55, 58, 62], .38, 1700, .45), 'head': ([38, 45, 50, 53, 57], .46, 900, .4), 'line': ([34, 46, 53, 57, 60], .36, 1700, .45), 'world': ([36, 48, 55, 58, 63], .4, 1300, .4), 'bundle': ([38, 45, 53, 57, 62], .4, 1300, .45), 'ladder': ([31, 43, 50, 53, 58], .46, 850, .45), 'desks': ([34, 41, 46, 53], .42, 900, .4), 'gap': ([39, 46, 51, 58, 62, 65], .38, 1700, .55), 'human': ([41, 48, 53, 60, 64], .46, 1300, .7), 'scale': ([38, 45, 50, 57], .42, 1100, .45), 'weave': ([34, 41, 46, 53, 57, 62], .5, 1700, .6)}
AR = {'stream': ([67, 70, 74, 79, 74, 70], .24, .12, 3000, .5), 'field': ([65, 69, 72, 77, 72, 69], .36, .12, 2600, .5), 'head': ([62, 65, 69, 65], .32, .13, 1900, .9), 'line': ([70, 74, 77, 81, 77, 74], .18, .13, 3600, .7), 'world': ([67, 70, 75, 79, 75, 70], .27, .12, 3000, .4), 'bundle': ([62, 65, 69, 74, 69, 65], .34, .12, 2400, .3), 'desks': ([58, 62, 65, 69], .3, .12, 2200, .4), 'gap': ([70, 74, 77, 82, 77, 74], .32, .11, 3200, .3), 'scale': ([62, 69, 74, 69], .4, .11, 2200, .2), 'weave': ([65, 70, 74, 77, 82, 77, 74, 70], .3, .13, 2800, .6)}
PU = {'stream': (39, .48, .2), 'head': (38, .8, .26), 'line': (34, .45, .2), 'world': (36, .54, .22), 'ladder': (31, .85, .24), 'desks': (34, .6, .22), 'gap': (39, .64, .2), 'weave': (34, .6, .2)}
for s, (ch, g, cut, rv) in M.items(): b, e = Z[s]; put(mus, pad(ch, (DUR if s == 'weave' else e) - b + .9, cut, 1.6 if s in ('field', 'human') else .8, 2.4 if s == 'weave' else 1.0, .2), max(0, b - .1), g, 0, rv)
for s, (ns, st, g, cut, up) in AR.items(): b, e = Z[s]; ostinato(b + (2.2 if s == 'field' else .5), e - (6.0 if s == 'weave' else .2), ns, st, g, cut, up)
for s, (n, st, g) in PU.items(): b, e = Z[s]; pulse(b + .3, e - (6.0 if s == 'weave' else .2), n, st, g)
# second colour inside the long shots
nt = c('f5', 'nothing'); put(mus, pad([41, 53, 57, 60, 65, 69], 5.0, 2300, 1.0, 1.4), c('f4') - .2, .34, 0, .6); put(mus, pad([26, 38, 41], nt - c('f5') + 2.4, 520, 1.2, 1.2), c('f5'), .46, 0, .4)
# ================= effects: quiet, physical, always tied to something you see
W = lambda t, g=.3, p=0, **k: put(fx, whoosh(**k), t - k.get('d', .5) * k.get('pk', .6), g, p, .25)
def roll(d, a=300, b=1600): t = T(d); return filt(nz(d), 'bandpass', [a, b]) * (.65 + .35 * np.sin(2 * np.pi * 9 * t + 2 * np.sin(5 * t))) * np.minimum(1, t / .15) * np.clip((d - t) / .4, 0, 1)
def engine(d): t = T(d); return (np.sign(np.sin(2 * np.pi * 46 * t + .5 * np.sin(2 * np.pi * 5 * t))) * .3 + filt(nz(d), 'bandpass', [90, 500]) * (.6 + .4 * np.sin(2 * np.pi * 11.5 * t))) * np.minimum(1, t / .9) * np.clip((d - t) / 1.2, 0, 1)
def wood(f=300): t = T(.35); return (np.sin(2 * np.pi * f * t) * np.exp(-t / .03) + .6 * np.sin(2 * np.pi * f * 2.7 * t) * np.exp(-t / .015) + filt(nz(.35), 'bandpass', [600, 4500]) * np.exp(-t / .02)) * .8
def crackw(): t = T(.5); x = np.zeros(len(t)); [np.add.at(x, slice(i, i + 900), filt(nz(900 / SR), 'highpass', 900)[:900] * np.exp(-np.arange(900) / 160)) for i in (0, 700, 1500, 2900, 5200)]; return x * 1.3 + .8 * np.sin(2 * np.pi * 120 * t) * np.exp(-t / .05)
def clang(f=620): t = T(2.2); return sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t / d) for r, a, d in [(1, 1, .5), (2.32, .7, .36), (3.86, .5, .22), (5.7, .3, .12)])
def swish(d=.7): t = T(d); return filt(nz(d), 'bandpass', [1500, 6500]) * np.sin(np.pi * t / d) ** 2 * (.7 + .3 * np.sin(2 * np.pi * 40 * t))
def lamp(): t = T(.12); return filt(nz(.12), 'bandpass', [1800, 5200]) * np.exp(-t / .006)
b, e = Z['field']; wn = filt(nz(12.5), 'bandpass', [260, 1500]); tt = T(12.5); put(fx, wn * (.55 + .45 * np.sin(2 * np.pi * .17 * tt + 1)) * np.minimum(1, tt / 1.5) * np.clip((12.5 - tt) / 2.5, 0, 1), 0, .11, 0, .2); put(fx, engine(5.6), c('a2') - 1.1, .15, -.3, .1); put(fx, swish(4.2), c('a2') - .5, .10, -.3)
for i in range(26): put(fx, thunk(120 - i * 1.5), c('b1') + .2 + i * .125, .13, R.uniform(-.6, .7), .3)
nw = c('b2', 'exist')
for i in range(60): put(fx, blip(660 * 2 ** (R.choice([0, 2, 4, 7, 9]) / 12), .05), nw - .55 + R.random() * 1.6, .035, R.uniform(-.7, .7), .4)
hd = c('c1', 'head'); put(fx, hum(hd - c('c1') + 1.2, 55), c('c1') + .4, .10, 0, .2); put(fx, riser(hd - c('c1') - .4, 90, 2600), c('c1') + .6, .22)
for i in range(20): put(fx, clack(), c('c1') + 1.2 + (hd - c('c1') - 1.2) * i / 20, .12, (-1) ** i * .4, .3)
put(mus, glass(74, 3), hd - .1, .2, 0, .7); mc = c('c2', 'machine'); d = 32.3 - c('c2'); t = T(d); put(fx, (np.sin(2 * np.pi * np.cumsum(1500 - 260 * t) / SR) * .3 + filt(nz(d), 'bandpass', [2200, 5200]) * .5) * np.minimum(1, t / .4) * np.clip((d - t) / .3, 0, 1), c('c2') - .3, .08, 0, .5); put(fx, boom(2.6, 34, .5), mc, .55, 0, .5)
# the line: each skill has its own voice
d1, d2, d3, d4, d5 = c('d1', 'writes') - .5, c('d2') - .1, c('d3') - .1, c('d4') - .1, c('d5', 'codes') - .25; e5 = ce('d5') + .45; put(fx, pen(d2 - d1), d1, .17, -.1, .2); put(fx, swish(d3 - d2 + .1), d2, .22, 0, .3); t = T(d4 - d3); put(fx, np.sin(2 * np.pi * np.cumsum(420 + 140 * np.sign(np.sin(2 * np.pi * 7 * t)) * (t > t[-1] / 2) + 120 * np.sin(2 * np.pi * 7 * t) * (t <= t[-1] / 2)) / SR) * np.sin(np.pi * t / t[-1]), d3, .09, 0, .4)
for i in range(8): put(fx, blip([392, 440, 466, 523, 587, 659, 784, 932][i], .06), d4 + (d5 - d4) * i / 8, .12, .1, .3)
for i in range(11): put(fx, clack(), d5 + (e5 - d5) * i / 11, .16, .15, .15)
b = c('d6'); W(b + 1.6, .3, 0, d=4.4, a=120, b=1600, pk=.5)
for i in range(110): put(fx, blip(R.choice([523, 587, 698, 784, 880, 1047, 1175]), .03), b - .1 + 4.4 * R.random() ** .8, .022, R.uniform(-.9, .9), .5)
e1, e2 = c('e1', 'forty') - .3, c('e2', 'rich') - .15
for i in range(70): put(fx, thunk(R.uniform(150, 260)), e1 - 1.3 + 2.4 * R.random(), .05, R.uniform(-.8, .8), .3)
put(fx, boom(2.4, 40, .5), e1 + .3, .45, 0, .4); put(fx, riser(1.7, 100, 2600), e2 - .1, .2); put(fx, boom(2.4, 36, .5), e2 + 1.5, .5, 0, .4)
bt, pl, f4 = c('f2', 'bundle'), c('f3', 'pulls'), c('f4'); put(fx, swish(1.8), c('f1'), .1, -.3); put(fx, swish(1.6), bt - .5, .24, .1, .3)
for i in range(22): put(fx, tick(1500 + 40 * i, .004), bt - .3 + i * .05, .1, R.uniform(-.4, .6))
for k in range(6): put(fx, swish(1.5), pl - .15 + k * .42, .18, .2, .3); put(fx, glass(76 + [0, 2, 5, 7, 9, 12][k], 1.4), pl - .05 + k * .42, .09, .3, .6)
put(fx, swish(2.6), f4 - .1, .2, 0, .3); [put(mus, glass(n, 2.4), f4 + .3 + i * .3, .12, (-1) ** i * .4, .7) for i, n in enumerate([69, 72, 77, 81])]
f5 = c('f5')
for k in range(58): x = f5 - .2 + (k / 60) ** .85 * (nt - f5 + .1); put(fx, swish(.35), x, .06, R.uniform(-.4, .4), .2); put(fx, thunk(R.uniform(120, 200)), x + .67, .05, R.uniform(-.4, .4), .2)
put(fx, clang(), nt + .15 + .49, .30, 0, .7); put(fx, clang(655), nt + 1.24, .16, .1, .7); put(fx, clang(600), nt + 1.7, .09, .1, .7)
bo = c('g1', 'bottom'); put(fx, wood(140), c('g1', 'cracks') + .1, .3, 0, .4)
for i, o in enumerate((0, .55, 1.0, 1.5)): put(fx, crackw(), bo - .3 + o, .5, -.1 + .1 * i, .5); fall = np.sqrt(max(.05, 2 * (1.0 + i * 1.05) / 9.8)); put(fx, wood(330 - 20 * i), bo - .3 + o + .22 + fall, .45, -.3, .5); put(fx, wood(270), bo - .3 + o + .27 + fall, .4, .3, .5)
g2, fi = c('g2'), c('g2', 'fifth'); t = T(fi - g2); put(fx, np.sin(2 * np.pi * np.cumsum(520 * 2 ** (-.9 * (t / t[-1]) ** 1.4)) / SR) * np.sin(np.pi * t / t[-1]) ** .5, g2 + .3, .05, .4, .6); put(fx, boom(2.4, 38, .4), c('g2', 'fallen'), .4, .2, .4)
for i in range(9): put(fx, thunk(170), c('g3') + .4 + i * .09, .13, (-1) ** i * .5, .3)
h2, sv, h3, qu = c('h2', 'AI'), c('h2', 'seven'), c('h3', 'hiring'), c('h3', 'quality'); put(fx, hum(h2 - Z['desks'][0] + 1.4, 100), Z['desks'][0], .05); put(fx, boom(3.0, 33, .8), h2 - .1, .7, 0, .5); put(fx, hum(h3 - h2 + 1, 62), h2, .12)
for i in range(90): put(fx, lamp(), h2 + .2 + (sv + .9 - h2) * R.random() ** .7, .10, R.uniform(-.9, .9), .3)
for x in (h3 - .6, h3 - .2, h3 + .35, h3 + .9): put(fx, glitch(.12), x, .07, 0, .2)
for i in range(60): put(fx, lamp(), h3 + (qu + 1 - h3) * R.random(), .12, R.uniform(-.9, .9), .3)
[put(mus, glass(n, 2.4), h3 + .2 + i * .5, .11, (-1) ** i * .5, .7) for i, n in enumerate([65, 70, 74, 77])]
i1, i2, i3 = c('i1', 'ninety'), c('i2', 'one'), c('i3'); put(fx, roll(3.8), i1 - .5, .3, -.3, .3)
for i in range(46): x = i1 + .5 + 2.6 * R.random(); put(fx, thunk(R.uniform(180, 300)), x, .06, -.2, .4)
t = T(3.4); put(fx, filt(nz(3.4), 'bandpass', [120, 500]) * np.sin(np.pi * t / 3.4), i1 + .6, .2, -.2, .4)
for i in range(85): put(fx, blip(R.choice([523, 587, 698, 784, 880, 1047]), .04), i2 - .2 + (i % 17) * .07 + 1.6 * R.random(), .05, R.uniform(0, .9), .4)
W(c('i3', 'but') + .7, .34, 0, d=2.8, a=90, b=900, pk=.5)
for i in range(5): put(fx, wood(420 - 25 * i), c('i3', 'but') + .1 + i * .22, .28, -.1, .4)
t = T(6.5); put(fx, filt(nz(6.5), 'bandpass', [200, 800]) * (.5 + .5 * np.sin(2 * np.pi * .2 * t)) * np.minimum(1, t / 1.5) * np.clip((6.5 - t) / 1.5, 0, 1), i3 + .8, .1, 0, .4)
j2, j3, j4 = c('j2'), c('j3'), c('j4'); put(fx, swish(1.1), j2 + .1, .1, .1, .4); [put(mus, glass(n, 3), j2 + .2 + i * .3, .14, (-1) ** i * .3, .8) for i, n in enumerate([72, 77, 81])]; put(fx, pen(j4 - .85 - j3 + .35), j3 - .35, .2, .1, .15); put(fx, swish(1.0), j4 - .5, .16, 0, .3); put(fx, thunk(72), j4 + .45, .5, 0, .5); put(mus, glass(69, 3.4), j4 + .45, .2, 0, .9)
b, e = Z['scale']; k2, k3 = c('k2', 'time'), c('k3', 'cost')
for i in range(int((e - b) / .5)): put(fx, tick(2100 if i % 2 else 1700, .005), b + .2 + i * .5, .17, 0, .3)
for i in range(24): put(fx, glass(R.choice([84, 86, 89, 91, 93]), .7), k2 - .3 + i * .055, .04, R.uniform(-.7, .7), .6)
for i in range(8): put(fx, thunk(64), k3 - .3 + i * .12, .16, R.uniform(-.6, .6), .4)
for i in range(4): t = T(1.2); put(fx, np.sin(2 * np.pi * (310 + 25 * np.sin(2 * np.pi * 1.5 * t)) * t) * np.sin(np.pi * t / 1.2) ** 2, b + 2.2 + i * 1.9, .025, 0, .5)
b, wo = Z['weave'][0], c('l2', 'worth')
for i in range(26): x = b + .5 + i * (.32 - .004 * i); put(fx, wood(210 if i % 2 else 250), x, .16, (-1) ** i * .4, .25); put(fx, swish(.26), x + .04, .09, (-1) ** i * .4, .2)
put(mus, pad([41, 53, 57, 60, 65, 69, 72], DUR - c('l2') + .5, 2600, 1.6, 3.4), c('l2') + .2, .4, 0, .7); [put(mus, glass(n, 4), wo - .1 + i * .42, .16, (-1) ** i * .4, .9) for i, n in enumerate([77, 81, 84, 89])]; put(fx, boom(3.6, 30, .3), wo + .2, .6, 0, .6)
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
