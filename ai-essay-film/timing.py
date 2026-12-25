"""Maps the film's time to the time the original shots were animated in (assets/v1/timeline.json) and places the cuts.
   python timing.py -> build/timing.json"""
import json, numpy as np
from scipy.interpolate import PchipInterpolator
O = json.load(open('assets/v1/timeline.json')); N = json.load(open('build/timeline.json'))
a, b = [0.], [0.]
for p, q in zip(N['phrases'], O['phrases']):
    a.append(p['t0']); b.append(q['t0'])
    if p['id'] == 'work': a += [p['words'][1][1], p['words'][2][1]]; b += [q['words'][1][1], q['words'][2][1] + .3]
    a.append(p['t1']); b.append(q['t1'])
a.append(N['duration']); b.append(O['duration'])
f = PchipInterpolator(a, b); t = np.arange(0, N['duration'] + 1, 1 / 60); w = np.maximum.accumulate(f(np.minimum(t, N['duration'])))
inv = lambda x: float(np.interp(x, w, t))
nt = {p['id']: p for p in N['phrases']}; S = lambda i: nt[i]['t0']
# scene, start, transition, length, animated in the original time?
C = [['genesis', 0, None, 0, 1], ['gallery', inv(4.98), 'whip', .34, 1], ['doors', inv(7.72), 'fade', .26, 1], ['world', inv(9.6), 'cut', 0, 1], ['protein', inv(13.02), 'iris', .6, 1],
     ['computer', inv(16.28), 'slats', .5, 1], ['dimension', nt['work']['words'][3][1] - .05, 'whipup', .34, 1], ['eye', inv(22.95), 'dip', .6, 1], ['toggle', S('hatelove') - .75, 'dip', .6, 0], ['destroy', inv(31.86), 'cut', 0, 1],
     ['revolution', inv(35.38), 'burn', .65, 1], ['caesar', inv(39.92), 'fade', .4, 1], ['verbs', S('came') - .42, 'cut', 0, 0], ['conquered', S('conq') + .02, 'fade', .2, 1], ['minds', inv(50.42), 'whip', .34, 1], ['wall', S('knowledge') - 1.25, 'fade', .3, 0]]
json.dump(dict(cuts=C, step=1 / 60, warp=[round(float(x), 5) for x in w]), open('build/timing.json', 'w'))
for i, c in enumerate(C): e = C[i + 1][1] if i + 1 < len(C) else N['duration']; print(f"{c[0]:11}{c[1]:7.2f} {e - c[1]:6.2f}s", '' if c[4] else '  editorial')
ed = sum((C[i + 1][1] if i + 1 < len(C) else N['duration'] - 4) - c[1] for i, c in enumerate(C) if not c[4]); print('editorial share', round(ed / N['duration'] * 100), '%'); r = np.diff(w) * 60; print('speed of the original shots', r.min().round(2), r.mean().round(2), r.max().round(2))
