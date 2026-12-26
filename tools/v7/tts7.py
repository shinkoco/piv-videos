# usage: python3 tts7.py lignes.json sortie_dir   (lignes.json = [[texte_dit, texte_attendu_asr], ...])
import sherpa_onnx as so, soundfile as sf, glob, numpy as np, os, sys, json, re, difflib, unicodedata
L=json.load(open(sys.argv[1])); O=sys.argv[2]; os.makedirs(O,exist_ok=True); SID=5
D='/home/claude/tts/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'
f=lambda k:[p for p in glob.glob(D+'*') if k in os.path.basename(p)][0]
st=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=f('duration'),text_encoder=f('text_encoder'),vector_estimator=f('vector'),vocoder=f('vocoder'),tts_json=f('tts.json'),unicode_indexer=f('unicode'),voice_style=f('voice')),num_threads=2)))
w='/home/claude/tts/sherpa-onnx-whisper-small/'; r=so.OfflineRecognizer.from_whisper(encoder=w+'small-encoder.int8.onnx',decoder=w+'small-decoder.int8.onnx',tokens=w+'small-tokens.txt',language='fr',num_threads=2)
n=lambda t:re.sub('[^a-z0-9]','',unicodedata.normalize('NFD',t.lower()).encode('ascii','ignore').decode())
res=[]
for i,(t,exp) in enumerate(L):
    best=None
    for k in range(7):
        g=so.GenerationConfig(); g.sid=SID; g.speed=1.12; g.num_steps=12; g.extra={"lang":"fr"}; a=st.generate(t,g); x=np.array(a.samples,dtype='f4'); sr=a.sample_rate
        nz=np.where(abs(x)>.01)[0]; x=x[max(0,nz[0]-400):nz[-1]+1500]; x*=.85/abs(x).max()
        q=r.create_stream(); q.accept_waveform(sr,np.concatenate([np.zeros(sr//3,'f4'),x,np.zeros(sr//2,'f4')])); r.decode_stream(q); h=q.result.text
        v=difflib.SequenceMatcher(None,n(exp),n(h)).ratio()
        if best is None or v>best[0]: best=(v,x,h)
        if v>.97: break
    sf.write(f'{O}/{i}.wav',best[1],sr); res.append((round(best[0],2),best[2].strip()))
for x in res: print(x)
