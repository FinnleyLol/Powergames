"""Voice-over (Kokoro, am_michael) with word timings.  python voice.py build
Lines are (id, text, pause after). Four processes speak at the same time."""
import json, sys, os
VOICE, SPEED = 'am_michael', 1.03
P = [
('a1','We have to talk about CapCut.',0.45),
('a2','I just minded my business, lived in the day as usual and opened CapCut to edit a video,',0.12),
('a3','and it hit me again.',0.75),
('b1','CapCut is literally one of the worst cases of capitalism,',0.25),
('b2','like, how can you start and pretend to be a super advanced and professional video editing platform for phones that is free,',0.18),
('b3','and you market all your features, like effects and videocuts, as freely available,',0.25),
('b4','and then after 2020, when TikTok brought the hype to CapCut, and CapCut got so popular,',0.25),
('b5','then you guys just give everything a price.',0.35),
('b6','Nothing is for free anymore.',0.75),
('c1','CapCut made many different subscription plans, like CapCut Standard with a price of 12 dollars per month,',0.3),
('c2',"then there's the Standard Plus Plan that costs 24 dollars a month,",0.3),
('c3',"then there's CapCut Pro that costs 24 dollars per month,",0.25),
('c4',"and then there's the Pro Plus plan that costs 35 dollars per month.",0.4),
('c5','Also there is CapCut Ultra that costs 68 dollars per month',0.25),
('c6','and CapCut Ultra Plus that costs 123 dollars per month.',0.45),
('c7','Finally, we have CapCut Teams that costs 50 dollars per month.',0.6),
('c8',"They can't be serious, bro. This is so ridiculous if you think about it.",0.4),
('c9',"There's more subscription plans than I have brain cells.",0.7),
('d1','This is literally capitalism, end boss!',0.6),
('d2',"You begin free or with low prices, and then when there's enough potential customers,",0.2),
('d3','you wanna expand your net worth and want more and more and more to fill your pockets until they burst,',0.3),
('d4','so you keep engaging the prices until they get mad.',0.5),
('d5','And even when a lot of people complain about this issue with CapCut, they still gonna do it anyway.',0.45),
('d6','Money tastes so good for them.',0.8),
('e1',"Did you guys know that CapCut is owned by ByteDance? It's a Chinese tech company, the same company behind early TikTok.",0.5),
('e2','ByteDance is so heavily rich, they have a net worth of around 400 to 600 billion dollars.',0.55),
('e3',"Do they care even the slightest about their users? No, they don't.",0.4),
('e4','All they want is money.',0.7),
('f1',"If you don't pay, you get punished with only being able to use maybe 10 effects out of 1000.",0.45),
('f2','This is a giant paywall.',0.7),
('g1',"And we don't have much options left, because other editing apps are often the same.",0.6),
('h1',"Since 2017 I'm actively looking for an editing app, and first I used Kinny Master,",0.2),
('h2',"but I had to pay to remove the watermark, and it's just so annoying. Always the damn watermark, ya.",0.55),
('i1','Then I switched to CapCut, because at this time it seemed to be a good free app without watermark,',0.3),
('i2',"but now it's getting ridiculous with the barriers and paywall.",0.7),
('j1',"I don't think that the society will allow this for a long time.",0.4),
('j2','The voices rise and criticism is getting louder, because we cannot accept this.',0.7),
('k1','If they keep going like this, I will program my own editing app with AI.',0.6),
('k2',"At least my AI isn't based on massive capitalism right now.",0.3),
]
def part(k):
    import torch, numpy as np; torch.set_num_threads(1)
    from kokoro import KPipeline
    p = KPipeline(lang_code='a', repo_id='hexgrad/Kokoro-82M'); sr = 24000; R = []
    for n in range(k, len(P), 4):
        id, txt, pause = P[n]; xs = []; ws = []; off = 0
        for r in p(txt, voice=VOICE, speed=SPEED):
            a = r.audio.numpy()
            for q in r.tokens:
                if q.start_ts is not None and q.text.strip(' ,.:-?'): ws.append([q.text, off + q.start_ts, off + (q.end_ts or q.start_ts + .2)])
            xs.append(a); off += len(a) / sr
        x = np.concatenate(xs); e = np.convolve(np.abs(x), np.ones(240) / 240, 'same'); ix = np.where(e > .006)[0]; s = max(0, ix[0] - 480); z = min(len(x), ix[-1] + 1900); x = x[s:z].copy(); x[:200] *= np.linspace(0, 1, 200); x[-900:] *= np.linspace(1, 0, 900); R.append((n, x, [[w, max(0, a - s / sr), b - s / sr] for w, a, b in ws]))
    return R
if __name__ == '__main__':
    import numpy as np, soundfile as sf; from multiprocessing import get_context
    with get_context('spawn').Pool(4) as pool: R = sorted([q for r in pool.map(part, range(4)) for q in r], key=lambda q: q[0])
    sr = 24000; t = .5; out = []; pieces = []
    for (n, x, ws), (id, txt, pause) in zip(R, P): out.append(dict(id=id, text=txt, t0=round(t, 3), t1=round(t + len(x) / sr, 3), words=[[w, round(t + a, 3), round(t + b, 3)] for w, a, b in ws])); pieces.append((t, x)); t += len(x) / sr + pause
    dur = round(t + 3.4, 2); v = np.zeros(int(dur * sr) + 1, np.float32)
    for t0, x in pieces: i = int(t0 * sr); v[i:i + len(x)] += x
    B = sys.argv[1]; sf.write(B + '/voice_raw.wav', v, sr); json.dump(dict(duration=dur, phrases=out), open(B + '/timeline.json', 'w'), indent=1)
    for o in out: print(o['id'], o['t0'], o['t1'])
    print('dur', dur)
