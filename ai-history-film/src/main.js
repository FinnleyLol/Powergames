// The edit: shot order, transitions, motion blur, lens. window.renderFrame(i) draws frame i.
import { W, H, canvas, clamp, lerp, E, P, Lens, LENS, h1, F, txt } from './engine.js';
import { A, C, load } from './assets.js';

import * as S1 from './s1.js'; import * as S2 from './s2.js'; import * as S3 from './s3.js'; import * as D1 from './d1.js'; import * as D2 from './d2.js'; import * as D3 from './d3.js';
import { loadIcons } from './icons.js';
const S = { ...S1, ...S2, ...S3, ...D1, ...D2, ...D3 };
export const FPS = 30;
let EDIT = []; // [scene, start, transition, length, kind] from build/cuts.json
const out = document.getElementById('out'), lens = new Lens(out); const [fA, cA] = canvas(), [fB, cB] = canvas(), [fT, cT] = canvas(), [acc, cX] = canvas(); let TL;
function paint(cv, c, k, t) {
  const o = { ...LENS, grain: 0 }, s = S[EDIT[k][0]]; if (!s) throw new Error('scene ' + EDIT[k][0]); c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.globalCompositeOperation = 'source-over'; c.clearRect(0, 0, W, H); c.save(); s.draw(c, t, t - EDIT[k][1], o); c.restore(); return o;
}
const TR = {
  fade(c, a, b, u) { c.drawImage(a, 0, 0); c.globalAlpha = E.sine(u); c.drawImage(b, 0, 0); c.globalAlpha = 1; },
  dip(c, a, b, u) { c.drawImage(u < .5 ? a : b, 0, 0); c.globalAlpha = 1 - Math.abs(u * 2 - 1); c.fillStyle = '#000'; c.fillRect(0, 0, W, H); c.globalAlpha = 1; },
  whip(c, a, b, u) { const x = -E.io(u) * W; c.drawImage(a, x, 0); c.drawImage(b, x + W, 0); },
  whipup(c, a, b, u) { const y = -E.io(u) * H; c.drawImage(a, 0, y); c.drawImage(b, 0, y + H); },
  iris(c, a, b, u) { c.drawImage(a, 0, 0); c.save(); c.beginPath(); c.arc(W / 2, H / 2, E.io(u) * 1120, 0, 7); c.clip(); c.drawImage(b, 0, 0); c.restore(); },
  slats(c, a, b, u) { c.drawImage(a, 0, 0); const n = 12, w = W / n; for (let i = 0; i < n; i++) { const q = P(u, i * .045, .5 + i * .045, E.io); if (q > 0) { const h = H * q, y = i % 2 ? H - h : 0; c.drawImage(b, i * w, y, w + 1, h, i * w, y, w + 1, h); } } },
  split(c, a, b, u) { c.drawImage(b, 0, 0); const d = E.in(u) * W * .55; c.drawImage(a, 0, 0, W / 2, H, -d, 0, W / 2, H); c.drawImage(a, W / 2, 0, W / 2, H, W / 2 + d, 0, W / 2, H); },
  zoom(c, a, b, u) { const z = 1 + E.in(u) * 5; c.drawImage(b, 0, 0); c.globalAlpha = 1 - E.in(u); c.drawImage(a, W / 2 - W * z / 2, H / 2 - H * z / 2, W * z, H * z); c.globalAlpha = 1; },
  glitch(c, a, b, u, t) { c.drawImage(a, 0, 0); for (let i = 0; i < 18; i++) if (h1(i + Math.floor(t * 30) * 3) < u * 1.25) c.drawImage(b, 0, i * 60, W, 60, 0, i * 60, W, 60); },
  burn(c, a, b, u) { c.drawImage(b, 0, 0); c.globalAlpha = 1 - E.sine(u); c.drawImage(a, 0, 0); c.globalAlpha = 1; },
};
// the year: digits roll from one date to the next, a dot runs along the line of time
const YR = [['c1', '1642', 1642], ['f1', '1943', 1943], ['h1', '1950', 1950], ['i1', '1956', 1956], ['k1', '1957', 1957], ['l1', '1966', 1966], ['t1', '1997', 1997], ['v1', '2012', 2012], ['x1', '2015', 2015], ['y1', '2017', 2017], ['z2', '2021', 2021], ['z3', '2022', 2022]], DARK = ['campus', 'sign', 'shakey', 'learn', 'paper', 'attention'];
let YT; function years(c, t, sc) { YT = YT || YR.map(([i, w, y]) => [C(i, w), y]); let k = -1; while (k + 1 < YT.length && YT[k + 1][0] - .35 <= t) k++; if (k < 0) return; const [t0, y] = YT[k], y0 = k ? YT[k - 1][1] : 1600, u = P(t, t0 - .25, t0 + .75, E.io), a = P(t, t0 - .35, t0 + .05) * (1 - P(t, t0 + 4.0, t0 + 4.5)); if (a <= 0) return; const v = y0 + (y - y0) * u, col = DARK.includes(sc) ? '#23272b' : '#f3f1ec', f = F.arch(66, 680), cw = 41; c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = a; if (col[1] === 'f') { c.shadowColor = 'rgba(0,0,0,.55)'; c.shadowBlur = 18; } c.beginPath(); c.rect(140, 140, 200, 66); c.clip(); for (let d = 0; d < 4; d++) { const p = 10 ** (3 - d), q = v / p, fr = d === 3 ? q % 1 : Math.max(0, (q % 1) * p - (p - 1)), n = Math.floor(q) % 10; for (const [m, dy] of [[n, -fr], [(n + 1) % 10, 1 - fr]]) txt(c, String(m), 150 + d * cw + cw / 2, 197 + dy * 70, f, col, { align: 'center' }); } c.restore(); c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = a; c.fillStyle = col; c.globalAlpha = a * .45; c.fillRect(152, 226, 260, 2); c.globalAlpha = a; c.fillStyle = '#ff5a3c'; c.beginPath(); c.arc(152 + 260 * (v - 1640) / 382, 227, 6, 0, 7); c.fill(); c.restore(); }
const bars = c => { c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.fillStyle = '#000'; c.fillRect(0, 0, W, 94); c.fillRect(0, H - 94, W, 94); };
function compose(c, t) {
  let k = 0; while (k + 1 < EDIT.length && EDIT[k + 1][1] <= t) k++; const [, t0, tr, d] = EDIT[k];
  if (tr && tr !== 'cut' && t < t0 + d) { const oa = paint(fA, cA, k - 1, t), ob = paint(fB, cB, k, t), u = (t - t0) / d; c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, W, H); TR[tr](c, fA, fB, u, t); const o = { ...ob }; for (const q in ob) o[q] = Array.isArray(ob[q]) ? ob[q].map((v, i) => lerp(oa[q][i], v, u)) : lerp(oa[q], ob[q], u); const b = 1 - Math.abs(u * 2 - 1); if (tr.startsWith('whip')) o.ca += b * 2.2; if (tr === 'glitch') { o.glitch = .9 * b; o.ca += 2 * b; } if (tr === 'zoom') o.zb = Math.max(o.zb, .3 * b); if (tr === 'iris') o.ca += b; if (tr === 'burn') { o.flash = Math.max(o.flash, Math.min(1, b * 1.25)); o.flC = [1, .93, .8]; } years(c, t, EDIT[k][0]); bars(c); return o; }
  const o = paint(fA, cA, k, t); c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, W, H); c.drawImage(fA, 0, 0); years(c, t, EDIT[k][0]); bars(c); return o;
}
window.init = async only => { TL = await load(); await loadIcons(new URL('../', import.meta.url)); EDIT = A.cuts; for (const k in S) if (S[k]?.init && (!only || only.includes(k))) await S[k].init(); return { frames: Math.round(TL.duration * FPS), edit: EDIT }; };
window.renderFrame = i => {
  const t = i / FPS; let k = 0; while (k + 1 < EDIT.length && EDIT[k + 1][1] <= t) k++; const e = EDIT[k], inT = e[2] && e[2] !== 'cut' && t < e[1] + e[3]; const n = inT ? (/whip/.test(e[2]) ? 6 : 1) : (S[e[0]].mb ? S[e[0]].mb(t) : 1); let o;
  if (n <= 1) { o = compose(cT, t); lens.render(fT, o, t); } else { cX.globalAlpha = 1; for (let s = 0; s < n; s++) { const q = compose(cT, t + (s / n) * .62 / FPS); if (s === 0) o = q; cX.globalAlpha = 1 / (s + 1); cX.drawImage(fT, 0, 0); } lens.render(acc, o, t); }
};
window.still = (n, t) => { const o = { ...LENS, grain: 0 }; cT.setTransform(1, 0, 0, 1, 0, 0); cT.clearRect(0, 0, W, H); cT.save(); S[n].draw(cT, t, 0, o); cT.restore(); years(cT, t, n); bars(cT); lens.render(fT, o, t); }; // development
window.grab = q => out.toDataURL('image/jpeg', q);
window.ready = true;
