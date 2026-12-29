"""Sentences with word times, the cuts, and the loudness of the voice for the microphone scene.  python timing.py"""
import json, re, numpy as np, wave
W = json.load(open('build/words_raw.json')); L = json.load(open('build/cutlist.json')); GO = [q[2] + .05 for q in L]; EN = [q[2] + q[1] - q[0] - .09 for q in L]
T = [('a1', "Hey, I'm Finnley and this is my YouTube channel."), ('a2', "On my channel, you will find a combination of entertainment and autism."), ('b1', "Since I'm 8 years old, since I was so little, I created videos for social media."), ('b2', "It was always my dream to make a career out of it."),
 ('c1', "Like people always say they want to become firefighters or teachers or taxi drivers."), ('c2', "But in my case, I never knew what I wanted to be in the future."), ('c3', "I had no dream job."), ('c4', "I just wanted to live. That's all."), ('d1', "But despite that, content creation was always a big part of me."),
 ('e1', "People don't call this a career, but I call this a profession."), ('e2', "And even if I just get 10 subscribers, then my goal is to entertain the 10 subscribers."), ('e3', "You know what I mean?"), ('f1', "Content creation is just me."), ('f2', "This is who I really am."), ('g1', "Of course money is good, but I'm just doing it for the love of the game."),
 ('h1', "On this channel I will do essays about topics I find interesting."), ('h2', "Just so simple."), ('i1', "I just do what I want."), ('i2', "I just want to speak my mind. That's who I am."), ('j1', "I don't adapt to any trend. I'm walking my own lane."), ('j2', "I'm making my own garden."), ('k1', "YouTube is just so much childhood."), ('k2', "It was always a big part of me."),
 ('l1', "Being creative, being an artist and embracing my ideas."), ('l2', "It's all beautiful."), ('m1', "If you are interested in what's coming on this channel,"), ('m2', "you can subscribe and also activate the bell for sure."), ('m3', "Or else you won't get any notifications.")]
n = lambda s: re.sub(r'[^a-z0-9]', '', s.lower()); A = [(n(i), w) for i, w, _ in [(q[0], q[1], q[2]) for q in W]]; P = []; k = 0
def snap(t):  # a word cannot start in a pause: move it to the start of the next spoken piece
    for a, b, c in zip(GO, EN, GO[1:] + [1e9]):
        if a - .12 <= t < b: return max(t, a)
        if b <= t < c: return c if c < 1e8 else t
    return max(t, GO[0])
import difflib
flat = [(i, w) for i, s in T for w in s.split()]; sm = difflib.SequenceMatcher(None, [n(w) for _, w in flat], [a for a, _ in A], autojunk=False); at = [None] * len(flat)
for a, b, l in sm.get_matching_blocks():
    for j in range(l): at[a + j] = snap(A[b + j][1])
FIX = {('f2', 0): 45.57, ('e1', 3): 32.55}
for j, (i, w) in enumerate(flat):
    q = (i, j - next(x for x, f in enumerate(flat) if f[0] == i))
    if q in FIX: at[j] = FIX[q]
for j in range(len(at)):
    if at[j] is None: nx = next((x for x in range(j, len(at)) if at[x] is not None), None); p = at[j - 1] if j else GO[0]; at[j] = p + ((at[nx] - p) / (nx - j + 1) if nx else .25)
for j in range(1, len(at)): at[j] = max(at[j], at[j - 1] + .04)
j = 0
for i, s in T:
    w = s.split(); ws = [[re.sub(r"[^A-Za-z0-9']", '', x), round(at[j + q], 3)] for q, x in enumerate(w)]; j += len(w); P.append(dict(id=i, text=s, t0=ws[0][1], words=ws))
for a, p in enumerate(P): nx = P[a + 1]['t0'] if a + 1 < len(P) else 1e9; p['t1'] = round(max([e for e in EN if e <= nx + .02 and e > p['words'][-1][1]] or [nx - .05]), 3)
D = 89.0; json.dump(dict(duration=D, phrases=P), open('build/timeline.json', 'w'))
for p in P: print(p['id'], p['t0'], p['t1'], ' '.join(f'{a}@{b}' for a, b in p['words']))
w = wave.open('build/voice.wav'); a = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, w.getnchannels()).mean(1) / 32768; h = 800; e = np.sqrt((a[:len(a) // h * h].reshape(-1, h) ** 2).mean(1)); json.dump([round(float(v), 3) for v in np.clip(e / .32, 0, 1)], open('build/env.json', 'w'))
S = {p['id']: p['t0'] for p in P}
C = [['desk', 0, None, 0, 'C'], ['venn', S['a2'] - .10, 'fade', .3, 'I'], ['kid', S['b1'] - .15, 'fade', .35, 'C'], ['stars', S['b2'] - .2, 'fade', .35, 'I'], ['jobs', S['c1'] - .2, 'whip', .35, 'I'], ['form', S['c2'] - .2, 'fade', .3, 'C'], ['hill', S['c4'] - .15, 'fade', .3, 'C'], ['part', S['d1'] - .15, 'fade', .3, 'I'], ['stamp', S['e1'] - .15, 'cut', 0, 'C'],
     ['cinema', next(q[1] for q in P[10]['words'] if q[0] == 'if') + .06, 'fade', .3, 'C'], ['faces', next(q[1] for q in P[10]['words'] if q[0] == 'then') - .12, 'cut', 0, 'C'], ['me', S['f1'] - .15, 'fade', .3, 'C'], ['game', S['g1'] - .15, 'cut', 0, 'I'], ['topics', S['h1'] - .12, 'fade', .3, 'I'], ['simple', S['h2'] - .12, 'cut', 0, 'I'], ['mic', S['i1'] - .15, 'fade', .3, 'C'],
     ['lane', S['j1'] - .15, 'fade', .3, 'I'], ['garden', S['j2'] - .18, 'fade', .3, 'C'], ['crt', S['k1'] - .1, 'fade', .3, 'C'], ['shadow', S['k2'] - .15, 'cut', 0, 'C'], ['art', S['l1'] - .15, 'whip', .35, 'I'], ['coming', S['m1'] - .1, 'fade', .3, 'I'], ['sub', S['m2'] - .15, 'cut', 0, 'C'], ['phone', S['m3'] - .15, 'fade', .4, 'C']]
json.dump(C, open('build/cuts.json', 'w')); R = {}
for i, c in enumerate(C): e = C[i + 1][1] if i + 1 < len(C) else D; R[c[4]] = R.get(c[4], 0) + e - c[1]; print(f"{c[4]} {c[0]:8}{c[1]:7.2f}{e - c[1]:6.1f}s", end='\n' if i % 6 == 5 else ' | ')
print({k: f'{100 * v / D:.0f} %' for k, v in R.items()})
