# AI: Someone has to pay the bills

A documentary essay film of 4:43 minutes (16:9, 1920×1080, 30 fps, English voice-over) about what artificial intelligence costs and who pays for it. Every frame is drawn in code.

22 shots, each holding one complete thought. About 60 % is motion graphics and 3D (`src/motion1.js`, `src/motion2.js`), about 40 % is cinematic 2.5D editorial design (`src/editorial.js`): objects on lit cloth, filmed with real perspective and focus falloff. A receipt runs through the film. It is printed in the cold open, lists the costs, and ends with the line nobody has filled in yet.

| Time | Shot | Kind |
|---|---|---|
| 0:00 | A printer starts | editorial |
| 0:02 | Spending as skyscrapers | motion graphics |
| 0:17 | The invoice | editorial |
| 0:28 | From one chip to the power grid | motion graphics |
| 0:41 | Training is the tip of the iceberg | motion graphics |
| 0:50 | The meter that counts every answer | editorial |
| 1:06 | 900 million people a week | motion graphics |
| 1:13 | The hall that never sleeps | motion graphics |
| 1:23 | Salaries, hardware, research | editorial |
| 1:32 | The tank: revenue is not profit | motion graphics |
| 2:00 | The price tag and its back side | editorial |
| 2:15 | Losing money on subscriptions | editorial |
| 2:27 | The boiler | motion graphics |
| 2:42 | Other people’s money | editorial |
| 2:52 | The bet | motion graphics |
| 3:05 | The runway | motion graphics |
| 3:17 | The bubble | motion graphics |
| 3:35 | Five switches | editorial |
| 3:48 | Cheaper | motion graphics |
| 4:05 | The missing stone | motion graphics |
| 4:20 | Breakthroughs | editorial |
| 4:27 | The bill | editorial |

## Make it

```bash
npm install
mkdir -p build && ffmpeg -i assets/voice/voice_raw.flac build/voice_raw.wav && cp assets/voice/timeline.json build/   # the take used in the film
# or record a new one: python voice.py build   (needs kokoro, see ai-essay-film/README.md)
bash finish.sh voice            # voice EQ / compression
python3 timing.py               # cuts, from the word timings  -> build/cuts.json
python3 audio.py                # score + effects              -> build/mix.wav
node render.mjs --out p --stills 23,80,215   # preview frames
node render.mjs                 # all frames (about 25 min on 4 cores)
bash finish.sh                  # film + subtitles             -> output/
```

## Figures shown on screen

| Shot | Claim | Source |
|---|---|---|
| Skyscrapers | capital spending of Amazon, Alphabet, Microsoft and Meta: about $410B in 2025, about $725B guided for 2026 (trackers range from 720 to 745). Partly not AI | [MLQ.ai](https://mlq.ai/news/big-techs-2026-capex-range-reaches-720-billion-to-745-billion/), [Data.co](https://data.co/statistics/big-tech-ai-spending) |
| Chip to grid | more than 16,000 GPUs trained Llama 3.1 405B | [Meta, 2024](https://ai.meta.com/blog/meta-llama-3-1/) |
| Iceberg | estimated cost of the final training run: GPT-4 $78M, Gemini Ultra $191M, Grok 4 $490M. The methods differ, so compare with care | Stanford AI Index 2024; [Epoch AI](https://epoch.ai/blog/how-much-does-it-cost-to-train-frontier-ai-models) |
| Crowd, price tag | about 900 million weekly ChatGPT users, about 5 % of them pay | OpenAI, February 2026, via [TechCrunch](https://techcrunch.com/2026/02/27/chatgpt-reaches-900m-weekly-active-users) |
| Hall | data centers used 415 TWh in 2024, about 945 TWh expected for 2030 | [IEA, Energy and AI](https://www.iea.org/reports/energy-and-ai/executive-summary) |
| Tank | OpenAI, first half of 2025: revenue $4.3B, operating loss $7.8B (FT: about 8). The cost bar is the sum of both | [Reuters / The Information](https://www.brecorder.com/news/amp/40385243), [Digitimes](https://apps.digitimes.com/news/a20251001PD244.html) |
| Subscriptions | Sam Altman on ChatGPT Pro, January 2025 | [Fortune](https://fortune.com/2025/01/07/sam-altman-openai-chatgpt-pro-subscription-losing-money-tech/) |
| Chips | $211B of venture money for AI in 2025, about half of all venture funding | [Crunchbase](https://news.crunchbase.com/venture/funding-data-third-largest-year-2025/) |
| Bubble | Nasdaq Composite: 5,048.62 on 10 March 2000, 1,114.11 on 9 October 2002, minus 78 %. The values in between are simplified | [Fox Business](https://www.foxbusiness.com/markets/milestones-for-the-nasdaq-composite-index) |
| Switches | OpenAI has tested ads in ChatGPT since February 2026 | [TechCrunch](https://www.techcrunch.com/2026/02/09/chatgpt-rolls-out-ads/) |
| Cheaper | GPT-3.5-level quality: $20 per million tokens in November 2022, $0.07 in October 2024, about 280 times cheaper | [Stanford AI Index 2025](https://hai.stanford.edu/news/ai-index-2025-state-of-ai-in-10-charts) |

The meter, the boiler, the usage bar, the runway curve and the margin chart are illustrations without data and are labelled that way.

## Media and licences

Only public-domain images (Wikimedia Commons) and self-made material. No stock footage, no samples, no logos.

| File | Work | Status |
|---|---|---|
| `printer.png` | [Jost Amman, printer at work, 1568](https://commons.wikimedia.org/wiki/File:Printer_in_1568-ce.png) | public domain (age) |
| `flight.jpg` | [John T. Daniels, first flight, 17 December 1903](https://commons.wikimedia.org/wiki/File:First_flight2.jpg) | public domain (US, published before 1923) |
| `apollo.jpg` | [Apollo 11 launch, 1969](https://commons.wikimedia.org/wiki/File:Apollo_11_Launch_-_GPN-2000-000630.jpg) | public domain (NASA) |

- Fonts: Archivo, Instrument Serif, JetBrains Mono, Anton, Cormorant SC (SIL Open Font License).
- Voice: Kokoro-82M, voice `am_michael` (Apache 2.0). Score and sound effects: generated in `audio.py`.
- Everything else, including all 3D scenes, is self-made in code.
