import re
from playwright.sync_api import sync_playwright
R='#ff3a1b'
# ---------- logos ----------
LOGO_CSS='''.lg{position:relative;display:inline-block;font-family:'Inter Display';font-weight:900;line-height:1;white-space:nowrap}
.db{background:#ff3a1b;color:#fff;padding:.30em .24em .14em .2em;font-size:var(--s);letter-spacing:-.022em;border-radius:.05em}
.db svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}'''
def deballe(s,txt='DEBALLE'):
    return f'<div class="lg db" style="--s:{s}px" data-s="{s}">'+''.join(f'<span class=c>{c}</span>' for c in txt)+'</div>'
# la languette d'ouverture fait l'accent du É
JS='''document.querySelectorAll('.db').forEach(b=>{const s=+b.dataset.s,cs=[...b.querySelectorAll('.c')],e=cs.find(c=>c.textContent=='E');const w=b.offsetWidth,h=b.offsetHeight,x=e.offsetLeft+e.offsetWidth*.26,y0=.09*s,y1=.27*s;let j='',n=Math.round((w-x)/(.09*s));
const J=(y,rev)=>{let p=[];for(let i=0;i<=n;i++)p.push([(x+(w-x)*i/n).toFixed(1),(y+(i%2?1:-1)*.012*s).toFixed(1)]);if(rev)p.reverse();return p.map(q=>q.join(',')).join(' ')};
const dash=(y)=>`<line x1=0 y1=${y} x2=${x} y2=${y} stroke="#fff" stroke-width=${.016*s} stroke-dasharray="${.05*s} ${.035*s}"/>`;
const tx=x+.40*s,ty=-.17*s;
b.insertAdjacentHTML('beforeend',`<svg><defs><linearGradient id=t${s} x1=0 y1=1 x2=1 y2=0><stop offset=0 stop-color="#b9b9b9"/><stop offset=.22 stop-color="#fff"/><stop offset=.8 stop-color="#fff"/><stop offset=1 stop-color="#d9d9d9"/></linearGradient></defs><polygon points="${J(y0)} ${J(y1,1)}" fill="#a81602"/>${dash(y0)}${dash(y1)}<path d="M${x} ${y1} L${x} ${y0} Q${x+.10*s} ${y0-.02*s} ${tx-.05*s} ${ty} L${tx+.10*s} ${ty+.12*s} Q${x+.20*s} ${y1-.02*s} ${x} ${y1}Z" fill="url(#t${s})" style="filter:drop-shadow(${.02*s}px ${.03*s}px ${.02*s}px #5a0a0099)"/></svg>`)})'''
hole=lambda w,c:f'<svg width={w} viewBox="0 0 120 40"><path d="M12 14 H42 A18 18 0 0 1 78 14 H108 A7 7 0 0 1 108 28 H78 A18 18 0 0 1 42 28 H12 A7 7 0 0 1 12 14Z" fill="{c}"/></svg>'
blister=f'''<div class="lg bl">{hole(150,"#ececea")}<div class=a1>SOUS</div><div class=a2>BLISTER<i></i></div></div>'''
ouv='<div class="lg ou"><div class=o1>OUVERTURE</div><div class=o2>FACILE<em></em></div></div>'
css=LOGO_CSS+f'''*{{margin:0;box-sizing:border-box}}body{{width:1500px;background:#ececea;font-family:'Inter Display'}}.row{{height:560px;display:grid;grid-template-columns:1fr 330px;align-items:center;padding:0 80px;border-bottom:3px solid #d6d6d2;position:relative}}.row>b{{position:absolute;left:80px;top:34px;font-size:32px;font-weight:700}}.av{{width:300px;height:300px;border-radius:50%;overflow:hidden;display:grid;place-items:center;position:relative}}
.bl{{background:#111;color:#fff;border-radius:34px;padding:26px 44px 40px;font-size:146px;letter-spacing:-4px}}.bl>svg{{display:block;margin-bottom:12px}}.a1{{font-size:84px;letter-spacing:-4px;padding-left:4px;margin-bottom:22px}}.a2{{position:relative;padding:20px 34px 24px 26px;margin-left:-14px;border-radius:44px;background:{R};box-shadow:inset 0 0 0 5px #fff8,inset 0 -22px 34px #7a100066,inset 0 24px 30px #fff6,0 14px 20px #0009}}.a2 i{{position:absolute;left:34px;right:120px;top:12px;height:22px;border-radius:20px;background:linear-gradient(90deg,#fffd,#fff3)}}
.ou{{color:#fff;font-size:134px;letter-spacing:-4px}}.o1,.o2{{background:#111;padding:26px 40px 24px 34px;position:relative}}.o1{{border-bottom:7px dashed #ececea}}.o2{{display:inline-block;background:{R};transform:rotate(4deg) translate(6px,16px);transform-origin:0 0}}'''
row=lambda n,l,a:f'<div class=row><b>{n}</b><div style="padding-top:44px">{l}</div>{a}</div>'
logos=f'''<meta charset=utf8><style>{css}</style>'''+row('A',deballe(192),f'<div class=av style="background:{R}"><div style="margin:44px 0 0 -6px">{deballe(176,"E")}</div></div>')+row('B',blister,f'<div class=av style="background:{R}"><div class="lg" style="background:#111;color:#fff;border-radius:26px;padding:20px 26px 26px;font-size:104px;letter-spacing:-4px">{hole(110,R)}<br>SB</div></div>')+row('C',ouv,f'<div class=av style="background:#111"><div style="width:300px;height:130px;background:{R};position:absolute;bottom:0;transform:rotate(5deg) scale(1.15)"></div><div style="position:absolute;left:0;right:0;top:146px;border-top:9px dashed #fff"></div><svg style="position:absolute;left:34px;top:112px" width=76 height=76><path d="M0 0 L76 38 L0 76Z" fill="#fff"/></svg></div>')+f'<script>{JS}</script>'
open('logos.html','w').write(logos)
# ---------- packagings habillés ----------
def strip(t,red=0):
    n=9; L=[f"{0 if i%2 else 7}px {i*100/n:.1f}%" for i in range(n+1)]; Rr=[f"calc(100% - {0 if i%2 else 7}px) {i*100/n:.1f}%" for i in range(n,-1,-1)]
    return f'<span class="st {"rd" if red else ""}" style="clip-path:polygon({",".join(L+Rr)})">{t}</span>'
SUB={'1':[[('Il a dit qu’il se garait',0)],[('deux minutes.',1)]],'2':[[('Il a sauté sans',0)],[('vérifier le sac.',1)]],'3':[[('Plus que',0),('59 jours',1)],[('à tenir sans spoiler.',0)]],'4':[[('4 jeux en 3 mois,',0)],[('0 nuit complète.',1)]],'5':[[('On te le donne',0)],[('sans garantie.',1)]]}
SUBCSS='''.sb{position:absolute;left:56px;top:1262px;filter:drop-shadow(0 3px 2px #0007) drop-shadow(0 12px 14px #0007)}.sb div{display:flex;margin-bottom:8px}.sb div:nth-child(1){transform:rotate(-1.2deg)}.sb div:nth-child(2){transform:rotate(.7deg)}.st{background:#fff;color:#111;font:800 62px/1 'Inter Display';letter-spacing:-2.5px;padding:15px 26px 19px;white-space:nowrap}.st.rd{background:#ff3a1b;color:#fff}'''
src={k:open(f'u{k}.html').read() for k in '12345'}
def ins(h,extra): return h.replace('</style>',LOGO_CSS+SUBCSS+'</style>',1)+extra+f'<script>{JS}</script>'
src['1']=src['1'].replace('<h1>',f'<div style="margin:-2px 0 16px">{deballe(46)}</div><h1>').replace('top:150px;width:530px','top:136px;width:530px')
src['4']=src['4'].replace('<h2>',f'<div style="margin-bottom:22px">{deballe(50)}</div><h2>').replace('padding:160px 34px 44px','padding:150px 34px 44px')
src['5']=src['5'].replace('<span>rumeur non confirmée</span>',f'<span>rumeur non confirmée</span><span style="font-weight:900">DÉBALLE</span>')
extra={'1':'','4':'','2':f'<div class=t style="left:700px;top:150px">{deballe(62)}</div>','3':f'<div class=t style="left:74px;top:745px;transform:none;filter:none">{deballe(56)}</div>','5':f'<div class=t style="left:60px;top:590px">{deballe(62)}</div>'}
names={'1':('L’étiquette','l’info d’un trailer'),'2':('L’autocollant','la nouveauté toute fraîche'),'3':('Le blister','le compte à rebours'),'4':('Le ticket','les prochaines sorties'),'5':('Le colis fragile','la rumeur')}
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport=dict(width=1500,height=800))
    pg.goto('file:///home/claude/v7/logos.html'); pg.wait_for_timeout(300); pg.screenshot(path='noms_logos.png',full_page=True)
    pg.set_viewport_size(dict(width=1080,height=1920))
    for k in '12345':
        sb='<div class=sb>'+''.join('<div>'+''.join(strip(*x) for x in l)+'</div>' for l in SUB[k])+'</div>'
        open(f'p{k}.html','w').write(ins(src[k],extra[k]+sb)); pg.goto(f'file:///home/claude/v7/p{k}.html'); pg.wait_for_timeout(300); pg.screenshot(path=f'p{k}.png')
    open('pb.html','w').write('<meta charset=utf8><style>'+LOGO_CSS+'*{margin:0;box-sizing:border-box}body{width:1500px;background:#ececea;font-family:Inter Display;padding:44px;display:grid;grid-template-columns:1fr 1fr;gap:56px 44px}img{width:100%;display:block;border-radius:30px}b{font-weight:900;font-size:44px;letter-spacing:-1px;display:block;padding-top:20px}p{font-weight:500;font-size:32px}</style>'+f'<div style="align-self:end;padding-bottom:20px">{deballe(130)}<p style="font-size:46px;line-height:1.25;padding-top:44px;font-weight:700;letter-spacing:-1px">Les trailers,<br>à peine ouverts.</p></div>'+''.join(f'<div><img src=p{n}.png><b>{a}</b><p>{c}</p></div>' for n,(a,c) in names.items())+f'<script>{JS}</script>')
    pg.set_viewport_size(dict(width=1500,height=800)); pg.goto('file:///home/claude/v7/pb.html'); pg.wait_for_timeout(300); pg.screenshot(path='univers_packaging.png',full_page=True); br.close()
