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
c = C
# ================= score: one key (D minor), a new colour for every setting
put(mus, pad([26, 38, 45], 5.4, 420, 1.6, .7), .3, .55); put(mus, pad([62, 69], 4.4, 1500, 2.4, .6), 1.0, .12, 0, .5); pulse(3.3, 4.9, 26, .2, .28)
put(mus, pad([38, 45, 53, 57], 3.1, 1300, .15, .4), 4.95, .32); ostinato(5.0, 7.5, [50, 57, 62, 65, 69, 65, 62, 57], .15, .26, 2400, .8)
put(mus, pad([34, 46, 53, 62, 65], 2.6, 1500, .5, .6), 7.7, .55, 0, .3)                         # doors: Bb major opens
put(mus, pad([41, 53, 60, 65, 69], 4.1, 1500, .3, .8), 9.55, .42, 0, .3); ostinato(9.7, 13.0, [65, 72, 77, 76, 72, 69], .22, .12, 3400, .3)
put(mus, pad([36, 55, 60, 64, 67], 3.9, 2000, .3, .7), 13.0, .34, 0, .3); ostinato(13.1, 16.1, [72, 76, 79, 84, 79, 76], .125, .11, 5000, .5)
put(mus, pad([33, 45, 52], 2.0, 600, .1, .4), 16.25, .5); ostinato(16.3, 17.9, [45, 45, 57, 45], .2, .3, 1500)
put(mus, pad([34, 46, 50, 57], 2.2, 1000, .3, .6), 17.9, .42); put(mus, pad([39, 51, 58, 63, 67, 70], 3.9, 2300, 1.4, .8), 19.15, .5, 0, .5); ostinato(17.95, 22.7, [58, 63, 67, 70, 75, 70], .15, .13, 2500, 1.)
put(mus, pad([26, 27, 38, 39], 2.7, 520, .2, .4), 22.95, .62, 0, .3); put(mus, pad([74, 75, 80], 2.2, 3000, 1., .2), 23.1, .07, 0, .8)
put(mus, pad([38, 50, 57, 62, 66, 69, 74], 2.7, 2500, .35, .6), 25.4, .55, 0, .7)                # beautiful: D major
for i, n in enumerate([74, 78, 81, 86, 90, 93]): put(mus, glass(n), c('beautiful', 'beautiful') + i * .09, .13, (-1) ** i * .5, .7)
put(mus, pad([38, 41, 48], 1.9, 900, .05, .3), 27.8, .32)
put(mus, pad([38, 45, 50], 2.4, 700, .1, .4), 29.6, .42); put(mus, glass(50, 3), c('yin', 'yin'), .32, -.6, .6); put(mus, glass(57, 3), c('yin', 'yang'), .32, .6, .6)
pulse(31.9, 33.6, 26, .14, .42); put(mus, horn(26, 1.9, .9), 31.88, .5); put(mus, horn(27, 1.0, 1.1), c('destroy', 'destroy'), .5, 0, .3); put(mus, pad([26, 33], 1.9, 300, .4, .5), 34.0, .6)
put(mus, pad([34, 46, 53, 58, 62], 1.9, 1900, .5, .5), 35.4, .4, 0, .4); put(mus, pad([36, 48, 55, 60, 64], 1.1, 2100, .2, .3), 37.0, .42, 0, .4); put(mus, pad([29, 41, 53, 60, 65, 69, 72, 77], 2.6, 3200, .15, .7), 37.95, .62, 0, .6); ostinato(35.5, 39.7, [65, 70, 74, 77, 82, 77, 74, 70], .14, .16, 3600, .9)
for i, n in enumerate([77, 81, 84, 89]): put(mus, glass(n), 37.95 + i * .14, .13, (-1) ** i * .5, .7)
put(mus, pad([26, 38, 45, 50], 3.1, 700, .2, .3), 39.95, .5)
for t in np.arange(40.05, 42.7, .335): put(mus, boom(.7, 52, 1.2), t, .32); put(mus, clack(), t + .167, .16, .3, .4)
for k, (t, n) in enumerate([(42.9, 38), (45.2, 41), (47.45, 43)]): put(mus, horn(n - 12, 2.0, 1 + .25 * k), t, .5, 0, .35); put(mus, horn(n, 2.0, 1 + .25 * k), t, .3, 0, .35); put(mus, pad([n, n + 7, n + 12], 2.35, 1000 + 500 * k, .1, .3), t, .32)
pulse(43.2, 45.1, 38, .28, .22); pulse(45.4, 47.4, 41, .19, .24); pulse(47.7, 50.4, 43, .14, .28); ostinato(47.7, 50.4, [55, 62, 67, 70, 74, 70], .14, .2, 2600, 1.2)
for k, (t, e, ch) in enumerate([(50.45, 52.95, [38, 50, 53, 57]), (52.95, 54.8, [34, 46, 53, 58]), (54.8, 57.05, [41, 53, 60, 65, 69]), (57.05, 60.3, [38, 45, 50, 57, 62])]):
    put(mus, pad(ch, e - t + .4, 1100 + 350 * k, .08, .4), t, .42 + .05 * k, 0, .3); pulse(t, min(e, 59.5), ch[0], .28 - .03 * k, .22 + .03 * k); ostinato(t, min(e, 59.6), [q + 12 for q in ch[1:]], .14, .13 + .02 * k, 2400, .6)
put(mus, pad([26, 38], 3.0, 380, .1, 1.8), 60.9, .5)
# ================= effects on the cuts and key words
W = lambda t, g=.5, p=0, **k: put(fx, whoosh(**k), t - k.get('d', .5) * k.get('pk', .6), g, p, .25)
for t in (.5, 1.0): put(fx, blip(1320, .03), t - .5 + .02, .12)
put(fx, boom(3, 32, .5), .8, .75, 0, .4); put(fx, riser(1.0), 2.9, .28); put(fx, boom(2.6, 38), c('final', 'replacement'), .8, 0, .3); put(fx, glitch(.35), c('final', 'replacement'), .16); put(fx, data(1.0), 3.9, .10)
W(5.1, .6, -.3); 
for i in range(1, 8): W(5.03 + .1 + i * (7.36 - 5.03 - .1) / 7 - .06, .2, -.3 + .1 * i, d=.24, a=700, b=3600); put(fx, tick(), 5.13 + i * .319, .2, .2)
W(7.85, .5, 0, d=.8, a=150, b=3000, pk=.7)
for i, d in enumerate([.02, .3, .5, .7, .9, 1.05]): put(fx, clack(), c('doors', 'opens') + d, .42 - .05 * i, [0, -.6, .6, -.8, .8, 0][i], .8); put(fx, boom(1.0, 60, .4), c('doors', 'opens') + d + .05, .34 - .04 * i, 0, .5)
put(fx, riser(1.2, 200, 9000), 8.45, .34); put(fx, boom(2.6, 40, .3), 9.62, .6, 0, .5); wn = sweepf(nz(3.4), 500, 1100, 2) * np.sin(np.pi * T(3.4) / 3.4) * (1 + .4 * np.sin(2 * np.pi * .8 * T(3.4))); put(fx, wn, 9.65, .22)
put(fx, blip(980, .06), 11.25, .16, .4, .4); put(fx, blip(1470, .08), 11.6, .2, .4, .5); W(13.2, .4)
for i in range(26): put(fx, blip(500 + i * 48, .02), 13.5 + i * .055, .06, R.uniform(-.6, .1), .3)
put(fx, data(1.2, 40), 14.55, .10); put(fx, glass(84), 15.75, .16, .3, .6); W(16.35, .45, 0, d=.4)
for i in range(46): put(fx, clack(), c('work', 'rebrands') + .15 + i * .014 + R.uniform(0, .01), .17, R.uniform(-.8, 0), .15)
W(18.05, .5); put(fx, data(1.0, 50), 18.0, .08); put(fx, riser(1.2, 100, 3000), 18.75, .22); put(fx, boom(3, 36), c('dimension', 'dimension'), .7, 0, .5); W(19.4, .3, 0, d=1.4, a=100, b=1500, pk=.4)
put(fx, whoosh(.5, 3000, 200, .2), 22.85, .3); W(23.45, .22, .5, d=.18, a=900, b=3000); W(23.72, .22, -.5, d=.18, a=900, b=3000); put(fx, boom(2.2, 30, 1.4), c('scary', 'scary') + .03, .95, 0, .5); put(fx, glitch(.22), c('scary', 'scary') + .03, .2)
for t in (23.1, 24.55, 25.0): put(fx, heart(), t, .5)
W(25.6, .35, 0, d=1.1, a=300, b=7000, pk=.5); put(fx, whoosh(.3, 6000, 500, .15), c('beautiful', 'together') + .25, .4, 0, .4); put(fx, boom(1.2, 46), c('beautiful', 'together') + .35, .4)
for i in range(3): put(fx, heart(), c('hatelove', 'hate') + i * .62, .75)
put(fx, clack(), c('hatelove', 'hate') + .05, .6, -.4, .2); put(fx, clack(), c('hatelove', 'hate') + .42, .6, .4, .2); W(29.72, .45, 0, d=.4); W(31.8, .55, 0, d=.9, a=200, b=6500, pk=.88)
put(fx, boom(1.8, 40, 1.4), 31.88, .8)
for i in range(38): put(fx, tick(1700, .004), 32.25 + .85 * (1 - (1 - i / 38) ** (1 / 3)), .2, .5)
hu = c('destroy', 'humanity') + .28; put(fx, boom(3.4, 27, 2.), hu, 1.15, 0, .7); put(fx, filt(nz(2.6), 'lowpass', 900) * ad(int(2.6 * SR), .01, .7), hu, .55, 0, .3); put(fx, filt(nz(2.2), 'highpass', 3500) * ad(int(2.2 * SR), .25, .5), hu + .1, .1, .5)
t = T(1.6); put(fx, np.sin(2 * np.pi * 3520 * t) * np.exp(-t / .5) * .6, hu + .1, .045)
put(fx, whoosh(1.0, 200, 4000, .55), 34.95, .4, 0, .4)
for i, t in enumerate([35.75, 36.55, 36.95, 37.05, 37.35, 37.5, 37.7]): put(fx, blip([523, 587, 659, 784, 880, 988, 1175][i], .08), t, .15, -.2 + .08 * i, .5)
put(fx, whoosh(1.9, 160, 4200, .35), 37.85, .5, 0, .3); put(fx, boom(2.4, 38, .3), 37.95, .5, 0, .4)
W(40.0, .4); W(42.75, .5, 0, d=.8, a=200, b=5000, pk=.85); ca = c('came', 'came'); put(fx, boom(1.2, 58, 1.6), ca + .47, .7, .3, .3); put(fx, clack(), ca + .46, .9, .3, .5); put(fx, clack(), ca + .62, .35, .3, .5)
sw = c('saw', 'saw'); put(fx, glitch(.24), 45.18, .2); put(fx, whoosh(.9, 6000, 700, .3), sw - .05, .3, 0, .2)
for i in range(15): put(fx, blip(1900 if i % 3 else 1500, .018), sw + .02 + i * .05, .09, .7 - i * .09, .2)
cq = c('conq', 'conquered'); put(fx, boom(3.4, 31, 1.2), cq + .03, 1.0, 0, .5); put(fx, whoosh(2.2, 120, 3800, .5), cq, .35, 0, .4)
for i in range(16): put(fx, blip(700 + 45 * i, .04), cq + .77 + i * .045, .08, -.6 + i * .08, .5)
W(50.55, .55); W(53.08, .55, 0, d=.6); W(54.9, .55); W(57.2, .5); put(fx, data(1.6, 34), 51.0, .06, -.3)
for t, g in ((c('minds', 'minds'), .7), (c('knowledge', 'knowledge'), .75), (c('possib', 'possib'), .8), (c('ourwork', 'work'), 1.0)): put(fx, boom(2.0, 38, 1.3), t + .02, g, 0, .35)
put(fx, data(1.0, 45), 53.3, .06, .3); put(fx, whoosh(1.1, 7000, 300, .2), c('ourwork', 'work') + .15, .28, 0, .3)
for i in range(4): put(fx, boom(.8, 70, 1.), 60.02 + i * .1, .4, -.5 + i * .33, .2)
put(fx, riser(.75, 300, 8000), 60.42, .35); put(fx, boom(3.2, 30, .8), 61.15, 1.0, 0, .7)
for t in (61.6, 62.1, 62.6): put(fx, blip(1320, .03), t, .1, 0, .4)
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
