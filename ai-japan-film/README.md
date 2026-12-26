# The night shift – AI in a Japanese convenience store

A 2:36 documentary essay (1920 × 1080, 30 fps, no film grain) about one concrete place: a Japanese convenience store over one night and one day. Robots fill the fridge, pilots in Manila help them, a tablet suggests the order, another AI decides when a rice ball gets its discount sticker.

| File | |
|---|---|
| `output/ai_japan_1080p.mp4` | the film |
| `output/ai_japan.srt` | subtitles |
| `output/ai_japan_voice_and_effects_no_music.m4a` | soundtrack without music |

## Shots

I = icon diagram, D = 3D infographic or tactile, C = cinematic 3D

| Time | Spoken | Seen |
|---|---|---|
| 0:00 C | Half past two. The store is open | a dark street, only the store is lit |
| 0:09 I | 56,000 stores, not enough people | map of Japan with 56 store icons; some turn red, a dashed outline where the clerk should be |
| 0:17 D | short of eleven million workers | eleven empty work uniforms standing without people |
| 0:23 C | someone has to refill the shelves | the cold room behind the fridge, a clerk pushes bottles into the racks |
| 0:31 I | robots in three hundred stores | a robot moves into one store, then 300 stores appear |
| 0:39 C | looks, finds the gap, picks, pushes | camera boxes, red gap, green bottle, then a time lapse of the night |
| 0:51 I | ninety-six out of a hundred | a hundred bottles, four fall over |
| 0:55 C | a bottle slips | it falls to the floor |
| 0:58 C | puts on a headset | a pilot in the dark, the headset lights up |
| 1:01 D | Manila, three thousand kilometers away | flight over a 3D map |
| 1:06 C | they move their hand, the arm picks up the bottle | split screen Manila and Tokyo |
| 1:15 I | one person, about fifty robots | one pilot linked to fifty robots |
| 1:20 D | 250 to 315 dollars a month | a torn pay slip |
| 1:26 C | the next AI lives in a tablet | the manager at the counter |
| 1:32 I | past sales, weather, day of the week | three inputs, one chip, one order list |
| 1:41 I | fewer cold drinks, more hot noodles | rain comes, the shelves change |
| 1:45 I | thirty minutes a day | half an hour is cut out of a clock |
| 1:50 C | the final decision is made by a person | a finger presses ORDER |
| 1:54 I | an AI fights against the bin | a robot catches food above the bin |
| 1:58 D | a discount on a rice ball | the time runs down, the sticker lands |
| 2:06 C | so who works in this store? | the store cut open, linked to a room in Manila |
| 2:16 D | it fills the places where nobody is left | glowing figures fill some of the empty uniforms |
| 2:23 C | it just moved to where nobody sees it | rows of pilots in a dark hall |
| 2:30 C | (music) | the store at dawn |

## Facts and sources

- About 56,000 convenience stores: Japan Franchise Association, via [Seoul Economic Daily](https://en.sedaily.com/finance/2026/08/20/japans-convenience-stores-team-up-to-survive-how-will)
- Short of 11 million workers by 2040 (forecast): [Recruit Works Institute, 2023](https://www.works-i.com/english/item/FuturePredictions2040_JP.pdf)
- Robots in 300 FamilyMart stores from 2022, up to 1,000 bottles and cans a day: [NVIDIA about Telexistence](https://blogs.nvidia.com/blog/telexistence-convenience-store-robotics/), [The Robot Report](https://www.therobotreport.com/restocking-robots-deployed-in-300-japanese-convenience-stores/)
- Pilots in Manila, help needed in about 4 % of cases, about 50 robots per person, reported pay of 250 to 315 US dollars a month: [Rest of World, 2025](https://restofworld.org/2025/philippines-offshoring-automation-tech-jobs/), partly read through secondary reports
- AI ordering at Seven-Eleven, about 30 minutes saved a day (company figure): [Seven & i Holdings](https://www.7andi.com/en/company/cr/bloomberg002/index.html)
- Discount and order suggestions at Lawson: [Lawson](https://www.lawson.jp/en/csr/resource_saving/waste/)

Schematic or invented for the picture: the position of the icons on the map, which stores turn red, the order numbers on the tablet, the rain example, the shop itself (no real brand is shown), the number of people in the hall and which uniforms are filled.

## Video description

> Sources: Japan Franchise Association, Recruit Works Institute (2023), Telexistence / NVIDIA, The Robot Report, Rest of World (2025), Seven & i Holdings, Lawson.
> The store is fictional. Map positions, order numbers and the rain scene are examples.

## Media and licences

No stock footage, no photos, no logos. Pictures, music and sounds are made in code.

- Figures: [MakeHuman](https://github.com/makehumancommunity/makehuman) base models and clothes, CC0. **Exception:** the coat and the tight trousers of one figure (`customer`) are "Coat" and "Tightjeans" by punkduck (MakeHuman community), [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/), posed and recoloured. This licence asks for a credit wherever the film is published, for example: *Coat and trousers of one 3D figure: punkduck, CC BY 3.0*
- Icons: [Health Icons](https://healthicons.org), CC0, and own drawings in `src/icons.js`
- Map: Natural Earth (public domain) through [world-atlas](https://github.com/topojson/world-atlas), ISC
- Voice: [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M), Apache 2.0 (synthetic voice)
- Fonts: Archivo, JetBrains Mono, Instrument Serif, SIL Open Font License
- 3D: [three.js](https://threejs.org), MIT

## Build

```
npm install
mkdir -p build && ffmpeg -i assets/voice/voice_raw.flac build/voice_raw.wav && cp assets/voice/timeline.json build/
bash finish.sh voice && python3 timing.py && python3 audio.py
node render.mjs --seg v1 --resume 1
bash finish.sh
```
