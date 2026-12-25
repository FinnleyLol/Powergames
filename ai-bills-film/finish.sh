#!/bin/bash
# finish.sh voice : raw voice -> build/voice.wav      finish.sh : mux film + subtitles into output/
set -e; cd "$(dirname "$0")"; mkdir -p output
if [ "$1" = voice ]; then ffmpeg -y -loglevel error -i build/voice_raw.wav -af "highpass=f=70,equalizer=f=130:t=q:w=1:g=2.5,equalizer=f=400:t=q:w=1.2:g=-1.5,equalizer=f=3400:t=q:w=1.2:g=2.5,equalizer=f=9000:t=q:w=1:g=1.5,acompressor=threshold=-24dB:ratio=3.5:attack=4:release=90:makeup=4,alimiter=limit=0.8" -ar 48000 build/voice.wav; exit; fi
A='aresample=192000,alimiter=limit=0.66:level=disabled,aresample=48000'; C="-pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709"
if [ "$1" = hq ]; then # best quality, too large for GitHub (100 MB per file)
  ffmpeg -y -loglevel error -i build/video.mp4 -i build/mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 18 -maxrate 9M -bufsize 18M $C -af "$A" -c:a aac -b:a 320k -shortest -movflags +faststart build/ai_bills_1080p_hq.mp4; exit; fi
# repository version: two passes, fits below 100 MB
ffmpeg -y -loglevel error -i build/video.mp4 -vf hqdn3d=1.2:1:3:3 -c:v libx264 -preset slow -b:v 2560k $C -pass 1 -passlogfile build/2p -an -f null /dev/null
ffmpeg -y -loglevel error -i build/video.mp4 -i build/mix.wav -map 0:v -map 1:a -vf hqdn3d=1.2:1:3:3 -c:v libx264 -preset slow -b:v 2560k $C -pass 2 -passlogfile build/2p -af "$A" -c:a aac -b:a 192k -shortest -movflags +faststart output/ai_bills_1080p.mp4
ffmpeg -y -loglevel error -i build/mix_nomusic.wav -c:a aac -b:a 192k output/ai_bills_voice_and_effects_no_music.m4a
python3 - <<'P'
import json
f=lambda s:f"{int(s//3600):02}:{int(s//60%60):02}:{int(s%60):02},{int(s%1*1000):03}"
P=json.load(open('build/timeline.json'))['phrases']; o=[]
for p in P: # long sentences become two subtitles
    w=p['words']; t=p['text'].split()
    if len(t)>13 and len(w)==len(t): k=len(t)//2; o+= [(p['t0'],w[k][1]-.03,' '.join(t[:k])),(w[k][1],p['t1']+.15,' '.join(t[k:]))]
    else: o.append((p['t0'],p['t1']+.15,p['text']))
open('output/ai_bills.srt','w').write('\n'.join(f"{i+1}\n{f(a)} --> {f(b)}\n{x}\n" for i,(a,b,x) in enumerate(o)))
P
