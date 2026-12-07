"""Template « Classement de Vice City » (05/12/2026) : 1 long de 61-70 s = 3 clips de streamers différents, compte à rebours 3-2-1, même style que les clips PIV.
usage: python3 make_classement.py spec.json out.mp4
spec.json :
{ "theme": "Les pires conducteurs",            # titre rose sur les cartes de transition
  "next": "Demain : les pires atterrissages",  # teaser de demain (écran de fin)
  "layout": "split",                           # optionnel, identique pour les 3 clips
  "items": [                                   # ordre : n°3, n°2, n°1 (le meilleur en dernier)
    {"rank": 3, "hook": "Le camion sur le flanc 🚛", "cam": [x,y,w,h], "parts": [{"src": "a.mp4", "cut": [a,b], "subs": [...], "emojis": [...], "pops": [...]}]},
    {"rank": 2, ...}, {"rank": 1, ...} ] }
Chaque item = un spec make_reaction.py (1 seule part conseillée, 15-20 s). Le tool force "short": true + "rank" + même style/layout.
Structure : carte « 3 » 1 s → clip 3 → carte « 2 » → clip 2 → carte « 1 » → clip 1 → écran de fin « TON N°1 ? » 3 s. Durée totale CONTRÔLÉE : doit être 61-70 s (sinon sortie en erreur, TikTok ne paie que >1 min).
"""
import json, os, random, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
spec, out = json.load(open(sys.argv[1])), sys.argv[2]
tmp = tempfile.mkdtemp()
run = lambda c: subprocess.run(c, check=True)
dur = lambda f: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
style = random.randrange(5); layout = spec.get("layout") or random.choice(["split", "split", "double"])
V = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-c:a", "aac", "-ar", "48000", "-ac", "2"]
def card(png, secs, dest):
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", str(secs), "-i", png, "-f", "lavfi", "-t", str(secs), "-i", "anullsrc=r=48000:cl=stereo",
         "-vf", "scale=1080:1920,fps=30,format=yuv420p,setsar=1", *V, "-shortest", dest])
pieces = []
for k, it in enumerate(spec["items"]):
    c = f"{tmp}/card{k}.png"; run(["python3", f"{HERE}/rankcard.py", c, str(it["rank"]), spec["theme"]]); cv = f"{tmp}/card{k}.mp4"; card(c, 1, cv); pieces.append(cv)
    s = dict(it, short=True, style=style, layout=layout, serie="classement", label=f"Classement · N°{it['rank']}"); s.pop("tease", None)
    sp = f"{tmp}/item{k}.json"; json.dump(s, open(sp, "w")); iv = f"{tmp}/item{k}.mp4"
    run(["python3", f"{HERE}/make_reaction.py", sp, iv]); pieces.append(iv)
e = f"{tmp}/end.png"; run(["python3", f"{HERE}/endcard.py", e, "TON N°1 ?", spec.get("next") or "Abonne-toi pour la suite"]); ev = f"{tmp}/end.mp4"; card(e, 3, ev); pieces.append(ev)
n = len(pieces)
run(["ffmpeg", "-v", "error", "-y", *sum((["-i", p] for p in pieces), []), "-filter_complex", "".join(f"[{i}:v][{i}:a]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a]",
     "-map", "[v]", "-map", "[a]", *V, out])
t = dur(out); print("OK", out, round(t, 1), "s")
if not 61 <= t <= 70: print(f"ERREUR : durée {t:.1f} s hors 61-70 s : rallonger/raccourcir les cuts des clips"); sys.exit(2)
