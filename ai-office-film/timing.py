"""Places the cuts from the word timings.  python timing.py -> build/cuts.json   (I = icon diagram, D = 3D infographic or tactile, C = cinematic 3D)"""
import json
N = json.load(open('build/timeline.json')); S = {p['id']: p['t0'] for p in N['phrases']}; D = N['duration']
W = lambda i, w: next(q[1] for p in N['phrases'] if p['id'] == i for q in p['words'] if q[0].lower().startswith(w))
C = [['safe', 0, None, 0, 'C'], ['moved', S['b1'] - .45, 'cut', 0, 'I'], ['quarter', S['b2'] - .4, 'whip', .4, 'I'], ['heat', W('b2', 'and') - .3, 'whipup', .4, 'I'], ['text', S['c1'] - .4, 'whip', .4, 'I'], ['quiet', S['d1'] - .45, 'fade', .5, 'I'],
     ['support', S['d3'] - .45, 'fade', .5, 'D'], ['record', S['e1'] - .5, 'fade', .5, 'C'], ['women', S['f1'] - .45, 'cut', 0, 'I'], ['manila', S['f3'] - .4, 'fade', .5, 'I'], ['boxes', S['g1'] - .5, 'fade', .5, 'D'],
     ['boss', S['h1'] - .4, 'whip', .4, 'I'], ['report', S['h2'] - .4, 'fade', .4, 'D'], ['regret', S['h3'] - .4, 'whipup', .4, 'I'], ['board', S['i1'] - .45, 'cut', 0, 'D'], ['leave', S['i2'] - .5, 'fade', .5, 'C'], ['lights', S['i3'] - .5, 'fade', .5, 'C']]
json.dump(C, open('build/cuts.json', 'w')); T = {}
for i, c in enumerate(C): e = C[i + 1][1] if i + 1 < len(C) else D; T[c[4]] = T.get(c[4], 0) + e - c[1]; print(f"{c[4]} {c[0]:10}{c[1]:7.2f}{e - c[1]:6.1f}s")
print({k: f'{100 * v / D:.0f} %' for k, v in T.items()})
