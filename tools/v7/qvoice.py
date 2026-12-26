# usage: /tmp/qw/bin/python qvoice.py lignes.json outdir   -> voix clonée de Mathieu (réf. énergique TELLR)
import sys, json, os, numpy as np, soundfile as sf, torch
from qwen_tts import Qwen3TTSModel
R='/home/claude/shinkoco/tellr-videos/tools/voix_ref/'
ref=R+'ref_energique.wav'; rt=open(R+'ref_energique.txt',encoding='utf-8').read().strip()
L=json.load(open(sys.argv[1])); O=sys.argv[2]; os.makedirs(O,exist_ok=True)
m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-0.6B-Base", device_map="cpu", dtype=torch.float32)
for i,(t,_) in enumerate(L):
    torch.manual_seed(7)
    w,sr=m.generate_voice_clone(text=t, language="French", ref_audio=ref, ref_text=rt)
    d=np.asarray(w[0]).squeeze(); k=np.where(np.abs(d)>0.01)[0]; d=d[max(0,k[0]-int(.03*sr)):min(len(d),k[-1]+int(.12*sr))]
    sf.write(f'{O}/{i}.wav',d,sr); print(i,round(len(d)/sr,2),flush=True)
