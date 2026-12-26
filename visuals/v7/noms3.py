from playwright.sync_api import sync_playwright
import re,math
def heart(x,y,p,c,ink,rot=0):
    g=["0110110","1111111","1111111","0111110","0011100","0001000"]
    cells=lambda col,e:''.join(f'<rect x="{i*p-e}" y="{j*p-e}" width="{p+2*e}" height="{p+2*e}" fill="{col}"/>' for j,r in enumerate(g) for i,v in enumerate(r) if v=='1')
    return f'<g transform="translate({x},{y}) rotate({rot})">{cells(ink,p*.55)}{cells(c,.4)}<rect x="{p}" y="{p}" width="{p}" height="{p}" fill="#fff"/></g>'
def ball(x,y,r,c,ink,t='',tc='#fff'):
    return f'<g transform="translate({x},{y})"><circle r="{r}" fill="{c}" stroke="{ink}" stroke-width="13"/><path d="M{-r*.55} {-r*.3} A{r*.64} {r*.64} 0 0 1 {-r*.05} {-r*.63}" stroke="#fff" stroke-width="{r*.13}" fill="none" stroke-linecap="round" opacity=".85"/>'+(f'<text y="{r*.38}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="{r*1.08}" fill="{tc}">{t}</text>' if t else '')+'</g>'
def dpad(x,y,s,c,ink,rot=0):
    a=s*.34; d=f'M{-a} {-s} H{a} V{-a} H{s} V{a} H{a} V{s} H{-a} V{a} H{-s} V{-a} H{-a}Z'
    return f'<g transform="translate({x},{y}) rotate({rot})"><path d="{d}" fill="{c}" stroke="{ink}" stroke-width="14" stroke-linejoin="round"/><circle r="{s*.17}" fill="{ink}" opacity=".25"/></g>'
def pad(x,y,k,c,ink,rot=0,c2='#fff',face=False):
    d='M-78 -58 C-40 -66 40 -66 78 -58 C126 -50 150 34 144 74 C140 104 106 108 88 82 C74 62 62 50 40 50 H-40 C-62 50 -74 62 -88 82 C-106 108 -140 104 -144 74 C-150 34 -126 -50 -78 -58Z'
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({k})"><path d="{d}" fill="{c}" stroke="{ink}" stroke-width="{13/k}" stroke-linejoin="round"/><path d="M-84 -34 h16 v16 h16 v16 h-16 v16 h-16 v-16 h-16 v-16 h16Z" fill="{ink}"/><circle cx="58" cy="-10" r="11" fill="{ink}"/><circle cx="90" cy="-10" r="11" fill="{ink}"/><circle cx="74" cy="-27" r="11" fill="{ink}"/><circle cx="74" cy="7" r="11" fill="{ink}"/></g>'
def stick(x,y,k,c,ink,rot=0):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({k})"><path d="M0 0 V110" stroke="{ink}" stroke-width="42" stroke-linecap="round"/><path d="M0 0 V110" stroke="#e8e6ff" stroke-width="17"/><circle r="50" fill="{c}" stroke="{ink}" stroke-width="{13/k}"/><path d="M-27 -14 A31 31 0 0 1 -3 -31" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round"/></g>'
# A. GAMELLE
def gamelle(w):
    I='#1c0b52'
    top=ball(190,262,60,'#ff5fb0',I)+ball(720,258,64,'#38d6ff',I)+dpad(300,190,62,'#ffffff',I,-14)+stick(610,120,1.0,'#ff5fb0',I,16)+ball(530,238,62,'#c9ff3d',I)+pad(445,146,.98,'#ff8a3d',I,-9)+ball(300,252,50,'#38d6ff',I,'B',I)+ball(640,246,56,'#ffffff',I,'A',I)+heart(745,130,13,'#ff5fb0',I,14)+heart(120,150,10,'#38d6ff',I,-16)+ball(440,284,46,'#ff5fb0',I)
    return f'<svg viewBox="0 0 900 610" width="{w}" style="overflow:visible;display:block">{top}<path d="M96 330 H804 L866 548 Q876 590 836 590 H64 Q24 590 34 548Z" fill="#7a3cff" stroke="{I}" stroke-width="15" stroke-linejoin="round"/><path d="M50 572 Q450 540 850 572 L856 590 H44Z" fill="{I}" opacity=".28"/><rect x="40" y="292" width="820" height="62" rx="31" fill="#a57bff" stroke="{I}" stroke-width="15"/><path d="M78 314 H520" stroke="#fff" stroke-width="11" stroke-linecap="round" opacity=".75"/><text x="450" y="508" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="150" letter-spacing="-7" fill="#fff">GAM<tspan>E</tspan><tspan fill="#c9ff3d">LLE</tspan></text></svg>'
# B. MANETTOS
def manettos(w):
    I='#06323a'
    n=18; L,Rr,T,B=170,730,30,640; st=(Rr-L)/n
    zz=lambda y,s:' '.join(f'{L+i*st:.0f},{y+(0 if i%2 else s*20):.0f}' for i in range(n+1))
    bag=f'M{zz(T,-1)} L{Rr} 110 Q{Rr-34} 335 {Rr} 560 L'+' '.join(reversed(zz(B,1).split()))+f' L{L} 560 Q{L+34} 335 {L} 110Z'
    crimp=''.join(f'<path d="M{x} {a} V{b}" stroke="{I}" stroke-width="5" opacity=".35"/>' for x in range(192,725,22) for a,b in ((44,92),(578,626)))
    def word(c,ex=''): return f'<text x="450" y="0" text-anchor="middle" font-family="Anton" font-size="250" textLength="850" lengthAdjust="spacingAndGlyphs" {ex} fill="{c}">MANETTOS</text>'
    wm=f'<g transform="translate(0,440) rotate(-8 450 -90) skewX(-9) translate(-12,0)"><g transform="translate(9,16)">{word(I,f"""stroke="{I}" stroke-width="46" stroke-linejoin="round" """)}</g>{word("#fff",f"""stroke="{I}" stroke-width="40" stroke-linejoin="round" """)}{word("#fff")}</g>'
    chips=pad(70,120,.66,'#ff8a3d',I,-24)+pad(838,84,.7,'#ff8a3d',I,20)+pad(820,585,.56,'#ff8a3d',I,-16)+pad(100,600,.5,'#ff8a3d',I,18)
    return f'<svg viewBox="0 0 900 680" width="{w}" style="overflow:visible;display:block"><defs><linearGradient id="bg{w}" x1="0" x2="1"><stop offset="0" stop-color="#00a99a"/><stop offset=".22" stop-color="#2fe6cf"/><stop offset=".5" stop-color="#0fc9b5"/><stop offset=".8" stop-color="#5ff5e0"/><stop offset="1" stop-color="#009c8e"/></linearGradient></defs>{chips}<path d="{bag}" fill="url(#bg{w})" stroke="{I}" stroke-width="14" stroke-linejoin="round"/>{crimp}<path d="M172 102 H728 M172 568 H728" stroke="{I}" stroke-width="7" opacity=".5"/><path d="M232 130 Q262 335 226 545 M676 130 Q640 300 668 545" stroke="#fff" stroke-width="16" opacity=".45" fill="none" stroke-linecap="round"/>{pad(450,196,.86,"#ff8a3d",I,-8)}{wm}<text x="250" y="545" font-family="Montserrat" font-weight="900" font-size="40" fill="{I}" transform="rotate(-8 250 545)">goût trailer</text></svg>'
# C. GLOUTON
def glouton(w):
    I='#2b0a3d'; F='font-family="Montserrat" font-weight="900" font-size="215" fill="#fff"'
    teeth=lambda y,s:''.join(f'<path d="M{x} {y} l19 {s*34} l19 {-s*34}Z" fill="#fff"/>' for x in range(-76,76,38))
    m=f'<g transform="translate(405,268)"><path d="M0 -168 C96 -168 158 -98 158 4 C158 104 92 166 0 166 C-92 166 -158 104 -158 4 C-158 -98 -96 -168 0 -168Z" fill="#ff7ac6" stroke="{I}" stroke-width="15"/><path d="M-84 -150 L-112 -208 L-44 -166Z M84 -150 L112 -208 L44 -166Z" fill="#ff7ac6" stroke="{I}" stroke-width="13" stroke-linejoin="round"/><circle cx="-48" cy="-88" r="42" fill="#fff" stroke="{I}" stroke-width="11"/><circle cx="50" cy="-92" r="50" fill="#fff" stroke="{I}" stroke-width="11"/><circle cx="-40" cy="-74" r="17" fill="{I}"/><circle cx="46" cy="-74" r="20" fill="{I}"/><path d="M-112 -14 Q0 -44 112 -14 Q124 128 0 130 Q-124 128 -112 -14Z" fill="{I}"/><clipPath id="mo{w}"><path d="M-112 -14 Q0 -44 112 -14 Q124 128 0 130 Q-124 128 -112 -14Z"/></clipPath><g clip-path="url(#mo{w})"><ellipse cx="0" cy="124" rx="82" ry="46" fill="#ff3f7f"/>{pad(6,44,.62,"#7dffb0",I,-14)}{teeth(-34,1)}</g><path d="M-112 -14 Q0 -44 112 -14 Q124 128 0 130 Q-124 128 -112 -14Z" fill="none" stroke="{I}" stroke-width="11"/></g>'
    return f'<svg viewBox="0 0 1060 460" width="{w}" style="overflow:visible;display:block"><text x="0" y="345" {F} letter-spacing="-10">GL</text>{m}<text x="572" y="345" {F} letter-spacing="-12">UTON</text></svg>'
R=[('A',gamelle,650,'#c9ff3d','#7a3cff','#fff',230,''),('B',manettos,690,'#ffd3ea','#00b8a5','#fff',230,''),('C',glouton,800,'#5b1a86','#ff7ac6','#2b0a3d',300,'background:#5b1a86;border-radius:14px;padding:26px 22px 12px 18px')]
base=open('u1.html').read(); src=open('pack.py').read(); ns={}
exec(src[src.index('def strip'):src.index("SUB={")],ns); SUBCSS=re.search(r"SUBCSS='''(.*?)'''",src,re.S).group(1)
rows=''
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport=dict(width=1080,height=1920))
    for k,f,w,bg,col,tx,lw,box in R:
        h=base.replace('</style>',SUBCSS.replace('#ff3a1b;color:#fff',f'{col};color:{tx}')+'</style>',1).replace('<h1>',f'<div style="margin:0 0 16px;display:inline-block;{box}">{f(lw)}</div><h1>').replace('top:150px;width:530px','top:126px;width:530px')
        h+='<div class=sb><div>'+ns['strip']('Il a dit qu’il se garait')+'</div><div>'+ns['strip']('deux minutes.',1)+'</div></div>'
        open(f'm{k}.html','w').write(h); pg.goto(f'file:///home/claude/v7/m{k}.html'); pg.wait_for_timeout(300); pg.screenshot(path=f'm{k}.png')
        rows+=f'<section style="background:{bg}"><b style="color:{"#fff" if k=="C" else "#111"}">{k}</b><div>{f(w)}</div><img src=m{k}.png></section>'
    open('noms3.html','w').write('<meta charset=utf8><style>*{margin:0;box-sizing:border-box}body{width:1500px;font-family:Inter Display}section{height:840px;padding:0 60px 0 80px;display:flex;justify-content:space-between;align-items:center;position:relative}section>b{position:absolute;left:44px;top:36px;font-size:40px;font-weight:800}img{height:730px;border-radius:26px}</style>'+rows)
    pg.set_viewport_size(dict(width=1500,height=900)); pg.goto('file:///home/claude/v7/noms3.html'); pg.wait_for_timeout(300); pg.screenshot(path='noms_logos.png',full_page=True); br.close()
