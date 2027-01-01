#!/usr/bin/env python3
"""python3 tools/v7/verif_voix.py lignes.json dossier : transcrit chaque wav (faster-whisper small) et donne un score 0-1."""
import sys, json, re, difflib, unicodedata
import soundfile as sf
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
L = json.load(open(sys.argv[1])); m = WhisperModel("small", compute_type="int8")
n = lambda t: re.sub('[^a-z0-9]', '', unicodedata.normalize('NFD', t.lower()).encode('ascii', 'ignore').decode())
for i, t in enumerate(L):
    t = t[0] if isinstance(t, list) else t
    x, sr = sf.read(f'{sys.argv[2]}/{i}.wav'); x = (x.mean(1) if x.ndim > 1 else x).astype('float32'); x = resample_poly(x, 16000, sr).astype('float32') if sr != 16000 else x
    seg, _ = m.transcribe(x, language='fr'); h = ' '.join(s.text for s in seg).strip()
    print(i, round(difflib.SequenceMatcher(None, n(t), n(h)).ratio(), 2), '|', h)
