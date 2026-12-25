import { THREE, W, H, TAU, PI, clamp, lerp, mod, E, P, rng, h1, noise, fbm, mix, rgba, canvas, F, setF, txt, tw, kin, fmt, source, leader, rr, cursor, grid, rad, fill, draw3 } from './engine.js';
import { A, C, eachRing } from './assets.js';
const OR = '#ff5a1f', LT = { th: .97, bloom: .12, vig: .16, vigC: [.25, .2, .15], grain: .09, ca: .35, halT: [0, 0, 0] };

// ================================================================ 8 · EYE → FLOWER — the same 900 fibres, scary then beautiful
const NF = 900; let FB;
export const eye = {
  init() { const r = rng(21); FB = [...Array(NF)].map((_, i) => ({ a: i / NF * TAU + (r() - .5) * .02, l: .72 + r() * .36, w: r(), c: r(), k: r() - .5, p: i % 9 })); },
  draw(c, t, L, o) {
    const sc = C('scary', 'scary'), be = C('beautiful', 'beautiful'), to = C('beautiful', 'together'), m = P(t, be - .12, be + .95, E.io), open = P(t, 23.0, 23.55, E.out), half = P(t, to + .05, to + .6, E.io);
    fill(c, mix('#0a0103', '#04142b', m), mix('#1c0206', '#0a3a4a', m)); rad(c, W / 2, H / 2, 1000, [[0, 'rgba(255,150,190,.38)'], [.45, 'rgba(70,110,220,.2)'], [1, 'rgba(0,0,0,0)']], m * (1 - half * .4)); rad(c, W / 2, H / 2, 900, [[0, 'rgba(255,20,10,.3)'], [1, 'rgba(60,0,0,0)']], (1 - m));
    if (half > 0) { c.save(); c.globalAlpha = half; c.beginPath(); c.rect(0, 0, W / 2, H); c.clip(); fill(c, '#0a0103', '#1c0206'); rad(c, W / 2, H / 2, 900, [[0, 'rgba(255,20,10,.3)'], [1, 'rgba(60,0,0,0)']]); c.restore(); }
    grid.polar(c, mix('#ff2a1a', '#7fe0ff', m), W / 2, H / 2, 180, 78, 14, 48, .1 + .06 * m, t * .05);
    // saccades: the eye looks around, then locks on you
    const lk = [[0, -.5, .1], [23.45, .6, -.15], [23.72, -.35, .25], [sc, 0, 0]]; let q = 0; while (q + 1 < lk.length && lk[q + 1][0] <= t) q++; const pv = lk[Math.max(0, q - 1)], u = P(t, lk[q][0], lk[q][0] + .09, E.out), gx = lerp(pv[1], lk[q][1], u) * (1 - m), gy = lerp(pv[2], lk[q][2], u) * (1 - m); const cx = W / 2 + gx * 220, cy = H / 2 + gy * 180; const dil = P(t, sc, sc + .5, E.outX), breathe = Math.sin(t * 2.2) * .03;
    const RR = k => [lerp(lerp(118, 205, dil), 34, k), lerp(lerp(395, 430, dil), 470, k) * (1 + breathe)], R0 = RR(m)[0];
    c.save(); c.globalCompositeOperation = 'lighter'; c.lineCap = 'round';
    for (const f of FB) {
      const right = Math.cos(f.a) > 0, mm = lerp(m, right ? 1 : 0, half), [R0, R1] = RR(mm), wob = noise(f.a * 3, t * .7, f.w * 4);
      const pet = Math.abs(Math.cos(f.a * 4 + t * .22)), petal = .34 + .66 * Math.pow(pet, .7), r1e = R1 * (.88 + .16 * wob + .1 * f.k), r1f = 520 * petal * f.l * (.94 + .06 * Math.sin(t * 1.7 + f.p)); const bloomU = clamp(mm * 1.35 - f.w * .35); const r1 = lerp(r1e, lerp(120, r1f, E.back(bloomU)), mm), r0 = lerp(R0 * (1 + .12 * wob), 26 + 16 * f.w, mm);
      const tw = lerp(.03 * f.k, .55 * f.k + .5 * Math.sin(f.a * 4 + t * .22) * .35, mm), a0 = f.a, a1 = f.a + tw, am = f.a + tw * .3 + wob * lerp(.06, .16, mm), rm = lerp(r0, r1, .55);
      const e = f.c < .5 ? '#ff1e10' : f.c < .8 ? '#ff6a00' : '#7a0010', b = f.c < .34 ? '#ff5fa8' : f.c < .62 ? '#ffb347' : f.c < .85 ? '#6fd8ff' : '#fff2d8'; const px = lerp(cx, W / 2, mm), py = lerp(cy, H / 2, mm);
      c.strokeStyle = mix(e, b, mm); c.globalAlpha = lerp(.42, .34, mm) * open; c.lineWidth = lerp(2.6, 1.7, mm); c.beginPath(); c.moveTo(px + Math.cos(a0) * r0, py + Math.sin(a0) * r0); c.quadraticCurveTo(px + Math.cos(am) * rm, py + Math.sin(am) * rm, px + Math.cos(a1) * r1, py + Math.sin(a1) * r1); c.stroke();
      if (mm > .3 && f.c > .5) { c.globalAlpha = (mm - .3) * .9; c.fillStyle = mix(b, '#ffffff', .4); c.beginPath(); c.arc(px + Math.cos(a1) * r1, py + Math.sin(a1) * r1, 1.5 + 2.6 * f.w, 0, TAU); c.fill(); }
    }
    c.restore();
    // pupil / core
    const pr = R0 * lerp(1, .0, m); if (pr > 2) { c.fillStyle = '#020001'; c.beginPath(); c.ellipse(cx, cy, pr * lerp(.34, .96, dil), pr, 0, 0, TAU); c.fill(); cursor(c, cx - pr * .3, cy - pr * .42, 46, '#ffd9cc', .95); cursor(c, cx, cy, 30, '#ff2a10', dil * (.6 + .4 * Math.sin(t * 30))); }
    rad(c, W / 2, H / 2, 210, [[0, 'rgba(255,244,214,1)'], [.25, 'rgba(255,170,120,.7)'], [1, 'rgba(255,90,160,0)']], m, 'lighter');
    if (half > 0) { c.save(); c.beginPath(); c.rect(0, 0, W / 2, H); c.clip(); c.fillStyle = '#020001'; c.beginPath(); c.arc(W / 2, H / 2, 205 * half, 0, TAU); c.fill(); cursor(c, W / 2 - 66, H / 2 - 86, 46, '#ffd9cc', half); c.restore(); }
    // pollen
    c.save(); c.globalCompositeOperation = 'lighter'; for (let i = 0; i < 110; i++) { const a = h1(i) * TAU + t * .1, rr = mod(h1(i + 50) * 900 + (t - be) * 90, 950), z = h1(i + 7); c.fillStyle = i % 3 ? `rgba(255,190,150,${.5 * m * (1 - rr / 950)})` : `rgba(130,225,255,${.55 * m * (1 - rr / 950)})`; c.beginPath(); c.arc(W / 2 + Math.cos(a) * rr * 1.3, H / 2 + Math.sin(a) * rr, 1.5 + z * z * 11, 0, TAU); c.fill(); } c.restore();
    // eyelids
    const lid = 1 - P(t, 23.05, 23.42, E.out); if (lid > 0) { c.fillStyle = '#000'; for (const s of [-1, 1]) { c.beginPath(); c.moveTo(0, s < 0 ? 0 : H); c.lineTo(0, H / 2 + s * 0); c.quadraticCurveTo(W / 2, H / 2 + s * (1 - lid) * 1300, W, H / 2); c.lineTo(W, s < 0 ? 0 : H); c.fill(); } }
    kin(c, 'SCARY', 80, H - 96, F.cond(300, 900), '#ff2414', t, sc - .02, { size: 270, st: .03, out: to + .05 > be ? be - .1 : 0, d: .35 }); kin(c, 'beautiful', W - 90, 236, F.ital(230), '#ffe3cf', t, be, { align: 'right', size: 210, st: .03, d: .7, out: to + .05 });
    if (half > 0) { c.fillStyle = `rgba(255,255,255,${.9 * half})`; c.fillRect(W / 2 - 1.5, H / 2 - H / 2 * half, 3, H * half); kin(c, 'SCARY', 80, H - 96, F.cond(190, 900), '#ff2414', t, to + .2, { size: 170 }); kin(c, 'beautiful', W - 90, H - 96, F.ital(170), '#ffe3cf', t, to + .3, { align: 'right', size: 170 }); }
    Object.assign(o, { bloom: .85, th: .42, ca: .8 - .4 * m, vig: .75, glitch: t > sc && t < sc + .14 ? .7 : 0, shake: t > sc && t < sc + .35 ? [(h1(t * 90) - .5) * .01, (h1(t * 70) - .5) * .014] : [0, 0], grain: .09 });
  },
};

// ================================================================ 9 · HATE-LOVE — two-colour riso print, misregistered
let RT;
export const hatelove = {
  init() { const [m, x] = canvas(480, 270); x.fillStyle = '#fff'; x.fillRect(0, 0, 480, 270); RT = [m, x]; },
  draw(c, t, L, o) {
    const s0 = C('hatelove', 'hate'), st = Math.floor(t * 12) / 12, j = i => (h1(st * 31 + i) - .5); fill(c, '#f4ead6'); grid.cross(c, '#c9b48c', [0, 0], 96, 5, .5);
    const beat = Math.max(0, 1 - mod(t - s0, .62) * 3.2), BL = '#1f3bd8', RD = '#ff2e4d', a = P(t, s0 - .03, s0 + .22, E.outX), b = P(t, s0 + .32, s0 + .6, E.outX);
    // heart in halftone
    c.save(); c.globalCompositeOperation = 'multiply'; const hs = 27 * (1 + beat * .07), heart = (x, y) => { const X = x / hs / 16 * 1.05, Y = -y / hs / 16 * 1.05 + .12; return (X * X + Y * Y - 1) ** 3 - X * X * Y ** 3 * 2.1; };
    c.fillStyle = RD; for (let y = -30; y <= 30; y++) for (let x = -34; x <= 34; x++) { const ox = (x + (y & 1) * .5) * 19, oy = y * 16.5, v = heart(ox, oy); if (v > 0) continue; const r = 2.5 + 7.6 * clamp(.5 + oy / 700 + noise(x * .13, y * .13, st) * .5 + beat * .3) * P(t, 27.8, 28.25); c.beginPath(); c.arc(W / 2 + ox, H / 2 - 30 + oy, r, 0, TAU); c.fill(); }
    c.translate(j(1) * 5, j(2) * 5);
    const sl = P(t, s0 + .95, s0 + 1.55, E.io), dy = 118 * sl + beat * 8; // the two words press into each other
    c.save(); c.translate(lerp(-1500, 0, a), 0); txt(c, 'HATE', W / 2 - 12, 540 + dy, F.anton(610), BL, { align: 'center', track: 4 }); c.restore();
    c.save(); c.translate(lerp(1500, 0, b), 0); txt(c, 'LOVE', W / 2 + 14, 1052 - dy, F.anton(610), RD, { align: 'center', track: 4 }); c.restore();
    c.restore();
    // pulse line
    c.save(); c.globalCompositeOperation = 'multiply'; c.strokeStyle = BL; c.lineWidth = 9; c.lineJoin = 'round'; c.beginPath(); const hd = P(t, 27.85, 29.3, E.lin) * (W + 100); for (let x = 0; x < hd; x += 6) { const k = mod(x / 520, 1), y = k > .44 && k < .47 ? -60 : k >= .47 && k < .505 ? 240 : k >= .505 && k < .54 ? -170 : k > .6 && k < .68 ? 34 : 0; x ? c.lineTo(x, 574 - y) : c.moveTo(x, 574); } c.stroke(); c.restore();
    for (const [x, y] of [[70, 70], [W - 70, 70], [70, H - 70], [W - 70, H - 70]]) { c.strokeStyle = '#1a1a2a'; c.lineWidth = 2; c.beginPath(); c.arc(x, y, 15, 0, TAU); c.moveTo(x - 26, y); c.lineTo(x + 26, y); c.moveTo(x, y - 26); c.lineTo(x, y + 26); c.stroke(); }
    Object.assign(o, { ...LT, grain: .17, ca: .15, vig: .1, shake: [beat * .002, 0] });
  },
};

// ================================================================ 10 · YIN & YANG — contour lines against circuit lines
let YY;
export const yinyang = {
  init() { // pre-draw both textures once
    const S = 1400, [a, x] = canvas(S, S), [b, y] = canvas(S, S); x.fillStyle = '#f5f4ef'; x.fillRect(0, 0, S, S); x.strokeStyle = '#111'; x.lineWidth = 2.2;
    const G = 175, f = []; for (let j = 0; j <= G; j++) for (let i = 0; i <= G; i++) f.push(fbm(i * .028, j * .028, 4) * 8 + Math.hypot(i - 87, j - 87) * .035); const at = (i, j) => f[j * (G + 1) + i], q = S / G; x.beginPath(); for (let l = -8; l < 10; l += .42) for (let j = 0; j < G; j++) for (let i = 0; i < G; i++) { const v = [at(i, j), at(i + 1, j), at(i + 1, j + 1), at(i, j + 1)], pts = [], e = [[0, 0, 1, 0], [1, 0, 1, 1], [1, 1, 0, 1], [0, 1, 0, 0]]; for (let k = 0; k < 4; k++) { const A0 = v[k], B0 = v[(k + 1) % 4]; if ((A0 < l) !== (B0 < l)) { const u = (l - A0) / (B0 - A0); pts.push([(i + lerp(e[k][0], e[k][2], u)) * q, (j + lerp(e[k][1], e[k][3], u)) * q]); } } if (pts.length >= 2) { x.moveTo(...pts[0]); x.lineTo(...pts[1]); } } x.stroke();
    y.fillStyle = '#0b0b0d'; y.fillRect(0, 0, S, S); y.strokeStyle = y.fillStyle = '#f5f4ef'; y.lineWidth = 2.2; const r = rng(4), g = 28, used = new Set(); const D = [[1, 0], [1, 1], [0, 1], [-1, 1], [-1, 0], [-1, -1], [0, -1], [1, -1]]; for (let n = 0; n < 900; n++) { let i = r() * 50 | 0, j = r() * 50 | 0, d = r() * 4 | 0; d *= 2; if (used.has(i + ',' + j)) continue; const p = [[i, j]]; used.add(i + ',' + j); for (let k = 0; k < 16; k++) { if (r() < .22) d = mod(d + (r() < .5 ? 1 : -1), 8); const ni = i + D[d][0], nj = j + D[d][1]; if (used.has(ni + ',' + nj) || ni < 0 || nj < 0 || ni > 50 || nj > 50) break; i = ni; j = nj; used.add(i + ',' + j); p.push([i, j]); } if (p.length < 2) continue; y.beginPath(); p.forEach((k, m) => m ? y.lineTo(k[0] * g, k[1] * g) : y.moveTo(k[0] * g, k[1] * g)); y.stroke(); for (const k of [p[0], p[p.length - 1]]) { y.beginPath(); y.arc(k[0] * g, k[1] * g, 5.5, 0, TAU); r() < .5 ? y.fill() : (y.stroke()); } }
    YY = { a, b, S };
  },
  draw(c, t, L, o) {
    fill(c, '#e9e8e2'); c.fillStyle = '#131316'; c.fillRect(0, 0, W / 2, H); const y0 = C('yin', 'yin'), y1 = C('yin', 'yang'), R = 372, inn = P(t, 29.55, 30.5, E.outX), end = P(t, 31.0, 31.86, E.in), Z = lerp(3.4, 1, inn) * (1 + end * 48), rot = lerp(2.6, 0, P(t, 29.5, 31.2, E.out)) + (t - 30) * .55 - end * .9; const ex = 0, ey = R / 2, zt = P(end, 0, .22, E.io); // zoom target: black dot in the white half
    grid.polar(c, '#77756e', W / 2, H / 2, R + 34, 34, 22, 90, .32, -t * .08); c.save(); c.translate(W / 2, H / 2); c.scale(Z, Z); c.rotate(rot * (1 - end) + end * rot); c.translate(0, ey * zt);
    const half = (tx, s) => { c.save(); c.beginPath(); if (s > 0) { c.arc(0, 0, R, -PI / 2, PI / 2); c.arc(0, R / 2, R / 2, PI / 2, -PI / 2, true); c.arc(0, -R / 2, R / 2, PI / 2, -PI / 2, false); } else { c.arc(0, 0, R, PI / 2, -PI / 2); c.arc(0, -R / 2, R / 2, -PI / 2, PI / 2, false); c.arc(0, R / 2, R / 2, -PI / 2, PI / 2, true); } c.clip(); c.rotate(-rot * .6); c.drawImage(tx, -YY.S / 2 * .72, -YY.S / 2 * .72, YY.S * .72, YY.S * .72); c.restore(); };
    c.save(); c.shadowColor = 'rgba(0,0,0,.45)'; c.shadowBlur = 70; c.shadowOffsetY = 34; c.fillStyle = '#111'; c.beginPath(); c.arc(0, 0, R, 0, TAU); c.fill(); c.restore(); half(YY.b, 1); half(YY.a, -1);
    const e1 = P(t, y0, y0 + .4, E.back), e2 = P(t, y1, y1 + .4, E.back); c.fillStyle = '#0b0b0d'; c.beginPath(); c.arc(0, -R / 2, 66 * Math.max(0, e1), 0, TAU); c.fill(); c.fillStyle = '#f5f4ef'; c.beginPath(); c.arc(0, R / 2, 66 * Math.max(0, e2), 0, TAU); c.fill();
    if (e2 > .1) { c.save(); c.translate(0, R / 2); c.rotate(-rot); c.strokeStyle = '#111'; c.lineWidth = 2; for (let i = 1; i < 9; i++) { c.beginPath(); for (let a = 0; a <= 60; a++) { const q = a / 60 * TAU, r = i * 6.6 * (1 + .1 * noise(Math.cos(q) * 1.4 + i * .2, Math.sin(q) * 1.4)) * e2; a ? c.lineTo(Math.cos(q) * r, Math.sin(q) * r * 1.12) : c.moveTo(Math.cos(q) * r, Math.sin(q) * r * 1.12); } c.stroke(); } c.restore(); }
    if (e1 > .1) { c.save(); c.translate(0, -R / 2); c.rotate(-rot); cursor(c, 0, 0, 50 * e1, OR); c.restore(); } c.restore();
    kin(c, 'yin', 130, H / 2 + 60, F.ital(230), '#f5f4ef', t, y0, { size: 210, out: 31.15, d: .4 }); kin(c, 'yang', W - 90, H / 2 + 60, F.ital(230), '#0b0b0d', t, y1, { size: 210, align: 'right', out: 31.15, d: .4 });
    Object.assign(o, { ...LT, vig: .4, vigC: [.1, .1, .1], ca: .25, grain: .11, zb: end * .22, bloom: .15 });
  },
};

// ================================================================ 11 · DESTROY — a survey, then ash
let IC;
const person = (c, x, y, s) => { c.beginPath(); c.arc(x, y - s * .33, s * .155, 0, TAU); c.fill(); rr(c, x - s * .2, y - s * .14, s * .4, s * .34, s * .12); c.fill(); rr(c, x - s * .13, y + s * .0, s * .115, s * .48, s * .05); c.fill(); rr(c, x + s * .015, y + s * .0, s * .115, s * .48, s * .05); c.fill(); };
export const destroy = {
  init() { const S = 80, [m, x] = canvas(S, S); x.fillStyle = '#fff'; person(x, S / 2, S / 2, S * .96); const d = x.getImageData(0, 0, S, S).data; IC = []; for (let j = 2; j < S; j += 5) for (let i = 2; i < S; i += 5) if (d[(j * S + i) * 4 + 3] > 128) IC.push([(i - S / 2) / S, (j - S / 2) / S]); },
  draw(c, t, L, o) {
    const de = C('destroy', 'destroy'), hu = C('destroy', 'humanity') + .28, burn = P(t, hu, hu + 1.0, E.io); fill(c, mix('#ea1c0d', '#0d0202', burn), mix('#c40f06', '#1c0503', burn));
    // shock rings and hazard hatch
    c.save(); c.globalAlpha = .14 * (1 - burn); c.fillStyle = '#000'; for (let i = -20; i < 40; i++) { c.beginPath(); const x = i * 110 + mod(t * 60, 110); c.moveTo(x, 0); c.lineTo(x + 55, 0); c.lineTo(x - 545, H); c.lineTo(x - 600, H); c.fill(); } c.restore();
    const gx = 1040, gy = 120, st = 84, sl = P(t, 31.86, 32.35, E.outX), N = Math.round(38 * P(t, 32.25, 33.1, E.out)), order = i => (i * 37 + 11) % 100;
    const boom = [gx - 160, H / 2]; if (t > hu) { rad(c, boom[0], boom[1], 1500, [[0, 'rgba(255,230,170,1)'], [.12, 'rgba(255,140,40,.9)'], [.5, 'rgba(200,20,0,.35)'], [1, 'rgba(60,0,0,0)']], (1 - P(t, hu + .1, hu + 1.5)) * P(t, hu, hu + .08), 'lighter'); for (let i = 0; i < 4; i++) { const r = P(t, hu + i * .07, hu + 1.2 + i * .1, E.out) * 2100; c.strokeStyle = `rgba(255,190,110,${.7 * (1 - r / 2100)})`; c.lineWidth = 14 * (1 - r / 2300); c.beginPath(); c.arc(boom[0], boom[1], r, 0, TAU); c.stroke(); } }
    for (let i = 0; i < 100; i++) {
      const x = gx + (i % 10) * st, y = gy + (i / 10 | 0) * st + st / 2, on = order(i) < N, u = clamp((sl * 1.6 - i / 160) * 1.1), pop = on ? 1 + .35 * (1 - clamp((38 * P(t, 32.25, 33.1, E.out) - order(i)) / 4)) : 1; const dist = Math.hypot(x - boom[0], y - boom[1]), th = hu + .06 + dist / 1500, age = t - th; const col = on ? '#fff4e6' : '#1a0302';
      if (age < 0) { c.save(); c.globalAlpha = u; c.fillStyle = col; person(c, x + (1 - u) * 60, y, st * .9 * pop); c.restore(); }
      else if (age < 2) { const ax = (x - boom[0]) / dist, ay = (y - boom[1]) / dist; c.fillStyle = burn > .5 && !on ? '#5a1408' : col; for (let k = 0; k < IC.length; k++) { const [qx, qy] = IC[k], h = h1(i * 131 + k), g = h1(i * 17 + k * 3), del = age - h * .16; const a = Math.max(0, del), d = (a * 900 * (.3 + h) + a * a * 300) , nx = noise(x * .01 + qx, y * .01 + qy + t) * a * 260; c.globalAlpha = clamp(1.25 - a * .85); const s = 5.2 * clamp(1 - a * .45); c.fillStyle = a > .1 && g > .6 ? mix('#ffb45a', '#d02a08', clamp(a)) : (on ? '#fff4e6' : '#2a0603'); c.fillRect(x + qx * st * .9 + ax * d + nx, y + qy * st * .9 + ay * d + nx * .6 - a * a * 90, s, s); } c.globalAlpha = 1; }
    }
    // type
    const out = hu - .02, k = N >= 38 ? 1 : 0; c.save(); const kick = t > hu ? 1 - P(t, hu, hu + .4) : 1; c.globalAlpha = kick; kin(c, 'SOMETHING', 90, 250, F.cond(180, 900), '#1a0302', t, 31.93, { size: 160, st: .02, d: .35 }); txt(c, 'that could', 96, 330, F.ital(84), '#fff4e6', { a: P(t, 32.45, 32.65) }); kin(c, 'DESTROY', 84, 545, F.anton(250), '#fff4e6', t, de - .02, { size: 230, st: .02, d: .3 });
    txt(c, '38–51%', 90, 730, F.wide(104, 900), '#1a0302', { track: -4, a: P(t, 32.3, 32.5) }); const a2 = P(t, 32.45, 32.7); txt(c, 'of AI researchers see at least a 10% chance', 94, 790, F.arch(33, 650), '#fff4e6', { a: a2 }); txt(c, 'of an outcome as bad as human extinction.', 94, 834, F.arch(33, 650), '#fff4e6', { a: a2 }); source(c, 'Grace et al., 2,778 researchers surveyed, 2023', '#1a0302', a2 * 1.2, 96, 900); c.restore();
    kin(c, 'humanity', W / 2, H / 2 + 70, F.ital(260), '#ffcfa0', t, hu + .55, { align: 'center', size: 240, st: .05, d: .8 });
    const sh = t > hu ? Math.exp(-(t - hu) * 3.2) : t < 32.1 ? Math.exp(-(t - 31.86) * 9) * .5 : 0; Object.assign(o, { th: .75 - burn * .3, bloom: .3 + burn * .6, vig: .35 + burn * .3, ca: .4 + sh * 3, flash: t > hu ? Math.exp(-(t - hu) * 9) : 0, flC: [1, .95, .85], shake: [(h1(t * 97) - .5) * .03 * sh, (h1(t * 61) - .5) * .04 * sh], zb: sh * .12, zc: [.45, .5], grain: .1, halT: [.5, .05, 0] });
  },
};

// ================================================================ 12 · REVOLUTIONIZE — 580 years as one rising line at sunrise
const REV = [[1440, 'Printing', 'printer', 0], [1769, 'Steam', null, 1], [1879, 'Light', null, 2], [1903, 'Flight', 'flight', 0], [1969, 'Moon', 'apollo', 0], [1991, 'Web', null, 3], [2022, 'AI', null, 4]];
const rx = y => (y - 1440) * 5.4, ry = y => -(Math.pow((y - 1440) / 582, 2.4) * 620 + Math.sin(y * .03) * 26);
export const revolution = {
  mb: t => t > 35.6 && t < 38.4 ? 7 : 1,
  draw(c, t, L, o) {
    const yr = lerp(1432, 2022, Math.pow(P(t, 35.5, 37.85, E.sine), .8)), up = P(t, 37.85, 39.9, E.inX === 0 ? E.in : E.io), cxw = lerp(rx(yr), rx(2022), up) - 300 * (1 - up), cyw = ry(yr) - 40 - up * 1500, Z = lerp(1.12, .9, up);
    const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, mix('#8fc7e8', '#2f7fd0', up)); g.addColorStop(.55, mix('#ffd9a8', '#a9dcf5', up)); g.addColorStop(1, mix('#ff9a76', '#ffe2b0', up)); c.fillStyle = g; c.fillRect(0, 0, W, H);
    const sx = lerp(1500, W / 2 + 60, up), sy = lerp(700, 430, up) - (t - 35.4) * 22; rad(c, sx, sy, 1000, [[0, 'rgba(255,250,225,1)'], [.16, 'rgba(255,240,190,.85)'], [.5, 'rgba(255,205,130,.35)'], [1, 'rgba(255,200,120,0)']]); c.fillStyle = '#fffbe8'; c.beginPath(); c.arc(sx, sy, 150, 0, TAU); c.fill();
    c.save(); c.translate(sx, sy); c.rotate(t * .07); c.fillStyle = 'rgba(255,250,220,.16)'; for (let i = 0; i < 18; i++) { c.rotate(TAU / 18); c.beginPath(); c.moveTo(170, -8); c.lineTo(1700, -90); c.lineTo(1700, 90); c.lineTo(170, 8); c.fill(); } c.restore();
    grid.dots(c, '#ffffff', [-cxw * .12, -cyw * .12], 56, 2, .38);
    // paper-cut hills in parallax
    [['#f0a48a', .16, 640, 150], ['#cf7a78', .3, 760, 130], ['#8c5270', .55, 880, 110]].forEach(([col, k, base, amp], i) => { c.fillStyle = col; c.beginPath(); c.moveTo(0, H + 9); for (let x = 0; x <= W; x += 16) c.lineTo(x, base - cyw * k * .55 + up * 500 * k - amp * (noise((x + cxw * k) * .0021 + i * 9, i) * .8 + .3 * noise((x + cxw * k) * .007, i + 4)) - 40); c.lineTo(W, H + 9); c.fill(); });
    c.save(); c.translate(W / 2, H * .66); c.scale(Z, Z); c.translate(-cxw, -cyw);
    const y1 = Math.min(2022, yr), path = (dy = 0) => { c.beginPath(); for (let y = 1380; y <= y1; y += 3) { const X = rx(y), Y = ry(y) + dy; y === 1380 ? c.moveTo(X, Y) : c.lineTo(X, Y); } c.lineTo(rx(y1), ry(y1) + dy); if (up > 0) { const X = rx(2022), Y = ry(2022); c.bezierCurveTo(X + 70 * up, Y - 40 * up + dy, X + 130 * Math.min(1, up * 2), Y - 500 * up + dy, X + 150 * Math.min(1, up * 2), Y - 2100 * up); } };
    c.lineCap = 'round'; c.lineJoin = 'round'; c.strokeStyle = 'rgba(90,20,60,.25)'; c.lineWidth = 16; path(16); c.stroke(); c.strokeStyle = '#fff'; c.lineWidth = 18; path(); c.stroke(); c.strokeStyle = '#ff3d2e'; c.lineWidth = 9; path(); c.stroke();
    for (let y = 1440; y <= 2020; y += 10) if (y <= yr) { const M = y % 100 === 0; c.fillStyle = '#5a2348'; c.fillRect(rx(y) - 1, ry(y) + 22, 2, M ? 30 : 14); if (M) txt(c, String(y), rx(y), ry(y) + 86, F.mono(26, 700), '#5a2348', { align: 'center' }); }
    REV.forEach(([y, name, img, ic], i) => {
      const tt = clamp((yr - y + 22) / 34), a = Math.max(0, E.back(tt)); if (tt <= 0) return; const X = rx(y), hi = [250, 250, 235, 470, 205, 470, 285][i], Y = ry(y) - hi, R = [128, 104, 92, 118, 122, 88, 112][i] * a; c.strokeStyle = '#5a2348'; c.lineWidth = 3; c.beginPath(); c.moveTo(X, ry(y)); c.lineTo(X, Y + R); c.stroke(); c.fillStyle = '#fff'; c.beginPath(); c.arc(X, ry(y), 15, 0, TAU); c.fill(); c.fillStyle = '#ff3d2e'; c.beginPath(); c.arc(X, ry(y), 8, 0, TAU); c.fill();
      c.save(); c.shadowColor = 'rgba(90,20,60,.4)'; c.shadowBlur = 34; c.shadowOffsetY = 18; c.fillStyle = '#fffaf0'; c.beginPath(); c.arc(X, Y, R + 9, 0, TAU); c.fill(); c.restore(); c.save(); c.beginPath(); c.arc(X, Y, R, 0, TAU); c.clip();
      if (img) { const im = A.img[img], fx = { printer: .5, flight: .47, apollo: .42 }[img], fy = { printer: .55, flight: .42, apollo: .42 }[img], sc = { printer: 340, flight: 620, apollo: 520 }[img] / im.width * (1.12 - .12 * a), pn = (t - 36.5) * 14; c.fillStyle = '#f4ead6'; c.fillRect(X - 200, Y - 200, 400, 400); c.drawImage(im, X - im.width * sc * fx - pn, Y - im.height * sc * fy, im.width * sc, im.height * sc); c.globalCompositeOperation = 'soft-light'; c.fillStyle = '#ff8a5a'; c.globalAlpha = .6; c.fillRect(X - 200, Y - 200, 400, 400); }
      else icon(c, ic, X, Y, R, t); c.restore();
      txt(c, String(y), X, Y - R - 58, F.wide(44, 900), '#5a2348', { align: 'center', a: tt }); txt(c, name, X, Y - R - 22, F.ital(42), '#c22a3a', { align: 'center', a: tt });
    }); c.restore();
    // clouds rushing past on the way up
    if (up > 0) for (let i = 0; i < 16; i++) { const z = .5 + h1(i) * 1.1, y = mod(h1(i + 20) * 1700 + up * 2300 * z, 1700) - 300, x = h1(i + 40) * W; c.save(); c.globalAlpha = .75 * Math.min(1, up * 4) * (1 - P(t, 39.7, 40.2) * .3); c.fillStyle = '#ffffff'; for (let k = 0; k < 5; k++) { c.beginPath(); c.ellipse(x + (k - 2) * 74 * z, y + Math.abs(k - 2) * 16 * z, 92 * z, (62 - Math.abs(k - 2) * 15) * z, 0, 0, TAU); c.fill(); } c.restore(); }
    kin(c, 'something that could', 96, 1000, F.ital(120), '#fff3d8', t, C('revolution', 'something') - .05, { size: 118, st: .018, out: 36.5, d: .4 });
    kin(c, 'REVOLUTIONIZE', 84, 1010, F.wide(150, 900), '#fff3d8', t, C('revolution', 'revolutionize') - .04, { size: 150, track: -7, st: .02, out: 38.25, d: .45 }); kin(c, 'humanity', 110, 620, F.ital(250), '#e0302a', t, 38.45, { size: 235, st: .035, out: 39.75, d: .45 });
    Object.assign(o, { ...LT, th: .9, bloom: .35, leak: .35, vig: .1, ca: .3, grain: .1, hiT: [.02, .01, -.01] });
  },
};
function icon(c, k, x, y, R, t) { c.save(); c.translate(x, y); c.scale(R / 100, R / 100); const bg = ['', '#c9d8dc', '#5a2348', '#1f6fd0', '#1a0d12'][k]; c.fillStyle = bg; c.fillRect(-110, -110, 220, 220); c.lineCap = 'round'; c.lineJoin = 'round';
  if (k === 1) { const a = t * 6; c.strokeStyle = '#5a2348'; c.lineWidth = 8; c.beginPath(); c.arc(-22, 12, 46, 0, TAU); c.stroke(); c.lineWidth = 4; for (let i = 0; i < 6; i++) { c.beginPath(); c.moveTo(-22, 12); c.lineTo(-22 + Math.cos(a + i * PI / 3) * 46, 12 + Math.sin(a + i * PI / 3) * 46); c.stroke(); } const px = -22 + Math.cos(a) * 30, py = 12 + Math.sin(a) * 30; c.strokeStyle = '#e0302a'; c.lineWidth = 9; c.beginPath(); c.moveTo(px, py); c.lineTo(46 + Math.cos(a) * 12, 12); c.stroke(); c.fillStyle = '#5a2348'; c.fillRect(46 + Math.cos(a) * 12, -6, 40, 36); }
  if (k === 2) { const g = .75 + .25 * Math.sin(t * 22); c.fillStyle = `rgba(255,200,80,${.35 * g})`; c.beginPath(); c.arc(0, -10, 78, 0, TAU); c.fill(); c.fillStyle = '#ffd76a'; c.beginPath(); c.arc(0, -16, 40, 0, TAU); c.fill(); c.fillRect(-19, 12, 38, 26); c.fillStyle = '#fffaf0'; for (let i = 0; i < 3; i++) c.fillRect(-17, 42 + i * 9, 34, 6); c.strokeStyle = '#e0302a'; c.lineWidth = 4; c.beginPath(); c.moveTo(-14, 26); c.lineTo(-8, -20); c.lineTo(0, -8); c.lineTo(8, -20); c.lineTo(14, 26); c.stroke(); }
  if (k === 3) { c.strokeStyle = '#fff'; c.lineWidth = 5; c.beginPath(); c.arc(0, 0, 58, 0, TAU); for (let i = 0; i < 3; i++) { const w = Math.abs(Math.cos(t * 1.6 + i * PI / 3)) * 58; c.moveTo(w, 0); c.ellipse(0, 0, w, 58, 0, 0, TAU); } c.moveTo(-58, 0); c.lineTo(58, 0); c.moveTo(-50, -28); c.lineTo(50, -28); c.moveTo(-50, 28); c.lineTo(50, 28); c.stroke(); }
  if (k === 4) cursor(c, 0, 0, 96, '#ff6a2a', mod(t, .5) < .32 ? 1 : .35); c.restore(); }

// ================================================================ 13 · CAESAR — engraved bust over an animated campaign map
let CB, CM;
const ML = [22, 27.2, 46.5, 43.6], mx = lo => (lo - ML[0]) / (ML[2] - ML[0]) * W, my = la => H - (la - ML[1]) * (W / (ML[2] - ML[0])) * 1.24 + 260;
export const caesar = {
  init() { const im = A.img.caesar, [m, x] = canvas(im.width * 3, im.height * 3); x.imageSmoothingQuality = 'high'; x.drawImage(im, 0, 0, m.width, m.height); const d = x.getImageData(0, 0, m.width, m.height), p = d.data, w = m.width, h = m.height; const bg = new Uint8Array(w * h), st = []; const lum = i => p[i * 4]; for (let i = 0; i < w; i++) st.push(i); for (let j = 0; j < h; j++) st.push(j * w, j * w + w - 1); while (st.length) { const i = st.pop(); if (i < 0 || i >= w * h || bg[i] || lum(i) < 226) continue; bg[i] = 1; const X = i % w; if (X) st.push(i - 1); if (X < w - 1) st.push(i + 1); st.push(i - w, i + w); } const a = new Float32Array(w * h); for (let j = 2; j < h - 2; j++) for (let i = 2; i < w - 2; i++) { let s = 0; for (let v = -2; v <= 2; v++) for (let u = -2; u <= 2; u++) s += bg[(j + v) * w + i + u]; a[j * w + i] = 1 - clamp((s - 4) / 14); } for (let i = 0; i < w * h; i++) { const l = clamp((p[i * 4] / 255 - .34) / .4); p[i * 4] = lerp(58, 246, l); p[i * 4 + 1] = lerp(12, 232, l); p[i * 4 + 2] = lerp(22, 204, l); p[i * 4 + 3] = 255 * a[i]; } x.putImageData(d, 0, 0); CB = m;
    const [n, y] = canvas((W + 1200) * 1.5, (H + 1200) * 1.5); y.scale(1.5, 1.5); y.translate(600, 700); CM = n; y.fillStyle = '#c7a873'; y.fillRect(-700, -700, W + 1400, H + 1400); y.strokeStyle = 'rgba(90,50,20,.32)'; y.lineWidth = 1.1; const pth = () => { y.beginPath(); eachRing(A.geo.land50, r => { if (!r.some(q => q[0] > 2 && q[0] < 66 && q[1] > 10 && q[1] < 62)) return; r.forEach(([a, b], i) => i ? y.lineTo(mx(a), my(b)) : y.moveTo(mx(a), my(b))); y.closePath(); }); }; for (let k = 6; k > 0; k--) { pth(); y.lineWidth = k * 9; y.strokeStyle = `rgba(110,60,25,${.05 + .035 * (6 - k)})`; y.lineJoin = 'round'; y.stroke(); } pth(); y.fillStyle = '#ecd9ae'; y.fill('evenodd'); y.lineWidth = 2; y.strokeStyle = '#5a1f14'; y.stroke(); const r = rng(2); y.fillStyle = 'rgba(90,40,10,.05)'; for (let i = 0; i < 900; i++) { y.beginPath(); y.arc(r() * (W + 1200) - 600, r() * (H + 1200) - 700, r() * r() * 40, 0, TAU); y.fill(); }
    y.strokeStyle = 'rgba(90,31,20,.6)'; y.lineWidth = 1.6; for (let i = 0; i < 90; i++) { const lo = 29 + r() * 15, la = 36.9 + r() * 4.2 + (lo > 36 ? .4 : 0); if (!C.land(lo * PI / 180, la * PI / 180)) continue; const X = mx(lo), Y = my(la), s = 7 + r() * 9; y.beginPath(); y.moveTo(X - s, Y + s * .7); y.lineTo(X, Y - s * .6); y.lineTo(X + s, Y + s * .7); y.moveTo(X, Y - s * .6); y.lineTo(X + s * .3, Y + s * .5); y.stroke(); } },
  draw(c, t, L, o) {
    const Zx = mx(35.89), Zy = my(40.3), z1 = P(t, 39.8, 42.0, E.out), zz = P(t, 42.0, 42.88, E.in), z = lerp(1.5, 1.06, z1) + zz * 3.2, fx = lerp(lerp(W * .42, W * .5, z1), Zx, zz), fy = lerp(lerp(H * .62, Zy + 250, z1), Zy, zz); c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.rotate(-.035 * (1 - zz)); c.translate(-fx, -fy); c.drawImage(CM, -600, -700, W + 1200, H + 1200);
    c.strokeStyle = 'rgba(90,31,20,.25)'; c.lineWidth = 1; c.beginPath(); for (let lo = 16; lo < 54; lo += 2) { c.moveTo(mx(lo), -900); c.lineTo(mx(lo), H + 900); } for (let la = 18; la < 54; la += 2) { c.moveTo(-900, my(la)); c.lineTo(W + 900, my(la)); } c.stroke();
    for (const [n, lo, la, s] of [['ANATOLIA', 32.2, 39.3, 54], ['AEGYPTVS', 31.3, 29.6, 50], ['ARMENIA', 41.4, 39.9, 46], ['MARE  INTERNVM', 30.6, 33.6, 34]]) txt(c, n, mx(lo), my(la), F.roman(s), 'rgba(90,31,20,.42)', { align: 'center', track: 14 });
    const R = [['Alexandria', 29.9, 31.2, -1], ['Ptolemais', 35.08, 32.93, 1], ['Antioch', 36.16, 36.2, 1], ['Tarsus', 34.9, 36.92, -1], ['Mazaca', 35.49, 38.72, -1], ['ZELA', 35.89, 40.3, 1]].map(r => [mx(r[1]), my(r[2]), r[0], r[3]]); const u = P(t, 40.35, 42.05, E.io2) * 5, pt = []; for (let i = 0; i < 5; i++) for (let k = 0; k < 24; k++) { const q = i + k / 24; if (q > u) break; const A0 = R[i], B0 = R[i + 1], f = k / 24, bow = Math.sin(f * PI) * (i === 0 ? 46 : 12) * (i % 2 ? 1 : -1); const dx = B0[0] - A0[0], dy = B0[1] - A0[1], d = Math.hypot(dx, dy); pt.push([lerp(A0[0], B0[0], f) - dy / d * bow * -1, lerp(A0[1], B0[1], f) + dx / d * bow * -1]); }
    if (u >= 5) pt.push([R[5][0], R[5][1]]); if (pt.length > 1) { c.lineCap = 'round'; c.lineJoin = 'round'; c.strokeStyle = 'rgba(60,10,10,.3)'; c.lineWidth = 13; c.beginPath(); pt.forEach((p, i) => i ? c.lineTo(p[0] + 4, p[1] + 6) : c.moveTo(p[0] + 4, p[1] + 6)); c.stroke(); c.strokeStyle = '#b3121b'; c.lineWidth = 10; c.beginPath(); pt.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke(); const a = pt[pt.length - 1], b = pt[Math.max(0, pt.length - 4)], an = Math.atan2(a[1] - b[1], a[0] - b[0]); if (u < 5) { c.save(); c.translate(a[0], a[1]); c.rotate(an); c.fillStyle = '#b3121b'; c.beginPath(); c.moveTo(30, 0); c.lineTo(-12, -22); c.lineTo(-4, 0); c.lineTo(-12, 22); c.fill(); c.restore(); } }
    R.forEach(([x, y, n, s], i) => { const a = P(u, i - .1, i + .15); if (a <= 0) return; const Z6 = n === 'ZELA'; c.globalAlpha = a; c.fillStyle = '#f6e8cc'; c.strokeStyle = '#5a0d14'; c.lineWidth = 5; c.beginPath(); c.arc(x, y, (Z6 ? 15 : 9), 0, TAU); c.fill(); c.stroke(); if (Z6) for (let k = 0; k < 3; k++) { const r = mod((t - 41.9) * 1.1 + k / 3, 1); c.globalAlpha = (1 - r) * a; c.lineWidth = 4; c.beginPath(); c.arc(x, y, 18 + r * 90, 0, TAU); c.stroke(); } c.globalAlpha = a; txt(c, n, x + s * 26, y + 11, Z6 ? F.roman(58) : F.ital(34), '#4a0c12', { align: s > 0 ? 'left' : 'right' }); if (Z6) txt(c, '2 August 47 BC', x + 26, y + 50, F.ital(32), '#b3121b'); c.globalAlpha = 1; }); c.restore();
    // guilloche rosette + engraved bust in front (2.5D)
    const bi = P(t, 39.9, 40.8, E.outX), bx = lerp(-300, 390, bi) - (t - 40) * 16 - zz * 1100, by = 610; c.save(); c.translate(bx, by - 60); c.strokeStyle = 'rgba(120,20,28,.5)'; c.lineWidth = 1.3; for (let k = 0; k < 9; k++) { c.beginPath(); for (let i = 0; i <= 360; i++) { const a = i / 360 * TAU, r = 400 + 54 * Math.cos(a * 12 + k * .35 + t * .5) + 26 * Math.sin(a * 24 - k * .5); i ? c.lineTo(Math.cos(a) * r, Math.sin(a) * r) : c.moveTo(Math.cos(a) * r, Math.sin(a) * r); } c.stroke(); } c.restore();
    c.save(); const s = 1050 / CB.height * (1 + (t - 40) * .018); c.shadowColor = 'rgba(50,10,5,.55)'; c.shadowBlur = 60; c.shadowOffsetX = 40; c.shadowOffsetY = 26; c.drawImage(CB, bx - CB.width * s / 2, by - CB.height * s * .47, CB.width * s, CB.height * s); c.restore();
    kin(c, 'the perfect', W - 96, 890, F.ital(110), '#5a0d14', t, C('caesar', 'perfect') - .05, { align: 'right', size: 108, st: .02, out: 42.3, d: .4 }); kin(c, 'EXAMPLE', W - 90, 1020, F.roman(150), '#b3121b', t, C('caesar', 'example') - .03, { align: 'right', size: 130, st: .025, out: 42.35, d: .4 });
    Object.assign(o, { ...LT, vig: .5, vigC: [.22, .08, .03], ca: .3, zb: zz * .25, bloom: .1, grain: .12 });
  },
};

// shared Roman header for the three verbs
const verb = (c, lat, t, t0, col, x = 90, y = 250, al = 'left') => { kin(c, lat, x, y, F.roman(250), col, t, t0, { size: 225, track: 14, st: .05, d: .45, align: al }); };
// ================================================================ 14 · I CAME — 1997
let CH;
export const came = {
  init() {
    const s = new THREE.Scene(), cam = new THREE.PerspectiveCamera(30, W / H, .1, 100); s.fog = new THREE.Fog('#050b14', 14, 34); const lathe = p => new THREE.LatheGeometry(p.map(([x, y]) => new THREE.Vector2(x, y)), 40); const base = [[0, 0], [.42, 0], [.42, .08], [.36, .14], [.38, .2], [.28, .28]];
    const G = { p: [lathe([...base, [.17, .42], [.13, .7], [.22, .76], [.13, .8]]), new THREE.SphereGeometry(.2, 24, 18)], k: [lathe([...base, [.2, .5], [.15, 1.15], [.27, 1.24], [.27, 1.3], [.17, 1.34], [.26, 1.66], [.22, 1.72], [0, 1.8]])], q: [lathe([...base, [.2, .5], [.14, 1.05], [.26, 1.14], [.26, 1.2], [.16, 1.24], [.29, 1.55], [.18, 1.5], [0, 1.6]]), new THREE.SphereGeometry(.08, 16, 12)], r: [lathe([...base, [.22, .4], [.19, .8], [.29, .88], [.29, 1.08], [.2, 1.08], [.2, .98], [0, .98]])], b: [lathe([...base, [.17, .42], [.12, .85], [.23, .92], [.12, .97], [.2, 1.15], [.12, 1.32], [.06, 1.38], [.06, 1.44], [0, 1.46]])] };
    const mt = c => new THREE.MeshPhysicalMaterial({ color: c, roughness: .22, clearcoat: .9, clearcoatRoughness: .15 }), wm = mt('#e6eefb'), bm = mt('#1a1f2b'); const add = (k, x, z, w) => { const g = new THREE.Group(), m = w ? wm : bm; g.add(new THREE.Mesh(G[k][0], m)); if (k === 'p') { const b = new THREE.Mesh(G.p[1], m); b.position.y = .95; g.add(b); } if (k === 'q') { const b = new THREE.Mesh(G.q[1], m); b.position.y = 1.62; g.add(b); } if (k === 'k') for (const [a, b, h] of [[.07, .3, 1.94], [.24, .07, 1.97]]) { const q = new THREE.Mesh(new THREE.BoxGeometry(a, b, .07), m); q.position.y = h; g.add(q); } g.traverse(q => { q.castShadow = q.receiveShadow = true; }); g.position.set(x - 3.5, 0, z - 3.5); s.add(g); return g; };
    const bg = new THREE.BoxGeometry(1, .16, 1); for (let i = 0; i < 64; i++) { const x = i % 8, z = i / 8 | 0, q = new THREE.Mesh(bg, new THREE.MeshStandardMaterial({ color: (x + z) % 2 ? '#1c3350' : '#8fb0d4', roughness: .32, metalness: .15 })); q.position.set(x - 3.5, -.08, z - 3.5); q.receiveShadow = true; s.add(q); }
    [['r', 0, 0], ['r', 4, 1], ['b', 3, 1], ['p', 5, 1], ['p', 6, 1], ['p', 7, 2], ['p', 0, 1], ['p', 2, 2], ['b', 5, 0]].forEach(([k, x, z]) => add(k, x, z, false)); [['q', 2, 2], ['r', 7, 4], ['p', 4, 6], ['p', 6, 6], ['b', 1, 4]].forEach(([k, x, z]) => add(k, x, z, true)); const king = add('k', 3, 3, false);
    s.add(new THREE.HemisphereLight('#6fa3e8', '#03060c', .75)); const sp = new THREE.SpotLight('#dfeaff', 420, 40, .5, .6, 1.8); sp.position.set(6, 12, 6); sp.target.position.set(-.5, 0, -.5); sp.castShadow = true; sp.shadow.mapSize.set(1536, 1536); sp.shadow.radius = 4; s.add(sp, sp.target); const rm = new THREE.PointLight('#ff5a1f', 60, 16, 1.8); rm.position.set(-6, 3, -5); s.add(rm); CH = { s, cam, king, sp };
  },
  draw(c, t, L, o) {
    fill(c, '#050b14', '#0a1626'); const { s, cam, king } = CH, ca = C('came', 'came'), f = P(t, ca + .02, ca + .62, u => u < .7 ? (u / .7) ** 2.3 : 1 - Math.sin((u - .7) / .3 * PI) * .09); king.position.set(-.5 + f * .35, .4 * Math.sin(f * PI / 2), -.5); king.rotation.z = -f * 1.42; king.rotation.x = f * .25; const u = P(t, 42.8, 45.3, E.out), an = lerp(.25, .85, u); cam.position.set(Math.sin(an) * lerp(5.2, 7.6, u), lerp(1.7, 3.7, u), Math.cos(an) * lerp(5.2, 7.6, u)); cam.lookAt(-.4 + 1.5 * u * .4, .85, -.4); cam.setViewOffset(W, H, -250, -20, W, H); import3(); draw3(c, s, cam);
    // evaluation graph drawn like a move tree across the frame
    { const g = c.createLinearGradient(0, 0, 900, 0); g.addColorStop(0, 'rgba(3,7,14,.92)'); g.addColorStop(.6, 'rgba(3,7,14,.6)'); g.addColorStop(1, 'rgba(3,7,14,0)'); c.fillStyle = g; c.fillRect(0, 0, 900, H); } grid.cross(c, '#6fa3e8', [0, 0], 120, 5, .16); verb(c, 'VENI', t, 42.95, '#f0f6ff'); txt(c, 'I came', 104, 330, F.ital(74), OR, { a: P(t, ca, ca + .25) });
    const a = P(t, 43.25, 43.6); txt(c, '1997', 96, 560, F.wide(120, 900), '#f0f6ff', { track: -4, a }); txt(c, 'A machine beats the', 100, 622, F.arch(34, 600), '#a9c4e8', { a }); txt(c, 'world chess champion', 100, 664, F.arch(34, 600), '#a9c4e8', { a });
    const row = (y, n, v, col, d) => { const q = P(t, 43.5 + d, 44.3 + d, E.out); txt(c, n, 100, y, F.mono(24, 700), '#f0f6ff', { a: P(q, 0, .2) }); c.fillStyle = `rgba(140,180,230,${.18 * P(q, 0, .2)})`; c.fillRect(100, y + 14, 520, 16); c.fillStyle = col; c.fillRect(100, y + 14, 520 * v / 6 * q, 16); txt(c, (v * q).toFixed(1), 650, y + 32, F.wide(34, 800), col, { a: P(q, 0, .2) }); }; row(760, 'DEEP BLUE', 3.5, OR, 0); row(840, 'KASPAROV', 2.5, '#a9c4e8', .1); source(c, 'New York, 11 May 1997 · final match score', '#a9c4e8', a, 100, 930);
    Object.assign(o, { bloom: .5, th: .6, vig: .65, ca: .4, grain: .09, shake: t > ca + .42 && t < ca + .7 ? [0, (h1(t * 80) - .5) * .008] : [0, 0], shT: [0, .004, .014] });
  },
};
import { renderer } from './engine.js';
const import3 = () => { const r = renderer(); if (!r.shadowMap.enabled) { r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap; } };

// ================================================================ 15 · I SAW — 2012, a street from 1900 through machine eyes
const BX = [[680, 705, 92, 178, 'person', .98], [125, 645, 66, 130, 'person', .96], [100, 695, 78, 186, 'person', .97], [800, 725, 50, 140, 'person', .95], [595, 488, 72, 112, 'carriage', .93], [770, 540, 215, 215, 'cart', .91], [1073, 275, 58, 66, 'person', .88], [550, 640, 60, 110, 'person', .94], [632, 645, 62, 100, 'person', .92], [1113, 525, 46, 56, 'sign', .86], [918, 430, 46, 72, 'street lamp', .9], [412, 558, 50, 42, 'basket', .81], [440, 755, 90, 125, 'person', .95], [235, 580, 62, 115, 'person', .89], [900, 630, 60, 120, 'person', .93], [1100, 700, 62, 130, 'person', .9], [468, 520, 34, 74, 'horse', .84], [505, 570, 60, 100, 'person', .87]];
export const saw = {
  draw(c, t, L, o) {
    const sw = C('saw', 'saw'), u = P(t, 45.1, 47.5, E.sine), cx = lerp(.47, .53, u), cy = lerp(.76, .665, u), zm = lerp(1.5, 1.14, u), scan = lerp(1.1, -.12, P(t, sw - .05, sw + .75, E.io)); A.mulberry.draw(c, { cx, cy, zoom: zm, amp: .075, focus: .72, dof: .4, cam: [lerp(.7, -.7, u), -.15], gm: .82, cA: '#02100f', cB: '#1e6a66', cC: '#e6fff4', con: 1.12, expo: .92, scan, scanSoft: .006, mA: '#010d0c', mB: '#4dffc3', mv0: .45, t, fog: .25, fogC: '#04201f' });
    c.fillStyle = 'rgba(77,255,195,.035)'; for (let y = mod(t * 40, 6); y < H; y += 6) c.fillRect(0, y, W, 2);
    const asp = (W / H) / (1920 / 1417), sx = f => W / 2 + (f / 1200 - cx) * W * zm, sy = f => H / 2 + (f / 886 - cy) * H * zm * asp;
    BX.forEach(([x, y, w, h, n, p], i) => { const X = sx(x), Y = sy(y), ww = w / 1200 * W * zm, hh = h / 886 * H * zm * asp, on = sw - .05 + (1.1 - (X + ww / 2) / W) * .58 + .06, a = P(t, on, on + .16, E.out); if (a <= 0 || Y < 330) return; const k = lerp(1.5, 1, a), CX = X + ww / 2, CY = Y + hh / 2, col = n === 'person' ? '#ffe14d' : '#ff7ad9'; c.save(); c.globalAlpha = a; c.strokeStyle = col; c.lineWidth = 3; c.strokeRect(CX - ww * k / 2, CY - hh * k / 2, ww * k, hh * k); c.fillStyle = rgba(col, .1); c.fillRect(CX - ww / 2, CY - hh / 2, ww, hh); const s = n + ' ' + (p * a).toFixed(2), tww = tw(c, s, F.mono(19, 700)) + 14; c.fillStyle = col; c.fillRect(CX - ww / 2 - 1.5, CY - hh / 2 - 27, tww, 27); txt(c, s, CX - ww / 2 + 6, CY - hh / 2 - 7, F.mono(19, 700), '#04120f'); c.restore(); });
    const g = c.createLinearGradient(0, 0, 0, 560); g.addColorStop(0, 'rgba(1,14,13,.94)'); g.addColorStop(1, 'rgba(1,14,13,0)'); c.fillStyle = g; c.fillRect(0, 0, W, 560);
    verb(c, 'VIDI', t, 45.25, '#e6fff4'); txt(c, 'I saw', 104, 330, F.ital(74), '#ffe14d', { a: P(t, sw, sw + .25) });
    // error-rate chart
    const a = P(t, 45.65, 45.95), X = 1090; txt(c, '2012', X, 150, F.wide(96, 900), '#e6fff4', { track: -3, a }); txt(c, 'Machines learn to see', X + 330, 112, F.arch(32, 650), '#9fe8d0', { a }); txt(c, 'image recognition error', X + 330, 150, F.arch(28, 500), '#9fe8d0', { a }); const row = (y, n, v, col, d) => { const q = P(t, 45.8 + d, 46.5 + d, E.out); txt(c, n, X, y + 25, F.mono(22, 700), '#e6fff4', { a }); c.fillStyle = col; c.fillRect(X + 190, y, 380 * v / 26.2 * q, 30); txt(c, (v * q).toFixed(1) + '%', X + 205 + 380 * v / 26.2 * q, y + 28, F.wide(32, 800), col, { a }); }; row(196, 'Runner-up', 26.2, '#5f9f92', 0); row(244, 'AlexNet', 15.3, '#ffe14d', .2); source(c, 'ImageNet challenge 2012 · Photo: Mulberry Street, New York, c. 1900', '#e6fff4', a, 96, 1036);
    Object.assign(o, { bloom: .5, th: .6, ca: .6, vig: .55, grain: .11, barrel: .7, halT: [0, .3, .2] });
  },
};

// ================================================================ 16 · I CONQUERED — the flood
let WD; const CT2 = [[-74, 40.7], [-0.1, 51.5], [13.4, 52.5], [77.2, 28.6], [139.7, 35.7], [-46.6, -23.5], [3.4, 6.5], [31.2, 30], [103.8, 1.35], [151.2, -33.9], [-99.1, 19.4], [28.9, 41], [36.8, -1.3], [126.9, 37.5], [-58.4, -34.6], [106.8, -6.2]];
const px = lo => W / 2 + 70 + (lo + 4) * 5.2, py = la => 470 - (la - 14) * 5.7;
export const conquered = {
  init() { WD = []; for (let la = -56; la < 76; la += 1.72) for (let lo = -170; lo < 180; lo += 1.93) { const o = (Math.round(la / 1.72) & 1) * .96; if (C.land((lo + o) * PI / 180, la * PI / 180)) { const x = px(lo + o), y = py(la); WD.push([x, y, Math.hypot(x - px(-122.4), y - py(37.8)) * (1 + .28 * noise(x * .008, y * .008)), h1(WD.length)]); } } },
  draw(c, t, L, o) {
    const cq = C('conq', 'conquered'), u = P(t, cq - .02, cq + 2.1, E.io2), fr = u * 1560, z = lerp(1.28, 1, P(t, 47.4, 49.6, E.out)); fill(c, '#080a10', '#0e0b12'); grid.mm(c, '#3a4660', [-t * 6, 0], 32, .5);
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2 + (1 - P(t, 47.4, 49.2, E.io)) * 260, -H / 2); rad(c, px(-122), py(38), 500 + fr * .6, [[0, rgba(OR, .35)], [1, rgba(OR, 0)]], .8 * P(u, 0, .1), 'lighter');
    for (const [x, y, d, h] of WD) { const q = (fr - d) / 90; if (q <= 0) { c.fillStyle = '#4b5874'; c.fillRect(x - 2.4, y - 2.4, 4.8, 4.8); } else { const e = Math.min(1, q), w = e < 1 ? 1 + 1.5 * (1 - e) : 1 + .16 * Math.sin(t * 5 + h * 20); c.fillStyle = e < 1 ? '#fff1dc' : h > .93 ? '#ffd7a0' : OR; const r = 3.4 * w; c.beginPath(); c.arc(x, y - (e < 1 ? 7 * (1 - e) : 0), r, 0, TAU); c.fill(); } }
    c.save(); c.globalCompositeOperation = 'lighter'; c.lineCap = 'round'; const [ox, oy] = [px(-122.4), py(37.8)]; CT2.forEach(([lo, la], i) => { const x = px(lo), y = py(la), d = Math.hypot(x - ox, y - oy), a = cq + .02 + i * .045, q = P(t, a, a + .75, E.io2); if (q <= 0) return; const hx = (ox + x) / 2, hy = (oy + y) / 2 - d * .34; const B = s => [lerp(lerp(ox, hx, s), lerp(hx, x, s), s), lerp(lerp(oy, hy, s), lerp(hy, y, s), s)]; c.strokeStyle = 'rgba(255,190,130,.62)'; c.lineWidth = 2.4; c.beginPath(); for (let k = 0; k <= 30; k++) { const p = B(k / 30 * q); k ? c.lineTo(...p) : c.moveTo(...p); } c.stroke(); const p = B(q); c.fillStyle = '#fff'; c.beginPath(); c.arc(p[0], p[1], 5, 0, TAU); c.fill(); if (q >= 1) for (let k = 0; k < 2; k++) { const r = mod((t - a) * 1.3 + k / 2, 1); c.strokeStyle = `rgba(255,220,180,${.7 * (1 - r)})`; c.lineWidth = 2; c.beginPath(); c.arc(x, y, r * 42, 0, TAU); c.stroke(); } }); c.restore(); c.restore();
    const g = c.createLinearGradient(0, 640, 0, H); g.addColorStop(0, 'rgba(8,8,12,0)'); g.addColorStop(.55, 'rgba(8,8,12,.92)'); c.fillStyle = g; c.fillRect(0, 640, W, 440); const g2 = c.createLinearGradient(0, 0, 0, 330); g2.addColorStop(0, 'rgba(8,8,12,.85)'); g2.addColorStop(1, 'rgba(8,8,12,0)'); c.fillStyle = g2; c.fillRect(0, 0, W, 330);
    rad(c, 260, 180, 560, [[0, 'rgba(8,8,12,.85)'], [.5, 'rgba(8,8,12,.6)'], [1, 'rgba(8,8,12,0)']]); verb(c, 'VICI', t, 47.5, '#fff1e4'); txt(c, 'I conquered', 104, 330, F.ital(74), '#ffb48c', { a: P(t, cq, cq + .25) });
    const a = P(t, 47.95, 48.2); txt(c, 'Nov 2022', W - 96, 130, F.wide(60, 900), '#fff1e4', { align: 'right', a, track: -2 }); txt(c, 'ChatGPT goes online', W - 96, 176, F.arch(32, 600), '#ffb48c', { align: 'right', a });
    // race to 100 million: months on a true scale
    const X = 420, Wd = 1300, y0 = 838, nm = P(t, 48.2, 49.75, E.io2) * 30; txt(c, 'Months to reach 100 million users', 96, 800, F.arch(34, 700), '#fff1e4', { a }); [['ChatGPT', 2, OR], ['TikTok', 9, '#c7cede'], ['Instagram', 30, '#8e98b0']].forEach(([n, m, col], i) => { const y = y0 + i * 56, v = Math.min(m, nm); txt(c, n, 96, y + 28, F.mono(26, 700), col, { a }); c.fillStyle = `rgba(200,210,235,${.1 * a})`; c.fillRect(X - 100, y, Wd, 36); c.fillStyle = col; c.fillRect(X - 100, y, Wd * v / 30, 36); if (nm > 0) txt(c, nm >= m ? String(m) : v.toFixed(0), X - 84 + Wd * v / 30, y + 31, F.wide(34, 900), col, { a }); }); source(c, 'UBS estimate via Reuters, 2023', '#fff1e4', a, 96, 1036);
    Object.assign(o, { bloom: .7, th: .55, vig: .5, ca: .5, grain: .09, halT: [.6, .15, 0] });
  },
};

// ================================================================ 17 · MINDS — engraved brain, new wiring
let BR, BN;
export const minds = {
  init() { const im = A.img.gray739, K = 4, [m, x] = canvas(im.width * K, im.height * K); x.imageSmoothingQuality = 'high'; x.drawImage(im, 0, 0, m.width, m.height); const d = x.getImageData(0, 0, m.width, m.height), p = d.data; for (let i = 0; i < p.length; i += 4) { const X = (i / 4) % m.width / K, Y = ((i / 4) / m.width | 0) / K; const l = clamp((p[i] / 255 - .36) / .3); const e = ((X - 248) / 246) ** 2 + ((Y - 188) / 150) ** 2; p[i] = 62; p[i + 1] = 14; p[i + 2] = 40; p[i + 3] = 255 * (1 - l) * clamp((1.0 - e) * 14); } x.putImageData(d, 0, 0); BR = m; const r = rng(31); BN = []; let g = 0; while (BN.length < 170 && g++ < 9000) { const a = r() * TAU, q = Math.sqrt(r()) * .9, X = 248 + Math.cos(a) * 228 * q, Y = 178 + Math.sin(a) * 128 * q; if (BN.every(n => Math.hypot(n.x - X, n.y - Y) > 17)) BN.push({ x: X, y: Y, z: r(), e: [] }); } BN.forEach((n, i) => { n.e = BN.map((m, j) => [Math.hypot(m.x - n.x, m.y - n.y), j]).filter(q => q[1] > i && q[0] < 44).slice(0, 4).map(q => q[1]); n.d = Math.hypot(n.x - 20, n.y - 240); }); },
  draw(c, t, L, o) {
    const m0 = C('minds', 'conquered'), m1 = C('minds', 'minds'), fl = P(t, m0 - .1, m1 + 1.0, E.io2) * 560; fill(c, '#f7c9c4', '#ef9fa3'); grid.dots(c, '#8a2a4a', [t * 8, 0], 36, 1.5, .35); const z = lerp(2.62, 2.92, P(t, 50.3, 53.1, E.lin)), ox = W * .56 - 248 * z, oy = H * .41 - 182 * z, dx = (t - 51.6) * 9;
    c.save(); c.globalAlpha = .9; c.fillStyle = '#fbe6da'; c.shadowColor = 'rgba(120,20,50,.5)'; c.shadowBlur = 90; c.shadowOffsetY = 50; c.beginPath(); c.ellipse(ox + 246 * z, oy + 178 * z, 236 * z, 138 * z, 0, 0, TAU); c.fill(); c.restore(); c.drawImage(BR, ox, oy, 500 * z, 379 * z);
    // signal enters from the left as one line and rewires everything
    c.save(); c.globalCompositeOperation = 'multiply'; for (const n of BN) { const q = clamp((fl - n.d) / 70); if (q > 0) { const r = lerp(0, 58, q) * (1 + .15 * Math.sin(t * 5 + n.z * 9)); const g = c.createRadialGradient(ox + n.x * z, oy + n.y * z, 0, ox + n.x * z, oy + n.y * z, r); g.addColorStop(0, 'rgba(255,90,31,.75)'); g.addColorStop(1, 'rgba(255,90,31,0)'); c.fillStyle = g; c.fillRect(ox + n.x * z - r, oy + n.y * z - r, 2 * r, 2 * r); } } c.restore();
    const S = n => [ox + n.x * z + dx * (n.z - .5) * 5, oy + n.y * z - (n.z - .5) * 14]; c.lineCap = 'round'; for (const n of BN) for (const j of n.e) { const m = BN[j], a0 = Math.min(n.d, m.d), q = clamp((fl - a0) / 46); if (q <= 0) continue; const [A0, B0] = n.d < m.d ? [S(n), S(m)] : [S(m), S(n)]; c.strokeStyle = '#fff6ec'; c.lineWidth = 6; c.beginPath(); c.moveTo(...A0); c.lineTo(lerp(A0[0], B0[0], q), lerp(A0[1], B0[1], q)); c.stroke(); c.strokeStyle = '#e8330c'; c.lineWidth = 3; c.stroke(); const k = mod(t * 1.7 + n.z * 5, 1); if (q >= 1) { c.fillStyle = '#fff'; c.beginPath(); c.arc(lerp(A0[0], B0[0], k), lerp(A0[1], B0[1], k), 3.6, 0, TAU); c.fill(); } }
    for (const n of BN) { const q = clamp((fl - n.d) / 26); if (q <= 0) continue; const [x, y] = S(n), r = (5 + n.z * 9) * E.back(q); c.fillStyle = '#fff6ec'; c.beginPath(); c.arc(x, y, r + 3, 0, TAU); c.fill(); c.fillStyle = '#e8330c'; c.beginPath(); c.arc(x, y, r, 0, TAU); c.fill(); }
    const en = P(t, 50.45, m0, E.io); c.strokeStyle = '#e8330c'; c.lineWidth = 7; c.beginPath(); const x1 = ox + 30 * z, y1 = oy + 236 * z; c.moveTo(0, 900); c.lineTo(lerp(0, 300, Math.min(1, en * 2)), 900); if (en > .5) { const k = (en - .5) * 2; c.lineTo(lerp(300, x1, k), lerp(900, y1, k)); } c.stroke();
    txt(c, 'conquered', 92, 176, F.ital(96), '#5a1030', { a: P(t, m0, m0 + .2) }); kin(c, 'OUR MINDS', 84, 1010, F.wide(196, 900), '#3e0e28', t, C('minds', 'our'), { size: 196, track: -10, st: .025, d: .45 });
    Object.assign(o, { ...LT, vigC: [.45, .05, .2], vig: .25, ca: .35 });
  },
};

// ================================================================ 18 · KNOWLEDGE — the reading room, tokenised
export const knowledge = {
  draw(c, t, L, o) {
    const k = C('knowledge', 'knowledge'), u = P(t, 52.8, 55.0, E.out), sc = lerp(1.15, -.1, P(t, k - .1, k + 1.0, E.io)); A.reading.draw(c, { cx: .5, cy: lerp(.52, .47, u), zoom: lerp(1.75, 1.16, u), amp: .13, focus: .5, dof: .35, cam: [lerp(.8, -.4, u), lerp(-.7, .4, u)], sat: 1.1, con: 1.12, expo: .74, gm: .3, cA: '#0a0602', cB: '#8a5a1e', cC: '#ffe9b8', scan: sc, dir: 1, scanSoft: .012, mA: '#140300', mB: '#ff6a24', t });
    // letters lift off towards the camera
    c.save(); c.globalCompositeOperation = 'lighter'; const ch = 'abcdefghijklmnopqrstuvwxyzαβγδλπΣאבג知識書あいウصضطжщ0123456789&§¶'; setF(c, F.serif(40)); for (let i = 0; i < 260; i++) { const z = mod(h1(i) - (t - 52.9) * .42, 1), k2 = 1 / (z + .13), a = h1(i + 300) * TAU, r = 60 + h1(i + 600) * 210; const x = W / 2 + Math.cos(a) * r * k2, y = H * .5 + Math.sin(a) * r * k2 * .62; if (x < -60 || x > W + 60 || y < -60 || y > H + 60) continue; c.globalAlpha = clamp((1 - z) * 1.3) * clamp(z * 9) * .8 * P(t, 53.0, 53.6); c.fillStyle = i % 4 ? '#ffd9a0' : '#ff7a35'; c.font = `400 ${Math.min(120, 15 * k2)}px ISerif`; c.fillText(ch[i % ch.length], x, y); } c.restore();
    const g = c.createLinearGradient(0, 540, 0, H); g.addColorStop(0, 'rgba(10,4,0,0)'); g.addColorStop(1, 'rgba(10,4,0,.92)'); c.fillStyle = g; c.fillRect(0, 540, W, 540);
    kin(c, 'KNOWLEDGE', 84, 860, F.wide(196, 900), '#fff0d2', t, k - .03, { size: 196, track: -10, st: .02, d: .4 });
    const a = P(t, k + .1, k + .35); let x = 92; [['Web crawl', 60, '#ff6a24'], ['Curated web', 22, '#ffa35c'], ['Books', 16, '#ffd9a0'], ['Wiki', 3, '#ffffff']].forEach(([n, v, col], i) => { const w = v / 101 * 1736 * P(t, k + .1 + i * .06, k + .65 + i * .06, E.outX); c.fillStyle = col; c.fillRect(x, 916, Math.max(0, w - 5), 44); if (w > 20) { txt(c, v > 5 ? `${n} ${v}%` : v + '%', x + (v > 5 ? 12 : 4), 948, F.mono(v > 5 ? 24 : 20, 700), '#1a0800', { a }); } x += w; }); source(c, 'What GPT-3 read: training mix by weight · Brown et al., 2020', '#fff0d2', a, 96, 1010);
    Object.assign(o, { bloom: .7, th: .55, vig: .55, ca: .6, grain: .1 });
  },
};

// ================================================================ 19 · POSSIBILITIES — a branching tree on cobalt blueprint
let TB;
export const possib = {
  init() { const r = rng(77); TB = []; const go = (x, y, a, len, d, t0) => { const x2 = x + Math.cos(a) * len, y2 = y + Math.sin(a) * len * .92; TB.push([x, y, x2, y2, d, t0, r()]); if (d >= 8) return; const n = d < 2 ? 3 : r() < .3 ? 3 : 2, sp = lerp(1.0, .62, d / 8); for (let i = 0; i < n; i++) go(x2, y2, a + ((i / (n - 1)) - .5) * sp * 1.15 + (r() - .5) * .22, len * (.76 + r() * .12), d + 1, t0 + .13 + r() * .05); }; for (let i = 0; i < 5; i++) go(0, 0, (i - 2) * .52, 210, 0, 0); },
  draw(c, t, L, o) {
    const p0 = C('possib', 'possibilities'), g0 = p0 - .28; fill(c, '#123fe0', '#0a28b4'); grid.mm(c, '#9fb8ff', [-(t - 54) * 40, (t - 54) * 12], 30, .55); const z = lerp(2.1, 1.22, P(t, 54.7, 57.0, E.out)); c.save(); c.translate(lerp(360, 130, P(t, 54.7, 56.8, E.out)), 470); c.scale(z, z); c.rotate(-.04 + (t - 55) * .03); c.lineCap = 'round';
    for (const [x, y, x2, y2, d, t0, h] of TB) { const q = P(t, g0 + t0, g0 + t0 + .24, E.out); if (q <= 0) continue; const ch = h > .12 + d * .02 ? 0 : 1; c.strokeStyle = ch ? OR : '#ffffff'; c.globalAlpha = ch ? 1 : clamp(1.05 - d * .085); c.lineWidth = Math.max(1.2, 9 - d * 1.05); c.beginPath(); c.moveTo(x, y); c.lineTo(lerp(x, x2, q), lerp(y, y2, q)); c.stroke(); if (q >= 1 && (d < 5 || h < .3)) { c.fillStyle = ch ? OR : '#fff'; c.beginPath(); c.arc(x2, y2, Math.max(2, 9 - d), 0, TAU); c.fill(); } } c.globalAlpha = 1; c.fillStyle = OR; c.beginPath(); c.arc(0, 0, 24, 0, TAU); c.fill(); c.restore();
    const n = Math.pow(10, P(t, g0, 56.8, E.io2) * 170), ex = Math.floor(Math.log10(n)); txt(c, 'positions on a Go board', 1440, 300, F.arch(34, 650), '#dfe8ff', { a: P(t, 55.0, 55.25) }); const wn = txt(c, '10', 1430, 230, F.wide(120, 900), '#fff', { track: -4, a: P(t, 55.0, 55.2) }); txt(c, String(ex), 1434 + wn, 172, F.wide(62, 900), OR, { a: P(t, 55.0, 55.2) });
    c.save(); const gr = c.createLinearGradient(0, 700, 0, H); gr.addColorStop(0, 'rgba(8,30,150,0)'); gr.addColorStop(1, 'rgba(8,30,150,.9)'); c.fillStyle = gr; c.fillRect(0, 700, W, 380); c.restore(); kin(c, 'POSSIBILITIES', 84, 1010, F.wide(176, 900), '#ffffff', t, p0 - .03, { size: 176, track: -10, st: .02, d: .4 });
    Object.assign(o, { bloom: .35, th: .8, vig: .35, vigC: [0, .02, .25], ca: .4, grain: .1, halT: [0, .1, .4] });
  },
};

// ================================================================ 20 · WORK — Hine's mechanic becomes an outline
export const work = {
  draw(c, t, L, o) {
    const w0 = C('ourwork', 'work'), u = P(t, 56.9, 59.9, E.sine), sc = lerp(-.15, 1.15, P(t, w0 + .15, w0 + 1.15, E.io)); fill(c, '#111210');
    const ph = sc2 => A.hine.draw(c, { cx: lerp(.5, .52, u), cy: lerp(.47, .4, u), zoom: lerp(1.1, 1.24, u), amp: .11, focus: .4, cam: [lerp(-.8, .8, u), .2], dof: .35, gm: 1, cA: '#0c0f0c', cB: '#68705c', cC: '#f2efdc', con: 1.18, expo: 1.05, scan: -9, contour: sc2, mA: '#0c0f0c', mB: '#ff5a1f', t });
    ph(0); // right-to-left takeover: human left, machine right
    if (sc > 0) { c.save(); c.beginPath(); c.rect(W * (1 - sc), 0, W * sc, H); c.clip(); ph(1); c.restore(); c.fillStyle = '#ffd0b0'; c.fillRect(W * (1 - sc) - 3, 0, 6, H); rad(c, W * (1 - sc), H / 2, 520, [[0, rgba(OR, .4)], [1, rgba(OR, 0)]], 1, 'lighter'); }
    grid.dots(c, '#f2efdc', [0, 0], 72, 1.4, .25);
    // dimension lines, like a technical drawing of a job
    const a = P(t, 57.25, 57.6); c.save(); c.globalAlpha = a; c.strokeStyle = '#f2efdc'; c.lineWidth = 2; c.setLineDash([10, 8]); c.strokeRect(560, 330, 1060, 720); c.setLineDash([]); c.beginPath(); c.moveTo(560, 300); c.lineTo(lerp(560, 1620, a), 300); c.moveTo(560, 288); c.lineTo(560, 312); c.moveTo(1620, 288); c.lineTo(1620, 312); c.stroke(); c.restore();
    const g = c.createLinearGradient(0, 640, 0, H); g.addColorStop(0, 'rgba(8,10,8,0)'); g.addColorStop(1, 'rgba(8,10,8,.9)'); c.fillStyle = g; c.fillRect(0, 640, W, 440);
    kin(c, 'OUR', 90, 830, F.wide(120, 900), '#f2efdc', t, C('ourwork', 'our'), { size: 120, track: -5, st: .03, d: .4 }); kin(c, 'WORK', 80, 1012, F.wide(236, 900), OR, t, w0, { size: 230, track: -12, st: .04, d: .45, scramble: 1 }); source(c, 'Lewis Hine, Power house mechanic, 1920', '#f2efdc', a, W - 610, 1030);
    Object.assign(o, { bloom: .42, th: .6, vig: .6, ca: .5, grain: .13 });
  },
};

// ================================================================ 21 · OUTRO — everything collapses back into the cursor
export const outro = {
  draw(c, t, L, o) {
    fill(c, '#04060c'); const parts = [['minds', 52.7], ['knowledge', 54.6], ['possib', 56.8], ['work', 59.4]], S = { minds, knowledge, possib, work }; const a = P(t, 59.5, 60.3, E.io), b = P(t, 60.45, 61.15, E.in); if (!outro.pic) { outro.pic = parts.map(([k, tt]) => { const [m, x] = canvas(960, 540); x.save(); x.scale(.5, .5); S[k].draw(x, tt, 0, {}); x.restore(); return m; }); }
    if (b < 1) { // four slabs press together until they are the cursor
      const N = 4, w0 = W / N, sh = lerp(1, .8, a) * lerp(1, .0555 / .8 * 1.03, b), sw = lerp(lerp(w0 * 1.0, 330, a), 10, b), gp = lerp(0, 26, a) * (1 - b), foc = 1 - P(t, 59.5, 60.05, E.io);
      outro.pic.forEach((p, i) => { const x = W / 2 + (i - 1.5) * (sw + gp), hh = H * sh, k = P(t, 60.0 + i * .1, 60.5 + i * .1, E.io), y0 = H / 2 - hh / 2 + (i % 2 ? 1 : -1) * 60 * Math.sin(PI * a) ; const sx0 = [250, 330, 230, 380][i], full = foc > 0 && i === 3; c.save(); c.globalAlpha = i === 3 ? 1 : P(a, .25, .7); if (full) { const fx = lerp(x - sw / 2, 0, foc), fw = lerp(sw, W, foc); c.drawImage(p, lerp(sx0, 0, foc), 0, lerp(sw / hh * 540, 960, foc), 540, fx, lerp(y0, 0, foc), fw, lerp(hh, H, foc)); } else c.drawImage(p, sx0, 0, Math.min(400, sw / hh * 540), 540, x - sw / 2, y0, sw, hh); c.fillStyle = OR; c.globalAlpha = 1; if (k > 0) c.fillRect(x - sw / 2, y0 + hh * (1 - k), sw, hh * k); c.restore(); }); }
    const g = P(t, 61.0, 61.2); if (g > 0) { const f = 1 - P(t, 61.15, 61.9, E.out), on = t < 61.6 ? 1 : (mod(t - 61.6, .5) < .28 ? 1 : 0), end = t > 62.75 ? 0 : 1; grid.cross(c, '#9fb4dd', [0, 0], 160, 6, .12 * (1 - f) * end); rad(c, W / 2, H / 2, 480 + f * 900, [[0, rgba(OR, .55 + f * .4)], [1, rgba(OR, 0)]], g * on * end, 'lighter'); cursor(c, W / 2, H / 2, 74, '#ffb38a', on * end * g); cursor(c, W / 2, H / 2, 62, '#fff3ea', on * end * g * .9); }
    Object.assign(o, { bloom: .5, th: .5, vig: .5, ca: .5, zb: b > 0 && b < 1 ? b * .12 : 0, flash: 0 });
  },
};
