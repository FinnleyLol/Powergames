# "We have to talk about CapCut"

3:03 minutes, 1920 x 1080, 30 pictures a second. An opinion piece; the script is the channel owner's, spoken word for word.

**No people and no puppets** (owner's wish). The speaker is an orange cursor, all other users are white cursors. Everything else is told with devices, goods, coins and charts. 47 % flat 2D, 53 % 3D, 34 shots.

| | |
|---|---|
| `output/capcut_1080p.mp4` | the film |
| `output/capcut_1080p_voice_only.mp4` | the same film, voice alone |
| `output/capcut.srt` | subtitles |
| `output/capcut_voice_and_effects_no_music.m4a` | soundtrack without music |

## What you see

| Words | Picture |
|---|---|
| We have to talk about CapCut | The phone as a suspect under a swinging lamp |
| opened CapCut to edit a video | A morning desk, one tap |
| and it hit me again | The upgrade window slams in |
| worst cases of capitalism | Winner's podium: the phone before an ink cartridge and cinema popcorn |
| advanced and professional ... free | A whole cutting room folds out of a phone, then a tag: 0 $ |
| effects and videocuts as freely available | Twelve tools with green tags |
| after 2020, TikTok, so popular | One phone becomes hundreds |
| everything a price | A shop shelf, the labels flip to red, the last green one falls |
| the plans | Coin stacks, one coin for one dollar, true to scale |
| can't be serious | A calculator adds all seven plans (336 $) and loses its keys |
| brain cells | Seven plans around three cells |
| endboss | Pixel game |
| begin free ... enough customers | A free shop fills up, the shutter comes down |
| fill your pockets until they burst | A jeans pocket |
| the prices until they get mad | A dial; the cursors turn red |
| people complain ... do it anyway | A feedback box above a shredder |
| Money tastes so good | A stack of notes on a plate |
| ByteDance | Map with Beijing, then the company and its two apps |
| 400 to 600 billion | Pallets: one pallet of 100-dollar notes is 100 million, the hall holds 4,000, then 6,000 |
| care about their users | A support chat: read, no answer |
| All they want is money | A slot machine that only shows $ |
| 10 effects out of 1000 | Exactly 1,000 tiles, 10 stay lit |
| a giant paywall | A wall of padlocks |
| other apps are the same | Eight apps, eight locks |
| Since 2017, KineMaster | A calendar runs back, a search |
| the damn watermark | It cannot be rubbed out |
| a good free app | Everything ticked, nothing stamped on the picture |
| barriers and paywall | The timeline is a road, seven barriers come down |
| society, the voices rise | A city starts to talk; the crowd breaks the wall of padlocks |
| my own editing app with AI | One sentence, an editor builds itself |
| isn't based on capitalism right now | The tag says 0 $, the back says (for now) |

## Facts

- The prices are the ones in the script. CapCut's prices differ by country, shop and account; US overviews name other amounts, for example Pro 19.99 $ and Ultra 79 $ a month ([overview of 16 countries](https://bigvu.tv/blog/capcut-pricing-2026-free-vs-pro-whats-included-alternatives/), [second overview](https://vorec.ai/blog/capcut-pricing))
- A free version still exists, with fewer functions
- Released in China in 2019, worldwide in 2020: [Wikipedia](https://en.wikipedia.org/wiki/CapCut)
- ByteDance: about 400 billion $ in a share buyback ([investingLive](https://investinglive.com/stocks/bytedance-plans-6bn-share-buyback-at-about-400-billion-valuation-up-20-in-a-year/)), 550 billion $ in a proposed sale ([SCMP](https://www.scmp.com/tech/big-tech/article/3344631/bytedance-valuation-said-hit-record-us550-billion-proposed-equity-sale)). That is the value of the company, not cash
- "10 effects out of 1000" is an estimate by the speaker ("maybe")
- Made up for the picture: the support chat, the shelf prices, the number of phones and cursors, the editor's interface

## Sources

- No logos, no screenshots, no footage of any app. Names of companies and apps are plain text; the editor in the film is invented
- Pictures inside the phones: stills from the owner's own films in this repository
- Icons: [Health Icons](https://healthicons.org), CC0, and own drawings; banknote: own design
- Map: [Natural Earth](https://www.naturalearthdata.com), public domain
- Voice: [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M), Apache 2.0 (synthetic voice)
- Music and sounds: synthesised in `audio.py`; fonts: Archivo, Instrument Serif, JetBrains Mono (SIL Open Font License); 3D: [three.js](https://threejs.org), MIT

## Build

    python voice.py build   # build/voice_raw.wav, then equaliser and compressor -> build/voice.wav
    python timing.py && python audio.py
    node render.mjs --seg v1 --resume 1 && bash finish.sh
