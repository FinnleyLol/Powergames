# Can machines think? – the history of AI from 1642 to 2022

An 8:19 documentary (1920 × 1080, 30 fps, no film grain): from Pascal's calculator to ChatGPT. The script was written by the owner of this repo and is spoken word for word. First film in the look described in [`STYLE.md`](../STYLE.md), section "The look today": close-ups with a blurred room, blank porcelain faces instead of likenesses, clay extras, dark grey instead of black, red and orange accents.

| File | |
|---|---|
| `output/ai_history_1080p.mp4` | the film |
| `output/ai_history.srt` | subtitles |
| `output/ai_history_voice_and_effects_no_music.m4a` | soundtrack without music |

## Shots

I = diagram or infographic (55 %), C = cinematic 3D (45 %). A small year in the top left corner rolls from date to date.

| Time | Spoken | Seen |
|---|---|---|
| 0:00 C | long before ChatGPT, Claude, the internet | a ride back in time: phone, laptop, old monitor and mainframe go dark, a person writes by candlelight |
| 0:16 I | can reasoning be reduced to rules | ink drawing of a head, a tangle of thoughts is pulled out and becomes lines of logic |
| 0:31 C | 1642, Pascal's calculator | over the shoulder: brass dials turn, digits roll and carry by themselves |
| 0:45 C | Babbage's Analytical Engine | columns of brass figure wheels |
| 0:54 C/I | Ada Lovelace: more than numbers | portrait by candlelight; one punch card shows a sum, notes, a flower, a word; the cards become a program |
| 1:06 I | the 20th century | a ride along the line of time, the 1900s start to glow |
| 1:14 I | 1943, the artificial neuron | nerve cell and formula fire in step, then many of them form a network |
| 1:33 C | Alan Turing | a portrait in front of turning drums |
| 1:40 C | 1950, "Can machines think?" | the paper under a lamp, a red pen underlines the question |
| 1:52 I | the Turing Test | a white model: who asks, a person and a machine behind the wall, then both rooms are closed |
| 2:05 C/I | huge machines, a bold idea | a person in a room that is one computer; its lamps show a thinking head |
| 2:20 C | 1956, Dartmouth College | the campus in summer, the group at the table, four of them by name, the term is typed |
| 2:51 I | the Logic Theorist | a tree of steps, one path reaches the proof |
| 3:08 I | great optimism | a sixties poster: the machine climbs towards the human |
| 3:18 I | 1957, the Perceptron | lamps, wires and knobs that turn until the answer is right |
| 3:29 C/I | 1966, ELIZA | a talk at the terminal; the rule behind the answer; the cabinet behind the wall is almost empty |
| 4:00 C | Shakey | the robot looks, plans its way and drives around the blocks |
| 4:14 C/I | the first crisis | the lamps turn red; what computers could do next to what was needed; a chair, a sentence and a maze as small defeats |
| 4:40 I/C | less money, the AI Winter | coin columns collapse; snow falls in the computer room |
| 4:52 I | expert systems | a specialist's knowledge becomes rule cards, the machine follows them to an answer |
| 5:08 C | companies invest | an office tower cut open, one computer after the other arrives |
| 5:18 C/I | hard to maintain, second winter | towers of rules grow around a desk; a mountain line of enthusiasm |
| 5:33 C | researchers continued working | the windows go out, one stays lit |
| 5:44 C/I | 1997, Deep Blue | the king falls; the tree of moves |
| 6:10 I | data and learning from examples | a globe streams pictures into a chip; rules are thrown away, cats and dogs come in |
| 6:32 I | 2012, AlexNet | a hundred pictures each: 26 wrong, then 15 wrong; the layers of a deep network |
| 6:56 C | investment, OpenAI | server rows rise from the floor; a new name plate |
| 7:06 C | AlphaGo | one stone, and the player who looks at it |
| 7:18 I | 2017, the Transformer | the paper, a sentence in which every word looks at the others, a skyline on one block |
| 7:38 I | GPT-1, 2, 3 | three cubes, volume true to the number of parameters |
| 7:48 I | 2021, Anthropic | people walk from one office to another |
| 8:00 C | 2022, ChatGPT | Turing's question is typed into a phone, then thousands of phones light up |

## Facts and sources

Numbers that are shown but not spoken:

- Wrong pictures in the 2012 competition: 15.3 % for AlexNet, 26.2 % for the second best (top-5 error): [Krizhevsky, Sutskever, Hinton 2012](https://papers.nips.cc/paper/4824-imagenet-classification-with-deep-convolutional-neural-networks.pdf)
- Deep Blue, 200 million positions per second, won 3½ to 2½: [IBM](https://www.ibm.com/history/deep-blue)
- GPT-1 117 million, GPT-2 1.5 billion, GPT-3 175 billion parameters: [Wikipedia, Generative pre-trained transformer](https://en.wikipedia.org/wiki/Generative_pre-trained_transformer)

Made up for the picture: the coin columns, the red tower, the mountain line, the crowd sizes, the chess and Go positions, the talk with ELIZA (only in its manner), the people in the two offices, the look of all rooms and machines. The Turing paper and the Transformer paper are redrawn, only title, author and the question are real text. The building stands for Dartmouth College and is not an exact copy.

## Media and licences

No stock footage, no photos, no logos, no scans. Pictures, music and sounds are made in code.

- Figures: [MakeHuman](https://static.makehumancommunity.org/about/license.html), only pieces that ship with it, CC0. Poses, blank faces and Ada's curls are our own
- Icons: [Health Icons](https://healthicons.org), CC0, and own drawings in `src/icons.js`
- Land outline for the globe: [Natural Earth](https://www.naturalearthdata.com), public domain, through [world-atlas](https://github.com/topojson/world-atlas)
- Voice: [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M), Apache 2.0 (synthetic voice)
- Fonts: Archivo, JetBrains Mono, Instrument Serif, SIL Open Font License
- 3D: [three.js](https://threejs.org), MIT

Company and person names appear as plain text only.

## Build

```
npm install
mkdir -p build && ffmpeg -i assets/voice/voice_raw.flac build/voice_raw.wav && cp assets/voice/timeline.json build/
bash finish.sh voice && python3 timing.py && python3 audio.py
node smoke.mjs                          # draws every scene, reports errors
node render.mjs --seg v1 --resume 1
bash finish.sh
```

**Files in `output/`:** the best version (`ai_history_1080p.mp4`, 242 MB) is above GitHub's 100 MB limit, so it was sent in the chat; the repo holds `ai_history_720p.mp4`, the subtitles and the soundtrack without music.
