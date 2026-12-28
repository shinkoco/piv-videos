#!/usr/bin/env python3
"""Voix off PIXEL FRAIS = voix clonée de Mathieu, référence TRAME (brand/voix/ref10), Qwen3-TTS 0.6B bfloat16.
Usage : /tmp/qw/bin/python tools/v7/voix.py lignes.json dossier_sortie
lignes.json = ["phrase 1", "phrase 2", ...]  -> dossier/0.wav, 1.wav, ... (une phrase = un plan)
Puis contrôle : python3 tools/v7/verif_voix.py lignes.json dossier (transcription). Phrase mal lue -> relancer avec --seed N --only i.
Prononciations : « Until Dawn » -> « Euntil Down » ; « plus que » -> « Plu que » ; nombres en lettres ; points d'exclamation = énergie."""
import sys, json, os, glob, numpy as np, soundfile as sf, torch, argparse
from qwen_tts import Qwen3TTSModel
ap = argparse.ArgumentParser(); ap.add_argument('lignes'); ap.add_argument('out'); ap.add_argument('--seed', type=int, default=7); ap.add_argument('--only', type=int, nargs='*')
a = ap.parse_args()
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'brand', 'voix')
# La référence vit dans le dépôt TRAME (shinkoco/trame-videos, assets/ref/ref10.*) : copiée ici au premier appel.
os.makedirs(R, exist_ok=True)
for f in ('ref10.wav', 'ref10.txt'):
    if not os.path.exists(os.path.join(R, f)):
        import subprocess
        subprocess.run(['curl', '-sfL', '-o', os.path.join(R, f), 'https://raw.githubusercontent.com/shinkoco/trame-videos/main/assets/ref/' + f], check=True)
ref = os.path.join(R, 'ref10.wav'); rt = open(os.path.join(R, 'ref10.txt'), encoding='utf-8').read().strip()
L = json.load(open(a.lignes)); os.makedirs(a.out, exist_ok=True)
snap = glob.glob(os.path.expanduser('~/.cache/huggingface/hub/models--Qwen--Qwen3-TTS-12Hz-0.6B-Base/snapshots/*/'))
mid = snap[0] if snap else "Qwen/Qwen3-TTS-12Hz-0.6B-Base"
m = Qwen3TTSModel.from_pretrained(mid, device_map="cpu", dtype=torch.bfloat16)
import re
# Dictionnaire de prononciation, appliqué AUTOMATIQUEMENT à chaque phrase (ajouter ici chaque nouveau titre).
PRON = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'prononciation.json'), encoding='utf-8'))
def pron(t):
    for k in sorted(PRON, key=len, reverse=True): t = re.sub(r'(?i)\b' + re.escape(k) + r'\b', PRON[k], t)
    return t
for i, t in enumerate(L):
    t = pron(t[0] if isinstance(t, list) else t)
    if a.only and i not in a.only: continue
    torch.manual_seed(a.seed)
    w, sr = m.generate_voice_clone(text=t, language="French", ref_audio=ref, ref_text=rt)
    d = np.asarray(w[0], dtype=np.float32).squeeze(); k = np.where(np.abs(d) > 0.01)[0]
    d = d[max(0, k[0] - int(.03 * sr)):min(len(d), k[-1] + int(.12 * sr))]
    sf.write(f'{a.out}/{i}.wav', d, sr); print(i, round(len(d) / sr, 2), flush=True)
