"""Voice-over (Kokoro, am_michael) with word timings.  python voice.py build
Lines are (id, text, pause after). '|' is a breath inside a line."""
import soundfile as sf, numpy as np, json, sys
VOICE, SPEED = 'am_michael', 0.89
P = [
('a1',"Tokyo. Half past two in the morning.",.6),
('a2',"The convenience store is open. It always is.",1.2),
('b1',"Japan has about fifty-six thousand of these stores.",.5),
('b2',"What it does not have, is enough people to run them.",.9),
('b3',"By twenty forty, the country could be short of eleven million workers.",1.3),
('c1',"Behind the fridge, someone has to refill the shelves. Up to a thousand bottles and cans a day. In the cold.",.9),
('c2',"So in twenty twenty-two, the chain FamilyMart began to put robots in there. In three hundred stores.",.9),
('c3',"The robot looks at the shelf with its cameras. It finds the gap. It picks the right bottle, and pushes it into place.",.7),
('c4',"Again, and again, all night long.",1.2),
('d1',"About ninety-six times out of a hundred, that works.",.7),
('d2',"But sometimes, a bottle slips.",1.3),
('d3',"Then, someone puts on a headset.",.8),
('d4',"Not in Tokyo. In Manila, three thousand kilometers away.",1.0),
('d5',"A worker in the Philippines sees through the eyes of the robot. They move their hand. And in Tokyo, the arm picks up the bottle.",.9),
('d6',"One person watches about fifty robots at the same time.",.6),
('d7',"For a reported two hundred and fifty to three hundred and fifteen dollars a month.",1.4),
('e1',"In the morning, the next AI is already waiting. It lives in a tablet.",.8),
('e2',"At Seven-Eleven, it suggests how much of each product the store should order. From past sales, the weather, and the day of the week.",.8),
('e3',"Rain tomorrow? Fewer cold drinks. More hot noodles.",.8),
('e4',"The company says, that saves about thirty minutes a day.",.6),
('e5',"But the final decision is still made by a person.",1.3),
('f1',"And in the evening, an AI fights against the bin.",.5),
('f2',"At Lawson, it tells the staff when to put a discount on a rice ball. Before nobody wants it anymore.",1.4),
('g1',"So who works in this store? A robot in the fridge. A program in the tablet. A pilot in Manila.",.7),
('g2',"And at the counter, a human being.",1.3),
('h1',"In Japan, AI does not only take work away. It fills the places, where nobody is left.",.9),
('h2',"But some of the work did not disappear at all. It just moved to where nobody sees it.",.3),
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
    dur = round(float(t) + 6.5, 2); v = np.zeros(int(dur * sr) + 1, np.float32)
    for t0, x in pieces: i = int(t0 * sr); v[i:i + len(x)] += x
    B = sys.argv[1]; sf.write(B + '/voice_raw.wav', v, sr); json.dump(dict(duration=dur, phrases=out), open(B + '/timeline.json', 'w'), indent=1)
    for o in out: print(o['id'], o['t0'], o['t1'])
    print('dur', dur)
