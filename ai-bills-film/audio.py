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
# ================= score. scene: (chord, gain, cutoff, reverb) (arp notes, step, gain, cutoff, rise) (pulse note, step, gain)
M = {
 'cold':     ([26, 38], .5, 420, .3), 'towers': ([38, 45, 50, 57, 62], .4, 1500, .35), 'bill': ([26, 33, 38, 41], .55, 620, .3), 'zoomout': ([31, 43, 50, 55, 58], .4, 1200, .3),
 'iceberg':  ([36, 48, 55, 60, 63], .42, 1300, .5), 'meter': ([38, 45, 53], .4, 900, .3), 'crowd': ([34, 41, 46, 53], .45, 1000, .3), 'hall': ([29, 41, 48, 53, 56], .46, 1100, .5), 'desk': ([41, 53, 57, 60, 64], .34, 1700, .4),
 'tank':     ([36, 48, 55, 60, 64, 67], .32, 1900, .35), 'tag': ([33, 45, 52, 57, 60], .4, 1300, .45), 'quote': ([38, 45, 53, 60], .4, 1200, .4), 'pressure': ([26, 38, 44, 50], .48, 800, .25),
 'chips':    ([31, 43, 50, 53, 58], .42, 1300, .35), 'roulette': ([36, 43, 51, 55, 60], .4, 1400, .4), 'runway': ([34, 46, 53, 58, 62, 65], .4, 1900, .45), 'bubble': ([41, 53, 60, 64, 69, 72], .36, 2600, .6), 'breaker': ([26, 27, 38], .55, 500, .3),
 'cheaper':  ([36, 48, 55, 60, 64, 71], .34, 2400, .4), 'bridge': ([34, 46, 53, 57, 62], .45, 1700, .5), 'history': ([41, 48, 53, 57, 60, 65], .5, 2000, .6), 'final': ([26, 38, 45, 50], .5, 700, .5)}
AR = {'towers': ([62, 65, 69, 74, 69, 65], .22, .15, 2600, .6), 'zoomout': ([55, 58, 62, 67, 70, 67, 62, 58], .17, .15, 2400, .8), 'iceberg': ([72, 75, 79, 84], .42, .10, 4200, .1), 'meter': ([57, 62, 65, 62], .3, .14, 1900, .3), 'crowd': ([58, 62, 65, 70, 74, 70], .14, .17, 2600, 1.2), 'hall': ([60, 65, 68, 72, 68, 65], .25, .12, 2600, .3),
 'desk': ([69, 72, 76, 77, 76, 72], .32, .12, 3200, .2), 'tank': ([67, 72, 76, 79, 76, 72], .24, .12, 3600, .3), 'tag': ([69, 72, 76, 81], .38, .10, 3000, .3), 'quote': ([65, 69, 72], .33, .12, 2300, .4), 'pressure': ([50, 50, 56, 50], .2, .24, 1300, 1.6), 'chips': ([58, 62, 65, 69, 65, 62], .27, .14, 2400, .5),
 'roulette': ([63, 67, 72, 75, 72, 67], .18, .13, 2600, .4), 'runway': ([62, 65, 70, 74, 77, 74, 70, 65], .2, .16, 3000, .9), 'bubble': ([76, 81, 84, 88, 84, 81], .3, .09, 5000, .3), 'cheaper': ([72, 76, 79, 83, 86, 83, 79, 76], .16, .12, 4600, .4), 'bridge': ([62, 65, 69, 74, 69, 65], .25, .15, 2800, .9), 'history': ([65, 69, 72, 77, 81, 77, 72, 69], .2, .16, 3400, .8)}
PU = {'towers': (38, .44, .24), 'bill': (26, .66, .3), 'zoomout': (31, .34, .26), 'meter': (38, .6, .22), 'crowd': (34, .28, .28), 'hall': (29, .5, .26), 'tank': (36, .48, .18), 'quote': (38, .66, .2), 'pressure': (26, .4, .34), 'chips': (31, .54, .24), 'roulette': (36, .36, .22), 'runway': (34, .4, .26), 'cheaper': (36, .32, .2), 'bridge': (34, .5, .24), 'history': (29, .4, .26)}
pop = ce('n3') - .12
for s, (ch, g, cut, rv) in M.items():
    b, e = Z[s]; d = e - b + .8
    if s == 'bubble': d = pop - b + .05
    if s == 'final': d = DUR - b
    if s == 'roulette': d = c('i3') - b + .4
    put(mus, pad(ch, d, cut, .7 if s not in ('history', 'crowd') else .3, .9, .2), b - .05, g, 0, rv)
for s, (ns, st, g, cut, up) in AR.items(): b, e = Z[s]; e = min(e, pop) if s == 'bubble' else c('i3') - .3 if s == 'roulette' else e; ostinato(b + .3, e - .1, ns, st, g, cut, up)
for s, (n, st, g) in PU.items(): b, e = Z[s]; e = c('i3') - .3 if s == 'roulette' else e; pulse(b + .1, e - .1, n, st, g)
for s, n in (('towers', 26), ('zoomout', 31), ('tank', 36), ('chips', 31), ('bridge', 34), ('history', 41)): put(mus, horn(n, 2.4, .8), Z[s][0], .3, 0, .4)
# ================= effects
W = lambda t, g=.4, p=0, **k: put(fx, whoosh(**k), t - k.get('d', .5) * k.get('pk', .6), g, p, .25)
for s, (b, e) in Z.items():
    if s not in ('cold', 'breaker'): W(b + .15, .34, 0, d=.7, a=180, b=3800)
tk = lambda t, g=.2, p=0: put(fx, tick(), t, g, p)
put(fx, printer(2.0), .35, .3, .1, .2); put(fx, boom(2.6, 34, .4), .1, .6, 0, .4)
f_ = c('t1', 'fastest'); put(fx, boom(2.2, 40, .6), f_ - .9, .5, 0, .4); put(fx, riser(1.8, 120, 4000), f_ + 1.0, .24); put(fx, boom(2.8, 34, 1.), f_ + 2.9, .75, 0, .5)
for i, w in enumerate([('t2', 'technologies'), ('t2', 'powerful'), ('t2', 'increasingly'), ('t2', 'systems')]): put(fx, blip([523, 659, 784, 988][i], .09), c(*w), .16, .3, .5); W(c(*w), .16, .3, d=.4, a=300, b=2400)
b = Z['bill'][0]; ex = c('b2', 'extremely'); put(fx, printer(ex - b - .8), b + .3, .17, -.1, .15); put(fx, thunk(58), ex + .13, 1.1, 0, .5); put(fx, boom(3.0, 32, 1.4), ex + .13, .9, 0, .5); put(fx, paper(.5), ex + .16, .3, 0, .2)
put(fx, whoosh(8.5, 120, 1500, .5), Z['zoomout'][0] + .8, .22, 0, .4); put(fx, data(4, 34), c('d1', 'thousands'), .06)
for i in range(24): put(fx, blip(420 + 25 * i, .03), c('d3', 'highly') - .1 + i * .035, .05, R.uniform(-.7, .7), .3)
put(fx, hum(3.4, 50), c('d4'), .13); 
for i in range(3): put(fx, glass(76 + i * 4, 1.6), c('c1', 'cost') - .3 + i * .55, .12, -.4 + .4 * i, .6)
W(c('c2', 'those') + .5, .5, 0, d=2.6, a=90, b=900, pk=.5); put(fx, water(3.2), c('c2', 'those') - .2, .16, 0, .5); put(fx, boom(3.4, 28, .3), c('c2', 'only'), .6, 0, .6)
for k, w in enumerate(('u2', 'u3', 'u4')): h = c(w) + .95; W(c(w) + .2, .26, .5, d=.5); put(fx, clack(), h + .1, .5, 0, .3); put(fx, coin(84 + 2 * k), h + .14, .13, 0, .4)
u5 = c('u5'); 
for i in range(48): tk(u5 + 1.9 * (i / 48) ** .6, .16, R.uniform(-.3, .3))
e0, en = c('m1', 'expenses'), c('m1', 'enormous'); put(fx, riser(en - e0 + .3, 90, 6000), e0 - .3, .34); put(fx, boom(3.0, 30, 1.2), en, .9, 0, .5)
for i in range(70): t = c('m1', 'millions') + i * .045; put(fx, coin(R.integers(84, 98)), t, .022, R.uniform(-.8, .8), .2)
b, e = Z['hall']; put(fx, hum(e - b, 60), b, .09); put(fx, filt(nz(e - b), 'bandpass', [180, 900]) * .5, b, .10); put(fx, hiss(1.6), c('e2', 'cooling'), .13, 0, .4); put(fx, thunk(70), c('e2', 'maintenance'), .4, -.3, .4); put(fx, thunk(52), c('e2', 'eventual') + .4, .6, -.3, .4); put(fx, thunk(80), c('e2', 'replacement') + .5, .6, -.3, .4)
for i, (q, w) in enumerate([(c('e3', 'pay') - .1, c('e3', 'salaries')), (c('e4'), c('e4', 'hardware')), (c('e5', 'continuously') - .1, c('e5', 'research'))]): put(fx, thunk([110, 75, 120][i]), q + .1, .5, -.4 + .4 * i, .3); put(fx, paper(), q + .1, .2); put(fx, pen(.65), w + .1, .17, -.4 + .4 * i)
for i, w in enumerate([('w2', 'subscriptions'), ('w3', 'business'), ('w4', 'api'), ('w5', 'licensing')]): put(fx, clack(), c(*w), .4, -.5 + .33 * i, .3)
put(fx, water(c('w6') - c('w2', 'subscriptions') + 3), c('w2', 'subscriptions'), .10); ls = c('w7', 'lose'); put(fx, thunk(48), ls - .3, .8, 0, .4); put(fx, water(ce('w7') - ls + 1.4), ls - .2, .24, 0, .3); op = c('w7', 'operating'); put(fx, blip(660, .1), op + .2, .16, .4, .4); put(fx, blip(330, .16), op + .8, .22, .4, .4); put(fx, boom(2.4, 34, .8), op + 1.45, .7, .2, .4)
fr = c('f1', 'free')
for x in (0, .09, .22, .31): tk(fr + x, .3)
put(fx, hum(4.5, 100), fr, .06); put(fx, pen(.7), c('f1', 'extremely'), .16, .4); W(c('f2', 'offer') + .5, .32, .4, d=1.5, a=120, b=1700, pk=.5); put(fx, glass(81), c('f2', 'attract'), .14, .4, .6); W(c('f2', 'every') + .1, .32, -.4, d=1.4, a=120, b=1700, pk=.5); st = c('f2', 'still'); W(st + .2, .3, 0, d=.7, a=400, b=3000); put(fx, thunk(60), st + .6, .7, 0, .4); put(fx, hum(2.6, 75), st + .5, .09); put(fx, pen(.6), st + .75, .16, -.4)
b = c('s1')
for i in range(19): tk(b - .2 + 3.2 * i / 19, .14, -.4 + .04 * i)
co, mo = c('s2', 'consume'), c('s2', 'monthly'); put(fx, riser(mo + 1.4 - co, 90, 3000), co - .2, .26); put(fx, glitch(.3), co + (mo + 1.6 - co) * .53, .16, .3); put(fx, boom(2.2, 38, 1.), co + (mo + 1.6 - co) * .53, .7, .2, .4); put(fx, pen(.6), mo, .15, .5)
for i, w in enumerate([('p1', 'video'), ('p2', 'complex'), ('p3', 'autonomous')]): put(fx, thunk(80 - 10 * i), c(*w), .5 + .1 * i, -.3, .4); put(fx, hiss(1.0 + .5 * i), c(*w) + .1, .08 + .03 * i, -.2, .3)
pr = c('p4', 'pressure'); b = c('p4'); put(fx, hum(pr - b + 1.4, 42), b, .2); put(fx, riser(pr - b, 80, 5000), b, .3); put(fx, hiss(2.2), pr - .2, .2, -.3, .4); put(fx, glass(96, .5), pr + .06, .3, .3, .5); put(fx, filt(nz(.4), 'highpass', 3000) * np.exp(-T(.4) / .05), pr + .05, .5, .3, .4); put(fx, boom(2.6, 34, 1.), pr + .05, .8, 0, .5)
put(fx, coin(79), c('i1', 'enormous'), .2, 0, .5)
for i, (w, n) in enumerate([('venture', 15), ('technology', 20), ('other', 9)]):
    for j in range(n): put(fx, chipclack(), c('i1', w) - .55 + 1.3 * (1 - (1 - j / n) ** (1 / 3)), .22, -.5 + .5 * i, .2)
    W(ce('i1') - .4 + .16 * i, .3, -.5 + .5 * i, d=1.0, a=200, b=1500)
# roulette ball: rolling, then hops, then nothing
b0, i3 = Z['roulette'][0], c('i3'); d = i3 + .2 - b0; t = T(d); roll = filt(nz(d), 'bandpass', [900, 3800]) * (.55 + .45 * np.sin(2 * np.pi * np.cumsum(7.5 - 4.5 * t / d) / SR)) * np.minimum(1, t / .4); put(fx, np.stack([roll * (.6 + .4 * np.sin(2 * np.pi * .9 * t)), roll * (.6 - .4 * np.sin(2 * np.pi * .9 * t))], 1), b0, .13)
for x, g in ((-.1, .5), (.65, .45), (1.25, .38), (1.95, .3)): put(fx, chipclack(), i3 + x, g * 1.4, .1, .5); put(fx, thunk(210), i3 + x, g * .5, .1, .5)
fv, cv = c('r1', 'forever'), c('r2', 'cover'); b, e = Z['runway']; t = T(e - b); put(fx, filt(nz(e - b), 'bandpass', [120, 700]) * (.4 + .6 * (t / t[-1]) ** 1.5) * np.clip((t[-1] - t) / .8, 0, 1), b, .22)
for i in range(30): tk(fv - .4 + i * .1, .1, -.8 + i * .05)
put(fx, whoosh(2.6, 150, 5200, .4), cv - .3, .42, .3, .4); put(fx, boom(2.6, 40, .4), cv, .5, 0, .4)
W(c('n1', 'raised'), .3, 0, d=2.2, a=300, b=5200, pk=.7)
for i, n in enumerate([81, 84, 88, 93]): put(mus, glass(n), c('n1', 'bubble') + i * .15, .1, (-1) ** i * .5, .8)
put(fx, riser(pop - c('n3'), 300, 9000), c('n3'), .3); t = T(.3); put(fx, np.sin(2 * np.pi * np.cumsum(500 + 2600 * np.exp(-t / .02)) / SR) * np.exp(-t / .03) + filt(nz(.3), 'highpass', 2500) * np.exp(-t / .02), pop, .9, 0, .8); t = T(1.3); put(fx, np.sin(2 * np.pi * np.cumsum(880 * 2 ** (-2.4 * t / 1.3)) / SR) * np.exp(-t / .8) * .5, pop + .02, .12, 0, .5); put(fx, boom(2.8, 30, .5), pop + 1.2, .7, 0, .6)
b = Z['breaker'][0]; put(fx, hum(c('x5', 'shut') - b + .1, 50), b, .13); cu = [c('x1', 'increase'), c('x2', 'introduce'), c('x3', 'restrict'), c('x4', 'reduce'), c('x5', 'shut')]
for i, x in enumerate(cu): put(fx, thunk(88 - 9 * i), x + .06, .9 + .05 * i, 0, .45); put(fx, clack(), x + .05, .7, 0, .3); W(x - .35, .14, .1, d=.8, a=150, b=1200)
t = T(1.8); put(fx, np.sin(2 * np.pi * np.cumsum(100 * np.exp(-t / .5)) / SR) * np.exp(-t / .6), cu[4] + .08, .5, 0, .5); put(fx, boom(3.0, 28, .8), cu[4] + .08, .9, 0, .6)
ch = c('h1', 'cheaper'); d = ch + .8 - c('h1'); t = T(d); put(fx, filt(nz(d), 'bandpass', [500, 2600]) * np.sin(np.pi * t / d) * (.6 + .4 * np.sin(2 * np.pi * np.cumsum(3 + 11 * t / d) / SR)), c('h1') + .9, .13); put(fx, coin(91), ch + 1.65, .22, .4, .5); put(fx, glass(84), ch + 1.65, .16, .4, .6)
for i, x in enumerate((c('h2'), c('h3'), c('h4', 'optimized'))): put(fx, thunk(120), x, .4, -.4 + .4 * i, .3); put(fx, blip([523, 659, 784][i], .1), x + .1, .16, -.4 + .4 * i, .5)
W(c('h5', 'reduce') - .3, .26, 0, d=1.0); put(fx, coin(86), c('h5', 'improve') + .4, .16, .3, .5)
te, bu, fs, md = c('g1', 'technological'), c('g2', 'build'), c('g2', 'financially'), c('g2', 'model'); g0 = c('g1') + .2
for i in range(11): put(fx, thunk(100), g0 + (te + 2.4 - g0) * (i / 11 * .82 + .13), .22, -.8 + .07 * i, .3); put(fx, thunk(110), bu - .7 + (fs + 2.4 - bu) * (i / 11 * .82 + .13), .22, .8 - .07 * i, .3)
put(mus, glass(74, 3), fs + .9, .2, 0, .8); W(md + .6, .24, 0, d=1.8, a=120, b=900, pk=.5)
for i in range(5): x = c('z1') - .3 + i * 1.02; put(fx, thunk(66), x + .1, .45, -.3 + .15 * i, .4); put(mus, glass([65, 69, 72, 77, 81][i], 2.6), x + .1, .15, -.4 + .2 * i, .8); put(fx, hum(1.0, 100), x, .05)
b, z3 = Z['final'][0], c('z3'); put(fx, printer(c('z2', 'escape') + .2 - b), b + .2, .15, .1, .15); put(fx, thunk(56), c('z2', 'escape') + .35, .6, 0, .4)
for w in ('Someone', 'has', 'to', 'pay', 'the', 'bills'): put(fx, clack(), c('z3', w) + .1, .16, 0, .15)
put(fx, boom(3.6, 28, .5), ce('z3') + .25, .9, 0, .7); put(mus, glass(62, 4), ce('z3') + .3, .2, 0, .9); put(fx, paper(.8), z3 + 2.9, .2)
for k in range(4): put(fx, blip(1320, .03), z3 + 2.9 + k * .9, .1, 0, .4)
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
