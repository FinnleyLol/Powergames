"""Places the cuts from the word timings.  python timing.py -> build/cuts.json   (kind: M = motion graphics / 3D, E = 2.5D editorial)"""
import json
N = json.load(open('build/timeline.json')); S = {p['id']: p['t0'] for p in N['phrases']}
C = [['cold', 0, None, 0, 'E'], ['towers', S['t1'] - .25, 'cut', 0, 'M'], ['bill', S['b1'] - .35, 'fade', .5, 'E'], ['zoomout', S['d1'] - .5, 'iris', .6, 'M'], ['iceberg', S['c1'] - .4, 'whipup', .36, 'M'],
     ['meter', S['u1'] - .5, 'dip', .6, 'E'], ['crowd', S['m1'] - .35, 'zoom', .4, 'M'], ['hall', S['e1'] - .4, 'fade', .4, 'M'], ['desk', S['e3'] - .4, 'dip', .5, 'E'], ['tank', S['w1'] - .55, 'slats', .5, 'M'],
     ['tag', S['f1'] - .5, 'dip', .6, 'E'], ['quote', S['s1'] - .5, 'whip', .36, 'E'], ['pressure', S['p1'] - .5, 'iris', .6, 'M'], ['chips', S['i1'] - .5, 'dip', .6, 'E'], ['roulette', S['i2'] - .3, 'fade', .5, 'M'],
     ['runway', S['r1'] - .5, 'dip', .6, 'M'], ['bubble', S['n1'] - .5, 'burn', .7, 'M'], ['breaker', S['x1'] - .7, 'cut', 0, 'E'], ['cheaper', S['h1'] - .5, 'burn', .6, 'M'], ['bridge', S['g1'] - .5, 'split', .4, 'M'],
     ['history', S['z1'] - .5, 'dip', .6, 'E'], ['final', S['z2'] - .4, 'fade', .6, 'E']]
json.dump(C, open('build/cuts.json', 'w')); D = N['duration']; ed = 0
for i, c in enumerate(C):
    e = C[i + 1][1] if i + 1 < len(C) else D; ed += (e - c[1]) * (c[4] == 'E'); print(f"{c[4]} {c[0]:9}{c[1]:7.2f}{e - c[1]:6.1f}s")
print('editorial', round(100 * ed / D), '%')
