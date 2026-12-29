import { E, clamp, lerp, V } from './h.js';
export function focusAt(t, K) { let i = 0; while (i + 1 < K.length && K[i + 1][0] <= t) i++; const a = K[i], b = K[Math.min(K.length - 1, i + 1)], u = a === b ? 0 : E.io(clamp((t - a[0]) / (b[0] - a[0]))); return V(lerp(a[1], b[1], u), lerp(a[2], b[2], u), lerp(a[3], b[3], u)); }
