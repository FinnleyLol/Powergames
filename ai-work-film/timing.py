"""Places the cuts from the word timings.  python timing.py -> build/cuts.json   (2D = flat motion design, M = 3D infographic, E = cinematic 3D)"""
import json
N = json.load(open('build/timeline.json')); S = {p['id']: p['t0'] for p in N['phrases']}; D = N['duration']
C = [['field', 0, None, 0, 'M'], ['stream', S['b1'] - .45, 'iris', .7, '2D'], ['head', S['c1'] - .55, 'dip', .8, 'E'], ['line', S['d1'] - .5, 'fade', .6, '2D'], ['world', S['e1'] - .55, 'zoom', .8, '2D'], ['bundle', S['f1'] - .5, 'fade', .7, 'M'],
     ['ladder', S['g1'] - .6, 'dip', .9, 'E'], ['desks', S['h1'] - .55, 'fade', .7, '2D'], ['gap', S['i1'] - .6, 'split', .9, 'M'], ['human', S['j1'] - .6, 'dip', .9, 'E'], ['scale', S['k1'] - .5, 'fade', .7, '2D'], ['weave', S['l1'] - .6, 'dip', .9, 'E']]
json.dump(C, open('build/cuts.json', 'w')); fl = 0
for i, c in enumerate(C): e = C[i + 1][1] if i + 1 < len(C) else D; fl += (e - c[1]) * (c[4] == '2D'); print(f"{c[4]:3}{c[0]:8}{c[1]:7.2f}{e - c[1]:6.1f}s")
print('flat 2D', round(100 * fl / D), '%')
