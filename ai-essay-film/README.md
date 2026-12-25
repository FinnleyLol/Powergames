# AI: I came, I saw, I conquered

An 84-second documentary essay film (16:9, 1920×1080, 30 fps, English voice-over). Every frame is drawn in code. 16 shots, tied together by one orange cursor that opens the film, turns up inside the shots and closes it.

About 70 % is motion graphics, each shot with its own setting, palette and grid. About 30 % is cinematic 2.5D editorial design (`src/scenes3.js`): lit cloth, glowing frames, hand-drawn arrows, a camera with real perspective and focus falloff. Those shots carry several lines of the script each: the hate/love switch that becomes yin and yang, the timeline (I came, I saw), and the wall (knowledge, possibilities, work).

`output/ai_conquered_1080p.mp4` is the film, `output/ai_conquered_voice_and_effects_no_music.m4a` is the soundtrack without the score, `output/ai_conquered.srt` are subtitles.

## Make it

```bash
npm install                 # three, topojson-client
mkdir -p build && ffmpeg -i assets/voice/voice_raw.flac build/voice_raw.wav && cp assets/voice/timeline.json build/   # the take used in the film
# or record a new take:
uv venv --python 3.12 .tts && uv pip install -p .tts "torch==2.7.1" "kokoro>=0.9" soundfile   # once
.tts/bin/python voice.py build         # voice + word timings  -> build/timeline.json
bash finish.sh voice                   # voice EQ / compression
python3 timing.py                      # cuts, and the slower pace -> build/timing.json
python3 audio.py                       # score + effects       -> build/mix.wav
node render.mjs --stills 4.4,25.7,49   # preview frames        -> build/stills/
node render.mjs                        # all frames            -> build/video.mp4
bash finish.sh                         # film + subtitles      -> output/
```

| File | What it does |
|---|---|
| `src/engine.js` | easing, type, grids, 2.5D photo shader (depth parallax, lens blur, halftone, "machine view"), lens (bloom, halation, chromatic aberration, zoom blur, glitch, grain) |
| `src/scenes1.js`, `src/scenes2.js` | the shots |
| `src/stage.js`, `src/scenes3.js` | the 2.5D stage and the editorial shots |
| `src/main.js` | transitions, motion blur, playback |
| `timing.py` | where the cuts are, and how the first version's shots are stretched to the calmer pace (`assets/v1/timeline.json` is their original clock) |
| `audio.py` | synthesised score and sound effects, cued to the same word timings as the picture |

## Figures shown on screen

| Shot | Claim | Source |
|---|---|---|
| World | 10-day global forecast in under 1 minute on one TPU machine; conventional models take hours on a supercomputer | Lam et al., "GraphCast", *Science* 2023; Google DeepMind |
| Protein | about 190,000 experimental structures vs. over 200 million predicted | DeepMind / EMBL-EBI, July 2022 |
| Computer | "computer" was a job title; NACA High-Speed Flight Station, about 1949 | NASA |
| Dimension | 92 million jobs displaced, 170 million created by 2030 (**all** drivers, not only AI) | World Economic Forum, *Future of Jobs Report 2025* |
| Destroy | 38–51 % of AI researchers give at least a 10 % chance to outcomes as bad as human extinction (range depends on question wording; the grid shows 38 of 100) | Grace et al., *Thousands of AI Authors on the Future of AI*, survey 2023, n = 2,778 |
| Caesar | *Veni, vidi, vici* after Zela, 2 August 47 BC; route simplified | |
| I came | Deep Blue 3½ : 2½ Kasparov, 11 May 1997 | |
| I saw | ImageNet top-5 error 15.3 % (AlexNet) vs. 26.2 % (runner-up), 2012. The detection boxes were placed by hand | Krizhevsky et al., 2012 |
| I conquered | months to 100 million users: ChatGPT 2, TikTok 9, Instagram 30. The spread on the map is illustrative | UBS estimate via Reuters, February 2023 |
| Knowledge | GPT-3 training mix by weight: 60 / 22 / 16 / 3 (rounded in the paper, adds up to 101) | Brown et al., 2020, table 2.2 |
| Possibilities | about 10^170 legal Go positions; the tree is illustrative | |

## Media and licences

Only public-domain images (Wikimedia Commons) and self-made material. No stock footage, no samples.

| File | Work | Status |
|---|---|---|
| `adam.jpg` | [Michelangelo, The Creation of Adam, c. 1512](https://commons.wikimedia.org/wiki/File:Creaci%C3%B3n_de_Ad%C3%A1n_%28Miguel_%C3%81ngel%29.jpg) | artist died 1564 |
| `vitruvian.jpg` | [Leonardo da Vinci, Vitruvian Man, c. 1490](https://commons.wikimedia.org/wiki/File:Da_Vinci_Vitruve_Luc_Viatour.jpg) | PD-Art |
| `mona.jpg` | [Leonardo da Vinci, Mona Lisa](https://commons.wikimedia.org/wiki/File:Mona_Lisa%2C_by_Leonardo_da_Vinci%2C_from_C2RMF_retouched.jpg) | PD-Art |
| `printer.png` | [Jost Amman, printer at work, 1568](https://commons.wikimedia.org/wiki/File:Printer_in_1568-ce.png) | PD-Art |
| `pearl.jpg` | [Johannes Vermeer, Girl with a Pearl Earring, 1665](https://commons.wikimedia.org/wiki/File:1665_Girl_with_a_Pearl_Earring.jpg) | PD-Art |
| `horse.jpg` | [Eadweard Muybridge, The Horse in Motion, 1878 (plays as film again)](https://commons.wikimedia.org/wiki/File:The_Horse_in_Motion.jpg) | PD-old |
| `gogh.jpg` | [Vincent van Gogh, Self-Portrait, 1887](https://commons.wikimedia.org/wiki/File:Vincent_van_Gogh_-_Self-Portrait_-_Google_Art_Project_%28454045%29.jpg) | PD-Art |
| `flight.jpg` | [John T. Daniels, first flight, 17 December 1903](https://commons.wikimedia.org/wiki/File:First_flight2.jpg) | PD-US, published before 1923 |
| `computers.jpg` | ["Human computers", NACA, about 1949](https://commons.wikimedia.org/wiki/File:Human_computers_-_Dryden.jpg) | PD, NASA |
| `apollo.jpg` | [Apollo 11 launch, 1969](https://commons.wikimedia.org/wiki/File:Apollo_11_Launch_-_GPN-2000-000630.jpg) | PD, NASA |
| `caesar.png` | [Engraved bust of Julius Caesar, 1902](https://commons.wikimedia.org/wiki/File:Bust_of_Julius_Caesar_from_History_of_the_World_%281902%29.png) | public domain |
| `mulberry.jpg` | [Mulberry Street, New York, about 1900, Detroit Photographic Co.](https://commons.wikimedia.org/wiki/File:Mulberry_Street_NYC_c1900_LOC_3g04637u_edit.jpg) | PD, Library of Congress |
| `gray739.png` | [Gray's Anatomy, plate 739](https://commons.wikimedia.org/wiki/File:Gray739.png) | PD-old |
| `reading.jpg` | [Carol M. Highsmith, Main Reading Room, Library of Congress](https://commons.wikimedia.org/wiki/File:LOC_Main_Reading_Room_Highsmith.jpg) | PD, given by the photographer |
| `hine.jpg` | [Lewis Hine, Power house mechanic, 1920](https://commons.wikimedia.org/wiki/File:Lewis_Hine_Power_house_mechanic_working_on_steam_pump.jpg) | PD-old |

- Depth maps (`*_d.png`): computed with Depth Anything V2 Small (Apache 2.0).
- Coastlines: Natural Earth, public domain.
- Fonts: Archivo, Instrument Serif, JetBrains Mono, Anton, Cormorant SC (SIL Open Font License).
- Voice: Kokoro-82M, voice `am_michael` (Apache 2.0). Score and sound effects: generated in `audio.py`.
- 3D scenes, globe, city, tesseract, chess set, eye, maps, icons and textures: self-made in code.
