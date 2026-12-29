import sys,json,soundfile
from faster_whisper import WhisperModel
import subprocess
subprocess.run('ffmpeg -nostdin -y -loglevel error -i build/voice.wav -ac 1 -ar 16000 build/v16.wav',shell=True,check=True)
a=soundfile.read('build/v16.wav',dtype='float32')[0]; m=WhisperModel('small.en',device='cpu',compute_type='int8')
W=[]
for s in m.transcribe(a,beam_size=5,word_timestamps=True,condition_on_previous_text=False)[0]:
    W+=[(w.word.strip(),round(w.start,2),round(w.end,2)) for w in s.words]
json.dump(W,open('build/words_raw.json','w')); print(' '.join(f'{w}@{a}' for w,a,b in W))
for t0,t1,l in [(4.5,7.2,'aut'),(65.5,69,'yt'),(33,38.8,'career')]:
    for p in (None,'Transcript:'):
        for s in m.transcribe(a[int(t0*16000):int(t1*16000)],beam_size=8,initial_prompt=p)[0]: print(l,p,s.text,round(s.avg_logprob,2))
