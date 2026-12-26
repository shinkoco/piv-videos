exec(open("mk2.py").read().split("# 1 annonce")[0])
rng=np.random.default_rng(3)
M=(46,240,200); V=(150,70,255); P=(255,70,170); O=(255,170,60)
def bg(c1,c2,halos):
    y=np.linspace(0,1,H)[:,None,None]; img=np.repeat(np.array(c1)*(1-y)+np.array(c2)*y,W,axis=1)
    xx,yy=np.meshgrid(np.arange(W),np.arange(H))
    for (x,y0,r,col,k) in halos: img=img+np.exp(-((xx-x)**2+(yy-y0)**2)/(2*r*r))[...,None]*np.array(col)*k
    return Image.fromarray(np.clip(img+rng.normal(0,5,(H,W,1)),0,255).astype('uint8'))
def pixel_dissolve(base,art,y0,y1,px=18):
    # l'image se désagrège en pixels vers le bas
    base.paste(art.crop((0,0,W,y0)),(0,0))
    for y in range(y0,y1,px):
        t=(y-y0)/(y1-y0)
        for x in range(0,W,px):
            if rng.random()>t*1.15:
                blk=art.crop((x,y,x+px,y+px)).resize((1,1)).resize((px,px)); base.paste(blk,(x,y))
def pix_tri(d,x,y,s,col,step=6):
    for i in range(0,s,step):
        h=int((s-i)*0.6)
        for j in range(-h,h,step): d.rectangle([x+i,y+j,x+i+step-1,y+j+step-1],fill=col)
def sparkles(d,n,col):
    for _ in range(n):
        x,y=rng.integers(0,W),rng.integers(0,H); s=int(rng.choice([4,6,8])); d.rectangle([x,y,x+s,y+s],fill=col)
def halo_text(im,y,t,font,cols,glow,blur=18,center=True):
    dd=ImageDraw.Draw(im); w=dd.textlength(t,font=font); x=(W-w)/2
    m=Image.new("L",(W,H),0); ImageDraw.Draw(m).text((x,y),t,font=font,fill=255)
    g=Image.new("RGB",(W,H),glow); im.paste(g,(0,0),m.filter(ImageFilter.GaussianBlur(blur*1.6)).point(lambda v:int(v*0.7)))
    sh=Image.new("RGB",(W,H),(4,4,16)); im.paste(sh,(0,0),m.filter(ImageFilter.GaussianBlur(4)).point(lambda v:min(255,int(v*1.4))))
    bb=m.getbbox(); yy=np.linspace(0,1,H)[:,None,None]; t0=(bb[1])/H; t1=bb[3]/H
    tt=np.clip((yy-t0)/max(t1-t0,1e-3),0,1); grad=np.repeat(np.array(cols[0])*(1-tt)+np.array(cols[1])*tt,W,axis=1)
    im.paste(Image.fromarray(grad.astype('uint8')),(0,0),m)
def ct(d,y,t,f,c): w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=c)
def head(d,acc):
    ct(d,34,"DAY ONE",A(26),WH); f=F("Inter:bold",15); t="@dayone.fr"; w=d.textlength(t,font=f)+26
    d.line([70,92,W/2-w/2-8,92],fill=acc); d.line([W/2+w/2+8,92,W-70,92],fill=acc)
    d.rounded_rectangle([(W-w)/2,80,(W+w)/2,104],radius=12,outline=acc,width=2,fill=(10,10,25)); ct(d,83,t,f,acc)
def pill(im,y,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); f=F("Inter:bold",19); w=d.textlength(t,font=f)+60; x=(W-w)/2
    g=Image.new("L",(W,H),0); ImageDraw.Draw(g).rounded_rectangle([x,y,x+w,y+44],radius=22,outline=255,width=4)
    im.paste(Image.new("RGB",(W,H),acc),(0,0),g.filter(ImageFilter.GaussianBlur(8)))
    d=ImageDraw.Draw(im,"RGBA"); d.rounded_rectangle([x,y,x+w,y+44],radius=22,fill=(8,10,24,230),outline=acc,width=2)
    pix_tri(d,int(x+16),y+22,16,acc,4); d.text((x+42,y+11),t,font=f,fill=WH)
def make_art(seed,c1,c2,glow):
    return keyart(W,H,seed,c1,c2)
# 1 TRAILER
a=bg((8,10,30),(4,20,26),[(W*0.5,300,170,M,0.6),(W*0.85,120,140,V,0.5),(80,760,160,V,0.35)])
art=make_art(1,(40,90,110),(8,14,30),M); art=Image.blend(art,a,0.25); pixel_dissolve(a,art,380,620)
d=ImageDraw.Draw(a); sparkles(d,22,M); sparkles(d,14,V); head(d,M)
pix_tri(d,30,240,36,M); pix_tri(d,W-70,470,30,V)
ct(d,600,"— NOUVEAU TRAILER —",F("Inter:bold",21),M)
halo_text(a,628,"THE WITCHER IV",A(82),[(255,255,255),(190,255,240)],V)
halo_text(a,724,"CIRI EST DE RETOUR",A(58),[M,(120,140,255)],M,14)
d=ImageDraw.Draw(a); ct(d,812,"Date, plateformes, ce qu'on a vu : tout en 30 s.",F("Inter:semibold",21),(215,225,240))
pill(a,868,"Tu l'attends ? Dis-le en commentaire",M)
# 2 COMPTE À REBOURS
b=bg((30,8,40),(6,10,30),[(W*0.5,520,200,P,0.45),(W*0.2,220,150,O,0.35),(W*0.85,820,160,V,0.4)])
art=make_art(7,(110,60,140),(20,10,40),P); art=Image.blend(art,b,0.55); pixel_dissolve(b,art,200,520)
d=ImageDraw.Draw(b); sparkles(d,22,O); sparkles(d,14,P); head(d,O)
pix_tri(d,40,300,34,O); pix_tri(d,W-74,640,30,P)
halo_text(b,150,"FABLE",A(58),[(255,255,255),(255,220,190)],P,12)
halo_text(b,222,"IL RESTE",A(70),[(255,255,255),(255,230,210)],O,12)
# chiffre pixelisé + dégradé
num=Image.new("L",(W,340),0); dn=ImageDraw.Draw(num); w=dn.textlength("59",font=A(320)); dn.text(((W-w)/2,0),"59",font=A(320),fill=255)
small=num.resize((W//6,57)); small=small.point(lambda v:255 if v>110 else 0); pnum=small.resize((W,340),Image.NEAREST)
b.paste(Image.new("RGB",(W,340),O),(0,318),pnum.filter(ImageFilter.GaussianBlur(28)).point(lambda v:int(v*0.6)))
t=np.linspace(0,1,340)[:,None,None]; g=np.array(O)*(1-t)+np.array(P)*t
b.paste(Image.fromarray(np.repeat(g,W,axis=1).astype('uint8')),(0,318),pnum)
halo_text(b,690,"JOURS",A(100),[(255,255,255),(255,215,235)],P,16)
halo_text(b,800,"AVANT LA SORTIE",A(52),[O,P],O,12)
pill(b,882,"23 février 2027 · Xbox · PC · PS5",O)
# 3 PROCHAINES SORTIES
c=bg((6,8,28),(10,6,30),[(W*0.5,170,170,V,0.55),(60,520,140,M,0.35),(W-40,800,150,P,0.35)])
d=ImageDraw.Draw(c); sparkles(d,22,V); sparkles(d,14,M); head(d,V)
halo_text(c,122,"PROCHAINES",A(66),[(255,255,255),(220,210,255)],V,14)
halo_text(c,194,"SORTIES",A(66),[M,V],M,14)
y=292
for i,(n,dt,c1,acc) in enumerate([("FABLE","23 FÉVRIER",(70,130,70),M),("RE VERONICA","2027",(140,40,60),P),("THE WITCHER IV","2027",(50,80,150),V)]):
    art=keyart(W,170,20+i,c1,(10,10,25))
    # bord droit pixelisé
    m=Image.new("L",(W,170),0); md=ImageDraw.Draw(m); md.rounded_rectangle([44,0,W-44,170],radius=20,fill=255)
    gl=Image.new("L",(W,H),0); ImageDraw.Draw(gl).rounded_rectangle([44,y,W-44,y+170],radius=20,outline=255,width=6)
    c.paste(Image.new("RGB",(W,H),acc),(0,0),gl.filter(ImageFilter.GaussianBlur(10)))
    c.paste(art,(0,y),m)
    ov=Image.new("RGBA",(W,170),(0,0,0,0)); od=ImageDraw.Draw(ov)
    for k in range(80): od.line([44,90+k,W-44,90+k],fill=(5,5,20,int(k*2.6)))
    c.paste(ov,(0,y),ov); d=ImageDraw.Draw(c); d.rounded_rectangle([44,y,W-44,y+170],radius=20,outline=acc,width=2)
    for k in range(5): d.rectangle([W-44-14-k*12,y+10,W-44-6-k*12,y+18],fill=acc) if k%2==0 else None
    ct(d,y+94,n,A(42),WH); ct(d,y+142,dt,F("Inter:bold",18),acc); y+=186
pill(c,y+8,"Lequel tu prends day one ?",V)
cv=Image.new("RGB",(3*W+160,H+130),(14,14,18)); dc=ImageDraw.Draw(cv)
for i,(im,tt) in enumerate([(a,"1 — TRAILER"),(b,"2 — COMPTE À REBOURS"),(c,"3 — PROCHAINES SORTIES")]):
    x=40+i*(W+40); cv.paste(im,(x,40)); dc.text((x,H+60),tt,font=A(40),fill=WH)
cv.save("options_levelup.png")
