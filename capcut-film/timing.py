"""Places the cuts from the word timings.  python timing.py -> build/cuts.json   (2 = flat 2D, 3 = 3D)"""
import json
N = json.load(open('build/timeline.json')); S = {p['id']: p['t0'] for p in N['phrases']}; D = N['duration']
C = [['interro', 0, None, 0, '3'], ['desk', S['a2'] - .2, 'fade', .4, '3'], ['slam', S['a3'] - .06, 'cut', 0, '2'], ['podium', S['b1'] - .2, 'fade', .35, '3'], ['studio', S['b2'] - .15, 'whip', .35, '2'], ['tags', S['b3'] - .15, 'fade', .3, '2'], ['hype', S['b4'] - .15, 'cut', 0, '3'], ['shop', S['b5'] - .15, 'fade', .3, '3'],
 ['plansA', S['c1'] - .25, 'fade', .4, '3'], ['plansB', S['c5'] - .2, 'cut', 0, '3'], ['plansC', S['c7'] - .2, 'fade', .3, '3'], ['calc', S['c8'] - .2, 'cut', 0, '3'], ['brain', S['c9'] - .15, 'whip', .35, '2'], ['boss', S['d1'] - .2, 'cut', 0, '2'], ['trap', S['d2'] - .2, 'fade', .3, '2'], ['pocket', S['d3'] - .1, 'cut', 0, '2'], ['dial', S['d4'] - .15, 'whipup', .35, '2'], ['shred', S['d5'] - .2, 'fade', .3, '3'], ['plate', S['d6'] - .2, 'cut', 0, '3'],
 ['map', S['e1'] - .3, 'fade', .4, '2'], ['pallets', S['e2'] - .2, 'fade', .35, '3'], ['chat', S['e3'] - .2, 'fade', .3, '2'], ['slots', S['e4'] - .2, 'cut', 0, '3'], ['grid', S['f1'] - .3, 'fade', .3, '2'], ['wall', S['f2'] - .15, 'cut', 0, '3'], ['apps', S['g1'] - .3, 'whip', .35, '2'], ['search', S['h1'] - .2, 'fade', .3, '2'], ['wmark', S['h2'] - .1, 'cut', 0, '2'], ['clean', S['i1'] - .2, 'fade', .35, '2'], ['road', S['i2'] - .1, 'cut', 0, '3'],
 ['city', S['j1'] - .3, 'fade', .4, '2'], ['storm', S['j2'] - .2, 'fade', .3, '3'], ['build', S['k1'] - .3, 'fade', .35, '2'], ['free', S['k2'] - .2, 'fade', .4, '3']]
json.dump(C, open('build/cuts.json', 'w')); T = {}
for i, c in enumerate(C): e = C[i + 1][1] if i + 1 < len(C) else D; T[c[4]] = T.get(c[4], 0) + e - c[1]; print(f"{c[4]} {c[0]:8}{c[1]:7.2f}{e - c[1]:6.1f}s", end='\n' if i % 6 == 5 else ' | ')
print({k: f'{100 * v / D:.0f} %' for k, v in T.items()})
