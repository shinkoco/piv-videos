"""PIV v4 « repost amélioré » (14/12/2026, validé par Mathieu) : jeu PLEIN ÉCRAN 9:16 + bulle « post » C2 (photo du streamer, nom,
« en live sur GTA 6 », citation avec 1 MOT CLÉ en couleur), sous-titres en encart blanc, bruitages, REPLAY ralenti zoomé de la chute.
usage: python3 tools/make_v4.py spec.json out.mp4

COURT (spec "mode": "court", 12-25 s) : le moment fort d'abord (tease), puis le moment en entier, puis le replay ralenti → fin nette (boucle).
{ "mode": "court", "src": "clip.mp4", "cam": [x,y,w,h] (zone webcam dans la source, pour la photo de la bulle ; null = pas de photo),
  "streamer": "Antoine Daniel", "quote": "« Elle l'a un peu cherché… »", "key": "cherché",   # citation EXACTE + mot clé coloré
  "cut": [a, b], "chute": t, "tease": [t1, t2], "focus": 0.5,   # temps en s dans la source ; focus = centre horizontal du recadrage (0-1)
  "subs": [[t0, t1, "texte", "mot"]],                          # NOS sous-titres (encart blanc, mot violet)
  "source_subs": false }                                        # true si la vidéo source a DÉJÀ ses sous-titres incrustés : on n'ajoute pas les nôtres
"camt": temps source de l'image où prendre la photo de la bulle (défaut cut[0]+1) ; "mzoom": zoom (ex. 1.12) ancré en haut pour masquer des sous-titres déjà incrustés en bas de la source.
La bulle reste 3 s après le début du moment (après la chute d'ouverture pour un court), puis disparaît.                          # temps source ; "mot" en violet (optionnel)

LONG (mode "classement" ou "extrait", 61-70 s, contrôlé) : "items" = liste de specs courts (sans tease) joués à la suite ; chacun a
"cut", "chute", "quote", "key", "streamer", "cam", "focus", "subs", et en plus "score": "8/10" (note de la chaîne affichée après la chute)
et "chat": [[t, "pseudo", "message"]] (2-3 vrais messages du tchat, temps source ; optionnel). Classement : 3 items, ordre n°3 → n°1,
le nom dans la bulle devient « N°3 · <streamer> ». Extrait : 1 item long.
"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
spec, out = json.load(open(sys.argv[1])), sys.argv[2]
T = tempfile.mkdtemp()
fc_ = lambda q: subprocess.run(["fc-match", "-f", "%{file}", q], capture_output=True, text=True).stdout
FK, FB = fc_("Inter Display:black"), fc_("Inter Display:bold")
F = lambda s: ImageFont.truetype(FK, s); B = lambda s: ImageFont.truetype(FB, s)
VIO, MAG, INK, LV = (123, 63, 228), (229, 46, 158), (20, 12, 30), (186, 150, 255)
run = lambda c: subprocess.run(c, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) if not os.environ.get("V") else subprocess.run(c, check=True)
dur = lambda f: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
V = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "48000", "-ac", "2"]

def wrap(d, t, f, w):
    o, c = [], ""
    for x in t.split():
        y = (c + " " + x).strip()
        if d.textlength(y, font=f) <= w: c = y
        else: o.append(c); c = x
    return o + [c]

def bubble_png(it, path, name):
    W = 960; f = F(80); tmp = ImageDraw.Draw(Image.new("RGB", (1, 1))); lines = wrap(tmp, it["quote"], f, 860)
    h = 170 + len(lines) * 92 + 40
    im = Image.new("RGBA", (W, h + 64), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, W - 1, h], 36, fill="white"); d.polygon([(90, h - 2), (180, h - 2), (100, h + 60)], fill="white")
    x0 = 45
    if it.get("cam"):
        src = Image.open(f"{T}/frame.png").convert("RGB"); x, y, w, hh = it["cam"]; c = src.crop((x, y, x + w, y + hh))
        s = 100; c = c.resize((int(s * c.width / c.height), s)); c = c.crop(((c.width - s) // 2, 0, (c.width - s) // 2 + s, s))
        m = Image.new("L", (s, s), 0); ImageDraw.Draw(m).ellipse((0, 0, s - 1, s - 1), fill=255)
        d.ellipse((40, 30, 148, 138), fill=VIO); im.paste(c, (44, 34), m); x0 = 175
    d.text((x0, 42), name, font=F(40), fill=INK); d.text((x0, 92), it.get("label", "en live sur GTA 6"), font=B(30), fill=(120, 110, 140))
    key = (it.get("key") or "").lower()
    for i, l in enumerate(lines):
        x = 45
        for wd in l.split():
            d.text((x, 170 + i * 92), wd, font=f, fill=MAG if key and key in wd.lower() else INK); x += d.textlength(wd + " ", font=f)
    im.save(path)

def sub_png(text, word, path):
    f = F(52); tmp = ImageDraw.Draw(Image.new("RGB", (1, 1))); w = int(tmp.textlength(text, font=f)) + 56
    im = Image.new("RGBA", (w, 84), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, w - 1, 83], 18, fill=(255, 255, 255, 245))
    x = 28
    for wd in text.split():
        d.text((x, 12), wd, font=f, fill=VIO if word and word.lower() in wd.lower() else INK); x += d.textlength(wd + " ", font=f)
    im.save(path)

def tag_png(text, color, path, size=56):
    f = F(size); tmp = ImageDraw.Draw(Image.new("RGB", (1, 1))); w = int(tmp.textlength(text, font=f)) + 60
    im = Image.new("RGBA", (w, size + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, w - 1, size + 39], 20, fill=color)
    d.text((30, 14), text, font=f, fill="white"); im.save(path)

def chat_png(user, msg, path):
    f = B(38); fu = F(38); tmp = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    w = min(900, int(tmp.textlength(user + " : " + msg, font=f)) + 60)
    im = Image.new("RGBA", (w, 72), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, w - 1, 71], 18, fill=(20, 12, 30, 210))
    d.text((28, 14), user, font=fu, fill=LV); x = 28 + tmp.textlength(user + " ", font=fu); d.text((x, 14), ": " + msg, font=f, fill="white"); im.save(path)

def sfx():
    run(["ffmpeg", "-y", "-f", "lavfi", "-i", "sine=f=55:d=0.6", "-f", "lavfi", "-i", "anoisesrc=d=0.25:c=brown:a=0.9", "-filter_complex",
         "[0]volume=2.2,afade=t=out:st=0.05:d=0.55[a];[1]afade=t=out:st=0.02:d=0.23[b];[a][b]amix=2:normalize=0,aformat=sample_rates=48000:channel_layouts=stereo", f"{T}/impact.wav"])
    run(["ffmpeg", "-y", "-f", "lavfi", "-i", "anoisesrc=d=0.7:c=pink:a=0.6", "-af",
         "highpass=f=400,afade=t=in:d=0.35,afade=t=out:st=0.4:d=0.3,aformat=sample_rates=48000:channel_layouts=stereo", f"{T}/whoosh.wav"])
sfx()
Image.new("RGBA", (1080, 1920), (255, 255, 255, 230)).save(f"{T}/flash.png")

segs, ovl, fx = [], [], []   # segs: fichiers ; ovl: (png, x, y, t0, t1) en temps de sortie ; fx: (wav, t)
def seg(src, a, b, focus, name, speed=1.0, zoom=1.0, zx=0.5, zy=0.5):
    cw = f"ih*9/16/{zoom}"; ch = f"ih/{zoom}"
    x = f"max(0,min(iw-{cw},iw*{focus}-{cw}/2+(iw*{zx}-iw*{focus})*{1 - 1/zoom:.3f}))"; y = f"(ih-{ch})*{zy}"
    vf = f"crop={cw}:{ch}:'{x}':'{y}',scale=1080:1920:flags=lanczos,setsar=1,fps=30,setpts=(PTS-STARTPTS)/{speed}"
    af = f"asetpts=PTS-STARTPTS,atempo={speed}" if speed >= 0.5 else "asetpts=PTS-STARTPTS"
    o = f"{T}/{name}.mp4"
    run(["ffmpeg", "-y", "-ss", str(a), "-to", str(b), "-i", src, "-vf", vf, "-af", af + ",aformat=sample_rates=48000:channel_layouts=stereo", *V, o])
    segs.append(o); return dur(o)

t = 0.0
def item(it, idx, label_name, with_tease, replay=True):
    global t
    src = it["src"]; run(["ffmpeg", "-y", "-ss", str(it.get("camt", it["cut"][0] + 1)), "-i", src, "-frames:v", "1", f"{T}/frame.png"])
    bub = f"{T}/bub{idx}.png"; bubble_png(it, bub, label_name)
    start = t; foc = it.get("focus", 0.5)
    if with_tease:
        ch0 = it.get("chute", it["cut"][1] - 1.0); te = it.get("tease") or [max(it["cut"][0], ch0 - 1.0), min(it["cut"][1], ch0 + 1.3)]
        t += seg(src, te[0], te[1], foc, f"t{idx}", zoom=it.get("mzoom", 1.0), zx=foc, zy=0.0)  # LA CHUTE d'abord (coupée), puis on reprend du début
    bub_end = t + 3.0  # 14/12 (Mathieu) : la bulle ne reste que 3 s après le début du moment, jamais toute la vidéo
    a, b = it["cut"]; base = t; t += seg(src, a, b, foc, f"m{idx}", zoom=it.get("mzoom", 1.0), zx=foc, zy=0.0)
    for k, s in enumerate([] if it.get("source_subs") else it.get("subs", [])):  # source déjà sous-titrée : pas de doublon
        p = f"{T}/s{idx}_{k}.png"; sub_png(s[2], s[3] if len(s) > 3 else None, p); ovl.append((p, 80, 1330, base + s[0] - a, base + s[1] - a))
    for k, c in enumerate(it.get("chat", [])[:3]):
        p = f"{T}/c{idx}_{k}.png"; chat_png(c[1], c[2], p); ovl.append((p, 60, 1180 + 0 * k, base + c[0] - a, min(base + c[0] - a + 2.6, base + b - a)))
    ch = it.get("chute", b - 1.0); fx.append((f"{T}/impact.wav", base + ch - a))
    if replay:
        r0, r1 = max(a, ch - 1.2), min(b, ch + 0.9)
        rp = t; ovl.append((f"{T}/flash.png", 0, 0, rp, rp + 0.12)); fx.append((f"{T}/whoosh.wav", max(0, rp - 0.3)))
        t += seg(src, r0, r1, foc, f"r{idx}", speed=0.5, zoom=1.45, zx=it.get("zx", foc), zy=it.get("zy", 0.5))
        p = f"{T}/rep{idx}.png"; tag_png("REPLAY ×0,5", VIO, p, 46); ovl.append((p, 60, 1220, rp, t))
    if it.get("score"):
        p = f"{T}/sc{idx}.png"; tag_png(f"NOTE PIV : {it['score']}", MAG, p, 64); ovl.append((p, 60, 1220, t - 1.8, t))
    ovl.insert(0, (bub, 60, 250, start, min(t, bub_end)))

mode = spec.get("mode", "court")
if mode == "court":
    item(spec, 0, spec["streamer"], True)
else:
    its = spec["items"]
    for i, it in enumerate(its):
        nm = f"N°{len(its) - i} · {it['streamer']}" if mode == "classement" else it["streamer"]
        item(it, i, nm, False)

# assemblage
lst = f"{T}/list.txt"; open(lst, "w").write("".join(f"file '{s}'\n" for s in segs))
base = f"{T}/base.mp4"; run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", base])
ins = ["-i", base]; fcs = []; last = "0:v"
for k, (p, x, y, a, b) in enumerate(ovl):
    ins += ["-i", p]
    if "/bub" in p: y = f"'{y}-60*max(0,1-(t-{a:.2f})/0.25)'"            # bulle : arrive du haut en 0,25 s
    elif "/sc" in p or "/rep" in p or "/c" in p.split("/")[-1][:2]: x = f"'{x}-900*max(0,1-(t-{a:.2f})/0.2)'"  # tags et tchat : glissent depuis la gauche
    fcs.append(f"[{last}][{k + 1}:v]overlay={x}:{y}:enable='between(t,{a:.2f},{b:.2f})'[o{k}]"); last = f"o{k}"
n = len(ovl) + 1; amix = ["[0:a]volume=1.0[a0]"]
for k, (w, tt) in enumerate(fx):
    ins += ["-i", w]; d = int(max(0, tt) * 1000); amix.append(f"[{n + k}:a]adelay={d}|{d},volume=0.9[f{k}]")
amix.append("".join(["[a0]"] + [f"[f{k}]" for k in range(len(fx))]) + f"amix=inputs={len(fx) + 1}:normalize=0:duration=first[a]")
run(["ffmpeg", "-y", *ins, "-filter_complex", ";".join(fcs + amix), "-map", f"[{last}]", "-map", "[a]", *V, out])
D = dur(out); print("OK", out, round(D, 1), "s")
lo, hi = (12, 25) if mode == "court" else (61, 70)
if not lo <= D <= hi: print(f"ERREUR : durée {D:.1f} s hors {lo}-{hi} s : ajuster les cuts"); sys.exit(2)
