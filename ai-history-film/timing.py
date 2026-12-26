"""Places the cuts from the word timings.  python timing.py -> build/cuts.json   (I = diagram or infographic, C = cinematic 3D)"""
import json
N = json.load(open('build/timeline.json')); S = {p['id']: p['t0'] for p in N['phrases']}; D = N['duration']
def W(i, w, n=1): return [q[1] for p in N['phrases'] if p['id'] == i for q in p['words'] if q[0].lower().startswith(w)][n - 1]
C = [['corridor', 0, None, 0, 'C'], ['logic', S['b1'] - .5, 'fade', .6, 'I'], ['pascal', S['c1'] - .5, 'fade', .5, 'C'], ['engine', S['d1'] - .5, 'fade', .5, 'C'], ['ada', S['d2'] - .3, 'cut', 0, 'C'], ['holes', W('d2', 'potentially') - .4, 'fade', .5, 'I'],
     ['century', S['e1'] - .5, 'fade', .5, 'I'], ['neuron', S['f1'] - .5, 'fade', .5, 'I'], ['turing', S['g1'] - .5, 'fade', .5, 'C'], ['paper', S['h1'] - .45, 'cut', 0, 'C'], ['test', S['h2'] - .5, 'fade', .5, 'I'], ['giant', S['h3'] - .45, 'cut', 0, 'C'], ['dream', S['h4'] - .3, 'fade', .5, 'I'],
     ['campus', S['i1'] - .5, 'fade', .6, 'C'], ['table', S['i2'] - .3, 'cut', 0, 'C'], ['names', S['i3'] - .3, 'cut', 0, 'C'], ['proposal', S['i4'] - .4, 'fade', .4, 'C'], ['proof', S['j1'] - .5, 'fade', .5, 'I'], ['optimism', S['j3'] - .45, 'whip', .4, 'I'], ['percep', S['k1'] - .5, 'fade', .5, 'I'],
     ['eliza', S['l1'] - .5, 'fade', .5, 'C'], ['rules', S['l2'] - .4, 'fade', .4, 'I'], ['empty', S['l3'] - .4, 'fade', .5, 'C'], ['shakey', S['m1'] - .5, 'fade', .5, 'C'], ['alarm', S['n1'] - .5, 'cut', 0, 'C'], ['gap', S['n2'] - .4, 'fade', .4, 'I'], ['hard', S['n3'] - .4, 'whip', .4, 'I'],
     ['funds', S['o1'] - .4, 'fade', .5, 'I'], ['snow', S['o2'] - .45, 'fade', .6, 'C'], ['expert', S['q1'] - .5, 'fade', .5, 'I'], ['office', S['q3'] - .4, 'fade', .5, 'C'], ['piles', S['r1'] - .4, 'cut', 0, 'C'], ['crash', S['r2'] - .4, 'fade', .5, 'I'], ['night', S['s1'] - .5, 'fade', .6, 'C'],
     ['chess', S['t1'] - .5, 'fade', .5, 'C'], ['tree', S['t3'] - .4, 'fade', .5, 'I'], ['globe', S['u1'] - .5, 'fade', .5, 'I'], ['learn', S['u2'] - .4, 'fade', .4, 'I'], ['errors', S['v1'] - .4, 'fade', .5, 'I'], ['deep', S['v3'] - .4, 'fade', .5, 'I'], ['racks', S['w1'] - .4, 'fade', .4, 'C'],
     ['sign', S['x1'] - .4, 'fade', .4, 'C'], ['go', S['x2'] - .35, 'fade', .4, 'C'], ['attention', S['y1'] - .5, 'fade', .5, 'I'], ['base', S['y2'] - .4, 'fade', .5, 'I'], ['cubes', S['z1'] - .4, 'fade', .5, 'I'], ['move', S['z2'] - .45, 'fade', .5, 'I'], ['final', S['z3'] - .5, 'fade', .6, 'C']]
json.dump(C, open('build/cuts.json', 'w')); T = {}
for i, c in enumerate(C): e = C[i + 1][1] if i + 1 < len(C) else D; T[c[4]] = T.get(c[4], 0) + e - c[1]; print(f"{c[4]} {c[0]:10}{c[1]:7.2f}{e - c[1]:6.1f}s", end='\n' if i % 4 == 3 else '  | ')
print({k: f'{100 * v / D:.0f} %' for k, v in T.items()})
