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
# ================= time: Z = cuts, O() = moment of an original shot in the new pace, c() = cue in the voice take
TM = json.load(open(B + 'timing.json')); _w = np.array(TM['warp']); O = lambda t: float(np.interp(t, _w, np.arange(len(_w)) * TM['step'])); _c = TM['cuts'] + [['end', DUR, None, 0, 0]]
Z = {q[0]: (q[1], _c[i + 1][1]) for i, q in enumerate(TM['cuts'])}; TO = json.load(open(H + '/assets/v1/timeline.json')); c = C
def co(i, w): p = next(q for q in TO['phrases'] if q['id'] == i); return O(next(q[1] for q in p['words'] if q[0].lower().startswith(w)))
def bed(s, ns, g, cut=1200, a=.6, r=.9, send=.3, t0=0., t1=0.): b, e = Z[s]; put(mus, pad(ns, e - b + r * .7 - t0 + t1, cut, a, r), b + t0, g, 0, send)
def arp(s, ns, step, g, cut=2400, up=.4, t0=0., t1=0.): b, e = Z[s]; ostinato(b + t0, e + t1, ns, step, g, cut, up)
# ================= score: one key (D minor), slower pulse, a new colour for every setting
bed('genesis', [26, 38, 45], .55, 420, 1.8, .8); put(mus, pad([62, 69], 4.6, 1500, 2.4, .6), 1.0, .12, 0, .5); pulse(co('final', 'final') - .05, Z['genesis'][1] - .1, 26, .26, .28)
bed('gallery', [38, 45, 53, 57], .32, 1300, .2); arp('gallery', [50, 57, 62, 65, 69, 65, 62, 57], .2, .24, 2400, .8)
bed('doors', [34, 46, 53, 62, 65], .55, 1500, .5)
bed('world', [41, 53, 60, 65, 69], .42, 1500, .4); arp('world', [65, 72, 77, 76, 72, 69], .3, .12, 3400, .3, .2)
bed('protein', [36, 55, 60, 64, 67], .34, 2000, .4); arp('protein', [72, 76, 79, 84, 79, 76], .17, .10, 5000, .5, .1)
bed('computer', [33, 45, 52], .5, 700, .2); arp('computer', [45, 45, 57, 45], .27, .28, 1500, .2)
b, e = Z['dimension']; m = c('dimension', 'dimension'); put(mus, pad([34, 46, 50, 57], m - b + .5, 1000, .3, .6), b, .42); put(mus, pad([39, 51, 58, 63, 67, 70], e - m + .6, 2300, 1.3, 1.), m - .1, .5, 0, .5); arp('dimension', [58, 63, 67, 70, 75, 70], .2, .13, 2500, 1., .1)
b, e = Z['eye']; m = c('beautiful', 'beautiful'); put(mus, pad([26, 27, 38, 39], m - b + .1, 520, .3, .5), b, .62, 0, .3); put(mus, pad([74, 75, 80], m - b - .3, 3000, 1., .2), b + .2, .07, 0, .8); put(mus, pad([38, 50, 57, 62, 66, 69, 74], e - m + .5, 2500, .4, .9), m, .55, 0, .7)
for i, n in enumerate([74, 78, 81, 86, 90, 93]): put(mus, glass(n), m + i * .12, .13, (-1) ** i * .5, .7)
# toggle: a held breath, two colours that rub, then one open fifth
b, e = Z['toggle']; h = c('hatelove', 'hate'); lv = h + .42; y0, y1 = c('yin', 'yin'), c('yin', 'yang'); put(mus, pad([38, 45, 53, 56], y0 - .7 - b + .6, 800, .5, .8), b, .45, 0, .3); put(mus, pad([38, 45, 50, 57, 64], e - y0 + 1.0, 1700, .9, .6), y0 - .7, .46, 0, .6); put(mus, glass(50, 3), y0, .34, -.6, .6); put(mus, glass(57, 3), y1, .34, .6, .6); put(mus, glass(69, 3), y1 + .5, .14, .2, .8)
# destroy
b = Z['destroy'][0]; pulse(b + .04, co('destroy', 'humanity') + .2, 26, .19, .42); put(mus, horn(26, 2.2, .9), b + .02, .5); put(mus, horn(27, 1.3, 1.1), c('destroy', 'destroy'), .5, 0, .3); put(mus, pad([26, 33], 2.4, 300, .4, .8), O(34.0), .6)
# revolution
b, e = Z['revolution']; m = c('revolution', 'humanity'); put(mus, pad([34, 46, 53, 58, 62], m - b - .6, 1900, .6, .6), b + .1, .4, 0, .4); put(mus, pad([36, 48, 55, 60, 64], 1.4, 2100, .3, .4), m - 1.0, .42, 0, .4); put(mus, pad([29, 41, 53, 60, 65, 69, 72, 77], e - m + .5, 3200, .2, 1.), m + .2, .6, 0, .6); arp('revolution', [65, 70, 74, 77, 82, 77, 74, 70], .19, .15, 3600, .9, .2)
for i, n in enumerate([77, 81, 84, 89]): put(mus, glass(n), m + .3 + i * .18, .13, (-1) ** i * .5, .7)
bed('caesar', [26, 38, 45, 50], .5, 700, .2, .5)
for t in np.arange(Z['caesar'][0] + .1, Z['caesar'][1] - .2, .46): put(mus, boom(.8, 52, 1.2), t, .3); put(mus, clack(), t + .23, .14, .3, .4)
# verbs: one long line, a horn per verb, each a step higher
b, e = Z['verbs']; ca, sa, cq = c('came', 'came'), c('saw', 'saw'), c('conq', 'conquered')
for (t, u, ch) in ((b, sa - 1.1, [38, 45, 50, 57]), (sa - 1.1, cq - 1.6, [41, 48, 53, 60]), (cq - 1.6, cq + .1, [43, 50, 55, 62, 67])): put(mus, pad(ch, u - t + .6, 1100, .5, .7), t, .4, 0, .35)
arp('verbs', [50, 57, 62, 57], .29, .15, 1800, .9, .4)
for k, (t, n) in enumerate([(ca, 38), (sa, 41), (cq, 43)]): put(mus, horn(n - 12, 2.2, 1 + .2 * k), t - .02, .48, 0, .35); put(mus, horn(n, 2.2, 1 + .2 * k), t - .02, .28, 0, .35); put(mus, glass(n + 36, 2.4), t, .12, 0, .7)
b, e = Z['conquered']; put(mus, pad([43, 50, 55, 58, 62], e - b + .4, 2000, .2, .5), b, .4, 0, .3); pulse(cq, e, 43, .19, .26); arp('conquered', [55, 62, 67, 70, 74, 70], .19, .19, 2600, 1.1, .2)
bed('minds', [38, 50, 53, 57], .44, 1200, .15); pulse(Z['minds'][0], Z['minds'][1], 38, .24, .22); arp('minds', [62, 65, 69], .19, .14, 2400, .5)
# wall: slow, wide, one chord per frame, then everything drains away
k0, p0, w0 = c('knowledge', 'knowledge'), c('possib', 'possib'), c('ourwork', 'work'); b = Z['wall'][0]; te = w0 + 4.4
for (t, u, ch, g) in ((b, p0 - 1.2, [34, 46, 53, 58, 62], .44), (p0 - 1.2, w0 - 1.2, [41, 53, 60, 65, 69], .46), (w0 - 1.2, te - .3, [38, 45, 50, 57, 62, 65], .5)): put(mus, pad(ch, u - t + .9, 1500, .6, 1.), t, g, 0, .45)
ostinato(b + .4, w0 + 1.6, [58, 62, 65, 70, 65, 62], .29, .13, 2300, .7); pulse(k0, w0 + 1.6, 26, .58, .3)
for q, n in ((k0, 74), (p0, 77), (w0, 81)): put(mus, glass(n, 2.6), q, .15, 0, .8)
put(mus, pad([26, 38], DUR - te + 1.2, 380, .1, 2.0), te - .1, .5)
# ================= effects on the cuts and key words
W = lambda t, g=.5, p=0, **k: put(fx, whoosh(**k), t - k.get('d', .5) * k.get('pk', .6), g, p, .25)
for t in (.02, .52): put(fx, blip(1320, .03), O(t), .12)
put(fx, boom(3, 32, .5), O(.8), .75, 0, .4); r0 = c('final', 'replacement'); put(fx, riser(1.2), r0 - 1.2, .26); put(fx, boom(2.6, 38), r0, .8, 0, .3); put(fx, glitch(.35), r0, .15); put(fx, data(1.2), r0 + .1, .10)
W(Z['gallery'][0] + .15, .6, -.3)
for i in range(1, 8): W(O(5.13 + i * .319 - .06), .2, -.3 + .1 * i, d=.3, a=700, b=3600); put(fx, tick(), O(5.13 + i * .319), .2, .2)
W(Z['doors'][0] + .1, .5, 0, d=.9, a=150, b=3000, pk=.7)
for i, d in enumerate([.02, .3, .5, .7, .9, 1.05]): t = O(7.832 + d); put(fx, clack(), t, .42 - .05 * i, [0, -.6, .6, -.8, .8, 0][i], .8); put(fx, boom(1.0, 60, .4), t + .05, .34 - .04 * i, 0, .5)
b, e = Z['world']; put(fx, riser(1.4, 200, 9000), b - 1.4, .32); put(fx, boom(2.6, 40, .3), b + .02, .6, 0, .5); d = e - b; put(fx, sweepf(nz(d), 500, 1100, 2) * np.sin(np.pi * T(d) / d)[:int(d * SR)] * (1 + .4 * np.sin(2 * np.pi * .6 * T(d))), b, .22)
put(fx, blip(980, .06), O(11.25), .16, .4, .4); put(fx, blip(1470, .08), O(11.6), .2, .4, .5); W(Z['protein'][0] + .2, .4)
for i in range(26): put(fx, blip(500 + i * 48, .02), O(13.5 + i * .055), .06, R.uniform(-.6, .1), .3)
put(fx, data(1.5, 40), O(14.55), .10); put(fx, glass(84), O(15.75), .16, .3, .6); W(Z['computer'][0] + .15, .45, 0, d=.4)
rb = co('work', 'rebrands')
for i in range(46): put(fx, clack(), rb + .2 + i * .022 + R.uniform(0, .012), .17, R.uniform(-.8, 0), .15)
b = Z['dimension'][0]; W(b + .15, .5); put(fx, data(1.3, 50), b + .15, .08); m = c('dimension', 'dimension'); put(fx, riser(1.3, 100, 3000), m - 1.25, .22); put(fx, boom(3, 36), m, .7, 0, .5); W(m + .8, .3, 0, d=1.6, a=100, b=1500, pk=.4)
b = Z['eye'][0]; put(fx, whoosh(.6, 3000, 200, .2), b - .1, .3); W(O(23.45), .2, .5, d=.2, a=900, b=3000); W(O(23.72), .2, -.5, d=.2, a=900, b=3000); s = co('scary', 'scary'); put(fx, boom(2.4, 30, 1.4), s + .03, .95, 0, .5); put(fx, glitch(.22), s + .03, .18)
for t in (b + .3, s + 1.0, s + 1.75): put(fx, heart(), t, .5)
W(co('beautiful', 'beautiful') + .2, .35, 0, d=1.3, a=300, b=7000, pk=.5); q = co('beautiful', 'together'); put(fx, whoosh(.3, 6000, 500, .15), q + .3, .35, 0, .4); put(fx, boom(1.2, 46), q + .4, .4)
# toggle: tube flicker, heavy switch, indecision, stone on cloth
def thunk(f=95): t = T(.5); return np.tanh(2 * np.sin(2 * np.pi * np.cumsum(f * (1 + 1.4 * np.exp(-t / .012))) / SR) * np.exp(-t / .07)) + .7 * filt(nz(.5), 'bandpass', [700, 3200]) * np.exp(-t / .014)
def hum(d, f=100): t = T(d); return sum(np.sin(2 * np.pi * f * h * t) / h for h in (1, 2, 3, 5, 7)) * np.minimum(1, t / .05) * np.minimum(1, (d - t) / .2) * .4
for x in (h - .6, h - .5, h - .36, h - .27): put(fx, tick(3400, .003), x, .3, -.2, .3)
put(fx, hum(y0 - .6 - h + .6), h - .6, .07)
for x, g, p in ((lv, .95, .5), (lv + .62, .8, -.5), (lv + 1.0, .7, .5), (lv + 1.28, .6, -.5), (lv + 1.52, .75, 0)): put(fx, thunk(), x + .1, g, p * .7, .25); W(x + .08, .16, p, d=.2, a=500, b=2600)
W(y0 - .2, .4, 0, d=1.3, a=120, b=1600, pk=.5); put(fx, boom(2.2, 42, .3), y0 + .05, .55, 0, .5)
def pen(d): t = T(d); return filt(nz(d), 'bandpass', [1800, 6500]) * (.5 + .5 * np.abs(np.sin(2 * np.pi * 5.2 * t + 2 * np.sin(9 * t)))) * np.minimum(1, t / .03) * np.minimum(1, (d - t) / .06)
put(fx, pen(.5), y0 + .04, .16, -.5); put(fx, pen(.5), y1 + .04, .16, .5)
b = Z['destroy'][0]; W(b - .05, .55, 0, d=1.0, a=200, b=6500, pk=.88); put(fx, boom(1.8, 40, 1.4), b + .02, .8)
for i in range(38): put(fx, tick(1700, .004), O(32.25 + .85 * (1 - (1 - i / 38) ** (1 / 3))), .2, .5)
hu = O(33.389 + .28); put(fx, boom(3.4, 27, 2.), hu, 1.15, 0, .7); put(fx, filt(nz(2.8), 'lowpass', 900) * ad(int(2.8 * SR), .01, .8), hu, .55, 0, .3); put(fx, filt(nz(2.4), 'highpass', 3500) * ad(int(2.4 * SR), .25, .6), hu + .1, .1, .5); t = T(1.6); put(fx, np.sin(2 * np.pi * 3520 * t) * np.exp(-t / .5) * .6, hu + .1, .045)
put(fx, whoosh(1.2, 200, 4000, .55), Z['revolution'][0] - .5, .4, 0, .4)
for i, t in enumerate([35.75, 36.55, 36.95, 37.05, 37.35, 37.5, 37.7]): put(fx, blip([523, 587, 659, 784, 880, 988, 1175][i], .08), O(t), .15, -.2 + .08 * i, .5)
put(fx, whoosh(2.4, 160, 4200, .35), O(37.85), .5, 0, .3); put(fx, boom(2.4, 38, .3), O(37.95), .5, 0, .4)
W(Z['caesar'][0] + .1, .4); put(fx, pen(1.7), O(40.35), .10, .1); b = Z['verbs'][0]; W(b - .02, .5, 0, d=1.0, a=200, b=5000, pk=.88)
# verbs
put(fx, hum(cq - b - .2, 60), b, .06); W(b + .7, .28, 0, d=1.6, a=100, b=1400, pk=.5)
for x, p in ((ca, -.1), (sa, 0), (cq - 1.45, .1)): put(fx, thunk(70), x, .55, p, .35); put(fx, blip(660, .1), x + .02, .12, p, .5)
put(fx, boom(1.2, 58, 1.6), ca + .47, .6, .2, .3); put(fx, clack(), ca + .46, .7, .2, .5); put(fx, clack(), ca + .62, .3, .2, .5)
W(sa - .55, .32, .2, d=1.5, a=140, b=1900, pk=.5); W(cq - 1.95, .32, .2, d=1.4, a=140, b=1900, pk=.5); put(fx, whoosh(.9, 6000, 700, .3), sa, .24, 0, .2)
for i in range(15): put(fx, blip(1900 if i % 3 else 1500, .018), sa + .05 + i * .062, .08, .5 - i * .06, .2)
b = Z['conquered'][0]; put(fx, riser(1.1, 200, 6000), b - 1.1, .3); put(fx, boom(3.4, 31, 1.2), cq + .03, 1.0, 0, .5); put(fx, whoosh(2.6, 120, 3800, .5), cq, .35, 0, .4)
for i in range(16): put(fx, blip(700 + 45 * i, .04), O(47.734 + .77 + i * .045), .08, -.6 + i * .08, .5)
b, e = Z['minds']; W(b + .15, .55); put(fx, data(e - b, 34), b + .3, .06, -.3); put(fx, boom(2.0, 38, 1.3), c('minds', 'minds') + .02, .7, 0, .35)
# wall: the pen leads, the frames light up
W(b + e - b + .5, .3, 0, d=1.4, a=120, b=1500, pk=.4)
for i, x in enumerate((k0, p0, w0)): put(fx, pen(1.3), x - 1.62, .15, .1); W(x - .6, .24, .2, d=1.5, a=120, b=1500, pk=.55); put(fx, thunk(70), x, .6, 0, .35); put(fx, boom(2.0, 38, 1.0), x + .02, .7 + .12 * i, 0, .35); put(fx, hum(2.4, 60), x, .05)
put(fx, data(1.2, 45), k0 + .2, .05, .3); put(fx, whoosh(1.2, 7000, 300, .2), w0 + .35, .22, 0, .3)
for i in range(4): put(fx, thunk(62), w0 + 1.95 + i * .2, .5, -.5 + i * .33, .3)
W(w0 + 2.7, .3, 0, d=2.0, a=100, b=1200, pk=.5); put(fx, riser(1.05, 300, 8000), te - 1.1, .34); put(fx, boom(3.2, 30, .8), te - .05, 1.0, 0, .7)
for k in range(3): put(fx, blip(1320, .03), te + .55 + k * .56, .1, 0, .4)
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
out('mix', mus * 1.7); out('mix_nomusic', mus * 0)
