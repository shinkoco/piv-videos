from playwright.sync_api import sync_playwright
import re,random,math
# --- pictos (dessins originaux) ---
def pickle(h,line='#0d3b22',face=False):
    w=h*150/330
    dots=''.join(f'<ellipse cx="{x}" cy="{y}" rx="8" ry="10" fill="#d6f58a"/>' for x,y in [(52,92),(96,70),(74,140),(112,128),(48,190),(92,206),(118,182),(62,252),(102,262)])
    eyes='<g><circle cx=60 cy=128 r=20 fill="#fff"/><circle cx=104 cy=124 r=20 fill="#fff"/><circle cx=65 cy=131 r=10 fill="#0d3b22"/><circle cx=109 cy=127 r=10 fill="#0d3b22"/><path d="M62 172 Q86 190 110 166" stroke="#0d3b22" stroke-width=9 fill=none stroke-linecap=round /></g>' if face else ''
    d='M86 12 C122 10 138 46 136 84 C134 104 144 116 140 142 C137 160 145 176 140 202 C134 262 116 316 74 318 C32 319 16 276 16 236 C16 214 8 204 12 180 C15 162 8 148 14 122 C22 62 44 14 86 12Z'
    if face: dots=''.join(f'<ellipse cx="{x}" cy="{y}" rx="8" ry="10" fill="#d6f58a"/>' for x,y in [(70,62),(100,48),(48,220),(92,226),(118,204),(66,270),(102,266)])
    return f'<svg class=pk viewBox="0 0 150 330" width="{w:.0f}" height="{h}" style="overflow:visible"><path d="{d}" fill="#8fd63f" stroke="{line}" stroke-width="13" stroke-linejoin="round"/><path d="M34 236 C22 190 30 100 62 48" stroke="#c3f06e" stroke-width="11" fill="none" stroke-linecap="round"/>{dots}{eyes}</svg>'
def tin(w,bg,txt=''):
    # boîte à sardines, couvercle qui s'enroule
    return f'''<svg viewBox="0 0 860 330" width="{w}" style="overflow:visible"><defs><linearGradient id=ro x1=0 x2=1><stop offset=0 stop-color="#7f93ab"/><stop offset=.35 stop-color="#fff"/><stop offset=.7 stop-color="#c4d2e2"/><stop offset=1 stop-color="#6d8199"/></linearGradient></defs><rect x=8 y=8 width=844 height=314 rx=84 fill="#dfe8f2"/><rect x=8 y=8 width=844 height=314 rx=84 fill=none stroke="#0c2350" stroke-width=14 /><rect x=34 y=34 width=792 height=262 rx=62 fill="#1f5bff"/><path d="M730 34 H764 A62 62 0 0 1 826 96 V234 A62 62 0 0 1 764 296 H730Z" fill="#0c2350"/>{txt}<g transform="translate(700,-14)"><rect x=0 y=0 width=62 height=358 rx=31 fill="url(#ro)" stroke="#0c2350" stroke-width=12 /><path d="M31 6 V-34 M31 -34 a30 30 0 1 1 .1 0" stroke="#0c2350" stroke-width=13 fill=none /></g></svg>'''
def candy(s):
    return f'''<svg viewBox="0 0 200 180" width="{s}" style="overflow:visible"><defs><clipPath id=bc><path d="M100 10 Q108 10 114 20 L190 148 Q198 168 176 170 H24 Q2 168 10 148 L86 20 Q92 10 100 10Z"/></clipPath></defs><g clip-path="url(#bc)"><rect width=200 height=180 fill="#fff"/><g fill="#ff4fa0"><path d="M100 0 L-30 190 H10Z"/><path d="M100 0 L44 190 H84Z"/><path d="M100 0 L118 190 H156Z"/><path d="M100 0 L190 190 H240 L108 0Z"/></g></g><path d="M100 10 Q108 10 114 20 L190 148 Q198 168 176 170 H24 Q2 168 10 148 L86 20 Q92 10 100 10Z" fill=none stroke="#3a1060" stroke-width=12 stroke-linejoin=round /></svg>'''
def corni(s): 
    L=f'<span class=w style="font:900 {s}px/1 Montserrat;letter-spacing:-.045em">'
    return f'<div class=lk style="background:#0f4a2a;color:#fff;border-radius:{s*.24}px;padding:{s*.2}px {s*.24}px {s*.2}px {s*.22}px">{L}CORN</span><span style="display:inline-block;transform:rotate(9deg);margin:{-s*.12}px {s*.03}px {-s*.12}px {s*.05}px">{pickle(int(s*1.06),"#0f4a2a")}</span>{L}CHON</span></div>'
def sard(s): return f'<div class=lk>{tin(s*4.6,"",chr(60)+"text x=64 y=246 font-family=Anton font-size=218 fill=#fff textLength=612 lengthAdjust=spacingAndGlyphs>SARDINE</text>")}</div>'
def berl(s): 
    L=f'<span style="font:400 {s}px/1 \'Archivo Black\';letter-spacing:-.05em">'
    return f'<div class=lk style="background:#3a1060;color:#fff;border-radius:{s*.12}px;padding:{s*.2}px {s*.22}px {s*.2}px {s*.2}px">{L}BERLING</span><span style="display:inline-block;margin:0 {-s*.03}px 0 {s*.05}px;transform:rotate(-6deg)">{candy(int(s*.86))}</span>{L}T</span></div>'
fish='''<svg viewBox="0 0 300 200" width=230 style="overflow:visible"><path d="M12 104 C60 28 160 26 212 92 L272 44 Q286 38 284 56 L266 104 L284 152 Q286 170 272 164 L212 116 C160 178 60 176 12 104Z" fill="#dfe8f2" stroke="#0c2350" stroke-width=13 stroke-linejoin=round /><circle cx=72 cy=92 r=17 fill="#fff" stroke="#0c2350" stroke-width=9 /><circle cx=75 cy=93 r=6 fill="#0c2350"/><path d="M118 62 Q142 104 118 146 M156 70 Q176 104 156 138" stroke="#0c2350" stroke-width=10 fill=none stroke-linecap=round /></svg>'''
B={'A':(corni,122,'#b6ee5a',f'<div style="transform:rotate(12deg)">{pickle(232,face=True)}</div>','#0f4a2a','#ffffff'),
   'B':(sard,150,'#1f5bff',fish,'#1f5bff','#ffffff'),
   'C':(berl,126,'#ffc4e2',candy(186),'#e0247c','#ffffff')}
base=open('u1.html').read(); src=open('pack.py').read()
ns={}; exec(src[src.index('def strip'):src.index("SUB={")],ns); SUBCSS=re.search(r"SUBCSS='''(.*?)'''",src,re.S).group(1)
sm={'A':49,'B':60,'C':50}
rows=''
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport=dict(width=1080,height=1920))
    for k,(f,s,bg,av,col,tx) in B.items():
        h=base.replace('</style>',SUBCSS.replace('#ff3a1b;color:#fff',('#b6ee5a;color:#0f3a22' if k=='A' else col+';color:#fff'))+'.lk{display:inline-flex;align-items:center;white-space:nowrap}</style>',1).replace('<h1>',f'<div style="margin:{16 if k=="B" else 0}px 0 16px">{f(sm[k])}</div><h1>').replace('top:150px;width:530px','top:140px;width:530px')
        h+='<div class=sb><div>'+ns['strip']('Il a dit qu’il se garait')+'</div><div>'+ns['strip']('deux minutes.',1)+'</div></div>'
        open(f'n{k}.html','w').write(h); pg.goto(f'file:///home/claude/v7/n{k}.html'); pg.wait_for_timeout(300); pg.screenshot(path=f'n{k}.png')
        rows+=f'<section><b>{k}</b><div class=l><div class=g>{f(s)}</div><div class=av style="background:{bg}">{av}</div></div><img src=n{k}.png></section>'
    open('noms2.html','w').write('<meta charset=utf8><style>*{margin:0;box-sizing:border-box}body{width:1500px;background:#f1f1ee;font-family:Inter Display}section{height:860px;padding:60px 60px 0 70px;display:flex;justify-content:space-between;border-bottom:3px solid #dcdcd8;position:relative}section>b{position:absolute;left:70px;top:44px;font-size:36px;font-weight:800}.l{padding-top:110px}.g{height:270px;display:flex;align-items:center}.lk{display:inline-flex;align-items:center;white-space:nowrap}.av{width:290px;height:290px;border-radius:50%;display:grid;place-items:center;margin-top:44px}img{height:740px;border-radius:26px}</style>'+rows)
    pg.set_viewport_size(dict(width=1500,height=900)); pg.goto('file:///home/claude/v7/noms2.html'); pg.wait_for_timeout(300); pg.screenshot(path='noms_logos.png',full_page=True); br.close()
