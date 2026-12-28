F="@font-face{font-family:Arch;src:url(/home/claude/piv-videos/brand/fonts/archivo-latin-wdth-normal.woff2);font-weight:100 900;font-stretch:62% 125%}"
LG="/home/claude/piv-videos/brand/pf_blanc.png"; LGN="/home/claude/piv-videos/brand/pixelfrais_logo_noir.png"
base=f"<meta charset=utf8><style>{F}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:Arch;color:#fff}}.bg{{position:absolute;inset:0;background-size:cover}}.sh{{position:absolute;inset:0;background:linear-gradient(#0006 0,#0000 22%,#0000 40%,#000c 72%,#000e)}}.t{{position:absolute;left:70px;right:70px}}</style>"
S=[ # (img, pos, kicker, titre, phrase, pied)
 ('m1','45%','','Les jeux qui débarquent début 2027','',''),
 ('u1','40%','28 janvier 2027','Until Dawn 2',"Des chasseurs de fantômes sur une île abandonnée depuis des décennies.",'PS5'),
 ('m2','55%','4 février 2027','Metro 2039',"Retour dans le métro de Moscou, après l'apocalypse nucléaire.",'PS5 · Xbox · PC'),
 ('t1','50%','12 février 2027','Tomb Raider',"Le tout premier Tomb Raider, celui de 1996, refait à neuf.",'PS5 · Xbox · Switch 2 · PC'),
 ('w1','38%','Le saviez-vous ?','Lady Gaga est dans The Witcher 4',"Elle joue la gouverneure de Cintra. Sortie prévue en 2028.",'PS5 · Xbox · PC'),
]
def A(i,img,pos,k,t,p,f):
    big=96 if i==0 else (120 if len(t)<14 else 92)
    h=base+f"<div class=bg style='background-image:url({img}.png);background-position:{pos} 50%'></div><div class=sh></div>"
    h+=f"<img src={LG} style='position:absolute;left:70px;top:70px;width:190px'><div style='position:absolute;right:70px;top:86px;font:700 30px Arch;opacity:.9'>{i+1}/6</div>"
    h+="<div class=t style='bottom:110px'>"
    if k: h+=f"<div style='font:800 34px/1 Arch;font-stretch:115%;letter-spacing:3px;text-transform:uppercase;margin-bottom:22px'>{k}</div>"
    h+=f"<div style='font:900 {big}px/.95 Arch;font-stretch:125%;letter-spacing:-3px;text-transform:uppercase'>{t}</div>"
    if p: h+=f"<div style='font:400 44px/1.25 Arch;margin-top:28px;max-width:900px'>{p}</div>"
    if f: h+=f"<div style='font:800 30px/1 Arch;font-stretch:115%;letter-spacing:2px;margin-top:30px;text-transform:uppercase;border-top:4px solid #fff;padding-top:18px;display:inline-block'>{f}</div>"
    if i==0: h+="<div style='font:700 44px/1 Arch;margin-top:34px'>Glisse →</div>"
    return h+"</div>"
def B(i,img,pos,k,t,p,f):
    big=84 if i==0 else (96 if len(t)<14 else 72)
    h=base+f"<div class=bg style='background-image:url({img}.png);background-position:{pos} 50%'></div><div style='position:absolute;inset:0;background:linear-gradient(#0005,#0000 25%)'></div>"
    h+=f"<img src={LG} style='position:absolute;left:70px;top:70px;width:190px'>"
    h+=f"<div style='position:absolute;left:60px;right:160px;bottom:110px;background:#fff;color:#000;padding:36px 40px 32px;box-shadow:0 20px 50px #0009'>"
    h+=f"<div style='display:flex;justify-content:space-between;font:800 26px/1 Arch;letter-spacing:2px;text-transform:uppercase;border-bottom:6px solid #000;padding-bottom:16px;margin-bottom:22px'><span>{k or 'Rayon gaming'}</span><span>N° {i+1:03d}</span></div>"
    h+=f"<div style='font:900 {big}px/.95 Arch;font-stretch:125%;letter-spacing:-3px;text-transform:uppercase'>{t}</div>"
    if p: h+=f"<div style='font:400 38px/1.25 Arch;margin-top:22px'>{p}</div>"
    if f: h+=f"<div style='font:800 26px/1 Arch;letter-spacing:2px;margin-top:24px;text-transform:uppercase;border-top:3px solid #000;padding-top:16px'>{f}</div>"
    if i==0: h+="<div style='font:700 36px/1 Arch;margin-top:26px'>Glisse →</div>"
    return h+"</div>"
end=base+f"<div style='position:absolute;inset:0;background:#fff;color:#000;padding:150px 70px'><div style='font:900 150px/.95 Arch;font-stretch:125%;letter-spacing:-4px'>TU PRENDS<br>LEQUEL ?</div><div style='font:400 46px/1.3 Arch;margin-top:40px'>Dis-le en commentaire.</div><img src={LGN} style='position:absolute;left:70px;bottom:110px;width:460px'></div>"
for st,fn in (('A',A),('B',B)):
    for i,s in enumerate(S): open(f'{st}{i}.html','w').write(fn(i,*s))
open('E.html','w').write(end)
