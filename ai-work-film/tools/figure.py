"""Builds posed people from MakeHuman data (CC0) as plain meshes for three.js.
   python figure.py <data dir> <out dir>"""
import json, sys, os, numpy as np
R, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True); J = lambda p: json.load(open(p)); PK = R + '/npm/md/package/'; TG = np.load(R + '/x/makehuman/data/targets.npz'); POSES = J(PK + 'src/json/poses/poses.json')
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
def faceless(V):
    # a tailor's dummy: the front of the head is relaxed until eyes, nose and mouth are gone
    global NB
    q = BQ[BM == MN.index('body')]
    if NB is None: NB = (np.concatenate([q[:, [0, 1]], q[:, [1, 2]], q[:, [2, 3]], q[:, [3, 0]]]))
    hd = joints(V)[BN.index('head____head')]; top = V[np.unique(q)][:, 1].max(); h = top - hd[1]; r = V - hd; w = np.clip((r[:, 1] - h * .02) / (h * .12), 0, 1) * np.clip((r[:, 2] + h * .02) / (h * .16), 0, 1); X = V.copy(); a, b = NB[:, 0], NB[:, 1]; n = np.bincount(np.r_[a, b], minlength=len(V))[:, None]; ok = n[:, 0] > 0
    for _ in range(420): S = np.zeros_like(X); np.add.at(S, a, X[b]); np.add.at(S, b, X[a]); X[ok] += (S[ok] / n[ok] - X[ok]) * w[ok, None] * .9
    c = X[(w > .9) & ok].mean(0); X += (r * 0 + (V[(w > .9) & ok].mean(0) - c)) * w[:, None] * .8; return X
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
VERB = False
FLOOR = 0
def figure(name, tg, pose, wear=(), hair=None, extra=None, goals=None, blank=False, coarse=0):
    if len(sys.argv) > 3 and name not in sys.argv[3:]: return
    global FLOOR
    V = body(tg); P = joints(V); ps = dict(POSES[pose]) if isinstance(pose, str) else dict(pose)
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
    bq = BQ[BM == MN.index('body')]; bq = bq[~hide[bq].all(1)]; parts.insert(0, tri(X, bq, name='body')); ey = np.isin(BM, [MN.index('helper-r-eye'), MN.index('helper-l-eye')]); parts.append(tri(X, BQ[ey], name='eyes'))
    allp = np.concatenate([p['p'] for p in parts]); y0 = allp[:, 1].min(); s = .1; meta = []; blob = b''
    for p in parts:
        p['p'] = (p['p'] - [0, y0, 0]) * s
        if coarse: # fewer points for crowds: neighbours fall together
            k = np.round(p['p'] / coarse).astype(np.int64); _, inv = np.unique(k, axis=0, return_inverse=True); inv = inv.ravel(); m = np.bincount(inv); f = lambda a: np.stack([np.bincount(inv, a[:, q]) / m for q in range(a.shape[1])], 1); p['p'] = f(p['p']); p['n'] = f(p['n']); p['n'] /= np.maximum(np.linalg.norm(p['n'], axis=1), 1e-6)[:, None]; p['u'] = None; q = inv[p['i']]; p['i'] = q[(q[:, 0] != q[:, 1]) & (q[:, 1] != q[:, 2]) & (q[:, 0] != q[:, 2])]
        e = dict(name=p['name'], nv=len(p['p']), ni=int(p['i'].size), off=len(blob), uv=p['u'] is not None); blob += p['p'].astype('<f4').tobytes() + p['n'].astype('<f4').tobytes() + (p['u'].astype('<f4').tobytes() if p['u'] is not None else b'') + p['i'].astype('<u4').tobytes(); meta.append(e)
    open(f'{OUT}/{name}.bin', 'wb').write(blob); json.dump(dict(parts=meta, size=[float(v) for v in (allp.max(0) - allp.min(0)) * s], joints={BN[i]: [round(float(v), 4) for v in (T[i] - [0, y0, 0]) * s] for i in range(len(BN)) if BN[i].endswith('head')}), open(f'{OUT}/{name}.json', 'w')); print(name, [round(float(v), 2) for v in (allp.max(0) - allp.min(0)) * s], [(m['name'], m['nv']) for m in meta])
M = {'macrodetails/caucasian-male-young': 1, 'macrodetails/universal-male-young-averagemuscle-averageweight': 1}; F = {'macrodetails/caucasian-female-young': 1, 'macrodetails/universal-female-young-averagemuscle-averageweight': 1}
def mix(sex, race='caucasian', age='young', mus='average', wt='average'): return {f'macrodetails/{race}-{sex}-{age}': 1, f'macrodetails/universal-{sex}-{age}-{mus}muscle-{wt}weight': 1}
if __name__ == '__main__':
    TY = dict(goals={'L': (.13, .78, .40), 'R': (-.13, .78, .40)}); UP = dict(goals={'L': (.27, 1.06, .20), 'R': (-.27, 1.06, .20)}); LAP = dict(goals={'L': (.12, .60, .26), 'R': (-.12, .60, .26)}); TB = dict(goals={'L': (.30, .78, .34), 'R': (-.30, .78, .34)})
    MA = (mix('male'), 'sitting', ['male_casualsuit04', 'shoes04'], 'short02')
    figure('sit_m', *MA, **TY); figure('sit_m_up', *MA, **UP); figure('sit_m_tb', *MA, **TB); figure('sit_f', mix('female'), 'sitting', ['female_casualsuit01', 'shoes04'], 'bob01', **TY); figure('sit_s', mix('male', 'african'), 'sitting', ['male_casualsuit01', 'shoes04'], 'afro01', **TY)
    SF = (mix('female', 'asian'), 'sitting', ['female_casualsuit01', 'shoes04'], 'ponytail01'); figure('sit_a', *SF, **TB)
    OL = (mix('male', age='old'), 'sitting', ['male_casualsuit02', 'shoes04'], 'short04'); figure('old', *OL, **LAP)
    NU = (mix('female', 'african'), 'standing01', ['female_elegantsuit01', 'shoes04'], 'bob01'); figure('nurse', *NU); figure('nurse_re', *NU, goals={'R': (-.16, 1.21, .52)}, extra={'neck01': rot((1, 0, 0), 14)})
    CR = (mix('male', mus='max'), 'standing01', ['male_worksuit01', 'shoes06'], 'short03'); figure('carry', *CR, goals={'L': (.24, 1.0, .40), 'R': (-.24, 1.0, .40)}); figure('carry_dn', *CR)
    for n, h in (('sha', (mix('male'), 'standing01', ['male_elegantsuit01', 'shoes04'], 'short02')), ('shb', (mix('female', 'african'), 'standing01', ['female_elegantsuit01', 'shoes04'], 'afro01'))): figure(n, *h); figure(n + '_re', *h, goals={'R': (-.01, 1.02, .43)})
    figure('lo_m', *MA, coarse=.034, **TY); figure('lo_f', mix('female'), 'sitting', ['female_casualsuit01', 'shoes04'], 'bob01', coarse=.034, **TY); figure('lo_s', mix('male', 'african'), 'sitting', ['male_casualsuit01', 'shoes04'], 'afro01', coarse=.034, **TY)
    L = [('male', 'caucasian', 'male_elegantsuit01', 'shoes04', 'short02', 'standing01'), ('female', 'african', 'female_elegantsuit01', 'shoes04', 'bob01', 'standing02'), ('male', 'asian', 'male_worksuit01', 'shoes06', 'short01', 'standing01'), ('female', 'caucasian', 'female_casualsuit01', 'shoes05', 'ponytail01', 'standing03'), ('male', 'african', 'male_casualsuit03', 'shoes04', 'afro01', 'standing02'), ('female', 'asian', 'Coat', 'shoes04', 'bob02', 'standing01'), ('male', 'caucasian', 'male_casualsuit05', 'shoes06', 'short03', 'akimbo01'), ('female', 'caucasian', 'female_elegantsuit01', 'shoes04', 'long01', 'standing01'), ('male', 'asian', 'male_casualsuit04', 'shoes05', 'short04', 'standing02'), ('male', 'caucasian', 'male_worksuit01', 'shoes04', None, 'standing04')]
    for i, (sx, rc, c, sh, h, ps) in enumerate(L): figure(f'p{i}', mix(sx, rc), ps, [c, sh] + (['Tightjeans'] if c == 'Coat' else []) + (['fedora'] if h is None else []), h)
