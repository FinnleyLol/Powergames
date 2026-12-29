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
# ================= score: warm and light, one tempo (100 beats a minute), a new colour for every chapter
RP = lambda: R.uniform(-.7, .7)
BT = .6; CH = [[41, 48, 53, 57, 60], [40, 48, 52, 55, 60], [38, 45, 50, 53, 57], [34, 46, 50, 53, 58]]; BS = [41, 36, 38, 34]
z = lambda s: Z[s]
def chords(b, e, g, cut, rv=.5, a=.35):
    k = int(b / (4 * BT)); t = k * 4 * BT
    while t < e: s0, s1 = max(b, t), min(e, t + 4 * BT); (s1 - s0 > .3) and put(mus, pad(CH[k % 4], s1 - s0 + .5, cut, a, .6, .15), s0, g, 0, rv); k += 1; t += 4 * BT
def plucks(b, e, g, step=.5, cut=2600, oc=12, pat=(0, 2, 4, 3, 1, 3, 4, 2)):
    k = int(np.ceil(b / (BT * step))); 
    while k * BT * step < e: t = k * BT * step; c_ = CH[int(t / (4 * BT) + 1e-6) % 4]; put(mus, pluck(c_[pat[k % len(pat)]] + oc, .22, cut), t, g * (1 if k % 4 == 0 else .68), .45 * (-1) ** k, .35); k += 1
def kick(): t = T(.35); return np.sin(2 * np.pi * np.cumsum(46 + 90 * np.exp(-t / .022)) / SR) * np.exp(-t / .11)
def snap(): t = T(.22); return filt(nz(.22), 'bandpass', [1300, 5200]) * np.exp(-t / .035) * .9 + .35 * np.sin(2 * np.pi * 190 * t) * np.exp(-t / .03)
def hat(): t = T(.06); return filt(nz(.06), 'highpass', 7500) * np.exp(-t / .012)
def bass(n, d): t = T(d); x = 2 * np.pi * f0(n) * t; return np.tanh(1.3 * (np.sin(x) + .35 * np.sin(2 * x))) * np.minimum(1, t / .008) * np.exp(-t / (d * .7)) * np.clip((d - t) / .03, 0, 1)
def beat(b, e, g=1., hats=True):
    k = int(np.ceil(b / (BT / 2) - 1e-6))
    while k * BT / 2 < e - .05:
        t = k * BT / 2; q = k % 8; c_ = int(t / (4 * BT) + 1e-6) % 4
        if q in (0, 3, 4): put(mus, kick(), t, .40 * g * (1 if q != 3 else .6)); put(mus, bass(BS[c_] - (0 if BS[c_] < 38 else 0), .34), t, .17 * g)
        if q in (2, 6): put(mus, snap(), t, .16 * g, .1, .25)
        if hats: put(mus, hat(), t, (.05 if k % 2 else .08) * g, .3)
        k += 1
def chip(n, d=.10): t = T(d); return np.sign(np.sin(2 * np.pi * f0(n) * t)) * np.exp(-t / (d * .6)) * .5
def box(n, d=2.0): t = T(d); f = f0(n); return (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 3.01 * t) * np.exp(-t / .12) + .2 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t / .05)) * np.exp(-t / .5) * np.minimum(1, t / .002)
g0 = ce('m3') + .25
chords(0, z('form')[0], .30, 1500); plucks(.3, z('kid')[0], .11); beat(z('venn')[0], z('form')[0], .9); plucks(z('kid')[0], z('form')[0], .13, .5, 3200, 24)
chords(z('form')[0], z('hill')[0], .24, 800, .6); plucks(z('form')[0], c('c3') - .1, .07, 1, 1500, 12, (0, 3, 1, 4))
put(mus, pad([41, 48, 53, 57, 64, 69], z('part')[0] - z('hill')[0] + .9, 2400, .5, .9, .2), z('hill')[0], .52, 0, .9); [put(mus, glass(n, 2.6), z('hill')[0] + .2 + i * .3, .09, RP(), .8) for i, n in enumerate([72, 77, 81, 84, 79, 77])]
chords(z('part')[0], z('me')[0], .30, 1500); beat(z('part')[0] + .2, z('me')[0], 1.0); plucks(z('part')[0], z('me')[0], .10, .5, 2600, 12)
chords(z('me')[0], z('game')[0], .36, 1100, .7, .8); [put(mus, glass(n, 2.6), z('me')[0] + .2 + i * .6, .09, RP(), .8) for i, n in enumerate([69, 72, 77, 76, 72, 69, 65])]
b, e = z('game'); k = 0
while b + .1 + k * .1 < e - .05: t = b + .1 + k * .1; c_ = CH[int(t / 1.2) % 4]; put(mus, chip(c_[(0, 2, 4, 2, 3, 4)[k % 6]] + 24), t, .075, .3 * (-1) ** k); (k % 6 == 0) and put(mus, chip(c_[0], .22), t, .13); (k % 6 == 3) and put(mus, hat(), t, .12); k += 1
chords(z('topics')[0], z('simple')[0], .30, 1700); beat(z('topics')[0], z('simple')[0], 1.0); plucks(z('topics')[0], z('simple')[0], .11, .5, 3000, 12)
chords(z('mic')[0], z('crt')[0], .28, 1300); beat(z('mic')[0], z('crt')[0], 1.05); plucks(z('lane')[0], z('crt')[0], .11, .5, 3200, 24)
chords(z('crt')[0], z('art')[0], .20, 900, .7, .6); [put(mus, box(n), z('crt')[0] + .15 + i * .3, .11, .3 * (-1) ** i, .6) for i, n in enumerate([84, 81, 77, 81, 84, 89, 88, 84, 81, 77, 76, 77, 81, 84, 86, 89])]
chords(z('art')[0], z('phone')[0], .34, 2200); beat(z('art')[0] + .2, z('phone')[0] - .1, 1.1); plucks(z('art')[0], z('phone')[0], .14, .5, 3600, 24); plucks(z('art')[0], z('phone')[0], .07, .25, 2600, 12)
put(mus, pad([41, 48, 53, 57, 60, 65, 69], DUR - g0 + .8, 2300, .25, 2.2, .1), g0 + .05, .62, 0, .8); [put(mus, glass(n, 3.6), g0 + .1 + i * .15, .12, RP(), .8) for i, n in enumerate([65, 69, 72, 77, 81, 84])]; put(mus, bass(29, 2.8), g0 + .05, .22)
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

def zip_(t0, g=.2, p=0, a=500, b=4200, d=.35): put(fx, whoosh(d, a, b, .7), t0 - d * .7, g, p, .25)
def purr(d): t = T(d); return np.sin(2 * np.pi * 165 * t) * (np.sin(2 * np.pi * 26 * t) > -.2) * np.minimum(1, t / .01) * np.clip((d - t) / .02, 0, 1) + .4 * filt(nz(d), 'bandpass', [120, 700]) * np.clip((d - t) / .02, 0, 1)
for q in _c[1:-1]:
    if q[2] == 'whip': W(q[1] + q[3] * .5, .34, 0, d=.5, a=300, b=5000, pk=.55)
# desk, venn
a1 = c('a1'); typing(0.05, 1.5, .09, .1); put(fx, room(3.2), 0, .06); put(fx, pop_(440), c('a1', 'finnley') - .2, .3, -.1, .3); [put(fx, tick(2100 + 90 * i, .004), c('a1', 'youtube') - .3 + i * .06, .12, -.3 + i * .08, .1) for i in range(8)]; W(2.4, .22, 0, d=.9, a=200, b=2600, pk=.7)
en_, au = c('a2', 'entertainment'), c('a2', 'autism'); W(c('a2') + .3, .16, -.4, d=.7, a=400, b=2400); W(c('a2') + .55, .16, .4, d=.7, a=400, b=2600); put(fx, pop_(300), en_ - .02, .34, -.4, .3); [put(fx, pop_(500 + 70 * i), en_ + .1 + i * .07, .16, -.4, .3) for i in range(5)]; [put(mus, glass(n, 1.8), au + i * .05, .10, .4, .6) for i, n in enumerate([72, 74, 76, 77, 79, 81, 84])]; put(fx, thunk(110), au + .60, .45, 0, .4); put(mus, glass(89, 2.4), au + .55, .16, 0, .8)
# kid, stars
v_ = c('b1', 'videos'); put(fx, birds(3.2), z('kid')[0], .05, .5, .2); put(fx, pen(.3), c('b1', '8') - .1, .3, .4, .1); W(v_, .16, 0, d=.8, a=250, b=2200); put(fx, blip(1320, .05), c('b1', 'created') + .1, .2, 0, .2); [put(fx, pop_(620 + 60 * (i % 4)), c('b1', 'social') + i * .11, .13, RP() * .5, .3) for i in range(9)]
d_ = c('b2', 'dream'); [put(mus, glass(n, 1.6), z('stars')[0] + .1 + i * .06, .045, RP(), .7) for i, n in enumerate([84, 88, 91, 89, 86, 93, 96, 91, 88, 84, 89, 93])]; put(fx, whoosh(.9, 1800, 6200, .5), d_ - .3, .10, .3, .6); put(mus, glass(81, 3), c('b2', 'career'), .16, .2, .8); W(c('b2', 'career') + .4, .14, .4, d=.6, a=5200, b=900, pk=.3)
# three jobs
K = [c('c1', 'firefighters'), c('c1', 'teachers'), c('c1', 'taxi')]; [put(fx, pop_(380 + 80 * i), K[i] - .12, .42, (-.5, 0, .5)[i], .3) for i in range(3)]; put(fx, filt(nz(.7), 'bandpass', [200, 1400]) * np.exp(-T(.7) / .3), K[0], .26, -.5, .2); t = T(.5); put(fx, np.sin(2 * np.pi * np.cumsum(660 + 200 * np.sign(np.sin(2 * np.pi * 4 * t))) / SR) * np.clip((.5 - t) / .1, 0, 1), K[0] + .05, .04, -.5, .4); put(fx, pen(.45), K[1] + .02, .42, 0, .2); [put(fx, (np.sin(2 * np.pi * 415 * T(.13)) + np.sin(2 * np.pi * 523 * T(.13))) * np.clip((.13 - T(.13)) / .02, 0, 1), K[2] + .05 + i * .18, .11, .5, .2) for i in (0, 1)]
# form, hill
k_, f_ = c('c2', 'knew'), c('c2', 'future'); [put(fx, tick(1500, .006) * .8 + pen(.05), k_ + i * .604, .30, -.1, .15) for i in range(int((f_ - k_) / .604) + 1)]; put(fx, wood(420), c('c3') + .28, .30, .2, .2); put(fx, room(5.4, 300, 1100), z('form')[0], .025); put(fx, tick(900, .01), c('c3', 'job'), .15); b, e = z('hill'); put(fx, wind(e - b + .5), b - .1, .16, 0, .2); put(fx, birds(2.6), b + .1, .07, -.5, .3)
# part, stamp
b, k_ = c('d1'), c('d1', 'content'); [put(fx, whoosh(.32, 500, 3600, .75), k_ + .2 + i * .10, .10, (-1) ** i * .6, .2) for i in range(16)]; put(fx, riser(1.4, 160, 3000), k_ - .1, .10, 0, .3); put(fx, boom(2.4, 40, .3), c('d1', 'big') + .4, .5, 0, .5)
n_, p_ = c('e1', 'call') + .1, c('e1', 'profession') + .02; put(fx, thunk(150), n_, .8, .2, .2); put(fx, paper(.3), n_ + .15, .15, .2); put(fx, pen(.3), c('e1', 'career') - .05, .7, .1, .1); put(fx, whoosh(.3, 1800, 300, .9), p_ - .28, .25); put(fx, thunk(80), p_, 1.3, 0, .4); put(fx, boom(2, 38, .6), p_, .8, 0, .4)
# cinema
b, e = z('cinema')[0], z('faces')[1]; put(fx, room(e - b, 120, 900), b, .05); put(fx, sum(np.pad(filt(nz(.02), 'highpass', 2500) * .3, (int(i * SR / 24), int((e - b) * SR) - int(i * SR / 24)))[:int((e - b) * SR)] for i in range(int((e - b) * 24) - 1)), b, .10, .6, .2); en_ = c('e2', 'entertain'); [put(fx, tick(700 + 900 * R.random(), .004), en_ + .05 * (i % 10) + .5 * R.random(), .16, RP(), .1) for i in range(46)]; [put(fx, filt(nz(.05), 'bandpass', [900, 3600]) * np.exp(-T(.05) / .010), c('e2', 'subscribers#2') + .35 + i * .031 + .02 * R.random(), .30 * R.uniform(.4, 1), RP(), .4) for i in range(42)]
# me, game
put(fx, blip(1320, .05), z('me')[0] + .3, .16, -.2, .2); w_ = c('f2'); put(fx, servo(.45, 500, 760), w_ - .15, .04, 0, .1); W(w_ + .3, .12, 0, d=.9, a=200, b=1800); mn = c('g1', 'money'); [(put(fx, chip(88, .07), mn + i * .16, .22, -.2), put(fx, chip(93, .22), mn + i * .16 + .06, .22, -.2)) for i in range(4)]; j_ = c('g1', 'but') + .32; t = T(.34); put(fx, np.sign(np.sin(2 * np.pi * np.cumsum(260 + 1500 * t) / SR)) * np.exp(-t / .2) * .4, j_, .24); put(fx, thunk(140), j_ + .86, .3); lo = c('g1', 'love') + .12; [put(fx, chip(n, .14), lo + i * .07, .24, 0, .2) for i, n in enumerate([77, 81, 84, 89, 93, 96])]
# topics, simple
b, e = z('topics'); [put(fx, whoosh(.5, 300, 2200, .6), b + .35 + i * .44, .16, (-1) ** i * .8, .2) for i in range(8)]; s_ = c('h2') + .3; put(fx, whoosh(.35, 2600, 400, .95), s_ - .33, .22); put(fx, thunk(120), s_, .9, 0, .3); [put(fx, thunk(160 + 40 * i), s_ + .24 + i * .2, .2 / (i + 1), 0, .2) for i in range(2)]
# mic, lane, garden
put(fx, tick(1200, .008), z('mic')[0] + .2, .2); [put(fx, thunk(170 + 30 * R.random()) * .5, z('lane')[0] + .1 + i * .045, .06, RP(), .1) for i in range(60)]; W(c('j1', "i'm"), .22, .2, d=.8, a=250, b=2600); [put(fx, thunk(150), c('j1', "i'm") + i * .45, .22, .1, .1) for i in range(3)]; b, e = z('garden'); put(fx, water(e - b + .3), b, .16, -.3, .1); put(fx, birds(2), b, .06, .5, .2); [put(fx, pop_(420 + 35 * i), c('j2') + .35 + i * .045, .13, -.6 + i * .1, .3) for i in range(13)]
# television, paint
b, e = z('crt')[0], z('shadow')[1]; put(fx, hum(e - b, 60), b, .05); put(fx, clack(), b + .05, .3, 0, .2); put(fx, boom(2.6, 34, .1), c('k2', 'big') + .3, .5, 0, .6); [W(t_ + .45, .20, p, d=.9, a=700, b=3000, pk=.5) for t_, p in ((c('l1', 'creative') - .1, -.3), (c('l1', 'artist') - .25, .2), (c('l1', 'ideas') - .45, 0), (c('l2'), -.4), (c('l2') + .15, .4))]; [put(fx, pop_(q), t_, .34, p, .3) for q, t_, p in ((420, c('l1', 'creative') + .05, -.4), (500, c('l1', 'artist') - .05, 0), (600, c('l1', 'ideas') - .1, .4))]; [put(fx, pop_(R.uniform(300, 900)), c('l2', 'beautiful') + .4 * R.random(), .10, RP(), .2) for i in range(34)]
# coming, button, bell
b = c('m1', "what's"); W(b + .3, .26, .3, d=1.1, a=300, b=3000, pk=.4); [put(fx, tick(1300, .005), b - .1 + .9 * (i / 6) ** .8, .2, .3) for i in range(7)]; k_ = c('m2', 'subscribe') + .28; put(fx, thunk(190), k_, .6, 0, .2); put(fx, clack(), k_ + .02, .4); put(mus, glass(84, 1.8), k_ + .08, .16, 0, .6); q_ = c('m2', 'bell') - .06; [(put(fx, clang(1180), q_ + i * .21, .12 * .8 ** i, .3, .6), put(fx, glass(91, 2.4), q_ + i * .21, .12 * .8 ** i, .3, .6)) for i in range(6)]
# phone: a clock in the dark, then it rings
b = z('phone')[0]; [put(fx, tick(2300 if i % 2 else 1900, .004), b + .3 + i * .5, .20, -.5, .4) for i in range(int((g0 - b - .3) / .5) + 1)]; put(fx, room(g0 - b, 80, 400), b, .06)
for i in range(3): put(fx, purr(.30), g0 + i * .72, .20, 0, .1); put(fx, glass(88, 1.6) + glass(93, 1.6) * .8, g0 + i * .72 + .02, .26, 0, .6)
# ================= reverb, ducking, master
t = T(2.4); ir = np.stack([filt(R.standard_normal(len(t)), 'lowpass', 5200) * np.exp(-t / .5) * np.minimum(1, t / .012) for _ in (0, 1)], 1); ir /= np.sqrt((ir ** 2).sum(0)); rev = np.stack([fftconvolve(snd[:, k], ir[:, k])[:len(snd)] for k in (0, 1)], 1); rev = np.stack([filt(rev[:, k], 'highpass', 140) for k in (0, 1)], 1)
w = wave.open(B + 'voice.wav'); v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768; v = v.reshape(-1, w.getnchannels())[:, 0]; v = np.pad(v, (0, max(0, len(mus) - len(v))))[:len(mus)]
env = np.convolve(np.abs(v), np.ones(4800) / 4800, 'same'); env = np.clip(env / .05, 0, 1); env = np.convolve(env, np.hanning(9600) / np.hanning(9600).sum(), 'same')
vr = np.stack([filt(fftconvolve(v, ir[:, k])[:len(v)], 'highpass', 300) for k in (0, 1)], 1) * .045
def out(name, m):
    x = m * (1 - .5 * env)[:, None] + (fx * .8 + rev * .5 * (1 if m is mus or m.any() else .6)) * (1 - .4 * env)[:, None]; x = np.stack([filt(x[:, k], 'highpass', 26) for k in (0, 1)], 1); y = x * .5 + v[:, None] * 1.0 + vr * .5; y = y[:N]; f = np.ones(N); k = int(.5 * SR); f[-k:] = np.linspace(1, 0, k) ** 1.5; y *= f[:, None]; y /= max(1, np.abs(y).max() / .98)
    p = B + name + '_pre.wav'; o = wave.open(p, 'wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((y * 32767).astype(np.int16).tobytes()); o.close()
    ch = 'alimiter=limit=0.6:attack=4:release=90:level=disabled,volume=4.2dB'; r = subprocess.run(['ffmpeg', '-hide_banner', '-i', p, '-af', ch + ',loudnorm=I=-13:TP=-1.5:LRA=9:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', p, '-af', f"{ch},loudnorm=I=-13:TP=-1.5:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=192000,alimiter=limit=0.82:level=disabled,aresample={SR}", '-ar', str(SR), B + name + '.wav'], check=True)
out('mix', mus * 1.6); out('mix_nomusic', mus * 0)
