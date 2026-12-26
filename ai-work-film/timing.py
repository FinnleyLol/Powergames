"""Places the cuts from the word timings.  python timing.py -> build/cuts.json   (I = icon diagram, D = 3D infographic or tactile, C = cinematic 3D)"""
import json
N = json.load(open('build/timeline.json')); S = {p['id']: p['t0'] for p in N['phrases']}; D = N['duration']
W = lambda i, w: next(q[1] for p in N['phrases'] if p['id'] == i for q in p['words'] if q[0].lower().startswith(w))
C = [['field', 0, None, 0, 'C'], ['harvest', S['a2'] - .25, 'cut', 0, 'I'], ['belt', S['b1'] - .3, 'whip', .4, 'I'], ['flaps', S['b2'] - .25, 'whipup', .4, 'I'], ['muscle', S['c1'] - .5, 'fade', .5, 'C'], ['takeover', S['c2'] - .45, 'cut', 0, 'C'],
     ['sheet', S['d1'] - .5, 'fade', .45, 'I'], ['night', S['d6'] - .35, 'cut', 0, 'C'], ['feed', W('d6', 'and') - .2, 'zoom', .5, 'I'], ['exposed', S['e1'] - .5, 'fade', .5, 'D'], ['atlas', S['e2'] - .45, 'cut', 0, 'D'], ['ring', S['f1'] - .4, 'whip', .4, 'I'],
     ['two', S['f4'] - .45, 'fade', .5, 'C'], ['firm', S['g1'] - .45, 'fade', .5, 'C'], ['ads', S['g2'] - .45, 'cut', 0, 'D'], ['string', W('g2', 'the#') if 0 else 88.75, 'whip', .4, 'D'], ['tree', S['g3'] - .4, 'fade', .4, 'I'], ['hall', S['h1'] - .45, 'cut', 0, 'D'],
     ['chat', 112.5, 'whipup', .4, 'I'], ['seats', S['i1'] - .4, 'cut', 0, 'D'], ['places', S['i3'] - .4, 'fade', .4, 'I'], ['care', S['j1'] - .5, 'fade', .6, 'C'], ['sign', S['j3'] - .4, 'cut', 0, 'C'], ['shake', S['j4'] - .6, 'cut', 0, 'C'], ['tug', S['k1'] - .4, 'whip', .4, 'I'], ['replace', S['l1'] - .45, 'fade', .5, 'C'], ['people', S['l2'] - .4, 'fade', .6, 'C']]
json.dump(C, open('build/cuts.json', 'w')); T = {}
for i, c in enumerate(C): e = C[i + 1][1] if i + 1 < len(C) else D; T[c[4]] = T.get(c[4], 0) + e - c[1]; print(f"{c[4]} {c[0]:9}{c[1]:7.2f}{e - c[1]:6.1f}s")
print({k: f'{100 * v / D:.0f} %' for k, v in T.items()})
