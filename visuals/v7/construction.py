import re
from playwright.sync_api import sync_playwright
base=open('u1.html').read(); k=base.index('<img class=v'); css=base[:k]; label=base[base.index('<div class=n>'):]
G='<div style="position:absolute;inset:0;background:linear-gradient(#0000 50%,#0006 72%,#0007)"></div>'
sh='text-shadow:0 2px 18px #0009'; T='<div class=tx style="background-image:url(paper.png)"></div>'
v=lambda f:f'<img class=v src={f}.png>'
giant=lambda a,b,s=262:f'<div class=t style="left:62px;bottom:{425+s*.9*b.count("<br>")+s*.9+16:.0f}px;color:#fff;font:600 46px/1 \'Inter Display\';letter-spacing:-1px;{sh}">{a}</div><div class=t style="left:52px;bottom:425px;color:#fff;font:400 {s}px/.9 Anton;letter-spacing:-5px;text-transform:uppercase;{sh}">{b}</div>'
logo=lambda c,s=1:f'<span style="display:inline-block;border:{3*s}px dashed {c};color:{c};font:700 {26*s}px/1 \'Inter Display\';padding:{12*s}px {20*s}px;border-radius:6px;white-space:nowrap">logo</span>'
mini=f'<div style="position:absolute;left:60px;top:146px;background:#fff;color:#000;padding:16px 22px 18px;display:flex;align-items:center;gap:22px;box-shadow:0 14px 26px -6px #000a"><b style="font:900 54px/1 \'Inter Display\';letter-spacing:-2.5px">GTA 6</b><span style="font:600 25px/1.2 \'Inter Display\';border-left:4px solid #000;padding-left:20px">19 nov. 2026<br>PS5, Xbox</span>{T}</div><div style="position:absolute;right:60px;top:160px">{logo("#fff")}</div>'
row=lambda a,b:f'<div style="display:flex;justify-content:space-between;font:500 46px/1 \'Inter Display\';padding:22px 0;border-bottom:3px solid #000"><span>{a}</span><b style="font-weight:900">{b}</b></div>'
end=f'<div style="position:absolute;left:0;right:0;top:640px;bottom:0;background:#fff;color:#000;padding:54px 60px;box-shadow:0 -20px 50px #000a"><div style="font:400 236px/.92 Anton;letter-spacing:-5px;margin-left:-6px">T’Y JOUES<br>OU PAS ?</div><div style="height:22px;width:860px;background:#000;margin:38px 0 4px"></div><div style="width:860px">{row("La prochaine fois","Fable")}{row("Sortie","23 février 2027")}</div><div style="margin-top:34px">{logo("#000",1.3)}</div>{T}</div>'
F=[('1. L’accroche','0 à 3 s',v('f1')+G+label+giant('Il a dit qu’il se garait','deux<br>minutes')),
('2. La vidéo respire','le cœur de la vidéo',v('f6')+G+mini+f'<div class=t style="left:58px;bottom:430px;color:#fff;font:300 66px/1.08 \'Inter Display\';letter-spacing:-2.4px;{sh}">Son avion décolle<br><span style="font-weight:900;letter-spacing:-3.4px">dans dix minutes.</span></div>'),
('3. La chute','juste avant la fin',v('f2')+G+mini+giant('Petit détail : il atterrit','où ?',360)),
('4. L’écran de fin','2 s, la vidéo tourne encore au-dessus',v('f3')+end)]
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport=dict(width=1080,height=1920)); c=''
    for i,(a,b,h) in enumerate(F,1):
        open(f's{i}.html','w').write(css+h); pg.goto(f'file:///home/claude/v7/s{i}.html'); pg.wait_for_timeout(300); pg.screenshot(path=f's{i}.png'); c+=f'<div><img src=s{i}.png><b>{a}</b><p>{b}</p></div>'
    open('sb.html','w').write('<meta charset=utf8><style>*{margin:0;box-sizing:border-box}body{width:1500px;background:#ececea;font-family:Inter Display;padding:44px;display:grid;grid-template-columns:1fr 1fr;gap:56px 44px}img{width:100%;display:block;border-radius:30px}b{font-weight:900;font-size:44px;letter-spacing:-1px;display:block;padding-top:20px}p{font-weight:500;font-size:31px}</style>'+c)
    pg.set_viewport_size(dict(width=1500,height=800)); pg.goto('file:///home/claude/v7/sb.html'); pg.wait_for_timeout(300); pg.screenshot(path='construction_video.png',full_page=True); br.close()
from PIL import Image
im=Image.open('construction_video.png'); im.resize((im.width*2//3,im.height*2//3)).save('chk.png')
