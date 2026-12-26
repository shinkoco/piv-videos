import sherpa_onnx as so, soundfile as sf, glob, numpy as np, os
L=["Il s'est garé deux minutes à l'aéroport.","Il s'est fait arrêter.","Donc il a volé un avion de chasse.","Logique.","Puis il l'a perdu.","Petit détail : il se pose où ?","C'est dans GTA six, sur PS5 et Xbox. Alors, t'y joues, ou pas ?"]
def save(n,tts,sid,speed,cfg=None):
    os.makedirs(n,exist_ok=True); out=[]
    for i,t in enumerate(L):
        if cfg: g=so.GenerationConfig(); g.sid=sid; g.speed=speed; g.num_steps=10; g.extra={"lang":"fr"}; a=tts.generate(t,g)
        else: a=tts.generate(t,sid=sid,speed=speed)
        x=np.array(a.samples,dtype='f4'); nz=np.where(abs(x)>.01)[0]; x=x[max(0,nz[0]-400):nz[-1]+1500]; x*=.85/abs(x).max(); sf.write(f'{n}/{i}.wav',x,a.sample_rate); out+=[x,np.zeros(int(.22*a.sample_rate),'f4')]
    x=np.concatenate(out); sf.write(f'{n}.wav',x,a.sample_rate); print(n,round(len(x)/a.sample_rate,1),a.sample_rate)
D='sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'
import sys
f=lambda k:[p for p in glob.glob(D+'*') if k in os.path.basename(p)][0]
st=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=f('duration'),text_encoder=f('text_encoder'),vector_estimator=f('vector'),vocoder=f('vocoder'),tts_json=f('tts.json'),unicode_indexer=f('unicode'),voice_style=f('voice')),num_threads=2)))
print('speakers',st.num_speakers)
for s in range(st.num_speakers): save(f'st{s}',st,s,1.12,1)

import glob,re,difflib,unicodedata
w='sherpa-onnx-whisper-small/'; r=so.OfflineRecognizer.from_whisper(encoder=w+'small-encoder.int8.onnx',decoder=w+'small-decoder.int8.onnx',tokens=w+'small-tokens.txt',language='fr',num_threads=2)
n=lambda t:re.sub('[^a-z0-9 ]','',unicodedata.normalize('NFD',t.lower().replace('six','6')).encode('ascii','ignore').decode())
for s in range(st.num_speakers):
    sc=[];bad=[]
    for i,t in enumerate(L):
        x,sr=sf.read(f'st{s}/{i}.wav',dtype='float32'); q=r.create_stream(); q.accept_waveform(sr,np.concatenate([np.zeros(sr//3,'f4'),x,np.zeros(sr//2,'f4')])); r.decode_stream(q); h=q.result.text; v=difflib.SequenceMatcher(None,n(t),n(h)).ratio(); sc.append(v)
        if v<.93: bad.append(h.strip())
    x,sr=sf.read(f'st{s}.wav'); P=[]
    for k in range(0,len(x)-4096,4096):
        f=x[k:k+4096]
        if np.std(f)<.05: continue
        a=np.correlate(f,f,'full')[4095:]; lo,hi=int(sr/350),int(sr/70); P.append(sr/(lo+a[lo:hi].argmax()))
    print(s,'score %.3f'%np.mean(sc),'Hz %d ±%d'%(np.median(P),np.std(P)),bad)
