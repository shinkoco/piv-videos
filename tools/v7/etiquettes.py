"""Étiquettes d'emballage PIXEL FRAIS (validées par Mathieu, déc. 2026) -> HTML à mettre dans "label" d'une spec eng.py.
Usage : python3 etiquettes.py autocollant "METROID" "PRODUIT DE NINTENDO" "Annoncé le 26.12" > label.html
        python3 etiquettes.py scotch "DATE À CONFIRMER" > label.html
1 papier (spec court_nouveau_trailer) · 2 autocollant (V4 Tout frais) · 3 film (spec court_compte_a_rebours + dots.py)
4 ticket (spec long_prochaines_sorties) · 5 scotch (V5 annonce floue : JAMAIS une rumeur ni une fuite ; seulement une
annonce officielle sans date/détail, ou un report). L'étiquette de vêtement (6) n'est PAS utilisée."""
import math, sys
def autocollant(titre, haut, bas, x=330, y=420):
    th=math.radians(38); nx,ny=math.cos(th),math.sin(th); d=218; big=1500
    half=lambda s:f'<rect transform="rotate(38)" x="{d if s>0 else -big}" y="{-big}" width="{big if s>0 else big+d}" height="{2*big}"/>'
    refl=f'matrix({1-2*nx*nx} {-2*nx*ny} {-2*nx*ny} {1-2*ny*ny} {2*d*nx} {2*d*ny})'
    fs=min(126,int(420/(0.72*max(1,len(titre)))))
    return f'''<svg style="position:absolute;inset:0" width=1080 height=1920 viewBox="0 0 1080 1920"><defs><clipPath id=pfk>{half(-1)}</clipPath><clipPath id=pfo>{half(1)}</clipPath><radialGradient id=pfg cx=.3 cy=.2 r=1><stop offset=0 stop-color="#ff5a3c"/><stop offset=.6 stop-color="#ee2a12"/><stop offset=1 stop-color="#b81402"/></radialGradient><linearGradient id=pfback gradientUnits=userSpaceOnUse x1="{d*nx}" y1="{d*ny}" x2="{(d+62)*nx}" y2="{(d+62)*ny}"><stop offset=0 stop-color="#8a8a8a"/><stop offset=.3 stop-color="#ffffff"/><stop offset=1 stop-color="#c4c4c4"/></linearGradient><filter id=pfs x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx=0 dy=14 stdDeviation=14 flood-opacity=.55 /></filter><filter id=pfb><feGaussianBlur stdDeviation=14 /></filter><path id=pfarc d="M -212 10 A 222 152 0 0 1 212 10"/></defs>
<g transform="translate({x},{y}) rotate(-9)"><g filter="url(#pfs)"><g clip-path="url(#pfk)"><ellipse rx=285 ry=222 fill="#fff"/><ellipse rx=268 ry=205 fill="url(#pfg)"/><ellipse rx=246 ry=184 fill=none stroke="#fff" stroke-width=4 />
<text font-family="Arch" font-weight=800 font-size={min(31,int(820/max(1,len(haut))))} fill="#fff" letter-spacing=2><textPath href="#pfarc" startOffset="50%" text-anchor=middle>{haut}</textPath></text><text text-anchor=middle x=-24 y={int(14+fs*.3)} font-family="Arch" font-weight=900 font-stretch="125%" font-size={fs} letter-spacing=-4 fill="#fff">{titre}</text><text text-anchor=middle x=-14 y=108 font-family="Arch" font-weight=700 font-size=31 fill="#fff">{bas}</text>
<ellipse cx=-70 cy=-128 rx=150 ry=34 fill="#fff" opacity=.5 filter="url(#pfb)" transform="rotate(-14 -70 -128)"/></g></g>
<g style="filter:drop-shadow(-6px -5px 7px #4008)"><g transform="{refl}"><g clip-path="url(#pfo)"><ellipse rx=285 ry=222 fill="url(#pfback)"/></g></g></g></g></svg>'''
def scotch(mention="date à confirmer", mot="FRAGILE", top=190):
    tape=f'<b>{mot}</b><span>{mention}</span>'*4
    css='''<style>.tp{position:absolute;left:-120px;width:1400px;height:132px;background:#ff3a1bf0;overflow:hidden;box-shadow:0 2px 3px #0006,0 14px 22px -4px #0009}.tp.a{transform:rotate(-4deg);color:#fff}.tp.b{transform:rotate(5deg);background:#fffffff2;color:#ff3a1b}.tp div{display:flex;align-items:center;gap:30px;height:100%;padding-left:182px;white-space:nowrap}.tp b{font-weight:900;font-size:98px;font-stretch:125%;letter-spacing:-4px}.tp span{font-weight:700;font-size:33px;margin-right:16px}.tp s{position:absolute;inset:0;background:linear-gradient(180deg,#fff7 0,#fff0 14%,#fff0 60%,#0002 92%,#0004),repeating-linear-gradient(91deg,#fff0 0 90px,#fff3 96px,#0002 104px,#fff0 120px 260px)}</style>'''
    return css+f'<div class="tp a nosafe" style="top:{top}px"><div>{tape}</div><s></s></div><div class="tp b nosafe" style="top:{top+194}px"><div>{tape}</div><s></s></div>'
if __name__=='__main__':
    f={'autocollant':autocollant,'scotch':scotch}[sys.argv[1]]; print(f(*sys.argv[2:]))

def codebarres(haut="SCANNÉ EN JEU", mot="GAMEPLAY", x=64, y=230):
    """Habillage GAMEPLAY validé par Mathieu (02/01/2027, option B)."""
    bars=''.join(f'<i style="display:block;width:{w}px;height:110px;background:#111"></i>' for w in [6,3,8,3,3,10,4,3,7,3,9,4,3,6])
    return f'<div style="position:absolute;left:{x}px;top:{y}px;display:flex;align-items:stretch;box-shadow:0 12px 20px #0009"><div style="background:#fff;padding:14px 18px;display:flex;gap:4px;align-items:end">{bars}</div><div style="background:#ff3a1b;padding:16px 26px;color:#fff"><div style="font-size:26px;font-weight:700;letter-spacing:2px">{haut}</div><div style="font-weight:900;font-stretch:125%;letter-spacing:-3px;line-height:.92;font-size:70px">{mot}</div></div></div>'
