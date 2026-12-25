import { THREE, W, H, TAU, PI, clamp, lerp, mod, E, P, rng, h1, noise, fbm, mix, rgba, canvas, F, setF, txt, tw, kin, fmt, source, leader, rr, cursor, grid, rad, fill, draw3 } from './engine.js';
import { A, C } from './assets.js';
const OR = '#ff5a1f';

// ================================================================ 1 · GENESIS — the fresco, seen by a machine
export const genesis = {
  mb: t => 1,
  draw(c, t, L, o) {
    fill(c, '#04060c');
    const f0 = C('final'), rep = C('final', 'replacement'), pull = P(t, .75, 5.4, E.out);
    const zoom = lerp(13, 3.05, pull), a = P(t, .75, 1.9, E.sine), scan = t < 3.25 ? 9 : lerp(1.05, .5, P(t, 3.3, rep + .55, E.io));
    A.adam.draw(c, { cx: lerp(.3815, .372, pull), cy: lerp(.452, .468, pull), zoom, amp: .05, focus: .4, cam: [lerp(-.5, .55, P(t, .5, 5.6, E.sine)), .12 * Math.sin(t * .6)], ht: 1, cell: lerp(15, 8.5, pull), con: 1.5, expo: .84, sat: 1.15, gm: .2, fog: .97, fogC: '#050a18', cA: '#070b18', cB: '#5d6c8c', cC: '#ffe9cf', scan, scanSoft: .012, mA: '#150300', mB: OR, t }, a);
    grid.cross(c, '#9fb4dd', [t * 14, 0], 160, 6, .22 * a);
    // the cursor — the one element that travels through the whole film
    const blink = t < 1 ? (mod(t, .5) < .3 ? 1 : 0) : 1, k = lerp(1, .34, P(t, .8, 2.4));
    rad(c, W / 2, H / 2, 420 * k + 60, [[0, rgba(OR, .55)], [1, rgba(OR, 0)]], blink * .9, 'lighter');
    cursor(c, W / 2, H / 2, 74 * k, '#ffb38a', blink); cursor(c, W / 2, H / 2, 62 * k, '#fff3ea', blink * .9);
    // annotations
    const lu = P(t, 1.75, 2.35, E.out), sw = P(t, rep, rep + .35, E.io), off = 1 - P(t, 4.75, 5.05);
    const tag = (x0, y0, x, y, head, s1, s2, al) => { c.save(); c.globalAlpha = off; leader(c, x0, y0, x, y, lu, '#ffe9cf'); const X = al === 'right' ? x - 12 : x + 12; kin(c, head, X, y - 14, F.mono(20), '#9fb4dd', t, 1.95, { track: 3, align: al, size: 20, st: .012 });
      c.save(); c.beginPath(); c.rect(0, y - 2, W, 64); c.clip(); txt(c, s1, X, y + 46 - sw * 62, F.wide(42, 800), '#fff4e6', { align: al, a: P(t, 2.05, 2.4) }); txt(c, s2, X, y + 46 + (1 - sw) * 62, F.wide(42, 800), OR, { align: al, a: sw }); c.restore(); c.restore(); };
    tag(700, 505, 420, 232, 'CREATION', 'MACHINE', 'CREATOR', 'right'); tag(1260, 505, 1500, 232, 'CREATOR', 'HUMAN', 'REPLACED', 'left');
    // headline
    kin(c, 'the final', 96, 838, F.ital(104), '#ffe9cf', t, C('final', 'final') - .02, { size: 104, st: .02, out: 4.72, d: .4 });
    kin(c, 'REPLACEMENT', 88, 1004, F.wide(172, 900), OR, t, rep - .03, { size: 172, track: -7, st: .035, scramble: 1, out: 4.72, d: .4 });
    Object.assign(o, { bloom: .5, th: .5, vig: .7, grain: .1, ca: .7, glitch: t > rep && t < rep + .35 ? .5 : 0, shT: [.004, .01, .03] });
  },
};

// ================================================================ 2 · GALLERY — 530 years of making things, one tracking shot on drafting paper
const works = [['vitruvian', 'c. 1490', 'Leonardo', 470], ['mona', '1503', 'Mona Lisa', 400], ['printer', '1568', 'The printing press', 430], ['pearl', '1665', 'Vermeer', 430], ['horse', '1878', 'Muybridge', 560], ['gogh', '1887', 'Van Gogh', 430], ['flight', '1903', 'Kitty Hawk', 660]];
const G = { t0: 4.93, t1: 7.98 };
let GX, GEND;
function mosaic(img, w, h, n) { const [m, x] = canvas(n, Math.max(1, Math.round(n * h / w))); x.imageSmoothingQuality = 'high'; x.drawImage(img, 0, 0, m.width, m.height); return m; }
export const gallery = {
  mb: () => 10,
  init() { GX = []; let x = 0; for (const [k, , , w] of works) { const im = A.img[k], isH = k === 'horse'; const iw = isH ? 358 : im.width, ih = isH ? 230 : im.height; let h = w * ih / iw, ww = w; if (h > 570) { ww *= 570 / h; h = 570; } GX.push({ k, x, w: ww, h, m: isH ? null : [64, 30, 14, 7].map(n => mosaic(im, ww, h, n)) }); x += ww + 190; } GEND = x + 130; },
  draw(c, t, L, o) {
    const u = clamp((t - G.t0 - .1) / (7.36 - G.t0 - .1)), stops = [...GX.map(g => g.x), GEND], q = u * (stops.length - 1), qi = Math.min(stops.length - 2, Math.floor(q)), cam = lerp(stops[qi], stops[qi + 1], E.io(clamp((q - qi - .28) / .72)) * .94 + (q - qi) * .06);
    const push = P(t, 7.42, 7.98, E.in), Z = 1 + push * 7.5;
    fill(c, '#efe7d6', '#ddd1ba'); c.save(); c.translate(W / 2, H / 2 - 20); c.scale(Z, Z); c.rotate(lerp(-.018, 0, P(t, 6.6, 7.4))); c.translate(-W / 2, -H / 2 + 20);
    grid.mm(c, '#a98f63', [-cam * .5, 0], 24, .75);
    // giant years drifting slower in the back
    works.forEach((w, i) => { const x = W / 2 + (GX[i].x - cam) * .62 + 120; if (x > -900 && x < W + 500) txt(c, w[1].replace('c. ', ''), x, 720, F.serif(520), rgba('#b59a6a', .28), { align: 'center' }); });
    // axis
    c.strokeStyle = '#2a2118'; c.lineWidth = 2; c.beginPath(); c.moveTo(-200, 930); c.lineTo(W + 200, 930); for (let i = -4; i < 100; i++) { const x = mod(i * 38 - cam, 100 * 38) - 100; c.moveTo(x, 930); c.lineTo(x, 930 - (i % 5 === 0 ? 20 : 10)); } c.stroke();
    const scanX = W * .43;
    GX.forEach((g, i) => {
      const x = W / 2 + g.x - cam, y = 520 + Math.sin(i * 2.4) * 26; if (x > W + 700 || x < -900) return; const dist = (x - scanX) / W, x0 = x - g.w / 2, y0 = y - g.h / 2;
      c.save(); c.translate(x, y); c.rotate((h1(i) - .5) * .05); c.translate(-x, -y);
      c.shadowColor = 'rgba(60,40,15,.45)'; c.shadowBlur = 40; c.shadowOffsetX = 26; c.shadowOffsetY = 30; c.fillStyle = '#fbf6ea'; c.fillRect(x0 - 14, y0 - 14, g.w + 28, g.h + 28); c.shadowColor = 'transparent';
      if (g.k === 'horse') { const f = Math.floor(t * 18) % 11, cx = [27, 400, 773, 1146][f % 4], cy = [32, 274, 516][f / 4 | 0]; c.drawImage(A.img.horse, cx, cy, 358, 230, x0, y0, g.w, g.h); } else c.drawImage(A.img[g.k], x0, y0, g.w, g.h);
      // left of the scanner everything has become tokens
      c.save(); c.beginPath(); c.rect(-2000, -500, 2000 + scanX, 2500); c.clip(); const lvl = clamp(-dist * 6.5, 0, 3.99) | 0; c.imageSmoothingEnabled = false;
      if (g.m) c.drawImage(g.m[lvl], x0, y0, g.w, g.h); else { const n = [40, 22, 14, 9][lvl], f = Math.floor(t * 18) % 11, [m, mx] = canvas(n, Math.round(n * .64)); mx.drawImage(A.img.horse, [27, 400, 773, 1146][f % 4], [32, 274, 516][f / 4 | 0], 358, 230, 0, 0, m.width, m.height); c.drawImage(m, x0, y0, g.w, g.h); }
      c.globalCompositeOperation = 'multiply'; c.globalAlpha = .42; c.fillStyle = OR; c.fillRect(x0, y0, g.w, g.h); c.restore(); c.restore();
      c.fillStyle = '#2a2118'; c.beginPath(); c.arc(x, 930, 9, 0, TAU); c.fill(); c.fillRect(x - 1, y0 + g.h + 20, 2, 930 - y0 - g.h - 20);
      txt(c, works[i][1], x, 984, F.wide(34, 800), '#2a2118', { align: 'center' }); txt(c, works[i][2], x, 1020, F.ital(30), '#6d5838', { align: 'center' });
    });
    // the blank canvas
    const bx = W / 2 + GEND - cam; if (bx < W + 600) { c.save(); c.shadowColor = 'rgba(60,40,15,.5)'; c.shadowBlur = 50; c.shadowOffsetX = 26; c.shadowOffsetY = 30; c.fillStyle = '#0a1214'; c.fillRect(bx - 190, 150, 380, 640); c.restore(); cursor(c, bx, 470, 70, OR, mod(t, .4) < .26 ? 1 : .25); txt(c, 'NOW', bx, 984, F.wide(34, 900), OR, { align: 'center' }); c.fillStyle = OR; c.beginPath(); c.arc(bx, 930, 11, 0, TAU); c.fill(); }
    if (push < .01) { c.fillStyle = OR; c.fillRect(scanX - 2, -60, 4, H + 120); const g = c.createLinearGradient(scanX - 150, 0, scanX, 0); g.addColorStop(0, rgba(OR, 0)); g.addColorStop(1, rgba(OR, .32)); c.fillStyle = g; c.fillRect(scanX - 150, -60, 150, H + 120); }
    c.restore();
    // foreground: the two words, out of focus objects in front
    kin(c, 'human creativity', 96, 150, F.ital(92), '#2a2118', t, C('final', 'human') - .02, { size: 92, st: .02, out: 6.22, d: .3 }); kin(c, '& innovation', 96, 150, F.ital(92), OR, t, C('final', 'innovation') - .03, { size: 92, st: .02, out: 7.4, d: .4 });
    Object.assign(o, { ...LT, vig: .2, ca: .45, leak: .12 });
  },
};
const LT = { th: .97, bloom: .12, vig: .16, vigC: [.25, .2, .15], grain: .09, ca: .35, halT: [0, 0, 0] };

// ================================================================ 3 · DOORS — cinematic 3D
let D3;
export const doors = {
  init() {
    const s = new THREE.Scene(); s.fog = new THREE.Fog('#041226', 6, 46); s.background = new THREE.Color('#041226'); const cam = new THREE.PerspectiveCamera(42, W / H, .1, 100), list = [];
    const wall = new THREE.MeshStandardMaterial({ color: '#123a5c', roughness: .55, metalness: .15 }), leaf = new THREE.MeshStandardMaterial({ color: '#1d4a78', roughness: .45, metalness: .2 });
    const beamM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, uniforms: { k: { value: 0 } }, vertexShader: 'varying vec3 q; void main(){ q=position; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }', fragmentShader: 'varying vec3 q; uniform float k; void main(){ float z=clamp(q.z/7.,0.,1.); gl_FragColor=vec4(vec3(1.,.72,.38)*k*.2*pow(1.-z,1.6),1.); }' });
    const poolM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { k: { value: 0 } }, vertexShader: 'varying vec2 u; void main(){ u=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }', fragmentShader: 'varying vec2 u; uniform float k; void main(){ float y=1.-u.y; float w=.16+.34*y; float e=smoothstep(w,w-.12-y*.12,abs(u.x-.5)); gl_FragColor=vec4(vec3(1.,.66,.3)*k*e*pow(1.-y,1.5)*1.1,1.); }' });
    const add = (x, z, sc, dl) => {
      const g = new THREE.Group(); g.position.set(x, 0, z); g.scale.setScalar(sc); s.add(g); const w = 2.1, h = 4.4, b = (sx, sy, sz, px, py, pz, m) => { const q = new THREE.Mesh(new THREE.BoxGeometry(sx, sy, sz), m); q.position.set(px, py, pz); g.add(q); return q; };
      b(.22, h + .3, .5, -w / 2 - .11, h / 2 + .1, 0, wall); b(.22, h + .3, .5, w / 2 + .11, h / 2 + .1, 0, wall); b(w + .44, .26, .5, 0, h + .13, 0, wall);
      const gm = new THREE.MeshBasicMaterial({ color: '#ffd9a0', fog: false, toneMapped: false }); const glow = b(w, h, .02, 0, h / 2, -.2, gm);
      const pv = new THREE.Group(); pv.position.set(-w / 2, 0, .05); g.add(pv); const l = new THREE.Mesh(new THREE.BoxGeometry(w, h, .09), leaf); l.position.set(w / 2, h / 2, 0); pv.add(l); for (const y of [1.15, 3.1]) { const p = new THREE.Mesh(new THREE.BoxGeometry(w * .7, y > 2 ? 1.7 : 1.4, .05), wall); p.position.set(w / 2, y, .05); pv.add(p); } const kn = new THREE.Mesh(new THREE.SphereGeometry(.07, 16, 12), new THREE.MeshStandardMaterial({ color: '#ffb070', metalness: .9, roughness: .2 })); kn.position.set(w - .2, 2.05, .12); pv.add(kn);
      const bm = beamM.clone(), bg = new THREE.BufferGeometry(), a = w / 2, e = 7, B = 3.2; const v = [[-a, 0, 0], [a, 0, 0], [a, h, 0], [-a, h, 0], [-B, 0, e], [B, 0, e], [B, h * 1.5, e], [-B, h * 1.5, e]].flat(); bg.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); bg.setIndex([0, 4, 7, 0, 7, 3, 1, 5, 6, 1, 6, 2, 3, 7, 6, 3, 6, 2]); g.add(new THREE.Mesh(bg, bm));
      const pm = poolM.clone(), pl = new THREE.Mesh(new THREE.PlaneGeometry(9, 8), pm); pl.rotation.x = -PI / 2; pl.position.set(0, .012, 4); g.add(pl); const pt = new THREE.PointLight('#ffb060', 0, 16, 1.6); if (sc === 1 && Math.abs(x) < 6 && z > -16) { pt.position.set(0, 2.4, 1.6); g.add(pt); } list.push({ pv, bm, pm, gm, dl, pt, glow });
    };
    const o0 = C('doors', 'opens'); add(0, 0, 1, o0 + .02); [[-5.2, -3.5, .26], [5.2, -3.5, .36], [-10.4, -7, .46], [10.4, -7, .54], [-3.4, -10, .6], [3.4, -10, .66], [-15.6, -11, .72], [15.6, -11, .78], [-8.6, -15, .84], [8.6, -15, .9], [0, -18, .9], [-14, -20, .96], [14, -20, 1.0], [-5.5, -24, 1.02], [5.5, -24, 1.05], [-20, -26, 1.1], [20, -26, 1.12]].forEach(([x, z, d]) => add(x, z, 1, o0 + d));
    const fl = new THREE.Mesh(new THREE.PlaneGeometry(160, 120), new THREE.MeshStandardMaterial({ color: '#0a2036', roughness: .35, metalness: .4 })); fl.rotation.x = -PI / 2; s.add(fl); const gh = new THREE.GridHelper(120, 80, '#2a6a9a', '#143f66'); gh.position.y = .006; gh.material.transparent = true; gh.material.opacity = .5; s.add(gh);
    s.add(new THREE.HemisphereLight('#5f9be0', '#020812', 1.3)); const dl = new THREE.DirectionalLight('#8fc0ff', 1.1); dl.position.set(-6, 10, 9); s.add(dl); D3 = { s, cam, list };
  },
  draw(c, t, L, o) {
    const { s, cam, list } = D3, fly = P(t, 8.35, 9.72, E.in); for (const d of list) { const u = P(t, d.dl, d.dl + .85, E.out); d.pv.rotation.y = -u * 1.85; d.bm.uniforms.k.value = u; d.pm.uniforms.k.value = u; d.pt.intensity = u * 20; const k = lerp(.02, 1, clamp(u * 1.6)); d.gm.color.setRGB(k, k * .72, k * .36); }
    const back = P(t, 7.6, 8.5, E.out); cam.position.set(lerp(0, 1.5, back) * (1 - fly), lerp(2.2, 2.9, back) - fly * .7, lerp(5.2, 13.5, back) - fly * 14.6); cam.lookAt(0, 2.25, -6 - fly * 10); cam.rotation.z += .02 * Math.sin(t); draw3(c, s, cam);
    // dust in the beams
    c.save(); c.globalCompositeOperation = 'lighter'; for (let i = 0; i < 90; i++) { const z = mod(h1(i) + t * .05 + fly * .8 * h1(i + 5), 1), x = W / 2 + (h1(i + 9) - .5) * W * (.4 + z), y = H * .55 + (h1(i + 3) - .5) * H * (.4 + z) - t * 6 * h1(i), r = 1.2 + z * z * 13; c.fillStyle = `rgba(255,205,140,${.35 * (1 - z * .85) * P(t, 8, 8.8)})`; c.beginPath(); c.arc(x, y, r, 0, TAU); c.fill(); } c.restore();
    kin(c, 'OPENS', 96, 250, F.cond(230, 800), '#fff0d8', t, C('doors', 'opens'), { size: 210, st: .04, out: 9.0, d: .4 }); kin(c, 'DOORS', W - 96, 250, F.cond(230, 800), '#fff0d8', t, C('doors', 'doors'), { size: 210, st: .04, align: 'right', out: 9.05, d: .4 });
    Object.assign(o, { bloom: .7, th: .62, ca: .6 + fly, zb: fly * .35, vig: .6, grain: .085, flash: P(t, 9.38, 9.72, E.in), flC: [1, .93, .8], shT: [0, .012, .016] });
  },
};

// ================================================================ 4 · WORLD — wind over a dotted globe
let GD, WN;
const psi = (lo, la) => noise(Math.cos(lo) * 2.1 + 9, Math.sin(lo) * 2.1, la * 2.6 + 3) + .45 * noise(Math.cos(lo) * 4.6, Math.sin(lo) * 4.6 + 20, la * 5.2) + .22 * Math.sin(la * 5.5);
const flow = (lo, la) => { const e = .02; return [(psi(lo, la + e) - psi(lo, la - e)) / e * .42, -(psi(lo + e, la) - psi(lo - e, la)) / e * .42]; }; // curl field: swirls, never converges
export const world = {
  init() {
    const r = rng(5); GD = []; for (let i = 0; i < 15000; i++) { const y = 1 - 2 * (i + .5) / 15000, la = Math.asin(y), lo = mod(i * 2.399963, TAU) - PI; if (C.land(lo, la)) GD.push([lo, la]); }
    WN = []; for (let i = 0; i < 850; i++) { let lo = r() * TAU - PI, la = Math.asin(r() * 1.84 - .92); const p = []; for (let k = 0; k < 46; k++) { p.push(Math.cos(la) * Math.sin(lo), Math.sin(la), Math.cos(la) * Math.cos(lo)); const [u, v] = flow(lo, la); lo += u * .019 / Math.max(.3, Math.cos(la)); la = clamp(la + v * .019, -1.5, 1.5); } WN.push({ p, o: r(), s: .35 + r() * .4, h: r() }); }
  },
  draw(c, t, L, o) {
    fill(c, '#021a3a', '#010a1c'); const u = P(t, 9.4, 11.6, E.out), z = lerp(3.4, 1, u), R = 455 * z, cx = lerp(980, 640, u), cy = lerp(1050, 545, u), ro = -.5 + (t - 9.4) * .24, ti = .42;
    grid.dots(c, '#3f8fd8', [t * -10, t * 4], 48, 1.4, .3); rad(c, cx, cy, R * 1.55, [[0, 'rgba(20,120,220,.0)'], [.6, 'rgba(24,140,240,.42)'], [.66, 'rgba(30,150,255,.24)'], [1, 'rgba(10,60,160,0)']]);
    c.save(); const g = c.createRadialGradient(cx - R * .4, cy - R * .5, R * .1, cx, cy, R); g.addColorStop(0, '#0a4d92'); g.addColorStop(.7, '#052a5c'); g.addColorStop(1, '#031637'); c.fillStyle = g; c.beginPath(); c.arc(cx, cy, R, 0, TAU); c.fill(); c.restore();
    const cr = Math.cos(ro), sr = Math.sin(ro), ct = Math.cos(ti), st = Math.sin(ti), pj = (x, y, z) => { const X = x * cr + z * sr, Z = z * cr - x * sr; return [cx + X * R, cy - (y * ct - Z * st) * R, y * st + Z * ct]; };
    c.fillStyle = '#a5e0ff'; for (const [lo, la] of GD) { const k = Math.cos(la), q = pj(k * Math.sin(lo), Math.sin(la), k * Math.cos(lo)); if (q[2] < .02 || q[0] < -9 || q[0] > W + 9 || q[1] < -9 || q[1] > H + 9) continue; const r = (1.1 + 1.5 * q[2]) * Math.sqrt(z); c.globalAlpha = .35 + .65 * q[2]; c.fillRect(q[0] - r, q[1] - r, r * 2, r * 2); } c.globalAlpha = 1;
    c.save(); c.globalCompositeOperation = 'lighter'; c.lineCap = 'round'; for (const w of WN) { const hd = mod(t * w.s + w.o, 1) * 58, a = Math.max(0, hd - 13) | 0, b = Math.min(45, hd) | 0; if (b - a < 2) continue; const m = pj(w.p[b * 3], w.p[b * 3 + 1], w.p[b * 3 + 2]); if (m[2] < .05) continue; const col = w.h < .72 ? '110,215,255' : w.h < .9 ? '255,255,255' : '255,140,80'; for (let sg = 0; sg < 2; sg++) { const i0 = sg ? (a + b >> 1) : a, i1 = sg ? b : (a + b >> 1); c.strokeStyle = `rgba(${col},${(sg ? .55 : .2) * m[2]})`; c.lineWidth = (sg ? 1.7 : 1.1) * Math.sqrt(z); c.beginPath(); for (let k = i0; k <= i1; k++) { const q = pj(w.p[k * 3], w.p[k * 3 + 1], w.p[k * 3 + 2]); k === i0 ? c.moveTo(q[0], q[1]) : c.lineTo(q[0], q[1]); } c.stroke(); } } c.restore();
    c.strokeStyle = 'rgba(150,220,255,.6)'; c.lineWidth = 1.5; c.beginPath(); c.arc(cx, cy, R, 0, TAU); c.stroke(); grid.polar(c, '#7fd0ff', cx, cy, R + 26, 16, 2, 72, .35 * u, t * .1);
    // overlay
    const X = 1210, a0 = 10.75; kin(c, 'understand', X - 4, 300, F.ital(118), '#eaf6ff', t, C('world', 'understand') - .75, { size: 118, st: .02 }); kin(c, 'the world', X - 4, 412, F.ital(118), '#ff9a5c', t, C('world', 'the') - .1, { size: 118, st: .02 });
    txt(c, '10-DAY GLOBAL WEATHER FORECAST', X, 540, F.mono(22, 700), '#9fd8ff', { a: P(t, a0, a0 + .3), track: 1 });
    const bar = (y, lab, val, u, w, col) => { txt(c, lab, X, y, F.arch(25, 500), '#cfe9ff', { a: P(t, a0 + .1, a0 + .4) }); c.fillStyle = `rgba(120,190,255,${.16 * P(t, a0 + .1, a0 + .4)})`; rr(c, X, y + 18, 600, 18, 9); c.fill(); c.fillStyle = col; if (u > 0) { rr(c, X, y + 18, Math.max(9, w * u), 18, 9); c.fill(); } txt(c, val, X + 600, y, F.wide(30, 800), col === '#5bbcff' ? '#fff' : col, { align: 'right', a: P(u, .1, .5) }); };
    bar(612, 'Conventional model, supercomputer', 'HOURS', P(t, a0 + .15, 12.9, E.out), 600, '#5bbcff'); bar(710, 'AI model, one chip machine', '< 1 MIN', P(t, a0 + .55, a0 + .9), 14, '#ff8a4a');
    source(c, 'Lam et al., “GraphCast”, Science 2023', '#9fd8ff', P(t, a0 + .4, a0 + .8), X, 820);
    Object.assign(o, { bloom: .8, th: .5, ca: .5, vig: .5, flash: 1 - P(t, 9.4, 9.85, E.out), flC: [1, .93, .8], zb: .12 * (1 - P(t, 9.4, 10)) });
  },
};

// ================================================================ 5 · PROTEIN — complex things, folded
let PR;
export const protein = {
  init() {
    const s = new THREE.Scene(), cam = new THREE.PerspectiveCamera(30, W / H, .1, 200); const n = 150, fold = [], rnd = [], r = rng(8); let p = new THREE.Vector3(0, 0, 0);
    // folded: a bundle of six helices joined by loops
    const hs = [[-3.2, 0, 1.5], [-1.1, 0, -1.6], [1.3, 0, 1.7], [3.1, 0, -1.1], [.4, 0, -4], [-2.4, 0, -4]]; for (let i = 0; i < n; i++) { const k = i / n * 6, hi = Math.floor(k), f = k - hi, up = hi % 2 ? -1 : 1, a = hs[hi], b = hs[Math.min(5, hi + 1)], ht = clamp(f / .8), lp = clamp((f - .8) / .2), y = up * (ht * 8.4 - 4.2) + (lp > 0 ? up * Math.sin(lp * PI) * 1.1 : 0); const an = f * .8 * TAU * 6, rr = lp > 0 ? 1 - lp : 1; fold.push(new THREE.Vector3(lerp(a[0], b[0], E.sine(lp)) + Math.cos(an) * 1.0 * rr, y, lerp(a[2], b[2], E.sine(lp)) + Math.sin(an) * 1.0 * rr)); }
    for (let i = 0; i < n; i++) { const q = i / n - .5; rnd.push(new THREE.Vector3(q * 30 + noise(i * .11, 1) * 7, noise(i * .09, 5) * 10, noise(i * .1, 9) * 9)); }
    s.add(new THREE.HemisphereLight('#ffffff', '#b9a7ff', 2.2)); const k = new THREE.DirectionalLight('#fff', 2.6); k.position.set(5, 9, 10); s.add(k); const rl = new THREE.DirectionalLight('#ff5fb0', 2); rl.position.set(-8, -3, -4); s.add(rl);
    const mat = new THREE.MeshPhysicalMaterial({ vertexColors: true, roughness: .28, clearcoat: .7, clearcoatRoughness: .2 }); const mesh = new THREE.Mesh(new THREE.BufferGeometry(), mat); s.add(mesh); const bead = new THREE.InstancedMesh(new THREE.SphereGeometry(.34, 14, 10), new THREE.MeshPhysicalMaterial({ roughness: .3, clearcoat: .6 }), n); s.add(bead); PR = { s, cam, fold, rnd, mesh, bead, n };
  },
  draw(c, t, L, o) {
    fill(c, '#f3eefb', '#dcd2f4'); grid.iso(c, '#8a74cf', t * 12, 90, .28); rad(c, 640, 540, 700, [[0, 'rgba(255,255,255,.9)'], [1, 'rgba(255,255,255,0)']]);
    const { s, cam, fold, rnd, mesh, bead, n } = PR, pts = []; for (let i = 0; i < n; i++) { const d = i / n * .45, u = P(t, 13.35 + d, 14.35 + d, E.io), w = 1 - u; const v = rnd[i].clone().lerp(fold[i], u); v.x += Math.sin(u * PI) * noise(i * .2, t) * 3; v.y += noise(i * .15, t * .8) * w * 1.2; v.z += noise(i * .15, t * .8 + 30) * w * 1.2; pts.push(v); }
    const crv = new THREE.CatmullRomCurve3(pts), geo = new THREE.TubeGeometry(crv, 520, .3, 9), m = geo.attributes.position.count, col = new Float32Array(m * 3), cc = new THREE.Color(); for (let i = 0; i < m; i++) { const q = i / m; cc.setHSL(mod(.92 - q * .42, 1), .9, .56); col.set([cc.r, cc.g, cc.b], i * 3); } geo.setAttribute('color', new THREE.BufferAttribute(col, 3)); mesh.geometry.dispose(); mesh.geometry = geo;
    const M = new THREE.Matrix4(); const bs = 1 - P(t, 14.3, 14.9); pts.forEach((v, i) => { { const k = Math.max(.001, bs); M.makeScale(k, k, k); } M.setPosition(v); bead.setMatrixAt(i, M); bead.setColorAt(i, cc.setHSL(mod(.92 - i / n * .42, 1), .85, .5)); }); bead.instanceMatrix.needsUpdate = bead.instanceColor.needsUpdate = true;
    const an = t * .55, dz = lerp(34, 27, P(t, 13, 15)); cam.position.set(Math.sin(an) * dz, 4, Math.cos(an) * dz); cam.lookAt(0, 0, -1); cam.setViewOffset(W, H, 330, 0, W, H); kin(c, 'COMPLEX', 88, 216, F.wide(152, 900), '#2a1467', t, C('solve', 'complex') - .03, { size: 152, track: -7, st: .025, out: 16.1, d: .4 }); txt(c, 'things', 96, 310, F.ital(92), '#c0288a', { a: P(t, 14.45, 14.8) });
    draw3(c, s, cam);
    // 1000 cells: one of them is everything we had before
    const X = 1150, Y = 268, cs = 25, sp = 27, k = P(t, 14.55, 15.75, E.in); c.save(); for (let j = 0; j < 40; j++) for (let i = 0; i < 25; i++) { const id = j * 25 + i, x = X + i * sp, y = Y + (j - 0) * (sp * .6), dd = Math.hypot(i, j * .6) / 32; if (id === 0) continue; const on = clamp((k * 1.15 - dd) * 9), a = P(t, 13.9 + dd * .3, 14.2 + dd * .3); c.globalAlpha = a; c.fillStyle = on > 0 ? mix('#cfc2f0', mix('#e0409f', '#5b32d6', dd), on) : '#cfc2f0'; const g = on > 0 && on < 1 ? 1.25 : 1; c.fillRect(x - (g - 1) * 8, y - (g - 1) * 5, cs * g - 4, (cs * .6 - 2) * g); } c.globalAlpha = P(t, 13.6, 13.8); c.fillStyle = '#2a1467'; c.fillRect(X, Y, cs - 4, cs * .6 - 2); c.restore();
    c.save(); c.globalAlpha = P(t, 13.7, 14.0); leader(c, X + 10, Y + 4, X + 70, Y - 78, P(t, 13.7, 14.05), '#2a1467'); txt(c, '190,000 structures', X + 82, Y - 86, F.wide(27, 800), '#2a1467'); txt(c, '50 years of lab work', X + 82, Y - 52, F.ital(31), '#5a4796'); c.restore();
    const cnt = 190000 * Math.pow(200000000 / 190000, k); if (t > 14.5) { txt(c, fmt(cnt), X - 4, Y + 722, F.wide(62, 900), '#c0288a', { track: -2 }); txt(c, 'predicted by AlphaFold, 2022', X, Y + 768, F.ital(34), '#5a4796', { a: P(t, 14.6, 15) }); } source(c, '1 cell = every structure in the PDB · DeepMind / EMBL-EBI', '#2a1467', P(t, 14, 14.4), 96, 1030);
    Object.assign(o, { ...LT, vigC: [.35, .25, .6], vig: .22, ca: .5, bloom: .1 });
  },
};

// ================================================================ 6 · COMPUTER — a job title changes hands
function flap(c, x, y, w, h, a, b, u, col, fg) { // one split-flap cell
  const half = (ch, top, sy) => { c.save(); c.translate(x, y); c.beginPath(); if (sy !== undefined) { c.translate(0, 0); c.scale(1, sy); } c.rect(-w / 2, top ? -h / 2 : 1, w, h / 2 - 1); c.fillStyle = top ? mix(col, '#ffffff', .06) : col; c.fill(); c.clip(); c.fillStyle = fg; setF(c, F.cond(h * .92, 700)); c.textAlign = 'center'; c.textBaseline = 'alphabetic'; c.fillText(ch, 0, h * .325); c.restore(); };
  half(b, true); half(a, false); if (u < .5) half(a, true, Math.cos(u * PI)); else half(b, false, Math.sin((u - .5) * PI)); if (u >= 1) half(b, false);
}
const ABC = 'ABCDEFGHIKLMNORSTUVW';
export const computer = {
  mb: () => 1,
  draw(c, t, L, o) {
    const u = P(t, 16.2, 18.5, E.sine), fl = C('work', 'rebrands'); fill(c, '#e9a400');
    A.computers.draw(c, { cx: lerp(.52, .6, u), cy: lerp(.6, .555, u), zoom: lerp(1.12, 1.36, u), amp: .1, focus: .35, dof: .6, cam: [lerp(-.6, .7, u), .1], gm: 1, cA: '#1a0d00', cB: '#c97a00', cC: '#ffe9a8', ht: .5, cell: 6, con: 1.25, expo: 1.02, scan: P(t, 17.35, 18.15, E.io) * 1.2 - .1 > 0 ? -9 : -9 });
    grid.dots(c, '#1a0d00', [0, 0], 64, 1.6, .28);
    const g = c.createLinearGradient(0, 560, 0, H); g.addColorStop(0, 'rgba(20,10,0,0)'); g.addColorStop(1, 'rgba(20,10,0,.88)'); c.fillStyle = g; c.fillRect(0, 0, W, H);
    // boxes that name the people in the room
    [[.77, .7, .21, .5, 0], [.51, .53, .17, .25, .1], [.21, .37, .1, .17, .2]].forEach(([x, y, w, h, d], i) => { const zm = lerp(1.12, 1.36, u), ax = (W / H) / (1150 / 900), sx = W / 2 + (x - lerp(.52, .6, u)) * W * zm, sy = H / 2 + (y - lerp(.6, .555, u)) * H * zm * ax, a = P(t, 16.55 + d, 16.75 + d, E.out); if (a <= 0) return; const ww = w * W * zm * lerp(1.3, 1, a), hh = h * H * zm * lerp(1.3, 1, a); c.save(); c.globalAlpha = a; c.strokeStyle = '#fff6d8'; c.lineWidth = 3; const q = 26; c.beginPath(); for (const [mx, my] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { const X = sx + mx * ww / 2, Y = sy + my * hh / 2; c.moveTo(X - mx * q, Y); c.lineTo(X, Y); c.lineTo(X, Y - my * q); } c.stroke(); if (i < 2) { c.fillStyle = '#fff6d8'; c.fillRect(sx - ww / 2, sy - hh / 2 - 40, 158, 32); txt(c, 'COMPUTER', sx - ww / 2 + 12, sy - hh / 2 - 16, F.mono(23, 700), '#1a0d00', { track: 1 }); } c.restore(); });
    // split-flap board
    const row = (lab, a, b, y, t0, col, fg) => { const cw = 104, n = 8; txt(c, lab, 100, y - 86, F.mono(22, 700), '#ffd970', { track: 3, a: P(t, 16.3, 16.6) }); for (let i = 0; i < n; i++) { const A0 = a.padEnd(n)[i], B0 = b.padEnd(n)[i], st = t0 + i * .035, steps = A0 === B0 && a === b ? 0 : 5 + i % 3, q = (t - st) / .062; let p = A0, r = A0, f = 1; if (steps && q > 0) { const k = Math.floor(q); f = clamp(q - k); const ch = j => j <= 0 ? A0 : j >= steps ? B0 : ABC[(i * 7 + j * 5) % 20]; p = ch(k); r = ch(k + 1); if (k >= steps) { p = r = B0; f = 1; } } flap(c, 152 + i * (cw + 8), y, cw, 142, p, r, f, col, t > st + .4 && steps ? '#ff7a2a' : fg); } };
    c.save(); const inn = 1 - P(t, 16.15, 16.55, E.outX); c.translate(0, inn * 500); row('JOB TITLE, 1949', 'COMPUTER', 'COMPUTER', 780, 0, '#17120b', '#fff3d0'); row('HELD BY', 'WOMEN', 'MACHINE', 978, fl + .12, '#17120b', '#fff3d0'); c.restore();
    txt(c, 'rebrands', W - 96, 1004, F.ital(150), '#fff3d0', { align: 'right', a: P(t, fl, fl + .3) }); source(c, 'NACA High-Speed Flight Station · Photo: NASA', '#1a0d00', 1, 96, 60);
    Object.assign(o, { bloom: .3, th: .75, grain: .12, ca: .5, vig: .35, vigC: [.12, .05, 0], halT: [.3, .1, 0] });
  },
};

// ================================================================ 7 · DIMENSION — a flat chart turns out to be a city; a tesseract rises over it
let CT;
export const dimension = {
  init() {
    const s = new THREE.Scene(), cam = new THREE.PerspectiveCamera(38, W / H, .1, 400); s.fog = new THREE.Fog('#2a0f3f', 40, 150); const N = 60, geo = new THREE.BoxGeometry(1, 1, 1); geo.translate(0, .5, 0); const mat = new THREE.MeshStandardMaterial({ roughness: .5, metalness: .1 }); mat.onBeforeCompile = sh => { sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 wp; varying float ly;').replace('#include <fog_vertex>', '#include <fog_vertex>\nly=position.y; wp=(modelMatrix*instanceMatrix*vec4(position,1.)).xyz;'); sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 wp; varying float ly;').replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n vec2 w=vec2(fract((wp.x+wp.z)*3.),fract(wp.y*2.2)); float win=step(.35,w.x)*step(.45,w.y)*step(ly,.985)*step(.3,wp.y); float rnd=fract(sin(dot(floor(vec3((wp.x+wp.z)*3.,wp.y*2.2,wp.x*.8)),vec3(12.9,78.2,37.7)))*43758.5); totalEmissiveRadiance+=diffuseColor.rgb*win*step(.55,rnd)*1.1+diffuseColor.rgb*step(.985,ly)*.12;'); };
    const im = new THREE.InstancedMesh(geo, mat, N * N); im.frustumCulled = false; s.add(im); const cells = []; const r = rng(3); for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const x = i - N / 2 + .5, z = j - N / 2 + .5; cells.push({ x, z, h: Math.pow(r(), 2.6) * 11 + .6 + 3 * Math.max(0, noise(x * .12, z * .12)), r: r(), i: -1 }); }
    // 262 tiles in the middle are the data: 92 displaced + 170 created (1 tile = 1 million jobs)
    const near = cells.filter(q => Math.abs(q.x) < 10.5 && Math.abs(q.z) < 6.6).sort((a, b) => a.x - b.x || a.z - b.z); near.slice(0, 262).forEach((q, i) => q.i = i);
    const hl = new THREE.HemisphereLight('#c79bff', '#1a0626', 1.5); s.add(hl); const d = new THREE.DirectionalLight('#ffd0f0', 2.4); d.position.set(-14, 24, 8); s.add(d); const lp = new THREE.PointLight('#d7ff3f', 0, 70, 1.3); lp.position.set(0, 17, -6); s.add(lp);
    // tesseract
    const v = []; for (let i = 0; i < 16; i++) v.push([i & 1 ? 1 : -1, i & 2 ? 1 : -1, i & 4 ? 1 : -1, i & 8 ? 1 : -1]); const e = []; for (let i = 0; i < 16; i++) for (let b = 0; b < 4; b++) if (!(i >> b & 1)) e.push([i, i | 1 << b]); CT = { hl, d, s, cam, im, cells, lp, v, e };
  },
  draw(c, t, L, o) {
    const { s, cam, im, cells, lp, v, e } = CT, tl = P(t, C('dimension', 'into'), 20.3, E.io), M = new THREE.Matrix4(), Q = new THREE.Quaternion(), S = new THREE.Vector3(), T = new THREE.Vector3(), cc = new THREE.Color();
    fill(c, '#1b0830', '#5c1f5e'); rad(c, W / 2, H * .62, 1100, [[0, 'rgba(255,110,140,.55)'], [.5, 'rgba(200,60,160,.22)'], [1, 'rgba(90,20,90,0)']], tl);
    cells.forEach((q, i) => { const d = Math.hypot(q.x, q.z), data = q.i >= 0, on = data ? P(t, 17.98 + q.i * .0022, 18.2 + q.i * .0022, E.back) : 0, up = P(t, 18.8 + d * .035, 19.9 + d * .035, E.out); S.set(lerp(.86, .8, up), Math.max(.03, .08 + up * q.h * (d < 9 ? .3 + d * .078 : 1)), lerp(.86, .8, up)); if (data) { S.x *= Math.max(.01, on); S.z *= Math.max(.01, on); } else if (up <= .001) S.set(.001, .001, .001); T.set(q.x, 0, q.z); M.compose(T, Q, S); im.setMatrixAt(i, M); if (data) cc.set(q.i < 92 ? '#ff3d7f' : '#d2ff35'); else cc.set(q.r < .12 ? '#d2ff35' : q.r < .3 ? '#ff5fa0' : '#6a3aa8'); im.setColorAt(i, cc); }); im.instanceMatrix.needsUpdate = im.instanceColor.needsUpdate = true; im.material.needsUpdate = false;
    const fl = P(t, 20.0, 23.3, E.sine), an = lerp(0, .62, tl) + fl * .75, el = lerp(PI / 2 - .001, .36, tl) - fl * .06, di = lerp(29, 33, tl) - fl * 6; cam.position.set(Math.sin(an) * Math.cos(el) * di, Math.sin(el) * di + tl * 3.4, Math.cos(an) * Math.cos(el) * di); cam.up.set(0, tl > .02 ? 1 : 0, tl > .02 ? 0 : -1); if (tl <= .02) cam.up.set(0, 0, -1); cam.lookAt(0, tl * 8.6, 0); lp.intensity = P(t, 19.2, 20.4) * 380; CT.hl.intensity = lerp(1.9, 1.1, tl); CT.d.intensity = lerp(1.1, 1.5, tl); cam.updateMatrixWorld(); draw3(c, s, cam);
    // 4D cube, projected 4D -> 3D -> screen
    const tu = P(t, C('dimension', 'dimension') - .05, 20.6, E.outX); if (tu > 0) { const a = t * .9, b = t * .55, pt = v.map(([x, y, z, w]) => { let X = x * Math.cos(a) - w * Math.sin(a), Wq = x * Math.sin(a) + w * Math.cos(a), Y = y * Math.cos(b) - z * Math.sin(b), Z = y * Math.sin(b) + z * Math.cos(b); const Y2 = Y * Math.cos(a * .6) - Wq * Math.sin(a * .6); Wq = Y * Math.sin(a * .6) + Wq * Math.cos(a * .6); const k = 2.3 / (2.9 - Wq) * 2.5 * tu, q = new THREE.Vector3(X * k, Y2 * k + 12.6, Z * k).project(cam); return [(q.x * .5 + .5) * W, (-.5 * q.y + .5) * H, Wq]; });
      c.save(); c.globalCompositeOperation = 'lighter'; c.lineCap = 'round'; for (const [i, j] of e) { const A = pt[i], B = pt[j], w = (A[2] + B[2]) / 2; c.strokeStyle = `rgba(210,255,60,${.35 + .25 * (w + 1)})`; c.lineWidth = 2.5 + (w + 1.4) * 2.2; c.beginPath(); c.moveTo(A[0], A[1]); c.lineTo(B[0], B[1]); c.stroke(); } const f = [[0, 1, 3, 2], [8, 9, 11, 10], [0, 1, 9, 8], [4, 5, 7, 6]]; f.forEach((q, i) => { c.fillStyle = `rgba(255,95,160,${.1 + .03 * i})`; c.beginPath(); q.forEach((k, n) => n ? c.lineTo(pt[k][0], pt[k][1]) : c.moveTo(pt[k][0], pt[k][1])); c.fill(); }); for (const p of pt) { c.fillStyle = '#f6ffd0'; c.beginPath(); c.arc(p[0], p[1], 6 + (p[2] + 1) * 3, 0, TAU); c.fill(); } c.restore(); }
    // data labels
    const out = 1 - P(t, 21.35, 21.75), a = P(t, 18.1, 18.4) * out, drop = tl * 0; c.save(); c.globalAlpha = out; const box = lerp(0, 1, tl);
    const lbl = (x, y, n, s1, col, al) => { txt(c, n, x, y, F.wide(94, 900), col, { align: al, a, track: -3 }); txt(c, s1, x, y + 44, F.arch(30, 600), '#ffe8fb', { align: al, a }); }; const g = c.createLinearGradient(0, 700, 0, H); g.addColorStop(0, 'rgba(20,4,34,0)'); g.addColorStop(1, 'rgba(20,4,34,.9)'); c.fillStyle = g; c.fillRect(0, 700, W, 380);
    lbl(96, 930, '–' + Math.round(92 * P(t, 18.0, 18.7)) + 'M', 'jobs displaced by 2030', '#ff5b92', 'left'); lbl(W - 96, 930, '+' + Math.round(170 * P(t, 18.15, 19.0)) + 'M', 'new jobs created by 2030', '#d2ff35', 'right'); source(c, '1 tile = 1 million jobs · all drivers, incl. AI · World Economic Forum, Future of Jobs Report 2025', '#ffe8fb', a, 96, 1040); c.restore();
    kin(c, 'never seen before', W / 2, 1000, F.ital(120), '#fff', t, C('dimension', 'never') + 1.2, { align: 'center', size: 120, st: .02 });
    Object.assign(o, { bloom: .75, th: .55, ca: .5 + tl * .4, vig: .5, shT: [.012, 0, .025], barrel: .25 + tl * .4 });
  },
};
