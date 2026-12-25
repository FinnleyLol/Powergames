import soundfile as sf,numpy as np,json,sys
from kokoro import KPipeline
VOICE,SPEED='am_michael',0.86
P=[ # (id, text, pause after)
('final',"AI is the final replacement of human creativity and innovation,",.45),
('doors',"but opens doors",0.5),
('world',"for new and better ways to understand the world,",0.35),
('solve',"and to solve complex things.",1.5),
('work',"It rebrands, and reshapes work,",0.25),
('dimension',"into a dimension we've never seen before.",1.5),
('scary',"It is something scary",0.6),
('beautiful',"and beautiful, together.",1.1),
('hatelove',"[A](/ə/) hate-love.",0.899),
('yin',"Yin and Yang.",1.15),
('destroy',"Something that could destroy humanity,",1.3),
('revolution',"and something that could revolutionize humanity.",1.6),
('caesar',"AI is the perfect example of:",0.65),
('came',"I came.",1.4),('saw',"I saw.",1.45),('conq',"I conquered.",2.0),
('minds',"AI conquered our minds,",0.85),
('knowledge',"our knowledge,",0.85),
('possib',"our possibilities,",0.85),
('ourwork',"our work.",0)]
p=KPipeline(lang_code='a',repo_id='hexgrad/Kokoro-82M')
sr=24000;t=2.3;out=[];pieces=[]
for id,txt,pause in P:
    xs=[];ws=[];off=0
    for r in p(txt,voice=VOICE,speed=SPEED):
        a=r.audio.numpy()
        for k in r.tokens:
            if k.start_ts is not None and k.text.strip(' ,.:-'): ws.append([k.text,off+k.start_ts,off+(k.end_ts or k.start_ts+.2)])
        xs.append(a);off+=len(a)/sr
    x=np.concatenate(xs)
    e=np.convolve(np.abs(x),np.ones(240)/240,'same');ix=np.where(e>.006)[0];s=max(0,ix[0]-480);q=min(len(x),ix[-1]+1900)
    x=x[s:q].copy();x[:200]*=np.linspace(0,1,200);x[-900:]*=np.linspace(1,0,900)
    out.append(dict(id=id,text=txt.replace('[A](/ə/)','A'),t0=round(t,3),t1=round(t+len(x)/sr,3),words=[[w,round(float(t+max(0,a-s/sr)),3),round(float(t+b-s/sr),3)] for w,a,b in ws]))
    pieces.append((t,x));t+=len(x)/sr+pause
end=t; dur=round(end+5.0,2)
v=np.zeros(int(dur*sr)+1,np.float32)
for t0,x in pieces:
    i=int(t0*sr);v[i:i+len(x)]+=x
B=sys.argv[1]
sf.write(B+'/voice_raw.wav',v,sr)
json.dump(dict(duration=dur,phrases=out),open(B+'/timeline.json','w'),indent=1)
for o in out: print(o['id'],o['t0'],o['t1'],o['words'])
print('dur',dur)
