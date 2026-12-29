# Channel trailer

89 seconds, 1920 x 1080, 30 pictures a second. The voice is the channel owner's own recording; everything else is made in code.

| | |
|---|---|
| `output/channel_trailer_1080p.mp4` | the film |
| `output/channel_trailer_1080p_voice_only.mp4` | the film with the voice alone, no music, no effects |
| `output/channel_trailer.srt` | subtitles |
| `output/voice_without_gaps.wav` | the voice alone: repaired, pauses cut |
| `output/channel_trailer_voice_and_effects_no_music.m4a` | soundtrack without music |

## The voice

`cut_voice.py`: the recording was 102.1 s long and overdriven (about 29,000 flattened samples). The peaks were rebuilt first. Then every pause was shortened: about 0.2 s inside a thought, at most 0.4 s where a new thought starts, with a short fade at every cut. One false start ("If you are interested in what's coming to...") was dropped, because the sentence follows again in full. Result: 85 s.

## What you see

| Words | Picture |
|---|---|
| Hey, I'm Finnley, and this is my YouTube channel | A desk at night, over the shoulder onto the screen; the channel page fills with the owner's own films |
| entertainment and autism | Two circles: games, film, camera on the left, the rainbow infinity sign on the right; where they overlap, a play button |
| Since I'm 8 years old | A child's room, the growth marks on the wall stop at 8; a phone on a pile of books films the child |
| always my dream | A child on the roof, the stars join to a camera |
| firefighters, teachers, taxi drivers | Three children, three thoughts: helmet, blackboard, taxi |
| I never knew, no dream job | A school sheet "When I grow up, I want to be ..." stays empty, all the others are filled in |
| I just wanted to live | A hill in the evening light |
| a big part of me | The outline of a person fills with films |
| not a career, a profession | Two stamps on an identity card |
| 10 subscribers | Ten people in a hall for hundreds, then their faces and the popcorn |
| This is who I really am | From the camera's screen to the person behind it |
| Money is good, the love of the game | A pixel game: four coins, then over the wall of coins to the heart |
| essays about topics I find interesting | A flight past the films that already exist |
| Just so simple | One play button |
| speak my mind | A microphone; the bars show the real loudness of the recording |
| my own lane | Everybody follows the red curve, one person walks straight on |
| my own garden | The flowers are films |
| so much childhood, a big part of me | A child in front of an old screen; the shadow is already big |
| creative, an artist, my ideas | Paint, pencil, palette, light bulb |
| what's coming, subscribe, the bell | Covered films, a button, a brass bell |
| Or else you won't get any notifications | A phone with a spider's web; then it lights up |

The name is written "Finnley", as in the owner's GitHub name.

## Sources

- Voice: the owner's recording
- Figures: [MakeHuman](https://static.makehumancommunity.org/about/license.html), only pieces that ship with it, CC0. Poses and blank faces are our own
- Icons: [Health Icons](https://healthicons.org), CC0, and own drawings
- Pictures on screens and thumbnails: stills from the owner's own films in this repository
- Music and sounds: synthesised in `audio.py`
- Fonts: Archivo, Instrument Serif, JetBrains Mono (SIL Open Font License); 3D: [three.js](https://threejs.org), MIT
- No logos of any platform. The play button is a plain triangle

## Build

    python cut_voice.py raw48k.wav && python words.py && python timing.py && python audio.py
    node render.mjs --seg v1 --resume 1 && bash finish.sh
