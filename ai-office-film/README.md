# One light, then the next – the danger for office jobs

A 2:41 documentary essay (1920 × 1080, 30 fps, no film grain) about AI and office jobs around the world. The office used to be the safe job. Now four dangers hit it: the job shrinks quietly, people train their own replacement, it does not hit everyone equally, and bosses believe in the AI before it works.

| File | |
|---|---|
| `output/ai_office_1080p.mp4` | the film |
| `output/ai_office.srt` | subtitles |
| `output/ai_office_voice_and_effects_no_music.m4a` | soundtrack without music |

## Shots

I = icon diagram, D = 3D infographic or tactile, C = cinematic 3D

| Time | Spoken | Seen |
|---|---|---|
| 0:00 C | not the mine, not the building site, the office | a desk by the window, a miner in a tunnel, a worker on a steel beam, the desk again |
| 0:12 I | the risk has moved | a warning sign jumps from the miner to the builder to the desk |
| 0:14 I | one in four workers | sixty workers, fifteen light up |
| 0:20 I | nobody is more exposed than the office | bars for five kinds of work, one shoots up |
| 0:25 I | emails, forms, tables, reports | four papers, their lines flow into a chip, which writes a new page |
| 0:35 I | it happens quietly | three tasks move from a person to a robot, the person gets smaller |
| 0:46 D | nine thousand, then five thousand | an office tower with ninety windows, forty go dark (1 window = 100 people) |
| 0:58 C | you train it yourself | keys and mouse leave traces of light, then a glowing figure repeats them |
| 1:12 I | one in ten women, one in thirty men | thirty women and thirty men, three against one |
| 1:26 I | two million, one million at risk | twenty towers in Manila, ten turn red (1 tower = 100,000 jobs) |
| 1:38 D | 140,000 job cuts, one in five | 692 moving boxes, 142 orange (1 box = 1,000 jobs) |
| 1:50 I | the boss believes before it works | a worker carries a box out, a robot that is still loading takes the desk |
| 1:56 D | sources that did not exist | a report, a stamp, a list of sources with holes, money back |
| 2:08 I | more than half: the wrong decision | twenty companies, eleven regret it |
| 2:16 D | no big break in the job market | a chalk line that keeps going, a crash that is wiped away |
| 2:24 C | someone leaves, nobody new comes | a woman carries her box out, the lamp on her desk goes off |
| 2:32 C | one light, then the next | the tower goes dark window by window |

## Facts and sources

- One in four workers worldwide in a job with some exposure to generative AI, clerical jobs most exposed; highest risk 9.6 % of women's and 3.5 % of men's jobs in high-income countries: [ILO / NASK, 2025](https://www.ilo.org/publications/generative-ai-and-jobs-refined-global-index-occupational-exposure), [UN News](https://news.un.org/en/story/2025/05/1163486). Exposure does not mean that a job disappears.
- Salesforce, support staff from about 9,000 to about 5,000: [NBC News](https://www.nbcnews.com/business/business-news/salesforce-ceo-confirms-4000-layoffs-need-less-heads-ai-rcna228703). According to the company, part of the staff moved to other areas ([heise](https://heise.de/-10629333)).
- Meta records typing, clicks and mouse movement of US staff for AI training: [TechCrunch, April 2026](https://techcrunch.com/2026/04/21/meta-will-record-employees-keystrokes-and-use-it-to-train-its-ai-models/). Meta says the data is not used to rate employees.
- Philippines, about 1.89 million people in the industry: [The Manila Times](https://www.manilatimes.net/2026/11/15/business/sunday-business-it/ai-puts-philippine-bpo-jobs-growth-under-pressure/2470025); about one million jobs at risk by 2030 (industry estimates cited by Capital Economics): [Manila Bulletin](https://mb.com.ph/2026/08/13/philippines-risks-missing-ai-boom-as-bpo-jobs-face-automation-threat)
- 142,393 US job cuts blamed on AI from January to November 2026, about 21 % of 692,510: [Challenger, Gray & Christmas](https://www.challengergray.com/blog/challenger-report-november-2026-job-cut-plans-rise-71/). These are the reasons companies give, not proof. The figure covers all jobs, not only office jobs.
- Deloitte report for the Australian government, partial refund: [The Register](https://www.theregister.com/2025/10/06/deloitte_ai_report_australia/), [Fortune](https://fortune.com/2025/10/07/deloitte-ai-australia-government-report-hallucinations-technology-290000-refund/)
- 55 % of the companies that cut jobs because of AI call it the wrong decision: [Orgvue, 2025](https://www.orgvue.com/news/55-of-businesses-admit-wrong-decisions-in-making-employees-redundant-when-bringing-ai-into-the-workforce/)
- No large-scale disruption of the US job market so far: [The Budget Lab at Yale, December 2026](https://interactives.budgetlab.yale.edu/tools/ai-labor-market-tracker/?tab=current-update)

Made up for the picture: the bars for the other kinds of work (only the order "office highest" is from the ILO), the chalk line, the order in which windows go dark, which of the six sources are missing, the amount of money that comes back.

## Media and licences

No stock footage, no photos, no logos. Pictures, music and sounds are made in code.

- Figures: [MakeHuman](https://github.com/makehumancommunity/makehuman) base models and clothes, CC0
- Icons: [Health Icons](https://healthicons.org), CC0, and own drawings in `src/icons.js`
- Voice: [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M), Apache 2.0 (synthetic voice)
- Fonts: Archivo, JetBrains Mono, Instrument Serif, SIL Open Font License
- 3D: [three.js](https://threejs.org), MIT

## Build

```
npm install
mkdir -p build && ffmpeg -i assets/voice/voice_raw.flac build/voice_raw.wav && cp assets/voice/timeline.json build/
bash finish.sh voice && python3 timing.py && python3 audio.py
node smoke.mjs                          # draws every scene once, reports errors
node render.mjs --seg v1 --resume 1
bash finish.sh
```
