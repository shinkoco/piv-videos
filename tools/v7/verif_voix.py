#!/usr/bin/env python3
"""python3 tools/v7/verif_voix.py lignes.json dossier : transcrit chaque wav (faster-whisper small) et donne un score 0-1."""
import sys, json, re, difflib, unicodedata
from faster_whisper import WhisperModel
L = json.load(open(sys.argv[1])); m = WhisperModel("small", compute_type="int8")
n = lambda t: re.sub('[^a-z0-9]', '', unicodedata.normalize('NFD', t.lower()).encode('ascii', 'ignore').decode())
for i, t in enumerate(L):
    t = t[0] if isinstance(t, list) else t
    seg, _ = m.transcribe(f'{sys.argv[2]}/{i}.wav', language='fr'); h = ' '.join(s.text for s in seg).strip()
    print(i, round(difflib.SequenceMatcher(None, n(t), n(h)).ratio(), 2), '|', h)
