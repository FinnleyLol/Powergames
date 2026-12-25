#!/bin/bash
# finish.sh voice : raw voice -> build/voice.wav      finish.sh : mux film + subtitles into output/
set -e; cd "$(dirname "$0")"; mkdir -p output
if [ "$1" = voice ]; then ffmpeg -y -loglevel error -i build/voice_raw.wav -af "highpass=f=70,equalizer=f=130:t=q:w=1:g=2.5,equalizer=f=400:t=q:w=1.2:g=-1.5,equalizer=f=3400:t=q:w=1.2:g=2.5,equalizer=f=9000:t=q:w=1:g=1.5,acompressor=threshold=-24dB:ratio=3.5:attack=4:release=90:makeup=4,alimiter=limit=0.8" -ar 48000 build/voice.wav; exit; fi
ffmpeg -y -loglevel error -stats -i build/video.mp4 -i build/mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 18 -maxrate 8.4M -bufsize 17M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -af "aresample=192000,alimiter=limit=0.66:level=disabled,aresample=48000" -c:a aac -b:a 320k -shortest -movflags +faststart output/ai_conquered_1080p.mp4
ffmpeg -y -loglevel error -i build/mix_nomusic.wav -c:a aac -b:a 256k output/ai_conquered_voice_and_effects_no_music.m4a
python3 - <<'P'
import json
f=lambda s:f"{int(s//3600):02}:{int(s//60%60):02}:{int(s%60):02},{int(s%1*1000):03}"
P=json.load(open('build/timeline.json'))['phrases']; open('output/ai_conquered.srt','w').write('\n'.join(f"{i+1}\n{f(p['t0'])} --> {f(p['t1']+.15)}\n{p['text']}\n" for i,p in enumerate(P)))
P
