// Shared toolbox: easing, noise, type, grids, 2.5D photo shader, 3D bridge and the "lens" (post-processing).
import * as THREE from 'three';
export { THREE };
export const W = 1920, H = 1080, TAU = Math.PI * 2, PI = Math.PI;
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, u) => a + (b - a) * u;
export const mod = (a, n) => ((a % n) + n) % n;
export const E = {
  lin: u => u, io: u => u < .5 ? 4 * u ** 3 : 1 - (-2 * u + 2) ** 3 / 2, out: u => 1 - (1 - u) ** 3, in: u => u ** 3,
  io2: u => u < .5 ? 2 * u * u : 1 - (-2 * u + 2) ** 2 / 2, sine: u => .5 - .5 * Math.cos(PI * u),
  outX: u => u >= 1 ? 1 : 1 - 2 ** (-10 * u), inX: u => u <= 0 ? 0 : 2 ** (10 * u - 10),
  back: u => 1 + 2.2 * (u - 1) ** 3 + 1.2 * (u - 1) ** 2,
  el: u => u <= 0 ? 0 : u >= 1 ? 1 : 2 ** (-9 * u) * Math.sin((u * 8 - .75) * TAU / 3) + 1,
};
/** eased progress of t between a and b */
export const P = (t, a, b, e = E.io) => e(clamp((t - a) / (b - a)));
export function rng(s) { return () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
export const h1 = n => { const x = Math.sin(n * 127.1 + 11.7) * 43758.5453; return x - Math.floor(x); };
const h3 = (x, y, z) => { let n = Math.imul(x, 374761393) + Math.imul(y, 668265263) + Math.imul(z, 1274126177) | 0; n = Math.imul(n ^ n >>> 13, 1274126177); return ((n ^ n >>> 16) >>> 0) / 4294967295; };
export function noise(x, y = 0, z = 0) {
  const X = Math.floor(x), Y = Math.floor(y), Z = Math.floor(z), f = v => v * v * v * (v * (v * 6 - 15) + 10), u = f(x - X), v = f(y - Y), w = f(z - Z);
  const L = (a, b, t) => a + (b - a) * t;
  return 2 * L(L(L(h3(X, Y, Z), h3(X + 1, Y, Z), u), L(h3(X, Y + 1, Z), h3(X + 1, Y + 1, Z), u), v), L(L(h3(X, Y, Z + 1), h3(X + 1, Y, Z + 1), u), L(h3(X, Y + 1, Z + 1), h3(X + 1, Y + 1, Z + 1), u), v), w) - 1;
}
export const fbm = (x, y, z = 0) => noise(x, y, z) * .55 + noise(x * 2.1, y * 2.1, z + 7) * .28 + noise(x * 4.3, y * 4.3, z + 13) * .17;
export const rgb = h => { const n = parseInt(h.slice(1), 16); return [n >> 16, n >> 8 & 255, n & 255]; };
export const mix = (a, b, u) => { const A = rgb(a), B = rgb(b); return '#' + A.map((v, i) => Math.round(lerp(v, B[i], clamp(u))).toString(16).padStart(2, '0')).join(''); };
export const rgba = (h, a) => { const [r, g, b] = rgb(h); return `rgba(${r},${g},${b},${a})`; };
export function canvas(w = W, h = H) { const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d'); return [c, x]; }

// ---------------------------------------------------------------- type
export const F = {
  wide: (s, w = 900) => ({ font: `${w} ${s}px Archivo`, st: 'expanded' }), arch: (s, w = 700) => ({ font: `${w} ${s}px Archivo`, st: 'normal' }),
  cond: (s, w = 800) => ({ font: `${w} ${s}px Archivo`, st: 'extra-condensed' }), serif: s => ({ font: `400 ${s}px ISerif`, st: 'normal' }),
  ital: s => ({ font: `italic 400 ${s}px ISerif`, st: 'normal' }), mono: (s, w = 500) => ({ font: `${w} ${s}px JBMono`, st: 'normal' }), anton: s => ({ font: `400 ${s}px Anton`, st: 'normal' }), roman: s => ({ font: `700 ${s}px CSC`, st: 'normal' }),
};
export function setF(c, f, track = 0) { c.font = f.font; c.fontStretch = f.st; c.letterSpacing = track + 'px'; }
export function txt(c, s, x, y, f, col, { track = 0, align = 'left', a = 1, base = 'alphabetic', stroke = 0 } = {}) {
  if (a <= .003) return 0;
  c.save(); setF(c, f, track); c.textAlign = align; c.textBaseline = base; c.globalAlpha *= a;
  if (stroke) { c.strokeStyle = col; c.lineWidth = stroke; c.lineJoin = 'round'; c.strokeText(s, x, y); } else { c.fillStyle = col; c.fillText(s, x, y); }
  const w = c.measureText(s).width; c.restore(); return w;
}
export function tw(c, s, f, track = 0) { c.save(); setF(c, f, track); const w = c.measureText(s).width; c.restore(); return w; }
/** letters slide up out of a mask one after another; u = 0..1 in, v = 0..1 out */
export function kin(c, s, x, y, f, col, t, t0, { track = 0, align = 'left', st = .025, d = .5, out = 1e9, size = 100, e = E.outX, stroke = 0, scramble = 0 } = {}) {
  if (t < t0 || t > out + d + st * s.length) return;
  c.save(); setF(c, f, track); c.textBaseline = 'alphabetic'; c.textAlign = 'left';
  const full = c.measureText(s).width; let X = align === 'center' ? x - full / 2 : align === 'right' ? x - full : x;
  c.beginPath(); c.rect(X - size * .3, y - size * 1.02, full + size * .6, size * 1.3); c.clip();
  c.fillStyle = c.strokeStyle = col; c.lineWidth = stroke;
  for (let i = 0; i < s.length; i++) {
    const w = c.measureText(s.slice(0, i + 1)).width - c.measureText(s.slice(0, i)).width, u = P(t, t0 + i * st, t0 + i * st + d, e), v = P(t, out + i * st * .6, out + i * st * .6 + d * .7, E.in);
    let ch = s[i]; if (scramble && u < .92 && ch !== ' ') ch = '01#/<>=+%&'[Math.floor(h1(i * 7 + Math.floor(t * 24)) * 10)];
    const yy = y + (1 - u) * size * 1.15 - v * size * 1.2;
    if (u > 0 && v < 1) stroke ? c.strokeText(ch, X, yy) : c.fillText(ch, X, yy);
    X += w;
  }
  c.restore();
}
export const fmt = n => Math.round(n).toString().replace(/\B(?=(\d{3})+$)/g, ',');
/** small source / caption line */
export function source(c, s, col, a = 1, x = 96, y = H - 56) { txt(c, s, x, y, F.mono(20, 500), col, { a: a * .72, track: .2 }); }
export function leader(c, x0, y0, x1, y1, u, col, w = 2) {
  const mx = x0 + (x1 - x0) * .35; const pts = [[x0, y0], [mx, y1], [x1, y1]];
  const L1 = Math.hypot(mx - x0, y1 - y0), L2 = Math.abs(x1 - mx), L = (L1 + L2) * u; c.save(); c.strokeStyle = c.fillStyle = col; c.lineWidth = w;
  c.beginPath(); c.arc(x0, y0, 5 * Math.min(1, u * 5), 0, TAU); c.fill(); c.beginPath(); c.moveTo(x0, y0);
  if (L <= L1) c.lineTo(lerp(x0, mx, L / L1), lerp(y0, y1, L / L1)); else { c.lineTo(mx, y1); c.lineTo(lerp(mx, x1, (L - L1) / L2), y1); }
  c.stroke(); c.restore();
}
export function rr(c, x, y, w, h, r) { c.beginPath(); c.roundRect(x, y, w, h, r); }
export function cursor(c, x, y, s, col, a = 1) { c.save(); c.globalAlpha *= a; c.fillStyle = col; c.fillRect(x - s * .28, y - s * .5, s * .56, s); c.restore(); }

// ---------------------------------------------------------------- grids (each scene uses another one)
export const grid = {
  mm(c, col, o = [0, 0], s = 24, a = 1) { c.save(); for (const [st, al, lw] of [[s, .22 * a, 1], [s * 5, .5 * a, 1.2]]) { c.globalAlpha = al; c.strokeStyle = col; c.lineWidth = lw; c.beginPath(); for (let x = mod(o[0], st); x < W; x += st) { c.moveTo(x, 0); c.lineTo(x, H); } for (let y = mod(o[1], st); y < H; y += st) { c.moveTo(0, y); c.lineTo(W, y); } c.stroke(); } c.restore(); },
  dots(c, col, o = [0, 0], s = 40, r = 1.6, a = .5) { c.save(); c.globalAlpha = a; c.fillStyle = col; for (let x = mod(o[0], s); x < W + s; x += s) for (let y = mod(o[1], s); y < H + s; y += s) c.fillRect(x - r, y - r, r * 2, r * 2); c.restore(); },
  cross(c, col, o = [0, 0], s = 120, r = 7, a = .5) { c.save(); c.globalAlpha = a; c.strokeStyle = col; c.lineWidth = 1.5; c.beginPath(); for (let x = mod(o[0], s); x < W + s; x += s) for (let y = mod(o[1], s); y < H + s; y += s) { c.moveTo(x - r, y); c.lineTo(x + r, y); c.moveTo(x, y - r); c.lineTo(x, y + r); } c.stroke(); c.restore(); },
  iso(c, col, o = 0, s = 90, a = .3) { c.save(); c.globalAlpha = a; c.strokeStyle = col; c.lineWidth = 1; c.beginPath(); const k = Math.tan(PI / 6); for (let i = -30; i < 40; i++) { const y = i * s + mod(o, s); c.moveTo(0, y); c.lineTo(W, y + W * k); c.moveTo(0, y); c.lineTo(W, y - W * k); } c.stroke(); c.restore(); },
  polar(c, col, x, y, r0, dr, n, sp, a = .3, rot = 0) { c.save(); c.globalAlpha = a; c.strokeStyle = col; c.lineWidth = 1; c.beginPath(); for (let i = 0; i < n; i++) { c.moveTo(x + r0 + i * dr, y); c.arc(x, y, r0 + i * dr, 0, TAU); } for (let i = 0; i < sp; i++) { const q = rot + i / sp * TAU; c.moveTo(x + Math.cos(q) * r0, y + Math.sin(q) * r0); c.lineTo(x + Math.cos(q) * (r0 + n * dr), y + Math.sin(q) * (r0 + n * dr)); } c.stroke(); c.restore(); },
};
export function rad(c, x, y, r, stops, a = 1, op = 'source-over') { c.save(); c.globalAlpha = a; c.globalCompositeOperation = op; const g = c.createRadialGradient(x, y, 0, x, y, r); stops.forEach(([p, s]) => g.addColorStop(p, s)); c.fillStyle = g; c.fillRect(0, 0, W, H); c.restore(); }
export function fill(c, a, b, ang = 0) { if (!b) { c.fillStyle = a; c.fillRect(0, 0, W, H); return; } const g = ang ? c.createLinearGradient(0, 0, W, 0) : c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, a); g.addColorStop(1, b); c.fillStyle = g; c.fillRect(0, 0, W, H); }

// ---------------------------------------------------------------- 3D bridge
let R;
export function renderer() { if (!R) { R = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true }); R.setPixelRatio(1); R.setSize(W, H, false); R.setClearColor(0, 0); R.toneMapping = THREE.ACESFilmicToneMapping; } return R; }
export function draw3(c, scene, cam, a = 1, op = 'source-over') { renderer().render(scene, cam); c.save(); c.globalAlpha *= a; c.globalCompositeOperation = op; c.drawImage(R.domElement, 0, 0); c.restore(); }

// ---------------------------------------------------------------- 2.5D photo: depth parallax, lens blur, halftone, gradient map, "machine view"
const PV = 'varying vec2 v; void main(){ v=uv; gl_Position=vec4(position.xy,0.,1.); }';
const PF = `precision highp float; varying vec2 v; uniform sampler2D tex,dep; uniform vec2 cam,cen,asp; uniform float zoom,amp,focus,dof,ht,cell,px,gm,scan,scanSoft,contour,expo,con,sat,fog,t,al,mv0; uniform vec3 cA,cB,cC,mA,mB,fogC; uniform int dir;
float D(vec2 p){ return texture2D(dep,p).r; }
vec3 T(vec2 p,float b){ if(b<.01) return texture2D(tex,p).rgb; vec3 s=vec3(0); for(int i=0;i<10;i++){ float a=float(i)*2.39996; float r=sqrt((float(i)+.5)/10.)*b; s+=texture2D(tex,p+vec2(cos(a),sin(a))*r*asp*.012,log2(1.+b*4.)).rgb;} return s/10.; }
void main(){ vec2 q=v-.5; vec2 base=cen+q*asp/zoom; vec2 p=base; float d=.5;
 for(int i=0;i<7;i++){ d=D(clamp(p,0.,1.)); p=mix(p, base-cam*(d-focus)*amp, .75); }
 vec2 fr=gl_FragCoord.xy; vec2 pp=p; if(px>1.){ vec2 g=asp/zoom*px/vec2(1920.,1080.); pp=(floor(p/g)+.5)*g; }
 vec3 c=T(pp, dof*abs(d-focus)*2.); float inb=step(0.,p.x)*step(p.x,1.)*step(0.,p.y)*step(p.y,1.);
 c=(c-.5)*con+.5; c*=expo; c=max(c,0.); float l=dot(c,vec3(.3,.59,.11)); c=mix(vec3(l),c,sat);
 vec3 g3=l<.5?mix(cA,cB,l*2.):mix(cB,cC,l*2.-1.); vec3 h=mix(c,g3,gm);
 if(ht>0.){ mat2 m=mat2(.866,.5,-.5,.866); vec2 s=m*fr/cell; vec2 f=fract(s)-.5; float r=sqrt(clamp(l,0.,1.))*.72; float k=smoothstep(r+.09,r-.09,length(f)); vec3 hc=mix(cA,mix(cC,c*1.25,1.-gm),k); h=mix(h,hc,ht);} 
 h=mix(h,fogC,fog*(1.-d));
 // machine view: depth contours + glyph raster
 float cl=d*22.+t*1.2; float w=fwidth(d*22.); float ln=1.-smoothstep(0.,1.6,abs(fract(cl)-.5)/max(w,.02)-.2); vec2 gc=fr/9.; float gl=step(.62-l*.55,fract(sin(dot(floor(gc),vec2(12.9,78.2))+floor(t*9.)*.37)*43758.5))*step(length(fract(gc)-.5),.33); vec3 mv=mix(mA,mB,clamp(gl*l*1.3+ln*.9*(.25+l),0.,1.)); mv+=mB*l*l*.25;
 float ax= dir==1? v.y : v.x; float sc=smoothstep(scan-scanSoft,scan+scanSoft,ax+ (l-.5)*.05); float m=max(contour,sc*step(-5.,scan)); h=mix(h,mix(h*.82+mv*.34,mv,step(.99,mv0)),m);
 float edge=exp(-abs(ax-scan)*90.)*step(-.5,scan)*step(scan,1.02); h+=mB*edge*1.6;
 gl_FragColor=vec4(h,inb*al); }`;
let PS, PC, PM;
export class Photo {
  constructor(img, dep) { this.w = img.width; this.h = img.height; const mk = (i, m) => { const t = new THREE.Texture(i); t.colorSpace = THREE.NoColorSpace; t.generateMipmaps = m; t.minFilter = m ? THREE.LinearMipmapLinearFilter : THREE.LinearFilter; t.anisotropy = 4; t.needsUpdate = true; return t; }; this.tex = mk(img, true); this.dep = dep ? mk(dep, false) : null; }
  /** cx, cy = image point in the frame centre (0..1, y down); zoom 1 = image width fills the frame */
  draw(c, o = {}, a = 1, op = 'source-over') {
    if (!PM) { const V = () => new THREE.Color(); PM = new THREE.ShaderMaterial({ vertexShader: PV, fragmentShader: PF, transparent: true, depthTest: false, blending: THREE.NoBlending, premultipliedAlpha: false, uniforms: { tex: { value: null }, dep: { value: null }, cam: { value: new THREE.Vector2() }, cen: { value: new THREE.Vector2() }, asp: { value: new THREE.Vector2() }, dir: { value: 0 }, ...Object.fromEntries(['zoom', 'amp', 'focus', 'dof', 'ht', 'cell', 'px', 'gm', 'scan', 'scanSoft', 'contour', 'expo', 'con', 'sat', 'fog', 't', 'al', 'mv0'].map(k => [k, { value: 0 }])), ...Object.fromEntries(['cA', 'cB', 'cC', 'mA', 'mB', 'fogC'].map(k => [k, { value: V() }])) } }); PS = new THREE.Scene(); const m = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), PM); m.frustumCulled = false; PS.add(m); PC = new THREE.Camera(); }
    const d = { zoom: 1, amp: .06, focus: .5, dof: 0, ht: 0, cell: 8, px: 1, gm: 0, scan: -9, scanSoft: .01, contour: 0, expo: 1, con: 1, sat: 1, fog: 0, t: 0, al: 1, mv0: 1, cx: .5, cy: .5, cam: [0, 0], cA: '#000000', cB: '#808080', cC: '#ffffff', mA: '#050505', mB: '#ff5a1f', fogC: '#000000', dir: 0, ...o };
    const u = PM.uniforms; for (const k in u) { if (k === 'tex' || k === 'dep') continue; if (k === 'cam') u.cam.value.set(...d.cam); else if (k === 'cen') u.cen.value.set(d.cx, 1 - d.cy); else if (k === 'asp') u.asp.value.set(1, (H / W) * (this.w / this.h)); else if (/^(cA|cB|cC|mA|mB|fogC)$/.test(k)) { const [r, g, b] = rgb(d[k]); u[k].value.setRGB(r / 255, g / 255, b / 255, THREE.NoColorSpace); u[k].value.r = r / 255; u[k].value.g = g / 255; u[k].value.b = b / 255; } else u[k].value = d[k]; }
    u.tex.value = this.tex; u.dep.value = this.dep || this.tex; if (!this.dep) u.amp.value = 0;
    const r = renderer(), tm = r.toneMapping, cs = r.outputColorSpace; r.toneMapping = THREE.NoToneMapping; r.outputColorSpace = THREE.LinearSRGBColorSpace; draw3(c, PS, PC, a, op); r.toneMapping = tm; r.outputColorSpace = cs;
  }
}

// ---------------------------------------------------------------- lens: bloom, halation, chromatic aberration, zoom blur, glitch, grain, vignette, grade
const VS = `#version 300 es
in vec2 p; out vec2 v; void main(){ v=p*.5+.5; gl_Position=vec4(p,0.,1.); }`;
const HD = `#version 300 es
precision highp float; in vec2 v; out vec4 o; uniform sampler2D a,b; uniform vec2 px;`;
const FS = {
  bright: HD + `uniform float th; void main(){ vec3 c=texture(a,v).rgb; float l=max(c.r,max(c.g,c.b)); o=vec4(c*smoothstep(th,th+.35,l),1.); }`,
  down: HD + `void main(){ vec3 c=texture(a,v).rgb*4.; for(int i=0;i<4;i++){ vec2 d=vec2(i<2?-1.:1.,i%2==0?-1.:1.); c+=texture(a,v+d*px*1.5).rgb; } o=vec4(c/8.,1.);} `,
  up: HD + `uniform float k; void main(){ vec3 c=vec3(0); for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++){ float w=(x==0?2.:1.)*(y==0?2.:1.); c+=texture(a,v+vec2(x,y)*px).rgb*w; } o=vec4(c/16.*k+texture(b,v).rgb,1.);} `,
  comp: HD + `uniform float bloom,ca,grain,vig,flash,zb,glitch,t,sat,con,lift,barrel,tear,leak; uniform vec2 zc,shake; uniform vec3 shT,hiT,flC,vigC,halT;
   float H(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
   vec3 S(vec2 u){ return texture(a,clamp(u,.0005,.9995)).rgb; }
   void main(){ vec2 u=v+shake; vec2 q=u-.5; u=.5+q*(1.-barrel*.06+barrel*.16*dot(q,q));
    if(glitch>0.){ float r=floor(u.y*28.+floor(t*24.)*3.1); float g=H(vec2(r,floor(t*24.))); u.x+=(g>1.-glitch*.6?1.:0.)*(H(vec2(r,7.))-.5)*.18*glitch; }
    if(tear>0.) u.x+=sin(u.y*9.+t*20.)*tear*.01;
    vec2 d=u-zc; float ang=dot(q,q); vec3 c;
    if(zb>.001){ c=vec3(0); float j=H(v*vec2(1920,1080)+t)*.9; for(int i=0;i<14;i++){ float s=(float(i)+j)/14.*zb; vec2 e=u-d*s; vec2 k=q*ca*.006*(1.+ang*2.); c+=vec3(S(e+k).r,S(e).g,S(e-k).b);} c/=14.; }
    else { vec2 k=q*ca*.0062*(.2+ang*2.6); c=vec3(S(u+k).r,S(u).g,S(u-k).b); }
    vec3 bl=texture(b,u).rgb; c=1.-(1.-clamp(c,0.,1.))*(1.-clamp(bl*bloom*.62,0.,1.)); c+=halT*dot(bl,vec3(.33))*bloom*.25;
    float l=dot(c,vec3(.3,.59,.11)); c=mix(vec3(l),c,sat); c=(c-.5)*con+.5+lift; c+=shT*(1.-l)*(1.-l)+hiT*l*l;
    c+=leak*vec3(1.,.42,.12)*pow(max(0.,1.-distance(v,vec2(1.05+.1*sin(t*.7),.2+.2*sin(t*.5)))/.9),2.);
    c=mix(c,vigC,vig*smoothstep(.36,.98,length(q*vec2(1.08,1.)))); c=mix(c,flC,flash);
    vec2 gp=floor(v*vec2(1920,1080)/1.35); float n=H(gp+fract(t*7.13)*91.)+H(gp*1.7+fract(t*3.3)*57.)-1.; float n2=H(floor(gp/2.)+fract(t*5.7)*33.)-.5; l=clamp(l,0.,1.); c+=(n*.7+n2*.6)*grain*(.35+1.3*l*(1.-l)); c+=(H(v*vec2(1920,1080)+.5)-.5)/255.; /* invisible dither against banding in dark gradients */
    o=vec4(c,1.);} `,
};
export class Lens {
  constructor(cv) {
    const g = this.g = cv.getContext('webgl2', { preserveDrawingBuffer: true, alpha: false }); this.pr = {};
    const sh = (ty, s) => { const x = g.createShader(ty); g.shaderSource(x, s); g.compileShader(x); if (!g.getShaderParameter(x, g.COMPILE_STATUS)) throw new Error(g.getShaderInfoLog(x)); return x; };
    for (const k in FS) { const p = g.createProgram(); g.attachShader(p, sh(g.VERTEX_SHADER, VS)); g.attachShader(p, sh(g.FRAGMENT_SHADER, FS[k])); g.bindAttribLocation(p, 0, 'p'); g.linkProgram(p); this.pr[k] = p; }
    const b = g.createBuffer(); g.bindBuffer(g.ARRAY_BUFFER, b); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW); g.enableVertexAttribArray(0); g.vertexAttribPointer(0, 2, g.FLOAT, false, 0, 0);
    this.src = this.tex(); this.lv = []; let w = W / 2, h = H / 2; for (let i = 0; i < 6; i++) { this.lv.push([this.fb(w | 0, h | 0), this.fb(w | 0, h | 0)]); w /= 2; h /= 2; }
  }
  tex() { const g = this.g, t = g.createTexture(); g.bindTexture(g.TEXTURE_2D, t); for (const [k, v] of [[g.TEXTURE_MIN_FILTER, g.LINEAR], [g.TEXTURE_MAG_FILTER, g.LINEAR], [g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE], [g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE]]) g.texParameteri(g.TEXTURE_2D, k, v); return t; }
  fb(w, h) { const g = this.g, t = this.tex(); g.texImage2D(g.TEXTURE_2D, 0, g.RGBA8, w, h, 0, g.RGBA, g.UNSIGNED_BYTE, null); const f = g.createFramebuffer(); g.bindFramebuffer(g.FRAMEBUFFER, f); g.framebufferTexture2D(g.FRAMEBUFFER, g.COLOR_ATTACHMENT0, g.TEXTURE_2D, t, 0); return { t, f, w, h }; }
  run(p, dst, a, b, u = {}) { const g = this.g, pr = this.pr[p]; g.useProgram(pr); g.bindFramebuffer(g.FRAMEBUFFER, dst ? dst.f : null); g.viewport(0, 0, dst ? dst.w : W, dst ? dst.h : H); g.activeTexture(g.TEXTURE0); g.bindTexture(g.TEXTURE_2D, a); g.uniform1i(g.getUniformLocation(pr, 'a'), 0); if (b) { g.activeTexture(g.TEXTURE1); g.bindTexture(g.TEXTURE_2D, b); g.uniform1i(g.getUniformLocation(pr, 'b'), 1); } for (const k in u) { const l = g.getUniformLocation(pr, k), v = u[k]; if (!l) continue; if (Array.isArray(v)) v.length === 2 ? g.uniform2f(l, ...v) : g.uniform3f(l, ...v); else g.uniform1f(l, v); } g.drawArrays(g.TRIANGLES, 0, 3); }
  render(cv, o, t) {
    const g = this.g, L = this.lv; g.activeTexture(g.TEXTURE0); g.bindTexture(g.TEXTURE_2D, this.src); g.pixelStorei(g.UNPACK_FLIP_Y_WEBGL, true); g.texImage2D(g.TEXTURE_2D, 0, g.RGBA, g.RGBA, g.UNSIGNED_BYTE, cv);
    this.run('bright', L[0][0], this.src, null, { th: o.th }); for (let i = 1; i < 6; i++) this.run('down', L[i][0], L[i - 1][0].t, null, { px: [1 / L[i - 1][0].w, 1 / L[i - 1][0].h] });
    let last = L[5][0]; for (let i = 4; i >= 0; i--) { this.run('up', L[i][1], last.t, L[i][0].t, { px: [1 / last.w, 1 / last.h], k: .85 }); last = L[i][1]; }
    this.run('comp', null, this.src, last.t, { ...o, grain: 0, t }); // no film grain (owner's rule), whatever a shot asks for
  }
}
export const LENS = { th: .55, bloom: .45, ca: .5, grain: .075, vig: .35, vigC: [0, 0, 0], flash: 0, flC: [1, 1, 1], zb: 0, zc: [.5, .5], glitch: 0, tear: 0, sat: 1.04, con: 1.06, lift: 0, barrel: .25, leak: 0, shake: [0, 0], shT: [0, 0, 0], hiT: [0, 0, 0], halT: [.5, .1, 0] };
export const LIGHT = { th: .97, bloom: .12, vig: .16, vigC: [.25, .2, .15], grain: .09, ca: .35, halT: [0, 0, 0] };
