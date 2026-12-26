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
M = {'safe': ([41, 48, 53, 57, 60], .42, 1300, .5), 'moved': ([38, 45, 50, 53], .42, 900, .4), 'quarter': ([36, 43, 48, 51, 55], .34, 1500, .35), 'heat': ([34, 41, 46, 50], .40, 1100, .35), 'text': ([38, 45, 50, 53, 57], .32, 1700, .25), 'quiet': ([33, 40, 45, 48, 55], .38, 1000, .5), 'support': ([36, 43, 48, 51, 58], .44, 900, .55), 'record': ([31, 38, 43, 46, 53], .44, 800, .5), 'women': ([34, 41, 46, 49, 53], .32, 1500, .3),
     'manila': ([39, 46, 51, 54, 58], .42, 1300, .5), 'boxes': ([33, 40, 45, 48, 52], .46, 900, .5), 'boss': ([38, 45, 50, 54], .28, 1700, .2), 'report': ([36, 43, 48, 51], .40, 1000, .4), 'regret': ([34, 41, 46, 49, 53], .32, 1400, .3), 'board': ([41, 48, 53, 57], .34, 1500, .4), 'leave': ([38, 45, 50, 53, 60], .48, 900, .65), 'lights': ([33, 40, 45, 52, 55, 60], .52, 1000, .8)}
AR = {'safe': ([65, 69, 72, 77, 72, 69], .42, .10, 2300, .2), 'quarter': ([63, 67, 70, 75, 70, 67], .22, .11, 2800, .5), 'text': ([62, 65, 69, 74, 69, 65], .2, .12, 3000, .7), 'quiet': ([69, 72, 76, 79, 76, 72], .36, .08, 2200, 0), 'support': ([63, 67, 70, 74, 70, 67], .27, .09, 2400, .4), 'women': ([61, 65, 70, 73, 70, 65], .24, .10, 2700, .2), 'manila': ([63, 66, 70, 75, 78, 75], .24, .11, 2800, .5), 'boss': ([62, 66, 69, 74, 69, 66], .2, .11, 3000, 0), 'regret': ([61, 65, 70, 73, 70, 65], .22, .10, 2800, .3), 'board': ([65, 69, 72, 77, 81, 77], .28, .10, 2600, .3), 'leave': ([69, 74, 77, 81, 77, 74], .5, .08, 2000, 0), 'lights': ([69, 72, 76, 79, 76, 72], .56, .08, 2000, 0)}
PU = {'moved': (38, .5, .28), 'quarter': (36, .5, .22), 'heat': (34, .5, .28), 'text': (38, .4, .22), 'quiet': (33, .72, .16), 'support': (36, .54, .24), 'record': (31, .62, .24), 'women': (34, .52, .20), 'manila': (39, .48, .22), 'boxes': (33, .62, .28), 'boss': (38, .4, .20), 'report': (36, .6, .22), 'regret': (34, .44, .20), 'board': (41, .56, .18)}
for s, (ch, g, cut, rv) in M.items(): b, e = Z[s]; put(mus, pad(ch, (DUR if s == 'lights' else e) - b + .7, cut, 1.6 if s in ('safe', 'lights') else .5, 3.4 if s == 'lights' else .8, .2), max(0, b - .1), g, 0, rv)
for s, (ns, st, g, cut, up) in AR.items(): b, e = Z[s]; ostinato(b + .3, e - (3.5 if s == 'lights' else .1), ns, st, g, cut, up)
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
def key(): t = T(.07); return filt(nz(.07), 'bandpass', [1400, 5200]) * np.exp(-t / .006) * 1.4 + .5 * np.sin(2 * np.pi * 260 * t) * np.exp(-t / .012)
def typing(t0, t1, g=.10, p=0, rate=8.5): 
    x = t0
    while x < t1: put(fx, key(), x, g * R.uniform(.6, 1), p + R.uniform(-.1, .1), .12); x += R.choice([.08, .11, .14, .2]) * 8.5 / rate
def click(t0, g=.3, p=0): put(fx, tick(2300, .004), t0, g, p, .1); put(fx, tick(1700, .004), t0 + .07, g * .7, p, .1)
def off_(t0, g=.35, p=0): put(fx, thunk(85), t0, g, p, .5); put(fx, lamp(), t0, g * .8, p, .3)
def ring(t0, g=.12, p=0): t = T(.8); put(fx, (np.sin(2 * np.pi * 440 * t) + np.sin(2 * np.pi * 480 * t)) * (np.sin(2 * np.pi * 20 * t) > -.2) * np.minimum(1, t / .02) * np.clip((.8 - t) / .05, 0, 1), t0, g, p, .3)
for q in _c[1:-1]: # cuts that move are heard
    if q[2] in ('whip', 'whipup', 'zoom'): W(q[1] + q[3] * .5, .30, 0, d=.5, a=300, b=5000, pk=.55)
mi, bu, of = c('a1', 'mine') - .42, c('a1', 'building') - .32, c('a1', 'office') - .34; typing(.3, mi, .09); tt = T(mi); put(fx, filt(nz(mi), 'bandpass', [200, 1400]) * np.minimum(1, tt / 1.2) * .6, 0, .05); put(fx, boom(2.0, 34, .8), mi, .6, 0, .5); [put(fx, clang(R.uniform(900, 1300)), mi + .1 + i * .42, .09, R.uniform(-.5, .5), .7) for i in range(2)]; put(fx, filt(nz(bu - mi), 'bandpass', [50, 260]), mi, .3, 0, .4); tt = T(of - bu); put(fx, filt(nz(of - bu), 'bandpass', [300, 1800]) * (.6 + .4 * np.sin(2 * np.pi * 1.1 * tt)), bu, .20, 0, .1); put(fx, clang(420), bu + .1, .14, .3, .6); put(fx, thunk(120), of, .25, 0, .3); typing(of + .1, 9.3, .09); click(10.6, .16)
ri, mv = c('b1', 'risk') - .1, c('b1', 'moved') - .05; put(fx, blip(740, .12), 11.9, .22, -.5, .4); [(put(fx, whoosh(.4, 400, 2400, .6), x + .2, .2, p), put(fx, thunk(110), x + .38, .42, p, .3), put(fx, blip(740, .12), x + .4, .20, p, .4)) for x, p in ((ri, 0), (mv, .5))]; put(fx, boom(2.6, 33, .5), mv + .4, .6, .2, .5)
b2, tha, tc = c('b2'), c('b2', 'that'), c('b2', 'touch'); [put(fx, pop_(340 + 220 * R.random()), b2 - .3 + i * .017, .07, R.uniform(-.8, .8), .2) for i in range(48)]; [put(mus, glass(R.choice([75, 79, 82, 87]), 1.6), tha - .1 + i * (tc - tha) / 15, .07, R.uniform(-.8, .8), .5) for i in range(15)]; put(fx, boom(2.4, 36, .3), tc, .45, 0, .4)
pe, ofi = c('b2', 'people'), c('b2', 'office'); [put(fx, pop_(300 + 40 * i), 20.25 + i * .1, .18, -.5 + i * .25, .2) for i in range(5)]; put(fx, riser(ofi + .35 - pe, 120, 3200), pe - .15, .34, .5); put(fx, boom(3, 30, .6), ofi + .3, .7, .3, .5)
typing(24.8, 27.2, .13, 0, 16); T4 = [c('c1', w) for w in ('Emails', 'Forms', 'Tables', 'Reports')]; [(put(fx, paper(.3), x - .2, .34, p, .15), put(fx, thunk(150), x + .1, .32, p, .2), typing(x + .15, x + .7, .10, p, 14)) for x, p in zip(T4, (-.6, -.2, .2, .6))]; ma, re, wr = c('c1', 'machine'), c('c1', 'read'), c('c1', 'write'); W(ma - .3, .28, -.2, d=1.0, a=200, b=2600); put(fx, data(wr - ma + .8, 22), ma, .06, 0, .2); put(fx, riser(wr - re + .5, 300, 3200), re - .4, .16); put(fx, pop_(300), wr - .2, .28, .5, .2); typing(wr, 35.7, .12, .5, 16)
Tq = [c('d2', 'answers'), c('d2', 'fills'), c('d2', 'picks')]; put(fx, pop_(320), c('d1') - .3, .2, -.5, .2); [put(fx, wood(380), c('d1') - .05 + i * .12, .16, -.5, .2) for i in range(3)]; put(fx, pop_(240), Tq[0] - .7, .2, .5, .2); [(put(fx, swish(.7), x, .16, 0, .3), put(fx, wood(300 - 20 * i), x + .68, .24, .5, .3), put(mus, glass(76 - i * 3, 2.2), x + .7, .11, .4, .6)) for i, x in enumerate(Tq)]; ring(c('d2', 'phone') - .1, .07, .4)
nt, ca, fv = c('d3', 'nine'), c('d3', 'came'), c('d3', 'five'); tt = T(nt + 1.5 - 46.5); put(fx, filt(nz(len(tt) / SR), 'bandpass', [300, 1900]) * (.5 + .5 * np.sin(2 * np.pi * 3.3 * tt + 2 * np.sin(1.9 * tt))) * np.clip((tt[-1] - tt) / 1.2, 0, 1), 46.5, .10, 0, .3); [ring(46.8 + i * 1.1, .035, R.uniform(-.7, .7)) for i in range(3)]; W(nt + .3, .26, 0, d=1.6, a=140, b=1800, pk=.5); [off_(ca - .15 + i / 40 * (fv - ca + .1), .13, R.uniform(-.7, .7)) for i in range(40)]; put(fx, boom(3, 29, .4), fv + .2, .6, 0, .5)
e1, rc, ty, cl, mo, to, ai = c('e1'), c('e2', 'record'), c('e2', 'type'), c('e2', 'click'), c('e2', 'mouse'), c('e2', 'To'), c('e2', 'AI'); typing(57.9, ty - .6, .10, 0); typing(ty - .6, cl, .20, 0, 9); [put(fx, blip(1100, .05), rc + i * .9, .13, .3, .3) for i in range(4)]; [click(x, .42, .1) for x in (cl + .45, mo + .1, mo + .6)]; put(fx, filt(nz(1.6), 'bandpass', [900, 3600]) * np.sin(np.pi * T(1.6) / 1.6) * (.5 + .5 * np.sin(2 * np.pi * 3 * T(1.6))), cl + .5, .06); put(fx, riser(ai - to + .6, 160, 3600), to - .1, .22, -.3); put(mus, glass(74, 3), ai + .2, .18, -.4, .7); put(mus, glass(81, 3), ai + .35, .13, -.4, .7); typing(ai + .5, 72.0, .09, .4); typing(ai + .9, 72.0, .07, -.4)
f1, eq, al, th = c('f1'), c('f1', 'equally'), c('f2', 'almost'), c('f2', 'thirty'); [put(fx, pop_(320 + 200 * R.random()), f1 - .35 + R.random() * .55, .06, R.uniform(-.8, .8), .2) for i in range(50)]; W(eq, .3, 0, d=1.0, a=180, b=2400, pk=.5); [put(fx, thunk(140 - 14 * j), al - .05 + j * .3, .42, -.5, .4) for j in range(3)]; [put(mus, glass(73 - 3 * j, 2), al + j * .3, .12, -.5, .6) for j in range(3)]; put(fx, thunk(140), th - .6, .42, .5, .4); put(mus, glass(73, 2), th - .55, .12, .5, .6)
f3, tw, cc, fr, on1 = c('f3'), c('f3', 'two'), c('f3', 'call'), c('f3', 'foreign'), c('f3', 'one'); tt = T(12.8); put(fx, filt(nz(12.8), 'bandpass', [120, 700]) * (.6 + .4 * np.sin(2 * np.pi * .16 * tt)) * np.sin(np.pi * tt / 12.8) ** .4, 85.6, .10, 0, .2); [put(fx, wood(150 + 6 * i), f3 - .1 + i * .055, .10, -.8 + i * .08, .2) for i in range(20)]; [put(fx, lamp(), tw - .2 + i * .04, .14, -.8 + i * .08, .2) for i in range(20)]; [ring(cc + i * .55, .05, -.6 + i * .3) for i in range(4)]; [put(fx, blip(R.choice([1200, 1500, 1800]), .03), fr - .2 + i * .09, .09, -.6 + i * .15, .5) for i in range(9)]; [off_(on1 - .1 + i * .11, .26, -.8 + i * .17) for i in range(10)]; put(fx, boom(3, 30, .4), c('f3', 'risk'), .5, 0, .5)
g1, ai2, jb, tt2, fi = c('g1'), c('g1', 'AI'), c('g1', 'job'), c('g1', 'That'), c('g1', 'five'); put(fx, wood(130), g1 - .2, .45, 0, .3); put(fx, paper(.4), g1 + .2, .18, 0, .2); [put(fx, wood(R.uniform(110, 210)), ai2 + (jb - ai2) * R.random(), .10, R.uniform(-.8, .8), .4) for i in range(70)]; put(fx, riser(jb - ai2, 110, 2000), ai2, .22); put(fx, boom(3.2, 29, .7), jb + .1, .75, 0, .5); put(fx, roll(1.0, 100, 600), tt2 - .1, .3, 0, .4); put(fx, boom(2.6, 33, .4), fi, .5, 0, .5)
bo, be, bf = c('h1', 'boss'), c('h1', 'believes'), c('h1', 'before'); [put(fx, paper(.15), 110.2 + i * .22, .12, .2, .1) for i in range(9)]; put(fx, pop_(260), bo - .25, .28, -.5, .2); put(fx, pop_(480), be - .1, .22, -.4, .2); [put(fx, thunk(150), be - .2 + i * .14, .14, .3 + .1 * i, .2) for i in range(6)]; put(fx, whoosh(.5, 1800, 300, .8), be + .55, .2, .2); put(fx, thunk(75), be + .72, .6, .2, .3); [put(fx, blip(880, .04), bf - .2 + i * .25, .12, .2, .3) for i in range(6)]; [put(fx, paper(.12), bf - .3 + i * .085, .16, .4, .1) for i in range(17)]
h2, go, so, ex, us, pd = c('h2'), c('h2', 'government'), c('h2', 'sources'), c('h2', 'not'), c('h2', 'used'), c('h2', 'paid'); put(fx, paper(.6), h2 - .3, .4, 0, .2); put(fx, thunk(70), go, .8, .1, .4); [put(fx, paper(.2), c('h2', 'sold') - .1 + i * .12, .22, .5, .1) for i in range(12)]; put(fx, paper(.6), so - .4, .4, .3, .2); [put(fx, tick(2000, .008), so + .1 + i * .11, .2, .4, .2) for i in range(6)]; [(put(fx, pen(.3), ex - .1 + d, .34, .4, .1), put(fx, thunk(100), ex + d, .3, .4, .4)) for d in (0, .25, .5)]; put(fx, pop_(240), us - .05, .32, -.5, .3); put(fx, glitch(.2), us, .08, -.5, .2); [put(fx, paper(.22), pd - .1 + i * .10, .34, .1, .2) for i in range(7)]; put(fx, coin(86), pd + .5, .14, .1, .4)
h3, ct, ai3, sa, wr2 = c('h3'), c('h3', 'cut'), c('h3', 'AI'), c('h3', 'said'), c('h3', 'wrong'); [put(fx, pop_(300 + 12 * i), h3 - .3 + i * .035, .12, R.uniform(-.7, .7), .2) for i in range(20)]; [put(fx, thunk(140), ct + R.random() * .9, .08, R.uniform(-.7, .7), .3) for i in range(24)]; [put(fx, pop_(480), ai3 - .2 + R.random() * .4, .09, R.uniform(-.7, .7), .2) for i in range(12)]; [put(fx, thunk(105), sa - .05 + i * .08, .28, R.uniform(-.7, .7), .3) for i in range(11)]; put(fx, boom(2.6, 32, .3), wr2 + .2, .45, 0, .4)
i1, dy, no, re2, mk = c('i1'), c('i1', 'dying'), c('i1', 'Not'), c('i1', 'Researchers'), c('i1', 'market'); chalk_ = lambda d: filt(nz(d), 'bandpass', [2200, 7500]) * (.45 + .55 * np.abs(np.sin(2 * np.pi * 6 * T(d) + 2 * np.sin(7 * T(d))))) * np.clip((d - T(d)) / .05, 0, 1); put(fx, chalk_(.8), i1 - .3, .22, -.3, .1); put(fx, chalk_(dy - i1), i1, .18, -.1, .1); put(fx, chalk_(.6), dy - .15, .26, .4, .1); put(fx, swish(.6), no, .2, .4, .2); put(fx, chalk_(mk + .3 - re2), re2, .16, .3, .1); put(mus, glass(77, 2.6), mk + .3, .16, .4, .6)
i2, som, lv, nb, cm = c('i2'), c('i2', 'Someone'), c('i2', 'leaves'), c('i2', 'nobody'), c('i2', 'comes'); typing(144.2, som, .07, -.4); typing(144.4, som, .06, .5); [put(fx, thunk(130 + 20 * (i % 2)), som + .05 + i * .37, .24 + .03 * i, .1 * i, .4) for i in range(5)]; off_(lv + .5, .5, 0); tt = T(152.0 - nb); put(fx, hum(152.4 - lv, 50), lv + .5, .06)
i3, thn, nx = c('i3'), c('i3', 'Then'), c('i3', 'next'); off_(i3 + .1, .6, -.3); off_(thn + .05, .6, .3); [off_(nx + .1 + 3.6 * (i / 87) ** .62, .20 if i > 4 else .4, R.uniform(-.8, .8)) for i in range(87)]; off_(158.6, .8, 0); put(fx, boom(4, 27, .3), 158.65, .7, 0, .8); put(mus, glass(69, 4), 158.7, .14, 0, .9)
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
