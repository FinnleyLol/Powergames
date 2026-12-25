// Loads photos (with depth maps), fonts, coastlines and the word timings of the voice-over.
import { feature } from '../node_modules/topojson-client/src/index.js';
import { Photo, PI } from './engine.js';
export const A = { img: {}, geo: {} };
let TL, TN;
/** start time of a phrase, or of a word in it */
export function C(id, word) { const p = TL.phrases.find(q => q.id === id); if (!p) throw new Error('phrase ' + id); if (!word) return p.t0; const w = p.words.find(q => q[0].toLowerCase().startsWith(word.toLowerCase())); if (!w) throw new Error(`word ${word} in ${id}`); return w[1]; }
/** the same in the film's own time (new voice take) */
export const CN = (id, word) => { const k = TL; TL = TN; try { return C(id, word); } finally { TL = k; } };
export async function load() {
  const base = new URL('../', import.meta.url), j = async p => (await fetch(new URL(p, base))).json(); TL = await j('assets/v1/timeline.json'); TN = await j('build/timeline.json'); A.timing = await j('build/timing.json');
  const im = n => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => no(new Error('image ' + n)); i.src = new URL('assets/media/' + n, base); });
  for (const k of ['adam', 'computers', 'flight', 'hine', 'mulberry', 'apollo', 'reading']) { const [a, d] = await Promise.all([im(k + '.jpg'), im(k + '_d.png')]); A.img[k] = a; A[k] = new Photo(a, d); }
  for (const n of ['vitruvian.jpg', 'mona.jpg', 'pearl.jpg', 'gogh.jpg', 'horse.jpg', 'printer.png', 'caesar.png', 'gray739.png']) A.img[n.split('.')[0]] = await im(n);
  const ff = [['Archivo', 'Archivo.ttf', { weight: '100 900', stretch: '62% 125%' }], ['ISerif', 'InstrumentSerif.ttf', {}], ['ISerif', 'InstrumentSerif-Italic.ttf', { style: 'italic' }], ['JBMono', 'JetBrainsMono.ttf', { weight: '100 800' }], ['Anton', 'Anton.ttf', {}], ['CSC', 'CormorantSC.ttf', { weight: '700' }]];
  for (const [n, f, d] of ff) document.fonts.add(await new FontFace(n, `url(${new URL('assets/fonts/' + f, base)})`, d).load());
  const l110 = await j('assets/geo/land-110m.json'), l50 = await j('assets/geo/land-50m.json'); A.geo.land = feature(l110, l110.objects.land); A.geo.land50 = feature(l50, l50.objects.land);
  const m = document.createElement('canvas'); m.width = 1440; m.height = 720; const x = m.getContext('2d', { willReadFrequently: true }); x.fillStyle = '#fff'; x.beginPath(); eachRing(A.geo.land, r => { const lo = r.map(q => q[0]); if (Math.max(...lo) - Math.min(...lo) > 300 && r[0][1] > -60 && r[0][1] < 0) return; r.forEach(([a, b], i) => i ? x.lineTo((a + 180) * 4, (90 - b) * 4) : x.moveTo((a + 180) * 4, (90 - b) * 4)); x.closePath(); }); x.fill('evenodd'); const d = x.getImageData(0, 0, 1440, 720).data;
  C.land = (lo, la) => d[((Math.min(719, Math.max(0, (90 - la * 180 / PI) * 4 | 0))) * 1440 + ((lo * 180 / PI + 180) * 4 | 0) % 1440) * 4 + 3] > 128;
  return TN;
}
export function eachRing(g, f) { const fs = g.type === 'FeatureCollection' ? g.features : [g]; for (const q of fs) { const t = q.geometry; (t.type === 'Polygon' ? [t.coordinates] : t.coordinates).forEach(p => p.forEach(f)); } }
