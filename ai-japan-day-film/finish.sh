#!/bin/bash
# finish.sh voice : raw voice -> build/voice.wav      finish.sh : mux film + subtitles into output/
set -e; cd "$(dirname "$0")"; mkdir -p output
if [ "$1" = voice ]; then ffmpeg -y -loglevel error -i build/voice_raw.wav -af "highpass=f=70,equalizer=f=130:t=q:w=1:g=2.5,equalizer=f=400:t=q:w=1.2:g=-1.5,equalizer=f=3400:t=q:w=1.2:g=2.5,equalizer=f=9000:t=q:w=1:g=1.5,acompressor=threshold=-24dB:ratio=3.5:attack=4:release=90:makeup=4,alimiter=limit=0.8" -ar 48000 build/voice.wav; exit; fi
A='aresample=192000,alimiter=limit=0.66:level=disabled,aresample=48000'; C="-pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709"
# crisp widescreen bars on top: glow and zoom blur would soften them. Best quality stays below GitHub's 100 MB per file
BARS="drawbox=0:0:iw:62:black:fill,drawbox=0:ih-62:iw:62:black:fill"
ffmpeg -nostdin -y -loglevel error -i build/video.mp4 -i build/mix.wav -map 0:v -map 1:a -vf "$BARS" -c:v libx264 -preset medium -crf 18 -maxrate 9M -bufsize 18M $C -af "$A" -c:a aac -b:a 256k -shortest -movflags +faststart output/ai_japan_day_1080p.mp4 &
ffmpeg -y -loglevel error -i build/mix_nomusic.wav -c:a aac -b:a 192k output/ai_japan_day_voice_and_effects_no_music.m4a
python3 - <<'P'
import json
f=lambda s:f"{int(s//3600):02}:{int(s//60%60):02}:{int(s%60):02},{int(s%1*1000):03}"
P=json.load(open('build/timeline.json'))['phrases']; o=[]
for p in P: # one or two short sentences per subtitle, long ones break at a comma or before a small word
    w=p['words']; t=p['text'].split(); assert len(t)==len(w),p['id']; L=lambda a,b: len(' '.join(t[a:b])); S=[0]+[k+1 for k,x in enumerate(t) if x[-1] in '.?']; Q=[]
    for a,b in zip(S,S[1:]):
        if L(a,b)>70:
            k=min(range(a+3,b-2),key=lambda k:abs(L(a,k)-L(a,b)/2)-(18 if t[k-1][-1]==',' else 0)-(9 if t[k] in('and','to','of','the','from','in','with','on','is','began','when','as','how') and t[k-1] not in('to','of','the','in','on','and') else 0)); Q+=[(a,k),(k,b)]
        elif Q and L(Q[-1][0],b)<=48: Q[-1]=(Q[-1][0],b)
        else: Q.append((a,b))
    for n,(a,b) in enumerate(Q): o.append((w[a][1],w[Q[n+1][0]][1]-.03 if n+1<len(Q) else p['t1']+.15,' '.join(t[a:b])))
open('output/ai_japan_day.srt','w').write('\n'.join(f"{i+1}\n{f(a)} --> {f(b)}\n{x}\n" for i,(a,b,x) in enumerate(o)))
P
wait
