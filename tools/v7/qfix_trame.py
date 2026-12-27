import sys, json, os, numpy as np, soundfile as sf, torch
from qwen_tts import Qwen3TTSModel
R='/home/claude/shinkoco/trame-videos/assets/ref/'; ref=R+'ref10.wav'; rt=open(R+'ref10.txt',encoding='utf-8').read().strip()
m=Qwen3TTSModel.from_pretrained("/root/.cache/huggingface/hub/models--Qwen--Qwen3-TTS-12Hz-0.6B-Base/snapshots/5d83992436eae1d760afd27aff78a71d676296fc/", device_map="cpu", dtype=torch.bfloat16)
for a in sys.argv[1:]:
    out,seed,t=a.split('|',2); torch.manual_seed(int(seed))
    w,sr=m.generate_voice_clone(text=t, language="French", ref_audio=ref, ref_text=rt)
    d=np.asarray(w[0]).squeeze(); k=np.where(np.abs(d)>0.01)[0]; d=d[max(0,k[0]-int(.03*sr)):min(len(d),k[-1]+int(.12*sr))]; sf.write(out,d,sr); print(out,flush=True)
