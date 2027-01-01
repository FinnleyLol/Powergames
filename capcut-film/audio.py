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
# ================= score: dry, cheeky, a little angry (108 beats a minute, D minor)
RP = lambda: R.uniform(-.7, .7)
BT = 60 / 108; CH = [[38, 45, 50, 53, 57], [34, 41, 46, 50, 53], [36, 43, 48, 52, 55], [33, 40, 45, 49, 52]]; BS = [38, 34, 36, 33]
z = lambda s: Z[s]
def chords(b, e, g, cut, rv=.5, a=.35):
    k = int(b / (4 * BT)); t = k * 4 * BT
    while t < e: s0, s1 = max(b, t), min(e, t + 4 * BT); (s1 - s0 > .3) and put(mus, pad(CH[k % 4], s1 - s0 + .5, cut, a, .6, .15), s0, g, 0, rv); k += 1; t += 4 * BT
def plucks(b, e, g, step=.5, cut=2600, oc=12, pat=(0, 2, 4, 3, 1, 3, 4, 2)):
    k = int(np.ceil(b / (BT * step)))
    while k * BT * step < e: t = k * BT * step; c_ = CH[int(t / (4 * BT) + 1e-6) % 4]; n_ = pat[k % len(pat)]; (n_ is not None) and put(mus, pluck(c_[n_] + oc, .18, cut), t, g * (1 if k % 4 == 0 else .68), .45 * (-1) ** k, .3); k += 1
def kick(): t = T(.35); return np.sin(2 * np.pi * np.cumsum(46 + 90 * np.exp(-t / .022)) / SR) * np.exp(-t / .11)
def snap(): t = T(.22); return filt(nz(.22), 'bandpass', [1300, 5200]) * np.exp(-t / .035) * .9 + .35 * np.sin(2 * np.pi * 190 * t) * np.exp(-t / .03)
def hat(): t = T(.06); return filt(nz(.06), 'highpass', 7500) * np.exp(-t / .012)
def bass(n, d): t = T(d); x = 2 * np.pi * f0(n) * t; return np.tanh(1.3 * (np.sin(x) + .35 * np.sin(2 * x))) * np.minimum(1, t / .008) * np.exp(-t / (d * .7)) * np.clip((d - t) / .03, 0, 1)
def beat(b, e, g=1., hats=True):
    k = int(np.ceil(b / (BT / 2) - 1e-6))
    while k * BT / 2 < e - .05:
        t = k * BT / 2; q = k % 8; c_ = int(t / (4 * BT) + 1e-6) % 4
        if q in (0, 3, 6): put(mus, kick(), t, .40 * g * (1 if q != 3 else .6)); put(mus, bass(BS[c_] - (0 if BS[c_] < 38 else 0), .34), t, .17 * g)
        if q in (2, 6): put(mus, snap(), t, .16 * g, .1, .25)
        if hats: put(mus, hat(), t, (.05 if k % 2 else .08) * g, .3)
        k += 1
def chip(n, d=.10): t = T(d); return np.sign(np.sin(2 * np.pi * f0(n) * t)) * np.exp(-t / (d * .6)) * .5
def box(n, d=2.0): t = T(d); f = f0(n); return (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 3.01 * t) * np.exp(-t / .12) + .2 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t / .05)) * np.exp(-t / .5) * np.minimum(1, t / .002)

WALK = (0, None, 2, None, 0, 3, None, 1)
def groove(b, e, g=1., pl=.10, oc=12, cut=2200): beat(b, e, g); chords(b, e, .20 * g, 1000); plucks(b, e, pl * g, .5, cut, oc, WALK)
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

# --- chapters
chords(0, z('desk')[0], .46, 600, .7, .6); put(mus, boom(3.5, 30, .3), .05, .5, 0, .6)
chords(z('desk')[0], z('slam')[0], .26, 1800); plucks(z('desk')[0], z('slam')[0], .13, .5, 3200, 24); beat(z('desk')[0] + 1.1, z('slam')[0], .6)
put(mus, pad([33, 39, 45, 51], z('podium')[0] - z('slam')[0], 900, .02, .5, .1), z('slam')[0] + .2, .5, 0, .7)
groove(z('podium')[0], z('hype')[0], 1.0); groove(z('hype')[0], z('shop')[0], 1.25, .14, 24, 3400); groove(z('shop')[0], c('b6') - .05, 1.0)
chords(z('plansA')[0], z('calc')[0], .34, 900); plucks(z('plansA')[0], z('calc')[0], .08, .5, 2000, 12); beat(z('plansA')[0], z('plansB')[0], .55); beat(z('plansB')[0], z('calc')[0], .9)
groove(z('calc')[0], z('boss')[0], 1.0, .12); b, e = z('boss'); k = 0
while b + k * .085 < e - .04: t = b + k * .085; put(mus, chip([50, 53, 57, 62, 56, 57, 53, 49][k % 8] + 12, .08), t, .09, .3 * (-1) ** k); (k % 4 == 0) and put(mus, chip([38, 38, 34, 33][(k // 4) % 4], .25), t, .17); (k % 4 == 2) and put(mus, hat(), t, .14); k += 1
groove(z('trap')[0], z('dial')[0], 1.0, .12, 24, 2800); put(mus, riser(z('shred')[0] - z('dial')[0], 180, 5200), z('dial')[0], .10, 0, .3); groove(z('dial')[0], z('shred')[0], 1.2)
groove(z('shred')[0], z('plate')[0], .9); t0 = z('plate')[0]; [put(mus, pluck(n, .5, 1800), t0 + .05 + i * BT * .75, .22, 0, .5) for i, n in enumerate([62, 65, 69, 74])]; chords(t0, z('map')[0], .3, 1200)
chords(z('map')[0], z('chat')[0], .40, 800, .7); beat(z('map')[0] + 2, z('chat')[0], .6, False); plucks(z('pallets')[0], z('chat')[0], .09, .5, 2600, 24); put(mus, pad([33, 40, 45, 52], z('chat')[1] - z('chat')[0] + .3, 700, .5, .5), z('chat')[0], .30, 0, .6)
groove(z('slots')[0], z('grid')[0], 1.1, .15, 24, 3600); groove(z('grid')[0], z('wall')[0], .9, .09); put(mus, pad([26, 33, 38, 45, 53], z('wall')[1] - z('wall')[0] + .4, 900, .1, .5), z('wall')[0], .7, 0, .8)
groove(z('apps')[0], z('wmark')[0], .95, .11, 24, 2600); groove(z('wmark')[0], z('clean')[0], .85, .07)
MJ = [[41, 48, 53, 57, 60], [43, 50, 55, 59, 62]]; b, e = z('clean'); [put(mus, pad(MJ[i % 2], 2.2, 2200, .2, .6), b + i * 2, .30, 0, .5) for i in range(int((e - b) / 2) + 1) if b + i * 2 < e - .3]; k = 0
while b + k * BT / 2 < e - .05: put(mus, pluck(MJ[int(k * BT / 4) % 2][(0, 2, 4, 3)[k % 4]] + 24, .22, 3600), b + k * BT / 2, .12, .4 * (-1) ** k, .4); k += 1
beat(b, e, .7); groove(z('road')[0], z('city')[0], 1.15); chords(z('city')[0], z('storm')[0], .42, 1000, .8, .8); [put(mus, glass(n, 2.4), z('city')[0] + .2 + i * .4, .07, RP(), .8) for i, n in enumerate([74, 77, 81, 74, 79, 82, 86])]
put(mus, riser(c('j2', 'accept') - z('storm')[0], 120, 6200), z('storm')[0], .09, 0, .4); groove(z('storm')[0], c('j2', 'accept') - .05, 1.1, .11); put(mus, pad([38, 45, 50, 57, 62, 66], z('build')[0] - c('j2', 'accept') + .6, 2600, .05, .9), c('j2', 'accept'), .42, 0, .9)
groove(z('build')[0], z('free')[0], 1.0, .14, 24, 3400); b, r_ = z('free')[0], c('k2', 'right') + .1; [put(mus, pad(q, 2.4, 2200, .2, .7), b + i * 2, .32, 0, .6) for i, q in enumerate([[38, 45, 50, 54, 57], [43, 50, 55, 59, 62]])]; plucks(b, r_, .11, .5, 3400, 24); beat(b, r_ - .05, .8); [put(mus, pluck(n, .6, 2600), r_ + .55 + i * .16, .22, 0, .6) for i, n in enumerate([62, 61, 62])]; put(mus, pad([38, 45, 50, 54, 57, 62], DUR - r_ - .9, 1900, .3, 1.8), r_ + 1.1, .42, 0, .8); put(mus, bass(38, 2.2), r_ + 1.1, .2)
for q in _c[1:-1]:
    if q[2] in ('whip', 'whipup'): W(q[1] + q[3] * .5, .34, 0, d=.5, a=300, b=5000, pk=.55)
# --- effects
put(fx, hum(2.3, 100), 0, .05); put(fx, lamp(), .06, .5); [put(fx, wood(140) * .25, .5 + i * 1.3, .2, .2) for i in range(2)]; [put(fx, tick(700, .004), .2 + i * .21, .05, .5) for i in range(10)]
b = z('desk')[0]; put(fx, birds(4), b + .1, .06, .5, .2); op = c('a2', 'opened') + .18; put(fx, clack(), op, .6, -.2, .15); put(fx, pop_(480), op + .03, .35, 0, .3); put(fx, tick(2400, .004), c('a2', 'edit'), .25)
h = c('a3', 'hit') + .08; put(fx, whoosh(.35, 3000, 200, .95), h - .33, .25); put(fx, thunk(60), h, .7, 0, .3); put(fx, boom(2.4, 32, .8), h, .40, 0, .4); [put(fx, filt(nz(.10), 'highpass', 3800) * np.exp(-T(.10) / .015), h + .03 + .25 * R.random(), .18 * R.uniform(.3, 1), RP(), .4) for i in range(18)]
b = c('b1'); wd = c('b1', 'worst'); t = T(1.1); put(fx, room(3.6, 400, 2600) * (.5 + .5 * np.sin(2 * np.pi * .4 * T(3.6))), z('podium')[0], .05); [put(fx, filt(nz(.05), 'bandpass', [900, 3600]) * np.exp(-T(.05) / .010), wd + .1 + 1.9 * R.random(), .28 * R.uniform(.3, 1), RP(), .5) for i in range(70)]; [put(fx, snap() * .7, b - .1 + i * .07, .10, 0, .4) for i in range(10)]; put(fx, clang(900), wd, .25, 0, .7)
for w_, p in (('advanced', -.5), ('professional', .5)): [put(fx, pop_(360 + 60 * i), c('b2', w_) - .15 + i * .18, .3, p, .3) for i in range(2)]
W(c('b2', 'phones') + .1, .22, 0, d=.6, a=3000, b=400); put(fx, glass(84, 1.8), c('b2', 'free') - .08, .3, .4, .6); put(fx, pop_(600), c('b2', 'free') - .12, .3, .4); [put(fx, glitch(.16), c('b2') + 1.3 * i + .5, .10, RP()) for i in range(5)]
b = c('b3'); [put(fx, pop_(420 + 28 * i), b - .25 + i * .07, .15, -.6 + i * .1, .2) for i in range(12)]; put(fx, glass(88, 1.2), c('b3', 'effects') - .1, .22, -.4, .5); [put(fx, clack(), c('b3', 'videocuts') - .05 + i * .16, .5, -.6, .1) for i in range(2)]; [put(fx, tick(2600 + 60 * i, .005), c('b3', 'freely') - .05 + i * .07, .22, -.6 + i * .1, .2) for i in range(12)]
tk = c('b4', 'tiktok'); [put(fx, pop_(560 + 50 * (i % 6)), tk + .2 + i * .085, .11, RP(), .3) for i in range(38)]; put(fx, boom(2, 40, .3), c('b4', '2020') - .05, .4, 0, .4); [put(fx, whoosh(.2, 600, 3000), c('b4') + i * 1.11, .12) for i in range(5)]
ev = c('b5', 'everything') - .1; [(put(fx, clack(), ev + .12 * i + .1, .34, -.7 + i * .2, .15), put(fx, tick(1500, .005), ev + .12 * i + .16, .2, -.7 + i * .2)) for i in range(8)]; fr = c('b6', 'free'); put(fx, servo(.5, 900, 260), fr + .12, .10); put(fx, wood(500), fr + .85, .25, 0, .4)
for pid, v in (('c1', 12), ('c2', 24), ('c3', 24), ('c4', 35), ('c5', 68), ('c6', 123), ('c7', 50)):
    t1 = c(pid, str(v)) + .35; m = min(v, 46); [put(fx, chipclack() * .6 + coin(84 + R.integers(0, 5))[:2880] * .5, t1 - 1.05 + 1.15 * i / m, .16 if v < 60 else .11, .3 * (R.random() - .5), .15) for i in range(m)]; put(fx, thunk(150 - min(v, 100)), t1 + .15, .35 + v / 220, 0, .3)
put(fx, boom(3.4, 28, .5), c('c6', '123') + .3, .9, 0, .6)
[(put(fx, whoosh(.16, 900, 3200), c('c1', 'many') - .2 + i * .17, .14, -.6 + i * .2), put(fx, thunk(210 - 12 * i), c('c1', 'many') + i * .17, .30, -.6 + i * .2, .2)) for i in range(7)]  # the seven cards
b = c('c8'); [put(fx, key() * 1.2, b - .1 + i * .3, .5, 0, .1) for i in range(7)]; put(fx, blip(1400, .12), b + 2.0, .2); rd = c('c8', 'ridiculous'); put(fx, glitch(.5), rd, .35); [put(fx, thunk(260 + 200 * R.random()) * .6 + clack() * 0 if False else pop_(300 + 400 * R.random()), rd + .06 * i, .28, RP(), .3) for i in range(16)]; put(fx, hiss(1.8), rd + .3, .05)
m = c('c9', 'more'); [put(fx, thunk(190 - 8 * i), m - .4 + i * .1, .28, -.8 + i * .26, .2) for i in range(7)]; [put(fx, blip(700 - 160 * i, .10), c('c9', 'brain') - .05 + i * .14, .25, 0, .4) for i in range(3)]; [put(fx, lamp(), c('c9', 'brain') + .55 + i * .3, .2, .2) for i in range(2)]
b, e = z('boss'); [put(fx, chip(96 - (i % 2) * 5, .05), b + .3 + i * .17, .09, -.5) for i in range(int((e - b - .3) / .17))]; en = c('d1', 'end') - .12; put(fx, boom(2, 36, .9), en, .45, 0, .4); t = T(.7); put(fx, np.sign(np.sin(2 * np.pi * np.cumsum(90 + 30 * np.sin(2 * np.pi * 14 * t)) / SR)) * np.exp(-t / .4) * .5, en, .25)
b = c('d2'); [put(fx, pop_(420 + 20 * (i % 12)), b - .3 + 3.9 * (i / 40) ** .8, .09, RP() * .4, .2) for i in range(40)]; put(fx, clang(1500) * .6, b, .10, 0, .5); cu = c('d2', 'customers') - .15; put(fx, roll(.34, 300, 2600), cu, .9); put(fx, thunk(70), cu + .32, 1.1, 0, .4); put(fx, clack(), cu + .5, .7, 0, .2)
b, bu = c('d3'), c('d3', 'burst') + .05; [put(fx, paper(.2), b + (bu - b) * (i / 40) ** .75, .24, RP() * .5, .15) for i in range(40)]; put(fx, riser(1.2, 200, 2400), bu - 1.2, .16); put(fx, filt(nz(.5), 'bandpass', [500, 5200]) * np.exp(-T(.5) / .10), bu, 1.3, 0, .4); put(fx, boom(2.2, 40, .8), bu, 1.0, 0, .5); [put(fx, paper(.4), bu + .05 + .1 * i, .3, RP(), .3) for i in range(6)]
b, md = c('d4'), c('d4', 'mad') - .1; [put(fx, tick(900 + 30 * i, .006), b + (md - b) * (i / 30), .30, -.3, .1) for i in range(31)]; put(fx, filt(nz(1.0), 'bandpass', [180, 900]) * np.minimum(1, T(1.0) / .2) * np.clip((1 - T(1.0)) / .3, 0, 1), md - .1, .4, .3, .3)
b, e = z('shred'); [put(fx, paper(.3), c('d5') - .2 + i * .22 + .7, .22, RP() * .4, .2) for i in range(20)]; d_ = e - c('d5') - .3; put(fx, hum(d_, 118) * .7 + filt(nz(d_), 'bandpass', [700, 3600])[:int(d_ * SR)] * .5, c('d5') + .3, .10, 0, .1)
b, g_ = c('d6'), c('d6', 'good'); [put(fx, filt(nz(.13), 'bandpass', [2600, 7000]) * np.hanning(int(.13 * SR)), b - .1 + i * .142, .22, .1, .15) for i in range(int((g_ - b) / .142))]; put(fx, clang(2400) * .5, g_ + .05, .22, .2, .6)
b = c('e1', 'bytedance') - .15; put(fx, glass(69, 2), b, .2, .2, .6); [put(fx, blip(760, .08), b + .2 + i * 1.66, .08, .2, .5) for i in range(4)]; [put(fx, tick(1800, .004), c('e1', 'company#2') - .3 + i * .05, .12, 0, .2) for i in range(9)]; put(fx, thunk(150), c('e1', 'company#2') + .1, .4, -.4, .3); put(fx, thunk(150), c('e1', 'tiktok') - .1, .4, .4, .3)
r_2, a_, b_ = c('e2', 'rich'), c('e2', '400'), c('e2', '600'); put(fx, thunk(80), z('pallets')[0] + .1, .5, 0, .3); [put(fx, thunk(70 + 90 * R.random()), r_2 - .1 + (a_ + .5 - r_2) * (i / 50) ** .6, .16, RP(), .4) for i in range(50)]; W(a_, .3, 0, d=1.6, a=100, b=1800); put(fx, boom(3.4, 27, .8), a_ + .3, .9, 0, .6); put(fx, boom(3.4, 24, .8), b_ + .5, 1.0, 0, .6)
b = c('e3'); [put(fx, pop_(620), q, .34, .1, .3) for q in (b - .1, b + .7, c('e3', 'users') - .1, c('e3', 'no') - .1)]; [put(fx, tick(1400, .006), q + .45, .2, .1, .2) for q in (b - .1, b + .7, c('e3', 'users') - .1, c('e3', 'no') - .1)]; put(fx, wind(3.8), z('chat')[0] + .1, .05)
b = c('e4'); put(fx, clack(), b - .2, .7, .5, .2); [put(fx, tick(1100 + 80 * (i % 3), .004), b - .2 + i * .045, .2, 0, .1) for i in range(24)]; [put(fx, thunk(130), b + .35 + i * .3, .7, -.4 + i * .4, .3) for i in range(3)]; en = c('e4', 'money') + .25; [put(fx, coin(R.choice([84, 88, 91, 96])), en - .35 + i * .035, .14, RP(), .3) for i in range(34)]; [put(fx, glass(n, 1.4), en - .3 + i * .07, .2, 0, .5) for i, n in enumerate([84, 88, 91, 96])]
b = c('f1', 'punished') - .1; [put(fx, chipclack() * .8, b + .9 * (i / 60), .26, RP(), .2) for i in range(60)]; put(fx, off_ and thunk(70), b + .9, .8, 0, .4); [put(fx, glass(76 + 2 * i, .9), c('f1', '10') + i * .21, .12, -.6 + i * .13, .4) for i in range(10)]
b = c('f2', 'giant'); put(fx, boom(4, 25, 1), b + .45, .8, 0, .8); W(b + .7, .25, 0, d=1.6, a=120, b=1500)
b = c('g1', 'other') - .2; [(put(fx, whoosh(.2, 600, 2400), b + i * .22, .14, -.5 + (i % 4) * .33), put(fx, clack(), b + .2 + i * .22, .5, -.5 + (i % 4) * .33, .2)) for i in range(8)]; [put(fx, pop_(420 + 40 * i), c('g1') - .2 + i * .09, .18, RP() * .5, .2) for i in range(8)]
b = c('h1'); [put(fx, paper(.16), b - .1 + i * .1, .3, -.4, .15) for i in range(11)]; typing(c('h1', 'looking') - .2, c('h1', 'looking') + .7, .16, .3, 16); W(c('h1', 'first') - .1, .24, 0, d=.6, a=300, b=3600); put(fx, blip(880, .1), c('h1', 'kinny') + .5, .2, .3, .4)
b = c('h2', 'remove') - .1; [put(fx, filt(nz(.12), 'bandpass', [900, 3200]) * np.hanning(int(.12 * SR)), b + i * .105, .30, -.3 + i * .07, .05) for i in range(9)]; put(fx, thunk(110), b + 1.2, .9, 0, .3); al = c('h2', 'always') - .1; [put(fx, thunk(150 + 60 * R.random()), al + (i / 40) ** .62, .20, RP(), .15) for i in range(40)]; put(fx, thunk(60), c('h2', 'damn') - .05, 1.4, 0, .4); put(fx, boom(1.8, 36, .6), c('h2', 'damn') - .05, .7)
b = c('i1'); W(b, .2, 0, d=.6, a=300, b=3000); put(fx, birds(5.4), b, .05, .5, .2); [put(fx, pop_(480 + 40 * i), c('i1', 'good') - .2 + i * .07, .2, RP() * .6, .2) for i in range(8)]; [put(fx, glass(76 + [0, 2, 4, 5, 7, 9, 11, 12][i], 1.0), c('i1', 'free') - .1 + i * .05, .12, RP() * .5, .4) for i in range(8)]; put(fx, servo(.5, 800, 240), c('i1', 'without') - .1, .10)
b = c('i2', 'barriers') - .9; [(put(fx, whoosh(.2, 1600, 300, .9), b + i * .24, .2, .2), put(fx, thunk(120), b + i * .24 + .22, .65 - .04 * i, 0, .3), put(fx, clack(), b + i * .24 + .34, .4, 0, .2)) for i in range(7)]
b = c('j1'); put(fx, room(3.6, 200, 1400), z('city')[0], .07); [put(fx, pop_(360 + 400 * R.random()), c('j1', 'society') + .1 + 2.0 * (i / 30), .13, RP(), .4) for i in range(30)]
b, ac = c('j2'), c('j2', 'accept'); k = 0
while b + k * .55 < ac: q = k * .55 / (ac - b); put(fx, thunk(58), b + k * .55, .24 + .3 * q, 0, .4); put(fx, filt(nz(.5), 'bandpass', [220, 1600]) * np.exp(-T(.5) / .18), b + k * .55, .10 + .2 * q, 0, .5); [put(fx, chipclack(), b + k * .55 + .15 * R.random(), .15 + .2 * q, RP(), .3) for i in range(6)]; k += 1
put(fx, boom(4, 28, 1), ac + .25, .8, 0, .8); put(fx, filt(nz(1.2), 'bandpass', [300, 4200]) * np.exp(-T(1.2) / .35), ac, .3, 0, .5); [put(fx, clang(700 + 900 * R.random()) * .5 + 0, ac + .05 + 1.5 * (i / 46) ** .8, .10, RP(), .4) for i in range(46)]
b = c('k1'); typing(b - .2, b + 1.5, .17, -.4, 18); pg = c('k1', 'program') - .15; typing(pg, z('build')[1], .07, -.4, 20); [put(fx, pop_(420 + 24 * i), pg + .45 + i * .13, .2, .4, .2) for i in range(14)]; ai = c('k1', 'ai') - .1; [put(fx, glass(n, 2), ai + i * .05, .16, .5, .7) for i, n in enumerate([74, 78, 81, 86])]
put(fx, birds(4), z('free')[0], .05, -.5, .2); r_ = c('k2', 'right') + .1; put(fx, whoosh(.5, 400, 2400), r_ + .1, .2, .3); put(fx, wood(620), r_ + .62, .4, .3, .3)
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
