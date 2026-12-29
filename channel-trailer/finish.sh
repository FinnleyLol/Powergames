#!/bin/bash
# finish.sh : film + sound + subtitles into output/
set -e; cd "$(dirname "$0")"; mkdir -p output
A='aresample=192000,alimiter=limit=0.66:level=disabled,aresample=48000'; C="-pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709"
# crisp widescreen bars on top: glow and zoom blur would soften them. Best quality stays below GitHub's 100 MB per file
BARS="drawbox=0:0:iw:94:black:fill,drawbox=0:ih-94:iw:94:black:fill"
ffmpeg -nostdin -y -loglevel error -i build/video.mp4 -i build/mix.wav -map 0:v -map 1:a -vf "$BARS" -c:v libx264 -preset medium -crf 16 -maxrate 14M -bufsize 28M $C -af "$A" -c:a aac -b:a 256k -shortest -movflags +faststart output/channel_trailer_1080p.mp4 &
ffmpeg -y -loglevel error -i build/mix_nomusic.wav -c:a aac -b:a 192k output/channel_trailer_voice_and_effects_no_music.m4a
ffmpeg -nostdin -y -loglevel error -i build/voice.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 -c:a pcm_s16le output/voice_without_gaps.wav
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
    for n,(a,b) in enumerate(Q): o.append((w[a][1],w[Q[n+1][0]][1]-.03 if n+1<len(Q) else min(p['t1']+.15,next((q['t0']-.03 for q in P if q['t0']>p['t0']),1e9)),' '.join(t[a:b])))
open('output/channel_trailer.srt','w').write('\n'.join(f"{i+1}\n{f(a)} --> {f(b)}\n{x}\n" for i,(a,b,x) in enumerate(o)))
P
wait
# the same film with the voice alone
ffmpeg -nostdin -y -loglevel error -i output/channel_trailer_1080p.mp4 -i output/voice_without_gaps.wav -map 0:v -map 1:a -c:v copy -af "apad=whole_dur=89" -ac 2 -c:a aac -b:a 256k -t 89 -movflags +faststart output/channel_trailer_1080p_voice_only.mp4
