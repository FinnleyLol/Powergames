"""Places the cuts from the word timings.  python timing.py -> build/cuts.json   (I = icon diagram, D = 3D infographic or tactile, C = cinematic 3D)"""
import json
N = json.load(open('build/timeline.json')); S = {p['id']: p['t0'] for p in N['phrases']}; D = N['duration']
C = [['nightshop', 0, None, 0, 'C'], ['japan', S['b1'] - .4, 'fade', .5, 'I'], ['empty', S['b3'] - .4, 'cut', 0, 'D'], ['fridge', S['c1'] - .5, 'fade', .5, 'C'], ['rollout', S['c2'] - .4, 'whip', .4, 'I'], ['robot', S['c3'] - .5, 'zoom', .5, 'C'],
     ['hundred', S['d1'] - .4, 'fade', .4, 'I'], ['slip', S['d2'] - .4, 'cut', 0, 'C'], ['headset', S['d3'] - .35, 'cut', 0, 'C'], ['route', S['d4'] - .35, 'fade', .4, 'D'], ['sync', S['d5'] - .4, 'fade', .4, 'C'], ['fifty', S['d6'] - .4, 'zoom', .5, 'I'], ['pay', S['d7'] - .35, 'cut', 0, 'D'],
     ['morning', S['e1'] - .5, 'fade', .6, 'C'], ['order', S['e2'] - .4, 'whip', .4, 'I'], ['rain', S['e3'] - .35, 'whipup', .4, 'I'], ['half', S['e4'] - .4, 'whip', .4, 'I'], ['press', S['e5'] - .3, 'cut', 0, 'C'],
     ['bin', S['f1'] - .4, 'whip', .4, 'I'], ['rice', S['f2'] - .35, 'cut', 0, 'D'], ['section', S['g1'] - .5, 'fade', .5, 'C'], ['filled', S['h1'] - .45, 'fade', .5, 'D'], ['hall', S['h2'] - .45, 'cut', 0, 'C'], ['dawn', 150.0, 'fade', .8, 'C']]
json.dump(C, open('build/cuts.json', 'w')); T = {}
for i, c in enumerate(C): e = C[i + 1][1] if i + 1 < len(C) else D; T[c[4]] = T.get(c[4], 0) + e - c[1]; print(f"{c[4]} {c[0]:10}{c[1]:7.2f}{e - c[1]:6.1f}s")
print({k: f'{100 * v / D:.0f} %' for k, v in T.items()})
