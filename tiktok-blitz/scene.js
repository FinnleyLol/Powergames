/* Siebenmal vom Blitz getroffen (German TikTok short, flat style, hard cuts): renderFrame(i) draws frame i. */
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


// ================================================================== Roy Sullivan, struck by lightning seven times (90 s)
function hostAt(st, ox, oy) { return [st.x + (st.flip || 1) * st.s * (ox - 512), st.ground - (st.air || 0) - st.s * (1522 - oy) * (st.sy || 1)]; }
const ROY = { coat: '#9a9a78', pants: '#3f5236', hat: 'ranger', buttons: true, seed: 5 };
const ROYBARE = { ...ROY, hat: 'hair', hairCol: '#5a4a3a' };
const WIFE = { coat: '#d96a8a', dress: '#d96a8a', pants: '#2a2a33', hat: 'hair', hairCol: '#8a5a3a', seed: 21 };
const ACC = '#ffd23f', DOCBG = '#101318';
const _hatOrig = hat;
hat = function (c, type, o) {
  if (type !== 'ranger') return _hatOrig(c, type, o);
  c.fillStyle = '#b08a4a'; c.beginPath(); c.ellipse(0, -460, 112, 13, 0, 0, 7); c.fill();
  c.beginPath(); c.moveTo(-54, -460); c.lineTo(-40, -528); c.lineTo(-14, -512); c.lineTo(0, -538); c.lineTo(14, -512); c.lineTo(40, -528); c.lineTo(54, -460); c.closePath(); c.fill();
  c.fillStyle = '#5a3a1a'; c.fillRect(-52, -478, 104, 12);
};
function strikesJS(C) {
  return { s0: C.l0p1 - 0.16, s42: C.l4p1 - 0.12, s69: C.l6p1 - 0.15, s70: C.l7p1 - 0.15, s72: C.l8p1 - 0.15, s76: C.l11p1 - 0.15, s77: C.l11p2 - 0.15, sfrau: C.l12p1 - 0.15, s15: C.l15 - 0.35 };
}
let ST = {};

// ----- weather & light
function bolt(c, x0, y0, x1, y1, seed, w = 10, a = 1) {
  const R = rng(seed), N = 12, dx = x1 - x0, dy = y1 - y0, L = Math.hypot(dx, dy), nx = -dy / L, ny = dx / L, pts = [[x0, y0]];
  for (let i = 1; i < N; i++) { const u = i / N, off = (R() - 0.5) * L * 0.13; pts.push([x0 + dx * u + nx * off, y0 + dy * u + ny * off]); }
  pts.push([x1, y1]);
  const paths = [pts];
  for (let b = 0; b < 3; b++) { const i0 = 2 + Math.floor(R() * (N - 5)); let q = pts[i0]; const sd = R() > 0.5 ? 1 : -1, br = [q]; for (let k = 0; k < 4; k++) { q = [q[0] + (dx / N) * 1.1 + sd * nx * L * 0.05 * (1 + R()), q[1] + (dy / N) * 1.1 + sd * ny * L * 0.05 * (1 + R())]; br.push(q); } paths.push(br); }
  c.save(); c.globalAlpha *= a; c.lineJoin = 'round'; c.lineCap = 'round';
  for (const [lw, col] of [[w * 6, 'rgba(160,180,255,0.18)'], [w * 2.4, 'rgba(200,215,255,0.55)'], [w, '#ffffff']]) {
    paths.forEach((P, k) => { c.strokeStyle = col; c.lineWidth = k ? lw * 0.45 : lw; c.beginPath(); P.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); c.stroke(); });
  }
  c.restore();
  glow(c, x1, y1, 160, '220,230,255', 0.7 * a);
}
function boltAt(c, t, ts, x0, y0, x1, y1, seed, w = 10) {
  const d = t - ts; if (d < -0.02 || d > 0.36) return false;
  const on = d < 0.11 || (d > 0.15 && d < 0.22) || (d > 0.27 && d < 0.32);
  if (on) bolt(c, x0, y0, x1, y1, seed + (d > 0.15 ? 1 : 0), w, 1 - d * 1.5);
  return true;
}
function flashFx(c, t, ts, k = 0.85) {
  const d = t - ts; if (d < 0 || d > 0.45) return;
  const a = k * (d < 0.04 ? 1 : Math.exp(-(d - 0.04) / 0.09)) * (d > 0.15 && d < 0.2 ? 0.4 : 1);
  c.save(); c.fillStyle = `rgba(235,240,255,${a})`; c.fillRect(-W, -H, 3 * W, 3 * H); c.restore();
}
function stormSky(c, t, top, bottom, h = 1400, cloud = '#3a3550') {
  c.fillStyle = lin(c, 0, 0, 0, h, [[0, top], [1, bottom]]); c.fillRect(0, 0, W, h);
  for (let k = 0; k < 6; k++) { const x = ((k * 260 + t * (14 + 5 * (k % 3))) % 1500) - 250; flatCloud(c, x, 140 + (k % 3) * 120, 420, cloud); }
}
function rainFx(c, t, n = 90, col = 'rgba(200,215,255,0.45)', len = 46, ang = 0.18) {
  const R = rng(5); c.strokeStyle = col; c.lineWidth = 3; c.beginPath();
  for (let k = 0; k < n; k++) { const x0 = R() * 1400 - 200, sp = 1500 + R() * 700, y = ((R() * 2200 + t * sp) % 2200) - 140, x = x0 + y * ang; c.moveTo(x, y); c.lineTo(x + len * ang, y + len); }
  c.stroke();
}
function ridges(c, t, cols, y0, amp = 90, step = 120) {
  cols.forEach((col, i) => {
    const base = y0 + i * step; c.fillStyle = col; c.beginPath(); c.moveTo(0, H);
    for (let x = 0; x <= W; x += 20) c.lineTo(x, base - (noise1(x * 0.004 + i * 7.3 + t * 0.02 * (i + 1)) + 1) * amp * (1 - i * 0.15));
    c.lineTo(W, H); c.closePath(); c.fill();
  });
}
function pine(c, x, ground, h, col) { c.fillStyle = col; for (let k = 0; k < 3; k++) { const w = h * (0.42 - k * 0.1), y = ground - k * h * 0.28; c.beginPath(); c.moveTo(x - w, y); c.lineTo(x, y - h * 0.45); c.lineTo(x + w, y); c.fill(); } c.fillRect(x - h * 0.04, ground, h * 0.08, h * 0.08); }
function flames(c, x, y, s, t) {
  for (const [col, k] of [['#ff5a1f', 1], ['#ffb000', 0.7], ['#fff1a8', 0.4]]) {
    c.fillStyle = col;
    for (let i = -2; i <= 2; i++) { const h = s * k * (110 + 40 * Math.sin(t * 17 + i * 1.7)) * (1 - Math.abs(i) * 0.18), w = s * k * 36, ox = i * s * 26 * k; c.beginPath(); c.moveTo(x + ox, y - h); c.quadraticCurveTo(x + ox + w, y - h * 0.3, x + ox, y); c.quadraticCurveTo(x + ox - w, y - h * 0.3, x + ox, y - h); c.fill(); }
  }
  glow(c, x, y - s * 60, s * 200, '255,170,60', 0.5);
}
function smokeFx(c, x, y, t, n = 6, s = 1, col = '120,120,130') {
  for (let k = 0; k < n; k++) { const u = (t * 0.7 + k / n) % 1; c.fillStyle = `rgba(${col},${0.5 * (1 - u)})`; c.beginPath(); c.arc(x + Math.sin(k * 2 + t * 2) * 24 * s, y - u * 220 * s, (16 + u * 40) * s, 0, 7); c.fill(); }
}
function car60(c, x, ground, s, col, t, facing = 1, label = '') {
  c.save(); c.fillStyle = 'rgba(0,0,0,0.22)'; c.beginPath(); c.ellipse(x, ground, 250 * s, 16 * s, 0, 0, 7); c.fill();
  c.translate(x, ground); c.scale(s * facing, s);
  c.fillStyle = col; c.beginPath(); c.moveTo(-120, -120); c.lineTo(-80, -195); c.lineTo(90, -195); c.lineTo(140, -120); c.fill();
  c.fillStyle = '#bfe3f2'; c.beginPath(); c.moveTo(-100, -125); c.lineTo(-70, -182); c.lineTo(0, -182); c.lineTo(0, -125); c.fill(); c.beginPath(); c.moveTo(12, -125); c.lineTo(12, -182); c.lineTo(84, -182); c.lineTo(122, -125); c.fill();
  c.fillStyle = col; c.beginPath(); c.roundRect(-230, -135, 460, 95, 30); c.fill();
  c.fillStyle = 'rgba(255,255,255,0.18)'; c.fillRect(-220, -112, 440, 10);
  c.fillStyle = '#d0d4da'; c.fillRect(-238, -60, 40, 18); c.fillRect(198, -60, 40, 18);
  c.fillStyle = '#ffe9a0'; c.beginPath(); c.arc(222, -100, 12, 0, 7); c.fill();
  if (label) text(c, label, 0, -78, { w: 900, s: 30, fill: '#f3ead4' });
  for (const wx of [-135, 135]) { c.fillStyle = '#1d1d22'; c.beginPath(); c.arc(wx, -40, 42, 0, 7); c.fill(); c.fillStyle = '#9aa1a8'; c.beginPath(); c.arc(wx, -40, 18, 0, 7); c.fill(); c.strokeStyle = '#5a5f66'; c.lineWidth = 4; const r = t * 12; c.beginPath(); c.moveTo(wx + Math.cos(r) * 18, -40 + Math.sin(r) * 18); c.lineTo(wx - Math.cos(r) * 18, -40 - Math.sin(r) * 18); c.stroke(); }
  c.restore();
}
function lookout(c, x, ground, h) {
  c.strokeStyle = '#5a3a20'; c.lineWidth = 14;
  c.beginPath(); c.moveTo(x - 110, ground); c.lineTo(x - 60, ground - h); c.moveTo(x + 110, ground); c.lineTo(x + 60, ground - h); c.stroke();
  c.lineWidth = 6; for (let k = 0; k < 5; k++) { const y0 = ground - k * h / 5, y1 = ground - (k + 1) * h / 5, w0 = 110 - k * 10, w1 = 110 - (k + 1) * 10; c.beginPath(); c.moveTo(x - w0, y0); c.lineTo(x + w1, y1); c.moveTo(x + w0, y0); c.lineTo(x - w1, y1); c.stroke(); }
  c.fillStyle = '#c9b48a'; c.fillRect(x - 100, ground - h - 130, 200, 130); c.fillStyle = '#2a3a4a'; c.fillRect(x - 86, ground - h - 116, 172, 64);
  c.fillStyle = '#7a3a2a'; c.beginPath(); c.moveTo(x - 120, ground - h - 130); c.lineTo(x, ground - h - 200); c.lineTo(x + 120, ground - h - 130); c.fill();
  c.strokeStyle = '#3a3a40'; c.lineWidth = 5; c.beginPath(); c.moveTo(x, ground - h - 200); c.lineTo(x, ground - h - 260); c.stroke();
}
function deer(c, x, ground, s, t, facing = 1) {
  c.save(); c.translate(x, ground); c.scale(s * facing, s); const g = Math.sin(t * 1.3) > 0.3 ? 1 : 0, nod = g ? 0.9 : 0;
  c.fillStyle = '#a8703a'; c.strokeStyle = '#a8703a'; c.lineWidth = 10; c.lineCap = 'round';
  for (const lx of [-50, -30, 40, 60]) { c.beginPath(); c.moveTo(lx, -90); c.lineTo(lx + 4, 0); c.stroke(); }
  c.beginPath(); c.ellipse(0, -110, 80, 38, 0, 0, 7); c.fill(); c.fillStyle = '#f3ead4'; c.beginPath(); c.ellipse(-80, -118, 12, 16, 0, 0, 7); c.fill();
  c.save(); c.translate(62, -130); c.rotate(nod); c.fillStyle = '#a8703a'; c.beginPath(); c.moveTo(-14, 10); c.lineTo(14, 0); c.lineTo(26, -70); c.lineTo(4, -70); c.fill(); c.beginPath(); c.ellipse(28, -78, 30, 16, 0.3, 0, 7); c.fill(); c.beginPath(); c.ellipse(8, -98, 8, 18, -0.4, 0, 7); c.fill(); c.fillStyle = '#1d1d22'; c.beginPath(); c.arc(28, -82, 4, 0, 7); c.fill(); c.restore();
  c.restore();
}
function iconBolt(c, x, y, s, col = ACC) { c.save(); c.translate(x, y); c.scale(s, s); c.fillStyle = col; c.beginPath(); c.moveTo(8, -40); c.lineTo(-18, 6); c.lineTo(0, 6); c.lineTo(-8, 40); c.lineTo(20, -8); c.lineTo(2, -8); c.lineTo(14, -40); c.closePath(); c.fill(); c.restore(); }
function bucket(c, x, y, s, tilt = 0) { c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s); c.fillStyle = '#9aa1a8'; c.beginPath(); c.moveTo(-50, -70); c.lineTo(50, -70); c.lineTo(38, 0); c.lineTo(-38, 0); c.fill(); c.fillStyle = '#5aa9e6'; c.beginPath(); c.ellipse(0, -70, 50, 12, 0, 0, 7); c.fill(); c.strokeStyle = '#5a5f66'; c.lineWidth = 5; c.beginPath(); c.arc(0, -70, 52, Math.PI, 0); c.stroke(); c.restore(); }
function docBg(c, t, title) {
  c.fillStyle = DOCBG; c.fillRect(0, 0, W, H);
  c.strokeStyle = 'rgba(255,210,63,0.06)'; c.lineWidth = 2; for (let x = 0; x < W; x += 60) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, H); c.stroke(); } for (let y = 0; y < H; y += 60) { c.beginPath(); c.moveTo(0, y); c.lineTo(W, y); c.stroke(); }
  if (title) { c.fillStyle = ACC; c.fillRect(80, 200, 6, 60); text(c, title, 104, 232, { w: 800, s: 34, fill: '#e8e8e8', align: 'left', ls: 4 }); }
}
function lowerThird(c, name, role, t, t0, y = 1560) {
  if (t < t0) return; const u = E.outCubic(prog(t, t0, t0 + 0.4));
  c.save(); c.globalAlpha = u; c.translate(-80 * (1 - u), 0);
  c.fillStyle = 'rgba(16,19,24,0.9)'; c.fillRect(60, y - 60, 720 * u, 130); c.fillStyle = ACC; c.fillRect(60, y - 60, 10, 130);
  text(c, name, 100, y - 14, { w: 900, s: 46, fill: '#ffffff', align: 'left' }); text(c, role, 100, y + 40, { w: 700, s: 30, fill: ACC, align: 'left', ls: 2 });
  c.restore();
}
function grass(c, y, col1, col2) { c.fillStyle = col1; c.fillRect(0, y, W, H - y); c.fillStyle = col2; const R = rng(9); for (let k = 0; k < 60; k++) { const x = R() * W, yy = y + 20 + R() * (H - y - 20); c.beginPath(); c.moveTo(x - 6, yy); c.lineTo(x, yy - 18); c.lineTo(x + 6, yy); c.fill(); } }
function checkPop(c, x, y, r, t, t0) { if (t < t0) return; const u = E.outBack(prog(t, t0, t0 + 0.25), 2.2); c.save(); c.translate(x, y); c.scale(u, u); c.fillStyle = '#ffffff'; c.beginPath(); c.arc(0, 0, r * 1.3, 0, 7); c.fill(); iconCheck(c, 0, 0, r, '#2f9e44'); c.restore(); }

// ------------------------------------------------------------------ init
window.init = async function () {
  TL = await (await fetch('build/timeline.json')).json();
  CUES = TL.cues; FPS = TL.fps; DUR = TL.duration;
  await document.fonts.load(font(900, 60)); await document.fonts.load(font(800, 60)); await document.fonts.load(font(600, 60));
  await prepCharacter(); prepRig();
  SPR.grain = makeGrain(); SPR.dot = makeSnowSprite();
  WORDS = TL.lines.flatMap(l => l.phrases.flatMap(p => p.words));
  const C = CUES; ST = strikesJS(C);
  SHOTS = [
    { a: 0, draw: shField, f: [540, 1100], z: [1.0, 1.05] },
    { a: C.l0p1, draw: docOdds, f: [540, 960], z: [1.0, 1.04] },
    { a: C.l1, draw: shRoy, f: [540, 1100], z: [1.0, 1.06] },
    { a: C.l1p1, draw: shSurvived, f: [540, 1100], z: [1.0, 1.06] },
    { a: C.l2, draw: shOdds, f: [540, 1100], z: [1.0, 1.05] },
    { a: C.l2p1, draw: shOdds, f: [540, 800], z: [1.3, 1.38] },
    { a: C.l3, draw: shPark, f: [540, 1100], z: [1.0, 1.05] },
    { a: C.l3p1, draw: docMapUS, f: [540, 960], z: [1.0, 1.04] },
    { a: C.l4, draw: shTower, f: [540, 1000], z: [1.0, 1.05] },
    { a: C.l4p1, draw: shTower, f: [700, 640], z: [1.7, 1.8] },
    { a: C.l4p2, draw: shToe, f: [540, 1100], z: [1.0, 1.06] },
    { a: C.l5, draw: docGap, f: [540, 960], z: [1.0, 1.04] },
    { a: C.l6, draw: shRoad, f: [540, 1100], z: [1.0, 1.05] },
    { a: C.l6p1, draw: shBrows, f: [540, 1200], z: [1.0, 1.06] },
    { a: C.l7, draw: shGarden, f: [540, 1100], z: [1.0, 1.05] },
    { a: C.l7p1, draw: shShoulder, f: [540, 1200], z: [1.0, 1.06] },
    { a: C.l8, draw: shStation, f: [540, 1100], z: [1.0, 1.05] },
    { a: C.l8p1, draw: shHairFire, f: [540, 1100], z: [1.0, 1.06] },
    { a: C.l9, draw: shBucket, f: [540, 1100], z: [1.0, 1.05] },
    { a: C.l10p1, draw: shAgain, f: [540, 1100], z: [1.0, 1.06] },
    { a: C.l10p2, draw: shSplash, f: [540, 1100], z: [1.0, 1.06] },
    { a: C.l11, draw: shCamp, f: [540, 1100], z: [1.0, 1.05] },
    { a: C.l11p1, draw: shLake, f: [540, 1100], z: [1.0, 1.05] },
    { a: C.l11p2, draw: shBandage, f: [540, 1100], z: [1.0, 1.06] },
    { a: C.l12, draw: shLaundry, f: [540, 1100], z: [1.0, 1.05] },
    { a: C.l12p1, draw: shLaundry, f: [640, 1300], z: [1.5, 1.6] },
    { a: C.l13, draw: docSeven, f: [540, 960], z: [1.0, 1.04] },
    { a: C.l14, draw: shPicnic, f: [540, 1100], z: [1.0, 1.04] },
    { a: C.l14p1, draw: shPicnic, f: [540, 1450], z: [1.35, 1.42] },
    { a: C.l15, draw: shBigBolt, f: [540, 960], z: [1.0, 1.06] },
    { a: C.l15p1, draw: docHeat, f: [540, 960], z: [1.0, 1.04] },
    { a: C.l16, draw: shSlowmo, f: [540, 1100], z: [1.0, 1.06] },
    { a: C.l17, draw: shTen, f: [540, 1100], z: [1.0, 1.05] },
    { a: C.l17p1, draw: shHospital, f: [540, 1100], z: [1.0, 1.06] },
    { a: C.l18, draw: shBook, f: [540, 1000], z: [1.0, 1.08] },
    { a: C.l18p1, draw: shFinale, f: [540, 1100], z: [1.0, 1.06] },
  ];
  SHOTS.forEach((s, i) => (s.b = i + 1 < SHOTS.length ? SHOTS[i + 1].a : DUR + 1));
  return { frames: Math.round(DUR * FPS) };
};

// ------------------------------------------------------------------ shots
const WALK0 = [0.1, 1.1, 0.25];
function shField(c, t) {
  const C = CUES;
  stormSky(c, t, '#2a2347', '#8a6aa8', 1300, '#3a3058');
  ridges(c, t, ['#4a3f6a', '#3a3258'], 1180, 50, 70);
  grass(c, 1300, '#4a6a4a', '#3d5a3d');
  c.fillStyle = '#2a3a2a'; c.fillRect(812, 1050, 16, 200); c.beginPath(); c.arc(820, 1020, 70, 0, 7); c.fill();
  boltAt(c, t, ST.s0, 760, -40, 820, 1000, 3, 12);
  rainFx(c, t, 80);
  const w0 = walk(t, WALK0[0], WALK0[1], -160, 330, WALK0[2]);
  const st = { pose: t > C.blitz + 0.2 ? 'thinking' : 'serious', x: w0.x, ground: 1860, s: 0.56, flip: 1, air: w0.bob, lean: w0.lean, head: t > C.blitz ? -0.15 : 0, alpha: 1, emote: t > ST.s0 ? '!' : null, emoteU: prog(t, ST.s0, ST.s0 + 0.2) };
  drawHost(c, st, t); dust(c, w0.x, 1860, t, [0.1, 0.35, 0.6, 0.85, 1.1]);
  tagPill(c, 'BLITZ', 820, 760, t, C.blitz, 'yellow', 52);
  flashFx(c, t, ST.s0);
}
function docOdds(c, t) {
  const C = CUES; docBg(c, t, 'CHANCE PRO JAHR');
  const z = lerp(3.2, 1, E.outCubic(prog(t, C.l0p1, C.million + 0.2)));
  c.save(); c.translate(540, 1420); c.scale(z, z);
  const cols = 34, rows = 22, gx = 26; c.fillStyle = 'rgba(232,232,232,0.35)';
  for (let j = 0; j < rows; j++) for (let i = 0; i < cols; i++) { c.beginPath(); c.arc((i - (cols - 1) / 2) * gx, (j - (rows - 1) / 2) * gx, 6, 0, 7); c.fill(); }
  c.restore();
  if (t > C.million) { const p = prog(t, C.million, C.million + 0.4); c.fillStyle = ACC; c.beginPath(); c.arc(540 + 5 * 26 * z, 1420 + 3 * 26 * z, 9 * z, 0, 7); c.fill(); c.strokeStyle = ACC; c.lineWidth = 5; c.globalAlpha = 1 - ((t * 1.5) % 1); c.beginPath(); c.arc(540 + 5 * 26 * z, 1420 + 3 * 26 * z, 20 + ((t * 1.5) % 1) * 60, 0, 7); c.stroke(); c.globalAlpha = 1; void p; }
  const u = E.outBack(prog(t, C.l0p1 + 0.1, C.l0p1 + 0.5), 1.6); c.save(); c.translate(540, 520); c.scale(u, u); text(c, '1 : 1.000.000', 0, 0, { w: 900, s: 120, fill: '#ffffff' }); c.restore();
  if (t > C.million) text(c, 'EINER VON EINER MILLION', 540, 680, { w: 800, s: 38, fill: ACC, ls: 4 });
}
function shRoy(c, t) {
  const C = CUES;
  c.fillStyle = lin(c, 0, 0, 0, H, [[0, '#9cc7e8'], [1, '#e8f2fa']]); c.fillRect(0, 0, W, H);
  ridges(c, t, ['#8aa8c8', '#6a8ab0', '#4f6f94'], 1250, 90, 140);
  person(c, 540, 2350, 2.5, { ...ROY, face: 'happy' }, t);
  lowerThird(c, 'ROY SULLIVAN', 'PARKRANGER, USA', t, C.roy + 0.1, 1760);
  for (let k = 0; k < 7; k++) { const t0 = C.sieben + k * 0.09; if (t < t0) continue; const u = E.outBack(prog(t, t0, t0 + 0.25), 2.2); c.save(); c.translate(150 + k * 130, 430); c.scale(u, u); c.fillStyle = 'rgba(16,19,24,0.85)'; c.beginPath(); c.arc(0, 0, 54, 0, 7); c.fill(); iconBolt(c, 0, 0, 1.0); c.restore(); }
  if (t > C.sieben) text(c, '7× GETROFFEN', 540, 300, { w: 900, s: 64, fill: '#ffffff', stroke: '#101318', sw: 10 });
}
function shSurvived(c, t) {
  const C = CUES, u1 = C.ueberlebt1;
  c.fillStyle = lin(c, 0, 0, 0, H, [[0, '#9cc7e8'], [1, '#e8f2fa']]); c.fillRect(0, 0, W, H);
  ridges(c, t, ['#8aa8c8', '#6a8ab0'], 1250, 90, 140);
  grass(c, 1500, '#5a8a4a', '#4a7a3a');
  for (let k = 0; k < 5; k++) pine(c, 80 + k * 240, 1520, 260, '#2f5a3a');
  person(c, 420, 1860, 1.4, { ...ROY, face: 'happy', pose: t > u1 ? 'up' : 'stand' }, t);
  c.fillStyle = 'rgba(40,40,40,0.45)'; c.beginPath(); c.ellipse(390, 1860 - 400 * 1.4, 14, 8, 0, 0, 7); c.ellipse(455, 1860 - 390 * 1.4, 12, 7, 0, 0, 7); c.fill();
  smokeFx(c, 420, 1860 - 540 * 1.4, t, 4, 0.6);
  drawHost(c, { pose: t > u1 ? 'thumbsup' : 'thinking', x: 830, ground: 1880, s: 0.5, flip: -1, alpha: 1, head: Math.sin(t * 3) * 0.06, emote: t > C.l1p1 + 0.2 && t < u1 ? '!' : null, emoteU: prog(t, C.l1p1 + 0.2, C.l1p1 + 0.4) }, t);
  if (t > u1) { const u = E.outBack(prog(t, u1, u1 + 0.25), 2.5); c.save(); c.translate(540, 480); c.rotate(-0.12); c.scale(u, u); c.strokeStyle = '#2f9e44'; c.lineWidth = 12; c.strokeRect(-300, -80, 600, 160); text(c, 'ÜBERLEBT', 0, 6, { w: 900, s: 100, fill: '#2f9e44' }); c.restore(); }
}
function shOdds(c, t) {
  const C = CUES, um = C.unmoeglich;
  c.fillStyle = lin(c, 0, 0, 0, H, [[0, '#1e2a4a'], [1, '#4a5a8a']]); c.fillRect(0, 0, W, H);
  const R = rng(3); for (let k = 0; k < 7; k++) { const x = k * 160 - 20, h = 500 + R() * 400; c.fillStyle = '#26345a'; c.fillRect(x, 1500 - h, 150, h); for (let j = 0; j < 8; j++) for (let i = 0; i < 3; i++) if (R() > 0.55) { c.fillStyle = '#ffd98a'; c.fillRect(x + 18 + i * 44, 1500 - h + 30 + j * 60, 26, 34); } }
  c.fillStyle = '#2a2f3a'; c.fillRect(0, 1500, W, 420); c.fillStyle = 'rgba(255,217,138,0.15)'; for (let k = 0; k < 6; k++) c.fillRect(k * 200 + 40, 1560, 90, 360);
  rainFx(c, t, 110, 'rgba(200,215,255,0.35)');
  const st = { pose: 'thinking', x: 540, ground: 1880, s: 0.62, flip: 1, alpha: 1, head: Math.sin(t * 2) * 0.08, emote: t > um ? '?' : null, emoteU: prog(t, um, um + 0.2) };
  drawHost(c, st, t);
  const top = hostAt(st, 512, 160); c.strokeStyle = '#2b2b30'; c.lineWidth = 8; c.beginPath(); c.moveTo(top[0] + 120, top[1] + 520); c.lineTo(top[0] + 120, top[1] - 60); c.stroke();
  c.fillStyle = '#e0473c'; c.beginPath(); c.moveTo(top[0] - 230, top[1] + 10); c.quadraticCurveTo(top[0] + 120, top[1] - 260, top[0] + 470, top[1] + 10); c.fill(); c.fillStyle = '#c0392b'; for (let k = 0; k < 4; k++) { c.beginPath(); c.arc(top[0] - 230 + 87.5 + k * 175, top[1] + 10, 87.5, Math.PI, 0); c.fill(); }
  c.fillStyle = '#e0473c'; c.beginPath(); c.moveTo(top[0] - 230, top[1] + 10); c.quadraticCurveTo(top[0] + 120, top[1] - 250, top[0] + 470, top[1] + 10); c.lineTo(top[0] + 470, top[1] - 10); c.quadraticCurveTo(top[0] + 120, top[1] - 270, top[0] - 230, top[1] - 10); c.fill();
  const u = E.outBack(prog(t, C.l2 + 0.2, C.l2 + 0.5), 2); c.save(); c.translate(540, 470); c.scale(u, u); c.fillStyle = '#ffffff'; c.beginPath(); c.ellipse(0, 0, 330, 150, 0, 0, 7); c.fill(); c.strokeStyle = '#1d1d22'; c.lineWidth = 6; c.stroke(); for (const [dx, dy, r] of [[-80, 190, 26], [-40, 240, 16]]) { c.beginPath(); c.arc(dx, dy, r, 0, 7); c.fill(); c.stroke(); }
  text(c, '1 : 1.000.000', 0, -30, { w: 900, s: 60, fill: '#1d1d22' }); text(c, '× 7', 0, 50, { w: 900, s: 64, fill: PC.red }); c.restore();
  if (t > um) tagPill(c, 'FAST UNMÖGLICH', 540, 760, t, um, 'red', 50);
}
function shPark(c, t) {
  const C = CUES;
  c.fillStyle = lin(c, 0, 0, 0, 1300, [[0, '#f6d8b0'], [1, '#c8dcef']]); c.fillRect(0, 0, W, 1300);
  glow(c, 760, 520, 300, '255,230,180', 0.5); c.fillStyle = '#fff3d6'; c.beginPath(); c.arc(760, 520, 70, 0, 7); c.fill();
  ridges(c, t, ['#a8bcd8', '#8aa2c4', '#6a86ac', '#4a6a8f'], 820, 110, 150);
  for (let k = 0; k < 9; k++) pine(c, k * 130 + 30, 1500 + (k % 2) * 30, 280 + (k % 3) * 40, '#2f4a5a');
  grass(c, 1500, '#5a7a4a', '#4a6a3a');
  deer(c, 830, 1640, 0.8, t, -1);
  const x = lerp(-120, 430, prog(t, C.l3, C.l3 + 1.6));
  person(c, x, 1860, 1.3, { ...ROY, pose: t < C.l3 + 1.6 ? 'walk' : 'wave', walk: t < C.l3 + 1.6 ? t * 7 : null }, t);
  birds(c, t, 4, 4, '#3a4a5a', 380);
  tagPill(c, 'PARKRANGER', 540, 300, t, C.l3 + 0.4, 'white', 48);
}
function docMapUS(c, t) {
  const C = CUES; docBg(c, t, 'WO ER ARBEITETE');
  const US = [[0.03, 0.03], [0.55, 0.04], [0.6, 0.07], [0.68, 0.1], [0.72, 0.15], [0.75, 0.21], [0.8, 0.17], [0.86, 0.15], [0.9, 0.1], [0.97, 0.04], [1.0, 0.11], [0.97, 0.2], [0.95, 0.28], [0.93, 0.35], [0.92, 0.42], [0.87, 0.5], [0.85, 0.6], [0.87, 0.73], [0.84, 0.78], [0.8, 0.67], [0.76, 0.63], [0.69, 0.62], [0.63, 0.63], [0.57, 0.63], [0.52, 0.68], [0.49, 0.76], [0.45, 0.68], [0.41, 0.6], [0.33, 0.57], [0.25, 0.53], [0.12, 0.52], [0.08, 0.46], [0.03, 0.36], [0.0, 0.22]];
  const VA = [[0.8, 0.41], [0.84, 0.37], [0.87, 0.34], [0.9, 0.33], [0.925, 0.36], [0.93, 0.41], [0.86, 0.425]];
  const X = x => 90 + x * 900, Y = y => 1100 + y * 760;
  const u = E.outCubic(prog(t, C.l3p1, C.l3p1 + 0.5));
  c.save(); c.globalAlpha = u; c.fillStyle = 'rgba(232,232,232,0.1)'; c.strokeStyle = 'rgba(232,232,232,0.7)'; c.lineWidth = 3; c.beginPath(); US.forEach(([x, y], i) => (i ? c.lineTo(X(x), Y(y)) : c.moveTo(X(x), Y(y)))); c.closePath(); c.fill(); c.stroke(); c.restore();
  text(c, 'USA', X(0.45), Y(0.3), { w: 900, s: 50, fill: 'rgba(232,232,232,0.35)', ls: 10 });
  if (t > C.virginia - 0.1) { const v = prog(t, C.virginia - 0.1, C.virginia + 0.3); c.fillStyle = `rgba(255,210,63,${0.25 + 0.5 * v})`; c.strokeStyle = ACC; c.lineWidth = 4; c.beginPath(); VA.forEach(([x, y], i) => (i ? c.lineTo(X(x), Y(y)) : c.moveTo(X(x), Y(y)))); c.closePath(); c.fill(); c.stroke(); }
  if (t > C.virginia) { const d = E.outBack(prog(t, C.virginia, C.virginia + 0.4), 1.8), px = X(0.865), py = Y(0.37); c.strokeStyle = ACC; c.lineWidth = 4; c.beginPath(); c.moveTo(px, py - 60); c.lineTo(px - 120, 720); c.lineTo(300, 720); c.stroke(); c.save(); c.translate(px, py - 50 * (1 - d)); c.fillStyle = PC.red; c.beginPath(); c.arc(0, -40, 26, 0, 7); c.fill(); c.beginPath(); c.moveTo(-20, -28); c.lineTo(0, 0); c.lineTo(20, -28); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.arc(0, -40, 10, 0, 7); c.fill(); c.restore(); text(c, 'VIRGINIA', 540, 560, { w: 900, s: 90, fill: '#ffffff' }); text(c, 'SHENANDOAH-NATIONALPARK', 540, 650, { w: 700, s: 32, fill: ACC, ls: 3 }); }
}
function shTower(c, t) {
  const C = CUES;
  stormSky(c, t, '#1f3a40', '#5a8a8a', 1400, '#2a4048');
  ridges(c, t, ['#3a5a5a', '#2a4a48'], 1250, 70, 110);
  c.fillStyle = '#2f4a3a'; c.beginPath(); c.moveTo(0, 1500); c.quadraticCurveTo(540, 1080, W, 1500); c.lineTo(W, H); c.lineTo(0, H); c.fill();
  for (let k = 0; k < 6; k++) pine(c, 80 + k * 190, 1560 + Math.abs(k - 2.5) * 30, 200, '#1f3a2a');
  lookout(c, 700, 1260, 500);
  c.save(); c.beginPath(); c.rect(614, 1260 - 500 - 116, 172, 64); c.clip(); person(c, 700, 1260 - 500 - 116 + 300 * 0.34, 0.34, { ...ROY, face: t > ST.s42 ? 'shock' : 'neutral' }, t); c.restore();
  boltAt(c, t, ST.s42, 620, -60, 700, 1260 - 500 - 260, 42, 12);
  if (t > ST.s42 + 0.2) { for (let k = 0; k < 8; k++) { const a = k * 0.8 + t * 3, r = 60 + ((t * 2 + k * 0.13) % 1) * 120; c.fillStyle = ACC; c.beginPath(); c.arc(700 + Math.cos(a) * r, 640 + Math.sin(a) * r * 0.6, 6, 0, 7); c.fill(); } smokeFx(c, 700, 600, t, 5, 0.8); }
  rainFx(c, t, 90);
  if (t < C.l4p1) header(c, '1942', t, C.y42, 260, 130);
  tagPill(c, 'FEUERWACHTURM', 608, 450, t, C.turm - 0.1, 'white', 28);
  flashFx(c, t, ST.s42);
}
function shToe(c, t) {
  const C = CUES, z = C.zeh;
  c.fillStyle = '#8a6a4a'; c.fillRect(0, 0, W, H); c.fillStyle = '#7a5a3a'; for (let k = 0; k < 12; k++) c.fillRect(0, k * 170, W, 8);
  c.fillStyle = KC.skin; c.beginPath(); c.ellipse(540, 1250, 230, 420, 0, 0, 7); c.fill();
  const toes = [[400, 820, 70], [500, 800, 52], [580, 810, 46], [650, 830, 40], [710, 870, 34]];
  c.fillStyle = KC.skin; toes.forEach(([x, y, r]) => { c.beginPath(); c.ellipse(x, y, r, r * 1.25, 0, 0, 7); c.fill(); });
  c.fillStyle = KC.skinSh; c.beginPath(); c.ellipse(540, 1450, 160, 200, 0, 0, 7); c.fill();
  const off = t > z ? E.outCubic(prog(t, z, z + 0.8)) : 0;
  c.save(); c.translate(400 + off * 260, 790 - off * 420); c.rotate(off * 6); c.fillStyle = '#f7e8e0'; c.beginPath(); c.ellipse(0, 0, 40, 34, 0, 0, 7); c.fill(); c.strokeStyle = '#d8c0b0'; c.lineWidth = 4; c.stroke(); c.restore();
  if (t > z) { c.fillStyle = '#e8a0a0'; c.beginPath(); c.ellipse(400, 790, 36, 30, 0, 0, 7); c.fill(); smokeFx(c, 400, 760, t, 5, 0.7); for (let k = 0; k < 6; k++) { const a = k * 1.05 + t * 2; c.fillStyle = ACC; star(c, 400 + Math.cos(a) * 110, 790 + Math.sin(a) * 90, 14, 4, 0.4); c.fill(); } }
  c.fillStyle = '#5a3a1e'; c.beginPath(); c.roundRect(760, 1450, 260, 140, 30); c.fill(); c.fillRect(760, 1300, 110, 200); smokeFx(c, 820, 1290, t, 4, 0.8);
  tagPill(c, 'ZEHENNAGEL WEG', 540, 380, t, z, 'red', 50);
}
function docGap(c, t) {
  const C = CUES; docBg(c, t, 'DIE PAUSE');
  const u = E.inOutCubic(prog(t, C.l5 + 0.2, C.l6 - 0.3)), x0 = 140, x1 = 940, y = 1250;
  c.strokeStyle = 'rgba(232,232,232,0.3)'; c.lineWidth = 8; c.beginPath(); c.moveTo(x0, y); c.lineTo(x1, y); c.stroke();
  c.strokeStyle = ACC; c.beginPath(); c.moveTo(x0, y); c.lineTo(lerp(x0, x1, u), y); c.stroke();
  for (let k = 0; k <= 27; k++) { const x = lerp(x0, x1, k / 27); c.fillStyle = 'rgba(232,232,232,0.5)'; c.fillRect(x - 1, y - 14, 3, 28); }
  iconBolt(c, x0, y - 80, 1.2); text(c, '1942', x0, y + 70, { w: 900, s: 36, fill: '#e8e8e8' });
  if (u > 0.98) iconBolt(c, x1, y - 80, 1.2); text(c, '1969', x1, y + 70, { w: 900, s: 36, fill: '#e8e8e8' });
  c.fillStyle = '#ffffff'; c.beginPath(); c.arc(lerp(x0, x1, u), y, 16, 0, 7); c.fill();
  text(c, `${Math.round(u * 27)}`, 540, 560, { w: 900, s: 220, fill: '#ffffff' }); text(c, 'JAHRE', 540, 730, { w: 900, s: 60, fill: ACC, ls: 10 });
  if (t > C.l5p0 + 1.5) text(c, 'NICHTS PASSIERT', 540, 1460, { w: 800, s: 40, fill: '#e8e8e8', ls: 6 });
}
function shRoad(c, t) {
  const C = CUES;
  c.fillStyle = lin(c, 0, 0, 0, 1350, [[0, '#4a3a7a'], [0.55, '#e0706a'], [1, '#ffc27a']]); c.fillRect(0, 0, W, 1350);
  c.fillStyle = 'rgba(40,30,70,0.85)'; for (let k = 0; k < 3; k++) flatCloud(c, 300 + k * 300 + Math.sin(t * 0.3 + k) * 30, 220 + k * 50, 460, '#3a2e5a');
  ridges(c, t, ['#7a4a6a', '#5a3a5a', '#3f2a48'], 1150, 80, 100);
  c.fillStyle = '#4a4a52'; c.fillRect(0, 1500, W, 230); c.fillStyle = '#f3ead4'; for (let k = 0; k < 7; k++) c.fillRect(((k * 200 - t * 400) % 1400 + 1400) % 1400 - 200, 1610, 110, 12);
  c.fillStyle = '#2f3a2a'; c.fillRect(0, 1730, W, 190);
  const s69 = ST.s69, cx = t < s69 ? lerp(-260, 560, prog(t, C.l6, s69)) : 560;
  car60(c, cx, 1700, 1.0, '#3d6a4a', t < s69 ? t : s69, 1, 'RANGER');
  boltAt(c, t, s69, 500, -40, cx + 40, 1520, 69, 12);
  if (t > s69 + 0.2) smokeFx(c, cx, 1520, t, 6, 1);
  header(c, '1969', t, C.y69, 300, 130);
  tagPill(c, 'IM AUTO', 540, 460, t, C.auto, 'white', 44);
  flashFx(c, t, s69);
}
function shBrows(c, t) {
  const C = CUES, s = 3.2, g = 2700;
  c.fillStyle = lin(c, 0, 0, 0, H, [[0, '#4a3a7a'], [1, '#e0706a']]); c.fillRect(0, 0, W, H);
  person(c, 540, g, s, { ...ROYBARE, face: 'shock' }, t);
  c.fillStyle = KC.skin; c.fillRect(540 - 40 * s, g - 452 * s, 80 * s, 20 * s);
  c.fillStyle = 'rgba(60,60,60,0.35)'; c.beginPath(); c.ellipse(540 - 40 * s, g - 395 * s, 14 * s, 8 * s, 0, 0, 7); c.ellipse(540 + 42 * s, g - 392 * s, 12 * s, 7 * s, 0, 0, 7); c.fill();
  smokeFx(c, 540 - 24 * s, g - 445 * s, t, 4, 0.8); smokeFx(c, 540 + 24 * s, g - 445 * s, t + 0.4, 4, 0.8);
  callout(c, 'AUGENBRAUEN WEG', 540 + 26 * s, g - 446 * s, 540, 560, t, C.brauen, 'red', 44);
}
function shGarden(c, t) {
  const C = CUES, s70 = ST.s70;
  c.fillStyle = lin(c, 0, 0, 0, 1300, [[0, '#5a6a8a'], [1, '#c8d8e8']]); c.fillRect(0, 0, W, 1300);
  flatCloud(c, 520 + Math.sin(t * 0.4) * 30, 260, 560, '#4a4a62'); flatCloud(c, 200, 380, 360, '#5a5a72');
  c.fillStyle = '#e8dcc0'; c.fillRect(560, 900, 480, 520); c.fillStyle = '#8a3a2a'; c.beginPath(); c.moveTo(530, 900); c.lineTo(800, 700); c.lineTo(1070, 900); c.fill(); c.fillStyle = '#5a7aa8'; c.fillRect(620, 1000, 120, 120); c.fillRect(880, 1000, 120, 120); c.fillStyle = '#6a4a2a'; c.fillRect(760, 1180, 90, 240);
  grass(c, 1420, '#6a9a4a', '#5a8a3a');
  c.fillStyle = '#f3f3f0'; for (let k = 0; k < 14; k++) { c.beginPath(); c.moveTo(k * 80, 1480); c.lineTo(k * 80 + 20, 1450); c.lineTo(k * 80 + 40, 1480); c.lineTo(k * 80 + 40, 1580); c.lineTo(k * 80, 1580); c.fill(); } c.fillRect(0, 1500, W, 16); c.fillRect(0, 1550, W, 16);
  person(c, 420, 1840, 1.25, { ...ROY, face: t > s70 ? 'shock' : 'neutral', pose: t > s70 ? 'shrug' : 'walk', walk: t < s70 ? t * 5 : null }, t);
  boltAt(c, t, s70, 360, -40, 400, 1840 - 520 * 1.25, 70, 12);
  drawHost(c, { pose: 'thinking', x: 900, ground: 1900, s: 0.46, flip: -1, alpha: 1, head: -0.1, emote: t > s70 ? '!' : null, emoteU: prog(t, s70, s70 + 0.2) }, t);
  header(c, '1970', t, C.y70, 300, 130);
  tagPill(c, 'IM GARTEN', 540, 460, t, C.l7 + 1.4, 'white', 44);
  flashFx(c, t, s70);
}
function shShoulder(c, t) {
  const C = CUES, s = 2.6, g = 2500;
  c.fillStyle = lin(c, 0, 0, 0, H, [[0, '#7a8aa8'], [1, '#c8d8e8']]); c.fillRect(0, 0, W, H);
  person(c, 560, g, s, { ...ROY, face: 'shock' }, t);
  const bx = 560 + 70 * s, by = g - 330 * s;
  c.fillStyle = '#2a2420'; c.beginPath(); for (let k = 0; k < 14; k++) { const a = k / 14 * 6.283, r = (42 + 14 * Math.sin(k * 2.3)) * s * 0.5; k ? c.lineTo(bx + Math.cos(a) * r, by + Math.sin(a) * r) : c.moveTo(bx + Math.cos(a) * r, by + Math.sin(a) * r); } c.fill();
  c.fillStyle = '#e07a5a'; c.beginPath(); c.ellipse(bx, by, 20 * s * 0.5, 14 * s * 0.5, 0, 0, 7); c.fill();
  smokeFx(c, bx, by - 30, t, 5, 0.9);
  callout(c, 'SCHULTER VERBRANNT', bx, by, 540, 420, t, C.schulter, 'red', 44);
}
function shStation(c, t) {
  const C = CUES, s72 = ST.s72;
  c.fillStyle = '#8a5a3a'; c.fillRect(0, 0, W, H); c.fillStyle = '#7a4a2e'; for (let k = 0; k < 14; k++) c.fillRect(0, k * 110, W, 6);
  c.fillStyle = '#1a2440'; c.fillRect(620, 320, 340, 440); c.save(); c.beginPath(); c.rect(620, 320, 340, 440); c.clip(); for (let k = 0; k < 3; k++) flatCloud(c, 700 + k * 120, 380, 200, '#2a3458'); rainFx(c, t, 40); boltAt(c, t, s72, 760, 300, 820, 760, 72, 8); c.restore(); c.strokeStyle = '#5a3a20'; c.lineWidth = 16; c.strokeRect(620, 320, 340, 440); c.beginPath(); c.moveTo(790, 320); c.lineTo(790, 760); c.moveTo(620, 540); c.lineTo(960, 540); c.stroke();
  c.fillStyle = '#e8dcb0'; c.fillRect(120, 360, 380, 280); c.strokeStyle = '#5a8a5a'; c.lineWidth = 6; c.beginPath(); c.moveTo(150, 600); c.bezierCurveTo(220, 420, 330, 560, 470, 400); c.stroke(); c.fillStyle = PC.red; c.beginPath(); c.arc(300, 500, 10, 0, 7); c.fill(); c.fillStyle = '#c0392b'; c.beginPath(); c.arc(140, 380, 8, 0, 7); c.arc(480, 380, 8, 0, 7); c.fill();
  c.fillStyle = '#6b4a2f'; c.fillRect(80, 1320, 600, 36); c.fillRect(100, 1356, 30, 400); c.fillRect(630, 1356, 30, 400);
  c.fillStyle = '#4a4d55'; c.fillRect(380, 1210, 220, 110); c.fillStyle = '#ffd98a'; c.beginPath(); c.arc(420, 1265, 18, 0, 7); c.fill(); c.fillStyle = '#9aa1a8'; c.fillRect(460, 1240, 110, 50); c.strokeStyle = '#2b2b30'; c.lineWidth = 4; c.beginPath(); c.moveTo(570, 1210); c.lineTo(600, 1110); c.stroke();
  c.fillStyle = '#5a3a20'; c.fillRect(0, 1760, W, 160);
  person(c, 820, 1840, 1.3, { ...ROY, face: t > s72 ? 'shock' : 'neutral', pose: t > s72 ? 'up' : 'hold', paper: t < s72, facing: -1 }, t);
  header(c, '1972', t, C.y72, 230, 120);
  tagPill(c, 'RANGERSTATION', 540, 1100, t, C.l8 + 1.6, 'white', 40);
  flashFx(c, t, s72, 0.7);
}
function shHairFire(c, t) {
  const C = CUES;
  c.fillStyle = '#8a5a3a'; c.fillRect(0, 0, W, H); c.fillStyle = '#7a4a2e'; for (let k = 0; k < 14; k++) c.fillRect(0, k * 110, W, 6);
  c.fillStyle = '#5a3a20'; c.fillRect(0, 1760, W, 160); glow(c, 460, 1000, 600, '255,150,60', 0.35 + 0.1 * Math.sin(t * 20));
  const x = 460 + Math.sin(t * 9) * 40;
  person(c, x, 1840, 1.45, { ...ROYBARE, face: 'shock', pose: 'up', walk: t * 14 }, t);
  flames(c, x, 1840 - 470 * 1.45, 1.3, t);
  tagPill(c, 'HAARE IN FLAMMEN', 540, 360, t, C.haare, 'red', 50);
  drawHost(c, { pose: 'serious', x: 920, ground: 1900, s: 0.46, flip: -1, alpha: 1, head: Math.sin(t * 14) * 0.1, emote: 'sweat', emoteU: prog(t, C.l8p1 + 0.2, C.l8p1 + 0.4), air: Math.abs(Math.sin(t * 10)) * 20 }, t);
}
function shBucket(c, t) {
  const C = CUES, g = C.l10;
  c.fillStyle = lin(c, 0, 0, 0, 1300, [[0, '#8fc4e8'], [1, '#e6f2fa']]); c.fillRect(0, 0, W, 1300);
  flatCloud(c, 300 + t * 10, 300, 360, '#ffffff'); flatCloud(c, 820 - t * 6, 420, 280, '#ffffff');
  ridges(c, t, ['#9ab8d0', '#7a9ab8'], 1200, 70, 100);
  for (let k = 0; k < 8; k++) pine(c, k * 150 + 20, 1430, 240, '#3a6a4a');
  c.fillStyle = '#b8a07a'; c.fillRect(0, 1430, W, 490);
  car60(c, 360, 1720, 1.15, '#3d6a4a', 0, 1, 'RANGER');
  const inCar = t > C.eimer + 0.1; if (inCar) bucket(c, 330, 1580, 0.75); else bucket(c, 700, 1760, 1.0);
  const st = { pose: t > g ? 'thumbsup' : 'serious', x: 820, ground: 1880, s: 0.5, flip: -1, alpha: 1, head: t > g ? 0.1 : -0.12, emote: t > g ? 'sparkle' : null, emoteU: prog(t, g, g + 0.2) };
  drawHost(c, st, t);
  tagPill(c, 'IMMER DABEI: EIN EIMER WASSER', 540, 420, t, C.eimer, 'yellow', 42);
}
function shAgain(c, t) {
  const C = CUES, w = C.wieder;
  stormSky(c, t, '#2a3a3a', '#7a9a8a', 1350, '#2f4040');
  for (let k = 0; k < 10; k++) pine(c, k * 120, 1380 + (k % 3) * 20, 380 + (k % 2) * 60, '#1f3a2a');
  c.fillStyle = '#6a5a4a'; c.fillRect(0, 1400, W, 520); c.fillStyle = '#5a4a3a'; c.beginPath(); c.moveTo(300, 1920); c.lineTo(480, 1400); c.lineTo(600, 1400); c.lineTo(780, 1920); c.fill();
  if (t > C.y73 && t < C.y73 + 0.4) { boltAt(c, t, C.y73, 900, -40, 960, 1300, 73, 8); }
  person(c, 540, 1840, 1.4, { ...ROYBARE, face: t > w ? 'shock' : 'angry', pose: t > w ? 'up' : 'stand' }, t);
  if (t > w) flames(c, 540, 1840 - 470 * 1.4, 1.2 * E.outCubic(prog(t, w, w + 0.25)), t);
  else smokeFx(c, 540, 1840 - 480 * 1.4, t, 3, 0.6);
  rainFx(c, t, 50, 'rgba(200,215,255,0.3)');
  header(c, '1973', t, C.y73, 280, 130);
  tagPill(c, 'SCHON WIEDER!', 540, 440, t, w, 'red', 50);
}
function shSplash(c, t) {
  const C = CUES, wa = C.wasser;
  c.fillStyle = lin(c, 0, 0, 0, H, [[0, '#2a3a3a'], [1, '#7a9a8a']]); c.fillRect(0, 0, W, H);
  for (let k = 0; k < 10; k++) pine(c, k * 120, 1380, 380, '#1f3a2a'); c.fillStyle = '#6a5a4a'; c.fillRect(0, 1400, W, 520);
  const pour = E.inOutCubic(prog(t, C.l10p2 + 0.1, wa + 0.1)), x = 460;
  person(c, x, 1840, 1.4, { ...ROYBARE, face: pour > 0.9 ? 'happy' : 'shock', pose: 'up' }, t);
  if (pour < 0.95) flames(c, x, 1840 - 470 * 1.4, 1.1 * (1 - pour), t);
  bucket(c, x + 40, 1840 - 640 * 1.4, 1.2, 2.2 * pour);
  if (pour > 0.5) { c.fillStyle = 'rgba(90,169,230,0.75)'; for (let k = 0; k < 14; k++) { const y = 1840 - 560 * 1.4 + ((t * 900 + k * 70) % 500); c.beginPath(); c.ellipse(x - 60 + (k % 5) * 30, y, 10, 22, 0, 0, 7); c.fill(); } smokeFx(c, x, 1840 - 500 * 1.4, t, 7, 1.1, '220,225,230'); }
  drawHost(c, { pose: t > wa ? 'thumbsup' : 'serious', x: 880, ground: 1900, s: 0.48, flip: -1, alpha: 1, head: 0.08 * Math.sin(t * 3) }, t);
  tagPill(c, 'GELÖSCHT', 540, 420, t, wa + 0.1, 'yellow', 54);
}
function shCamp(c, t) {
  const C = CUES, s76 = ST.s76;
  c.fillStyle = lin(c, 0, 0, 0, 1300, [[0, '#6a7a9a'], [1, '#d8e0e8']]); c.fillRect(0, 0, W, 1300); flatCloud(c, 300, 260, 420, '#5a6280'); flatCloud(c, 760, 330, 380, '#4f5a78');
  for (let k = 0; k < 9; k++) pine(c, k * 130 + 20, 1360, 330, '#2f5a3a');
  grass(c, 1360, '#7a9a5a', '#6a8a4a');
  for (const [x, col] of [[200, '#e0703a'], [860, '#3d7ac9']]) { c.fillStyle = col; c.beginPath(); c.moveTo(x - 140, 1560); c.lineTo(x, 1380); c.lineTo(x + 140, 1560); c.fill(); c.fillStyle = 'rgba(0,0,0,0.3)'; c.beginPath(); c.moveTo(x - 30, 1560); c.lineTo(x, 1460); c.lineTo(x + 30, 1560); c.fill(); }
  c.fillStyle = '#6b4a2f'; c.fillRect(380, 1600, 320, 24); c.fillRect(400, 1624, 20, 100); c.fillRect(660, 1624, 20, 100);
  person(c, 560, 1860, 1.3, { ...ROY, face: t > s76 ? 'shock' : 'neutral', pose: t > s76 ? 'up' : 'walk', walk: t < s76 ? t * 5 : null }, t);
  boltAt(c, t, s76, 500, -40, 580, 1800, 76, 11);
  if (t > C.knoechel) { const u = E.outBack(prog(t, C.knoechel, C.knoechel + 0.3), 2); c.strokeStyle = PC.red; c.lineWidth = 8; c.beginPath(); c.arc(590, 1830, 60 * u, 0, 7); c.stroke(); tagPill(c, 'KNÖCHEL', 760, 1700, t, C.knoechel, 'red', 42); }
  header(c, '1976', t, C.y76, 280, 130);
  flashFx(c, t, s76);
}
function shLake(c, t) {
  const C = CUES, s77 = ST.s77;
  c.fillStyle = lin(c, 0, 0, 0, 1250, [[0, '#3a2a5a'], [0.6, '#d86a7a'], [1, '#ffb07a']]); c.fillRect(0, 0, W, 1250);
  ridges(c, t, ['#6a3a5a', '#4a2a48'], 1120, 60, 70);
  c.fillStyle = '#3a4a7a'; c.fillRect(0, 1250, W, 670); c.fillStyle = 'rgba(255,176,122,0.35)'; for (let k = 0; k < 10; k++) { const y = 1280 + k * 60, w = 300 - k * 20; c.fillRect(540 - w / 2 + Math.sin(t * 2 + k) * 20, y, w, 6); }
  c.fillStyle = '#6b4a2f'; c.fillRect(0, 1600, 560, 40); for (let k = 0; k < 4; k++) c.fillRect(40 + k * 150, 1640, 20, 200);
  person(c, 380, 1600, 1.15, { ...ROY, pose: t > s77 ? 'up' : 'hold', face: t > s77 ? 'shock' : 'happy' }, t);
  const hx = 380 + 70 * 1.15, hy = 1600 - 230 * 1.15, tx = 820, ty = 900 + Math.sin(t * 2) * 10;
  c.strokeStyle = '#3a2a1a'; c.lineWidth = 7; c.beginPath(); c.moveTo(hx, hy); c.lineTo(tx, ty); c.stroke(); c.strokeStyle = 'rgba(255,255,255,0.7)'; c.lineWidth = 2; c.beginPath(); c.moveTo(tx, ty); c.lineTo(tx + 40, 1400); c.stroke(); c.fillStyle = PC.red; c.beginPath(); c.arc(tx + 40, 1400 + Math.sin(t * 3) * 6, 10, 0, 7); c.fill();
  boltAt(c, t, s77, 760, -40, tx, ty, 77, 11);
  header(c, '1977', t, C.y77, 280, 130);
  tagPill(c, 'BEIM FISCHEN', 540, 440, t, C.angeln, 'white', 44);
  flashFx(c, t, s77);
}
function shBandage(c, t) {
  const C = CUES, s = 1.6;
  c.fillStyle = lin(c, 0, 0, 0, H, [[0, '#cfe8e0'], [1, '#a8d0c4']]); c.fillRect(0, 0, W, H);
  c.fillStyle = '#8ab8a8'; c.fillRect(0, 1500, W, 420);
  person(c, 540, 1880, s, { ...ROYBARE, face: 'neutral', pose: 'shrug' }, t);
  c.fillStyle = '#ffffff'; for (let k = 0; k < 4; k++) { const y = 1880 - (330 - k * 42) * s; c.save(); c.translate(540, y); c.rotate((k % 2 ? 1 : -1) * 0.06); c.fillRect(-80 * s, -14 * s, 160 * s, 28 * s); c.restore(); }
  c.fillStyle = '#f2d8b0'; c.save(); c.translate(540 + 30 * s, 1880 - 400 * s); c.rotate(0.5); c.fillRect(-22 * s, -7 * s, 44 * s, 14 * s); c.restore();
  tagPill(c, 'BRUST + BAUCH', 540, 420, t, C.l11p2 + 0.6, 'red', 50);
}
function shLaundry(c, t) {
  const C = CUES, sf = ST.sfrau;
  c.fillStyle = lin(c, 0, 0, 0, 1300, [[0, '#8ab0d8'], [1, '#f2e2ea']]); c.fillRect(0, 0, W, 1300); flatCloud(c, 760, 260, 420, '#6a7898'); flatCloud(c, 400, 320, 300, '#7a88a8');
  grass(c, 1300, '#8ac06a', '#7ab05a');
  c.strokeStyle = '#8a8a8a'; c.lineWidth = 10; c.beginPath(); c.moveTo(120, 1500); c.lineTo(120, 1000); c.moveTo(980, 1500); c.lineTo(980, 1000); c.stroke(); c.lineWidth = 3; c.beginPath(); c.moveTo(120, 1020); c.quadraticCurveTo(550, 1080, 980, 1020); c.stroke();
  [['#3d7ac9', 240], ['#f2f2f2', 380], ['#e0473c', 760], ['#ffd23f', 880]].forEach(([col, x], k) => { const sw = Math.sin(t * 3 + k) * 0.06; c.save(); c.translate(x, 1040); c.rotate(sw); c.fillStyle = col; c.fillRect(-50, 0, 100, 130); c.fillRect(-70, 0, 140, 34); c.restore(); });
  person(c, 560, 1700, 1.2, { ...WIFE, pose: t > sf ? 'shrug' : 'up', face: t > sf ? 'shock' : 'happy' }, t);
  boltAt(c, t, sf, 600, -40, 580, 1700 - 470 * 1.2, 57, 11);
  if (t > sf + 0.2) smokeFx(c, 560, 1700 - 480 * 1.2, t, 4, 0.7);
  drawHost(c, { pose: 'thinking', x: 160, ground: 1880, s: 0.46, flip: 1, alpha: 1, head: 0.1, emote: t > sf ? '!' : null, emoteU: prog(t, sf, sf + 0.2) }, t);
  tagPill(c, 'SEINE FRAU', 560, 820, t, C.frau, 'yellow', 46);
  tagPill(c, 'WÄSCHE AUFHÄNGEN', 540, 300, t, C.l12p1 + 0.2, 'white', 40);
  flashFx(c, t, sf);
}
function docSeven(c, t) {
  const C = CUES; docBg(c, t, 'ALLE TREFFER');
  const years = [1942, 1969, 1970, 1972, 1973, 1976, 1977], x0 = 120, x1 = 960, y = 1300, X = yr => lerp(x0, x1, (yr - 1940) / 40);
  c.strokeStyle = 'rgba(232,232,232,0.4)'; c.lineWidth = 6; c.beginPath(); c.moveTo(x0, y); c.lineTo(x1, y); c.stroke();
  for (const yr of [1940, 1950, 1960, 1970, 1980]) { c.fillStyle = 'rgba(232,232,232,0.5)'; c.fillRect(X(yr) - 2, y - 16, 4, 32); text(c, `${yr}`, X(yr), y + 60, { w: 800, s: 28, fill: 'rgba(232,232,232,0.6)' }); }
  let n = 0; years.forEach((yr, k) => { const t0 = C.l13 + 0.1 + k * 0.17; if (t < t0) return; n++; const u = E.outBack(prog(t, t0, t0 + 0.25), 2); const yy = y - 90 - (k % 2) * 120; c.strokeStyle = ACC; c.lineWidth = 3; c.beginPath(); c.moveTo(X(yr), y); c.lineTo(X(yr), yy + 40); c.stroke(); c.save(); c.translate(X(yr), yy); c.scale(u, u); iconBolt(c, 0, 0, 1.0); c.restore(); });
  text(c, `${n}`, 540, 560, { w: 900, s: 220, fill: '#ffffff' }); text(c, 'TREFFER', 540, 730, { w: 900, s: 60, fill: ACC, ls: 10 });
  if (t > C.ableiter) { const u = E.outBack(prog(t, C.ableiter, C.ableiter + 0.3), 2); c.save(); c.translate(540, 1560); c.scale(u, u); c.strokeStyle = PC.red; c.lineWidth = 40; c.beginPath(); c.arc(0, 0, 70, Math.PI, 0, true); c.stroke(); c.fillStyle = '#c9ced6'; c.fillRect(-90, -40, 40, 40); c.fillRect(50, -40, 40, 40); c.restore(); text(c, 'WIE EIN MAGNET', 540, 1720, { w: 800, s: 40, fill: '#e8e8e8', ls: 4 }); }
}
function shPicnic(c, t) {
  const C = CUES, sp = prog(t, C.l14 + 0.5, C.l15 - 0.5);
  stormSky(c, t, '#3a3a52', '#9a9ab2', 1300, '#2e2e44');
  for (let k = 0; k < 6; k++) pine(c, k * 200 + 40, 1320, 300, '#2f4a3a');
  grass(c, 1320, '#5a7a4a', '#4a6a3a');
  c.fillStyle = '#c0392b'; c.fillRect(380, 1520, 320, 18); for (let k = 0; k < 8; k++) { c.fillStyle = k % 2 ? '#ffffff' : '#e0473c'; c.fillRect(380 + k * 40, 1520, 40, 18); } c.fillStyle = '#6b4a2f'; c.fillRect(400, 1538, 20, 100); c.fillRect(660, 1538, 20, 100);
  c.fillStyle = '#2b2b30'; c.beginPath(); c.arc(860, 1520, 60, 0, Math.PI); c.fill(); c.fillRect(856, 1580, 8, 120); smokeFx(c, 860, 1500, t, 5, 0.7);
  person(c, 540, 1860, 1.25, { ...ROY, face: 'neutral', pose: 'shrug' }, t);
  const P = [[-1, 300, '#3d7ac9', 'hair'], [-1, 160, '#e0473c', 'lady'], [1, 780, '#2f9e44', 'cap'], [1, 920, '#6a4aa0', 'hair']];
  P.forEach(([d, x0, col, hatT], k) => person(c, x0 + d * sp * 260, 1780 + (k % 2) * 40, 0.95, { coat: col, pants: '#2a2a33', hat: hatT, dress: hatT === 'lady' ? col : null, face: 'shock', pose: 'walk', walk: sp > 0 && sp < 1 ? t * 9 : null, facing: d, seed: 30 + k }, t));
  drawHost(c, { pose: 'serious', x: 1000 + sp * 160, ground: 1900, s: 0.44, flip: 1, alpha: 1, head: -0.15, emote: 'sweat', emoteU: prog(t, C.l14 + 0.6, C.l14 + 0.8) }, t);
  tagPill(c, 'LIEBER ABSTAND!', 540, 820, t, C.nicht, 'red', 50);
  flashFx(c, t, ST.s15, 0.6);
}
function shBigBolt(c, t) {
  const C = CUES, g = C.grad;
  c.fillStyle = lin(c, 0, 0, 0, H, [[0, '#0a0a24'], [1, '#3a1a5a']]); c.fillRect(0, 0, W, H);
  const R = rng(8); for (let k = 0; k < 10; k++) { const x = k * 115 - 20, h = 360 + R() * 520; c.fillStyle = '#1a1438'; c.fillRect(x, 1500 - h, 110, h); for (let j = 0; j < 10; j++) for (let i = 0; i < 3; i++) if (R() > 0.6) { c.fillStyle = R() > 0.5 ? '#ff6ad5' : '#6ad5ff'; c.fillRect(x + 14 + i * 32, 1500 - h + 20 + j * 46, 18, 24); } }
  c.fillStyle = '#120e28'; c.fillRect(0, 1500, W, 420);
  const k = Math.floor((t - C.l15) / 0.9), loc = (t - C.l15) % 0.9;
  if (loc < 0.3) bolt(c, 380 + k * 40, -40, 300 + k * 30, 1100, 150 + k, 14, 1 - loc * 2.5);
  glow(c, 330, 600, 500, '160,170,255', 0.25);
  c.fillStyle = '#e8e8e8'; c.beginPath(); c.roundRect(860, 360, 80, 760, 40); c.fill(); c.beginPath(); c.arc(900, 1150, 80, 0, 7); c.fill();
  const lv = E.inOutCubic(prog(t, C.l15 + 0.3, g + 0.4)); c.fillStyle = PC.red; c.beginPath(); c.arc(900, 1150, 60, 0, 7); c.fill(); c.fillRect(880, 1120 - 700 * lv, 40, 700 * lv + 30);
  text(c, `${Math.round(lv * 30000).toLocaleString('de-DE')} °C`, 900, 290, { w: 900, s: 60, fill: '#ffffff' });
  tagPill(c, 'SO HEISS', 400, 1300, t, g, 'yellow', 46);
}
function docHeat(c, t) {
  const C = CUES; docBg(c, t, 'TEMPERATUR');
  const u = E.outCubic(prog(t, C.l15p1 + 0.1, C.l15p1 + 0.8)), base = 1720, maxH = 860;
  const bars = [[330, 5500, 'SONNE (OBERFLÄCHE)', '≈ 5.500 °C', '#e8e8e8'], [750, 30000, 'BLITZ', '30.000 °C', ACC]];
  bars.forEach(([x, v, lab, val, col]) => { const h = maxH * v / 30000 * u; c.fillStyle = col; c.fillRect(x - 110, base - h, 220, h); text(c, lab, x, base + 60, { w: 900, s: 30, fill: '#e8e8e8', ls: 2 }); text(c, val, x, base - h - 40, { w: 900, s: 40, fill: '#ffffff' }); });
  iconBolt(c, 750, base - 80, 1.4, DOCBG);
  c.fillStyle = '#ffb000'; c.beginPath(); c.arc(330, base + 130, 30, 0, 7); c.fill();
  if (t > C.fuenf) { const k = E.outBack(prog(t, C.fuenf, C.fuenf + 0.3), 2); c.save(); c.translate(540, 520); c.scale(k, k); text(c, '5× HEISSER', 0, 0, { w: 900, s: 110, fill: ACC }); c.restore(); }
}
function shSlowmo(c, t) {
  const C = CUES, b = C.bruchteil;
  c.fillStyle = lin(c, 0, 0, 0, H, [[0, '#121a3a'], [1, '#3a3a6a']]); c.fillRect(0, 0, W, H);
  ridges(c, t, ['#2a2a4a', '#1f1f3a'], 1350, 60, 120);
  bolt(c, 760, -40, 700, 1300, 160, 12, 0.85 + 0.15 * Math.sin(t * 30));
  c.fillStyle = '#2a2a3a'; c.fillRect(0, 1600, W, 320);
  c.strokeStyle = '#1d1d22'; c.lineWidth = 8; c.beginPath(); c.moveTo(250, 1880); c.lineTo(300, 1640); c.lineTo(350, 1880); c.stroke(); c.fillStyle = '#1d1d22'; c.beginPath(); c.roundRect(240, 1560, 130, 90, 14); c.fill(); c.fillStyle = '#5a5f66'; c.beginPath(); c.arc(305, 1605, 30, 0, 7); c.fill();
  if (((t - C.l16) % 1.2) < 0.08) glow(c, 305, 1605, 200, '255,255,255', 0.9);
  drawHost(c, { pose: 'serious', x: 520, ground: 1900, s: 0.5, flip: 1, alpha: 1, head: -0.12 }, t);
  const u = E.outBack(prog(t, C.l16 + 0.1, C.l16 + 0.4), 1.8); c.save(); c.translate(540, 470); c.scale(u, u);
  c.fillStyle = '#f3f3f0'; c.beginPath(); c.arc(0, 0, 180, 0, 7); c.fill(); c.strokeStyle = '#1d1d22'; c.lineWidth = 14; c.stroke(); c.fillStyle = '#1d1d22'; c.fillRect(-24, -230, 48, 50);
  const a = prog(t, b, b + 0.08) * 0.25; c.strokeStyle = PC.red; c.lineWidth = 8; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.sin(a) * 150, -Math.cos(a) * 150); c.stroke();
  c.fillStyle = 'rgba(224,71,60,0.3)'; c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 150, -Math.PI / 2, -Math.PI / 2 + a); c.fill(); c.restore();
  tagPill(c, 'BRUCHTEIL EINER SEKUNDE', 540, 760, t, b, 'yellow', 40);
}
function shTen(c, t) {
  const C = CUES, n9 = C.neun;
  c.fillStyle = lin(c, 0, 0, 0, 1300, [[0, '#a8d0f0'], [1, '#fde8f0']]); c.fillRect(0, 0, W, 1300);
  c.save(); c.globalAlpha = 0.45; ['#e0473c', '#ff9a3a', '#ffd23f', '#2f9e44', '#3d7ac9', '#6a4aa0'].forEach((col, k) => { c.strokeStyle = col; c.lineWidth = 22; c.beginPath(); c.arc(540, 1300, 700 - k * 22, Math.PI, 0); c.stroke(); }); c.restore();
  grass(c, 1300, '#8ac06a', '#7ab05a');
  for (let k = 0; k < 10; k++) { const x = 80 + k * 102, last = k === 9; person(c, x, 1740, 0.62, { coat: last ? '#9aa1a8' : ['#3d7ac9', '#e0473c', '#2f9e44', '#6a4aa0', '#c97a4a'][k % 5], pants: '#2a2a33', hat: ['hair', 'cap', 'lady', 'hair', 'bowler'][k % 5], dress: k % 5 === 2 ? '#e0473c' : null, alpha: last ? (t > n9 + 1.0 ? 0.35 : 1) : 1, face: 'happy', seed: 40 + k }, t); if (!last) checkPop(c, x, 1740 - 560 * 0.62, 30, t, n9 + 0.1 + k * 0.08); }
  const u = E.outBack(prog(t, n9, n9 + 0.3), 2); c.save(); c.translate(540, 520); c.scale(u, u); text(c, '9 VON 10', 0, 0, { w: 900, s: 130, fill: '#1d1d22' }); text(c, 'ÜBERLEBEN', 0, 110, { w: 900, s: 56, fill: '#2f9e44', ls: 6 }); c.restore();
}
function shHospital(c, t) {
  const C = CUES;
  c.fillStyle = '#cfe8e0'; c.fillRect(0, 0, W, 1500); c.fillStyle = '#b8d8cc'; c.fillRect(0, 1500, W, 420);
  c.fillStyle = '#1d2a2a'; c.beginPath(); c.roundRect(640, 420, 320, 220, 16); c.fill(); c.strokeStyle = '#4ae08a'; c.lineWidth = 5; c.beginPath(); for (let x = 0; x <= 280; x += 4) { const ph = (x / 280 + t * 0.8) % 1, y = ph > 0.45 && ph < 0.5 ? -70 : ph > 0.5 && ph < 0.55 ? 40 : 0; x ? c.lineTo(660 + x, 530 + y) : c.moveTo(660 + x, 530 + y); } c.stroke();
  person(c, 420, 1620, 1.2, { ...ROYBARE, face: 'neutral' }, t);
  c.fillStyle = '#ffffff'; c.fillRect(420 - 60, 1620 - 520 * 1.2 + 70, 120, 26);
  c.fillStyle = '#e8eef2'; c.fillRect(120, 1380, 640, 260); c.fillStyle = '#9ab8d8'; c.fillRect(120, 1380, 640, 60); c.fillStyle = '#c9ced6'; c.fillRect(120, 1640, 20, 200); c.fillRect(740, 1640, 20, 200);
  drawHost(c, { pose: 'serious', x: 900, ground: 1900, s: 0.48, flip: -1, alpha: 1, head: -0.1 }, t);
  tagPill(c, 'OFT BLEIBENDE SCHÄDEN', 540, 300, t, C.l17p1 + 0.3, 'red', 44);
}
function shBook(c, t) {
  const C = CUES, r = C.rekorde;
  c.fillStyle = '#2a1e16'; c.fillRect(0, 0, W, H); glow(c, 540, 1000, 700, '255,220,150', 0.35);
  c.fillStyle = '#5a3a22'; c.fillRect(0, 1450, W, 470);
  const o = E.inOutCubic(prog(t, C.l18, C.l18 + 0.8));
  c.fillStyle = '#f3ead4'; c.fillRect(140, 700, 400 * Math.max(o, 0.02), 640); c.fillRect(540, 700, 400, 640);
  c.fillStyle = '#d8ccb0'; c.fillRect(538, 700, 4, 640);
  if (o < 1) { c.save(); c.translate(540, 0); c.scale(1 - o * 2 > 0 ? 1 - o * 2 : 0, 1); c.fillStyle = '#1d4a8a'; c.fillRect(0, 700, 400, 640); text(c, 'BUCH', 200, 960, { w: 900, s: 56, fill: ACC }); text(c, 'DER', 200, 1030, { w: 900, s: 40, fill: '#ffffff' }); text(c, 'REKORDE', 200, 1100, { w: 900, s: 56, fill: ACC }); c.restore(); }
  if (o > 0.8) { c.save(); c.beginPath(); c.rect(160, 720, 360, 600); c.clip(); c.fillStyle = '#c8dcef'; c.fillRect(160, 720, 360, 600); person(c, 340, 1500, 1.25, { ...ROY, face: 'happy' }, t); c.restore(); for (let k = 0; k < 7; k++) iconBolt(c, 620 + (k % 3) * 110, 820 + Math.floor(k / 3) * 120, 0.9, '#e0a000'); text(c, '7×', 740, 1230, { w: 900, s: 90, fill: '#1d1d22' }); }
  if (t > r) { const u = E.outBack(prog(t, r, r + 0.3), 2.5); c.save(); c.translate(540, 470); c.rotate(-0.08); c.scale(u, u); c.strokeStyle = ACC; c.lineWidth = 10; c.strokeRect(-280, -70, 560, 140); text(c, 'WELTREKORD', 0, 6, { w: 900, s: 80, fill: ACC }); c.restore(); }
}
function shFinale(c, t) {
  const C = CUES, u2 = C.ueberlebt2;
  c.fillStyle = lin(c, 0, 0, 0, 1300, [[0, '#3a2a6a'], [0.5, '#e07a6a'], [1, '#ffd08a']]); c.fillRect(0, 0, W, 1300);
  c.fillStyle = '#ffe0a0'; c.beginPath(); c.arc(540, 1180, 120, 0, 7); c.fill(); glow(c, 540, 1180, 400, '255,210,140', 0.5);
  ridges(c, t, ['#a05a7a', '#7a4a6a', '#5a3a58', '#3f2a48'], 1100, 90, 130);
  if (t > 85.6 && t < 86.0) bolt(c, 900, 300, 960, 1150, 99, 6, 0.7);
  person(c, 380, 1860, 1.3, { ...ROY, face: 'happy', pose: t > u2 ? 'wave' : 'stand' }, t);
  drawHost(c, { pose: t > u2 ? 'thumbsup' : 'serious', x: 760, ground: 1890, s: 0.52, flip: -1, alpha: 1, head: Math.sin(t * 2) * 0.06, emote: t > u2 + 0.6 ? 'sparkle' : null, emoteU: prog(t, u2 + 0.6, u2 + 0.8) }, t);
  for (let k = 0; k < 7; k++) { const t0 = C.l18p1 + 0.05 + k * 0.1; if (t < t0) continue; const a = Math.PI * (0.15 + 0.7 * k / 6), x = 540 - Math.cos(a) * 400, y = 780 - Math.sin(a) * 240, u = E.outBack(prog(t, t0, t0 + 0.25), 2); c.save(); c.translate(x, y); c.scale(u, u); c.fillStyle = 'rgba(16,19,24,0.8)'; c.beginPath(); c.arc(0, 0, 50, 0, 7); c.fill(); iconBolt(c, 0, 0, 0.95); c.restore(); checkPop(c, x + 34, y + 34, 22, t, u2 + 0.05 + k * 0.07); }
  if (t > u2) { const u = E.outBack(prog(t, u2, u2 + 0.3), 2); c.save(); c.translate(540, 260); c.scale(u, u); text(c, '7× GETROFFEN', 0, -10, { w: 900, s: 72, fill: '#ffffff', stroke: '#101318', sw: 10 }); text(c, '7× ÜBERLEBT', 0, 80, { w: 900, s: 72, fill: '#7be08a', stroke: '#101318', sw: 10 }); c.restore(); }
}

// ------------------------------------------------------------------ frame: hard cuts, slow camera push on every shot
function shake(t) {
  let x = 0, y = 0;
  for (const [cue, amp] of [[ST.s0, 8], [ST.s42, 12], [ST.s69, 12], [ST.s70, 10], [ST.s72, 10], [ST.s76, 10], [ST.s77, 10], [ST.sfrau, 10], [ST.s15, 6]]) {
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
