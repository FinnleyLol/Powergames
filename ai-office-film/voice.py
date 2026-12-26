"""Voice-over (Kokoro, am_michael) with word timings.  python voice.py build
Lines are (id, text, pause after). '|' is a breath inside a line."""
import soundfile as sf, numpy as np, json, sys
VOICE, SPEED = 'am_michael', 0.89
P = [
('a1',"For a long time, this was the safe job. Not the mine. Not the building site. The office.",.7),
('a2',"Nobody falls from a desk.",1.3),
('b1',"But the risk has moved.",.7),
('b2',"One in four workers in the world has a job, that generative AI can touch. And nobody is more exposed, than the people in the office.",1.1),
('c1',"Because an office runs on text. Emails. Forms. Tables. Reports. And that is exactly, what the machine can read, and write.",1.3),
('d1',"Danger number one. It happens quietly.",.7),
('d2',"First, the AI answers the emails. Then, it fills in the forms. Then, it picks up the phone.",.9),
('d3',"At the software company Salesforce, nine thousand people worked in customer support. Then the AI came. Now, it is about five thousand.",1.3),
('e1',"Danger number two. You train it yourself.",.7),
('e2',"In twenty twenty-six, Meta began to record how employees type, click, and move the mouse. To teach an AI, how office work is done.",1.3),
('f1',"Danger number three. It does not hit everyone equally.",.7),
('f2',"In rich countries, almost one in ten women works in a job with the highest risk. Among men, it is one in thirty.",1.0),
('f3',"And in the Philippines, almost two million people work in call centers, and in offices for foreign companies. By some estimates, one million of these jobs are at risk.",1.2),
('g1',"In the United States, companies blamed AI for more than a hundred and forty thousand job cuts, in twenty twenty-six. That is one in five.",1.3),
('h1',"And danger number four. The boss believes in the AI, before it works.",.8),
('h2',"The consulting firm Deloitte sold a report to the Australian government. With sources, that did not exist. It had used AI, and paid part of the money back.",1.0),
('h3',"And in one survey, more than half of the companies that cut jobs for AI, said it was the wrong decision.",1.4),
('i1',"So, is the office dying? Not yet. Researchers at Yale still see no big break in the job market.",1.1),
('i2',"But look closely. A desk does not disappear with a bang. Someone leaves. And nobody new comes.",1.2),
('i3',"One light. Then, the next.",.3),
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
    dur = round(float(t) + 7.0, 2); v = np.zeros(int(dur * sr) + 1, np.float32)
    for t0, x in pieces: i = int(t0 * sr); v[i:i + len(x)] += x
    B = sys.argv[1]; sf.write(B + '/voice_raw.wav', v, sr); json.dump(dict(duration=dur, phrases=out), open(B + '/timeline.json', 'w'), indent=1)
    for o in out: print(o['id'], o['t0'], o['t1'])
    print('dur', dur)
