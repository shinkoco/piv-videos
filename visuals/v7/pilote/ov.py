import json,re,os,shutil,subprocess
from playwright.sync_api import sync_playwright
D=json.load(open('t.json')); base=open('/home/claude/v7/u1.html').read(); css=base[:base.index('<img class=v')].replace('background:#000;font','background:#0000;font'); label=base[base.index('<div class=n>'):].replace('1 trailer (30 s)','1 après-midi').replace('<div class=n>','<div class=n id=lab>')
sh='text-shadow:0 2px 18px #0009'; X='<div class=tx style="background-image:url(paper.png)"></div>'
big=lambda k,small,ls,s:f'<div id={k}><div class=t style="left:62px;bottom:{425+s*.9*len(ls)+(112 if k=='B' else 16):.0f}px;color:#fff;font:600 50px/1 \'Inter Display\';letter-spacing:-1.2px;{sh}">{small}</div><div class=t style="left:52px;bottom:425px;color:#fff;font:400 {s}px/.9 Anton;letter-spacing:-5px;text-transform:uppercase;{sh}">'+''.join(f'<div class=w style="transform-origin:0 60%">{l}</div>' for l in ls)+'</div></div>'
sub=lambda k,a,b:f'<div id={k} class=t style="left:58px;bottom:430px;color:#fff;font:300 70px/1.08 \'Inter Display\';letter-spacing:-2.6px;{sh}">{a}<b style="display:block;font-weight:900;letter-spacing:-3.6px">{b}</b></div>'
row=lambda a,b,k:f'<div id={k} style="display:flex;justify-content:space-between;font:500 46px/1 \'Inter Display\';padding:22px 0;border-bottom:3px solid #000"><span>{a}</span><b style="font-weight:900">{b}</b></div>'
mini=f'<div id=mini style="position:absolute;left:60px;top:146px;background:#fff;color:#000;padding:16px 22px 18px;display:flex;align-items:center;gap:22px;box-shadow:0 14px 26px -6px #000a"><b style="font:900 54px/1 \'Inter Display\';letter-spacing:-2.5px">GTA 6</b><span style="font:600 25px/1.2 \'Inter Display\';border-left:4px solid #000;padding-left:20px">19 nov. 2026<br>PS5, Xbox</span>{X}</div>'
end=f'<div id=end style="position:absolute;left:0;right:0;top:640px;height:1330px;background:#fff;color:#000;padding:54px 60px;box-shadow:0 -20px 50px #000a"><div style="font:400 236px/.92 Anton;letter-spacing:-5px;margin-left:-6px"><div id=e1>T’Y JOUES</div><div id=e2>OU PAS ?</div></div><div style="height:22px;width:860px;background:#000;margin:38px 0 4px"></div><div style="width:860px">{row("Déjà en rayon","PS5, Xbox","r1")}{row("La prochaine fois","Fable","r2")}</div>{X}</div>'
body='<div id=g style="position:absolute;inset:0;background:linear-gradient(#0000 50%,#0006 72%,#0007)"></div>'+label+mini+big('A','Il s’est garé',['deux','minutes'],262)+sub('s1','Il s’est fait','arrêter.')+sub('s2','Donc il a volé','un avion de chasse.')+sub('s3','','Logique.')+sub('s4','Puis il l’a','perdu.')+big('B','Petit détail : il se pose',['où ?'],400)+end
js='''const D=%s,$=i=>document.getElementById(i),c=D.cut,cl=x=>Math.max(0,Math.min(1,x)),eo=x=>1-Math.pow(1-cl(x),4);
const show=(e,v)=>e.style.visibility=v?'visible':'hidden';
function pop(e,t,t0,big){const p=cl((t-t0)/.13);show(e,t>=t0-.001);e.style.transform=`scale(${(1+big*Math.pow(1-p,3)).toFixed(3)})`}
window.R=t=>{const L=$('lab'),out=c[1]-.2;const p=eo(t/.16);show(L,t<c[1]);const q=Math.pow(cl((t-out)/.2),2.2);L.style.transform=`translate(${-760*q}px,${-60*q}px) rotate(${(-2.5-3*(1-p)-9*q).toFixed(2)}deg) scale(${(1+.10*(1-p)).toFixed(3)})`;
const m=$('mini'),mi=eo((t-c[1])/.28);show(m,t>=c[1]&&t<c[6]+.1);m.style.transform=`translateX(${(-560*(1-mi)).toFixed(1)}px)`;
show($('A'),t<c[1]);let w=$('A').querySelectorAll('.w');if(t<c[1]){pop(w[0],t,D.G0,.16);pop(w[1],t,D.G0+.2,.16)}else w.forEach(x=>show(x,0));
['s1','s2','s3','s4'].forEach((k,i)=>{const a=D.T[i+1][0],z=c[i+2];show($(k),t>=a-.03&&t<z);const b=$(k).querySelector('b');show(b,t<z&&t>=a+(D.T[i+1][1]-a)*[.42,.42,0,.4][i]-.02)});
show($('B'),t>=D.T[5][0]-.02&&t<c[6]+.12);let x=$('B').querySelector('.w');if(t<c[6]+.12)pop(x,t,D.G5,.22);else show(x,0);
const E=$('end'),en=eo((t-c[6])/.24);show(E,t>=c[6]);E.style.transform=`translateY(${(1300*(1-en)).toFixed(1)}px)`;show($('g'),1);
const q0=D.T[6][0]+(D.T[6][1]-D.T[6][0])*.42;[['e1',q0],['e2',q0+.5]].forEach(([k,a])=>show($(k),t>=a));[['r1',D.T[6][0]+.05],['r2',D.T[6][1]+.25]].forEach(([k,a])=>show($(k),t>=a));
return document.body.innerHTML.length+[...document.querySelectorAll('[style]')].map(e=>e.style.transform+e.style.visibility).join('|')}'''%json.dumps(D)
open('ov.html','w').write(css+body+f'<script>{js}</script>')
N=round(D['END']*30); shutil.rmtree('f',ignore_errors=True); os.mkdir('f'); last=None; k=0
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport=dict(width=1080,height=1920)); g.goto('file:///home/claude/pil/ov.html'); g.wait_for_timeout(500)
    for i in range(N):
        s=g.evaluate(f'R({i/30})')
        if s!=last: g.screenshot(path=f'f/{i:04d}.png',omit_background=True); k+=1; prev=i; last=s
        else: os.symlink(f'{prev:04d}.png',f'f/{i:04d}.png')
    b.close()
print(N,k)
subprocess.run('ffmpeg -v error -y -i bg.mp4 -framerate 30 -i f/%04d.png -i a.wav -filter_complex "[0:v][1:v]overlay=format=auto:shortest=1,format=yuv420p[v]" -map "[v]" -map 2:a -c:v libx264 -crf 18 -preset veryfast -c:a aac -b:a 192k -af loudnorm=I=-14:TP=-1.5 -ar 48000 -shortest -movflags +faststart pilote_gta6.mp4',shell=True,check=True)
