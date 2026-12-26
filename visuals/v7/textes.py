import re
from playwright.sync_api import sync_playwright
t=open('tex.py').read(); ns={}
exec("import numpy as np, cv2, subprocess\nfrom PIL import Image,ImageDraw,ImageFont\nr=np.random.default_rng(5)\n"+t[t.index('def dots'):t.index("dots('A CONSOMMER'")],ns)
ns['dots']("IL A DIT QU'IL",'e1.png',6,14); ns['dots']('SE GARAIT','e2.png',6,14); ns['dots']('2 MINUTES','e3.png',10,15)
base=open('u1.html').read()
G='<div style="position:absolute;inset:0;background:linear-gradient(#0000 50%,#0006 72%,#0007)"></div>'
sh='text-shadow:0 2px 18px #0009'
fit=lambda ls,w,css:f'<div class=fit data-w={w} style="position:absolute;left:58px;{css}">'+''.join(f'<div style="display:block;white-space:nowrap;width:max-content">{l}</div>' for l in ls)+'</div>'
O=[
('Deux graisses','fin pour l’histoire, gras pour la chute',G+f'<div class=t style="left:58px;bottom:430px;color:#fff;font:300 86px/1.04 \'Inter Display\';letter-spacing:-3.5px;{sh}">Il a dit<br>qu’il se garait<br><span style="font-weight:900;letter-spacing:-5px">deux minutes.</span></div>'),
('Bloc calé','chaque ligne remplit la même largeur',G+fit(['Il a dit qu’il','se garait deux','minutes.'],600,"bottom:430px;color:#fff;font-family:'Inter Display';font-weight:900;letter-spacing:-.05em;line-height:.88;"+sh)),
('Mot géant','un ou deux mots à la fois, en rythme avec la voix',G+f'<div class=t style="left:62px;bottom:905px;color:#fff;font:600 44px/1 \'Inter Display\';letter-spacing:-1px;{sh}">Il a dit qu’il se garait</div><div class=t style="left:52px;bottom:425px;color:#fff;font:400 262px/.9 Anton;letter-spacing:-5px;text-transform:uppercase;{sh}">deux<br>minutes</div>'),
('Encre à points','la même impression que la date du blister',G+'<img class=t src=e1.png style="left:60px;top:1130px"><img class=t src=e2.png style="left:60px;top:1222px"><img class=t src=e3.png style="left:60px;top:1318px">'),
('Mention d’emballage','petit, précis, comme au dos d’une boîte',G+f'<div class=t style="left:60px;bottom:440px;width:560px;color:#fff;border-top:9px solid #fff;padding-top:18px"><div style="font:700 26px/1 \'Inter Display\';padding-bottom:20px;display:flex;justify-content:space-between"><span>Mode d’emploi</span><span>1/3</span></div><div style="border-top:2px solid #fff;padding-top:20px;font:600 54px/1.1 \'Inter Display\';letter-spacing:-1.8px">Il a dit qu’il se<br>garait deux minutes.</div></div>'),
('Texte sur étiquette','noir sur papier blanc, une seule grande pose','<div class=t style="left:0;bottom:430px;background:#fff;color:#000;padding:30px 46px 34px 60px;font:900 84px/.98 \'Inter Display\';letter-spacing:-4.5px;box-shadow:0 20px 40px -8px #000b"><span style="font-weight:500">Il a dit qu’il<br>se garait</span><br>deux minutes.<div class=tx style="background-image:url(paper.png)"></div></div>'),
]
JS='<script>document.querySelectorAll(".fit").forEach(f=>[...f.children].forEach(l=>{l.style.fontSize="100px";l.style.fontSize=100*f.dataset.w/l.getBoundingClientRect().width+"px"}))</script>'
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport=dict(width=1080,height=1920)); cells=''
    for i,(a,b,h) in enumerate(O,1):
        k=base.index('<div class=n>'); open(f't{i}.html','w').write(base[:k]+h+base[k:]+JS); pg.goto(f'file:///home/claude/v7/t{i}.html'); pg.wait_for_timeout(300); pg.screenshot(path=f't{i}.png')
        cells+=f'<div><img src=t{i}.png><b>{i}. {a}</b><p>{b}</p></div>'
    open('tb.html','w').write('<meta charset=utf8><style>*{margin:0;box-sizing:border-box}body{width:1500px;background:#ececea;font-family:Inter Display;padding:44px;display:grid;grid-template-columns:1fr 1fr;gap:56px 44px}img{width:100%;display:block;border-radius:30px}b{font-weight:900;font-size:44px;letter-spacing:-1px;display:block;padding-top:20px}p{font-weight:500;font-size:31px}</style>'+cells)
    pg.set_viewport_size(dict(width=1500,height=800)); pg.goto('file:///home/claude/v7/tb.html'); pg.wait_for_timeout(300); pg.screenshot(path='habillage_texte.png',full_page=True); br.close()
from PIL import Image
c=Image.new('RGB',(1800,2140))
for i in range(6): c.paste(Image.open(f't{i+1}.png').convert('RGB').resize((595,1058)),((i%3)*602,(i//3)*1070))
c.save('chk.png')
