/* Der Mona-Lisa-Diebstahl (German TikTok short, flat style, hard cuts): renderFrame(i) draws frame i. */
'use strict';
const W = 1080, H = 1920;
const cv = document.getElementById('c');
const ctx = cv.getContext('2d');
let TL, CUES, FPS, DUR, SCENES, CHUNKS, CHAR_KEYS;
const WORLD = {};
const SPR = {};

// ------------------------------------------------------------------ math & easing
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, u) => a + (b - a) * u;
const prog = (t, a, b) => clamp((t - a) / (b - a));
const E = {
  outCubic: u => 1 - Math.pow(1 - u, 3),
  inCubic: u => u * u * u,
  inOutCubic: u => (u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2),
  outExpo: u => (u >= 1 ? 1 : 1 - Math.pow(2, -10 * u)),
  outQuart: u => 1 - Math.pow(1 - u, 4),
  outBack: (u, s = 1.70158) => 1 + (s + 1) * Math.pow(u - 1, 3) + s * Math.pow(u - 1, 2),
  outElastic: u => (u <= 0 ? 0 : u >= 1 ? 1 : Math.pow(2, -10 * u) * Math.sin((u * 10 - 0.75) * (2 * Math.PI) / 3) + 1),
};
function rng(seed) {
  return function () {
    seed |= 0; seed = (seed + 0x6d2b79f5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
const hash = n => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
function noise1(x) { const i = Math.floor(x), f = x - i, u = f * f * (3 - 2 * f); return lerp(hash(i), hash(i + 1), u) * 2 - 1; }
function mk(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
function mixHex(h1, h2, u) {
  const a = parseInt(h1.slice(1), 16), b = parseInt(h2.slice(1), 16);
  const r = Math.round(lerp((a >> 16) & 255, (b >> 16) & 255, u));
  const g = Math.round(lerp((a >> 8) & 255, (b >> 8) & 255, u));
  const bl = Math.round(lerp(a & 255, b & 255, u));
  return '#' + ((1 << 24) | (r << 16) | (g << 8) | bl).toString(16).slice(1);
}
const MINUS = '−';
const fmtT = (v, d = 1) => (v < -0.05 ? MINUS : '') + Math.abs(v).toFixed(d);

const COL = {
  ice: '#8fe9ff', ice2: '#d6f8ff', green: '#4dff3a', greenD: '#16b81a', red: '#ff3b4e',
  orange: '#ff7a3c', gold: '#ffd166', white: '#ffffff', dark: '#06111f',
};

// ------------------------------------------------------------------ drawing helpers
function font(w, s, fam = 'Montserrat') { return `${w} ${s}px ${fam}`; }
function text(c, str, x, y, o = {}) {
  c.save();
  c.font = font(o.w || 800, o.s || 48, o.fam);
  c.textAlign = o.align || 'center';
  c.textBaseline = o.base || 'middle';
  c.letterSpacing = (o.ls || 0) + 'px';
  if (o.alpha !== undefined) c.globalAlpha *= o.alpha;
  if (o.shadow) { c.shadowColor = o.shadow; c.shadowBlur = o.blur ?? 18; c.shadowOffsetY = o.sy ?? 4; }
  if (o.stroke) {
    c.lineJoin = 'round'; c.lineWidth = o.sw || 10; c.strokeStyle = o.stroke; c.strokeText(str, x, y);
    if (!o.keepShadow) c.shadowColor = 'transparent';
  }
  c.fillStyle = o.fill || '#fff';
  c.fillText(str, x, y);
  c.restore();
}
function measure(c, str, o = {}) {
  c.save(); c.font = font(o.w || 800, o.s || 48, o.fam); c.letterSpacing = (o.ls || 0) + 'px';
  const m = c.measureText(str).width; c.restore(); return m;
}
function rr(c, x, y, w, h, r) { c.beginPath(); c.roundRect(x, y, w, h, r); }
function glass(c, x, y, w, h, r, o = {}) {
  c.save();
  c.shadowColor = 'rgba(0,0,0,0.45)'; c.shadowBlur = 30; c.shadowOffsetY = 10;
  rr(c, x, y, w, h, r); c.fillStyle = o.fill || 'rgba(10,30,56,0.78)'; c.fill();
  c.shadowColor = 'transparent';
  const g = c.createLinearGradient(x, y, x, y + h);
  g.addColorStop(0, 'rgba(255,255,255,0.12)'); g.addColorStop(1, 'rgba(255,255,255,0)');
  c.fillStyle = g; c.fill();
  c.lineWidth = o.lw || 2; c.strokeStyle = o.stroke || 'rgba(160,230,255,0.5)'; c.stroke();
  c.restore();
}
function pill(c, cx, cy, label, o = {}) {
  const s = o.s || 30, padX = o.padX || 28, h = o.h || s * 1.9;
  const iconW = o.icon ? h * 0.62 : 0;
  const w = measure(c, label, { w: o.w || 900, s, ls: o.ls ?? 3 }) + padX * 2 + iconW;
  c.save();
  if (o.glow) { c.shadowColor = o.glow; c.shadowBlur = 30; }
  rr(c, cx - w / 2, cy - h / 2, w, h, h / 2);
  c.fillStyle = o.bg || COL.red; c.fill();
  c.shadowColor = 'transparent';
  if (o.border) { c.lineWidth = 3; c.strokeStyle = o.border; c.stroke(); }
  if (o.icon) o.icon(c, cx - w / 2 + padX + iconW * 0.4, cy, h * 0.3, o.fg || '#fff');
  text(c, label, cx + iconW / 2, cy + 1, { w: o.w || 900, s, fill: o.fg || '#fff', ls: o.ls ?? 3 });
  c.restore();
  return w;
}
function iconCheck(c, x, y, r, col) {
  c.save(); c.lineWidth = r * 0.42; c.lineCap = 'round'; c.lineJoin = 'round'; c.strokeStyle = col;
  c.beginPath(); c.moveTo(x - r * 0.8, y); c.lineTo(x - r * 0.2, y + r * 0.6); c.lineTo(x + r * 0.9, y - r * 0.6); c.stroke(); c.restore();
}
function iconCross(c, x, y, r, col) {
  c.save(); c.lineWidth = r * 0.42; c.lineCap = 'round'; c.strokeStyle = col;
  c.beginPath(); c.moveTo(x - r * 0.65, y - r * 0.65); c.lineTo(x + r * 0.65, y + r * 0.65);
  c.moveTo(x + r * 0.65, y - r * 0.65); c.lineTo(x - r * 0.65, y + r * 0.65); c.stroke(); c.restore();
}
function iconDot(c, x, y, r, col) { c.save(); c.fillStyle = col; c.beginPath(); c.arc(x, y, r * 0.55, 0, 7); c.fill(); c.restore(); }
function pinPath(c, s = 1) {
  c.beginPath(); c.moveTo(0, 0);
  c.bezierCurveTo(-12 * s, -26 * s, -34 * s, -44 * s, -34 * s, -70 * s);
  c.arc(0, -70 * s, 34 * s, Math.PI, 0);
  c.bezierCurveTo(34 * s, -44 * s, 12 * s, -26 * s, 0, 0);
  c.closePath();
}
function snowflake(c, x, y, r, rot, col, lw) {
  c.save(); c.translate(x, y); c.rotate(rot); c.strokeStyle = col; c.lineWidth = lw; c.lineCap = 'round';
  for (let k = 0; k < 6; k++) {
    c.rotate(Math.PI / 3);
    c.beginPath(); c.moveTo(0, 0); c.lineTo(0, -r);
    for (const f of [0.45, 0.7]) {
      const b = r * (f === 0.45 ? 0.32 : 0.22);
      c.moveTo(0, -r * f); c.lineTo(-b, -r * f - b); c.moveTo(0, -r * f); c.lineTo(b, -r * f - b);
    }
    c.stroke();
  }
  c.restore();
}

// ------------------------------------------------------------------ assets
async function loadImg(src) { const im = new Image(); im.src = src; await im.decode(); return im; }
const POSES = {
  serious: { file: '../character/serious.png', x0: 222, y0: 0, mouth: [512, 470] },
  thinking: { file: '../character/thinking.png', x0: 235, y0: 31, mouth: [536, 470] },
  thumbsup: { file: '../character/thumbsup.png', x0: 211, y0: 0, mouth: [512, 470] },
};
const PAD = 70;
async function prepCharacter() {
  for (const [k, p] of Object.entries(POSES)) {
    const im = await loadImg(p.file);
    const c = mk(im.width + PAD * 2, im.height + PAD * 2), g = c.getContext('2d');
    g.shadowColor = 'rgba(70,255,60,0.75)'; g.shadowBlur = 46; g.drawImage(im, PAD, PAD);
    g.shadowColor = 'rgba(200,245,255,0.55)'; g.shadowBlur = 7; g.drawImage(im, PAD, PAD);
    g.shadowColor = 'transparent'; g.drawImage(im, PAD, PAD);
    const wsil = mk(c.width, c.height), wg = wsil.getContext('2d');
    wg.drawImage(im, PAD, PAD); wg.globalCompositeOperation = 'source-in'; wg.fillStyle = '#fff'; wg.fillRect(0, 0, c.width, c.height);
    p.img = im; p.spr = c; p.white = wsil;
  }
}
function makeSnowSprite() {
  const c = mk(64, 64), g = c.getContext('2d');
  const gr = g.createRadialGradient(32, 32, 0, 32, 32, 32);
  gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.35, 'rgba(240,250,255,0.75)'); gr.addColorStop(1, 'rgba(220,240,255,0)');
  g.fillStyle = gr; g.fillRect(0, 0, 64, 64);
  return c;
}
function makeGrain() {
  const c = mk(256, 256), g = c.getContext('2d'), id = g.createImageData(256, 256), R = rng(3);
  for (let i = 0; i < id.data.length; i += 4) { const v = 128 + (R() - 0.5) * 255; id.data[i] = id.data[i + 1] = id.data[i + 2] = v; id.data[i + 3] = 255; }
  g.putImageData(id, 0, 0); return c;
}
function makeDots() {
  const c = mk(48, 48), g = c.getContext('2d');
  g.fillStyle = 'rgba(160,220,255,0.10)'; g.beginPath(); g.arc(24, 24, 1.6, 0, 7); g.fill(); return c;
}

// ------------------------------------------------------------------ shared: scenes, palette, grain, transitions
function sceneIndex(t) { for (let i = SCENES.length - 1; i >= 0; i--) if (t >= SCENES[i].a) return i; return 0; }
function palette(t) {
  const i = sceneIndex(t), cur = PAL[SCENES[i].id];
  if (i === 0) return cur;
  const u = E.inOutCubic(prog(t, SCENES[i].a - 0.15, SCENES[i].a + 0.45)), prev = PAL[SCENES[i - 1].id];
  return cur.map((c, k) => mixHex(prev[k], c, u));
}
function drawGrainVignette(c, t) {
  const vg = c.createRadialGradient(540, 900, 520, 540, 900, 1250);
  vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(0,0,0,0.55)');
  c.fillStyle = vg; c.fillRect(0, 0, W, H);
  const i = Math.floor(t * FPS / 2);  // grain changes every 2nd frame (filmic, cheaper to encode)
  c.save(); c.globalCompositeOperation = 'overlay'; c.globalAlpha = 0.035;
  c.translate(-(hash(i) * 256 | 0), -(hash(i + 0.5) * 256 | 0));
  c.fillStyle = c.createPattern(SPR.grain, 'repeat'); c.fillRect(0, 0, W + 256, H + 256); c.restore();
}
function shineFill(c, x0, x1, p, base1, base2) {
  const g = c.createLinearGradient(x0, -60, x1, 60);
  g.addColorStop(0, base1);
  if (p > 0.02 && p < 0.98) { g.addColorStop(clamp(p - 0.1), base1); g.addColorStop(p, '#ffffff'); g.addColorStop(clamp(p + 0.1), base2); }
  g.addColorStop(1, base2);
  return g;
}
const TR = 0.2;
function drawScenes(c, t) {
  const s = sceneIndex(t), sc = SCENES[s];
  const prev = s > 0 && t < sc.a + TR ? SCENES[s - 1] : null;
  const next = s < SCENES.length - 1 && t > sc.b - TR ? SCENES[s + 1] : null;
  if (!prev && !next) { sc.draw(c, t); return; }
  const out = prev || sc, inn = prev ? sc : next, cut = prev ? sc.a : sc.b;
  const u = clamp((t - (cut - TR)) / (2 * TR));
  for (const [L, scn, isIn] of [[SPR.L1, out, false], [SPR.L2, inn, true]]) {
    const g = L.getContext('2d'); g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, W, H);
    scn.draw(g, t);
    c.save();
    let sc2, ty, al, bl;
    if (!isIn) { const k = E.inCubic(u); sc2 = 1 + 0.12 * k; ty = -140 * k; al = 1 - k; bl = 16 * k; }
    else { const k = E.outCubic(u); sc2 = 0.9 + 0.1 * k; ty = 180 * (1 - k); al = k; bl = 16 * (1 - k); }
    c.globalAlpha = al; if (bl > 0.5) c.filter = `blur(${bl.toFixed(1)}px)`;
    c.translate(540, 860 + ty); c.scale(sc2, sc2); c.translate(-540, -860);
    c.drawImage(L, 0, 0); c.restore();
  }
  // light streak
  const sk = Math.sin(Math.PI * u);
  c.save(); c.globalCompositeOperation = 'lighter'; c.globalAlpha = 0.35 * sk;
  const x = lerp(-500, W + 500, u);
  const g = c.createLinearGradient(x - 260, 0, x + 260, 0);
  g.addColorStop(0, 'rgba(140,230,255,0)'); g.addColorStop(0.5, 'rgba(200,245,255,0.9)'); g.addColorStop(1, 'rgba(140,230,255,0)');
  c.translate(540, 960); c.rotate(0.35); c.translate(-540, -960); c.fillStyle = g; c.fillRect(-600, -600, W + 1200, H + 1200);
  c.restore();
}


// ================================================================== Eiffel Tower con: sceneries + animated host
let WORDS;
const lin = (c, x0, y0, x1, y1, stops) => { const g = c.createLinearGradient(x0, y0, x1, y1); stops.forEach(([o, col]) => g.addColorStop(o, col)); return g; };
function glow(c, x, y, r, rgb, a) {
  const g = c.createRadialGradient(x, y, 0, x, y, r);
  g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`);
  c.fillStyle = g; c.fillRect(x - r, y - r, r * 2, r * 2);
}
const bump = (t, a, d) => (t < a || t > a + d ? 0 : Math.sin(Math.PI * (t - a) / d));

// ------------------------------------------------------------------ host rig (head/body split)
const RIG = {
  serious: { pivot: [505, 445], mouth: [500, 336], badge: [598, 640], hand: [800, 520],
    head: [[0, 0], [1024, 0], [1024, 495], [670, 495], [670, 445], [345, 445], [345, 495], [0, 495]] },
  thinking: { pivot: [560, 440], mouth: [580, 318], badge: [600, 660], hand: [600, 470],
    head: [[0, 0], [1024, 0], [1024, 490], [660, 490], [660, 440], [380, 440], [380, 520], [0, 520]] },
  thumbsup: { pivot: [505, 445], mouth: [510, 326], badge: [598, 640], hand: [805, 520],
    head: [[0, 0], [1024, 0], [1024, 370], [755, 370], [755, 480], [670, 480], [670, 445], [345, 445], [345, 495], [0, 495]] },
};
function prepRig() {
  for (const [k, R] of Object.entries(RIG)) {
    const P = POSES[k], im = P.img;
    R.x0 = P.x0; R.y0 = P.y0;
    const full = mk(im.width + PAD * 2, im.height + PAD * 2), g = full.getContext('2d');
    g.shadowColor = 'rgba(77,255,58,0.45)'; g.shadowBlur = 16; g.drawImage(im, PAD, PAD);
    g.shadowColor = 'rgba(255,255,255,0.5)'; g.shadowBlur = 4; g.drawImage(im, PAD, PAD);
    g.shadowColor = 'transparent'; g.drawImage(im, PAD, PAD);
    const ox = P.x0 - PAD, oy = P.y0 - PAD;
    const poly = gg => { gg.beginPath(); R.head.forEach(([x, y], i) => (i ? gg.lineTo(x - ox, y - oy) : gg.moveTo(x - ox, y - oy))); gg.closePath(); };
    const head = mk(full.width, full.height), hg = head.getContext('2d');
    poly(hg); hg.clip(); hg.drawImage(full, 0, 0);
    const body = mk(full.width, full.height), bg = body.getContext('2d');
    bg.drawImage(full, 0, 0); bg.globalCompositeOperation = 'destination-out'; poly(bg); bg.fill();
    R.headImg = head; R.body = body;
  }
}
function walk(t, t0, t1, x0, x1, period) {
  const u = prog(t, t0, t1);
  const moving = t > t0 && t < t1;
  const ph = (t - t0) / period * Math.PI;
  return { x: lerp(x0, x1, u), bob: moving ? Math.abs(Math.sin(ph)) * 16 : 0, lean: moving ? Math.sin(ph) * 0.035 : 0 };
}
function dust(c, x, ground, t, steps) {
  for (const ts of steps) {
    const a = t - ts; if (a < 0 || a > 0.45) continue;
    const u = a / 0.45;
    for (const sgn of [-1, 1]) {
      c.globalAlpha = 0.35 * (1 - u); c.fillStyle = '#d8d0c0';
      c.beginPath(); c.arc(x + sgn * (30 + 50 * u), ground - 6 - 10 * u, 8 + 14 * u, 0, 7); c.fill();
    }
  }
  c.globalAlpha = 1;
}
function drawMustache(c, m, u) {
  if (u <= 0) return;
  c.save(); c.translate(m[0], m[1] - 4); c.scale(u * 1.15, u * 1.15); c.fillStyle = '#141414';
  for (const sg of [-1, 1]) {
    c.save(); c.scale(sg, 1); c.beginPath(); c.moveTo(0, -8);
    c.bezierCurveTo(25, -28, 62, -22, 80, -2); c.bezierCurveTo(94, 10, 108, -6, 103, -24);
    c.bezierCurveTo(118, -4, 104, 24, 78, 20); c.bezierCurveTo(50, 16, 20, 18, 0, 12); c.closePath(); c.fill(); c.restore();
  }
  c.restore();
}
function star(c, x, y, r, n = 5, inner = 0.45) {
  c.beginPath();
  for (let k = 0; k < n * 2; k++) { const a = -Math.PI / 2 + k * Math.PI / n, rr2 = k % 2 ? r * inner : r; k ? c.lineTo(x + Math.cos(a) * rr2, y + Math.sin(a) * rr2) : c.moveTo(x + Math.cos(a) * rr2, y + Math.sin(a) * rr2); }
  c.closePath();
}
function drawBadge(c, p, u) {
  c.save(); c.translate(p[0], p[1]); c.scale(u, u);
  c.fillStyle = '#f5c542'; c.strokeStyle = '#8a6412'; c.lineWidth = 6; star(c, 0, 0, 46); c.fill(); c.stroke();
  c.fillStyle = '#fff6c9'; c.beginPath(); c.arc(-10, -10, 8, 0, 7); c.fill();
  c.restore();
}
function holdSign(c, R, flip, u, label) {
  if (u <= 0) return;
  const [hx, hy] = R.hand;
  c.save(); c.translate(hx, hy); c.scale(u, u);
  c.strokeStyle = '#7a4a22'; c.lineWidth = 22; c.lineCap = 'round'; c.beginPath(); c.moveTo(0, 60); c.lineTo(60, -330); c.stroke();
  c.translate(110, -470); c.rotate(0.08);
  c.fillStyle = '#e9c98f'; c.strokeStyle = '#7a4a22'; c.lineWidth = 14; rr(c, -230, -120, 460, 240, 18); c.fill(); c.stroke();
  c.scale(flip, 1);
  text(c, label, 0, 4, { w: 900, s: 84, fill: '#b91c1c', ls: 2 });
  c.restore();
}
function drawEmote(c, type, x, y, u, t) {
  if (u <= 0) return;
  c.save(); c.translate(x, y); const s = E.outBack(clamp(u * 3), 2.4); c.scale(s, s);
  if (type === '!' || type === '?') {
    c.fillStyle = '#fff'; c.strokeStyle = '#111'; c.lineWidth = 5;
    c.beginPath(); c.ellipse(0, 0, 46, 54, 0, 0, 7); c.fill(); c.stroke();
    c.beginPath(); c.moveTo(-10, 46); c.lineTo(-26, 76); c.lineTo(8, 50); c.fill();
    text(c, type, 0, 4, { w: 900, s: 74, fill: type === '!' ? '#e11d48' : '#2563eb' });
  } else if (type === 'sparkle') {
    for (let k = 0; k < 3; k++) {
      const a = t * 3 + k * 2.1, r = 16 + 8 * Math.sin(t * 8 + k);
      c.fillStyle = '#fde047'; star(c, Math.cos(a) * 40, Math.sin(a) * 30, r, 4, 0.3); c.fill();
    }
  } else if (type === 'sweat') {
    c.fillStyle = '#7dd3fc'; c.strokeStyle = '#0c4a6e'; c.lineWidth = 3;
    const dy = (t * 60) % 40;
    c.beginPath(); c.moveTo(0, -24 + dy); c.quadraticCurveTo(18, 4 + dy, 0, 14 + dy); c.quadraticCurveTo(-18, 4 + dy, 0, -24 + dy); c.fill(); c.stroke();
  }
  c.restore();
}
function drawHost(c, st, t) {
  if (!st || st.alpha <= 0) return;
  const R = RIG[st.pose], s = st.s, flip = st.flip || 1, air = st.air || 0;
  c.save(); c.globalAlpha = 0.32 * st.alpha; c.fillStyle = '#000';
  c.beginPath(); c.ellipse(st.x, st.ground, 165 * s * (1 - 0.3 * clamp(air / 150)), 26 * s, 0, 0, 7); c.fill(); c.restore();
  c.save(); c.globalAlpha = st.alpha;
  c.translate(st.x, st.ground - air); c.rotate(st.lean || 0);
  c.scale(flip * s * (st.sx || 1), s * (st.sy || 1)); c.translate(-512, -1522);
  const ox = R.x0 - PAD, oy = R.y0 - PAD;
  c.drawImage(R.body, ox, oy);
  if (st.badge) drawBadge(c, R.badge, st.badge);
  c.save(); c.translate(R.pivot[0], R.pivot[1] + (st.headDy || 0)); c.rotate(st.head || 0); c.translate(-R.pivot[0], -R.pivot[1]);
  c.drawImage(R.headImg, ox, oy);
  drawMustache(c, R.mouth, st.mustache || 0);
  c.restore();
  if (st.sign) holdSign(c, R, flip, st.sign, st.signLabel || 'FOR SALE');
  c.restore();
  if (st.emote) {
    const hy = st.ground - air - 1500 * s * (st.sy || 1);
    drawEmote(c, st.emote, st.x + 170 * s * flip, hy - 10, st.emoteU, t);
  }
}
function talk(t) { const i = Math.floor(t * FPS); return TL.voiceEnv[Math.max(0, Math.min(TL.voiceEnv.length - 1, i))] || 0; }

// ------------------------------------------------------------------ scenery helpers
function cloud(c, x, y, w, col) {
  c.fillStyle = col; c.beginPath();
  for (const [dx, dy, r] of [[-0.35, 0.05, 0.22], [-0.12, -0.12, 0.28], [0.15, -0.06, 0.25], [0.36, 0.06, 0.2], [0, 0.1, 0.25]]) { c.moveTo(x + dx * w + r * w, y + dy * w); c.arc(x + dx * w, y + dy * w, r * w, 0, 7); }
  c.fill();
}
const EIFFEL = [[0.19, 0], [0.135, 0.16], [0.152, 0.165], [0.152, 0.192], [0.118, 0.192], [0.075, 0.36], [0.09, 0.365], [0.09, 0.388], [0.068, 0.388],
  [0.022, 0.8], [0.032, 0.805], [0.032, 0.832], [0.018, 0.832], [0.012, 0.9], [0.007, 0.93], [0.002, 1.0]];
function eiffelPath(c, x, base, h) {
  c.beginPath();
  c.moveTo(x - 0.19 * h, base);
  for (const [w, y] of EIFFEL) c.lineTo(x - w * h, base - y * h);
  for (let i = EIFFEL.length - 1; i >= 0; i--) { const [w, y] = EIFFEL[i]; c.lineTo(x + w * h, base - y * h); }
  c.lineTo(x + 0.115 * h, base);
  c.bezierCurveTo(x + 0.1 * h, base - 0.08 * h, x + 0.04 * h, base - 0.11 * h, x, base - 0.112 * h);
  c.bezierCurveTo(x - 0.04 * h, base - 0.11 * h, x - 0.1 * h, base - 0.08 * h, x - 0.115 * h, base);
  c.closePath();
}
function eiffel(c, x, base, h, fill, lattice, lights, t) {
  c.save(); eiffelPath(c, x, base, h); c.fillStyle = fill; c.fill(); c.clip();
  c.strokeStyle = lattice; c.lineWidth = Math.max(1, h * 0.0025);
  const step = h * 0.022;
  c.beginPath();
  for (let k = -60; k < 60; k++) { c.moveTo(x - 0.2 * h + k * step, base); c.lineTo(x - 0.2 * h + k * step + h, base - h); c.moveTo(x + 0.2 * h - k * step, base); c.lineTo(x + 0.2 * h - k * step - h, base - h); }
  c.stroke();
  c.fillStyle = lattice;
  for (const [y0, y1] of [[0.165, 0.192], [0.365, 0.388], [0.805, 0.832]]) c.fillRect(x - 0.2 * h, base - y1 * h, 0.4 * h, (y1 - y0) * h * 0.5);
  c.restore();
  if (lights) {
    for (let k = 0; k < 26; k++) {
      const yy = [0.18, 0.375, 0.82][k % 3], w = [0.14, 0.085, 0.028][k % 3];
      const xx = x + (hash(k) - 0.5) * 2 * w * h, y = base - yy * h + (hash(k + 9) - 0.5) * 8;
      const tw = 0.5 + 0.5 * Math.sin(t * 6 + k * 1.7);
      glow(c, xx, y, 14, '255,214,120', 0.7 * tw * lights);
    }
  }
}
function buildingsLayer(w, h, baseY, seed, col, litProb) {
  const cv2 = mk(w, h), c = cv2.getContext('2d'), R = rng(seed);
  let x = -20;
  while (x < w + 20) {
    const bw = 140 + R() * 130, bh = 200 + R() * 170, top = baseY - bh;
    c.fillStyle = col.wall; c.fillRect(x, top, bw, bh + 10);
    c.fillStyle = col.roof; c.beginPath(); c.moveTo(x - 8, top); c.lineTo(x + 16, top - 62); c.lineTo(x + bw - 16, top - 62); c.lineTo(x + bw + 8, top); c.closePath(); c.fill();
    for (let k = 0; k < 2; k++) { const cx = x + 30 + R() * (bw - 60); c.fillRect(cx, top - 95, 16, 40); }
    for (let dx = 28; dx < bw - 30; dx += 46) { c.fillStyle = R() < litProb ? col.lit : col.win; c.fillRect(x + dx, top - 48, 18, 24); }
    for (let wy = top + 24; wy < baseY - 60; wy += 58) {
      for (let dx = 18; dx < bw - 26; dx += 42) { c.fillStyle = R() < litProb ? col.lit : col.win; c.fillRect(x + dx, wy, 20, 34); }
      c.fillStyle = col.line; c.fillRect(x + 6, wy + 38, bw - 12, 4);
    }
    c.fillStyle = col.line; c.fillRect(x, top, 4, bh); x += bw + 4;
  }
  return cv2;
}
function streetLamp(c, x, base, h, t, on = 1) {
  c.fillStyle = '#1b1222'; c.fillRect(x - 6, base - h, 12, h); c.fillRect(x - 18, base - 14, 36, 14);
  c.fillRect(x - 26, base - h - 6, 52, 8);
  c.fillStyle = on ? '#ffe2a0' : '#556'; rr(c, x - 18, base - h - 58, 36, 52, 6); c.fill();
  c.fillStyle = '#1b1222'; c.beginPath(); c.moveTo(x - 26, base - h - 58); c.lineTo(x, base - h - 82); c.lineTo(x + 26, base - h - 58); c.fill();
  if (on) { const f = 0.85 + 0.15 * Math.sin(t * 13 + x); glow(c, x, base - h - 32, 230, '255,200,120', 0.45 * f); glow(c, x, base + 10, 200, '255,190,110', 0.18 * f); }
}
function birds(c, t, seed, n, col, y0) {
  const R = rng(seed);
  c.strokeStyle = col; c.lineWidth = 3; c.lineCap = 'round';
  for (let k = 0; k < n; k++) {
    const sp = 60 + R() * 50, x = W + 100 - ((t * sp + R() * 900) % (W + 300)), y = y0 + R() * 220 + Math.sin(t * 1.5 + k) * 10;
    const f = Math.sin(t * 10 + k * 2) * 10, s = 0.7 + R() * 0.6;
    c.beginPath(); c.moveTo(x - 16 * s, y - f * s); c.quadraticCurveTo(x - 6 * s, y - 4 * s, x, y); c.quadraticCurveTo(x + 6 * s, y - 4 * s, x + 16 * s, y - f * s); c.stroke();
  }
}
function personSil(c, x, base, s, col, hat) { // simple 1920s gentleman silhouette (seated or standing torso)
  c.save(); c.translate(x, base); c.scale(s, s); c.fillStyle = col;
  c.beginPath(); c.moveTo(-60, 0); c.quadraticCurveTo(-62, -120, -30, -140); c.lineTo(30, -140); c.quadraticCurveTo(62, -120, 60, 0); c.fill();
  c.beginPath(); c.arc(0, -175, 36, 0, 7); c.fill();
  if (hat === 'top') { c.fillRect(-30, -260, 60, 70); c.fillRect(-48, -198, 96, 12); }
  else { c.beginPath(); c.arc(0, -205, 34, Math.PI, 0); c.fill(); c.fillRect(-50, -206, 100, 10); }
  c.restore();
}


// ================================================================== Mary Celeste: flat illustration shots with hard cuts
let SHOTS;
const PC = {
  sky1: '#5f97c4', sky2: '#d7e9f2', cloud1: '#ffffff', cloud2: '#c3d8e4', sea1: '#2f8fae', sea2: '#25789a', sea3: '#1d6383', sea4: '#174f6b', foam: '#e6f4f8',
  wood1: '#9a6a45', wood2: '#865a39', wood3: '#6e4a2f', woodHi: '#b07c52', sail: '#e8dfc8', sailSh: '#cfc4a8', hull: '#2a211d', cream: '#efe6d2',
  lamp: '#ffc94a', red: '#e0473c', ink: '#1d2a33', white: '#ffffff', yellow: '#ffd23f',
};
function fillPoly(c, pts, col) { c.fillStyle = col; c.beginPath(); pts.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); c.closePath(); c.fill(); }
function waveBand(c, y, amp, len, speed, t, col, ph, foam) {
  c.fillStyle = col; c.beginPath(); c.moveTo(-10, H + 10);
  for (let x = -10; x <= W + 10; x += 18) c.lineTo(x, y + Math.sin(x / len * 6.283 + t * speed + ph) * amp + Math.sin(x / (len * 0.43) + t * speed * 1.7 + ph * 2) * amp * 0.35);
  c.lineTo(W + 10, H + 10); c.closePath(); c.fill();
  if (foam) {
    c.strokeStyle = foam; c.lineWidth = 3; c.lineCap = 'round';
    for (let x = 30; x < W; x += 170) {
      const xx = (x + t * speed * 18 + ph * 50) % (W + 100) - 50, yy = y + Math.sin(xx / len * 6.283 + t * speed + ph) * amp;
      c.beginPath(); c.moveTo(xx - 30, yy + 4); c.quadraticCurveTo(xx, yy - 6, xx + 34, yy + 4); c.stroke();
    }
  }
}
function seaLayers(c, y0, t, cols, amp = 14) {
  cols.forEach((col, k) => waveBand(c, y0 + k * (k + 1) * 26, amp * (1 + k * 0.5), 260 + k * 120, 0.9 + k * 0.35, t, col, k * 1.7, PC.foam + '88'));
}
function flatCloud(c, x, y, w, col) {
  c.fillStyle = col; c.beginPath(); c.roundRect(x - w / 2, y - w * 0.08, w, w * 0.16, w * 0.08); c.fill();
  c.beginPath(); c.arc(x - w * 0.12, y - w * 0.08, w * 0.13, 0, 7); c.arc(x + w * 0.1, y - w * 0.12, w * 0.16, 0, 7); c.fill();
}
function fogBands(c, t, y0, y1, n, alpha) {
  for (let k = 0; k < n; k++) {
    const y = lerp(y0, y1, k / Math.max(1, n - 1)), w = 600 + hash(k) * 500, x = ((k * 377 + t * (25 + k * 9)) % (W + w)) - w / 2;
    c.fillStyle = `rgba(205,215,220,${alpha})`; c.beginPath(); c.roundRect(x - w / 2, y - 30, w, 60, 30); c.fill();
  }
}
function bokeh(c, t, seed, n, rgb, a) {
  const R = rng(seed);
  for (let k = 0; k < n; k++) {
    const x = R() * W, y = R() * H * 0.7, r = 20 + R() * 50, tw = 0.6 + 0.4 * Math.sin(t * 0.8 + k);
    glow(c, x + Math.sin(t * 0.2 + k) * 10, y, r, rgb, a * tw);
  }
}
function squareSail(c, cx, yT, yB, wT, wB, bulge, torn, t, k) {
  const fl = Math.sin(t * 3 + k) * 6;
  c.fillStyle = PC.sail; c.beginPath();
  c.moveTo(cx - wT / 2, yT); c.lineTo(cx + wT / 2, yT);
  c.quadraticCurveTo(cx + wB / 2 + bulge * 0.3, (yT + yB) / 2, cx + wB / 2, yB);
  if (torn) { for (let i = 0; i <= 8; i++) { const x = cx + wB / 2 - i * wB / 8; c.lineTo(x, yB - (i % 2 ? 26 + fl : 0) - (yB - yT) * 0.25); } }
  else c.quadraticCurveTo(cx, yB + bulge + fl, cx - wB / 2, yB);
  c.quadraticCurveTo(cx - wB / 2 - bulge * 0.3, (yT + yB) / 2, cx - wT / 2, yT); c.closePath(); c.fill();
  c.fillStyle = PC.sailSh; c.beginPath(); c.moveTo(cx + wT * 0.15, yT); c.lineTo(cx + wT / 2, yT); c.quadraticCurveTo(cx + wB / 2 + bulge * 0.3, (yT + yB) / 2, cx + wB / 2, yB); c.lineTo(cx + wB * 0.2, yB); c.closePath(); c.fill();
}
function flatShip(c, x, y, s, rot, t, torn, alpha = 1) {
  c.save(); c.globalAlpha *= alpha; c.translate(x, y); c.rotate(rot); c.scale(s, s);
  c.strokeStyle = '#3b2a20'; c.lineWidth = 3;
  c.beginPath(); c.moveTo(110, -420); c.lineTo(340, -95); c.moveTo(110, -420); c.lineTo(-230, -30); c.moveTo(-60, -400); c.lineTo(-230, -30); c.moveTo(-60, -400); c.lineTo(110, -420); c.stroke();
  c.fillStyle = '#3b2a20'; c.fillRect(106, -430, 9, 400); c.fillRect(-65, -405, 9, 375);
  c.lineWidth = 7; c.beginPath(); c.moveTo(240, -45); c.lineTo(345, -95); c.stroke();
  // fore square sails
  for (const [yy, ww] of [[-385, 120], [-300, 150], [-210, 175], [-120, 195]]) { c.fillStyle = '#3b2a20'; c.fillRect(110 - ww / 2, yy - 4, ww, 7); }
  if (!torn) squareSail(c, 110, -385, -305, 118, 148, 18, false, t, 1);
  squareSail(c, 110, -300, -215, 148, 172, 22, torn, t, 2);
  if (!torn) squareSail(c, 110, -210, -125, 172, 192, 22, false, t, 3);
  // main gaff sail and jib
  fillPoly(c, [[-56, -360], [-56, -70], [-215, -78], [-196, -330]], torn ? PC.sailSh : PC.sail);
  if (torn) fillPoly(c, [[-56, -360], [-56, -220], [-140, -230], [-150, -300]], PC.sail);
  fillPoly(c, [[112, -380], [336, -98], [150, -70]], PC.sail);
  if (torn) { c.strokeStyle = PC.sail; c.lineWidth = 6; c.beginPath(); c.moveTo(250, -150); c.quadraticCurveTo(290 + Math.sin(t * 6) * 20, -120, 320 + Math.sin(t * 7) * 30, -60); c.stroke(); }
  // hull
  c.fillStyle = PC.hull; c.beginPath(); c.moveTo(-235, -30); c.lineTo(205, -30); c.quadraticCurveTo(252, -30, 262, -54); c.lineTo(232, 22); c.quadraticCurveTo(200, 54, 150, 58); c.lineTo(-180, 58); c.quadraticCurveTo(-226, 52, -238, 10); c.closePath(); c.fill();
  c.fillStyle = '#d9cfb8'; c.fillRect(-228, -14, 452, 8);
  c.restore();
}
function lantern(c, x, y, s, swing, t, on = 1) {
  c.save(); c.translate(x, y); c.rotate(swing); c.scale(s, s);
  c.strokeStyle = '#1a1410'; c.lineWidth = 4; c.beginPath(); c.moveTo(0, -60); c.lineTo(0, 0); c.stroke();
  if (on) { const f = 0.85 + 0.15 * Math.sin(t * 17) * Math.sin(t * 5.3); c.globalCompositeOperation = 'lighter'; glow(c, 0, 50, 260, '255,190,90', 0.38 * f * on); c.globalCompositeOperation = 'source-over'; }
  fillPoly(c, [[-26, 0], [26, 0], [34, 18], [-34, 18]], '#2b2320');
  c.fillStyle = on ? PC.lamp : '#6b6250'; c.beginPath(); c.roundRect(-24, 18, 48, 62, 8); c.fill();
  c.fillStyle = '#2b2320'; c.fillRect(-26, 18, 6, 62); c.fillRect(20, 18, 6, 62); c.fillRect(-30, 80, 60, 12);
  c.fillStyle = 'rgba(255,255,255,0.6)'; c.fillRect(-12, 26, 6, 40);
  c.restore();
}
function barrel(c, x, y, w, h, shade) {
  c.fillStyle = mixHex('#7a4a2a', '#2a1a10', shade); c.beginPath(); c.roundRect(x - w / 2, y - h, w, h, w * 0.18); c.fill();
  c.fillStyle = mixHex('#8f5a34', '#33200f', shade); c.beginPath(); c.ellipse(x, y - h, w / 2, w * 0.14, 0, 0, 7); c.fill();
  c.fillStyle = mixHex('#3a3a3a', '#151515', shade); c.fillRect(x - w / 2, y - h * 0.78, w, h * 0.06); c.fillRect(x - w / 2, y - h * 0.28, w, h * 0.06);
}
function shipWheel(c, x, y, r, rot) {
  c.save(); c.translate(x, y); c.rotate(rot); c.strokeStyle = '#6b4329'; c.lineCap = 'round';
  c.lineWidth = r * 0.12; c.beginPath(); c.arc(0, 0, r * 0.75, 0, 7); c.stroke();
  for (let k = 0; k < 8; k++) { c.rotate(Math.PI / 4); c.lineWidth = r * 0.08; c.beginPath(); c.moveTo(0, 0); c.lineTo(0, -r); c.stroke(); c.lineWidth = r * 0.14; c.beginPath(); c.moveTo(0, -r * 0.9); c.lineTo(0, -r * 1.12); c.stroke(); }
  c.fillStyle = '#8a5a3a'; c.beginPath(); c.arc(0, 0, r * 0.16, 0, 7); c.fill();
  c.restore();
}

// ----- labels in the style of the references: header text, pills, callouts, speech bubbles
function header(c, str, t, t0, y = 260, size = 70) {
  if (t < t0) return;
  const u = prog(t, t0, t0 + 0.25);
  c.save(); c.globalAlpha = u; c.translate(0, -20 * (1 - E.outCubic(u)));
  text(c, str, 540, y, { w: 900, s: size, fill: '#fff', ls: 3, stroke: 'rgba(0,0,0,0.55)', sw: 10, shadow: 'rgba(0,0,0,0.4)', blur: 14 });
  c.restore();
}
function tagPill(c, str, x, y, t, t0, style = 'red', size = 26) {
  if (t < t0) return;
  const u = E.outBack(prog(t, t0, t0 + 0.28), 2);
  const o = { w: 900, s: size, ls: 2 }, w = measure(c, str, o) + size * 1.5, h = size * 1.65;
  c.save(); c.translate(x, y); c.scale(u, u);
  if (style === 'red') { c.fillStyle = PC.red; rr(c, -w / 2, -h / 2, w, h, h / 2); c.fill(); text(c, str, 0, 1, { ...o, fill: '#fff' }); }
  else if (style === 'yellow') { c.fillStyle = PC.yellow; rr(c, -w / 2, -h / 2, w, h, h / 2); c.fill(); text(c, str, 0, 1, { ...o, fill: '#1b1b1b' }); }
  else { c.fillStyle = 'rgba(15,25,35,0.6)'; rr(c, -w / 2, -h / 2, w, h, h / 2); c.fill(); c.strokeStyle = '#fff'; c.lineWidth = 3; c.stroke(); text(c, str, 0, 1, { ...o, fill: '#fff' }); }
  c.restore();
}
function callout(c, str, px, py, lx, ly, t, t0, style = 'red', size = 26) {
  if (t < t0) return;
  const u = E.outCubic(prog(t, t0, t0 + 0.2));
  c.save(); c.strokeStyle = style === 'red' ? PC.red : style === 'yellow' ? PC.yellow : '#fff'; c.lineWidth = 4;
  c.beginPath(); c.moveTo(px, py); c.lineTo(lerp(px, lx, u), lerp(py, ly, u)); c.stroke();
  c.fillStyle = c.strokeStyle; c.beginPath(); c.arc(px, py, 8, 0, 7); c.fill(); c.restore();
  tagPill(c, str, lx, ly, t, t0 + 0.12, style, size);
}
function bubble(c, str, x, y, t, t0, tailX = -40) {
  if (t < t0) return;
  const u = E.outBack(prog(t, t0, t0 + 0.25), 2.2);
  const o = { w: 900, s: 34, ls: 1 }, w = measure(c, str, o) + 56, h = 76;
  c.save(); c.translate(x, y); c.scale(u, u);
  c.fillStyle = '#fff'; c.strokeStyle = '#111'; c.lineWidth = 5;
  c.beginPath(); c.roundRect(-w / 2, -h / 2, w, h, 16); c.fill(); c.stroke();
  c.beginPath(); c.moveTo(tailX - 14, h / 2 - 3); c.lineTo(tailX - 6, h / 2 + 30); c.lineTo(tailX + 16, h / 2 - 3); c.fill(); c.stroke();
  c.fillRect(tailX - 12, h / 2 - 6, 26, 6);
  text(c, str, 0, 2, { ...o, fill: '#111' });
  c.restore();
}


// ================================================================== Köpenick: flat people, animals and places (1906)
const KC = {
  skin: '#f2cfae', skinSh: '#e0b48f', prussian: '#24345e', prussianSh: '#1b2747', red: '#c8312b', gold: '#e2b437', brass: '#c99a2e',
  black: '#1d1d22', grey: '#6b6f78', brown: '#7a4a2a', cream: '#f3ead4', brick: '#b5533c', brickSh: '#8f3d2b',
};
// ----- people (front view, flat). o: coat, pants, hat, mustache, beard, glasses, belly, pose, walk, talk, face, facing, apron, chain, epaulettes, medals, sword, rifle, dress, hairCol
function arm(c, sx, sy, ang, col, len = 150) {
  c.save(); c.translate(sx, sy); c.rotate(ang);
  c.fillStyle = col; c.beginPath(); c.roundRect(-17, 0, 34, len, 17); c.fill();
  c.fillStyle = KC.skin; c.beginPath(); c.arc(0, len, 17, 0, 7); c.fill();
  c.restore();
}
function hat(c, type, o) {
  if (type === 'pickel') {
    c.fillStyle = KC.black; c.beginPath(); c.ellipse(0, -452, 72, 52, 0, Math.PI, 0); c.fill(); c.fillRect(-76, -456, 152, 14);
    c.fillStyle = KC.brass; c.beginPath(); c.moveTo(-9, -500); c.lineTo(0, -545); c.lineTo(9, -500); c.fill(); c.fillRect(-12, -504, 24, 8);
    c.beginPath(); c.arc(0, -470, 15, 0, 7); c.fill();
    if (o.plume) { c.fillStyle = '#f4f4f4'; c.beginPath(); c.ellipse(0, -560, 18, 30, 0, 0, 7); c.fill(); }
  } else if (type === 'officer') {
    c.fillStyle = KC.prussian; c.beginPath(); c.roundRect(-76, -500, 152, 46, 18); c.fill();
    c.fillStyle = KC.red; c.fillRect(-70, -470, 140, 14);
    c.fillStyle = KC.black; c.beginPath(); c.ellipse(0, -452, 64, 14, 0, 0, Math.PI); c.fill();
    c.fillStyle = KC.gold; c.beginPath(); c.arc(0, -478, 8, 0, 7); c.fill();
  } else if (type === 'top') {
    c.fillStyle = KC.black; c.fillRect(-48, -560, 96, 110); c.fillRect(-76, -458, 152, 14);
  } else if (type === 'bowler') {
    c.fillStyle = '#2b2b30'; c.beginPath(); c.arc(0, -458, 60, Math.PI, 0); c.fill(); c.fillRect(-80, -462, 160, 12);
  } else if (type === 'cap') {
    c.fillStyle = o.capCol || '#5b5a52'; c.beginPath(); c.ellipse(0, -455, 74, 40, 0, Math.PI, 0); c.fill(); c.beginPath(); c.ellipse(30, -452, 60, 12, 0.1, 0, 7); c.fill();
  } else if (type === 'lady') {
    c.fillStyle = o.hatCol || '#7b3f61'; c.beginPath(); c.ellipse(0, -455, 120, 22, 0, 0, 7); c.fill(); c.beginPath(); c.ellipse(0, -478, 60, 36, 0, Math.PI, 0); c.fill();
    c.fillStyle = '#f0c3d4'; c.beginPath(); c.arc(40, -486, 14, 0, 7); c.fill();
  } else if (type === 'bald') {
    c.fillStyle = o.hairCol || '#cfcfcf'; c.beginPath(); c.ellipse(-60, -410, 14, 30, 0, 0, 7); c.ellipse(60, -410, 14, 30, 0, 0, 7); c.fill();
  } else {
    c.fillStyle = o.hairCol || '#4a3628'; c.beginPath(); c.ellipse(0, -448, 66, 34, 0, Math.PI, 0); c.fill();
  }
}
function face(c, o, t) {
  const blink = ((t * 0.7 + (o.seed || 0)) % 3.1) < 0.12 ? 0.12 : 1;
  const shock = o.face === 'shock', happy = o.face === 'happy', angry = o.face === 'angry';
  c.fillStyle = '#1d1d22';
  for (const sx of [-24, 24]) { c.beginPath(); c.ellipse(sx, -415, shock ? 10 : 8, (shock ? 11 : 9) * blink, 0, 0, 7); c.fill(); }
  c.strokeStyle = '#1d1d22'; c.lineWidth = 5; c.lineCap = 'round';
  c.beginPath(); c.moveTo(-36, angry ? -438 : shock ? -446 : -437); c.lineTo(-12, angry ? -430 : shock ? -444 : -437);
  c.moveTo(36, angry ? -438 : shock ? -446 : -437); c.lineTo(12, angry ? -430 : shock ? -444 : -437); c.stroke();
  if (o.glasses) { c.lineWidth = 4; c.beginPath(); c.arc(-24, -415, 17, 0, 7); c.moveTo(41, -415); c.arc(24, -415, 17, 0, 7); c.moveTo(-7, -415); c.lineTo(7, -415); c.stroke(); }
  const talkO = o.talk ? Math.abs(Math.sin(t * 13)) * o.talk : 0;
  if (shock) { c.fillStyle = '#5a1d1d'; c.beginPath(); c.ellipse(0, -372, 12, 16, 0, 0, 7); c.fill(); }
  else if (talkO > 0.05) { c.fillStyle = '#5a1d1d'; c.beginPath(); c.ellipse(0, -374, 14, 4 + 12 * talkO, 0, 0, 7); c.fill(); }
  else { c.beginPath(); if (happy) c.arc(0, -385, 18, 0.2, Math.PI - 0.2); else { c.moveTo(-14, -374); c.lineTo(14, -374); } c.stroke(); }
  if (o.mustache === 'kaiser') {
    c.fillStyle = '#3a2a1e'; c.beginPath(); c.moveTo(0, -392);
    c.bezierCurveTo(-30, -400, -55, -390, -66, -420); c.bezierCurveTo(-60, -392, -30, -380, 0, -384);
    c.bezierCurveTo(30, -380, 60, -392, 66, -420); c.bezierCurveTo(55, -390, 30, -400, 0, -392); c.fill();
  } else if (o.mustache) {
    c.fillStyle = o.mustache === true ? '#5a4030' : o.mustache; c.beginPath(); c.ellipse(-20, -390, 26, 11, 0.15, 0, 7); c.ellipse(20, -390, 26, 11, -0.15, 0, 7); c.fill();
  }
  if (o.beard) { c.fillStyle = o.beard; c.beginPath(); c.moveTo(-50, -400); c.quadraticCurveTo(-46, -330, 0, -322); c.quadraticCurveTo(46, -330, 50, -400); c.quadraticCurveTo(0, -368, -50, -400); c.fill(); }
  c.fillStyle = KC.skinSh; c.beginPath(); c.ellipse(0, -398, 7, 5, 0, 0, 7); c.fill();
}
function person(c, x, ground, s, o, t) {
  if (o.alpha === 0) return;
  c.save(); c.globalAlpha *= o.alpha ?? 1;
  c.fillStyle = 'rgba(0,0,0,0.18)'; c.beginPath(); c.ellipse(x, ground, 90 * s, 14 * s, 0, 0, 7); c.fill();
  c.translate(x, ground); c.scale(s * (o.facing || 1), s);
  const ph = o.walk ?? null, leg = ph !== null ? Math.sin(ph) * 0.38 : 0, bob = ph !== null ? -Math.abs(Math.cos(ph)) * 10 : 0;
  c.translate(0, bob + (o.jump || 0));
  const coat = o.coat || '#55606e', pants = o.pants || '#2e3138', bw = 150 + (o.belly || 0) * 70;
  if (o.dress) { c.fillStyle = o.dress; c.beginPath(); c.moveTo(-90, 0); c.lineTo(90, 0); c.lineTo(48, -200); c.lineTo(-48, -200); c.closePath(); c.fill(); }
  else for (const sd of [-1, 1]) {
    c.save(); c.translate(sd * 26, -175); c.rotate(sd * leg);
    c.fillStyle = pants; c.beginPath(); c.roundRect(-17, 0, 34, 168, 12); c.fill();
    c.fillStyle = '#18181c'; c.beginPath(); c.ellipse(6, 170, 26, 12, 0, 0, 7); c.fill();
    c.restore();
  }
  // arms behind the body when hanging
  const pose = o.pose || 'stand';
  const swing = ph !== null ? Math.sin(ph) * 0.45 : 0;
  const armAng = {
    stand: [-0.1, 0.1], walk: [swing, -swing], salute: [0.1, 2.72], point: [0.1, -1.5], up: [-2.7, 2.7], hammer: [0.25, 2.2 + Math.sin(t * 16) * 0.5],
    hold: [0.1, 0.9], shrug: [-0.9, 0.9], wave: [0.1, 2.6 + Math.sin(t * 10) * 0.3], carry: [0.6, -0.6],
  }[pose];
  const shY = -322, shX = bw / 2 - 10;
  c.fillStyle = coat; c.beginPath(); c.roundRect(-bw / 2, -345, bw, 190, [44, 44, 18, 18]); c.fill();
  if (o.long) { c.beginPath(); c.moveTo(-bw / 2, -170); c.lineTo(bw / 2, -170); c.lineTo(bw / 2 + 10, -70); c.lineTo(-bw / 2 - 10, -70); c.closePath(); c.fill(); }
  if (o.apron) { c.fillStyle = o.apron; c.beginPath(); c.roundRect(-55, -300, 110, 230, 14); c.fill(); }
  if (o.trim) { c.fillStyle = KC.red; c.fillRect(-26, -345, 52, 18); }
  if (o.buttons) { c.fillStyle = KC.gold; for (let k = 0; k < 4; k++) { c.beginPath(); c.arc(0, -305 + k * 36, 6, 0, 7); c.fill(); } }
  if (o.belt) { c.fillStyle = '#1b1b1b'; c.fillRect(-bw / 2, -195, bw, 16); c.fillStyle = KC.gold; c.fillRect(-12, -197, 24, 20); }
  if (o.chain) { c.strokeStyle = KC.gold; c.lineWidth = 6; c.beginPath(); c.arc(0, -330, 58, 0.25, Math.PI - 0.25); c.stroke(); c.fillStyle = KC.gold; c.beginPath(); c.arc(0, -268, 14, 0, 7); c.fill(); }
  if (o.medals) { for (let k = 0; k < 3; k++) { c.fillStyle = [KC.gold, '#d0d4da', KC.red][k]; c.beginPath(); c.arc(-48 + k * 22, -285, 9, 0, 7); c.fill(); } }
  if (o.epaulettes) { c.fillStyle = KC.gold; c.beginPath(); c.ellipse(-bw / 2 + 12, -340, 30, 12, 0, 0, 7); c.ellipse(bw / 2 - 12, -340, 30, 12, 0, 0, 7); c.fill(); }
  if (o.sword) { c.strokeStyle = '#c9ced6'; c.lineWidth = 7; c.beginPath(); c.moveTo(-bw / 2 + 10, -190); c.lineTo(-bw / 2 - 20, -20); c.stroke(); c.fillStyle = KC.gold; c.fillRect(-bw / 2 - 2, -205, 22, 12); }
  arm(c, -shX, shY, armAng[0], coat);
  arm(c, shX, shY, armAng[1], coat);
  if (o.rifle) { c.save(); c.translate(-shX - 10, -200); c.rotate(-0.25); c.fillStyle = '#4a3020'; c.fillRect(-7, -260, 14, 280); c.fillStyle = '#55585f'; c.fillRect(-4, -300, 8, 60); c.restore(); }
  if (o.box) { c.fillStyle = '#4a4d55'; c.beginPath(); c.roundRect(40, -270, 120, 90, 10); c.fill(); c.fillStyle = KC.gold; c.fillRect(90, -240, 20, 20); }
  if (o.paper) { c.save(); c.translate(shX + 20, shY - 170); c.rotate(-0.2); c.fillStyle = '#f2eee2'; c.fillRect(-60, -80, 120, 150); c.fillStyle = '#333'; c.fillRect(-48, -66, 96, 14); for (let k = 0; k < 5; k++) c.fillRect(-48, -40 + k * 18, 96, 5); c.restore(); }
  if (pose === 'hammer') { const an = armAng[1], hx = shX - Math.sin(an) * 150, hy = shY + Math.cos(an) * 150; c.save(); c.translate(hx, hy); c.rotate(an + Math.PI / 2); c.fillStyle = '#7a4a2a'; c.fillRect(-6, -10, 80, 12); c.fillStyle = '#55585f'; c.fillRect(70, -26, 22, 44); c.restore(); }
  if (o.shoe) { c.fillStyle = '#3b2418'; c.beginPath(); c.ellipse(-shX + 30, shY + 160, 50, 22, -0.2, 0, 7); c.fill(); }
  // head
  c.fillStyle = KC.skin; c.fillRect(-16, -360, 32, 30);
  c.beginPath(); c.arc(0, -405, 64, 0, 7); c.fill();
  c.beginPath(); c.arc(-64, -405, 12, 0, 7); c.arc(64, -405, 12, 0, 7); c.fill();
  face(c, o, t);
  hat(c, o.hat || 'hair', o);
  c.restore();
}
// ----- animals
function horse(c, x, ground, s, t, facing = 1, carriage = true) {
  c.save(); c.translate(x, ground); c.scale(s * facing, s);
  const tr = t * 11;
  c.fillStyle = 'rgba(0,0,0,0.18)'; c.beginPath(); c.ellipse(-120, 0, 330, 18, 0, 0, 7); c.fill();
  if (carriage) {
    c.strokeStyle = '#3a2a1e'; c.lineWidth = 8; c.beginPath(); c.moveTo(-60, -150); c.lineTo(-210, -150); c.stroke();
    c.fillStyle = '#1f2a2e'; c.beginPath(); c.roundRect(-470, -330, 260, 200, 26); c.fill();
    c.fillStyle = '#f5d98a'; c.beginPath(); c.roundRect(-430, -300, 80, 80, 10); c.fill(); c.beginPath(); c.roundRect(-330, -300, 80, 80, 10); c.fill();
    c.fillStyle = '#c99a2e'; c.fillRect(-470, -160, 260, 10);
    for (const wx of [-420, -260]) { c.save(); c.translate(wx, -60); c.rotate(-tr * 0.5); c.strokeStyle = '#2a1d14'; c.lineWidth = 10; c.beginPath(); c.arc(0, 0, 58, 0, 7); c.stroke(); c.lineWidth = 5; for (let k = 0; k < 6; k++) { c.rotate(Math.PI / 3); c.beginPath(); c.moveTo(0, 0); c.lineTo(0, 56); c.stroke(); } c.restore(); }
    person(c, -330, -330, 0.38, { coat: '#2f3340', hat: 'top', mustache: true, pose: 'hold', seed: 3 }, t);
  }
  for (const [lx, ph] of [[-110, 0], [-80, Math.PI], [70, Math.PI], [100, 0]]) {
    c.save(); c.translate(lx, -110); c.rotate(Math.sin(tr + ph) * 0.45); c.fillStyle = '#6b3e22'; c.fillRect(-9, 0, 18, 104); c.fillStyle = '#2a1a10'; c.fillRect(-11, 98, 22, 12); c.restore();
  }
  c.fillStyle = '#8a5230'; c.beginPath(); c.ellipse(0, -150, 140, 62, 0, 0, 7); c.fill();
  c.beginPath(); c.moveTo(80, -190); c.lineTo(150, -290); c.lineTo(190, -270); c.lineTo(130, -150); c.closePath(); c.fill();
  c.beginPath(); c.ellipse(200, -270, 56, 26, 0.5, 0, 7); c.fill();
  c.fillStyle = '#3a2214'; c.beginPath(); c.moveTo(90, -200); c.lineTo(150, -300); c.lineTo(160, -285); c.lineTo(110, -180); c.fill();
  c.beginPath(); c.moveTo(-140, -160); c.quadraticCurveTo(-190 + Math.sin(t * 5) * 10, -120, -180, -60); c.lineTo(-165, -60); c.quadraticCurveTo(-170, -120, -130, -150); c.fill();
  c.fillStyle = '#1d1d22'; c.beginPath(); c.arc(208, -282, 5, 0, 7); c.fill();
  c.restore();
}
function dog(c, x, ground, s, t, bark) {
  c.save(); c.translate(x, ground - (bark ? Math.abs(Math.sin(t * 14)) * 8 : 0)); c.scale(s, s);
  c.fillStyle = '#a0683c'; c.beginPath(); c.ellipse(0, -60, 70, 34, 0, 0, 7); c.fill();
  for (const lx of [-45, -25, 30, 50]) c.fillRect(lx - 6, -40, 12, 40);
  c.beginPath(); c.arc(70, -95, 32, 0, 7); c.fill();
  c.fillStyle = '#6e4423'; c.beginPath(); c.ellipse(58, -122, 12, 24, -0.4, 0, 7); c.fill();
  c.beginPath(); c.moveTo(-68, -70); c.lineTo(-110, -110 + Math.sin(t * 15) * 10); c.lineTo(-64, -58); c.fill();
  c.fillStyle = '#1d1d22'; c.beginPath(); c.arc(80, -100, 5, 0, 7); c.arc(102, -92, 6, 0, 7); c.fill();
  c.restore();
}
function pigeons(c, t, list) {
  for (const [x, y, k] of list) {
    const peck = Math.max(0, Math.sin(t * 6 + k * 2)) * 8;
    c.fillStyle = '#7b8494'; c.beginPath(); c.ellipse(x, y, 26, 16, 0, 0, 7); c.fill();
    c.beginPath(); c.arc(x - 22, y - 14 + peck, 10, 0, 7); c.fill(); c.fillStyle = '#f59e0b'; c.fillRect(x - 36, y - 14 + peck, 8, 4);
  }
}
// ----- places
function berlinRow(w, h, base, seed, cols) {
  const cv2 = mk(w, h), c = cv2.getContext('2d'), R = rng(seed);
  let x = -10;
  while (x < w) {
    const bw = 200 + R() * 120, bh = 520 + R() * 200, top = base - bh, col = cols[Math.floor(R() * cols.length)];
    c.fillStyle = col; c.fillRect(x, top, bw, bh);
    c.fillStyle = 'rgba(0,0,0,0.12)'; c.fillRect(x, top, bw, 18); c.fillRect(x, top + 150, bw, 10);
    c.fillStyle = 'rgba(255,255,255,0.35)'; c.fillRect(x, top + 140, bw, 8);
    for (let wy = top + 50; wy < base - 170; wy += 115) for (let wx = x + 26; wx < x + bw - 40; wx += 62) {
      c.fillStyle = '#f7f1e3'; c.fillRect(wx - 5, wy - 5, 42, 72); c.fillStyle = R() < 0.25 ? '#ffd98a' : '#5f7f9a'; c.fillRect(wx, wy, 32, 62);
      c.fillStyle = '#f7f1e3'; c.fillRect(wx + 14, wy, 4, 62);
    }
    c.fillStyle = 'rgba(0,0,0,0.25)'; c.fillRect(x + 20, base - 160, bw - 40, 140);
    c.fillStyle = ['#2f6b52', '#8a2f2f', '#2d4a7a'][Math.floor(R() * 3)]; c.fillRect(x + 14, base - 175, bw - 28, 26);
    x += bw;
  }
  return cv2;
}
function street(c, y0, col1, col2) {
  c.fillStyle = col1; c.fillRect(0, y0, W, H - y0);
  c.fillStyle = col2; c.fillRect(0, y0, W, 26);
  c.strokeStyle = 'rgba(0,0,0,0.09)'; c.lineWidth = 2;
  for (let y = y0 + 40; y < H; y += 34) { c.beginPath(); c.moveTo(0, y); c.lineTo(W, y); c.stroke(); for (let x = (y / 34 % 2) * 30; x < W; x += 60) { c.beginPath(); c.moveTo(x, y); c.lineTo(x, y + 34); c.stroke(); } }
}
function gasLamp(c, x, base, h) {
  c.fillStyle = '#26303a'; c.fillRect(x - 6, base - h, 12, h); c.fillRect(x - 20, base - 12, 40, 12);
  c.fillStyle = '#f3e3a8'; c.beginPath(); c.moveTo(x - 24, base - h - 60); c.lineTo(x + 24, base - h - 60); c.lineTo(x + 16, base - h); c.lineTo(x - 16, base - h); c.closePath(); c.fill();
  c.fillStyle = '#26303a'; c.beginPath(); c.moveTo(x - 30, base - h - 60); c.lineTo(x, base - h - 86); c.lineTo(x + 30, base - h - 60); c.fill();
}
function rathaus(c, x, base, s, t) {
  c.save(); c.translate(x, base); c.scale(s, s);
  c.fillStyle = KC.brick; c.fillRect(-420, -620, 840, 620);
  c.fillStyle = KC.brickSh; for (let k = 0; k < 7; k++) { c.beginPath(); c.moveTo(-420 + k * 120, -620); c.lineTo(-360 + k * 120, -690); c.lineTo(-300 + k * 120, -620); c.fill(); }
  c.fillStyle = KC.brick; c.fillRect(-70, -1000, 140, 400);
  c.fillStyle = '#33465a'; c.beginPath(); c.moveTo(-85, -1000); c.lineTo(0, -1200); c.lineTo(85, -1000); c.fill();
  c.fillStyle = KC.cream; c.beginPath(); c.arc(0, -910, 42, 0, 7); c.fill(); c.strokeStyle = '#222'; c.lineWidth = 5; c.beginPath(); c.moveTo(0, -910); c.lineTo(0, -940); c.moveTo(0, -910); c.lineTo(20, -900); c.stroke();
  for (let r = 0; r < 2; r++) for (let k = 0; k < 6; k++) {
    if (r === 1 && (k === 2 || k === 3)) continue;
    const wx = -360 + k * 130, wy = -540 + r * 240;
    c.fillStyle = KC.cream; c.beginPath(); c.roundRect(wx - 6, wy - 6, 82, 152, [40, 40, 4, 4]); c.fill();
    c.fillStyle = '#55708a'; c.beginPath(); c.roundRect(wx, wy, 70, 140, [35, 35, 2, 2]); c.fill();
  }
  c.fillStyle = KC.cream; c.beginPath(); c.roundRect(-90, -250, 180, 250, [90, 90, 0, 0]); c.fill();
  c.fillStyle = '#3a2418'; c.beginPath(); c.roundRect(-74, -234, 148, 234, [74, 74, 0, 0]); c.fill();
  c.fillStyle = KC.cream; c.fillRect(-180, -300, 360, 40); text(c, 'RATHAUS', 0, -279, { w: 900, s: 30, fill: KC.brickSh, ls: 6 });
  c.restore();
}
function newspaper(c, x, y, w, rot, head, sub, lang) {
  c.save(); c.translate(x, y); c.rotate(rot);
  c.fillStyle = '#f5f0e1'; c.shadowColor = 'rgba(0,0,0,0.35)'; c.shadowBlur = 20; c.shadowOffsetY = 8; c.fillRect(-w / 2, -w * 0.65, w, w * 1.3); c.shadowColor = 'transparent';
  c.fillStyle = '#222'; c.fillRect(-w / 2 + 20, -w * 0.65 + 20, w - 40, 6);
  text(c, lang, 0, -w * 0.65 + 50, { w: 800, s: w * 0.06, fill: '#555', ls: 3 });
  text(c, head, 0, -w * 0.38, { w: 900, s: w * 0.1, fill: '#111' });
  text(c, sub, 0, -w * 0.26, { w: 900, s: w * 0.1, fill: '#111' });
  c.fillStyle = '#bbb'; c.fillRect(-w / 2 + 24, -w * 0.15, w * 0.42, w * 0.5);
  c.fillStyle = '#999'; for (let k = 0; k < 9; k++) c.fillRect(-w / 2 + 24 + w * 0.48, -w * 0.15 + k * w * 0.06, w * 0.4, w * 0.025);
  c.restore();
}
function mapInset(c, t, t0) {
  if (t < t0) return;
  const u = E.outBack(prog(t, t0, t0 + 0.3), 1.4);
  c.save(); c.translate(290, 420); c.scale(u, u);
  c.fillStyle = '#f3ead4'; c.strokeStyle = '#3b3b3b'; c.lineWidth = 4; c.beginPath(); c.roundRect(-230, -190, 460, 380, 24); c.fill(); c.stroke();
  c.fillStyle = '#cfe3c1'; c.beginPath(); c.roundRect(-210, -170, 420, 340, 16); c.fill();
  c.strokeStyle = '#7fb3d5'; c.lineWidth = 16; c.lineCap = 'round'; c.beginPath(); c.moveTo(-210, -30); c.bezierCurveTo(-80, -60, 0, 40, 210, 120); c.stroke();
  c.fillStyle = '#d9b8a0'; c.beginPath(); c.ellipse(-110, -70, 90, 70, 0, 0, 7); c.fill();
  const ru = E.inOutCubic(prog(t, t0 + 0.2, t0 + 1.2));
  c.strokeStyle = KC.red; c.lineWidth = 7; c.setLineDash([16, 12]); c.beginPath(); c.moveTo(-110, -70);
  for (let i = 1; i <= 30 * ru; i++) { const s2 = i / 30; c.lineTo(lerp(-110, 130, s2), lerp(-70, 70, s2) - Math.sin(s2 * Math.PI) * 50); } c.stroke(); c.setLineDash([]);
  c.fillStyle = '#222'; c.beginPath(); c.arc(-110, -70, 10, 0, 7); c.arc(130, 70, 10, 0, 7); c.fill();
  text(c, 'BERLIN', -110, -120, { w: 900, s: 30, fill: '#222' });
  text(c, 'KÖPENICK', 120, 115, { w: 900, s: 30, fill: KC.red });
  c.restore();
}

// ------------------------------------------------------------------ captions: one word at a time, white with yellow key words
const CAP_Y = 960, CAP_SIZE = 64;
function drawCaptions(c, t) {
  let idx = -1;
  for (let i = 0; i < WORDS.length; i++) {
    const w = WORDS[i], nxt = WORDS[i + 1];
    const end = nxt && nxt.start - w.end < 0.6 ? nxt.start - 0.03 : w.end + 0.3;
    if (t >= w.start - 0.04 && t < end) { idx = i; break; }
  }
  if (idx < 0) return;
  const w = WORDS[idx], txt = w.text.replace(/[.,:]+$/, '').toUpperCase();
  const u = prog(t, w.start - 0.04, w.start + 0.1);
  const s = lerp(0.7, 1, E.outBack(u, 2.2));
  const o = { w: 900, s: CAP_SIZE, ls: 1 };
  const fit = Math.min(1, 940 / measure(c, txt, o));
  c.save(); c.translate(540, CAP_Y); c.scale(s * fit, s * fit); c.globalAlpha = clamp(u * 3);
  text(c, txt, 0, 0, { ...o, fill: w.key ? PC.yellow : '#fff', stroke: '#0a0a12', sw: 12, shadow: 'rgba(0,0,0,0.6)', blur: 10, sy: 4, keepShadow: true });
  c.restore();
}


// ================================================================== The Mona Lisa theft (1911), 90 s: Paris, Louvre, the theft, the empty wall, two years, Florence, arrest, fame
function hostAt(st, ox, oy) { return [st.x + (st.flip || 1) * st.s * (ox - 512), st.ground - (st.air || 0) - st.s * (1522 - oy) * (st.sy || 1)]; }
const PER = { coat: '#f2f2f2', pants: '#3a3a44', hat: 'cap', capCol: '#3a3a44', mustache: '#3a2a1e', seed: 3 };
const GUARD = { coat: '#24345e', pants: '#24345e', hat: 'officer', mustache: '#5a4030', buttons: true, seed: 7 };
const POLICE = { coat: '#1d2440', pants: '#1d2440', hat: 'officer', mustache: '#2a1a10', buttons: true, seed: 9 };
const PAINTER = { coat: '#7a5a3a', pants: '#3a3a3a', hat: 'bowler', beard: '#6a4a2a', seed: 11 };
const PICASSO = { coat: '#2b2f3a', pants: '#3a3a44', hat: 'hair', hairCol: '#1d1d22', seed: 13 };
const DEALER = { coat: '#3a2a3a', pants: '#2a2a2a', hat: 'top', mustache: '#d0d0d0', seed: 15 };
const DIRECTOR = { coat: '#2a3a4a', pants: '#2a2a2a', hat: 'bowler', beard: '#8a6a4a', glasses: true, seed: 17 };
const GOLD = '#e8c27a', DOCBG = '#0f1a2a';

// ----- shared props
function monaLisa(c, x, y, w, t, frame = true) {
  const h = w * 1.45;
  c.save(); c.translate(x, y);
  if (frame) { c.fillStyle = '#8a5a1a'; c.fillRect(-w / 2 - w * 0.09, -h / 2 - w * 0.09, w * 1.18, h + w * 0.18); c.fillStyle = '#c99a3e'; c.fillRect(-w / 2 - w * 0.05, -h / 2 - w * 0.05, w * 1.1, h + w * 0.1); }
  c.save(); c.beginPath(); c.rect(-w / 2, -h / 2, w, h); c.clip();
  c.fillStyle = lin(c, 0, -h / 2, 0, h / 2, [[0, '#8a9a6a'], [0.5, '#5a6a4a'], [1, '#3a3a2a']]); c.fillRect(-w / 2, -h / 2, w, h);
  c.strokeStyle = '#c9b48a'; c.lineWidth = w * 0.02; c.beginPath(); c.moveTo(-w * 0.5, -h * 0.05); c.quadraticCurveTo(-w * 0.3, -h * 0.15, -w * 0.38, -h * 0.25); c.stroke();
  c.fillStyle = '#9ab0b8'; c.beginPath(); c.ellipse(w * 0.36, -h * 0.2, w * 0.14, h * 0.03, 0, 0, 7); c.fill();
  c.fillStyle = '#2a2016'; c.beginPath(); c.moveTo(-w * 0.42, h * 0.5); c.quadraticCurveTo(-w * 0.4, h * 0.05, -w * 0.18, -h * 0.02); c.lineTo(w * 0.18, -h * 0.02); c.quadraticCurveTo(w * 0.4, h * 0.05, w * 0.42, h * 0.5); c.fill();
  c.fillStyle = '#c99a6a'; c.beginPath(); c.moveTo(-w * 0.13, -h * 0.02); c.lineTo(w * 0.13, -h * 0.02); c.lineTo(w * 0.17, h * 0.1); c.lineTo(-w * 0.17, h * 0.1); c.fill();
  c.fillStyle = '#1e160e'; c.beginPath(); c.ellipse(0, -h * 0.2, w * 0.2, h * 0.17, 0, 0, 7); c.fill(); c.fillRect(-w * 0.2, -h * 0.2, w * 0.06, h * 0.25); c.fillRect(w * 0.14, -h * 0.2, w * 0.06, h * 0.25);
  c.fillStyle = '#d9b07a'; c.beginPath(); c.ellipse(0, -h * 0.17, w * 0.13, h * 0.12, 0, 0, 7); c.fill();
  c.fillStyle = '#3a2a1a'; c.beginPath(); c.ellipse(-w * 0.05, -h * 0.19, w * 0.018, h * 0.008, 0, 0, 7); c.ellipse(w * 0.05, -h * 0.19, w * 0.018, h * 0.008, 0, 0, 7); c.fill();
  c.strokeStyle = '#6a3a2a'; c.lineWidth = w * 0.008; c.beginPath(); c.moveTo(-w * 0.04, -h * 0.1); c.quadraticCurveTo(0, -h * 0.088, w * 0.045, -h * 0.103); c.stroke();
  c.fillStyle = '#d9b07a'; c.beginPath(); c.ellipse(-w * 0.04, h * 0.33, w * 0.11, h * 0.04, 0.1, 0, 7); c.fill(); c.beginPath(); c.ellipse(w * 0.07, h * 0.31, w * 0.1, h * 0.035, -0.2, 0, 7); c.fill();
  c.restore(); c.restore();
}
function painting(c, x, y, w, h, seed) {
  c.fillStyle = '#c99a3e'; c.fillRect(x - w / 2 - 12, y - h / 2 - 12, w + 24, h + 24);
  const R = rng(seed), kind = R() > 0.5;
  c.fillStyle = kind ? '#7a9ab8' : '#5a3a2a'; c.fillRect(x - w / 2, y - h / 2, w, h);
  if (kind) { c.fillStyle = '#6a8a4a'; c.fillRect(x - w / 2, y + h * 0.1, w, h * 0.4); c.fillStyle = '#f3e2a8'; c.beginPath(); c.arc(x + w * 0.2, y - h * 0.2, w * 0.1, 0, 7); c.fill(); }
  else { c.fillStyle = '#d9b07a'; c.beginPath(); c.ellipse(x, y - h * 0.1, w * 0.18, h * 0.16, 0, 0, 7); c.fill(); c.fillStyle = '#2a1a10'; c.fillRect(x - w * 0.3, y + h * 0.1, w * 0.6, h * 0.4); }
}
function gallery(c, t, wall = '#8a2a2a') {
  c.fillStyle = wall; c.fillRect(0, 0, W, 1450);
  c.fillStyle = 'rgba(255,240,200,0.12)'; c.fillRect(0, 0, W, 180); glow(c, 540, 60, 600, '255,240,200', 0.35);
  c.fillStyle = '#c99a3e'; c.fillRect(0, 170, W, 16); c.fillRect(0, 1430, W, 20);
  c.fillStyle = '#8a5a2a'; c.fillRect(0, 1450, W, 470); c.fillStyle = '#7a4a22'; for (let x = -60; x < W; x += 90) { c.beginPath(); c.moveTo(x, 1450); c.lineTo(x + 60, 1920); c.lineTo(x + 70, 1920); c.lineTo(x + 10, 1450); c.fill(); }
}
function parisSky(c, t, top, bottom) {
  c.fillStyle = lin(c, 0, 0, 0, 1400, [[0, top], [1, bottom]]); c.fillRect(0, 0, W, 1400);
  for (let k = 0; k < 3; k++) flatCloud(c, ((200 + k * 400 + t * (12 + 6 * k)) % 1500) - 200, 300 + k * 110, 240, 'rgba(255,255,255,0.85)');
  eiffel(c, 860, 1180, 760, '#6a7a9a', '#5a6a8a', 0, t);
  const R = rng(4); for (let k = 0; k < 9; k++) { const x = k * 130 - 30, h = 260 + R() * 180; c.fillStyle = '#c9b8a0'; c.fillRect(x, 1400 - h, 126, h); c.fillStyle = '#5a6a8a'; c.beginPath(); c.moveTo(x - 6, 1400 - h); c.lineTo(x + 20, 1400 - h - 60); c.lineTo(x + 106, 1400 - h - 60); c.lineTo(x + 132, 1400 - h); c.fill(); for (let j = 0; j < 3; j++) { c.fillStyle = R() > 0.6 ? '#ffd98a' : '#3d4a6a'; c.fillRect(x + 20, 1400 - h + 30 + j * 80, 30, 50); c.fillRect(x + 76, 1400 - h + 30 + j * 80, 30, 50); } }
}
function louvreFacade(c, t) {
  c.fillStyle = '#e8dcc0'; c.fillRect(0, 700, W, 780); c.fillStyle = '#d4c4a0'; c.fillRect(0, 1260, W, 40);
  c.fillStyle = '#5a6a8a'; c.beginPath(); c.moveTo(0, 700); c.lineTo(60, 560); c.lineTo(1020, 560); c.lineTo(1080, 700); c.fill();
  c.beginPath(); c.moveTo(380, 560); c.quadraticCurveTo(540, 300, 700, 560); c.fill(); c.fillStyle = GOLD; c.fillRect(530, 330, 20, 60);
  for (let k = 0; k < 7; k++) { const x = 70 + k * 150; c.fillStyle = '#c9b48a'; c.fillRect(x - 12, 720, 24, 540); c.fillStyle = '#3d4a6a'; c.beginPath(); c.roundRect(x + 30, 780, 70, 160, [35, 35, 0, 0]); c.fill(); c.beginPath(); c.roundRect(x + 30, 1020, 70, 160, [35, 35, 0, 0]); c.fill(); }
  c.fillStyle = '#b8a07a'; c.fillRect(0, 1480, W, 440); for (let j = 0; j < 6; j++) for (let i = 0; i < 9; i++) { c.fillStyle = (i + j) % 2 ? '#a8906a' : '#b8a07a'; c.fillRect(i * 130 + (j % 2) * 65 - 65, 1480 + j * 75, 128, 73); }
}
function docBg(c, t, title) {
  c.fillStyle = DOCBG; c.fillRect(0, 0, W, H);
  c.strokeStyle = 'rgba(232,194,122,0.07)'; c.lineWidth = 2; for (let x = 0; x < W; x += 60) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, H); c.stroke(); } for (let y = 0; y < H; y += 60) { c.beginPath(); c.moveTo(0, y); c.lineTo(W, y); c.stroke(); }
  const vg = c.createRadialGradient(540, 960, 300, 540, 960, 1200); vg.addColorStop(0, 'rgba(40,60,90,0.35)'); vg.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = vg; c.fillRect(0, 0, W, H);
  if (title) { c.fillStyle = GOLD; c.fillRect(80, 200, 6, 60); text(c, title, 104, 232, { w: 800, s: 34, fill: '#e8e2d0', align: 'left', ls: 4 }); }
}
function lowerThird(c, name, role, t, t0, y = 1560) {
  if (t < t0) return; const u = E.outCubic(prog(t, t0, t0 + 0.4));
  c.save(); c.globalAlpha = u; c.translate(-80 * (1 - u), 0);
  c.fillStyle = 'rgba(15,26,42,0.88)'; c.fillRect(60, y - 60, 720 * u, 130); c.fillStyle = GOLD; c.fillRect(60, y - 60, 10, 130);
  text(c, name, 100, y - 14, { w: 900, s: 46, fill: '#ffffff', align: 'left' }); text(c, role, 100, y + 40, { w: 700, s: 30, fill: GOLD, align: 'left', ls: 2 });
  c.restore();
}
function crowd(c, t, y0, n, seed, faceWall = true) {
  const R = rng(seed);
  for (let k = 0; k < n; k++) { const x = 60 + R() * 960, g = y0 + R() * 200, s = 0.7 + (g - y0) / 500; person(c, x, g, s, { coat: ['#3d7ac9', '#e0473c', '#2f9e44', '#6a4aa0', '#c97a4a', '#2b2b30'][k % 6], pants: '#2a2a33', hat: ['hair', 'cap', 'bowler', 'lady', 'hair'][k % 5], hairCol: ['#3a2a1e', '#c9a05a', '#6b3a1f'][k % 3], facing: faceWall ? 1 : (k % 2 ? 1 : -1), seed: seed + k, talk: Math.sin(t * 2 + k) > 0.6 ? 0.4 : 0 }, t); }
}
function stairs(c) {
  c.fillStyle = '#5a6a62'; c.fillRect(0, 0, W, H);
  for (let k = 0; k < 10; k++) { c.fillStyle = k % 2 ? '#6e7e76' : '#62726a'; c.beginPath(); c.moveTo(0, 1920 - k * 120); c.lineTo(W, 1920 - k * 120 - 300); c.lineTo(W, 1920 - k * 120 - 260); c.lineTo(0, 1920 - k * 120 + 40); c.fill(); }
  c.strokeStyle = '#3a4a42'; c.lineWidth = 12; c.beginPath(); c.moveTo(0, 1200); c.lineTo(W, 900); c.stroke();
}

// ------------------------------------------------------------------ init
window.init = async function () {
  TL = await (await fetch('build/timeline.json')).json();
  CUES = TL.cues; FPS = TL.fps; DUR = TL.duration;
  await document.fonts.load(font(900, 60)); await document.fonts.load(font(800, 60)); await document.fonts.load(font(600, 60));
  await prepCharacter(); prepRig();
  SPR.grain = makeGrain(); SPR.dot = makeSnowSprite();
  WORDS = TL.lines.flatMap(l => l.phrases.flatMap(p => p.words));
  const C = CUES;
  SHOTS = [
    { a: 0, draw: shParis, f: [540, 1100], z: [1.0, 1.05] },
    { a: C.louvre, draw: shFacade, f: [540, 900], z: [1.0, 1.06] },
    { a: C.l1, draw: shDoor, f: [540, 1100], z: [1.0, 1.06] },
    { a: C.l1p1, draw: shWorkers, f: [540, 1100], z: [1.0, 1.05] },
    { a: C.l2, draw: shName, f: [540, 1000], z: [1.0, 1.06] },
    { a: C.l3, draw: shGlass, f: [540, 1000], z: [1.0, 1.06] },
    { a: C.l4, draw: docPlan, f: [540, 960], z: [1.0, 1.04] },
    { a: C.l5, draw: shSalon, f: [540, 1100], z: [1.0, 1.04] },
    { a: C.l5p1, draw: shSalon, f: [540, 1000], z: [1.5, 1.6] },
    { a: C.l5p2, draw: shSmock, f: [540, 1100], z: [1.0, 1.06] },
    { a: C.l6, draw: shReveal, f: [540, 900], z: [1.0, 1.1] },
    { a: C.l7, draw: shStairs, f: [540, 1000], z: [1.0, 1.06] },
    { a: C.l7p1, draw: shStreetOut, f: [540, 1150], z: [1.0, 1.05] },
    { a: C.l8, draw: shGuardSleep, f: [540, 1150], z: [1.0, 1.07] },
    { a: C.l9, draw: docClock, f: [540, 960], z: [1.0, 1.05] },
    { a: C.l10, draw: shPainter, f: [540, 1000], z: [1.0, 1.06] },
    { a: C.l11, draw: shGuards, f: [540, 1100], z: [1.0, 1.06] },
    { a: C.l12, draw: shClosed, f: [540, 1100], z: [1.0, 1.05] },
    { a: C.l12p1, draw: shInterrogation, f: [540, 1100], z: [1.0, 1.06] },
    { a: C.l12p2, draw: shPicasso, f: [540, 1000], z: [1.0, 1.06] },
    { a: C.l13, draw: docNews, f: [540, 960], z: [1.0, 1.05] },
    { a: C.l13p1, draw: shQueue, f: [540, 1150], z: [1.0, 1.05] },
    { a: C.l13p3, draw: shEmptyWall, f: [540, 1000], z: [1.0, 1.06] },
    { a: C.l14, draw: docTimeline, f: [540, 960], z: [1.0, 1.04] },
    { a: C.l15, draw: shAttic, f: [540, 1100], z: [1.0, 1.05] },
    { a: C.l15p1, draw: shAttic, f: [700, 1450], z: [1.7, 1.8] },
    { a: C.l16, draw: shLetter, f: [540, 1000], z: [1.0, 1.06] },
    { a: C.l16p1, draw: docMap, f: [540, 960], z: [1.0, 1.04] },
    { a: C.l17, draw: shSignature, f: [540, 960], z: [1.0, 1.06] },
    { a: C.l18, draw: shFlorence, f: [540, 1100], z: [1.0, 1.05] },
    { a: C.l18p1, draw: shBack, f: [540, 960], z: [1.0, 1.08] },
    { a: C.l18p2, draw: shFlorence, f: [560, 1150], z: [1.35, 1.42] },
    { a: C.l19, draw: shArrest, f: [540, 1100], z: [1.0, 1.06] },
    { a: C.l19p1, draw: shPatriot, f: [540, 1000], z: [1.0, 1.06] },
    { a: C.l20, draw: shPrison, f: [540, 1100], z: [1.0, 1.06] },
    { a: C.l21, draw: shExperts, f: [540, 1100], z: [1.0, 1.05] },
    { a: C.l22, draw: shFamous, f: [540, 1000], z: [1.0, 1.08] },
  ];
  SHOTS.forEach((s, i) => (s.b = i + 1 < SHOTS.length ? SHOTS[i + 1].a : DUR + 1));
  return { frames: Math.round(DUR * FPS) };
};

// ------------------------------------------------------------------ shots
const WALK0 = [0.1, 1.1, 0.25];
function shParis(c, t) {
  parisSky(c, t, '#f2b8c8', '#ffe9d6');
  c.fillStyle = '#b8a07a'; c.fillRect(0, 1400, W, 520); c.fillStyle = '#a8906a'; for (let k = 0; k < 8; k++) c.fillRect(k * 150, 1400, 6, 520);
  horse(c, 1300 - t * 260, 1700, 0.55, t, -1, true);
  pigeons(c, t, [[300, 1820, 0], [380, 1840, 1]]);
  const w0 = walk(t, WALK0[0], WALK0[1], -160, 420, WALK0[2]);
  drawHost(c, { pose: 'serious', x: w0.x, ground: 1860, s: 0.56, flip: 1, air: w0.bob, lean: w0.lean, head: t > 1.3 ? -0.1 : 0, alpha: 1 }, t);
  header(c, '1911', t, 0.2, 260, 140);
  tagPill(c, 'PARIS', 540, 400, t, 0.8, 'white', 44);
}
function shFacade(c, t) {
  parisSky(c, t, '#a8d0f0', '#e8f4ff'); louvreFacade(c, t);
  for (let k = 0; k < 3; k++) person(c, ((t * 90 + k * 400) % 1400) - 150, 1700 + k * 50, 0.8, { coat: ['#3a3a44', '#7a3a5a', '#3d5a7a'][k], pants: '#2a2a2a', hat: ['top', 'lady', 'bowler'][k], dress: k === 1 ? '#7a3a5a' : null, pose: 'walk', walk: t * 7 + k, seed: 20 + k }, t);
  tagPill(c, 'DER LOUVRE', 540, 470, t, CUES.louvre + 0.1, 'yellow', 52);
}
function shDoor(c, t) {
  const C = CUES, z = C.zu0;
  c.fillStyle = '#e8dcc0'; c.fillRect(0, 0, W, 1500); c.fillStyle = '#b8a07a'; c.fillRect(0, 1500, W, 420);
  c.fillStyle = '#5a3a20'; c.beginPath(); c.roundRect(240, 380, 600, 1120, [300, 300, 0, 0]); c.fill(); c.fillStyle = '#4a2e18'; c.fillRect(535, 520, 10, 980);
  c.fillStyle = GOLD; c.beginPath(); c.arc(500, 1000, 16, 0, 7); c.arc(580, 1000, 16, 0, 7); c.fill();
  const rattle = t < C.l1 + 0.35 ? Math.sin(t * 60) * 6 : 0;
  c.save(); c.translate(540 + rattle, 760); c.rotate(-0.04); c.fillStyle = '#ffffff'; c.fillRect(-200, -80, 400, 160); c.strokeStyle = PC.red; c.lineWidth = 8; c.strokeRect(-190, -70, 380, 140); text(c, 'GESCHLOSSEN', 0, -10, { w: 900, s: 46, fill: PC.red }); text(c, 'MONTAG', 0, 40, { w: 800, s: 30, fill: '#1d1d22' }); c.restore();
  drawHost(c, { pose: 'thinking', x: 830, ground: 1880, s: 0.52, flip: -1, head: Math.sin(t * 3) * 0.08, sx: 1 + (rattle ? 0.03 : 0), alpha: 1, emote: t > z ? '?' : null, emoteU: prog(t, z, z + 0.2) }, t);
}
function shWorkers(c, t) {
  const C = CUES;
  gallery(c, t, '#7a3a2a');
  for (let k = 0; k < 4; k++) painting(c, 140 + k * 270, 560, 180, 240, k + 3);
  c.strokeStyle = '#8a6a3a'; c.lineWidth = 10; c.beginPath(); c.moveTo(780, 1500); c.lineTo(860, 700); c.moveTo(880, 1500); c.lineTo(940, 700); c.stroke(); for (let k = 0; k < 7; k++) { c.beginPath(); c.moveTo(790 + k * 11, 1400 - k * 110); c.lineTo(888 + k * 8, 1400 - k * 110); c.stroke(); }
  person(c, 860, 1180, 0.9, { coat: '#c9b48a', pants: '#5a4a3a', hat: 'cap', capCol: '#5a4a3a', pose: 'hammer', seed: 31 }, t);
  person(c, 250, 1820, 1.2, { coat: '#9aa1a8', pants: '#4a4a4a', hat: 'cap', capCol: '#4a4a4a', pose: 'carry', box: true, walk: t * 6, seed: 32 }, t);
  c.fillStyle = '#9aa1a8'; c.beginPath(); c.roundRect(480, 1700, 120, 110, 10); c.fill(); c.fillStyle = '#e8e2d0'; c.fillRect(490, 1690, 100, 20);
  tagPill(c, 'NUR HANDWERKER', 540, 330, t, C.l1p1 + 0.2, 'white', 44);
  drawHost(c, { pose: 'serious', x: 660, ground: 1900, s: 0.42, flip: -1, head: 0.1 * Math.sin(t * 2), alpha: 1 }, t);
}
function shName(c, t) {
  const C = CUES;
  gallery(c, t, '#6a2a2a');
  painting(c, 260, 520, 220, 280, 5); painting(c, 800, 560, 260, 200, 8);
  person(c, 540, 2320, 2.6, { ...PER, face: 'neutral' }, t);
  lowerThird(c, 'VINCENZO PERUGGIA', 'HANDWERKER', t, C.name);
}
function shGlass(c, t) {
  const C = CUES;
  c.fillStyle = lin(c, 0, 0, 0, H, [[0, '#d9c4a0'], [1, '#b8a07a']]); c.fillRect(0, 0, W, H);
  c.save(); c.globalAlpha = 0.2; c.fillStyle = '#5a3a1a'; c.fillRect(0, 0, W, H); c.restore();
  painting(c, 540, 760, 420, 520, 12);
  const u = E.outCubic(prog(t, C.l3 + 0.2, C.glass + 0.8));
  c.save(); c.globalAlpha = 0.55; c.fillStyle = '#d9f0ff'; c.fillRect(540 - 240, 760 - 290 - (1 - u) * 600, 480, 580); c.restore();
  c.strokeStyle = 'rgba(255,255,255,0.8)'; c.lineWidth = 10; c.beginPath(); c.moveTo(340, 520 - (1 - u) * 600); c.lineTo(420, 450 - (1 - u) * 600); c.stroke();
  person(c, 860, 1880, 1.3, { ...PER, pose: 'up' }, t);
  tagPill(c, 'SCHUTZGLAS', 540, 1180, t, C.glass + 0.1, 'yellow', 48);
  c.fillStyle = 'rgba(80,50,20,0.25)'; c.fillRect(0, 0, W, 120); c.fillRect(0, H - 120, W, 120);
  text(c, 'FRÜHER', 540, 190, { w: 900, s: 40, fill: '#ffffff', ls: 8 });
}
function docPlan(c, t) {
  const C = CUES;
  docBg(c, t, 'DER LOUVRE · GRUNDRISS');
  const u = prog(t, C.l4 + 0.2, C.l5 - 0.1);
  c.strokeStyle = 'rgba(232,226,208,0.8)'; c.lineWidth = 6;
  const rooms = [[120, 500, 360, 240], [480, 500, 220, 520], [700, 500, 260, 240], [700, 740, 260, 280], [120, 740, 360, 280], [120, 1020, 840, 200]];
  rooms.forEach(([x, y, w, h], k) => { const a = clamp(u * 4 - k * 0.4); if (a <= 0) return; c.globalAlpha = a; c.strokeRect(x, y, w, h); c.globalAlpha = 1; });
  c.fillStyle = 'rgba(232,194,122,0.25)'; c.fillRect(480, 500, 220, 520);
  text(c, 'SALON CARRÉ', 590, 760, { w: 800, s: 26, fill: GOLD, ls: 2 });
  text(c, 'EINGANG', 300, 1250, { w: 700, s: 24, fill: '#e8e2d0' }); text(c, 'TREPPE', 830, 620, { w: 700, s: 24, fill: '#e8e2d0' });
  const P = [[300, 1180], [300, 900], [590, 900], [590, 700], [830, 700], [830, 560]];
  c.setLineDash([16, 12]); c.lineDashOffset = -t * 60; c.strokeStyle = PC.red; c.lineWidth = 8; c.beginPath();
  const tot = P.length - 1, prg = E.inOutCubic(u) * tot; let end = P[0];
  for (let i = 0; i < tot; i++) { const f = clamp(prg - i); if (f <= 0) break; const a = P[i], b = P[i + 1]; if (i === 0) c.moveTo(a[0], a[1]); end = [lerp(a[0], b[0], f), lerp(a[1], b[1], f)]; c.lineTo(end[0], end[1]); }
  c.stroke(); c.setLineDash([]);
  c.fillStyle = PC.red; c.beginPath(); c.arc(end[0], end[1], 16, 0, 7); c.fill(); glow(c, end[0], end[1], 60, '224,71,60', 0.5);
  text(c, 'ER KENNT JEDEN WEG', 540, 1400, { w: 800, s: 36, fill: '#e8e2d0', ls: 3 });
}
function shSalon(c, t) {
  const C = CUES, lift = E.inOutCubic(prog(t, C.l5p1 + 0.3, C.wand + 0.6));
  gallery(c, t, '#8a2a2a');
  painting(c, 150, 600, 200, 300, 21); painting(c, 930, 600, 200, 300, 22); painting(c, 300, 1000, 160, 120, 23); painting(c, 780, 1000, 160, 120, 24);
  c.fillStyle = '#5a3a2a'; for (const [x, y] of [[480, 680], [600, 680], [480, 960], [600, 960]]) { c.beginPath(); c.arc(x, y, 8, 0, 7); c.fill(); }
  if (lift < 1) monaLisa(c, 540, 820 + lift * 180, 220, t);
  const px = lerp(1200, 700, E.outCubic(prog(t, C.l5, C.l5 + 1.2)));
  person(c, px, 1880, 1.35, { ...PER, pose: t > C.l5p1 ? 'up' : 'walk', walk: t < C.l5 + 1.2 ? t * 7 : null, facing: -1 }, t);
  if (lift >= 1) { monaLisa(c, px - 30, 1880 - 520 * 1.35, 200, t); }
  tagPill(c, 'KLEINES BILD', 540, 380, t, C.l5p1 + 0.3, 'white', 40);
}
function shSmock(c, t) {
  const C = CUES;
  gallery(c, t, '#7a2a2a');
  person(c, 600, 1880, 1.6, { ...PER, pose: 'hold', face: 'neutral' }, t);
  c.fillStyle = '#e8e8e8'; c.beginPath(); c.roundRect(600 - 130, 1880 - 330 * 1.6, 260, 300, 30); c.fill(); c.strokeStyle = '#d0d0d0'; c.lineWidth = 6; for (let k = 0; k < 4; k++) { c.beginPath(); c.moveTo(600 - 110 + k * 70, 1880 - 320 * 1.6); c.lineTo(600 - 100 + k * 70, 1880 - 60 * 1.6); c.stroke(); }
  c.fillStyle = '#c99a3e'; c.fillRect(600 - 100, 1880 - 330 * 1.6 - 14, 200, 18);
  c.fillStyle = '#5a1a1a'; c.fillRect(0, 0, 160, 1450); c.fillStyle = '#c99a3e'; c.fillRect(150, 0, 14, 1450);
  const st = { pose: 'serious', x: 110, ground: 1880, s: 0.5, flip: 1, head: 0.15, alpha: 1, emote: t > C.kittel + 0.4 ? '!' : null, emoteU: prog(t, C.kittel + 0.4, C.kittel + 0.6) };
  drawHost(c, st, t);
  c.fillStyle = '#5a1a1a'; c.fillRect(0, 0, 60, 1450);
  tagPill(c, 'UNTER DEM KITTEL', 600, 520, t, C.kittel, 'red', 46);
}
function shReveal(c, t) {
  const C = CUES, m = C.mona;
  c.fillStyle = '#1a1410'; c.fillRect(0, 0, W, H);
  c.save(); c.globalAlpha = 0.35; c.fillStyle = '#fff1c4'; c.beginPath(); c.moveTo(420, 0); c.lineTo(660, 0); c.lineTo(900, 1500); c.lineTo(180, 1500); c.fill(); c.restore();
  const u = E.outBack(prog(t, C.l6 + 0.2, m + 0.2), 1.4);
  c.save(); c.translate(540, 640); c.scale(u, u); monaLisa(c, 0, 0, 380, t); c.restore();
  for (let k = 0; k < 10; k++) { const a = t * 0.8 + k * 0.63, r = 330 + Math.sin(t * 3 + k) * 20; c.fillStyle = '#ffd23f'; star(c, 540 + Math.cos(a) * r * 0.85, 640 + Math.sin(a) * r, 10 + 6 * Math.sin(t * 6 + k), 4, 0.35); c.fill(); }
  if (t > m + 0.3) { const v = E.outCubic(prog(t, m + 0.3, m + 0.7)); c.save(); c.globalAlpha = v; c.fillStyle = '#f3ead4'; c.fillRect(330, 1160, 420, 150); c.fillStyle = GOLD; c.fillRect(330, 1160, 420, 8); text(c, 'LEONARDO DA VINCI', 540, 1215, { w: 900, s: 32, fill: '#1d1d22' }); text(c, 'UM 1503 · ÖL AUF HOLZ', 540, 1265, { w: 700, s: 24, fill: '#5a4a3a', ls: 2 }); c.restore(); }
  header(c, 'DIE MONA LISA', t, m, 260, 100);
}
function shStairs(c, t) {
  const C = CUES, r = C.rahmen;
  stairs(c);
  const off = t > r ? E.outCubic(prog(t, r, r + 0.5)) : 0;
  c.save(); c.translate(380 - off * 120, 1260 + off * 220); c.rotate(-0.3 - off * 0.6); c.strokeStyle = '#c99a3e'; c.lineWidth = 30; c.strokeRect(-130, -180, 260, 360); c.restore();
  c.save(); c.globalAlpha = 0.5; c.fillStyle = '#d9f0ff'; c.translate(720 + off * 100, 1400 + off * 160); c.rotate(0.4); c.fillRect(-110, -150, 220, 300); c.restore();
  person(c, 560, 1780, 1.3, { ...PER, pose: 'hold', walk: t * 6 }, t);
  monaLisa(c, 560 + 90, 1780 - 300 * 1.3, 150, t, false);
  tagPill(c, 'RAHMEN WEG', 540, 380, t, r + 0.2, 'red', 46);
  tagPill(c, 'TREPPENHAUS', 540, 260, t, C.l7 + 0.2, 'white', 38);
}
function shStreetOut(c, t) {
  const C = CUES;
  parisSky(c, t, '#a8d0f0', '#fff0d8');
  c.fillStyle = '#b8a07a'; c.fillRect(0, 1400, W, 520);
  horse(c, 1400 - (t - C.l7p1) * 300, 1600, 0.6, t, -1, true);
  pigeons(c, t, [[700, 1840, 0], [770, 1860, 2], [840, 1830, 1]]);
  const x = lerp(160, 560, prog(t, C.l7p1, C.l8));
  person(c, x, 1880, 1.25, { ...PER, pose: 'carry', walk: t * 7, face: 'happy' }, t);
  c.fillStyle = '#f2f2f2'; c.beginPath(); c.roundRect(x - 60, 1880 - 330 * 1.25, 140, 180, 16); c.fill();
  drawHost(c, { pose: 'serious', x: 900, ground: 1900, s: 0.42, flip: -1, head: -0.05, alpha: 1 }, t);
  tagPill(c, 'EINFACH HINAUS', 540, 400, t, C.hinaus, 'yellow', 48);
}
function shGuardSleep(c, t) {
  const C = CUES;
  gallery(c, t, '#6a2a3a');
  painting(c, 300, 600, 220, 300, 31); painting(c, 800, 600, 220, 300, 32);
  c.fillStyle = '#6b4a2f'; c.fillRect(380, 1500, 260, 30); c.fillRect(390, 1530, 20, 240); c.fillRect(610, 1530, 20, 240); c.fillRect(600, 1200, 30, 330);
  c.save(); c.translate(500, 1760); c.rotate(-0.12); person(c, 0, 0, 1.2, { ...GUARD, pose: 'stand', face: 'neutral' }, t); c.restore();
  for (let k = 0; k < 3; k++) { const u = ((t * 0.6 + k / 3) % 1); c.save(); c.globalAlpha = 1 - u; text(c, 'Z', 620 + u * 120 + k * 10, 1150 - u * 240, { w: 900, s: 40 + u * 50, fill: '#ffffff' }); c.restore(); }
  const tx = lerp(1000, 760, prog(t, C.l8, C.l9)), tip = Math.abs(Math.sin(t * 9));
  drawHost(c, { pose: 'serious', x: tx, ground: 1900, s: 0.46, flip: -1, air: 14 * tip, sy: 1.02, lean: -0.05, head: -0.18, alpha: 1, emote: 'sweat', emoteU: prog(t, C.l8 + 0.3, C.l8 + 0.5) }, t);
  tagPill(c, 'NIEMAND MERKT ES', 540, 340, t, C.auf - 0.2, 'red', 46);
}
function docClock(c, t) {
  const C = CUES;
  docBg(c, t, 'ZEIT BIS ZUR ENTDECKUNG');
  const u = prog(t, C.l9 + 0.3, C.l10 - 0.2), hours = Math.floor(u * 24);
  const CY = 600, CR = 230;
  c.strokeStyle = 'rgba(232,226,208,0.25)'; c.lineWidth = 18; c.beginPath(); c.arc(540, CY, CR, 0, 7); c.stroke();
  c.strokeStyle = GOLD; c.beginPath(); c.arc(540, CY, CR, -Math.PI / 2, -Math.PI / 2 + u * Math.PI * 2); c.stroke();
  c.fillStyle = 'rgba(232,226,208,0.6)'; for (let k = 0; k < 12; k++) { const a = k / 12 * 6.283; c.beginPath(); c.arc(540 + Math.cos(a) * (CR - 40), CY + Math.sin(a) * (CR - 40), 6, 0, 7); c.fill(); }
  c.strokeStyle = '#e8e2d0'; c.lineWidth = 8; c.lineCap = 'round'; c.beginPath(); c.moveTo(540, CY); c.lineTo(540 + Math.cos(u * 24 * 6.283 - 1.57) * 170, CY + Math.sin(u * 24 * 6.283 - 1.57) * 170); c.stroke();
  c.lineWidth = 12; c.beginPath(); c.moveTo(540, CY); c.lineTo(540 + Math.cos(u * 2 * 6.283 - 1.57) * 110, CY + Math.sin(u * 2 * 6.283 - 1.57) * 110); c.stroke(); c.fillStyle = GOLD; c.beginPath(); c.arc(540, CY, 14, 0, 7); c.fill();
  text(c, `+${hours} STD`, 540, 1140, { w: 900, s: 96, fill: '#ffffff' });
  if (t > C.naechsten) { const k = E.outBack(prog(t, C.naechsten, C.naechsten + 0.3), 2); c.save(); c.translate(540, 1300); c.scale(k, k); text(c, 'ERST AM NÄCHSTEN TAG', 0, 0, { w: 900, s: 56, fill: GOLD }); c.restore(); }
  text(c, 'MONTAG', 260, 1520, { w: 800, s: 34, fill: '#e8e2d0' }); text(c, 'DIENSTAG', 820, 1520, { w: 800, s: 34, fill: '#e8e2d0' });
  c.fillStyle = 'rgba(232,226,208,0.3)'; c.fillRect(260, 1580, 560, 6); c.fillStyle = GOLD; c.fillRect(260, 1580, 560 * u, 6); c.beginPath(); c.arc(260 + 560 * u, 1583, 12, 0, 7); c.fill();
}
function shPainter(c, t) {
  const C = CUES, hk = C.haken;
  gallery(c, t, '#8a2a2a');
  painting(c, 150, 600, 200, 300, 21); painting(c, 930, 600, 200, 300, 22);
  c.fillStyle = '#5a3a2a'; for (const [x, y] of [[480, 680], [600, 680], [480, 960], [600, 960]]) { c.beginPath(); c.arc(x, y, 10, 0, 7); c.fill(); }
  if (t > hk) for (const [x, y] of [[480, 680], [600, 680], [480, 960], [600, 960]]) { c.strokeStyle = PC.red; c.lineWidth = 6; c.beginPath(); c.arc(x, y, 30 + 6 * Math.sin(t * 8), 0, 7); c.stroke(); }
  c.strokeStyle = '#6b4a2f'; c.lineWidth = 12; c.beginPath(); c.moveTo(250, 1800); c.lineTo(330, 1200); c.lineTo(410, 1800); c.stroke(); c.fillStyle = '#f3ead4'; c.fillRect(220, 1180, 230, 300);
  person(c, 680, 1880, 1.35, { ...PAINTER, pose: t > hk ? 'shrug' : 'hold', face: t > hk ? 'shock' : 'happy' }, t);
  tagPill(c, 'VIER LEERE HAKEN', 540, 360, t, hk + 0.1, 'red', 48);
  drawHost(c, { pose: 'thinking', x: 960, ground: 1900, s: 0.42, flip: -1, head: t > hk ? -0.12 : 0, alpha: 1, emote: t > hk + 0.3 ? '!' : null, emoteU: prog(t, hk + 0.3, hk + 0.5) }, t);
  tagPill(c, 'EIN MALER', 680, 1880 - 540 * 1.35, t, C.l10 + 0.3, 'white', 36);
}
function shGuards(c, t) {
  const C = CUES, w = C.weg;
  gallery(c, t, '#8a2a2a');
  c.fillStyle = '#5a3a2a'; for (const [x, y] of [[480, 680], [600, 680], [480, 960], [600, 960]]) { c.beginPath(); c.arc(x, y, 10, 0, 7); c.fill(); }
  person(c, 300, 1880, 1.3, { ...GUARD, pose: t > w ? 'up' : 'shrug', face: t > w ? 'shock' : 'happy' }, t);
  person(c, 560, 1900, 1.25, { ...GUARD, mustache: '#c9a05a', pose: t > w ? 'up' : 'stand', face: t > w ? 'shock' : 'neutral', seed: 8 }, t);
  if (t > C.foto && t < w) { const u = E.outBack(prog(t, C.foto, C.foto + 0.3), 2); c.save(); c.translate(440, 900); c.scale(u, u); c.fillStyle = '#ffffff'; c.beginPath(); c.ellipse(0, 0, 200, 130, 0, 0, 7); c.fill(); c.strokeStyle = '#1d1d22'; c.lineWidth = 6; c.stroke(); c.fillStyle = '#2b2b30'; c.beginPath(); c.roundRect(-80, -50, 160, 100, 14); c.fill(); c.fillStyle = '#9aa1a8'; c.beginPath(); c.arc(0, 0, 34, 0, 7); c.fill(); c.restore(); }
  if (t > w) { c.fillStyle = `rgba(224,71,60,${0.25 + 0.15 * Math.sin(t * 20)})`; c.fillRect(0, 0, W, H); const u = E.outBack(prog(t, w, w + 0.3), 2.5); c.save(); c.translate(540, 520); c.scale(u, u); text(c, 'WEG!', 0, 0, { w: 900, s: 170, fill: '#ffffff', stroke: PC.red, sw: 16 }); c.restore(); }
  drawHost(c, { pose: 'serious', x: 860, ground: 1900, s: 0.45, flip: -1, head: t > w ? Math.sin(t * 12) * 0.1 : 0, alpha: 1, emote: t > w ? '!' : '?', emoteU: t > w ? prog(t, w, w + 0.2) : prog(t, C.l11 + 0.3, C.l11 + 0.5) }, t);
}
function shClosed(c, t) {
  const C = CUES;
  parisSky(c, t, '#5a6a9a', '#a8b8d8'); louvreFacade(c, t);
  c.fillStyle = 'rgba(20,30,60,0.35)'; c.fillRect(0, 0, W, H);
  for (let k = 0; k < 3; k++) person(c, 260 + k * 280, 1820, 1.0, { ...POLICE, pose: k === 1 ? 'salute' : 'stand', seed: 40 + k }, t);
  c.save(); c.translate(540, 1100); c.rotate(0.03); c.fillStyle = '#ffffff'; c.fillRect(-240, -70, 480, 140); text(c, 'GESCHLOSSEN', 0, -12, { w: 900, s: 50, fill: PC.red }); text(c, 'EINE WOCHE', 0, 38, { w: 800, s: 30, fill: '#1d1d22' }); c.restore();
}
function shInterrogation(c, t) {
  const C = CUES;
  c.fillStyle = '#2a2a33'; c.fillRect(0, 0, W, H);
  glow(c, 540, 600, 700, '255,230,150', 0.4);
  c.strokeStyle = '#1d1d22'; c.lineWidth = 6; c.beginPath(); c.moveTo(540, 0); c.lineTo(540, 420); c.stroke(); c.fillStyle = '#3a3a44'; c.beginPath(); c.moveTo(440, 470); c.lineTo(640, 470); c.lineTo(590, 410); c.lineTo(490, 410); c.fill(); c.fillStyle = '#fff1c4'; c.beginPath(); c.ellipse(540, 476, 90, 16, 0, 0, 7); c.fill();
  c.fillStyle = '#5a3a20'; c.fillRect(140, 1440, 800, 40); c.fillRect(160, 1480, 30, 300); c.fillRect(890, 1480, 30, 300);
  person(c, 300, 1880, 1.2, { coat: '#6a5a4a', pants: '#3a3a3a', hat: 'bowler', mustache: '#3a2a1e', face: 'shock', seed: 51 }, t);
  const st = { pose: 'thinking', x: 760, ground: 1900, s: 0.55, flip: -1, head: Math.sin(t * 2) * 0.08, alpha: 1 };
  drawHost(c, st, t); const hp = hostAt(st, 600, 470); c.fillStyle = '#f3ead4'; c.fillRect(hp[0] - 70, hp[1] - 20, 90, 110);
  tagPill(c, 'VERHÖR', 540, 300, t, C.l12p1 + 0.2, 'red', 48);
}
function shPicasso(c, t) {
  const C = CUES;
  c.fillStyle = '#2a2a33'; c.fillRect(0, 0, W, H); glow(c, 540, 700, 700, '255,230,150', 0.45);
  person(c, 540, 2360, 2.7, { ...PICASSO, face: 'shock' }, t);
  lowerThird(c, 'PABLO PICASSO', 'MALER, 29 JAHRE', t, C.picasso + 0.2);
}
function docNews(c, t) {
  const C = CUES;
  docBg(c, t, 'DIE ZEITUNGEN');
  const items = [[300, 760, -0.12, 'MONA LISA', 'GESTOHLEN!', 0], [760, 900, 0.1, 'WO IST', 'SIE?', 0.35], [460, 1260, 0.05, 'LOUVRE', 'GESCHLOSSEN', 0.7]];
  items.forEach(([x, y, rot, h1, h2, d]) => { const u = E.outBack(prog(t, C.l13 + d, C.l13 + d + 0.35), 1.6); if (u <= 0) return; c.save(); c.translate(x, y); c.scale(u, u); newspaper(c, 0, 0, 440, rot + Math.sin(t + d) * 0.02, h1, h2, 'PARIS · 1911'); c.restore(); });
}
function shQueue(c, t) {
  const C = CUES;
  parisSky(c, t, '#a8d0f0', '#e8f4ff'); louvreFacade(c, t);
  for (let k = 0; k < 10; k++) { const x = 1150 - k * 110 - ((t - C.l13p1) * 40) % 110; person(c, x, 1700 + (k % 2) * 30, 0.8, { coat: ['#3d7ac9', '#e0473c', '#2f9e44', '#6a4aa0', '#c97a4a'][k % 5], pants: '#2a2a33', hat: ['top', 'lady', 'bowler', 'cap', 'hair'][k % 5], walk: t * 5 + k, pose: 'walk', facing: 1, seed: 60 + k }, t); }
  drawHost(c, { pose: 'thinking', x: 160, ground: 1880, s: 0.45, flip: 1, alpha: 1, head: 0.08 * Math.sin(t * 2) }, t);
  tagPill(c, 'TAUSENDE', 540, 400, t, C.tausende, 'yellow', 52);
}
function shEmptyWall(c, t) {
  const C = CUES;
  gallery(c, t, '#8a2a2a');
  painting(c, 150, 600, 200, 300, 21); painting(c, 930, 600, 200, 300, 22);
  c.fillStyle = '#5a3a2a'; for (const [x, y] of [[480, 680], [600, 680], [480, 960], [600, 960]]) { c.beginPath(); c.arc(x, y, 10, 0, 7); c.fill(); }
  c.strokeStyle = 'rgba(255,255,255,0.5)'; c.setLineDash([14, 10]); c.lineWidth = 6; c.strokeRect(430, 640, 220, 360); c.setLineDash([]);
  crowd(c, t, 1500, 8, 70);
  drawHost(c, { pose: 'thinking', x: 540, ground: 1900, s: 0.45, flip: 1, alpha: 1, head: -0.15 }, t);
  tagPill(c, 'DIE LEERE STELLE', 540, 400, t, C.l13p3 + 0.3, 'red', 48);
}
function docTimeline(c, t) {
  const C = CUES;
  docBg(c, t, 'VERSCHWUNDEN');
  const u = E.inOutCubic(prog(t, C.l14 + 0.2, C.l15 - 0.2));
  const x0 = 140, x1 = 940, y = 1180;
  c.strokeStyle = 'rgba(232,226,208,0.35)'; c.lineWidth = 8; c.beginPath(); c.moveTo(x0, y); c.lineTo(x1, y); c.stroke();
  c.strokeStyle = GOLD; c.beginPath(); c.moveTo(x0, y); c.lineTo(lerp(x0, x1, u), y); c.stroke();
  for (let k = 0; k <= 28; k++) { const x = lerp(x0, x1, k / 28); c.fillStyle = 'rgba(232,226,208,0.5)'; c.fillRect(x - 1, y - (k % 12 === 4 ? 30 : 12), 3, k % 12 === 4 ? 60 : 24); }
  text(c, 'AUG 1911', x0, y + 80, { w: 800, s: 34, fill: '#e8e2d0' }); text(c, 'DEZ 1913', x1, y + 80, { w: 800, s: 34, fill: '#e8e2d0' });
  c.fillStyle = PC.red; c.beginPath(); c.arc(lerp(x0, x1, u), y, 20, 0, 7); c.fill(); glow(c, lerp(x0, x1, u), y, 70, '224,71,60', 0.5);
  text(c, `${Math.round(u * 28)}`, 540, 560, { w: 900, s: 200, fill: '#ffffff' }); text(c, 'MONATE', 540, 720, { w: 900, s: 60, fill: GOLD, ls: 8 });
  if (t > C.zwei) text(c, 'KEINE SPUR', 540, 1440, { w: 800, s: 40, fill: GOLD, ls: 6 });
}
function shAttic(c, t) {
  const C = CUES;
  c.fillStyle = lin(c, 0, 0, 0, H, [[0, '#3a2a4a'], [1, '#2a1a30']]); c.fillRect(0, 0, W, H);
  c.fillStyle = '#4a3a5a'; c.beginPath(); c.moveTo(0, 300); c.lineTo(W, 0); c.lineTo(W, 1500); c.lineTo(0, 1500); c.fill();
  c.fillStyle = '#0f1640'; c.fillRect(620, 380, 300, 340); for (let k = 0; k < 6; k++) { c.fillStyle = '#ffd98a'; c.fillRect(640 + (k % 3) * 90, 600 - Math.floor(k / 3) * 80, 20, 26); } c.fillStyle = '#f3ead4'; c.beginPath(); c.arc(860, 440, 30, 0, 7); c.fill(); c.strokeStyle = '#6a5a7a'; c.lineWidth = 14; c.strokeRect(620, 380, 300, 340);
  c.fillStyle = '#5a4030'; c.fillRect(0, 1500, W, 420);
  glow(c, 250, 1100, 300, '255,210,140', 0.6 + 0.05 * Math.sin(t * 9)); c.fillStyle = '#ffd98a'; c.beginPath(); c.moveTo(210, 1040); c.lineTo(290, 1040); c.lineTo(310, 1120); c.lineTo(190, 1120); c.fill(); c.fillStyle = '#5a3a20'; c.fillRect(130, 1140, 240, 30); c.fillRect(150, 1170, 20, 330); c.fillRect(330, 1170, 20, 330);
  const open = E.outCubic(prog(t, C.koffer - 0.2, C.koffer + 0.5));
  c.fillStyle = '#7a4a2a'; c.beginPath(); c.roundRect(500, 1400, 400, 180, 12); c.fill(); c.fillStyle = '#5a3a1a'; c.fillRect(500, 1470, 400, 14);
  c.save(); c.translate(500, 1400); c.rotate(-open * 1.2); c.fillStyle = '#8a5a3a'; c.beginPath(); c.roundRect(0, -40, 400, 40, 10); c.fill(); c.restore();
  if (open > 0.3) { c.save(); c.globalAlpha = open; c.fillStyle = '#3a2a1a'; c.fillRect(520, 1420, 360, 30); monaLisa(c, 700, 1460, 140 * open, t, false); c.restore(); glow(c, 700, 1450, 200, '255,230,150', 0.4 * open); tagPill(c, 'DOPPELTER BODEN', 640, 1280, t, C.koffer + 0.1, 'yellow', 34); }
  tagPill(c, 'SEINE WOHNUNG', 540, 260, t, C.l15 + 0.2, 'white', 42);
}
function shLetter(c, t) {
  const C = CUES;
  c.fillStyle = '#5a3a2a'; c.fillRect(0, 0, W, H); c.strokeStyle = 'rgba(0,0,0,0.15)'; c.lineWidth = 6; for (let k = 0; k < 20; k++) { c.beginPath(); c.moveTo(0, k * 100 + 30); c.bezierCurveTo(300, k * 100, 700, k * 100 + 60, W, k * 100 + 20); c.stroke(); }
  c.save(); c.translate(540, 900); c.rotate(-0.04); c.fillStyle = '#f3ead4'; c.fillRect(-340, -460, 680, 900);
  const wr = prog(t, C.l16 + 0.2, C.l16p1); c.strokeStyle = '#2a3a6a'; c.lineWidth = 4; for (let k = 0; k < 9; k++) { const len = clamp(wr * 9 - k) * 520; if (len <= 0) break; c.beginPath(); for (let i = 0; i <= 30; i++) { const x = -280 + i * len / 30, y = -340 + k * 70 + Math.sin(i * 1.7 + k) * 6; i ? c.lineTo(x, y) : c.moveTo(x, y); } c.stroke(); }
  c.restore();
  c.save(); c.translate(540 - 280 + 560 * ((wr * 9) % 1), 900 - 340 + Math.floor(wr * 9) * 70); c.rotate(0.5); c.fillStyle = '#1d1d22'; c.fillRect(-6, -200, 12, 200); c.restore();
  c.save(); c.translate(820, 1600); c.rotate(0.1); c.fillStyle = '#e8dcc0'; c.fillRect(-180, -110, 360, 220); c.strokeStyle = '#c9b48a'; c.lineWidth = 5; c.beginPath(); c.moveTo(-180, -110); c.lineTo(0, 10); c.lineTo(180, -110); c.stroke(); text(c, 'FLORENZ', 0, 60, { w: 900, s: 36, fill: '#2a3a6a' }); c.restore();
  tagPill(c, '1913', 300, 260, t, C.y1913, 'yellow', 52);
}
function docMap(c, t) {
  const C = CUES;
  docBg(c, t, 'PARIS → FLORENZ');
  const FR = [[330, 430], [420, 400], [520, 440], [600, 470], [590, 560], [560, 620], [580, 700], [540, 760], [460, 780], [380, 790], [320, 760], [300, 680], [270, 600], [220, 560], [200, 510], [260, 490]];
  const IT = [[560, 650], [620, 630], [690, 640], [720, 670], [700, 720], [740, 790], [800, 850], [860, 900], [900, 950], [940, 990], [920, 1010], [880, 990], [880, 1040], [850, 1090], [820, 1080], [830, 1030], [790, 980], [740, 930], [690, 870], [650, 800], [610, 740], [570, 700]];
  const intro = E.outCubic(prog(t, C.l16p1, C.l16p1 + 0.5));
  c.save(); c.globalAlpha = intro; c.translate(540, 1390); c.scale(1.2, 1.2); c.translate(-580, -740);
  for (const [P, col] of [[FR, 'rgba(232,226,208,0.15)'], [IT, 'rgba(232,194,122,0.22)']]) { c.fillStyle = col; c.strokeStyle = 'rgba(232,226,208,0.6)'; c.lineWidth = 3; c.beginPath(); P.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); c.closePath(); c.fill(); c.stroke(); }
  text(c, 'FRANKREICH', 390, 640, { w: 700, s: 22, fill: 'rgba(232,226,208,0.7)', ls: 3 }); text(c, 'ITALIEN', 760, 960, { w: 700, s: 22, fill: 'rgba(232,194,122,0.85)', ls: 3 });
  const a = [440, 480], b = [700, 760], u = E.inOutCubic(prog(t, C.l16p1 + 0.3, C.l17 - 0.3));
  const cp = [640, 540], pt = s => [(1 - s) * (1 - s) * a[0] + 2 * (1 - s) * s * cp[0] + s * s * b[0], (1 - s) * (1 - s) * a[1] + 2 * (1 - s) * s * cp[1] + s * s * b[1]];
  c.setLineDash([12, 9]); c.strokeStyle = PC.red; c.lineWidth = 5; c.beginPath(); for (let i = 0; i <= 40; i++) { const p = pt(i / 40 * u); i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]); } c.stroke(); c.setLineDash([]);
  for (const [p, l, dx] of [[a, 'PARIS', -80], [b, 'FLORENZ', -100]]) { c.fillStyle = GOLD; c.beginPath(); c.arc(p[0], p[1], 10, 0, 7); c.fill(); glow(c, p[0], p[1], 40, '232,194,122', 0.4); text(c, l, p[0] + dx, p[1] + 6, { w: 900, s: 26, fill: '#ffffff' }); }
  const tp = pt(u); c.fillStyle = '#ffffff'; c.beginPath(); c.roundRect(tp[0] - 22, tp[1] - 13, 44, 26, 7); c.fill(); c.fillStyle = DOCBG; c.fillRect(tp[0] - 15, tp[1] - 8, 12, 8); c.fillRect(tp[0] + 3, tp[1] - 8, 12, 8);
  c.restore();
  const y = E.outBack(prog(t, C.l16p1 + 0.1, C.l16p1 + 0.45), 1.6); c.save(); c.translate(540, 520); c.scale(y, y); text(c, '1913', 0, 0, { w: 900, s: 170, fill: '#ffffff' }); c.restore();
  if (u > 0.6) { c.save(); c.globalAlpha = clamp((u - 0.6) * 4); text(c, 'ZURÜCK NACH ITALIEN?', 540, 700, { w: 800, s: 40, fill: GOLD, ls: 3 }); c.restore(); }
}
function shSignature(c, t) {
  const C = CUES, l = C.leonardo;
  c.fillStyle = '#5a3a2a'; c.fillRect(0, 0, W, H);
  c.save(); c.translate(540, 960); c.rotate(0.03); c.fillStyle = '#f3ead4'; c.fillRect(-420, -560, 840, 1120);
  c.strokeStyle = '#9ab0c8'; c.lineWidth = 3; for (let k = 0; k < 12; k++) { c.beginPath(); for (let i = 0; i <= 30; i++) { const x = -340 + i * 22, y = -460 + k * 60 + Math.sin(i * 1.7 + k) * 5; i ? c.lineTo(x, y) : c.moveTo(x, y); } c.stroke(); }
  const u = prog(t, l - 0.1, l + 0.9); c.save(); c.beginPath(); c.rect(-300, 220, 620 * u, 200); c.clip(); c.transform(1, 0, -0.32, 1, 0, 0); text(c, 'Leonardo', 100, 320, { w: 600, s: 120, fill: '#2a3a6a' }); c.strokeStyle = '#2a3a6a'; c.lineWidth = 5; c.beginPath(); c.moveTo(-180, 380); c.quadraticCurveTo(100, 420, 360, 370); c.stroke(); c.restore();
  c.restore();
  if (t > l + 0.9) tagPill(c, 'DECKNAME', 540, 400, t, l + 0.9, 'red', 46);
}
function shFlorence(c, t) {
  const C = CUES, e = C.echt;
  c.fillStyle = lin(c, 0, 0, 0, 1500, [[0, '#f2d0a8'], [1, '#e8b888']]); c.fillRect(0, 0, W, 1500); c.fillStyle = '#8a5a3a'; c.fillRect(0, 1500, W, 420);
  c.fillStyle = '#ffffff'; c.fillRect(620, 240, 380, 500); c.fillStyle = '#8fd0ff'; c.fillRect(640, 260, 340, 460);
  c.save(); c.beginPath(); c.rect(640, 260, 340, 460); c.clip(); c.fillStyle = '#d97a4a'; c.beginPath(); c.arc(810, 640, 120, Math.PI, 0); c.fill(); c.fillRect(690, 640, 240, 120); c.fillStyle = '#f3ead4'; c.fillRect(800, 470, 20, 60); c.fillStyle = '#e8c27a'; for (let k = 0; k < 4; k++) c.fillRect(640 + k * 90, 680, 70, 80); c.restore();
  c.fillStyle = '#f3ead4'; c.beginPath(); c.roundRect(100, 1300, 520, 160, 20); c.fill(); c.fillStyle = '#c99a6a'; c.fillRect(100, 1240, 60, 220);
  monaLisa(c, 360, 1220, 180, t, false);
  person(c, 760, 1880, 1.25, { ...DEALER, face: t > e ? 'shock' : 'happy', pose: t > e ? 'up' : 'stand' }, t);
  person(c, 940, 1900, 1.2, { ...DIRECTOR, face: t > e ? 'shock' : 'neutral', pose: t > e ? 'up' : 'hold', paper: t < e, facing: -1 }, t);
  if (t > e) { const u = E.outBack(prog(t, e, e + 0.3), 2.4); c.save(); c.translate(360, 900); c.scale(u, u); c.fillStyle = '#2f9e44'; c.beginPath(); c.arc(0, 0, 80, 0, 7); c.fill(); c.strokeStyle = '#fff'; c.lineWidth = 16; c.lineCap = 'round'; c.beginPath(); c.moveTo(-34, 0); c.lineTo(-8, 28); c.lineTo(38, -26); c.stroke(); c.restore(); tagPill(c, 'ECHT!', 360, 760, t, e + 0.1, 'yellow', 56); }
  tagPill(c, 'FLORENZ', 540, 200, t, C.l18 + 0.1, 'white', 44);
  drawHost(c, { pose: 'thinking', x: 160, ground: 1900, s: 0.42, flip: 1, alpha: 1, head: 0.1, emote: t > e ? '!' : null, emoteU: prog(t, e, e + 0.2) }, t);
}
function shBack(c, t) {
  const C = CUES, s = C.stempel;
  c.fillStyle = '#c9a878'; c.fillRect(0, 0, W, H);
  c.strokeStyle = 'rgba(120,80,40,0.35)'; c.lineWidth = 5; for (let k = 0; k < 30; k++) { c.beginPath(); c.moveTo(0, k * 70); c.bezierCurveTo(300, k * 70 + 20 * Math.sin(k), 700, k * 70 - 20, W, k * 70 + 10); c.stroke(); }
  c.save(); c.translate(540, 1300); c.rotate(-0.08); c.strokeStyle = '#3a2a6a'; c.lineWidth = 10; c.beginPath(); c.ellipse(0, 0, 220, 130, 0, 0, 7); c.stroke(); text(c, 'MUSÉE', 0, -30, { w: 900, s: 56, fill: '#3a2a6a', ls: 6 }); text(c, 'DU LOUVRE', 0, 40, { w: 900, s: 50, fill: '#3a2a6a', ls: 4 }); c.restore();
  const mx = lerp(900, 560, E.inOutCubic(prog(t, C.l18p1, s + 0.5))), my = lerp(1650, 1300, E.inOutCubic(prog(t, C.l18p1, s + 0.5)));
  c.strokeStyle = '#3a2a1a'; c.lineWidth = 26; c.lineCap = 'round'; c.beginPath(); c.moveTo(mx + 150, my + 150); c.lineTo(mx + 300, my + 300); c.stroke();
  c.strokeStyle = GOLD; c.lineWidth = 16; c.fillStyle = 'rgba(200,235,255,0.25)'; c.beginPath(); c.arc(mx, my, 200, 0, 7); c.fill(); c.stroke();
  tagPill(c, 'RÜCKSEITE', 540, 360, t, C.l18p1 + 0.2, 'white', 44);
  if (t > s) tagPill(c, 'STEMPEL DES LOUVRE', 540, 560, t, s + 0.3, 'yellow', 48);
}
function shArrest(c, t) {
  const C = CUES, v = C.verhaftet;
  c.fillStyle = lin(c, 0, 0, 0, 1500, [[0, '#f2d0a8'], [1, '#e8b888']]); c.fillRect(0, 0, W, 1500); c.fillStyle = '#8a5a3a'; c.fillRect(0, 1500, W, 420);
  c.fillStyle = '#c97a4a'; c.fillRect(0, 300, 160, 1200); c.fillRect(920, 300, 160, 1200);
  person(c, 540, 1880, 1.4, { ...PER, coat: '#4a4a52', face: 'shock', pose: t > v ? 'shrug' : 'stand' }, t);
  for (const [x, f] of [[260, 1], [820, -1]]) person(c, x, 1880, 1.3, { ...POLICE, coat: '#2a3a5a', pose: t > v ? 'point' : 'stand', facing: f, seed: 70 + x }, t);
  if (t > v + 0.5) { c.strokeStyle = '#c9ced6'; c.lineWidth = 10; c.beginPath(); c.arc(500, 1880 - 190 * 1.4, 26, 0, 7); c.arc(580, 1880 - 190 * 1.4, 26, 0, 7); c.stroke(); c.beginPath(); c.moveTo(526, 1880 - 190 * 1.4); c.lineTo(554, 1880 - 190 * 1.4); c.stroke(); }
  tagPill(c, 'VERHAFTET', 540, 380, t, v, 'red', 54);
  drawHost(c, { pose: 'serious', x: 960, ground: 1910, s: 0.4, flip: -1, head: Math.sin(t * 3) * 0.06, alpha: 1 }, t);
}
function shPatriot(c, t) {
  const C = CUES;
  c.fillStyle = '#ffffff'; c.fillRect(0, 0, W, H);
  const wave = k => Math.sin(t * 3 + k) * 20;
  for (const [x, col] of [[0, '#2f9e44'], [360, '#ffffff'], [720, '#e0473c']]) { c.fillStyle = col; c.beginPath(); c.moveTo(x, 0); c.lineTo(x + 360, 0); for (let y = 0; y <= H; y += 80) c.lineTo(x + 360 + wave(y * 0.01), y); c.lineTo(x, H); c.fill(); }
  c.fillStyle = 'rgba(255,255,255,0.35)'; c.fillRect(0, 0, W, H);
  person(c, 540, 2100, 2.3, { ...PER, coat: '#4a4a52', face: 'happy', pose: 'up', talk: 0.6 }, t);
  c.save(); c.translate(540, 560); c.scale(1.8, 1.8); bubble(c, 'FÜR ITALIEN!', 0, 0, t, C.italien, -40); c.restore();
}
function shPrison(c, t) {
  const C = CUES, g = C.gefaengnis;
  c.fillStyle = '#5a5a62'; c.fillRect(0, 0, W, H); c.fillStyle = '#4a4a52'; for (let k = 0; k < 12; k++) for (let j = 0; j < 20; j++) c.fillRect(k * 92 + (j % 2) * 46, j * 98, 88, 94);
  c.fillStyle = 'rgba(0,0,0,0.25)'; c.fillRect(0, 0, W, H);
  c.fillStyle = '#ffffff'; for (let k = 0; k < 7; k++) { if (t < g + 0.4 + k * 0.15) break; c.fillRect(160 + k * 34, 560, 10, 90); if (k === 4) { c.save(); c.translate(160, 610); c.rotate(-0.4); c.fillRect(0, 0, 170, 10); c.restore(); } }
  person(c, 540, 1880, 1.35, { ...PER, coat: '#c9c2a8', pants: '#c9c2a8', face: 'neutral', pose: 'stand' }, t);
  c.fillStyle = '#2b2b30'; for (let k = 0; k < 9; k++) c.fillRect(40 + k * 120, 0, 22, H); c.fillRect(0, 1100, W, 26);
  drawHost(c, { pose: 'serious', x: 950, ground: 1910, s: 0.42, flip: -1, alpha: 1, head: -0.08 }, t);
  tagPill(c, 'NUR EINIGE MONATE', 540, 330, t, g + 0.2, 'yellow', 46);
}
function shExperts(c, t) {
  const C = CUES;
  gallery(c, t, '#6a5a3a');
  c.fillStyle = 'rgba(120,90,40,0.3)'; c.fillRect(0, 0, W, H);
  monaLisa(c, 540, 760, 220, t);
  person(c, 300, 1860, 1.2, { coat: '#3a3a44', pants: '#2a2a2a', hat: 'top', mustache: '#d0d0d0', glasses: true, pose: 'point', seed: 81 }, t);
  person(c, 760, 1860, 1.15, { coat: '#5a4a3a', pants: '#2a2a2a', hat: 'bowler', beard: '#8a6a4a', pose: 'hold', paper: true, seed: 82 }, t);
  tagPill(c, 'VORHER: NUR EXPERTEN', 540, 300, t, C.experten, 'white', 44);
  text(c, 'VOR 1911', 540, 1960 - 120, { w: 800, s: 34, fill: '#f3ead4', ls: 6 });
}
function shFamous(c, t) {
  const C = CUES, b = C.beruehmt;
  c.fillStyle = '#c9c4ba'; c.fillRect(0, 0, W, 1450); c.fillStyle = '#9a8a7a'; c.fillRect(0, 1450, W, 470);
  c.fillStyle = 'rgba(200,235,255,0.35)'; c.fillRect(380, 440, 320, 460); monaLisa(c, 540, 670, 200, t);
  c.strokeStyle = '#5a5a62'; c.lineWidth = 6; c.beginPath(); c.moveTo(80, 1150); c.lineTo(1000, 1150); c.stroke();
  crowd(c, t, 1260, 12, 90);
  for (let k = 0; k < 10; k++) { const x = 100 + k * 95, y = 1150 + Math.sin(t * 2 + k) * 10 - (k % 3) * 40; c.fillStyle = '#1d1d22'; c.beginPath(); c.roundRect(x - 22, y - 40, 44, 76, 8); c.fill(); if (((t * 2 + k * 0.37) % 1) < 0.08) glow(c, x, y - 20, 80, '255,255,255', 0.9); }
  const st = { pose: 'thumbsup', x: 900, ground: 1910, s: 0.45, flip: -1, alpha: 1, head: Math.sin(t * 3) * 0.06, emote: t > b + 0.8 ? 'sparkle' : null, emoteU: prog(t, b + 0.8, b + 1.0) };
  drawHost(c, st, t); const hp = hostAt(st, 805, 470); c.fillStyle = '#1d1d22'; c.beginPath(); c.roundRect(hp[0] - 20, hp[1] - 90, 40, 70, 8); c.fill();
  if (t > b) { const u = E.outBack(prog(t, b, b + 0.3), 2); c.save(); c.translate(540, 260); c.scale(u, u); text(c, 'DAS BERÜHMTESTE', 0, -40, { w: 900, s: 70, fill: '#1d1d22' }); text(c, 'GEMÄLDE DER WELT', 0, 40, { w: 900, s: 70, fill: PC.red }); c.restore(); }
  tagPill(c, 'HEUTE', 190, 470, t, C.l22 + 0.2, 'white', 40);
}

// ------------------------------------------------------------------ frame: hard cuts, slow camera push on every shot
function shake(t) {
  let x = 0, y = 0;
  for (const [cue, amp] of [[CUES.haken + 0.7, 6], [CUES.weg + 0.4, 9], [CUES.zu + 0.45, 6], [CUES.gefaengnis + 0.75, 6]]) {
    if (t >= cue && t < cue + 0.8) { const k = amp * Math.exp(-(t - cue) / 0.13); x += k * noise1(t * 40 + cue * 10); y += k * noise1(t * 43 + cue * 20 + 7); }
  }
  return [x, y];
}
window.renderFrame = function (i) {
  const t = i / FPS;
  const c = ctx;
  c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.filter = 'none'; c.globalCompositeOperation = 'source-over';
  let k = 0; while (k + 1 < SHOTS.length && t >= SHOTS[k + 1].a) k++;
  const sh = SHOTS[k], u = prog(t, sh.a, sh.b), z = lerp(sh.z[0], sh.z[1], E.inOutCubic(u));
  const [sx, sy] = shake(t);
  c.save(); c.translate(sh.f[0] + sx, sh.f[1] + sy); c.scale(z, z); c.translate(-sh.f[0], -sh.f[1]);
  sh.draw(c, t, t - sh.a);
  c.restore();
  if (k > 0 && t - sh.a < 2 / FPS) { c.fillStyle = 'rgba(255,255,255,0.08)'; c.fillRect(0, 0, W, H); }
  const vg = c.createRadialGradient(540, 900, 560, 540, 900, 1300); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(0,0,0,0.28)');
  c.fillStyle = vg; c.fillRect(0, 0, W, H);
  drawCaptions(c, t);
  drawGrainVignette(c, t);
  return t;
};
