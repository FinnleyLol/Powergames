"""The owner's own recording -> repaired, pauses cut.  python cut_voice.py raw48k.wav  -> build/voice_cut.wav, build/cutlist.json
Every pause is shortened: a breath inside a thought, a little more where a new thought starts. One false start is dropped."""
import sys, json, subprocess, numpy as np, soundfile as sf
SRC = sys.argv[1]; R = 48000
# the recording is overdriven: rebuild the flattened peaks first, with headroom
subprocess.run(['ffmpeg', '-nostdin', '-y', '-loglevel', 'error', '-i', SRC, '-af', 'volume=-9dB,adeclip=w=55:o=75:a=8:t=6:m=a', '-ac', '1', '-c:a', 'pcm_f32le', 'build/declip.wav'], check=True)
a, r = sf.read('build/declip.wav', dtype='float32'); assert r == R
raw = sf.read(SRC, dtype='float32')[0].mean(1)[:len(a)]
h = int(.01 * R); e = 20 * np.log10(np.sqrt((raw[:len(raw) // h * h].reshape(-1, h) ** 2).mean(1)) + 1e-7); sp = e > -36
# spoken stretches; gaps under 0.16 s belong to the speech
seg = []; i = 0
while i < len(sp):
    if sp[i]:
        j = i
        while j < len(sp) and sp[j]: j += 1
        if seg and i - seg[-1][1] < 16: seg[-1][1] = j
        elif j - i >= 4: seg.append([i, j])
        i = j
    else: i += 1
seg = [[max(0, a0 * .01 - .05), b0 * .01 + .09] for a0, b0 in seg]
DROP = (88.0, 90.45)  # "If you are interested in what's coming to..." - said again right after
seg = [s for s in seg if not (s[0] >= DROP[0] - .1 and s[1] <= DROP[1] + .1)]
NEW = [7.5, 13.0, 16.3, 22.4, 26.5, 31.2, 35.7, 40.9, 49.8, 55.9, 59.9, 66.2, 71.8, 74.9, 76.9, 82.9, 86.5, 90.9, 97.9]  # a new thought starts here
o = []; t = .35; L = []
for k, (s, e_) in enumerate(seg):
    if k:
        t += .26 if any(abs(s - n) < .35 for n in NEW) else .07
    n0, n1 = int(s * R), min(len(a), int(e_ * R)); c = a[n0:n1].copy(); f = int(.012 * R); g = int(.05 * R); c[:f] *= np.linspace(0, 1, f); c[-g:] *= np.linspace(1, 0, g) ** 1.5
    L.append([round(s, 3), round(e_, 3), round(t, 3)]); o.append((t, c)); t += len(c) / R
D = t + .4; out = np.zeros(int(D * R), 'float32')
for t0, c in o: i = int(t0 * R); out[i:i + len(c)] += c
sf.write('build/voice_cut.wav', out, R, subtype='FLOAT'); json.dump(L, open('build/cutlist.json', 'w')); print(len(L), 'pieces', round(D, 2), 's from', round(len(a) / R, 2), 'peak', np.abs(out).max())
for q in L: print(q, end=' ')
# tone: less mud, a little more presence, even level
subprocess.run(['ffmpeg', '-nostdin', '-y', '-loglevel', 'error', '-i', 'build/voice_cut.wav', '-af', 'highpass=f=75,afftdn=nr=8:nf=-52,equalizer=f=220:t=q:w=1:g=-2,equalizer=f=450:t=q:w=1.2:g=-1.5,equalizer=f=3600:t=q:w=1.1:g=3,equalizer=f=9500:t=q:w=1:g=2,deesser=i=0.25,acompressor=threshold=-20dB:ratio=2:attack=12:release=140:makeup=1.6,alimiter=limit=0.8', '-ar', '48000', 'build/voice.wav'], check=True)
