import { Photo } from './engine.js';
export const A = { img: {} }; let TL;
/** start time of a phrase, or of a word in it; word#2 = second occurrence */
export function C(id, word) { const p = TL.phrases.find(q => q.id === id); if (!p) throw new Error('phrase ' + id); if (!word) return p.t0; const [w0, n] = word.split('#'); const w = p.words.filter(q => q[0].toLowerCase().startsWith(w0.toLowerCase()))[(+n || 1) - 1]; if (!w) throw new Error(`word ${word} in ${id}`); return w[1]; }
export const CE = id => TL.phrases.find(q => q.id === id).t1;
export async function load() {
  const base = new URL('../', import.meta.url), j = async p => (await fetch(new URL(p, base))).json(); TL = await j('build/timeline.json'); C.dur = TL.duration; A.cuts = await j('build/cuts.json');
  const im = n => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => no(new Error('image ' + n)); i.src = new URL('assets/media/' + n, base); }); for (const n of ['flight.jpg', 'apollo.jpg', 'printer.png']) A.img[n.split('.')[0]] = await im(n);
  const ff = [['Archivo', 'Archivo.ttf', { weight: '100 900', stretch: '62% 125%' }], ['ISerif', 'InstrumentSerif.ttf', {}], ['ISerif', 'InstrumentSerif-Italic.ttf', { style: 'italic' }], ['JBMono', 'JetBrainsMono.ttf', { weight: '100 800' }], ['Anton', 'Anton.ttf', {}], ['CSC', 'CormorantSC.ttf', { weight: '700' }]];
  for (const [n, f, d] of ff) document.fonts.add(await new FontFace(n, `url(${new URL('assets/fonts/' + f, base)})`, d).load()); return TL;
}
