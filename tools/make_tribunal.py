"""Template « Tribunal de Vice City » (05/12/2026) : 1 vidéo de 61-70 s = 2 affaires. Chaque affaire = un clip litigieux coupé juste avant la fin ; à la fin, les 2 verdicts (la vraie fin des clips) tombent.
usage: python3 make_tribunal.py spec.json out.mp4
spec.json :
{ "next": "Demain : nouvelle affaire",            # teaser de fin
  "layout": "split",                               # optionnel
  "affaires": [
    {"hook": "Il a foncé dans la police ?", "cam": [x,y,w,h], "src": "a.mp4",
     "cut": [debut, fin_avant_la_chute],           # le clip montré (12-18 s), coupé AVANT la chute
     "verdict_cut": [fin_avant_la_chute, fin],     # la vraie fin (4-7 s)
     "verdict": "COUPABLE 🔨",                      # ou "INNOCENT ✅"
     "subs": [...], "emojis": [...], "pops": [...]},   # facultatifs, temps relatifs au début de "cut"
    {... affaire 2 ...} ] }
Structure : carte « AFFAIRE 1 » 1 s → clip 1 (accroche « Coupable ou innocent ? ») → carte « AFFAIRE 2 » → clip 2 → carte « VERDICTS » → fin du clip 1 + pop verdict → fin du clip 2 + pop verdict → écran de fin « TON VERDICT ? ». Durée contrôlée : 61-70 s (sinon erreur : ajuster les cuts).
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
def item(name, s):
    s = dict(s, short=True, style=style, layout=layout); sp = f"{tmp}/{name}.json"; json.dump(s, open(sp, "w")); o = f"{tmp}/{name}.mp4"
    run(["python3", f"{HERE}/make_reaction.py", sp, o]); return o
def rcard(name, big, label):
    c = f"{tmp}/{name}.png"; run(["python3", f"{HERE}/rankcard.py", c, big, label]); v = f"{tmp}/{name}.mp4"; card(c, 1, v); return v
A = spec["affaires"]; pieces = []; ends = []
for k, a in enumerate(A, 1):
    pieces.append(rcard(f"card{k}", str(k), "AFFAIRE"))
    pieces.append(item(f"aff{k}", {"serie": "tribunal", "label": f"Tribunal · Affaire {k}", "hook": a["hook"], "cam": a["cam"], "parts": [{"src": a["src"], "cut": a["cut"], "subs": a.get("subs", []), "emojis": a.get("emojis", []), "pops": a.get("pops", [])}]}))
    ends.append(item(f"ver{k}", {"serie": "tribunal", "label": f"Tribunal · Verdict {k}", "hook": a["verdict"], "cam": a["cam"], "parts": [{"src": a["src"], "cut": a["verdict_cut"], "pops": []}]}))
pieces.append(rcard("cardv", "VERDICTS", "LE TRIBUNAL A TRANCHÉ")); pieces += ends
e = f"{tmp}/end.png"; run(["python3", f"{HERE}/endcard.py", e, "TON VERDICT ?", spec.get("next") or "Abonne-toi pour la suite"]); ev = f"{tmp}/end.mp4"; card(e, 3, ev); pieces.append(ev)
n = len(pieces)
run(["ffmpeg", "-v", "error", "-y", *sum((["-i", p] for p in pieces), []), "-filter_complex", "".join(f"[{i}:v][{i}:a]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a]",
     "-map", "[v]", "-map", "[a]", *V, out])
t = dur(out); print("OK", out, round(t, 1), "s")
if not 61 <= t <= 70: print(f"ERREUR : durée {t:.1f} s hors 61-70 s : ajuster les cuts"); sys.exit(2)
