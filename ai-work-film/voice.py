"""Voice-over (Kokoro, am_michael) with word timings.  python voice.py build
Lines are (id, text, pause after). '|' is a breath inside a line."""
import soundfile as sf, numpy as np, json, sys
VOICE, SPEED = 'am_michael', 0.89
P = [
('a1',"In nineteen hundred, four out of ten American workers worked on a farm.",.5),
('a2',"A century later, it was two out of a hundred.",1.0),
('b1',"Machines took the work. But people did not run out of things to do.",.6),
('b2',"Most of today's jobs did not even exist in nineteen forty.",1.3),
('c1',"Again and again, a machine replaced our muscles, and work moved from the hand to the head.",.9),
('c2',"Now, a machine is coming for the head.",1.5),
('d1',"Artificial intelligence writes,",.3),('d2',"draws,",.35),('d3',"translates,",.35),('d4',"calculates,",.3),('d5',"and codes.",.7),
('d6',"It does not get tired. And it learns from everything we have ever done.",1.3),
('e1',"The International Monetary Fund estimates that almost forty percent of all jobs worldwide are exposed to AI.",.6),
('e2',"In rich countries, it is about sixty.",1.3),
('f1',"But exposed does not mean erased.",.6),
('f2',"A job is not one thing. It is a bundle of tasks.",.6),
('f3',"AI rarely takes the whole bundle. It pulls out single threads.",1.0),
('f4',"For some people, the job becomes faster, and better.",.8),
('f5',"For others, so many threads disappear, that nothing is left to hold.",1.4),
('g1',"The first cracks are already visible, and they are at the bottom of the ladder.",.7),
('g2',"In exposed professions in the United States, the number of young workers has fallen almost a fifth behind other jobs.",.7),
('g3',"If AI does the work of beginners, how does anyone become an expert?",1.5),
('h1',"And replacement does not always work.",.5),
('h2',"The payment company Klarna said its AI did the work of seven hundred agents.",.7),
('h3',"A year later, it was hiring people again, because the quality had suffered.",1.4),
('i1',"By twenty thirty, the World Economic Forum expects ninety-two million jobs to disappear,",.4),
('i2',"and one hundred and seventy million new ones to appear, and not only because of AI.",.8),
('i3',"That sounds like good news. But the new jobs will not be in the same place, or for the same people.",1.4),
('j1',"Some things remain hard to replace.",.6),
('j2',"A hand that comforts.",.8),('j3',"A decision that someone has to answer for.",.8),('j4',"Trust.",1.4),
('k1',"So the question is not only what AI can do.",.5),
('k2',"The question is who gets the time it saves,",.5),('k3',"and who carries the cost of the change.",1.5),
('l1',"AI may replace tasks. It may even replace jobs.",.8),
('l2',"But it cannot decide what our work is worth.",0)]
if __name__ == '__main__':
    from kokoro import KPipeline
    p = KPipeline(lang_code='a', repo_id='hexgrad/Kokoro-82M'); sr = 24000; t = 2.4; out = []; pieces = []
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
    dur = round(float(t) + 7.0, 2); v = np.zeros(int(dur * sr) + 1, np.float32)
    for t0, x in pieces: i = int(t0 * sr); v[i:i + len(x)] += x
    B = sys.argv[1]; sf.write(B + '/voice_raw.wav', v, sr); json.dump(dict(duration=dur, phrases=out), open(B + '/timeline.json', 'w'), indent=1)
    for o in out: print(o['id'], o['t0'], o['t1'])
    print('dur', dur)
