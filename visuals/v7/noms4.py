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

def joueur2(w):
    I='#0b1440'; C='#c9ff3d'
    p='M706 262 C700 120 896 112 890 232 C886 318 768 338 712 408 H880 C960 408 1000 408 1000 452'
    plug=f'<g transform="translate(706,262) rotate(6)"><path d="M-14 74 V112 M14 74 V112" stroke="{I}" stroke-width="25" stroke-linecap="round"/><path d="M-14 74 V110 M14 74 V110" stroke="#dfe6ff" stroke-width="10" stroke-linecap="round"/><rect x="-35" y="-8" width="70" height="84" rx="16" fill="#ff5fb0" stroke="{I}" stroke-width="13"/></g>'
    zap=f'<path d="M640 330 l-34 -14 M644 372 l-36 10 M762 352 l30 -4" stroke="#fff" stroke-width="12" stroke-linecap="round"/>'
    return f'<svg viewBox="0 60 1130 530" width="{w}" style="overflow:visible;display:block"><text x="0" y="408" font-family="Montserrat" font-weight="900" font-size="152" textLength="620" lengthAdjust="spacingAndGlyphs" fill="#fff">JOUEUR</text><path d="{p}" stroke="{I}" stroke-width="62" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="{p}" stroke="{C}" stroke-width="37" fill="none" stroke-linecap="round" stroke-linejoin="round"/>{plug}{pad(1000,508,.92,"#ff5fb0",I,7)}</svg>'
def noskip(w):
    I='#0e1b2b'
    tape='M96 92 L760 -34 l10 22 l-8 16 l14 20 l-8 18 l12 18 L112 190 l-10 -20 l8 -18 l-14 -20 l8 -18Z'
    return f'<svg viewBox="0 -60 900 430" width="{w}" style="overflow:visible;display:block"><rect x="14" y="52" width="860" height="312" rx="156" fill="{I}" opacity=".25"/><rect x="14" y="26" width="860" height="312" rx="156" fill="{I}"/><rect x="30" y="42" width="828" height="280" rx="140" fill="none" stroke="#fff" stroke-width="9" opacity=".9"/><text x="104" y="292" font-family="Montserrat" font-weight="900" font-size="166" letter-spacing="-6" fill="#fff">SKIP</text><g fill="#fff" transform="translate(612,166) scale(.94)"><path d="M0 0 L76 66 L0 132Z M72 0 L148 66 L72 132Z" stroke="#fff" stroke-width="12" stroke-linejoin="round"/><rect x="152" y="-6" width="26" height="144" rx="8"/></g><g style="filter:drop-shadow(0 9px 7px #0007)"><path d="{tape}" fill="#ff4f9a"/><path d="M112 98 L752 -24 M118 178 L770 54" stroke="#fff" stroke-width="5" opacity=".5"/></g><text transform="translate(432,116) rotate(-10.1)" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="98" letter-spacing="3" fill="#fff">NOOON</text></svg>'
def hand(x,y,k,fl,I):
    F=''.join(f'<rect x="{px}" y="{py}" width="40" height="{h}" rx="20" transform="rotate({r} {px+20} 10)"/>' for px,py,h,r in [(-66,-96,120,-14),(-25,-116,130,-2),(16,-100,120,11)])+'<rect x="44" y="-22" width="40" height="92" rx="20" transform="rotate(52 64 40)"/>'
    base=F+'<rect x="-64" y="-26" width="118" height="118" rx="46"/>'
    return f'<g transform="translate({x},{y}) scale({fl*k},{k})"><g fill="{I}" stroke="{I}" stroke-width="26" stroke-linejoin="round">{base}<rect x="-54" y="86" width="98" height="40" rx="14"/></g><g fill="#fff">{base}</g><rect x="-54" y="86" width="98" height="40" rx="14" fill="#7dffb0"/><path d="M-24 -8 V22 M14 -8 V22" stroke="{I}" stroke-width="7" stroke-linecap="round" opacity=".5"/></g>'
def mains(w):
    I='#2a0f3f'
    t=lambda x,y,s,c,tl:f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="{s}" textLength="{tl}" lengthAdjust="spacingAndGlyphs" stroke="{I}" stroke-width="30" stroke-linejoin="round" paint-order="stroke" fill="{c}">'
    mot=''.join(f'<path d="M{x} {y} v26" stroke="{I}" stroke-width="12" stroke-linecap="round"/>' for x,y in ((372,268),(450,280),(528,268)))
    return f'<svg viewBox="0 0 900 640" width="{w}" style="overflow:visible;display:block">{hand(150,190,1.0,1,I)}{hand(750,190,1.0,-1,I)}{pad(450,158,1.12,"#7dffb0",I,-5)}{mot}{t(450,430,112,"#fff",470)}SANS LES</text>{t(450,600,190,"#7dffb0",800)}MAINS</text></svg>'
R=[('A',joueur2,830,'#2f4bff','#c9ff3d','#0b1440',330,'background:#2f4bff;border-radius:14px;padding:12px 16px 8px'),('B',noskip,760,'#7ff0c4','#ff4f9a','#fff',270,''),('C',mains,640,'#ff9a4d','#7dffb0','#2a0f3f',220,'')]
base=open('u1.html').read(); src=open('pack.py').read(); ns={}
exec(src[src.index('def strip'):src.index("SUB={")],ns); SUBCSS=re.search(r"SUBCSS='''(.*?)'''",src,re.S).group(1)
rows=''
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport=dict(width=1080,height=1920))
    for k,f,w,bg,col,tx,lw,box in R:
        h=base.replace('</style>',SUBCSS.replace('#ff3a1b;color:#fff',f'{col};color:{tx}')+'</style>',1).replace('<h1>',f'<div style="margin:0 0 16px;display:inline-block;{box}">{f(lw)}</div><h1>').replace('top:150px;width:530px','top:126px;width:530px')
        h+='<div class=sb><div>'+ns['strip']('Il a dit qu’il se garait')+'</div><div>'+ns['strip']('deux minutes.',1)+'</div></div>'
        open(f'q{k}.html','w').write(h); pg.goto(f'file:///home/claude/v7/q{k}.html'); pg.wait_for_timeout(300); pg.screenshot(path=f'q{k}.png')
        rows+=f'<section style="background:{bg}"><b style="color:{"#fff" if k=="A" else "#111"}">{k}</b><div>{f(w)}</div><img src=q{k}.png></section>'
    open('noms3.html','w').write('<meta charset=utf8><style>*{margin:0;box-sizing:border-box}body{width:1500px;font-family:Inter Display}section{height:840px;padding:0 60px 0 80px;display:flex;justify-content:space-between;align-items:center;position:relative}section>b{position:absolute;left:44px;top:36px;font-size:40px;font-weight:800}img{height:730px;border-radius:26px}</style>'+rows)
    pg.set_viewport_size(dict(width=1500,height=900)); pg.goto('file:///home/claude/v7/noms3.html'); pg.wait_for_timeout(300); pg.screenshot(path='noms_logos.png',full_page=True); br.close()
