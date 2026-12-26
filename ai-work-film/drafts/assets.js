import { Photo } from './engine.js';
import { feature } from '../node_modules/topojson-client/src/index.js';
export const A = { img: {}, geo: {} }; let TL;
/** start time of a phrase, or of a word in it; word#2 = second occurrence */
export function C(id, word) { const p = TL.phrases.find(q => q.id === id); if (!p) throw new Error('phrase ' + id); if (!word) return p.t0; const [w0, n] = word.split('#'); const w = p.words.filter(q => q[0].toLowerCase().startsWith(w0.toLowerCase()))[(+n || 1) - 1]; if (!w) throw new Error(`word ${word} in ${id}`); return w[1]; }
export const CE = id => TL.phrases.find(q => q.id === id).t1;
export function eachRing(g, f) { const t = g.geometry; (t.type === 'Polygon' ? [t.coordinates] : t.coordinates).forEach(p => p.forEach(f)); }
export async function load() {
  const base = new URL('../', import.meta.url), j = async p => (await fetch(new URL(p, base))).json(); TL = await j('build/timeline.json'); C.dur = TL.duration; A.cuts = await j('build/cuts.json'); const w = await j('assets/geo/countries-110m.json'); A.geo.features = feature(w, w.objects.countries).features;
  const im = n => new Promise((r, x) => { const i = new Image(); i.onload = () => r(i); i.onerror = () => x(new Error('image ' + n)); i.src = new URL('assets/media/' + n, base); }); for (const n of ['hine', 'computers', 'reading']) A[n] = new Photo(await im(n + '.jpg'), await im(n + '_d.png'));
  const ff = [['Archivo', 'Archivo.ttf', { weight: '100 900', stretch: '62% 125%' }], ['ISerif', 'InstrumentSerif.ttf', {}], ['ISerif', 'InstrumentSerif-Italic.ttf', { style: 'italic' }], ['JBMono', 'JetBrainsMono.ttf', { weight: '100 800' }]]; for (const [n, f, d] of ff) document.fonts.add(await new FontFace(n, `url(${new URL('assets/fonts/' + f, base)})`, d).load()); return TL;
}
