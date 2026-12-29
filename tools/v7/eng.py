# Moteur PIV v7 (DA étiquettes) : python3 eng.py spec.json
# spec : voir court_spec.json / long_spec.json. Une ligne de voix = un plan du trailer.
import json, os, sys, shutil, subprocess, numpy as np, soundfile as sf
from scipy.signal import resample_poly, butter, sosfilt
from playwright.sync_api import sync_playwright
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); AS = REPO + '/tools/v7/assets/'; BR = REPO + '/brand/'
S = json.loads(open(sys.argv[1]).read().replace('ASSETS/', AS)); W_ = os.path.dirname(os.path.abspath(sys.argv[1])); os.chdir(W_)
SR = 48000; FPS = 30; L = S['lines']; n = len(L)
VI = {}
for i in range(n):
    if not L[i].get('silent'): VI[i] = len(VI)
def _ld(i):
    if L[i].get('silent'): return np.zeros(int(L[i]['silent'] * SR))
    p = f"{S['vdir']}/{VI[i]}.wav"
    if S.get('veq') == 'trame':   # réglage voix de TRAME (build_video.py)
        vsr = sf.info(p).samplerate; pu = S.get('vpitch', 1.0)
        subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-af',f"asetrate={int(vsr*pu)},aresample={vsr},atempo={S.get('vspeed',1)/pu:.4f},acompressor=threshold=-22dB:ratio=4:attack=4:release=80:makeup=5,highpass=f=90,equalizer=f=220:t=q:w=1.2:g=-4,equalizer=f=3500:t=q:w=1.0:g=4,equalizer=f=7500:t=q:w=1.0:g=2.5",'-ar',str(SR),'-ac','1','vtmp.wav'],check=True); p='vtmp.wav'
    elif S.get('vspeed', 1) != 1:
        subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-af',f"atempo={S['vspeed']},highshelf=f=3500:g=2.5",'-ar',str(SR),'-ac','1','vtmp.wav'],check=True); p='vtmp.wav'
    x, sr = sf.read(p); return resample_poly(x, SR, sr) if sr != SR else x
wav = [_ld(i) for i in range(n)]
t = .15; T = []
for i, w in enumerate(wav):
    T.append((t, t + len(w) / SR)); t += len(w) / SR + L[i].get('gap', .45)
END = t - L[-1].get('gap', .45) + S.get('tail', 1.0)
cut = [0] + [round((T[i][0] - .08) * FPS) / FPS for i in range(1, n)] + [round(END * FPS) / FPS]
END = cut[-1]
def at(spec):  # (ligne, fraction) -> temps
    i, f = spec; return T[i][0] + (T[i][1] - T[i][0]) * f
# ---------- fond vidéo
srcd = S['srcdir']; a = ['ffmpeg', '-v', 'error', '-y']; f = ''; E = S['end']; el = E['line']
segs = []
for i in range(n):
    if i > el: continue
    d = (cut[n] if i == el else cut[i + 1]) - cut[i]
    src, st, x = L[i]['shot'][:3]; XF = S.get('xfade', .3); dd = d + (XF if i < el else 0); a += ['-ss', str(st), '-t', f'{dd + .3:.3f}', '-i', f'{srcd}/{src}.mp4']
    k = len(segs); fr = round(dd * FPS)
    if i == el:
        f += f'[{k}:v]fps={FPS},crop=1080:660:{x}:{L[i]["shot"][3] if len(L[i]["shot"])>3 else 210},eq=saturation=1.1:contrast=1.05,pad=1080:1920:0:0:0x101018,setsar=1,trim=end_frame={fr},setpts=PTS-STARTPTS[c{k}];'
    else:
        f += f'[{k}:v]fps={FPS},crop=608:1080:{x}:0,scale=1080:1920:flags=lanczos,unsharp=5:5:0.5,eq=saturation=1.1:contrast=1.05,setsar=1,trim=end_frame={fr},setpts=PTS-STARTPTS[c{k}];'
    segs.append((src, st, d))
XF = S.get('xfade', .3); prev = 'c0'; off = 0
for k in range(1, len(segs)):
    off += segs[k - 1][2]; o = 'v' if k == len(segs) - 1 else f'x{k}'
    f += f'[{prev}][c{k}]xfade=transition=fade:duration={XF}:offset={off:.3f}[{o}];'; prev = o
f = f.rstrip(';')
subprocess.run(a + ['-filter_complex', f, '-map', '[v]', '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast', 'bg.mp4'], check=True)
# ---------- son : voix + son du trailer (bas, remonte dans les respirations) + bruitages
N = int(END * SR) + 1; voice = np.zeros(N); fx = np.zeros(N); bed = np.zeros(N)
def add(b, x, t0, g):
    i = int(t0 * SR); x = x[:max(0, len(b) - i)]; b[i:i + len(x)] += x * g
for w, (t0, t1) in zip(wav, T): add(voice, w / (np.abs(w).max() + 1e-9), t0, S.get('vgain', .95))
pos = 0
for k, (src, st, d) in enumerate(segs):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(st), '-t', f'{d:.3f}', '-i', f'{srcd}/{src}.mp4', '-vn', '-ac', '1', '-ar', str(SR), 'seg.wav'], check=True)
    x, _ = sf.read('seg.wav'); fade = np.ones(len(x)); m = min(len(x), 480); fade[:m] = np.linspace(0, 1, m); fade[-m:] = np.linspace(1, 0, m)
    add(bed, x * fade, cut[[i for i in range(n) if i <= el][k]], 1)
r = np.random.default_rng(3); bp = lambda x, a, b: sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x); e = lambda m, d: np.exp(-np.arange(m) / SR / d)
def slap(): m = int(.16 * SR); return bp(r.standard_normal(m), 700, 6500) * e(m, .018) + np.sin(2 * np.pi * 150 * np.arange(m) / SR) * e(m, .03) * .5
def hit(): m = int(.7 * SR); k = np.arange(m) / SR; return np.sin(2 * np.pi * (48 * k + 9 * (1 - np.exp(-k * 16)))) * e(m, .17) * 1.3 + bp(r.standard_normal(m), 200, 3000) * e(m, .02) * .7
def paper(): m = int(.42 * SR); x = bp(r.standard_normal(m), 1800, 9000) * (.35 + .65 * np.abs(np.interp(np.arange(m), np.linspace(0, m, 26), r.uniform(0, 1, 26)))) * np.sin(np.pi * np.linspace(0, 1, m)) ** .7; return x * .6
G = {}
for i, l in enumerate(L):
    o = l.get('ov') or {}
    if o.get('type') == 'big': G[i] = at((i, o.get('g', .4)))
sfx = [(slap, 0, .5)] + [(hit, g, .6) for g in G.values()] + [(paper, cut[S['label_until']] - .18, .5)]
for fn, t0, g in sfx: x = fn(); add(fx, x / abs(x).max(), max(0, t0), g)
env = np.convolve(np.abs(voice), np.ones(9600) / 9600, 'same'); duck = 1 - .78 * np.clip(env / .05, 0, 1)
bed = bed / (np.percentile(np.abs(bed), 99.5) + 1e-9) * S.get('bed', .30) * duck * (1 + S.get('ouvert', .6) * (env < .004))
out = np.tanh((voice + fx + bed) * 1.05); out[-4800:] *= np.linspace(1, 0, 4800); sf.write('a.wav', np.stack([out] * 2, 1), SR)
# ---------- habillage
sh = 'text-shadow:0 2px 18px #0009'; X = lambda p=AS+'paper.png': f'<div class=tx style="background-image:url({p})"></div>'
css = """<meta charset=utf8><style>@font-face{font-family:Arch;src:url(BRANDDIR/fonts/archivo-latin-wdth-normal.woff2);font-weight:100 900;font-stretch:62% 125%}*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;background:#0000;font-family:Arch}.t{position:absolute;white-space:nowrap}.tx{position:absolute;inset:0;background-size:100% 100%;mix-blend-mode:multiply;pointer-events:none}
.n{position:absolute;left:60px;top:150px;width:560px;background:#fff;padding:26px 30px 24px;box-shadow:0 3px 4px #0007,0 26px 46px -6px #000b}.n h1{font-weight:900;line-height:.95;font-stretch:118%}.n p{font-size:28px;font-weight:600;padding:8px 0 12px}.n i{display:block;height:8px;background:#000}.n i.big{height:20px}.r{display:flex;justify-content:space-between;font-size:33px;font-weight:500;padding:9px 0;border-bottom:2px solid #000}.r b{font-weight:900}.n small{display:block;font-size:25px;font-weight:600;padding-top:12px}
.k{position:absolute;left:62px;top:120px;width:560px;background:#fbfaf6;padding:40px 34px 44px;font:700 32px 'Liberation Mono';color:#1b1b22;box-shadow:0 3px 3px #0008,0 24px 26px #000a;clip-path:polygon(0 0,100% 0,100% calc(100% - 16px),95% 100%,90% calc(100% - 16px),85% 100%,80% calc(100% - 16px),75% 100%,70% calc(100% - 16px),65% 100%,60% calc(100% - 16px),55% 100%,50% calc(100% - 16px),45% 100%,40% calc(100% - 16px),35% 100%,30% calc(100% - 16px),25% 100%,20% calc(100% - 16px),15% 100%,10% calc(100% - 16px),5% 100%,0 calc(100% - 16px))}.k h2{font:900 50px/1 Arch;font-stretch:115%;letter-spacing:-1.5px}.k u{display:block;border-top:4px dashed #1b1b22;margin:20px 0 14px}.k .l{display:flex;justify-content:space-between;line-height:1.5;letter-spacing:-1.5px}.k .l b{font-size:44px}.bar{height:70px;background:repeating-linear-gradient(90deg,#1b1b22 0 4px,#0000 4px 9px,#1b1b22 9px 18px,#0000 18px 22px,#1b1b22 22px 25px,#0000 25px 34px,#1b1b22 34px 46px,#0000 46px 50px)}.k em{display:block;font-style:normal;font-size:26px;padding-top:14px}
</style>"""
def fit(words, size): return min(size, int(940 / (0.98 * max(len(w) for w in words))))
body = '<div id=g style="position:absolute;inset:0;background:linear-gradient(#0000 50%,#0006 72%,#0007)"></div>'
body += f'<img id=lg src={BR}pf_blanc.png style="position:absolute;right:56px;top:150px;width:230px">'
body += f'<div id=lab style="position:absolute;inset:0">{S["label"]}</div>'
for j, m in enumerate(S['minis']):
    body += f'<div id=m{j} style="position:absolute;left:60px;top:146px;background:#fff;color:#000;padding:16px 22px 18px;display:flex;align-items:center;gap:22px;box-shadow:0 14px 26px -6px #000a"><b style="font:900 44px/1 Arch;font-stretch:115%;letter-spacing:-1px">{m["t"]}</b><span style="font:500 23px/1.2 Arch;border-left:4px solid #000;padding-left:20px">{m["a"]}<br>{m["b"]}</span>{X()}</div>'
for i, l in enumerate(L):
    o = l.get('ov') or {}
    if o.get('type') == 'big':
        s = fit(o['words'], o.get('size', 262)); hh = s * .94 * len(o['words'])
        body += f'<div id=o{i}><div class=t style="left:62px;bottom:{425 + hh + 16:.0f}px;color:#fff;font:600 46px/1 Arch;letter-spacing:-1px;{sh}">{o.get("small", "")}</div><div class=t style="left:52px;bottom:425px;color:#fff;font:900 {s}px/.94 Arch;font-stretch:125%;letter-spacing:-{s * .012:.1f}px;text-transform:uppercase;{sh}">' + ''.join(f'<div class=w style="transform-origin:0 60%">{w}</div>' for w in o['words']) + '</div></div>'
    elif o.get('type') == 'sub':
        body += f'<div id=o{i} class=t style="left:58px;bottom:430px;color:#fff;font:300 62px/1.1 Arch;letter-spacing:-1.6px;{sh}">{o.get("a", "")}<b style="display:block;font-weight:800;letter-spacing:-2px">{o["b"]}</b></div>'
fs = E.get('rowsize', 46)
rows = ''.join(f'<div id=r{k} style="display:flex;justify-content:space-between;font:500 {fs}px/1 Arch;padding:22px 0;border-bottom:3px solid #000;letter-spacing:-.5px"><span>{a_}</span><b style="font-weight:900">{b_}</b></div>' for k, (a_, b_, _) in enumerate(E['rows']))
gz = lambda ls, idn: f'<div id={idn} style="position:absolute;left:54px;top:54px;font:900 {min(190, int(940 / (0.86 * max(len(x) for x in ls))))}px/.95 Arch;font-stretch:125%;letter-spacing:-3px">' + ''.join(f'<div>{x}</div>' for x in ls) + '</div>'
body += f'<div id=end style="position:absolute;left:0;right:0;top:640px;height:1330px;background:#fff;color:#000;padding:54px 60px;box-shadow:0 -20px 50px #000a">{gz(E["pre"], "ep")}{gz(E["qwords"], "eq")}<div style="position:absolute;left:60px;top:500px;width:900px"><div style="height:22px;background:#000;margin-bottom:4px"></div>{rows}</div><img src={BR}pixelfrais_logo_slogan_noir.png style="position:absolute;left:56px;bottom:180px;width:470px">{X()}</div>'
# intervalles des minis
mint = []
for j in range(len(S['minis'])):
    iv = []; cur = None
    for i in range(el):
        on = L[i].get('mini') == j
        if on and cur is None: cur = cut[i]
        if not on and cur is not None: iv.append((cur, cut[i])); cur = None
    if cur is not None: iv.append((cur, cut[el] + .1))
    mint.append(iv)
D = dict(T=T, cut=cut, n=n, el=el, lu=S['label_until'],lf=S.get('label_fixed',0), ov=[(l.get('ov') or {}).get('type') for l in L], g={str(k): v for k, v in G.items()},
         bt=[at((i, (L[i].get('ov') or {}).get('bf', .45))) for i in range(n)], mint=mint, q=at(E['q']), rows=[at(rw[2]) for rw in E['rows']])
js = '''const D=%s,$=i=>document.getElementById(i),c=D.cut,cl=x=>Math.max(0,Math.min(1,x)),eo=x=>1-Math.pow(1-cl(x),4);
const show=(e,v)=>e.style.visibility=v?'visible':'hidden';
function pop(e,t,t0,big){const p=cl((t-t0)/.13);show(e,t>=t0-.001);e.style.transform=`scale(${(1+big*Math.pow(1-p,3)).toFixed(3)})`}
window.R=t=>{const L=$('lab'),lu=c[D.lu],out=lu-.2,p=eo(t/.16);show(L,t<lu);const q=Math.pow(cl((t-out)/.2),2.2);L.style.transform=`translate(${-760*q}px,${-60*q}px) rotate(${(-2.5-3*(1-p)-9*q).toFixed(2)}deg) scale(${(1+.10*(1-p)).toFixed(3)})`;L.style.transformOrigin='300px 400px';if(D.lf){L.style.transform='none';L.style.opacity=(1-q).toFixed(3)}
D.mint.forEach((iv,j)=>{const m=$('m'+j);let v=0,tx=0;iv.forEach(([a,b])=>{if(t>=a&&t<b){v=1;tx=-560*(1-eo((t-a)/.28))}});show(m,v);m.style.transform=`translateX(${tx.toFixed(1)}px)`});
for(let i=0;i<D.n;i++){const e=$('o'+i);if(!e)continue;const a=D.T[i][0],z=c[i+1];const on=t>=a-.03&&t<z&&i<D.el;show(e,on);
 if(D.ov[i]=='big'){const w=e.querySelectorAll('.w');w.forEach((x,k)=>{if(on)pop(x,t,D.g[i]+.2*k,.16);else show(x,0)})}
 else{const b=e.querySelector('b');show(b,on&&t>=D.bt[i]-.02)}}
const E=$('end'),s=c[D.el],en=eo((t-s)/.24);show(E,t>=s);E.style.transform=`translateY(${(1300*(1-en)).toFixed(1)}px)`;
show($('ep'),t>=s&&t<D.q);show($('eq'),t>=D.q);D.rows.forEach((a,k)=>show($('r'+k),t>=a));show($('g'),1);show($('lg'),t>=c[D.lu]-.05&&t<s);
return Math.round(t*1000)%%1+[...document.querySelectorAll('[style]')].map(e=>e.style.transform+e.style.visibility).join('|')}''' % json.dumps(D)
# Garde-fou : tout texte qui dépasse la marge droite (1080-60 px) est réduit, mesuré dans le navigateur.
# Zone sûre TikTok : l'habillage (textes, logos, étiquettes) est réduit depuis le centre de l'image ;
# les fonds pleine page (film plastique, panneau de fin) restent bord à bord. Réglable par "safe" dans la spec.
SAFE = float(S.get('safe', 0.88))
SAFEJS = "document.fonts.ready.then(function(){const S=%s;function ab(e){let x=0,y=0,n=e;while(n&&n!==document.body){x+=n.offsetLeft;y+=n.offsetTop;n=n.offsetParent}return[x,y]}function walk(p){for(const c of p.children){if(c.tagName=='SCRIPT'||c.tagName=='STYLE'||c.classList.contains('nosafe'))continue;if(c.tagName.toLowerCase()=='svg'){c.style.scale=S;c.style.transformOrigin='540px 960px';continue}if(c.offsetWidth>=1070){walk(c);continue}const[x,y]=ab(c),o=getComputedStyle(c).transformOrigin.split(' ').map(parseFloat);const ox=x+o[0],oy=y+o[1];c.style.scale=S;c.style.translate=((1-S)*(540-ox)).toFixed(1)+'px '+((1-S)*(960-oy)).toFixed(1)+'px'}}walk(document.body)});" % SAFE
FITJS = "document.fonts.ready.then(function(){const M=1020;document.querySelectorAll('.t,#ep,#eq').forEach(e=>{const st=e.style.display;e.style.display='block';let f=parseFloat(getComputedStyle(e).fontSize),n=0;const kids=[e,...e.querySelectorAll('*')];const wid=()=>Math.max(...kids.map(k=>k.getBoundingClientRect().right));while(wid()>M&&n<80){f*=.97;e.style.fontSize=f+'px';e.querySelectorAll('div,b').forEach(k=>{if(k.style.fontSize)k.style.fontSize=f+'px'});n++}e.style.display=st})});"
open('ov.html', 'w').write(css.replace('BRANDDIR', REPO + '/brand') + body + f'<script>{FITJS}{SAFEJS}{js}</script>')
NF = round(END * FPS); shutil.rmtree('f', ignore_errors=True); os.mkdir('f'); last = None; k = 0
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport=dict(width=1080, height=1920)); g.goto('file://' + os.path.abspath('ov.html')); g.wait_for_timeout(600)
    for i in range(NF):
        s = g.evaluate(f'R({i / FPS})')
        if s != last: g.screenshot(path=f'f/{i:04d}.png', omit_background=True); k += 1; prev = i; last = s
        else: os.symlink(f'{prev:04d}.png', f'f/{i:04d}.png')
    b.close()
print('images', NF, k, 'durée', round(END, 2))
subprocess.run(f'ffmpeg -v error -y -i bg.mp4 -framerate {FPS} -i f/%04d.png -i a.wav -filter_complex "[0:v][1:v]overlay=format=auto:shortest=1,format=yuv420p[v]" -map "[v]" -map 2:a -c:v libx264 -crf 18 -preset veryfast -c:a aac -b:a 192k -af loudnorm=I=-14:TP=-1.5 -ar 48000 -shortest -movflags +faststart {S["out"]}', shell=True, check=True)
json.dump(dict(T=T, cut=cut, END=END), open('t.json', 'w'))
