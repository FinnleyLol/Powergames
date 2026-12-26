# AI and work: what is left to hold

A documentary essay film of 2:52 minutes (16:9, 1920×1080, 30 fps, English voice-over) about how AI changes and replaces work. Every frame is drawn in code. There is almost no text on screen: a few numbers, short labels and a small source line.

12 shots, one thought each. About a third is flat 2D motion design (`src/scenes2d.js`, and the line in `src/scenes3.js`), the rest is 3D infographics (`src/scenes1.js`, `src/scenes2.js`) and cinematic 3D (`src/scenes3.js`).

| Time | Shot | Kind |
|---|---|---|
| 0:00 | A wheat field empties | 3D infographic |
| 0:11 | A century of work as one river | 2D |
| 0:21 | A figure of thread; the machine climbs from the hands to the head | cinematic 3D |
| 0:32 | One line writes, draws, translates, calculates and codes | 2D |
| 0:45 | The map that turns into two rings | 2D |
| 0:58 | A job is a bundle of threads | 3D infographic |
| 1:20 | The ladder loses its lowest rungs | cinematic 3D |
| 1:40 | Seven hundred windows | 2D |
| 1:55 | 92 million fall, 170 million rise, and a gap between them | 3D infographic |
| 2:16 | Comfort, signature, trust | cinematic 3D |
| 2:27 | A slice of time on the scales | 2D |
| 2:37 | The cloth and the loose thread | cinematic 3D |

## Make it

```bash
npm install
mkdir -p build && ffmpeg -i assets/voice/voice_raw.flac build/voice_raw.wav && cp assets/voice/timeline.json build/   # the take used in the film
bash finish.sh voice            # voice EQ / compression
python3 timing.py               # cuts, from the word timings  -> build/cuts.json
python3 audio.py                # score + effects              -> build/mix.wav
node render.mjs --out p --stills 23,80,150   # preview frames
node render.mjs                 # all frames
bash finish.sh                  # film + subtitles             -> output/
```

## Figures

| Shot | Claim | Source |
|---|---|---|
| Field, river | 41 % of the US workforce in farming in 1900, 1.9 % in 2000. Values between are interpolated | [USDA, 2005](https://ers.usda.gov/sites/default/files/_laserfiche/publications/44197/13566_eib3_1_.pdf) |
| River | about 60 % of US employment is in kinds of jobs that did not exist in 1940. The other bands are schematic | [Autor et al., 2024, via MIT News](https://news.mit.edu/2024/does-technology-help-or-hurt-employment-0401) |
| Map, rings | almost 40 % of jobs worldwide are exposed to AI, about 60 % in advanced economies. The lit dots on the map are spread at random, they are not country data | [IMF, 2024](https://www.imf.org/en/blogs/articles/2024/01/14/ai-will-transform-the-global-economy-lets-make-sure-it-benefits-humanity) |
| Ladder | US workers aged 22 to 25 in AI-exposed jobs: employment 19 % below where it would be had it moved like less exposed jobs. The study is descriptive and finds no economy-wide displacement. The curves are drawn freely, only the end value is measured | [Stanford Digital Economy Lab, August 2026](https://digitaleconomy.stanford.edu/app/uploads/2026/08/Canaries_August2026.pdf) |
| Windows | Klarna said in 2024 that its AI did the work of 700 agents; in 2025 it hired people again and named quality as the reason. Its CEO disputes that this was a retreat from AI | [Entrepreneur](https://www.entrepreneur.com/business-news/klarna-ceo-reverses-course-by-hiring-more-humans-not-ai/491396), [CMSWire](https://www.cmswire.com/contact-center/klarna-ceo-were-giving-ai-more-customer-service-work-not-less/) |
| Gap | 92 million jobs displaced and 170 million created by 2030, from all causes, not only AI | [World Economic Forum, 2025](https://www.weforum.org/press/2025/01/future-of-jobs-report-2025-78-million-new-job-opportunities-by-2030-but-urgent-upskilling-needed-to-prepare-workforces/) |

The bundle, the scales and the cloth are images, not data.

## Media and licences

No photos, no stock footage, no samples, no logos. All pictures, music and effects are made in code.

| What | Origin | Licence |
|---|---|---|
| `assets/geo/countries-110m.json` | [world-atlas](https://github.com/topojson/world-atlas), from Natural Earth | ISC / public domain |
| Archivo, Instrument Serif, JetBrains Mono | Google Fonts | SIL OFL 1.1 |
| Voice | [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M), voice `am_michael` | Apache 2.0 |
| three.js | npm | MIT |
