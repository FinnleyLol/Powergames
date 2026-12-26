"""Places the cuts from the word timings.  python timing.py -> build/cuts.json   (I = icon diagram, D = 3D infographic or tactile, C = cinematic 3D)"""
import json
N = json.load(open('build/timeline.json')); S = {p['id']: p['t0'] for p in N['phrases']}; D = N['duration']
W = lambda i, w: next(q[1] for p in N['phrases'] if p['id'] == i for q in p['words'] if q[0].lower().startswith(w))
C = [['gone', 0, None, 0, 'C'], ['toilet', S['b1'] - .4, 'fade', .5, 'C'], ['scan', S['b2'] - .4, 'whip', .4, 'I'], ['result', S['b3'] - .35, 'whipup', .4, 'I'], ['washer', S['c1'] - .5, 'fade', .5, 'C'], ['cycle', S['c2'] - .4, 'zoom', .5, 'I'],
     ['bikes', S['d1'] - .5, 'fade', .5, 'D'], ['driver', S['e1'] - .5, 'fade', .5, 'C'], ['cat', S['f1'] - .5, 'fade', .5, 'C'], ['sushi', S['f2'] - .4, 'whip', .4, 'I'], ['chain', S['g1'] - .45, 'whipup', .4, 'I'], ['factory', S['g3'] - .4, 'fade', .4, 'C'],
     ['science', S['h1'] - .4, 'fade', .5, 'I'], ['review', S['h3'] - .4, 'cut', 0, 'D'], ['care', S['i1'] - .5, 'fade', .6, 'C'], ['people', S['j1'] - .45, 'cut', 0, 'I'], ['desks', S['j3'] - .45, 'fade', .5, 'D'],
     ['clean', S['k1'] - .35, 'cut', 0, 'C'], ['ontime', W('k1', 'on') - .75, 'cut', 0, 'C'], ['works', W('k1', 'works') - .72, 'cut', 0, 'C'], ['home', S['k2'] - .65, 'fade', .7, 'C']]
json.dump(C, open('build/cuts.json', 'w')); T = {}
for i, c in enumerate(C): e = C[i + 1][1] if i + 1 < len(C) else D; T[c[4]] = T.get(c[4], 0) + e - c[1]; print(f"{c[4]} {c[0]:10}{c[1]:7.2f}{e - c[1]:6.1f}s")
print({k: f'{100 * v / D:.0f} %' for k, v in T.items()})
