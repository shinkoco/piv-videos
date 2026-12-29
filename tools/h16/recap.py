"""PIXEL FRAIS — vidéo HORIZONTALE 16:9 (1920x1080) pour YouTube (format « Le récap de la semaine »). Prototype 29/12/2026.
Usage : python3 tools/h16/recap.py spec.json sortie.mp4
Spec : {"srcdir": dossier des trailers .mp4 (16:9), "vdir": dossier des voix 0.wav 1.wav…,
        "segments": [ {"t":"intro"|"chapitre"|"trailer"|"fin", "src": "metroid", "a": début_s, "d": durée_s (trailer),
                       "v": index de voix ou absent, "sub": [ligne1, ligne2 en gras], "jeu": i (index dans "jeux"),
                       "n": numéro de chapitre, "titre": "...", "mention": "..."} ],
        "jeux": [ {"t":"METROID RAVENOUS","date":"28 janv. 2027","plat":"Switch 2","rows":[["Sortie","28.01.27"],["Sur","Switch 2"]]} ],
        "sommaire": [["METROID RAVENOUS","28.01"],...], "kicker": "LE RÉCAP DE LA SEMAINE", "gros": "5 JEUX<br>À SUIVRE",
        "question": "LEQUEL FINIT<br>DANS TON<br>PANIER ?", "fin_rows": [["28.01 · Metroid Ravenous","Switch 2"],...]}
Segment chapitre/intro/fin : durée = voix + 1,4 s (ou "d"). Trailer : son du trailer à 0.95 sans voix, 0.25 sous la voix.
Même identité que les verticales (Archivo étirée, emballages, tout aligné à gauche, logo en haut à droite)."""
import json, os, subprocess, sys, tempfile
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); A = R + '/tools/v7/assets'
F = "@font-face{font-family:Arch;src:url(%s/brand/fonts/archivo-latin-wdth-normal.woff2);font-weight:100 900;font-stretch:62%% 125%%}" % R
B = f"<!doctype html><meta charset=utf8><style>{F}*{{margin:0;box-sizing:border-box}}body{{width:1920px;height:1080px;overflow:hidden;position:relative;font-family:Arch;color:#fff;background:transparent}}.lg{{position:absolute;right:80px;top:60px;width:230px}}</style>"
LG = f"<img class=lg src={R}/brand/pf_blanc.png>"
def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
def band(j): return f"<div style='position:absolute;left:80px;top:60px;background:#fff;color:#000;display:flex;align-items:center;gap:24px;padding:16px 26px;box-shadow:0 10px 24px #0008'><b style='font:900 46px Arch;font-stretch:125%'>{j['t']}</b><span style='border-left:3px solid #000;padding-left:22px;font:500 26px/1.2 Arch'>{j['date']}<br>{j['plat']}</span></div>"
def html(s, S):
    t = s['t']; J = S['jeux']
    if t == 'intro':
        it = ''.join(f"<div style='display:flex;justify-content:space-between;font:700 34px/1.55 \"Liberation Mono\"'><span>{a}</span><span>{b}</span></div>" for a, b in S['sommaire'])
        return B + f"<div style='position:absolute;inset:0;background:#0008'></div>{LG}<div style='position:absolute;left:110px;top:-10px;width:640px;background:#fbfaf6;color:#1b1b22;padding:150px 40px 44px;transform:rotate(1.6deg);box-shadow:0 24px 40px #000a'><div style='font:900 64px/1 Arch;font-stretch:125%;letter-spacing:-2px'>Au sommaire</div><div style='border-top:4px dashed #1b1b22;margin:22px 0 14px'></div>{it}<div style='border-top:4px dashed #1b1b22;margin:18px 0 14px'></div><div style='font:700 30px \"Liberation Mono\"'>{S.get('ticket','')}</div><div style='position:absolute;inset:0;background:url({A}/crumple.png);background-size:100% 100%;mix-blend-mode:multiply'></div></div><div style='position:absolute;left:840px;bottom:120px'><div style='font:800 34px/1 Arch;letter-spacing:4px'>{S['kicker']}</div><div style='font:900 150px/.9 Arch;font-stretch:125%;letter-spacing:-5px;margin-top:20px'>{S['gros']}</div></div>"
    if t == 'chapitre':
        j = J[s['jeu']]; rows = ''.join(f"<div style='display:flex;justify-content:space-between;font:500 33px Arch;padding:9px 0;border-bottom:2px solid #000'><span>{a}</span><b>{b}</b></div>" for a, b in j['rows'])
        return B + f"<div style='position:absolute;inset:0;background:linear-gradient(90deg,#000d,#0003 60%)'></div>{LG}<div style='position:absolute;left:110px;top:120px;width:600px;background:#fff;color:#000;padding:26px 30px;transform:rotate(-2.5deg);box-shadow:0 26px 46px -6px #000b'><div style='font:900 76px/.95 Arch;font-stretch:118%;letter-spacing:-2px'>{j['t']}</div><div style='font:600 28px Arch;padding:8px 0 12px'>Valeurs pour 1 trailer</div><div style='height:20px;background:#000'></div>{rows}<div style='height:8px;background:#000;margin-top:6px'></div><div style='font:600 25px Arch;padding-top:12px'>{s.get('mention','')}</div><div style='position:absolute;inset:0;background:url({A}/paper.png);background-size:100% 100%;mix-blend-mode:multiply'></div></div><div style='position:absolute;left:110px;bottom:110px'><div style='font:800 32px Arch;letter-spacing:4px'>CHAPITRE {s['n']}</div><div style='font:900 120px/.9 Arch;font-stretch:125%;letter-spacing:-4px;margin-top:14px'>{s['titre']}</div></div>"
    if t == 'trailer':
        sub = s.get('sub'); st = f"<div style='position:absolute;left:110px;bottom:100px;font:500 54px/1.2 Arch;text-shadow:0 3px 14px #000,0 0 4px #000'>{sub[0]}<br><b style='font-weight:900'>{sub[1]}</b></div>" if sub else ''
        return B + LG + band(J[s['jeu']]) + st
    if t == 'fiche':
        rows = ''.join(f"<div style='display:flex;justify-content:space-between;gap:30px;font:500 36px Arch;padding:16px 0;border-bottom:3px solid #000'><span>{a}</span><b style='text-align:right'>{b}</b></div>" for a, b in s['rows'])
        return B + f"<div style='position:absolute;inset:0;background:#000a'></div>{LG}<div style='position:absolute;left:110px;top:150px;width:900px;background:#fff;color:#000;padding:44px 50px 40px;box-shadow:0 26px 46px -6px #000b'><div style='font:800 30px Arch;letter-spacing:4px'>{s.get('kicker','CE QU’ON SAIT')}</div><div style='font:900 84px/.95 Arch;font-stretch:125%;letter-spacing:-3px;margin:14px 0 22px'>{J[s['jeu']]['t']}</div><div style='height:10px;background:#000'></div>{rows}</div>"
    if t == 'verdict':
        return B + f"<div style='position:absolute;inset:0;background:#0009'></div>{LG}" + band(J[s['jeu']]) + f"<div style='position:absolute;left:110px;top:330px;transform:rotate(-5deg);border:12px solid #fff;padding:26px 44px;font:900 140px/1 Arch;font-stretch:125%;letter-spacing:2px'>{s['tampon']}</div><div style='position:absolute;left:120px;top:600px;font:800 34px Arch;letter-spacing:4px'>VERDICT PANIER</div><div style='position:absolute;left:120px;top:660px;font:500 52px/1.2 Arch;max-width:1300px'>{s.get('texte','')}</div>"
    if t == 'fin':
        rows = ''.join(f"<div style='display:flex;justify-content:space-between;font:500 32px Arch;padding:12px 0;border-bottom:3px solid #000'><span>{a}</span><b>{b}</b></div>" for a, b in S['fin_rows'])
        return B + f"<div style='position:absolute;left:0;top:0;bottom:0;width:1060px;background:#fff;color:#000;padding:90px 110px'><div style='font:900 96px/.92 Arch;font-stretch:125%;letter-spacing:-4px'>{S['question']}</div><div style='height:12px;background:#000;margin:36px 0 6px'></div>{rows}<img src={R}/brand/pixelfrais_logo_noir.png style='position:absolute;left:110px;bottom:60px;width:260px'></div>"
def main(spec, out):
    S = json.load(open(spec)); T = tempfile.mkdtemp(); segs = []
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1920, 'height': 1080})
        for i, s in enumerate(S['segments']):
            h = f"{T}/o{i}.html"; open(h, 'w').write(html(s, S)); pg.goto('file://' + h); pg.wait_for_timeout(500)
            pg.screenshot(path=f"{T}/o{i}.png", omit_background=True)
        b.close()
    for i, s in enumerate(S['segments']):
        v = f"{S['vdir']}/{s['v']}.wav" if 'v' in s else None
        d = s.get('d') or (dur(v) + 1.4 if v else 4)
        if s['t'] == 'fin': d = max(d, (dur(v) if v else 0) + 4)
        if s['t'] == 'trailer' and v and 'd' not in s: d = max(d, S.get('dmin_trailer', 0))  # la bande-annonce continue après la phrase
        src = f"{S['srcdir']}/{s['src']}.mp4"; dark = s['t'] in ('intro', 'chapitre', 'fin', 'fiche', 'verdict')
        vf = f"[0:v]scale=1920:1080,setsar=1,fps=30{',eq=brightness=-0.08' + (',gblur=sigma=14' if s['t'] in ('fiche','verdict') else '') if dark else ''}[b];[1:v]format=rgba,fade=t=in:st=0:d=0.35:alpha=1[o];[b][o]overlay=0:0,format=yuv420p[v]"
        vol = 0.25 if (v or dark) else 0.95
        if v: af = f"[0:a]aresample=48000,loudnorm=I=-20:TP=-2:LRA=11,volume={vol}[t];[2:a]aresample=48000,adelay=500|500,volume=1.6[vo];[t][vo]amix=inputs=2:duration=first:normalize=0[a]"
        else: af = f"[0:a]aresample=48000,loudnorm=I=-20:TP=-2:LRA=11,volume={vol}[a]"
        cmd = ['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(s.get('a', 0)), '-t', str(d), '-i', src, '-loop', '1', '-t', str(d), '-i', f"{T}/o{i}.png"] + (['-i', v] if v else []) + ['-filter_complex', vf + ';' + af, '-map', '[v]', '-map', '[a]', '-t', str(d), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-c:a', 'aac', '-b:a', '192k', '-ac', '2', f"{T}/s{i}.mp4"]
        subprocess.run(cmd, check=True); segs.append(f"{T}/s{i}.mp4"); print('segment', i, round(d, 1), flush=True)
    X = S.get('fondu', 0.5)
    def xf(files, dst):  # fondus enchaînés image + son (0,5 s) entre des fichiers
        ins, fc, t = [], [], 0.0
        for f in files: ins += ['-i', f]
        lv, la = '[0:v]', '[0:a]'
        for k in range(1, len(files)):
            t += dur(files[k - 1]) - X
            fc.append(f"{lv}[{k}:v]xfade=transition=fade:duration={X}:offset={t:.3f}[v{k}]")
            fc.append(f"{la}[{k}:a]acrossfade=d={X}:c1=tri:c2=tri[a{k}]"); lv, la = f'[v{k}]', f'[a{k}]'
        sc = dst + '.fc'; open(sc, 'w').write(';'.join(fc) or 'null')
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-threads', '2'] + ins + ['-filter_complex_script', sc, '-map', lv, '-map', la, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', dst], check=True)
    # par paquets de 6 pour tenir en mémoire, puis fondus entre paquets
    chunks = []
    for c in range(0, len(segs), 6):
        part = segs[c:c + 6]
        if len(part) == 1: chunks.append(part[0]); continue
        dst = f"{T}/c{c}.mp4"; xf(part, dst); chunks.append(dst)
    xf(chunks, out) if len(chunks) > 1 else subprocess.run(['cp', chunks[0], out])
    print('OK', out, round(dur(out), 1), 's')
if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
