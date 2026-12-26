"""Voice-over (Kokoro, am_michael) with word timings.  python voice.py build
Lines are (id, text, pause after). '|' is a breath inside a line."""
import soundfile as sf, numpy as np, json, sys
VOICE, SPEED = 'am_michael', 0.89
P = [
('a1',"Imagine one whole day in Japan. And no human helps you. Not once.",1.4),
('b1',"It starts on the toilet.",.8),
('b2',"This one has a scanner. A beam of light reads the shape, the color, and the amount, while it falls.",.8),
('b3',"No doctor. No sample. The result is already on your phone.",1.2),
('c1',"Then, you lie down in a washing machine for humans.",.9),
('c2',"It soaps you, rinses you, and dries you. In fifteen minutes. Sensors watch your heartbeat the whole time.",1.2),
('d1',"Outside, the street takes your bicycle.",.7),
('d2',"Eleven meters under the ground, a robot finds a free place for it. And brings it back, in about thirteen seconds.",1.2),
('e1',"Your train has no driver. And that is not even new. This line in Tokyo has been running alone, since nineteen ninety-five.",1.2),
('f1',"For lunch, a cat brings your food. One restaurant group put three thousand of these robots to work.",.9),
('f2',"At the sushi belt, cameras count your plates. And an AI notices, if someone takes the food, and puts it back.",1.3),
('g1',"And who builds all these robots?",.7),
('g2',"Robots.",1.1),
('g3',"At the foot of Mount Fuji, machines build new machines. For up to thirty days, without a human. Nobody needs the light.",1.4),
('h1',"Even science works alone now.",.7),
('h2',"In Tokyo, an AI has the idea, writes the code, runs the experiment, and writes the paper.",.7),
('h3',"One of its papers passed the review, at a scientific workshop.",1.2),
('i1',"And at night, in the nursing home, the mattress keeps watch. It knows who sleeps, who wakes up, and who gets out of bed.",1.5),
('j1',"So where did all the people go?",.9),
('j2',"Some are missing. Japan is getting older, and smaller.",.9),
('j3',"Others are being replaced. The bank Mizuho wants AI to take over the work of five thousand office clerks, within ten years.",1.4),
('k1',"Everything is clean. Everything is on time. Everything works.",1.2),
('k2',"But all day long, nobody said good morning.",.3),
]
if __name__ == '__main__':
    from kokoro import KPipeline
    p = KPipeline(lang_code='a', repo_id='hexgrad/Kokoro-82M'); sr = 24000; t = 2.6; out = []; pieces = []
    for id, txt, pause in P:
        xs = []; ws = []; off = 0
        for r in p(txt, voice=VOICE, speed=SPEED):
            a = r.audio.numpy()
            for k in r.tokens:
                if k.start_ts is not None and k.text.strip(' ,.:-?'): ws.append([k.text, off + k.start_ts, off + (k.end_ts or k.start_ts + .2)])
            xs.append(a); off += len(a) / sr
        x = np.concatenate(xs); e = np.convolve(np.abs(x), np.ones(240) / 240, 'same'); ix = np.where(e > .006)[0]; s = max(0, ix[0] - 480); q = min(len(x), ix[-1] + 1900)
        x = x[s:q].copy(); x[:200] *= np.linspace(0, 1, 200); x[-900:] *= np.linspace(1, 0, 900)
        out.append(dict(id=id, text=txt, t0=round(float(t), 3), t1=round(float(t + len(x) / sr), 3), words=[[w, round(float(t + max(0, a - s / sr)), 3), round(float(t + b - s / sr), 3)] for w, a, b in ws])); pieces.append((t, x)); t += len(x) / sr + pause
    dur = round(float(t) + 6.0, 2); v = np.zeros(int(dur * sr) + 1, np.float32)
    for t0, x in pieces: i = int(t0 * sr); v[i:i + len(x)] += x
    B = sys.argv[1]; sf.write(B + '/voice_raw.wav', v, sr); json.dump(dict(duration=dur, phrases=out), open(B + '/timeline.json', 'w'), indent=1)
    for o in out: print(o['id'], o['t0'], o['t1'])
    print('dur', dur)
