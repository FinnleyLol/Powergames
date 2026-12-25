"""Voice-over (Kokoro, am_michael) with word timings.  python voice.py build
Lines are (id, text, pause after). '|' is a breath inside a line."""
import soundfile as sf, numpy as np, json, sys
VOICE, SPEED = 'am_michael', 0.89
P = [
('t1',"Artificial intelligence is one of the fastest-growing industries in the world.",.45),
('t2',"Billions of dollars are being invested into new technologies, powerful computers, and increasingly intelligent AI systems.",.8),
('b1',"But behind this technological revolution lies a massive financial problem.",.7),
('b2',"Artificial intelligence is extremely expensive.",1.5),
('d1',"Developing an advanced AI model requires thousands of powerful processors,",.25),
('d2',"enormous data centers,",.3),('d3',"highly skilled researchers,",.25),('d4',"and massive amounts of electricity.",.8),
('c1',"Training a single advanced model can cost hundreds of millions of dollars,",.35),
('c2',"and those expenses are only the beginning.",1.2),
('u1',"Unlike traditional software, artificial intelligence costs money every time someone uses it.",.55),
('u2',"Every generated image,",.3),('u3',"every answered question,",.3),('u4',"and every line of generated code",.15),('u5',"requires computing power.",.9),
('m1',"With millions of people using AI every day, these expenses can quickly become enormous.",1.0),
('e1',"Data centers need electricity around the clock.",.5),
('e2',"Powerful processors require cooling, maintenance, and eventual replacement.",.7),
('e3',"Companies must also pay employee salaries,",.3),('e4',"purchase hardware,",.3),('e5',"and continuously invest in research and development.",1.1),
('w1',"But where does all the money come from?",1.0),
('w2',"AI companies generate revenue through subscriptions,",.25),('w3',"business contracts,",.25),('w4',"API services,",.25),('w5',"and licensing agreements.",.7),
('w6',"However, generating revenue does not necessarily mean generating profit.",.6),
('w7',"A company can earn billions of dollars every year, and still lose money, because its operating expenses are even higher.",1.2),
('f1',"Another major problem is that many people expect artificial intelligence to be free, or extremely affordable.",.55),
('f2',"Companies offer free services to attract users, but every interaction still costs them money.",1.0),
('s1',"Even paid subscriptions are not always profitable.",.5),
('s2',"Heavy users can consume more computing resources than their monthly subscription covers.",1.1),
('p1',"As AI becomes more advanced, features such as video generation,",.2),('p2',"complex reasoning,",.25),('p3',"and autonomous agents,",.3),
('p4',"can require significantly more computing power, creating additional financial pressure.",1.1),
('i1',"For now, many AI companies rely on enormous investments from venture capitalists, technology corporations, and other investors.",.6),
('i2',"These investors are betting that artificial intelligence will eventually become one of the most profitable industries in history.",.8),
('i3',"But that future is not guaranteed.",1.4),
('r1',"Companies cannot rely on outside investment forever.",.5),
('r2',"Eventually, they need to generate enough money to cover their expenses, and deliver returns to their investors.",1.0),
('n1',"This has raised concerns about a potential AI bubble.",.7),
('n2',"If companies are valued based on expectations of future profits, rather than sustainable financial performance,",.4),
('n3',"what happens if those expectations are never met?",2.0),
('x1',"Some companies may be forced to increase subscription prices,",.35),('x2',"introduce advertisements,",.35),('x3',"restrict free access,",.35),('x4',"reduce spending,",.35),('x5',"or even shut down entirely.",1.4),
('h1',"However, technological improvements could also make artificial intelligence significantly cheaper to operate.",.6),
('h2',"More efficient models,",.3),('h3',"better processors,",.3),('h4',"and optimized data centers",.15),('h5',"could reduce costs and improve profit margins.",1.1),
('g1',"The future of artificial intelligence therefore depends on more than technological progress.",.6),
('g2',"It also depends on whether the industry can build a financially sustainable business model.",1.1),
('z1',"Artificial intelligence might be one of the greatest technological breakthroughs in human history.",.9),
('z2',"But even the most advanced technology in the world cannot escape one simple reality.",1.3),
('z3',"Someone has to pay the bills.",0)]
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
