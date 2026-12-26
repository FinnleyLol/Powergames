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
# ================= score: every era has its own colour. (chord, gain, cutoff, reverb) (arp, step, gain, cutoff, rise) (pulse note, step, gain)
M = {'corridor': ([38, 45, 50, 53, 57], .46, 1100, .6), 'logic': ([41, 48, 53, 57, 60], .36, 1200, .5), 'pascal': ([38, 45, 50, 53, 60], .38, 1000, .5), 'engine': ([36, 43, 48, 51, 55], .42, 1200, .5), 'ada': ([41, 48, 53, 56, 60], .42, 1000, .6), 'holes': ([41, 48, 53, 57, 64], .38, 1600, .5), 'century': ([34, 41, 46, 50, 53], .46, 1400, .5), 'neuron': ([33, 40, 45, 48, 55], .40, 1300, .5),
     'turing': ([31, 38, 43, 46, 50], .48, 900, .6), 'paper': ([36, 43, 48, 51, 58], .40, 900, .55), 'test': ([33, 40, 45, 48, 52], .38, 1200, .4), 'giant': ([29, 36, 41, 44, 48], .50, 800, .6), 'dream': ([34, 41, 46, 50, 57], .46, 1500, .6), 'campus': ([41, 48, 53, 57, 60], .40, 1900, .5), 'table': ([38, 45, 50, 53, 57], .36, 1400, .4), 'names': ([36, 43, 48, 52, 55], .36, 1400, .4), 'proposal': ([34, 41, 46, 50, 53], .42, 1200, .5),
     'proof': ([33, 40, 45, 48, 52], .36, 1500, .4), 'optimism': ([41, 48, 53, 57, 60], .34, 2400, .3), 'percep': ([38, 45, 50, 53, 57], .38, 1400, .4), 'eliza': ([36, 43, 48, 51, 55], .40, 1000, .5), 'rules': ([36, 43, 48, 51, 58], .32, 1500, .3), 'empty': ([32, 39, 44, 48, 51], .46, 900, .7), 'shakey': ([41, 48, 53, 57, 60], .32, 2100, .3), 'alarm': ([28, 35, 40, 43, 46], .56, 800, .6), 'gap': ([28, 35, 40, 43, 47], .48, 900, .5), 'hard': ([36, 43, 48, 51], .28, 1800, .2),
     'funds': ([33, 40, 45, 48, 52], .46, 900, .6), 'snow': ([33, 40, 45, 52, 59], .52, 1300, .9), 'expert': ([38, 45, 50, 53, 57], .36, 1700, .4), 'office': ([41, 48, 53, 57, 60], .38, 2000, .4), 'piles': ([34, 41, 46, 49, 53], .44, 1000, .5), 'crash': ([33, 40, 45, 48, 52], .48, 1000, .7), 'night': ([29, 36, 41, 45, 52], .50, 1000, .8), 'chess': ([31, 38, 43, 46, 50], .44, 1000, .5), 'tree': ([31, 38, 43, 46, 53], .40, 1600, .5),
     'globe': ([36, 43, 48, 51, 55], .40, 1800, .5), 'learn': ([41, 48, 53, 57, 60], .32, 2200, .3), 'errors': ([34, 41, 46, 50, 53], .42, 1600, .4), 'deep': ([36, 43, 48, 51, 58], .42, 1700, .5), 'racks': ([31, 38, 43, 46, 50], .46, 1600, .5), 'sign': ([33, 40, 45, 48], .40, 1300, .5), 'go': ([33, 40, 45, 52, 57], .44, 1100, .6), 'attention': ([34, 41, 46, 50, 57], .40, 1900, .5), 'base': ([36, 43, 48, 52, 55], .44, 1700, .5), 'cubes': ([38, 45, 50, 53, 57], .44, 1700, .5), 'move': ([36, 43, 48, 52, 59], .40, 1700, .5), 'final': ([38, 45, 50, 53, 57, 64], .54, 1500, .8)}
AR = {'logic': ([65, 69, 72, 77, 72, 69], .46, .07, 2000, .3), 'pascal': ([62, 65, 69, 74, 69, 65], .32, .08, 2200, .4), 'engine': ([60, 63, 67, 72, 67, 63], .30, .09, 2400, .3), 'holes': ([65, 69, 72, 76, 72, 69], .24, .10, 3000, .4), 'century': ([62, 65, 70, 74, 70, 65], .22, .10, 2800, .6), 'neuron': ([64, 67, 72, 76, 72, 67], .26, .10, 2800, .4), 'test': ([64, 69, 72, 69], .34, .08, 2300, .2), 'dream': ([62, 65, 70, 74, 77, 74], .24, .10, 3000, .6), 'campus': ([69, 72, 77, 81, 77, 72], .36, .08, 2600, .1), 'table': ([65, 69, 74, 69], .36, .07, 2300, .1), 'proof': ([64, 69, 72, 76, 72, 69], .22, .10, 2900, .6),
      'optimism': ([65, 69, 72, 77, 81, 77], .20, .12, 3400, .4), 'percep': ([62, 65, 69, 74, 69, 65], .24, .09, 2700, .4), 'rules': ([63, 67, 72, 67], .28, .10, 2800, .2), 'shakey': ([65, 72, 69, 77, 72, 81], .26, .10, 3000, .2), 'hard': ([63, 67, 66, 70, 67, 63], .28, .10, 2600, 0), 'expert': ([62, 65, 69, 74, 77, 74], .23, .11, 3100, .4), 'office': ([65, 69, 72, 77, 72, 69], .21, .11, 3200, .5), 'night': ([72, 69, 65, 64], .72, .08, 1900, 0), 'tree': ([62, 67, 70, 74, 79, 74], .20, .11, 3200, .6), 'globe': ([63, 67, 72, 75, 79, 75], .21, .11, 3200, .5),
      'learn': ([65, 69, 72, 77, 72, 69], .23, .11, 3100, .3), 'errors': ([62, 65, 70, 74, 70, 65], .21, .11, 3100, .6), 'deep': ([63, 67, 70, 75, 79, 75], .21, .12, 3300, .5), 'racks': ([62, 67, 70, 74], .20, .11, 3200, .6), 'attention': ([65, 70, 74, 77, 82, 77], .22, .12, 3300, .5), 'base': ([64, 67, 72, 76, 79, 76], .22, .11, 3200, .5), 'cubes': ([65, 69, 74, 77, 81, 77], .21, .12, 3300, .6), 'move': ([64, 67, 71, 76, 71, 67], .25, .10, 2900, .3), 'final': ([65, 69, 74, 77, 81, 77], .30, .11, 3000, .7)}
PU = {'engine': (36, .60, .22), 'century': (34, .44, .26), 'neuron': (33, .50, .18), 'test': (33, .68, .20), 'giant': (29, .72, .26), 'proof': (33, .44, .22), 'optimism': (41, .40, .22), 'percep': (38, .48, .20), 'rules': (36, .56, .18), 'shakey': (41, .52, .18), 'alarm': (28, .58, .36), 'gap': (28, .46, .30), 'hard': (36, .56, .20), 'funds': (33, .62, .24), 'expert': (38, .46, .22), 'office': (41, .42, .24), 'piles': (34, .52, .26), 'chess': (31, .74, .22), 'tree': (31, .40, .26), 'globe': (36, .42, .24), 'learn': (41, .46, .20), 'errors': (34, .42, .26), 'deep': (36, .42, .24), 'racks': (31, .40, .30), 'attention': (34, .44, .22), 'base': (36, .44, .26), 'cubes': (38, .42, .28), 'move': (36, .50, .18)}
for s, (ch, g, cut, rv) in M.items(): b, e = Z[s]; put(mus, pad(ch, e - b + .7, cut, 1.8 if s in ('corridor', 'snow', 'final') else .5, 3.6 if s == 'final' else .8, .2), max(0, b - .1), g, 0, rv)
for s, (ns, st, g, cut, up) in AR.items(): b, e = Z[s]; ostinato(b + .3, e - (4.5 if s == 'final' else .1), ns, st, g, cut, up)
for s, (n, st, g) in PU.items(): b, e = Z[s]; pulse(b + .2, e - .1, n, st, g)
# ================= effects: quiet, physical, always tied to something you see
W = lambda t, g=.3, p=0, **k: put(fx, whoosh(**k), t - k.get('d', .5) * k.get('pk', .6), g, p, .25)
def roll(d, a=300, b=1600): t = T(d); return filt(nz(d), 'bandpass', [a, b]) * (.65 + .35 * np.sin(2 * np.pi * 9 * t + 2 * np.sin(5 * t))) * np.minimum(1, t / .15) * np.clip((d - t) / .4, 0, 1)
def room(d, a=80, b=500): t = T(d); return filt(nz(d), 'bandpass', [a, b]) * np.minimum(1, t / .6) * np.clip((d - t) / .6, 0, 1)
def wood(f=300): t = T(.35); return (np.sin(2 * np.pi * f * t) * np.exp(-t / .03) + .6 * np.sin(2 * np.pi * f * 2.7 * t) * np.exp(-t / .015) + filt(nz(.35), 'bandpass', [600, 4500]) * np.exp(-t / .02)) * .8
def clang(f=620): t = T(2.2); return sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t / d) for r, a, d in [(1, 1, .5), (2.32, .7, .36), (3.86, .5, .22), (5.7, .3, .12)])
def lamp(): t = T(.12); return filt(nz(.12), 'bandpass', [1800, 5200]) * np.exp(-t / .006)
def servo(d, a, b): t = T(d); f = a + (b - a) * np.sin(np.pi * t / d); return (.5 * np.sin(2 * np.pi * np.cumsum(f) / SR) + .3 * np.sin(4 * np.pi * np.cumsum(f) / SR) + .25 * filt(nz(d), 'bandpass', [700, 3000])) * np.minimum(1, t / .05) * np.clip((d - t) / .08, 0, 1)
def pop_(f=420): t = T(.12); return np.sin(2 * np.pi * np.cumsum(f + 380 * t / .12) / SR) * np.exp(-t / .03)
def cog(f=1900): t = T(.08); return (np.sin(2 * np.pi * f * t) * np.exp(-t / .010) + .6 * np.sin(2 * np.pi * f * 1.62 * t) * np.exp(-t / .006) + .8 * filt(nz(.08), 'bandpass', [1200, 6000]) * np.exp(-t / .004)) * .7
def typebar(): t = T(.16); return filt(nz(.16), 'bandpass', [900, 5200]) * np.exp(-t / .007) * 1.6 + .8 * np.sin(2 * np.pi * 170 * t) * np.exp(-t / .02) + .3 * np.sin(2 * np.pi * 2700 * t) * np.exp(-t / .02)
def key(): t = T(.07); return filt(nz(.07), 'bandpass', [1400, 5200]) * np.exp(-t / .006) * 1.4 + .5 * np.sin(2 * np.pi * 260 * t) * np.exp(-t / .012)
def typing(t0, t1, g=.10, p=0, rate=8.5):
    x = t0
    while x < t1: put(fx, key(), x, g * R.uniform(.6, 1), p + R.uniform(-.1, .1), .12); x += R.choice([.08, .11, .14, .2]) * 8.5 / rate
def off_(t0, g=.35, p=0): put(fx, thunk(85), t0, g, p, .5); put(fx, lamp(), t0, g * .8, p, .3)
def wind(d): t = T(d); x = nz(d); return (sweepf(x, 320, 620, 1.8) * (.6 + .4 * np.sin(2 * np.pi * .23 * t + 1)) + .5 * sweepf(x, 900, 500, 1.5) * (.5 + .5 * np.sin(2 * np.pi * .31 * t))) * 2 * np.minimum(1, t / .8) * np.clip((d - t) / .8, 0, 1)
def birds(d):
    x = np.zeros(int(d * SR) + SR)
    for k in np.sort(R.random(int(d * 2.2)) * d): f = R.uniform(2600, 4300); t = T(.12); s = np.sin(2 * np.pi * np.cumsum(f + 900 * np.sin(2 * np.pi * R.uniform(9, 16) * t)) / SR) * np.sin(np.pi * t / .12) ** 2; i = int(k * SR); [np.add.at(x, slice(i + int(q * .16 * SR), i + int(q * .16 * SR) + len(s)), s * R.uniform(.3, 1)) for q in range(R.integers(1, 4))]
    return x[:int(d * SR)]
def stone(): t = T(.2); return np.sin(2 * np.pi * 1450 * t) * np.exp(-t / .012) + .8 * np.sin(2 * np.pi * 520 * t) * np.exp(-t / .03) + .7 * filt(nz(.2), 'bandpass', [1500, 6000]) * np.exp(-t / .004)
RP = lambda: R.uniform(-.7, .7)
for q in _c[1:-1]: # cuts that move are heard
    if q[2] in ('whip', 'whipup', 'zoom'): W(q[1] + q[3] * .5, .30, 0, d=.5, a=300, b=5000, pk=.55)
for i, w_ in (('c1', '1642'), ('f1', '1943'), ('h1', '1950'), ('i1', '1956'), ('k1', '1957'), ('l1', '1966'), ('t1', '1997'), ('v1', '2012'), ('x1', '2015'), ('y1', '2017'), ('z2', '2021'), ('z3', '2022')): [put(fx, tick(1800 + 60 * (j % 3), .004), c(i, w_) - .2 + .95 * (j / 13) ** 1.3, .10, -.7, .15) for j in range(13)] # the year rolls
# corridor: screens die, reels turn, a pen writes by the candle
ch, cl, nt, sc = c('a1', 'chat'), c('a1', 'claude'), c('a1', 'internet'), c('a1', 'scientists'); put(fx, hum(ch + .7, 120), 0, .05); [(off_(x, .5, p), put(fx, whoosh(.4, 2600, 200, .2), x, .16, p, .3)) for x, p in ((ch + .75, -.4), (cl + .7, .4), (nt + .9, -.4))]; W(cl + 1.6, .16, 0, d=2.4, a=120, b=900, pk=.5); put(fx, hum(2.6, 60), nt + .9, .05, .4); [put(fx, tick(1500, .005), nt + 1.2 + i * .09, .06, .4, .1) for i in range(22)]; [put(fx, pen(.5), sc + 4.2 + i * .75, .12, .1, .1) for i in range(5)]; put(fx, boom(3, 30, .2), .1, .6, 0, .6)
# logic: a nib draws the head, the thread is pulled out
T0, rd = c('b1'), c('b1', 'reasoning') - .1; put(fx, pen(2.6), T0 - .3, .22, -.1, .1); [put(fx, pen(.35), T0 + 1.3 + i * .45, .10, -.3, .1) for i in range(5)]; W(rd + .9, .22, .2, d=2.2, a=300, b=2400, pk=.6); [(put(fx, pen(.3), rd + 1.5 + i * .42, .20, .4, .1), put(mus, glass([65, 69, 72, 77][i], 2), rd + 1.6 + i * .42, .10, .3, .6)) for i in range(4)]
# pascal: cogs and carries
a, b, d, e = c('c1', 'pascal'), c('c1', 'performing'), c('c1', 'demonstrating'), ce('c1'); [put(fx, cog(1700 + 90 * (i % 3)), x, .26, .3, .2) for i, x in enumerate(np.linspace(a + .3, b - .1, 7))]; [put(fx, cog(R.choice([1500, 1800, 2200])), x, .15 + .05 * (i % 10 == 0), RP() * .5, .2) for i, x in enumerate(np.linspace(b, e + .3, 74))]; [put(fx, thunk(200), x, .16, -.2, .3) for x in np.linspace(b + .8, e, 9)]
# engine: heavy brass walk
b, e = Z['engine']; [(put(fx, cog(900 + 120 * (i % 4)), b + .2 + i * .156, .15, RP(), .3), put(fx, thunk(130), b + .2 + i * .156, .14, RP() * .4, .3) if i % 4 == 0 else None) for i in range(int((e - b) / .156))]; put(fx, roll(e - b, 90, 420), b, .14, 0, .3)
# holes: the pattern turns over in waves
p, mu, d3 = c('d2', 'potentially'), c('d2', 'much'), c('d3'); [[put(fx, tick(2300 + 40 * i, .004), x + i * .028, .06, -.8 + i * .055, .15) for i in range(28)] for x in (mu - .2, mu + 1.15, mu + 2.35)]; [put(mus, glass(n, 2.4), mu - .1 + i * .16, .10, .3, .7) for i, n in enumerate([72, 76, 79, 84])]; [put(fx, paper(.3), d3 - .1 + i * .3, .16, 0, .2) for i in range(12)]; W(d3 + .9, .18, 0, d=2.2, a=200, b=1600, pk=.5)
# century
g_, em = c('e1', '20th'), c('e1', 'emerge'); W(g_ - 1.6, .26, 0, d=4.5, a=140, b=2400, pk=.7); put(fx, riser(1.6, 120, 3400), em - 2.2, .24); put(fx, boom(3.2, 32, .5), em - .6, .7, 0, .5); [put(mus, glass(n, 2.2), em - .9 + i * .18, .10, -.4 + i * .16, .6) for i, n in enumerate([70, 74, 77, 74, 79, 82])]
# neuron: every two seconds the cell fires
f1, f2, m = c('f1'), c('f2'), c('f1', 'mathematical'); [(put(fx, blip(1500, .03), f1 + k * 2 + .1, .10, -.6, .3), put(fx, blip(440, .10), f1 + k * 2 + .76, .20, 0, .4), put(fx, whoosh(.9, 500, 2600, .4), f1 + k * 2 + .8, .10, .3, .3)) for k in range(1, int((f2 - f1 - .4) / 2) + 1) if f1 + k * 2 < f2 - .8]; [put(fx, pop_(400 + 60 * i), m - .1 + i * .22, .16, -.4 + i * .2, .2) for i in range(5)]; W(f2 + .4, .28, 0, d=1.8, a=160, b=3000, pk=.55); put(fx, data(4.2, 14), f2 + .8, .05, 0, .4)
# turing: drums turn
b, e = Z['turing']; [put(fx, wood(240 + 30 * (i % 3)), b + .1 + i * .25, .10, RP(), .3) for i in range(int((e - b) / .25))]; put(fx, roll(e - b, 120, 700), b, .14, 0, .2)
# paper: pages, then the red pen
q = c('h1', 'can'); put(fx, paper(.6), c('h1') - .4, .34, 0, .2); W(c('h1', 'computing') + 1.2, .10, 0, d=2.4, a=200, b=900, pk=.5); put(fx, wood(420), q - .22, .16, -.4, .2); put(fx, pen(1.2), q - .1, .50, 0, .1); put(fx, boom(3, 34, .3), c('h1', 'think') + .1, .6, 0, .6)
# test: slips slide through slots, lids close
h2, n_ = c('h2'), c('h2', 'not'); [put(fx, paper(.25), h2 + 2.2 + i * .87, .16, (-.5, .5)[i % 2], .2) for i in range(11)]; [put(fx, thunk(70 + 8 * i), n_ + .3 + i * .15, .7, (-.4, .4)[i], .5) for i in range(2)]; [put(fx, pop_(500 - 90 * i), n_ + .55 + i * .18, .24, (-.4, .4)[i], .3) for i in range(2)]; typing(h2 + .4, h2 + 2.2, .10)
# giant, dream
b, e = Z['giant']; put(fx, room(e - b + .4, 60, 340), b, .55, 0, .3); put(fx, hum(e - b + .4, 50), b, .08); [put(fx, tick(R.choice([1300, 1700, 2100]), .004), b + R.random() * (e - b), .07, RP(), .3) for i in range(60)]; [put(fx, servo(.5, 160, 260), b + .6 + i * 1.5, .07, RP(), .3) for i in range(4)]
i0 = c('h4', 'imagining'); [put(fx, tick(R.choice([1500, 1900, 2500]), .004), i0 - .4 + R.random() * 1.9, .07, RP(), .3) for _ in range(90)]; put(mus, glass(74, 3), i0 + 1.3, .14, 0, .8); put(mus, glass(81, 3), i0 + 1.5, .10, 0, .8); [put(fx, heart(), c('h4', 'imitate') + i * 1.0, .30, 0, .4) for i in range(3)]
# summer 1956
b, e = Z['campus']; put(fx, birds(e - b + .6), b, .055, .2, .4); put(fx, sweepf(nz(e - b), 500, 900, 2) * np.sin(np.pi * T(e - b) / (e - b)) * 1.2, b, .08); put(fx, clang(392), b + 1.4, .11, .1, .9); put(fx, clang(392), b + 3.6, .09, .1, .9)
b, e = Z['table']; put(fx, room(e - b + 6.6, 200, 900), b, .12, 0, .3); [put(fx, paper(.35), b + R.random() * (e - b), .10, RP(), .2) for _ in range(7)]; put(fx, wood(500), b + 2.2, .14, .5, .3); [W(c('i3', w_) + .15, .10, .2, d=.8, a=250, b=1600, pk=.5) for w_ in ('marvin', 'claude', 'nathaniel')]
a, b = c('i4', 'artificial'), c('i4', 'intelligence') + .55; [put(fx, typebar(), a - .15 + i * (b - a + .1) / 23, .52 if i != 10 else .2, -.3 + i * .025, .2) for i in range(23)]; put(fx, clang(1650), b + .1, .16, .4, .5)
# proof
g_, pr, en = c('j1', 'developed'), c('j1', 'proving'), ce('j1'); [put(fx, tick(1600 + 200 * d, .005), g_ + .4 + d * .75 + R.random() * .5, .07, RP(), .3) for d in range(1, 5) for _ in range(3 * d)]; [put(fx, pop_(200), g_ + 3.9 + R.random() * 1.2, .06, RP(), .2) for _ in range(14)]; put(fx, riser(en - pr, 200, 4000), pr, .18, .1); [put(mus, glass(n, 2.6), en + .1 + i * .07, .13, .1, .7) for i, n in enumerate([72, 76, 81])]
# optimism
s_, h_ = c('j3', 'some'), c('j3', 'human'); st = [s_ - .3, s_ + .55, s_ + 1.4, s_ + 2.25]; [(put(fx, pop_(300 + 70 * i), x + .05, .20, -.5 + i * .2, .2), put(fx, wood(260 + 30 * i), x + .5, .26, -.4 + i * .2, .2), put(mus, glass([65, 69, 72, 77][i], 1.8), x + .5, .12, -.4 + i * .2, .5)) for i, x in enumerate(st)]; put(fx, whoosh(.9, 300, 4200, .8), h_ - .2, .2, .2, .3)
# perceptron: lamps, wires, knobs
k1, le = c('k1'), c('k1', 'learning')
for m_ in range(int((Z['percep'][1] - k1 - .4) / 1.7)):
    x = k1 + .2 + m_ * 1.7; ok = x > le + 1.0 or m_ % 4 in (0, 1) and [1, 0, 0, 1][m_ % 4] == m_ % 2; put(fx, lamp(), x + .03, .5, .5, .3); put(fx, thunk(150), x + .03, .22, .5, .3); put(fx, data(.4, 30), x + .2, .05, .1, .2); put(fx, blip(880 if ok else 196, .16), x + .84, .22, -.5, .4); put(fx, servo(.45, 220, 330), x + 1.05, .10 if not ok else .05, 0, .2)
# eliza, rules, empty
l1 = c('l1'); q = l1 + .5
for l, bot in ((22, 0), (28, 1), (24, 0), (13, 1)):
    d = l * (.025 if bot else .055)
    if q < Z['eliza'][1] - .3: (put(fx, data(d, 34), q, .05, 0, .2) if bot else typing(q, min(q + d, Z['eliza'][1]), .16, 0, 15))
    q += d + (.9 if bot else .5)
put(fx, hum(Z['eliza'][1] - Z['eliza'][0], 60), Z['eliza'][0], .05)
l2, k_, g_ = c('l2'), c('l2', 'keywords'), c('l2', 'generating'); typing(l2 - .2, l2 + 1.1, .16, 0, 14); [put(fx, thunk(150), l2 + 1.25 + i * .15, .20, -.4 + .4 * i, .2) for i in range(3)]; put(fx, blip(740, .12), k_, .26, -.2, .4); put(fx, whoosh(.6, 300, 2600, .8), k_ + .5, .18, -.3, .3); put(fx, thunk(110), k_ + 1.1, .34, -.4, .3); W(g_ + .4, .22, 0, d=1.1, a=250, b=2600, pk=.7); put(fx, thunk(95), g_ + 1.0, .36, 0, .3); put(fx, blip(988, .2), g_ + 1.1, .16, .2, .4)
us, ev, nr = c('l3', 'users'), c('l3', 'even'), c('l3', 'no'); [put(fx, heart(), us + .1 + i * 1.013, .42 * (1 if us + i < nr else .4), -.1, .3) for i in range(5)]; put(fx, servo(1.4, 90, 130), ev + .2, .16, 0, .5); put(fx, clang(210), ev + 1.6, .10, -.3, .7); W(ev + .9, .16, 0, d=1.8, a=120, b=1100, pk=.6)
# shakey
m1, r_, p_ = c('m1'), c('m1', 'reasoning'), c('m1', 'planning'); put(fx, servo(4.6, 110, 170), m1 - .2, .14, -.3, .2); [put(fx, servo(.7, 260, 420), r_ + i * 1.3, .10, -.2, .2) for i in range(3)]; [put(fx, blip(1200 + 90 * (i % 4), .03), p_ - .4 + i * .10, .10, -.2 + i * .04, .2) for i in range(14)]; put(fx, blip(1480, .2), p_ + .9, .2, .3, .4); put(fx, servo(ce('m1') + .7 - p_, 120, 210), p_ + .3, .16, 0, .2)
# crisis
fa = c('n1', 'face'); [(put(fx, clack(), fa - .7 + i * .12, .30, (-.6, .6)[i % 2], .4)) for i in range(9)]; put(fx, boom(4, 27, .7), fa - .1, .95, 0, .6); [put(fx, horn(38, .55, .6), fa + .1 + i * 1.163, .10, 0, .5) for i in range(3)]; b_ = Z['alarm'][0]; put(fx, room(5.6, 60, 340), b_, .4)
n2, bt, n2e = c('n2'), c('n2', 'but'), ce('n2'); [put(fx, thunk(70 + 5 * i), n2 + .3 + i * .16, .42 - .015 * i, .1, .4) for i in range(14)]; put(fx, riser(2.4, 100, 2600), n2 + .3, .22); W(bt + 1.4, .28, 0, d=2.6, a=140, b=2200, pk=.4); put(fx, boom(3.4, 28, .5), n2e - .9, .8, 0, .5)
n3, u_, nv = c('n3'), c('n3', 'understanding'), c('n3', 'navigating'); [(put(fx, blip(1300, .03), n3 + i * 1.5 + 1.1, .12, 0, .2), put(fx, blip(180, .16), n3 + i * 1.5 + .3, .20, .2, .3)) for i in range(int((u_ - n3 - .8) / 1.5) + 1)]; W(u_ - .45, .28, 0, d=.6, a=300, b=4200, pk=.5); [put(fx, pop_(300 + 80 * i), u_ + i * .55, .2, -.4 + .4 * i, .2) for i in range(3)]; W(nv - .45, .28, 0, d=.6, a=300, b=4200, pk=.5); put(fx, servo(4.4, 180, 240), nv - .1, .08); [put(fx, thunk(120), nv - .1 + h * .4, .5, p, .3) for h, p in ((1.9, -.3), (5.9, 0), (8.9, .3))]
# winter
r_ = c('o1', 'reducing'); [put(fx, coin(R.choice([84, 86, 88, 91])), r_ + .1 + (i / 110) ** .8 * 4.4, .07, RP(), .35) for i in range(110)]; b, e = Z['snow']; put(fx, wind(e - b + 1.6), b - .3, .34, 0, .5); off_(c('o2') + .9, .6, 0); put(mus, glass(76, 4), c('o2', 'winter') + .1, .14, .2, .9); put(mus, glass(83, 4), c('o2', 'winter') + .5, .09, -.2, .9)
# expert, office, piles
ri, ru, im = c('q1', 'experienced'), c('q2', 'rules'), c('q2', 'imitate'); [put(fx, paper(.3), ri - .1 + i * .22, .22, -.4 + i * .03, .2) for i in range(16)]; [put(fx, tick(1700, .005), ru + .2 + i * .1, .08, .1 + i * .05, .2) for i in range(14)]; [put(fx, blip(660 + 160 * j, .1), im + .8 * j + .1, .20, .1 + .2 * j, .4) for j in range(3)]; put(mus, glass(81, 2.4), im + 2.5, .15, .5, .7)
iv = c('q3', 'investing'); hh = lambda n: (np.sin(n * 127.1 + 11.7) * 43758.5453) % 1; [(put(fx, thunk(120), iv + hh(n * 5) * 5.2, .24, -.6 + .3 * (n % 5), .3), put(fx, lamp(), iv + .15 + hh(n * 5) * 5.2, .22, -.6 + .3 * (n % 5), .3)) for n in range(25)]; [put(fx, paper(.2), iv - .8 + R.random() * 6, .08, RP(), .2) for _ in range(40)]
r1 = c('r1'); [put(fx, thunk(R.uniform(110, 170)), r1 - .8 + (i / 90) * 6.4, .13, RP(), .25) for i in range(90)]; [put(fx, paper(.25), r1 - .6 + i * .2, .14, RP(), .2) for i in range(31)]
bg, ld = c('r2', 'began'), c('r2', 'leading'); put(fx, whoosh(2.6, 1800, 140, .4), bg, .22, .2, .4); put(fx, wind(5), ld - .8, .28, 0, .5); put(fx, boom(3.4, 28, .3), ld + 1.2, .7, .3, .6)
s1, s2 = c('s1'), c('s2'); [off_(s1 + .2 + R.random() * 5.2, .16, R.uniform(-.8, .8)) for _ in range(30)]; put(fx, wind(Z['night'][1] - Z['night'][0]), Z['night'][0], .22, 0, .5); typing(s2 - .4, Z['night'][1] - .3, .12, .1); put(mus, glass(77, 3.4), s2 + .1, .12, .1, .8)
# chess
t1, de, t2 = c('t1'), c('t1', 'defeating'), c('t2'); [put(fx, wood(f_), x, .55, p, .35) for x, f_, p in ((t1 + 2.4, 330, 0), (t1 + 4.2, 300, .2), (t1 + 5.8, 340, -.2), (de + 3.8, 320, .1))]; put(fx, wood(210), t2 + 1.1, .75, .1, .5); put(fx, wood(260), t2 + 1.32, .3, .1, .4); put(fx, roll(.6, 300, 1400), t2 + 1.3, .14, .1, .3); put(fx, boom(3.4, 28, .3), t2 + 1.12, .7, 0, .7); put(fx, hum(12, 50), t1 - .3, .05)
t3, vi = c('t3'), c('t3', 'victory'); [put(fx, tick(R.choice([1500, 2000, 2600, 3100]), .004), t3 + .5 + 4.6 * R.random() ** .7, .05, RP(), .3) for _ in range(170)]; put(fx, riser(2.0, 200, 4200), vi, .22, .1); put(mus, glass(79, 3), vi + 2, .14, .2, .7)
# internet, learning
i0 = c('u1', 'internet'); put(fx, data(Z['globe'][1] - i0, 16), i0, .04, 0, .4); W(i0 - .4, .26, 0, d=2, a=150, b=2200, pk=.6); [put(fx, paper(.18), i0 + .8 + i * .24, .09, RP(), .2) for i in range(34)]; put(fx, hum(8, 60), i0 + 2.6, .06, .4)
u2, fo = c('u2'), c('u2', 'focused'); [put(fx, thunk(160), u2 - .15 + i * .17, .18, -.5 + .5 * (i % 3), .2) for i in range(12)]; [put(fx, pen(.18), fo - 1.45 + i * .07, .20, RP() * .6, .1) for i in range(12)]; put(fx, whoosh(.9, 2600, 160, .3), fo - .3, .30, 0, .3); [put(fx, pop_(420 + 200 * R.random()), fo + 1.25 + i * .088, .08, 0, .2) for i in range(40)]
# alexnet, layers, racks
v1, al, rm = c('v1'), c('v2', 'alexnet'), c('v2', 'remarkable'); [put(fx, pop_(300 + 12 * i), v1 - .2 + i * .035, .07, -.5, .2) for i in range(20)]; [put(fx, blip(196, .05), v1 + 1.3 + i * .06, .11, -.5, .2) for i in range(26)]; [put(fx, pop_(300 + 12 * i), al - .3 + i * .035, .07, .5, .2) for i in range(20)]; [put(fx, blip(196, .05), rm - .2 + i * .07, .11, .5, .2) for i in range(15)]; put(fx, boom(3.2, 32, .5), rm + 1.0, .75, .2, .5); [put(mus, glass(n, 2.6), rm + 1.0 + i * .08, .12, .4, .7) for i, n in enumerate([70, 74, 77, 82])]
v3 = c('v3'); [(W(x + .2, .24, p, d=.9, a=200, b=3000, pk=.5), put(mus, glass(n, 2.4), x + .3, .13, p, .7)) for x, p, n in ((c('v3', 'deep') - .2, -.2, 70), (c('v3', 'multiple') - .1, .1, 75), (c('v3', 'recognize') - .2, .4, 82))]; put(fx, data(8, 18), v3 + 2, .04, 0, .4)
w1 = c('w1'); [put(fx, thunk(80 + 2 * i), w1 + .25 + i * .19, .40 - .008 * i, (-.4, .4)[i % 2], .4) for i in range(20)]; put(fx, room(6.4, 120, 900), w1 - .3, .5, 0, .3); put(fx, hum(6.4, 100), w1 - .3, .06)
off_(c('x1') + .25, .5, .1); put(fx, hum(2.6, 100), c('x1') + .3, .04)
# go
x2, dl = c('x2'), c('x2', 'defeated'); [put(fx, stone(), x2 - 3 + i * .062 + .2, .13, RP() * .5, .2) for i in range(48, 74)]; put(fx, stone(), dl, .85, .1, .5); put(fx, thunk(120), dl, .5, .1, .4); put(fx, boom(3.4, 30, .2), dl + .03, .6, 0, .7); put(mus, glass(76, 3.4), dl + .1, .14, .1, .8)
# attention
y1, i0, tr = c('y1'), c('y1', 'introducing'), c('y1', 'transformer'); put(fx, paper(.6), y1 - .4, .30, 0, .2); put(fx, pen(1.2), c('y1', 'attention'), .30, 0, .1); W(i0 - .5, .28, 0, d=1.1, a=300, b=3600, pk=.6); [put(mus, glass([70, 72, 74, 77, 79, 82, 84][(i * 3) % 7], 1.6), i0 + .5 + i * .11, .055, RP(), .6) for i in range(21)]; put(fx, boom(3, 32, .3), tr, .6, 0, .5); [put(mus, glass(n, 3), tr + i * .06, .13, 0, .7) for i, n in enumerate([70, 77, 82])]
# base, cubes, move
y2, fd = c('y2'), c('y2', 'foundation'); put(fx, whoosh(.9, 1600, 120, .9), y2 - .65, .22); put(fx, boom(3.6, 27, 1), y2 + .25, 1.0, 0, .6); put(fx, thunk(60), y2 + .25, .9, 0, .5); [put(fx, thunk(150 + 60 * R.random()), fd + R.random() * 3, .11, RP(), .3) for _ in range(46)]
ks = [c('z1', 'gpt-1'), c('z1', 'gpt-2'), c('z1', 'gpt-3')]; put(fx, thunk(190), ks[0], .42, .4, .3); put(fx, thunk(120), ks[1] + .1, .62, .2, .4); W(ks[2] + .3, .34, 0, d=1.6, a=120, b=2200, pk=.6); put(fx, boom(4, 26, 1), ks[2] + .4, 1.05, -.3, .7); put(fx, thunk(52), ks[2] + .4, .9, -.3, .5)
z2, f_ = c('z2'), c('z2', 'founded'); put(fx, thunk(80), z2 + .5, .5, .4, .4); [put(fx, thunk(150 + 20 * (i % 2)), f_ - .3 + i * .21, .09, .5 - i * .024, .3) for i in range(40)]; put(fx, room(Z['move'][1] - Z['move'][0], 200, 900), Z['move'][0], .10)
# final: the old question is typed, sent, and the phones light up
z3, no, la, br, en = c('z3'), c('z3', 'november'), c('z3', 'launched'), c('z3', 'bringing'), ce('z3'); [put(fx, key(), no + i * .1, .26 * R.uniform(.7, 1), .1, .15) for i in range(19)]; put(fx, whoosh(.45, 500, 3800, .7), la - .1, .30, .1, .3); put(fx, blip(1174, .14), la + .1, .24, .1, .5); W(br + 1.4, .30, 0, d=3.4, a=120, b=2600, pk=.6); [put(mus, glass(R.choice([74, 77, 81, 86, 89]), 2.4), br + .2 + 4.6 * (i / 60) ** .7, .05, R.uniform(-.9, .9), .8) for i in range(60)]; [put(fx, blip(R.choice([988, 1174, 1318]), .05), br + 4.8 * (i / 80) ** .6, .035, R.uniform(-.9, .9), .4) for i in range(80)]; put(fx, boom(5, 26, .4), en + .5, .9, 0, .9); [put(mus, glass(n, 4.5), en + .6 + i * .12, .14, 0, .9) for i, n in enumerate([62, 69, 74, 77])]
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
