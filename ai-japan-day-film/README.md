# Nobody said good morning – one day in Japan without a human

A 2:24 documentary essay (1920 × 1080, 30 fps, no film grain) about machines in Japan that work on their own. One person goes through a whole day, and no human helps. At each stop the outline of the missing worker lights up and fades.

| File | |
|---|---|
| `output/ai_japan_day_1080p.mp4` | the film |
| `output/ai_japan_day.srt` | subtitles |
| `output/ai_japan_day_voice_and_effects_no_music.m4a` | soundtrack without music |

## Shots

I = icon diagram, D = 3D infographic or tactile, C = cinematic 3D

| Time | Spoken | Seen |
|---|---|---|
| 0:00 C | no human helps you | eight workers around one person dissolve into contours and go out |
| 0:09 C | it starts on the toilet | the lid opens by itself |
| 0:11 I | a beam of light reads shape, color and amount | the bowl cut open, a scan that builds line by line, three readings |
| 0:18 I | no doctor, no sample, on your phone | both crossed out, a phone with a week of results |
| 0:23 C | a washing machine for humans | a person in foam, the glass closes |
| 0:28 I | soaps, rinses, dries, heartbeat | the wash programme around a person, a pulse line |
| 0:36 D | the street takes your bicycle | a shaft cut open, a robot stores the bike and brings it back |
| 0:48 C | your train has no driver | the driver dissolves, the train goes on |
| 0:57 C | a cat brings your food | a serving robot in a diner, then three thousand of them |
| 1:05 I | cameras count your plates | the sushi belt from above, food taken and put back sets off the alarm |
| 1:14 I | who builds all these robots? Robots | an arm builds the robots, then the next arm, and the next |
| 1:18 C | up to thirty days, nobody needs the light | Mount Fuji, a hall of robot arms, the light goes out |
| 1:28 I | idea, code, experiment, paper | the scientist fades, a chip runs the circle |
| 1:38 D | one of its papers passed the review | three papers, one gets the stamp |
| 1:43 C | the mattress keeps watch | four rooms at night, the night nurse fades, a bed raises the alarm |
| 1:51 I | some are missing, older, smaller | 128 figures, one for each million people |
| 1:59 D | five thousand office clerks | fifty desks, one for each hundred jobs; the screens work on |
| 2:09 C | clean, on time, everything works | toilet, train and cat robot |
| 2:14 C | nobody said good morning | the person walks home past the contours, alone |

## Facts and sources

- Toilet with stool scan, sold since August 2025: [TOTO press release](https://www.toto.com/en/press/pdf/news_251209_en.pdf), [SoraNews24](https://soranews24.com/2025/07/18/toto-to-release-next-gen-japanese-toilet-tech-that-scans-and-keeps-track-of-your-poop/). TOTO describes a light sensor and an app; the sources do not call it AI, so the film does not either.
- Human washing machine, about 15 minutes, sensors for the heartbeat: [Tech Xplore / AFP](https://techxplore.com/news/2025-11-human-machine-sale-japan.html), [PCWorld](https://www.pcworld.com/article/2997503/japan-invents-human-washing-machine-that-cleans-and-calms-in-15-minutes.html)
- Underground bicycle parking, 11 m deep, about 13 seconds: [road.cc](https://road.cc/content/news/143335-video-tokyo’s-subterranean-robot-cycle-parking-facility), [ITS International](https://d10dev.itsinternational.com/its8/news/tokyos-cycle-parking-problem-solved?page=100)
- Yurikamome line in Tokyo, no driver since 1995: [Government of Japan](https://www.japan.go.jp/tomodachi/_userdata/pdf/2016/spring-summer2016/p30_31.pdf). Japan's first driverless line opened in Kobe in 1981.
- 3,000 cat robots at the restaurant group Skylark (completed in December 2022): [Business Insider Japan](https://www.businessinsider.jp/post-267599), [Impress](https://gourmet.watch.impress.co.jp/docs/news/1477583.html). The robots are made in China; staff still load them.
- AI cameras at Kura Sushi (2023): [SoraNews24](https://soranews24.com/2023/03/04/kura-sushi-using-ai-camera-network-to-prevent-gross-pranks-at-its-revolving-sushi-restaurants/). A team checks what the AI reports.
- Robots that build robots at FANUC, up to 30 days unattended: [Wikipedia, Lights out (manufacturing)](https://en.wikipedia.org/wiki/Lights_out_(manufacturing)); the figure goes back to a report from 2003. [FANUC](https://www.fanuc.co.jp/en/profile/production/factory1.html) speaks of unmanned operation for long hours, including nights and weekends.
- The AI Scientist by Sakana AI, Tokyo: [Sakana AI](https://sakana.ai/ai-scientist-nature/), [TechCrunch](https://techcrunch.com/2025/03/12/sakana-claims-its-ai-paper-passed-peer-review-but-its-a-bit-more-nuanced-than-that). One of three papers passed the review of a workshop, not of a main conference, and was withdrawn as agreed. People picked the papers that were sent in.
- Sleep sensors under the mattress: [Government of Japan](https://www.gov-online.go.jp/eng/publicity/book/hlj/html/202102/202102_10_en.html), [Reuters](https://www.yahoo.com/news/ai-robots-may-hold-key-010345336.html)
- Population: 128 figures stand for the peak of about 128 million people, 36 for those aged 65 and over, 15 for the decline to about 113 million expected around 2040 (official projection, from memory)
- 5,000 clerical jobs at Mizuho within ten years: [The Japan Times](https://www.japantimes.co.jp/business/2026/02/27/companies/mizuho-clerical-jobs-ai/). The bank says staff will move to other work and calls it no headcount reduction.

Made up for the picture: the look of all machines, the shop, train, factory and office, the week of results on the phone, the number of plates.

## Media and licences

No stock footage, no photos, no logos. Pictures, music and sounds are made in code.

- Figures: [MakeHuman](https://github.com/makehumancommunity/makehuman) base models and clothes, CC0. **Exception:** the coat and the tight trousers of one figure (`customer`) are "Coat" and "Tightjeans" by punkduck (MakeHuman community), [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/), posed and recoloured. This licence asks for a credit wherever the film is published, for example: *Coat and trousers of one 3D figure: punkduck, CC BY 3.0*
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
