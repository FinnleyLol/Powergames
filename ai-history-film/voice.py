"""Voice-over (Kokoro, am_michael) with word timings.  python voice.py build
Lines are (id, text, pause after). Four processes speak at the same time."""
import json, sys, os
VOICE, SPEED = 'am_michael', 0.92
P = [
('a1',"Long before ChatGPT, Claude or even the internet existed, scientists and mathematicians were already exploring the possibility of creating machines capable of thinking for themselves.",1.0),
('b1',"The foundations of artificial intelligence can be traced back to the 17th century, when mathematicians and philosophers began exploring whether human reasoning could be reduced to mathematical rules.",.9),
('c1',"In 1642, Blaise Pascal developed a mechanical calculator capable of performing arithmetic, demonstrating that machines could automate certain intellectual tasks.",.9),
('d1',"Then, in the 19th century, Charles Babbage designed the Analytical Engine, an early concept for a programmable computer.",.5),
('d2',"Ada Lovelace recognized that such a machine could potentially do much more than simply calculate numbers.",.4),
('d3',"Her work helped establish the foundations of computer programming.",.8),
('e1',"However, the true scientific foundations of artificial intelligence began to emerge during the 20th century.",.8),
('f1',"In 1943, Warren McCulloch and Walter Pitts developed a mathematical model of an artificial neuron, inspired by the way neurons function inside the human brain.",.4),
('f2',"This became one of the earliest foundations of modern neural networks.",.9),
('g1',"Then came Alan Turing, a British mathematician who would change the history of computing forever.",.7),
('h1',"In 1950, Turing published a paper titled Computing Machinery and Intelligence, in which he asked a revolutionary question: Can machines think?",1.1),
('h2',"He proposed an experiment, later known as the Turing Test, to determine whether a machine could communicate so convincingly that a human could not reliably distinguish it from another person.",.8),
('h3',"At the time, computers were enormous, expensive machines with extremely limited capabilities.",.3),
('h4',"Yet Turing was already imagining a future where machines could imitate human intelligence.",1.0),
('i1',"The official birth of artificial intelligence as a scientific field came in the summer of 1956.",.5),
('i2',"At Dartmouth College in the United States, a group of scientists gathered to explore the possibility of creating intelligent machines.",.4),
('i3',"Among them were John McCarthy, Marvin Minsky, Claude Shannon and Nathaniel Rochester.",.6),
('i4',"John McCarthy had introduced the term artificial intelligence in the proposal for this conference.",.9),
('j1',"Around the same time, Allen Newell, Herbert Simon and Cliff Shaw developed the Logic Theorist, a program capable of proving mathematical theorems.",.3),
('j2',"It is widely considered one of the first artificial intelligence programs in history.",.7),
('j3',"Scientists were extremely optimistic. Some believed that machines would achieve human-level intelligence within just a few decades.",.9),
('k1',"In 1957, Frank Rosenblatt developed the Perceptron, an early artificial neural network capable of learning to recognize simple patterns.",.9),
('l1',"Then, in 1966, computer scientist Joseph Weizenbaum created ELIZA, one of the earliest chatbots.",.4),
('l2',"ELIZA simulated conversations with humans by recognizing keywords and generating responses based on predefined rules.",.5),
('l3',"Despite its simplicity, some users felt that ELIZA genuinely understood them, even though it had no real understanding of their conversations.",.9),
('m1',"In the late 1960s and early 1970s, researchers also developed Shakey, one of the first mobile robots capable of reasoning about its surroundings and planning its actions.",1.0),
('n1',"But artificial intelligence was about to face its first major crisis.",.8),
('n2',"Researchers had made enormous promises, but computers were simply not powerful enough to deliver them.",.4),
('n3',"AI systems struggled with problems that humans found relatively easy, such as recognizing objects, understanding language and navigating unfamiliar environments.",.8),
('o1',"During the 1970s, governments and investors began reducing funding for artificial intelligence research.",.7),
('o2',"This period became known as the AI Winter.",1.4),
('q1',"In the 1980s, artificial intelligence experienced a revival with the rise of expert systems.",.4),
('q2',"These programs used large collections of rules to imitate the decision-making abilities of human specialists.",.6),
('q3',"Businesses began investing millions of dollars into AI technology, hoping to automate complex professional tasks.",.8),
('r1',"However, expert systems were expensive to maintain, difficult to update and limited in their abilities.",.5),
('r2',"By the late 1980s, enthusiasm began to collapse again, leading to a second AI Winter.",1.1),
('s1',"For many people, artificial intelligence seemed like a technological dream that would never become reality.",.8),
('s2',"But researchers continued working.",1.1),
('t1',"In 1997, IBM's Deep Blue made history by defeating reigning world chess champion Garry Kasparov in a six-game match.",.5),
('t2',"A computer had defeated one of the greatest chess players in the world.",.6),
('t3',"Although Deep Blue was designed specifically for chess, its victory demonstrated that machines could outperform humans in certain intellectual tasks.",.9),
('u1',"During the 2000s, computers became significantly more powerful, the internet provided enormous amounts of data, and machine learning techniques continued to improve.",.6),
('u2',"Instead of programming computers with every possible rule, researchers increasingly focused on teaching machines to learn from examples.",.9),
('v1',"Then, in 2012, a major breakthrough changed everything.",.6),
('v2',"A neural network called AlexNet achieved remarkable results in an international image recognition competition.",.4),
('v3',"It demonstrated the enormous potential of deep learning, a technique that uses multiple layers of artificial neurons to recognize complex patterns.",.7),
('w1',"Technology companies began investing heavily in artificial intelligence.",.8),
('x1',"In 2015, OpenAI was founded.",.5),
('x2',"One year later, Google DeepMind's AlphaGo defeated Lee Sedol, one of the world's greatest Go players, achieving something many experts had believed was still years away.",.9),
('y1',"Then, in 2017, researchers at Google published a paper titled Attention Is All You Need, introducing a new neural network architecture called the Transformer.",.5),
('y2',"This invention would become the foundation of many of the most powerful language models in the world.",.9),
('z1',"In 2018, OpenAI introduced GPT-1, followed by GPT-2 in 2019 and GPT-3 in 2020.",.8),
('z2',"In 2021, Anthropic was founded by former OpenAI employees, focusing on the development of advanced and reliable artificial intelligence.",.9),
('z3',"And finally, on November 30, 2022, OpenAI launched ChatGPT, bringing generative artificial intelligence into the mainstream.",.3),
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
    sr = 24000; t = 2.6; out = []; pieces = []
    for (n, x, ws), (id, txt, pause) in zip(R, P): out.append(dict(id=id, text=txt, t0=round(t, 3), t1=round(t + len(x) / sr, 3), words=[[w, round(t + a, 3), round(t + b, 3)] for w, a, b in ws])); pieces.append((t, x)); t += len(x) / sr + pause
    dur = round(t + 7, 2); v = np.zeros(int(dur * sr) + 1, np.float32)
    for t0, x in pieces: i = int(t0 * sr); v[i:i + len(x)] += x
    B = sys.argv[1]; sf.write(B + '/voice_raw.wav', v, sr); json.dump(dict(duration=dur, phrases=out), open(B + '/timeline.json', 'w'), indent=1)
    for o in out: print(o['id'], o['t0'], o['t1'])
    print('dur', dur)
