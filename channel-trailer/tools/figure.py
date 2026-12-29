"""Builds posed people from MakeHuman data (CC0) as plain meshes for three.js.
   python figure.py <data dir> <out dir>"""
import json, sys, os, numpy as np
R, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True); J = lambda p: json.load(open(p)); PK = R + '/npm/md/package/'; TG = np.load(R + '/x/makehuman/data/targets.npz'); POSES = {}
def mesh(d):
    f = np.array(d['faces']); i = 0; q, uv, m = [], [], []
    while i < len(f):
        t = f[i]; n = 4 if t & 1 else 3; a = f[i + 1:i + 1 + n]; i += 1 + n; mt = 0
        if t & 2: mt = f[i]; i += 1
        u = [0] * n
        if t & 8: u = f[i:i + n]; i += n
        if n == 3: a = np.append(a, a[2]); u = np.append(u, u[2])
        q.append(a); uv.append(u); m.append(mt)
    return np.array(d['vertices']).reshape(-1, 3), np.array(q), np.array(uv), np.array(m), np.array(d['uvs'][0]).reshape(-1, 2) if d['uvs'] else np.zeros((1, 2))
BD = J(PK + 'public/data/models/human_full_size.json'); BV, BQ, BU, BM, BT = mesh(BD); MN = [m['DbgName'] for m in BD['materials']]; BN = [b['name'] for b in BD['bones']]
SI, SW = np.array(BD['skinIndices']).reshape(-1, 4), np.array(BD['skinWeights']).reshape(-1, 4)
wp = np.zeros((len(BN), 3))
for i, b in enumerate(BD['bones']): wp[i] = np.array(b['pos']) + (wp[b['parent']] if b['parent'] >= 0 else 0)
cubes = {n: np.unique(BQ[BM == k]) for k, n in enumerate(MN) if n.startswith('joint-')}; cn = list(cubes); cc = np.array([BV[cubes[n]].mean(0) for n in cn])
root = min(range(len(cn)), key=lambda k: np.linalg.norm(cc[k] - cc[cn.index('joint-pelvis')])) if 'joint-pelvis' in cn else 0; off = cc[cn.index('joint-pelvis')] - wp[0] if np.linalg.norm(wp[0]) < 1e-6 and 'joint-pelvis' in cn else 0
def body(tg):
    V = BV.copy()
    for n, w in tg.items():
        i, v = TG[f'targets/{n}.index'], TG[f'targets/{n}.vector']; V[i] += v * 1e-3 * w
    return V
def quat(q): x, y, z, w = q; return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
def rot(ax, deg): a = np.radians(deg) / 2; s = np.sin(a); return np.array([s * ax[0], s * ax[1], s * ax[2], np.cos(a)])
def mul(a, b): ax, ay, az, aw = a; bx, by, bz, bw = b; return np.array([aw * bx + ax * bw + ay * bz - az * by, aw * by - ax * bz + ay * bw + az * bx, aw * bz + ax * by - ay * bx + az * bw, aw * bw - ax * bx - ay * by - az * bz])
def joints(V):
    P = np.zeros_like(wp); w0 = wp + off
    for i in range(len(BN)): k = np.argmin(np.linalg.norm(cc - w0[i], axis=1)); P[i] = w0[i] + (V[cubes[cn[k]]].mean(0) - cc[k] if np.linalg.norm(cc[k] - w0[i]) < .25 else 0)
    return P
def joints_from_skin(V):
    # for bodies far from the adult base (a child): every joint moves like the skin around it
    P = np.zeros_like(wp); w0 = wp + off; q = np.unique(BQ[BM == MN.index('body')]); D = V[q] - BV[q]
    for i in range(len(BN)): d = np.linalg.norm(BV[q] - w0[i], axis=1); n = np.argsort(d)[:140]; w = 1 / (d[n] + .15) ** 2; P[i] = w0[i] + (D[n] * w[:, None]).sum(0) / w.sum()
    return P
def skin(P, pose):
    G = [None] * len(BN); T = np.zeros((len(BN), 3)); 
    for i, b in enumerate(BD['bones']):
        p = b['parent']; n = b['name']; r = np.eye(3)
        if n.endswith('____head') and n[:-8] in pose: r = quat(pose[n[:-8]])   # the joint turns, the tail follows
        if p < 0: G[i] = r; T[i] = P[i]
        else: G[i] = G[p] @ r; T[i] = T[p] + G[p] @ (P[i] - P[p])
    return np.array(G), T
def deform(X, si, sw, P, G, T): si = np.where(si < len(BN), si, 0); return sum(sw[:, k, None] * (np.einsum('nij,nj->ni', G[si[:, k]], X - P[si[:, k]]) + T[si[:, k]]) for k in range(4)) / np.maximum(sw.sum(1), 1e-6)[:, None]
def tri(X, Q, U=None, T=None, name=''):
    n = np.zeros_like(X); a, b, c, d = (X[Q[:, k]] for k in range(4)); fn = np.cross(c - a, d - b)
    for k in range(4): np.add.at(n, Q[:, k], fn)
    n /= np.maximum(np.linalg.norm(n, axis=1), 1e-9)[:, None]; idx = np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]); idx = idx[(idx[:, 0] != idx[:, 1]) & (idx[:, 1] != idx[:, 2]) & (idx[:, 0] != idx[:, 2])]
    if U is None: used = np.unique(idx); r = np.full(len(X), -1); r[used] = np.arange(len(used)); return dict(name=name, p=X[used], n=n[used], i=r[idx], u=None)
    UQ = np.concatenate([U[:, [0, 1, 2]], U[:, [0, 2, 3]]]); idx = np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]); key = idx.astype(np.int64) * 1000000 + UQ; un, inv = np.unique(key, return_inverse=True); vi, ui = un // 1000000, un % 1000000; return dict(name=name, p=X[vi], n=n[vi], i=inv.reshape(-1, 3), u=T[ui])
def proxy(kind, n, V):
    p = f'{PK}public/data/proxies/{kind}/{n}/'; f = [q for q in os.listdir(p) if q.endswith('.json')][0]; d = J(p + f); _, Q, U, _, T = mesh(d); r, w, o = np.array(d['ref_vIdxs']), np.array(d['weights']), np.array(d['offsets']); X = (V[r] * w[..., None]).sum(1) + o
    dv = np.array(d['metadata'].get('deleteVerts') or [0]); si, sw = np.array(d['skinIndices']), np.array(d['skinWeights'])
    if len(si) != 4 * len(X): si = np.full((len(X), 4), BN.index('head')); sw = np.tile([1., 0, 0, 0], (len(X), 1))   # hats sit on the head bone
    return X, Q, U, T, si.reshape(-1, 4), sw.reshape(-1, 4), dv
NB = None
EGG = None
def polish(part, X, G):
    # drops the folded inside of mouth and eyes and gives the egg its own normals
    w, N = EGG; f = np.where(w > .02)[0]; hb = G[BN.index('head____head')]; Nw = N @ hb.T; p = part['p']; near = np.where((p[:, 1] > X[f][:, 1].min() - .1))[0]; dd = ((p[near][:, None] - X[f][None]) ** 2).sum(2); k = dd.argmin(1); hit = dd.min(1) < 1e-4; a = near[hit]; b = f[k[hit]]; W = np.zeros(len(p)); W[a] = w[b]; M = part['n'].copy(); M[a] = Nw[b]; n = part['n'] * (1 - W[:, None]) + M * W[:, None]; part['n'] = n / np.maximum(np.linalg.norm(n, axis=1), 1e-6)[:, None]; t = part['i']; g = np.cross(p[t[:, 1]] - p[t[:, 0]], p[t[:, 2]] - p[t[:, 0]]); g /= np.maximum(np.linalg.norm(g, axis=1), 1e-9)[:, None]; bad = (W[t].min(1) > .55) & ((g * M[t].mean(1)).sum(1) < .55); part['i'] = t[~bad]; print('  folds removed', int(bad.sum())); return part
def faceless(V):
    # a tailor's dummy: the front of the head is laid onto a smooth egg, so that eyes, nose and mouth are gone (units: 10 cm)
    q = np.unique(BQ[BM == MN.index('body')]); V1 = V; top0 = V[q][:, 1].max(); F0 = V[q][np.abs(V[q][:, 0]) < .12]; z0 = F0[np.abs(F0[:, 1] - (top0 - .62)) < .06][:, 2].max(); kk = (top0 - F0[(F0[:, 2] > z0 - .4) & (F0[:, 1] > top0 - 2.6)][:, 1].min()) / 2.13; print('  chin', round(kk, 3)); V = V / kk; B = V[q]; top = B[:, 1].max(); at = lambda y, x=.12: B[(np.abs(B[:, 1] - (top - y)) < .06) & (np.abs(B[:, 0]) < x)]; fz = at(.62)[:, 2].max(); ch = at(1.95, .25)[:, 2].max(); side = np.abs(B[(np.abs(B[:, 1] - (top - .75)) < .08)][:, 0]).max(); cz = fz - .98
    d = V - np.array([0, top - 1.02, cz]); up = d[:, 1] > 0; R = np.stack([np.full(len(V), side * .98), np.where(up, 1.02, 1.22), np.full(len(V), .98)], 1); y = np.clip(-d[:, 1] / 1.22, 0, 1); d2 = d.copy(); d2[:, 0] /= 1 - .10 * y; n = np.linalg.norm(d2 / R, axis=1); E = V - d + d2 / np.maximum(n, 1e-6)[:, None] * np.stack([1 - .10 * y, np.ones(len(V)), np.ones(len(V))], 1); E[:, 2] += (ch - fz) * .35 * y ** 2
    sm = lambda x: (lambda t: t * t * (3 - 2 * t))(np.clip(x, 0, 1)); w = sm((d[:, 2] - .10) / .34) * sm((V[:, 1] - (top - 2.16)) / .16) * sm((top - .10 - V[:, 1]) / .2) * (np.abs(V[:, 0]) < side * 1.02); N = (E - (V - d)) / R ** 2; N /= np.linalg.norm(N, axis=1)[:, None]; global EGG; EGG = (w, N); return V1 + (E - V) * w[:, None] * kk
def reach(P, ps, goals):
    # bends shoulder and elbow until the wrist arrives (cyclic coordinate descent); goals in metres, feet at y = 0
    for side, tg in goals.items():
        for _ in range(60):
            for b in ('lowerarm01', 'upperarm01'):
                G, T = skin(P, ps); i = BN.index(f'{b}.{side}____head'); w = BN.index(f'wrist.{side}____head'); g = np.array(tg) * 10 + [0, FLOOR, 0]; u, v = T[w] - T[i], g - T[i]; u, v = u / np.linalg.norm(u), v / np.linalg.norm(v); ax = np.cross(u, v); sn = np.linalg.norm(ax)
                if sn < 1e-5: continue
                pr = G[BD['bones'][i]['parent']]; an = np.degrees(np.arctan2(sn, u @ v)) * .7; ps[f'{b}.{side}'] = mul(rot(pr.T @ (ax / sn), an), ps.get(f'{b}.{side}', np.array([0, 0, 0, 1.])))
    return ps
def untwist(P, ps, keep=.15):
    # turning a limb around its own axis makes simple skinning collapse: keep the swing, drop most of the twist
    out = dict(ps)
    for n in list(ps):
        if not n.startswith(('upperarm', 'lowerarm', 'upperleg', 'lowerleg')): continue
        h, t = BN.index(n + '____head'), BN.index(n); ax = P[t] - P[h]; l = np.linalg.norm(ax)
        if l < 1e-6: continue
        ax /= l; q = np.array(ps[n], float); q /= np.linalg.norm(q); d = q[:3] @ ax; tw = np.array([*(ax * d), q[3]]); tw /= max(np.linalg.norm(tw), 1e-9); an = 2 * np.degrees(np.arctan2(tw[:3] @ ax, tw[3])); an = (an + 180) % 360 - 180; sw = mul(q, tw * [-1, -1, -1, 1]); out[n] = mul(sw, rot(ax, an * keep))
        if VERB and abs(an) > 25: print('  twist', n, round(an))
    return out
VERB = False; SAME = {}
FLOOR = 0
def figure(name, tg, pose, wear=(), hair=None, extra=None, goals=None, blank=False, coarse=0):
    if len(sys.argv) > 3 and name not in sys.argv[3:]: return
    global FLOOR
    V = body(tg); P = joints_from_skin(V) if any('child' in k for k in tg) else joints(V); ps = dict(POSES[pose]) if isinstance(pose, str) else dict(pose)
    for b, q in (extra or {}).items(): ps[b] = mul(q, ps.get(b, np.array([0, 0, 0, 1.])))
    if pose != 'akimbo01': ps = untwist(P, ps)   # hands on hips need their twist
    if goals: G, T = skin(P, ps); FLOOR = deform(V, SI, SW, P, G, T)[np.unique(BQ[BM == MN.index('body')])][:, 1].min(); ps = reach(P, ps, goals)
    V0 = V; V = faceless(V) if blank else V
    G, T = skin(P, ps); X = deform(V, SI, SW, P, G, T); hide = np.zeros(len(V), bool); parts = []
    for k, n in [('clothes', w) for w in wear] + ([('hair', hair)] if hair else []):
        x, Q, U, UT, si, sw, dv = proxy(k, n, V0); 
        if len(dv) == len(V): # some clothes hide skin that stays visible: bare legs below a skirt, arms in short sleeves
            h = dv.astype(bool)
            if n == 'female_elegantsuit01': h &= V0[:, 1] > -3.0
            if n == 'female_casualsuit01': h &= np.abs(V0[:, 0]) < 1.9
            hide |= h
        parts.append(tri(deform(x, si, sw, P, G, T), Q, U, UT, n))
    bq = BQ[BM == MN.index('body')]; bq = bq[~hide[bq].all(1)]; parts.insert(0, tri(X, bq, name='body')); parts[0] = polish(parts[0], X, G) if blank else parts[0]; ey = np.isin(BM, [MN.index('helper-r-eye'), MN.index('helper-l-eye')]); parts.append(tri(X, BQ[ey], name='eyes'))
    allp = np.concatenate([p['p'] for p in parts]); y0 = allp[:, 1].min(); s = .1; meta = []; blob = b''
    for p in parts:
        p['p'] = (p['p'] - [0, y0, 0]) * s
        if coarse: # fewer points for crowds: neighbours fall together
            k = np.round(p['p'] / coarse).astype(np.int64); _, inv = np.unique(k, axis=0, return_inverse=True); inv = inv.ravel(); ck = (name[:-1], p['name'])
            if name[-1] == '1': SAME[ck] = inv   # both halves of a stride share their points, so that one can turn into the other
            elif ck in SAME and len(SAME[ck]) == len(inv): inv = SAME[ck]
            m = np.bincount(inv); f = lambda a: np.stack([np.bincount(inv, a[:, q]) / m for q in range(a.shape[1])], 1); p['p'] = f(p['p']); p['n'] = f(p['n']); p['n'] /= np.maximum(np.linalg.norm(p['n'], axis=1), 1e-6)[:, None]; p['u'] = None; q = inv[p['i']]; p['i'] = q[(q[:, 0] != q[:, 1]) & (q[:, 1] != q[:, 2]) & (q[:, 0] != q[:, 2])]
        e = dict(name=p['name'], nv=len(p['p']), ni=int(p['i'].size), off=len(blob), uv=p['u'] is not None); blob += p['p'].astype('<f4').tobytes() + p['n'].astype('<f4').tobytes() + (p['u'].astype('<f4').tobytes() if p['u'] is not None else b'') + p['i'].astype('<u4').tobytes(); meta.append(e)
    open(f'{OUT}/{name}.bin', 'wb').write(blob); json.dump(dict(parts=meta, size=[float(v) for v in (allp.max(0) - allp.min(0)) * s], joints={BN[i]: [round(float(v), 4) for v in (T[i] - [0, y0, 0]) * s] for i in range(len(BN)) if BN[i].endswith('head')}), open(f'{OUT}/{name}.json', 'w')); print(name, [round(float(v), 2) for v in (allp.max(0) - allp.min(0)) * s], [(m['name'], m['nv']) for m in meta])
M = {'macrodetails/caucasian-male-young': 1, 'macrodetails/universal-male-young-averagemuscle-averageweight': 1}; F = {'macrodetails/caucasian-female-young': 1, 'macrodetails/universal-female-young-averagemuscle-averageweight': 1}
def mix(sex, race='caucasian', age='young', mus='average', wt='average'): return {f'macrodetails/{race}-{sex}-{age}': 1, f'macrodetails/universal-{sex}-{age}-{mus}muscle-{wt}weight': 1}
def fist(ps, side, keep=()):
    # curls the fingers around the hand's own axis; keep = fingers that stay straight (2 = index)
    for f in (2, 3, 4, 5):
        if f in keep: continue
        for k, a in ((1, 62), (2, 78), (3, 50)):
            n = f'finger{f}-{k}.{side}'; h, t = BN.index(n + '____head'), BN.index(n); d = wp[t] - wp[h]; d /= np.linalg.norm(d); w = wp[BN.index(f'finger5-1.{side}____head')] - wp[BN.index(f'finger2-1.{side}____head')]; ax = w / np.linalg.norm(w); ps[n] = rot(ax, a if side == 'L' else -a)
    return ps
if __name__ == '__main__':
    # faceless people of this film. Only pieces from the MakeHuman core set (CC0), nothing with a separate licence
    # own poses, written as joint angles: arms down, fingers a little bent; seated with the thighs level
    def fin(k=.6):
        o = {}
        for sd, m in (('L', 1), ('R', -1)):
            d = np.array([.59 * m, -.52, .81]); n = np.array([-.62 * m, -.78, 0]); a = np.cross(d, n); a /= np.linalg.norm(a)
            for f in (2, 3, 4, 5):
                for j, g in ((1, 14), (2, 24), (3, 16)): o[f'finger{f}-{j}.{sd}'] = rot(a, g * k * (1 + .12 * (f - 2)))
        return o
    stand = {**fin(), 'upperarm01.L': rot((0, 0, 1), -27), 'upperarm01.R': rot((0, 0, 1), 27), 'upperleg01.L': rot((0, 0, 1), -3), 'upperleg01.R': rot((0, 0, 1), 3)}
    seat = {**fin(), 'upperarm01.L': rot((0, 0, 1), -22), 'upperarm01.R': rot((0, 0, 1), 22), 'upperleg01.L': mul(rot((0, 1, 0), 5), rot((1, 0, 0), -86)), 'upperleg01.R': mul(rot((0, 1, 0), -5), rot((1, 0, 0), -86)), 'lowerleg01.L': rot((1, 0, 0), 84), 'lowerleg01.R': rot((1, 0, 0), 84)}
    lean = {**stand, 'upperleg01.L': rot((0, 0, 1), 1), 'spine04': rot((0, 0, 1), 3), 'spine02': rot((0, 0, 1), -4), 'neck01': rot((0, 1, 0), 14)}
    POSES.update(standing01=stand, standing02=lean, standing03=stand, sitting=seat)
    nod = lambda a, b=0: {'neck01': mul(rot((0, 1, 0), b), rot((1, 0, 0), a))}; B = dict(blank=True); SH = 'shoes04'
    # the owner of the channel, and the same person as a child of about eight
    KID = {'macrodetails/caucasian-male-child': 1, 'macrodetails/universal-male-child-averagemuscle-averageweight': 1}; ME = (mix('male'), ); CL, HR = 'male_casualsuit04', 'short02'
    up = {**stand}; lap = {'L': (.12, .72, .34), 'R': (-.12, .72, .34)}
    def step(k):  # one stride: left leg forward for k = 1, right for k = -1, arms the other way
        return {**stand, 'upperleg01.L': mul(rot((0, 0, 1), -2), rot((1, 0, 0), -24 * k)), 'upperleg01.R': mul(rot((0, 0, 1), 2), rot((1, 0, 0), 24 * k)), 'lowerleg01.L': rot((1, 0, 0), 6 if k > 0 else 34), 'lowerleg01.R': rot((1, 0, 0), 6 if k < 0 else 34), 'upperarm01.L': mul(rot((1, 0, 0), 22 * k), rot((0, 0, 1), -27)), 'upperarm01.R': mul(rot((1, 0, 0), -22 * k), rot((0, 0, 1), 27))}
    POSES.update(step1=step(1), step2=step(-1), floor={**seat, 'upperleg01.L': mul(rot((0, 1, 0), 14), rot((1, 0, 0), -84)), 'upperleg01.R': mul(rot((0, 1, 0), -14), rot((1, 0, 0), -84)), 'lowerleg01.L': rot((1, 0, 0), 12), 'lowerleg01.R': rot((1, 0, 0), 12)})
    figure('me_desk', *ME, 'sitting', [CL, SH], HR, goals={'L': (.14, .88, .44), 'R': (-.16, .88, .42)}, extra=nod(3), **B)
    figure('me_mic', *ME, 'sitting', [CL, SH], HR, goals={'L': (.24, .87, .38), 'R': (-.22, .97, .44)}, extra=nod(2, -4), **B)
    figure('me_st', *ME, 'standing02', [CL, SH], HR, **B)
    figure('me_can', *ME, 'standing01', [CL, SH], HR, goals={'R': (-.20, 1.02, .46)}, extra=nod(16), **B)
    figure('me_w1', *ME, 'step1', [CL, SH], HR, **B); figure('me_w2', *ME, 'step2', [CL, SH], HR, **B)
    figure('kid_wave', KID, 'standing01', [CL, SH], 'short03', goals={'R': (-.26, 1.20, .16)}, **B)
    figure('kid_wv2', KID, 'standing01', [CL, SH], 'short03', goals={'R': (-.38, 1.14, .14)}, **B)
    KG = {'macrodetails/caucasian-female-child': 1, 'macrodetails/universal-female-child-averagemuscle-averageweight': 1}; KA = {'macrodetails/african-male-child': 1, 'macrodetails/universal-male-child-averagemuscle-averageweight': 1}
    figure('k1', KID, 'standing01', [CL, SH], 'short02', extra=nod(-14), **B); figure('k2', KG, 'standing01', ['female_casualsuit01', SH], 'bob01', extra=nod(-14), **B); figure('k3', KA, 'standing01', [CL, SH], 'afro01', extra=nod(-14), **B)
    figure('kid_floor', KID, 'floor', [CL, SH], 'short03', extra=nod(-6), **B)
    for n, sx, cl, h in (('w_m', 'male', 'male_casualsuit01', 'short04'), ('w_f', 'female', 'female_casualsuit01', 'bob01')):
        for k in (1, 2): figure(f'{n}{k}', mix(sx), f'step{k}', [cl, SH], h, coarse=.03)
    for n, sx, r, cl, h in (('au1', 'male', 'caucasian', 'male_casualsuit01', 'short04'), ('au2', 'female', 'caucasian', 'female_casualsuit01', 'ponytail01'), ('au3', 'male', 'african', 'male_casualsuit05', 'short01'), ('au4', 'female', 'african', 'female_casualsuit01', 'afro01')): figure(n, mix(sx, r), 'sitting', [cl, SH], h, goals=lap, extra=nod(-4), **B)
