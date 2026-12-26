# AI and work

A documentary essay film of 2:52 minutes (16:9, 1920×1080 with widescreen bars, 30 fps, English voice-over) about how AI changes and replaces work. Every frame is drawn in code. The picture shows what the sentence says; the only text on screen is a few numbers, short labels and tiny sources.

The look follows [`STYLE.md`](../STYLE.md): grey figures with one accent colour, hard light, icon diagrams, tactile infographics. 27 shots: 38 % icon diagrams (`src/flat.js`), 27 % infographics in 3D and on paper, 35 % cinematic 3D (`src/sets.js`).

| Time | Sentence | Picture |
|---|---|---|
| 0:00 | four out of ten worked on a farm | grey workers in a golden wheat field |
| 0:07 | two out of a hundred | a combine harvests a hundred farmer icons |
| 0:11 | machines took the work | conveyor belt: farmer, factory worker, clerk, call agent |
| 0:16 | jobs that did not exist in 1940 | a split-flap board turns old trades into new ones |
| 0:21 | from the hand to the head | a robot arm takes the crate, the light moves up into the head |
| 0:28 | a machine is coming for the head | the text goes on without the hands |
| 0:32 | writes, draws, translates, calculates, codes | five skills on a sheet of paper |
| 0:40 | does not get tired; learns from everything | the empty office at night; everything flows into one chip |
| 0:45 | forty percent; sixty in rich countries | four of ten people glow; the rich countries rise |
| 0:58 | a job is a bundle of tasks | tasks on a key ring, a robot pulls two off |
| 1:10 | faster for some, nothing left for others | two desks |
| 1:20 | the bottom of the ladder | a firm in section, the ground floor empties |
| 1:25 | young workers have fallen behind | job adverts fall off the page; a red string is the chart |
| 1:34 | how does anyone become an expert | the lowest row of the org chart turns into robots |
| 1:40 | seven hundred agents | a hall with 700 seats; some people come back |
| 1:52 | the quality had suffered | a chat in icons |
| 1:55 | 92 million, 170 million | one chair is one million jobs |
| 2:09 | not the same place, not the same people | a map; a cashier and the new jobs |
| 2:16 | comfort, decision, trust | a hand on a shoulder, a signature, a handshake |
| 2:27 | who gets the time, who carries the cost | tug-of-war over a clock, weights roll between both sides |
| 2:37 | may replace tasks, even jobs | the person at the desk turns into light |
| 2:42 | what our work is worth | ten people get their colours back |

## Make it

```bash
npm install
mkdir -p build && ffmpeg -i assets/voice/voice_raw.flac build/voice_raw.wav && cp assets/voice/timeline.json build/   # the take used in the film
bash finish.sh voice            # voice EQ / compression
python3 timing.py               # cuts, from the word timings  -> build/cuts.json
python3 audio.py                # score + effects              -> build/mix.wav
node dev.mjs p field@5 ring@65  # preview single scenes at a time -> build/p/
node render.mjs                 # all frames
bash finish.sh hq && bash finish.sh   # film, subtitles, track without music (the film in output/ is the hq file)
```

`tools/figure.py <data> assets/people` builds the figures: body, clothes, pose, arms that reach a point. It needs the MakeHuman data (npm package `makehuman-data`, PyPI package `makehuman` for the body targets).

## Figures

| Shot | Claim | Source |
|---|---|---|
| Field, harvest | 41 % of the US workforce in farming in 1900, 1.9 % in 2000 | [USDA, 2005](https://ers.usda.gov/sites/default/files/_laserfiche/publications/44197/13566_eib3_1_.pdf) |
| Flap board | about 60 % of US employment is in kinds of jobs that did not exist in 1940. The icons are examples | [Autor et al., 2024, via MIT News](https://news.mit.edu/2024/does-technology-help-or-hurt-employment-0401) |
| Ten people, map | almost 40 % of jobs worldwide are exposed to AI, about 60 % in advanced economies | [IMF, 2024](https://www.imf.org/en/blogs/articles/2024/01/14/ai-will-transform-the-global-economy-lets-make-sure-it-benefits-humanity) |
| String | US workers aged 22 to 25 in AI-exposed jobs: employment 19 % below where it would be had it moved like less exposed jobs. The study is descriptive and finds no economy-wide displacement. Only the end value is measured, the curve is drawn freely | [Stanford Digital Economy Lab, August 2026](https://digitaleconomy.stanford.edu/app/uploads/2026/08/Canaries_August2026.pdf) |
| Hall | Klarna said in 2024 that its AI did the work of 700 agents; in 2025 it hired people again and named quality as the reason. Its CEO disputes that this was a retreat from AI. The share of people who come back is not data | [Entrepreneur](https://www.entrepreneur.com/business-news/klarna-ceo-reverses-course-by-hiring-more-humans-not-ai/491396), [CMSWire](https://www.cmswire.com/contact-center/klarna-ceo-were-giving-ai-more-customer-service-work-not-less/) |
| Chairs | 92 million jobs displaced and 170 million created by 2030, from all causes, not only AI | [World Economic Forum, 2025](https://www.weforum.org/press/2025/01/future-of-jobs-report-2025-78-million-new-job-opportunities-by-2030-but-urgent-upskilling-needed-to-prepare-workforces/) |

The map of the United States, the adverts and the org chart are illustrations, not data.

## Media and licences

No photos, no stock footage, no samples, no logos. Pictures, music and effects are made in code.

| What | Origin | Licence |
|---|---|---|
| Figures (`assets/people`) | [MakeHuman](https://github.com/makehumancommunity/mpfb2) body, clothes, hair and poses, posed and exported by `tools/figure.py` | CC0 in the project's current releases (the older npm copy still carries its former AGPL note) |
| Coat and tight trousers of one figure (`p5`) | "Coat" and "Tightjeans" by punkduck (MakeHuman community), posed and recoloured | [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/): needs a credit wherever the film is published, for example "Coat and trousers of one 3D figure: punkduck, CC BY 3.0" |
| Icons (`assets/icons.json`) | [Health Icons](https://healthicons.org); 30 more drawn for this film in `src/icons.js` | CC0 |
| `assets/geo/countries-110m.json` | [world-atlas](https://github.com/topojson/world-atlas), from Natural Earth | ISC / public domain |
| Archivo, Instrument Serif, JetBrains Mono | Google Fonts | SIL OFL 1.1 |
| Voice | [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M), voice `am_michael` | Apache 2.0 |
| three.js | npm | MIT |
