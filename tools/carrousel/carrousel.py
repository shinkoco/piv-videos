"""Carrousels PIXEL FRAIS 4:5 (1080x1350), format UNIQUE TikTok (mode photo) + Instagram. Style A validé (28/12/2026).
Usage : python3 tools/carrousel/carrousel.py spec.json dossier_sortie/   -> 01.png, 02.png, ...
ZONE SÛRE (TikTok recouvre la droite et le bas) : textes à >= 170 px du bord droit et >= 260 px du bas. Fonds bord à bord.
Spec : {"slides": [ {kind, ...}, ... ]}   (5 à 7 images ; la dernière = "fin" avec la question en rotation)
 kinds de COUVERTURE (une par format, emballage validé ; jamais l'étiquette de vêtement) :
  couv_papier   C1 Fiche produit : img, titre, rows [[label,valeur],...] (2 infos + 2 % pince-sans-rire), mention, kicker, gros
  couv_film     C2 Arrivages     : img, lignes [texte imprimé à points, 3 max], kicker, gros
  couv_ticket   C3 Ticket        : img, num, rows [[texte,valeur],...] (2 à 3), total, kicker, gros
  couv_scotch   C4 Annonce floue / report : img, mention ("date à confirmer", "reporté"), kicker, gros
  couv_rayon    C5 Rayon du mois : img, mois, annee, nb, kicker, gros
  couv_autocollant C6 Tout frais : img, titre, haut, bas, kicker, gros
 kinds INTÉRIEURS :
  photo   img, kicker, titre, texte, pied (plateformes)  [badge optionnel : "✓ FRAIS" / "✗ REPORTÉ" / "À CONFIRMER"]
  ticket  img (floutée), num, date, rows [[texte,valeur]], total
  calendrier  mois, rows [[jour, titre, plateformes]]
  fin     question (rotation §11)
 img = chemin d'une image (capture d'un trailer officiel), pos = position horizontale (ex. "45%")."""
import json, sys, os, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v7'))
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
A = R + '/tools/v7/assets'
F = "@font-face{font-family:Arch;src:url(%s/brand/fonts/archivo-latin-wdth-normal.woff2);font-weight:100 900;font-stretch:62%% 125%%}" % R
LG = R + '/brand/pf_blanc.png'; LGN = R + '/brand/pixelfrais_logo_noir.png'
base = f"<!doctype html><meta charset=utf8><style>{F}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:Arch;color:#fff}}.bg{{position:absolute;inset:0;background-size:cover}}.sh{{position:absolute;inset:0;background:linear-gradient(#0006 0,#0000 22%,#0000 40%,#000c 72%,#000e)}}.k{{font:800 34px/1 Arch;font-stretch:115%;letter-spacing:3px;text-transform:uppercase;margin-bottom:22px}}.tt{{font:900 100px/.95 Arch;font-stretch:125%;letter-spacing:-3px;text-transform:uppercase}}.p{{font:400 42px/1.25 Arch;margin-top:26px}}.ft{{font:800 30px/1 Arch;letter-spacing:2px;margin-top:28px;border-top:4px solid #fff;padding-top:18px;display:inline-block;text-transform:uppercase}}.n{{position:absolute;left:70px;top:200px;width:600px;background:#fff;color:#000;padding:26px 30px 24px;box-shadow:0 3px 4px #0007,0 26px 46px -6px #000b;transform:rotate(-2.5deg)}}.n h1{{font-weight:900;line-height:.95;font-stretch:118%;font-size:76px;letter-spacing:-2px}}.n p{{font-size:28px;font-weight:600;padding:8px 0 12px}}.n i{{display:block;height:8px;background:#000}}.n i.big{{height:20px}}.r{{display:flex;justify-content:space-between;font-size:33px;font-weight:500;padding:9px 0;border-bottom:2px solid #000}}.r b{{font-weight:900}}.n small{{display:block;font-size:25px;font-weight:600;padding-top:12px}}.tx{{position:absolute;inset:0;background-size:100% 100%;mix-blend-mode:multiply}}</style>"
def bg(img, pos='50%', n=''):
    return base + f"<div class=bg style='background-image:url({os.path.abspath(img)});background-position:{pos} 50%'></div><div class=sh></div><img src={LG} style='position:absolute;left:70px;top:70px;width:190px'>" + (f"<div style='position:absolute;right:180px;top:86px;font:700 30px Arch;opacity:.9'>{n}</div>" if n else '')
def foot(k, t, extra='', glisse=True):
    return f"<div style='position:absolute;left:70px;right:170px;bottom:260px'><div class=k>{k}</div><div class=tt>{t}</div>{extra}" + ("<div style='font:700 40px/1 Arch;margin-top:26px'>Glisse →</div>" if glisse else '') + "</div>"
def slide(s, i, N, tmp):
    k = s['kind']; n = f"{i+1}/{N}"; img = s.get('img', ''); pos = s.get('pos', '50%')
    if k == 'couv_papier':
        rows = ''.join(f"<div class=r><span>{a}</span><b>{b}</b></div>" for a, b in s['rows'][:2]) + '<i></i>' + ''.join(f"<div class=r><span>{a}</span><b>{b}</b></div>" for a, b in s['rows'][2:])
        return bg(img, pos) + f"<div class=n><h1>{s['titre']}</h1><p>Valeurs pour 1 trailer</p><i class=big></i>{rows}<i></i><small>{s.get('mention','')}</small><div class=tx style='background-image:url({A}/paper.png)'></div></div>" + foot(s.get('kicker', 'Fiche produit'), s['gros'])
    if k == 'couv_film':
        pngs = ''
        for j, (txt, step) in enumerate(zip(s['lignes'], (8, 5, 4))):
            out = f"{tmp}/dot{i}_{j}.png"; subprocess.run(['python3', R + '/tools/v7/dots.py', txt, out, str(step), '15'], check=True)
            pngs += f"<img src={out} style='position:absolute;left:72px;top:{(200, 360, 450)[j]}px'>"
        return bg(img, pos) + f"<img src={A}/film.png style='position:absolute;inset:0;width:1080px;height:1350px;opacity:.9'><div style='position:absolute;inset:0;transform:rotate(-2deg);transform-origin:0 0;filter:drop-shadow(0 3px 3px #0008)'>{pngs}</div>" + foot(s.get('kicker', 'Arrivages de la semaine'), s['gros'])
    if k == 'couv_ticket':
        rows = ''.join(f"<div style='font:500 30px/1 Arch;padding:16px 0;border-bottom:3px dashed #000;display:flex;justify-content:space-between'><span>{a}</span><b>{b}</b></div>" for a, b in s['rows'])
        return bg(img, pos) + f"<div style='position:absolute;left:70px;top:200px;width:560px;background:#fff;color:#000;padding:34px 36px;transform:rotate(-3deg);box-shadow:0 26px 46px -6px #000b'><div style='font:900 50px/1 Arch;font-stretch:125%'>PIXEL FRAIS</div><div style='font:600 24px/1 Arch;letter-spacing:3px;margin:12px 0 18px'>TICKET N° {s['num']}</div><div style='border-top:5px solid #000'></div>{rows}<div style='font:900 38px/1 Arch;font-stretch:125%;margin-top:18px;display:flex;justify-content:space-between'><span>TOTAL</span><span>{s['total']}</span></div></div>" + foot(s.get('kicker', 'Ticket de caisse'), s['gros'])
    if k == 'couv_scotch':
        import etiquettes
        return bg(img, pos) + "<div style='position:absolute;inset:0;transform:scale(.85);transform-origin:0 0'>" + etiquettes.scotch(s.get('mention', 'date à confirmer'), top=260).replace(' nosafe', '') + "</div>" + foot(s.get('kicker', 'Annonce floue'), s['gros'])
    if k == 'couv_rayon':
        return bg(img, pos) + f"<div style='position:absolute;left:70px;top:200px;width:620px;background:#fff;color:#000;transform:rotate(-2deg);box-shadow:0 26px 46px -6px #000b'><div style='background:#000;color:#fff;font:800 28px/1 Arch;letter-spacing:4px;padding:16px 26px'>RAYON JEUX VIDÉO</div><div style='padding:22px 26px 26px'><div style='font:900 96px/.95 Arch;font-stretch:125%;letter-spacing:-3px'>{s['mois'].upper()}</div><div style='display:flex;justify-content:space-between;align-items:end;margin-top:16px;border-top:5px solid #000;padding-top:14px'><span style='font:600 28px/1.2 Arch'>{s['nb']} sorties<br>au rayon</span><span style='font:900 80px/1 Arch;font-stretch:125%'>{s['annee']}</span></div></div></div>" + foot(s.get('kicker', 'Le rayon du mois'), s['gros'])
    if k == 'couv_autocollant':
        import etiquettes
        return bg(img, pos) + "<div style='position:absolute;left:0;top:0;width:1080px;height:1920px;transform:scale(.8);transform-origin:0 0'>" + etiquettes.autocollant(s['titre'], s['haut'], s['bas'], 420, 560) + "</div>" + foot(s.get('kicker', 'Tout frais'), s['gros'])
    if k == 'photo':
        badge = f"<div style='display:inline-block;background:#fff;color:#000;font:900 40px/1 Arch;font-stretch:125%;letter-spacing:2px;padding:14px 22px;margin-bottom:28px'>{s['badge']}</div>" if s.get('badge') else ''
        return bg(img, pos, n) + f"<div style='position:absolute;left:70px;right:170px;bottom:260px'>{badge}<div class=k>{s.get('kicker','')}</div><div class=tt style='font-size:{100 if len(s['titre'])<13 else 80}px'>{s['titre']}</div>" + (f"<div class=p>{s['texte']}</div>" if s.get('texte') else '') + (f"<div class=ft>{s['pied']}</div>" if s.get('pied') else '') + "</div>"
    if k == 'ticket':
        rows = ''.join(f"<div style='display:flex;justify-content:space-between;font:500 36px/1 Arch;padding:20px 0;border-bottom:3px dashed #000'><span>{a}</span><b style='font-weight:800'>{b}</b></div>" for a, b in s['rows'])
        return base + f"<div class=bg style='background-image:url({os.path.abspath(img)});filter:blur(18px) brightness(.5)'></div><img src={LG} style='position:absolute;left:70px;top:70px;width:190px'><div style='position:absolute;left:70px;right:190px;top:190px;background:#fff;color:#000;padding:46px 46px 38px;box-shadow:0 20px 50px #000a'><div style='font:900 60px/1 Arch;font-stretch:125%;letter-spacing:-2px'>PIXEL FRAIS</div><div style='font:600 26px/1 Arch;letter-spacing:3px;margin:14px 0 24px'>TICKET N° {s['num']} · {s['date']}</div><div style='border-top:6px solid #000'></div>{rows}<div style='display:flex;justify-content:space-between;font:900 46px/1 Arch;font-stretch:125%;margin-top:28px'><span>TOTAL</span><span>{s['total']}</span></div><div style='font:600 26px/1.3 Arch;margin-top:22px'>Merci de votre visite.<br>Le gaming vient de sortir.</div></div>"
    if k == 'calendrier':
        cl = ''.join(f"<div style='display:flex;align-items:baseline;gap:34px;padding:24px 0;border-bottom:3px solid #000'><span style='font:900 84px/1 Arch;font-stretch:125%;width:140px'>{d}</span><span><div style='font:800 46px/1 Arch;font-stretch:115%'>{t}</div><div style='font:500 28px/1 Arch;margin-top:10px'>{p}</div></span></div>" for d, t, p in s['rows'][:6])
        return base + f"<div style='position:absolute;inset:0;background:#fff;color:#000;padding:110px 190px 0 70px'><div style='font:800 34px/1 Arch;letter-spacing:3px'>{s['mois'].upper()}</div><div style='font:900 104px/.95 Arch;font-stretch:125%;letter-spacing:-3px;margin:18px 0 26px'>AU RAYON</div><div style='border-top:10px solid #000'></div>{cl}</div>"
    if k == 'fin':
        return base + f"<div style='position:absolute;inset:0;background:#fff;color:#000;padding:150px 190px 0 70px'><div style='font:900 130px/.95 Arch;font-stretch:125%;letter-spacing:-4px;text-transform:uppercase'>{s['question']}</div><div style='font:400 44px/1.3 Arch;margin-top:40px'>Dis-le en commentaire.</div><img src={LGN} style='position:absolute;left:70px;bottom:270px;width:420px'></div>"
    raise SystemExit('kind inconnu : ' + k)
if __name__ == '__main__':
    spec = json.load(open(sys.argv[1])); out = os.path.abspath(sys.argv[2]); os.makedirs(out, exist_ok=True)
    from playwright.sync_api import sync_playwright
    S = spec['slides']
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
        for i, s in enumerate(S):
            h = f"{out}/{i+1:02d}.html"; open(h, 'w').write(slide(s, i, len(S), out))
            pg.goto('file://' + h); pg.wait_for_timeout(700); pg.screenshot(path=f"{out}/{i+1:02d}.png"); os.remove(h)
        b.close()
    print(len(S), 'images')
