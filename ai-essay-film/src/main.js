// The edit: shot order, transitions, motion blur, lens. window.renderFrame(i) draws frame i.
import { W, H, canvas, clamp, lerp, E, P, Lens, LENS, h1 } from './engine.js';
import { load } from './assets.js';
import * as S1 from './scenes1.js';
import * as S2 from './scenes2.js';
const S = { ...S1, ...S2 };
export const FPS = 30;
// [scene, start, transition, transition length]
const EDIT = [
  ['genesis', 0], ['gallery', 4.98, 'whip', .3], ['doors', 7.72, 'fade', .22], ['world', 9.6, 'cut'], ['protein', 13.02, 'iris', .5], ['computer', 16.22, 'slats', .42], ['dimension', 17.92, 'whipup', .3],
  ['eye', 22.95, 'dip', .5], ['hatelove', 27.8, 'cut'], ['yinyang', 29.62, 'split', .3], ['destroy', 31.86, 'cut'], ['revolution', 35.38, 'burn', .55], ['caesar', 39.92, 'fade', .3], ['came', 42.86, 'cut'], ['saw', 45.18, 'glitch', .24], ['conquered', 47.42, 'cut'],
  ['minds', 50.42, 'whip', .28], ['knowledge', 52.92, 'zoom', .34], ['possib', 54.76, 'whipup', .28], ['work', 57.02, 'iris', .4], ['outro', 59.5, 'fade', .3],
];
const out = document.getElementById('out'), lens = new Lens(out); const [fA, cA] = canvas(), [fB, cB] = canvas(), [fT, cT] = canvas(), [acc, cX] = canvas(); let TL;
function paint(cv, c, k, t) {
  const o = { ...LENS }, s = S[EDIT[k][0]]; c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.globalCompositeOperation = 'source-over'; c.clearRect(0, 0, W, H); c.save(); s.draw(c, t, t - EDIT[k][1], o); c.restore(); return o;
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
function compose(c, t) {
  let k = 0; while (k + 1 < EDIT.length && EDIT[k + 1][1] <= t) k++; const [, t0, tr, d] = EDIT[k];
  if (tr && tr !== 'cut' && t < t0 + d) { const oa = paint(fA, cA, k - 1, t), ob = paint(fB, cB, k, t), u = (t - t0) / d; c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, W, H); TR[tr](c, fA, fB, u, t); const o = { ...ob }; for (const q in ob) o[q] = Array.isArray(ob[q]) ? ob[q].map((v, i) => lerp(oa[q][i], v, u)) : lerp(oa[q], ob[q], u); const b = 1 - Math.abs(u * 2 - 1); if (tr.startsWith('whip')) o.ca += b * 2.2; if (tr === 'glitch') { o.glitch = .9 * b; o.ca += 2 * b; } if (tr === 'zoom') o.zb = Math.max(o.zb, .3 * b); if (tr === 'iris') o.ca += b; if (tr === 'burn') { o.flash = Math.max(o.flash, Math.min(1, b * 1.25)); o.flC = [1, .93, .8]; } return o; }
  const o = paint(fA, cA, k, t); c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, W, H); c.drawImage(fA, 0, 0); return o;
}
window.init = async () => { TL = await load(); for (const k in S) if (S[k].init) S[k].init(); return { frames: Math.round(TL.duration * FPS), edit: EDIT }; };
window.renderFrame = i => {
  const t = i / FPS; let k = 0; while (k + 1 < EDIT.length && EDIT[k + 1][1] <= t) k++; const e = EDIT[k], inT = e[2] && e[2] !== 'cut' && t < e[1] + e[3]; const n = inT ? (/whip/.test(e[2]) ? 6 : 1) : (S[e[0]].mb ? S[e[0]].mb(t) : 1); let o;
  if (n <= 1) { o = compose(cT, t); lens.render(fT, o, t); } else { cX.globalAlpha = 1; for (let s = 0; s < n; s++) { const q = compose(cT, t + (s / n) * .62 / FPS); if (s === 0) o = q; cX.globalAlpha = 1 / (s + 1); cX.drawImage(fT, 0, 0); } lens.render(acc, o, t); }
};
window.grab = q => out.toDataURL('image/jpeg', q);
window.ready = true;
